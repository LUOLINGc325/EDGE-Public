# Exact robust tuning and constant-initialization witnesses for delayed gradients

## Complete research manuscript

**Model:** fixed integer delay, constant scalar stepsize, and arbitrary time-varying symmetric positive definite quadratic curvature with a common minimizer.  
**Verification status:** complete written proofs and finite algebraic/numerical diagnostics; no Lean formalization is asserted.

## Abstract

We solve the constant-stepsize minimax problem for $x_{t+n}=x_{t+n-1}-B_t x_t$, where $n\ge2$ and each symmetric matrix independently satisfies $c(1-\delta)I\preceq B_t\preceq c(1+\delta)I$, with $c>0$ and $0\le\delta<1$. In every fixed dimension at least two, the exact arbitrary-history rate is the largest modulus in the polynomial disk $|z^n-z^{n-1}+c|\le c\delta$. For every positive spread, the unique optimal rate and coefficient are
\[
q_n^2=\frac{(n-1)^2+y^2}{n^2+y^2},\qquad
c_n^{\mathrm{opt}}=\frac{q_n^{n-1}}{\sqrt{n^2+y^2}\sqrt{1-\delta^2}},
\]
where the unique $y>0$ solves $n\arctan(y/n)-(n-1)\arctan(y/(n-1))=\arcsin\delta$. The proof supplies a disk supported by the entire root circle, establishes root containment, and excludes every other positive center. A single dimensionless curve describes the large-delay optimal rate and coefficient with explicit relative errors uniform over all $0\le\delta<1$, including uncertainty that approaches an endpoint jointly with the delay.

For any prescribed nonzero constant initial history, a single horizon-independent rotating sequence achieves the exact rate with the all-time lower bound $\|Y_t\|\ge R_n(c,\delta)^t\|Y_0\|/(2en)$. The prefactor remains nonzero through vanishing uncertainty and nominal multiple roots. An adjoint divided-difference identity extends this noncancellation mechanism to every fixed consistent linear-memory recurrence whose uncertain matrix acts on the oldest state. We retain the explicit one-delay quadratic certificates, the distinct exact scalar stability frontier, the periodic planar instability example, and the fixed-delay small-spread $2/3$-power asymptotics. Stability ovals, small-gain reductions, rotating worst-case trajectories, and generic transient analysis are established antecedents. Our claims concern the exact robust synthesis, uniform asymptotic control, and constant-history attainability in this specified switching model; they do not assert optimality among arbitrary algorithms or for one fixed nonlinear objective.

## Reading guide

Sections 1–8 give the explicit one-delay analysis and dimension distinction. Section 10 locates the results against robustness, root optimization, delayed synthesis, and transient literature. Section 11 proves the arbitrary-delay disk equality and local singular tuning law. Sections 12–14 solve the all-parameter design and uniform large-delay limits. Sections 15–17 give the quantitative constant-history witnesses, preserve scalar asymptotic attainability, and derive the general consistent-memory identity. Appendix A supplies the finite-truncation upper-bound argument.

The one-delay sections use the state $X_t=(x_t,x_{t-1})$; the general-delay sections use the chronological state $Y_t=(x_t,\ldots,x_{t+n-1})$. Their Euclidean norms are unaffected by reordering. The integer $n$ denotes the degree (delay plus one) from Section 11 onward; the product length in Definition 1.1 is a separate local index. Symbols $s_n,c_n$ refer to nominal optima, while $q_n,c_n^{\mathrm{opt}}$ refer to robust optima.

## 1. Model, quantifiers, and contribution boundary

Throughout, $0<\mu\le L<\infty$, $\alpha>0$, and $d$ is a positive integer. The functions
$$
f_t(x)=\tfrac12x^\top H_tx,\qquad \mu I_d\preceq H_t=H_t^\top\preceq LI_d
\tag{1.1}
$$
share the unique minimizer zero. There is no variation budget, commutativity assumption, or requirement that the matrices be Hessians of one fixed objective. We study
$$
x_{t+1}=x_t-\alpha H_tx_{t-1},\qquad t=0,1,\ldots,
\tag{1.2}
$$
for arbitrary $x_{-1},x_0\in\mathbb R^d$. This is a robust linear switching model for delayed gradients on changing quadratic objectives. It does not, by itself, settle delayed gradient descent on one fixed nonlinear objective: such an objective couples Hessians at different points through additional consistency conditions.

Write
$$
a=\alpha\mu,\quad b=\alpha L,\quad
c=\frac{a+b}{2},\quad r=\frac{b-a}{2},\quad
\delta=\frac rc=\frac{L-\mu}{L+\mu}\in[0,1).
\tag{1.3}
$$
Thus $0< a\le b$, $0\le r< c$. For $B=\alpha H$, define
$$
M(B)=\begin{bmatrix}I_d&-B\\ I_d&0\end{bmatrix},\qquad
\mathcal M_d(c,r)=\{M(B):B=B^\top,\ (c-r)I_d\preceq B\preceq(c+r)I_d\}.
\tag{1.4}
$$
The augmented state is $X_t=(x_t,x_{t-1})$, so $X_{t+1}=M(B_t)X_t$.

**Definition 1.1 (worst asymptotic rate).** Put
$$
\Gamma_n=\sup_{M_0,\ldots,M_{n-1}\in\mathcal M_d(c,r)}
\|M_{n-1}\cdots M_0\|_2,\qquad
\widehat\rho_d(c,r)=\lim_{n\to\infty}\Gamma_n^{1/n}.
\tag{1.5}
$$
The limit exists by submultiplicativity; this is the joint spectral radius. Uniform exponential stability means that some $C<\infty$, $q<1$ satisfy $\Gamma_n\le Cq^n$ for every $n$. An exact asymptotic rate alone does not generally imply a bound $C\widehat\rho_d^{\,n}$.

The one-delay contribution is an explicit exact solution of this particular block companion family, including its dimension dependence and its optimal constant stepsize. Established IQC and control arguments are relevant prior art [R1–R3]. More directly, symmetric robustness, time-varying stability radii, and exact control-based optimization design already have substantial theories [R7–R9]. The switched optimization and parameter-varying optimization literature also overlaps in subject matter [R4–R5]. Section 10 gives the distinction without treating an unsuccessful search for an identical formula as proof of novelty.

## 2. Exact planar realization and exact joint spectral radius

Let
$$
p(z)=z^2-z+c,\qquad
\Omega(c,r)=\{z\in\mathbb C:|p(z)|\le r\},\qquad
Q(c,r)=\max_{z\in\Omega(c,r)}|z|.
\tag{2.1}
$$
The set is compact and nonempty: it contains the roots of $p$, and a polynomial of positive degree is unbounded at infinity. Since the two roots sum to one, $Q(c,r)\ge1/2$.

**Theorem 2.1 (exact joint spectral radius).** For every fixed $d\ge2$,
$$
\widehat\rho_d(c,r)=Q(c,r).
\tag{2.2}
$$
For every $\gamma>Q(c,r)$, a constant $C_\gamma<\infty$ bounds all products by $C_\gamma\gamma^n$. Except when $r=0,c=1/4$, there is also an explicit positive definite $2\times2$ matrix $P$, given in Section 3, such that
$$
M(B)^\top(P\otimes I_d)M(B)\preceq Q(c,r)^2(P\otimes I_d)
\tag{2.3}
$$
for every admissible $B$. Consequently, away from that exceptional point, a uniform Euclidean bound with exponent exactly $Q(c,r)$ follows by equivalence of norms.

The upper bound in fact holds in every dimension. Equality is asserted for $d\ge2$; Section 7 shows why the restriction is substantive.

**Lemma 2.2 (symmetric planar realization).** Every nonzero $z=q e^{i\theta}\in\Omega(c,r)$ is realized by an admissible two-dimensional sequence with $\|X_t\|_2=q^t\|X_0\|_2$.

*Proof.* Let $R_\theta$ denote the planar rotation through $\theta$, set $w=z-z^2$, and put
$$
B_*=
\begin{bmatrix}
\operatorname{Re}w&\operatorname{Im}w\\
\operatorname{Im}w&2c-\operatorname{Re}w
\end{bmatrix}.
\tag{2.4}
$$
Its eigenvalues are $c\pm|w-c|=c\pm|p(z)|$, hence belong to $[c-r,c+r]$. Define, for $t\ge0$,
$$
B_t=R_\theta^{\,t-1}B_*R_\theta^{-(t-1)},\qquad
x_t=q^tR_\theta^te_1\quad(t\ge-1).
\tag{2.5}
$$
The first column of $B_*$ is
$$
B_*e_1=(qR_\theta-q^2R_\theta^2)e_1.
$$
It follows directly that $B_tx_{t-1}=x_t-x_{t+1}$. Moreover,
$\|X_t\|_2^2=q^{2t}(1+q^{-2})$, which proves the claimed norm identity. For $d>2$, embed this construction in a two-dimensional invariant subspace and use $cI$ on its orthogonal complement. $\square$

**Corollary 2.3 (isospectral extremal switching suffices).** If $r>0$, the rate in Theorem 2.1 is attained by rotations of a single planar matrix with eigenvalues exactly $c-r,c+r$.

*Proof.* At a point of maximum modulus in $\Omega(c,r)$, one has $|p(z)|=r$: otherwise continuity permits a small radial increase in modulus while retaining $|p(z)|< r$. Apply Lemma 2.2. $\square$

The remaining upper bound is proved algebraically in Section 3. An independent standard small-gain proof, with the finite-truncation step stated explicitly, appears in Appendix A.

**Proposition 2.4 (initial-history boundary).** The lower-bound construction above uses
$$
x_0=e_1,\qquad x_{-1}=q^{-1}R_\theta^{-1}e_1.
\tag{2.6}
$$
It therefore establishes sharpness for arbitrary two-state histories. It makes no claim that the same extremizer satisfies the restricted initialization $x_{-1}=x_0$. All upper bounds remain valid under that restricted initialization, because it is a subset of the histories considered here. Exact worst rates under additional initialization restrictions require a separate argument, which is supplied for constant histories in Sections 15–16. That later argument does not identify the particular geometric initial vectors in (2.6) with a constant history.

## 3. Closed radial formula and explicit extremal quadratic forms

**Lemma 3.1 (angular minimization).** For $q>0$, with $u=\cos\theta$,
$$
|p(qe^{i\theta})|^2
=4cq^2u^2-2q(q^2+c)u+(q^2-c)^2+q^2.
\tag{3.1}
$$
The unconstrained minimizer is $u_*=(q^2+c)/(4cq)>0$. If $u_*\le1$, the minimum is
$$
\left(1-\frac1{4c}\right)(q^2-c)^2;
\tag{3.2}
$$
otherwise the minimum is $(q^2-q+c)^2$, attained at $\theta=0$.

*Proof.* Expand the squared modulus, use $\cos(2\theta)=2u^2-1$, and minimize the resulting convex quadratic on $[-1,1]$. $\square$

For $c\le1/4$, the outer boundary lies beyond the larger positive root of $p$, and the minimum in Lemma 3.1 is attained at $\theta=0$. For $c>1/4$, write $k=\sqrt{1-1/(4c)}$. On the relevant outer range $q\ge\sqrt c$, the minimizing angle is interior until
$$
q_+=2c+\sqrt{4c^2-c}=\frac1{2(1-k)}.
\tag{3.3}
$$
Beyond this value, it is zero. The radial minimum is increasing on both pieces of this outer range. At their junction, the boundary value satisfies $r/c=2k^2/(1-k)$.

**Theorem 3.2 (two-branch radius).** Define
$$
v=\frac{\sqrt{\delta^2+8\delta}-\delta}{4},\qquad
c_0=\frac1{4(1-v^2)}.
\tag{3.4}
$$
Then $0\le v<1/2$, $1/4\le c_0<1/3$, and
$$
Q(c,\delta c)=
\begin{cases}
\displaystyle\frac{1+\sqrt{1-4(1-\delta)c}}2,
&0< c\le c_0,\\[6pt]
\displaystyle\sqrt{c+\frac{\delta c}{\sqrt{1-1/(4c)}}},
&c>c_0.
\end{cases}
\tag{3.5}
$$
The two expressions agree at $c_0$. When $\delta=0$, this reduces to the usual real-root branch for $c\le1/4$ and $\sqrt c$ for $c>1/4$.

*Proof.* On a real outer boundary the equation is $q^2-q+c=r$, giving the first expression. On an interior-angle outer boundary, (3.2) gives $q^2=c+r/k$. The branch condition is determined by $r/c=2k^2/(1-k)$. Its unique solution $k=v$ is (3.4). Since $k$ increases with $c$, the real branch occurs for $c\le c_0$, while the interior-angle branch occurs above it. Lemma 3.1 and the monotonicity on the outer range exclude any further larger-radius component. $\square$

We now give exact upper certificates without a frequency-domain argument.

**Lemma 3.3 (real-branch certificate).** Suppose the first branch in (3.5) applies and $Q>1/2$. Put $a=c-r=Q(1-Q)$, and define
$$
P_{\rm real}=
\begin{bmatrix}1&-1/2\\-1/2&1/2-a\end{bmatrix}.
\tag{3.6}
$$
Then $P_{\rm real}\succ0$, and for every $h\in[c-r,c+r]$,
$$
Q^2P_{\rm real}-M(h)^\top P_{\rm real}M(h)\succeq0,
\quad M(h)=\begin{bmatrix}1&-h\\1&0\end{bmatrix}.
\tag{3.7}
$$

*Proof.* The determinant of $P_{\rm real}$ is $1/4-a=(Q-1/2)^2>0$. If $T$ denotes the left side of (3.7), direct multiplication gives
$$
T_{11}=Q-\tfrac12,\qquad
\det T=\frac{h-a}{4}
\left[2Q(2Q-1)^2-(4Q-1)(h-a)\right].
\tag{3.8}
$$
The real-branch angular condition is
$$
c\le\frac{Q^2}{4Q-1}
\quad\Longleftrightarrow\quad
r\le\frac{Q(2Q-1)^2}{4Q-1}.
\tag{3.9}
$$
Indeed, the first inequality is exactly $u_*\ge1$ at the outer radius, and substitution of $c=a+r$ gives the equivalence. Since $0\le h-a\le2r$, (3.9) implies $\det T\ge0$. Together with $T_{11}>0$, this proves $T\succeq0$. $\square$

**Lemma 3.4 (interior-angle certificate).** Suppose the second branch in (3.5) applies. Set
$$
k=\sqrt{1-\frac1{4c}},\qquad
\lambda=c+\frac rk=Q^2,\qquad
P_{\rm int}=
\begin{bmatrix}1&-1/2\\-1/2&1/4+k^2\lambda\end{bmatrix}.
\tag{3.10}
$$
Then $P_{\rm int}\succ0$ and
$$
\lambda P_{\rm int}-M(h)^\top P_{\rm int}M(h)\succeq0
\quad\text{for all }h\in[c-r,c+r].
\tag{3.11}
$$

*Proof.* The determinant of $P_{\rm int}$ is $k^2\lambda>0$. For the residual $D$ in (3.11),
$$
D_{11}=\frac{\lambda-c}{4c},\qquad
D_{12}=\frac{h-\lambda}{2},\qquad
\det D=\frac{\lambda}{4c}\left[r^2-(h-c)^2\right].
\tag{3.12}
$$
If $r>0$, the first entry is positive and the determinant is nonnegative. If $r=0$, the only admissible value is $h=c=\lambda$, and direct substitution yields $D=0$. $\square$

