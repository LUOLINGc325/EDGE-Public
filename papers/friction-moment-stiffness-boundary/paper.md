# Finite relaxation data and the boundedness of frictional instability thresholds

## Abstract

A fitted friction law may predict a finite critical stiffness even when other positive state spectra with exactly the same measured relaxation values predict arbitrarily large thresholds. We characterize this ambiguity for a quasi-static linear rate-and-state model, with known direct effect $a>0$, known total relaxation weight $B>a$, and any finite number of exact, equally spaced relaxation samples. After the change of variable $x=\exp(-\lambda t)$, let $\delta_*$ be the largest mass that the resulting compact moment fibre permits at $x=0$. We prove that the critical stiffness is uniformly bounded over all compatible finite positive-rate spectra if and only if $\delta_*\le a$, including equality. Classical endpoint moment formulas make this criterion computable from a finite Hankel matrix. A nonnegative-polynomial estimate supplies an explicit finite stiffness bound; on the other side we preserve every sample exactly while a finite fast mode makes the stiffness diverge linearly. Singular, physically realizable moment data are treated separately and identify a unique finite spectrum. The statements concern small perturbations about a fixed positive sliding velocity, known coefficients, ideal relaxation observations and quasi-static finite-dimensional dynamics. A sharp universal one-sample bound, a critical-frequency counterexample, a common noisy-data certificate and an eventual-certification result sharpen the classification. They do not assert nonlinear fault stability or earthquake prediction.

## 1. Scientific question and prior work

Rate-and-state friction relates a direct velocity response to evolving internal states. The classical stability theory of Rice and Ruina [R1], Ruina [R2], and Gu, Rice, Ruina and Tse [R3] provides critical-stiffness conditions when the constitutive dynamics are specified. These stability equations are background, not contributions claimed here.

There remains a different inverse question: when do finitely many relaxation measurements justify a stiffness bound uniformly over every positive finite state spectrum compatible with the data? A successful low-order fit alone does not answer that question. Ikari and Roesner [R4] compare one- and two-state inversions for a particular Nankai fault-zone sample. Their observed agreement in critical stiffness is explicitly restricted to that dataset. Our result neither contradicts that observation nor treats a finite, large velocity step as automatically identical to the ideal linear response used below.

The physical relevance of the inferred stability boundary is illustrated by Im, Saffer, Marone and Avouac [R5], who connect velocity-dependent friction, simulations, experiments and slow-slip observations. Our question is narrower: it fixes the operating velocity and asks what finite relaxation data can certify without selecting a number of positive modes. We do not reproduce the empirical scope of that work.

Nonuniqueness in frictional inversion is itself established: Bhattacharya, Rubin and Beeler [R9] show that relaxation fits can leave the Nagata-law parameter only lower-bounded, with related constitutive parameters reproducing Slip-law behaviour. That result concerns different state laws and parameter tradeoffs. The present question fixes $a,B$ and classifies an entire positive finite-spectrum fibre from finitely many samples; we do not claim that inverse nonuniqueness is new.

Finite exponential-relaxation inverse problems and bounds over compatible spectra have a long history, including Whittall and MacKay [R6]. Endpoint maximal mass, positive-polynomial certificates and Christoffel functions are also classical [R7,R8]. We use those tools explicitly as prior mathematics. The proposed contribution is the exact connection between endpoint mass and boundedness of the implicitly defined frictional stiffness functional, especially the equality case and exact-data divergent finite-mode constructions.

## 2. Model and mathematical objects

Fix a sampling interval $t>0$ and known coefficients $0< a< B$. A physical spectrum in this paper is a finite list

$$
\mu=\{(b_i,\lambda_i):1\le i\le m\},
\qquad b_i>0,\quad 0<\lambda_i<\infty,\quad \sum_i b_i=B.
\tag{2.1}
$$

The number $m$ is unrestricted. Duplicate rates can be combined. Integrals against $\mu$ below mean finite weighted sums, unless a different compact moment representation is explicitly specified.

Define the ideal relaxation tail

$$
H_\mu(s)=\sum_i b_i e^{-\lambda_i s},\qquad s\ge0.
\tag{2.2}
$$

For an ideal small velocity step of amplitude $\Delta v$, the linearised friction response divided by $\Delta v$ is $a-B+H_\mu(s)$; thus $H_\mu$ is the relaxation tail above the final steady response. For a perturbation $v=\dot u$ in sliding velocity, take internal states

$$
\dot z_i=\lambda_i(v-z_i),\qquad
k u+a v-\sum_i b_i z_i=0.
\tag{2.3}
$$

The coefficients $a,b_i$ have been expressed in consistent linear-response units; they need not numerically equal dimensionless logarithmic-friction parameters from an unnormalised experiment. For example, linearisation at velocity $V_0$ supplies the usual factors of normal stress and $V_0^{-1}$.

**Lemma 2.1 (critical frequency and stiffness).** There is a unique $\omega_\mu>0$ satisfying

$$
\sum_i b_i\frac{\lambda_i^2}{\lambda_i^2+\omega_\mu^2}=a.
\tag{2.4}
$$

Set

