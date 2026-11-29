# Sharp heterogeneity thresholds for passive branches after Kron reduction

Research manuscript. 29 November 2026.

## Abstract

Exact elimination of zero-injection vertices preserves the passivity of an electrical multiport, but its scalar pairwise interaction functions need not be passive. We determine the sharp universal time-constant radius for this stronger property in networks of positive, uncoupled series RL branches. If there are $m\ge1$ internal vertices, every nonzero negative off-diagonal of the Kron-reduced admittance is positive real whenever the ratio of the largest to the smallest branch time constant is at most $1+1/m$. Every larger ratio admits a finite counterexample with three retained terminals; alternatively, the counterexample is a tree of maximum degree three with more retained terminals. Thus, at ratio $\kappa>1$, the smallest possible number of eliminated vertices causing failure is $\lfloor1/(\kappa-1)\rfloor+1$. A path-sensitive refinement replaces the internal count by the longest allowed boundary-to-boundary simple path. For the extremal comb family, we give an exact finite-parameter trace criterion and an explicit counterexample construction. With all resistances equal and inductance ratio approaching one, the first failing comb size grows as $\sqrt5/(\kappa-1)$. The proof combines a classical algebraic simple-path inverse expansion with a sector-preserving energy identity. All conclusions concern the exact rational boundary map, not a constant-parameter fit at one frequency.

## 1. Question, setting, and provenance

Let $G=(V,E)$ be a finite connected undirected loopless graph. Multiple parallel edges are allowed. Partition $V=B\sqcup I$ into retained boundary vertices and zero-injection internal vertices. Assume $|B|\ge2$ and write $m=|I|$. Each edge has resistance $R_e>0$ and inductance $L_e>0$, with no mutual inductance, controlled source, or capacitive element. Set

$$
y_e(s)=\frac1{R_e+sL_e}=\frac{g_e}{1+s\tau_e},\qquad
g_e=R_e^{-1},\quad \tau_e=L_e/R_e.
$$

For a fixed incidence matrix $D$, the nodal admittance is $Y(s)=D\operatorname{diag}(y_e(s))D^T$. The sign of each incidence column is immaterial. With $A=Y_{II}$, define the exact Kron map

$$
K=Y_{BB}-Y_{BI}A^{-1}Y_{IB},\qquad q_{ab}=-K_{ab}\quad(a\ne b\in B).
$$

The convention for $m=0$ is $K=Y_{BB}$. A real-rational scalar function is positive real (PR) here if it is analytic in $\operatorname{Re}s>0$ and its real part is nonnegative there. Under the ratio bound of Theorem 1, we will prove the stronger finite-point statement $\operatorname{Re}q_{ab}(s)>0$ for all finite $\operatorname{Re}s\ge0$ whenever the graph permits a path between $a$ and $b$ whose intermediate vertices all lie in $I$. The zero function is PR. We do not use the stronger circuit-theoretic convention called strictly positive real.

The distinction between matrix passivity and positive-real scalar branch functions is essential. The existence of nonpassive scalar Kron edges is already present in the dynamic-network literature [2,4]. Exact time-domain reduction of heterogeneous RL networks is also known [3]. Classical graph reduction and its applications are treated in [1,5], and generalized dynamic reduction in [7]. The inverse-path identity is classical [6], as is Schur-complement preservation of a matrix phase sector [8]. We give the needed scalar specialization directly. The proposed increment is the sharp size-dependent radius, its complete finite converse and minimum counterexample size, a path-sensitive certificate, and an exact finite comb criterion with an equal-resistance asymptotic law.

In particular, Floriduz et al. [4, Remarks 1 and 2] discuss nonpassive reduced branches and the relevance of time-constant spread. Their approximate first-order construction and its positive fitted resistance-and-inductance hypothesis address a different object. Our criterion concerns exact rational boundary admittances. It does not assert that a single first-order RL fit remains exact away from its fitting frequency. The equal-resistance family does not refute an empirical claim about typical power lines. The comparison is a quantitative worst-case boundary for exact scalar branch passivity.

## 2. Main result

Let $\tau_-$ and $\tau_+$ be the minimum and maximum edge time constants and put $\kappa=\tau_+/\tau_-$.