*Completion of the upper bound in Theorem 2.1.* Diagonalize any symmetric $B$ by an orthogonal change of coordinates. Because the state weight has the form $P\otimes I_d$, inequality (2.3) reduces to the scalar residual inequalities in Lemma 3.3 or Lemma 3.4. These prove the required bound whenever $(c,r)\ne(1/4,0)$. At $(1/4,0)$, the family contains only $M((1/4)I_d)$; its scalar characteristic polynomial is $(z-1/2)^2$, so its spectral radius and joint spectral radius are $1/2$. A generalized eigenvector produces a term proportional to $n2^{-n}$, explaining why a uniform bound $C2^{-n}$ fails there. Lemma 2.2 gives the matching lower bound in every other case as well as at the exceptional point. $\square$

The certificates show that this family has an exact common quadratic rate despite its noncommuting members. This is a property of the present family, not a general assertion that common quadratic forms always recover a joint spectral radius.

## 4. Sharp uniform stability threshold

**Theorem 4.1 (matrix-valued switching threshold).** If $\delta=0$, put $c_*=1$. If $0<\delta<1$, let $c_*$ be the unique number in $(1/3,1)$ satisfying
$$
\delta=\frac{(1-c_*)\sqrt{4c_*-1}}{2c_*^{3/2}},
\tag{4.1}
$$
or equivalently
$$
4(1-\delta^2)c_*^3-9c_*^2+6c_*-1=0.
\tag{4.2}
$$
For every $d\ge2$, (1.2) is uniformly exponentially stable under all admissible switching precisely when
$$
0<\alpha<\alpha_*:=\frac{2c_*}{L+\mu}.
\tag{4.3}
$$
At equality an admissible trajectory does not decay; above it an admissible trajectory grows exponentially.

*Proof.* Evaluate Lemma 3.1 at $q=1$. For $0< c\le1/3$, the minimum modulus on the unit circle is $c$, which exceeds $r$. The nominal roots are inside the circle in this range. For $1/3< c<1$, that minimum is
$$
(1-c)\sqrt{1-\frac1{4c}}.
\tag{4.4}
$$
The normalized quantity in (4.1) decreases strictly from one to zero on $(1/3,1)$: its logarithmic derivative is
$$
\frac{3(1-3c)}{2c(1-c)(4c-1)}<0.
$$
This gives the unique crossing. The outer radial description in Section 3 identifies $Q<1$, $Q=1$, and $Q>1$ on the three respective sides. At $c\ge1$, the nominal roots themselves already have maximum modulus at least one. Theorem 2.1 and Lemma 2.2 finish the proof. $\square$

**Corollary 4.2 (strict loss relative to a fixed or scalar curvature).** If $\mu< L$, then $\alpha_*<1/L$. Indeed, at $\alpha=1/L$ one has $c=(1+\mu/L)/2<1$ and $r=1-c$, which strictly exceeds (4.4). Thus time-varying eigendirections introduce a robust stability loss even though every fixed admissible Hessian is stable at every $\alpha<1/L$.

## 5. Exact minimax constant stepsize

The optimization in this section ranges only over the constant scalar stepsize in recurrence (1.2). It is not a lower bound for arbitrary optimization algorithms, adaptive stepsizes, or algorithms with a different state structure.

**Theorem 5.1 (unique minimax tuning).** For $0<\delta<1$, let $t\in(0,1/2)$ be the unique root of
$$
2t^3+3\delta t^2-\delta=0
\quad\Longleftrightarrow\quad
\delta=\frac{2t^3}{1-3t^2}.
\tag{5.1}
$$
For $\delta=0$, set $t=0$. For every $d\ge2$, the unique constant stepsize minimizing $\widehat\rho_d$ is
$$
\alpha_{\rm opt}
=\frac1{2(L+\mu)(1-t^2)},\qquad
c_{\rm opt}=\frac1{4(1-t^2)},
\tag{5.2}
$$
and the minimum rate is
$$
\rho_{\rm opt}=\frac1{2\sqrt{1-3t^2}}.
\tag{5.3}
$$

*Proof.* For fixed $\delta$, the real branch in (3.5) decreases strictly with $c$. On the interior-angle branch, use $k=\sqrt{1-1/(4c)}$. The squared rate becomes
$$
F(k)=\frac{1+\delta/k}{4(1-k^2)},\qquad v< k<1.
\tag{5.4}
$$
Its derivative has the sign of
$$
g(k)=2k^3+3\delta k^2-\delta.
\tag{5.5}
$$
For $\delta>0$, $g$ is strictly increasing on $k>0$, with $g(0)<0$ and $g(1/2)=(1-\delta)/4>0$, proving uniqueness of $t\in(0,1/2)$.

The stationary point lies inside the correct branch. The branch junction obeys $\delta=2v^2/(1-v)$. For $0< t<1/2$,
$$
\frac{2t^3/(1-3t^2)}{2t^2/(1-t)}
=\frac{t(1-t)}{1-3t^2}<1,
$$
because $2t^2+t-1<0$. The function $2k^2/(1-k)$ increases on $(0,1)$, so $t>v$. Thus $F$ decreases up to $t$ and increases afterwards, and this stationary point is the global minimizer across both branches. Substitution of (5.1) into (5.4) gives $F(t)=1/[4(1-3t^2)]$. If $\delta=0$, the two nominal branches uniquely meet at $c=1/4$, giving (5.2)–(5.3) directly. $\square$

**Corollary 5.2 (algebraic statement interface).** The optimal squared rate $s=\rho_{\rm opt}^2$ is the unique number $s\in[1/4,1)$ satisfying
$$
(4s-1)^3=27\delta^2s.
\tag{5.6}
$$
In these terms,
$$
\alpha_{\rm opt}=\frac{6s}{(L+\mu)(8s+1)}.
\tag{5.7}
$$

*Proof.* From (5.3), $t^2=(4s-1)/(12s)$. Squaring (5.1) yields (5.6), and all quantities have the specified nonnegative signs, so no unwanted root is introduced. The function $(4s-1)^3/s$ increases strictly for $s>1/4$, because its derivative is $(4s-1)^2(8s+1)/s^2$. It ranges from zero to 27 as $s$ ranges from $1/4$ to one. Equation (5.7) follows by substitution into (5.2). $\square$

Equation (5.6), together with its interval and uniqueness condition, is a convenient algebraic target for a future formalization. It avoids making a cube-root formula part of the primary theorem interface.

## 6. Two singular regimes and the fixed-Hessian benchmark

**Corollary 6.1 (small-spread cusp).** As $\delta\downarrow0$,
$$
\rho_{\rm opt}
=\frac12+\frac{3}{4\,2^{2/3}}\delta^{2/3}
+O(\delta^{4/3}).
\tag{6.1}
$$

*Proof.* Let $u=(\delta/2)^{1/3}$. Equation (5.1) gives $t=u+O(u^3)$. Expanding $(1-3t^2)^{-1/2}/2$ yields (6.1). $\square$

The cusp describes how the optimized worst rate changes near an exactly known scalar curvature. It is a consequence of the present exact minimax calculation; no novelty claim is made for fractional-power sensitivity as a general control phenomenon.

**Corollary 6.2 (ill-conditioned regime).** Let $\varepsilon=\mu/L\downarrow0$. Then
$$
\rho_{\rm opt}=1-\frac23\varepsilon+O(\varepsilon^2),
\qquad
\alpha_{\rm opt}L=\frac23+O(\varepsilon).
\tag{6.2}
$$
Also $\alpha_*L\to2/3$.

*Proof.* One has $\delta=1-2\varepsilon+O(\varepsilon^2)$. The derivative of $2t^3/(1-3t^2)$ at $t=1/2$ is 18, so (5.1) gives $t=1/2-\varepsilon/9+O(\varepsilon^2)$. Equations (5.2)–(5.3) give the first two assertions. The threshold equation (4.1) gives $c_*\to1/3$, and (4.3) then gives the last assertion. No linear error estimate is asserted for this critical threshold limit. $\square$

**Proposition 6.3 (fixed-Hessian comparison).** If $H_t=H$ is fixed, then the worst asymptotic rate over symmetric $H$ with spectrum in $[\mu,L]$ is
$$
\max_{h\in[\alpha\mu,\alpha L]}\phi(h),\qquad
\phi(h)=
\begin{cases}
(1+\sqrt{1-4h})/2,&h\le1/4,\\
\sqrt h,&h\ge1/4.
\end{cases}
\tag{6.3}
$$
The optimal constant stepsize and corresponding worst rate are
$$
\alpha_{\rm fixed}=\frac{L}{(L+\mu)^2},
\qquad
\rho_{\rm fixed}=\frac{L}{L+\mu}.
\tag{6.4}
$$
All fixed admissible Hessians are stable if and only if $\alpha L<1$.

*Proof.* A single orthogonal diagonalization reduces the dynamics to scalar characteristic equations $z^2-z+h=0$. The function $\phi$ decreases on $(0,1/4]$ and increases on $[1/4,\infty)$. At the minimax balance, the slow low-curvature real root equals the high-curvature modulus: if their common value is $q$, then $q^2=\alpha L$ and $q^2-q+\alpha\mu=0$. Hence $q=\alpha(L+\mu)$, giving (6.4). At that stepsize, $\alpha\mu\le1/4\le\alpha L$, so the balance belongs to the required branches. Monotonicity on either side proves global optimality. The scalar root condition gives the stability statement. $\square$

These elementary fixed-Hessian calculations are included as a benchmark, not as a claimed research contribution. The exact switching result studies a strictly larger uncertainty class. In particular, its ill-conditioned optimal rate has leading contraction $2\mu/(3L)$, whereas the fixed-Hessian benchmark has leading contraction $\mu/L$.

**Corollary 6.4 (strict minimax switching penalty at every nonzero spread).** For every $0<\delta<1$,
$$
\rho_{\rm opt}>\rho_{\rm fixed}=\frac{1+\delta}{2}.
\tag{6.5}
$$

*Proof.* Put $s_{\rm fixed}=(1+\delta)^2/4$. The polynomial identity
$$
27(1+\delta)^2-4\delta(2+\delta)^3
=(1-\delta)(4\delta^3+28\delta^2+49\delta+27)>0
\tag{6.6}
$$
implies
$$
\frac{(4s_{\rm fixed}-1)^3}{s_{\rm fixed}}
=\frac{4\delta^3(2+\delta)^3}{(1+\delta)^2}
<27\delta^2.
$$
The strict monotonicity used in Corollary 5.2 therefore gives $s_{\rm fixed}< s=\rho_{\rm opt}^2$, proving (6.5). $\square$

## 7. Dimension one: an exact stability frontier and an explicit contraction

Let $d=1$, so the scalar coefficient $h_t=\alpha H_t$ lies in $[a,b]$. The following proof is independent of the planar disk formula.

**Theorem 7.1 (exact three-step hexagonal contraction).** Suppose $0< a\le b<1$. Define
$$
V(x,y)=\max\{|x|,|y|,|x-y|\},\qquad
\gamma=\max\{1-a,b\}<1.
\tag{7.1}
$$
Every $M(h)$, $h\in[a,b]$, is nonexpansive in this norm, and
$$
\sup_{h_0,h_1,h_2\in[a,b]}
\|M(h_2)M(h_1)M(h_0)\|_V=\gamma.
\tag{7.2}
$$
Consequently,
$$
V(X_n)\le\gamma^{\lfloor n/3\rfloor}V(X_0).
\tag{7.3}
$$

*Proof.* Since $x-hy=(1-h)x+h(x-y)$, the three defining coordinates after one step are bounded by $V(x,y)$ whenever $0\le h\le1$. For three steps,
$$
N=
\begin{bmatrix}
1-h_1-h_2&-h_0(1-h_2)\\
1-h_1&-h_0
\end{bmatrix}.
\tag{7.4}
$$
The unit ball of $V$ is the convex hull of
$\pm(1,0),\pm(0,1),\pm(1,1)$. It is enough to check the three positive vertices.

For $(1,0)$, the output is $(1-h_1-h_2,1-h_1)$; its coordinate difference is $-h_2$. Since $1-2b\ge-b$ and $1-2a\le1-a$, all three absolute values are at most $\gamma$. The second coordinate attains $1-a$ when $h_1=a$.

For $(0,1)$, the output is $(-h_0(1-h_2),-h_0)$, with difference $h_0h_2$. Its norm is at most $b$, and equals $b$ when $h_0=b$.

For $(1,1)$, write the output as
$$
\bigl((1-h_0)(1-h_2)-h_1,\ 1-h_1-h_0\bigr).
$$
The first coordinate lies between $-b$ and $(1-a)^2-a\le1-a$. The second lies between $1-2b\ge-b$ and $1-2a\le1-a$. Their difference is $-h_2(1-h_0)$, whose absolute value is at most $b$. This proves the upper bound in (7.2), and the attainments at the first two vertices prove equality. Grouping products into triples and using one-step nonexpansiveness proves (7.3). $\square$

**Corollary 7.2 (scalar stability classification).** With $0<\mu\le L$, arbitrary scalar switching is uniformly exponentially stable if and only if $0<\alpha L<1$.

*Proof.* Sufficiency is Theorem 7.1. If $\alpha L\ge1$, the constant coefficient $h_t=\alpha L$ has characteristic roots of modulus $\sqrt{\alpha L}\ge1$, so uniform exponential stability fails. $\square$

The exact quantity in (7.2) is a three-step induced norm. The bound $\widehat\rho_1\le\gamma^{1/3}$ is not asserted to be the exact scalar joint spectral radius.

**Proposition 7.3 (strict rate separation inside the stable region).** At $c=1/3,r=1/6$,
$$
\widehat\rho_1\le(5/12)^{1/4}
<\sqrt{2/3}=\widehat\rho_d\qquad(d\ge2).
\tag{7.5}
$$

*Proof.* Here $a=1/6,b=1/2$. Let
$$
P=\begin{bmatrix}1&-1/2\\-1/2&2/5\end{bmatrix}\succ0,\qquad \eta=5/12.
$$
For $N=M(h_1)M(h_0)$ at the four endpoint pairs, the residual $\eta P-N^\top PN$ has the following entries and determinant:

| $h_0$ | $h_1$ | first diagonal entry | off-diagonal entry | second diagonal entry | determinant |
|---|---|---|---|---|---|
| $1/6$ | $1/6$ | $7/45$ | $-7/45$ | $7/45$ | $0$ |
| $1/6$ | $1/2$ | $4/15$ | $-11/60$ | $7/45$ | $17/2160$ |
| $1/2$ | $1/6$ | $7/45$ | $-1/20$ | $1/15$ | $17/2160$ |
| $1/2$ | $1/2$ | $4/15$ | $-2/15$ | $1/15$ | $0$ |

Each residual is positive semidefinite. The matrix $N$ is affine in each of its two scalar parameters and is a convex combination of the four endpoint matrices. Convexity of the induced $P$-norm gives $\|N\|_P\le\sqrt\eta$ throughout the rectangle, hence $\widehat\rho_1\le\eta^{1/4}$. Theorem 3.2 gives $\widehat\rho_d=\sqrt{2/3}$. The strict comparison follows by taking fourth powers: $5/12<4/9$. $\square$

## 8. An explicit period-four divergence witness

**Proposition 8.1 (period-four planar counterexample).** Take $\alpha=1,\mu=1/10,L=9/10$. Every admissible scalar switching sequence contracts as in Theorem 7.1 with $\gamma=9/10$. In dimension two, there is a period-four admissible sequence with a trajectory growing by a factor $101/100$ per iteration.