$$
\kappa(\mu)=
\sum_i b_i\frac{\lambda_i\omega_\mu^2}{\lambda_i^2+\omega_\mu^2}.
\tag{2.5}
$$

Then $0<\kappa(\mu)<\infty$. The finite-dimensional system (2.3) is asymptotically stable for $k>\kappa(\mu)$ and unstable for $0< k<\kappa(\mu)$; at equality it has a simple imaginary conjugate pair.

*Proof.* The sum in (2.4) is continuous and strictly decreasing in $\omega>0$, with limits $B$ and $0$. Each term in (2.5) is positive and at most $b_i\omega/2$.

Away from its negative poles, the characteristic equation is

$$
F(s)=k+as-\sum_i\frac{b_i\lambda_i s}{s+\lambda_i}=0.
\tag{2.6}
$$

At $s=i\omega$, its imaginary and real parts are exactly (2.4) and $k=\kappa$. Zero cannot be a root for $k>0$. At the critical pair,

$$
\operatorname{Re}F'(i\omega)=
2\sum_i\frac{b_i\lambda_i^2\omega^2}{(\lambda_i^2+\omega^2)^2}>0.
\tag{2.7}
$$

Thus the roots are simple and
$\operatorname{Re}(ds/dk)=\operatorname{Re}(-1/F')<0$.
For $\operatorname{Re}s\ge0$,

$$
\operatorname{Re}\left(-as+\sum_i
\frac{b_i\lambda_i s}{s+\lambda_i}\right)
\le\sum_i b_i\lambda_i.
$$

Consequently $k>\sum_i b_i\lambda_i$ excludes every right-half-plane root. Multiplying (2.6) by the fixed pole denominator gives a polynomial of fixed degree and positive leading coefficient independent of $k$. Its roots vary continuously on every compact $k$-interval; no root escapes to infinity there. The only possible imaginary-axis crossing for $k>0$ is the unique pair above, which crosses left as $k$ increases. This proves both strict regimes. Combining repeated rates removes redundant stable modes and changes none of these conclusions. $\square$

The full stability statement above is finite dimensional. No assertion about arbitrary infinite-dimensional memory semigroups is needed.

## 3. Data fibres and the exact classification

For an integer $n\ge1$, the observed data are

$$
y_0=B,\qquad y_j=H_\mu(jt),\quad 1\le j\le n.
\tag{3.1}
$$

Assume at least one spectrum (2.1) realises these data. Write $\mathcal M(y)$ for all such finite positive-rate spectra.

Let

$$
v_n(x)=(1,x,\ldots,x^n)^T,\qquad
C_n=\operatorname{cone}\{v_n(x):0\le x\le1\}.
\tag{3.2}
$$

The cone consists of finite nonnegative atomic moment combinations. Its section with fixed zeroth coordinate $B$ is compact, being $B$ times the convex hull of a compact curve in finite dimension. A conical Caratheodory reduction uses at most $n+1$ nodes. Define

$$
\delta_*(y)=\max\{\beta\ge0:y-\beta v_n(0)\in C_n\}.
\tag{3.3}
$$

Equivalently this is the largest $x=0$ mass of a compact-interval representation of $y$. The maximum is attained by compactness. The endpoint $x=0$ is a mathematical compactification of unbounded relaxation rate; it is never used as an allowed physical mode.

**Theorem 3.1 (finite-data stiffness boundary).** For every physically realizable $y$ as in (3.1),

$$
\boxed{\sup_{\mu\in\mathcal M(y)}\kappa(\mu)<\infty
\quad\Longleftrightarrow\quad \delta_*(y)\le a.}
\tag{3.4}
$$

If $\delta_*>a$, every fixed $\beta\in(a,\delta_*)$ admits a family of compatible spectra with at most $2n+3$ finite positive-rate modes such that

$$
\frac{\omega_{\mu_L}}L\longrightarrow\sqrt{\frac{\beta-a}{a}},
\qquad
\kappa(\mu_L)=(\beta-a)L+\sum_i w_i\lambda_i+O(L^{-1}).
\tag{3.5}
$$

All samples and $a,B$ are exactly unchanged for each sufficiently large finite $L$.

We prove the theorem in Sections 4--6. The value $\delta_*$ is a threshold for existence of some uniform finite bound, not the exact largest possible stiffness.

## 4. Computing the endpoint mass

Put $d=\lfloor n/2\rfloor$ and $v_d(x)=(1,x,\ldots,x^d)^T$. For even and odd $n$, respectively, define

$$
A(y)=
\begin{cases}
(y_{i+j})_{0\le i,j\le d},&n=2d,\\
(y_{i+j}-y_{i+j+1})_{0\le i,j\le d},&n=2d+1.
\end{cases}
\tag{4.1}
$$

All moment identities in this section are classical; a short constructive proof is included to make the dependency explicit.

**Proposition 4.1 (interior data).** For physically realizable data with $A(y)$ positive definite,

$$
\delta_*=\frac1{e_0^T A^{-1}e_0},
\qquad
q(x)=\frac{v_d(x)^TA^{-1}e_0}{e_0^TA^{-1}e_0},
\tag{4.2}
$$

where $e_0=(1,0,\ldots,0)^T$. The polynomial

$$
p(x)=
\begin{cases}
q(x)^2,&n=2d,\\
(1-x)q(x)^2,&n=2d+1
\end{cases}
\tag{4.3}
$$

has degree at most $n$, satisfies $p(0)=1$, is nonnegative on $[0,1]$, and has moment functional

$$
L_y(p):=\sum_{j=0}^n p_jy_j=\delta_*.
\tag{4.4}
$$

Such a $y$ is an interior point of $C_n$.

*Proof.* A physical representation has nodes in $(0,1)$. Its Gram matrix (4.1) is positive definite exactly when there are at least $d+1$ distinct nodes: the weights in the odd case are multiplied by $1-x>0$. A nonzero polynomial nonnegative on $[0,1]$ has every interior root of even multiplicity. Therefore no such polynomial of degree at most $n$ can vanish at all these nodes. A supporting functional for a boundary point of $C_n$ would be precisely such a polynomial, so $y$ is interior.

The coefficient vector of $q$ uniquely minimises $c^TAc$ under $c_0=1$; completing the positive quadratic form gives (4.2) and value $\delta$. For even $n$, its stationarity says $L_y(xq r)=0$ for every polynomial $r$ of degree at most $d-1$. For odd $n$, it says $L_y(x(1-x)q r)=0$.

When $d\ge1$, $q$ has exactly $d$ distinct simple roots in $(0,1)$. Indeed, if it had fewer sign-changing interior roots, multiply their linear factors to obtain $r$ of degree at most $d-1$. After choosing its sign, $xqr$, or $x(1-x)qr$, would be a nonzero nonnegative polynomial of degree at most $n$, contradicting strict positivity of the interior moment functional. This also rules out $\deg q< d$. The case $d=0$ is immediate.

For even $n$, use the $d+1$ nodes consisting of $0$ and the roots of $q$. Division of any degree-$2d$ polynomial by $xq$, followed by the stationarity identity and interpolation of the remainder, gives a quadrature exact through degree $2d$. Every weight equals $L_y(\ell_i^2)>0$, where $\ell_i$ is the fundamental interpolation polynomial. Its weight at zero is $L_y(q^2)=\delta$.

For odd $n$, use $0,1$ and the $d$ roots of $q$. Division by $x(1-x)q$ gives exactness through degree $2d+1$. Positivity of the endpoint weights follows by applying exactness to

$$
(1-x)q(x)^2,\qquad xq(x)^2/q(1)^2.
$$

For an interior root $r_i$, apply exactness to

$$
\frac{x(1-x)}{r_i(1-r_i)q'(r_i)^2}
\left(\frac{q(x)}{x-r_i}\right)^2.
$$

Each polynomial is nonnegative, is one at its designated node and zero at the others, and has degree at most $n$. Thus every weight is positive, and again the zero-node weight is $\delta$.

Finally every compact representation has zero-node mass at most $L_y(p)=\delta$, since $p\ge0$ and $p(0)=1$. The quadrature attains this upper bound. $\square$

**Proposition 4.2 (singular physical data).** If $A(y)$ is singular and the physical fibre is nonempty, then $\delta_*=0$ and there is a unique positive-rate spectrum after duplicate rates are combined.

*Proof.* A nonzero kernel polynomial of degree at most $d$ must vanish at every physical node. There are therefore at most $d$ distinct physical nodes $x_1,\ldots,x_r$. Set

$$
p(x)=\prod_{i=1}^r(1-x/x_i)^2.
\tag{4.5}
$$

It has degree at most $2d\le n$, value one at zero, and $L_y(p)=0$. Any compact representation of $y$ is consequently supported on these same interior nodes; both endpoints are excluded. The first $r$ moments determine all weights by an invertible Vandermonde matrix. This proves uniqueness and zero endpoint mass. $\square$

The singular branch must be used instead of an inverse-matrix formula. No arbitrary endpoint-supported data are admitted as physical data.

## 5. Polynomial control of the stiffness, including equality

**Theorem 5.1 (certificate-to-stiffness estimate).** Suppose a polynomial $p$ of degree at most $n$ satisfies

$$
p\ge0\text{ on }[0,1],\quad p(0)=1,\quad
0\le\delta:=L_y(p)\le a.
\tag{5.1}
$$

For any compatible spectrum define $r_i=(1-p(e^{-\lambda_i t}))_+$ and

$$
M_j=\sum_i b_i r_i\lambda_i^j,\qquad j=1,2.
\tag{5.2}
$$

Then

$$
\boxed{\kappa(\mu)\le M_1+\sqrt{\delta M_2}.}
\tag{5.3}
$$

If $p(x)=1+\sum_{j=1}^n c_jx^j$ and $S=\sum_{j=1}^n|c_j|$, a data-only bound is

$$
\boxed{\kappa(\mu)\le
\frac{BS+2\sqrt{\delta BS}}{e\,t}.}
\tag{5.4}
$$


*Proof.* Abbreviate

$$
g_i=\frac{\lambda_i^2}{\lambda_i^2+\omega^2},\qquad
h_i=1-g_i,\qquad p_i=p(e^{-\lambda_i t}).
$$

The frequency equation gives $\sum_i b_i g_i=a$. Therefore

$$
\sum_i b_i p_i h_i
=\delta-\sum_i b_i p_i g_i
\le \sum_i b_i(1-p_i)g_i
\le M_2/\omega^2.
\tag{5.5}
$$

Also $\sum_i b_i p_i g_i\le\delta$. Weighted Cauchy--Schwarz and
$\lambda_i^2h_i=\omega^2g_i$ imply

$$
\sum_i b_i p_i\lambda_i h_i
\le
\left(\sum_i b_i p_i h_i\right)^{1/2}
\left(\sum_i b_i p_i\lambda_i^2h_i\right)^{1/2}
\le\sqrt{\delta M_2}.
$$

The remaining sum $\sum_i b_i(1-p_i)\lambda_i h_i$ is at most $M_1$. This proves (5.3).

For $0\le x\le1$, $(1-p(x))_+\le Sx$. Elementary one-variable maximisation gives

$$
\sup_{\lambda>0}\lambda e^{-\lambda t}=\frac1{et},
\qquad
\sup_{\lambda>0}\lambda^2 e^{-\lambda t}=\frac4{e^2t^2}.
$$

Hence $M_1\le BS/(et)$ and $M_2\le4BS/(e^2t^2)$, proving (5.4). No strict inequality $\delta< a$ was used. $\square$

Propositions 4.1--4.2 supply a certificate with $\delta=\delta_*$. This establishes the bounded half of Theorem 3.1, including $\delta_*=a$. The coefficient bound is explicit and finite but is not claimed to be an optimal stiffness bound for fixed data.

## 6. Exact-data fast-mode constructions

**Lemma 6.1 (interior positive representation).** Every interior $z\in C_n$ has a finite representation using only nodes in $(0,1)$, with strictly positive weights, including $n+1$ specified distinct interior nodes.

*Proof.* Pick the specified nodes $u_0,\ldots,u_n$. Their moment columns form an invertible Vandermonde matrix $V$. Since $z$ is interior, subtracting a sufficiently small $c\sum_jv_n(u_j)$, with $c>0$, leaves a point of $C_n$. Represent the remainder by at most $n+1$ nodes. Move any endpoint nodes slightly into the open interval. The resulting moment error tends to zero. Correct that error by changing the original $n+1$ weights through $V^{-1}$; for a sufficiently small move each correction has magnitude below $c/2$. All weights remain positive. There are at most $2n+2$ nodes before duplicates are combined. $\square$

Now suppose $\delta_*>a$ and fix $\beta\in(a,\delta_*)$. Singular data have $\delta_*=0$, so $y$ is interior. The residual vector $z=y-\beta v_n(0)$ is interior: it is the convex combination

$$
z=(1-\beta/\delta_*)y+
(\beta/\delta_*)[y-\delta_*v_n(0)],
\tag{6.1}
$$

with positive coefficient on the interior point $y$.

Use Lemma 6.1 to fix a positive internal representation

$$
z=\sum_i w_iv_n(u_i)
$$

containing a chosen invertible $n+1$-column matrix $V$. With
$\varepsilon_L=e^{-Lt}$, correct only those basis weights by

$$
\Delta w(L)=-\beta V^{-1}
[v_n(\varepsilon_L)-v_n(0)].
\tag{6.2}
$$

Each correction is $O(e^{-Lt})$, and all weights are positive for sufficiently large $L$. Set

$$
\mu_L=\beta\delta_L+
\sum_i[w_i+\Delta w_i(L)]\delta_{\lambda_i},
\qquad \lambda_i=-t^{-1}\log u_i,
\tag{6.3}
$$

where uncorrected weights have $\Delta w_i=0$. Equation (6.2), including its zeroth component, proves exact preservation of every $y_j$. There are at most $2n+3$ modes and every rate is finite and strictly positive.

The frequency equation reads

$$
a=\frac{\beta L^2}{L^2+\omega_L^2}
+\sum_i\frac{[w_i+\Delta w_i(L)]\lambda_i^2}
{\lambda_i^2+\omega_L^2}.
\tag{6.4}
$$

The first term alone implies
$\omega_L^2\ge(\beta/a-1)L^2$. The remaining sum is therefore $O(L^{-2})$. Solving for $\omega_L/L$ gives (3.5)'s first limit. Reusing (6.4), the fast contribution to stiffness equals

$$
\frac{\beta L\omega_L^2}{L^2+\omega_L^2}
=(\beta-a)L+
L\sum_i\frac{[w_i+\Delta w_i(L)]\lambda_i^2}
{\lambda_i^2+\omega_L^2}
=(\beta-a)L+O(L^{-1}).
$$

The slow contribution is
$\sum_iw_i\lambda_i+O(L^{-2})+O(e^{-Lt})$.
This proves the asserted expansion and the unbounded half of Theorem 3.1. $\square$

## 7. Low-order implications and a measurement example

For one positive-time sample,

$$
\delta_1=B-y_1.
\tag{7.1}
$$

For two,

$$
\delta_2=B-\frac{y_1^2}{y_2},
\tag{7.2}
$$

with the value zero in the singular single-rate case as well. Physical feasibility ensures $y_2>0$. Thus

$$
\boxed{y_1^2\ge(B-a)y_2}
\tag{7.3}
$$

is the exact two-sample boundedness criterion.

For example, let $B=1$, $a=3/10$, $y_1=1/2$, and $y_2=29/100$, realised by nodes $x=3/10,7/10$ with weights $1/2,1/2$. The first sample alone gives $\delta_1=1/2>a$, so its entire data fibre has unbounded stiffness. The second gives

$$
\delta_2=1-\frac{25}{29}=\frac4{29}<\frac3{10}.
$$

It therefore certifies a finite bound for every spectrum compatible with both observations. The experiment has acquired an invariant guarantee, not merely an improved fit.

The result remains an ideal-model statement. It does not infer the known direct effect from the same late-time samples, remove an instrument response, or address signed modal weights.

## 8. Sharp certification from one sample

The first-sample condition $H_\mu(t)\ge B-a$ has a sharper quantitative consequence than the general coefficient bound.

**Theorem 8.1 (sharp universal one-sample bound).** If $r=H_\mu(t)\ge B-a$, then

$$
\boxed{\kappa(\mu)\le\frac{B}{e\,t}.}
\tag{8.1}
$$

The constant $1/e$ is optimal over all allowed $a,B,t$ and spectra. Equality occurs precisely when all rates equal $1/t$ and $a/B=1-1/e$. For $0< r< B-a$, the same $a,B,r$ allow unbounded stiffness, already with two finite rates.

*Proof.* Appendix A proves, for $x,u>0$,

$$
\frac{xu}{x^2+u}
\le\frac1e+(e-1)u\left[\frac{u}{x^2+u}-e^{-x}\right],
\tag{8.2}
$$

with equality exactly at $x=1,\ u=1/(e-1)$. Substitute $x=\lambda_i t$, $u=(\omega t)^2$, and sum with weights $b_i$. Since
$\sum_i b_i\omega^2/(\lambda_i^2+\omega^2)=B-a$,

$$
t\kappa\le B/e+(e-1)(\omega t)^2(B-a-r).
\tag{8.3}
$$

This proves the bound and its stated equality conditions. A single rate $1/t$, with $a=B(1-1/e)$, attains it.

For unboundedness, fix $a<\beta< B-r$, set the fast rate to $L$, and choose the remaining rate by

$$
e^{-\lambda_Lt}=
\frac{r-\beta e^{-Lt}}{B-\beta}.
\tag{8.4}
$$

For sufficiently large $L$ the right-hand side is in $(0,1)$; the weights are $\beta,B-\beta$. These two rates preserve $B,r$ exactly. Their slow rate tends to a strictly positive finite limit, and the argument of Section 6 gives $\kappa/L\to\beta-a$. $\square$

There is also a data-dependent enhancement. Put $\Delta=r-(B-a)\ge0$. Weighted Cauchy--Schwarz yields

$$
\kappa^2\le a(B-a)\omega^2.
\tag{8.5}
$$

Combining this with (8.3), solving the resulting quadratic inequality, and using its continuous form at $\Delta=0$, gives

$$
\boxed{\kappa\le
\frac{2B/(et)}
{1+\sqrt{1+4(e-1)B\Delta/[e\,a(B-a)]}}.}
\tag{8.6}
$$

This improvement is not claimed to be the exact optimum for every fixed triple $(a,B,r)$.

For completeness, the frequency has a different sharp universal constant under the same first-sample condition:

$$
\omega t\le C_\omega,\qquad
C_\omega=\max_{z>0}\frac{z}{\sqrt{e^z-1}}
\approx0.80474234.
\tag{8.7}
$$

Indeed, if $\omega t>C_\omega$, then
$e^{-z}<(\omega t)^2/[z^2+(\omega t)^2]$ for every $z>0$; summing contradicts $r\ge B-a$. At the unique positive maximiser $z_*$ of $z^2/(e^z-1)$, take a single rate $z_*/t$ and choose $a/B=1-e^{-z_*}$. This gives equality. The maximiser is characterised by $2(1-e^{-z_*})=z_*$, with existence and uniqueness following from strict concavity of $2(1-e^{-z})-z$, its positive derivative at zero and its negative value at two. The sharp frequency and sharp stiffness constants are attained by different parameter choices.

## 9. Critical equality: frequency divergence and sensitivity to inertia

The equality $\delta_*=a$ in the main theorem cannot be treated by assuming a uniformly bounded critical frequency.

**Proposition 9.1 (an exact critical fibre).** Let $t=B=1$, $a=1/2$, $y_1=1/4$, and $y_2=1/8$. Then $\delta_*=a$. For $L>\log8$, put $\varepsilon=e^{-L}$ and

$$
x_\varepsilon=\frac{1/8-\varepsilon/4}{1/4-\varepsilon},
\qquad
b_\varepsilon=\frac{1/16}{1/8-\varepsilon/2+\varepsilon^2},
\qquad \ell_\varepsilon=-\log x_\varepsilon.
\tag{9.1}
$$

The spectrum with rates $L,\ell_\varepsilon$ and weights $b_\varepsilon,1-b_\varepsilon$ is physical, preserves all three moments exactly, and satisfies

$$
\omega_L^2/L\longrightarrow\log2,\qquad
\kappa_L\longrightarrow\log2.
\tag{9.2}
$$


*Proof.* Direct substitution gives moments $1,1/4,1/8$. For $0<\varepsilon<1/8$, both weights are positive, $1/2< x_\varepsilon<3/4$, and all rates are finite and positive. Furthermore
$b_\varepsilon=1/2+O(\varepsilon)$ and
$\ell_\varepsilon=\log2+O(\varepsilon)$.
Writing $d_\varepsilon=b_\varepsilon-1/2$ and $z=\omega_L^2$, the frequency equation reduces exactly to

$$
z^2-2d_\varepsilon(L^2-\ell_\varepsilon^2)z
-L^2\ell_\varepsilon^2=0.
\tag{9.3}
$$

Its positive root is

$$
z=d_\varepsilon(L^2-\ell_\varepsilon^2)
+\sqrt{d_\varepsilon^2(L^2-\ell_\varepsilon^2)^2
+L^2\ell_\varepsilon^2}.
$$

Since $d_\varepsilon=O(e^{-L})$, division by $L$ proves the first limit in (9.2). The fast and slow stiffness contributions each tend to $(\log2)/2$. $\square$

The limit $\log2$ is the limit of this sequence, not a claimed optimum over the fibre. The certificate $p(x)=(1-2x)^2$ controls the entire fibre by Theorem 5.1 even though the displayed sequence has unbounded frequency.

**Corollary 9.2 (a nonuniform zero-inertia limit).** Add a known inertial coefficient $\rho>0$ to (2.3), replacing its force balance by

$$
\rho\ddot u+ku+a\dot u-\sum_i b_i z_i=0.
\tag{9.4}
$$

For each finite spectrum the critical stiffness is

$$
\kappa_\rho(\mu)=\kappa(\mu)+\rho\omega_\mu^2.
\tag{9.5}
$$

On the exact fibre of Proposition 9.1, $\kappa_\rho/L\to\rho\log2$, so it is unbounded for every fixed $\rho>0$, although the quasi-static stiffness is uniformly bounded.

*Proof.* At a nonzero imaginary root the added term $\rho s^2$ changes only the real equation, giving (9.5). The real part of the derivative at that root is still (2.7), hence the crossing is stabilising with increasing $k$. To justify the large-$k$ stable regime without an asymptotic assumption, a root $s=\sigma+i\eta$ with $\sigma\ge0,\eta\ne0$ would satisfy

$$
2\rho\sigma+a=
\sum_i\frac{b_i\lambda_i^2}{(\sigma+\lambda_i)^2+\eta^2},
$$

so $\eta^2\le\sum_i b_i\lambda_i^2/a$. The real equation then excludes roots for
$k>\sum_i b_i\lambda_i+\rho\sum_i b_i\lambda_i^2/a$.
Real nonnegative roots are excluded there as well. The same root-continuity argument as in Lemma 2.1 proves the threshold interpretation. Equation (9.2) gives the stated divergence. $\square$

Thus the principal classification is specifically quasi-static. The inertial formula is classical stability algebra; the role of mass and velocity in critical stiffness is reviewed and studied by Im, Marone and Elsworth [R10]. The exact-data sequence here exhibits why the zero-inertia limit cannot be taken uniformly over an unknown spectrum with the same finite observations.

## 10. Shared certificates for noisy samples

The exact-data theorem does not by itself claim a complete classification of every noisy inverse problem. It does provide a certificate that can be checked uniformly across a calibrated error box.

**Proposition 10.1 (common robust certificate).** Suppose $a,B,t$ are known, and each admissible physical spectrum satisfies

$$
|H_\mu(jt)-\widehat y_j|\le\epsilon_j,\qquad 1\le j\le n.
\tag{10.1}
$$

Let $p(x)=1+\sum_{j=1}^n c_jx^j\ge0$ on $[0,1]$, and define

$$
S=\sum_{j=1}^n|c_j|,
\qquad
U=B+\sum_{j=1}^n c_j\widehat y_j+
\sum_{j=1}^n|c_j|\epsilon_j.
\tag{10.2}
$$

If the admissible class is nonempty and $0\le U\le a$, then every member satisfies

$$
\kappa(\mu)\le\frac{BS+2\sqrt{UBS}}{et}.
\tag{10.3}
$$


*Proof.* The error bounds give
$0\le L_{y(\mu)}(p)\le U\le a$.
Apply Theorem 5.1 to the same polynomial for every spectrum and enlarge its nonnegative $\delta$ to $U$. $\square$

Conversely, if an error box contains any physically realizable interior moment vector with $\delta_*>a$, it contains a full exact-data fibre with unbounded stiffness. We assert no converse to the common-certificate condition for every possible error box.

A single polynomial must control the whole class. For example, fixed single-rate data $y(x)=B(1,x,x^2)$, $0< x<1$, each have $\delta_*=0$, yet their stiffness is $(B-a)(-\log x)/t$, unbounded as $x\downarrow0$. The union of these fibres therefore has no uniform bound despite pointwise finite bounds.

## 11. Adding observations eventually certifies each fixed spectrum

**Proposition 11.1 (eventual certification and its nonuniformity).** For a fixed physical spectrum, let $\delta_n$ denote the endpoint capacity from its first $n$ positive-time samples. Then $\delta_n$ is nonincreasing and tends to zero. In particular, some finite number of exact samples yields $\delta_n< a$. There is no sample count that guarantees this for every spectrum with unrestricted mode count and rates.

*Proof.* Adding moments shrinks the compact fibre, proving monotonicity. The polynomial $p_n(x)=(1-x)^n$ is nonnegative, of degree $n$, and equals one at zero. Hence

$$
\delta_n\le\sum_i b_i(1-e^{-\lambda_i t})^n\longrightarrow0
\tag{11.1}
$$

by convergence of each of the finitely many terms.

For nonuniformity, fix $n$ and choose $a<\beta< B$. Choose a residual moment vector $z$ of mass $B-\beta$ generated by $n+1$ positive, distinct interior nodes. It is interior. The vector $y^{(0)}=\beta v_n(0)+z$ is interior and has $\delta_*(y^{(0)})\ge\beta>a$. Replace its zero node by $\varepsilon>0$, holding these positive weights fixed. The resulting data $y^{(\varepsilon)}$ are physically realizable and converge to $y^{(0)}$. The positive-definite formula (4.2) is continuous nearby, so $\delta_*(y^{(\varepsilon)})>a$ for sufficiently small $\varepsilon$. This defeats the chosen uniform count. $\square$

A known fast-tail bound gives a quantitative sufficient count. If the total weight above a rate $R>0$ is $w< a$, then

$$
\delta_n\le w+(B-w)(1-e^{-Rt})^n.
\tag{11.2}
$$

Thus any integer

$$
n>\frac{\log[(a-w)/(B-w)]}{\log(1-e^{-Rt})}
\tag{11.3}
$$

certifies $\delta_n< a$. This guarantee assumes exact samples and known tail information; it is not a universal measurement-precision estimate.

## 12. Scope and reproducibility

The result is a complete boundedness classification for the stated finite positive-spectrum class, not the exact maximisation of stiffness for every data vector. Endpoint capacity is calculated in a compact moment space, while all divergent physical examples have only positive finite rates. The main theorem is quasi-static; Corollary 9.2 demonstrates a specific obstruction to transferring it to positive inertia.

Known direct effect $a$, known total weight $B$, positive modal weights, ideal linear-response observations and equal sampling intervals are explicit assumptions. Proposition 10.1 handles calibrated sample intervals with a common certificate. It does not identify unknown instrument dynamics or extend the whole classification to arbitrary observations. Nothing here claims global nonlinear stability, a complete distributed-fault model, or a field earthquake forecast.

The accompanying reproducibility program checks two exact rational moment-preserving families, the rational example in Section 7, two symbolic polynomial identities in Appendix A, sharp attainment, and numerical evaluations of the proven inequalities. Exact rational checks use integer arithmetic; root solves use ordinary floating point. Such computations support examples and algebra, not the quantified analytic theorem. Lean compilation and external peer review have not been performed.

## Appendix A. Proof of the sharp pointwise inequality

Put $E=e$ and $A=E-1$. We prove (8.2) for $x,u>0$. Multiplying its right side minus its left side by the positive number $E e^x(x^2+u)$ reduces the assertion to

$$
Q=e^xR-EA(u^2+x^2u)\ge0,
\qquad R=x^2-Eux+u+EAu^2.
\tag{A.1}
$$

Here

$$
R=(x-Eu/2)^2+u+E(3E/4-1)u^2>0.
\tag{A.2}
$$

Quadratic Hermite interpolation of the exponential at the nodes $0,1,1$ gives

$$
e^x\ge Ex+(x-1)^2,\qquad x\ge0.
\tag{A.3}
$$

The remainder is $e^\xi x(x-1)^2/6$ for an intermediate $\xi$, so it is strictly positive for $x>0,\ x\ne1$. This is an elementary interpolation consequence of the positive third derivative; it introduces no fitted inequality.

Using (A.2)--(A.3), direct expansion gives

$$
Q\ge\alpha u^2+\beta u+\gamma,
\tag{A.4}
$$

where

$$
\begin{aligned}
\alpha&=E(E-1)x(x+E-2),\\
\beta&=-Ex^3+(1+3E-2E^2)x^2-2x+1,\\
\gamma&=x^2[x^2+(E-2)x+1].
\end{aligned}
\tag{A.5}
$$

Both $\alpha$ and $\gamma$ are positive. A second exact polynomial identity is

$$
4\alpha\gamma-\beta^2=(x-1)^2P_4(x),
\tag{A.6}
$$

with

$$
P_4(x)=E(3E-4)x^4
+2E(2E^2-6E+5)x^3
+(4E^2-6E-1)x^2+2x-1.
\tag{A.7}
$$


We use $8/3< e<11/4$. The lower bound follows by summing the exponential series through $1/3!$. For the upper bound, sum through $1/4!$, then bound the tail starting at $1/5!$ by a geometric series of ratio $1/6$: $65/24+1/100<11/4$.

If $x\ge1/4$, the first two coefficients of $P_4$ are positive and
$4E^2-6E-1>103/9$. Therefore

$$
P_4(x)>\frac{103}{9}\frac1{16}+\frac12-1
=\frac{31}{144}>0.
$$

By (A.6), the quadratic in (A.4) has nonpositive discriminant and is nonnegative for every real $u$.

If $0< x\le1/4$, the upper bound on $E$ and monotonicity of $1+3E-2E^2$ in this range give

$$
\beta\ge 1-\frac12-\frac{47}{128}-\frac{11}{256}
=\frac{23}{256}>0.
$$

All three coefficients in (A.4) are then positive. This proves $Q\ge0$ throughout.

For $x\ne1$, the strict Hermite remainder and $R>0$ give $Q>0$. At $x=1$, the original expression is
$Q=E(Au-1)^2$. Equality is therefore exactly
$x=1,\ u=1/(e-1)$, as claimed.

## References and verified access scope

[R1] J. R. Rice and A. L. Ruina. Stability of Steady Frictional Slipping. Journal of Applied Mechanics 50 (1983), 343--349. DOI: [10.1115/1.3167042](https://doi.org/10.1115/1.3167042). Author-hosted paper: https://esag.harvard.edu/rice/105_RiceRuina_StabFrictSlip_JAM83.pdf . Indexed author-paper excerpts checked; direct PDF retrieval failed.

[R2] A. Ruina. Slip instability and state variable friction laws. Journal of Geophysical Research 88(B12) (1983), 10359--10370. DOI: [10.1029/JB088iB12p10359](https://doi.org/10.1029/JB088iB12p10359). Publisher abstract and metadata checked.

[R3] J.-C. Gu, J. R. Rice, A. L. Ruina and S. T. Tse. Slip motion and stability of a single degree of freedom elastic system with rate and state dependent friction. Journal of the Mechanics and Physics of Solids 32 (1984), 167--196. DOI: [10.1016/0022-5096(84)90007-3](https://doi.org/10.1016/0022-5096(84)90007-3). Indexed author-hosted equations and metadata checked; direct PDF retrieval failed. The model calculation needed here is rederived in Section 2.

[R4] M. J. Ikari and A. Roesner. On the Application of 1 Versus 2 State Variable Rate-and-State Friction Laws: An Example From the Nankai Trough Megasplay Fault Zone. Geophysical Research Letters 53(8) (2026), e2026GL121839. DOI: [10.1029/2026GL121839](https://doi.org/10.1029/2026GL121839). Publisher full text checked, especially Sections 1, 3 and 4. Supplementary data were not reanalysed.

[R5] K. Im, D. Saffer, C. Marone and J.-P. Avouac. Slip-rate-dependent friction as a universal mechanism for slow slip events. Nature Geoscience 13 (2020), 705--710. DOI: [10.1038/s41561-020-0627-9](https://doi.org/10.1038/s41561-020-0627-9). Caltech official author record, abstract, metadata and indexed author-paper excerpts checked. Complete methods and supplementary material were not audited; direct author-PDF retrieval failed.

[R6] K. P. Whittall and A. L. MacKay. Quantitative interpretation of NMR relaxation data. Journal of Magnetic Resonance 84(1) (1989), 134--152. DOI: [10.1016/0022-2364(89)90011-5](https://doi.org/10.1016/0022-2364(89)90011-5). Publisher abstract and indexed text checked, not a full methods audit.

[R7] K. Schmuedgen. The multi-dimensional truncated moment problem: maximal masses. Methods of Functional Analysis and Topology 21(3) (2015), 266--281. [Journal paper](https://mfat.imath.kiev.ua/article/?id=783). Publisher metadata, abstract and full PDF available; used for attribution of maximal-mass theory, not as an unchecked axiom.

[R8] B. Beckermann, M. Putinar, E. B. Saff and N. Stylianopoulos. Perturbations of Christoffel--Darboux Kernels: Detection of Outliers. Foundations of Computational Mathematics 21 (2021), 71--124; online 2020. DOI: [10.1007/s10208-020-09458-9](https://doi.org/10.1007/s10208-020-09458-9). Author preprint arXiv:1812.06560v1, Sections 1.1 and 2.1 checked; the accessed author PDF is the 2018 preprint and is not identified with every byte of the published version.

[R9] P. Bhattacharya, A. M. Rubin and N. M. Beeler. Does fault strengthening in laboratory rock friction experiments really depend primarily upon time and not slip? Journal of Geophysical Research: Solid Earth 122 (2017), 6389--6430. DOI: [10.1002/2017JB013936](https://doi.org/10.1002/2017JB013936). Publisher full text, especially Section 2.2 and Appendix C3, checked for constitutive nonidentifiability; no experimental reanalysis performed.

[R10] K. Im, C. Marone and D. Elsworth. The transition from steady frictional sliding to inertia-dominated instability with rate and state friction. Journal of the Mechanics and Physics of Solids 122 (2019), 116--125. DOI: [10.1016/j.jmps.2018.08.026](https://doi.org/10.1016/j.jmps.2018.08.026). Author-hosted full text, Section 2.3 and equations (5)--(6), checked for classical inertial critical-stiffness theory.