**Theorem 1 (sharp universal radius).** Suppose $m\ge1$. If $\kappa\le1+1/m$, every $q_{ab}$ is PR. Under this ratio bound, if $q_{ab}$ is not identically zero, then $\operatorname{Re}q_{ab}(s)>0$ at every finite $s$ with $\operatorname{Re}s\ge0$. Conversely, for every integer $m\ge1$ and every prescribed $\kappa>1+1/m$, there is a finite connected three-terminal outerplanar RL network with exactly $m$ internal vertices, that exact time-constant ratio, and $\operatorname{Re}q_{ab}(i\omega)\lt 0$ at a finite positive frequency. The same $q_{ab}$ is realized by a tree of maximum degree three with $m+2$ retained leaves.

This is a necessary and sufficient criterion for a guarantee over an entire size class. It is not a necessary condition for a particular network. With exactly two boundary vertices, $q_{ab}$ is a driving-point admittance and is PR without a heterogeneity restriction.

**Corollary 2 (minimum failure size).** For $\kappa>1$, among connected networks with at least three boundary vertices and time-constant ratio at most $\kappa$, the minimum possible internal count supporting a non-PR pairwise branch is

$$
m_{\min}(\kappa)=\left\lfloor\frac1{\kappa-1}\right\rfloor+1.
$$

At $\kappa=1$ no finite counterexample exists. For $m=0$ every branch is a sum of the original RL admittances and is PR.

## 3. Principal blocks and Schur pivots preserve the original sector

Fix $s=\sigma+i\omega$ with $\sigma\ge0$ and $\omega\ge0$. Write

$$
\alpha=\arctan\frac{\omega}{\sigma+1/\tau_-},\qquad
\beta=\arctan\frac{\omega}{\sigma+1/\tau_+}.
$$

Every $y_e$ lies in the sector of arguments $[-\beta,-\alpha]$, where $0\le\alpha\le\beta\lt \pi/2$. Parallel aggregation preserves this sector and yields a nonzero aggregate whenever at least one edge is present. For the rest of the argument, aggregate parallel edges before enumerating vertex paths.

**Lemma 3 (grounded invertibility).** Every proper principal block $Y_{JJ}$ is invertible at every finite $\operatorname{Re}s\ge0$.

*Proof.* Extend a nonzero vector $z$ on $J$ by zero on $V\setminus J$. Direct expansion gives

$$
z^*Y_{JJ}z=\sum_{e\in E}y_e|z_{u(e)}-z_{v(e)}|^2.
$$

All $\operatorname{Re}y_e$ are strictly positive. If all edge differences vanished, connectedness would make the extension constant; its zero value on the nonempty complement would make $z=0$. Thus $\operatorname{Re}(z^*Y_{JJ}z)>0$ for $z\ne0$, which rules out a null vector. Finite rational inversion also proves that these inverses have no poles at any such point. QED.

**Lemma 4 (pivot sector).** Take any vertex $v$ not in $J$, where $V\setminus(J\cup\{v\})$ is nonempty and clamped to zero. Here $v$ is retained only for this local elimination and may be an internal vertex of the original partition. The scalar Schur pivot

$$
d=Y_{vv}-Y_{vJ}Y_{JJ}^{-1}Y_{Jv}
$$

lies in the original sector $[-\beta,-\alpha]$ and is nonzero.

*Proof.* Set the voltage at $v$ to one, set all clamped voltages to zero, and solve the zero-current equations on $J$. For the resulting vector $u$, the only nonzero contribution to $u^*Yu$ from a nonzero imposed voltage is the current at $v$. Hence

$$
d=u^*Yu=\sum_e y_e|u_{u(e)}-u_{v(e)}|^2.
$$

At least one coefficient is positive by connectedness and the different clamped voltages. A nonzero conic combination of numbers in a sector of width less than $\pi$ belongs to that sector. QED.

The matrix $Y$ is complex symmetric, not Hermitian. Conjugation in the energy identity is indispensable and does not assert Hermitian symmetry.

## 4. Path expansion and the sufficient bound

For a vertex-simple path $P$ oriented from the fixed endpoint $a$ to the fixed endpoint $b$, with all intermediate vertices in $I$, let $J(P)$ be its set of $k$ intermediate vertices. A direct edge is permitted, with $k=0$. Write $A_C$ for the principal submatrix indexed by $C\subseteq I$ and $\det A_{\varnothing}=1$.

**Lemma 5 (algebraic path formula).**

$$
q_{ab}=\sum_P\left(\prod_{e\in P}y_e\right)
                 \frac{\det A_{I\setminus J(P)}}{\det A_I}.
\tag{1}
$$

