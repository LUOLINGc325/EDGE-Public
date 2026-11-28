---
title: "Sharp Universal Moment Costs for Common-Population Order Constraints"
subtitle: "Two active ranks determine the worst finite and countable design"
author: "Collaborative Research"
date: "27 November 2026"
lang: en
---

# Abstract

We determine the exact worst moment cost of simultaneous expected-order-statistic constraints on one nonnegative iid population. Relative to the target-envelope budget, the sharp second-moment factor over every finite or countable task family is a constant \(C_2\) between 2.130108 and 2.130109. Only two active ranks determine it: equal targets for the maximum of \(N\) observations and the second largest of \(2N\) observations approach the bound as \(N\to\infty\). The exact limiting optimizer is feasible for every finite normalized beta order kernel. A maximum of its dilations then constructs one feasible law for every task envelope with the sharp uniform factor. No fixed family attains the supremum. The same two-kernel description determines \(C_s\) on an open interval of moment orders containing two. In contrast, the supremum over all single tasks is strictly smaller, between 2.1187423 and 2.1187424 at order two; an explicit finite two-task certificate already exceeds it. We also solve the complete two-task target-ratio problem, prove strong convergence of optimal profiles, and give a precisely restricted sequential-testing consequence of common-population calibration. The universal finite-beta proof combines classical binomial--Poisson comparison, an analytic bound for all high ranks, and 672 exact integer inequalities for the remaining finite cases. The manuscript retains full proofs of arbitrary-task feasibility, sharp simultaneous trimming constants, high-rank asymptotics, finite-mean endpoints, and effective countable-design certificates. Established projection and comparison tools are distinguished from the universal calibration and sharp all-family conclusions.

# 1. The common-population obstruction

For a nonnegative population law \(F\), let \(X_{n-k+1:n}\) denote the \(k\)-th largest observation among \(n\) independent draws from that law. A task \((n,k,g)\) prescribes \(\mathbb E_F X_{n-k+1:n}\ge g\). Different tasks may use different sample sizes and ranks, but must use the same law. Their samples need not be placed on one common probability space to define the inverse design problem.

For a finite or countable task family \(J\), write

\[
r_j=k_j/n_j,\qquad
H(u)=\sup\bigl(\{g_j:r_j\ge u\}\cup\{0\}\bigr),\qquad
I_s(J)=\int_0^1H(u)^s\,du.
\]

The minimum common-population moment is

\[
\mu_s^*(J)=\inf_F\{\mathbb E_F X^s:
  \mathbb E_F X_{n_j-k_j+1:n_j}\ge g_j\text{ for every }j\}.
\]

For \(s>1\), the all-rank feasibility and attainment results in Part O show that \(I_s<\infty\) is equivalent to a finite feasible moment, with a unique minimizing law. Define

\[
C_s=\sup_{J:\,0< I_s(J)<\infty}\frac{\mu_s^*(J)}{I_s(J)},
\qquad
B_s^{(1)}=\sup_{n\ge k\ge1,\ g>0}
\frac{\mu_s^*(\{(n,k,g)\})}{g^s k/n}.
\]

The distinction is substantive. The quantity \(B_s^{(1)}\) allows an individually optimized law for each single task. The quantity \(C_s\) charges the cost of one law satisfying an entire task family. A family may demand incompatible extremal shapes even when its numerical envelope \(H\) adds no new coordinate.

**Theorem G1 (sharp common-population envelope constant).** For every
finite or countable family of nonnegative expected-order-statistic
targets with \(0< I_2(J)<\infty\),

\[
 \mu_2^*(J)< R_* I_2(J),
 \qquad
 \sup_J\frac{\mu_2^*(J)}{I_2(J)}=R_*,
 \qquad
 2.130108< R_*<2.130109.
\]

Here \(R_*=1/\|p_{\theta_*}\|_2^2\) is determined by the unique
equal-target two-kernel optimizer in Part P. The supremum is approached
by the two finite tasks \((N,1,1),(2N,2,1)\) as \(N\to\infty\).
It is not attained by any fixed family with finite positive envelope
budget. The same profile supplies one explicit feasible law for every
task family:

\[
 Q_J(u)=\sup_{j\in J}g_j f_*(u/r_j),\qquad
 f_*=p_{\theta_*}/\|p_{\theta_*}\|_2^2.
\]

On some open interval of moment orders containing two, a continuously
varying power of the same two-kernel projection gives the exact
all-family constant \(C_s=R_s\), as specified in Part M. The interval
has positive width; no numerical width is asserted.

The proof has three distinct uniform steps. Part I proves an analytic
quadratic bound controlling every sufficiently high rank and certifies
the remaining finite Gamma ranks. Part F combines the
Anderson--Samuels CDF sign comparison with the Barbour--Hall
total-variation bound to cover all large sample sizes, then proves the
remaining 672 inequalities by exact integer arithmetic. Thus the
profile is feasible for every finite normalized beta kernel. Part U
uses a Stieltjes integral to transfer this single profile to arbitrary
task envelopes without increasing its norm factor. The two-task limit
supplies the matching lower bound.

This theorem identifies a sharp universal comparison constant and a
uniform construction for all finite and countable families. It does
not assert a closed formula for the exact minimum of each particular
family. Although every rank and every sample size is permitted, the
worst envelope distortion is determined asymptotically by only two
active ranks. This finite extremal reduction, the strict singleton
gap below, and persistence across a moment interval are the principal
simultaneous-design conclusions.


**Theorem G2 (strict failure of the uniform single-task bound).** Let \(a>0\) be the unique positive solution of \(e^a=1+a+a^2\). Then

\[
B_2^{(1)}
=\frac{e^{2a}}{2(a^3+a^2/2+a/2+1/4)}
\in(2.1187423,\,2.1187424).
\]

It is approached by rank two as \(n\to\infty\); all ranks other than two have a uniform bound below 2.1. For the finite family

\[
J_{1000}=\{(1000,1,1),(2000,2,1)\},
\qquad I_2(J_{1000})=1/1000,
\]

one has

\[
\frac{\mu_2^*(J_{1000})}{I_2(J_{1000})}>2.1287>B_2^{(1)}.
\]

Moreover \(C_2\ge R(1)\), where the exactly characterized two-task limit in Part P satisfies

\[
2.130108< R(1)<2.130109.
\]

Parts S and D prove the first two assertions. Part P proves the limiting assertion and supplies the entire target-ratio classification. Part R proves persistence under perturbing both the moment order and the target ratio. Parts I, F, and U establish the matching arbitrary-family upper bound \(C_2=R(1)\); Part M extends its exact two-kernel description to a moment interval.

The exact one-order-statistic extremal problem is classical [4,8]. The uniform comparison over all sample sizes and all ranks in Part S is a separate step: rank-two sharpness alone would not rule out a larger singleton of another rank. The proof combines an attributed binomial--Poisson inequality [17] with three uniform competitor bounds. Part D then uses only two finite beta kernels and exact rational inequalities; it does not replace finite observations by a limiting model. The resulting strict separation concerns all possible singleton designs, not just the two individual members of the displayed family.

For the two-task family \((N,1,u),(2N,2,v)\), Part P determines the unique limiting optimizer for every \(\tau=v/u\). The constraint thresholds are \(8/9\) and \(\tau_+>1\), and the initial flat portion of the optimal quantile appears at \(41/44\). Equal targets uniquely maximize the normalized distortion. The proof also gives strong \(L^2\) convergence of finite-sample optimal profiles. General projection of mixed order-statistic kernels is established in the monotone-functional literature [8]; the explicit classification and its connection to the uniform singleton obstruction are the claims at issue here.

Part B gives an operational consequence in sequential testing. Under a second-moment null, it constructs a bounded fixed alternative for which every predictable mixture of the two individually sharp calibrated bets remains a supermartingale, yet joint calibration gives positive asymptotic logarithmic growth. The strategy class permits weights chosen from all past raw data but fixes the two within-block statistics and their individual calibrations. Raw-square tests and other nonlinear tests are outside this class. E-value calibration, predictable multiplication, and supermartingale threshold validity are established tools [18,20]; the common-iid finite construction and the specified detectability separation are the additional content. The construction gives a qualitative consistency distinction, not a useful sample-complexity claim.

Parts I, F, U, and M complete the all-family extremal reduction. Parts T, O, H, C, E, and A develop the general design results in full. Their original statements and proofs are retained. Part T contrasts with the order-statistic obstruction: the worst simultaneous trimming ratio equals a single sparse-task Gamma constant. Part H determines the worst high-rank excess to first order. Part C's maximum-only example has a narrower interpretation; Theorem G2 supplies the all-singleton comparison. The two first-moment endpoint results and the effective countable-design certificate retain all their stated hypotheses.

All lettered equation labels are local to their part. The symbols used in a part are defined there; in particular, trimming targets \(b_j\) and order targets \(g_j\) have different kernels and different envelope objectives. Finite certificates supplement the analytic proofs of uniformity, countable compactness, and limiting statements.


Three further near neighbors delimit the claimed contribution. Rychlik [24] treats sharp raw-moment bounds for arbitrary linear combinations of order statistics from nonnegative iid populations; general mixed-kernel calibration is therefore part of the existing theory. Balakrishnan and Rychlik [25] provide a recent extensive treatment of standard order-statistic inequalities. Only the official abstract, contents and metadata of these two sources were available for this comparison; their full theorem-level exclusion remains limited. Bakhtigareeva and Goldman [26, Theorem 1.1 and Corollary 1.4] give an initial-interval testing principle for suitable positive operators on monotone cones; the maximum-of-dilations energy bound in Part U is an instance of this broader framework. The new problem-specific content is the universal feasibility of the particular two-rank profile for every finite beta kernel, the resulting exact all-family constant and two-active-rank reduction, and their moment-interval persistence.

# Part S. The exact supremum over all single order tasks

## S.0. Statement

For integers \(1\le k\le n\) and \(g>0\), let \(\mu(n,k,g)\) be the infimum of
\(\mathbb E X^2\) over nonnegative populations whose kth largest observation in an iid
sample of size n has expectation at least g. Put

\[
B_2^{(1)}=\sup_{n\ge k\ge1}\frac{\mu(n,k,g)}{g^2 k/n}.
\]

Let a be the unique positive root of \(e^a=1+a+a^2\). Then

\[
\boxed{B_2^{(1)}=
 \frac{e^{2a}}{2(a^3+a^2/2+a/2+1/4)}}.
\tag{S1}
\]

It is approached by rank two as the sample size tends to infinity. The exact
arithmetic certificate in Section S.4 gives

\[
2.1187423< B_2^{(1)}<2.1187424<17/8.
\tag{S2}
\]

Together with the finite two-task certificate in Part D, this proves

\[
C_2>2.1287>B_2^{(1)}.
\tag{S3}
\]

The formula for an individual fixed order statistic is classical. The new
comparison here is the uniform supremum over both n and k and its strict
failure to control a common-law family of only two tasks.

## S.1. The classical binomial-to-Poisson comparison used

We use Anderson and Samuels [17], Corollary 2.3: if \(0\le j<\lambda< n\) and
\(n>j/(\lambda-j)\), then

\[
 \Pr\{\operatorname{Bin}(n,\lambda/n)\le j\}
 \le \Pr\{\operatorname{Pois}(\lambda)\le j\}.
\tag{S4}
\]

Only strict interior parameter choices are needed here. The probability comparison is an attributed classical theorem. Reference [17] and the source record distinguish this corollary from the adjoining-sample-size comparison in the same paper.

Let \(U_{n,k}\) have the beta distribution \(\operatorname{Beta}(k,n-k+1)\), and let \(G_k\) have
the \(\operatorname{Gamma}(k,1)\) distribution. The order-statistic/binomial identity and (S4)
imply

\[
 \Pr\{nU_{n,k}\le x\}\ge\Pr\{G_k\le x\}
 \quad\text{if}\quad x>(k-1)(1+1/n).
\tag{S5}
\]

For x at or beyond n the inequality holds trivially. Therefore every
nonnegative decreasing function q that is constant on \([0,b]\), with
\(b>(k-1)(1+1/n)\), satisfies

\[
 \mathbb E q(nU_{n,k})\ge\mathbb E q(G_k).
\tag{S6}
\]

Indeed, all its nontrivial strict superlevel sets are initial intervals
ending at or beyond b; integrate (S5) over those superlevel sets. Truncating
q to zero past n does not affect the beta expectation and decreases its
squared norm.

If \(A=\mathbb E q(G_k)>0\) and \(B=\int_0^\infty q^2\), the population quantile
\(Q(u)=g q(nu)/A\), for \(0< u<1\), is feasible and yields

\[
 \frac{\mu(n,k,g)}{g^2 k/n}\le \frac{B}{kA^2}.
\tag{S7}
\]

## S.2. Rank two: an exact sharp bound

Write \(f(x)=xe^{-x}\) and \(F(x)=1-e^{-x}(1+x)\). The derivative of
\(F(x)-x f(x)\) is \(x(x-1)e^{-x}\). The difference starts at zero,
decreases on \((0,1)\), then strictly increases to one, so its positive zero a
is unique. Exact exponential bounds certify \(1.793282132< a<1.793282133\),
in particular \(a>3/2\).

Define the decreasing function

\[
 p(x)=\begin{cases}a e^{-a},&0< x\le a,\\x e^{-x},&x>a.\end{cases}
\]

The tangent equation \(F(a)=a f(a)\) implies

\[
 \int pf=\int p^2=L,
 \qquad L=e^{-2a}(a^3+a^2/2+a/2+1/4).
\tag{S8}
\]

The primitive of p dominates F: \(F(x)/x\) increases up to a and decreases
afterwards, and the two primitives agree for x at or beyond a. Thus for
every nonnegative decreasing v,

\[
 \int vf\le\int vp\le\|v\|_2\sqrt L.
\]

Equality is attained by a multiple of p. This proves the familiar
one-kernel optimal formula directly, without counting it as new.
Since \((k-1)(1+1/n)\le3/2\) for \(k=2\) and \(n\ge2\), equations (S6)--(S8) give
the bound \(1/(2L)\) for every finite rank-two task.

For sharpness, the density of \(nU_{n,2}\) is
\(f_n(x)=(1-1/n)x(1-x/n)^{n-2}\) on \((0,n)\). It converges to f in \(L^2\).
For \(n\ge4\) it is dominated by \(xe^{-x/2}\), so dominated convergence
applies. The functional norm over the decreasing nonnegative unit ball
is 1-Lipschitz in its kernel in \(L^2\). Consequently the finite-n optima
converge to \(1/(2L)\). This proves equality within the rank-two class.

## S.3. Every other rank lies strictly below that value

For \(k=1\), the decreasing beta kernel is \(n(1-u)^{n-1}\). Cauchy--Schwarz
is attained by its multiple, giving exactly \(2-1/n\le2\) for the normalized
cost.

For \(k=3\) let \(b=17/5\), \(f_3(x)=x^2e^{-x}/2\), and let q be constant
\(f_3(b)\) before b and equal to \(f_3\) afterwards. Since \(b>3>2(1+1/n)\)
for every \(n\ge3\), (S7) applies. Set \(z=e^{-b}\) and

\[
 T=z^2(b^4/8+b^3/4+3b^2/8+3b/8+3/16),
\]
\[
 A=(b^2z/2)\{1-z(1+b+b^2/2)\}+T,
 \qquad B=b(b^2z/2)^2+T.
\]

Exact rational exponential bounds give \(B/(3A^2)<21/10\); its descriptive
decimal value is about 2.02975820.

For \(k\ge4\) take \(t=8/5\). The density of \(G_k/k\) is

\[
 h_k(v)=\frac{k^k}{(k-1)!}v^{k-1}e^{-kv},
 \qquad\frac{h_{k+1}(v)}{h_k(v)}=(1+1/k)^{k+1}v e^{-v}.
\]

The first factor decreases with k: differentiating
\((x+1)\log(1+1/x)\) gives \(\log(1+1/x)-1/x<0\). The second decreases
on \(v\ge1\). Hence for every \(k\ge4\) and \(v\ge8/5\) the density ratio is at most
\((5/4)^5(8/5)e^{-8/5}<1\), with the last inequality certified exactly.
After integration,

\[
 \Pr\{G_k\le(8/5)k\}\ge\Pr\{G_4\le32/5\}=:D.
\]

Use in (S7) the step q equal to one before \((8/5)k\) and zero afterwards.
Its endpoint exceeds \((k-1)(1+1/n)\), and so

\[
 \frac{\mu(n,k,g)}{g^2 k/n}
 \le\frac{8/5}{D^2}<21/10.
\tag{S9}
\]

Here \(D=1-e^{-32/5}[1+32/5+(32/5)^2/2+(32/5)^3/6]\), and the
descriptive bound is 2.06104786. Finally, (S2) gives \(1/(2L)>21/10\).
Ranks one, three and all ranks at least four therefore lie below the
rank-two limiting value. Equations (S1)--(S3) follow.

## S.4. Exact arithmetic and attribution

`../code/check_single_task.py` uses only rational arithmetic in its
assertions. It bounds the exponential between a finite positive Taylor
sum and that sum plus the first omitted term divided by
\(1-x/(N+2)\). At the contact root, substituting \(e^a=1+a+a^2\)
reduces the optimum to a rational function of a; bounding its positive
polynomials on the rational root interval certifies (S2). These finite
arithmetic checks supplement the all-parameter arguments above.


# Part D. A finite two-task obstruction

## D.1. Statement

Let a single nonnegative population law generate iid observations for each of the two tasks

\[
 (n_1,k_1,g_1)=(1000,1,1),\qquad
 (n_2,k_2,g_2)=(2000,2,1).
\]

Let \(\mu_2^*\) be the least second moment of a population satisfying both expected upper-order-statistic lower bounds. Both tasks have the same relative rank \(r=1/1000\), so their envelope satisfies \(H=\mathbf1_{(0,1/1000]}\) and \(I_2=1/1000\). Then

\[
\boxed{\frac{\mu_2^*}{I_2}>\frac{21287}{10000}=2.1287.}
\tag{D1}
\]

By contrast, the maximum task alone has ratio \(1999/1000<2\). Part S bounds every rank-two task by \(B_2^{(1)}<2.1187424\). Consequently the two-task optimum strictly exceeds both of its single-task optima. Part S proves the uniform statement: this common-law cost exceeds the supremum of every single-task optimum over all sample sizes and ranks.

The finite family is feasible: the constant population \(X=1\) satisfies both constraints. Hence the infimum is finite. The lower certificate below applies to every feasible finite-second-moment population, with no numerical optimization assumption.

## D.2. Rescaling and the two polynomial kernels

Let \(Q\) be a nonnegative decreasing quantile of the common population and put

\[
 f(t)=Q(t/N),\qquad N=1000,\qquad 0< t< N.
\]

The two expected upper order statistics equal

\[
 \int_0^N f(t)w_1(t)\,dt,
 \qquad
 \int_0^N f(t)w_2(t)\,dt,
\]

where

\[
 w_1(t)=(1-t/N)^{N-1},\qquad
 w_2(t)=(4-2/N)t(1-t/N)^{2N-2}.
\]

These follow directly from the beta order-statistic densities. Each kernel integrates to one. The budget ratio is exactly

\[
 \frac{\mathbb E X^2}{I_2}=\int_0^N f(t)^2\,dt.
\tag{D2}
\]

Set \(\alpha=3/10\), \(\beta=(1-\alpha)(4-2/N)=13993/5000\), and

\[
 y(t)=\alpha w_1(t)+(1-\alpha)w_2(t)
      =\alpha z^{N-1}+\beta t z^{2N-2},\qquad z=1-t/N.
\]

Every feasible common quantile obeys \(\int fy\ge1\).

Its exact cumulative integral is

\[
 Y(t)=\alpha(1-z^N)+(1-\alpha)
       \{1-z^{2N}-2t z^{2N-1}\}.
\tag{D3}
\]

## D.3. An explicitly certified decreasing cumulative majorant

Take

\[
 a_0=\frac{1439}{2000},\quad b=\frac{18}{25},\quad
 h=\frac{3121}{5000},\qquad
 g(t)=\begin{cases}h,&0< t\le b,\\y(t),&b< t< N.\end{cases}
\tag{D4}
\]

We show that \(g\) is nonnegative decreasing and that its primitive majorizes \(Y\).

The derivative of \(y\) has the sign of

\[
 B(t)=-\alpha\frac{N-1}{N}
 +\beta(1-t/N)^{N-1}
       \left(1-\frac{2N-1}{N}t\right).
\]

On \([0,N/(2N-1)]\), the second term is strictly decreasing from \(\beta\) to zero. Moreover \(B(0)>0\). On \([N/(2N-1),N)\), \(B(t)<0\). Thus \(y\) has exactly one maximum, at a point less than \(N/(2N-1)\).

Put \(D(t)=ty(t)-Y(t)\). Then \(D(0)=0\), \(D'(t)=ty'(t)\), and \(D(N)=-1\). Hence \(D\) has exactly one zero \(a>0\); \(Y(t)/t\) increases up to \(a\), decreases afterwards, and takes its maximum \(y(a)\) there.

All entries in the following certificate are exact rational arithmetic:

\[
 a_0>\frac{N}{2N-1},\quad
 D(a_0)>0,\quad D(b)<0,\quad y(a_0)< h.
\tag{D5}
\]

It follows that \(a_0< a< b\). Since \(y\) is decreasing after \(a_0\),

\[
 \sup_{t>0}Y(t)/t=y(a)\le y(a_0)< h.
\]

In particular \(y(b)< h\), so \(g\) is decreasing. For \(t\le b\), its primitive is \(ht\ge Y(t)\). For \(t>b\), its primitive is \(hb+Y(t)-Y(b)\ge Y(t)\). This proves cumulative domination on the entire interval.

For every nonnegative decreasing \(f\), layer-cake integration over its initial-interval level sets therefore gives

\[
 \int_0^N f y\le\int_0^N f g.
\tag{D6}
\]

This is an elementary cumulative-order argument; it does not assume that the chosen rational \(g\) is the exact monotone projection of \(y\).

## D.4. Exact norm certificate and the population lower bound

Write \(z_b=1-b/N\). Integrating the three terms of \(y^2\) gives

\[
\begin{aligned}
 V:=\int_0^N g^2={}&bh^2
 +\frac{\alpha^2N}{2N-1}z_b^{2N-1}\\
 &+2\alpha\beta N^2
 \left(\frac{z_b^{3N-2}}{3N-2}-\frac{z_b^{3N-1}}{3N-1}\right)\\
 &+\beta^2N^3
 \left(\frac{z_b^{4N-3}}{4N-3}
       -\frac{2z_b^{4N-2}}{4N-2}
       +\frac{z_b^{4N-1}}{4N-1}\right).
\end{aligned}
\tag{D7}
\]

The rational calculation verifies

\[
 \frac{469750}{10^6}< V<\frac{469751}{10^6}
 \quad\text{and}\quad
 \frac1V>\frac{21287}{10000}.
\tag{D8}
\]

No floating point is used for (D5) or (D8). For readability only, \(V\approx0.4697507117480065\) and \(1/V\approx2.1287886851280406\).

For every feasible \(f\), (D6) and Cauchy--Schwarz imply

\[
 1\le\int fy\le\int fg\le
 \left(\int f^2\right)^{1/2}\sqrt V.
\]

Therefore \(\int f^2\ge1/V>21287/10000\). Equation (D2) proves (D1).

The proof is a finite exact certificate for a universal statement over all populations. Neither a limiting argument nor a finite discretization of the population laws is used.


# Part P. Exact two-task limiting design

## P.1. Two tasks and the limiting problem

For integer \(N\ge2\), consider the common-law constraints

\[
 \mathbb E X_{N:N}\ge u,\qquad
 \mathbb E X_{2N-1:2N}\ge v,
 \qquad u>0,\ v\ge0.
\]

Write \(\tau=v/u\), and let \(\mu_N(u,v)\) be the minimum population second moment. The exact common-law quantile representation gives

\[
 \frac{N\mu_N(u,v)}{u^2}
 =\inf\left\{\int_0^N f^2:
 f\ge0\text{ decreasing},\quad
 \int_0^N fw_{1,N}\ge1,\quad
 \int_0^N fw_{2,N}\ge\tau\right\},
\]

where

\[
 w_{1,N}(t)=(1-t/N)^{N-1},\quad
 w_{2,N}(t)=(4-2/N)t(1-t/N)^{2N-2}.
\]

Extend both kernels by zero after \(N\). They converge in \(L^2(0,\infty)\) to

\[
 w_1(t)=e^{-t},\qquad w_2(t)=4te^{-2t}.
\]

Define the limiting design cost

\[
 R(\tau)=\inf\left\{\|f\|_2^2:
 f\ge0\text{ decreasing},\quad
 \langle f,w_1\rangle\ge1,\quad
 \langle f,w_2\rangle\ge\tau\right\}.
\tag{P1}
\]

The result below specifies \(R\), its unique optimal profile, all active-set transitions, the finite-\(N\) limit, and the worst target ratio. The limiting profile is a rescaled quantile shape on the positive half-line; it is not itself a probability quantile on an infinite uniform probability space.

## P.2. A one-dimensional family of explicit decreasing profiles

For \(0\le\theta\le1\), put

\[
 y_\theta=\theta w_1+(1-\theta)w_2.
\]

If \(\theta\ge4/5\), this function is decreasing; set \(a_\theta=0\) and \(p_\theta=y_\theta\). If \(0\le\theta<4/5\), let \(a_\theta>0\) be the unique positive solution of

\[
 1=\theta(1+a)e^{-a}
  +(1-\theta)(1+2a+4a^2)e^{-2a}.
\tag{P2}
\]

Set

\[
 h_\theta=y_\theta(a_\theta),\qquad
 p_\theta(t)=\begin{cases}h_\theta,&t< a_\theta,\\
 y_\theta(t),&t\ge a_\theta.\end{cases}
\tag{P3}
\]

To verify existence and uniqueness in (P2), observe

\[
 y_\theta'(t)=e^{-t}
 [-\theta+4(1-\theta)e^{-t}(1-2t)].
\]

For \(\theta<4/5\), the bracket is positive at zero, strictly decreases until it becomes negative at or before \(1/2\), and stays negative afterwards. Thus \(y_\theta\) has exactly one maximum. For its primitive \(Y_\theta\), the function \(t y_\theta(t)-Y_\theta(t)\) first increases, then decreases to \(-1\); its unique positive zero is (P2). The same cumulative-majorant argument as in the finite certificate shows

\[
 \langle f,y_\theta\rangle\le\langle f,p_\theta\rangle
 \quad\text{for every nonnegative decreasing }f,
\]

and

\[
 \langle p_\theta,y_\theta\rangle=\|p_\theta\|_2^2.
\tag{P4}
\]

Therefore \(p_\theta\) is the Hilbert projection of \(y_\theta\) onto the nonnegative decreasing cone. This last terminology is optional: the two displayed relations already imply every optimization bound used below.

Define

\[
 A_\theta=\langle w_1,p_\theta\rangle,\qquad
 B_\theta=\langle w_2,p_\theta\rangle,\qquad
 V_\theta=\|p_\theta\|_2^2
 =\theta A_\theta+(1-\theta)B_\theta.
\tag{P5}
\]

For \(a=a_\theta\) and \(h=h_\theta\), these are elementary exponential expressions:

\[
 A_\theta=h(1-e^{-a})+
 \frac\theta2 e^{-2a}
 +4(1-\theta)e^{-3a}\left(\frac a3+\frac19\right),
\tag{P6}
\]

\[
 B_\theta=h[1-(1+2a)e^{-2a}]
 +4\theta e^{-3a}\left(\frac a3+\frac19\right)
 +(1-\theta)e^{-4a}\left(4a^2+2a+\frac12\right).
\tag{P7}
\]

The formulas also apply at \(a=0\). In particular, for \(\theta\ge4/5\),

\[
 A_\theta=\frac{8+\theta}{18},\qquad
 B_\theta=\frac{9-\theta}{18}.
\tag{P8}
\]

## P.3. Exact monotonicity needed for the phase diagram

The function \(B_\theta/A_\theta\) is continuous and strictly decreasing on \([0,1]\).

For \(0<\theta<4/5\), let \(L_a\) be the orthogonal averaging map that replaces a function on \((0,a)\) by its average there and leaves it unchanged after \(a\). Then \(p_\theta=L_a y_\theta\). Differentiating the contact identity \(Y_\theta(a)=a y_\theta(a)\) shows that the derivative of the plateau height is

\[
 h_\theta'=\frac1a\int_0^a(w_1-w_2),
\]

so, as an \(L^2\) derivative,

\[
 p_\theta'=L_a(w_1-w_2).
\tag{P9}
\]

