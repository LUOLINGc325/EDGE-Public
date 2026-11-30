# Exact one-use private information of the dephrasure channel

One-sided entropy contraction, an arbitrary-ensemble converse, and sharp entropy stability

# Abstract

We determine the one-use private information of the qubit dephrasure channel for every dephasing and erasure parameter. The exact optimum over all finite ensembles is attained by two equally weighted antipodal equatorial states, with a uniquely determined mixed-state radius in the nondegenerate positive region. This proves the private-code conjecture on the original $q=3p$ slice and its full two-parameter extension. The converse combines the universal axial-mean theorem with a nonlinear complementary relative-entropy inequality for an input state whose latitude is at least that of an axial reference. A probability mixture for the pure-pole contrast and a signed-measure representation for mixed inputs yield the inequality through explicitly bounded cumulative functions and a direct Jensen--Steffensen argument. A support-weight contact equation then makes one such input sufficient to control every maximizing ensemble.

The exact value also gives the sharp all-ensemble information curve by supporting-line duality. In nats, if $I$ is input Holevo information and $J$ is receiver-minus-complement Holevo information for dephasing, then $J\le F(cF^{-1}(I))$, where $F(t)=\ln2-h(\sqrt t)$ and $c=(1-2p)^2$; equality is achievable for every $I\in[0,\ln2]$. Consequently $cI-J\ge c(1-c)I^2/3$, with the optimal coefficient. The complete earlier proofs of sharp linear contraction, the exact zero-information region, fixed-latitude optimization, uniform critical asymptotics, asymptotic optimizer rigidity, local exact support classification, axial reduction, and explicit interval certificates are retained. With $q_c=c/(1+c)$ and $\delta=q_c-q$, the unrestricted optimum is $3(1+c)^3\delta^2/[4c(1-c)\ln2]+o(\delta^2)$. The value formula does not assert a classification of all maximizing ensembles throughout the parameter rectangle, additivity, tensorization, or a regularized unassisted capacity formula. Numerical diagnostics are distinguished from analytic proofs and exhaustive interval certificates. No external peer review or Lean verification is claimed.

# 1. Model, definitions, and research question

Let $p\in[0,1/2]$, $q\in[0,1]$, $s=1-2p$, $c=s^2$, and $d=1-c$. All information quantities use bits unless explicitly marked as natural-log quantities. Set


$$
H(r)=h_2((1+r)/2),\qquad h(r)=(\ln2)H(r),\qquad 0\le r\le1.
$$


The dephasing map $D_s$ multiplies the first two Bloch coordinates by $s$ and preserves the third. The flagged channel introduced in [1] is


$$
\mathcal N_{p,q}(\rho)=(1-q)D_s(\rho)\oplus q|e\rangle\langle e|,
\qquad D_s(\rho)=(1-p)\rho+pZ\rho Z.
\tag{1.1}
$$


The input is $\rho_v=(I+xX+yY+zZ)/2$ for $|v|\le1$, $v=(x,y,z)$. The erasure flag is orthogonal to the qubit output. A complementary channel has the form


$$
\mathcal N^c_{p,q}(\rho_v)=q\rho_v\oplus(1-q)D_s^c(\rho_v),\qquad
D_s^c(\rho_v)=
\begin{pmatrix}1-p&\sqrt{p(1-p)}z\\\sqrt{p(1-p)}z&p\end{pmatrix}.
\tag{1.2}
$$


Write $\tau^2=x^2+y^2$, $R^2=\tau^2+z^2$, $A=c\tau^2+z^2$, and $B=c+dz^2$. The qubit block entropies are $H(\sqrt A)$ and $H(\sqrt B)$. The entropy of orthogonal blocks is the Shannon entropy of the block weights plus the weighted block entropies. The common $h_2(q)$ therefore cancels in the coherent information, giving


$$
g(v)=H(\sqrt A)-H(\sqrt B),\qquad
f_q(v)=(1-q)g(v)-qH(R).
\tag{1.3}
$$


For a finite ensemble $\mathcal E=\{w_i,\rho_{v_i}\}$ with nonnegative weights summing to one, let $\bar v=\sum_iw_iv_i$ and


$$
\chi(\mathcal E)=S(\bar\rho)-\sum_iw_iS(\rho_i).
$$


The one-use private information is


$$
P(\mathcal E)=\chi(\mathcal N\mathcal E)-\chi(\mathcal N^c\mathcal E)
=f_q(\bar v)-\sum_iw_if_q(v_i),\qquad
P^{(1)}=\sup_{\mathcal E}P(\mathcal E).
\tag{1.4}
$$


Labels are classical; there is no untouched quantum reference. Negative $P(\mathcal E)$ is possible, while $P^{(1)}\ge0$ because identical input states give zero. The supremum is zero precisely when $f_q$ is convex: its failure on a two-point segment gives a positive Jensen gap, and convexity bounds all finite ensembles.

The central result of this manuscript is the exact formula


$$
P^{(1)}=P_{\rm eq}:=
\max_{0\le r\le1}\{(1-q)[1-H(sr)]-q[1-H(r)]\}.
\tag{1.5}
$$


The right side is achieved by equal weights on $(r,0,0)$ and $(-r,0,0)$. The original conjecture in [1, Section VII] concerns the slice $q=3p$; equation (1.5) proves its stronger extension to the full parameter rectangle. Sections 20--22 supply the unrestricted converse, including ensembles of different latitudes, and treat every parameter endpoint. Earlier parts of the manuscript establish fixed-latitude optimization, the previously known maximally-mixed coherent-information regime, exact codes near the threshold, and a directed-interval certificate. Section 15 proves the global axial-mean reduction used by the final converse. These earlier proofs are retained as independent structural and quantitative results.

# 2. Main results and their logical limits

**Theorem 1 (sharp privacy contraction and exact zero region).** For every qubit state $\rho$ and full-rank qubit state $\sigma$,


$$
D(D_s\rho\Vert D_s\sigma)-D(D_s^c\rho\Vert D_s^c\sigma)
\le cD(\rho\Vert\sigma).
\tag{2.1}
$$


The best possible coefficient is $c=s^2$. For every finite ensemble,


$$
\chi(D_s\mathcal E)-\chi(D_s^c\mathcal E)\le c\chi(\mathcal E).
\tag{2.2}
$$


Consequently


$$
P^{(1)}=0\quad\Longleftrightarrow\quad q\ge q_c:=\frac c{1+c}.
\tag{2.3}
$$


For $0< c<1$, inequality (2.1) is strict for $\rho\ne\sigma$. At and above $q_c$, every ensemble containing two distinct positive-weight inputs has strictly negative private information; zero is attained only when all positive-weight inputs are identical. The assertions about strictness exclude $c=0,1$ at their critical endpoints.

**Theorem 2 (complete fixed-latitude optimization).** For each fixed $z\in[-1,1]$, define


$$
G_q(z)=f_q(0,0,z)-\min_{x^2+y^2\le1-z^2}f_q(x,y,z).
\tag{2.4}
$$


Then


$$
\sup_{\mathcal E:\,z_i=z}P(\mathcal E)=G_q(z)\le G_q(0)=P_{\rm eq}.
\tag{2.5}
$$


This includes every finite ensemble cardinality, weight distribution, transverse mean and radius. If $0< c<1$ and $0< q< q_c$, $G_q$ decreases strictly with $z^2$, and its minimizing transverse radius at each $|z|<1$ is unique. A zero-transverse-mean ensemble on the minimizing circle attains the fixed-latitude optimum. Angular or label uniqueness is not asserted.

**Theorem 3 (restricted critical law and local deficit).** For fixed $0< c<1$ and $\delta=q_c-q\downarrow0$,


$$
r_*^2=\frac{3(1+c)^2}{c(1-c)}\delta+O(\delta^2),\qquad
P_{\rm eq}=\frac{3(1+c)^3}{4c(1-c)\ln2}\delta^2+O(\delta^3).
\tag{2.6}
$$


For a fixed axial center and fixed finite transverse ensemble shape, the contraction deficit divided by input Holevo information squared has limit at least $c(1-c)\ln2/3$. The sharp coefficient is attained asymptotically by zero-mean, constant-radius equatorial ensembles. The precise hypotheses and proof are in Section 8. This fixed-center result alone is local. Sections 10–12 establish the uniform all-ensemble bound and exact leading coefficient with moving means, vanishing probabilities, and boundary states included.

**Theorem 4 (global deficit and sharp unrestricted critical law).** Fix $0< c<1$. Use nats for $I=(\ln2)\chi$ and $D=(\ln2)\Delta$, with $\Delta$ as in Section 4. For every finite ensemble,


$$
D\ge\kappa_c I^2,\qquad \kappa_c=\frac{9c(1-c)}{700+160\sqrt3}.
\tag{2.7}
$$


For every sequence of finite ensembles with $0< I_n\to0$,


$$
\liminf_n D_n/I_n^2\ge c(1-c)/3.
\tag{2.8}
$$


Both bounds are uniform over arbitrary cardinalities, probabilities, and states in the closed Bloch ball. The coefficient in (2.8) is sharp, and its normalized version is uniform over $c$ in compact subsets of $(0,1)$. Consequently,


$$
P^{(1)}(\mathcal N_{p,q_c-\delta})
=\frac{3(1+c)^3}{4c(1-c)\ln2}\delta^2+o(\delta^2),
\qquad P^{(1)}/P_{\rm eq}\longrightarrow1.
\tag{2.9}
$$


**Theorem 5 (necessary critical encoding scales).** Fix $0< c<1$. For every asymptotically optimal critical family, with $w=(x,y)$, centered variances $V_w=\mathbb E|w|^2-|\mathbb Ew|^2$ and $V_z=\mathbb Ez^2-(\mathbb Ez)^2$,


$$
\frac I\delta\longrightarrow\frac{3(1+c)^2}{2c(1-c)},\qquad
\frac D{I^2}\longrightarrow\frac{c(1-c)}3,\qquad
\bar v\longrightarrow0,
\tag{2.10}
$$


$$
V_z=o(\delta^2),\qquad
\frac{V_w}\delta\longrightarrow\frac{3(1+c)^2}{c(1-c)}.
\tag{2.11}
$$


**Theorem 6 (exact unrestricted optimizer near the threshold).** For every nonempty compact set $K_0\subset(0,1)$, there is $\eta_{K_0}>0$ such that


$$
P^{(1)}(c,q)=P_{\rm eq}(c,q)
\quad\text{for }c\in K_0,\quad 0< q_c(c)-q<\eta_{K_0}.
\tag{2.12}
$$


After deleting zero-weight labels, every maximizing finite ensemble in this range has mean exactly zero and all its states on the equatorial circle of radius $r_*(c,q)$. Conversely every finite zero-mean ensemble on that circle attains the optimum. The width is existential; no numerical width or angular uniqueness is claimed. This complete support characterization is asserted only in the stated neighborhood; Theorem 11 extends the value formula throughout the parameter rectangle. On the original $q=3p$ slice, there exists $\epsilon>0$ such that the proposed code is exactly optimal for $p_* -\epsilon< p< p_*$, with $p_*$ defined in Section 12.

Theorem 4 is proved in Sections 10–12; Theorem 5 in Section 13; Theorem 6 in Section 14. Theorems 4–5 apply to approximately optimal sequences, whereas the exact support characterization in Theorem 6 applies to actual maximizers in the stated interval. None of Theorems 1–6 implies a tensor-power, regularized-private-capacity, or quantum-capacity formula.



**Theorem 7 (global axial-mean reduction).** Assume $0< c<1$ and $0< q< q_c$. Every globally maximizing finite ensemble has zero transverse mean. In nats, put


$$
f(r,z)=(\ln2)f_q(r,0,z),\quad
a_q(z)=f(0,z),\quad m_q(z)=\min_{0\le r\le\sqrt{1-z^2}} f(r,z).
$$


Then, with $\operatorname{co}$ the greatest convex minorant on $[-1,1]$,


$$
(\ln2)P^{(1)}
=\max_{-1\le z\le1}\{a_q(z)-\operatorname{co}m_q(z)\}
\tag{2.13}
$$


$$
=\max_{\substack{0\le\lambda\le1\\-1\le z_1,z_2\le1}}
\left\{a_q(\lambda z_1+(1-\lambda)z_2)
-\lambda m_q(z_1)-(1-\lambda)m_q(z_2)\right\}.
\tag{2.14}
$$


An unrestricted optimum exists. The scalar envelope value is attained by at most two latitudes, each implemented by a transverse antipodal pair. Independently, ordinary graph compression gives an optimal ensemble on at most three signed-meridian states. These are existence statements, not uniqueness assertions. The minimizing radius in $m_q(z)$ is the unique interior solution already determined in Section 5, except at the poles. Theorem 7 alone does not locate the maximum in (2.13); Theorem 11 and Section 22 prove that zero is a maximizing latitude.

**Theorem 8 (strict entropy-ratio and latitude-gain concavity).** Let $K(t)=\operatorname{atanh}(\sqrt t)/\sqrt t$, $K(0)=1$. The ratio $Q=K/K'$ has a convergent expansion


$$
Q(t)=3-\sum_{n\ge1}p_nt^n,\qquad p_n>0,\quad |t|<1.
$$


Thus $Q''<0$ on $[0,1)$. In the same nondegenerate positive-information region, the fixed-latitude gain $\mathcal G(w)=(\ln2)G_q(\sqrt w)$ satisfies $\mathcal G''(w)<0$ for $0\le w<1$. In particular $(\ln2)G_q(z)$ is strictly concave on $[-1,1]$. Section 16 proves both statements. The earlier strict monotonicity result is preserved and strengthened.

**Theorem 9 (effective exact codes on an explicit interval).** On the original slice $q=3p$, the equal equatorial mixed-state code attains the unrestricted one-use optimum for every


$$
0\le p\le \frac{111}{1000}.
$$


The continuous certificate covers $p\in[1081/10000,111/1000]$ and overlaps the earlier coherent-information regime at its left endpoint. Sections 17 and 18 provide the complete sufficient theorem, directed-interval covering argument, endpoint treatment, rational witnesses, and overlap proof. The interval certificate uses arbitrary-precision interval arithmetic; it is not a kernel-checked proof. Theorem 6 separately supplies a nonempty terminal interval near $p_*$. Those two sufficient-method intervals are not shown to meet; Theorem 11 proves the value formula independently of such an overlap.

Theorems 7 and 11 together prove the scalar convex-envelope comparison


$$
a_q(z)-\operatorname{co}m_q(z)\le a_q(0)-m_q(0)\quad(-1\le z\le1)\tag{2.15}
$$


for all parameters in the nondegenerate positive-information region. No classification of all convex-envelope contact sets is required for this inequality. All theorems here concern one use only.


**Theorem 10 (one-sided nonlinear complementary contraction).** Use nats and set $F(t)=\ln2-h(\sqrt t)$. Let $\sigma_z$ have Bloch vector $(0,0,z)$ with $0\le z<1$, and let $\rho$ have Bloch vector $(v_1,v_2,u)$ satisfying $z\le u\le1$ and $v_1^2+v_2^2+u^2\le1$. For $I=D(\rho\Vert\sigma_z)$ and $0\le c\le1$, one has $0\le I\le\ln2$ and


$$
D(D_{\sqrt c}\rho\Vert D_{\sqrt c}\sigma_z)
-D(D_{\sqrt c}^{\,c}\rho\Vert D_{\sqrt c}^{\,c}\sigma_z)
\le F(cF^{-1}(I)).
$$


The latitude condition is part of the statement. Sections 20 and 21 prove the result for mixed and pure inputs, including the degenerate channel parameters.

**Theorem 11 (exact private information for all channel parameters).** For every $p\in[0,1/2]$ and $q\in[0,1]$, with $c=(1-2p)^2$,


$$
P^{(1)}(\mathcal N_{p,q})
=\frac1{\ln2}\max_{0\le t\le1}\{(1-q)F(ct)-qF(t)\}
=P_{\rm eq}.
$$


In the region $0< c<1$ and $0< q< q_c$, the maximizing squared radius $t_*$ is the unique solution in $(0,1)$ of $qK(t_*)=(1-q)cK(ct_*)$. The equal antipodal equatorial pair of radius $\sqrt{t_*}$ attains the optimum. Section 22 gives the complete proof and all boundary cases. It also proves the sharp all-ensemble information curve (Corollary 12) and the sharp global quadratic deficit (Corollary 13), closing (9.2) and (9.1), respectively. Theorem 11 determines the value and an attaining ensemble; it does not extend the full support classification of Theorem 6 to all parameters.

# 3. Strict convexity through a logarithmic integral

Define the natural-log function used in this section and again in Sections 10–13:


$$
J(v):=(\ln2)[g(v)-cH(R)]
=h(\sqrt{c\tau^2+z^2})-h(\sqrt{c+dz^2})-ch(R).
\tag{3.0}
$$


We first prove that $J$ is strictly convex for $0< c<1$. The following derivation is independent of the rational matrix factorization in Appendix A.

### 3.1 Validated logarithmic-integral identity

Write `F(a)=ln2−h(sqrt a)`. Since


$$
F'(a)=\frac12\frac{\operatorname{atanh}\sqrt a}{\sqrt a}
=\frac12\int_0^1\frac{dt}{1-t^2a},
$$


integration in a gives


$$
F(a)=-\frac12\int_0^1\frac{\ln(1-t^2a)}{t^2}\,dt.
\tag{3.1.1}
$$


The integrand at t=0 is interpreted continuously. Put


$$
Y_t(v)=\frac{t^2\tau^2}{1-t^2z^2},\qquad
\phi_c(y)=\ln(1-cy)-c\ln(1-y).
$$


On the open unit ball, `0≤Y_t<1`. Substituting (3.1.1) and cancelling all terms involving `ln(1−t²z²)` yields


$$
J(v)=J_0(z)+\frac12\int_0^1\frac{\phi_c(Y_t(v))}{t^2}\,dt,
\tag{3.1.2}
$$


where


$$
J_0(z)=d h(|z|)-h(\sqrt{c+dz^2}).
\tag{3.1.3}
$$


This identity is exact, not an expansion. Since `phi_c(y)=cd y²/2+O(y³)`, the integrand in (3.1.2) is `O(t²)` at zero. All derivatives required below are dominated on compact subsets of the open ball.

### 3.2 Convexity, strict convexity, and equality

#### 3.2.1 Joint convexity of Y

For fixed `lambda=t²>0`, write `R=1−lambda z²>0` and `w=(x,y)`. The function `|w|²/R` is jointly convex. Its Hessian has blocks


$$
H_{ww}=\frac2R I_2,\quad
H_{wz}=\frac{4\lambda z}{R^2}w,
$$



$$
H_{zz}=\frac{2\lambda |w|^2}{R^2}
+\frac{8\lambda^2z^2|w|^2}{R^3}.
$$


Its Schur complement relative to `H_ww` is exactly


$$
\frac{2\lambda |w|^2}{R^2}\ge0.
$$


Thus `Y_t=lambda|w|²/R` is convex. Its Hessian is positive definite when `tau>0` and t>0; on the z axis it is positive semidefinite.

#### 3.2.2 Increasing convex outer function

For `0≤y<1`,


$$
\phi_c'(y)=\frac{cd y}{(1-y)(1-cy)}\ge0,
$$



$$
\phi_c''(y)=\frac c{(1-y)^2}-\frac{c^2}{(1-cy)^2}>0.
$$


The last inequality follows because `1−cy≥1−y` and `0< c<1`. Consequently `phi_c∘Y_t` is convex. If `tau>0`, then `phi_c'(Y_t)>0`, so its Hessian is positive definite. At `tau=0`, both `phi_c'(Y_t)` and `grad Y_t` vanish, and the Hessian of this composition is zero.

#### 3.2.3 Positive axial curvature

Let `B=c+dz²` and `k(a)=atanh(sqrt a)/sqrt a`. Direct differentiation, using $2B k'(B)=1/(1-B)-k(B)$, gives


$$
J_0''(z)=\frac{cd}{B}(k(B)-1)>0
\tag{3.2.1}
$$


because `B≥c>0` and `k(B)>1` on the open ball.

#### 3.2.4 Strict convexity on the closed ball

Equations (3.1.2) and (3.2.1) prove that J is convex, with positive-definite Hessian off the z axis. On the z axis, it is strictly convex along that axis, although its two transverse Hessian eigenvalues vanish.

For any two distinct points of the closed ball, the open segment between them lies in the open ball. If the segment is not contained in the z axis, it contains a nonempty open subsegment off the axis, where the second derivative along the segment is strictly positive. If it is contained in the z axis, (3.2.1) gives strict convexity directly. Thus **J is strictly convex on the entire closed ball**.

This argument does not confuse a singular Hessian on the axis with failure of strict convexity. Boundary continuity supplies the final extension.

At `qcrit=c/(1+c)`, the bit-valued dephrasure coherent-information function is `J/((1+c)ln2)` and is strictly convex for `0< c<1`. Hence every finite ensemble containing at least two distinct states with positive probabilities has **strictly negative** private information at this threshold. Its supremum is zero, attained by any ensemble whose states are all identical. The same strict statement holds for larger q.

For the sharp relative-entropy-difference inequality stated in Theorem 1 and proved in Section 4, strict convexity implies strict inequality for distinct rho and sigma when sigma is full rank and `0< c<1`. The optimal coefficient c is approached by small transverse perturbations of the maximally mixed state; no pair of distinct full-rank states exactly saturates it.

Parameter endpoints must be treated separately: c=0, qcrit=0 and c=1, qcrit=1/2 both give a constant threshold function, so the strict-convexity statements above do not apply there.


# 4. Relative entropy, the zero region, and endpoints

For $0< c<1$ and full-rank $\sigma$, both $D_s\sigma$ and $D_s^c\sigma$ are full rank. The entropy derivative along a trace-preserving affine map $T$ is $dS(T\sigma)[\rho-\sigma]=-\operatorname{tr}(T(\rho-\sigma)\log_2(T\sigma))$. Thus the Bregman divergence of $J/\ln2$ at $(\rho,\sigma)$ is


$$
\frac{J(\rho)-J(\sigma)-dJ(\sigma)[\rho-\sigma]}{\ln2}
=cD(\rho\Vert\sigma)-D(D_s\rho\Vert D_s\sigma)+D(D_s^c\rho\Vert D_s^c\sigma).
\tag{4.1}
$$


Convexity proves nonnegativity, and strict convexity proves positivity for distinct inputs. Singular $\rho$ follows by continuity with the reference fixed full rank. We make no statement formed by subtracting two infinite relative entropies at an arbitrary singular reference.

The coefficient is optimal. Take $\sigma=I/2$ and $\rho=(I+\varepsilon X)/2$. Their complementary outputs coincide, and


$$
\frac{D(D_s\rho\Vert D_s\sigma)}{D(\rho\Vert\sigma)}
=\frac{1-H(s\varepsilon)}{1-H(\varepsilon)}\longrightarrow c.
\tag{4.2}
$$


At $c=0$ the dephasing and complementary outputs are unitarily equivalent diagonal states; the difference is zero. At $c=1$ dephasing is the identity and the complement is constant, so equality holds with coefficient one. These arguments avoid differentiating singular endpoint outputs.

Summing (2.1) with $\sigma=\bar\rho$ proves (2.2) when the ensemble average is full rank. If a qubit average is singular, it is pure. Positivity then forces every positive-weight component to be the same pure state, and all Holevo informations are zero. Hence (2.2) holds for all finite ensembles.

Define, in bits,