*Proof.* Set $s=101/100$, let $R$ be rotation through $\pi/4$, and define
$$
B=
\begin{bmatrix}
s/\sqrt2&s/\sqrt2-s^2\\
s/\sqrt2-s^2&1-s/\sqrt2
\end{bmatrix},\qquad
H_t=R^{t-1}BR^{-(t-1)}.
\tag{8.1}
$$
Since $R^4=-I$, this sequence is period four. The eigenvalues of $B$ are $1/2\pm\eta$, where
$$
\eta^2=s^2+s^4+\frac14-\frac{s+2s^3}{\sqrt2}.
\tag{8.2}
$$
The rational inequality $\sqrt2>141/100$ gives
$$
\eta^2
< s^2+s^4+\frac14-\frac{141}{200}(s+2s^3)
=\frac{45603}{312500}
<\frac4{25}.
\tag{8.3}
$$
Therefore $1/10<1/2-\eta\le1/2+\eta<9/10$, and every $H_t$ satisfies the required bounds.

The first column of $B$ equals $(sR-s^2R^2)e_1$. Thus
$$
x_t=s^tR^te_1,\qquad t\ge-1,
\tag{8.4}
$$
obeys $x_{t+1}=x_t-H_tx_{t-1}$ exactly and grows geometrically. Its initial history is $x_{-1}=s^{-1}R^{-1}e_1,x_0=e_1$, as required by the arbitrary-history model. The scalar assertion follows from Theorem 7.1 with $a=1/10,b=9/10$. $\square$

This witness uses strictly interior eigenvalues and a short period. The endpoint-eigenvalue construction in Corollary 2.3 establishes exact asymptotic sharpness, but need not have a finite period for general parameters.

## 9. What has and has not been established

Sections 2–8 establish the exact joint spectral radius, exact matrix-valued stability threshold, and exact minimax constant stepsize for (1.2) under arbitrary pointwise symmetric spectral bounds. They give sharp dimension dependence of stability, a certified strict rate gap at an interior stable parameter point, and a concrete periodic instability example.

The constant-history restriction is resolved in Sections 15–16: the asymptotic rate is unchanged, and in dimension at least two a single admissible sequence gives an explicit all-time lower bound. The remaining exclusions are:
- Exact scalar joint spectral radii for every interval $[a,b]$; the scalar stability frontier is exact, while the general scalar rate bound in Section 7 is only an upper bound.
- A fixed nonlinear objective whose successive Hessians realize every arbitrary switching sequence.
- Time-varying delays, moving minimizers, stochastic gradients, or variation-budget constraints. Sections 11–14 treat every fixed integer delay, give the exact all-spread optimal tuning, and establish estimates uniform in the delay and spread.
- Optimality among algorithm families beyond the fixed-step recurrence (1.2).
- An exhaustive novelty certification or external peer-review judgment.

The two explicit quadratic forms organize the upper-bound argument: the main upper bound can be decomposed into scalar polynomial identities, $2\times2$ positive semidefiniteness, and orthogonal diagonalization. The rotating lower bound requires a concrete planar construction. The scalar frontier requires only a finite vertex argument and a constant-coefficient obstruction. These decompositions are explicit in the proofs; no formal proof code is supplied.

## 10. Prior work and bounded novelty claim

Qiu [R7] proves that small-gain robustness for symmetric LTI transfer matrices is already necessary against dynamic diagonal perturbations, while constant real symmetric perturbations can have a different robustness radius. The journal paper also discusses discrete-time, pole-location, nonlinear, and time-varying extensions. Its relevance therefore cannot be dismissed by calling it a result only about static uncertainty. Wirth [R8] places time-varying stability radii within maximal Lyapunov exponent and generalized spectral-radius theory and develops their computation. The general stability-radius perspective and losslessness questions under structured uncertainty predate the present calculation.

There is a direct reason for caution about the novelty of the small-gain reduction here. For a nonzero vector $v$, every target $w$ with $\|w\|\le r\|v\|$ can be written $Ev=w$ using a real symmetric $E$ with $\|E\|\le r$: for $w\ne0$, a symmetric orthogonal map sends $v/\|v\|$ to $w/\|w\|$ (a Householder reflection when the directions differ, and the identity otherwise), and scaling it by $\|w\|/\|v\|$ gives the required $E$; for $w=0$, take $E=0$. Thus the pointwise symmetric uncertainty class retains the one-vector freedom of a full operator ball. The construction and exact certificates in this manuscript must be evaluated as a specialization of established robustness theory, with added value sought in the solved tuning problem and dimension classification.

Lessard, Recht, and Packard [R1] develop IQC analysis for optimization algorithms, including sector constraints for time-varying objective functions with a common reference point. Their work is the closest established high-level framework for upper rate certificates in the present setting. Hu and Lessard [R2] explain small-gain control interpretations of first-order methods. Van Scoy and Lessard [R3] study exact IQC convergence rates and construct worst-case trajectories using orthogonal dynamics under their stated conditions. Accordingly, neither an IQC upper bound nor a rotating extremizer is presented here as a new general method.

Wu, Chen, Jovanović, and Georgiou [R9] connect gain-margin optimization and optimal first-order algorithms through robust control. Their quadratic analysis in Sections 3–4 uses a fixed Hessian; the online extension in Section 4.4 changes the linear term while retaining that Hessian. Section 6 also treats sector-bounded nonlinearities and rates achievable through the circle criterion, so the paper is broader than a fixed-quadratic discussion alone. Its exact design methodology is a strong comparator. The distinction pursued here is the exact rate and tuning of one prescribed stale-gradient recurrence under arbitrary time-varying symmetric curvature, including scalar versus planar separation; this manuscript claims no general improvement over the algorithms or optimum algorithm classes studied in [R9].

Miller, Jakob, Scherer, and Iannelli [R4] analyze switched optimization algorithms using IQCs and synthesis tools; the inspected preprint formulation keeps a fixed objective while switching aspects of the algorithm and communication structure. Jakob and Iannelli [R5] study parameter-varying objectives and algorithms through LPV and IQC methods. These are substantive neighboring approaches, but their generality does not by itself provide the explicit equality, scalar/matrix classification, or algebraic optimal tuning proved here. De Iuliis and coauthors [R6] study stability of switched block companion systems, with positivity playing a specific role in their exact results. The negative symmetric block in (1.4) makes a direct identification with those positive-system results inappropriate.

The mathematical candidate for added value is the combination of an exact closed formula for this constrained real symmetric family, exact common quadratic certificates, isospectral endpoint realizability, dimension separation, and a fully solved constant-stepsize minimax problem. Its novelty and significance must be assessed against those precise neighboring results. A search that finds no identical formula is evidence of search coverage, not proof of originality.


The fixed-delay extension must also be compared with root optimization and pseudospectral analysis. Blondel, Gürbüzbalaban, Megretski, and Overton [R10] give explicit global nominal root optimization under one affine coefficient constraint. Eaton, Grundel, Gürbüzbalaban, and Overton [R11] prove an active-root structural theorem under several affine constraints. For the degree-$n$ family in Section 11, there are $n-1$ fixed coefficient constraints; their result guarantees at least two active roots at some nominal optimum, but does not determine the robust retuning law. Burke, Lewis, and Overton [R12] analyze pseudospectral sensitivity near multiple eigenvalues. These papers make clear that repeated-root nominal optima, fractional sensitivity, and their robustness motivation have a substantial prior history. The additional claim in Section 11 is a global argmin theorem for the relative constant-term uncertainty envelope, including attainment, exclusion of other parameter scales, and explicit delay-dependent leading coefficients.

Arjevani, Shamir, and Srebro [R13] analyze delayed updates for a fixed quadratic objective, including stochastic errors. Enlarging their uncertainty class to changing quadratic objectives does not establish an improvement over their fixed-objective guarantees. Gürbüzbalaban [R14] develops explicit input-output gain and structured stability-radius analysis for momentum methods on fixed quadratics, together with robust parameter selection. The inspected preprint constrains the extrapolation parameter to be nonnegative, whereas directly representing a one-step stale gradient would require that parameter to be $-1$. Its quadratic-denominator angular calculations are nevertheless close methodological predecessors. Its gain/rate design setting and fixed quadratic error model differ from the arbitrary symmetric switching and fixed-delay global rate retuning treated here. The journal metadata and inspected preprint version are distinguished in the source record.


Kipnis and Malygina [R15, Theorem 2.2] characterize the complex-coefficient stability oval of a scalar delay equation, including exclusion of remote boundary branches. The stability geometry underlying the polynomial family in Section 12 is therefore prior art. The new design question is the largest relative-radius disk about a positive center compatible with a requested root radius, and its exact inverse for every delay and uncertainty level. Lemmas 12.2–12.4 give the needed support and root-count details directly, without claiming to introduce stability ovals.

Scherer and Ebenbauer [R16, Section 5.4.2 of the inspected preprint] include fixed delayed gradients in convex algorithm synthesis. Their fixed-objective synthesis setting and larger controller class differ from the arbitrary curvature switching and prescribed constant-step family here. Mohammadi, Samuelson, and Jovanović [R17] derive detailed transient growth and initialization results for accelerated optimization algorithms. The contribution in Section 15 is specifically a single switching sequence that excites the exact disk rate from any fixed nonzero constant history, with a prefactor uniform through vanishing uncertainty. It is an attainable lower bound, not an exact finite-horizon minimax result or the first transient analysis of optimization algorithms.

The 2026 preprints on transient synthesis [R18] and delayed acceleration [R19] are relevant recent neighbors. The comparison available here is limited to the primary abstract for [R18] and author-posted model descriptions for [R19]; their full proofs were not accessible in this source check. Neither absence of an equivalent formula in those materials nor a negative search certifies worldwide novelty. The structure-based synthesis study [R20] further illustrates the broader IQC setting. Our exact result provides a solved robust design and attainability benchmark within its stated switching model; it claims no advantage over fixed-objective accelerated algorithms.

The main additional conclusions are the unique global design in Theorem 12.1, the all-spread relative error bounds in Theorem 13.1, and the noncancellation and all-time initialization results in Theorems 15.1 and 17.1. The general consistent-memory conclusion covers different fixed real memory coefficients, provided the uncertain matrix acts at the oldest state. It does not cover every optimization algorithm or feedback placement.

## 11. Arbitrary fixed delay and globally optimal small-spread asymptotics

This section retains the one-delay results and changes the delay parameter, not the uncertainty assumptions. The small-gain and planar-realization arguments extend the exact rate description to each prescribed finite delay. The additional optimization result is a global small-spread theorem: it identifies the leading behavior of every globally minimizing constant stepsize, not merely a stationary point of a local approximation.

The integer delay is fixed throughout the asymptotic statements in this section, and its remainder constants may depend on that integer. Sections 12–13 separately prove exact global uniqueness at every spread and bounds uniform when delay and uncertainty vary jointly.

### 11.1. Model and exact rate for a prescribed delay

Fix an integer $n\ge2$, so that the gradient delay is $n-1$. Let $d\ge1$, $c>0$, and $0\le\delta<1$. Consider
$$
x_{t+n}=x_{t+n-1}-B_t x_t,\qquad t=0,1,\ldots,
\tag{11.1}
$$
with arbitrary initial vectors $x_0,\ldots,x_{n-1}\in\mathbb R^d$ and arbitrary deterministic real symmetric matrices satisfying
$$
c(1-\delta)I_d\preceq B_t\preceq c(1+\delta)I_d.
\tag{11.2}
$$
The normalization corresponding to gradient matrices in $[\mu I,LI]$ is still
$c=\alpha(L+\mu)/2$, $\delta=(L-\mu)/(L+\mu)$. Reindexing the coefficient sequence converts (11.1) to the usual delayed-gradient notation. It does not impose any relation among successive matrices.

Let $Y_t=(x_t,\ldots,x_{t+n-1})$, and denote by $A_n(B_t)$ the linear map sending $Y_t$ to $Y_{t+1}$ according to (11.1). Define the joint spectral radius $\widehat\rho_{n,d}(c,\delta)$ of this family as in Definition 1.1. Put
$$
p_c(z)=z^n-z^{n-1}+c,\qquad
R_n(c,\delta)=\max\bigl\{|z|:\ |p_c(z)|\le\delta c\bigr\}.
\tag{11.3}
$$
This maximum exists. The feasible set is compact and contains the roots of $p_c$. It excludes zero because $|p_c(0)|=c>\delta c$.

**Theorem 11.1 (exact rate for every fixed delay).** For every $n\ge2$, $c>0$, $0\le\delta<1$, and $d\ge2$,
$$
\widehat\rho_{n,d}(c,\delta)=R_n(c,\delta).
\tag{11.4}
$$
The upper bound holds also for $d=1$. For every $\gamma>R_n(c,\delta)$, there is a finite constant $C_\gamma$, independent of the coefficient sequence and the initial vectors, such that
$$
\|Y_t\|_2\le C_\gamma\gamma^t\|Y_0\|_2.
\tag{11.5}
$$
No bound with exponent exactly $R_n(c,\delta)$ is asserted in general.

*Proof: upper bound.* Write $B_t=cI+E_t$, with $\|E_t\|_2\le\delta c$, and fix $\gamma>R_n(c,\delta)$. For $y_t=\gamma^{-t}x_t$, (11.1) becomes
$$
\gamma^n y_{t+n}-\gamma^{n-1}y_{t+n-1}+cy_t=u_t,
\qquad u_t=-E_ty_t.
\tag{11.6}
$$
The nominal scalar recurrence has causal zero-state transfer function
$$
G_\gamma(\zeta)=\frac1{p_c(\gamma\zeta)}.
\tag{11.7}
$$
It is stable because every zero of $p_c$ is feasible in (11.3) and hence has modulus strictly less than $\gamma$. Its free response belongs to $\ell_2(\mathbb N;\mathbb R^d)$, with a norm bounded by $C_0\|Y_0\|_2$. Here $C_0$ may depend on $n,c,\gamma$, including the finite rescaling of the initial vectors, but not on $d$ or the switching sequence. The stable scalar convolution, applied componentwise, has induced $\ell_2$ gain
$$
K_\gamma=\frac1{\min_\theta|p_c(\gamma e^{i\theta})|},
\qquad \delta c K_\gamma<1.
\tag{11.8}
$$
The strict inequality follows because no point on the circle of radius $\gamma$ is feasible in (11.3).

For each $N\ge0$, truncate the actual feedback input to $u_t^{(N)}=-E_ty_t$ for $0\le t\le N$, and to zero thereafter. The nominal response driven by this finite input agrees with the true response through index $N+n$, by causality and the common initial history. Exactly as in Appendix A,
$$
\|y_{0:N}\|_{\ell_2}
\le C_0\|Y_0\|_2+\delta c K_\gamma\|y_{0:N}\|_{\ell_2}.
\tag{11.9}
$$
Thus every finite prefix is uniformly bounded before any square-summability conclusion is used. Each $y_t$ is bounded by the resulting constant. Multiplying the $n$ state coordinates by their respective factors $\gamma^{t+j}$, $0\le j< n$, proves (11.5). Taking $\gamma\downarrow R_n(c,\delta)$ proves the joint-spectral-radius upper bound. This is the same standard small-gain mechanism used in Appendix A; the finite-prefix argument closes the feedback estimate without assuming its conclusion.