*Proof.* Write $q_{ab}=y_{ab}+y_{aI}A^{-1}y_{Ib}$. For $i,j\in I$, the coefficient of an artificial variable $z$ in $\det(A+zE_{ji})$ is the cofactor $C_{ji}$, where $E_{ji}$ is the matrix unit with entry one at row $j$ and column $i$ and zeros elsewhere. In each determinant permutation contributing to this coefficient, distinguish the artificial edge $j$-to-$i$. The cycle containing it consists of that edge and an oriented simple path from $i$ to $j$ in the remaining entries. If that path has $\ell$ edges, the cycle sign is $(-1)^\ell$. The permutations on all other vertices sum to the principal determinant on the complement of the path vertices. Since each path entry $A_{uv}=-y_{uv}$, its $\ell$ minus signs cancel the cycle sign. Division by $\det A$ gives $(A^{-1})_{ij}$. When $i=j$ the marked cycle is a singleton, yielding $\det A_{I\setminus\{i\}}/\det A$. Attaching the two boundary factors $y_{ai}$ and $y_{jb}$ enumerates each allowed $a$-to-$b$ oriented path exactly once; its reversal is not counted again. The direct term $y_{ab}$ supplies paths with no internal vertex. Parallel edges were aggregated before this enumeration. This proves (1) over the complex field and reproduces the standard cofactor identity [6] without a real-positivity assumption. QED.

If there is no allowed path, (1) is the empty sum and $q_{ab}$ is identically zero. Conversely, at $s=0$ all factors and principal determinants are positive, so any allowed path makes $q_{ab}(0)>0$. Thus allowed paths are equivalent to a nonzero branch function. For a path with $k$ intermediate vertices, order them arbitrarily. Starting with $C_0=I\setminus J(P)$, append one path vertex at a time to obtain $C_1,\ldots,C_k=I$. Block determinants give

$$
\frac{\det A_I}{\det A_{C_0}}=\prod_{j=1}^k d_j,
$$

where every $d_j$ is a scalar principal Schur pivot. Lemma 4 places each $d_j$ in $[-\beta,-\alpha]$. The path factor therefore has an explicitly lifted argument in

$$
[-(k+1)\beta+k\alpha,\;-(k+1)\alpha+k\beta].
\tag{2}
$$

This uses a finite product of nonzero factors. It does not assume that principal arguments of large determinants can be subtracted without accounting for wrapping.

Set $r=(\sigma+1/\tau_-)/(\sigma+1/\tau_+)$ and $t=\omega/(\sigma+1/\tau_-)$. Then $1\le r\le\kappa$, $\alpha=\arctan t$, $\beta=\arctan(rt)$. For any integer $h\ge1$, define $F_h(t)=(h+1)\arctan(rt)-h\arctan t$. If $r\le1+1/h$,

$$
F'_h(t)=\frac{(h+1)r-h+r((h+1)-hr)t^2}
{(1+r^2t^2)(1+t^2)}>0.
$$

Since $F_h(0)=0$ and $F_h(t)$ tends to $\pi/2$ as $t$ tends to infinity, $F_h(t)\lt \pi/2$ at every finite $t$. In (2), $k\le m$; its lower endpoint is at least $-F_m(t)>-\pi/2$, while its upper endpoint is at most $m(\beta-\alpha)-\alpha\lt F_m(t)\lt \pi/2$ when $\omega>0$. For $\omega=0$ the factors are positive real directly. Thus every nonzero path summand has positive real part, and so does their sum. Conjugation handles $\omega\lt 0$. This proves the first part of Theorem 1, including the equality $\kappa=1+1/m$.

## 5. Sharp counterexamples

It suffices to set $\tau_-=1$ and $\tau_+=r>1+1/m$. Let $a,v_1,\ldots,v_m,b$ be a chain. Each chain edge has admittance $\epsilon/(1+rs)$, and each internal $v_j$ has a side edge to a distinct retained leaf $c_j$ with admittance $1/(1+s)$. All component values are positive and finite when $\epsilon>0$: chain resistances are $1/\epsilon$ and chain inductances $r/\epsilon$; side resistances and inductances are one.

Let $T_m$ be the tridiagonal matrix with diagonal two and adjacent off-diagonal minus one. Put $y_f=1/(1+s)$, $y_s=1/(1+rs)$. The internal block and reduced endpoint branch are exactly

$$
A=y_f I_m+\epsilon y_s T_m,\qquad
q_{ab}=\frac{\epsilon^{m+1}y_s^{m+1}}{\det A}.
\tag{3}
$$

The corner cofactor is $(\epsilon y_s)^{m-1}$, which proves (3), also for $m=1$. At each fixed finite $s$, division by $\epsilon^{m+1}$ and passage to $\epsilon$ decreasing to zero gives