$$
\Delta(\mathcal E)=c\chi(\mathcal E)-\chi(D_s\mathcal E)+\chi(D_s^c\mathcal E)\ge0.
$$


The exact identity


$$
P(\mathcal E)=[(1-q)c-q]\chi(\mathcal E)-(1-q)\Delta(\mathcal E)
\tag{4.3}
$$


proves $P^{(1)}=0$ for $q\ge q_c$. Equivalently,


$$
(\ln2)f_q=(1-q)J+[(1-q)c-q]h(R)
$$


is convex there, since $J$ and $-h$ are convex. For $0< c<1$ it is strictly convex: at $q=q_c$ this follows from $J$, for $q_c< q<1$ from their nonnegative combination with a positive strict term, and at $q=1$ from strict concavity of qubit entropy. This yields the equality description in Theorem 1.

For $q< q_c$, the equatorial pair of radius $\varepsilon>0$ gives


$$
P_\varepsilon=(1-q)[1-H(s\varepsilon)]-q[1-H(\varepsilon)]
=\frac{(1-q)c-q}{2\ln2}\varepsilon^2+O(\varepsilon^4)>0
\tag{4.4}
$$


for sufficiently small $\varepsilon$. This proves the converse. The endpoints are exact: $c=0$ gives $P^{(1)}=0$ for all $q$; $c=1$ gives $f_q=(1-2q)H(R)$ and $P^{(1)}=\max\{1-2q,0\}$. The latter upper bound uses $0\le\chi(\mathcal E)\le1$ and is achieved by an equiprobable orthogonal pure pair when positive.

For $q< q_c$, (4.3) also yields


$$
P_{\rm eq}\le P^{(1)}\le(1-q)c-q.
\tag{4.5}
$$


The linear upper bound in (4.5) is insufficient for the quadratic all-ensemble asymptotic. The quantitative deficit in Section 10 improves it to a uniform quadratic upper bound, and Section 11 obtains the exact leading coefficient.

# 5. Exact optimization of all fixed-latitude ensembles

### 5.1 Definitions

Fix `0< c=s²<1`, `d=1−c`, and `0≤q≤1`. Write


$$
H(r)=h_2((1+r)/2),\qquad
F(t)=1-H(\sqrt t),\qquad 0\le t\le1,
$$


and define


$$
K(t)=\frac{\operatorname{atanh}\sqrt t}{\sqrt t},\quad K(0)=1,
\qquad C(t)=\frac1{K(t)}.
$$


Thus `F'(t)=K(t)/(2ln2)` on [0,1), and C extends continuously to C(1)=0.

At fixed latitude z with `w=z²`, let `u=x²+y²∈[0,1−w]`, `t=w+u`, `A=ct+dw`, and `B=c+dw`. The coherent-information function is


$$
f_q(u,z)=(1-q)\{H(\sqrt A)-H(\sqrt B)\}-qH(\sqrt t).
\tag{5.1.1}
$$


The symmetric-latitude gain is


$$
G_q(z)=f_q(0,z)-\min_{0\le u\le1-w}f_q(u,z).
\tag{5.1.2}
$$


For q<1 put `k=q/(1−q)`. Then


$$
\frac{G_q(z)}{1-q}
=\max_{w\le t\le1} L_k(w,t),
\tag{5.1.3}
$$



$$
L_k(w,t)=F(ct+dw)-kF(t)-(1-k)F(w).
\tag{5.1.4}
$$


At t=w this objective is zero.

### 5.2 Two scalar curvature facts

The representation


$$
K(t)=\int_0^1\frac{dv}{1-tv^2}
$$


gives


$$
K'(t)=\int_0^1\frac{v^2\,dv}{(1-tv^2)^2},\qquad
K''(t)=2\int_0^1\frac{v^4\,dv}{(1-tv^2)^3}.
$$


Cauchy–Schwarz applied to `(1−tv²)^(−1/2)` and `v²(1−tv²)^(−3/2)` gives


$$
K'(t)^2<\frac12K(t)K''(t),\qquad 0\le t<1.
\tag{5.2.1}
$$


The inequality is strict because `v²/(1−tv²)` is not almost everywhere constant.

Consequently