*Proof: matching lower bound.* Let $z=R e^{i\theta}$ be any feasible point in (11.3), and let $Q_\theta$ denote planar rotation. Define
$$
w=z^{n-1}-z^n,
\qquad
B_*=
\begin{bmatrix}
\operatorname{Re}w&\operatorname{Im}w\\
\operatorname{Im}w&2c-\operatorname{Re}w
\end{bmatrix}.
\tag{11.10}
$$
The eigenvalues of $B_*$ are $c\pm|w-c|=c\pm|p_c(z)|$, so (11.2) holds. Prescribe
$$
B_t=Q_\theta^t B_*Q_\theta^{-t},
\qquad x_t=R^tQ_\theta^te_1\quad(t\ge0).
\tag{11.11}
$$
The first column of $B_*$ is
$(R^{n-1}Q_\theta^{n-1}-R^nQ_\theta^n)e_1$. Therefore $B_tx_t=x_{t+n-1}-x_{t+n}$, so the recurrence holds with the explicitly prescribed initial $n$ vectors. Moreover,
$$
\|Y_t\|_2^2=R^{2t}\sum_{j=0}^{n-1}R^{2j}.
\tag{11.12}
$$
Thus every feasible radius is an attainable asymptotic rate in dimension two. For larger dimensions use this invariant plane and the coefficient $cI$ on its orthogonal complement. Choosing a maximizing feasible point proves (11.4). $\square$

This particular construction uses arbitrary initial histories, as in the one-delay theorem. Section 15 supplies a different construction that attains the same rate from every prescribed nonzero constant history. The upper proof allows a full norm-bounded uncertainty block; the symmetric planar realization supplies the matching lower bound for the present matrix class. Those general robustness ingredients are not, by themselves, presented as new methods.

### 11.2. The unique nominal optimum and its isolated double root

Define
$$
s_n=\frac{n-1}{n},\qquad c_n=\frac{s_n^{n-1}}n.
\tag{11.13}
$$
These symbols are specific to this section: $s_n$ is a nominal radius, not the squared one-delay rate denoted by $s$ in Corollary 5.2.

**Proposition 11.2 (unique nominal global minimizer).** Over all $c>0$,
$$
\min_{c>0}R_n(c,0)=s_n,
\qquad \operatorname*{argmin}_{c>0}R_n(c,0)=\{c_n\}.
\tag{11.14}
$$
At $c=c_n$, the polynomial has a double root at $s_n$, and all its remaining roots have modulus strictly less than $s_n$.