$$
H(s)=\frac{(1+s)^m}{(1+rs)^{m+1}}.
$$

At $s=i\omega$, its lifted argument is $-F_m(\omega)$. Expansion at infinity gives

$$
F_m(\omega)-\frac\pi2
=\frac{m-(m+1)/r}{\omega}+O(\omega^{-3}).
$$

The leading coefficient is positive. Hence there is a finite $\omega$ with $\pi/2\lt F_m(\omega)\lt \pi$ and $\operatorname{Re}H(i\omega)\lt 0$. The determinant in (3) is nonzero, and continuity supplies a strictly positive finite $\epsilon$ for which $\operatorname{Re}q_{ab}(i\omega)\lt 0$. No zero or infinite component is used in the chosen network. By continuity of this analytic rational function at the finite imaginary-axis point, the strict negative real part persists for sufficiently small positive $\sigma$, and hence violates the open-half-plane PR definition.

The construction is a tree of maximum degree three with $m+2$ boundary leaves. Identifying all $c_j$ as a single retained vertex $c$ leaves $A$ and $q_{ab}$ unchanged. The resulting graph has three retained terminals and an outerplanar embedding: place $a,v_1,\ldots,v_m,b,c$ on the outer face and draw the spokes from $c$ inside. This proves the converse. Corollary 2 follows by solving the strict inequality $m(\kappa-1)>1$ over the positive integers.

For an exact finite check, $m=2$, $r=8/5$, $\epsilon=1/100$, $\omega=10$ gives

$$
\operatorname{Re}q_{ab}(10i)
=-\frac{3662569}{13723130491690100}\lt 0.
$$

This is a finite certificate; it is not the proof of the quantified theorem.

## 6. A topology-sensitive certificate

The count of all eliminated vertices is unnecessary for a fixed boundary pair. Let $h_{ab}$ be the largest number of internal vertices on a simple $a$-to-$b$ path that has no other boundary vertex. If there is no such path, leave $h_{ab}$ undefined; the path formula shows $q_{ab}=0$. If the only paths are direct edges, put $h_{ab}=0$.

**Theorem 6 (path-sensitive radius).** If $h_{ab}\ge1$ and $\kappa\le1+1/h_{ab}$, then $q_{ab}$ is PR and has strictly positive real part at every finite point of the closed right half-plane. If $h_{ab}=0$, it is PR with no ratio restriction. This certificate is sharp over the class of networks with a prescribed value of $h_{ab}$, but it is not a fixed-graph necessity criterion.

*Proof.* Each summand in the path formula has $k\le h_{ab}$. Apply the angle argument in Section 4 with $h=h_{ab}$ in place of $m$. All summands lie strictly in the right half-plane at every finite frequency. The comb counterexample has $h_{ab}=m$ and proves class sharpness. QED.

As a concrete distinction, take $a,b$ connected through one internal vertex $v$, and attach an arbitrarily large internal tree to $v$, with that tree ultimately connected to a third retained terminal $c$. Every $a$-to-$b$ simple path still uses only $v$, so $h_{ab}=1$. The certificate permits $\kappa\le2$ independently of the number of off-path internal vertices. Those vertices can change the pivot magnitude and phase within its sector; they do not increase the path factor count. The theorem neither offers a polynomial-time algorithm for the longest simple path on arbitrary graphs nor needs one: any certified upper bound on $h_{ab}$ also gives a valid, possibly weaker certificate. The global count $m$ is always such an upper bound.

## 7. Exact finite-component classification of the comb

The singular conductance limit used for sharpness can be replaced by a complete finite-parameter criterion. Fix a time scale $a>0$, let $b\ge a$, set $\kappa=b/a$, and take a comb whose chain edges have admittance $\epsilon/(1+bs)$ and side edges have admittance $1/(1+as)$, with $\epsilon>0$. The earlier tree and three-terminal realizations give the same endpoint function. Here the symbol $a$ is a time constant; boundary vertices are referred to as the left and right endpoints in this section.

Write

$$
T_m=\operatorname{tridiag}(-1,2,-1),\quad
t=\frac{\epsilon}{\kappa},\quad
S_m(t)=\operatorname{tr}(I_m+tT_m)^{-1}.
\tag{4}
$$

The quadratic form of $T_m$ is

$$
x^TT_mx=x_1^2+x_m^2+\sum_{j=1}^{m-1}(x_{j+1}-x_j)^2.
$$