There is no boundary delta term because the profile is continuous at its contact point. The implicit function theorem applies because \(a y_\theta'(a)<0\). Local domination of the exponential tails justifies the \(L^2\) differentiation. For \(\theta>4/5\), (P9) holds with \(L_0\) the identity.

Write

\[
 a_1=\langle w_1,L_aw_1\rangle,\quad
 b_1=\langle w_1,L_aw_2\rangle,\quad
 c_1=\langle w_2,L_aw_2\rangle.
\]

These are Gram entries of \(L_aw_1,L_aw_2\), since \(L_a\) is self-adjoint and idempotent. The two functions are linearly independent on every tail interval, so \(a_1c_1-b_1^2>0\). Equations (P5) and (P9) give

\[
 A_\theta=\theta a_1+(1-\theta)b_1,\qquad
 B_\theta=\theta b_1+(1-\theta)c_1,
\]

\[
 A_\theta'=a_1-b_1,\qquad
 B_\theta'=b_1-c_1.
\]

Consequently

\[
 \frac d{d\theta}\frac{B_\theta}{A_\theta}
 =\frac{b_1^2-a_1c_1}{A_\theta^2}<0.
\tag{P10}
\]

In addition, (P9) gives \(V_\theta'=2(A_\theta-B_\theta)\) and \(V_\theta''=2\|L_a(w_1-w_2)\|_2^2>0\). Thus \(V\) is strictly convex, despite the fact that a general squared projection norm need not be strictly convex. The distinct tails of the two kernels make the strict inequality hold.

Continuity across \(\theta=4/5\) follows from \(a_\theta\downarrow0\). At the endpoints,

\[
 \frac{B_1}{A_1}=\frac89,
 \qquad \tau_+:=\frac{B_0}{A_0}=\frac{V_0}{A_0}>1.
\tag{P11}
\]

The rational interval certificate `../reproduction/line_a_pair_phase_certificate.py` directly proves the last inequality: it encloses the threshold between 1.015 and 1.017 (more tightly, approximately 1.0156528949545). It uses only rational Taylor bounds for exponentials and rational bisection of the unique contact root; no floating-point value or global single-task theorem is used.

## P.4. Complete active-set classification

The unique optimizer of (P1) and its cost are as follows.

### Region I: only the maximum constraint is active

If \(0\le\tau\le8/9\),

\[
 f_\tau=2e^{-t},\qquad R(\tau)=2.
\tag{P12}
\]

Indeed \(\|w_1\|_2^2=1/2\), so this is the unique minimum for the first constraint; its expectation under \(w_2\) is \(8/9\).

### Region II: both constraints, with no flat initial segment

If \(8/9<\tau\le41/44\), put

\[
 \lambda_1=\frac{18(9-8\tau)}{17},\qquad
 \lambda_2=\frac{18(9\tau-8)}{17}.
\]

Then

\[
 f_\tau=\lambda_1w_1+\lambda_2w_2,\qquad
 R(\tau)=\frac{18}{17}(9\tau^2-16\tau+9).
\tag{P13}
\]

Both multipliers are positive. The profile is decreasing precisely when \(\lambda_1\ge4\lambda_2\), which reduces to \(\tau\le41/44\). The Gram matrix of \(w_1,w_2\) has diagonal \(1/2\), off-diagonal \(4/9\), and determinant \(17/324\), giving the formula directly.

### Region III: both constraints and a positive flat initial segment

If \(41/44<\tau<\tau_+\), there is a unique \(0<\theta<4/5\) with

\[
 B_\theta/A_\theta=\tau.
\]

The unique optimum is

\[
 f_\tau=p_\theta/A_\theta,
 \qquad R(\tau)=V_\theta/A_\theta^2.
\tag{P14}
\]

To prove optimality without a black-box duality theorem, let \(f\) satisfy both constraints. Then

\[
 \theta+(1-\theta)\tau
 \le\langle f,y_\theta\rangle
 \le\langle f,p_\theta\rangle
 \le\|f\|_2\sqrt{V_\theta}.
\]

But \(V_\theta=A_\theta[\theta+(1-\theta)\tau]\), so

\[
 \|f\|_2^2\ge V_\theta/A_\theta^2.
\]

The displayed candidate meets both constraints exactly and attains equality. Equality in Cauchy--Schwarz proves uniqueness.

### Region IV: only the second-order constraint is active

If \(\tau\ge\tau_+\),

\[
 f_\tau=\tau p_0/V_0,
 \qquad R(\tau)=\tau^2/V_0.
\tag{P15}
\]

This is the unique one-task optimum for the second kernel; its first expectation is \(\tau A_0/V_0\ge1\). At the boundary both constraints have equality, with one dual multiplier zero. The same convention applies at \(\tau=8/9\).

## P.5. Equal targets are the unique worst target ratio

Both finite tasks have relative rank \(1/N\). Their envelope cost is

\[
 I_2=\frac{u^2\max(1,\tau)^2}{N}.
\]

Thus the limiting envelope-distortion function is \(R(\tau)/\max(1,\tau)^2\).

It is nondecreasing for \(\tau\le1\), because raising the second target restricts the feasible class. It is nonincreasing for \(\tau\ge1\), because dividing both targets by \(\tau\) fixes the second at one while reducing the first to \(1/\tau\). These comparisons are strict whenever the changing constraint has a strictly positive multiplier: apply the supporting inequality from Section P.4 to the optimizer at the other target. Since \(8/9<1<\tau_+\), the maximum is attained uniquely at \(\tau=1\).

For this case the unique parameter \(\theta_*\) satisfies \(A_{\theta_*}=B_{\theta_*}\); hence \(A_{\theta_*}=B_{\theta_*}=V_{\theta_*}\) and

\[
 R(1)=\frac1{V_{\theta_*}},\qquad
 f_*=\frac{p_{\theta_*}}{V_{\theta_*}}.
\tag{P16}
\]

Numerical locations are

\[
 \theta_*\approx0.3118665761,\qquad
 a_{\theta_*}\approx0.7103346733,\qquad
 R(1)\approx2.1301082745.
\]

The independent rational interval certificate rigorously encloses the exact cost as \(2.130108< R(1)<2.130109\) and the mixing weight as \(0.3118665<\theta_*<0.3118667\). For the cost, one rational trial weight \(\theta=0.3118666\) gives a dual lower bound \(1/V_\theta\), and the feasible profile \(p_\theta/\min(A_\theta,B_\theta)\) gives the upper bound \(V_\theta/\min(A_\theta,B_\theta)^2\). Every exponential is bounded by a rational Taylor enclosure; the numerical digits displayed above are not used as assumptions. The exact characterization (P2),(P6),(P7),(P16) remains primary.

## P.6. Finite populations converge to the exact limiting design

For \(N\ge2\),

\[
 w_{1,N}(t)\le e^{-t/2},\qquad
 w_{2,N}(t)\le4te^{-t}
\]

on their supports. Local convergence and these square-integrable dominators give \(L^2\) convergence of both kernels.

For the lower bound on the finite optimal values, fix the multiplier \(\theta\) associated to the limiting optimizer (with endpoints in Regions I and IV). Let \(y_{\theta,N}=\theta w_{1,N}+(1-\theta)w_{2,N}\), and define the decreasing-cone functional norm

\[
 S(y)=\sup_{f\ge0\text{ decreasing},\ \|f\|_2\le1}\langle f,y\rangle.
\]

Cauchy--Schwarz gives \(|S(y)-S(z)|\le\|y-z\|_2\). Every finite feasible quantile therefore has squared norm at least

\[
 \frac{[\theta+(1-\theta)\tau]^2}{S(y_{\theta,N})^2}.
\]

The limit of this lower bound is exactly \(R(\tau)\), by the formulas in Section P.4. For \(\tau=0\), use \(\theta=1\).

For the upper bound, truncate \(f_\tau\) at \(N\), let

\[
 e_{i,N}=\langle f_\tau\mathbf1_{(0,N)},w_{i,N}\rangle,
\]

and multiply the truncation by

\[
 c_N=\max\{1/e_{1,N},\ \tau/e_{2,N}\}
\]

(omit the second ratio if \(\tau=0\)). Each expectation tends to its limiting value, and at least one limiting constraint is an equality, so \(c_N\to1\). The resulting quantile is nonnegative decreasing, satisfies both finite tasks, and has squared norm tending to \(R(\tau)\). Hence

\[
 \boxed{\lim_{N\to\infty}\frac{N\mu_N(u,v)}{u^2}=R(v/u).}
\tag{P17}
\]

The finite minimizer exists and is unique by the direct Hilbert-space argument on the closed convex feasible set. Extend its rescaled quantile by zero after \(N\). Boundedness of its norm, weak compactness, kernel convergence, and weak closedness of the decreasing nonnegative cone imply that every weak cluster point is feasible for (P1). The convergence of the optimal values forces it to be the unique \(f_\tau\). Equality of the limiting norms upgrades weak convergence to strong \(L^2\) convergence. Thus not only the costs but also the optimal rescaled population shapes converge.


# Part I. Two active ranks control an infinite family

## I.1. Result and scope

For every integer \(N\ge2\), let

\[
 J_N=\{(Nk,k,1):k=1,2,3,\ldots\}
\]

be the countable family requiring one nonnegative iid population to satisfy

\[
 \mathbb E X_{Nk-k+1:Nk}\ge1\quad\text{for every integer }k\ge1.
\]

Every task has relative rank \(1/N\), so the envelope second moment is exactly \(I_2(J_N)=1/N\). Write \(\mu_N\) for the least population second moment under all these constraints.

Let \(f_*\) be the unique equal-target limiting two-task optimizer constructed in Part P. Explicitly,

\[
 y_\theta(t)=\theta e^{-t}+4(1-\theta)te^{-2t},
\]

and \(a_\theta\) is the positive contact root

\[
 1=\theta(1+a)e^{-a}
 +(1-\theta)(1+2a+4a^2)e^{-2a}.
\]

The decreasing profile \(p_\theta\) equals \(h_\theta=y_\theta(a_\theta)\) below \(a_\theta\), and equals \(y_\theta\) afterwards. The unique mixing parameter \(\theta_*\) is specified by

\[
 \langle p_{\theta_*},e^{-t}\rangle
 =\langle p_{\theta_*},4te^{-2t}\rangle
 =\|p_{\theta_*}\|_2^2=:V.
\]

Set \(a=a_{\theta_*}\), \(h=h_{\theta_*}\),

\[
 f_* =p_{\theta_*}/V,
 \qquad R_*=\|f_*\|_2^2=1/V.
\]

Part P gives the rigorous enclosure

\[
 2.130108< R_*<2.130109.
\tag{I1}
\]

**Theorem I (all-rank extension).**

1. For \(T_k\sim\operatorname{Gamma}(k,\mathrm{rate}\ k)\),
   \[
    \mathbb E f_*(T_1)=\mathbb E f_*(T_2)=1,
    \qquad
    \mathbb E f_*(T_k)>1+\frac1{1250}\quad(k\ge3).
    \tag{I2}
   \]
   Consequently \(f_*\) is the unique minimum-norm nonnegative decreasing profile satisfying all the Gamma-rank constraints, and the exact cost is \(R_*\).
2. For the actual finite-sample countable task families,
   \[
    \boxed{\lim_{N\to\infty}\frac{\mu_N}{I_2(J_N)}
            =\lim_{N\to\infty}N\mu_N=R_*.}
    \tag{I3}
   \]
3. Each finite-\(N\) minimum exists and is unique. If \(Q_N\) is its decreasing population quantile and \(F_N(t)=Q_N(t/N)\) on \((0,N)\), extended by zero afterwards, then
   \[
      F_N\longrightarrow f_*\quad\text{strongly in }L^2(0,\infty).
      \tag{I4}
   \]

Thus in the limiting infinite-rank problem only ranks one and two are active; all larger ranks have a uniform strict margin. This is an infinite family of genuine finite-sample tasks for each \(N\). No exact finite-\(N\) value or finite-\(N\) active-set stabilization is asserted here. Parts F and U give the further universal upper bound for arbitrary relative ranks.

## I.2. A global quadratic lower bound for the optimizer

Write

\[
 c=f_*(1)=\frac{\theta_*e^{-1}+4(1-\theta_*)e^{-2}}V,
 \qquad H=h/V.
\]

The rational interval certificate verifies the following deliberately coarse inequalities:

\[
 \theta_*>3/10,\quad a>7/10,\quad V>23/50,
 \quad H>133/100,
 \quad 28/27< c<26/25.
\tag{I5}
\]

The central estimate is

\[
 \boxed{f_*(t)\ge c(2-t)-(t-1)^2\quad(t\ge0).}
\tag{I6}
\]

On the plateau \(t\le a\), the right side has maximum \(c+c^2/4\) over the real line. By (I5),

\[
 c+c^2/4<26/25+(26/25)^2/4=819/625<133/100< H.
\]

Thus (I6) holds there.

On the tail \(t\ge a\), the profile is smooth and

\[
 f_*''(t)=\frac{\theta_*e^{-t}
       +16(1-\theta_*)(t-1)e^{-2t}}{V}.
\]

For \(t\ge1\), this is nonnegative. For \(a\le t\le1\), use \(a>7/10\), \(1-\theta_*<7/10\), and the elementary bound \(e^{-7/5}<1/4\). The latter is certified by a positive rational Taylor lower bound \(e^{7/5}>4\). Therefore

\[
 f_*''(t)>-\frac{16(7/10)(3/10)(1/4)}{23/50}
          =-42/23>-2.
\]

It follows that \(f_*(t)+(t-1)^2\) is convex on \([a,\infty)\). Direct differentiation at one gives \(f_*'(1)=-c\). Its supporting tangent at one is precisely (I6), proving the estimate globally. The proof handles the downward jump of the derivative at the plateau boundary by treating the two regions separately; it does not assume global twice differentiability.

## I.3. All sufficiently high ranks: an analytic moment argument

For any nonnegative random variable \(T\) with

\[
 \mathbb ET\le1,\qquad \mathbb E(T-1)^2\le1/k,
\]

integration of (I6) gives

\[
 \mathbb E f_*(T)\ge c(2-\mathbb ET)-\mathbb E(T-1)^2
                   \ge c-1/k.
\tag{I7}
\]

In particular, \(T_k\sim\operatorname{Gamma}(k,\mathrm{rate}\ k)\) has mean one and variance \(1/k\). For every \(k\ge27\), the certificate strengthens (I5) enough to give

\[
 c-1/k\ge c-1/27>1+1/1250.
\tag{I8}
\]

This proves (I2) for every rank at least 27 without a scan, asymptotic guess, or unproved monotonicity in the rank.

The same argument already controls the actual beta order kernels uniformly in \(N\). Let

\[
 T_{k,N}=N U_{k:Nk},
\]

where \(U_{k:Nk}\) is the \(k\)th smallest of \(Nk\) iid uniform variables. Elementary beta integrals give

\[
 \mathbb ET_{k,N}=\frac{Nk}{Nk+1}<1,
 \qquad
 \mathbb E(T_{k,N}-1)^2
 =\frac{Nk(N-1)+2}{(Nk+1)(Nk+2)}\le\frac1k.
\tag{I9}
\]

For the inequality in (I9), multiplying by the positive denominator reduces it to

\[
 (Nk+1)(Nk+2)-k[Nk(N-1)+2]
 =Nk^2+3Nk+2-2k>0.
\]

Hence for every \(N\ge2\) and every \(k\ge27\),

\[
 \mathbb E f_*(T_{k,N})>1+1/1250.
\tag{I10}
\]

The high-rank part is thus uniform before taking the sparse limit.

## I.4. The remaining 24 ranks: a finite exact certificate

For a positive integer \(j\), let

\[
 Q_j(x)=e^{-x}\sum_{i=0}^{j-1}\frac{x^i}{i!}.
\]

Repeated integration by parts proves that this is the survival probability at \(x\) of a unit-rate Gamma variable with integer shape \(j\). Splitting the optimizer at its plateau endpoint gives the exact formula

\[
\begin{aligned}
 \mathbb Ef_*(T_k)=\frac1V\bigg\{&
 h[1-Q_k(ka)]\\
 &+\theta_*\left(\frac{k}{k+1}\right)^k
       Q_k((k+1)a)\\
 &+4(1-\theta_*)\left(\frac{k}{k+2}\right)^{k+1}
       Q_{k+1}((k+2)a)\bigg\}.
\end{aligned}
\tag{I11}
\]

`line_a_all_rank_certificate.py` encloses (I11) for every integer \(k=3,\ldots,26\), using only exact rational interval arithmetic. Each lower endpoint exceeds \(1251/1250\). The smallest displayed interval is for rank three,

\[
 1.00616956<\mathbb Ef_*(T_3)<1.00617306,
\]

but no assertion that rank three minimizes the expectations over all higher ranks is needed.

The parameter interval

\[
 0.3118665<\theta_*<0.3118667
\]

is inherited from the exact pair certificate. The contact root decreases with \(\theta\): if \(D_\theta(t)=t y_\theta(t)-Y_\theta(t)\), then at a positive contact root \(D_1(t)<0< D_0(t)\), so \(\partial_\theta D_\theta<0\), while \(\partial_tD_\theta=t y_\theta'(t)<0\). Implicit differentiation gives \(a_\theta'<0\). Certified endpoint root intervals therefore enclose the true contact throughout the mixing interval. Every subsequent expression is interval-evaluated with that dependence safely relaxed.

For \(x\ge0\), the program uses the first 60 Taylor terms of \(e^x\) as a lower bound and bounds the remaining positive terms by a geometric series. The largest exponent argument in (I11) is less than 20, so the geometric ratio is strictly below one. Bounds for negative exponentials use reciprocals. All bisection signs and final inequalities are rational comparisons. Decimal strings in the output are explanatory only.

Ranks one and two satisfy equality by the analytic optimizer equations, not by a numerical tolerance. Together with Section I.3, the finite certificate proves all of (I2).

## I.5. Exact optimality for the infinite Gamma family

The feasible set for all Gamma ranks is contained in the feasible set for ranks one and two. Part P therefore gives the lower bound \(R_*\) for its minimum squared norm. By (I2), \(f_*\) is feasible for every rank and attains \(R_*\). Uniqueness follows from the uniqueness already proved for the two-task problem. The uniform strict margin for all higher ranks follows from (I8) and the 24 exact checks.

This is the substantive extremal reduction: adding infinitely many normalized order kernels does not change the exact two-kernel optimizer, although adding the second kernel to either one-task optimum strictly increases the cost.

## I.6. Actual finite-sample infinite families

Let \(e_{k,N}=\mathbb E f_*(T_{k,N})\), and define

\[
 s_N=\max\left\{1,\ \max_{1\le k\le26}e_{k,N}^{-1}\right\}.
\tag{I12}
\]

Every expectation in (I12) is strictly positive and finite. The decreasing quantile

\[
 Q_N^{\rm trial}(u)=s_N f_*(Nu),\qquad0< u<1,
\tag{I13}
\]

meets every task in \(J_N\): the first 26 by the definition of \(s_N\), and every higher rank by (I10), using \(s_N\ge1\).

For each fixed \(k\), the density of \(T_{k,N}\), extended by zero after \(N\), is

\[
 w_{k,N}(t)=
 \frac{(Nk)!}{(k-1)!(Nk-k)!N^k}\,
 t^{k-1}(1-t/N)^{k(N-1)}\mathbf1_{(0,N)}(t).
\]

It converges pointwise to

\[
 w_k(t)=\frac{k^k}{(k-1)!}t^{k-1}e^{-kt}.
\]

For \(N\ge2\),

\[
 0\le w_{k,N}(t)\le
 \frac{k^k}{(k-1)!}t^{k-1}e^{-kt/2},
\]

whose square is integrable for each fixed \(k\). Therefore \(w_{k,N}\to w_k\) in \(L^2\). Since \(f_*\in L^2\), all the first 26 expectations converge to their Gamma counterparts. The first two limits equal one and the others exceed one, so \(s_N\to1\).

The feasible trial law consequently gives

\[
 N\mu_N\le s_N^2\int_0^Nf_*^2\longrightarrow R_*.
\tag{I14}
\]

For the reverse inequality, \(J_N\) contains the first two tasks. The already proved finite-pair limit gives

\[
 \liminf_{N\to\infty}N\mu_N\ge R_*.
\tag{I15}
\]

Equations (I14) and (I15) prove (I3). The maximum in (I12) explicitly includes one; without it, scaling down could invalidate the uniform high-rank constraints.

## I.7. Existence, uniqueness, and convergence of optimal laws

For fixed \(N\), work with decreasing nonnegative \(L^2(0,N)\) functions. Each task is a continuous linear inequality because its beta density is square integrable; the intersection over countably many tasks is closed and convex. It is nonempty, for the constant function one is feasible. A norm-minimizing sequence has a weakly convergent subsequence, its limit remains feasible, and the squared norm is weakly lower semicontinuous. Strict convexity of the squared norm proves uniqueness.

Extend the unique minimizer by zero to obtain \(F_N\in L^2(0,\infty)\). Equation (I3) bounds its norm and identifies the limiting norm. Every weak cluster point lies in the closed decreasing nonnegative cone. For each fixed \(k\), the strong convergence of \(w_{k,N}\) and boundedness of \(F_N\) let the constraint pass to the weak limit. The cluster point therefore meets every Gamma-rank constraint. Section I.5 identifies it as the unique \(f_*\), and the limiting norm equals \(\|f_*\|_2\). Weak convergence plus norm convergence implies strong \(L^2\) convergence, giving (I4).



# Part F. The universal finite-beta calibration

## F.1. Exact statement and inputs

Use the exact profile from Part P. Let

\[
y_\theta(t)=\theta e^{-t}+4(1-\theta)t e^{-2t},
\]

let \(a_\theta>0\) solve the contact equation

\[
1=\theta(1+a)e^{-a}
 +(1-\theta)(1+2a+4a^2)e^{-2a},
\]

and let \(p_\theta\) be constant at \(h_\theta=y_\theta(a_\theta)\) on \([0,a_\theta]\), and equal \(y_\theta\) afterwards. The unique equal-target parameter \(\theta_*\) satisfies

\[
\langle p_{\theta_*},e^{-t}\rangle
=\langle p_{\theta_*},4te^{-2t}\rangle
=\|p_{\theta_*}\|_2^2=:V.
\]

Write \(a=a_{\theta_*}\), \(h=h_{\theta_*}\), \(f=p_{\theta_*}/V\), and \(c=f(1)\).

**Theorem F.** For every pair of integers \(n\ge k\ge1\), if

\[
U_{k:n}\sim\operatorname{Beta}(k,n-k+1),\qquad
T_{k,n}=\frac nk U_{k:n},
\]

then

\[
\boxed{\mathbb E f(T_{k,n})\ge1.}
\tag{F1}
\]

In particular, the exact two-rank limiting optimizer is a feasible universal profile for every finite order kernel. The inequality is strict for every rank at least three. Part U transfers this feasible profile to the sharp global envelope bound.

Parts P and I, together with their exact certificates, prove the following inputs:

\[
0.3118665<\theta_*<0.3118667,\quad
a>17/24,\quad V>23/50,\quad
c>28/27,\quad c-1/27>1+1/1250,
\tag{F2}
\]

\[
f(t)\ge c(2-t)-(t-1)^2\qquad(t\ge0),
\tag{F3}
\]

and, for \(G_k\sim\operatorname{Gamma}(k,\mathrm{rate}\ k)\),

\[
\mathbb E f(G_1)=\mathbb E f(G_2)=1,\qquad
\mathbb E f(G_k)>1+1/1250\quad(k\ge3).
\tag{F4}
\]

The new certificate rechecks the coarse bounds in (F2) that it uses. For each \(k=3,\ldots,26\), it obtains the full rational interval for \(\mathbb E f(G_k)\) from the explicit incomplete-Gamma formula in Part I. It does not replace those exact lower endpoints by displayed rounded decimals.

## F.2. A quantitative transfer bound with a small constant

For \(0< t< n/k\), put \(\lambda=kt\). The order-statistic and Gamma distribution functions obey

\[
F_{k,n}(t)=\Pr\{\operatorname{Bin}(n,\lambda/n)\ge k\},
\qquad
F_k(t)=\Pr\{\operatorname{Poisson}(\lambda)\ge k\}.
\tag{F5}
\]

Two established binomial--Poisson inequalities apply here.

First, Anderson--Samuels [17], Corollary 2.3, states that for an integer \(j\ge0\),

\[
\Pr\{\operatorname{Bin}(n,\lambda/n)\le j\}
<
\Pr\{\operatorname{Poisson}(\lambda)\le j\}
\quad\text{if }0\le j<\lambda< n,\quad
n>\frac{j}{\lambda-j}.
\tag{F6}
\]

Equivalently, the condition is \(j<\lambda n/(n+1)\). This is the corollary comparing the finite binomial law with its Poisson limit. The condition for the neighboring-\(n\) comparison in their Theorem 2.3 is different and is not used here.

Taking \(j=k-1\), (F6) gives

\[
F_{k,n}(t)-F_k(t)>0
\quad\text{if }\quad
t>b_{k,n}:=\frac{k-1}{k}\left(1+\frac1n\right),
\quad t< n/k.
\tag{F7}
\]

For \(t\ge n/k\), the finite-sample distribution function is one, so its difference from the Gamma distribution function is nonnegative. Since \(n\ge k\),

\[
b_{k,n}\le \frac{k-1}{k}\left(1+\frac1k\right)
=1-\frac1{k^2}<1.
\tag{F8}
\]

Second, the Barbour--Hall [23, Theorem 1] total-variation inequality specializes to

\[
d_{\rm TV}(\operatorname{Bin}(n,p),\operatorname{Poisson}(np))
\le (1-e^{-np})p\le p.
\tag{F9}
\]

Hence (F5) gives

\[
|F_{k,n}(t)-F_k(t)|\le \frac{kt}{n}
\qquad(0\le t< n/k).
\tag{F10}
\]

The profile is nonnegative, absolutely continuous, decreasing, constant before \(a\), and tends to zero at infinity. Thus

\[
\mathbb E f(T)=\int_0^\infty[-f'(t)]F_T(t)\,dt
\]

for every nonnegative random variable \(T\), by Tonelli's theorem. Using (F7)--(F10), every negative contribution to the difference of the two expectations is confined to \(a< t<1\). Therefore

\[
\boxed{\mathbb E f(T_{k,n})
\ge\mathbb E f(G_k)-D\frac{k}{n},\qquad
D:=\int_a^1 t[-f'(t)]\,dt.}
\tag{F11}
\]

The single boundary point in the strict condition (F7) has zero contribution to this Lebesgue integral. No assertion of stochastic dominance on the whole positive half-line is needed.

The contact condition is \(\int_0^a y_{\theta_*}=ah\). Integration by parts consequently yields

\[
\begin{aligned}
D
&=\frac{\int_0^1 y_{\theta_*}(t)\,dt-y_{\theta_*}(1)}{V}\\
&=\frac{1-2\theta_*e^{-1}-7(1-\theta_*)e^{-2}}{V}.
\end{aligned}
\tag{F12}
\]

The rational interval calculation gives

\[
0.2527160678< D<0.2527172113<\frac{253}{1000}.
\tag{F13}
\]

Only the final exact rational inequality \(D<253/1000\) is used in the proof decisions.

## F.3. The analytic small-\(n\) and high-rank bounds

The elementary beta moments are

\[
\mathbb ET_{k,n}=\frac n{n+1},\qquad
\mathbb E(T_{k,n}-1)^2=
\frac{n^2/k-n+2}{(n+1)(n+2)}.
\tag{F14}
\]

For \(n\ge k\),

\[
\frac{n^2/k-n+2}{(n+1)(n+2)}\le\frac1k,
\]

because multiplying by the positive denominators reduces the assertion to
\(n(k+3)+2-2k\ge0\).

Integrating (F3) gives the exact lower bound

\[
\mathbb Ef(T_{k,n})\ge
c\left(2-\frac n{n+1}\right)
-\frac{n^2/k-n+2}{(n+1)(n+2)}.
\tag{F15}
\]

For \(k\ge27\), (F14) and (F2) immediately imply

\[
\mathbb Ef(T_{k,n})\ge c-\frac1k>1
\qquad\text{for every }n\ge k.
\tag{F16}
\]

For each smaller rank, the certificate also uses (F15) whenever its lower endpoint, computed with the exact certified lower bound for \(c\), exceeds one.

## F.4. Reduction of the middle ranks to 664 exact integrals

Let \(g_k>1\) be the rational lower endpoint certified for \(\mathbb E f(G_k)\). Define

\[
N_k=\left\lfloor\frac{(253/1000)k}{g_k-1}\right\rfloor+1.
\tag{F17}
\]

Then every integer \(n\ge N_k\) is covered by (F11), with a strict lower bound above one. Each integer \(k\le n< N_k\) is either covered by (F15), or is explicitly checked by the exact lower-step integral in Section F.6.

The complete partition for \(k=4,\ldots,26\) is:

| Rank \(k\) | All \(n\ge N_k\) covered by (F11) | Remaining \(n\) requiring the exact integral |
|---:|---:|:---|
| 4 | 86 | 11–85 |
| 5 | 77 | 14–76 |
| 6 | 75 | 17–74 |
| 7 | 76 | 21–75 |
| 8 | 79 | 25–78 |
| 9 | 82 | 30–81 |
| 10 | 86 | 35–85 |
| 11 | 90 | 41–89 |
| 12 | 94 | 48–93 |
| 13 | 99 | 56–98 |
| 14 | 104 | 65–103 |
| 15 | 109 | 75–108 |
| 16 | 114 | 88–113 |
| 17 | 119 | 103–118 |
| 18 | 125 | 122–124 |
| 19 | 130 | none |
| 20 | 136 | none |
| 21 | 141 | none |
| 22 | 147 | none |
| 23 | 152 | none |
| 24 | 158 | none |
| 25 | 164 | none |
| 26 | 170 | none |

All integers from \(k\) to just before the listed exact-integral interval are covered by (F15). In the rows with no exact integrals, (F15) covers every \(k\le n< N_k\). This is a partition of all admissible integer sample sizes, not a large finite scan interpreted as an unbounded-\(n\) argument.

The exact lower-step expectation for each of these 664 pairs is at least

\[
\frac{1017037}{1000000}>1.
\tag{F18}
\]

## F.5. The three small ranks, including the eight boundary cases

For \(k=1\) and \(0\le t\le n\),

\[
F_{1,n}(t)=1-(1-t/n)^n\ge1-e^{-t}=F_1(t),
\]

and the inequality persists beyond the finite support. Monotonicity of \(f\) and (F4) give (F1).

For \(k=2\), \(n=2\) has \(T_{2,2}\le1\), so \(f(T_{2,2})\ge c>1\). If \(n\ge3\), then

\[
b_{2,n}\le2/3< a.
\]

The CDF difference in the layer-cake integral is therefore nonnegative throughout the support of \(-f'\), and (F4) again proves (F1).

For \(k=3\) and \(n\ge16\),

\[
b_{3,n}\le\frac23\left(1+\frac1{16}\right)
=17/24< a.
\]

The same argument gives \(\mathbb Ef(T_{3,n})\ge\mathbb Ef(G_3)>1\).
For \(3\le n\le7\), the exact moment lower bound (F15) exceeds one. The eight remaining cases

\[
k=3,\qquad n=8,9,\ldots,15
\tag{F19}
\]

are included in the same exact integer integral certificate. Thus the complete computation has 672 finite pairs: 664 middle-rank pairs and these eight cases. No small-rank boundary cases are omitted.

## F.6. Why the finite certificate is an exact proof

Set \(m=128\), \(Q=10^9\), and \(t_j=j/m\) for \(j=1,\ldots,512\). The existing rational Taylor interval routine bounds \(f(t_j)\) from below. It uses the plateau interval when \(t_j\le a_{\rm lo}\), the tail formula when \(t_j\ge a_{\rm hi}\), and the minimum of the two lower endpoints if a point lies within the contact interval. Let

\[
\ell_j=\left\lfloor Q\,\underline f(t_j)\right\rfloor,
\qquad
g(t)=
\begin{cases}
\ell_j/Q,&(j-1)/m\le t< j/m,\ 1\le j\le512,\\
0,&t\ge4.
\end{cases}
\tag{F20}
\]

Because \(f\) is nonnegative and decreasing, \(0\le g(t)\le f(t)\) everywhere. Dropping the tail beyond four only decreases the lower bound; it creates no unbounded-tail approximation error requiring a separate estimate.

For each fixed \(n,k\), put \(B=nm\), \(A_j=kj\), and \(Z=B^n\). If \(A_j< B\), the distribution-function numerator is the integer

\[
C_j=Z-\sum_{i=0}^{k-1}{n\choose i}A_j^i(B-A_j)^{n-i}.
\tag{F21}
\]

If \(A_j\ge B\), take \(C_j=Z\), since the grid point lies beyond the support. Put \(C_0=0\). The exact lower-step expectation is

\[
\mathbb Eg(T_{k,n})
=\frac{\sum_{j=1}^{512}\ell_j(C_j-C_{j-1})}{QZ}.
\tag{F22}
\]

The algorithm checks \(0\le C_{j-1}\le C_j\le Z\) and then compares the integer numerator in (F22) directly against the positive integer denominator \(QZ\). Every proof decision uses integer or rational arithmetic. Decimal formatting in the JSON output is solely for readability.

The imported exponential enclosure uses positive Taylor sums and an explicit geometric upper bound for the omitted terms; division gives the negative exponential bounds. Its parameter interval and root brackets are checked before the grid is constructed. The finite certificate also re-evaluates all Gamma lower bounds and all coverage decisions. A floating numerical quadrature, optimization tolerance, or extrapolated monotonicity in \(n\) is never used.

The executable is [line_b_finite_rank_certificate.py](reproduction/line_b_finite_rank_certificate.py); its successful output is [line_b_finite_rank_certificate.json](reproduction/line_b_finite_rank_certificate.json). The script imports the exact pair and all-rank interval routines from the same directory. Together, Sections F.2–F.6 prove (F1) for every integer \(n\ge k\ge1\).



# Part U. Sharp transfer to arbitrary finite and countable task families

## U.1. A universal-profile theorem

Fix \(s>1\). Let \(f:[0,\infty)\to[0,\infty)\) be continuous,
nonincreasing, tend to zero at infinity, and satisfy
\(\int_0^\infty f(t)^s\,dt<\infty\). Suppose that for every pair of integers
\(n\ge k\ge1\),

\[
 \mathbb E f\!\left(\frac nk U_{k:n}\right)\ge1,
 \tag{U1}
\]

where \(U_{k:n}\sim\operatorname{Beta}(k,n-k+1)\).

Let \(J\) be any finite or countable family of tasks
\((n_j,k_j,g_j)\), with \(0\le g_j<\infty\), and put

\[
 r_j=k_j/n_j,\qquad
 H(u)=\sup\bigl(\{g_j:r_j\ge u\}\cup\{0\}\bigr),
 \qquad I_s=\int_0^1H(u)^s\,du.
\]

If \(I_s<\infty\), the nonnegative decreasing function

\[
 Q(u)=\sup_{j\in J}g_j f(u/r_j),\qquad0< u<1,
 \tag{U2}
\]

is the quantile of a feasible common population and obeys

\[
 \boxed{\int_0^1Q(u)^s\,du
 \le I_s\int_0^\infty f(t)^s\,dt.}
 \tag{U3}
\]

Consequently the global all-family constant satisfies
\(C_s\le\int_0^\infty f^s\).

If \(f\) is strictly decreasing on some terminal interval, the upper
bound in (U3) is strict whenever \(0< I_s<\infty\).

## U.2. Proof

Extend \(H\) by zero on \(u>1\). The countable supremum in (U2) is
measurable and nonincreasing. Let \(\nu\) be the positive
Lebesgue--Stieltjes measure associated with \(-f^s\); continuity and the
zero limit imply

\[
 \nu([t,\infty))=f(t)^s\qquad(t>0).
\]

For fixed \(u>0\) and a task \(j\), every \(t\ge u/r_j\) has
\(u/t\le r_j\), hence \(H(u/t)\ge g_j\). Therefore

\[
 g_j^s f(u/r_j)^s
 =g_j^s\nu([u/r_j,\infty))
 \le\int_0^\infty H(u/t)^s\,\nu(dt).
\]

Take the supremum over \(j\), then apply Tonelli to the nonnegative
integrand:

\[
\begin{aligned}
 \int_0^1Q(u)^s\,du
 &\le\int_0^\infty
       \left[\int_0^1H(u/t)^s\,du\right]\nu(dt)\\
 &=\int_0^\infty t
       \left[\int_0^{1/t}H(v)^s\,dv\right]\nu(dt)\\
 &\le I_s\int_0^\infty t\,\nu(dt)
  =I_s\int_0^\infty f(t)^s\,dt.
\end{aligned}
\]

The final equality follows from Tonelli again, integrating the tail
\(\nu([x,\infty))\). In particular, \(Q\) is finite almost everywhere.
Monotonicity then makes it finite at every positive argument after
choosing a standard one-sided representative: an infinite value at an
interior point would force an interval of infinite values and contradict
the finite integral. Such a decreasing measurable function is a
population quantile.

For each task, (U2) and (U1) give

\[
 \mathbb E Q(U_{k_j:n_j})
 \ge g_j\,\mathbb E f(U_{k_j:n_j}/r_j)
 \ge g_j.
\]

The beta representation is precisely the expected upper order
statistic of this one common population. Thus the law is feasible and
(U3) proves the asserted global upper bound. Zero targets cause no
exception; the zero envelope yields the zero law. No maximizer of the
supremum in (U2), interchange of suprema and expectations, compactness of
the task index set, or effective enumeration bound is needed. \(\square\)

For the strict assertion, choose \(\varepsilon>0\) with
\(\int_\varepsilon^1H(v)^s\,dv>0\); such a choice exists because
\(I_s>0\). For all \(t>1/\varepsilon\), the inner integral
\(\int_0^{1/t}H(v)^s\,dv\) is strictly less than \(I_s\), by a fixed
positive amount. Strict decrease of \(f\) on a terminal interval makes
\(\nu\) give positive mass to a bounded interval contained in that
tail. The corresponding Tonelli upper bound is therefore strictly
smaller than \(I_s\int f^s\). Thus no fixed family with finite positive
envelope budget attains a universal sharp constant certified by such
a profile; sparse families may still approach the supremum.


## U.3. The exact global second-moment constant

Theorem F proves (U1) for the exact \(f_*\) from Part P. Its squared
norm is \(R_*\), and it is continuous, decreasing, with a strictly
decreasing exponential tail. Therefore (U3) and its strict form give

\[
 \mu_2^*(J)\le\int_0^1Q_J^2< R_*I_2(J)
 \quad\text{for every }0< I_2(J)<\infty.
 \tag{U4}
\]

In particular \(C_2\le R_*\). The finite two-task ratios in (P17)
converge to \(R_*\), giving the reverse inequality. We have proved

\[
 \boxed{C_2=R_*=1/V_{\theta_*}\in(2.130108,2.130109).}
 \tag{U5}
\]

This supremum over every finite and countable family is not attained
by any one admissible family. The sparse two-task sequence establishes
sharpness. Part S identifies the strictly smaller supremum over all
single tasks, so \(C_2>B_2^{(1)}\).

The construction uses a maximum of rescaled copies of one common
profile. The elementary Stieltjes estimate is a transfer device; no
novel general integration or positive-operator principle is claimed.
The decisive problem-specific assertion is the universal calibration
of the two-rank optimizer for every finite beta kernel. The earlier
fixed-family projection formulas alone do not establish this assertion
or the all-family sharp constant.



# Part M. The exact global constant on an open moment interval

## M.1. Definitions and statement

For a finite or countable family \(J=\{(n_j,k_j,g_j)\}\) with integers \(1\le k_j\le n_j\) and finite nonnegative targets \(g_j\), set

\[
 r_j=k_j/n_j,\qquad
 H(u)=\sup\bigl(\{g_j:r_j\ge u\}\cup\{0\}\bigr),\qquad
 I_s(J)=\int_0^1H(u)^s\,du.
\]

Let \(\mu_s^*(J)\) be the least \(s\)-th population moment of one nonnegative iid law whose expected upper order statistics meet every target. Define

\[
 C_s=\sup_{0< I_s(J)<\infty}\frac{\mu_s^*(J)}{I_s(J)}.
\tag{M1}
\]

Let

\[
 w_1(t)=e^{-t},\qquad w_2(t)=4te^{-2t},\qquad
 y_\theta=\theta w_1+(1-\theta)w_2.
\]

For \(\theta\) near the established \(\theta_*=0.31186657\ldots\), let \(a_\theta\) be the unique positive contact root

\[
 1=\theta(1+a)e^{-a}
 +(1-\theta)(1+2a+4a^2)e^{-2a},
\tag{M2}
\]

and let \(p_\theta\) equal \(y_\theta(a_\theta)\) below \(a_\theta\), and \(y_\theta\) afterwards. The contact point depends on \(\theta\), not on the moment order.

**Theorem M.** There exists an open interval \((2-\varepsilon,2+\varepsilon)\subset(1,\infty)\), with \(\varepsilon>0\), on which there is a unique local continuously differentiable branch \(\theta_s\) through \(\theta_2=\theta_*\) satisfying

\[
 A_s:=\int_0^\infty w_1p_{\theta_s}^{1/(s-1)}
 =\int_0^\infty w_2p_{\theta_s}^{1/(s-1)}=:B_s.
\tag{M3}
\]

Writing \(q=s/(s-1)\), put

\[
 Z_s=A_s=B_s=\int_0^\infty p_{\theta_s}^{q},\qquad
 f_s=\frac{p_{\theta_s}^{q-1}}{Z_s},\qquad
 R_s=Z_s^{1-s}.
\tag{M4}
\]

Then

\[
 \boxed{C_s=R_s\qquad(2-\varepsilon< s<2+\varepsilon).}
\tag{M5}
\]

The exact lower bound is approached by the same finite two-task families \((N,1,1),(2N,2,1)\). Moreover, \(f_s\) is the unique minimum-\(L^s\)-cost profile for the two limiting Gamma kernels, and is feasible simultaneously for **every** finite normalized beta order kernel. The interval width is asserted to exist; no unproved numerical width is reported.

Thus this is persistence of the exact all-task extremal constant, not merely persistence of a strict two-task versus singleton separation.

## M.2. Precise base input at order two

The proof uses the following already derived order-two facts.

1. The equal-target pair has a unique optimizer \(f_2=p_{\theta_*}/V\), with contact \(a_*>0.7\), \(\theta_*>0.3\), and \(V>0.46\).
2. For \(T_{n,k}=(n/k)U_{k:n}\),
   \[
    \mathbb E f_2(T_{n,k})\ge1
    \quad(1\le k\le n).
   \]
   At each rank \(k=3,\ldots,26\), the inequality is strict for every finite \(n\ge k\). This is the finite-beta theorem proved in Part F.
3. For normalized Gamma variables \(T_k\sim\operatorname{Gamma}(k,\mathrm{rate}\ k)\), the first two expectations equal one and all ranks \(k\ge3\) have a uniform strict excess greater than \(1/1250\).
4. With \(\gamma_2=f_2(1)\), \(d_2=f_2'(1)=-\gamma_2\), and plateau height \(H_2\),
   \[
    \gamma_2>28/27,\qquad H_2>\gamma_2+d_2^2/4.
   \]
   The analytic continuation of the tail profile to \([0.7,\infty)\) has second derivative bounded below by \(-42/23>-2\).
5. The beta--Poisson CDF comparison used for rank two is valid: for a binomial parameter \(x/n\in[0,1]\),
   \[
    \Pr\{\operatorname{Bin}(n,x/n)\ge k\}
    \ge\Pr\{\operatorname{Pois}(x)\ge k\}
    \quad\text{when }x>(k-1)(1+1/n).
   \]
   This is the Anderson--Samuels comparison with its exact parameter condition, as sourced in the main proof.

The neighborhood conclusion below uses the uniform analytic and finite proofs in Parts I and F.

## M.3. The calibrated branch: a nondegenerate implicit equation

Let \(d=w_1-w_2\), \(\rho=q-1=1/(s-1)\), and define

\[
 F(\theta,s)=\int_0^\infty d(t)p_\theta(t)^\rho\,dt.
\]

The contact root is continuously differentiable near \(\theta_*\). Indeed the derivative with respect to the contact coordinate of \(t y_\theta(t)-Y_\theta(t)\) is \(t y_\theta'(t)<0\) at the root. If \(L_a\) averages a function over \((0,a)\) and is the identity afterwards, differentiation of the contact relation gives

\[
 \partial_\theta p_\theta=L_{a_\theta}d
\tag{M6}
\]

as an \(L^r\) derivative for each finite relevant exponent. There is no boundary delta contribution because the two pieces of \(p_\theta\) agree at the contact point.

The functions \(F\) and its first partial derivatives are continuous near \((\theta_*,2)\). On a fixed compact interval this follows from the smooth contact relation and matching boundary values. On the tail, \(\theta\) is bounded away from zero and \(p_\theta\) is comparable to \(e^{-t}\); its powers, parameter derivatives and logarithmic factors admit uniform integrable exponential bounds.

Because \(p_\theta\) is constant on \((0,a_\theta)\), (M6) yields

\[
\begin{aligned}
 \partial_\theta F(\theta,s)
 &=\rho\int_0^\infty d\,p_\theta^{\rho-1}L_{a_\theta}d\\
 &=\rho\int_0^\infty p_\theta^{\rho-1}
          (L_{a_\theta}d)^2>0.
\end{aligned}
\tag{M7}
\]

The last inequality is strict because the two exponential kernels remain linearly independent on every tail interval. This weighted identity is essential; strict convexity of a general projection norm is not assumed.

At \((\theta_*,2)\), \(F=0\). The implicit function theorem therefore supplies the local branch \(\theta_s\). Shrinking its neighborhood if necessary keeps \(0<\theta_s<4/5\), \(0.7< a_{\theta_s}<1\), and all quantities in (M4) strictly positive.

## M.4. Exact limiting two-task optimum for each nearby moment order

The primitive of \(p_\theta\) majorizes that of \(y_\theta\), and they agree at the contact point and on the subsequent tail. Hence for every nonnegative decreasing function \(f\),

\[
 \langle f,y_\theta\rangle\le\langle f,p_\theta\rangle.
\tag{M8}
\]

Also \(p_\theta^{q-1}\) is decreasing and constant on the plateau. Thus its integral against \(p_\theta-y_\theta\) vanishes, giving

\[
 \int p_\theta^q
 =\theta\int w_1p_\theta^{q-1}
 +(1-\theta)\int w_2p_\theta^{q-1}.
\]

At the calibrated branch, this is the identity \(Z_s=A_s=B_s\) in (M4). Therefore \(f_s\) meets both limiting constraints exactly and has

\[
 \|f_s\|_s^s=Z_s^{-s}\int p_{\theta_s}^{q}
            =Z_s^{1-s}=R_s.
\]

Conversely, every decreasing nonnegative \(f\) meeting both constraints satisfies, by (M8) and Hölder,

\[
 1\le\langle f,y_{\theta_s}\rangle
   \le\langle f,p_{\theta_s}\rangle
   \le\|f\|_s Z_s^{1/q}.
\]

Its cost is at least \(R_s\). Equality in Hölder requires precisely the normalized power profile \(f_s\), proving uniqueness.

## M.5. Uniform feasibility over every finite beta order kernel

This is where a pointwise-in-\((n,k)\) continuity argument would be insufficient. We split the unbounded index set into three controlled parts.

### M.5.1 Ranks one and two

For rank one, the scaled minimum \(nU_{1:n}\) is stochastically no larger than a unit-rate exponential: its survival is \((1-t/n)^n\le e^{-t}\) on its support. Since \(f_s\) is decreasing and the Gamma rank-one expectation is exactly one, all rank-one beta expectations are at least one.

For rank two and \(n\ge3\), the beta--Poisson comparison in Section M.2 applies after

\[
 t\ge\frac12(1+1/n)\le\frac23.
\]

But \(f_s\) is constant until \(a_{\theta_s}>0.7>2/3\). The layer-cake/CDF expression for its expectation only uses later CDF values, where the beta CDF is at least the Gamma rank-two CDF. Thus every such expectation is at least one. For \(n=k=2\), the normalized variable lies in \([0,1]\), and its expectation of \(f_s\) is at least \(f_s(1)>1\).

### M.5.2 All ranks at least 27

Write

\[
 \gamma_s=f_s(1),\qquad d_s=f_s'(1)=-\rho \gamma_s,
 \qquad H_s=\text{plateau height of }f_s.
\]

After shrinking the moment interval, continuity preserves

\[
 \gamma_s>28/27,\quad d_s<0,\quad
 H_s>\gamma_s+d_s^2/4.
\tag{M9}
\]

It also preserves a uniform lower bound \(f_s''>-2\) on the smooth tail. For completeness, this is uniform on the unbounded tail: on every fixed interval \([0.7,T]\), the tail formula and its first two derivatives vary continuously with the parameters. Beyond \(T\), these derivatives tend uniformly to zero because \(\rho\) stays bounded away from zero, \(\theta_s\) stays bounded away from zero, and the formulas have uniform exponential decay. At the base point the whole tail has the strict lower bound \(-42/23\), leaving a positive margin to \(-2\).

The plateau inequality in (M9) and tail semiconvexity therefore give, for every \(t\ge0\),

\[
 f_s(t)\ge \gamma_s+d_s(t-1)-(t-1)^2.
\tag{M10}
\]

For \(T_{n,k}=(n/k)U_{k:n}\), exact beta moments give

\[
 \mathbb ET_{n,k}=\frac n{n+1}\le1,
 \qquad
 \mathbb E(T_{n,k}-1)^2
 =\frac{n(n/k-1)+2}{(n+1)(n+2)}\le\frac1k.
\]

Since \(d_s<0\), (M10) implies

\[
 \mathbb E f_s(T_{n,k})\ge \gamma_s-1/k>1
 \qquad(k\ge27).
\tag{M11}
\]

The same conclusion holds for normalized Gamma ranks at least 27. The interval can be chosen smaller so that the high-rank strict excess has a common positive lower bound.

### M.5.3 The 24 remaining ranks, uniformly over all sample sizes

Fix \(k\in\{3,\ldots,26\}\). The base theorem gives

\[
 \mathbb E f_2(T_{n,k})>1\quad\text{for every finite }n\ge k,
\]

and the beta-to-Gamma limit gives

\[
 \mathbb E f_2(T_{n,k})
 \longrightarrow\mathbb E f_2(T_k)>1+1/1250.
\]

Consequently

\[
 \eta_k:=\inf_{n\ge k}
  [\mathbb E f_2(T_{n,k})-1]>0.
\tag{M12}
\]

Indeed the tail of the sequence is bounded away from one by its positive limit, while the remaining finite prefix consists entirely of strict inequalities. Taking the minimum over the 24 ranks gives \(\eta>0\).

The profiles satisfy

\[
 \sup_{t\ge0}|f_s(t)-f_2(t)|\longrightarrow0
 \quad(s\to2).
\tag{M13}
\]

On compact sets this follows from the jointly continuous plateau/tail formula with matching boundary values; a common decaying exponential envelope handles the infinite tail. Thus, after another finite shrinking of the moment interval,

\[
 \mathbb E f_s(T_{n,k})\ge
 \mathbb E f_2(T_{n,k})-\|f_s-f_2\|_\infty
 >1+\eta/2
\]

for **every** \(n\ge k\) and every \(k=3,\ldots,26\). This uses one uniform neighborhood, not a countable intersection of potentially shrinking neighborhoods.

Sections M.5.1--M.5.3 prove the required all-beta calibration throughout an actual open moment interval.

## M.6. From the calibrated profile to the sharp all-task upper bound

Extend the envelope \(H\) by zero above one. For a countable task family, define one common decreasing quantile

\[
 Q(u)=\sup_{j\in J}g_j f_s(u/r_j),\qquad0< u<1.
\tag{M14}
\]

It is measurable as a countable supremum. The calibrated beta inequality shows that it meets every task:

\[
 \mathbb E Q(U_{k_j:n_j})
 \ge g_j\mathbb E f_s((n_j/k_j)U_{k_j:n_j})\ge g_j.
\]

For the moment bound, let \(\nu\) be the positive Stieltjes measure \(-d(f_s^s)\). The profile is continuous, decreasing and tends to zero. For each task \(j\), put \(t_0=u/r_j\). For \(t\ge t_0\), monotonicity gives \(H(u/t)\ge H(r_j)\ge g_j\). Hence

\[
 \int_0^\infty H(u/t)^s\,\nu(dt)
 \ge g_j^s\nu([t_0,\infty))
 =g_j^s f_s(t_0)^s.
\]

Taking the supremum over tasks proves

\[
 Q(u)^s\le\int_0^\infty H(u/t)^s\,\nu(dt).
\]

Tonelli and the zero extension of \(H\) then yield

\[
\begin{aligned}
 \int_0^1Q(u)^s\,du
 &\le\int_0^\infty
     t\int_0^{1/t}H(v)^s\,dv\,\nu(dt)\\
 &\le I_s(J)\int_0^\infty t\,\nu(dt)
 =I_s(J)\int_0^\infty f_s(t)^s\,dt
 =R_s I_s(J).
\end{aligned}
\tag{M15}
\]

The Stieltjes identity follows directly by Tonelli, or integration by parts with the bounded initial profile and exponential tail. This elementary maximum-of-dilations estimate is the transfer tool; it is not presented as a new general positive-operator principle. Equation (M15) proves \(C_s\le R_s\) for arbitrary finite or countable task families.

## M.7. Sharpness from finite two-task families

For \(J_N^{(2)}=\{(N,1,1),(2N,2,1)\}\), the envelope moment is \(1/N\). The rescaled beta kernels converge in \(L^q\) to \(w_1,w_2\), for every fixed nearby \(s\). Define the decreasing-cone functional norm

\[
 S_s(y)=\sup_{f\ge0\text{ decreasing},\ \|f\|_s\le1}\langle f,y\rangle.
\]

Hölder gives \(|S_s(y)-S_s(z)|\le\|y-z\|_q\). For \(y_{s,N}=\theta_s w_{1,N}+(1-\theta_s)w_{2,N}\), every finite feasible rescaled quantile has cost at least \(S_s(y_{s,N})^{-s}\). At the limit,

\[
 S_s(y_{\theta_s})=\|p_{\theta_s}\|_q=Z_s^{1/q},
\]

where equality follows from the calibrated power profile. Therefore

\[
 \liminf_{N\to\infty}
 \frac{\mu_s^*(J_N^{(2)})}{I_s(J_N^{(2)})}
 \ge Z_s^{-s/q}=Z_s^{1-s}=R_s.
\]

Together with the all-task upper bound, this proves (M5) and shows that the finite two-task ratios converge to \(R_s\).



# Part R. Stability in the moment order and target ratio

## R.1. Statement

For \(s>1\), write \(p=s/(s-1)\) and let \(B_s^{(1)}\) be the supremum, over all
single tasks \((n,k,g)\), of minimum population s-th moment divided by
\(g^s k/n\). Let \(a\) solve \(e^a=1+a+a^2\), and put

\[
 v_2(x)=a e^{-a}\mathbf1_{(0,a]}(x)
          +xe^{-x}\mathbf1_{(a,\infty)}(x),
 \qquad b(s)=\frac12\left(\int_0^\infty v_2(x)^p\,dx\right)^{1-s}.
\]

There is an open interval I containing 2 such that, for all s in I,

\[
 B_s^{(1)}=b(s),
\]

and the two finite tasks \((1000,1,1)\) and \((2000,2,1)\) have normalized
joint minimum s-th moment strictly larger than \(B_s^{(1)}\). More strongly,
there is an open neighborhood U of \((2,1)\) in the \((s,\rho)\) plane such
that the same strict comparison holds for target expectations \(1,\rho\),
where the joint denominator is \(\max(1,\rho)^s/1000\).

## R.2. Proof

The rank-two monotone-density majorant v2 has the same contact point for
every \(p>1\). Its primitive dominates the original Gamma(2,1) primitive
and agrees after a. The decreasing test \(v_2^{p-1}\) is constant before a;
therefore its pairing with the original gamma density equals its
pairing with v2. Hölder's inequality is attained and gives the optimum
\(b(s)\). The binomial-to-Poisson comparison applies to this same flat
region, so every finite rank-two task has ratio at most b(s).
The scaled beta densities converge in \(L^p\) for each fixed p>1; stability
of the functional norm proves that b(s) is the supremum within rank
two.

Rank one has supremum \(p^{s-1}\). Use the fixed rank-three trial quantile
q3 of Part S, with
\(A_3=\int q_3f_3>0\); its ratios are uniformly at most

\[
 u_3(s)=\frac{\int q_3(x)^s\,dx}{3A_3^s}.
\]

For every rank at least four, the fixed step construction gives the
uniform bound

\[
 u_4(s)=\frac{8/5}{D^s},\qquad
 D=\Pr\{\operatorname{Gamma}(4,1)\le32/5\}.
\]

At s=2 the exact certificates give
\(\max\{2,u_3(2),u_4(2)\}<2.1< b(2)\). All four functions are continuous near
2: exponential tails provide a common integrable majorant for the
displayed power integrals. Hence the same strict ordering holds on
some open interval I0 containing 2. This handles all infinitely many
n and k with just three uniform competitor bounds, and proves the
claimed exact single-task formula on I0.

Let G be the fixed rational decreasing majorant on \((0,1000)\) from
Part D, and let \(\alpha=3/10\). Every feasible common
quantile in the rescaled coordinate obeys

\[
 \alpha+(1-\alpha)\rho\le\int f y\le\int fG
 \le\left(\int f^s\right)^{1/s}
       \left(\int G^p\right)^{1/p}.
\]

Consequently its ratio to the target-envelope budget is at least

\[
 \ell(s,\rho)=
 \frac{\{\alpha+(1-\alpha)\rho\}^s}
 {\max(1,\rho)^s\left(\int_0^{1000}G^p\right)^{s-1}}.
\]

This is continuous near \((2,1)\) because G is bounded on a finite
interval. The finite certificate proves
\(\ell(2,1)>2.1287>b(2)\). Therefore the strict inequality persists on an
open neighborhood U contained in \(I_0\times(0,\infty)\). Feasible
populations exist (a sufficiently large constant works), so this is a
finite positive optimization problem throughout U. The assertions
follow.

No explicit numerical width of I or U is asserted. In particular,
this theorem is not a classification for all s>1 or all target ratios.


# Part B. Joint calibration and sequential detectability

## B.1. Model and the sharp expectation calibration

For a nonnegative iid population \(F\), let \(q:(0,1)\to[0,\infty)\) be its decreasing quantile. Write

\[
\mathcal C=\{q\in L^2(0,1):q\ge0\text{ and }q\text{ is nonincreasing a.e.}\}.
\]

For the \(k\)-th largest observation \(Y_{n,k}=X_{n-k+1:n}\), put

\[
w_{n,k}(u)=\frac{n!}{(k-1)!(n-k)!}u^{k-1}(1-u)^{n-k},
\qquad \mathbb E_FY_{n,k}=\langle q,w_{n,k}\rangle.
\]

For a nonnegative \(h\in L^2\), define the decreasing-cone support norm

\[
S(h)=\sup_{q\in\mathcal C,\ \|q\|_2\le1}\langle q,h\rangle.
\]

The null hypothesis throughout is

\[
H_0(v)=\{F\text{ on }[0,\infty):\mathbb E_F X^2\le v\},\qquad v>0.
\]

Given finitely many order statistics \(Y_j\) with correct iid marginals, their samples may overlap. For deterministic \(a_j\ge0\), not all zero, the statistic

\[
E_a=\frac{\sum_j a_jY_j}{\sqrt v\,S(\sum_j a_jw_j)}                         \tag{B1}
\]

is an e-variable for \(H_0(v)\): it is nonnegative and its expectation is at most one for every null law. Moreover, the denominator is sharp within statistics proportional to the indicated numerator.

**Proof.** Each expectation is a quantile functional, regardless of within-block overlap. Thus the numerator has expectation \(\langle q,\sum_j a_jw_j\rangle\le\sqrt v S(\sum_j a_jw_j)\). The definition of \(S\) gives laws with expectations arbitrarily close to the bound; bounded fixed order-statistic kernels make the support functional continuous. This proves both statements. No independence among the \(Y_j\) is used. \(\square\)

The usual individually sharp e-variable is \(E_j=Y_j/(\sqrt vS(w_j))\). Convexly combining these individually calibrated variables is always valid, but uses the potentially larger normalization \(\sqrt v\sum_j a_jS(w_j)\). General convex geometry explains this inequality. The result below supplies a fully explicit iid example where the difference changes eventual detectability for all predictable mixtures of the two individual bets.

## B.2. An exact six-observation construction

On each block of six fresh iid observations define

\[
Y_1=\max(X_1,X_2,X_3),\qquad Y_2=X_{5:6}.
\]

Their kernels are

\[
w_1(u)=3(1-u)^2,\qquad w_2(u)=30u(1-u)^4.                 \tag{B2}
\]

Both tasks have relative rank \(1/3\). Put

\[
h=\frac{w_1+27w_2}{28},\qquad
p(u)=\begin{cases}41/21,&0< u\le1/3,\\h(u),&1/3< u<1.\end{cases}
\]

Then

\[
S(h)^2=\|p\|_2^2=J:=\frac{859939}{509355}.                \tag{B3}
\]

**Proof of the exact support norm.** Direct integration gives \(h(1/3)=41/21\) and

\[
\frac{41}{21}x-\int_0^x h(u)\,du
=\frac{x(3x-1)^2}{84}\bigl(155-276x+186x^2-45x^3\bigr)\ge0
\quad(0\le x\le1/3).                                      \tag{B4}
\]

For example, the factor in parentheses is at least
\(155-92-45/27=184/3>0\) on this interval. At \(x=1/3\) the difference is zero. The function \(h\) is decreasing on \([1/3,1]\): both \(w_1'\) and \(w_2'=30(1-u)^3(1-5u)\) are nonpositive there. Hence \(p\in\mathcal C\), its cumulative integral dominates that of \(h\), and their total integrals are equal. Layer cake on any nonnegative decreasing \(q\) gives

\[
\langle q,h\rangle\le\langle q,p\rangle\le\|q\|_2\|p\|_2.
\]

Because \(p\) is constant where it differs from \(h\) and the corresponding integrals agree, \(\langle p,h\rangle=\|p\|_2^2\). Therefore equality is attained at \(q=p/\|p\|_2\). Polynomial integration gives (B3). \(\square\)

The single-task minimal second moments for the targets \(\mathbb EY_j\ge1\) are \(v_j=1/S(w_j)^2\). The first is

\[
v_1=5/9.
\]

For the second define a decreasing trial function

\[
p_2(u)=\begin{cases}160/81,&0< u\le1/3,\\w_2(u),&1/3< u<1.\end{cases}
\]

Exact integration gives

\[
\langle p_2,w_2\rangle=\frac{1108960}{649539},\qquad
\|p_2\|_2^2=\frac{373760}{216513},
\]

so \(p_2/\langle p_2,w_2\rangle\) proves

\[
v_2\le V_2:=\frac{142249041}{240193805}.
\]

Any common \(q\) satisfying both expectation targets has \(\langle q,h\rangle\ge1\), and consequently \(\|q\|_2^2\ge1/J\). Thus

\[
\max(v_1,v_2)\le V_2
< v:=\frac{14807}{25000}
<\frac1J\le v_{12},                                      \tag{B5}
\]

where \(v_{12}\) is the common-population optimum. The two strict rational gaps are

\[
v-V_2=\frac{64729127}{1200969025000}>0,\qquad
\frac1J-v=\frac{758227}{21498475000}>0.
\]

This example does not exceed the supremum over *all possible* single-task designs. It separates this specified finite pair from each of its individual tasks. The strict single-task comparison is supplied by Parts S and D using a different finite witness; Parts F and U determine the global constant.

## B.3. One explicit bounded alternative law

Let \(F_\star\) be the law of \(q_\star(U)\), \(U\sim\mathrm{Unif}(0,1)\), where

\[
q_\star(u)=c p(u)+d w_1(u),\quad
c=\frac{3536379}{6080423},\quad d=\frac{613312}{54723807}.   \tag{B6}
\]

Both coefficients are positive; the law is nonnegative and bounded, with a decreasing quantile. It is not an unspecified optimizer. Polynomial integration verifies

\[
\langle q_\star,w_1\rangle=\langle q_\star,w_2\rangle=1,
\qquad
\mathbb E_{F_\star}X^2
=\frac{987033037024237}{1663719473651805}>v.                \tag{B7}
\]

For an explicit hand check of the two equalities, the required inner products are

\[
\langle p,w_1\rangle=\frac{33433}{19845},\qquad
\langle p,w_2\rangle=\frac{1990301}{1178793},\qquad
\langle w_1,w_1\rangle=\frac95,\qquad
\langle w_1,w_2\rangle=\frac{45}{28}.
\]

Substituting \(c,d\) from (B6) into the two corresponding linear combinations gives one in both cases. Expanding
\(\|cp+dw_1\|_2^2=c^2J+2cd\langle p,w_1\rangle+d^2(9/5)\)
gives the second-moment fraction in (B7).

For independent blocks drawn from this one fixed population, the two individually sharp variables have

\[
\mathbb E_\star E_j=\frac{1}{\sqrt v S(w_j)}
=\sqrt{v_j/v}<1.                                         \tag{B8}
\]

In contrast, the jointly calibrated variable

\[
E=\frac{Y_1+27Y_2}{28\sqrt{vJ}}
\]

has

\[
\mathbb E_\star E=(vJ)^{-1/2}>1,\qquad
vJ=\frac{12733116773}{12733875000}<1.                      \tag{B9}
\]

The expectation advantage here is small, about \(2.98\cdot10^{-5}\). The theorem below is a qualitative consistency separation, not a claim of practically efficient sample complexity for this small certificate.

## B.4. A separation for every predictable mixture of the individual bets

Write \(\mathcal F_t\) for the observations and external randomization through block \(t\). In every block use the same two designs (B2). For arbitrary \(\mathcal F_{t-1}\)-measurable \(\beta_t,\rho_t\in[0,1]\), define

\[
K_0=1,\qquad
K_t=K_{t-1}\left(1-\beta_t+
\beta_t\bigl[\rho_t E_{1,t}+(1-\rho_t)E_{2,t}\bigr]\right). \tag{B10}
\]

The strategy may select its weights using all past raw observations, not merely past e-values. It may also use independent auxiliary randomization. The next block is always fresh and iid from the fixed population. These are the **single-coordinate moment-calibrated multiplicative e-processes** considered here.

**Theorem B1 (failure of all adaptive individual mixtures).** Under both every law in \(H_0(v)\) and the fixed alternative \(F_\star\), \(K_t\) is a nonnegative supermartingale. In particular, for every \(0<\alpha<1\),

\[
\Pr_\star\{\sup_{t\ge0}K_t\ge1/\alpha\}\le\alpha.         \tag{B11}
\]

Thus none of these procedures is consistent against \(F_\star\) at a fixed significance threshold. The statement also holds for fixed convex portfolios of these processes. Reallocating current wealth predictably among these two bets and cash, with nonnegative fractions summing to one, is already of the form (B10).

**Proof.** The two e-variables are null-valid by (B1). Under the alternative, (B8) gives conditional expectation at most one because the next block is independent of \(\mathcal F_{t-1}\). A predictable convex combination and the predictable bet fraction preserve this inequality. Iteration proves the supermartingale assertion. For completeness, stop at the first crossing of \(1/\alpha\), truncated at a deterministic \(T\). The expectation of the stopped capital is at most one and at least \(\alpha^{-1}\Pr(\tau\le T)\). Hence \(\Pr(\tau\le T)\le\alpha\), and monotone convergence of the events proves (B11). \(\square\)

This theorem is about the fixed two-design betting class (B10). A different order-statistic design, a nonlinear use of the raw data, or the ordinary statistic \(X^2/v\) is outside that class. In particular, the alternative is not statistically indistinguishable from the null, and no such claim is made.

## B.5. Joint calibration is anytime-valid and strongly consistent

Let

\[
\delta_0=\frac{1-vJ}{2}
=\frac{758227}{25467750000},\qquad
\lambda=\delta_0/4.
\]

Set

\[
L_0=1,\qquad L_t=\prod_{i=1}^t\{1+\lambda(E_i-1)\}.      \tag{B12}
\]

**Theorem B2 (consistent joint test).** The process \(L_t\) is a nonnegative supermartingale under every null law, so crossing \(1/\alpha\) is an anytime level-\(\alpha\) test. Under the single bounded law \(F_\star\),

\[
\lim_{t\to\infty}\frac1t\log L_t
=\mathbb E_\star\log\{1+\lambda(E-1)\}
\ge\delta_0^2/8>0 \quad\text{a.s.}                       \tag{B13}
\]

Consequently the threshold is crossed almost surely in finite time.

**Proof.** Null validity follows from (B1) by conditional expectation. Under \(F_\star\), the quantile is bounded above by \(c(41/21)+3d<6/5\). Since both order statistics are bounded by this same number and \(vJ>9/25\), we have \(0\le E<2\), hence \(|E-1|\le1\). Convexity of \(x\mapsto x^{-1/2}\) at one and (B9) give \(\mathbb E_\star(E-1)\ge\delta_0\). For \(|z|\le1\) and \(0\le\lambda\le1/2\), Taylor's formula gives

\[
\log(1+\lambda z)\ge\lambda z-2\lambda^2 z^2.
\]

Take expectations and substitute \(\lambda=\delta_0/4\) to obtain
\(\mathbb E_\star\log(1+\lambda(E-1))\ge\delta_0^2/8\).
The log increments are iid and bounded, so the ordinary strong law proves (B13). \(\square\)

## B.6. What is new here and what is inherited

The quantile linearization and cone support optimization are classical. So are e-variables, convex merging, predictable multiplication, supermartingale threshold validity, and consistency from positive logarithmic growth. The claimed mathematical addition of this part is the explicit common-iid-law, finite two-design incompatibility certificate (B2)–(B9), and its resulting separation (B11)–(B13) for the precisely defined adaptive class (B10). The result does not contradict arbitrary-e-value merging theorems: the joint calibration uses the additional common-population restriction, which unrestricted merging does not know.

The mean advantage in this particular rational construction is about \(2.98\times10^{-5}\). The conclusion is qualitative consistency for the explicitly defined class, with no claim of efficient practical sample size. The established e-value and martingale framework is described in [18,20].


Fan, Jiao and Wang [21, Section 4.1 and Proposition 1] construct predictable products of the form \(\prod_t(1-\lambda_t+\lambda_tE_t)\), apply Ville's inequality, and characterize iid consistency of their empirical-growth betting method through \(\mathbb E_Q E_1>1\). Larsson, Ramdas and Ruf [22, Theorem 3.1 and Corollary 3.3] characterize e-variables for finitely generated constraint hypotheses via conic combinations of the constraints, while their Section 10 explicitly distinguishes this theory from a characterization of all e-variables under an iid n-sample law. Accordingly, Part B claims the explicit common-iid EOS geometry and the separation within the stated strategy class. The general e-variable, predictable-product, Ville and positive-growth mechanisms are established tools.

# 2. General design results and their relation to earlier work

Two inverse questions use the same population across many sample sizes. The first prescribes lower expectations of selected order statistics. The second prescribes lower expected losses from deleting the largest observations from the empirical mean. The latter quantity has denominator $n$, even after $k$ observations are deleted. We distinguish this discarded contribution from a trimmed mean renormalized by $n-k$.

For a decreasing quantile $Q$ on $(0,1)$, an expected upper order statistic is a beta-density functional. A trimming loss is instead a decreasing beta-survival functional. That difference permits an exact comparison of all positive mixtures of trimming kernels with one Gamma dilation kernel. The comparison survives optimization over every finite set of multipliers and then passage to countably many constraints. The resulting constant is independent of the number, arrangement, and repeated values of the task coordinates.

The principal trimming statement is Theorem T4. For targets $(n_j,k_j,b_j)$, let $M_s$ be the smallest population $s$th moment under all trimming-loss constraints, and let $E_s$ be the smallest moment under the deterministic tail-integral constraints at $r_j=k_j/n_j$. Then, for every $s>1$ and $m\ge1$,

$$
\sup_{\substack{J\text{ finite or countable},\ k_j\ge m\\0< E_s<\infty}}
\frac{M_s}{E_s}
=\left[\int_0^\infty
  \left(e^{-mt}\sum_{h=0}^{m-1}\frac{(mt)^h}{h!}\right)^{s/(s-1)}dt
  \right]^{-(s-1)}.
$$

The proof separates the classical positive-operator mechanism from the problem-specific extremal transfer. A normalized beta threshold is below the normalized Gamma threshold in convex order. Integrated survival order compares the positive beta mixtures with the Gamma mixtures. An initial-interval lower-bound argument on the decreasing cone, of the type studied by Bennett [10], yields the precise power-norm factor. Exact inverse-design duality and a sparse beta-to-Gamma limit complete the all-task theorem. The initial-interval reduction itself is not a new general operator principle.

The profile construction uses the classical relation between integrated quantiles and increasing convex order [9]. Its explicit countable sparse envelope retains the zero-endpoint condition that is lost if one merely records a finite mean bound. The auxiliary finite-sample kernel constant $1-e^{-m}m^m/m!$ is the known uniform-matroid correlation-gap constant; we use the verified comparison literature [11] and provide an elementary proof. Neither of these established tools is presented as an independent novelty.

For individual order constraints, Correa, Mallmann-Trenn, and Romero [1] characterize fixed-rank eventual lower growth and raise growing-rank questions. Part O proves a simultaneous arbitrary-task envelope criterion, including all ranks when $s>1$, and the optimization facts needed later. Part H sharpens the worst high-rank excess to $\sqrt{\log m/m}$ with coefficient one. Single-order moment optimization and monotone-kernel flattening are classical [4,8]. Moreover, the same rate and coefficient occur in static-threshold multiple-selection prophet inequalities [14,15]. The optimization problem and contact equation here differ from those results; no priority is claimed for the moderate-deviation scale itself.

Classical exact order-statistic realizability [2,3], generalized moment extremality [5], and bounds without iid dependence [6] address related but distinct questions. Correa and Romero [7] already establish the maximum-only sublinear feasibility phenomenon. Part E supplies a direct mixture construction, the exact minimum mean and its attainment criterion, and the mixed-rank compactification statement. Part C determines a critical lower constant and records a constrained example exceeding the single-maximum comparison only; it does not itself establish a gap beyond all single-order tasks. Parts S and D prove the stronger comparison. Part A gives a terminating second-moment certificate algorithm only when an effective tail bound and an evaluable tail majorant are supplied. It does not claim a general polynomial-time algorithm.

The statistical scope is deliberately precise. Lugosi and Mendelson [12] already give distribution-dependent tail-loss analysis and optimal robust mean guarantees. Oliveira and Resende [13] obtain uniform trimmed-mean results for function classes and regression. Our results concern exact inverse population moment costs and common-population bias profiles. They do not provide an adaptive estimator, a deviation theorem, or a minimax lower bound for all estimators. Part B separately gives a sequential testing consequence for its explicitly delimited betting class. Danielak and Rychlik [16] study exact bounds for trimmed-mean bias; their publisher record was verified, but the full article was unavailable for complete theorem-level exclusion. Accordingly, the source comparison is bounded rather than a claim of exhaustive priority.

# Part T. Simultaneous trimming: exact profiles and best constants

All theorem and equation labels in a lettered part are local to that part. Parts T and O use separate target symbols $b_j$ and $g_j$ and separate objective symbols $M_s$ and $\mu_s^*$.

## T.1. Model and the exact trimming kernel

Let $J$ be finite or countable. A task is $(n_j,k_j,b_j)$ with integers
$n_j \ge  1$, $1 \le  k_j \le  n_j$, and finite $b_j \ge  0$. Put $r_j=k_j/n_j$.
For iid nonnegative observations define

\[
 T_{n,k}=\frac1n\sum_{i=1}^{n-k}X_{i:n},\qquad
 B_{n,k}(F)=\frac1n\mathbb E\sum_{i=n-k+1}^{n}X_{i:n}.
\]

The nonnegative expectation defining $B$ is allowed to be infinite. When
$\mathbb E X<\infty$, it also equals $\mathbb E X-\mathbb E T_{n,k}$.
The denominator is $n$, not $n-k$. Thus $B$ is exactly the discarded contribution
to the empirical mean; it is not the bias of a renormalized trimmed estimator.
Let $Q$ be a nonnegative decreasing quantile of $F$, and define

\[
 A_Q(t)=\int_0^tQ(u)\,du,
 \quad w_{n,k}(u)=\Pr\{\operatorname{Bin}(n-1,u)\le k-1\}.
\]

For $k=n$, set $w=1$, as the formula already implies. For every nonnegative $Q$,
with both sides interpreted as nonnegative extended expectations,

\[
 B_{n,k}(Q)=\int_0^1Q(u)w_{n,k}(u)\,du.                 \tag{T.1}
\]

To verify (T.1), write $X_i=Q(U_i)$ using independent continuous uniforms. The top
$k$ values of $Q(U_i)$ can be selected by the $k$ smallest uniform ranks; ties in
$Q$ do not change the sum. Conditional on $U_1=u$, its selection probability is
$w(u)$. Symmetry cancels the factor $n$, and Tonelli's theorem justifies the
identity without a finite-mean assumption.

Write

\[
 W_{n,k}(t)=\int_0^t w_{n,k}(u)\,du
 =\frac1n\mathbb E\min\{\operatorname{Bin}(n,t),k\}.   \tag{T.2}
\]

The second identity follows either by the same symmetry argument for the
indicator quantile $\mathbf1_{[0,t]}$, or by differentiating the binomial polynomial.
The function $W$ is nondecreasing and concave, with $W(0)=0$, $W(1)=r$ and
$W(t)\le \min(t,r)$.

### Lemma T1: sharp comparison for one finite sample

For $r=k/n$ set

\[
 \beta_{n,k}=\frac{W_{n,k}(r)}r
 =1-(1-r)\Pr\{\operatorname{Bin}(n,r)=k\}.             \tag{T.3}
\]

This includes $\beta_{n,n}=1$. Then, for every nonnegative decreasing $Q$,

\[
 \beta_{n,k}A_Q(r)\le B_{n,k}(Q)\le A_Q(r).            \tag{T.4}
\]

The left constant is optimal uniformly over $Q$ at the fixed pair $(n,k)$.

**Proof.** Concavity and $W(0)=0$ give $W(t)\ge t W(r)/r$ for $t\le r$.
For $t\ge r$, monotonicity gives $W(t)\ge W(r)$. Hence
$\beta \min(t,r)\le W(t)\le \min(t,r)$ for every $t$. Use layer cake on $Q$: its
superlevel sets are initial intervals, so integration of this inequality over
their lengths proves (T.4). Taking $Q=\mathbf1_{[0,r]}$ proves sharpness. To prove (T.3), let
$Z\sim \operatorname{Bin}(n,r)$, whose mean is $k$. For $k< n$, the binomial recursion gives

\[
 \mathbb E(Z-k)_+
 =k\bigl[\Pr\{\operatorname{Bin}(n-1,r)\ge k\}
          -\Pr\{\operatorname{Bin}(n,r)\ge k+1\}\bigr]
 =k(1-r)\Pr\{\operatorname{Bin}(n,r)=k\}.
\]

Since $\mathbb E \min(Z,k)=k-\mathbb E(Z-k)_+$, (T.3) follows. The case $k=n$ is direct. $\square$

### Lemma T2: the rank-dependent uniform constant

Put

\[
 a_m=1-e^{-m}\frac{m^m}{m!},\qquad m\ge1.             \tag{T.5}
\]

For every $n\ge k\ge m$, $\beta_{n,k}\ge a_m$; this is the best such uniform
constant. In addition,

\[
 \beta_{n,k}\ge1-\frac{\sqrt{1-r}}{2\sqrt{k}}
 \ge1-\frac1{2\sqrt{k}}.                              \tag{T.6}
\]

**Elementary proof.** A Bernoulli random variable of mean $p$ is below a
Poisson random variable of mean $p$ in convex order. Indeed, for every convex
function $f$ and nonnegative integer $j$,
$f(j)\ge f(0)+j(f(1)-f(0))$; taking the Poisson expectation gives the required
comparison. Summing independent variables preserves it, so
$\operatorname{Bin}(n,k/n)$ is below $\operatorname{Poi}(k)$ in convex order. Apply this to the concave
function $\min(z,k)$. For $P\sim \operatorname{Poi}(k)$, the shift identity gives
$\mathbb E(P-k)_+=k \Pr(P=k)$, so $\mathbb E \min(P,k)/k=a_k$. Finally

\[
 \frac{e^{-(k+1)}(k+1)^{k+1}/(k+1)!}{e^{-k}k^k/k!}
 =e^{-1}(1+1/k)^k<1,
\]

and therefore $a_k\ge a_m$. For fixed $k=m$, binomial-to-Poisson convergence in
(T.3), as $n$ tends to infinity, makes $\beta_{n,m}$ tend to $a_m$; Lemma T1 supplies
the matching quantiles. For (T.6), the equal positive and negative parts of
$Z-k$ give $\mathbb E(Z-k)_+=\mathbb E|Z-k|/2\le \sqrt{k(1-r)}/2$. $\square$

The quantity in (T.5) was already established in the uniform-matroid correlation
gap literature, including Yan (SODA 2011), as documented in [11]. It is cited here as a known sharp
kernel constant, not as a new contribution.

## T.2. The least concave profile and a universal optimal law

Define, directly from the sparse tasks,

\[
 G(x)=\sup\left\{\sum_{j}\theta_j b_j:
  \theta_j\ge0,\quad\theta\text{ has finite support},\quad
  \sum_j\theta_j\le1,\quad\sum_j\theta_jr_j\le x\right\},
 \quad 0\le x\le1.                                  \tag{T.7}
\]

The empty choice has value zero. An unused weight represents $(0,0)$. Set

\[
 S=\sup(\{b_j:j\in J\}\cup\{0\}),\qquad
 \ell=\lim_{\delta\downarrow0}\sup(\{b_j:r_j\le\delta\}\cup\{0\}).
                                                               \tag{T.8}
\]

### Lemma T3: exact envelope properties, including the endpoint

If $S<\infty$, then $G$ is finite, nondecreasing and concave,
$G(0)=0$, $G(1)=S$, and $G(0+)=\ell$. It is the smallest nondecreasing concave
function $A$ on $[0,1]$ with $A(0)=0$ and $A(r_j)\ge b_j$.

Here the endpoint value $G(0)=0$ does **not** by itself imply continuity at zero.
If $S=\infty$, then $G(x)=\infty$ for every $x>0$.

**Proof.** Mixing two finite feasible weight vectors proves concavity; enlarging
the budget proves monotonicity. Every objective value is at most $S$, and
choosing one task proves $G(1)=S$. Any admissible $A$ dominates each finite
convex combination by concavity and monotonicity, and therefore dominates $G$.
Conversely $G(r_j)\ge b_j$, so $G$ is admissible.

For the right limit, $G(x)\ge \sup(\{b_j:r_j\le x\}\cup\{0\})$. Conversely, split a feasible
combination at a fixed $\delta>0$. The mass assigned to $r_j>\delta$ is at most
$x/\delta$, and hence

\[
 G(x)\le\sup(\{b_j:r_j\le\delta\}\cup\{0\})+Sx/\delta.
\]

Take $x$ down to zero and then $\delta$ down to zero. Continuity at one follows
from $xS\le G(x)\le S$: use weight $x$ on a task with value approaching $S$.
If $S=\infty$, the same lower bound implies divergence for every positive
$x$. $\square$

When $S<\infty$ and $\ell=0$, define $q_G=G'$ almost everywhere. Concavity
makes $q_G$ nonnegative and nonincreasing. Concave functions are locally
absolutely continuous in $(0,1)$, and the endpoint continuity just proved gives

\[
 G(x)=\int_0^xq_G(u)\,du,\qquad \int_0^1q_G=S.        \tag{T.9}
\]

Thus $q_G(U)$ is a genuine integrable nonnegative law. The endpoint condition
is indispensable: the function that is zero at zero and one everywhere else
has derivative zero but is not the integrated quantile of an integrable law.

### Theorem T1: simultaneous minimization of every increasing convex cost

Assume $S<\infty$ and $\ell=0$. Among all integrable decreasing quantiles $Q$
satisfying

\[
                  A_Q(r_j)\ge b_j\quad(j\in J),        \tag{T.10}
\]

the law $q_G(U)$ is the least element in increasing convex order. In particular,
for every nondecreasing convex function $\Phi:[0,\infty)\to [0,\infty)$ with
$\Phi(0)=0$, allowing infinite expectations,

\[
 \int_0^1\Phi(q_G(u))\,du\le\int_0^1\Phi(Q(u))\,du.  \tag{T.11}
\]

For every $s>1$ it is the unique minimum-$s$-moment law for (T.10), whenever the
minimum is finite. The same $q_G$ works for all costs; it does not depend on $s$.

**Proof.** Lemma T3 gives $A_Q\ge G$. For every $t\ge 0$ and nonnegative decreasing
integrable $q$,

\[
 \int_0^1(q(u)-t)_+\,du
 =\sup_{0\le x\le1}\left\{\int_0^xq(u)\,du-tx\right\}.  \tag{T.12}
\]

The equality follows by taking the initial interval on which $q>t$, with a
limit if needed. Therefore all stop-loss expectations of $Q(U)$ dominate those
of $q_G(U)$, and so do their means. Represent a nondecreasing convex $\Phi$ by
its nonnegative linear part plus a positive mixture of $(x-t)_+$; Tonelli proves
(T.11). The extended-expectation case follows by increasing piecewise-linear
convex approximation. Strict convexity of $q \to  \int q^s$ on the convex feasible
quantile set proves uniqueness for $s>1$. $\square$

The equivalence between integrated quantile order and increasing convex order
is classical; see Gushchin and Borzykh [9], Theorem 5. What (T.7) adds in this
application is an explicit construction from arbitrary countably many sparse
trimming targets, with the zero-endpoint obstruction retained.

## T.3. Complete common-law criterion and optimal moment-cost comparison

For $s\ge 1$, define the genuine trimming design value

\[
 M_s=\inf\left\{\int_0^1Q(u)^s\,du:
 Q\ge0\text{ nonincreasing},\ B_{n_j,k_j}(Q)\ge b_j\ (j\in J)\right\}.
                                                               \tag{T.13}
\]

An infimum over no finite-cost feasible quantile is infinity. Whenever
$S<\infty$ and $\ell=0$, let $E_s=\int_0^1 q_G^s$; otherwise put $E_s=\infty$.
This convention is especially important when $G$ jumps at zero.

### Theorem T2: exact feasibility and a universal design

For every fixed real $s\ge 1$, a common law of finite $s$th moment meeting all
trimming tasks exists if and only if $E_s<\infty$. If every $k_j\ge m\ge 1$, then

\[
                 E_s\le M_s\le a_m^{-s}E_s.           \tag{T.14}
\]

When $E_s<\infty$, the upper bound is realized by the explicit common quantile $q_G/a_m$.
When $S<\infty$ and $\ell=0$, this construction also gives, for any increasing convex cost $\Phi$, an optimal value at
least $\int \Phi(q_G)$ and at most $\int \Phi(q_G/a_m)$, whenever the latter is
finite. No general equivalence for arbitrary nonhomogeneous costs is asserted.

**Proof.** A feasible $Q$ has $B_j\le A_Q(r_j)$, so it satisfies (T.10).
Theorem T1 gives the lower bound and all necessary conditions. Conversely, when $E_s<\infty$,
Lemmas T1–T2 give
$B_j(q_G/a_m)\ge G(r_j)\ge b_j$, proving the common construction and upper bounds.
The empty family and all-zero targets give the zero law. $\square$

In the finite-cost case, for a sharper computable upper bound, form the envelope $G_\beta$ using the
targets $b_j/\beta_{n_j,k_j}$. Then $q_{G_\beta}$ itself is feasible and
$M_s\le \int(q_{G_\beta})^s$; (T.14) is its rank-only simplification.

For $s>1$ and $E_s<\infty$, reflexivity and strict convexity of $L^s$ imply that the true value
$M_s$ is attained by a unique law, and finite-prefix optimizers converge strongly
in $L^s$. This is the standard convex-compactness argument detailed in Part O.
Section T.6 gives a particularly explicit dual representation for trimming.

## T.4. The first-moment endpoint: exact value, existence, and nonattainment

### Theorem T3: arbitrary trimming clocks at finite mean

A common integrable law meeting all tasks exists exactly when

\[
                  S<\infty\quad\text{and}\quad\ell=0. \tag{T.15}
\]

Whenever this holds,

\[
                         M_1=S.                      \tag{T.16}
\]

The value in (T.16) is an infimum and need not be attained. For example, the
single constraint $n=2,k=1,b=1$ has infimum one and no mean-one optimizer.

**Proof.** Feasibility is Theorem T2 with $E_1=S$. Necessity can also be seen
directly from $B_j\le A_Q(r_j)\le \mathbb E Q$ and the absolute continuity of the integral
at zero. For the exact upper bound, assume $S>0$ and fix $\varepsilon>0$. Choose
$\delta>0$ so that $S_\mathrm{tail}=\sup(\{b_j:r_j<\delta\}\cup\{0\})$ is less than a prescribed arbitrarily
small number. The tail tasks inherit (T.15). Their envelope derivative divided by
$a_1$ gives a quantile $Q_\mathrm{tail}$ with mean $S_\mathrm{tail}/a_1$ satisfying every tail task.

For the remaining tasks $r_j\ge \delta$, Markov's inequality gives, uniformly in
$n_j,k_j$,

\[
 1-w_j(u)=\Pr\{\operatorname{Bin}(n_j-1,u)\ge k_j\}
 \le\frac{(n_j-1)u}{k_j}\le u/\delta.
\]

Choose a spike $Q_0=(c/a)\mathbf1_{[0,a]}$, with $c>S$ as close to $S$ as desired and
$a>0$ sufficiently small that $c(1-a/(2\delta))\ge S$. Then
$B_j(Q_0)\ge c(1-a/(2\delta))\ge b_j$ for every remaining task. The decreasing
quantile $Q_0+Q_\mathrm{tail}$ satisfies every task and has mean $c+S_\mathrm{tail}/a_1$.
Let both excess terms tend to zero. The lower bound $M_1\ge S$ is immediate.
If $S=0$, all targets are zero.

For the nonattainment example, $w_{2,1}(u)=1-u<1$ for every positive $u$.
Every nonzero integrable quantile satisfies $\int Q(1-u)<\int Q$; hence no
mean-one law can have $B_{2,1}\ge 1$. Rare spikes approach that value. $\square$

This gives an explicit warning against inferring countable feasibility from
uniformly bounded finite-prefix costs at $s=1$. If $r_j\to 0$ but $b_j=1$, all
finite prefixes have infimum mean one, while no common integrable law exists.

## T.5. Relationship to the order-statistic envelope criterion and a sharp cost separation

For $s>1$, put

\[
 H_b(u)=\sup\bigl(\{b_j/r_j:r_j\ge u\}\cup\{0\}\bigr),
 \qquad I_s^{\mathrm{bias}}=\int_0^1H_b(u)^s\,du.
\]

When finite, the exact deterministic-profile cost satisfies

\[
 E_s\le I_s^{\mathrm{bias}}
 \le\left(\frac{s}{s-1}\right)^s E_s.                 \tag{T.17}
\]

Indeed $H_b$ itself satisfies (T.10), yielding the first inequality. The Hardy
average of $q_G$ is decreasing and dominates $H_b$, yielding the second by
Hardy's inequality. Thus mere existence can also be proved using the order-statistic theorem in Part O with targets $g_j=b_j/r_j$: its sufficient construction
meets trimming constraints because $B_{n,k}\ge r\,\mathbb E X_{n-k+1:n}$.

Equation (T.17) explains why that reduction loses the precise population cost.
The Hardy factor is sharp, even for a countable dense set of relative ranks.
For $0<\varepsilon<1/s$ take

\[
 q(u)=u^{-1/s+\epsilon},\qquad
 A(u)=\frac{u^{1-1/s+\epsilon}}{1-1/s+\epsilon},
\]

and prescribe $b_j=A(r_j)$ at every rational $r_j$ in $(0,1]$. Continuity and
concavity give $G=A$, while $H_b(u)=A(u)/u$. Therefore

\[
 \frac{I_s^{\mathrm{bias}}}{E_s}
 =\left(1-\frac1s+\epsilon\right)^{-s}
 \longrightarrow\left(\frac{s}{s-1}\right)^s.
\]

Each rational rank can be represented by $(n_j,k_j)$ with $k_j$ exceeding any
prescribed minimum through multiplication of numerator and denominator.
By (T.14), the true trimming cost is uniformly asymptotic to $E_s$ in that
high-rank limit. Thus the Hardy-sized gap is a real separation between the
naive order-statistic reduction and the trimming inverse cost, rather than a
change in which targets have finite cost.


## T.6. Exact finite-dimensional dual for the actual trimming problem

Let $s>1$, $p=s/(s-1)$, and first take a finite nonempty family. The true cost
in (T.13) has the exact dual

\[
 M_s=\sup_{\lambda\ge0,\ \lambda\ne0}
 \frac{(\sum_j\lambda_jb_j)^s}
 {\left[\int_0^1(\sum_j\lambda_jw_j(u))^pdu\right]^{s-1}}.
                                                               \tag{T.18}
\]

For all-zero targets the value is zero. A maximizing direction exists for
nonzero targets. The unique optimum quantile is a positive scalar multiple of

\[
                  (\sum_j\lambda_j w_j)^{1/(s-1)}.    \tag{T.19}
\]

No isotonic projection is required: every $w_j$ is nonnegative and decreasing,
so (T.19) is already a valid decreasing quantile.

**Proof.** Hölder gives every ratio in (T.18) as a lower bound. For exactness,
consider

\[
 D(\lambda)=\sum_j\lambda_jb_j-
             \frac1p\int_0^1(\sum_j\lambda_j w_j)^pdu,
 \qquad\lambda\ge0.                                  \tag{T.20}
\]

This is continuous and coercive: Jensen and $\int w_j=r_j>0$ show the second
term grows at least as a positive constant times $\|\lambda\|_1^p$, whereas the
first grows only linearly. Thus it attains a maximum. Set $h=\sum \lambda_j w_j$
and $q=h^{p-1}$. Differentiation under the finite integral is legitimate for
these bounded kernels. The first-order conditions at a maximum give

\[
 \int q w_j\ge b_j,\qquad
 \lambda_j\bigl(\int q w_j-b_j\bigr)=0.               \tag{T.21}
\]

Thus $q$ is feasible, is decreasing, and satisfies
$\int q^s=\int h^p=\sum \lambda_j b_j$. Young's inequality proves that no feasible
quantile can have smaller cost. Optimizing the scalar multiple of any fixed
nonnegative direction in (T.20) yields (T.18). This is standard convex duality
specialized to the monotone trimming kernels, not a new general duality theorem.

For countably many tasks, the supremum over finite-support $\lambda$ equals
$M_s$ in extended values. Indeed, finite-prefix optima increase. If their costs
are bounded, weak compactness in $L^s$ gives a common feasible quantile, and
weak lower semicontinuity identifies the limiting value; otherwise no finite-cost
law can be feasible. Strict convexity and uniform convexity give the unique
optimizer and strong prefix convergence when the value is finite. $\square$

### Exact two-task certificate at $s=2$

Take $(n_1,k_1,b_1)=(2,1,3/4)$ and $(n_2,k_2,b_2)=(3,2,19/20)$.
Then $w_1=1-u$, $w_2=1-u^2$. With multipliers $(1,1)$,

\[
 q_*(u)=2-u-u^2,\quad
 \int q_*w_1=3/4,\quad\int q_*w_2=19/20,
 \quad M_2=\int q_*^2=17/10.
\]

The profile envelope has slopes $3/2$ on $[0,1/2]$, $6/5$ on $[1/2,2/3]$,
and zero on $[2/3,1]$. Hence $E_2=273/200$, strictly smaller than $M_2$.
These rational identities provide a check of the distinction between the true
finite-sample optimum and its universal concave-profile surrogate.


## T.7. Exact universal constants for every power moment

For fixed $s>1$, define

$$
R_s(m)=\sup\{M_s/E_s:J\text{ finite or countable},\ k_j\ge m,\ 0< E_s<\infty\}.
$$

We determine this entire extremal function.

Let $Z_m=Y_m/m$, where $Y_m$ has the Gamma distribution with integer shape $m$
and rate one. Define its survival function and its survival-power integral by

\[
 S_m(t)=\Pr(Z_m>t)=e^{-mt}\sum_{h=0}^{m-1}\frac{(mt)^h}{h!},\quad t\ge0,
 \qquad c_{m,p}=\int_0^\infty S_m(t)^p\,dt,\quad p>1.  \tag{T.22}
\]

Here $0< c_{m,p}<1$, since $\mathbb E Z_m=1$ and the survival function lies strictly
between zero and one at positive finite arguments.

### Theorem T4: best simultaneous-task comparison constant

For every $s>1$, $p=s/(s-1)$ and integer $m\ge 1$, the quantity just defined has the exact value

\[
                 \boxed{R_s(m)=c_{m,p}^{-(s-1)}}.       \tag{T.23}
\]

Thus the best upper bound for every finite or countable simultaneous task family
with $k_j\ge m$ is

\[
                 E_s\le M_s\le c_{m,p}^{-(s-1)}E_s.   \tag{T.24}
\]

The sharp constant is approached already by a single task with $k=m$ and
$n$ tending to infinity. This sharpness statement concerns the universal
comparison; it does not replace the common-law quantifier within a given family.

**Step 1: a common convex-order comparison for beta thresholds.** For $k< n$,
let $V_{n,k}\sim \operatorname{Beta}(k,n-k)$. The beta-binomial identity gives
$w_{n,k}(u)=\Pr(V_{n,k}>u)$. Its mean is $r=k/n$. If $k=n$, set $V=1$.
For all $n\ge k\ge m$,

\[
                         V_{n,k}\le_{cx} rZ_m.        \tag{T.25}
\]

To prove (T.25), take independent rate-one exponential variables $E_1,\cdots,E_n$.
The ratio $V=(E_1+\cdots+E_k)/(E_1+\cdots+E_n)$ is independent of their total and
has the stated beta distribution. Consequently
$\mathbb E[(E_1+\cdots+E_k)/k | V]=nV/k=V/r$. Conditional Jensen gives
$V/r \le_{\rm cx} (E_1+\cdots+E_k)/k$. Now select, independently and uniformly, an
$m$-element subset of the first $k$ exponential observations. Conditional on
all $k$ observations, the expected subset mean is the full $k$-sample mean;
unconditionally the subset mean has law $Z_m$. Another conditional Jensen
proves (T.25). The case $k=n$ follows from the same subset argument or from
$1\le_{\rm cx} Z_m$.

The beta-gamma independence used here follows directly from the change of
variables $(a,b) \to  (a/(a+b),a+b)$ in the independent Gamma densities; the
Jacobian is $a+b$, and the transformed density factors. Thus this step does
not require an unproved stochastic-order assertion.

**Step 2: survival mixtures and their integrated order.** Extend each $w_j$
to zero beyond one. Let $\lambda_j\ge 0$ have finite support and put

\[
 h(t)=\sum_j\lambda_jw_j(t),\quad
 h_\Gamma(t)=\sum_j\lambda_j S_m(t/r_j),\quad
 H(t)=\sum_j\lambda_j1_{\{t< r_j\}},\qquad t\ge0.
\]

These are nonnegative decreasing integrable functions. By (T.25) and the
concavity of $\min(v,x)$,

\[
 \int_0^x h(t)dt
   =\sum_j\lambda_j\mathbb E\min(V_j,x)
   \ge\sum_j\lambda_j\mathbb E\min(r_jZ_m,x)
   =\int_0^x h_\Gamma(t)dt                             \tag{T.26}
\]

for every $x\ge 0$. Their total integrals are equal to $\sum \lambda_j r_j$.
The stop-loss proof in (T.12), now with the supremum over all $x\ge 0$, therefore
implies

\[
                         \int h^p\ge\int h_\Gamma^p. \tag{T.27}
\]

This is an integrated-order comparison of the two decreasing functions, not
a pointwise comparison of their survival values.

**Step 3: a sharp reverse-smoothing inequality on nested steps.** Relabel the
finite support so that $r_1\ge r_2\ge \cdots\ge r_d>0$, and set
$L_i=\sum_{j\le i}\lambda_j$, with $L_0=0$. At each $t$, write
$A_i(t)=\sum_{j< i}\lambda_j S_m(t/r_j)$ and $v_i(t)=S_m(t/r_i)$.
Monotonicity gives $A_i(t)\ge L_{i-1}v_i(t)$. For every $p\ge 1$, the increment
$(a+b)^p-a^p$ is nondecreasing in $a\ge 0$. Therefore

\[
 (A_i+\lambda_i v_i)^p-A_i^p
 \ge (L_i^p-L_{i-1}^p)v_i^p.
\]

Summing in $i$ and integrating gives

\[
 \int_0^\infty h_\Gamma(t)^pdt
 \ge c_{m,p}\sum_i r_i(L_i^p-L_{i-1}^p)
 =c_{m,p}\int_0^\infty H(t)^pdt.                      \tag{T.28}
\]

All coefficients here are nonnegative. This proof works for every real
$p>1$; no integer expansion or interpolation in $p$ is being assumed.
The reduction of positive-operator lower bounds on the decreasing cone to
step functions belongs to the established Bennett literature [10]. This short
continuous proof is included for this particular dilation kernel, not claimed
as a new general lower-bound principle.

**Step 4: transfer to the inverse design values.** Section T.6 proves the exact
dual (T.18) for $M_s$. The same proof, replacing the kernels $w_j$ by the
decreasing indicators $\mathbf1_{[0,r_j]}$, proves

\[
 E_s=\sup_{\lambda\ge0,\ \lambda\text{ finite support}}
 \frac{(\sum_j\lambda_j b_j)^s}
 {\left[\int_0^\infty(\sum_j\lambda_j1_{\{t< r_j\}})^pdt\right]^{s-1}}.
                                                               \tag{T.29}
\]

The all-zero direction is interpreted as zero and may simply be omitted.
For countably many constraints this follows by the same reflexive finite-prefix
argument as in Section T.6. Equations (T.27)–(T.29) prove (T.24).

**Step 5: matching sparse single-task limit.** For one positive target with
$k=m$, put $r=m/n$. Hölder equality gives
$M_s=b^s/[\int_0^1 w_{n,m}^p]^{s-1}$, while $E_s=b^s/r^{s-1}$.
From the exponential-sum representation,
$V_{n,m}/r$ converges in distribution to $Z_m$ as $n$ tends to infinity.
Its mean is always one, so its survival function raised to the power $p$ is
bounded by $\min(1,t^{-p})$, an integrable bound because $p>1$. Dominated
convergence now gives

\[
 \frac1r\int_0^1w_{n,m}(u)^pdu
   =\int_0^\infty\Pr(V_{n,m}/r>t)^pdt\longrightarrow c_{m,p}.
\]

The corresponding cost ratio tends to the right side of (T.23). This proves
sharpness and completes the theorem. $\square$

### Closed forms, exact rational cases, and the high-rank leading coefficient

At the smallest trimming count $m=1$, $S_1(t)=e^{-t}$, so

\[
 R_s(1)=\left(\frac{s}{s-1}\right)^{s-1}.             \tag{T.30}
\]

For the second moment, $p=2$,

\[
 c_{m,2}=1-\frac{\binom{2m}{m}}{4^m},\qquad
 R_2(m)=\left(1-\frac{\binom{2m}{m}}{4^m}\right)^{-1}. \tag{T.31}
\]

For a direct derivation, take independent $Y,Y'~\operatorname{Gamma}(m,1)$. Then
$c_{m,2}=\mathbb E \min(Y,Y')/m$. Their sum is independent of
$V=Y/(Y+Y')~\operatorname{Beta}(m,m)$, so
$c_{m,2}=1-\mathbb E|2V-1|$. Integration of the beta density, using
$[v^m(1-v)^m]'=m(1-2v)v^{m-1}(1-v)^{m-1}$, gives
$\mathbb E|2V-1|=\binom{2m}{m}/4^m$, proving (T.31).

More generally, if $p=d$ is an integer at least two, let $a_l$ be the
coefficients of $(\sum_{h=0}^{m-1} x^h/h!)^d$. Then

\[
 c_{m,d}=\frac1m\sum_{\ell=0}^{d(m-1)}
                       a_\ell\frac{\ell!}{d^{\ell+1}},            \tag{T.32}
\]

so these constants are exactly rational. No numerical integration is needed
for their certification.

For every fixed real $p>1$, let $\overline\Phi$ be the standard normal survival
function and define

\[
 \kappa_p=\int_{-\infty}^{\infty}
       [\bar\Phi(t)-\bar\Phi(t)^p]dt>0.               \tag{T.33}
\]

Then

\[
 \sqrt m(1-c_{m,p})\longrightarrow\kappa_p,
 \qquad
 R_s(m)=1+\frac{(s-1)\kappa_{s/(s-1)}}{\sqrt m}
                +o_s(m^{-1/2}).                     \tag{T.34}
\]

**Proof of (T.34).** Let $Y_m=\sqrt{m}(Z_m-1)$. It has mean zero and variance
one, and converges in distribution to a standard normal by the iid exponential
central limit theorem. Since $\int S_m=1$, changing variables gives

\[
 \sqrt m(1-c_{m,p})
   =\int_{\mathbb R}
     [\Pr(Y_m>t)-\Pr(Y_m>t)^p]dt.                    \tag{T.35}
\]

For $t<-\sqrt{m}$ the integrand is zero. For $0\le v\le 1$, convexity at one and
the trivial bound give
$0\le v-v^p\le \min(v,(p-1)(1-v))$. Chebyshev's inequality on either side of
zero bounds the integrand in (T.35) by
$\max(1,p-1) \min(1,t^{-2})$, with the usual value one near zero. This is
integrable on the real line. Dominated convergence proves the first limit;
expanding the power in (T.23) proves the second. For $p=2$,
$\kappa_2=1/\sqrt{\pi}$, also verified directly from (T.31) and Stirling's formula.
Equivalently it is the expectation of the maximum of two independent standard
normals, obtained from their absolute difference. $\square$

In particular, the exact second-moment result has leading coefficient $1/\sqrt\pi$.


## T.8. A sharp multiscale bias threshold and the infinitely-often distinction

Fix $s>1$, put $a=1-1/s$, and consider relative trimming fractions
$r_j=2^{-j}$. The integers may be any $k_j\ge 1$ with $n_j=2^j k_j$; in particular
the result permits $k_j$ tending to infinity arbitrarily fast. For sufficiently
large $j$, prescribe

\[
                  b_j=2^{-aj}j^{-\gamma}.             \tag{T.36}
\]

A single law with finite $s$th moment meets all sufficiently late tasks if and
only if

\[
                            \gamma s>1.              \tag{T.37}
\]

**Proof.** The function $f(r)=r^a(\log(1/r))^{-\gamma}$ is increasing and concave
for all sufficiently small $r$: its derivative factor is
$a+\gamma/\log(1/r)$, and its second derivative, after a positive factor is removed,
is

\[
 a(a-1)+\frac{\gamma(2a-1)}{\log(1/r)}
       +\frac{\gamma(\gamma+1)}{\log(1/r)^2},
\]

which is eventually negative. Therefore the least concave envelope of the
dyadic tail tasks is their polygonal interpolation, followed by a constant
segment after the largest retained rank. Its slopes on
$(r_{j+1},r_j)$ are $(b_j-b_{j+1})/(r_j-r_{j+1})$. Thus

\[
 E_s=\sum_{j\ge j_0}
   \frac{(b_j-b_{j+1})^s}{(r_j-r_{j+1})^{s-1}}
 \asymp_s\sum_{j\ge j_0}j^{-\gamma s}.                \tag{T.38}
\]

Apply Theorem T2. Finitely many omitted finite targets can be met by adding a
large constant to the population, so they do not affect finite-moment existence.
This does not mean that finite prefixes preserve the exact optimum cost. $\square$

The individual Hölder scale is $r_j^a$. Therefore (T.37) shows that even targets
that are $o(r_j^a)$ can be impossible to sustain along an entire clock with one
finite-moment law. It is not enough to check each task in isolation.

More generally, if $r_j\to 0$, a single law with finite $s$th moment can satisfy
$B_j\ge b_j$ for infinitely many indices if and only if

\[
                  \liminf_{j\to\infty}
                    \frac{b_j^s}{r_j^{s-1}}=0.        \tag{T.39}
\]

For necessity, $B_j\le A_Q(r_j)\le r_j^{1-1/s}(\int_0^{r_j}Q^s)^{1/s}$, whose
normalized factor tends to zero. For sufficiency, choose a subsequence with
$\sum b_j^s/r_j^{s-1}<\infty$ and use the single decreasing quantile

\[
 Q(u)=\sup_{j\ \mathrm{selected}}
          \frac{b_j}{a_1r_j}\,1_{\{u\le r_j\}}.
\]

Its $s$th moment is at most $a_1^{-s} \sum b_j^s/r_j^{s-1}$, and (T.4) makes
every selected task feasible. The same proof at $s=1$ gives the infinitely-often
criterion $\liminf b_j=0$. In particular, at the first-moment endpoint the dyadic
targets $b_j=j^{-\gamma}$ are eventually feasible exactly when $\gamma>0$, by
Theorem T3, rather than when $\gamma>1$.

An immediate, carefully delimited statistical consequence is that for every
fixed $F$ of finite $s$th moment the normalized bias tends to zero as $r\to 0$,
but no universal deterministic vanishing multiplier can improve the pointwise
scale uniformly over all such fixed laws. Given any positive $\varepsilon_j\to 0$,
choose a sparse enough subsequence in the sufficiency proof for targets
$2 \varepsilon_j r_j^{1-1/s}$ so that the constructed law has $\mathbb E X^s\le 1$.
It violates the proposed multiplier infinitely often. This is an expected-bias
statement for the specified estimator, not a lower bound for all estimators.


# Part O. Expected order constraints: complete foundational proofs

The initial nonmaximum assumption in Sections O.2--O.7 is removed for $s>1$ in Section O.9. Part E treats the complete $s=1$ mixed-rank endpoint.

## O.2. Model and main feasibility theorem

Let $J$ be finite or countable, possibly empty. For each $j\in J$, let $n_j,k_j$ be integers satisfying $2\le k_j\le n_j$, and let $g_j\in[0,\infty)$ be finite. Repeated sample sizes and repeated ranks are allowed. Set

$$
r_j=\frac{k_j}{n_j},\qquad
H(p)=\sup\bigl(\{g_j:j\in J,\ r_j\ge p\}\cup\{0\}\bigr),
\quad 0< p\le1.
$$

The nonincreasing function $H$ is measurable and may take the value $+\infty$. For a nonnegative law $F$, write

$$
M_j(F)=\mathbb E_F X_{n_j-k_j+1:n_j},\qquad
I_s=\int_0^1H(p)^s\,dp,\qquad I=I_1,
$$

where the observations in each sample are iid with law $F$. Define the population moment budget

$$
\mu_s^*=\inf\{\mathbb E_F X^s:M_j(F)\ge g_j\ \text{for every }j\in J\},
\qquad \mu^*=\mu_1^*.
$$

The infimum is in $[0,\infty]$. A feasible finite budget always refers to one fixed law for the entire family, not a separate law for each index. For the empty family all budgets and envelope integrals are zero.

**Theorem O1 (arbitrary-task feasibility).** A nonnegative finite-mean law satisfying $M_j(F)\ge g_j$ for all $j\in J$ exists if and only if $I<\infty$. Moreover,

$$
\frac{I}{2\sqrt2}\le\mu^*\le10I.
\tag{O.1}
$$

No assumption that $r_j\to0$, or that any task coordinate is monotone, is needed. The numerical constants in (O.1) are not asserted to be optimal.

**Theorem O2 (population moments).** For every real $s\ge1$, a law satisfying $M_j(F)\ge g_j$ for all $j$ and $\mathbb E_F X^s<\infty$ exists if and only if $I_s<\infty$. Its optimal moment budget satisfies

$$
\frac{I_s}{2\sqrt2}\le\mu_s^*\le 2\cdot5^s I_s.
\tag{O.2}
$$

The constraint in Theorem O2 is on the expectation of the order statistic; the population has a finite $s$th moment. It is not a statement obtained by silently replacing that expectation with a moment of the order statistic. The hypothesis $s\ge1$ is essential to the proof below. For the different constraints $\mathbb E X_{n_j-k_j+1:n_j}^s\ge g_j^s$, the corresponding feasibility criterion follows directly from Theorem O1 applied to $X^s$ for every $s>0$.

For a sequence indexed by sample size, deleting finitely many finite targets does not change whether $I_s$ is finite. The deleted envelope is bounded by the maximum deleted target. Thus eventual domination and eventual $\Omega(g_n)$ realizability have the same criterion, after rescaling the law. A finite omitted prefix can also be met by adding a sufficiently large constant to the variable.

## O.3. Proofs of the feasibility theorems

### O.3.1. A uniform binomial kernel bound

**Lemma O1.** If $B\sim\operatorname{Bin}(n,t)$, $2\le k\le n$, and $r=k/n$, then

$$
\mathbb P(B\ge k)
\le\min\left\{1,\frac{n(n-1)t^2}{k(k-1)}\right\}
\le\min\{1,2(t/r)^2\}.
\tag{O.3}
$$

Indeed, on $\{B\ge k\}$ one has $B(B-1)\ge k(k-1)$, while $\mathbb E[B(B-1)]=n(n-1)t^2$. The coefficient after division by $(t/r)^2$ is $(n-1)k/[n(k-1)]\le2$; also every probability is at most one.

Let $S(x)=\mathbb P_F(X>x)$, $x\ge0$. Layer cake and independence give

$$
M_j(F)=\int_0^\infty
\mathbb P\{\operatorname{Bin}(n_j,S(x))\ge k_j\}\,dx.
\tag{O.4}
$$

Put $B_F(p)=\int_0^\infty\min\{1,2(S(x)/p)^2\}\,dx$. This is nonincreasing in $p$. If $F$ meets the targets and $r_j\ge p$, then $g_j\le B_F(r_j)\le B_F(p)$. Therefore $H(p)\le B_F(p)$; no interchange of a supremum and an integral is being asserted.

For $t\in[0,1]$ and $a=\sqrt2t$, direct integration yields

$$
\int_0^1\min\{1,2(t/p)^2\}\,dp
=\begin{cases}2a-a^2,&0\le a\le1,\\1,&a\ge1,
\end{cases}
\quad\le2\sqrt2t.
\tag{O.5}
$$

The integrands are nonnegative, so Tonelli's theorem applies before any finiteness assertion. Equations (O.4)--(O.5) give $I\le2\sqrt2\int_0^\infty S(x)\,dx=2\sqrt2\mathbb E X$. This proves necessity and the lower bound in (O.1).

### O.3.2. A common distribution for all targets

Assume $I<\infty$. Monotonicity implies $H(p)<\infty$ for every $p>0$. Let $U$ be uniform on $(0,1)$ and set

$$
X=5H(U/2).
\tag{O.6}
$$

Then $X$ is measurable, finite almost surely, and $\mathbb E X=10\int_0^{1/2}H(p)\,dp\le10I$. Fix a target with $g_j>0$. If $r_j\ge1/2$, (O.6) gives $X\ge5g_j$ almost surely, and the constraint holds.

If $r_j<1/2$, then $\mathbb P(X\ge5g_j)\ge2r_j$. The number of sample observations at least $5g_j$ stochastically dominates a binomial variable $B$ with mean $v=2k_j\ge4$ and second moment at most $v^2+v$. The Paley--Zygmund inequality gives

$$
\mathbb P(B\ge k_j)\ge\frac14\frac{v}{v+1}\ge\frac15.
\tag{O.7}
$$

For completeness, the inequality follows from Cauchy--Schwarz applied to $B\mathbf1_{B>v/2}$: at least $v/2$ of the first moment remains on that event, so its probability is at least $v^2/(4\mathbb E B^2)$. The strict event is contained in $\{B\ge k_j\}$. Consequently the expected order statistic is at least $5g_j/5=g_j$. A zero target needs no separate counting argument. The same distribution (O.6) satisfies every task, proving sufficiency.

### O.3.3. Higher population moments

Suppose $s\ge1$ and $\mathbb E X^s<\infty$. The increasing power map commutes with ordering. Jensen's inequality gives

$$
\mathbb E (X^s)_{n_j-k_j+1:n_j}
=\mathbb E X_{n_j-k_j+1:n_j}^s
\ge M_j(F)^s\ge g_j^s.
$$

Apply the necessary part of Theorem O1 to $Y=X^s$. Since the envelope of the powered targets is $H^s$, it follows that $I_s\le2\sqrt2\mathbb E X^s$. Conversely use (O.6); its constraints remain valid by (O.7), and

$$
\mathbb E X^s=2\cdot5^s\int_0^{1/2}H(p)^s\,dp\le2\cdot5^s I_s.
$$

This proves Theorem O2.

## O.4. A sharp first-order budget when all ranks grow

**Theorem O3 (uniform high-rank budget).** Suppose $k_j\ge m\ge2$ for every task. Define

$$
A_m=1+\int_0^1 e^{m(1-z)}z^{m-2}\,dz.
$$

For every $a=1+\delta>1$, set $\varepsilon_m=\exp\{-m\delta^2/(2a)\}$. For every fixed real $s\ge1$,

$$
\frac{I_s}{A_m}\le\mu_s^*
\le\frac{a}{(1-\varepsilon_m)^s}I_s.
\tag{O.8}
$$

Furthermore $A_m\to1$. Choosing $\delta=\sqrt{4\log m/m}$ makes the upper factor tend to one. Thus, uniformly over all task families with minimum rank at least $m$ and $0< I_s<\infty$,

$$
\frac{\mu_s^*}{I_s}\longrightarrow1\qquad(m\to\infty).
\tag{O.9}
$$

The ratio in (O.9) is not defined when $I_s=0$ or $I_s=\infty$.

**Proof.** Define the nondecreasing kernel

$$
h_m(z)=\begin{cases}e^{m(1-z)}z^m,&0\le z<1,\\1,&z\ge1.
\end{cases}
$$

If $0< t< r=k/n$, the exponential Markov bound, with parameter $\log(r/t)$, gives

$$
\mathbb P\{\operatorname{Bin}(n,t)\ge k\}
\le [e^{1-t/r}(t/r)]^k\le h_m(t/r).
\tag{O.10}
$$

The first inequality uses $(1+t(e^u-1))^n\le\exp(nt(e^u-1))$. The second follows from $k\ge m$ and $ze^{1-z}\le1$ for $0< z<1$. The cases $t=0$ and $t\ge r$ follow directly.

Repeat the envelope domination argument from Section O.3 with $h_m$ in place of the quadratic kernel. For $t>0$, changing variables $z=t/p$ gives

$$
\int_0^1 h_m(t/p)\,dp
\le\int_0^\infty h_m(t/p)\,dp
=t\int_0^\infty\frac{h_m(z)}{z^2}\,dz
=tA_m.
\tag{O.11}
$$

For $t=0$ both sides vanish. Tonelli implies $I\le A_m\mathbb E X$; applying this argument to $X^s$ and Jensen proves the lower bound in (O.8). For $m\ge2$, the integrand defining $A_m-1$ is bounded by $e^{2(1-z)}\le e^2$ and tends to zero for each $0< z<1$. Dominated convergence proves $A_m\to1$.

For the upper bound it suffices to consider $I_s<\infty$; otherwise the bound is vacuous. Construct

$$
X=\frac{H(U/a)}{1-\varepsilon_m}.
\tag{O.12}
$$

Its $s$th moment is at most $aI_s/(1-\varepsilon_m)^s$. If $ar_j\ge1$, then $X\ge g_j/(1-\varepsilon_m)$ almost surely. If $ar_j<1$, that threshold is reached with probability at least $ar_j$. A corresponding binomial count has mean $ak_j$ and

$$
\mathbb P(B< k_j)\le\exp\{-k_j\delta^2/(2a)\}\le\varepsilon_m.
\tag{O.13}
$$

To verify the lower-tail bound used here, exponential Markov for a binomial variable of mean $v$ gives $\mathbb P(B\le(1-\eta)v)\le\exp(-v\eta^2/2)$ for $0<\eta<1$: apply Markov to the negative exponential with parameter $-\log(1-\eta)$ and use $\eta+(1-\eta)\log(1-\eta)\ge\eta^2/2$, whose derivative comparison is $-\log(1-\eta)\ge\eta$. Take $v=ak_j$ and $\eta=\delta/a$. Thus (O.12) satisfies all expected-order constraints. Finally, the stated choice of $\delta$ has $a\to1$ and $m\delta^2/(2a)=2\log m/a\to\infty$, proving (O.9). $\square$

**Corollary O3.1 (tail budgets).** For a schedule with $k_n\to\infty$, let $I_{s,N}$ and $\mu^*_{s,N}$ denote the envelope integral and optimum for the tasks $n\ge N$. If these integrals are positive and finite for all sufficiently large $N$, then $\mu^*_{s,N}/I_{s,N}\to1$. Indeed the minimum rank on that tail tends to infinity, so Theorem O3 applies. Each tail is optimized separately: optimizing or near-optimizing laws may depend on $N$. This corollary does not assert that one law simultaneously attains every tail optimum.

## O.5. Exact minimum mean and finite certificates

### O.5.1. An exact survival-measure representation

For every task define

$$
T_j(p)=\mathbb P\{\operatorname{Bin}(n_j,p)\ge k_j\},\qquad
b_j(p)=T_j(p)/p\ (p>0),\qquad b_j(0)=0.
\tag{O.14}
$$

Because $k_j\ge2$, $b_j$ is a polynomial continuous on $[0,1]$, and $b_j(1)=1$.

**Lemma O2 (law--measure equivalence).** Every nonnegative finite-mean law defines a finite measure $\nu_F$ on $(0,1]$ by

$$
\nu_F(A)=\int_0^\infty S(x)\mathbf1_{\{S(x)\in A\}}\,dx.
\tag{O.15}
$$

Its mass is $\mathbb E X$, and $\int b_j\,d\nu_F=M_j(F)$. Conversely, every finite measure $\nu$ on $(0,1]$ defines a genuine nonnegative law through

$$
Q_\nu(u)=\int_{[u,1]}\frac{\nu(dp)}p,\qquad X=Q_\nu(U),\quad0< u<1,
\tag{O.16}
$$

with $\mathbb E X=\nu((0,1])$ and $M_j(F)=\int b_j\,d\nu$.

**Proof.** Formula (O.15) is the pushforward of the finite measure $S(x)\,dx$, ignoring the zero set of $S$. The mass identity and (O.4) prove the first assertions. In (O.16), $Q_\nu$ is nonincreasing, measurable, and at most $\nu((0,1])/u$, hence finite for every $u>0$. Tonelli gives $\int_0^1Q_\nu(u)\,du=\nu((0,1])$. Ordering a nonincreasing transform reverses the order of the uniform sample, including ties. The $k_j$th smallest uniform observation is at most $p$ with probability $T_j(p)$, so another application of Tonelli gives the order-expectation identity. Finally,

$$
Q_{\nu_F}(u)=\int_0^\infty\mathbf1_{\{S(x)\ge u\}}\,dx
$$

is a generalized inverse of $S$, up to a null set of uniform levels. Thus $Q_{\nu_F}(U)$ has law $F$; in particular, $\nu_F$ determines $F$. $\square$

**Theorem O4 (attained mean optimization).** If $I<\infty$, then

$$
\mu^*=\min_{\nu\ge0}\left\{\nu([0,1]):
\int b_j\,d\nu\ge g_j\text{ for every }j\in J\right\}.
\tag{O.17}
$$

The optimization is over finite nonnegative Borel measures. An optimal measure has no atom at zero and reconstructs a law attaining the minimum. For every finite or countable family, including infeasible families, the value in $[0,\infty]$ equals

$$
\sup\left\{\sum_j\lambda_jg_j:
\lambda_j\ge0,\ \lambda\text{ has finite support},\
\sum_j\lambda_jb_j(p)\le1\text{ for all }p\in[0,1]\right\}.
\tag{O.18}
$$

For $d$ constraints the dual supremum is a maximum, and an optimal measure can be chosen with at most $d$ positive probability support points. Its reconstructed random variable has at most $d+1$ values, including a possible zero value. Theorem O4 concerns the mean budget. Section O.9 proves higher-moment attainment by a different argument, without a finite-support assertion.

### O.5.2. Finite constraints: separation and support

Suppose first $J=\{1,\ldots,d\}$, $d\ge1$. Lemma O2 proves exact equivalence with (O.17): mass at zero can be discarded because every $b_j(0)=0$. The measure $(\max_jg_j)\delta_1$ is feasible. Measures with mass bounded by this finite number on compact $[0,1]$ form a weakly compact set; the continuous constraints are closed. Hence a minimum exists.

Write $B(p)=(b_1(p),\ldots,b_d(p))$. For $c\ge0$, define

$$
K_c=c\operatorname{conv}\bigl(\{0\}\cup B([0,1])\bigr)-\mathbb R_+^d.
$$

This is precisely the set of vectors dominated componentwise by moments of a measure of mass at most $c$. Normalize the measure by $c$, putting unused mass at the origin of moment space; conversely a convex combination gives a finite measure. The case $c=0$ is immediate. The convex hull is compact by continuity and finite-dimensional Carathéodory; its sum with the closed cone is closed. Thus $K_c$ is closed and convex.

If $c<\mu^*$, strict separation of $g$ from $K_c$ supplies a nonzero vector $\lambda$ with $\lambda\cdot g>\sup_{v\in K_c}\lambda\cdot v$. The downward rays in $K_c$ force $\lambda\ge0$. Set $h=\max_{p\in[0,1]}\lambda\cdot B(p)$. Because $B(1)=(1,\ldots,1)$, $h\ge\sum_j\lambda_j>0$. The separated supremum is $ch$, so $\lambda/h$ is dual feasible and has value greater than $c$. Taking $c\uparrow\mu^*$ and integrating the dual inequality against any primal feasible measure proves strong duality. If all targets vanish, both values are zero directly. The dual feasible set is compact: it is closed and evaluation at $p=1$ implies $\sum_j\lambda_j\le1$. Thus the dual attains its maximum.

Let $\nu^*,\lambda^*$ be primal and dual optimizers with positive value. The gap decomposes as

$$
0=\int\bigl(1-\lambda^*\cdot B(p)\bigr)\nu^*(dp)
+\sum_j\lambda_j^*\left(\int b_j\,d\nu^*-g_j\right).
\tag{O.19}
$$

All terms are nonnegative. Therefore $\nu^*$ is supported on the compact contact set $C=\{p:\lambda^*\cdot B(p)=1\}$, which excludes zero. Its normalized moment vector belongs to $\operatorname{conv}(B(C))$, a set in an affine hyperplane of dimension at most $d-1$. Carathéodory represents that vector with at most $d$ points of $B(C)$. Assigning the corresponding weights times $\mu^*$ preserves all moments and the total mass. In the zero-value case the zero measure suffices. Formula (O.16) has at most $d$ jumps and hence at most $d+1$ levels, proving the support assertion with its stated distinction between probability breakpoints and values of $X$.

### O.5.3. Countably many constraints

Enumerate an infinite $J$ by positive integers. Let $c_d$ be the optimal mean for its first $d$ tasks and $c=\sup_dc_d$. If $c<\infty$, choose finite-subsystem optimizers $\nu_d$. Their masses are bounded by $c$. Weak compactness on $[0,1]$ gives a convergent subsequence; its limit $\nu$ has mass $c$, since the masses $c_d$ tend to $c$. For every fixed $j$, all sufficiently late measures meet its constraint. Continuity of $b_j$ shows that $\nu$ meets it as well. Removing an atom at zero would preserve every constraint and lower the cost below $c$, contradicting the lower bounds $c_d$. Thus $\nu(\{0\})=0$, and Lemma O2 yields a genuine optimum of mean $c$.

If $c=\infty$, no law of finite mean can meet all tasks. Every finite-support dual vector is included in some finite initial subsystem; finite strong duality therefore makes (O.18) equal to $c$ in both cases. Theorem O1 identifies finiteness of this value exactly with $I<\infty$. The empty family is immediate. This proves Theorem O4. An infinitely supported dual optimizer is neither needed nor asserted.

## O.6. Exact certificates

### O.6.1. One target

For $(n,k,g)=(3,2,1)$, $b(p)=3p-2p^2\le9/8$, attained at $p=3/4$. The law placing probability $3/4$ at $32/27$ and the remainder at zero has mean $8/9$ and target expectation one. The dual multiplier $8/9$ is certified by

$$
1-\frac89(3p-2p^2)=\frac{(4p-3)^2}{9}\ge0.
$$

Thus $\mu^*=8/9$. This checks the reduction against a classical type of single-order-statistic extremal problem; it is not an independent novelty claim.

### O.6.2. Two probability breakpoints are necessary

Take targets $(n_1,k_1,g_1)=(2,2,11/12)$ and $(n_2,k_2,g_2)=(4,2,157/144)$. Then

$$
b_1(p)=p,\qquad b_2(p)=6p-8p^2+3p^3.
$$

The measure $\nu^*=\tfrac12\delta_{5/6}+\tfrac12\delta_1$ has mass one and meets both targets with equality. The multipliers $(13/25,12/25)$ satisfy

$$
1-\frac{13}{25}p-\frac{12}{25}(6p-8p^2+3p^3)
=\frac{(1-p)(6p-5)^2}{25}\ge0,\quad0\le p\le1,
\tag{O.20}
$$

and their weighted target sum is one. Thus $\mu^*=1$. Reconstruction gives

$$
\mathbb P(X=1/2)=1/6,\qquad \mathbb P(X=11/10)=5/6.
$$

The expected minimum of two observations is $11/12$. The second-largest of four is $11/10$ with probability $\mathbb P\{\operatorname{Bin}(4,5/6)\ge2\}=425/432$, giving expectation $1/2+(3/5)(425/432)=157/144$.

This optimizer is unique. Complementarity confines any optimal measure to $\{5/6,1\}$. Both multipliers are positive, so both constraints bind. Total mass one and first moment $11/12$ force mass $1/2$ at each point. Lemma O2 then makes the law unique as well. A single probability breakpoint cannot suffice, so the $d$-breakpoint bound is attained at $d=2$.

## O.7. Growth schedules and the infinitely-often distinction

### O.7.1. A monotone comparison clock

**Corollary O7.1.** Suppose $q_n>0$, $q_n\downarrow0$, and $cq_n\le k_n/n\le Cq_n$ eventually for constants $0< c\le C<\infty$, with $2\le k_n\le n$. For nondecreasing finite targets $g_n\ge0$, the existence of one law with finite $s$th moment, $s\ge1$, and eventual $M_n(F)\ge g_n$ is equivalent to

$$
\sum_n g_n^s(q_n-q_{n+1})<\infty.
\tag{O.21}
$$

**Proof.** Discard a finite prefix so that the rank comparison holds at every remaining index; all envelopes and sums in this proof are taken over that common tail. Let $H_q(p)=\sup(\{g_n:q_n\ge p\}\cup\{0\})$, defined for all $p>0$. Except at countably many endpoints it equals $g_n$ on $(q_{n+1},q_n]$, so $\int_0^\infty H_q(p)^s\,dp=\sum_n g_n^s(q_n-q_{n+1})$. Repeated values of $q_n$ give intervals of length zero and cause no change. Rank comparability gives $H_q(p/c)\le H(p)\le H_q(p/C)$. Change variables. The portion of the $q$-envelope away from zero is bounded because only finitely many indices exceed a positive threshold. Finiteness is therefore equivalent to $I_s<\infty$, and Theorem O2 applies. $\square$

For $k_n=\lceil n^\alpha\rceil$, $0<\alpha<1$, the criterion is $\sum_n g_n^s n^{\alpha-2}<\infty$. The target $g_n=n^{(1-\alpha)/s}/(\log n)^{\gamma/s}$ is eventually nondecreasing and is feasible exactly when $\gamma>1$. For $k_n\asymp n/\log n$ and $g_n=(\log n)/(\log\log n)^\gamma$, the finite-mean criterion likewise has threshold $\gamma>1$. These conclusions follow by the mean-value theorem for the comparison clocks and the ordinary logarithmic series test. For fixed $k\ge2$, taking $q_n=k/n$ recovers the convergence criterion of [1]; recovery of that known special case is a consistency check.

### O.7.2. Infinitely many sample sizes

**Proposition O7.2.** Let $r_n=k_n/n\to0$, now allowing $k_n=1$, and let $g_n>0$ be finite. For every fixed $s\ge1$, there is a nonnegative law with finite $s$th moment satisfying $M_n(F)\ge g_n$ for infinitely many $n$ if and only if

$$
\liminf_{n\to\infty}r_ng_n^s=0.
\tag{O.22}
$$

Here $1\le k_n\le n$ throughout.

**Proof.** For every integrable nonnegative $X$ and $t>0$, pointwise

$$
X_{n-k_n+1:n}\le t+\frac1{k_n}\sum_{i=1}^nX_i\mathbf1_{X_i>t}.
$$

Thus $r_nM_n(F)\le r_nt+\mathbb E[X\mathbf1_{X>t}]\to0$ after taking $n\to\infty$ and then $t\to\infty$. Apply this to $X^s$ and use Jensen to obtain $r_nM_n(F)^s\to0$, proving necessity.

Conversely choose an increasing subsequence $n_j$ with $r_{n_j}<1/2$ and $r_{n_j}g_{n_j}^s\le2^{-j}$. Set $X=\sup_j6g_{n_j}\mathbf1_{U\le2r_{n_j}}$. Nonnegative summation bounds its $s$th moment by $2\cdot6^s\sum_jr_{n_j}g_{n_j}^s<\infty$, so the supremum is finite almost surely. At a selected task the threshold $6g_{n_j}$ is reached with probability at least $2r_{n_j}$. Formula (O.7), now with mean $2k_{n_j}\ge2$, gives success probability at least $1/6$. Hence the expected order statistic is at least $g_{n_j}$. $\square$

Condition (O.22) and the envelope integral address different quantifiers. One cannot replace simultaneous or eventual domination by infinitely-often domination in Theorems O1--O3.

## O.8. Why the maximum is different

The exclusion $k_j\ge2$ has both a growth and an optimization meaning. For a growth counterexample let $X=Q(U)$, where

$$
Q(u)=\begin{cases}[u(\log(1/u))^2]^{-1},&0< u\le e^{-2},\\0,&e^{-2}< u<1.
\end{cases}
$$

This is nonincreasing and has mean $1/2$. For sufficiently large $n$, the minimum uniform density yields

$$
\mathbb E\max_{i\le n}X_i
\ge n(1-1/n)^{n-1}\int_0^{1/n}Q(u)\,du
\ge\frac{n}{4\log n}.
$$

For tasks starting at sufficiently large $n$, with $r_n=1/n$ and $g_n=n/(4\log n)$, the envelope is comparable near zero to $1/[p\log(1/p)]$ and has infinite integral. Indeed choose $n=\lfloor1/p\rfloor$ for a matching lower bound, and use monotonicity for the upper bound. Thus Theorem O1 cannot be extended to all maxima.

There is also a precise compactification obstruction. For $k=1$, the continuous extension of $T_{n,1}(p)/p$ has value $n$ at zero. Consider the tasks $\mathbb E\max_{i\le n}X_i\ge n$ for every $n\ge1$. Every finite prefix $n\le N$ has infimum mean one: the lower bound follows from $\mathbb E\max\le n\mathbb E X$, and a two-point law with success probability $p$ and positive value

$$
a_p=\max_{1\le n\le N}\frac{n}{1-(1-p)^n}
$$

is feasible with $pa_p\to1$ as $p\downarrow0$. For $N\ge2$ the infimum is not attained. A law of mean one has $\mathbb E\max(X_1,X_2)=2-\mathbb E\min(X_1,X_2)<2$, because positive mean implies $\mathbb P(X>t)>0$ for some $t>0$, and $\mathbb E\min\ge t\mathbb P(X>t)^2>0$.

No integrable law meets the infinite family, since the truncation argument in Proposition O7.2 gives $\mathbb E\max_{i\le n}X_i/n\to0$, a known maximum-growth fact also discussed in [1,7]. Yet the compactified measure $\delta_0$ has mass one and meets every relaxed constraint. Its mass at zero cannot be reconstructed as a genuine finite-mean law. In contrast, every nonmaximum kernel vanishes at zero, which is exactly what permits its removal in Theorem O4. These examples identify a genuine boundary, without claiming a new theorem about the classical $o(n)$ growth of maxima.

## O.9. All ranks above the first-moment endpoint

The first-moment obstruction in Section O.8 disappears as soon as a population moment of order strictly greater than one is required. This section allows all ranks $1\le k_j\le n_j$, including arbitrary mixtures of maxima and nonmaxima. Targets remain finite and nonnegative, and a single law must meet every task. The definitions of $r_j,H,I_s$, and $\mu_s^*$ are unchanged.

### O.9.1. A complete criterion including maxima

**Theorem O5 (all ranks, $s>1$).** Fix a real $s>1$ and a finite or countable family with $1\le k_j\le n_j$. There exists a nonnegative law with $\mathbb E X^s<\infty$ satisfying all the expected-order constraints if and only if $I_s<\infty$. Moreover,

$$
\left(\frac{s-1}{s}\right)^s I_s
\le\mu_s^*\le2\cdot6^s I_s.
\tag{O.23}
$$

These constants are not asserted optimal. The restriction $s>1$ cannot be replaced by $s=1$ for unrestricted ranks, by Section O.8.

**Proof of necessity.** Let $Q$ be the nonnegative decreasing quantile of a feasible law, so $X$ has the distribution of $Q(U)$ and $\int_0^1Q(u)^s\,du=\mathbb E X^s$. The first binomial moment gives, for every $k\ge1$,

$$
\mathbb P\{\operatorname{Bin}(n,t)\ge k\}\le\min\{1,t/r\},
\qquad r=k/n.
$$

Tonelli and the quantile--survival identity therefore yield

$$
M_j(F)\le\int_0^\infty\min\{1,S(x)/r_j\}\,dx
=\frac1{r_j}\int_0^{r_j}Q(u)\,du.
\tag{O.24}
$$

The equality follows from $\int_0^rQ(u)\,du=\int_0^\infty\min\{r,S(x)\}\,dx$. The Hardy average $\mathcal H Q(p)=p^{-1}\int_0^pQ(u)\,du$ is nonincreasing because $Q$ is nonincreasing. Consequently $H(p)\le\mathcal H Q(p)$, using the same pointwise envelope argument as before.

For clarity, the required classical Hardy bound is derived here. First take a bounded nonnegative function $f$ and write $A(p)=\int_0^pf(u)\,du$. Integration by parts, followed by Hölder's inequality, gives

$$
\int_0^1(A(p)/p)^s\,dp
\le\frac{s}{s-1}\int_0^1(A(p)/p)^{s-1}f(p)\,dp
\le\frac{s}{s-1}\|\mathcal H f\|_s^{s-1}\|f\|_s.
\tag{O.25}
$$

The boundary contribution at one is nonpositive, and that at zero vanishes for bounded $f$. If the Hardy norm is zero the claim is immediate; otherwise division gives $\|\mathcal H f\|_s\le s\|f\|_s/(s-1)$. Apply this to $f=\min\{Q,L\}$ and let $L\to\infty$, using monotone convergence. It follows that $I_s\le(s/(s-1))^s\mathbb E X^s$, proving necessity and the lower budget bound.

**Proof of sufficiency.** If $I_s<\infty$, put $X=6H(U/2)$. Its $s$th moment is at most $2\cdot6^sI_s$. For $r_j\ge1/2$ the target threshold $6g_j$ is met almost surely. For $r_j<1/2$ it is met with probability at least $2r_j$. The binomial count then has mean $2k_j\ge2$, so the argument of (O.7) gives probability at least $1/6$ of at least $k_j$ successes. Hence $M_j(F)\ge g_j$ for every positive target; zero targets are automatic. The same construction covers the whole family. $\square$

Theorem O5 adds a genuine boundary statement to Theorems O1--O2: arbitrary mixtures of maximum and nonmaximum tasks obey the same explicit criterion for every fixed $s>1$. It does not assert an analogous endpoint theorem at $s=1$, or an optimal uniform constant as $s\downarrow1$.

### O.9.2. Unique optimal populations and convergent finite approximations

The mean-weighted measure in Section O.5 linearizes the first moment. For higher moments a different space supplies strict convexity and compactness. Let $\mathcal C_s$ be the cone of equivalence classes in $L^s(0,1)$ with a nonnegative nonincreasing representative. For a task $(n_j,k_j)$ define the beta density

$$
w_j(u)=\frac{n_j!}{(k_j-1)!(n_j-k_j)!}
u^{k_j-1}(1-u)^{n_j-k_j},\qquad0< u<1.
\tag{O.26}
$$

This is a bounded nonnegative polynomial with integral one. Ordering a decreasing quantile shows $M_j(F)=\int_0^1Q(u)w_j(u)\,du$. Thus the moment problem is exactly

$$
\mu_s^*=\inf\left\{\|q\|_s^s:q\in\mathcal C_s,
\ \int_0^1q(u)w_j(u)\,du\ge g_j\text{ for every }j\right\}.
\tag{O.27}
$$

Every admissible $q$ is realized by $q(U)$, with a choice of representative on a null set immaterial.

**Theorem O6 (attainment, uniqueness, and approximation).** Under Theorem O5's hypotheses and $I_s<\infty$, problem (O.27) has a unique minimizer up to equality almost everywhere. Consequently the optimal probability law is unique. For an infinite enumerated family, let $q_d$ minimize the first $d$ constraints and set $c_d=\|q_d\|_s^s$. Then $c_d\uparrow\mu_s^*$ and $q_d\to q_*$ strongly in $L^s(0,1)$. For $s\ge2$ the following explicit bound holds:

$$
\|q_d-q_*\|_s^s\le2^{s-1}(\mu_s^*-c_d).
\tag{O.28}
$$

More generally, bounded optimal costs of all finite prefixes are equivalent to the existence of a finite-moment law for all tasks. The equality $\mu_s^*=\sup_dc_d$ holds in $[0,\infty]$. For a finite family, the approximation statement is interpreted as eventual constancy after all constraints have been included.

**Proof of attainment.** The cone $\mathcal C_s$ is convex and norm closed. To see closedness, a norm-convergent sequence has a subsequence converging almost everywhere. Choose a common set of full measure on which all chosen representatives are nonnegative and monotone and convergence holds. The limiting function is monotone on this set and has a monotone representative on $(0,1)$, obtained by taking one-sided limits through the full-measure set. The representative is finite at every interior point where necessary after alteration on a null set; integrability excludes an infinite interval. Thus the limit remains in the cone. A norm-closed convex set in a Banach space is weakly closed.

For $1< s<\infty$, $L^s(0,1)$ is reflexive. Its norm-bounded closed balls are weakly compact. Each constraint in (O.27) is weakly closed because $w_j\in L^{s/(s-1)}$. The feasible set is nonempty by Theorem O5. Intersect it with a sufficiently large closed ball and minimize the weakly lower semicontinuous norm. This produces an optimizer. Strict convexity of $\|q\|_s^s$ makes the optimizer unique almost everywhere. Conversely, a probability law determines its decreasing quantile almost everywhere, so uniqueness in the cone is exactly uniqueness of the law. The empty or zero-target case is the zero law.

**Proof of finite-prefix convergence.** Each finite prefix is feasible by a sufficiently large constant quantile. Its minimum is attained uniquely by the preceding compactness and strict-convexity argument. Let $c=\sup_dc_d$. If $c<\infty$, a weakly convergent subsequence of the bounded $q_d$ has a limit $q$ in $\mathcal C_s$. Every fixed constraint holds eventually along that subsequence, hence also in the limit. Weak lower semicontinuity gives $\|q\|_s^s\le c$, while any globally feasible quantile has norm cost at least every $c_d$. Thus $q=q_*$ and $\mu_s^*=c$. If $c=\infty$, no finite-moment law can be globally feasible. This proves the extended-value equality and the bounded-cost equivalence.

It remains to verify strong convergence without relying on a weak limit alone. The midpoint $(q_d+q_*)/2$ is feasible for the first $d$ constraints, so its norm cost is at least $c_d$. For $s\ge2$, the scalar Clarkson inequality integrated over $(0,1)$ gives

$$
\left\|\frac{q_d+q_*}{2}\right\|_s^s
+\left\|\frac{q_d-q_*}{2}\right\|_s^s
\le\frac{c_d+\mu_s^*}{2}.
$$

Rearranging proves (O.28). The scalar inequality for nonnegative arguments follows, for $0\le t\le1$, by differentiating $(1+t)^s+(1-t)^s-2-2t^s$: its derivative is nonnegative because $(1+t)^{s-1}\ge(1-t)^{s-1}+(2t)^{s-1}\ge(1-t)^{s-1}+2t^{s-1}$. Rescale by half the sum of the two arguments; the zero-sum case is immediate.

For $1< s<2$, Taylor's integral formula, using the lower curvature bound on the interval between nonnegative $a,b$, gives

$$
\frac{a^s+b^s}{2}-\left(\frac{a+b}{2}\right)^s
\ge\frac{s(s-1)}8\frac{(a-b)^2}{(a+b)^{2-s}}.
\tag{O.29}
$$

The quotient is set to zero at $a=b=0$. Indeed the second derivative of $x^s$ is at least $s(s-1)(a+b)^{s-2}$ on that interval; subtracting the corresponding quadratic leaves a convex function, whose midpoint gap is nonnegative. Endpoint zero follows by continuity. Integrate (O.29), use midpoint feasibility, and then Hölder to obtain

$$
\|q_d-q_*\|_s^2
\le\frac{4(\mu_s^*-c_d)}{s(s-1)}
\|q_d+q_*\|_s^{2-s}.
\tag{O.30}
$$

For the Hölder step, write $|a-b|^s$ as the product of $[(a-b)^2/(a+b)^{2-s}]^{s/2}$ and $(a+b)^{s(2-s)/2}$. The second norm in (O.30) stays bounded, so the right side tends to zero. This completes the strong-convergence proof for every $s>1$. $\square$

The compactness proof also applies to any countable collection of fixed kernels in $L^{s/(s-1)}$, provided the corresponding monotone-quantile constraints are feasible with bounded finite-prefix costs. This is an application of standard reflexive convex optimization, not a new compactness principle. Formula (O.26) makes the application exact for the present iid order-statistic problem. Quantitative strong convergence controls the optimizers themselves, not only the monotone sequence of optimum values; the coupled variables $q_d(U)$ converge to $q_*(U)$ in $L^s$.


# Part H. The sharp uniform high-rank budget rate

## H.1. Main result

For a finite or countable family of nonnegative expected-order-statistic lower targets $(n_j,k_j,g_j)$, use the original definitions

\[
r_j=k_j/n_j,\quad
H(p)=\sup(\{g_j:r_j\ge p\}\cup\{0\}),\quad
I_s=\int_0^1H(p)^s\,dp,
\]

and let $\mu_s^*$ be the minimum population $s$th moment of one nonnegative iid law meeting every target. For fixed real $s\ge 1$ and integer $m\ge 2$, define

\[
C_{s,m}=
\sup\left\{\frac{\mu_s^*}{I_s}:
k_j\ge m\text{ for every }j,\quad0< I_s<\infty\right\}.
\tag{H.1}
\]

**Theorem H.1 (sharp uniform high-rank rate).** For every fixed real $s\ge 1$,

\[
\boxed{\qquad
\lim_{m\to\infty}
\frac{C_{s,m}-1}{\sqrt{\log m/m}}=1.
\qquad}
\tag{H.2}
\]

The supremum may be restricted to finite families without changing this asymptotic. Indeed, **one-task families** already attain the lower asymptotic: use rank $k=m$ and let the sample size $n$ tend to infinity before sending $m$ to infinity. The logarithmic loss in the uniform high-rank upper bound is therefore necessary, and its optimal first-order coefficient is exactly one.

This is a statement for each fixed $s$; no uniformity over moment orders $s=s_m$ is claimed. It concerns the worst optimal **budget**, not convergence of individual empirical order statistics.

## H.2. Universal upper bound with coefficient one

The common-quantile envelope construction gives, for every $\delta>0$,

\[
\frac{\mu_s^*}{I_s}
\le \frac{1+\delta}{(1-\varepsilon_m)^s},
\qquad
\varepsilon_m=
\exp\left\{-\frac{m\delta^2}{2(1+\delta)}\right\}.
\tag{H.3}
\]

This is a simultaneous-family bound and uses one common quantile construction. Take

\[
\delta_m=\sqrt{\log m/m}.
\]

Then

\[
\log(\sqrt m\,\varepsilon_m)
=\frac{\delta_m\log m}{2(1+\delta_m)}\longrightarrow0,
\]

because $(\log m)^{3/2}/\sqrt m\to0$. Therefore

\[
\varepsilon_m=m^{-1/2}(1+o(1))=o(\delta_m).
\]

For fixed $s$, expansion of the right side of (H.3) gives

\[
C_{s,m}\le1+\delta_m+o(\delta_m).
\tag{H.4}
\]

Only the matching lower bound remains to be proved.

## H.3. A one-task variational formula and the Poisson limit

Fix an integer $m\ge 2$. For $n>m$, the rank-$m$ quantile kernel is

\[
w_{n,m}(u)=\frac{n!}{(m-1)!(n-m)!}
u^{m-1}(1-u)^{n-m},\qquad0< u<1.
\]

For any decreasing nonnegative population quantile $Q$, its task expectation equals $\int_0^1 Qw_{n,m}$. Rescale to the positive half-line by

\[
f_{n,m}(x)=\frac1n w_{n,m}(x/n)\mathbf1_{(0,n)}(x).
\tag{H.5}
\]

Explicitly,

\[
f_{n,m}(x)=
\frac{n!}{(n-m)!n^m}
\frac{x^{m-1}}{(m-1)!}(1-x/n)^{n-m}
\mathbf1_{(0,n)}(x).
\]

Define the positive linear-functional norm on the nonnegative nonincreasing cone by

\[
S_s(f)=\sup\left\{\int_0^\infty F(x)f(x)\,dx:
F\ge0,\ F\text{ nonincreasing},\ \|F\|_{L^s}\le1\right\}.
\tag{H.6}
\]

For $s=1$, the conjugate exponent is infinity. For $s>1$, write $q=s/(s-1)$. Hölder's inequality gives the stability estimate

\[
|S_s(f)-S_s(g)|\le\|f-g\|_{L^q},
\tag{H.7}
\]

with the usual infinity-norm interpretation at $s=1$.

For a single task $(n,m,g)$ with $g>0$, homogeneity gives

\[
\mu_s^*(n,m,g)
=\frac{g^s}{n S_s(f_{n,m})^s},\qquad
\frac{\mu_s^*(n,m,g)}{I_s}
=\frac1{m S_s(f_{n,m})^s}.
\tag{H.8}
\]

To verify the scaling, set $F(x)=Q(x/n)$ on $(0,n)$ and zero afterwards. Then the task expectation is $\int Ff_{n,m}$, while $\|F\|_s^s=n\|Q\|_s^s$. Conversely, any nonnegative decreasing $F$ can be truncated to zero past $n$; this keeps the function nonincreasing, leaves the objective unchanged, and cannot increase its norm. Thus the half-line supremum is exactly the finite-interval supremum. Taking arbitrarily close maximizers proves (H.8) even without an attainment assumption.

Now define the gamma density and its distribution function

\[
f_m(x)=\frac{e^{-x}x^{m-1}}{(m-1)!},\qquad
T_m(x)=\int_0^xf_m(t)\,dt
=\mathbb P\{\operatorname{Pois}(x)\ge m\}.
\tag{H.9}
\]

For fixed $m$, $f_{n,m}$ converges locally uniformly to $f_m$. For every $n\ge 2m$,

\[
0\le f_{n,m}(x)
\le\frac{x^{m-1}}{(m-1)!}e^{-x/2},\qquad x>0.
\tag{H.10}
\]

Indeed the factorial prefactor is at most one, and $(1-x/n)^{n-m}\le\exp[-(1-m/n)x]\le e^{-x/2}$ on its support. The right side of (H.10) belongs to every finite $L^q$, and tends uniformly to zero at infinity. Consequently the convergence holds in every $L^q$, $1\le q<\infty$, by dominated convergence, and also in $L^\infty$ by local uniform convergence plus the common tail bound. Equation (H.7) therefore gives

\[
\lim_{n\to\infty}
\frac{\mu_s^*(n,m,g)}{I_s}
=R_{s,m}:=\frac1{m S_s(f_m)^s}.
\tag{H.11}
\]

Every finite-$n$ one-task family is included in (H.1), so $C_{s,m}\ge R_{s,m}$.

## H.4. The gamma-kernel contact point

There is exactly one positive $x_m$ satisfying

\[
T_m(x_m)=x_m f_m(x_m).
\tag{H.12}
\]

It lies strictly to the right of $m-1$ and uniquely maximizes $T_m(x)/x$. To prove this, put

\[
D_m(x)=xf_m(x)-T_m(x).
\]

Near zero, $D_m(x)$ is positive because its leading term is $(m-1)x^m/m!$. Moreover,

\[
D_m'(x)=xf_m'(x)=(m-1-x)f_m(x).
\tag{H.13}
\]

Thus $D_m$ increases until $m-1$, decreases strictly afterwards, and tends to $-1$ at infinity. The unique zero is exactly the unique maximum of $T_m(x)/x$, since its derivative is $D_m(x)/x^2$.

Write

\[
h_m=f_m(x_m)=T_m(x_m)/x_m.
\]

The least concave majorant of $T_m$ has derivative

\[
\bar f_m(x)=
\begin{cases}
h_m,&0< x< x_m,\\
f_m(x),&x>x_m.
\end{cases}
\tag{H.14}
\]

For the argument it is enough to check that the primitive of (H.14) majorizes $T_m$: below $x_m$ this follows from maximality of $T_m(x)/x$; above it the primitives agree, and $f_m$ decreases because $x_m>m-1$. The derivative is nonnegative and nonincreasing.

For any nonnegative nonincreasing $F$, layer-cake integration over its initial-interval level sets gives

\[
\int Ff_m\le\int F\bar f_m.
\tag{H.15}
\]

At $s=1$, the right side is at most $h_m\|F\|_1$, and equality is attained by $F=\mathbf1_{(0,x_m)}/x_m$. Hence

\[
S_1(f_m)=h_m,\qquad
R_{1,m}=\frac{x_m}{mT_m(x_m)}.
\tag{H.16}
\]

For $s>1$, Hölder gives $S_s(f_m)\le\|\bar f_m\|_q$. Equality holds for a normalized multiple of $\bar f_m^{q-1}$: it is nonincreasing and constant below $x_m$, where the two kernels in (H.15) have the same total mass, and the kernels agree above $x_m$. Therefore

\[
S_s(f_m)=\left(\int_0^\infty\bar f_m(x)^q\,dx\right)^{1/q}.
\tag{H.17}
\]

Equations (H.14)--(H.17) are the classical monotone-projection / Moriguti mechanism. They are included to make the asymptotic proof self-contained; their general form and single-task optimization are not the new claim.

## H.5. Contact-point asymptotics

**Lemma H.2 (contact displacement).**

\[
x_m-m=(1+o(1))\sqrt{m\log m}.
\tag{H.18}
\]

Fix $c>0$ and put $x=m+c\sqrt{m\log m}$. Stirling's formula gives

\[
xf_m(x)
=\sqrt{\frac{m}{2\pi}}
\exp\{m\log(x/m)-(x-m)\}(1+O(m^{-1})).
\]

The logarithm expansion is valid because $(x-m)/m$ tends to zero, and yields

\[
m\log(x/m)-(x-m)
=-\frac{c^2}2\log m
+O\!\left(\frac{(\log m)^{3/2}}{\sqrt m}\right).
\]

Consequently

\[
xf_m(x)=\frac1{\sqrt{2\pi}}
m^{(1-c^2)/2}(1+o(1)).
\tag{H.19}
\]

At $c=1-\varepsilon$, for any fixed $\varepsilon$ in $(0,1)$, this tends to infinity, so $D_m(x)>0$ eventually because $T_m\le 1$. At $c=1+\varepsilon$, it tends to zero, whereas $T_m(x)\to 1$: for a Poisson variable of mean $x$, Chebyshev gives

\[
1-T_m(x)
\le\frac{x}{(x-m)^2}=O(1/\log m).
\]

Thus $D_m(x)<0$ eventually at the upper comparison point. The unique-root property places $x_m$ between these two comparison points. Sending $\varepsilon$ down to zero proves (H.18).

## H.6. The tail errors are smaller than the contact displacement

Put $d_m=x_m-m$; it is positive for large $m$. The exact contact relation controls the lower Poisson tail more efficiently than a Chernoff estimate. With $x=x_m$, the ratios between successive probabilities below $m-1$ are at most $(m-1)/x$. Therefore

\[
1-T_m(x)
\le\frac{f_m(x)}{1-(m-1)/x}
=\frac{T_m(x)}{d_m+1}.
\tag{H.20}
\]

In particular $1-T_m(x_m)=O(1/d_m)$.

For every $z\ge 0$,

\[
\frac{f_m(x+z)}{f_m(x)}
=e^{-z}(1+z/x)^{m-1}
\le\exp\left[-\frac{d_m+1}{x}z\right].
\tag{H.21}
\]

For fixed $q>1$, this gives

\[
\int_{x_m}^\infty f_m(t)^q\,dt
\le h_m^q\frac{x_m}{q(d_m+1)}.
\tag{H.22}
\]

Thus, writing the plateau and tail separately,

\[
\int_0^\infty\bar f_m^q
=x_mh_m^q(1+\rho_{m,q}),\qquad
0\le\rho_{m,q}\le\frac1{q(d_m+1)}.
\tag{H.23}
\]

Equations (H.17) and (H.23), using $q(s-1)=s$, give the exact representation

\[
R_{s,m}
=\frac{x_m}{mT_m(x_m)^s}
(1+\rho_{m,q})^{-(s-1)},\qquad s>1.
\tag{H.24}
\]

For $s=1$, equation (H.16) is the corresponding formula without the final factor. For every fixed $s\ge 1$, (H.20)--(H.24) imply

\[
R_{s,m}
=\frac{x_m}{m}\bigl(1+O_s(d_m^{-1})\bigr).
\tag{H.25}
\]

By (H.18),

\[
d_m^{-1}=O\!\left(\frac1{\sqrt{m\log m}}\right)
=o\!\left(\sqrt{\frac{\log m}{m}}\right).
\]

It follows that

\[
R_{s,m}=1+(1+o(1))\sqrt{\frac{\log m}{m}}.
\tag{H.26}
\]

Since $C_{s,m}\ge R_{s,m}$, combining (H.26) with the universal upper bound (H.4) proves Theorem H.1.

## H.7. Relation to previous results

The uniform first-order budget theorem states that $\mu_s^*/I_s$ tends uniformly to one as the minimum rank grows. Theorem H.1 identifies its exact worst-case leading error for every fixed population moment $s\ge1$. The lower obstruction occurs in a single sparse rank-$m$ task, whereas the upper bound covers every finite or countable simultaneous family.

The beta kernel, Poisson scaling, monotone projection, Stirling expansion, and tail estimates are classical. Papadatos's single-task moment optimization and Rychlik's monotone-functional projection results supply the established optimization background. The uniform high-rank statement follows from the explicit argument above; no new general projection principle is asserted.

### Related asymptotics for static pricing

The $\sqrt{\log m/m}$ moderate-deviation scale, including a leading coefficient of one, also occurs in static-threshold prophet inequalities.

- Jiang, Ma, and Zhang, *Tightness without Counterexamples: A New Approach and New Results for Prophet Inequalities*, author full text [arXiv:2205.00588v5](https://www.columbia.edu/~wm2428/papers/tightness_without_counterexamples.pdf), Proposition 3 and Appendix D, study a Poisson balancing equation
  $\mathbb E[\min(\operatorname{Pois}(\lambda_k),k)]/k=\mathbb P\{\operatorname{Pois}(\lambda_k)< k\}$ with $\lambda_k< k$. They prove the sharp order for the deficit of static-threshold competitive performance.
- Nuti and Westbrook, *Static Pricing for Single Sample Multi-unit Prophet Inequalities*, [arXiv:2409.07719v3, Appendix A.4](https://arxiv.org/html/2409.07719v3#A4), explicitly identify leading coefficient one for that known-distribution static-pricing ratio. Their own single-sample result has a different coefficient.

These papers optimize online allocation ratios against a prophet benchmark. The contact equation in the present problem is $\mathbb P\{\operatorname{Pois}(x_m)\ge m\}=x_m\mathbb P\{\operatorname{Pois}(x_m)=m-1\}$, with $x_m>m$ for all sufficiently large $m$, coming from a decreasing-quantile population-moment design problem. Thus the equations, parameter regions, and objective functions differ, although the moderate-deviation estimates are closely related.


# Part C. Critical moment budgets and an auxiliary constraint example

## C.1. Definitions and precise scope

Fix $s>1$. A task family consists of finitely or countably many triples $(n_j,k_j,g_j)$ with integers $1\le k_j\le n_j$ and finite $g_j\ge 0$. For one nonnegative population law $F$, let $M_j(F)$ be the expectation of its $k_j$th largest observation among $n_j$ iid observations. Put

\[
r_j=k_j/n_j,\qquad
H(p)=\sup(\{g_j:r_j\ge p\}\cup\{0\}),\qquad
I_s=\int_0^1H(p)^s\,dp.
\]

For $0< I_s<\infty$, let $\mu_s^*$ be the minimum population $s$th moment over laws meeting all tasks. Define

\[
c_s=\inf_J\frac{\mu_s^*(J)}{I_s(J)},\qquad
C_s=\sup_J\frac{\mu_s^*(J)}{I_s(J)}.
\]

Only genuine common laws are permitted. An extremizing sequence of task families may use one population for each entire family; it never chooses a different population for different tasks within a family.

The all-rank feasibility theorem proves feasibility exactly when $I_s$ is finite and gives

\[
c_s\ge \left(\frac{s-1}{s}\right)^s.
\tag{C.1}
\]

This is the classical Hardy bound applied to the decreasing population quantile: the target envelope is at most $p^{-1}\int_0^p Q(u)\,du$, whose $L^s$ norm is at most $s/(s-1)$ times that of $Q$.

## C.2. A matching critical upper estimate using finite families

**Theorem C.1 (sharp critical degeneration).** For every $s>1$, writing $\delta=(s-1)/s$,

\[
\boxed{\quad
\delta^s\le c_s\le\Gamma(\delta)^{-s}.
\quad}
\tag{C.2}
\]

The same bounds hold when the infimum is restricted to finite task families. In particular both finite-family and countable-family constants satisfy

\[
\boxed{\lim_{s\downarrow1}\frac{c_s}{s-1}=1.}
\tag{C.3}
\]

Thus the degeneration at the finite-mean endpoint has sharp leading coefficient one. This does not determine $c_s$ exactly at any fixed $s>1$.

### Proof of the upper bound

For $L>0$, define the decreasing, bounded quantile

\[
Q_L(u)=\min\{u^{-1/s},e^{L/s}\},\qquad0< u<1.
\]

Use the single law $X_L=Q_L(U)$, with $U$ uniform, for every task in its family. Direct integration gives

\[
\mathbb E X_L^s
=\int_0^{e^{-L}}e^L\,du+\int_{e^{-L}}^1u^{-1}\,du
=1+L.
\tag{C.4}
\]

For the maximum task with sample size $n$, set its target equal to the expectation actually produced by that same law:

\[
g_{n,L}=n\int_0^1Q_L(u)(1-u)^{n-1}\,du.
\tag{C.5}
\]

The targets are finite and nondecreasing in $n$, because sample maxima can be coupled monotonically. Substituting $t=nu$ gives

\[
\frac{g_{n,L}}{n^{1/s}}
=\int_0^n
\min\{t^{-1/s},(ne^{-L})^{-1/s}\}
(1-t/n)^{n-1}\,dt.
\tag{C.6}
\]

Fix $\varepsilon$ with $0<\varepsilon<\Gamma(\delta)$. Choose finite $0< a< b$ such that

\[
\int_a^bt^{-1/s}e^{-t}\,dt
>\Gamma(\delta)-\varepsilon/2.
\]

This is possible because $\delta>0$. On the fixed compact interval $[a,b]$, $(1-t/n)^{n-1}$ converges uniformly to $e^{-t}$ as $n$ tends to infinity. Hence choose an integer $N>b$ so large that for every $n\ge N$,

\[
\int_a^bt^{-1/s}(1-t/n)^{n-1}\,dt
\ge\Gamma(\delta)-\varepsilon.
\]

If also $n\le ae^L$, then $ne^{-L}\le a\le t$ on this interval, so the minimum in (C.6) equals $t^{-1/s}$ there. Consequently,

\[
g_{n,L}\ge (\Gamma(\delta)-\varepsilon)n^{1/s}
\qquad(N\le n\le ae^L).
\tag{C.7}
\]

Let $M_L=\lfloor ae^L\rfloor$ and retain only the **finite** maximum-task family $(n,1,g_{n,L})$, $1\le n\le M_L$. For large $L$, $M_L>N$. Its envelope is constant at $g_{n,L}$ on $(1/(n+1),1/n]$, for $n< M_L$, and constant at $g_{M_L,L}$ on $(0,1/M_L]$. Thus

\[
I_s(L)
=\sum_{n=1}^{M_L-1}\frac{g_{n,L}^s}{n(n+1)}
+\frac{g_{M_L,L}^s}{M_L}
\ge(\Gamma(\delta)-\varepsilon)^s
\sum_{n=N}^{M_L-1}\frac1{n+1}.
\tag{C.8}
\]

The harmonic sum in (C.8) divided by $L$ tends to one: $\log M_L=L+\log a+o(1)$. The common law $X_L$ is feasible, so (C.4) yields

\[
\limsup_{L\to\infty}\frac{\mu_s^*(J_L)}{I_s(J_L)}
\le(\Gamma(\delta)-\varepsilon)^{-s}.
\]

First take the infimum over finite families, then send $\varepsilon$ down to zero. This proves the upper bound of (C.2) using finite families alone. The countable-family infimum is no larger, while (C.1) applies to both.

### Critical limit

The gamma functional equation gives $\Gamma(\delta)=\Gamma(1+\delta)/\delta$, and continuity gives $\Gamma(1+\delta)\to1$. Therefore the ratio of the upper and lower bounds in (C.2) is

\[
\Gamma(1+\delta)^{-s}\longrightarrow1.
\]

Finally

\[
\frac{\delta^s}{s-1}
=\frac{(s-1)^{s-1}}{s^s}\longrightarrow1,
\]

which proves (C.3). The sharpness uses simultaneous maximum constraints over many scales. It is not the one-maximum-task moment inequality.

### Equality of finite and countable infima

The finite-prefix convergence theorem and monotone convergence also imply exact equality of the two definitions of $c_s$. Given a feasible countable family with $0< I_s<\infty$, enumerate it and write $\mu_{s,d}^*$ and $I_{s,d}$ for the first $d$ tasks. Then $\mu_{s,d}^*$ increases to $\mu_s^*$, and $I_{s,d}$ increases to $I_s$; eventually the denominator is positive. The finite-prefix ratios therefore converge to the full-family ratio. Taking infima gives equality. This observation is not needed for the finite construction above.

## C.3. An auxiliary example compared with single maxima

The exact upper extremal constant $C_s$ is not determined here. The next example illustrates how constraints of different ranks impose a quantile obstacle. Its comparison is restricted to single-maximum tasks. It is not a new global lower-bound record for $C_2$: the classical single-task projection formula already gives a sparse rank-two limiting ratio approximately $2.11874236$, larger than the bound below.

**Example C.2 (a constraint obstacle).** At $s=2$, the family $J_{1000}$ defined below satisfies

\[
\boxed{\quad
\frac{\mu_2^*(J_{1000})}{I_2(J_{1000})}\ge\frac{1440559}{719640}
=2+\frac{1279}{719640}>2.
\quad}
\tag{C.9}
\]

Here $J_{1000}$ is the equal-relative-rank family

\[
(n_k,k_k,g_k)=(1000k,k,1),\qquad k\ge1.
\tag{C.10}
\]

Some finite prefix of (C.10) also has optimal ratio strictly larger than two. The argument gives existence of such a finite prefix; it does not specify a numerical prefix length.

By comparison, for a **single maximum** task with sample size $n$ and target $g>0$,

\[
\frac{\mu_2^*}{I_2}=2-\frac1n<2.
\tag{C.11}
\]

Equation (C.11) is the classical one-task projection/Hölder identity, also obtained directly by Cauchy--Schwarz. Thus the example exceeds all single-maximum-task ratios, while single tasks with nonmaximum ranks are outside this comparison and may have larger ratios.

### C.3.1. Large-rank constraints impose a quantile obstacle

More generally fix an integer $N\ge 2$, and suppose a decreasing nonnegative quantile $Q$ in $L^2(0,1)$ meets $(Nk,k,1)$ for every positive integer $k$. We claim

\[
Q(u)\ge1\quad\text{for almost every }0< u<1/N.
\tag{C.12}
\]

Choose a finite nonincreasing representative of $Q$ on the open interval and fix $a$ with $0< a<1/N$. Let

\[
w_k(u)=\frac{(Nk)!}{(k-1)!((N-1)k)!}
u^{k-1}(1-u)^{(N-1)k}
\]

be the density of the $k$th smallest of $Nk$ uniforms. Its mode is $(k-1)/(Nk-1)$, which exceeds $a$ for sufficiently large $k$. The density is then increasing on $[0,a]$. At $a$, using the exact binomial mass identity and the binomial Chernoff estimate,

\[
w_k(a)
=\frac{k}{a}\mathbb P\{\operatorname{Bin}(Nk,a)=k\}
\le\frac{k}{a}\,[e^{1-Na}Na]^k.
\tag{C.13}
\]

Since $0< Na<1$, the expression in square brackets is strictly below one. Thus $\|w_k\mathbf1_{(0,a)}\|_2\le\sqrt a\,w_k(a)$ tends to zero. On $(a,1)$, monotonicity gives $Q(u)\le Q(a)$, and Cauchy--Schwarz bounds the other interval. Hence

\[
1\le\int_0^1Qw_k
\le Q(a)+\|Q\|_2\|w_k\mathbf1_{(0,a)}\|_2.
\]

Letting $k$ tend to infinity gives $Q(a)\ge 1$. Since $a$ was arbitrary, (C.12) follows. This argument does not require continuity at $1/N$.

### C.3.2. An exact positive dual excess

Take $N=1000$ and rescale

\[
f(t)=Q(t/N),\qquad
w_N(t)=(1-t/N)^{N-1},\qquad0< t< N.
\]

The obstacle (C.12) says $f\ge 1$ on $(0,1)$. The maximum task $k=1$ says

\[
\int_0^Nw_N(t)f(t)\,dt\ge1.
\tag{C.14}
\]

For any nonnegative $f$ with that obstacle,

\[
f(t)^2-4w_N(t)f(t)
\ge-4w_N(t)^2
+\mathbf1_{(0,1)}(t)(1-2w_N(t))_+^2.
\]

Indeed this is $(f-2w_N)^2\ge 0$ off $(0,1)$, and the closest allowed value to $2w_N$ on $(0,1)$ is $\max(1,2w_N)$. Integration, (C.14), and an elementary polynomial integral give

\[
\int_0^Nf^2
\ge4-4\frac{N}{2N-1}
+\int_0^1(1-2w_N(t))_+^2\,dt.
\tag{C.15}
\]

For $9/10\le t\le 1$,

\[
w_N(t)\le\exp[-t(1-1/N)]
\le e^{-8991/10000}< e^{-89/100}<5/12.
\]

The last bound can be certified without floating-point arithmetic:

\[
e^{89/100}
>1+\frac{89}{100}+\frac{(89/100)^2}{2}
+\frac{(89/100)^3}{6}+\frac{(89/100)^4}{24}
=\frac{1943749947}{800000000}>\frac{12}{5}.
\]

Consequently the last integral in (C.15) is at least $(1/10)(1/6)^2=1/360$. Since

\[
4-\frac{4N}{2N-1}=2-\frac{2}{2N-1},
\]

we conclude

\[
\int_0^Nf^2\ge2+\frac1{360}-\frac2{1999}
=\frac{1440559}{719640}.
\tag{C.16}
\]

Every task in (C.10) has relative rank $1/N$ and target one, so $I_2=1/N$. Also $\mathbb E X^2=N^{-1}\int_0^N f^2$. Thus (C.16) is exactly the ratio bound (C.9). Feasibility with finite second moment follows already from the all-rank feasibility theorem; e.g. its bounded envelope construction supplies a bounded common law. Thus the family is feasible with a finite second moment.

For the finite-prefix claim, the finite-prefix convergence theorem gives $\mu_{2,d}^*$ increasing to the full optimum. Each nonempty prefix has the same envelope integral $1/N$. Since the full ratio exceeds two by the explicit positive amount in (C.9), some finite prefix already has ratio greater than two.

### Single-maximum comparison

For one maximum, its quantile kernel is $w(u)=n(1-u)^{n-1}$, with squared norm $n^2/(2n-1)$. Cauchy--Schwarz gives $\|Q\|_2^2\ge g^2/\|w\|_2^2$; equality holds for the decreasing quantile $Q=g w/\|w\|_2^2$. As $I_2=g^2/n$, equation (C.11) follows.


### Comparison with a single nonmaximum task

For clarity, the classical one-task projection formula gives a larger global $C_2$ lower bound than Example C.2. In the sparse rank-two limit, put $f(x)=xe^{-x}$ and let $a>1$ be the positive contact point determined by

\[
e^a=1+a+a^2.
\]

The flattened kernel is constant at $ae^{-a}$ on $(0,a)$ and equals $f$ afterwards. Its squared norm is

\[
e^{-2a}\left(a^3+\frac{a^2}{2}+\frac a2+\frac14\right).
\]

The resulting single-task ratio is the reciprocal of twice this expression, approximately $2.11874236$. This is an evaluation of the known single-task formula, not an additional original theorem. Example C.2 is retained only as a transparent illustration of the quantile-obstacle mechanism and its comparison with single maxima.

# Part E. The first-moment endpoint with arbitrary ranks

Let the task family be finite or countable, with integers $1\le k_j\le n_j$ and finite nonnegative targets $g_j$. Aggregate the maximum demands as

$$
h_n=\sup\bigl(\{g_j:n_j=n,\ k_j=1\}\cup\{0\}\bigr),
\qquad a=\sup_{n\ge1}\frac{h_n}{n}.
$$

An aggregate may be infinite even though each listed target is finite. Let $H_-$ denote the envelope of the tasks with $k_j\ge2$, and let $I_-=\int_0^1H_-(u)\,du$.

## E.1. Maximum-only construction, exact value, and attainment

For $p>0$, define

$$
b_n(p)=\frac{1-(1-p)^n}{p},\qquad
v_n(p)=\frac{b_n(p)}n=\frac1n\sum_{i=0}^{n-1}(1-p)^i.
$$

For every fixed $p>0$, $v_n(p)\to0$ as $n\to\infty$. For fixed $n$, $v_n(p)\to1$ as $p\downarrow0$. Also $v_1=1$, and $v_n(p)<1$ for $n\ge2$.

**Lemma E1.** If $f_n\ge0$, $f_n\to0$, and $\sup_n f_n<1$, there is a probability measure $\rho$ on $(0,1]$ such that $\int v_n\,d\rho\ge f_n$ for every $n$.

**Proof.** Choose $\beta$ strictly between $\sup_n f_n$ and one. Set $F_n=\sup_{m\ge n}f_m$, $W_1=1$, and $W_n=F_n/\beta$ for $n\ge2$. Then $W_n$ is nonincreasing and tends to zero. Put $w_m=W_m-W_{m+1}$ and $p_m=(1-\beta)/m$. Bernoulli's inequality gives

$$
v_n(p_m)\ge1-\frac{(n-1)p_m}{2}\ge\beta\qquad(n\le m).
$$

The probability measure $\rho=\sum_{m\ge1}w_m\delta_{p_m}$ therefore satisfies
$\int v_n\,d\rho\ge\beta\sum_{m\ge n}w_m=\beta W_n\ge f_n$.
Every $p_m$ is positive. The survival-measure reconstruction in Part O thus defines a genuine population law. $\square$

**Theorem E1.** A nonnegative finite-mean law satisfies all maximum demands if and only if every $h_n$ is finite and $h_n/n\to0$. In that case,

$$
\inf\left\{\mathbb EX:\mathbb E\max_{1\le i\le n}X_i\ge h_n\ (n\ge1)\right\}=a.
\tag{E.1}
$$

**Proof.** The classical truncation argument in Section O.8 gives the necessary sublinear condition. The bound $\mathbb E\max_{i\le n}X_i\le n\mathbb EX$ proves both finiteness of each aggregate and the lower budget bound. Under the stated conditions $a<\infty$. For any $c>a$, apply Lemma E1 to $f_n=h_n/(nc)$ and reconstruct the survival measure $c\rho$. Its mean is $c$, and all demands hold. Let $c\downarrow a$. $\square$

If $a=0$, the unique minimum-mean law is zero. If $a>0$, the infimum is attained if and only if

$$
\frac{h_n}{n}< a\qquad\text{for every }n\ge2.
\tag{E.2}
$$

To prove necessity, every positive-mean nonnegative law has $\mathbb E\min(X_1,X_2)>0$. For $n\ge2$,
$\max_{i\le n}X_i\le\sum_{i\le n}X_i-\min(X_1,X_2)$, and hence $\mathbb E\max_{i\le n}X_i< n\mathbb EX$.
For sufficiency, decay at infinity and the strict inequalities in (E.2) imply $\sup_{n\ge2}h_n/(na)<1$. Apply Lemma E1 with $f_1=0$ and $f_n=h_n/(na)$ for $n\ge2$, and reconstruct $a\rho$. Its mean $a$ also meets $h_1\le a$.

The feasibility phenomenon is known from Correa and Romero [7]. The direct construction above does not require monotone increments of the target sequence. Aggregating repeated tasks before imposing (E.2) is essential: a supremum target at a fixed sample size need not be attained by an individual listed task.

## E.2. Exact feasibility of mixed tasks

**Theorem E2.** One nonnegative finite-mean iid law meets all mixed tasks if and only if

$$
I_-<\infty,\qquad h_n<\infty\ \text{for every }n,
\qquad h_n/n\longrightarrow0.
\tag{E.3}
$$

**Proof.** Necessity follows from Theorem O1 and the maximum truncation argument. For sufficiency, let $Q_-$ realize the nonmaximum tasks and let $Q_+$ realize the maximum tasks by Theorem E1. Their sum is a nonnegative decreasing integrable quantile. Every expected order statistic is a linear functional of that common quantile with a nonnegative beta kernel, so $Q_-+Q_+$ satisfies all constraints. $\square$

## E.3. Exactness of the compactified mean program

Extend $b_j(p)=\Pr\{\operatorname{Bin}(n_j,p)\ge k_j\}/p$ continuously to zero. Its value there is $n_j$ for $k_j=1$ and zero for $k_j\ge2$. Define

$$
\bar c=\min_{\nu\ge0}
\left\{\nu([0,1]):\int b_j\,d\nu\ge g_j\ (j\in J)\right\},
\tag{E.4}
$$

with value $+\infty$ if no finite feasible measure exists. The compactness and separation proof in Part O applies to these continuous polynomials. If $\bar c<\infty$, the minimum is attained. In extended values, $\bar c$ is the supremum of the finite-prefix optima and of finite-support nonnegative dual values whose multipliers obey $\sum_j\lambda_jb_j\le1$ on $[0,1]$. For a finite prefix, $(\max_jg_j)\delta_1$ is feasible; the dual is bounded by $\sum_j\lambda_j\le1$ at $p=1$.

**Theorem E3.** If every $h_n$ is finite and $h_n/n\to0$, the infimum over genuine population laws equals $\bar c$, including the value $+\infty$. If either maximum condition fails, no finite-mean genuine law exists, even when the compactified value is finite.

**Proof.** Only finite $\bar c$ needs proof. Write an optimal relaxed measure as $\nu_0+a_0\delta_0$, where $\nu_0$ is supported on $(0,1]$. It reconstructs a genuine law satisfying every nonmaximum constraint. The maximum residuals

$$
d_n=\left(h_n-\int b_n\,d\nu_0\right)_+
$$

satisfy $0\le d_n/n\le a_0$ and $d_n/n\le h_n/n\to0$. If $a_0=0$, the reconstructed law is already fully feasible. Otherwise Theorem E1 gives a genuine survival measure meeting the residual demands with mass at most $a_0+\varepsilon$. Adding it to $\nu_0$ preserves every constraint and gives a genuine law of mean at most $\bar c+\varepsilon$. Relaxation gives the reverse inequality. $\square$

When $\bar c<\infty$, the genuine optimum is attained if and only if at least one optimal compactified measure gives zero mass to zero. Reconstruction proves one direction, and the survival measure of an optimal genuine law proves the other. For a finite family, an optimal dual with strict slack at zero is a sufficient certificate: complementarity excludes zero from every optimal primal measure. A zero atom in some relaxed optimizer alone does not establish nonattainment when a different optimizer is zero-free.

The mixed-rank classification and residual replacement distinguish genuine common populations from compactified limit objects. They use classical moment duality and maximum sublinearity; no new general compactness principle is asserted.

# Part A. Finite certificates for countably constrained second moments

## A.1. Effective input class

The input is a computable sequence of integer pairs $1\le k_j\le n_j$, nonnegative rational targets $g_j$, and computable rational numbers $t_d\ge0$ tending to zero, together with valid analytic evidence that

$$
\int_0^1H_{>d}(u)^2\,du\le t_d^2,
\qquad H_{>d}(u)=\sup\bigl(\{g_j:j>d,\ k_j/n_j\ge u\}\cup\{0\}\bigr).
\tag{A.1}
$$

An evaluable representation of $H_{>d}$, or a computable nonnegative nonincreasing majorant obeying the same bound, is also supplied. This tail information is an input hypothesis. It is not inferred from finitely many entries of an arbitrary task sequence. Every finite prefix is available exactly.

Let $w_j$ be the beta density of the $k_j$th smallest uniform observation, as in Part O. Write $c_d$ for the minimum of $\int_0^1q^2$ over nonnegative decreasing quantiles satisfying the first $d$ constraints, and $c_*$ for the full value. The tail bound and finite prefix imply a finite envelope integral, so Theorem O5 gives a common finite-cost law. Strict convexity gives a unique optimal quantile.

## A.2. Rational quadratic programs with two-sided bounds

For $d\ge1$, put $M_d=\max(g_1,\ldots,g_d)$. The constant quantile $M_d$ is prefix feasible, so $\sqrt{c_d}\le M_d$. The all-zero case is immediate. Partition $(0,1)$ into $N$ equal cells $I_i=((i-1)/N,i/N)$ and calculate

$$
a_{ji}=\int_{I_i}w_j(u)\,du,\qquad
e_{j,N}^2=\int_0^1(w_j-P_Nw_j)^2\,du,
\tag{A.2}
$$

where $P_N$ is cell averaging. Both are rational polynomial integrals. Choose a rational $\eta\ge\max_{j\le d}e_{j,N}$ tending to zero as $N\to\infty$, and put $\delta=M_d\eta$. Minimize $N^{-1}\sum_i x_i^2$ over $x_1\ge\cdots\ge x_N\ge0$, with the respective task inequalities

$$
\sum_i a_{ji}x_i\ge g_j \quad\text{(value }u_{d,N}\text{)},
\qquad
\sum_i a_{ji}x_i\ge\max(g_j-\delta,0)
\quad\text{(value }l_{d,N}\text{)}.
\tag{A.3}
$$

Both programs have rational data, are feasible, and have a unique rational minimizer. To compute it exactly, enumerate linearly independent subsets of active inequality normals, solve their rational stationarity and equality equations, and verify all primal inequalities and multiplier nonnegativity. At an optimum the normal cone is generated by active normals. A conic Caratheodory reduction gives an independent subset, so finite enumeration finds a valid certificate. This proves termination; it does not give a polynomial complexity bound.

Let $q_d$ be the continuous prefix optimum. The cell average $P_Nq_d$ remains nonnegative and decreasing, and its norm does not increase. Orthogonality gives

$$
|\langle q_d-P_Nq_d,w_j\rangle|
=|\langle q_d,w_j-P_Nw_j\rangle|
\le M_de_{j,N}\le\delta.
$$

Consequently $l_{d,N}\le c_d\le u_{d,N}$. If $x^-$ is the relaxed optimizer, $x^-+\delta$ satisfies the original grid constraints because $\int w_j=1$. It follows that

$$
u_{d,N}\le(\sqrt{l_{d,N}}+\delta)^2,
\qquad
0\le u_{d,N}-l_{d,N}\le2M_d\delta+\delta^2.
\tag{A.4}
$$

The second bound uses $\sqrt{l_{d,N}}\le M_d$. It is computable without knowing $c_d$ or $c_*$.

## A.3. A fully feasible population and a distance certificate

Interpret the upper grid optimizer $x^+$ as a decreasing step quantile. Set

$$
r_d(u)=6H_{>d}(u/2),\qquad
q_{d,N}(u)=x^+(u)+r_d(u),
\tag{A.5}
$$

using the supplied majorant when necessary. The common binomial construction of Theorem O5 proves that $r_d$ satisfies every remaining task. Linearity and positivity of the beta functionals therefore make $q_{d,N}$ feasible for the entire family. Since $\|r_d\|_2\le6\sqrt2\,t_d$,

$$
L_{d,N}:=l_{d,N}\le c_*\le
U_{d,N}:=(\sqrt{u_{d,N}}+6\sqrt2\,t_d)^2.
\tag{A.6}
$$

All radicals admit outward rational enclosures. For each $d$, effectively search for $N(d)$ until the whole bound $2M_d\delta+\delta^2\le1/d$ holds. Polynomial kernels ensure termination. Requiring only $\delta\to0$ would not suffice when $M_d$ grows. Along this schedule, $u_{d,N(d)}\le c_*+1/d$ remains bounded, and (A.6) gives $U_{d,N(d)}-L_{d,N(d)}\to0$. Thus an outward rational test of $U-L\le\varepsilon^2$ eventually succeeds for each requested positive rational tolerance, by first making the exact gap strictly smaller and then refining the enclosures.

The full optimum $q_*$ is the metric projection of zero onto the closed convex feasible set in $L^2$. Differentiating the squared norm along the feasible segment from $q_*$ to any feasible $q$ gives

$$
\langle q_*,q-q_*\rangle\ge0,
\qquad \|q-q_*\|_2^2\le\|q\|_2^2-c_*.
$$

The explicit law therefore satisfies

$$
W_2\bigl(\mathcal L(q_{d,N}(U)),\mathcal L(q_*(U))\bigr)
=\|q_{d,N}-q_*\|_2
\le\sqrt{U_{d,N}-L_{d,N}}.
\tag{A.7}
$$

Here $U$ is uniform and $W_2$ is the quadratic Wasserstein distance. The equality is the one-dimensional monotone-quantile identity: for ordered pairs $a\ge b$ and $c\ge d$, the crossing-swap inequality $(a-c)^2+(b-d)^2\le(a-d)^2+(b-c)^2$ proves optimality for equal-mass step laws; $L^2$ step approximations give the general case. The inequality also provides a direct common-uniform $L^2$ certificate independent of the transport terminology. Projection geometry is standard; the problem-specific content is the finite certificate and the explicit tail information.

## A.4. An infinite example with unbounded targets and ranks

For $j\ge1$, take

$$
n_j=(j+1)^4,\qquad k_j=j+1,\qquad g_j=j+1.
$$

Then $r_j=(j+1)^{-3}$. When $j>d$, $r_j\le(d+2)^{-3}$; when $r_j\ge u$, $g_j\le u^{-1/3}$. Hence

$$
H_{>d}(u)\le u^{-1/3}\mathbf1_{\{u\le(d+2)^{-3}\}},
\qquad \int_0^1H_{>d}(u)^2\,du\le\frac3{d+2}.
\tag{A.8}
$$

A rational upper enclosure of $\sqrt{3/(d+2)}$ supplies $t_d$, and the explicit power majorant supplies the tail quantile. The procedure terminates for every tolerance, although high polynomial degrees and slow tail decay can make it expensive.

## A.5. Why tail information cannot be omitted

There is no finite-query algorithm that, given only an unrestricted oracle for the task sequence, always returns a finite valid upper bound on $c_*$, even if every promised input has finite envelope energy. Run a purported algorithm on the all-zero sequence. It queries finitely many indices and returns a finite bound. At an unqueried index insert the task $(n,k,g)=(1,1,A)$, leaving all other entries unchanged. The modified sequence still has finite energy, but its optimum is $A^2$. Choosing rational $A$ larger than the square root of the returned bound preserves the entire query transcript and makes that bound false. This oracle obstruction does not apply when the input includes the effective tail information used above, and is not a general complexity lower bound.


# Verification and limits

Three inherited reproducible standard-library Python checkers accompany Parts T, O, H, C, E, and A. The following counts are their recorded historical coverage, not a claim that those runs were repeated for this revision. The inherited order-envelope checker verifies 51,192 finite assertions and covers 16,368 binomial parameter triples. It enumerates 25,516 iid product outcomes within 18 law/rank expectation comparisons; outcomes are not counted as separate task cases. The continuation certificate checker verifies 6,413 exact assertions, including 6,000 trimming grid cases and ten rational quadratic-program KKT certificates. The separate trimming checker verifies 136 kernel/closed-form cases, 2,400 rational parameter points, 66 direct iid products, 201 central-binomial integer bounds, 30 finite high-rank cases, 48 Gamma-power constants, and four rational identities for the two-task optimum. These are distinct coverage measures and are not added into a total assertion count. The files state each check's scope and separate exact assertions from displayed floating-point diagnostics.

These finite checks detect algebraic or implementation errors; they do not prove countable compactness, sharp asymptotic constants, or absence of earlier results. The written proofs carry those claims. The certificate algorithm in Part A is effective under its stated tail information but has no asserted useful large-instance complexity bound. The exact trimming comparison does not imply that a single law realizes the optimal budget for every different suffix of a clock. Each inverse problem has its own fixed task family. This manuscript is AI-assisted research and has not undergone external peer review or formal proof verification.


Four additional exact certificates accompany Parts S, D, P, and B. The singleton checker bounds exponentials with rational Taylor intervals and verifies the uniform competitor constants. The finite-pair checker uses exact rational beta-polynomial integrals, without discretizing population laws. The phase-diagram checker encloses the contact roots, upper transition, equal-target multiplier, and matching primal and dual costs with rational intervals. The sequential-construction checker uses exact symbolic polynomial integrals and rational comparisons. The analytic proofs establish the all-rank supremum, every target ratio, stability on an open neighborhood, and strong profile convergence.

The first three new checkers use Python's standard library; the last additionally uses SymPy. The reproduction guide gives exact commands and saved outputs. No numerical value substitutes for a quantified proof. Source exclusion remains limited where earlier full texts were unavailable. The exact arbitrary-family constant \(C_2\) is proved in Part U, with its local moment-order extension in Part M. No formula is claimed for moment orders outside the stated neighborhood or for the exact cost of every particular family, and no impossibility result is asserted for all statistical procedures.


Two further exact programs accompany the universal theorem.
The all-rank certificate verifies 24 fixed Gamma expectations and the
coarse constants used by the analytic quadratic bound for every higher
rank. The finite-beta certificate checks all remaining 672 integer
pairs using a rational lower step profile and exact binomial CDF
numerators. Its output separately records which infinite ranges are
covered by the analytic bounds. The finite tests do not stand in for
those unbounded-parameter arguments. Both programs import the same
unchanged rational interval helper as the pair certificate.

# References

1. J. Correa, F. Mallmann-Trenn, and M. Romero. **Tight Asymptotics of Extreme Order Statistics.** *Advances in Neural Information Processing Systems* 38, 2025. [DOI: 10.52202/085713-5813](https://doi.org/10.52202/085713-5813). [Official full text](https://papers.neurips.cc/paper_files/paper/2025/file/ff949179afa07dd5947e0feca97664e1-Paper-Conference.pdf).
2. J. B. Kadane. **A characterization of triangular arrays which are expectations of order statistics.** *Journal of Applied Probability* 11(2), 413--416, 1974. [DOI: 10.2307/3212766](https://doi.org/10.2307/3212766). Publisher abstract inspected.
3. A. Okolewski and N. Papadatos. **Finite Sequences Representing Expected Order Statistics.** *Sankhya A* 86, 755--774, 2024. [DOI: 10.1007/s13171-024-00343-z](https://doi.org/10.1007/s13171-024-00343-z). Publisher full text inspected.
4. N. Papadatos. **Optimal Moment Inequalities for Order Statistics from Nonnegative Random Variables.** *Probability in the Engineering and Informational Sciences* 35(2), 316--330, 2021; online 2019. [DOI: 10.1017/S0269964819000287](https://doi.org/10.1017/S0269964819000287). Published abstract and [author preprint arXiv:1806.05095v1](https://arxiv.org/pdf/1806.05095), especially Section 3, inspected.
5. G. Winkler. **Extreme Points of Moment Sets.** *Mathematics of Operations Research* 13(4), 581--587, 1988. [DOI: 10.1287/moor.13.4.581](https://doi.org/10.1287/moor.13.4.581). Publisher abstract inspected.
6. D. Bertsimas, K. Natarajan, and C.-P. Teo. **Tight Bounds on Expected Order Statistics.** *Probability in the Engineering and Informational Sciences* 20, 667--686, 2006. [DOI: 10.1017/S0269964806060414](https://doi.org/10.1017/S0269964806060414). [Author-hosted full text](https://www.mit.edu/~dbertsim/papers/MomentProblems/Tight%20bounds%20on%20expected%20order%20statistics.pdf), especially Sections 1--2.
7. J. Correa and M. Romero. **On the asymptotic behavior of the expectation of the maximum of iid random variables.** *Operations Research Letters* 49(5), 785--786, 2021. [DOI: 10.1016/j.orl.2021.08.009](https://doi.org/10.1016/j.orl.2021.08.009). Author-hosted full text inspected; the maximum truncation and mixture arguments are supplied in full here.
8. T. Rychlik. **Optimal bounds for linear functionals on monotone functions.** *Mathematical Inequalities & Applications* 10(2), 299--310, 2007. [Publisher full text](https://files.ele-math.com/articles/mia-10-26.pdf).
9. A. A. Gushchin and D. A. Borzykh. **Integrated quantile functions: properties and applications.** *Modern Stochastics: Theory and Applications* 4(4), 285--314, 2017. [DOI: 10.15559/17-VMSTA88](https://doi.org/10.15559/17-VMSTA88). Publisher full text, including Theorem 5, inspected.
10. G. Bennett. **Lower Bounds for Matrices, II.** *Canadian Journal of Mathematics* 44(1), 54--74, 1992. [DOI: 10.4153/CJM-1992-003-9](https://doi.org/10.4153/CJM-1992-003-9). Official full text inspected for the initial-interval testing mechanism and its attribution to the earlier work in the series.
11. E. Husic, Z. Koh, G. Loho, and L. A. Vegh. **On the correlation gap of matroids.** *Mathematical Programming* 210, 407--456, 2025. [DOI: 10.1007/s10107-024-02116-w](https://doi.org/10.1007/s10107-024-02116-w). Publisher full text inspected, including the attribution of the uniform-matroid constant to Yan (2011).
12. G. Lugosi and S. Mendelson. **Robust multivariate mean estimation: the optimality of trimmed mean.** *The Annals of Statistics* 49(1), 393--410, 2021. [DOI: 10.1214/20-AOS1961](https://doi.org/10.1214/20-AOS1961). [Author preprint](https://arxiv.org/abs/1907.11391), Section 2 and Theorem 1 inspected.
13. R. I. Oliveira and L. Resende. **Trimmed sample means for robust uniform mean estimation and regression.** *The Annals of Statistics* 53(5), 2153--2178, 2025. [DOI: 10.1214/25-AOS2536](https://doi.org/10.1214/25-AOS2536). [Author preprint](https://arxiv.org/abs/2302.06710) inspected.
14. J. Jiang, W. Ma, and J. Zhang. **Tightness Without Counterexamples: A New Approach and New Results for Prophet Inequalities.** *Mathematics of Operations Research* 51(2), 956--987, 2026 (online 2025). [DOI: 10.1287/moor.2023.0221](https://doi.org/10.1287/moor.2023.0221). Original-source comparison concerns the static-threshold large-capacity asymptotic.
15. P. Nuti and P. Westbrook. **Static Pricing for Single Sample Multi-unit Prophet Inequalities.** *Proceedings of the 2026 SIAM Symposium on Simplicity in Algorithms (SOSA)*, 127--141, 2026. [DOI: 10.1137/1.9781611978964.10](https://doi.org/10.1137/1.9781611978964.10). [Author preprint arXiv:2409.07719v3](https://arxiv.org/abs/2409.07719). Appendix A.4 inspected for the explicit $\sqrt{\log k/k}$ asymptotic and its attribution.
16. K. Danielak and T. Rychlik. **Exact Bounds for the Bias of Trimmed Means.** *Australian & New Zealand Journal of Statistics* 45(1), 83--96, 2003. [DOI: 10.1111/1467-842X.00262](https://doi.org/10.1111/1467-842X.00262). Publisher metadata verified; full text unavailable in this source review.

17. T. W. Anderson and S. M. Samuels. **Some inequalities among binomial and Poisson probabilities.** *Proceedings of the Fifth Berkeley Symposium on Mathematical Statistics and Probability*, Vol. 1, 1--12, 1967. Corollary 2.3, equation (2.15). [Official Berkeley-indexed PDF](https://digicoll.lib.berkeley.edu/nanna/record/112999/files/math_s5_v1_article-01.pdf?registerDownload=1&version=1&withMetadata=0&withWatermark=0). Official indexed first-page text and an accessible transcription of the original Corollary 2.3 were checked; direct retrieval of the official full PDF was unavailable.
18. V. Vovk and R. Wang. **E-values: Calibration, combination and applications.** *The Annals of Statistics* 49(3), 1736--1754, 2021. [DOI: 10.1214/20-AOS2020](https://doi.org/10.1214/20-AOS2020). [Accepted author manuscript](https://pure.royalholloway.ac.uk/ws/portalfiles/portal/39179068/Accepted_Manuscript.pdf), Introduction and Sections 2--4 inspected.
19. T. Dang, J. C. H. Lee, M. Song, and P. Valiant. **Optimality in Mean Estimation: Beyond Worst-Case, Beyond Sub-Gaussian, and Beyond \(1+\alpha\) Moments.** *Advances in Neural Information Processing Systems* 36, 2023. [DOI: 10.52202/075280-0182](https://doi.org/10.52202/075280-0182). [Official full text](https://papers.neurips.cc/paper_files/paper/2023/file/0cddb777d3441326544e21b67f41bdc8-Paper-Conference.pdf), Theorem 2 and its fixed-center formulation inspected. The generality of this mean-estimation lower bound is not claimed by Part B.
20. A. Ramdas, J. Ruf, M. Larsson, and W. Koolen. **Admissible anytime-valid sequential inference must rely on nonnegative martingales.** [Author preprint arXiv:2009.03167v3](https://arxiv.org/abs/2009.03167v3). Abstract inspected for context; the supermartingale arguments needed here are proved directly.


21. Y. Fan, Z. Jiao, and R. Wang. **Testing the mean and variance by e-processes.** *Biometrika* 112(1), asae049, 2025; online 30 September 2024. [DOI: 10.1093/biomet/asae049](https://doi.org/10.1093/biomet/asae049). [Author manuscript](https://www.math.uwaterloo.ca/~wang/papers/2024Fan-Jiao-Wang-Biom.pdf), Section 4.1, equation (5), and Proposition 1 inspected.
22. M. Larsson, A. Ramdas, and J. Ruf. **Testing Hypotheses Generated by Constraints.** *Mathematics of Operations Research*, Articles in Advance, published online 12 May 2026. [DOI: 10.1287/moor.2025.1129](https://doi.org/10.1287/moor.2025.1129). [Author preprint arXiv:2504.02974v5](https://arxiv.org/pdf/2504.02974), Theorem 3.1, Corollary 3.3, and Section 10 inspected.

23. A. D. Barbour and P. Hall. **On the rate of Poisson convergence.** *Mathematical Proceedings of the Cambridge Philosophical Society* 95(3), 473--480, 1984. [DOI: 10.1017/S0305004100061806](https://doi.org/10.1017/S0305004100061806). [Author-hosted original scan](https://user.math.uzh.ch/barbour/pub/Barbour/BHall_PoissonRate.pdf), Theorem 1 on p. 474 inspected.

24. T. Rychlik. **Bounds on the Expectations of L-Statistics Based on iid Life Distributions.** *Mathematical Methods of Statistics* 31, 43--56, 2022. [DOI: 10.3103/S1066530722020041](https://doi.org/10.3103/S1066530722020041). Official publisher abstract and metadata inspected; full text unavailable in this comparison.
25. N. Balakrishnan and T. Rychlik. **Sharp Inequalities for Ordered Random Variables in Statistics and Reliability. Volume I: Standard Order Statistics.** Springer, 2024. [DOI: 10.1007/978-3-031-61347-0](https://doi.org/10.1007/978-3-031-61347-0). Official contents, book description and metadata inspected, including the chapter *General, Symmetric and Life IID Samples*, pp. 149--341; chapter full text unavailable.
26. E. G. Bakhtigareeva and M. L. Goldman. **Calculations of Norms for Monotone Operators on Cones of Functions with Monotonicity Properties.** *Lobachevskii Journal of Mathematics* 42, 857--874, 2021. [DOI: 10.1134/S1995080221050036](https://doi.org/10.1134/S1995080221050036). [Author manuscript](https://arxiv.org/pdf/2101.07198), Section 1, definition (29), Theorem 1.1 and Corollary 1.4 inspected.