*Proof.* One has $p_c'(s_n)=0$ for every $c$. Suppose all roots $z_1,\ldots,z_n$, counted with multiplicity, lie in $|z|\le s_n$ and $p_c(s_n)\ne0$. The logarithmic derivative would give
$$
0=\frac{p_c'(s_n)}{p_c(s_n)}=
\sum_{j=1}^n\frac1{s_n-z_j}.
\tag{11.15}
$$
Each summand has strictly positive real part, since $|z_j|\le s_n$ and $z_j\ne s_n$. This is impossible. Therefore a radius at most $s_n$ requires $p_c(s_n)=0$, which is equivalent to $c=c_n$. In particular, no smaller radius is possible.

At $c_n$, direct multiplication gives
$$
p_{c_n}(s_n w)=\frac{s_n^{n-1}}n
(w-1)^2 S_n(w),
\qquad
S_n(w)=\sum_{j=0}^{n-2}(j+1)w^j.
\tag{11.16}
$$
For $n=2$, $S_n=1$. For $n\ge3$, use the identity
$$
(1-w)S_n(w)=\sum_{j=0}^{n-2}w^j-(n-1)w^{n-1}.
\tag{11.17}
$$
If $S_n(w)=0$ and $|w|>1$, the triangle inequality would imply
$(n-1)|w|^{n-1}\le\sum_{j=0}^{n-2}|w|^j<(n-1)|w|^{n-1}$, a contradiction. If $|w|=1$, equality forces all terms $1,w,\ldots,w^{n-2}$ to have the same argument, hence $w=1$, whereas $S_n(1)>0$. All roots of $S_n$ are therefore strictly inside the unit disk. This proves the radius and uniqueness claims, and also isolates the double root from the remaining roots. $\square$

### 11.3. Analytic normal form and a uniform perturbation estimate

For the remainder of the proof, $n$ is fixed. To shorten formulas inside proofs, write $s=s_n$, $c_*=c_n$, and $u=c-c_*$. Introduce
$$
A_n=\frac n2s^{n-2},\qquad
B_n=\frac{n(n-2)}3s^{n-3},\qquad
K_n=\frac{B_n}{2A_n^2}+\frac1{2A_ns}
=\frac{2n-1}{3n}s^{1-n}>0.
\tag{11.18}
$$
In particular, $B_2=0$. These are Taylor coefficients and a nominal radius derivative; they are unrelated to the matrix coefficients $B_t$ in (11.1).

**Lemma 11.3 (two-root analytic normal form).** There is a complex-analytic function $\chi$, defined near zero, with real Taylor coefficients and expansion
$$
\chi(\zeta)=\frac{\zeta}{\sqrt{A_n}}
-\frac{B_n}{2A_n^2}\zeta^2+O(|\zeta|^3),
\tag{11.19}
$$
such that the two roots of $p_{c_*+u}(z)=\nu$ near $s$, counted with multiplicity, are exactly
$$
z_\pm(u,\nu)=s+\chi\bigl(\pm\sqrt{\nu-u}\bigr)
\tag{11.20}
$$
whenever $|u|+|\nu|$ is sufficiently small. The unordered pair in (11.20) is independent of the square-root branch. All the other roots stay inside a fixed disk of radius strictly smaller than $s$. For $u>0$ small and $\nu=0$, the pair is conjugate and simple, and
$$
\begin{aligned}
z_\pm(u,0)
&=s\pm i\sqrt{u/A_n}+\frac{B_n}{2A_n^2}u+O(u^{3/2}),\\
|z_\pm(u,0)|&=s+K_nu+O(u^{3/2}),\\
|p_{c_*+u}'(z_\pm(u,0))|
&=2\sqrt{A_nu}\bigl(1+O(\sqrt u)\bigr).
\end{aligned}
\tag{11.21}
$$

*Proof.* Taylor expansion at the double root gives
$$
p_{c_*}(s+w)=A_nw^2+B_nw^3+O(w^4)=w^2h(w),
\tag{11.22}
$$
where $h$ is analytic, has real coefficients, and satisfies $h(0)=A_n>0$. Choose its local analytic square root with positive value at zero. The map $J(w)=w\sqrt{h(w)}$ has nonzero derivative $\sqrt{A_n}$ at zero, so it has a local analytic inverse $\chi$. Inverting the first two coefficients of $J$ gives (11.19). The root equation is exactly $J(w)^2=\nu-u$, proving (11.20).

The double root at $s$ is isolated by Proposition 11.2. Choose a small circle around it containing no other nominal root. A sufficiently small constant perturbation preserves the count of two roots within that circle, by the elementary continuity of polynomial roots, or equivalently by the argument principle on the chosen circle. The other nominal roots have a strict modulus gap below $s$, so the remaining perturbed roots retain such a gap. For $n=2$, this assertion is empty.

Taking the two square roots $\pm i\sqrt u$ in (11.19) proves the first line of (11.21). The second follows by expanding the modulus about the positive number $s$; the imaginary first-order displacement contributes $u/(2A_ns)$. Finally, differentiation of (11.22) gives
$p'(s+w)=2A_nw+O(w^2)$, proving the last line. The imaginary leading term is nonzero, so the nominal pair is nonreal and simple for small positive $u$. $\square$

**Lemma 11.4 (uniform disk-root expansion).** There exist constants $u_0>0$ and $C<\infty$, depending only on $n$, such that for
$$
0< u< u_0,\qquad c=c_*+u,\qquad
0\le\delta<1,\qquad \delta c\le u/2,
\tag{11.23}
$$
one has
$$
\left|R_n(c,\delta)-s-K_nu-
\frac{\delta c_*}{2\sqrt{A_nu}}\right|
\le C\left(u^{3/2}+\delta+\frac{\delta^2}{u^{3/2}}\right).
\tag{11.24}
$$
In particular, the expansion is uniform when $u/\delta^{2/3}$ ranges over a fixed compact subinterval of $(0,\infty)$; on that range the error is $O(\delta)$.

*Proof.* The feasible root set in (11.3) is the union of the roots of
$p_c(z)=\nu$ over the closed disk $|\nu|\le\delta c$. For $u$ small and $\delta c\le u/2$, Lemma 11.3 applies to that entire disk. The two critical roots can be labeled analytically in $\nu$: the disk $|\nu|< u$ avoids the branch point $\nu=u$.

On $|\nu|\le u/2$, the chosen square root of $\nu-u$ has modulus between $\sqrt{u/2}$ and $\sqrt{3u/2}$. The derivatives of $\chi$ are bounded in a fixed neighborhood of zero. Differentiating (11.20) therefore gives, uniformly over this disk,
$$
|\partial_\nu z_\pm(u,\nu)|\le C_1u^{-1/2},
\qquad
|\partial_\nu^2 z_\pm(u,\nu)|\le C_2u^{-3/2}.
\tag{11.25}
$$
For example, writing $\zeta=\pm\sqrt{\nu-u}$, the second derivative is
$\chi''(\zeta)/(4\zeta^2)-\chi'(\zeta)/(4\zeta^3)$. This formula supplies a uniform bound, not merely a pointwise implicit-function assertion.

Let $z_0=z_\pm(u,0)$. Taylor's formula along the line segment from zero to $\nu$, together with differentiation of the root equation, yields
$$
z_\pm(u,\nu)=z_0+
\frac{\nu}{p_c'(z_0)}+e_\pm(u,\nu),
\qquad |e_\pm(u,\nu)|\le C_3|\nu|^2u^{-3/2}.
\tag{11.26}
$$
The triangle inequality gives an upper bound for the largest modulus on $|\nu|\le\delta c$. For the matching lower bound, choose a boundary value $|\nu|=\delta c$ so that $\nu/p_c'(z_0)$ is a nonnegative real multiple of $z_0$. This is permitted because the perturbation ranges over a full complex disk, and $z_0\ne0$. The first two terms in (11.26) are then exactly aligned. Consequently, for either branch,
$$
\max_{|\nu|\le\delta c}|z_\pm(u,\nu)|
=|z_0|+\frac{\delta c}{|p_c'(z_0)|}
+O(\delta^2u^{-3/2}).
\tag{11.27}
$$
The conjugate nominal roots have the same modulus and the same derivative modulus. The other roots remain a fixed distance below $s$, whereas the critical maximum is at least its nominal value $s+K_nu+O(u^{3/2})>s$. Thus the maximum over the pair in (11.27) is the full radius $R_n$.

Insert (11.21). The derivative term becomes
$$
\frac{\delta c}{|p_c'(z_0)|}
=\frac{\delta c_*}{2\sqrt{A_nu}}+O(\delta),
\tag{11.28}
$$
because $c=c_*+u$, the relative derivative error is $O(\sqrt u)$, and $\delta u/\sqrt u=O(\delta)$ for small $u$. Equations (11.21), (11.27), and (11.28) give the explicit bound (11.24), after increasing the constant. If $u=v\delta^{2/3}$ with $v$ in a fixed positive compact interval, all three terms in that bound are $O(\delta)$. $\square$

### 11.4. Why the local expansion captures every global minimizer

Let
$$
\mathfrak R_n(\delta)=\inf_{c>0}R_n(c,\delta),
\qquad
\mathcal C_n(\delta)=
\operatorname*{argmin}_{c>0}R_n(c,\delta).
\tag{11.29}
$$
The following lemmas address attainment, possible escape to the ends of the parameter range, and the two scales on which the local expansion alone would not justify a global conclusion.

**Lemma 11.5 (attainment and nominal localization).** For all sufficiently small $\delta>0$, the set $\mathcal C_n(\delta)$ is nonempty and compact. All these sets lie in a common compact subinterval of $(0,\infty)$, and
$$
\sup_{c\in\mathcal C_n(\delta)}|c-c_n|\longrightarrow0,
\qquad
s_n\le\mathfrak R_n(\delta)
\le s_n+O(\delta^{2/3}).
\tag{11.30}
$$

*Proof.* The function $R_n(c,\delta)$ is continuous. One way to see this is to write it as the maximum, over $|\omega|\le1$, of the spectral radius of the monic polynomial
$z^n-z^{n-1}+c(1-\delta\omega)$. Polynomial roots, as an unordered finite collection, depend continuously on the coefficients. Maximizing this continuous radius function over the fixed compact unit disk preserves continuity.

Taking the admissible perturbation $\nu=0$ shows that
$R_n(c,\delta)\ge R_n(c,0)\ge s_n$. For any fixed $v>0$, the trial value $c=c_n+v\delta^{2/3}$ satisfies (11.23) for small $\delta$. Lemma 11.4 therefore gives the upper bound in (11.30).

As $c\downarrow0$, the nominal polynomial tends to $z^{n-1}(z-1)$, so $R_n(c,0)\to1>s_n$. As $c\to\infty$, the product of the moduli of its nominal roots is $c$, hence $R_n(c,0)\ge c^{1/n}\to\infty$. Choose a fixed closed interval $[c_-,c_+]\subset(0,\infty)$ outside which the nominal radius exceeds $(1+s_n)/2$. For small $\delta$, the trial bound lies strictly below that level. No global minimizer can lie outside the interval, and continuity on the interval proves attainment and compactness of the minimizing set.

If a sequence of minimizers with $\delta\downarrow0$ had a limit different from $c_n$, compactness would give a convergent subsequence. The nominal radii along it are squeezed between $s_n$ and the trial upper bound, so their limit is $s_n$. This contradicts the unique nominal minimizer in Proposition 11.2. The sequential argument also proves the uniform statement over all minimizing parameters in (11.30). $\square$

**Lemma 11.6 (exclusion of smaller scales and global scale localization).** For sufficiently small positive $\delta$, every $c\in\mathcal C_n(\delta)$ has $u=c-c_n>0$. Uniformly over these minimizers,
$$
\frac{u}{\delta}\longrightarrow\infty,
\qquad
0< m_n\le\frac{u}{\delta^{2/3}}\le M_n<\infty
\tag{11.31}
$$
for suitable constants $m_n,M_n$ and all sufficiently small $\delta$.

*Proof: exclusion of $u\le0$.* Suppose there were a sequence of such minimizers as $\delta\downarrow0$. Lemma 11.5 gives $u\to0$ and $c\to c_n>0$. Choose the permitted real perturbation $\nu=\delta c$. The positive-square-root branch in (11.20) gives a real root
$$
z=s+\chi\bigl(\sqrt{\delta c-u}\bigr).
\tag{11.32}
$$
For small positive $\xi$, (11.19) implies $\chi(\xi)\ge\xi/(2\sqrt{A_n})$. Since $u\le0$ and $c$ stays bounded below, this feasible root is at least $s+C\sqrt\delta$, for a constant $C>0$. That contradicts the upper bound $s+O(\delta^{2/3})$, because $\delta^{1/2}/\delta^{2/3}\to\infty$. Thus all minimizers eventually have $u>0$.

*Proof: exclusion of bounded $u/\delta$.* Suppose next that a sequence of minimizers had $0< u/\delta\le H$ for a finite $H$. Write $\beta=u/\delta$ and choose $\nu=i\delta c$, which is also permitted. The principal square root of $-\beta+ic$ has positive real part
$$
\operatorname{Re}\sqrt{-\beta+ic}
=\sqrt{\frac{\sqrt{\beta^2+c^2}-\beta}{2}}.
\tag{11.33}
$$
For $0\le\beta\le H$ and $c$ in a fixed positive neighborhood of $c_n$, this is bounded below by a positive constant. The corresponding root in (11.20) satisfies
$$
\operatorname{Re}z
=s+\frac{\sqrt\delta}{\sqrt{A_n}}
\operatorname{Re}\sqrt{-\beta+ic}+O(\delta),
\tag{11.34}
$$
uniformly on that compact set. Hence $|z|\ge\operatorname{Re}z\ge s+C_H\sqrt\delta$ for small $\delta$, again contradicting the trial bound. This proves $u/\delta\to\infty$, uniformly in the sequential sense over all minimizers.

*Proof: the $\delta^{2/3}$ scale.* We now have $u\to0$ and $\delta/u\to0$, so (11.23) applies along every minimizing sequence. The error in (11.24) is small relative to the sum of its two positive leading scales. Indeed,
$$
\frac{u^{3/2}+\delta+\delta^2/u^{3/2}}
{u+\delta/\sqrt u}
\le 2\sqrt u+\frac\delta u\longrightarrow0.
\tag{11.35}
$$
Because $K_n>0$ and $c_n/(2\sqrt{A_n})>0$, for all sufficiently small $\delta$ the expansion therefore implies
$$
R_n(c,\delta)-s_n\ge C_1
\left(u+\frac\delta{\sqrt u}\right)
\tag{11.36}
$$
with a positive constant $C_1$, uniformly over the minimizers. Combining this with (11.30) bounds $u$ above by a constant times $\delta^{2/3}$. It also bounds $\delta/\sqrt u$ above by that order, forcing $u$ to be at least a positive constant times $\delta^{2/3}$. This proves (11.31). Failure of any asserted uniform bound would supply a minimizing sequence contradicting the preceding arguments. $\square$

### 11.5. The global optimal parameter and rate

**Theorem 11.7 (global small-spread law for every fixed delay).** Fix $n\ge2$ and $d\ge2$. As $\delta\downarrow0$, every globally minimizing normalized coefficient $c_{\rm opt}\in\mathcal C_n(\delta)$ satisfies
$$
c_{\rm opt}
=c_n\left[1+D_n\delta^{2/3}+o(\delta^{2/3})\right],
\tag{11.37}
$$
and the globally optimal worst rate satisfies
$$
\mathfrak R_n(\delta)
=s_n+C_n\delta^{2/3}+o(\delta^{2/3}),
\tag{11.38}
$$
where
$$
D_n=\left[\frac{9n(n-1)}{8(2n-1)^2}\right]^{1/3},
\qquad
C_n=\left[\frac{9(2n-1)(n-1)}{8n^5}\right]^{1/3}.
\tag{11.39}
$$
The parameter remainder in (11.37) is uniform over the entire minimizing set. Thus the theorem is not contingent on choosing a particular optimizer or on an unproved exact uniqueness assertion.

*Proof.* Set $v=u/\delta^{2/3}$. Lemma 11.6 puts every minimizing $v$ in a fixed compact subset of $(0,\infty)$. Lemma 11.4 gives, uniformly on that set and on any other fixed positive compact interval,
$$
\frac{R_n(c_n+v\delta^{2/3},\delta)-s_n}{\delta^{2/3}}
=F_n(v)+O(\delta^{1/3}),
\qquad
F_n(v)=K_nv+\frac{c_n}{2\sqrt{A_nv}}.
\tag{11.40}
$$
The limiting function is strictly convex on $(0,\infty)$, tends to infinity at both endpoints, and has its unique minimum at
$$
v_n=\left(\frac{c_n}{4K_n\sqrt{A_n}}\right)^{2/3}.
\tag{11.41}
$$
This follows either by differentiation or by comparing the two positive terms in (11.40). At the minimizer, its second term equals twice its first, so $F_n(v_n)=3K_nv_n$.

Let any sequence of global minimizers be given. A subsequence of their $v$'s converges by compactness. Global minimality allows comparison with the trial parameter $c_n+v_n\delta^{2/3}$. Passing to the limit in the uniform formula (11.40), the subsequential limit must minimize $F_n$, and hence equals $v_n$. Every convergent subsequence has that limit. Therefore all minimizing $v$'s tend uniformly to $v_n$, proving (11.37) with $D_n=v_n/c_n$. The same expansion proves (11.38) with $C_n=3K_nv_n$.

It remains to simplify the constants. Equations (11.13) and (11.18) yield
$$
D_n^3=\frac1{16K_n^2A_nc_n}
=\frac{9n(n-1)}{8(2n-1)^2},
\qquad
C_n=3K_nc_nD_n=\frac{2n-1}{n^2}D_n.
\tag{11.42}
$$
Cubing the last equality gives the stated formula for $C_n$. Theorem 11.1 identifies these polynomial-root optima with the exact switched-system optima in every dimension at least two. $\square$

**Corollary 11.8 (stepsize units and the one-delay consistency check).** Under the normalization $c=\alpha(L+\mu)/2$, every globally optimal constant stepsize in the fixed-delay model satisfies
$$
\alpha_{\rm opt}
=\frac{2c_n}{L+\mu}
\left[1+D_n\delta^{2/3}+o(\delta^{2/3})\right]
\tag{11.43}
$$
as $\delta=(L-\mu)/(L+\mu)\downarrow0$, with the remainder understood in the displayed dimensionless bracket. For $n=2$,
$$
s_2=\frac12,\quad c_2=\frac14,\quad
D_2=2^{-2/3},\quad C_2=\frac3{2^{8/3}}.
\tag{11.44}
$$
These constants agree with the expansion of the exact one-delay tuning in Theorem 5.1 and Corollary 6.1.

*Proof.* The first statement is the positive linear change of parameter from $c$ to $\alpha$. Substitution of $n=2$ into (11.13) and (11.39) gives (11.44). For the independent comparison, (5.1) gives $t=(\delta/2)^{1/3}+O(\delta)$, so (5.2) has relative correction $2^{-2/3}\delta^{2/3}+O(\delta^{4/3})$; (5.3) gives the coefficient $3/2^{8/3}$ in the radius. $\square$

### 11.6. Added content and remaining boundaries

The small-gain extension and the occurrence of sensitive multiple roots belong to established robustness and root-optimization ideas. The proof added here is the globally justified optimization of the disk-perturbed family for every fixed delay: other nominal roots are isolated, the analytic remainder is uniform on the relevant disk, smaller parameter scales are explicitly excluded, minimizers cannot escape to another nominal parameter, and every global optimizer has the same limiting normalized displacement. A local Puiseux expansion or a numerical minimizer would not supply those conclusions by itself.

The all-center envelope $R_n(c,\delta)$ remains given by the polynomial disk rather than a closed branch formula at every degree. The next sections solve its positive-center minimization exactly, establish a uniform large-delay limit, and remove the constant-history rate restriction. Scalar switched rates for general delays remain unresolved. The scalar-versus-planar separation in Sections 7–8 concerns one delay; it is not silently extended to all $n$. The arbitrary-changing-quadratic assumption remains essential to the model.

## 12. Exact robust tuning at every delay and uncertainty level

Put $m=n-1$ and $s_n=m/n$. The polynomial disk in Theorem 11.1 is equivalently the union of the roots of
\[
p_a(z)=z^n-z^{n-1}+a,\qquad |a-c|\le\delta c.
\tag{12.1}
\]
Complex coefficients in (12.1) are a device for computing the exact rate of the real symmetric switching family; the adversarial matrices themselves remain real symmetric.

The complex-coefficient stability region of this trinomial, including its first stable boundary component, belongs to earlier delay-equation theory [R15]. We give a direct proof of the geometric facts needed below to distinguish them from the new optimization: the positive center and the relative radius of the disk are optimized jointly at every requested root radius. The resulting global formula and its uniqueness extend the fixed-delay local asymptotics of Section 11.

**Theorem 12.1 (all-delay, all-spread unique minimax design).** For every integer $n\ge2$ and every $0<\delta<1$, there is a unique $y=y_n(\delta)>0$ solving
\[
\psi_n(y):=n\arctan(y/n)-(n-1)\arctan(y/(n-1))=\arcsin\delta.
\tag{12.2}
\]
Define
\[
q_n(\delta)=\sqrt{\frac{(n-1)^2+y^2}{n^2+y^2}},\qquad
c_n^{\rm opt}(\delta)=\frac{q_n(\delta)^{n-1}}
{\sqrt{n^2+y^2}\sqrt{1-\delta^2}}.
\tag{12.3}
\]
Then, in every fixed dimension $d\ge2$,
\[
\min_{c>0}\widehat\rho_{n,d}(c,\delta)=q_n(\delta),\qquad
\operatorname*{argmin}_{c>0}\widehat\rho_{n,d}(c,\delta)
=\{c_n^{\rm opt}(\delta)\}.
\tag{12.4}
\]
The optimal gradient stepsize is $2c_n^{\rm opt}/(L+\mu)$. Formula (12.4) minimizes the prescribed constant-step delayed recurrence over its positive scalar stepsize, for the full class of arbitrary changing symmetric curvatures. It does not optimize over arbitrary algorithms or adaptive stepsizes.

At $\delta=0$, the formula has its continuous extension $y=0$, $q_n=s_n$, and $c_n^{\rm opt}=s_n^{n-1}/n$, and uniqueness is as in Proposition 11.2. For positive spread, $s_n< q_n<1$. The two maximizing polynomial points at the optimum are
\[
z_* =\frac{n-1+iy}{n+iy},\qquad \overline z_*.
\tag{12.5}
\]
Consequently, rotations of a single planar matrix with the two prescribed endpoint eigenvalues attain the optimal worst rate.

### 12.1. Parameter geometry

For $q\in(s_n,1)$ let $\theta_*\in(0,\pi/n)$ be specified by
\[
\cos\theta_* =\frac{n-1+nq^2}{(2n-1)q}.
\tag{12.6}
\]
The right side is strictly less than one because
$(q-1)(nq-n+1)<0$, and positive. Its minimum over positive $q$ is
$2\sqrt{n(n-1)}/(2n-1)$, so
$\theta_*\le\arcsin(1/(2n-1))<\pi/n$.
There is a unique $y>0$ with $q^2=((n-1)^2+y^2)/(n^2+y^2)$, and
$qe^{i\theta_*}=(n-1+iy)/(n+iy)$.

Write
\[
F_q(\theta)=q^{n-1}e^{i(n-1)\theta}(1-qe^{i\theta}),\quad
F_*:=F_q(\theta_*)=\frac{(n-1+iy)^{n-1}}{(n+iy)^n}.
\tag{12.7}
\]
Its continuous argument is $-\psi_n(y)$. Direct differentiation gives
\[
\psi_n'(y)=\frac{(2n-1)y^2}
{(n^2+y^2)((n-1)^2+y^2)}>0\quad(y>0).
\tag{12.8}
\]
The endpoint values are zero and $\pi/2$, respectively. Moreover,
\[
0<\psi_n(y)<\arctan(y/n),
\tag{12.9}
\]
because the difference between the right side and the middle expression is
$(n-1)[\arctan(y/(n-1))-\arctan(y/n)]>0$.
Set $\psi=\psi_n(y)$, $\delta_* =\sin\psi$, and
\[
c_* =\frac{|F_*|}{\cos\psi}=\frac{|F_*|^2}{\operatorname{Re}F_*}.
\tag{12.10}
\]
In particular,
\[
\frac{c_*}{q^{n-1}}
=\frac1{\sqrt{n^2+y^2}\cos\psi}<\frac1n.
\tag{12.11}
\]

### 12.2. A disk supported by the entire root circle

**Lemma 12.2 (global support circle).** With the preceding parameters,
\[
|F_q(\theta)-c_*|\ge\delta_*c_*
\tag{12.12}
\]
for all real $\theta$, with equality only at $\theta=\pm\theta_*$ modulo $2\pi$.

*Proof.* By conjugation it suffices to consider $[0,\pi]$. Define
\[
H_q(\theta)=\frac{nq\sin(n\theta)-(n-1)\sin((n-1)\theta)}{\sin\theta}.
\tag{12.13}
\]
This function is strictly decreasing on $(0,\pi/n)$. To see this, write
$U_j(\theta)=\sin((j+1)\theta)/\sin\theta$ and
\[
H_q=(n-1)(U_{n-1}-U_{n-2})+(nq-n+1)U_{n-1}.
\tag{12.14}
\]
Here both coefficients are positive. The function $U_{n-1}$ is strictly decreasing on this interval: when $n\theta<\pi/2$, the derivative sign follows from the strict increase of $\tan x/x$; when $n\theta\ge\pi/2$, it follows directly from its derivative numerator. The identity
\[
U_{n-1}-U_{n-2}=
\frac{\cos((2n-1)\theta/2)}{\cos(\theta/2)}
\tag{12.15}
\]
shows that the difference also decreases strictly. If its numerator cosine is nonpositive, each term in the derivative has nonpositive sign and one is strict. If it is positive, the sign follows from
$A\tan(A\theta)>B\tan(B\theta)$ for $A=(2n-1)/2>B=1/2$.

Direct differentiation gives
\[
\frac{d}{d\theta}|F_q(\theta)-c_*|^2
=2q^{n-1}\sin\theta\,[q^n-c_*H_q(\theta)].
\tag{12.16}
\]
The derivative vanishes at $\theta_*$. Indeed, there
$\frac{d}{d\theta}\arg F_q=0$, since its numerator is
$n-1+nq^2-(2n-1)q\cos\theta_*$. Therefore $F_q'(\theta_*)$ is a real multiple of $F_*$, while
$|F_*|^2-c_*\operatorname{Re}F_*=0$ by (12.10).
Equation (12.16) and the strict decrease of $H_q$ now show that the squared distance decreases up to $\theta_*$ and increases afterwards on $[0,\pi/n]$. At its minimum it equals $\delta_*^2c_*^2$.

For $\theta\ge\pi/n$, monotonicity of $|1-qe^{i\theta}|$ and completion of a square give
\[
|1-qe^{i\theta}|\ge|1-qe^{i\pi/n}|
\ge\sin(\pi/n)\ge2/n.
\tag{12.17}
\]
The last inequality follows from concavity of sine on $[0,\pi/2]$, including $n=2$. By (12.11), $|F_q(\theta)|>2c_*$. Thus the reverse triangle inequality yields
$|F_q(\theta)-c_*|>c_*>\delta_*c_*$. This excludes every other branch of the boundary curve. $\square$

**Lemma 12.3 (root containment, not merely boundary exclusion).** Every coefficient in $|a-c_*|\le\delta_*c_*$ gives a polynomial $p_a$ whose roots have modulus at most $q$.

*Proof.* First prove strict containment for the nominal coefficient $c_*$. Put
$a_0=q^{n-1}(1-q)$. At this coefficient,
\[
p_{a_0}(z)=(z-q)\left[z^{n-1}-(1-q)
\sum_{j=0}^{n-2}q^jz^{n-2-j}\right].
\tag{12.18}
\]
Any root of the bracket with $|z|\ge q$ would satisfy
$|z|\le(n-1)(1-q)< q$, a contradiction. The root $q$ is simple and, as the real coefficient increases through $a_0$, has derivative
$-1/[q^{n-2}(nq-n+1)]<0$. Thus all roots are strictly inside for a small positive increase of the coefficient.

There is no further circle-root event before reaching $c_*$. Certainly $c_*>a_0$ by (12.10). On $0<\theta\le\theta_*$ the continuous argument of $F_q$ decreases strictly from zero to $-\psi$, so $F_q$ is not positive real there. If $F_q(\theta)>0$ is real at any other $\theta\in(0,\pi]$, then
$|F_q(\theta)|>|F_*|=c_*\cos\psi>c_*(1-\delta_*)$.
Lemma 12.2 forces such a positive real value to be at least
$c_*(1+\delta_*)>c_*$. Conjugation handles the lower half-circle. Hence continuity of roots keeps all nominal roots strictly inside up to $c_*$.

The open coefficient disk $|a-c_*|<\delta_*c_*$ is connected and, by Lemma 12.2, contains no coefficient with a root on $|z|=q$. Its root count inside is therefore constant and equals $n$ at its center. Continuity gives closed containment for its boundary. The two coefficients $F_*,\overline F_*$ on that boundary have roots $z_*,\overline z_*$ of modulus exactly $q$. $\square$

### 12.3. A global obstruction for every alternative center

**Lemma 12.4 (sector obstruction and equality).** If all roots of $p_a$ have modulus at most $q\in(s_n,1)$, then
\[
|\arg a|\le\psi_n(y).
\tag{12.19}
\]
If equality holds, necessarily $a=F_*$ or $a=\overline F_*$. Here $a\ne0$, as zero would leave a root at one.

*Proof.* Vary the coefficient on a ray $a=r e^{i\varphi}$, $r>0$, and put $\eta=\log r$. A circle root is simple: the only critical points of $z^n-z^{n-1}$ are zero, when present, and $s_n$, both strictly inside the circle. Along its analytic local root branch,
\[
\frac{d\log z}{d\eta}=\frac{1-z}{n-1-nz},\qquad
\frac{d\log|z|}{d\eta}=
\frac{n-1+nq^2-(2n-1)q\cos\theta}{|n-1-nz|^2}
\tag{12.20}
\]
at $z=qe^{i\theta}$. A root can cross inward only on $|\theta|<\theta_*$. The continuous argument of $F_q$ maps this short arc into $(-\psi,\psi)$, since
\[
\frac{d}{d\theta}\arg F_q(\theta)=
\frac{n-1+nq^2-(2n-1)q\cos\theta}{1+q^2-2q\cos\theta}.
\tag{12.21}
\]
For a ray with $|\varphi|>\psi$, every boundary event is therefore strictly outward. When $r$ is small, a root is close to one and is outside the circle. It can never be removed by an inward crossing. This root-count argument is finite on each compact radius interval: circle-ray intersections are zeros of the nonzero trigonometric polynomial
$\operatorname{Im}(e^{-i\varphi}F_q(\theta))$. Simultaneous events pose no difficulty because all involved roots are simple and outward. At an outward event the outside roots from the preceding interval remain outside. Thus strict outside roots exist at every radius on such a ray.

On a boundary ray $\varphi=-\psi$, the only zero radial derivative occurs at $z_*$ and $r_*=|F_*|$. It is a strict contact from outside. In fact,
\[
\frac{d^2\log z}{d\eta^2}=
\frac{z(1-z)}{(n-1-nz)^3},\quad
\left.\frac{d\log z}{d\eta}\right|_{z_*}=\frac{i}{y},\quad
\left.\operatorname{Re}\frac{d^2\log z}{d\eta^2}\right|_{z_*}
=\frac{2n-1}{y^2}>0.
\tag{12.22}
\]
The root is outside on both sides and touches the circle only at $r_*$. All other events are outward. Consequently all roots can be in the closed disk only at this single coefficient. The conjugate argument applies to $\varphi=\psi$. $\square$

*Proof of Theorem 12.1.* Monotonicity and the endpoint values in (12.8) give the unique solution $y$ of (12.2). Lemma 12.3 and the attained boundary points give
$R_n(c_*,\delta)=q$. It remains to prove a global lower bound and unique center, rather than only a stationary design.

Every relative coefficient disk $|a-c|\le\delta c$, with $c>0$, has maximal absolute argument $\arcsin\delta$. If all its polynomial roots were contained in a radius $q'< q$ with $q'>s_n$, Lemma 12.4 would imply
$\arcsin\delta\le\psi_n(y(q'))<\psi_n(y(q))=\arcsin\delta$, a contradiction. If its rate were at most $s_n$, choose any $q'\in(s_n,q)$ and obtain the same contradiction. Thus no positive center can give a smaller rate.

If a center gives rate exactly $q$, the disk's two angular tangency points are
$c\cos\psi\,e^{\pm i\psi}$. Lemma 12.4 forces them to be $F_*,\overline F_*$. Therefore $c=|F_*|/\cos\psi=c_*$. Theorem 11.1 transfers these polynomial assertions to the real symmetric switching model. At either maximizing point $|p_c(z)|=\delta c$, so the earlier planar realization uses the two endpoint eigenvalues. $\square$

The theorem also shows how to compute the design using a single monotone scalar equation. There is no search over matrix switching sequences, polynomial root branches, or local minima. This is a consequence of the exact theorem; it is not a general complexity result for joint spectral radii.

## 13. Uniform large-delay laws and the ill-conditioned endpoint

The exact formula permits joint limits which were excluded from the fixed-$n$ expansion in Section 11. Define
\[
\Psi(u)=\arctan u-\frac{u}{1+u^2},\quad u\ge0.
\tag{13.1}
\]
This function increases strictly from zero to $\pi/2$, since
$\Psi'(u)=2u^2/(1+u^2)^2$ for $u>0$.
For $0\le\delta<1$, let $u_\delta$ be the unique nonnegative solution of
$\Psi(u_\delta)=\arcsin\delta$, and put
\[
\chi_\delta=\frac1{1+u_\delta^2},\qquad
\mathcal C_\delta=
\frac{e^{-\chi_\delta}\sqrt{\chi_\delta}}{\sqrt{1-\delta^2}}.
\tag{13.2}
\]

**Theorem 13.1 (uniform delay-normalized design).** For every $n\ge2$ and every $0\le\delta<1$, the exact optimal design satisfies
\[
(n-1)u_\delta\le y_n(\delta)\le n u_\delta,
\tag{13.3}
\]
\[
\left(1-\frac1{2n}\right)\chi_\delta
\le n(1-q_n(\delta))
\le\frac{\chi_\delta}{(1-1/n)^2},
\tag{13.4}
\]
and
\[
\exp\!\left(-\frac1{2n-1}\right)
\le\frac{n c_n^{\rm opt}(\delta)}{\mathcal C_\delta}
\le\exp(3/n).
\tag{13.5}
\]
In particular the relative convergence in
\[
n(1-q_n(\delta))\sim\chi_\delta,\qquad
n c_n^{\rm opt}(\delta)\sim\mathcal C_\delta
\tag{13.6}
\]
is uniform over the entire interval $0\le\delta<1$. Therefore these statements apply when uncertainty changes simultaneously with the delay, even when it approaches either endpoint. The rates $q_n(\delta)^n$ converge to $e^{-\chi_\delta}$ uniformly on this interval.

*Proof.* Differentiating $t\arctan(y/t)$ with respect to $t$ gives $\Psi(y/t)$. Hence
\[
\psi_n(y)=\int_{n-1}^{n}\Psi(y/t)\,dt.
\tag{13.7}
\]
The monotonicity of $\Psi$ implies
$\Psi(y/n)\le\psi_n(y)\le\Psi(y/(n-1))$, proving (13.3).
Put $s=1-1/n$, $\chi=\chi_\delta$, and
$\chi_n=1/[1+(y_n/n)^2]$. Then
\[
\chi\le\chi_n\le\frac{\chi}{s^2},\qquad
q_n^2=1-\frac{2n-1}{n^2}\chi_n.
\tag{13.8}
\]
As $s\le q_n<1$,
\[
n(1-q_n)=\frac{(2-1/n)\chi_n}{1+q_n}.
\tag{13.9}
\]
This proves (13.4), and also the stronger upper estimate
$n(1-q_n)\le\chi_n$ needed next.

The bound in (13.3) also gives an absolute estimate
\[
0\le\chi_n-\chi\le\frac1{2n-1}.
\tag{13.10}
\]
Indeed, for $t=u_\delta^2$, the difference is at most
$(1-s^2)t/[(1+t)(1+s^2t)]\le(1-s)/(1+s)$, because
$(1+t)(1+s^2t)\ge(1+s)^2t$.
Write $d=1-q_n\le1/n$ and $A=-(n-1)\log q_n$. The elementary inequalities
$d\le-\log(1-d)\le d/(1-d)$ yield
\[
s\left(1-\frac1{2n}\right)\chi
\le A\le n d\le\chi_n.
\tag{13.11}
\]
Using (12.3), the logarithm of the middle ratio in (13.5) equals
\[
E=\chi-A+\tfrac12\log(\chi_n/\chi).
\tag{13.12}
\]
The lower bound is $E\ge\chi-\chi_n\ge-1/(2n-1)$. For the upper bound,
$\chi-A\le3/(2n)$ and
$\tfrac12\log(\chi_n/\chi)\le-\log s\le3/(2n)$.
The last estimate follows from the logarithm series, bounded by
$1/n+1/[2n(n-1)]$. This proves (13.5), including $\delta=0$ by direct substitution or continuity.
Finally, $n\log q_n=-n(1-q_n)+O(1/n)$ uniformly because $1-q_n\le1/n$. Combining this with (13.4) proves the last assertion. $\square$

**Corollary 13.2 (every fixed delay at large condition number).** With $n$ fixed and $\varepsilon=\mu/L\downarrow0$,
\[
q_n=1-\frac{2}{2n-1}\varepsilon+O_n(\varepsilon^2),\qquad
\alpha_{\rm opt}L=\frac{2}{2n-1}+O_n(\varepsilon).
\tag{13.13}
\]
*Proof.* As $y\to\infty$, expansion of the arctangents gives
$\psi_n(y)=\pi/2-(2n-1)/y+O_n(y^{-3})$.
Therefore $1-\delta=(2n-1)^2/(2y^2)+O_n(y^{-4})$, while
$1-q_n=(2n-1)/(2y^2)+O_n(y^{-4})$ and
$c_n^{\rm opt}=1/(2n-1)+O_n(y^{-2})$.
Use $\delta=(1-\varepsilon)/(1+\varepsilon)$ and
$\alpha L=(1+\delta)c$. $\square$

The limiting coefficient $\mathcal C_\delta$ tends to $e^{-1}$ as $\delta\downarrow0$ and to $1/2$ as $\delta\uparrow1$. In the latter limit,
$\Psi(u)=\pi/2-2/u+O(u^{-3})$, so
$\sqrt{\chi_\delta}/\sqrt{1-\delta^2}\to1/2$.
Thus one dimensionless design curve covers every conditioning regime in the large-delay limit, with the explicit finite-delay error bounds above.

## 14. Exact algebraic designs and relation to the earlier special case

For every positive rational $y$, the point
$z_*=(n-1+iy)/(n+iy)$ and $F_*=z_*^{n-1}(1-z_*)$ have rational real and imaginary parts. Consequently
\[
q_n^2=|z_*|^2,\quad c_n^{\rm opt}=|F_*|^2/\operatorname{Re}F_*,\quad
\delta^2=(\operatorname{Im}F_*)^2/|F_*|^2
\tag{14.1}
\]
are rational. These supply exact reproducible design witnesses without transcendental rounding. They certify identities at selected points; the continuum theorem is proved in Section 12.

For example, at $n=3$ and $y=3$,
\[
z_*=(5+i)/6,\quad F_*=(17-7i)/108,\quad
q_3^2=13/18,\quad c_3^{\rm opt}=169/918,\quad\delta^2=49/338.
\tag{14.2}
\]
At $n=2$, eliminating $y$ from (12.2)–(12.3) reproduces
$(4q_2^2-1)^3=27\delta^2q_2^2$ and
$c_2^{\rm opt}=3q_2^2/(8q_2^2+1)$, exactly as in Section 5.
At each fixed $n$, expanding (12.2) near $y=0$ also recovers the $\delta^{2/3}$ constants of Theorem 11.7. Thus the old exact one-delay theorem and fixed-delay small-spread theorem are retained as restrictions of a single globally optimized family.

The remaining scalar switching problem is different. In dimension one the polynomial disk remains an upper bound but is not generally the exact joint spectral radius. Nothing in Theorem 12.1 claims a scalar all-parameter rate formula. The same distinction applies to a fixed nonlinear objective: arbitrary switching of quadratic curvature is the class optimized here, and consistency across samples from one fixed objective is an additional constraint.


## 15. A constant-history witness at every horizon

### 15.1. Model and statement

Let $n\ge2$, $d\ge2$, $c>0$, $0\le\delta<1$, and let $v\in\mathbb R^d\setminus\{0\}$ be prescribed. Consider
\[
x_{t+n}=x_{t+n-1}-B_tx_t,\qquad
c(1-\delta)I\preceq B_t=B_t^\top\preceq c(1+\delta)I,
\]
with the required initialization $x_0=\cdots=x_{n-1}=v$. Put $Y_t=(x_t,\ldots,x_{t+n-1})$. Let $z=q e^{i\theta}\ne0$ be any point with
\[
|z^n-z^{n-1}+c|\le c\delta.
\]
Define
\[
D_n(q,\theta)^2
=1+|q-e^{i\theta}|^2\sum_{j=0}^{n-2}q^{2j},
\qquad
K_n(q,\theta)=\frac{q^{n-1}}{\sqrt n D_n(q,\theta)}.
\]

**Theorem 15.1 (single switching witness, all horizons).** There is one admissible deterministic coefficient sequence, chosen without reference to a time horizon, for which
\[
\boxed{\quad\|Y_t\|_2\ge
\frac{q^{t+n-1}}{D_n(q,\theta)}\|v\|_2
=K_n(q,\theta)q^t\|Y_0\|_2
\quad(t\ge0).\quad}
\]
On a plane containing $v$, its matrices are rotations of one fixed symmetric matrix. If $|z^n-z^{n-1}+c|=c\delta>0$, the two eigenvalues in that plane are exactly $c(1-\delta)$ and $c(1+\delta)$; all other coordinates can have coefficient $c$.

In particular, choose a maximizer $z$ in the established disk formula, so that $q=R_n(c,\delta)=\widehat\rho_{n,d}(c,\delta)$. The full arbitrary-history worst rate is attained from each prescribed nonzero constant history, without a preparation segment and with a quantitative prefactor valid at every time. The same statement includes $\delta=0$, repeated nominal roots, stable points, and unstable points. This is an attainable lower bound on the norm, not a claim that the full trajectory is exactly geometric.

### 15.2. Adjoint proof and exact telescope

It suffices to work in dimension two; subsequently use an orthogonal embedding of that plane in $\mathbb R^d$. Write $R=R_\theta$ and
\[
w=z^{n-1}-z^n=u+i h,
\qquad
B_*=\begin{pmatrix}u&h\\h&2c-u\end{pmatrix}.
\]
The eigenvalues of $B_*$ are $c\pm|w-c|$, so the spectral constraints hold. Consider the coefficient sequence
\[
B_t=R^tB_*R^{-t}.
\]
In coordinates $y_t=R^{-t}x_t$, the recurrence is constant:
\[
y_{t+n}=R^{-1}y_{t+n-1}-R^{-n}B_*y_t.
\tag{15.1}
\]
Let $A$ be its real $2n\times2n$ companion matrix, with chronological state $(y_t,\ldots,y_{t+n-1})$.

The real matrix representing multiplication by the complex scalar $w$ is
\[
W=uI+h\begin{pmatrix}0&-1\\1&0\end{pmatrix}
=q^{n-1}R^{n-1}-q^nR^n.
\]
Consequently
\[
q^nR^n-q^{n-1}R^{n-1}+B_*
=B_*-W
=\begin{pmatrix}0&2h\\0&2(c-u)\end{pmatrix}.
\tag{15.2}
\]
Choose a unit real column $k$ with $k^\top(B_*-W)=0$. If $(c-u,h)\ne(0,0)$, the explicit choice is
\[
k=\frac{(c-u,-h)^\top}{\sqrt{(c-u)^2+h^2}}.
\]
If $w=c$, every unit $k$ works. Define the unit row $L=k^\top R^n$. Equation (15.2) gives
\[
L\bigl(q^nI-q^{n-1}R^{-1}+R^{-n}B_*\bigr)=0.
\tag{15.3}
\]

Define the block row $\ell=(\ell_0,\ldots,\ell_{n-1})$ by
\[
\ell_{n-1}=L,\qquad
\ell_j=q^{n-2-j}L(qI-R^{-1})\quad(0\le j\le n-2).
\tag{15.4}
\]
Multiplying the companion blocks in (15.1), the intermediate equations are $\ell_{j-1}=q\ell_j$; the final one is $\ell_{n-2}+LR^{-1}=qL$. The first equation is precisely (15.3). Therefore
\[
\ell A=q\ell.
\tag{15.5}
\]
Also $(qI-R^{-1})(qI-R^{-1})^\top=|q-e^{i\theta}|^2I$, so
\[
\|\ell\|_2^2=D_n(q,\theta)^2.
\tag{15.6}
\]

The common initial value $v$ gives $y_j=R^{-j}v$ for $0\le j< n$. The exact telescope
\[
\sum_{j=0}^{n-2}q^{n-2-j}(qI-R^{-1})R^{-j}
+R^{-(n-1)}=q^{n-1}I
\tag{15.7}
\]
implies
\[
\ell(y_0,\ldots,y_{n-1})=q^{n-1}Lv.
\tag{15.8}
\]
Choose the orientation of the plane's orthonormal basis so that the fixed vector $v/\|v\|_2$ has coordinates $L^\top=R^{-n}k$. This is always possible and is the only place where the construction depends on the prescribed initial vector. Then $Lv=\|v\|_2$. Equations (15.5)–(15.8) give
\[
\bigl|\ell(y_t,\ldots,y_{t+n-1})\bigr|
=q^{t+n-1}\|v\|_2.
\]
Apply Cauchy–Schwarz and (15.6). The block rotation $(x_t,\ldots,x_{t+n-1})\mapsto(y_t,\ldots,y_{t+n-1})$ is orthogonal, so it preserves the Euclidean state norm. This proves Theorem 15.1. No limiting or eigenvector-projection denominator argument is used, so an algebraically multiple eigenvalue creates no exception.

### 15.3. A prefactor uniform in uncertainty and delay

Let $s_n=(n-1)/n$. The existing nominal lower bound implies $R_n(c,\delta)\ge s_n$. For a maximizing $z$, therefore,
\[
\boxed{\quad K_n(q,\theta)\ge\frac1{2 e n}.\quad}
\tag{15.9}
\]
Indeed, if $s_n\le q\le1$, then $D_n^2\le1+4(n-1)<4n$ and
$q^{n-1}\ge s_n^{n-1}\ge e^{-1}$. The last inequality follows from $\log(1+u)\le u$, with $u=1/(n-1)$. If $q\ge1$, then
\[
\frac{D_n^2}{q^{2n-2}}
=q^{-2n+2}+|q-e^{i\theta}|^2\sum_{j=1}^{n-1}q^{-2j}
\le1+4(n-1)<4n,
\]
and hence $K_n>1/(2n)$. These two cases prove (15.9).

Thus, uniformly over $c>0$, $0\le\delta<1$, $d\ge2$, and $n\ge2$, each prescribed $v\ne0$ has a single admissible witness satisfying
\[
\|Y_t\|_2\ge\frac{R_n(c,\delta)^t}{2 e n}\|Y_0\|_2
\qquad(t\ge0).
\tag{15.10}
\]
This universal constant is deliberately coarse; the exact constructive prefactor in Theorem 15.1 is usually appreciably better. No claim of optimality of the prefactor $1/(2en)$ is made.

### 15.4. Finite-horizon consequences and their benchmark

For this fixed $n,d$, let $\Gamma_t(c,\delta)$ denote the supremum of the Euclidean operator norms of all length-$t$ products of the chronological companion matrices of (11.1), with $\Gamma_0=1$. This is the general-delay counterpart of Definition 1.1.

Define the normalized constant-history worst amplification
\[
C_t(c,\delta;v)=\sup_{B_0,\ldots,B_{t-1}}
\frac{\|Y_t\|_2}{\sqrt n\|v\|_2}.
\]
Then (15.10), and the elementary arbitrary-history upper comparison, yield
\[
\frac{R_n(c,\delta)^t}{2 e n}
\le C_t(c,\delta;v)\le\Gamma_t(c,\delta).
\tag{15.11}
\]
In particular, for $t\ge1$,
\[
\frac1t\log C_t(c,\delta;v)
\ge\log R_n(c,\delta)-\frac{\log(2en)}t.
\tag{15.12}
\]
For any $M>0$ and $0<\gamma< R_n(c,\delta)$, the proposed envelope
$\|Y_t\|_2\le M\gamma^t\|Y_0\|_2$ fails on this same constant-history trajectory whenever
\[
t>\frac{\log(2enM)}{\log(R_n(c,\delta)/\gamma)},
\tag{15.13}
\]
with the obvious convention that a negative right-hand side imposes no extra waiting. The exact $K_n$ can replace $1/(2en)$ throughout.

For fixed $n$, insert an optimizing coefficient $c_{\rm opt}(\delta)$ and the already established small-spread law
\[
q_{\rm opt}(\delta)=s_n+C_n\delta^{2/3}+o(\delta^{2/3}),\qquad C_n>0.
\]
For every fixed $M>0$ with $2enM>1$, a nominal-rate envelope $M s_n^t$ is violated by time
\[
t=\left(\frac{s_n}{C_n}\log(2enM)+\varepsilon\right)\delta^{-2/3}
\]
for any fixed $\varepsilon>0$, all sufficiently small $\delta$, and integer rounding upward. Equivalently, the constructive sufficient horizon is
\[
\frac{s_n}{C_n}\log(2enM)\delta^{-2/3}(1+o(1)).
\tag{15.14}
\]
There is no extra $\log(1/\delta)$ caused by initialization. This is a lower-bound witness against a prescribed fixed-prefactor exponential envelope. It is not a claim of a matching finite-horizon optimum, and it does not compare with the full nominal repeated-root transient, which can carry a polynomial factor in $t$.

The optimizing maximizer also tends to $s_n$ on the positive real axis, because the nominal double root is the only root on the circle $|z|=s_n$. Therefore the exact prefactor has the positive limit
\[
K_n^0=\frac{s_n^{n-1}}
{\sqrt n\sqrt{1+n^{-2}\sum_{j=0}^{n-2}s_n^{2j}}}.
\tag{15.15}
\]
This gives a sharper fixed-delay version of (15.14).

## 16. Constant-history asymptotic rates in every dimension

For arbitrary state dimension, including $d=1$, a reachable-set argument also gives a quantitative finite-prefix estimate. Put $r=c\delta>0$. At time $n$ the reachable histories are exactly
\[
b(v)+(L_n\otimes I_d)\prod_{j=1}^n\overline B_d(0,r\|v\|_2),
\qquad b_j(v)=(1-jc)v,
\]
where $L_n$ is lower triangular with ones on and below the diagonal. Its largest Euclidean ball centered at $b(v)$ has radius $r\|v\|_2/\sqrt2$ for $n\ge2$: the inverse conditions are $\|y_1\|\le r\|v\|$ and $\|y_j-y_{j-1}\|\le r\|v\|$.

For any linear tail map $P$, symmetry gives $\sup_y\|P(b+y)\|\ge(r\|v\|/\sqrt2)\|P\|$. Thus
\[
C_{T+n}(c,\delta;v)\ge\frac{c\delta}{\sqrt{2n}}\Gamma_T(c,\delta)
\quad(T\ge0).
\tag{16.1}
\]
This proves equality of constant-history and arbitrary-history asymptotic rates even in dimension one, but its prefactor vanishes with $\delta$. Theorem 15.1 removes that degeneration in dimension at least two by using the exact rotating structure and the telescope (15.7).

**Proposition 16.1 (equality of asymptotic rates, including the scalar case).** For every state dimension $d\ge1$ and prescribed nonzero constant history, the limit superior of $C_t(c,\delta;v)^{1/t}$ equals the arbitrary-history joint spectral radius. This assertion does not supply a general explicit formula for that radius when $d=1$.

*Proof.* For $\delta>0$, every vector of norm at most $c\delta\|v\|$ is $Ev$ for a symmetric matrix $E$ of norm at most $c\delta$: scale a symmetric orthogonal reflection taking the direction of $v$ to the desired direction, with the identity when those directions agree and zero for the zero vector. The first $n$ lagged inputs equal $v$, so the increments used above can be chosen independently. This proves the stated exact reachable set and (16.1). The upper comparison $C_t\le\Gamma_t$, (16.1), and $\Gamma_t^{1/t}\to\widehat\rho$ prove equality after taking limit superiors. This also covers dimension one without evaluating its radius.

For $\delta=0$, all coordinates evolve by the same scalar recurrence. Write $x_t=h_t v$ with $h_0=\cdots=h_{n-1}=1$. The ordinary generating series is exactly
\[
\sum_{t\ge0}h_t w^t=\frac1{1-w+cw^n}.
\tag{16.2}
\]
Multiplication verifies the first $n$ coefficients and the recurrence. The numerator has no zero, so no characteristic pole cancels. The radius of convergence is the reciprocal of the largest characteristic-root modulus; Cauchy–Hadamard gives the same limit superior for $|h_t|^{1/t}$ and for the norm of a consecutive $n$-tuple. This proves the assertion, including repeated roots. $\square$

### 16.1. Relation to the direct planar witness

The rotating coefficients, the disk-envelope rate, the nominal lower bound $s_n$, and the optimized $\delta^{2/3}$ rate law are inherited from the earlier complete manuscript. The new content is the exact adjoint telescope for a constant initial history, the direct all-time witness with an uncertainty-independent prefactor, and its finite-horizon consequence. General eigenfunctional lower bounds and transient analysis are classical tools. The comparison with exact worst-trajectory and transient-growth results in Section 10 attributes these general tools to their earlier literature.

The model remains arbitrary time-varying symmetric positive definite quadratic objectives with a common minimizer, a prescribed fixed integer delay, and a constant scalar stepsize. It does not establish a matching construction for one fixed nonlinear objective, variable delays, commuting matrices, or the exact scalar switching rate. Numerical checks are diagnostic only; the proof is (15.1)–(15.8).

## 17. General consistent memory: a noncancellation principle

The preceding calculation has a general form. Let $a_0,\ldots,a_{n-1}\in\mathbb R$ and consider
\[
x_{t+n}=\sum_{j=0}^{n-1}a_jx_{t+j}-B_tx_t,
\qquad (c-r)I\preceq B_t=B_t^\top\preceq(c+r)I,
\qquad c>r\ge0.
\tag{17.1}
\]
Thus the uncertain gradient is evaluated at the oldest state and the remaining linear memory coefficients are fixed. Define
\[
P(z)=z^n-\sum_{j=0}^{n-1}a_jz^j,
\qquad
H(z)=\frac{P(z)-P(1)}{z-1},
\tag{17.2}
\]
where $H$ is a polynomial, including its value at $z=1$. For a nonzero $z=q e^{i\theta}$ satisfying $|P(z)+c|\le r$, put
\[
g_j(q,\theta)
=q^{n-1-j}-\sum_{k=j+1}^{n-1}a_kq^{k-1-j}e^{i(k-n)\theta},
\quad 0\le j< n,
\qquad
D_a(q,\theta)^2=\sum_{j=0}^{n-1}|g_j(q,\theta)|^2.
\tag{17.3}
\]
The empty sum is zero, so $g_{n-1}=1$ and $D_a\ge1$.

**Theorem 17.1 (explicit constant-history excitation).** In dimension $d\ge2$, if $H(z)\ne0$, then for every prescribed $v\ne0$ there is a single admissible rotating coefficient sequence for (17.1), independent of the horizon, which starts from $x_0=\cdots=x_{n-1}=v$ and satisfies
\[
\boxed{\quad
\|Y_t\|_2\ge\frac{|H(z)|}{D_a(q,\theta)}q^t\|v\|_2
\quad(t\ge0).
\quad}
\tag{17.4}
\]
If the linear memory is consistent in the elementary sense $\sum_ja_j=1$, then $H(z)\ne0$ at every nonzero feasible $z$. In that case
\[
|H(z)|=\frac{|P(z)|}{|z-1|}\ge\frac{c-r}{|z-1|}>0,
\tag{17.5}
\]
and every positive extremal disk-envelope rate has a direct constant-history witness. There is no hidden preparation segment. A nominal multiple root does not invalidate the result.

*Proof.* Set $w=-P(z)$ and define $B_*$ and $k$ as in Section 15.2. The co-rotating recurrence now has coefficients $a_jR^{j-n}$ and the extra term $-R^{-n}B_*$ at its oldest state. With $L=k^\top R^n$, its left companion eigenvector has blocks
\[
\ell_j=L\left(q^{n-1-j}I-
\sum_{k=j+1}^{n-1}a_kq^{k-1-j}R^{k-n}\right).
\tag{17.6}
\]
The intermediate companion equations telescope backward; the first equation is
\[
L\left(q^nI-\sum_{j=0}^{n-1}a_jq^jR^{j-n}+R^{-n}B_*\right)=0,
\]
which follows after multiplication by $R^n$ from $k^\top(B_*-W)=0$. Thus $\ell A=q\ell$, and its norm is $D_a$ by conformality of every polynomial in a planar rotation.

Substitution of $y_j=R^{-j}v$ gives the exact identity
\[
\sum_{j=0}^{n-1}\ell_jR^{-j}
=L R^{-(n-1)}H(qR).
\tag{17.7}
\]
To verify it, group the term with a fixed coefficient $a_k$: its contribution is
$-a_kR^{-(n-1)}\sum_{h=0}^{k-1}(qR)^h$, while the leading term is
$R^{-(n-1)}\sum_{h=0}^{n-1}(qR)^h$. Their sum is exactly the divided difference in (17.2). The row on the right of (17.7) has norm $|H(z)|$. Orient the plane so that this row applied to the prescribed $v$ equals $|H(z)|\|v\|_2$. The same left-eigenfunctional and Cauchy–Schwarz argument proves (17.4).

If $\sum a_j=1$, then $P(1)=0$. The point $z=1$ cannot be feasible because $|P(1)+c|=c>r$. Feasibility also gives $|P(z)|\ge c-r>0$. Hence (17.5) proves noncancellation. $\square$

For completeness, the established small-gain/rotating-realization argument extends verbatim to (17.1): its arbitrary-history joint spectral radius in $d\ge2$ is
\[
\max\{|z|:|P(z)+c|\le r\}.
\tag{17.8}
\]
For a radius $\gamma$ strictly above that maximum, the stable scalar transfer is $1/[P(\gamma\zeta)+c]$ and its gain times $r$ is less than one; finite input truncation proves the upper estimate without assuming the actual response is in $\ell_2$. The same $B_*$ realizes every nonzero feasible $z$ as a rotating geometric solution and proves the reverse inequality. If the maximum is zero, necessarily $r=0$ and the polynomial is $z^n$; the unique companion is nilpotent and the zero-rate statement is immediate. These are inherited robust-control ingredients, included to state the range of (17.4).

Consistency is a substantive condition for a universal constant-history assertion. For example,
\[
x_{t+2}=3x_{t+1}-2x_t
\]
has $P(z)=z^2-3z$, $c=2$, $r=0$, and arbitrary-history spectral radius $2$, but every constant history remains constant and has rate $1$. Here $H(z)=z-2$ vanishes at the extremal root. This is not a counterexample to the uncertain-history reachability argument when $r>0$; it shows why a uniform nonvanishing prefactor through $r=0$ needs a noncancellation hypothesis.

The divided-difference identity (17.7), its automatic nonvanishing under consistency, and its quantitative rate witness give the reusable extension stated here; neither small-gain losslessness nor basic companion-matrix algebra is claimed as a new general method.


## Appendix A. A finite-truncation small-gain upper bound

This appendix supplies an alternative proof of the upper bound in Theorem 2.1. The method is standard small-gain reasoning [R1–R2]; the finite-truncation step is included to avoid assuming the unknown trajectory is already in $\ell_2$.

Fix $\gamma>Q(c,r)$. Write $B_t=cI+E_t$, so $\|E_t\|_2\le r$. Let $y_t=\gamma^{-t}x_t$ and $w_t=y_{t-1}$. Then
$$
\gamma^2w_{t+2}-\gamma w_{t+1}+cw_t=u_t,
\qquad u_t=-E_tw_t,
\tag{A.1}
$$
with initial values $w_0=\gamma x_{-1}$, $w_1=x_0$.

The nominal scalar system in (A.1) has transfer function
$$
G_\gamma(\zeta)=\frac1{p(\gamma\zeta)}.
\tag{A.2}
$$
All its poles are inside the unit disk because every root of $p$ belongs to $\Omega(c,r)$. Its free response $w^{\rm free}$ is square summable and satisfies
$\|w^{\rm free}\|_{\ell_2}\le C_0\|X_0\|_2$, for a finite constant depending on $c,\gamma$. The zero-state convolution operator has induced $\ell_2$ gain
$$
K_\gamma=\max_{|\zeta|=1}|G_\gamma(\zeta)|
=\frac1{\min_\theta|p(\gamma e^{i\theta})|}.
\tag{A.3}
$$
This follows from the Fourier/Parseval identity for the stable scalar convolution operator; the same gain applies componentwise in any dimension. Since the circle of radius $\gamma$ is outside $\Omega(c,r)$, one has $rK_\gamma<1$.

For an arbitrary integer $N\ge0$, use the actual trajectory to define a finitely supported input
$$
u_t^{(N)}=
\begin{cases}
-E_tw_t,&0\le t\le N,\\
0,&t>N.
\end{cases}
\tag{A.4}
$$
Let $w^{(N)}$ solve the nominal system with this input and the same initial values. Causality implies that $w^{(N)}$ and the actual $w$ agree through index $N$ (indeed through $N+2$). Consequently,
$$
\begin{aligned}
\|w_{0:N}\|_{\ell_2}
&\le \|w^{(N)}\|_{\ell_2}\\
&\le C_0\|X_0\|_2+K_\gamma\|u^{(N)}\|_{\ell_2}\\
&\le C_0\|X_0\|_2+rK_\gamma\|w_{0:N}\|_{\ell_2}.
\end{aligned}
\tag{A.5}
$$
Thus every finite prefix is bounded by
$$
\|w_{0:N}\|_{\ell_2}
\le\frac{C_0}{1-rK_\gamma}\|X_0\|_2,
\tag{A.6}
$$
uniformly in $N$ and in the switching sequence. In particular every $w_t$ is uniformly bounded. Rescaling gives $\|X_t\|_2\le C_\gamma\gamma^t\|X_0\|_2$, and therefore $\widehat\rho_d(c,r)\le\gamma$. Letting $\gamma\downarrow Q(c,r)$ proves the upper bound in all dimensions.

## References and source-verification boundary

**[R1]** Laurent Lessard, Benjamin Recht, and Andrew Packard. “Analysis and Design of Optimization Algorithms via Integral Quadratic Constraints.” *SIAM Journal on Optimization* 26(1), 57–95, 2016. DOI: [10.1137/15M1009597](https://doi.org/10.1137/15M1009597). Inspected primary manuscript: [arXiv:1408.3595](https://arxiv.org/html/1408.3595v7). Relevant inspected material: time-varying sector IQCs, convergence-rate certificates, and the distinction between sector and stronger objective consistency constraints.

**[R2]** Bin Hu and Laurent Lessard. “Control Interpretations for First-Order Optimization Methods.” *American Control Conference*, 3114–3119, 2017. DOI: [10.23919/ACC.2017.7963426](https://doi.org/10.23919/ACC.2017.7963426). Primary author manuscript: [PDF](https://laurentlessard.com/public/acc17_cint.pdf); [arXiv:1703.01670](https://arxiv.org/abs/1703.01670). Used here for the established small-gain/control interpretation, not for a claim that every neighboring recurrence has been exhaustively excluded.

**[R3]** Bryan Van Scoy and Laurent Lessard. “Integral Quadratic Constraints: Exact Convergence Rates and Worst-Case Trajectories.” *IEEE Conference on Decision and Control*, 7677–7682, 2019. DOI: [10.1109/CDC40024.2019.9029588](https://doi.org/10.1109/CDC40024.2019.9029588). Inspected primary author manuscript: [PDF](https://laurentlessard.com/public/cdc19_counter-iqc.pdf); [arXiv:1903.07668](https://arxiv.org/abs/1903.07668). Relevant inspected material: exact IQC rates and orthogonal worst-case trajectory constructions under stated technical assumptions.

**[R4]** Miller, Jakob, Scherer, and Iannelli. “Analysis and Synthesis of Switched Optimization Algorithms.” *Nonlinear Analysis: Hybrid Systems* 62, 101788, 2026. DOI: [10.1016/j.nahs.2026.101788](https://doi.org/10.1016/j.nahs.2026.101788). Inspected primary preprint: [arXiv:2510.21490](https://arxiv.org/pdf/2510.21490). The comparison concerns the inspected preprint model; the journal full text was not independently inspected.

**[R5]** Jakob and Iannelli. “A Linear Parameter-Varying Framework for the Analysis of Time-Varying Optimization Algorithms.” [arXiv:2501.07461](https://arxiv.org/pdf/2501.07461), inspected version 4, 2026. Relevant inspected material: parameter-driven objective variation, LPV descriptions, and IQC tracking bounds. No journal DOI is asserted here.

**[R6]** De Iuliis, D’Innocenzo, Germani, and Manes. “Stability conditions for linear discrete-time switched systems in block companion form.” *IET Control Theory & Applications* 14, 3107–3115, 2020. DOI: [10.1049/iet-cta.2020.0754](https://doi.org/10.1049/iet-cta.2020.0754). Primary publication: [article](https://ietresearch.onlinelibrary.wiley.com/doi/full/10.1049/iet-cta.2020.0754). Relevant inspected material: block companion structure, positivity-based exact conditions, and sufficient conditions beyond that setting.

**[R7]** Li Qiu. “On the robustness of symmetric systems.” *Systems & Control Letters* 27(3), 187–190, 1996. DOI: [10.1016/0167-6911(95)00064-X](https://doi.org/10.1016/0167-6911(95)00064-X). Primary sources: [publisher record](https://www.sciencedirect.com/science/article/pii/016769119500064X), [author journal PDF](https://eeqiu.people.ust.hk/wp-content/uploads/2021/04/On-the-Robustness-of-Symmetric-Systems.pdf). The research review inspected the journal text, including its stated extension scope; the publisher abstract independently confirms the dynamic-versus-parametric distinction.

**[R8]** Fabian Wirth. “On the calculation of time-varying stability radii.” *International Journal of Robust and Nonlinear Control* 8(12), 1043–1058, 1998. DOI: 10.1002/(SICI)1099-1239(1998100)8:12<1043::AID-RNC364>3.0.CO;2-H. Primary sources: [publisher record](https://onlinelibrary.wiley.com/doi/pdf/10.1002/%28SICI%291099-1239%281998100%298%3A12%3C1043%3A%3AAID-RNC364%3E3.0.CO%3B2-H), [author PDF](https://www.fim.uni-passau.de/fileadmin/dokumente/fakultaeten/fim/lehrstuhl/wirth/Publikationen/TVStabrad.pdf). Verified coverage is the publisher abstract and indexed introduction. The PDF text extraction is poorly encoded; exhaustive proof-level inspection is not claimed.

**[R9]** Wuwei Wu, Jie Chen, Mihailo R. Jovanović, and Tryphon T. Georgiou. “Tannenbaum's gain-margin optimization meets Polyak's heavy-ball algorithm.” *IEEE Transactions on Automatic Control* 71(9), 5817–5832, 2026. DOI: [10.1109/TAC.2026.3678501](https://doi.org/10.1109/TAC.2026.3678501). Inspected primary manuscript: [arXiv:2409.19882v3](https://arxiv.org/pdf/2409.19882), 27 pages. Relevant material: fixed-Hessian gain-margin formulations, the Section 4.4 online model, and the Section 6 circle-criterion design results.


**[R10]** Vincent D. Blondel, Mert Gürbüzbalaban, Alexandre Megretski, and Michael L. Overton. “Explicit Solutions for Root Optimization of a Polynomial Family With One Affine Constraint.” *IEEE Transactions on Automatic Control* 57(12), 3078–3089, 2012. DOI: [10.1109/TAC.2012.2202069](https://doi.org/10.1109/TAC.2012.2202069). Inspected [author-hosted journal PDF](https://cs.nyu.edu/~overton/papers/pdffiles/affpolyIEEEAC.pdf): nominal global root optimization and the discussion of multiple-root fragility.

**[R11]** Julia Eaton, Sara Grundel, Mert Gürbüzbalaban, and Michael L. Overton. “Polynomial root radius optimization with affine constraints.” *Mathematical Programming* 165(2), 509–528, 2017. DOI: [10.1007/s10107-016-1092-5](https://doi.org/10.1007/s10107-016-1092-5). Inspected [author-hosted publication PDF](https://cs.nyu.edu/~overton/papers/pdffiles/PolyRootRadOptAffConPublished.pdf): introduction and active-root theorem with its assumptions. The comparison concerns nominal coefficient-constrained optimization.

**[R12]** James V. Burke, Adrian S. Lewis, and Michael L. Overton. “Optimization and Pseudospectra, with Applications to Robust Stability.” *SIAM Journal on Matrix Analysis and Applications* 25(1), 80–104, 2003. DOI: [10.1137/S0895479802402818](https://doi.org/10.1137/S0895479802402818). Inspected primary material includes the publisher record, author full text and posted corrigendum; the secondary source audit identifies the relevant Theorem 7.4 and Corollary 8.4. This supports the classical status of multiplicity-dependent sensitivity, without identifying it with the new global retuning conclusion.

**[R13]** Yossi Arjevani, Ohad Shamir, and Nathan Srebro. “A Tight Convergence Analysis for Stochastic Gradient Descent with Delayed Updates.” *Proceedings of Machine Learning Research* 117, 111–132, 2020. Primary [paper and full text](https://proceedings.mlr.press/v117/arjevani20a.html). The inspected model is a fixed quadratic objective with delayed updates; its guarantees should not be conflated with arbitrary changing curvature.

**[R14]** Mert Gürbüzbalaban. “Robustly Stable Accelerated Momentum Methods with a Near-Optimal L2 Gain and H∞ Performance.” *Mathematics of Operations Research*, published online 5 December 2025. DOI: [10.1287/moor.2023.0321](https://doi.org/10.1287/moor.2023.0321). Publisher metadata and the [author preprint](https://arxiv.org/pdf/2309.11481), inspected version 5, were checked; the final journal typeset text was not read in full. Relevant material includes the nonnegative momentum/extrapolation parameter range, explicit gain analysis and structured stability-radius formulation. No exhaustive equivalence exclusion against an inaccessible final proof is claimed.


The statements in Sections 2–8 and 11–17 are proved within this manuscript. The references establish the surrounding methods and comparison boundary; they are not substitutes for the displayed proofs or for an independent novelty review.

**[R15]** M. M. Kipnis and V. V. Malygina. “The Stability Cone for a Matrix Delay Difference Equation.” *International Journal of Mathematics and Mathematical Sciences*, 2011, Article 860326, 15 pages. DOI: [10.1155/2011/860326](https://doi.org/10.1155/2011/860326). The publisher full text, particularly Theorem 2.2 and its boundary argument, was inspected. It establishes the relevant complex-coefficient stability oval; that geometry is not claimed as new here.

**[R16]** Carsten Scherer and Christian Ebenbauer. “Convex Synthesis of Accelerated Gradient Algorithms.” *SIAM Journal on Control and Optimization* 59(6), 4615–4645, 2021. DOI: [10.1137/21M1398598](https://doi.org/10.1137/21M1398598). Publisher metadata and the [author preprint](https://arxiv.org/pdf/2102.06520) were inspected, including delayed-gradient synthesis in Section 5.4.2. The comparison concerns the inspected preprint, rather than an inaccessible final proof.

**[R17]** Hesameddin Mohammadi, Samantha Samuelson, and Mihailo R. Jovanović. “Transient Growth of Accelerated Optimization Algorithms.” *IEEE Transactions on Automatic Control* 68(3), 1823–1830, 2023. DOI: [10.1109/TAC.2022.3162154](https://doi.org/10.1109/TAC.2022.3162154). The [author-hosted published PDF](https://viterbi-web.usc.edu/~mihailo/papers/mohsamjovTAC23.pdf) was inspected, including its transient and initialization theorems. This is prior art for quantitative transient analysis; the specific arbitrary-switching constant-history witness here has different quantifiers.

**[R18]** Abdelsamed, Gramlich, Ebenbauer, and Scherer. “Synthesis of the Transient Behaviour of Optimization Algorithms for Strongly Convex Objective Functions.” [arXiv:2610.23206](https://arxiv.org/abs/2610.23206), version 1, October 2026. Only the primary abstract was accessible in the source check; it covers finite-horizon transient synthesis with IQCs and delayed-gradient applications. No proof-level equivalence exclusion against its full text is claimed.

**[R19]** Mert Gürbüzbalaban, M. Hamza Rafi, Necdet Serhat Aybat, and Waheed U. Bajwa. “DREAM: Delay-Resistant Acceleration with Momentum.” [arXiv:2610.37444](https://arxiv.org/abs/2610.37444), October 2026. The [author publication record](https://mert-g.org/publications/gurbuzbalaban2026dream/) and [author explanation](https://mert-g.org/blog/2026-10-acceleration-with-stale-gradients/) were inspected. The full paper was unavailable in this check. Its fixed-objective accelerated method is a recent neighbor, not a source for an asserted global novelty exclusion.

**[R20]** Jared Miller, Carsten Scherer, Fabian Jakob, and Andrea Iannelli. “Structure, Analysis, and Synthesis of First-Order Algorithms.” [arXiv:2603.24795](https://arxiv.org/abs/2603.24795), 2026. The [author-hosted manuscript](https://jarmill.github.io/assets/pdf/structure_optimization.pdf) was inspected for the IQC synthesis and delayed-gradient setting. Its general synthesis framework is not presented as new here; no formal journal publication metadata is asserted.