For $m=1$ the two endpoint terms both refer to $x_1$, giving $2x_1^2$. In every dimension $T_m$ is positive definite and its eigenvalues $\lambda_j$ lie strictly between zero and four. The latter follows either from the sine eigenvectors, $\lambda_j=2-2\cos(j\pi/(m+1))$, or from the same quadratic form and the strict equality conditions in its upper bound.

**Theorem 7 (finite comb criterion).** The exact endpoint branch of this finite comb is PR if and only if

$$
(\kappa-1)S_m(\epsilon/\kappa)\le1.
\tag{5}
$$

Equality belongs to the PR side. If (5) fails, the real part is negative at all sufficiently large imaginary-axis frequencies and also at some points with strictly positive real part. If (5) holds, the endpoint function has positive real part at every finite point of the closed right half-plane.

*Proof.* Diagonalize $T_m$ by a real orthogonal matrix. Formula (3), without a limiting operation, gives

$$
q(s)=C\frac{(1+as)^m}{(1+bs)\prod_{j=1}^m(1+c_js)},\quad
C=\frac{\epsilon^{m+1}}{\prod_{j=1}^m(1+\epsilon\lambda_j)}>0,
\tag{6}
$$

where

$$
c_j=\frac{b+\epsilon\lambda_j a}{1+\epsilon\lambda_j},
\qquad a\le c_j\le b.
$$

All poles are strictly negative real numbers; cancellations, if any, cause no difficulty. Put $c_0=b$ and $r_j=a/c_j$ for $j=0,\ldots,m$. For $\omega>0$ set $x=1/(a\omega)$. A continuous phase lag of $q(i\omega)$ is

$$
F(\omega)=\sum_{j=0}^m\arctan(c_j\omega)-m\arctan(a\omega)
=\frac\pi2+m\arctan x-\sum_{j=0}^m\arctan(r_jx).
\tag{7}
$$

The first expression makes $F>0$. Define $D_{\rm sum}=\sum_{j=0}^m r_j$. If $D_{\rm sum}\ge m$, concavity of arctan on the nonnegative half-line and $\arctan(0)=0$ give

$$
\sum_{j=0}^m\arctan(r_jx)\ge D_{\rm sum}\arctan x\ge m\arctan x.
$$

Thus $0\lt F\le\pi/2$, and $\operatorname{Re}q(i\omega)\ge0$. In fact it is strictly positive for finite $\omega$: when $D_{\rm sum}>m$ the inequality is strict; when $D_{\rm sum}=m$, at least one $r_j\lt 1$ and strict concavity makes that term strict. The case $\kappa=1$ has $q(s)=C/(1+as)$, so it is also strictly positive in real part.

For $\sigma\ge0$, replace $s$ by $\sigma+i\omega$ in (6). Positive constant factors do not affect the phase. The transformed time constants are $a'=a/(1+a\sigma)$ and $c'_j=c_j/(1+c_j\sigma)$. Hence