$$
C''(t)=\frac{2K'(t)^2-K(t)K''(t)}{K(t)^3}<0,
\tag{5.2.2}
$$


so C is strictly concave on [0,1), and by continuity strictly concave on [0,1]. Also


$$
(\log K)''(t)=\frac{K''(t)K(t)-K'(t)^2}{K(t)^2}>0.
\tag{5.2.3}
$$


In particular `K'/K` is strictly increasing and positive.

### 5.3 Unique interior minimizer below the zero threshold

Assume


$$
0< q< q_{\rm crit}=\frac c{1+c},\qquad 0\le w<1.
$$


Then `0< k< c`. Differentiate (5.1.4):


$$
\partial_tL_k(w,t)=\frac{cK(ct+dw)-kK(t)}{2\ln2}.
\tag{5.3.1}
$$


At t=w this is `(c−k)K(w)/(2ln2)>0`. As t approaches 1, the second term tends to negative infinity while `ct+dw≤c+dw<1`, so the derivative becomes negative.

Define the ratio


$$
R_w(t)=\frac{K(t)}{K(ct+dw)}.
$$


For w≤t<1,


$$
\frac{d}{dt}\log R_w(t)
=\frac{K'(t)}{K(t)}-c\frac{K'(ct+dw)}{K(ct+dw)}>0.
\tag{5.3.2}
$$


This follows from (5.2.3), `ct+dw≤t`, and `0< c<1`; strict positivity holds even at t=w because `K'/K>0`.

Thus (5.3.1) changes sign exactly once. There is a unique interior maximizer `t_*(w)∈(w,1)` of L, equivalently a unique squared-radius minimizer `u_*(w)=t_*(w)−w` of f. It is characterized by


$$
kK(t_*)=cK(A_*),\qquad A_*=ct_*+dw.
\tag{5.3.3}
$$


The full set of minimizing states at latitude z is the transverse circle of radius `sqrt(u_*)`. There is no angular uniqueness claim.

Because the derivative of the ratio in (5.3.2) is nonzero, the implicit-function theorem makes t_* continuously differentiable in w on [0,1), with one-sided interpretation at w=0. There are no hidden interior branch switches in this parameter region.

### 5.4 Strict decrease of the optimized gain with latitude

Using the unique smooth maximizer and the envelope theorem,


$$
\frac{d}{dw}G_q(\sqrt w)
=\frac{1-q}{2\ln2}
\left[dK(A_*)-(1-k)K(w)\right].
\tag{5.4.1}
$$


Strict concavity of C and `A_*=ct_*+dw` give


$$
C(A_*)>cC(t_*)+dC(w).
$$


Equation (5.3.3) is equivalent to `C(t_*)=(k/c)C(A_*)`. Substitution yields


$$
(1-k)C(A_*)>dC(w),
$$


or


$$
dK(A_*)<(1-k)K(w).
\tag{5.4.2}
$$


Therefore the derivative in (5.4.1) is strictly negative. We conclude


$$
G_q(z)< G_q(0)\quad(0<|z|<1),
\qquad G_q(z)>0\quad(|z|<1).
\tag{5.4.3}
$$


The derivative with respect to z is zero at z=0 by symmetry, but the derivative with respect to z² is strictly negative there. Thus there is no conflict between strict maximality at zero and the vanishing first z derivative.

As w approaches 1, the interval [w,1] collapses. By continuity of F, the maximum in (5.1.3) tends to zero, so `G_q(±1)=0` and the conclusion extends to both poles.

### 5.5 Arbitrary ensembles at the same latitude: exact convex envelope

The result is stronger than a comparison of symmetric pairs. Let all ensemble members have the same z. We now prove that their optimized private information is exactly G_q(z), allowing arbitrary ensemble cardinality, probabilities, transverse radii, and transverse mean.

For fixed z, write `b(u)=f_q(u,z)`. On the region u≥u_*, its derivative is nonnegative:


$$
b'(u)=\frac{1-q}{2\ln2}[kK(t)-cK(A)]\ge0.
$$


Moreover,


$$
b''(u)=\frac{1-q}{2\ln2}[kK'(t)-c^2K'(A)]>0.
\tag{5.5.1}
$$


To see this, use `kK(t)≥cK(A)` and monotonicity of K'/K:


$$
kK'(t)
\ge cK(A)\frac{K'(t)}{K(t)}
\ge cK'(A)>c^2K'(A).
$$


Define the radial function on the transverse disk


$$
\widehat f_z(v_\perp)=
\begin{cases}
b(u_*),&|v_\perp|^2\le u_*,\\
b(|v_\perp|^2),&|v_\perp|^2\ge u_*.
\end{cases}
\tag{5.5.2}
$$


The scalar radial profile is constant inside the minimizing radius; outside, it has nonnegative first derivative and positive second derivative. Its first derivative matches zero at the transition because `b'(u_*)=0`. Hence the profile is convex and nondecreasing as a function of radius, and composing with the Euclidean norm proves that (5.5.2) is convex on the disk.

It is also the exact convex envelope of f at this latitude. Outside the minimizing radius it agrees with f. Inside, every point is a convex combination of two antipodal points on the minimizing circle. Any convex minorant of f is therefore at most b(u_*) there; (5.5.2) attains that bound.

For any fixed-latitude ensemble with transverse mean mu,


$$
P(E)=f_q(|\mu|^2,z)-\sum_i\pi_i f_q(|v_{i,\perp}|^2,z)
\le f_q(|\mu|^2,z)-\widehat f_z(\mu).
$$


The right side vanishes outside the minimizing disk. Inside it is `b(|mu|²)−b(u_*)`, which is maximized at mu=0 because b strictly decreases on `[0,u_*]`. Thus


$$
\boxed{\sup_{E:\,z_i=z}P(E)=G_q(z)\le G_q(0).}
\tag{5.5.3}
$$


Equality is attained at each z by two equiprobable antipodal transverse states on the minimizing circle. More generally, any zero-transverse-mean ensemble supported on that circle attains G_q(z).

**Scope warning:** (5.5.2) is proved convex only in the two transverse coordinates with z fixed. It is not asserted to be jointly convex in `(x,y,z)`. Consequently this theorem does not resolve ensembles with different z_i.

### 5.6 Boundary parameter regimes and branch transitions

#### q=0

Then k=0 and L is strictly increasing in t. Its unique squared-radius maximizer is t=1, the pure-state boundary. Therefore


$$
G_0(z)=F(c+dz^2)-F(z^2)
=H(|z|)-H(\sqrt{c+dz^2}).
$$


For w<1,


$$
\frac{d}{dw}G_0(\sqrt w)
=\frac{dK(c+dw)-K(w)}{2\ln2}<0.
$$


Indeed, strict concavity of C on [0,1], with C(1)=0, gives `C(c+dw)>dC(w)`. The convex envelope on each latitude disk is the constant zero function, attained by pure states on its boundary circle. Thus (5.5.3) remains valid. At z=±1 the disk is a singleton and G=0.

#### q=qcrit

Here k=c. Equation (5.3.1) vanishes at t=w and is strictly negative for t>w because K(t)>K(ct+dw). The unique squared-radius maximizer is t=w, so G=0. This is the continuous collapse of the minimizing circle to the axis.

#### qcrit< q<1

Now k>c. Since K(ct+dw)≤K(t), the derivative in (5.3.1) is strictly negative everywhere. Again t=w is the unique maximizer and G=0. On the fixed-latitude disk f is convex, as follows from the same derivative argument in the convex-envelope argument above starting at u=0.

#### q=1

The function is `f_1=−H(r)`, which is convex and increases with the transverse radius. G=0 directly; no division by 1−q is used.

#### Continuity at transitions

Parametrize the maximization by `t=w+(1−w)v`, v∈[0,1]. The original gain objective is continuous in `(q,w,v)` on its compact parameter domain. Taking the maximum over this fixed compact interval proves continuity of G in q and w, including q=0, q=qcrit, q=1 and w=1. Explicit formulas above identify each boundary branch; there is no unaddressed envelope switch.

#### c endpoints (optional, outside the main assumption)

- c=0: g=0, f=−qH, so G=0 for every q.
- c=1: f=(1−2q)H. If q<1/2, `G=(1−2q)H(|z|)` with pure boundary minimizers; if q≥1/2, G=0. At q=1/2 f is constant, so squared-radius minimizers are not unique.


# 6. Scalar branches and the achievable critical law

Let $0< s<1$. Differentiating the equatorial objective gives


$$
F_q'(r)=\frac{(1-q)s\operatorname{atanh}(sr)-q\operatorname{atanh}r}{\ln2}.
\tag{6.1}
$$


For $0< q< q_c$, Section 5 at $w=0$ proves a unique interior maximizer $r_*\in(0,1)$, equivalently the unique solution


$$
q\operatorname{atanh}r_*=(1-q)s\operatorname{atanh}(sr_*).
\tag{6.2}
$$


At $q=0$ and $s>0$ the scalar maximizer is $r=1$. At $q\ge q_c$ the scalar maximizer is $r=0$, except for the completely flat cases below. If $s=0,q=0$, every radius is optimal and the value is zero. If $s=0,q>0$, only $r=0$ maximizes. If $s=1$, the objective is $(1-2q)[1-H(r)]$: $r=1$ is uniquely optimal for $q<1/2$, every radius is optimal for $q=1/2$, and $r=0$ is uniquely optimal for $q>1/2$. Uniqueness of a scalar radius is not uniqueness of all quantum ensembles.

For fixed $0< c<1$, put $q_c=c/(1+c)$ and $\delta=q_c-q$. The analytic entropy expansion near zero is


$$
1-H(r)=\frac1{\ln2}\sum_{n\ge1}\frac{r^{2n}}{2n(2n-1)}.
\tag{6.3}
$$


With $u=r^2$, the equatorial objective is


$$
F_q(\sqrt u)=\frac{(1+c)\delta}{2\ln2}u
-\frac{cd}{12(1+c)\ln2}u^2+O(\delta u^2+u^3).
\tag{6.4}
$$


The scalar maximizer tends to zero as $\delta\downarrow0$, because at $q_c$ the unique maximizing radius is zero and the objective is continuous on a compact interval. Its stationary equation in $u$ has nonzero $u$ derivative at $(u,\delta)=(0,0)$, equal to $-cd/[6(1+c)\ln2]$. The implicit-function theorem therefore gives


$$
u_* = \frac{3(1+c)^2}{cd}\delta+O(\delta^2).
$$


Substitution in (6.4) proves (2.6). The estimates hold with $c$ fixed away from its degenerate endpoint under each application; no uniform remainder in $c\to0$ or $c\to1$ is claimed. This expansion supplies the matching lower bound for the unrestricted asymptotic proved in Section 11. The exact unrestricted formula at every fixed $q$ is proved separately in Section 22.


# 7. The subregion already reducible by prior coherent-information work

The global coherent-information maximum on the Bloch axis and minimum on the equator are established in Siddhu–Griffiths [8, Section V-B] for dephasing and erasure parameters in $[0,1/2]$. This includes the positive-private-information regime $q< q_c<1/2$ considered here. We retain the direct calculation below to make the reduction self-contained; the equatorial global-minimum geometry is prior work.

At a fixed Bloch radius $R$, let $w=z^2$. Since $t\mapsto H(\sqrt t)$ has derivative $-K(t)/(2\ln2)$ with $K$ increasing, and $cR^2+dw\le c+dw$, we have


$$
\partial_w f_q\big|_R=(1-q)d\left[
\frac{d}{dt}H(\sqrt t)\big|_{t=cR^2+dw}
-\frac{d}{dt}H(\sqrt t)\big|_{t=c+dw}\right]\ge0.
\tag{7.1}
$$


Thus the global minimum of $f_q$ occurs on the equator. Reference [1], Section V and Appendix D, identifies the maximally mixed input as a global coherent-information maximizer for $0< p<1/2$ and $q< j(p)$, where


$$
j(p)=\frac{1-2p-2p(1-p)\ln[(1-p)/p]}{2-4p-2p(1-p)\ln[(1-p)/p]}.
\tag{7.2}
$$


In that subregion, every ensemble satisfies $P(\mathcal E)\le\max f_q-\min f_q=f_q(0)-\min_r f_q(r,0,0)=P_{\rm eq}$. The equatorial pair attains this bound, proving (1.5) there. Continuity extends the equality to $q=j(p)$: the ensemble objectives vary uniformly continuously with $q$, so their supremum does also. We do not count the coherent-information maximizer theorem, its boundary, or this elementary max-minus-min deduction as an independently outstanding new result.

The earlier max-minus-min argument leaves $j(p)< q< q_c(p)$ untreated, because replacing an ensemble mean by zero through symmetrization can lower $f_q$ at that mean. Symmetry alone therefore does not prove the desired upper bound. Theorem 2 controls all ensembles at a common latitude, and Section 14 controls a neighborhood of the upper boundary. Section 22 completes the arbitrary-ensemble converse on the full region by a different argument.

# 8. Sharp local contraction deficit for transverse families

### Local quantitative deficit law

Return to bits, and let `H(r)=h(r)/ln2`. For an ensemble E write


$$
\chi=\chi(E),\qquad
\Delta=c\chi(E)-\chi(D_sE)+\chi(D_s^cE).
$$


Fix `z0∈(−1,1)` and a finite probability distribution of bounded planar vectors `U_i∈R²`, with mean m. For sufficiently small epsilon, consider the states


$$
v_i(\epsilon)=(\epsilon U_i,z_0).
$$


Set `w=z0²` and `V=E|U|²−|m|²>0`. Taylor expansion on a compact neighborhood of `(0,0,z0)` yields


$$
\chi=\frac{k(w)}{2\ln2}\epsilon^2 V+O(\epsilon^4),
\tag{8.3.1}
$$



$$
\Delta=\frac{cd\,k'(w)}{4\ln2}\epsilon^4
\left(E|U|^4-|m|^4\right)+O(\epsilon^6).
\tag{8.3.2}
$$


These expansions follow either directly from (3.1.2) or from the explicitly natural-log function $F_{\rm n}(t)=\ln2-h(\sqrt t)$, for which $F_{\rm n}''(w)=k'(w)/2$. The bit-valued function in Section 5 instead has $F''(w)=k'(w)/(2\ln2)$. In particular,


$$
\lim_{\epsilon\to0}\frac\Delta{\chi^2}
=cd\ln2\,\frac{k'(w)}{k(w)^2}
\frac{E|U|^4-|m|^4}{V^2}.
\tag{8.3.3}
$$


By Cauchy–Schwarz,


$$
E|U|^4-|m|^4
\ge (E|U|^2)^2-|m|^4
=V^2+2|m|^2V\ge V^2.
\tag{8.3.4}
$$


Also, with `a(t)=1/(1-wt²)` increasing on [0,1], Chebyshev's integral inequality followed by Cauchy–Schwarz gives


$$
k'(w)=\int_0^1t^2a(t)^2dt
\ge\frac13\int_0^1a(t)^2dt
\ge\frac13\left(\int_0^1a(t)dt\right)^2
=\frac13k(w)^2.
\tag{8.3.5}
$$


Both inequalities in (8.3.5) are strict for w>0. Therefore every such local family satisfies


$$
\lim_{\epsilon\to0}\frac\Delta{\chi^2}
\ge\frac{cd\ln2}{3}.
\tag{8.3.6}
$$


The constant is attained asymptotically at z0=0 by any zero-mean constant-radius planar ensemble, including the two equiprobable states `(±epsilon,0,0)`.

This is a **local theorem for fixed axial center and a fixed finite transverse ensemble shape**. It does not by itself supply a uniform inequality over arbitrary ensembles or sequences approaching the pure-state poles. Sections 10–11 supply the additional global and boundary arguments needed for that conclusion.


# 9. Reproducibility, counterexamples to proof routes, and finite-information bounds

The rational matrix identities in Appendix A are independently checked exactly by SymPy. A separate rational interval certificate checks the sign of the latitude-envelope curvature for an explicit stationary point. Floating-point optimization records cover eleven two-state points on $q=3p$, eighteen further two-state parameter pairs, and twenty-one points for a restricted three-state family. Absence of a better value in those searches is not a proof over arbitrary ensembles. The scripts, seeds, actual outputs, interval methods and limitations are listed in REPRODUCTION.md.

The fixed-latitude convex envelope in Section 5 must not be treated as jointly convex in $(x,y,z)$. A stationary example uses $c=4/9$, $z^2=1999/2000$, $\tau^2=1/3000$, and $k=cK(cR^2+dz^2)/K(R^2)$ with $q=k/(1+k)$. The interval certificate establishes $0< k< c$ and negative determinant of the two-dimensional Hessian of the scaled coherent-information function. Its positive transverse second derivative then implies negative curvature of the minimized latitude profile. This rigorously excludes that proposed joint-convexification shortcut; it does not contradict the global value formula proved in Section 22.

Other invalid shortcuts are retained in the secondary research record. In particular, subtracting a multiple of the square of radial entropy from $J$ need not preserve convexity. A pairwise Bregman-square estimate with the sharp ensemble coefficient also fails. The ensemble mean constraint is essential.

The following global finite-information strengthening is proved in Corollary 13 of Section 22:


$$
\Delta(\mathcal E)\ge\frac{cd\ln2}{3}\chi(\mathcal E)^2.
\tag{9.1}
$$


Together with (4.3), this finite-information inequality gives the sharp-coefficient quadratic upper estimate throughout the parameter range. Section 11 independently proves its sharp small-information form and the resulting critical law. The stronger exact information-curve inequality is


$$
\chi(D_s\mathcal E)-\chi(D_s^c\mathcal E)
\le1-H\!\left(sH^{-1}(1-\chi(\mathcal E))\right).
\tag{9.2}
$$


The inverse is taken on $H:[0,1]\to[0,1]$. Corollary 12 of Section 22 proves (9.2) for every finite ensemble by supporting-line duality from the all-parameter value theorem. Corollary 13 then proves (9.1) and optimality of its coefficient. These global proofs do not apply the fixed-center local theorem outside its hypotheses: the local theorem in Section 8 fixes both the axial center and the finite transverse shape, so its direct application to changing weights, moving latitudes, or states approaching the pure poles is invalid. Sections 10--11 retain the separate global and boundary estimates establishing the sharp small-information law. The entire z axis has zero transverse Hessian for $J$, so an origin-only expansion also does not control those regimes.

The relation to quantum information-combining inequalities is discussed with primary sources in Section 19 and the accompanying source comparison. Conjectural von Neumann-entropy statements are not used as proved inputs. Section 19.1 explicitly credits the direct self-diagonal-reference consequence of the biased-pinching theorem [9] and identifies the additional reference-mismatch term needed for the present converse. The generalized-depolarization preprint [5], initially accessible only at the abstract level, has also been examined in full at the locations specified in Section 19. These are bounded theorem-level comparisons, not claims of global non-containment of entropy methods.

The cumulative conclusions include the sharp one-qubit complementary relative-entropy inequality, the all-ensemble zero region and its strict equality characterization, complete fixed-latitude optimization, sharp global finite-information bounds, the unrestricted critical law, necessary scales of asymptotically optimal ensembles, and the exact unrestricted value throughout the parameter rectangle. Complete classification of every optimal ensemble outside the neighborhood in Section 14 remains unproved. No additivity, tensorization, regularized capacity determination, external peer review, or Lean verification is claimed.


# 10. A global quadratic entropy-deficit bound

## 10.1. Statement and notation

Fix $0< c<1$, put $d=1-c$, and use natural-log entropies throughout Sections 10.1–10.7. For a Bloch vector $v=(w,z)\in\mathbb R^2\times\mathbb R$ with $|v|\le1$, let


$$
h(r)=-\frac{1+r}{2}\log\frac{1+r}{2}
      -\frac{1-r}{2}\log\frac{1-r}{2},\qquad 0\le r\le1.
$$


For a finite probability distribution of Bloch vectors, write expectation as $\mathbb E$, let $\bar v=\mathbb Ev$, and define


$$
\mathcal I=h(|\bar v|)-\mathbb Eh(|v|),\quad
V_w=\mathbb E|w|^2-|\bar w|^2,\quad
V_z=\mathbb Ez^2-\bar z^2.
$$


Define the threshold remainder already proved in Sections 3–4:


$$
J(v)=h(\sqrt{c|w|^2+z^2})-h(\sqrt{c+dz^2})-ch(|v|),
\quad \mathcal D=\mathbb EJ(v)-J(\bar v).
$$


**Theorem U.** For every finite ensemble, with arbitrary probabilities, arbitrary mean, arbitrary latitudes, and boundary or interior states,


$$
\boxed{\mathcal D\ge \frac{9cd}{700+160\sqrt3}\,\mathcal I^2.}
\tag{U1}
$$


The simpler bound $\mathcal D\ge cd\,\mathcal I^2/116$ follows. Neither coefficient in this section is optimal. Corollary 13 of Section 22 strengthens the global coefficient to the sharp value $cd/3$; the complete proof below is retained because its decomposition and uniform boundary estimates also support the independent critical analysis.

Zero-probability labels may be removed. Singletons, ensembles of identical states, and pure average states satisfy $\mathcal I=\mathcal D=0$. The proof below includes all remaining cases without a positive lower bound on label weights, an interior margin, a fixed support size, or a fixed mean.

## 10.2. Integral decomposition and nonnegative pieces

For $0< t<1$, set


$$
Y_t(w,z)=\frac{t^2|w|^2}{1-t^2z^2},\qquad
\psi(y)=-\log(1-y),\qquad
\phi_c(y)=\log(1-cy)-c\log(1-y).
$$


The unit-ball constraint implies $0\le Y_t(v)\le t^2<1$. the preceding sections' exact integral representation is


$$
J(v)=J_0(z)+\frac12\int_0^1\frac{\phi_c(Y_t(v))}{t^2}\,dt,
\quad J_0(z)=dh(|z|)-h(\sqrt{c+dz^2}).
\tag{U2}
$$


The entropy of coherence also has the exact representation


$$
C(v):=h(|z|)-h(|v|)
=\frac12\int_0^1\frac{\psi(Y_t(v))}{t^2}\,dt.
\tag{U3}
$$


For a scalar function $F$, let $\mathfrak G(F)=\mathbb EF(v)-F(\bar v)$. The functions $Y_t$, $\psi\circ Y_t$, and $\phi_c\circ Y_t$ are convex, since $Y_t$ is convex and both outer functions are increasing and convex. Consequently the following pieces are nonnegative:


$$
\mathcal D_0=\mathbb EJ_0(z)-J_0(\bar z),\qquad
T=\frac12\int_0^1\frac{\mathfrak G(\phi_c\circ Y_t)}{t^2}\,dt,
\quad \mathcal D=\mathcal D_0+T;
$$



$$
\mathcal I_z=h(|\bar z|)-\mathbb Eh(|z|),\qquad
\mathcal I_C=\mathbb EC(v)-C(\bar v),\qquad
\mathcal I=\mathcal I_z+\mathcal I_C.
\tag{U4}
$$


In particular, $0\le\mathcal I_C\le\mathcal I\le\log2$. Every integrand used as a Jensen gap is nonnegative. The individual entropy integrals converge even at the sphere: the possible endpoint logarithmic singularity is integrable. For finite ensembles, linearity of these finite integrals gives the displayed gap identities; alternatively, first integrate on a compact subinterval and pass to the endpoint. No subtraction of infinite integrals occurs. At either pole, $Y_t=0$ for every $t<1$.

## 10.3. Uniform control of the axial information

For any nonnegative random variable $X$ with mean $m>0$, variance $\sigma^2$, and finite second moment, tilted Jensen gives


$$
\operatorname{Ent}(X):=\mathbb E[X\log X]-m\log m
=m\,\mathbb E_*\log(X/m)
\le m\log\!\left(\frac{\mathbb EX^2}{m^2}\right)
=m\log(1+\sigma^2/m^2)
\le\sigma.
\tag{U5}
$$


Here the tilted probability is $d\mathbb P_*=X\,d\mathbb P/m$; zero values of $X$ have zero tilted mass. The final inequality follows from $\log(1+a^2)\le a$ for $a\ge0$, since the derivative of $a-\log(1+a^2)$ is $(a-1)^2/(1+a^2)\ge0$. If $m=0$, the nonnegative variable is zero almost surely and both sides vanish.

Apply this to $X=(1+z)/2$ and $1-X$. Their standard deviations are both $\sqrt{V_z}/2$, while their entropy defects sum to $\mathcal I_z$. Thus


$$
\mathcal I_z\le\sqrt{V_z}.
\tag{U6}
$$


Let $B=c+dz^2$ and $K(a)=\int_0^1(1-at^2)^{-1}\,dt$. The exact curvature identity in Section 3 gives


$$
J_0''(z)=\frac{cd}{B}(K(B)-1)\ge\frac{cd}{3},\qquad |z|<1,
$$


because $(K(B)-1)/B=\int_0^1t^2/(1-Bt^2)\,dt\ge1/3$. Hence $J_0(z)-cdz^2/6$ is convex and extends continuously to $[-1,1]$. Jensen yields


$$
\mathcal D_0\ge\frac{cd}{6}V_z.
\tag{U7}
$$


This estimate and (U6) are uniform at both pure-state poles.

## 10.4. A uniform transverse variance estimate

We need a strengthened convexity fact beyond convexity of $Y_t$.

**Lemma V.** For each $0< t<1$,


$$
(w,z)\longmapsto Y_t(w,z)-\frac{t^2}{4}|w|^2
$$


is convex on the Bloch ball. Therefore


$$
\mathbb EY_t(v)-Y_t(\bar v)\ge\frac{t^2}{4}V_w.
\tag{U8}
$$


**Proof.** Write $\lambda=t^2$, $R=1-\lambda z^2$, and more generally subtract $\alpha\lambda|w|^2$. The transverse Hessian block is $2\lambda(R^{-1}-\alpha)I_2$. For $\alpha=1/4$ it is positive definite. The Schur complement of this block is


$$
\frac{2\lambda^2|w|^2}{R^2}
\frac{1-\alpha(1+3\lambda z^2)}{1-\alpha R}.
$$


Its numerator at $\alpha=1/4$ is $3R/4>0$, while the denominator is positive. Thus the full Hessian is positive semidefinite. The domain has no singular denominator for $t<1$, including boundary Bloch vectors. Jensen proves (U8). $\square$

For $0\le y<1$, $\phi_c'(y)\ge0$ and


$$
\phi_c''(y)=\frac c{(1-y)^2}-\frac{c^2}{(1-cy)^2}\ge cd.
$$


Set $a=\mathbb EY_t$ and $b=Y_t(\bar v)$, so $a\ge b$. Ordinary Jensen and the one-dimensional curvature lower bound give


$$
\mathfrak G(\phi_c\circ Y_t)
\ge \phi_c(a)-\phi_c(b)
\ge\frac{cd}{2}(a-b)^2
\ge\frac{cd\,t^4}{32}V_w^2.
$$


After integration,


$$
T\ge\frac{cd}{64}V_w^2\int_0^1t^2\,dt
=\frac{cd}{192}V_w^2.
\tag{U9}
$$


## 10.5. Low-frequency part of the coherence gap

Let $a_t=\mathfrak G(\psi\circ Y_t)\ge0$, and split


$$
L=\frac12\int_0^{1/2}\frac{a_t}{t^2}\,dt,
\qquad Q=\frac12\int_{1/2}^{1}\frac{a_t}{t^2}\,dt,
\qquad \mathcal I_C=L+Q.
$$


For $\lambda=t^2$,


$$
\psi(Y_t(v))=-\log(1-\lambda|v|^2)+\log(1-\lambda z^2).
$$


The Hessian of the second term is negative semidefinite. The Hessian of the first has operator norm at most


$$
\frac{2\lambda}{1-\lambda}+\frac{4\lambda^2}{(1-\lambda)^2}
=\frac{2\lambda(1+\lambda)}{(1-\lambda)^2}
\le\frac{40}{9}\lambda\qquad (0\le\lambda\le1/4).
$$


Taylor's formula with an integral remainder, along the segment from $\bar v$ to each ensemble member, therefore gives


$$
a_t\le\frac{20}{9}t^2(V_w+V_z),\qquad
L\le\frac59(V_w+V_z).
\tag{U10}
$$


All these derivatives are uniformly bounded on the entire closed Bloch ball for $t\le1/2$.

## 10.6. Tail estimate by a transferable Jensen-composition lemma

**Lemma C (Jensen-defect composition).** Suppose $U_i\ge0$, $u_0\ge0$, $a=\sum_iw_iU_i-u_0\ge0$, and $k:[0,\infty)\to\mathbb R$ is convex, increasing, and $k(0)=0$. Then


$$
\sum_iw_i k(U_i)-k(u_0)\ge k(a).
\tag{U11}
$$


Indeed, Jensen gives the lower bound $k(u_0+a)-k(u_0)$, and increasing secant slopes of a convex function give $k(u_0+a)-k(u_0)\ge k(a)-k(0)$. Consequently, over any finite positive measure $\mu$ of mass $m>0$,


$$
\int\left(\sum_iw_i k(U_i(t))-k(u_0(t))\right)d\mu(t)
\ge m k\!\left(\frac{\int a_t\,d\mu(t)}m\right).
\tag{U12}
$$


This elementary lemma is independent of the qubit model. It transfers a bounded entropy gap to a quantitative gap for any increasing convex transform; its use does not require bounded individual $U_i$, bounded likelihood ratios, a lower bound on weights, or finite distance from a boundary. No originality claim is made for Jensen's inequality or this direct consequence.

Here put


$$
k_c(u)=cu+\log(d+ce^{-u}),\qquad
\phi_c(y)=k_c(\psi(y)).
$$


Direct differentiation gives


$$
k_c(0)=k_c'(0)=0,\quad
k_c'(u)=\frac{cd(1-e^{-u})}{d+ce^{-u}}\ge0,\quad
k_c''(u)=\frac{cd e^{-u}}{(d+ce^{-u})^2}>0.
\tag{U13}
$$


At each $t<1$, use $U_i=\psi(Y_t(v_i))$, $u_0=\psi(Y_t(\bar v))$. Convexity gives $a_t\ge0$, so (U11) yields


$$
\mathfrak G(\phi_c\circ Y_t)\ge k_c(a_t).
$$


On $[1/2,1]$, the measure $dt/(2t^2)$ has mass $m=1/2$. Thus


$$
T\ge\frac12 k_c(2Q).
$$


We know $0\le Q\le\mathcal I_C\le\log2$. On $0\le u\le2\log2$, the denominator in (U13) is at most one and $e^{-u}\ge1/4$, so $k_c''(u)\ge cd/4$. Integrating twice from zero gives $k_c(u)\ge cd\,u^2/8$ on this interval. Therefore


$$
\boxed{T\ge\frac{cd}{4}Q^2.}
\tag{U14}
$$


The argument controls an integral average of unbounded entropy kernels; it never bounds each label's logarithmic term uniformly. This is why rare labels and almost-pure states do not invalidate it.

## 10.7. Combination of all constants

Since $0\le V_z\le1$, (U6), (U10), and (U14) yield


$$
\mathcal I\le\sqrt{V_z}+\frac59(V_w+V_z)+2\sqrt{T/(cd)}
\le\frac{14}{9}\sqrt{V_z}+\frac59V_w+2\sqrt{T/(cd)}.
$$


Using (U7) and (U9),


$$
\mathcal I\le
\frac{14\sqrt6}{9}\sqrt{\mathcal D_0/(cd)}
+\left(\frac{40\sqrt3}{9}+2\right)\sqrt{T/(cd)}.
$$


Cauchy–Schwarz now gives


$$
\mathcal I^2\le
\left[\left(\frac{14\sqrt6}{9}\right)^2+
\left(\frac{40\sqrt3}{9}+2\right)^2\right]
\frac{\mathcal D_0+T}{cd}
=\frac{700+160\sqrt3}{9cd}\mathcal D.
$$


This is (U1). The constants in this proof do not depend on ensemble cardinality, individual probabilities, mean location, or distance of a component from the Bloch sphere.

## 10.8. Consequence for one-use private information and parameter endpoints

Return to bits. Then $\mathcal I=(\ln2)\chi$ and $\mathcal D=(\ln2)\Delta$, so with


$$
\kappa_c=\frac{9c(1-c)}{700+160\sqrt3}
$$


we have the all-ensemble bound


$$
\Delta(\mathcal E)\ge\kappa_c\ln2\,\chi(\mathcal E)^2.
\tag{U15}
$$


For $q< q_c=c/(1+c)$, write $\delta=q_c-q$. The exact identity in Sections 3–4 gives


$$
P(\mathcal E)=(1+c)\delta\,\chi-(1-q)\Delta
\le(1+c)\delta\,\chi-(1-q)\kappa_c\ln2\,\chi^2.
$$


Maximizing this scalar quadratic over all real $\chi\ge0$ is a valid relaxation of $0\le\chi\le1$. Thus


$$
\boxed{P^{(1)}\le
\frac{(1+c)^2\delta^2}{4(1-q)\kappa_c\ln2}.}
\tag{U16}
$$


Combined with the established equatorial lower asymptotic, this proves, for every fixed $0< c<1$,


$$
P^{(1)}=\Theta(\delta^2),\qquad\delta\downarrow0.
\tag{U17}
$$


More explicitly,


$$
\frac{3(1+c)^3}{4c(1-c)\ln2}
\le\liminf_{\delta\downarrow0}\frac{P^{(1)}}{\delta^2}
\le\limsup_{\delta\downarrow0}\frac{P^{(1)}}{\delta^2}
\le\frac{(700+160\sqrt3)(1+c)^3}{36c(1-c)\ln2}.
\tag{U18}
$$


This establishes the uniform critical *order*. Section 11 obtains its exact leading coefficient with uniform control over all ensembles. Section 22 subsequently proves the exact unrestricted value formula and the global finite-information coefficient $cd/3$. The separate arguments here remain valid quantitative tools; tensor-power and regularized-capacity questions remain open.

At $c=0$ or $c=1$, $cd=0$, and only the trivial zero lower bound is asserted by the continuous extension of (U15). the preceding sections' endpoint formulas remain unchanged: $c=0$ gives $P^{(1)}=0$; $c=1$ gives $P^{(1)}=\max(1-2q,0)$, with linear rather than quadratic vanishing. No uniform critical theorem as $c\to0$ or $c\to1$ is claimed.


# 11. Sharp uniform small-information deficit and unrestricted critical law

## 11.1. Notation and quantitative inputs

Fix $0< c<1$ and $d=1-c$. All entropies in Sections 11.1–11.2 are in **nats**. For a Bloch vector $v=(w,z)\in\mathbb R^2\times\mathbb R$, $|v|\le1$, put


$$
h(r)=-\tfrac{1+r}{2}\log\tfrac{1+r}{2}-\tfrac{1-r}{2}\log\tfrac{1-r}{2},
\quad F(v)=\log2-h(|v|),
$$


$$
J(v)=h(\sqrt{c|w|^2+z^2})-h(\sqrt{c+dz^2})-ch(|v|).
$$


For a finite probability ensemble $E$, let $\bar v=\mathbb E v$ and


$$
I(E)=\mathbb EF(v)-F(\bar v),\qquad
D(E)=\mathbb EJ(v)-J(\bar v).
$$


Thus $I$ is input Holevo information in nats and $D$ is the complementary contraction deficit in nats. Write $V_w=\mathbb E|w|^2-|\bar w|^2$ and $V_z=\mathbb Ez^2-\bar z^2$.

Section 3 establishes strict convexity of $J$ on the closed ball. Its Hessian is positive definite at every interior point off the $z$ axis. With


$$
K(u)=\int_0^1\frac{dt}{1-ut^2},\quad
Y_t(v)=\frac{t^2|w|^2}{1-t^2z^2},\quad
\psi(y)=-\log(1-y),
$$


$$
\phi_c(y)=\log(1-cy)-c\log(1-y),\qquad
k_c(a)=ca+\log(d+ce^{-a}),
$$


we have $\phi_c=k_c\circ\psi$, $k_c(0)=k_c'(0)=0$, $k_c''(0)=cd$, and $k_c$ is increasing and convex. Define the Jensen functional $\mathfrak G_E(G)=\mathbb EG(v)-G(\bar v)$ and


$$
a_t=\mathfrak G_E(\psi\circ Y_t)\ge0,\qquad
T(E)=\frac12\int_0^1\frac{\mathfrak G_E(\phi_c\circ Y_t)}{t^2}\,dt.
$$


The integral decomposition gives


$$
D=D_0+T,\quad
D_0=\mathbb EJ_0(z)-J_0(\bar z),\quad
J_0(z)=dh(|z|)-h(\sqrt{c+dz^2}),
\tag{A1}
$$


$$
J_0''(z)=\frac{cd}{c+dz^2}\{K(c+dz^2)-1\}\ge cd/3.
\tag{A2}
$$


In particular $D_0\ge cdV_z/6$. Section 10 establishes


$$
D(E)\ge \kappa_c I(E)^2,\qquad
\kappa_c=\frac{9cd}{700+160\sqrt3}>0.
\tag{A3}
$$


Two elementary inputs from that proof will be used repeatedly:


$$
I_z:=h(|\bar z|)-\mathbb Eh(|z|)\le\sqrt{V_z},\qquad
I=I_z+I_C,
\tag{A4}
$$


$$
I_C=\mathfrak G_E(C),\quad C(v)=h(|z|)-h(|v|)
=\frac12\int_0^1\frac{\psi(Y_t(v))}{t^2}\,dt,
\tag{A5}
$$


$$
T\ge\frac12\int_0^1\frac{k_c(a_t)}{t^2}\,dt.
\tag{A6}
$$


For every fixed $0< a<1$, if


$$
Q_a=\frac12\int_a^1\frac{a_t}{t^2}\,dt,\qquad
m_a=\frac12(a^{-1}-1),
$$


then the finite-measure Jensen inequality gives


$$
T\ge m_a k_c(Q_a/m_a).
\tag{A7}
$$


The Hessian of $F$ on the open ball has tangential eigenvalue $K(|v|^2)$ and radial eigenvalue $1/(1-|v|^2)$. Both are at least one. Continuity at the boundary therefore implies


$$
V_w+V_z\le 2I.
\tag{A8}
$$


## 11.2. Uniform sharp asymptotic entropy deficit

**Theorem B.** For every sequence of finite ensembles with $I(E_n)>0$ and $I(E_n)\to0$,


$$
\liminf_{n\to\infty}\frac{D(E_n)}{I(E_n)^2}\ge\frac{cd}{3}.
\tag{B1}
$$


The coefficient is optimal, as equal probabilities on $(\varepsilon,0,0)$ and $(-\varepsilon,0,0)$ approach it. Equivalently, for every $\eta>0$ there is an $I_0(c,\eta)>0$ such that **every** finite ensemble with $0< I< I_0$ satisfies $D\ge(cd/3-\eta)I^2$. No fixed cardinality, minimum label weight, prescribed center, or interior margin occurs in this assertion.

### 11.2.1. Exact reduction to six labels

The five coordinates


$$
v\longmapsto (v,F(v),J(v))\in\mathbb R^5
$$


are continuous on the compact Bloch ball. Every finite ensemble can be replaced by one on at most six states preserving its mean, average $F$, and average $J$, hence preserving $I$ and $D$ exactly. A finite proof suffices: if more than six positive weights remain, the augmented vectors $(1,v,F(v),J(v))\in\mathbb R^6$ are linearly dependent. Move the weights along a nonzero dependence until the first weight becomes zero, keeping all weights nonnegative and every displayed moment unchanged. Repeat. This is the finite-dimensional convex-hull theorem, not a quantum coding assumption.

It is enough to prove (B1) along a subsequence realizing a finite liminf $L$; otherwise the claim is immediate. Compress each ensemble and pad with zero-weight states to six slots. By compactness, pass to a subsequence on which all six weights and Bloch vectors converge. Since $D=O(I^2)\to0$, strict convexity of $J$ implies that all labels with positive limiting weight have the same limiting state $v_0$.

### 11.2.2. Discarding distant rare labels without changing the leading information

Call a label bad if its limiting state differs from $v_0$. Choose one good label whose limiting weight is positive. For any ensemble, convexity and Jensen give


$$
D(E)\ge\sum_{i,j}p_ip_j
\left[\frac{J(v_i)+J(v_j)}2-J\left(\frac{v_i+v_j}2\right)\right].
\tag{B2}
$$


Indeed, the right side equals $\mathbb EJ(v)-\mathbb E_{i,j}J((v_i+v_j)/2)$, and the latter midpoint average is at least $J(\bar v)$. Every summand is nonnegative. For a bad label paired with the selected good one, the bracket converges to a strictly positive number. Its weight is consequently $O(D)=O(I^2)$. The total bad weight $\epsilon$ has the same bound because there are at most six labels.

Let $E_G,E_B$ be the conditional good and bad ensembles. Holevo information decomposes exactly into the two within-group terms and the information of the binary mixture of their means. The latter is at most the binary Shannon entropy $h_2^{\rm nat}(\epsilon)$. Since any qubit ensemble has information at most $\log2$,


$$
0\le I-(1-\epsilon)I(E_G)
\le\epsilon\log2+h_2^{\rm nat}(\epsilon)=o(I).
\tag{B3}
$$


The inequality for the binary mixture is the standard entropy-of-mixture bound $S((1-\epsilon)\rho+\epsilon\sigma)\le(1-\epsilon)S(\rho)+\epsilon S(\sigma)+h_2^{\rm nat}(\epsilon)$, including singular states by continuity. Convexity of $J$ gives the analogous nonnegative decomposition


$$
D(E)\ge(1-\epsilon)D(E_G).
\tag{B4}
$$


Thus $I(E_G)/I\to1$, $D(E_G)/I(E_G)^2$ stays bounded, and any lower bound proved for the good ensembles transfers to the original ones. From now on all support states converge to the same $v_0$. This step explicitly handles arbitrarily rare, distant labels.

### 11.2.3. A local Jensen expansion used below

If all support states of $E_n$ converge to $v_0$ and $G$ is $C^2$ in a neighborhood of $v_0$, Taylor's integral remainder around each mean gives


$$
\mathfrak G_{E_n}(G)
=\frac12\operatorname{tr}(\nabla^2G(v_0)\operatorname{Cov}_{E_n}(v))
 +o(V_w+V_z).
\tag{B5}
$$


The error is uniform over the weights: its absolute value is bounded by one half of the maximal Hessian variation on the shrinking convex neighborhood times $V_w+V_z$. In particular it is $o(I)$ by (A8). Formula (B5) also applies to functions smooth on an open neighborhood of a boundary point.

### 11.2.4. Interior points off the axis cannot occur

If $|v_0|<1$ and $w_0\ne0$, the Hessian of $J$ has a positive lower bound $\lambda I_3$ on a sufficiently small convex neighborhood, while the Hessian of $F$ is bounded above by $M I_3$. Thus


$$
D\ge\tfrac\lambda2(V_w+V_z),\qquad
I\le\tfrac M2(V_w+V_z),
$$


so $D\ge(\lambda/M)I$, contradicting bounded $D/I^2$ as $I\to0$.

### 11.2.5. Nonpolar pure states cannot occur

Suppose $|v_0|=1$ and $w_0\ne0$. Both $c|w|^2+z^2$ and $c+dz^2$ stay strictly below one in a small neighborhood of $v_0$. Therefore


$$
J(v)=cF(v)+S(v),
$$


where $S$ has a uniformly bounded Hessian there; an additive constant is immaterial. On a shrinking convex neighborhood of $v_0$ within the ball, the smallest eigenvalue of the Hessian of $F$ is at least $K((1-o(1))^2)\to\infty$. Let this lower bound be $M_n\to\infty$ and let $M$ bound the norm of the Hessian of $S$. Boundary continuity gives


$$
I\ge\tfrac{M_n}{2}(V_w+V_z),\qquad
D\ge cI-\tfrac M2(V_w+V_z)
\ge(c-M/M_n)I.
$$


This again contradicts bounded $D/I^2$. Derivatives are used only on the open ball; each convexity inequality extends to sphere points by continuity.

### 11.2.6. Pure-state poles cannot occur

Suppose every support state approaches $(0,0,1)$ or, identically, $(0,0,-1)$. By (A2), the infimum $M_n$ of $J_0''$ on the corresponding shrinking latitude interval tends to infinity. Hence


$$
D\ge\tfrac{M_n}{2}V_z,\qquad
\frac{I_z}{I}\le\frac{\sqrt{V_z}}I\longrightarrow0.
\tag{B6}
$$


For fixed $0< a<1$, define the truncated coherence function


$$
C_a(v)=\frac12\int_0^a\frac{\psi(Y_t(v))}{t^2}\,dt.
$$


This is smooth on a neighborhood of the entire closed ball. At either pole its Hessian is


$$
\nabla^2C_a(v_0)
=\operatorname{diag}(\operatorname{atanh}a,\operatorname{atanh}a,0).
\tag{B7}
$$


To check this, at $w=0$ the transverse Hessian of $\psi(Y_t)$ is $2t^2/(1-t^2z^2)$ times the identity; its axial and mixed second derivatives vanish. Integrating against $dt/(2t^2)$ gives $\int_0^a dt/(1-t^2)=\operatorname{atanh}a$.

Consequently (B5) gives


$$
\frac{\mathfrak G(C_a)}I
=\frac{\operatorname{atanh}a}{2}\frac{V_w}I+o(1).
\tag{B8}
$$


The left side lies between zero and one. The ratio $V_w/I$ is bounded by two, by (A8). Any subsequential limit $\gamma$ therefore satisfies $\gamma\le2/\operatorname{atanh}a$ for every fixed $a<1$, so $\gamma=0$. Thus $V_w/I\to0$ and $\mathfrak G(C_a)/I\to0$ for each fixed $a$. Equations (A4) and (B6) imply $Q_a/I\to1$.

But (A7), $Q_a\to0$, and $k_c(x)/x^2\to cd/2$ yield


$$
\liminf\frac D{I^2}\ge\frac{cd}{2m_a}
$$


for every $a<1$. Since $m_a\to0$ as $a\uparrow1$, this contradicts the assumed finite ratio. This proof uses an integrated tail bound and admits states exactly on the sphere and labels with arbitrarily small weights.

### 11.2.7. Interior axis points yield the sharp coefficient

The only remaining case is $v_0=(0,0,z_0)$ with $|z_0|<1$. Put $u=z_0^2$. From (A2), $V_z=O(D)=O(I^2)$. The axial entropy is smooth on this neighborhood, so $I_z=O(V_z)=O(I^2)=o(I)$.

The Hessian of $C$ at $v_0$ is $\operatorname{diag}(K(u),K(u),0)$. Applying (B5) and (A8),


$$
I_C=\tfrac12K(u)V_w+o(I),\qquad
\frac{V_w}{I}\longrightarrow\frac2{K(u)}.
\tag{B9}
$$


For each fixed $0< t<1$, the Hessian of $\psi\circ Y_t$ at $v_0$ is $\operatorname{diag}(2t^2/(1-t^2u),2t^2/(1-t^2u),0)$. Therefore


$$
\frac{a_t}{I}\longrightarrow
\frac{2t^2}{K(u)(1-t^2u)}.
\tag{B10}
$$


Every integrand in (A6) is nonnegative, so Fatou's lemma applies without a dominating function. Using $k_c(x)/x^2\to cd/2$ and (B10),


$$
\liminf\frac D{I^2}
\ge\int_0^1\frac{cd}{2}
\frac{4t^4}{K(u)^2(1-t^2u)^2}\frac{dt}{2t^2}
=cd\frac{K'(u)}{K(u)^2}.
\tag{B11}
$$


The scalar estimate


$$
K'(u)=\int_0^1\frac{t^2}{(1-ut^2)^2}\,dt
\ge\frac13\left(\int_0^1\frac{dt}{1-ut^2}\right)^2
=K(u)^2/3
$$


follows by Chebyshev's inequality for the increasing functions $t^2$ and $(1-ut^2)^{-2}$, followed by Cauchy–Schwarz. It is strict for $u>0$. Combining (B11) with the trimming step proves (B1). At $u=0$, an equal equatorial pair makes the ratio tend to $cd/3$, proving sharpness. $\square$

## 11.3. Exact leading coefficient of the unrestricted optimum

Return to bits. Fix $c\in(0,1)$ and let


$$
q_c=\frac c{1+c},\qquad \delta=q_c-q>0.
$$


For an arbitrary ensemble, identity (4.3) is, in nats,


$$
(\log2)P_q(E)=(1+c)\delta I(E)-(1-q)D(E).
\tag{C1}
$$


If $P_q(E)>0$, the global nonsharp bound (A3) implies


$$
0< I(E)<\frac{(1+c)\delta}{(1-q)\kappa_c}.
\tag{C2}
$$


Thus every positive competitor has small information, uniformly over all ensembles as $\delta\to0$. Given $\eta\in(0,cd/3)$, Theorem B applies to every such competitor for sufficiently small $\delta$. From (C1),


$$
(\log2)P_q(E)
\le(1+c)\delta I-(1-q)(cd/3-\eta)I^2
\le\frac{(1+c)^2\delta^2}{4(1-q)(cd/3-\eta)}.
$$


Zero or negative competitors satisfy the same nonnegative upper bound. Taking the supremum, then $\delta\downarrow0$ and finally $\eta\downarrow0$, and combining with the already proved equatorial achievability expansion, gives


$$
\boxed{\displaystyle
\lim_{q\uparrow q_c}
\frac{P^{(1)}(\mathcal N_{p,q})}{(q_c-q)^2}
=\frac{3(1+c)^3}{4c(1-c)\log2},\qquad c=(1-2p)^2\in(0,1).}
\tag{C3}
$$


In particular $P^{(1)}/P_{\rm eq}\to1$. This is a sharp all-ensemble asymptotic theorem. It does **not** claim exact equatorial optimality at every fixed $q< q_c$, nor the global finite-information inequality $D\ge cdI^2/3$.


# 12. Compact parameter uniformity and the original conjecture slice

## 12.1. Uniform small-information deficit

Let $K_0$ be a nonempty compact subset of $(0,1)$. For $c\in K_0$, put $d=1-c$ and use the natural-log quantities of Section 11. Then


$$
\lim_{\epsilon\downarrow0}\inf_{\substack{c\in K_0\\0< I(E)\le\epsilon}}
\frac{D_c(E)}{c(1-c)I(E)^2}=\frac13.
\tag{12.1}
$$


To prove the lower bound, suppose a violating sequence exists and extract $c_n\to c_0\in K_0$. Repeat the six-label compression and subsequence argument of Theorem B, preserving the moments of each actual $J_{c_n}$. The maps $J_c$ and $J_{0,c}$ are jointly continuous on $K_0$ times the closed ball. Hence a zero limiting Jensen gap gives a single positive-weight center for the strictly convex $J_{c_0}$. A bad-label midpoint gap converges to a positive gap, so its probability is $O(D_{c_n})$, with a subsequential constant independent of $n$. The entropy trimming estimate is independent of $c$.

Every local step is stable under $c_n\to c_0$. Off-axis interior Hessians of $J_c$ retain a positive lower bound. At a nonpolar pure point, both output entropy Hessians remain bounded uniformly because $c$ stays separated from zero and one, while the input entropy Hessian diverges. At either pole,


$$
J_{0,c_n}''(z)=\frac{c_n(1-c_n)}{c_n+(1-c_n)z^2}\bigl[K(c_n+(1-c_n)z^2)-1\bigr]
$$


diverges uniformly on the shrinking latitude interval. The truncated coherence Hessian is independent of $c$, and $k_{c_n}(x)/x^2\to c_0(1-c_0)/2$ when $x\to0$. At an interior-axis limit of squared latitude $u$, Fatou's lemma gives


$$
\liminf_n D_{c_n}/I_n^2\ge c_0(1-c_0)K'(u)/K(u)^2\ge c_0(1-c_0)/3.
$$


Dividing by $c_n(1-c_n)\to c_0(1-c_0)$ proves the normalized lower bound. No convergence rate of $c_n$ relative to $I_n$ is required: strict convexity is used only after taking an ordinary limit; each local expansion uses its own actual parameter. To attain the upper bound in (12.1), fix any $c\in K_0$ and use an infinitesimal equal equatorial pair.

## 12.2. Uniform sharp critical law

Set $C(c)=3(1+c)^3/[4c(1-c)\ln2]$. The global nonsharp deficit has a positive coefficient uniformly on $K_0$, so every positive competitor has $I=O_{K_0}(\delta)$. Applying (12.1) and maximizing the scalar quadratic as in Section 11 gives the uniform upper bound $P^{(1)}\le[C(c)+o_{K_0}(1)]\delta^2$.

For the matching lower bound, use an equal equatorial pair with


$$
r^2=\frac{3(1+c)^2}{c(1-c)}\delta.
$$


For sufficiently small $\delta$, this is an admissible radius uniformly over $K_0$. The entropy power series evaluated at $r^2=O_{K_0}(\delta)$ gives $P(\text{pair})=C(c)\delta^2+O_{K_0}(\delta^3)$. Thus


$$
\sup_{c\in K_0}\left|\frac{P^{(1)}(c,q_c(c)-\delta)}{C(c)\delta^2}-1\right|\longrightarrow0.
\tag{12.2}
$$


Equivalently, $c_n\to c_0\in(0,1)$ and $\delta_n\downarrow0$ imply $P^{(1)}(c_n,q_c(c_n)-\delta_n)/\delta_n^2\to C(c_0)$. All sufficiently small $\delta$ give $q\ge0$ because $\min_{K_0}q_c>0$. There is no uniformity claim as $c$ approaches the degenerate endpoints.

## 12.3. The original $q=3p$ slice at its privacy boundary

With $c(p)=(1-2p)^2$, the equation $3p=q_c(p)$ becomes


$$
12p^3-16p^2+10p-1=0.\tag{12.3}
$$


Its derivative $36p^2-32p+10$ is positive on the real line, since its discriminant is negative and its leading coefficient positive. The cubic has opposite signs at zero and $1/3$, so it has a unique root $p_*\in(0,1/3)$. Set


$$
c_*=(1-2p_*)^2,\qquad A_*=3+\frac{4(1-2p_*)}{(1+c_*)^2}.
$$


Differentiation gives $[q_c(p)-3p]'=-3-4(1-2p)/(1+c(p))^2$, hence $q_c(p)-3p=A_*(p_*-p)+O((p_*-p)^2)$. Compact parameter uniformity proves


$$
\lim_{p\uparrow p_*}\frac{P^{(1)}(\mathcal N_{p,3p})}{(p_*-p)^2}
=\frac{3(1+c_*)^3A_*^2}{4c_*(1-c_*)\ln2}.
\tag{12.4}
$$


The optimum is zero for $p\in[p_*,1/3]$ by Theorem 1. Illustrative numerical values of these exact formulas are $p_*\approx0.1214507285043468$, $c_*\approx0.5731982037995590$, $A_*\approx4.2236170446708723$, and the coefficient in (12.4) is approximately $307.202069022746$ bits. The valid channel slice requires $0\le p\le1/3$ so that $q=3p\le1$. Equation (12.4) establishes the threshold asymptotic on the original conjecture slice. The exact optimal value and an attaining equatorial code at every point of the slice follow from Section 22.


# 13. Necessary scales for every asymptotically optimal critical family

## 13.1. Necessary information scale

Fix $c\in(0,1)$ and suppose an ensemble family is asymptotically optimal in the sense that


$$
\frac{(\ln2)P_{q_c-\delta}(E_\delta)}{\delta^2}\longrightarrow M_c:=\frac{3(1+c)^3}{4c(1-c)}.
$$


Eventually this value is positive. Let $x=I(E_\delta)/\delta$ and $r=D_c(E_\delta)/I(E_\delta)^2$. The global bound gives $x=O(1)$; the sharp deficit gives $r\ge c(1-c)/3-o(1)$. The exact identity is


$$
\frac{(\ln2)P_{q_c-\delta}(E_\delta)}{\delta^2}=(1+c)x-(1-q)rx^2.
$$


The limiting upper quadratic has its unique maximum $M_c$ at $x_*=3(1+c)^2/[2c(1-c)]$. Every convergent subsequence of the bounded $x$ must attain that maximum; thus $x\to x_*$. Rearranging the exact identity yields


$$
\frac{I(E_\delta)}\delta\longrightarrow\frac{3(1+c)^2}{2c(1-c)},\qquad \frac{D_c(E_\delta)}{I(E_\delta)^2}\longrightarrow\frac{c(1-c)}3.\tag{13.1}
$$


Both $I,D_c$ are in nats. For input Holevo information in bits, divide the first coefficient by $\ln2$. The same argument holds along $c_n\to c_0\in(0,1)$ with the limiting constants evaluated at $c_0$.

## 13.2. Mean rigidity

For every sequence with $I_n\to0$ and $D_c(E_n)/I_n^2\to c(1-c)/3$, the mean Bloch vector tends to zero. If a subsequence had a nonzero limiting mean, apply the exact six-label compression and Theorem B. Nonaxial and pure centers are excluded. An interior-axis center with squared latitude $u>0$ gives $c(1-c)K'(u)/K(u)^2>c(1-c)/3$, a contradiction. Compression preserves the mean, and the removed bad-label mass tends to zero, so the retained center is the original limiting mean.

Furthermore, $F(v)\ge|v|^2/2$. Since $\bar v\to0$ and $I\to0$, we have $\mathbb EF=F(\bar v)+I\to0$, and therefore $\mathbb E|v|^2\to0$. The original input measures concentrate at the maximally mixed state in mean square, without any cardinality bound.

## 13.3. Axial and transverse variance scales

Every such equality sequence also satisfies


$$
V_z=o(I^2),\qquad V_w/I\longrightarrow2.\tag{13.2}
$$


The six-label compression does not preserve the axial gap or variances. Instead preserve the seven scalar coordinates


$$
\bigl(v,F(v),J_c(v),J_{0,c}(z),|w|^2\bigr)\in\mathbb R^7.
$$


At most eight states suffice. This preserves the mean, $I$, $D_c$, $D_0$, $T=D_c-D_0$, and $V_w$ exactly. The compactness and rare-label arguments remain valid for eight labels. The good ensemble satisfies $I_G/I\to1$, and its center tends to zero by the mean rigidity just proved.

The function $R_c(v)=J_c(v)-J_{0,c}(z)$ is convex, being the integral of $\phi_c\circ Y_t$. Its conditional-ensemble decomposition implies


$$
T(E)=T(E_{\rm compressed})\ge(1-\epsilon)T(E_G).
$$


Applying the interior-axis Fatou argument to $T(E_G)$ itself gives $\liminf T(E_G)/I_G^2\ge c(1-c)/3$. Since $D_c(E)/I^2\to c(1-c)/3$ and $D_0\ge0$, it follows that $D_0(E)/I^2\to0$. The bound $D_0\ge c(1-c)V_z/6$ proves the first assertion of (13.2).

For the transverse variance, the exact mixture formula and bounded Bloch vectors give


$$
V_w(E_{\rm compressed})=(1-\epsilon)V_w(E_G)+O(\epsilon),\qquad \epsilon=O(I^2).
$$


The interior-axis normalization at center zero gives $V_w(E_G)/I_G\to2$. Preservation of $V_w$ proves the second assertion of (13.2) for the original ensemble. Combining (13.1)–(13.2) proves Theorem 5.

These are centered variances; no rate is asserted for the mean itself. This necessary-scale theorem does not establish angular uniqueness, exact finite-$\delta$ support, or normalized fourth-moment rigidity. Section 22 separately gives an attaining encoder for every $q$.




# 14. Exact unrestricted equatorial optimization near the threshold

Throughout this section, $f_{c,q}^{\rm n}=(\ln2)f_q$ denotes the coherent-information function in nats. We first prove that every optimizing support lies near the origin, then use a locally convex minorant. We do not assume global joint convexity of the latitude-flattened profile; Section 9 contains a counterexample to that assertion.

## 14.1. Existence and a contact equation for all optimizing states

The map $v\mapsto(v,f_{c,q}^{\rm n}(v))$ has compact image in $\mathbb R^4$. Finite affine-dependence elimination, as in Section 11, preserves the mean and average coherent information with at most five graph points. Hence the supremum over all finite ensembles equals a maximum over the compact product of the five-label probability simplex and five copies of the Bloch ball. At least one maximizing finite ensemble exists. Other maximizing ensembles may have any finite cardinality.

Let $E$ be any maximizing finite ensemble with interior mean $b$, and let $v$ be an arbitrary state. Adding that state with a small probability gives the admissible ensemble $E_t=(1-t)E+t\delta_v$. The right derivative of its objective at zero is nonpositive. Thus


$$
\nabla f_{c,q}^{\rm n}(b)\cdot(v-b)-f_{c,q}^{\rm n}(v)
 +\mathbb E_E f_{c,q}^{\rm n}\le0.
\tag{14.1}
$$


Set $\alpha=\nabla f_{c,q}^{\rm n}(b)$ and $\beta=\mathbb E_E f_{c,q}^{\rm n}-\alpha\cdot b$. Then


$$
f_{c,q}^{\rm n}(v)-\alpha\cdot v\ge\beta
\quad\text{for every }|v|\le1.
\tag{14.2}
$$


The average of the left side over $E$ equals $\beta$, so every positive-weight support state is a global minimizer of $v\mapsto f_{c,q}^{\rm n}(v)-\alpha\cdot v$. This contact equality does not depend on the size of the weight. Differentiability is used only at the mean, not at the support states.

## 14.2. Uniform localization of every optimal support

Fix a nonempty compact set $K_0\subset(0,1)$. The means of all optimal ensembles tend uniformly to zero as $\delta=q_c(c)-q\downarrow0$, with $c\in K_0$. To see this, suppose a sequence of optimal means stayed away from zero, and extract $c_n\to c_0\in K_0$. The uniform critical law in Section 12 and the unique maximum of the limiting quadratic give


$$
\frac{I(E_n)}{\delta_n}\longrightarrow\frac{3(1+c_0)^2}{2c_0(1-c_0)},
\qquad
\frac{D_{c_n}(E_n)}{I(E_n)^2}\longrightarrow\frac{c_0(1-c_0)}3.
\tag{14.3}
$$


The varying-parameter compactness proof of Section 12, preserving the mean in its compression step, excludes every nonaxial or pure limiting center. A nonzero interior-axis center of squared latitude $u$ gives the strictly stronger lower bound $c_0(1-c_0)K'(u)/K(u)^2>c_0(1-c_0)/3$. Only the origin remains possible. This is the varying-parameter version of the mean rigidity in Section 13 and contradicts the proposed sequence.

Now suppose that positive-weight support states $v_n$ of optimal ensembles remained outside some fixed neighborhood of zero. Their means $b_n\to0$ are interior for large $n$. The local joint smoothness of $f_{c,q}^{\rm n}$ and its symmetry imply


$$
\alpha_n=\nabla f_{c_n,q_n}^{\rm n}(b_n)\longrightarrow0.
$$


After a subsequence, $c_n\to c_0$ and $v_n\to v_0\ne0$. By compactness and joint continuity, the functions $f_{c_n,q_n}^{\rm n}(v)-\alpha_n\cdot v$ converge uniformly on the closed Bloch ball to


$$
f_{c_0,q_c(c_0)}^{\rm n}(v)=J_{c_0}(v)/(1+c_0).
$$


The contact condition (14.2) gives $f_{c_n,q_n}^{\rm n}(v_n)-\alpha_n\cdot v_n\le f_{c_n,q_n}^{\rm n}(0)$. Passing to the limit contradicts the unique global minimum of $J_{c_0}$ at zero. That minimum is unique because $J_{c_0}$ is strictly convex and even under $v\mapsto-v$.

Consequently, for every neighborhood $U$ of zero, there is $\eta(K_0,U)>0$ such that **every positive-weight support state of every optimal finite ensemble** belongs to $U$ whenever $c\in K_0$ and $0< q_c(c)-q<\eta(K_0,U)$. This is stronger than mean-square concentration and includes arbitrarily rare labels.

## 14.3. A fixed cylinder with a jointly convex local minorant

Write $v=(v_\perp,z)$, $u=|v_\perp|^2$, $w=z^2$, and use the natural-log scalar function $F(t)=\ln2-h(\sqrt t)$. Set


$$
b_{c,q}(u,w)=(1-q)\{F(c+(1-c)w)-F(cu+w)\}
 +qF(u+w)-q\ln2.
\tag{14.4}
$$


Thus $f_{c,q}^{\rm n}(v)=b_{c,q}(|v_\perp|^2,z^2)$. The apparent singularities of $F$ and $K$ at zero are removable by their power series. For $t=u+w$, $A=cu+w$, $B=c+(1-c)w$,


$$
b_u=\tfrac12[qK(t)-(1-q)cK(A)],\qquad
b_{uu}=\tfrac12[qK'(t)-(1-q)c^2K'(A)],
\tag{14.5}
$$


$$
b_{uw}=\tfrac12[qK'(t)-(1-q)cK'(A)],\qquad
b_w=\tfrac12[(1-q)(1-c)K(B)-(1-q)K(A)+qK(t)].
$$


At $(u,w,q)=(0,0,q_c(c))$,


$$
b_{uu}=\frac{c(1-c)}{6(1+c)}>0,\qquad b_{uw}=0,\qquad
\partial_{zz}f_{c,q_c}^{\rm n}(0)=\frac{(1-c)[K(c)-1]}{1+c}>0.
\tag{14.6}
$$


Continuity and compactness of $K_0$ provide a uniform small rectangle in $(u,w,\delta)$, with $u,w\ge0$, on which


$$
b_{uu}\ge\beta>0,\qquad H_{zz}:=2b_w+4w b_{ww}\ge\gamma>0,
\qquad |b_{uw}|\le M<\infty.
\tag{14.7}
$$


The same rectangle works for all $c\in K_0$: the two positive quantities in (14.6) have positive minima on $K_0$, and all derivatives are jointly continuous in a neighborhood of the compact critical-origin set. Choose $M\ge1$, shrink the latitude bound $W>0$ so that $4WM^2\le\beta\gamma/2$, then choose a transverse bound $U>0$ with $U+W<1$. Since


$$
b_u(0,w,q)=-\tfrac12(1+c)\delta K(w),
$$


there is a uniform $\delta_0>0$, also smaller than $\min_{K_0}q_c/2$, such that $b_u(U,w,q)>0$ for $0\le w\le W$, $0<\delta<\delta_0$. For example it suffices to make $\tfrac12\max_{K_0}(1+c)\delta_0K(W)<\beta U$. Strict monotonicity of $b_u$ in $u$ gives a unique root $u_*(c,q,w)\in(0,U)$, with


$$
0< u_*\le\frac{(1+c)K(W)}{2\beta}\delta.\tag{14.8}
$$


The profile decreases before this root and increases after it. The analytic implicit-function theorem applies because $b_{uu}\ge\beta$; uniqueness identifies its overlapping branches. By the global fixed-latitude theorem, this root is the full-disk minimizing squared radius.

On the fixed convex cylinder $\Omega=\{|v_\perp|^2< U,\ z^2< W\}$, define


$$
\widehat f_{c,q}(v_\perp,z)=
\begin{cases}
b_{c,q}(u_*(c,q,z^2),z^2),&|v_\perp|^2\le u_*(c,q,z^2),\\
b_{c,q}(|v_\perp|^2,z^2),&|v_\perp|^2\ge u_*(c,q,z^2).
\end{cases}
\tag{14.9}
$$


We prove that this function is jointly convex. On the exterior branch, write $r=|v_\perp|$. The angular Hessian eigenvalue is $2b_u\ge0$, and the radial-axial block has entries


$$
H_{rr}=2b_u+4u b_{uu},\qquad H_{rz}=4rz b_{uw},\qquad H_{zz}=2b_w+4w b_{ww}.
$$


It has positive diagonal entries and


$$
\det H_{rz\text{-block}}
\ge 2\gamma b_u+4u(\beta\gamma-4WM^2)
\ge2\gamma b_u+2u\beta\gamma\ge0.
\tag{14.10}
$$


No division by $b_u$ is used at the switching circle. For the inner minimized profile $h_q(z)=b_{c,q}(u_*(c,q,z^2),z^2)$, implicit differentiation gives


$$
h_q''(z)=H_{zz}-\frac{4w b_{uw}^2}{b_{uu}}\ge\gamma/2>0.\tag{14.11}
$$


The inner profile is independent of $v_\perp$. The two values and all first derivatives match on the switching circle because $b_u=0$ there. Along any compact line segment in $\Omega$, the analytic switching function $|v_\perp(s)|^2-u_*(c,q,z(s)^2)$ either has finitely many zeros or vanishes identically. In the former case, the first directional derivative is continuous at every switch and nondecreasing between switches, by (14.10)–(14.11). In the latter case the line restriction equals $h_q(z(s))$ and is convex. Thus all line restrictions are convex, proving joint convexity of (14.9). The cylinder stays strictly inside the Bloch ball, so entropy singularities at the sphere are not used in this argument.

## 14.4. Exact optimum and exact mean

Choose $\eta_{K_0}$ small enough that (14.9) applies and Section 14.2 localizes every optimal support inside $\Omega$. The mean of such an ensemble also lies in this convex cylinder. Since $\widehat f_{c,q}\le f_{c,q}^{\rm n}$, Jensen's inequality gives


$$
(\ln2)P(E)\le f_{c,q}^{\rm n}(b)-\widehat f_{c,q}(b).
\tag{14.12}
$$


If the mean is on the exterior branch, the right side is zero, contradicting the strictly positive equatorial achievable value. On the inner branch, strict radial decrease up to the minimizing radius yields


$$
f_{c,q}^{\rm n}(b)-\widehat f_{c,q}(b)
\le (\ln2)G_q(z_b)\le(\ln2)G_q(0)=(\ln2)P_{\rm eq}(c,q).
\tag{14.13}
$$


The last comparison is Theorem 2, valid for the entire latitude range. The equal equatorial pair attains its last expression. Therefore (14.12)–(14.13) prove (2.12) for unrestricted ensembles. Equality for any maximizing ensemble forces $z_b=0$ by strict decrease of $G_q$ with $z_b^2$. Strict radial decrease on the inner branch then forces $b_\perp=0$. Every maximizing mean is exactly zero.

## 14.5. Complete characterization of maximizing supports

At mean zero, $\nabla f_{c,q}^{\rm n}(0)=0$, so the contact equation requires every positive-weight support state to minimize $f_{c,q}^{\rm n}$ globally. The equatorial location of this global minimum is established in [8, Section V-B] in a parameter range containing $0< q< q_c$. The following direct calculation, combined with the unique radial minimizer already proved in Section 5, makes the exact circle and its equality conditions explicit. The preceding localization and exact zero-mean conclusion are what allow that known coherent-information geometry to determine all private-information maximizers.

Let $m_q(z)=\min_r f_{c,q}^{\rm n}(r,z)$, with its unique radial minimizer $r_*(z)$. At that minimizer put $t_*=r_*^2+z^2$, $A_*=ct_*+(1-c)z^2$, and $B=c+(1-c)z^2$. Radial stationarity gives $qK(t_*)=(1-q)cK(A_*)$. The envelope derivative is


$$
m_q'(z)=(1-q)(1-c)z[K(B)-K(A_*)].\tag{14.14}
$$


For $0< z<1$, the radial minimizer is interior, so $t_*<1$ and $B-A_*=c(1-t_*)>0$. Since $K$ is strictly increasing, $m_q'(z)>0$. Evenness and continuity at the poles show that the unique minimizing latitude is zero. The unique minimizing radius there is $r_*(c,q)$, so the global minimum set is the equatorial circle of that radius.

Every optimal ensemble in the interval of Theorem 6 is consequently a zero-mean ensemble supported on that circle. Conversely every such finite ensemble attains $f_{c,q}^{\rm n}(0)-\min f_{c,q}^{\rm n}=(\ln2)P_{\rm eq}$. There are many angular configurations with zero mean; no two-state or label uniqueness is asserted.

## 14.6. The original conjecture slice and relation to the global formula

As $p\uparrow p_*$ from below, $c(p)=(1-2p)^2$ stays in a compact subset of $(0,1)$ and $q_c(c(p))-3p\downarrow0$. The compact-uniform exact theorem therefore gives an $\epsilon>0$ for which


$$
P^{(1)}(\mathcal N_{p,3p})=P_{\rm eq}(c(p),3p)\quad(p_* -\epsilon< p< p_*).\tag{14.15}
$$


This proves the original proposed code exactly on a nonempty terminal interval, including the support characterization in Section 14.5. The compactness localization does not provide a computable width here. Section 18 additionally certifies an explicit interval connected to Section 7. Section 22 proves the value formula throughout the intervening region and the full original slice, without requiring these auxiliary intervals to meet. A computable width for the local complete support classification is not supplied.

# 15. Strict radial-tilt concavity and universal axial optimal means

All functions in Sections 15--18 use nats. Write $r=\sqrt{x^2+y^2}$ and $f(r,z)=(\ln2)f_q(x,y,z)$. The binary entropy remains $h$; the new symbol $\psi$ below denotes a radial derivative, not entropy.

## 15.1. Compact attainment before the contact argument

Rotate an ensemble about the axis so that its mean is $(b,0,\bar z)$. Replace an input $(x_i,y_i,z_i)$ of positive transverse radius $r_i$ by $(r_i,0,z_i)$ and $(-r_i,0,z_i)$ with conditional probabilities $(1+x_i/r_i)/2$ and $(1-x_i/r_i)/2$. This preserves the full mean after summation and preserves the average of $f$. Inputs on the axis need no split. Thus the optimization is exactly over the signed meridian disk.

The graph of the continuous meridian function is compact in $\mathbb R^3$. Its convex hull is compact, and graph Caratheodory gives a four-point representation of every mean/average pair. Maximizing the continuous Jensen-gap objective over those compact four-point ensembles proves attainment. A positive maximizing mean is interior: a mean on the pure-state circle forces every positive-weight input to coincide with it and gives zero information. The state-adjunction argument below places all contacts in a common affine plane. Affine dependence elimination within that plane then reduces an optimizer to at most three meridian inputs. These elementary convex arguments do not impose a cardinality restriction on the original problem.

## 15.2. Differential geometry of radial tilt branches

Throughout, use natural logarithms and


$$
K(t)=\frac{\operatorname{atanh}\sqrt t}{\sqrt t}
=\int_0^1\frac{ds}{1-ts^2},\qquad 0\le t<1.
$$


Fix $0< c<1$, $0< k< c$, and write $u=r^2$, $w=z^2$, $t=u+w<1$, $A=cu+w$. Define


$$
\psi(r,z)=r\{kK(t)-cK(A)\},\qquad r\ge0.
\tag{RT1}
$$


For dephrasure coherent information in nats, $k=q/(1-q)$ and $\partial_r f=(1-q)\psi$.

### Lemma 15.1. A differential inequality for K

Put


$$
X=K'/K,\qquad Y=K''/K.
$$


Then, for every $0\le t<1$,


$$
X>0,\quad X'>0,\quad Y>0,\quad Y'>0,
\qquad
6XY'-(X'+2Y)^2>0.
\tag{RT2}
$$


#### Proof

Give $s\in[0,1]$ the probability density $1/[K(t)(1-ts^2)]$, and let


$$
Z=\frac{s^2}{1-ts^2}.
$$


Writing $m_j=\mathbb E Z^j$, differentiation under the integral yields


$$
X=m_1,\quad Y=2m_2,\quad X'=2m_2-m_1^2,
\quad Y'=6m_3-2m_1m_2.
\tag{RT3}
$$


All moments are finite. Positivity of the first four quantities follows from $m_2\ge m_1^2>0$ and $m_3\ge m_1m_2$, the latter by Chebyshev's inequality for the increasing functions $Z$ and $Z^2$.

The variable $Z$ has density


$$
g_t(x)=\frac{1}{2K(t)\sqrt{x}\sqrt{1+tx}},
\qquad 0< x< M:=\frac1{1-t}.
\tag{RT4}
$$


This density is strictly decreasing. Define a probability measure $\nu$ on $(0,M]$ with density $-a g_t'(a)$ on $(0,M)$ and an atom of mass $M g_t(M)$ at $M$. Integration by parts verifies its total mass is one: $a g_t(a)\to0$ at zero, and


$$
\int_0^M-a g_t'(a)\,da+M g_t(M)=\int_0^M g_t(a)\,da=1.
$$


If $U$ has law $\nu$, then for every integer $j\ge0$,


$$
\mathbb E U^j=(j+1)m_j.
\tag{RT5}
$$


Thus Cauchy--Schwarz applied to $U^{1/2}$ and $U^{3/2}$ gives


$$
m_1m_3=\frac{\mathbb EU\,\mathbb EU^3}{8}
\ge\frac{(\mathbb EU^2)^2}{8}
=\frac98m_2^2.
$$


Consequently


$$
36(m_1m_3-m_2^2)-m_1^4
\ge\frac{36}{8}m_2^2-m_1^4
\ge\frac72m_1^4>0.
\tag{RT6}
$$


Substitution of (RT3) shows that the left side is exactly $6XY'-(X'+2Y)^2$. This proves (RT2). No asymptotic expansion or numerical sign inference is used. $\square$

### Lemma 15.2. Monotonicity of normalized radial-gradient Hessians

For $0\le a\le1$, set


$$
F_a(r,z)=rK(ar^2+z^2),\qquad
M_a(r,z)=\frac{D^2F_a(r,z)}{K(ar^2+z^2)}.
$$


For every fixed $r>0$, $r^2+z^2<1$, the symmetric matrix $\partial_a M_a$ is positive definite. In particular $M_1-M_c$ is positive definite.

#### Proof

At the argument $b=au+w$, let $X,Y$ be as in Lemma 15.1 and put $v=au$. Direct differentiation gives


$$
M_a=
\begin{pmatrix}
6arX+4a^2r^3Y & 2z(X+2auY)\\
2z(X+2auY) & 2rX+4rwY
\end{pmatrix}.
\tag{RT7}
$$


Its derivative has entries


$$
(\partial_aM_a)_{rr}=r\mathcal A,
\qquad
\mathcal A=6X+v(6X'+8Y)+4v^2Y',
$$



$$
(\partial_aM_a)_{rz}=2zu(X'+2Y+2vY'),
$$



$$
(\partial_aM_a)_{zz}=2ru(X'+2wY').
\tag{RT8}
$$


The upper-left entry is strictly positive. Algebraic expansion of the determinant gives the exact identity


$$
\frac{\det(\partial_aM_a)}{2u^2}
=\mathcal A X'
+2w\{6XY'-(X'+2Y)^2+2vX'Y'\}.
\tag{RT9}
$$


Every displayed term is nonnegative and $\mathcal A X'>0$, by Lemma 15.1. Hence the determinant is positive, proving positive definiteness. Integration in $a$ from $c$ to one gives the last assertion. $\square$

### Lemma 15.3. Positive Hessian of $\psi$ throughout its nonnegative outer branch

If $r>0$, $r^2+z^2<1$, and $kK(t)-cK(A)\ge0$, then $D^2\psi(r,z)$ is positive definite.

#### Proof at the lower endpoint

At this fixed point put


$$
k_0=\frac{cK(A)}{K(t)}< c.
$$


The Hessian with respect to $(r,z)$, treating $k_0$ as its fixed numerical value at this point, is


$$
D^2\psi\big|_{k=k_0}
=k_0D^2F_1-cD^2F_c
=cK(A)(M_1-M_c),
\tag{RT10}
$$


which is positive definite by Lemma 15.2. The phrase 'fixed numerical value' is essential: no derivatives of the point-dependent expression for $k_0$ are taken.

#### Proof at the upper endpoint

At $k=c$, put $d=1-c$. The resolvent identity yields


$$
\psi(r,z)=cd\int_0^1
\frac{s^2r^3}{D_1D_c}\,ds,
\qquad
D_a=1-s^2(ar^2+z^2).
\tag{RT11}
$$


For fixed $0< s<1$, both $D_1,D_c$ are positive concave functions on the open unit disk. Their geometric mean


$$
g(r,z)=\sqrt{D_1D_c}
$$


has negative-definite Hessian: the Hessian chain rule for the concave geometric mean contributes a negative-semidefinite term, while its two positive first derivatives multiply the negative-definite Hessian of $D_1$ and the negative-definite Hessian of $D_c$. Here $c>0$.

The perspective $\Phi(r,y)=r^3/y^2$, for $r\ge0,y>0$, is convex because it is the perspective of the convex scalar map $x\mapsto x^3$ on $[0,\infty)$. It is nonincreasing in $y$, and $\Phi_y=-2r^3/y^3<0$ when $r>0$. Therefore the Hessian chain rule for $\Phi(r,g(r,z))$ is the sum of a positive-semidefinite pullback of $D^2\Phi$ and the positive-definite matrix $\Phi_yD^2g$. Thus each integrand in (RT11) has positive-definite Hessian when $r>0$ and $s>0$. Differentiation under the integral is justified on compact subsets of the open disk. Hence $D^2\psi|_{k=c}$ is positive definite.

#### Interpolation

At the fixed point, the Hessian $D^2\psi$ depends affinely on $k$. The outer-branch condition is precisely $k\ge k_0$. Thus for $k\in[k_0,c]$ the Hessian is a convex combination of the two positive-definite endpoint Hessians. This proves the claim. $\square$

### Theorem 15.4. Every positive-tilt radial branch is strictly concave

For any $a>0$ and $-1< z<1$, the equation


$$
\psi(r,z)=a
\tag{RT12}
$$


has a unique solution $r=r_a(z)\in(0,\sqrt{1-z^2})$. The function is smooth, even, strictly decreasing for $z>0$, and


$$
r_a''(z)<0\qquad(-1< z<1).
\tag{RT13}
$$


It extends continuously to $r_a(\pm1)=0$, and the extension is strictly concave on $[-1,1]$.

The nonzero root at zero tilt, denoted $r_0(z)$, has the same strict-concavity property. This means the unique positive solution of $kK(r^2+z^2)=cK(cr^2+z^2)$, not the separate trivial root $r=0$ of $\psi=0$.

#### Proof

The ratio $K(r^2+z^2)/K(cr^2+z^2)$ is strictly increasing in $r^2$, because


$$
X(t)-cX(A)>0.
$$


It equals one at $r=0$ and tends to infinity as $r^2+z^2\uparrow1$. Thus $L=kK(t)-cK(A)$ changes sign exactly once, from negative to positive. On $L\ge0$,


$$
\psi_r=L+2r^2\{kK'(t)-c^2K'(A)\}>0.
\tag{RT14}
$$


Indeed $kK'(t)\ge cK(A)X(t)>cK'(A)>c^2K'(A)$. On this outer branch $\psi$ increases from zero to infinity, proving existence and uniqueness. The implicit function theorem gives smoothness. Also


$$
\psi_z=2rz\{kK'(t)-cK'(A)\},
$$


whose bracket is strictly positive by the same comparison, so $r_a'=-\psi_z/\psi_r<0$ for $z>0$. Evenness follows from the dependence on $z^2$.

Differentiate the level-set equation twice:


$$
r_a''=-\frac{\psi_{rr}(r_a')^2+2\psi_{rz}r_a'+\psi_{zz}}{\psi_r}.
\tag{RT15}
$$


The denominator is positive by (RT14); the numerator is the positive quadratic form of $D^2\psi$ on the nonzero vector $(r_a',1)$, by Lemma 15.3. This proves strict negativity. Finally $0< r_a(z)<\sqrt{1-z^2}$ gives the endpoint limits. Strict concavity on the closed interval follows by continuity and the strictly negative second derivative on its interior. $\square$

For the positive zero-tilt root, (RT14) remains strict at $L=0$, and Lemma 15.3 includes its lower endpoint $k=k_0$. The same argument therefore proves $r_0''<0$ without taking any limit in the positive tilt parameter.

### Corollary 15.5. A positive global private-information optimizer has axial mean

Fix $0< c<1$ and $0< q< c/(1+c)$. Let $f$ be dephrasure coherent information in nats. If a finite ensemble globally maximizes its positive one-use private information, its Bloch mean has zero transverse component.

#### Proof

The optimum is positive because an equatorial mixed-state pair gives positive information in this parameter range. Hence its mean $m$ cannot be pure; otherwise all states coincide and the information is zero. Thus $f$ is smooth at $m$. Set $\alpha=\nabla f(m)$.

The first variation obtained by adding a new state with weight $\varepsilon$ shows that every positive-weight support state globally minimizes $f(v)-\alpha\cdot v$. Explicitly, optimality gives


$$
f(v)-\alpha\cdot v\ge\sum_i p_if(v_i)-\alpha\cdot m
\quad\text{for every }v.
\tag{RT16}
$$


The weighted mean of these inequalities at existing support states is equality, so each positive-weight support state attains equality.

Suppose $m$ has nonzero transverse component. If $\alpha_\perp=0$, then $f_r(m)=0$, so its transverse radius is the unique fixed-latitude minimizing radius. Rotationally symmetrizing the support by replacing every state with the equal pair of itself and its transverse antipode keeps $\sum_i p_i f(v_i)$ and the axial mean unchanged but replaces the mean by the axis. The strict fixed-latitude gain then raises $f(m)$, contradicting global optimality.

Now suppose $\alpha_\perp\ne0$, and rotate coordinates so $\alpha_\perp=(a,0)$ with $a>0$. A minimizer of the tilted potential with positive transverse radius must have its transverse vector parallel to $\alpha_\perp$. An interior axial point cannot minimize, since a small positive radial displacement changes $f$ only to second order but lowers the linear tilt to first order.

Neither pole can minimize: along the pure-state circle, $f=0$, and a small transverse displacement lowers $-\alpha\cdot v$ by a term of order $r$, while the axial tilt changes only by order $r^2$. No other pure state can minimize either: shrinking a nonpolar pure Bloch vector slightly into the ball decreases $f$ by the negative input-entropy term $-q h$, of order $-\varepsilon\log(1/\varepsilon)$; its two output block entropies and the linear tilt change by only $O(\varepsilon)$, since their radii are strictly less than one at a nonpolar pure state. Thus all contact states are interior and have $r_i>0$.

Their radial stationarity equations are


$$
\psi(r_i,z_i)=a/(1-q),
\qquad r_i=r_{a/(1-q)}(z_i).
$$


All transverse vectors point in the same direction, so the mean has radius $\bar r=\sum_i p_i r_i>0$. Because $\alpha=\nabla f(m)$, it also satisfies $\psi(\bar r,\bar z)=a/(1-q)$, hence $\bar r=r_{a/(1-q)}(\bar z)$. Strict concavity from Theorem 15.4 and Jensen now force all $z_i$ to coincide. Then all $r_i$ coincide, and the aligned support states are identical, giving zero private information. This is a contradiction. Therefore $m_\perp=0$. $\square$



## 15.3. Exact scalar convex-envelope formula

For an ensemble with axial mean $(0,0,z)$, each support value is at least $m_q(z_i)$. Convexity of $\operatorname{co}m_q$ gives


$$
\sum_iw_i f(r_i,z_i)\ge\sum_iw_i m_q(z_i)\ge\operatorname{co}m_q(z).
$$


Conversely, continuity of the compact minimization defining $m_q$ and the elementary one-dimensional convex-hull representation show that $\operatorname{co}m_q(z)$ is attained by at most two latitudes $z_1,z_2$ with mean $z$. At each latitude use an equal transverse antipodal pair at the minimizing radius. This realizes the same average $f$ and has zero transverse mean. Therefore the fixed-axis-mean optimum is exactly $a_q(z)-\operatorname{co}m_q(z)$. The preceding theorem shows that some unrestricted optimizer, indeed every positive maximizer, has such a mean. This proves (2.13)--(2.14), including attainment. All means and supports at the poles are covered by continuity; the actual positive maximizing mean is interior.

The envelope is the lower convex envelope of the latitude **minimum**, not the convex envelope of the axis function. Replacing $a_q$ by $\max\{a_q,0\}$ would change the physical problem and can give an incorrect bound when $a_q(0)<0$. Neither this reduction nor the existence of a three-state optimizer alone proves (2.15); Section 22 supplies the additional converse.

# 16. Strict concavity of the entropy ratio and latitude gain

## 16.1. A scalar ratio with strictly negative nonconstant coefficients

Let


$$
K(t)=\frac{\operatorname{atanh}\sqrt t}{\sqrt t}
=\sum_{n\ge0}\frac{t^n}{2n+1},\qquad |t|<1,
$$


and set $Q(t)=K(t)/K'(t)$. Then $Q$ is analytic on the complex open unit disk and


$$
Q(t)=3-\sum_{n\ge1}p_nt^n,
\qquad p_n>0\text{ for every }n\ge1.
\tag{QR1}
$$


In particular $Q''(t)<0$ on $[0,1)$.

### Analyticity

The power series for $K'$ gives


$$
(1-t)K'(t)=\frac13+
\sum_{n\ge1}\frac{t^n}{(2n+1)(2n+3)}.
\tag{QR2}
$$


The sum of the positive tail coefficients is


$$
\sum_{n\ge1}\frac1{(2n+1)(2n+3)}=\frac16.
$$


For $|t|<1$, the absolute value of the tail in (QR2) is at most $1/6<1/3$. Therefore $(1-t)K'(t)\ne0$, hence $K'(t)\ne0$, throughout that disk. The quotient $Q$ is consequently analytic there; no assumption about a formal series' radius of convergence is being made.

### Differential equation and coefficients

The identity


$$
2tK'(t)=\frac1{1-t}-K(t)
$$


and its derivative yield


$$
2t(1-t)Q'(t)
=2t(1-t)+(3-5t)Q(t)-Q(t)^2.
\tag{QR3}
$$


For example, one can derive this by first writing
$K=Q/[(1-t)(Q+2t)]$, differentiating its logarithm on a small positive real interval, and using $K'/K=1/Q$. Analytic continuation then gives the identity on the disk.

Write $P(t)=3-Q(t)=\sum_{n\ge1}p_nt^n$, with $p_0=0$. Coefficient comparison in (QR3) gives the exact recurrence


$$
(2n+3)p_n=(2n-7)p_{n-1}
+\sum_{i=1}^{n-1}p_ip_{n-i}
+13\mathbf1_{\{n=1\}}+2\mathbf1_{\{n=2\}}.
\tag{QR4}
$$


Thus


$$
p_1=\frac{13}{5},\qquad
p_2=\frac{24}{175},\qquad
p_3=\frac8{125}.
$$


For every $n\ge4$, the coefficient $2n-7$ is positive and all terms on the right of (QR4) are nonnegative, with a positive first term. Induction proves $p_n>0$. Because the series is analytic for $|t|<1$, it can be differentiated termwise at each real $t\in[0,1)$. In particular


$$
Q''(t)=-\sum_{n\ge2}n(n-1)p_nt^{n-2}<0.
\tag{QR5}
$$


The endpoint extension $Q(1)=0$ follows from the explicit formula for $K'$ and the logarithmic growth of $K$. Thus $Q$ is strictly concave on the closed interval as well.

## 16.2. Strict concavity of the optimized latitude gain in squared latitude

Fix $0< c<1$, $d=1-c$, and $0< k< c$. Let $t_*(w)\in(w,1)$, $0\le w<1$, be the unique solution


$$
kK(t_*)=cK(A_*),\qquad A_*=ct_*+dw.
\tag{QR6}
$$


For the dephrasure model put $k=q/(1-q)$, equivalently $q=k/(1+k)$; then $0< q< c/(1+c)$. If $F(t)=\log2-h(\sqrt t)$, define


$$
\mathcal G(w)=(1-q)
\{F(A_*)-kF(t_*)-(1-k)F(w)\}.
$$


This equals the optimized fixed-latitude private-information gain at $z^2=w$, in nats. Section 5 proves


$$
\mathcal G'(w)=\frac{1-q}{2}
\{dK(A_*)-(1-k)K(w)\}<0.
\tag{QR7}
$$


We now prove the stronger statement


$$
\mathcal G''(w)<0\qquad(0\le w<1).
\tag{QR8}
$$


Differentiating (QR6) gives


$$
A_*'=
\frac{d kK'(t_*)}{kK'(t_*)-c^2K'(A_*)}.
$$


The denominator is positive, as already follows from the strict growth of $K'/K$ and (QR6). Therefore


$$
\frac{2\mathcal G''(w)}{1-q}
=\frac{d^2kK'(t_*)K'(A_*)}
{kK'(t_*)-c^2K'(A_*)}
-(1-k)K'(w).
\tag{QR9}
$$


By (QR6), the first term in (QR9) is exactly


$$
\frac{d^2K(A_*)}{Q(A_*)-cQ(t_*)}.
\tag{QR10}
$$


Strict concavity of $Q$, together with $A_*=ct_*+dw$ and $t_*>w$, gives


$$
Q(A_*)-cQ(t_*)>dQ(w)>0.
$$


Thus (QR10) is strictly less than $dK(A_*)/Q(w)$. By (QR7),


$$
\frac{dK(A_*)}{Q(w)}
<\frac{(1-k)K(w)}{Q(w)}
=(1-k)K'(w).
$$


Substitution into (QR9) proves (QR8).

Consequently the actual gain $G(z)=\mathcal G(z^2)$ satisfies


$$
G''(z)=2\mathcal G'(z^2)+4z^2\mathcal G''(z^2)<0
\quad(-1< z<1).
\tag{QR11}
$$


It is even, strictly concave, and vanishes at $z=\pm1$. These are properties of the optimized fixed-latitude gain. They do not, by themselves, prove that the greatest gap between the axial coherent information and the convex envelope of the latitude minimum occurs at zero. Section 22 proves that comparison by a separate relative-entropy argument.

# 17. A scalar convex-sandwich criterion for global exact codes

## 17.1. Functions and hypotheses

Fix $0< c<1$, $0< q< c/(1+c)$, $d=1-c$, and $k=q/(1-q)$. Define


$$
f(r,z)=(1-q)\{h(\sqrt{cr^2+z^2})-h(\sqrt{c+dz^2})\}
 -q h(\sqrt{r^2+z^2}),\quad r\ge0,\ r^2+z^2\le1.
$$


Write $E(u)=f(\sqrt u,0)$, let $u_0\in(0,1)$ be its unique minimizer, and put


$$
m_0=E(u_0),\quad e_0=E(0),\quad P_{\rm eq}^{\rm n}=e_0-m_0,
\quad K(t)=\frac{\operatorname{atanh}\sqrt t}{\sqrt t}.
$$


The definition at zero is $K(0)=1$. The radial proof in Section 5 gives that $E$ decreases on $[0,u_0]$, increases on $[u_0,1]$, and is strictly convex as a function of $u$ on the increasing branch. Put


$$
\beta(t)=\frac{(1-q)cd}{2}(1-t)K'(ct),\qquad 0\le t\le1.
\tag{QS1}
$$


This is continuous on the entire closed interval, since $c<1$.

**Theorem QS.** Suppose $a\ge0$ and a number $\mu\ge m_0$ satisfy


$$
f(0,\sqrt w)-e_0\le aw\quad(0\le w\le1),
\tag{QS2}
$$


$$
E(u)+e_0-\mu+a(1-u)\ge0\quad(0\le u\le1),
\tag{QS3}
$$


$$
E(t)-\mu+t\beta(t)-at\ge0\quad(0\le t\le1).
\tag{QS4}
$$


Then every finite ensemble of qubit inputs satisfies


$$
P(E)\le (e_0-m_0)/\log2=P_{\rm eq},
$$


and the equal antipodal equatorial pair of radius $\sqrt{u_0}$ attains equality. Thus the unrestricted one-use private-information optimum is exactly the scalar equatorial formula at these parameters.

A convenient rigorous choice is $\mu=E(u_{\rm trial})$ at any specified rational $u_{\rm trial}\in[0,1]$. No numerical root finder is then trusted as an exact minimizer. The theorem requires inequalities on the entire displayed intervals, not a mesh of sample points.

## 17.2. Fixed-radius angular lower bound

Hold $t=r^2+z^2$ fixed and put $w=z^2$. Differentiating the coherent information with respect to $w$, with $0\le w\le t$, gives


$$
\frac{\partial f}{\partial w}\Big|_t
=\frac{(1-q)d}{2}\{K(c+dw)-K(ct+dw)\}.
\tag{QS5}
$$


The two arguments differ by $c(1-t)$. Since $K'$ is increasing,


$$
K(c+dw)-K(ct+dw)\ge c(1-t)K'(ct).
$$


Integrating from zero to $z^2$ proves


$$
f(r,z)\ge E(t)+\beta(t)z^2.
\tag{QS6}
$$


Consequently $f(r,z)\ge m_0+az^2$. To see this without an incorrect division by $z^2$, if $\beta(t)\ge a$, use $E(t)\ge m_0$. If $\beta(t)< a$, use $z^2\le t$, (QS4), and $\mu\ge m_0$:


$$
f-m_0-az^2\ge E(t)-m_0+t(\beta(t)-a)\ge\mu-m_0\ge0.
\tag{QS7}
$$


The center $t=0$ is covered directly by $E(0)\ge m_0$.

## 17.3. An outer-branch monotonicity

For fixed $z$, set $D(r,z)=f(r,z)-E(r^2)$. On $r^2=u\ge u_0$,


$$
\partial_rD=(1-q)r\bigl[k\{K(u+z^2)-K(u)\}
-c\{K(cu+z^2)-K(cu)\}\bigr]\ge0.
\tag{QS8}
$$


Here is a full justification of the sign. Radial monotonicity gives $kK(u)\ge cK(cu)$. Also $K'/K$ is strictly increasing: under the probability density proportional to $(1-ts^2)^{-1}$,


$$
(K'/K)'=2\mathbb EZ^2-(\mathbb EZ)^2>0,
\qquad Z=s^2/(1-ts^2).
$$


Thus $\log K$ is convex. For every $v\ge0$ with $u+v<1$,


$$
\frac{K'(u+v)}{K'(cu+v)}
=\frac{K(u+v)}{K(cu+v)}
\frac{(K'/K)(u+v)}{(K'/K)(cu+v)}
\ge\frac{K(u)}{K(cu)}.
$$


Multiply by $k\ge cK(cu)/K(u)$ and integrate in $v$ from zero to $z^2$. This proves (QS8) on the open disk, and continuity supplies the pure boundary.

## 17.4. A convex sandwich on the full Bloch ball

Define the radial convex envelope of the equatorial profile by


$$
\widehat E(r)=\begin{cases}m_0,&0\le r\le\sqrt{u_0},\\
E(r^2),&r\ge\sqrt{u_0}.
\end{cases}
$$


It is convex and nondecreasing in $r$, with matching zero first derivative at the join. Therefore


$$
H(x,y,z)=\widehat E(\sqrt{x^2+y^2})+az^2
\tag{QS9}
$$


is a convex function on the closed Bloch ball. We prove the two inequalities


$$
H\le f\le H+P_{\rm eq}^{\rm n}.
\tag{QS10}
$$


**Lower inequality, inner part.** It is exactly (QS7).

**Lower inequality, outer part.** When $r\ge\sqrt{u_0}$, the point $(\sqrt{u_0},z)$ is feasible. By (QS8) and (QS7),


$$
f(r,z)-E(r^2)=D(r,z)\ge D(\sqrt{u_0},z)
=f(\sqrt{u_0},z)-m_0\ge az^2.
$$


**Upper inequality, outer part.** The same monotonicity gives, because $f=0$ on the pure-state sphere,


$$
D(r,z)\le D(\sqrt{1-z^2},z)=-E(1-z^2).
$$


By (QS3), with $u=1-z^2$,


$$
f-H\le-E(1-z^2)-az^2\le e_0-\mu\le e_0-m_0.
\tag{QS11}
$$


**Upper inequality, inner part.** For a fixed latitude, the radial profile has exactly one minimum, so on any interval starting at zero its maximum is at an endpoint. On
$0\le r\le\min\{\sqrt{u_0},\sqrt{1-z^2}\}$, the first endpoint is controlled by (QS2). If the other endpoint is $r=\sqrt{u_0}$, use (QS11). If the other endpoint is pure and $z^2\ge1-u_0$, then (QS3) at $u=u_0$ implies


$$
e_0+a(1-u_0)\ge\mu-m_0\ge0.
$$


Since $a\ge0$, this implies $-m_0-az^2\le e_0-m_0$, the required bound at that pure endpoint. This completes (QS10).

Finally, for any finite ensemble, convexity of $H$ gives


$$
f(\bar v)-\sum_iw_if(v_i)
\le f(\bar v)-H(\bar v)\le P_{\rm eq}^{\rm n}.
$$


The equatorial pair is feasible and attains this value, proving Theorem QS. The argument handles all input cardinalities, rare weights, mixed states and pure boundary states.

## 17.5. Effective applications and remaining scope

The theorem reduces a full Bloch-ball convex-sandwich test to three one-dimensional inequalities. A parameter interval requires a complete joint cover of that parameter and the scalar variable. The complete interval proof, rational trial points, arithmetic conventions and margins accompany the band established in Section 18. Section 22 proves the full $q=3p$ value formula by a separate analytic method; no global validity of this sufficient quadratic-sandwich criterion is inferred.

The large-parameter failures found during exploration are failures of this sufficient quadratic sandwich, not counterexamples to the equatorial-code value formula. In particular, a local numerical optimizer can miss the maximum of the outer pure-state constraint; all reported numerical probes are kept separate from the certified conditions (QS2)--(QS4).

# 18. A continuous directed-interval certificate on the original conjecture slice

## 18.1. Exact statement and finite witnesses

Set $q=3p$, $c=(1-2p)^2$, and $a(p)=16p/5-216/625$. The certificate covers every real


$$
p\in[1081/10000,111/1000].\tag{18.1}
$$


Partition this closed interval into 100 closed rational strips, with consecutive endpoints shared. On each strip choose the saved rational $u_{\rm ref}\in[0,1]$ and set $\mu(p)=E_p(u_{\rm ref})$. Regardless of how that witness was initially selected, the exact inequality $\mu(p)\ge\min_u E_p(u)$ holds for every parameter in the strip. No optimizer is trusted in the checking step. The complete rational witnesses and the executable checker are supplied with the manuscript.

The checker verifies $0< c<1$, $q>0$, $q-(1-q)c<0$, $a\ge0$, strip contiguity, the exact total endpoints, and the validity of each rational trial radius. It then verifies (QS3) and (QS4) on their full closed scalar intervals. For (QS2), it verifies the stronger differential inequality


$$
a(p)-\frac12\{(2q-1)K(w)+(1-q)(1-c)K(c+(1-c)w)\}\ge0\quad(0\le w<1).\tag{18.2}
$$


The expression in braces divided by two is exactly $d f(0,\sqrt w)/dw$. Integration from zero and continuity at one give (QS2). Thus Theorem QS applies for every parameter in (18.1), with no sampling gap.

## 18.2. Scalar endpoints and the entire near-pole tail

Let $H(t)=h(\sqrt t)$. The evaluator uses $H(0)=\ln2$ and $H(1)=0$ exactly, with directed enclosures for $\ln2$. The closed domains of (QS3) and (QS4) therefore include both endpoints. The only derivative arguments in those conditions are $ct<1$, uniformly separated from one.

For (18.2), recursive interval coverage treats $w\in[0,99/100]$. Put $w_0=99/100$, $B=c+(1-c)w$, and $d=1-c$. Since $B\ge w$ and $1-B=d(1-w)$,


$$
K(B)-K(w)
\le\frac{\operatorname{atanh}\sqrt B-\operatorname{atanh}\sqrt w}{\sqrt w}
\le C_0(d):=\frac{\ln\{4/[d(1+\sqrt{w_0})^2]\}}{2\sqrt{w_0}}
\tag{18.3}
$$


for all $w_0\le w<1$. For the second inequality, the logarithm in the atanh difference is exactly


$$
\ln\frac{(1+\sqrt B)^2}{d(1+\sqrt w)^2},
$$


before multiplication by $1/2$. Its numerator is at most four, its denominator is at least $d(1+\sqrt{w_0})^2$, and $1/\sqrt w\le1/\sqrt{w_0}$. Put $s(p)=q-(1-q)c<0$. Monotonicity of $K$ gives


$$
2\frac{d f(0,\sqrt w)}{dw}
=s(p)K(w)+(1-q)d[K(B)-K(w)]
\le s(p)K(w_0)+(1-q)dC_0(d).\tag{18.4}
$$


The checker encloses the last expression on each full parameter strip and proves it is at most $2a(p)$. This covers the entire remaining half-open tail at once. The value inequality at $w=1$ follows by continuity. No truncated asymptotic expansion is used at a pure-state pole.

## 18.3. Arithmetic semantics and exhaustive coverage

All strip endpoints, trial points, and bisection endpoints are exact rational numbers. The main check uses the directed interval backend `mpmath.iv` 1.3.0 at 55 decimal digits for arithmetic, square root and logarithm. Monotonicity of $H$, $K$ and $K'$ supplies endpoint enclosures in their scalar arguments; the latter two follow directly from their positive power series or integral formulas. Entropy endpoint values are handled separately. Domain violations and nonfinite values cause failure.

Every scalar condition starts from its complete declared interval. A box is accepted only when the exact binary-rational lower endpoint of its interval enclosure is nonnegative. Otherwise it is replaced by its two closed rational halves. At the depth limit an unproved box fails the certificate; it is never discarded as probably true. Completion with an empty pending stack proves complete coverage by accepted leaves. A report records per-strip coverage, maximum depths, exact lower margins, and the SHA-256 of the deterministic leaf stream. The report binds both program and rational witness files. Decimal displays are not used in any acceptance decision.

All 100 strips pass. The axis, outer and lower conditions use respectively 4834, 3470 and 4677 accepted leaves; their largest depths are 7, 8 and 8. Their minimum saved rational margins are approximately $3.82537\cdot10^{-7}$, $1.20801\cdot10^{-6}$ and $1.08780\cdot10^{-6}$. The analytic tail margin exceeds $0.05403949$. These decimals summarize exact saved lower bounds rather than define the certificate.

A second certificate uses $a=1/100$ on $p\in[11/100,111/1000]$; a replay at 80 digits also passes. These are additional checks with the same backend, not a second independent arithmetic implementation. The proof and code also admit separate inspection and rerun. None of these computations is a Lean proof or external peer review.

## 18.4. Connection to the earlier regime

The exact earlier boundary in Section 7 can be written


$$
v(c)=(1-c)K(c),\qquad j(c)=\frac{1-v(c)}{2-v(c)}.
$$


Under the integral representation of $K$, the derivative of $(1-c)/(1-cx^2)$ with respect to $c$ is $(x^2-1)/(1-cx^2)^2<0$ except at a zero-measure endpoint. Thus $v$ decreases strictly in $c$, $j$ increases strictly in $c$, and $j(p)$ decreases as $p$ increases. In contrast $3p$ increases. A separate directed check at the left endpoint gives


$$
j(1081/10000)-3243/10000>0.0004026852064334390>0.\tag{18.5}
$$


The rational lower endpoint supporting (18.5), with its exact input and source hash, is saved in the overlap report. Hence every smaller $p>0$ lies in the already established $q\le j(p)$ region. Its union with (18.1), together with the elementary $p=0$ endpoint, proves Theorem 9 through $p=111/1000$.

For illustration only, the scalar optimizing squared radii at $p=.109,.110,.111$ are approximately $.7591860142,.7317041216,.7009904999$, and the private information in bits is approximately $.0328470890,.0284775149,.0243308359$. These decimal examples are not inputs to the proof.

## 18.5. What the certificate does not prove

The sufficient quadratic sandwich is not asserted to hold everywhere. An earlier two-dimensional numerical optimizer missed an outer boundary constraint and suggested feasibility at $.112$ and $.113$. That suggestion was withdrawn: the exact one-dimensional diagnostic reduction gives negative sufficient-condition margins there. Failure of this sufficient criterion is not a counterexample to the physical equatorial-code value formula. All such diagnostics and corrections are retained separately from the proof certificate.

The lower interval and the existential terminal interval of Section 14 have not been shown to meet. This is a limitation of these sufficient methods, not an unresolved value-formula gap: Section 22 proves (2.15) and the full original slice. The computable width of the neighborhood carrying the complete support characterization remains undetermined.

# 19. Contribution boundaries and relation to prior work

The channel, equatorial private-code construction, and the curve $q_c$ as a coherent-information threshold originate with [1]. The curve alone is not a new contribution. The axis/equator coherent-information extrema in [8] are prior results; we do not claim the equatorial minimum or the easy $q\le j(p)$ reduction as new. Optimizing a difference between coherent information at an ensemble mean and its support average is a different problem from optimizing coherent information at one state.

After those ingredients are subtracted, the cumulative proofs establish the complementary relative-entropy converse and its strictness, all fixed-latitude ensemble optima, global and sharp critical deficit estimates, exact codes near the threshold, the universal axial-mean reduction, and an effectively certified extension of the original slice. Sections 20--22 add the one-sided nonlinear relative-entropy comparison, the unrestricted all-parameter value formula, the sharp all-ensemble information curve, and its sharp global quadratic consequence. The strict radial-tilt geometry in Section 15 excludes every nonaxial global optimum; the signed-measure cumulative bounds in Section 21 provide the additional nonlinear converse. Ordinary Caratheodory compression, supporting contacts, convex envelopes, Jensen--Steffensen inequalities, scalar duality, and directed interval subdivision are standard methods. The entropy ratio proof in Section 16 supplies a stronger curvature property, but latitude concavity alone is not the unrestricted converse.

The private/coherent separation in [2] gives sufficient perturbative conditions, not the present unrestricted scalar envelope. The ordinary dephrasure relative-entropy coefficient $1-q$ in [3] is a different object from the receiver-minus-complement contraction difference. The flagged-channel comparisons in [6] are methodological antecedents; the inspected propositions do not state our all-ensemble critical coefficient or axial optimizer result. The complementary example in [4] and two-way assisted formula in [7] address different operational quantities.

Full text of [5], previously unavailable in the historical source comparison, has now been inspected. Proposition 2.3 treats a general two-state relative-entropy ratio through interpolation and BKM comparison. Definition 3.7 and Equation (40) specialize the reference to the fixed-point projection E(rho), with related applications in Corollary 3.8 and Section 4.2. The inspected statements do not give the nonlinear receiver-minus-complement comparison with an independent reference, or the unrestricted dephrasure ensemble optimum. Its BKM/resolvent methods remain relevant antecedents. This is a bounded theorem-level comparison, not a global non-containment, novelty or priority certification. The prior access failure is preserved in the historical record rather than silently rewritten.

The exact fixed-parameter formula (1.5), the axial-envelope comparison (2.15), the finite-information bound (9.1), and the stronger information-curve bound (9.2) are proved in Section 22. Complete classification of all optimizing ensembles outside the local regime in Section 14, additivity, tensorization, and regularized unassisted capacities are not established. At $c=0$ the optimum is zero; at $c=1$ it is $\max\{1-2q,0\}$, with a linear boundary law. No uniform quadratic critical statement at those degenerate endpoints is asserted. The manuscript has not received external peer review or Lean certification.

## 19.1. Biased pinching and the independent-reference difference

Use nats and $F(t)=\ln2-h(\sqrt t)$ in this comparison. Beigi--Mehrabi [9, Section 6.2, Proposition 30, equations (150)--(154)] prove a nonlinear relative-entropy inequality for biased pinching, where the reference is the pinching of the input state itself. Their result already yields the same curve $\Phi_c(y)=F(cF^{-1}(y))$ in the self-diagonal-reference subcase $u=z$ of Theorem 10. To see the direct reduction, apply their proposition to the equal classical-flag state


$$
\widehat\rho=\tfrac12\rho\otimes|0\rangle\langle0|+\tfrac12X\rho X\otimes|1\rangle\langle1|.
$$


Its total $Z$ bias is zero, its input pinching deficit is $h(u)-h(R)$, and its deficit after dephasing is $h(u)-h(\sqrt{u^2+c(R^2-u^2)})$. Proposition 30 therefore gives


$$
h(u)-h(\sqrt{u^2+c(R^2-u^2)})\le\Phi_c(h(u)-h(R)).
$$


When $u=z$, the complementary outputs of $\rho$ and $\sigma_z$ coincide, so this is exactly the corresponding subcase of Theorem 10. The nonlinear curve and that subcase are therefore credited to this existing result, not claimed separately as new.

For the independent axial reference with $z\le u$, write $\Gamma_c=D_{\sqrt c}^{\,c}$ and, for $u<1$, set


$$
\delta=D(\rho\Vert\sigma_u),\quad a=D(\sigma_u\Vert\sigma_z),\quad
j=D(D_{\sqrt c}\rho\Vert\sigma_u),\quad
b_c=D(\Gamma_c\sigma_u\Vert\Gamma_c\sigma_z).
$$


The diagonal-reference decomposition gives $I=\delta+a$ and $J_c=j+a-b_c$. The direct flagged application above controls $j\le\Phi_c(\delta)$, whereas Theorem 10 requires $j+a-b_c\le\Phi_c(\delta+a)$. That extra reference-mismatch term is not removed by the stated proposition or by the ordinary data-processing bound $0\le a-b_c\le a$. Likewise, a pointwise bound on a function does not in general yield a comparison of its tangents by differentiation. The specific signed $F$-mixture and cumulative control in Sections 20--21 address this additional one-sided Bregman difference. Combined with the axial-mean theorem and the standard support-weight contact equation, they give the full unrestricted private-information value in Section 22.

Jensen--Steffensen inequalities for signed measures are classical; [10] discusses their cumulative constraints and piecewise-linear proofs. The self-contained argument in Section 21.2 is included to fix the exact scope needed here, not as a new general Jensen principle. The comparison above identifies the direct overlap and the remaining mathematical term; it does not assert that no indirect deduction using additional constructions could be found in or from [9]. No first-in-kind claim about nonlinear quantum strong data-processing inequalities is made.

# 20. A probability mixture for the pure-pole relative contrast

Throughout Sections 20--22, logarithms are natural unless bits are explicitly specified. The scalar $F$ in these sections equals $\ln2$ times the bit-valued scalar $F$ used in Section 5. The channel parameter remains $d=1-c$; the distinct symbol $d_z=1-z^2$ below is local to this section. Put


$$
h(r)=-\frac{1+r}{2}\log\frac{1+r}{2}
      -\frac{1-r}{2}\log\frac{1-r}{2},\quad
F(t)=\ln2-h(\sqrt t),\quad
K(t)=\frac{\operatorname{atanh}\sqrt t}{\sqrt t}.
$$


Then
$F(t)=\sum_{n\ge1}f_nt^n$, where
$f_n=1/[2n(2n-1)]$, and $F'=K/2$.
The map $F:[0,1]\to[0,\ln2]$ is continuous and strictly increasing.

## 20.1. Exact statement

For $0\le z<1$, set


$$
I_z=\log\frac2{1+z},\quad d_z=1-z^2,
\quad B=z^2+d_z c,
$$



$$
V_z(c)=I_z-h(\sqrt B)+(1-c)(1-z)zK(B),
\qquad 0\le c<1.
\tag{20.1}
$$


The value at $c=1$ is its continuous extension $V_z(1)=I_z$.
Define


$$
W_z(x)=\frac{(1-z)^2(1+z-zx)}{(1-z^2+z^2x)^{3/2}},\quad 0\le x\le1,
$$


and the measure


$$
\eta_z=(1-z)^2\delta_1+
x^{-1/2}[-W_z'(x)]\,\mathbf1_{(0,1)}(x)\,dx.
\tag{20.2}
$$


**Lemma 20.1 (pure-pole probability mixture).** The measure $\eta_z$ is a probability measure on $[0,1]$,
and for every $0\le c\le1$,


$$
V_z(c)=\int_{[0,1]}F(cx)\,d\eta_z(x).
\tag{20.3}
$$


Consequently


$$
V_z(c)\le F\bigl(cF^{-1}(I_z)\bigr).
\tag{20.4}
$$


For $0< c<1$ and $0< z<1$, inequality (20.4) is strict. At $z=0$
or $c\in\{0,1\}$, it is equality. At $z=1$, define
$V_1(c)=I_1=0$; inequality (20.4) then extends by continuity.

## 20.2. Matrix-log derivation

Let $\pi_+=(1+z)/2$, $\pi_-=(1-z)/2$, $\varrho=\pi_+\pi_-$. Take unit vectors
$e_+,e_-$ with squared overlap $c$, and
$\sigma=\pi_+|e_+\rangle\langle e_+|+\pi_-|e_-\rangle\langle e_-|$.
Choosing $e_+=(1,0)$ and $e_-=(\sqrt c,\sqrt{1-c})$ gives


$$
\langle e_+|(\sigma+tI)^{-1}|e_+\rangle
=\frac{t+\pi_-(1-c)}{(t+\pi_+)(t+\pi_-)-\varrho c}.
$$


At $c=0$, $D(|e_+\rangle\langle e_+|\Vert\sigma)=-\log \pi_+=I_z$.
The resolvent formula for the matrix logarithm therefore yields


$$
V_z(c)=\int_0^\infty
\frac{c\pi_-t}{(t+\pi_+)((t+\pi_+)(t+\pi_-)-\varrho c)}\,dt.
\tag{20.5}
$$


The same expression results from direct two-eigenvalue evaluation:


$$
D(|e_+\rangle\langle e_+|\Vert\sigma)
=h(\sqrt B)-(1-c)(1-z)zK(B)=I_z-V_z(c).
$$


For $c<1$, expanding the positive geometric series in (20.5) gives


$$
V_z(c)=\sum_{n\ge1}a_n(z)c^n,
\quad
a_n(z)=\pi_- \varrho^{n-1}\int_0^\infty
\frac{t\,dt}{(t+\pi_+)^{n+1}(t+\pi_-)^n}>0.
\tag{20.6}
$$


Tonelli applies to this nonnegative expansion. This is an independent
check of the coefficient formula in the next section.

## 20.3. Derivation of the W coefficients

Write $L=z(1-z)$. From (20.1),


$$
V_z(c)=I_z-\ln2+F(z^2+d_z c)+L(1-c)K(z^2+d_z c).
\tag{20.7}
$$


The constant term is zero, since
$I_z=h(z)+(1-z)h'(z)=h(z)-z(1-z)K(z^2)$.
Using $K(t)=\int_0^1(1-tu^2)^{-1}\,du$ and $F'=K/2$,
the coefficient of $c^n$, for $n\ge1$, is


$$
a_n=d_z^{n-1}\int_0^1
\frac{u^{2n-2}}{(1-z^2u^2)^n}
\left[\frac{d_z}{2n}-L+\frac{L d_z u^2}{1-z^2u^2}\right]du.
\tag{20.8}
$$


Use the substitution


$$
x=\frac{d_z u^2}{1-z^2u^2},\quad
C=d_z+z^2x,\quad
u^2=x/C,\quad du=\frac{d_z\,dx}{2\sqrt x\,C^{3/2}}.
$$


It gives


$$
a_n=\frac12\int_0^1\frac{x^{n-3/2}}{\sqrt C}
\left[\frac{d_z}{2n}-L(1-x)\right]dx.
\tag{20.9}
$$


Integration of the derivative of
$x^{n-1/2}(1-x)/\sqrt C$, whose boundary values both vanish, gives


$$
\int_0^1\frac{x^{n-3/2}}{\sqrt C}\,2nL(1-x)\,dx
=\int_0^1\frac{x^{n-3/2}}{\sqrt C}
\left[L(1+x)+\frac{Lz^2x(1-x)}C\right]dx.
$$


The numerator identity


$$
[d_z-L(1+x)]C-Lz^2x(1-x)
=(1-z)^2(1+z-zx)
$$


therefore proves


$$
\frac{a_n}{f_n}
=\left(n-\frac12\right)\int_0^1x^{n-3/2}W_z(x)\,dx.
\tag{20.10}
$$


One further integration by parts yields


$$
\frac{a_n}{f_n}=W_z(1)+\int_0^1x^{n-1/2}[-W_z'(x)]\,dx
=\int x^n\,d\eta_z(x).
\tag{20.11}
$$


There is no contribution at zero because $n\ge1$ and $W_z(0)$
is finite for every fixed $z<1$.

## 20.4. Positivity and exact total mass

Direct differentiation gives


$$
-W_z'(x)=
\frac{(1-z)^2z[2+3z+z^2-z^2x]}
{2(1-z^2+z^2x)^{5/2}}\ge0.
\tag{20.12}
$$


It is strictly positive on $(0,1)$ if $0< z<1$.
Also $W_z(1)=(1-z)^2$.
For $z>0$, substitute $x=y^2$ in the density integral. The two
elementary integrals needed are


$$
\int_0^1\frac{dy}{(d_z+z^2y^2)^{5/2}}=
\frac{3-z^2}{3d_z^2},\qquad
\int_0^1\frac{y^2\,dy}{(d_z+z^2y^2)^{5/2}}=
\frac1{3d_z}.
$$


They follow by differentiating respectively
$y(3d_z+2z^2y^2)/[3d_z^2(d_z+z^2y^2)^{3/2}]$
and $y^3/[3d_z(d_z+z^2y^2)^{3/2}]$.
Thus


$$
\int_0^1x^{-1/2}[-W_z'(x)]dx
=(1-z)^2z\left[
\frac{(2+3z+z^2)(3-z^2)}{3d_z^2}-\frac{z^2}{3d_z}
\right]=z(2-z).
$$


The last equality uses
$(2+3z+z^2)(3-z^2)-z^2d_z=3(1+z)^2(2-z)$.
Consequently $\eta_z([0,1])=(1-z)^2+z(2-z)=1$.
At $z=0$, (20.2) is directly $\delta_1$.

Equations (20.6), (20.11), and the nonnegative power series for $F$ now
prove (20.3) for $0\le c<1$. Monotone convergence proves the identity
at $c=1$; alternatively use $0\le F(cx)\le\ln2$.

## 20.5. Jensen step and equality

For fixed $0< c<1$, put
$\Phi_c(u)=F(cF^{-1}(u))$, $0\le u\le\ln2$.
It is continuous at both endpoints. On the open interval, writing
$t=F^{-1}(u)$,


$$
\Phi_c'(u)=c\frac{K(ct)}{K(t)}.
$$


The function $X(t)=K'(t)/K(t)$ is positive and strictly increasing:
under the probability density proportional to $(1-ts^2)^{-1}$,
$X'=2\mathbb E Z^2-(\mathbb EZ)^2>0$, where
$Z=s^2/(1-ts^2)$. Therefore


$$
\frac d{dt}\log\frac{K(ct)}{K(t)}=cX(ct)-X(t)<0.
$$


This proves strict concavity of $\Phi_c$ on the closed interval.
Using (20.3) at both $c$ and one,


$$
V_z(c)=\mathbb E_{\eta_z}\Phi_c(F(X))
\le\Phi_c(\mathbb E_{\eta_z}F(X))
=\Phi_c(V_z(1))=F(cF^{-1}(I_z)).
$$


For $z>0$, the measure has a strictly positive density on $(0,1)$,
so $F(X)$ is not almost surely constant and Jensen is strict.

The positive-mixture representation in this section is used below for a pure pole. For mixed inputs the representation is signed; Section 21 proves the cumulative bounds needed to retain the concave Jensen inequality.

# 21. One-sided nonlinear complementary relative-entropy contraction

## 21.1. Statement of the one-sided inequality

All relative entropies in this section use nats. Let


$$
h(r)=h_2((1+r)/2)\ln2,\quad
F(t)=\ln2-h(\sqrt t),\quad
K(t)=\operatorname{atanh}(\sqrt t)/\sqrt t.
$$


For $0\le c\le1$, write $D_{\sqrt c}$ for qubit dephasing and
$D_{\sqrt c}^{\,c}$ for the complementary channel, as in the manuscript.
Let $\sigma_z$ have Bloch vector $(0,0,z)$, with $0\le z<1$.
Let $\rho$ have Bloch vector $(v_1,v_2,u)$, with


$$
z\le u\le1,\qquad R^2=v_1^2+v_2^2+u^2\le1.
\tag{21.1}
$$


Put


$$
I=D(\rho\Vert\sigma_z),\qquad
J_c=D(D_{\sqrt c}\rho\Vert D_{\sqrt c}\sigma_z)
-D(D_{\sqrt c}^{\,c}\rho\Vert D_{\sqrt c}^{\,c}\sigma_z).
$$


**Theorem 10.** Then $0\le I\le\ln2$, and


$$
\boxed{J_c\le F\bigl(cF^{-1}(I)\bigr).}
\tag{21.2}
$$


The input $\rho$ may be mixed. The condition $u\ge z$ is part of
the theorem, not an omitted assumption. It is sufficient for the
unrestricted private-information optimization because at least one
positive-weight support state lies at or above an axial ensemble mean.

## 21.2. A signed-measure Jensen lemma

Let $\nu$ be a finite signed Borel measure on $[0,L]$, with
$\nu([0,L])=1$, and suppose


$$
0\le C(t):=\nu([0,t])\le1\quad(0\le t< L).
\tag{21.3}
$$


Its mean $M=\int y\,d\nu(y)$ lies in $[0,L]$. For every continuous
concave $\phi$ on $[0,L]$,


$$
\int\phi(y)\,d\nu(y)\le\phi(M).
\tag{21.4}
$$


This is a version of the classical Jensen--Steffensen inequality; see [10] for the signed-measure framework and cumulative conditions. Here
is a direct proof, so no external theorem of unstated scope is needed.
Signed-measure integration by parts gives


$$
M=L-\int_0^LC(t)dt,
\quad
\int(y-s)_+\,d\nu(y)=L-s-\int_s^LC(t)dt.
$$


The second expression is nonnegative because $C\le1$; subtracting
$M-s$ leaves $\int_0^sC(t)dt\ge0$. Hence


$$
\int(y-s)_+\,d\nu(y)\ge(M-s)_+.
$$


Every convex piecewise-linear function is affine plus a nonnegative
linear combination of such hinges. This proves Jensen's inequality for
that class. Uniform piecewise-linear approximation, and finiteness of
the total variation of $\nu$, extend it to every continuous convex
function. Apply this to $-\phi$ to obtain (21.4).

Any continuous strictly increasing change of variable preserves (21.3). In
particular the pushforward under $F$ of a signed measure on $[0,1]$
with (21.3) satisfies the same condition on $[0,\ln2]$.

## 21.3. The pure-ensemble measures and their exact cumulative functions

For $0\le v<1$, set


$$
U_v(c)=h(v)-h\bigl(\sqrt{v^2+(1-v^2)c}\bigr).
$$


There is a probability measure $\mu_v$ such that


$$
U_v(c)=\int F(cx)\,d\mu_v(x),
\tag{21.5}
$$


with atom $1-v^2$ at one and density


$$
\frac{v^2(1-v^2)}{2\sqrt x(1-v^2+v^2x)^{3/2}},\qquad 0< x<1.
\tag{21.6}
$$


Its cumulative function on $[0,1)$ is


$$
P_v(x)=\frac{v^2\sqrt x}{\sqrt{1-v^2+v^2x}}.
\tag{21.7}
$$


Indeed integrating the density after $x=y^2$ gives (21.7); the limiting
continuous mass at one is $v^2$, so the total mass is one. To verify
(21.5) directly, expand
$F(v^2+(1-v^2)c)-F(v^2)$ in powers of $c$, use
$F'=K/2$ and the integral formula for $K$, and substitute
$x=(1-v^2)s^2/(1-v^2s^2)$. The coefficient divided by
$f_n=1/[2n(2n-1)]$ is


$$
\left(n-\frac12\right)\int_0^1x^{n-3/2}
\frac{1-v^2}{\sqrt{1-v^2+v^2x}}\,dx.
$$


One integration by parts gives precisely the $n$-th moment of (21.6)
plus the atom. The nonnegative series and monotone convergence cover
$c=1$. At $v=0$, the measure is $\delta_1$.

Let $\eta_z$ be the probability measure proved in
Section 20. It represents the pure-pole relative
contrast


$$
V_z(c)=\log\frac2{1+z}
-h\bigl(\sqrt{z^2+(1-z^2)c}\bigr)
+(1-c)(1-z)zK(z^2+(1-z^2)c).
$$


Its cumulative function on $[0,1)$ is


$$
E_z(x)=\frac{z\sqrt x\{2-z-z^2+z^2x\}}
{(1-z^2+z^2x)^{3/2}}.
\tag{21.8}
$$


This follows by integrating its already proved density, or by
differentiating (21.8) and matching the value at zero. In particular
$E_z(1-)=z(2-z)$, leaving atom $(1-z)^2$ at one.

For $z\le u\le1$, define


$$
\theta=\frac{u-z}{1-z},\qquad
\omega_{z,u}=(1-\theta)\mu_z+\theta\eta_z.
\tag{21.9}
$$


It is a probability measure. Its cumulative function is the tangent
of $v\mapsto P_v(x)$ at $v=z$, evaluated at $u$:


$$
M_{z,u}(x)=P_z(x)+(u-z)\partial_zP_z(x).
\tag{21.10}
$$


To check (21.10), use
$E_z(x)-P_z(x)=(1-z)\partial_zP_z(x)$, an elementary identity.
For fixed $0< x<1$, put $\beta=1-x$. Exact derivatives are


$$
\partial_vP_v(x)=
\frac{\sqrt x\,v(2-\beta v^2)}{(1-\beta v^2)^{3/2}},\quad
\partial_v^2P_v(x)=
\frac{\sqrt x(2+\beta v^2)}{(1-\beta v^2)^{5/2}}>0.
\tag{21.11}
$$


Consequently


$$
0\le M_{z,u}(x)\le P_u(x)\le1
\qquad(0\le x<1,\ z\le u<1).
\tag{21.12}
$$


The first inequality uses $u-z\ge0$, the second is the tangent
inequality for the convex function (21.11), and the third follows from
(21.7) or from its probabilistic interpretation.

## 21.4. Exact signed mixture for a mixed state

First suppose $u<1$, and set


$$
\lambda=\frac{R^2-u^2}{1-u^2}\in[0,1].
$$


Let $S_\lambda(x)=\lambda x$ and define the finite signed measure


$$
\nu=\omega_{z,u}-\mu_u+(S_\lambda)_*\mu_u.
\tag{21.13}
$$


Its total mass is one and its total variation is at most three.
We claim the exact identity


$$
J_c=\int F(cx)\,d\nu(x),\qquad I=\int F(x)\,d\nu(x).
\tag{21.14}
$$


Here is a direct entropy verification including all signs. Let
$B_z=z^2+(1-z^2)c$, $B_u=u^2+(1-u^2)c$, and
$A=u^2+c(R^2-u^2)$. Since the reference is diagonal,


$$
I=h(z)-h(R)-(u-z)\operatorname{atanh}z,
\tag{21.15}
$$



$$
J_c=h(z)-h(\sqrt A)-(u-z)\operatorname{atanh}z
-h(\sqrt{B_z})+h(\sqrt{B_u})
+(1-c)z(u-z)K(B_z).
\tag{21.16}
$$


For a pure state with the same latitude $u$, the terms
$-h(\sqrt A)+h(\sqrt{B_u})$ cancel. The remaining expression is
affine in $u$, and is exactly
$(1-\theta)U_z(c)+\theta V_z(c)$. Replacing the pure state by the
mixed state subtracts


$$
h(\sqrt A)-h(\sqrt{B_u})=U_u(c)-U_u(\lambda c).
$$


Equations (21.5), (21.9), and this identity give the first part of (21.14).
At $c=1$, the complementary channel is constant and dephasing is
the identity, so $J_1=I$, proving the second part. This also follows
directly from (21.15)--(21.16): for fixed $z<1$,
$(1-c)K(z^2+(1-z^2)c)\to0$, since $K(t)$ has only logarithmic
growth as $t\uparrow1$. All entropy terms are continuous. No
derivative with respect to $c$ at the rank-degenerate endpoint is
required. Since $u\ge z\ge0$, (21.15) implies
$I\le h(z)\le\ln2$; nonnegativity follows from relative entropy.

## 21.5. The cumulative bounds and Jensen--Steffensen

For $0<\lambda\le1$ and $0\le x<\lambda$, the cumulative
function of (21.13) is


$$
C_\nu(x)=M_{z,u}(x)-P_u(x)+P_u(x/\lambda).
$$


The function $P_u$ is increasing, and $x/\lambda\ge x$, so (21.12)
gives


$$
0\le C_\nu(x)\le P_u(x/\lambda)\le1.
$$


For $\lambda\le x<1$, the pushed measure has full cumulative
mass one (including its atom at $\lambda$), so


$$
C_\nu(x)=1+M_{z,u}(x)-P_u(x)\in[0,1].
$$


If $\lambda=0$, this latter formula applies throughout
$[0,1)$, including the atom at zero. Thus (21.3) holds in every case.

For $0< c<1$, the function
$\Phi_c(y)=F(cF^{-1}(y))$ is continuous and strictly concave on
$[0,\ln2]$, as proved in Section 20 by the strict increase
of $K'/K$. Apply the signed-measure lemma after pushing $\nu$
forward by $F$. Using (21.14),


$$
J_c=\int\Phi_c(F(x))\,d\nu(x)
\le\Phi_c\left(\int F(x)\,d\nu(x)\right)=\Phi_c(I).
$$


This is (21.2). If $u=1$, the state is necessarily the pure pole;
the positive-measure theorem in Section 20 applies directly.
The endpoints $c=0,1$ follow directly from the channels or by
continuity. No positivity of the signed measure (21.13) is asserted or
needed; its cumulative bounds are the essential point.

# 22. Exact unrestricted value and sharp information bounds

## 22.1. The value formula and its optimizing radius

**Theorem 11.** For every $0\le p\le1/2$ and $0\le q\le1$, set $c=(1-2p)^2$ and $q_c=c/(1+c)$. Then


$$
\boxed{P^{(1)}(\mathcal N_{p,q})
=\frac1{\ln2}\max_{0\le t\le1}
\bigl\{(1-q)F(ct)-qF(t)\bigr\}=P_{\rm eq}.}
\tag{22.1}
$$


For $0< c<1$ and $0< q< q_c$, the maximizing squared radius $t_*$ is the unique solution in $(0,1)$ of


$$
qK(t_*)=(1-q)cK(ct_*).\tag{22.2}
$$


The attaining ensemble consists of the equally weighted Bloch vectors $(\sqrt{t_*},0,0)$ and $(-\sqrt{t_*},0,0)$. The uniqueness in (22.2) concerns the scalar radius. It is not a claim that every optimal ensemble consists of these two labels.

## 22.2. A support contact gives the unrestricted converse

First assume $0< c<1$ and $0< q< q_c$. Put $k=q/(1-q)$, so $0< k< c$, and use the normalized natural-log coherent information


$$
\widetilde f_k(v)=h\bigl(\sqrt{c(v_1^2+v_2^2)+v_3^2}\bigr)
-h\bigl(\sqrt{c+(1-c)v_3^2}\bigr)-k h(|v|).
\tag{22.3}
$$


Thus $(\ln2)f_q=(1-q)\widetilde f_k$. Compact attainment in Section 15.1 and Corollary 15.5 give a globally maximizing finite ensemble whose mean is $(0,0,z)$. Its maximum normalized Jensen gap $P_*$ is positive. A pure mean would force every positive-weight input to equal that mean, with gap zero, so $|z|<1$. Simultaneously reflecting all latitudes leaves the objective unchanged; hence assume $0\le z<1$.

Delete zero-weight labels. The function $\widetilde f_k$ is differentiable at the interior mean $\bar v$. Varying the weights of two existing labels by $w_i+\epsilon,w_j-\epsilon$ is feasible for both signs of sufficiently small $\epsilon$. The derivative of the globally maximal gap must vanish, giving


$$
\nabla\widetilde f_k(\bar v)\cdot(v_i-v_j)
-\widetilde f_k(v_i)+\widetilde f_k(v_j)=0.
\tag{22.4}
$$


Consequently $\widetilde f_k(v_i)-\nabla\widetilde f_k(\bar v)\cdot v_i$ is constant over all positive-weight labels. Averaging that constant shows, for every such label,


$$
\begin{aligned}
P_*&=\widetilde f_k(\bar v)-\widetilde f_k(v_i)
+\nabla\widetilde f_k(\bar v)\cdot(v_i-\bar v)\\
&=J_c(\rho_i\Vert\sigma_z)-kD(\rho_i\Vert\sigma_z),
\end{aligned}
\tag{22.5}
$$


where $\sigma_z=\rho_{\bar v}$ and $J_c$ is the receiver-minus-complement relative-entropy contrast of Section 21. The last equality is the entropy Bregman identity; it also follows directly by substituting (21.15)--(21.16) into the derivatives of (22.3). No derivative at a possibly pure support state is needed.

At least one positive-weight support state has latitude $u_i\ge z$, since the weighted latitude mean is $z$. Theorem 10 applies to that state and gives $I_i=D(\rho_i\Vert\sigma_z)\in[0,\ln2]$ and


$$
P_*\le F(cF^{-1}(I_i))-kI_i
\le\max_{0\le t\le1}\{F(ct)-kF(t)\}.
\tag{22.6}
$$


Conversely, the equally weighted antipodal equatorial pair of squared radius $t$ has mean zero and normalized gap $F(ct)-kF(t)$. It attains the right-hand side at a maximizing $t$. Multiplication by $(1-q)/\ln2$ proves (22.1) in the nondegenerate positive region. Section 5 proves the unique stationary equation (22.2); equivalently, strict concavity of $\Phi_c(y)=F(cF^{-1}(y))$ makes $\Phi_c(y)-ky$ have a unique interior maximum when $0< k< c$.

This proof needs the existence of one support state at or above the axial mean. It does not assume positivity of the signed measure in Section 21, a classification of the scalar convex-envelope contact sets, or a single change of sign of the latitude-minimum curvature.

## 22.3. Zero region and all parameter endpoints

For $0< c<1$ and $q\ge q_c$, Theorem 1 gives $P^{(1)}=0$. The right-hand side of (22.1) also vanishes: convexity of $F$ and $F(0)=0$ imply $F(ct)\le cF(t)$, so


$$
(1-q)F(ct)-qF(t)\le\bigl((1-q)c-q\bigr)F(t)\le0,
\tag{22.7}
$$


while $t=0$ gives zero. This includes $q=q_c$. For $0< c<1$, strict convexity makes $t=0$ the unique maximizing radius at and above the threshold.

At $q=0$, the formula follows by a uniform limit from positive $q$. In the bit-valued notation (1.3), $|g(v)|\le1$ and $0\le H(|v|)\le1$, whence


$$
\sup_{|v|\le1}|f_q(v)-f_0(v)|\le2q.
\tag{22.8}
$$


For every finite ensemble, its two Jensen-gap terms therefore change by at most $4q$ in total. Taking suprema preserves this bound. The scalar objective in (22.1) likewise converges uniformly in $t$, so both sides have the same limit as $q\downarrow0$. The maximum at $q=0$ occurs at $t=1$ for $c>0$, and


$$
P^{(1)}(\mathcal N_{p,0})=\frac{F(c)}{\ln2}=1-H(\sqrt c)=1-h_2(p).\tag{22.9}
$$


At $c=0$, one has $g\equiv0$ and $f_q=-qH$, so every ensemble gap is $-q\chi(\mathcal E)\le0$ and the optimum is zero. The scalar expression gives the same answer. At $c=1$, one has $f_q=(1-2q)H$, so


$$
P^{(1)}(\mathcal N_{0,q})=\max\{1-2q,0\}.\tag{22.10}
$$


Indeed $0\le\chi(\mathcal E)\le1$, the upper value one is attainable by an orthogonal pure pair, and zero is attainable by identical inputs. This agrees with (22.1), whose scalar objective is $(1-2q)F(t)/\ln2$. Finally, at $q=1$, the channel has $f_1=-H$ for every $c$, and its optimum is zero; again (22.1) agrees.

For clarity, the scalar maximizing radii at the degenerate endpoints are as follows. When $c=0,q=0$ every $t\in[0,1]$ maximizes; when $c=0,q>0$ only $t=0$ does. When $c=1$, the maximizing $t$ is $1$ for $q<1/2$, arbitrary for $q=1/2$, and $0$ for $q>1/2$. These are statements about the scalar formula, not a classification of all attaining quantum ensembles.

## 22.4. Evaluation of the axial convex-envelope gap

For $0< c<1$ and $0< q< q_c$, Theorem 7 gives the exact scalar representation (2.13). Theorem 11 gives its value as $a_q(0)-m_q(0)$. Thus, for every $z\in[-1,1]$,


$$
a_q(z)-\operatorname{co}m_q(z)\le a_q(0)-m_q(0).\tag{22.11}
$$


At $z=0$, the left-hand side is at least $a_q(0)-m_q(0)$ because $\operatorname{co}m_q\le m_q$, so equality holds there. In particular, $\operatorname{co}m_q(0)=m_q(0)$. This proves (2.15) without an additional description of the convex envelope away from zero. On the valid original slice $0\le p\le1/3$, $q=3p$, it establishes the proposed equatorial code at every point; the value is zero at and beyond the threshold $p_*$ of Section 12.3.

## 22.5. The sharp all-ensemble information curve

**Corollary 12.** Fix $0\le c\le1$ and a finite qubit ensemble $\mathcal E$. In this subsection all Holevo quantities use nats. Define


$$
I=\chi(\mathcal E),\qquad
J_c(\mathcal E)=\chi(D_{\sqrt c}\mathcal E)-\chi(D_{\sqrt c}^{\,c}\mathcal E).
\tag{22.12}
$$


Then $0\le I\le\ln2$ and


$$
\boxed{J_c(\mathcal E)\le\Phi_c(I):=F(cF^{-1}(I)).}\tag{22.13}
$$


For every $I\in[0,\ln2]$, equality is attained by the equal antipodal equatorial ensemble of squared radius $F^{-1}(I)$.

**Proof.** First take $0< c<1$ and $0< I<\ln2$. Set $t=F^{-1}(I)$ and


$$
k=\Phi_c'(I)=\frac{cK(ct)}{K(t)}\in(0,c),\qquad q=\frac{k}{1+k}.\tag{22.14}
$$


Theorem 11 holds for every $q$, so it applies to this choice, which is permitted to depend on the information $I$ of the fixed ensemble. Its upper bound for that ensemble is


$$
J_c(\mathcal E)-kI
\le\max_{0\le y\le\ln2}\{\Phi_c(y)-ky\}
=\Phi_c(I)-kI.
\tag{22.15}
$$


The last equality is the supporting-line property of the differentiable strictly concave function $\Phi_c$, proved in Section 20.5. Cancellation yields (22.13). There is no assumption of (22.13) in the proof of Theorem 11: that proof uses only the one-sided single-state inequality of Section 21 and the support contact equation.

If $I=0$, all positive-weight inputs are identical, so $J_c=0$. If $I=\ln2$, apply Theorem 11 with $k\downarrow0$, keeping the ensemble fixed. The right-hand maximum in (22.15) tends to $\Phi_c(\ln2)=F(c)$, since the perturbation $-ky$ is uniformly bounded in absolute value by $k\ln2$. The left side tends to $J_c$, proving the endpoint without an approximation of the ensemble. At $c=0$, $J_c=0$; at $c=1$, $J_c=I$. These are exactly the endpoint values of $\Phi_c$.

For the equatorial pair of squared radius $t$, input Holevo information is $F(t)$, receiver Holevo information is $F(ct)$, and the two complementary outputs coincide. Thus $J_c=F(ct)$, proving attainability at every information value. Converting nats to bits yields precisely (9.2). $\square$

## 22.6. The sharp global quadratic deficit

**Corollary 13.** For every finite ensemble and every $0\le c\le1$, using nats as in (22.12),


$$
\boxed{cI-J_c(\mathcal E)\ge\frac{c(1-c)}3 I^2.}\tag{22.16}
$$


For $0< c<1$ the coefficient is optimal. In bits this is (9.1).

**Proof.** We first establish a scalar estimate. For $0< t<1$ put $x=\operatorname{atanh}\sqrt t$. Direct substitution gives


$$
K'(t)\ge\frac13K(t)^3
\quad\Longleftrightarrow\quad
\frac12\sinh(2x)-x\ge\frac23x^3.\tag{22.17}
$$


The latter follows from the nonnegative power series for $\sinh(2x)$, with equality in the limiting case $x=0$ and strict inequality for $x>0$. Now define


$$
\gamma(y)=y-\frac12F^{-1}(y),\qquad 0\le y\le\ln2.
$$


For $0< y<\ln2$ and $t=F^{-1}(y)$, $F'=K/2$ gives


$$
\gamma'(y)=1-\frac1{K(t)},\qquad
\gamma''(y)=\frac{2K'(t)}{K(t)^3}\ge\frac23.
\tag{22.18}
$$


Since $\gamma(0)=\gamma'(0)=0$, integration yields $\gamma(y)\ge y^2/3$ for $y<\ln2$, and continuity gives the endpoint. Equivalently,


$$
F(t)-\frac t2\ge\frac13F(t)^2\qquad(0\le t\le1).\tag{22.19}
$$


The positive power series $F(t)=\sum_{n\ge1}f_nt^n$, with $f_n=1/[2n(2n-1)]$, also gives


$$
\begin{aligned}
cF(t)-F(ct)
&=\sum_{n\ge2}f_n(c-c^n)t^n\\
&\ge c(1-c)\sum_{n\ge2}f_nt^n
=c(1-c)\bigl(F(t)-t/2\bigr)\\
&\ge\frac{c(1-c)}3 F(t)^2.
\end{aligned}
\tag{22.20}
$$


Here $c-c^n=c(1-c)(1+c+\cdots+c^{n-2})\ge c(1-c)$, including $c=0,1$ by direct evaluation; the series is convergent at $t=1$. Apply Corollary 12 with $t=F^{-1}(I)$ to obtain (22.16).

For the equatorial pair with $t\downarrow0$, $I=F(t)=t/2+O(t^2)$ and $cI-J_c=cF(t)-F(ct)=c(1-c)t^2/12+O(t^3)$. Therefore


$$
\frac{cI-J_c}{I^2}\longrightarrow\frac{c(1-c)}3,\tag{22.21}
$$


so no larger coefficient holds for all ensembles. Because $I_{\rm nats}=(\ln2)\chi_{\rm bits}$ and $(cI-J_c)_{\rm nats}=(\ln2)\Delta_{\rm bits}$, the bit-valued bound is $\Delta\ge c(1-c)(\ln2)\chi^2/3$, exactly (9.1). $\square$

The global sharp coefficient strengthens Theorem U, whose proof and boundary estimates are retained in Section 10. The critical and rigidity results of Sections 11--14 additionally describe the geometry and scales of optimizing families. The arguments in this section establish neither tensorization nor a regularized capacity formula, and they do not classify every maximizing ensemble away from the local regime of Section 14.

# Appendix A. Independent rational matrix proof of the convexity remainder

The following proof uses **natural-log entropy throughout**: replace $g$ by $g_{\rm n}=(\ln2)g$, and $f_q$ by $f_{q,\rm n}=(\ln2)f_q$. The matrices are entropy Hessians in nats. Multiplication by the positive factor $\ln2$ has no effect on convexity. Write $k=K$ as defined in Section 5.

### A.2 Entropy Hessian and its resolvent representation

Define for `0≤a<1`


$$
k(a)=\frac{\operatorname{atanh}\sqrt a}{\sqrt a},\qquad k(0)=1.
$$


Then


$$
k(a)=\int_0^1\frac{dt}{1-t^2a},\qquad
k'(a)=\int_0^1\frac{t^2\,dt}{(1-t^2a)^2},
\tag{A.2.1}
$$


and `2a k'(a)=1/(1−a)−k(a)`, continuously interpreted at `a=0`.

For a positive semidefinite real matrix `D`, put `a=vᵀDv<1`. Direct differentiation gives


$$
-D_v^2h(\sqrt{v^TDv})
=k(a)D+2k'(a)(Dv)(Dv)^T.
\tag{A.2.2}
$$


Let `M(v)` denote (A.2.2) for `D=I`, let `M_c(v)` denote it for `D=diag(c,c,1)`, and let


$$
M_0(v)=\operatorname{diag}\left(0,0,\frac1{1-z^2}\right).
$$


These symbols are Hessian matrices already pulled back to the original `v` coordinates. In particular, `M_c` is not the isotropic metric evaluated at a scaled vector without its Jacobian factors.

### A.3 Main matrix interpolation lemma

**Lemma.** For `0≤c≤1` and `|v|<1`,


$$
L_c(v):=cM(v)+(1-c)M_0(v)-M_c(v)\succeq0.
\tag{A.3.1}
$$


Equivalently,


$$
v\longmapsto h(\sqrt{c(x^2+y^2)+z^2})
-c h(|v|)-(1-c)h(|z|)
$$


is **convex**. This is a Hessian statement, stronger than the pointwise scalar Jensen inequality. Note the sign: convexity gives the ensemble inequality


$$
\chi(D_s\mathcal E)\le c\chi(\mathcal E)+(1-c)\chi(D_0\mathcal E).
$$


#### Proof by an explicit positive-semidefinite resolvent remainder

By rotational symmetry in the xy-plane, it is enough to take `v=(x,0,z)`; x may be taken nonnegative. Reflection handles either sign of z.

Use (A.2.1) to express `L_c` as an integral from 0 to 1. At a fixed integration variable `t`, set `ell=t²` and


$$
R=1-\ell z^2>0,\qquad
u=\frac{\ell x^2}{R}\in[0,1),\qquad
w=\frac{\ell z^2}{R}\ge0,
$$



$$
P=1-u>0,\qquad Q=1-cu>0,\qquad
C=P+Q=2-(1+c)u.
$$


Let `N_t` be the integrand of `L_c`. The y direction decouples and


$$
(N_t)_{yy}=\frac{c(1-c)u}{RPQ}\ge0.
\tag{A.3.2}
$$


For the xz block define


$$
J=3-(1+c)u-cu^2
=2(1-c)+(1-u)(1+2c+cu)>0
\tag{A.3.3}
$$


when `0< c<1`. A direct rational simplification gives


$$
(N_t)_{xx}=\frac{c(1-c)uJ}{RP^2Q^2},
\tag{A.3.4}
$$



$$
(N_t)_{xz}
=\frac{2c(1-c)uC}{RP^2Q^2}\frac{\ell xz}{R},
\tag{A.3.5}
$$


and


$$
(N_t)_{zz}
=\frac{c(1-c)u^2\{PQ+2w(PQ+C)\}}{RP^2Q^2}.
\tag{A.3.6}
$$


The determinant simplifies to


$$
\det N_t|_{xz}
=\frac{c^2(1-c)^2u^3}{R^2P^3Q^3}
\left[J+2w(1-cu^2)\right]\ge0.
\tag{A.3.7}
$$


All factors on the right are nonnegative and all denominators positive. For `0< c<1` and `u>0`, the xx entry is strictly positive, so the nonnegative determinant certifies that the xz block is positive semidefinite. If `u=0`, the block is zero by (A.3.4)–(A.3.6). At `c=0` or `c=1`, `L_c=0` directly from its definition.

For explicit verification, the raw xz entries before simplification are


$$
R(N_t)_{xx}=c\left[\frac1P-\frac1Q
+2u\left(\frac1{P^2}-\frac c{Q^2}\right)\right],
$$



$$
R(N_t)_{xz}=2c\frac{\ell xz}{R}
\left(\frac1{P^2}-\frac1{Q^2}\right),
$$



$$
R(N_t)_{zz}=\frac cP-\frac1Q+(1-c)
+2w\left(\frac c{P^2}-\frac1{Q^2}+(1-c)\right).
$$


Equation (A.3.7) follows, for example, from the polynomial identity


$$
J(PQ+C)-2C^2=PQ(1-cu^2).
$$


Integrating positive semidefinite matrices proves (A.3.1). Differentiation under the integral is valid on every compact subset of the open Bloch ball because all denominators remain uniformly positive. $\square$

**Scope of the integral decomposition.** One must not instead assert that the full remainder involving the environment entropy is positive semidefinite at each point of its original atanh integral. That stronger pointwise assertion is false. The above decomposition first separates the environment contribution and uses the `M_0` interpolation term; this reorganization is essential.

### A.4 Exact positive environment remainder

For `0< c<1`, let


$$
E_c(z)=-\frac{d^2}{dz^2}h(\sqrt{c+(1-c)z^2}).
$$


Writing `d=1−c` and `B=c+dz²`, (A.2.2) gives


$$
E_c(z)=d\,k(B)+2d^2z^2 k'(B).
$$


The identity after (A.2.1) now yields the exact formula


$$
E_c(z)-\frac d{1-z^2}
=\frac{cd}{B}\bigl(k(B)-1\bigr)\ge0.
\tag{A.4.1}
$$


Indeed,


$$
E_c(z)=\frac{cd}{B}k(B)
+\frac{d z^2}{B(1-z^2)},
$$


and subtracting `d/(1−z²)` gives (A.4.1). Positivity follows immediately from `k(B)≥1`, itself clear from (A.2.1).

Let `M_env=E_c(z)e_z e_zᵀ`. Combining (A.3.1) with (A.4.1),


$$
cM-M_c+M_{\rm env}
=L_c+\frac{cd}{B}\bigl(k(B)-1\bigr)e_z e_z^T\succeq0.
\tag{A.4.2}
$$


Since `−D²g_n=M_c−M_env`, (A.4.2) is precisely


$$
-D^2g_{\rm n}\preceq c(-D^2h(r)).
\tag{A.4.3}
$$



# References and source boundaries

[1] F. Leditzky, D. Leung and G. Smith, *Dephrasure Channel and Superadditivity of Coherent Information*, Physical Review Letters **121**, 160501 (2018). DOI: [10.1103/PhysRevLett.121.160501](https://doi.org/10.1103/PhysRevLett.121.160501). Expanded primary manuscript: [arXiv:1806.08327v3](https://arxiv.org/abs/1806.08327v3), dated 6 December 2018. Relevant locations: Sections III–VII; Appendices C, D, F and G. The coherent-information phase diagram, equatorial mixed-state private code, and conjecture on the $q=3p$ slice are prior work. The code is Equation (16) in arXiv v3 and Equation (19) in the inspected accepted manuscript; equation numbers are version-specific.

[2] Z. Wu, Z. Ma and J. Fullwood, *Small perturbations of coherent information*, Physical Review A **113**, 012431 (2026), published 21 January 2026. DOI: [10.1103/nclh-7gdf](https://doi.org/10.1103/nclh-7gdf). Primary manuscript: [arXiv:2507.16920v2](https://arxiv.org/abs/2507.16920v2), revised 28 December 2025. Sections V–VI develop perturbative private/coherent comparisons, not a globally proved optimum for all dephrasure ensembles.

[3] C. Hirche, C. Rouzé and D. Stilck França, *On contraction coefficients, partial orders and approximation of capacities for quantum channels*, Quantum **6**, 862 (2022). DOI: [10.22331/q-2022-11-28-862](https://doi.org/10.22331/q-2022-11-28-862). Sections 2.1, 3.1 and 3.3 distinguish channel preorders, reference systems and contraction coefficients. Equation (3.58) gives the ordinary dephrasure relative-entropy coefficient $1-q$, which is distinct from the complementary difference in (2.1); Section 8.1 does not provide that difference inequality.

[4] N. LaRacuente and G. Smith, *Information Fragility or Robustness Under Quantum Channels*, Communications in Mathematical Physics **407**, article 237 (2026). DOI: [10.1007/s00220-026-05754-7](https://doi.org/10.1007/s00220-026-05754-7). Section 4.2, Example 4.4 concerns a complementary-dephrasure phenomenon and does not identify the original channel's one-use optimum.

[5] L. Gao and L. Zhao, *Tight Entropy Contraction of Generalized Quantum Depolarization*, [arXiv:2608.19685](https://arxiv.org/abs/2608.19685), 20 August 2026. The 24-page primary full text and HTML were retrieved for the source comparison. Inspected locations: Proposition 2.3, Definition 3.7 and Equation (40), Corollary 3.8, and Section 4.2. Fixed-point-projection entropy contraction and generalized depolarization are distinguished from the operational optimizer here. BKM comparison methods are credited; no worldwide non-containment claim is made.


[6] P. Belzig, L. Gao, G. Smith and P. Wu, *Reverse-Type Data Processing Inequality*, Communications in Mathematical Physics **406**, 295 (2025). DOI: [10.1007/s00220-025-05474-4](https://doi.org/10.1007/s00220-025-05474-4). Primary full preprint: [arXiv:2411.19890v3](https://arxiv.org/html/2411.19890v3). Sections 5.2 and 6.1 provide dephasing relative expansion and flagged channel-comparison results. These are methodological antecedents; the inspected propositions do not state the all-ensemble critical coefficient proved here.

[7] S. Pirandola, R. Laurenza and L. Banchi, *Conditional channel simulation*, Annals of Physics **400**, 289–302 (2019). DOI: [10.1016/j.aop.2018.11.014](https://doi.org/10.1016/j.aop.2018.11.014). Primary preprint: [arXiv:1807.00784v2](https://arxiv.org/abs/1807.00784v2). In that explicitly identified version, Section III.C, Equations (37)–(41), determines the two-way assisted capacities of dephrasure. In our notation, $Q_2=P_2=K=(1-q)[1-h_2(p)]$; the paper interchanges the names of the erasure and dephasing parameters. This result does not determine the unassisted one-use ensemble optimum considered here.

[8] V. Siddhu and R. B. Griffiths, *Positivity and nonadditivity of quantum capacities using generalized erasure channels*, IEEE Transactions on Information Theory **67**(7), 4533–4545 (2021). DOI: [10.1109/TIT.2021.3080819](https://doi.org/10.1109/TIT.2021.3080819). Primary full manuscript: [arXiv:2003.00583v2](https://arxiv.org/abs/2003.00583v2), revised 6 October 2021 to match the published version; [primary PDF](https://arxiv.org/pdf/2003.00583). Section V-B, printed page 8, proves the dephrasure coherent-information maximum on the axis and global minimum on the equator by fixed-radius latitude convexity. This prior minimum is used with attribution in Sections 7 and 14.5.

[9] S. Beigi and H. Mehrabi, *From Qubit Tensorization to Gaussian Optimizers in Bosonic Systems*, [arXiv:2610.28902v1](https://arxiv.org/html/2610.28902v1). Section 6.2, Proposition 30 and equations (150)--(154) give the biased-pinching inequality compared in Section 19.1. The direct classical-flag implication for the self-diagonal-reference subcase and the associated $\Phi_c$ curve are credited explicitly.

[10] C. P. Niculescu and M. M. Stănescu, *The Steffensen--Popoviciu measures in the context of quasiconvex functions*, Journal of Mathematical Inequalities **11**(2), 469--483 (2017). DOI: [10.7153/jmi-11-39](https://doi.org/10.7153/jmi-11-39). [Primary full text](https://files.ele-math.com/articles/jmi-11-39.pdf), Lemma 1, Corollary 2 and Theorem 1. This is a source for the classical signed-measure Jensen framework, cumulative constraints, and piecewise-linear argument; these general tools are not novelty claims of the present manuscript.

The source comparison is bounded by retrievable primary material as of 29 November 2026. No worldwide novelty or priority certification is implied. General entropy identities, Bregman differentiation, convexity composition and scalar calculus are standard methods; their rederivation is not itself a novelty claim.