$$
r'_j=\frac{a'}{c'_j}=\frac{r_j+a\sigma}{1+a\sigma},\qquad
\sum r'_j-m=\frac{D_{\rm sum}-m+a\sigma}{1+a\sigma}\ge0.
$$

The same argument proves the assertion at every finite closed right-half-plane point; negative $\omega$ follows by conjugation, and $\omega=0$ is immediate.

If $D_{\rm sum}\lt m$, (7) yields

$$
F(\omega)=\frac\pi2+(m-D_{\rm sum})x+O(x^3)\quad(x\downarrow0).
$$

Thus $F$ belongs to $(\pi/2,\pi)$ at all sufficiently large finite $\omega$, and $\operatorname{Re}q(i\omega)\lt 0$. Continuity at such a point gives the same strict inequality for a sufficiently small positive real part $\sigma$, so this violates the stated open-half-plane PR definition.

It remains to rewrite the condition. For $j\ge1$,

$$
r_j=\frac{1+\epsilon\lambda_j}{\kappa+\epsilon\lambda_j}
=1-\frac{\kappa-1}{\kappa+\epsilon\lambda_j},\qquad r_0=\kappa^{-1}.
$$

Therefore

$$
D_{\rm sum}-m
=\frac{1-(\kappa-1)S_m(\epsilon/\kappa)}{\kappa}.
\tag{8}
$$

The two conditions are equivalent. QED.

### 7.1 Closed trace formula and an exact rational recurrence

**Lemma 8 (trace formula).** For $t>0$, define

$$
c=1+2t,\quad \Delta=\sqrt{1+4t},\quad
\rho=\frac{c-\Delta}{c+\Delta}\in(0,1).
$$

Then

$$
S_m(t)=\frac{m+1}{\Delta}
\frac{1+\rho^{m+1}}{1-\rho^{m+1}}-\frac{c}{\Delta^2}.
\tag{9}
$$

For fixed $t>0$, $S_m(t)$ is strictly increasing in $m$. Put $S_0(t)=0$ for the empty matrix. Uniformly for $t$ in any compact subinterval of $(0,\infty)$,

$$
S_m(t)=\frac{m}{\sqrt{1+4t}}+O(1).
\tag{10}
$$

*Proof.* Initially treat $c$ and $t$ as independent variables. Let $P_m(c,t)=\det(cI_m-tA_{\rm path})$, where $A_{\rm path}$ has ones on its neighboring off-diagonals. Set $P_0=1$, $P_1=c$. Expansion along an end vertex gives

$$
P_m=cP_{m-1}-t^2P_{m-2}.
$$

For $c>2t$, let $d=\sqrt{c^2-4t^2}$, $\mu_+=(c+d)/2$ and $\mu_-=(c-d)/2$. The recurrence and its initial values imply

$$
P_m(c,t)=\frac{\mu_+^{m+1}-\mu_-^{m+1}}d.
$$

Jacobi's determinant derivative, or differentiation of the product of the real eigenvalues, gives $\partial_c\log P_m=\operatorname{tr}(cI_m-tA_{\rm path})^{-1}$. At fixed $t$, $\partial_c\mu_+=\mu_+/d$, $\partial_c\mu_-=-\mu_-/d$, and $\partial_c d=c/d$. Consequently

$$
\partial_c\log P_m
=\frac{m+1}d\frac{\mu_+^{m+1}+\mu_-^{m+1}}
{\mu_+^{m+1}-\mu_-^{m+1}}-\frac{c}{d^2}.
$$

Only now substitute $c=1+2t$, so $d=\Delta$ and $\mu_-/\mu_+=\rho$. This proves (9). Differentiating a formula in which $c$ was already constrained to $1+2t$ would not give the required trace.

The initial comparison is $S_1(t)>0=S_0(t)$. For strict increase at positive $m$, border $B_m=I_m+tT_m$ to form $B_{m+1}$. The new off-diagonal column is $-t e_m$ and its positive scalar Schur pivot is $d_m$. Block inversion gives

$$
S_{m+1}=S_m+d_m^{-1}
\left(1+t^2\|B_m^{-1}e_m\|^2\right)>S_m.
$$

Finally, in a compact positive $t$ interval, $\rho$ is uniformly bounded by a number strictly below one; $(m+1)\rho^{m+1}/(1-\rho^{m+1})$ is uniformly bounded and tends to zero. The remaining constant in (9) is bounded as well, proving (10). QED.

For rational $t$, no trigonometry, eigenvalue computation, or square root is needed to test (5) exactly. Alongside $P_m$ use $Q_m=\partial_cP_m$ with $Q_0=0$, $Q_1=1$ and

$$
Q_m=P_{m-1}+cQ_{m-1}-t^2Q_{m-2}.
$$

Evaluate the rational recurrences at $c=1+2t$; then $S_m=Q_m/P_m$. This provides exact certificates with $O(m)$ rational arithmetic operations. That operation count does not claim an $O(m)$ bit complexity bound.

### 7.2 Explicit finite sharpness parameters

**Proposition 9 (constructive supercritical choice).** Fix $m\ge1$ and $\kappa>1+1/m$. The positive finite choice

$$
\epsilon=\frac\kappa8\big(m(\kappa-1)-1\big)
\tag{11}
$$

makes the comb non-PR. More generally, every positive $\epsilon\lt \kappa(m(\kappa-1)-1)/4$ does so.

*Proof.* Since $0\lt \lambda_j\lt 4$,

$$
S_m(t)>\frac{m}{1+4t}.
$$

With (11), $(\kappa-1)S_m(\epsilon/\kappa)>2m(\kappa-1)/(1+m(\kappa-1))>1$. Theorem 7 applies. The more general inequality follows identically. QED.

A finite failure frequency can also be selected without an unspecified limiting step. Set $d=m-D_{\rm sum}>0$ using (8), and choose

$$
x=\min\left\{\frac1{2m},\sqrt{\frac{3d}{2m}}\right\},\qquad
\omega=\frac1{ax}.
\tag{12}
$$

The elementary inequalities $u-u^3/3\le\arctan u\le u$ for $u\ge0$ imply

$$
\sum_j\arctan(r_jx)-m\arctan x
\le-dx+\frac{mx^3}3\le-\frac{dx}2\lt 0.
$$

On the other hand, $F-\pi/2\le m\arctan x\le mx\le1/2$. Thus $\pi/2\lt F\le\pi/2+1/2\lt \pi$, proving $\operatorname{Re}q(i\omega)\lt 0$ for this finite explicit frequency. Formula (12) need not minimize the frequency or the component dynamic range.

## 8. Equal resistances and the near-homogeneous limit

Set $\epsilon=1$ and $a=1$. Every physical resistor is now exactly one, while each inductor is either one or $\kappa$. No component magnitude tends to zero or infinity as $\kappa$ decreases to one. The tree continues to have maximum degree three, though its number of retained leaves grows with $m$; the alternative three-terminal graph has an unbounded degree at its common side terminal.

**Theorem 10 (bounded-component failure and its sharp comb scale).** For every $\kappa>1$ there is a finite $m$ for which this equal-resistance comb has a non-PR endpoint branch. Let $m_{\rm eq}(\kappa)$ be the least such $m$. Then it is exactly the least positive integer satisfying

$$
(\kappa-1)S_m(1/\kappa)>1,
\tag{13}
$$

and

$$
\lim_{\kappa\downarrow1}(\kappa-1)m_{\rm eq}(\kappa)=\sqrt5.
\tag{14}
$$

The number $m_{\rm eq}$ is the minimum within this specified equal-resistance comb family. It is not the minimum over all equal-resistance graphs.

*Proof.* Theorem 7 proves (13), including the strict inequality at failure. Since $S_m(1/\kappa)>m/(1+4/\kappa)$, a sufficiently large $m$ satisfies (13); strict increase from Lemma 8 defines a unique first failure. Put $\delta=\kappa-1$. Because $S_m\le m$, failure implies $\delta m>1$, hence $m_{\rm eq}$ tends to infinity when $\delta$ decreases to zero. For $\kappa$ in $(1,2]$, $t=1/\kappa$ lies in $[1/2,1)$, so (10) is uniform. Minimality gives

$$
\delta S_{m_{\rm eq}-1}(1/\kappa)\le1
\lt \delta S_{m_{\rm eq}}(1/\kappa).
$$

Substitute (10) into both inequalities. They squeeze $\delta m_{\rm eq}/\sqrt{1+4/\kappa}$ between $1+O(\delta)$ bounds. Since $\sqrt{1+4/\kappa}$ tends to $\sqrt5$, (14) follows. QED.

For reference, exact rational recurrences give the following first failures. Values are dimensionless and concern the named comb, not every graph.

| Time-constant ratio $\kappa$ | Universal first possible failure | Equal-resistance comb first failure |
| --- | ---: | ---: |
| 3/2 | 3 | 5 |
| 6/5 | 6 | 11 |
| 11/10 | 11 | 22 |
| 21/20 | 21 | 45 |
| 51/50 | 51 | 112 |
| 101/100 | 101 | 224 |

For $\kappa=3/2$, the exact criterion values at the adjacent sizes are

$$
\tfrac12S_4(2/3)=\frac{1806}{1829}\lt 1,\qquad
\tfrac12S_5(2/3)=\frac{9701}{7770}>1.
$$

At $\kappa=1.01$, the last row says two different things: 100 eliminated vertices are universally safe by Theorem 1; a counterexample is possible already at 101 if conductances can vary; the specified equal-resistance comb first fails at 224. It does not assert that a given network with 101 or 224 eliminated vertices fails.

The amplitude of the failing endpoint interaction can decay rapidly with path length. Theorem 10 removes extreme component ratios from the existence construction, but it proves neither a macroscopic error amplitude nor loss of matrix passivity. A practical error budget, a prescribed terminal set, bounded node degrees in a fixed-terminal construction, and restrictions on approximation bandwidth require additional analysis.

## 9. Passivity, interpretation, and limitations

For an arbitrary boundary voltage $v_B$, its harmonic extension $v$ satisfies

$$
v_B^*K(s)v_B=\sum_e y_e(s)|\Delta_e v|^2.
\tag{15}
$$

Thus the full exact $K$ remains a passive matrix-valued transfer function for every positive RL network, including all counterexamples. A negative $\operatorname{Re}q_{ab}$ describes a failure of a restricted scalar branch representation, not energy generation or instability of the original network. When $|B|=2$, $K=q_{ab}\begin{pmatrix}1&-1\\-1&1\end{pmatrix}$, and (15) proves PR of $q_{ab}$ at any heterogeneity.

In a boundary-only graph of independent scalar two-terminal branch functions, the aggregate branch connecting $a$ and $b$ is uniquely $-K_{ab}$. A sum of passive scalar admittances has nonnegative real part; consequently, a counterexample cannot have that exact representation. Hidden connection vertices, coupled elements, or a passive multiport state-space realization evade this restriction and are not ruled out. Conversely, PR does not assert that a branch remains a single resistor in series with a single inductor.

The theorem is exact and worst-case. It does not assert that every graph above the threshold fails, that the failing branch is large, or that a fixed-frequency fitted RL approximation is accurate. The first sharpness proof uses a small-conductance limit, while Sections 7 and 8 supply finite parameters and an equal-resistance family. The magnitude of a failing interaction can nevertheless be very small. We do not infer practical approximation error or loss of stability. A prescribed bandwidth, a lower bound on failure amplitude, or necessity for a specified graph would require additional results.

## 10. Reproducible finite checks

The accompanying executable uses exact rational complex arithmetic for direct Kron elimination, an independent tridiagonal recurrence, and explicit simple-path sums. It checks 64 direct-versus-recurrence comb instances, two finite negative-real-part certificates, 19 exact path identities containing 31 path terms, and 15 adjacent-size certificates for the first failing equal-resistance comb. The displayed six-row table is a subset of those exact results. Four trace-formula comparisons provide additional numerical diagnostics.

A separate binary64 calculation evaluates 48 general graphs at 15 complex frequencies each, including the threshold equality, nonzero real parts, empty internal sets and parallel edges. It checks 3,525 supported boundary pairs and 1,035 absent pairs. Twelve two-terminal examples contribute 96 additional evaluations with time-constant ratios up to 100. All instance parameters and fixed random seeds are retained. These finite checks test algebra, implementation and edge cases; the quantified conclusions rest on the preceding proofs. Floating-point checks have no interval-certification claim. No device experiment or proof-assistant verification is reported.

## References

[1] F. Dörfler and F. Bullo. Kron reduction of graphs with applications to electrical networks. IEEE Transactions on Circuits and Systems I 60(1), 150-163 (2013). DOI: 10.1109/TCSI.2012.2215780.

[2] F. Dörfler, S. V. Dhople, B. B. Johnson, A. Hamadeh. Synchronization of nonlinear circuits in dynamic electrical networks. European Control Conference, 552-557 (2014). DOI: 10.1109/ECC.2014.6862501. Author full text: https://people.ee.ethz.ch/~floriand/docs/Articles/Dorfler_ECC_2014.pdf.

[3] M. K. Singh, S. Dhople, F. Dörfler, G. B. Giannakis. Time-domain generalization of Kron reduction. IEEE Control Systems Letters 7, 259-264 (2023). DOI: 10.1109/LCSYS.2022.3185939. Author preprint: https://arxiv.org/abs/2203.12084.

[4] A. Floriduz, M. Tucci, S. Riverso, G. Ferrari-Trecate. Approximate Kron reduction methods for electrical networks with applications to plug-and-play control of AC islanded microgrids. IEEE Transactions on Control Systems Technology 27(6), 2403-2416 (2019). DOI: 10.1109/TCST.2018.2863645.

[5] F. Dörfler, J. W. Simpson-Porco, F. Bullo. Electrical networks and algebraic graph theory: models, properties, and applications. Proceedings of the IEEE 106(5), 977-1005 (2018). DOI: 10.1109/JPROC.2018.2821924. Author full text: https://www.control.utoronto.ca/~jwsimpson/papers/2017k.pdf.

[6] B. Jones and M. West. Covariance decomposition in undirected Gaussian graphical models. Biometrika 92(4), 779-786 (2005). DOI: 10.1093/biomet/92.4.779. Author full text: https://www2.stat.duke.edu/~mw/MWextrapubs/Jones2005.pdf.

[7] S. Y. Caliskan and P. Tabuada. Towards Kron reduction of generalized electrical networks. Automatica 50(10), 2586-2590 (2014). DOI: 10.1016/j.automatica.2014.08.017.

[8] D. Wang, X. Mao, W. Chen, L. Qiu. On the phases of a semi-sectorial matrix and the essential phase of a Laplacian. Linear Algebra and Its Applications 676, 441-458 (2023). DOI: 10.1016/j.laa.2023.07.014. Author preprint (earlier title and author order): https://arxiv.org/abs/2205.07607.

The references establish the baseline and the imported tools. Literature access levels and the finite search boundary are recorded separately. This manuscript has not been externally peer reviewed and contains no Lean-verified claims.
