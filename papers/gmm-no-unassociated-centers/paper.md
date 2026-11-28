# Cell distance and splitting at local minima of fixed-weight Gaussian mixtures

Produced by a collaborative multi-model research system. 27 November 2026.

## Abstract

We study the population negative log likelihood for Gaussian location mixtures with known common spherical covariance and fixed equal fitting weights. A small distance from every true mean to its nearest fitted center does not uniformly control the splitting of redundant fitted centers. For three equally weighted true means at \((-a,0,a)\), we construct strict local minima in the full five-center parameter space of the form \((-a-h_a,-b_a,0,b_a,a+h_a)\), where \(h_a\sim\sqrt{\pi/6}\,e^{-a^2/8}\) and \(b_a^2\sim(3/2)a h_a\). The nearest-cell radius is exactly \(h_a\). Consequently a residual-free star classification with the prescribed pure square-root cell-radius error for multiple-fit blocks fails for every universal constant pair, even under the original arbitrarily strong separation conditions and after optimizing over all paired partitions. The proof establishes positivity of an analytic extension in cubic coefficient coordinates and transfers its strictly positive Hessian to all five fitted means.

We also give complementary positive structure theorems. A Gaussian variance-to-cut inequality and a normalized Hessian interaction bound localize every weakly associated center without requiring a lower bound on its responsibility mass. They yield a complete residual-free star partition with explicit polynomial noise-scale errors. If \(D_{\rm cell}/\sigma\ge144/(mk^2)\), the original error scales hold with constants \(C_1=24\), \(C_2=4\). Finally, common-translation curvature gives separated-group purity, mass and coarse-partition guarantees for fixed unequal fitting weights and for source distributions satisfying a bounded-function variance inequality. These extensions are stated separately from the equal-weight classification question.

## The quantitative classification question

Let \(m,k\ge2\), \(d\ge1\), \(\sigma>0\), and let \(\theta_1,\ldots,\theta_m\) be distinct true means. Consider
\[
 P=\frac1m\sum_{s=1}^m N(\theta_s,\sigma^2I_d),\qquad
 q_B=\frac1k\sum_{i=1}^k\phi_\sigma(\cdot-\beta_i),\qquad
 L(B)=-E_P\log q_B(X).
\]
All fitted centers are finite, and coincidences are allowed. Define
\[
 V_i(B)=\{x:\|x-\beta_i\|\le\|x-\beta_j\|\text{ for every }j\},
 \quad D_{\rm cell}(B)=\max_{s,i:\theta_s\in V_i(B)}\|\theta_s-\beta_i\|,
\]
\[
 \Delta=\min_{s\ne t}\|\theta_s-\theta_t\|,
 \quad d_{\rm eff}=\dim\operatorname{span}\{\theta_s\},
 \quad A=72(\sqrt{2\pi}+1),
 \quad R=\sqrt{(D_{\rm cell}/\sigma)m^2k^3(m+k)}.
\]
The separation assumptions under consideration are exactly
\[
 \Delta/\sigma>A m k^4,
 \qquad
 \Delta/\sigma>\sqrt{A m^2k^3(5m+2k)D_{\rm cell}/\sigma}.
\]

The question is whether universal finite constants \(C_1,C_2\) guarantee, at every finite local minimum, paired nonempty partitions \((T_a,S_a)\) of all fitted and all true indices, with no residual fitted indices, such that each block has either one fitted index or one true index. A singleton fitted block \(T_a=\{i\}\) must satisfy
\[
 \left\|\beta_i-\frac1{|S_a|}\sum_{s\in S_a}\theta_s\right\|
 \le\sigma C_1(R+m\sqrt{d_{\rm eff}}),
\]
while every block with at least two fitted indices must have \(S_a=\{s\}\) and
\[
 \max_{i\in T_a}\|\beta_i-\theta_s\|\le\sigma C_2R.
\]
Fitted centers belonging to different blocks must be distinct. Part I proves that the answer to this precise question is negative. It does not disprove qualitative association with a larger error tolerance: every fitted center in the constructed family approaches a true mean.

## Relation to existing work and organization

Chen, Song, Xi and Zhang [CSXZ24] develop the star classification of Gaussian-mixture local minima and formulate the residual-free conjecture. The mathematical comparison here uses arXiv:2009.13040v3, Definition 2, Theorem 2, equations (18)–(22), and the conjecture passages at the end of Section 4.2 and in Section 4.2.1. The journal bibliographic record is verified, but its typeset full text has not been checked. Claims about the source's precise formulas are therefore restricted to that accessible version. Part I addresses the stated universal-constant interpretation of the square-root cell-radius error; it is stronger than showing that one particular partitioning procedure leaves a residual.

Bad population likelihood minima are already established by Jin et al. [JZBWJ16]. Mena [Mena26, Proposition 3] gives a two-dimensional one-fit-many / many-fit-one construction when comparing likelihood with an entropic-transport objective. The contribution of Part I is the distinct scale separation \(b_a^2/(D_{\rm cell}a)\to3/2\), certified at actual full-parameter strict local minima, and the resulting impossibility for all admissible partitions. Generic existence of bad minima, or singularity from redundant components, is not claimed as new.

Zhou, Xu, Fazel and Du [ZXFD26] analyze gradient EM with weight updates and random initialization. Wang, Charisopoulos and Fazel [WCF26] analyze local geometry and acceleration near clustering configurations, including controlled weight mismatch. Their algorithmic and local scopes differ from the fixed-weight, all-local-minima classification here. No contradiction to either result is asserted.

Part II proves the mass-free localization and the complete positive partition theorem, including the quantified large-cell corollary. Its affine-hull rigidity is a self-contained consequence of a stationary-point geometry already implicit in [CSXZ24] after translation; the normalized singleton interaction bound is inherited from earlier work on the present question and is reproduced in full. The Gaussian covariance representation used for the variance inequality is classical [BGH01]. The new positive applications are the weak-center and weak-label bounds and their exhaustive reassignment argument.

Part III gives the broader group theorem. Under full positive semidefiniteness, the group interaction estimate can already be obtained by summing the singleton bounds. The separate common-translation proof is needed for its weaker group-curvature premise. The cut argument, its purity consequences and its curvature contrapositives are one connected method, rather than separate claims of unrelated breakthroughs. Equations and numbered statements are numbered locally within each part.


## Part I. Strict local minima and failure of the cell-radius scale

### 1. Statement

Let \(\phi(x)=(2\pi)^{-1/2}e^{-x^2/2}\), and for \(a>0\) let

\[
P_a=\tfrac13\{N(-a,1)+N(0,1)+N(a,1)\}.
\]

Fit a five-component Gaussian mixture with fixed equal weights \(1/5\) and variance one. For every sufficiently large \(a\), there is a strict local minimum of its full five-dimensional population negative log likelihood with fitted means

\[
B_a=(-c_a,-b_a,0,b_a,c_a),\qquad c_a=a+h_a,
\]

where \(b_a>0\), \(h_a>0\), and

\[
\begin{aligned}
b_a^2&=\frac{\sqrt3\pi}{2}\,a\phi(a/2)\,[1+o(1)],\\
h_a&=\frac{\pi}{\sqrt3}\,\phi(a/2)\,[1+o(1)].
\end{aligned} \tag{1}
\]

In particular,

\[
\frac{b_a^2}{a h_a}\longrightarrow\frac32. \tag{2}
\]

For this family \(\Delta_{\min}=a\), \(D_{\rm cell}=h_a\), and \(d_{\rm eff}=1\). Both exact separation conditions stated in the introduction hold for all sufficiently large \(a\). Nevertheless, no universal finite pair \(C_1,C_2\) can make the quantitative classification hold for every \(B_a\), even after optimizing over every admissible residual-free partition.

The proof of strict local minimality is in all five fitted-center coordinates, not merely in the symmetric two-parameter slice.

### 2. Analytic coordinates for the central three centers

Use coordinates

\[
y=(m,t,v,\mu,h),\qquad c=a+h.
\]

The outer centers are \(\mu-c\) and \(\mu+c\). The three central centers are \(m+z_1,m+z_2,m+z_3\), where the \(z_j\), initially allowed to be complex, are the roots with multiplicity of

\[
p(z)=z^3-tz-v. \tag{3}
\]

Thus \(\sum z_j=0\), \(t=\tfrac12\sum z_j^2\), and \(v=z_1z_2z_3=\tfrac13\sum z_j^3\). Define the symmetric entire expression

\[
S(Y;t,v)=\sum_{j=1}^3\exp(Yz_j-z_j^2/2). \tag{4}
\]

It is analytic in \((t,v)\), including at repeated roots. For example, it is the trace of \(\exp(YC-C^2/2)\), where \(C\) is a companion matrix of (3). Equivalently, for a contour enclosing all roots,

\[
S(Y;t,v)=\frac1{2\pi i}\oint
e^{Yz-z^2/2}\frac{p'(z)}{p(z)}\,dz. \tag{5}
\]

For real \((t,v,Y)\), this quantity is real because the roots are closed under complex conjugation.

Define the extension of the fitted density by

\[
Q_a(x;y)=\frac15\left\{
\phi(x-\mu-c)+\phi(x-\mu+c)+\phi(x-m)S(x-m;t,v)
\right\}. \tag{6}
\]

Whenever all roots are real, (6) is exactly the five-component fitted Gaussian density. We will prove that it is strictly positive for every real \(x\) on a full small neighborhood of \(y=0\), including points with nonreal roots. The extended objective

\[
F_a(y)=-\mathbb E_{P_a}\log Q_a(X;y) \tag{7}
\]

is therefore defined on an ordinary open subset of \(\mathbb R^5\). This removes the boundary degeneracy of the coefficient \(t\) at three coincident centers.

### 3. Positivity and uniform derivative control

Let

\[
\varepsilon_a=a^{-12},\qquad \|y\|\le\varepsilon_a,
\qquad \rho_a=2a^{-4}.
\]

All assertions below hold for sufficiently large \(a\), with constants independent of \(a\) and \(y\).

#### 3.1 Root bound and positivity

Every root of (3) obeys

\[
|z_j|\le2\max\{|t|^{1/2},|v|^{1/3}\}\le\rho_a. \tag{8}
\]

Indeed, outside the first radius, \(|tz+v|\le(1/4+1/8)|z|^3\lt |z|^3\), which contradicts (3).

Put \(Y=x-m\). If \(|Y|\le a\), then

\[
|S(Y;t,v)-3|
\le3\rho_a(|Y|+\rho_a/2)
\exp\{\rho_a(|Y|+\rho_a/2)\}=O(a^{-3}). \tag{9}
\]

Since \(S\) is real, it lies between 2 and 4 in this region for large \(a\).

If \(|Y|\ge a\), choose the outer center having the sign of \(Y\) relative to \(m\), and write its displacement from \(m\) as \(d\). Then
\(d\,\operatorname{sign}(Y)=a+O(\varepsilon_a)\), and

\[
\frac{\phi(x-m-d)}{\phi(x-m)}
=e^{dY-d^2/2}\ge e^{a|Y|/3}. \tag{10}
\]

On the other hand, \(|S|\le3e^{\rho_a|Y|+\rho_a^2/2}\). Uniformly for \(|Y|\ge a\), (10) eventually exceeds both \(2|S|\) and 6. Thus the positive outer terms dominate any possible negative central term.

In fact, if

\[
Q_a^{\rm ref}(x;y)=\tfrac15\{3\phi(x-m)+\phi(x-\mu-c)+\phi(x-\mu+c)\},
\]

the two regions give the uniform comparison

\[
\frac13 Q_a^{\rm ref}(x;y)\le Q_a(x;y)
\le\frac32 Q_a^{\rm ref}(x;y). \tag{11}
\]

For the exterior region, use \(|\phi(x-m)S|\le\tfrac12\) times the sum of the outer densities, and \(3\phi(x-m)\le\tfrac12\) that same sum. The interior follows directly from \(2\le S\le4\). In particular, (7) is well defined on the full ball. One can take a slightly larger ball to obtain an open neighborhood of its closure with the same estimates.

#### 3.2 Derivatives of the symmetric root sum

For integers \(\alpha,\beta\ge0\) with \(\alpha+\beta\le3\), use the contour (5) at radius

\[
R_Y=\max\{4a^{-4},(1+|Y|)^{-1}\}. \tag{12}
\]

This radius encloses all roots with a fixed safety factor. On its circle,

\[
|p(z)|\ge c_0R_Y^3,
\qquad
\left|\partial_t^\alpha\partial_v^\beta\frac{p'(z)}{p(z)}\right|
\le C_{\alpha,\beta}R_Y^{-1-2\alpha-3\beta}. \tag{13}
\]

The first inequality follows either from (8) and the product factorization, or directly from \(|p(z)|\ge R_Y^3-|t|R_Y-|v|\). The second follows by differentiating the rational function; a \(t\)-derivative costs two powers of the contour radius, and a \(v\)-derivative costs three. These are a finite number of derivatives, so their constants are absolute.

Because \(R_Y\le1\), \(R_Y|Y|\le1+4a^{-4}|Y|\), and \(R_Y^{-1}\le1+|Y|\), equations (5)--(13) give

\[
|\partial_t^\alpha\partial_v^\beta S(Y;t,v)|
\le C_{\alpha,\beta}(1+|Y|)^{2\alpha+3\beta}
e^{4a^{-4}|Y|}. \tag{14}
\]

Increasing the constants absorbs \(e^{1+R_Y^2/2}\). Derivatives in \(m\) of the central density can be taken under the same contour: differentiating \(\phi(x-m-z)\) multiplies it by a Hermite polynomial of the appropriate order in \(x-m-z\). Consequently, for every parameter multi-index \(\gamma\) with \(1\le|\gamma|\le3\), the central contribution to \(\partial_y^\gamma Q_a\) is bounded by

\[
C_\gamma\phi(x-m)(1+|x|+a)^{3|\gamma|}e^{4a^{-4}|x-m|}. \tag{15}
\]

The outer contributions obey the same inequality after replacing the central density by the sum of the outer densities; their polynomial degree is in fact only \(|\gamma|\). Divide these bounds by (11), and use the finite formulas for derivatives of a logarithm. For \(n=1,2,3\),

\[
\max_{|\gamma|=n}|\partial_y^\gamma\log Q_a(x;y)|
\le C_n(1+|x|+a)^{3n}e^{4na^{-4}|x-m|}. \tag{16}
\]

Under each of the three true Gaussian components, the expectation of the right side is \(O(a^{3n})\). These bounds justify differentiation under the integral in (7), and in particular prove

\[
\sup_{\|y\|\le a^{-12}}\|D^3F_a(y)\|\le C a^9. \tag{17}
\]

No positivity of a complex-root responsibility is used here. It is the positive total-density comparison (11) that controls all logarithmic derivatives.

### 4. Limiting invariant-coordinate Hessian

Let \(H_n\) denote the probabilists' Hermite polynomials. Newton identities and their generating function give

\[
S(Y;t,v)=3+tH_2(Y)+\frac v2H_3(Y)
+\frac{t^2}{12}H_4(Y)+\frac{tv}{24}H_5(Y)
+\left(\frac{t^3}{360}+\frac{v^2}{240}\right)H_6(Y)+\cdots. \tag{18}
\]

Only derivatives through order two at \(t=v=0\) are used in this section; the third-derivative control has already been established independently by the contour estimate.

For an isolated central true Gaussian, the three scores in coordinates \((m,t,v)\) at zero are

\[
X,\qquad H_2(X)/3,\qquad H_3(X)/6.
\]

The expectations of every second density derivative divided by the density are zero, since they are positive-degree Hermite polynomials. Hermite orthogonality therefore gives its expected negative-log-density Hessian as

\[
\operatorname{diag}(1,2/9,1/6).
\]

Its true mixture weight is \(1/3\). The two isolated outer components contribute \(2/3\) on each of \(\mu\) and \(h\); their cross terms cancel. Thus the limiting Hessian in the order \((m,t,v,\mu,h)\) is

\[
D_0=\operatorname{diag}\left(\frac13,\frac{2}{27},\frac1{18},\frac23,\frac23\right). \tag{19}
\]

The isolation error is exponentially small:

\[
D^2F_a(0)=D_0+O(a^6e^{-a^2/32}). \tag{20}
\]

Here is a direct justification of the rate sufficient for later use. In each true Gaussian component write \(X=\theta+Z\), and restrict first to \(|Z|\le a/4\). In the central component both outer density ratios are \(O(e^{-a^2/4})\); in either outer component both nonmatching density ratios have the same or a smaller bound. At zero the density derivatives through order two are Hermite polynomials of degree at most six multiplying these densities. Therefore the difference from the corresponding isolated Hessian on this event is \(O(a^6e^{-a^2/4})\). On the complementary event, both the exact and isolated Hessian integrands are bounded by \(C(1+a+|Z|)^6\). Integration of the Gaussian tail gives \(O(a^6e^{-a^2/32})\). This proves (20).

Combining (17) with (20), uniformly on the coefficient ball,

\[
\sup_{\|y\|\le a^{-12}}\|D^2F_a(y)-D_0\|
\le C a^{-3}. \tag{21}
\]

In particular this Hessian is positive definite, with least eigenvalue at least \(1/36\), for sufficiently large \(a\). The polynomial rate \(a^{-3}\), not merely an unspecified \(o(1)\), will preserve the leading term of the much smaller outer displacement.

### 5. Exact gradient identities and their leading terms

At \(y=0\), write

\[
u_+(x)=e^{ax-a^2/2},\quad u_-(x)=e^{-ax-a^2/2},
\quad s(x)=u_+(x)+u_-(x).
\]

Then

\[
Q_a(x;0)=\phi(x)(3+s(x))/5,
\quad P_a(x)=\phi(x)(1+s(x))/3.
\]

The objective is invariant under

\[
(m,t,v,\mu,h)\mapsto(-m,t,-v,-\mu,h), \tag{22}
\]

because the true distribution is invariant under \(x\mapsto-x\). Thus its gradient in \(m,v,\mu\) is exactly zero at the origin.

For \(I_j=\int\phi(x)x^j s(x)/(3+s(x))\,dx\), direct differentiation gives

\[
g_t:=\partial_tF_a(0)=\frac29(I_0-I_2). \tag{23}
\]

To verify this, use \(Q_t=\phi H_2/5\), the identity \((1+s)/(3+s)=1-2/(3+s)\), and \(\int\phi H_2=0\).

Likewise,

\[
g_h:=\partial_hF_a(0)
=\frac43\int\phi(x)(x-a)\frac{u_+(x)}{3+s(x)}\,dx. \tag{24}
\]

Indeed, \(Q_h=\phi\{(x-a)u_+-(x+a)u_-\}/5\); the integral of the corresponding derivative of the two normalized outer Gaussians is zero, and symmetry makes its two boundary contributions equal.

Put \(f_a=\phi(a/2)\), and substitute

\[
x=\frac a2+\frac{\log3+u}{a}.
\]

The right-boundary overlap becomes exactly

\[
\int\phi(x)\frac{u_+(x)}{3+s(x)}\,dx
=\frac{f_a}{a\sqrt3}\int_{\mathbb R}K_a(u)\,du, \tag{25}
\]

where

\[
K_a(u)=\frac{e^{u/2}}{1+e^u+e^{-a^2-u}/9}
\exp\left[-\frac{(u+\log3)^2}{2a^2}\right].
\]

Pointwise \(K_a(u)\to e^{u/2}/(1+e^u)\), and

\[
0\le K_a(u)\le\frac{e^{u/2}}{1+e^u}.
\]

The upper bound, multiplied by any fixed polynomial in \(u\), is integrable. Its integral is

\[
\int_{\mathbb R}\frac{e^{u/2}}{1+e^u}\,du
=\int_0^\infty\frac{z^{-1/2}}{1+z}\,dz=\pi. \tag{26}
\]

Dominated convergence in (25), and with the inserted factors \(x^2/a^2\) and \((x-a)/a\), yields

\[
I_0\sim\frac{2\pi f_a}{a\sqrt3},\qquad
I_2\sim\frac{\pi a f_a}{2\sqrt3},\qquad
\int\phi(x)(x-a)\frac{u_+(x)}{3+s(x)}\,dx
\sim-\frac{\pi f_a}{2\sqrt3}. \tag{27}
\]

Therefore

\[
g_t\sim-\frac{\pi}{9\sqrt3}\,a f_a,
\qquad
g_h\sim-\frac{2\pi}{3\sqrt3}\,f_a,
\qquad \|\nabla F_a(0)\|=O(a f_a). \tag{28}
\]

### 6. A unique nearby strict minimum in all invariant coordinates

Let \(R_a=a^{-12}\). By (21), the objective is strongly convex on the closed Euclidean ball of radius \(R_a\), with curvature at least \(1/36\). For a point on its boundary, Taylor's theorem gives

\[
F_a(y)-F_a(0)\ge-\|\nabla F_a(0)\|R_a+R_a^2/72>0
\]

for sufficiently large \(a\), because \(a f_a=o(R_a)\). A minimum on the compact ball is consequently interior. It is unique by strong convexity; call it \(y_a\). It has zero gradient and a positive definite Hessian. Strong monotonicity of the gradient gives

\[
\|y_a\|\le36\|\nabla F_a(0)\|=O(a f_a). \tag{29}
\]

The reflection (22) preserves both the ball and the objective, so uniqueness implies

\[
m_a=v_a=\mu_a=0. \tag{30}
\]

The integrated Hessian identity, together with (21) and (29), now gives the vector expansion

\[
y_a=-D_0^{-1}\nabla F_a(0)+O(a^{-2}f_a). \tag{31}
\]

For clarity, the remainder is coordinatewise: the Hessian error \(O(a^{-3})\) multiplies a displacement \(O(a f_a)\). In particular it is \(o(f_a)\), which is necessary for the outer shift. An unquantified Hessian convergence would not by itself justify that conclusion.

Combining (28) and (31),

\[
t_a=\frac{\sqrt3\pi}{2}\,a f_a[1+o(1)]>0,
\qquad
h_a=\frac\pi{\sqrt3}\,f_a[1+o(1)]>0. \tag{32}
\]

At \(v_a=0\), the cubic (3) has the three distinct real roots \(-\sqrt{t_a},0,\sqrt{t_a}\). Set \(b_a=\sqrt{t_a}\). Thus the extended critical point is an actual fitted Gaussian mixture with means claimed in Section 1.

### 7. Transfer to the original five-center objective

Near three distinct real central centers, the mapping from their locations to their average and their centered cubic coefficients \((m,t,v)\) is a smooth local diffeomorphism. One direct verification is that the roots-to-coefficients Jacobian is a nonzero constant times their Vandermonde product. At \((-b_a,0,b_a)\) this product is nonzero. The change from the two outer locations to \((\mu,h)\) is linear and invertible.

Accordingly, at the five distinct fitted centers in \(B_a\), the original five center coordinates and the invariant coordinates are related by a local diffeomorphism. On the neighborhood with these three real roots, the extended objective equals the original likelihood exactly. At a stationary point, its Hessian under this coordinate change is the congruence of the positive definite invariant Hessian with an invertible Jacobian. It is therefore positive definite in all five original center directions.

This proves an actual strict population local minimum for every sufficiently large \(a\). There is no reliance on restricting perturbations to a symmetric slice, no merely semidefinite stationarity claim, and no appeal to the numerical Hessians.

### 8. The exact separation hypotheses hold

For large \(a\), the true mean 0 has the unique nearest fitted center 0, and the true means \(\pm a\) have the unique nearest fitted centers \(\pm(a+h_a)\). Indeed \(b_a,h_a\to0\), while all alternative distances to an outer true mean are of order \(a\). Thus

\[
D_{\rm cell}(B_a)=h_a,\qquad \Delta_{\min}=a,\qquad d_{\rm eff}=1. \tag{33}
\]

Let \(A=72(\sqrt{2\pi}+1)\), as in the introduction. For \(m=3\), \(k=5\), \(\sigma=1\), its two hypotheses are

\[
a>1875 A,\qquad a^2>28125 A h_a. \tag{34}
\]

Both hold eventually because \(a\to\infty\) and \(h_a\) tends to zero exponentially. The prescribed error scale is

\[
R_a^{\rm target}=\sqrt{h_a\,m^2k^3(m+k)}=\sqrt{9000h_a}. \tag{35}
\]

Using (2),

\[
\frac{b_a}{R_a^{\rm target}}
=\sqrt{\frac{b_a^2}{9000h_a}}
\sim\sqrt{\frac a{6000}}\longrightarrow\infty. \tag{36}
\]

### 9. Every admissible residual-free partition fails uniformly

Fix any finite proposed constants \(C_1,C_2\). For large \(a\), the allowed singleton error is
\(C_1(R_a^{\rm target}+3)\), which is bounded in \(a\), and the allowed multiple-block error is \(C_2R_a^{\rm target}\to0\).

The seven nonempty subsets of the three true labels have means

\[
\{-a\}:-a,\quad \{0\}:0,\quad \{a\}:a,\quad
\{-a,0\}:-a/2,\quad \{0,a\}:a/2,\quad
\{-a,a\}:0,\quad \{-a,0,a\}:0. \tag{37}
\]

Consider the fitted center \(c_a=a+h_a\). If it belongs to a singleton fitted block, its true subset must be \(\{a\}\): every other mean in (37) is at most \(a/2\), producing an error at least \(a/2\), which exceeds the singleton allowance. If it belongs to a multiple fitted block, the true subset is a singleton. That true mean would have to be \(a\), since its distance to either other true mean is of order \(a\). But every other fitted center is at most \(b_a\), at distance at least \(a-b_a\) from \(a\), so no second fitted index can join that block while obeying its multiple-block error. Therefore \(c_a\) is forced into the block \((\{c_a\},\{a\})\).

The same reasoning forces \(-c_a\) into \((\{-c_a\},\{-a\})\). Only the true label 0 remains, and paired blocks must have nonempty true subsets partitioning all true labels. Hence all three central fitted indices are forced into the single block

\[
(\{-b_a,0,b_a\},\{0\}).
\]

This block has error \(b_a\), which exceeds \(C_2R_a^{\rm target}\) eventually by (36). All fitted locations are distinct, so the separate requirement concerning different blocks does not change this argument.

For every fixed finite \(C_1,C_2\), sufficiently large members of the strict-local-minimum family therefore violate the conclusion for every admissible residual-free partition while satisfying both original hypotheses. This disproves the quantitative classification stated in the introduction.

### 10. Scope of the negative result

Every fitted center in this family approaches a true mean. The central cluster has one fitted center exactly at its true mean, so the nearest-cell radius records only the exponentially small displacement of the outer centers. The internal central splitting is larger than the square root of that radius by an unbounded factor. A residual-free geometric star partition therefore exists, while its multiple-fit error cannot obey the stated universal square-root cell-radius bound. This distinguishes the quantitative obstruction from qualitative non-association and from the generic existence of bad local minima.


## Part II. Weak-center localization and a complete positive partition

### 1. Model and notation

First scale the common standard deviation to one. Let

\[
P=\frac1m\sum_{s=1}^m N(\theta_s,I_d),\qquad
q_B=\frac1k\sum_{i=1}^k\phi(\,\cdot-\beta_i),\qquad
L(B)=-\mathbb E_P\log q_B(X).
\]

All means are finite. The responsibilities, masses, fitted barycenter, and labelwise masses are

\[
\psi_i(x)=\frac{e^{-\|x-\beta_i\|^2/2}}
 {\sum_j e^{-\|x-\beta_j\|^2/2}},\quad
w_i=\mathbb E\psi_i>0,\quad
b(x)=\sum_j\psi_j(x)\beta_j,\quad
p_{si}=\mathbb E_{N(\theta_s,I)}\psi_i.
\]

Write \(\mathbb E_i\) for expectation under the joint latent-label/noise distribution tilted by \(\psi_i/w_i\). Thus \(J\) is uniform on \([m]\), \(X=\theta_J+Z\), \(Z\sim N(0,I_d)\) before tilting, and \(\mathbb E_i F=\mathbb E[\psi_i F]/w_i\).

At a stationary point,

\[
\mathbb E[\psi_i(X-\beta_i)]=0. \tag{1}
\]

The diagonal Hessian condition at a local minimum is

\[
H_{ii}=w_iI-\mathbb E[\psi_i(1-\psi_i)(X-\beta_i)(X-\beta_i)^T]\succeq0. \tag{2}
\]

The results below in fact need only (1) and (2), not full-Hessian positivity or local minimality. Let

\[
H=\operatorname{span}\{\theta_s-\theta_1:1\le s\le m\},\qquad d_a=\dim H\le m-1,
\]

and let \(r\) be the dimension of the span of all fitted differences. Define

\[
K=\left(\sqrt r+\sqrt{r+2\log k}\right)^2,\quad
c=\sqrt{\pi/8},\quad B_*^2=6d_a+2K,\quad
M=B_*(1+c\sqrt K). \tag{3}
\]

After the affine-rigidity lemma below, \(r\le\min\{k-1,d_a\}\). All norms in the proof involving true means can consequently be taken in their affine hull.

The Voronoi radius is the nearest-cell radius

\[
D=\max\{\|\theta_s-\beta_i\|:\ \|\theta_s-\beta_i\|\le\|\theta_s-\beta_j\|\ \forall j\}.
\tag{4}
\]

This maximum includes all ties. Let \(\Delta=\min_{s\ne t}\|\theta_s-\theta_t\|\).

### 2. Affine rigidity at every finite stationary point

**Lemma 1.** Every fitted mean of a finite stationary point belongs to \(\operatorname{aff}\{\theta_s\}\).

**Proof.** Translate \(\theta_1\) to zero. Write \(v_i=\Pi_{H^\perp}\beta_i\) and \(b_\perp(x)=\sum_j\psi_j(x)v_j\). Because

\[
\nabla\psi_i=\psi_i(\beta_i-b),
\]

Gaussian integration by parts, separately in each component, gives

\[
\mathbb E[\psi_i\Pi_{H^\perp}X]
=\mathbb E[\Pi_{H^\perp}\nabla\psi_i]
=w_iv_i-\mathbb E[\psi_i b_\perp].
\]

The perpendicular part of (1) is \(\mathbb E[\psi_i\Pi_{H^\perp}X]=w_iv_i\). Hence \(\mathbb E[\psi_i b_\perp]=0\) for every \(i\). Taking the dot product with \(v_i\), summing over \(i\), and interchanging the finite sum and expectation yields

\[
\mathbb E\|b_\perp(X)\|^2=0.
\]

The density of \(P\) is strictly positive everywhere and \(b_\perp\) is continuous, so \(b_\perp(x)=0\) for every \(x\in\mathbb R^d\). For any \(v\in H^\perp\), evaluate this identity at \(x=tv\). Its dot product with \(v\) is the softmax-weighted average of the numbers \(v_j\cdot v\), with weights proportional to
\(\exp(t v_j\cdot v-\|\beta_j\|^2/2)\). As \(t\to+\infty\) and \(t\to-\infty\), this average tends respectively to their maximum and minimum. Both limits are zero. Thus \(v_j\cdot v=0\) for all \(j\) and all \(v\in H^\perp\), proving \(v_j=0\). This argument permits coincident fitted means. \(\square\)

For the rest of the proof, keep the translation used in Lemma 1: the origin is \(\theta_1\), so the affine hull of the true means is the linear space \(H\), and every \(\beta_i\) belongs to \(H\). All conclusions concern differences of positions and are unchanged when translating back. In particular, subsequent occurrences of \(\Pi_H X-\beta_i\) use these translated coordinates.

### 3. Two quantitative ingredients

#### 3.1 Historical normalized interaction estimate, reproduced for self-containment

Define

\[
T_i=\frac1{w_i}\sum_j\|\beta_j-\beta_i\|^2\mathbb E[\psi_i\psi_j].
\]

**Lemma 2.** Under (2), \(T_i\le K\).

**Proof.** Fix \(i\); write \(z=X-\beta_i\), \(b_j=\beta_j-\beta_i\),
\(u=\sum_j\psi_jb_j=b(X)-\beta_i\), and \(V=\sum_j\psi_j\|b_j\|^2\). The Gibbs identity is

\[
V=2u\cdot z+2\log\psi_i+2\mathcal H(\psi),
\]

where \(\mathcal H(\psi)=-\sum_j\psi_j\log\psi_j\le\log k\). Since \(b_i=0\), weighted Cauchy--Schwarz gives \(\|u\|^2\le(1-\psi_i)V\). Taking the trace of (2) on the fitted-difference span gives

\[
\mathbb E_i[(1-\psi_i)\|\Pi z\|^2]\le r.
\]

Consequently

\[
T_i=\mathbb E_iV\le2\sqrt{rT_i}+2\log k.
\]

Solving this quadratic inequality in \(\sqrt{T_i}\) gives \(T_i\le K\). This is the inherited normalized interaction estimate, reproduced for self-containment rather than claimed as a new result. \(\square\)

#### 3.2 A bounded-function Gaussian variance inequality

**Lemma 3.** If \(Z\sim N(0,I_h)\) and \(f:\mathbb R^h\to[0,1]\) is smooth with bounded gradient, then

\[
\operatorname{Var}(f(Z))\le c\,\mathbb E\|\nabla f(Z)\|,
\qquad c=\sqrt{\pi/8}. \tag{5}
\]

**Proof.** For the Ornstein--Uhlenbeck semigroup \(P_tf(x)=\mathbb E f(e^{-t}x+\sqrt{1-e^{-2t}}Z)\), Gaussian integration by parts gives

\[
\nabla P_tf(x)=\frac{e^{-t}}{\sqrt{1-e^{-2t}}}
\mathbb E[Zf(e^{-t}x+\sqrt{1-e^{-2t}}Z)].
\]

For every unit vector \(u\), the absolute value of the dot product of the last expectation with \(u\) is at most
\(\mathbb E[(u\cdot Z)_+]=1/\sqrt{2\pi}\), since \(0\le f\le1\). The covariance identity

\[
\operatorname{Var}(f)=\int_0^\infty
\mathbb E[\nabla f\cdot\nabla P_tf],dt
\]

follows by differentiating \(\mathbb E[fP_tf]\), using the Gaussian generator and the limits at zero and infinity. Thus

\[
\operatorname{Var}(f)\le\mathbb E\|\nabla f\|
\frac1{\sqrt{2\pi}}\int_0^\infty\frac{e^{-t}}{\sqrt{1-e^{-2t}}},dt
=\sqrt{\pi/8}\,\mathbb E\|\nabla f\|.
\]

Responsibilities have bounded gradients, so no limiting regularization is needed for the applications here. Translation gives the same inequality under \(N(\theta,I_h)\). \(\square\)

In particular, applying (5) to \(\psi_i\) gives, label by label,

\[
p_{si}(1-p_{si})\le
\sum_{j\ne i}(1+c\|\beta_i-\beta_j\|)
\mathbb E_s[\psi_i\psi_j]. \tag{6}
\]

Indeed, \(p(1-p)=\mathbb E_s[\psi_i(1-\psi_i)]+\operatorname{Var}_s(\psi_i)\), and
\(\|\nabla\psi_i\|\le\sum_j\psi_i\psi_j\|\beta_i-\beta_j\|\).

### 4. New mass-free localization of a weakly associated center

**Theorem 4.** Assume (1) and (2). If \(\max_s p_{si}\le\delta\lt 1\), then, with \(\gamma=1-\delta\),

\[
\min_s\|\beta_i-\theta_s\|^2
\le\frac{6d_a+2K}{a_*(\gamma,K)}, \tag{7}
\]

where

\[
a_*(\gamma,K)=
\left(\frac{\sqrt{c^2K+4\gamma}-c\sqrt K}{2}\right)^2
=\left(\frac{2\gamma}{\sqrt{c^2K+4\gamma}+c\sqrt K}\right)^2.
\]

The simpler bound is

\[
\min_s\|\beta_i-\theta_s\|\le\frac{M}{1-\delta}. \tag{8}
\]

No lower bound on \(w_i\) appears in either bound. In particular, this covers a single residual center with no close fitted neighbor.

**Proof.** Set \(\alpha_i=\mathbb E_i(1-\psi_i)\in(0,1)\). Average (6) over the true labels and apply Cauchy--Schwarz to its distance term. The weak-association hypothesis gives

\[
1-\delta\le\alpha_i+c\sqrt{\alpha_iT_i}
\le\alpha_i+c\sqrt{\alpha_iK}.
\tag{9}
\]

Hence \(\alpha_i\ge a_*(1-\delta,K)\). Also, since \(\alpha_i\le\sqrt{\alpha_i}\),
\(\alpha_i\ge(1-\delta)^2/(1+c\sqrt K)^2\).

By Lemma 1, project to \(H\). Put \(U=b(X)-\beta_i\) and let \(Z\) henceforth denote the projected latent Gaussian noise. Gaussian integration by parts gives

\[
S_i:=\mathbb E_i\|Z\|^2=d_a-\mathbb E_i[Z\cdot U].
\]

Since \(\mathbb E_i\|U\|^2\le T_i\le K\),

\[
S_i\le d_a+\sqrt{KS_i}\le d_a+\tfrac12(S_i+K),
\quad\text{so}\quad S_i\le2d_a+K. \tag{10}
\]

The trace of (2) on \(H\) gives
\(\mathbb E_i[(1-\psi_i)\|\Pi_H X-\beta_i\|^2]\le d_a\). Using \(\theta_J-\beta_i=(\Pi_HX-\beta_i)-Z\), we obtain

\[
\mathbb E_i[(1-\psi_i)\|\theta_J-\beta_i\|^2]
\le2d_a+2S_i\le6d_a+2K=B_*^2. \tag{11}
\]

The left side is at least \(\alpha_i\min_s\|\theta_s-\beta_i\|^2\). Combining with the two lower bounds on \(\alpha_i\) proves (7) and (8). \(\square\)

**Nonstationary variant.** The same proof of (7)--(8) works under (2) alone after replacing \(d_a\) by
\(h_i=\dim\operatorname{span}\{\theta_s-\beta_i,\beta_j-\beta_i:s,j\}\le m+k-1\).
Take this span as the projection space; neither (9), (10), nor (11) needs stationarity. Stationarity is used above only to obtain the sharper affine dimension \(d_a\le m-1\).

#### A weighted form useful for deleting residual blocks

**Lemma 5.** For \(0\lt \eta\lt 1\), define
\(W_i(\eta)=\{s:p_{si}\le1-\eta\}\). Then

\[
\frac1m\sum_{s\in W_i(\eta)}p_{si}\|\theta_s-\beta_i\|
\le\frac{w_iM}{\eta}. \tag{12}
\]

**Proof.** On \(W_i(\eta)\), \(\eta p_{si}\le p_{si}(1-p_{si})\). Multiply (6) by \(\|\theta_s-\beta_i\|/m\) and sum over weak labels. Dropping the restriction on the nonnegative right side, its term without \(c\) is at most \(w_iB_*\sqrt{\alpha_i}\le w_iB_*\), by (11). Its distance term is at most \(cw_iB_*\sqrt{T_i}\le cw_iB_*\sqrt K\), by Cauchy--Schwarz on the joint measure indexed by \((s,i,j,X)\). Their sum is \(w_iM\). \(\square\)

### 5. Every true label without a dominant fitted center has nearby fits

Put

\[
\Lambda=2m+4\log(2k)+4,\qquad
N=\sqrt\Lambda(1+c\sqrt{mK}). \tag{13}
\]

**Lemma 6.** If \(p_{si}\le1-\eta\) for every \(i\), then at least two fitted indices obey

\[
\|\beta_i-\theta_s\|\le\frac{2N}{\eta}. \tag{14}
\]

The indices need not have different center locations.

**Proof.** Let

\[
O_s=\sum_i\mathbb E_s[\psi_i(1-\psi_i)]\le1,\qquad
T_s=\sum_{i,j}\|\beta_i-\beta_j\|^2\mathbb E_s[\psi_i\psi_j].
\]

Since \(\sum_i p_{si}=1\), the hypothesis gives \(\sum_i p_{si}(1-p_{si})\ge\eta\). Summing (6) and using Cauchy--Schwarz yields

\[
\eta\le O_s+c\sqrt{O_sT_s}.
\]

All summands are nonnegative, so

\[
T_s\le m\sum_{i,j}\|\beta_i-\beta_j\|^2\mathbb E[\psi_i\psi_j]
=m\sum_iw_iT_i\le mK.
\]

As in (9),

\[
O_s\ge\frac{\eta^2}{(1+c\sqrt{mK})^2}. \tag{15}
\]

For each \(i\) with \(\beta_i\ne\theta_s\), choose the unit vector \(u_i=(\theta_s-\beta_i)/\|\theta_s-\beta_i\|\); choose any unit vector for equality. The directional part of (2) implies

\[
\mathbb E_s[\psi_i(1-\psi_i)((X-\beta_i)\cdot u_i)^2]\le mw_i.
\]

Using \(\|\theta_s-\beta_i\|^2\le2((X-\beta_i)\cdot u_i)^2+2(Z\cdot u_i)^2\), summing, and using \(\sum_i\psi_i(1-\psi_i)\le1\), we get

\[
\sum_i\|\theta_s-\beta_i\|^2\mathbb E_s[\psi_i(1-\psi_i)]
\le2m+2\mathbb E\max_i(Z\cdot u_i)^2\le\Lambda. \tag{16}
\]

The last inequality follows from
\(\Pr\{\max_i(Z\cdot u_i)^2>t\}\le\min\{1,2ke^{-t/2}\}\), integrated in \(t\).

If a ball of radius \(U\) about \(\theta_s\) contained at most one fitted index, each distinct-index overlap edge would have an endpoint outside the ball. Counting ordered edges gives

\[
O_s\le2\sum_{i:\|\theta_s-\beta_i\|>U}\mathbb E_s[\psi_i(1-\psi_i)]
\le\frac{2\Lambda}{U^2}.
\]

At \(U=2N/\eta\), this upper bound is half the lower bound (15), a contradiction. \(\square\)

### 6. A residual-free star partition with explicit polynomial noise error

Define

\[
B_0=2\max\{M,N\},\qquad U=B_0/\eta,
\quad 0\lt \eta\lt 1/2. \tag{17}
\]

**Theorem 7.** Assume (1), (2), and \(\Delta>2U\). Then there exist nonempty paired blocks \((T_a,S_a)\) partitioning all fitted and all true indices, with no residual block, such that every block has either \(|T_a|=1\) or \(|S_a|=1\), fitted means in different blocks are distinct, and

\[
\begin{aligned}
|T_a|=1, T_a=\{i\}:\quad
&\left\|\beta_i-\frac1{|S_a|}\sum_{s\in S_a}\theta_s\right\|
\le 2\eta D+5U+8\sqrt K,\\
|T_a|\ge2, S_a=\{s\}:\quad
&\max_{i\in T_a}\|\beta_i-\theta_s\|\le U.
\end{aligned} \tag{18}
\]

**Proof.** Set \(H_i=\{s:p_{si}>1-\eta\}\). These sets are pairwise disjoint because \(1-\eta>1/2\). If \(s\in H_i\), then \(\beta_i\) is strictly closer to \(\theta_s\) than every other fitted center. Indeed, if \(\|\theta_s-\beta_j\|\le\|\theta_s-\beta_i\|\), then

\[
\psi_i(x)\le\frac{\phi(x-\beta_i)}{\phi(x-\beta_i)+\phi(x-\beta_j)}.
\]

The right side is a logistic function of a Gaussian scalar with nonpositive mean under \(N(\theta_s,I)\). Symmetry and monotonicity of the logistic function imply its expectation is at most \(1/2\), a contradiction. In particular \(\|\theta_s-\beta_i\|\le D\), and a fitted center with \(H_i\ne\varnothing\) has no coincident fitted copy.

Call \(i\) low if \(H_i=\varnothing\). Theorem 4 places every low center within \(M/\eta\le U/2\) of a true mean. The balls

\[
G_s=\{i:\|\beta_i-\theta_s\|\le U\}
\]

are disjoint. For every high center \(i\), at most one true mean lies within \(U\). Lemma 5 shows that the weak-label mass outside this ball is at most \(w_iM/(\eta U)\le w_i/2\). Therefore, writing \(h_i=|H_i|\ge1\),

\[
w_i\le h_i/m+1/m+w_i/2,
\qquad \frac{mw_i}{h_i}\le4. \tag{19}
\]

Stationarity, Gaussian integration by parts, and Lemma 2 give
\(\mathbb E_iZ=\beta_i-\mathbb E_i b=-\mathbb E_iU\), whose norm is at most \(\sqrt K\). Subtracting the weak-label terms in the stationary identity and then replacing the high probabilities by one gives

\[
\left\|\beta_i-\frac1{h_i}\sum_{s\in H_i}\theta_s\right\|
\le\eta D+\frac{mw_i}{h_i}(M/\eta+\sqrt K)
\le E:=\eta D+4M/\eta+4\sqrt K. \tag{20}
\]

It remains to convert these sets into an exhaustive partition. Let \(L_s\) denote the low indices in \(G_s\). Two simple observations control all changes:

1. If \(G_s\ne\varnothing\) and \(s\in H_i\), then \(i\in G_s\), since the high owner is the closest fitted center.
2. If \(i\in G_s\), \(t\in H_i\), and \(t\ne s\), then \(G_t=\varnothing\). Otherwise a center in \(G_t\) would be at distance at most \(U\) from \(\theta_t\), whereas \(i\) has distance at least \(\Delta-U>U\), contradicting its high ownership.

For each \(s\) with \(L_s\ne\varnothing\), form a block with true set \(\{s\}\) and fitted set \(L_s\). If \(s\) has a high owner, remove \(s\) from that owner's high set; if the owner's set thereby becomes empty, add its fitted index to this block. For each \(s\) having neither a high owner nor a low index in its ball, Lemma 6 supplies fitted indices in \(G_s\); all are high. Choose one and append \(s\) to its high set. Retain every nonempty high set as the true set of a singleton fitted block.

These operations use every low index once and every true index once. Each high index either remains a singleton or joins the block for its sole high true index. Since the balls are disjoint and observation 2 holds, any retained high set undergoes at most one operation: adding its nearby true label or removing its nearby true label. There can be no two additions, two removals, or a removal and an addition for the same high set. Thus every fitted index is also used exactly once.

A newly formed block lies wholly in \(G_s\). It therefore has error at most \(U\), whether its fitted set has one or several indices. For a retained high singleton, deleting one label from an original set of size at least two changes (20) to at most \(2E+U\); adding one label gives at most \(E+U\). Hence all singleton errors are at most

\[
2E+U=2\eta D+8M/\eta+8\sqrt K+U
\le2\eta D+5U+8\sqrt K.
\]

Finally, coincident fitted means have identical responsibilities, each at most \(1/2\). They are all low and belong to the same ball and hence the same newly formed block. High centers have no coincident copies. This proves the required distinction across different fitted blocks. \(\square\)

### 7. Exact original conclusion in a quantified large-D regime

Return to the notation of the introduction, still with \(\sigma=1\):

\[
A=72(\sqrt{2\pi}+1),\qquad
A_0=m^2k^3(m+k),\qquad R=\sqrt{D A_0}.
\]

**Corollary 8.** Suppose \(m,k\ge2\), \(B\) is a finite local minimum, and the original second separation condition holds:

\[
\Delta^2>A m^2k^3(5m+2k)D.
\]

If in addition

\[
D\ge\frac{144}{mk^2}, \tag{21}
\]

then the exact residual-free conclusion stated in the introduction holds with universal constants \(C_1=24\), \(C_2=4\). In fact the singleton error is at most \(24R\), without using the allowed additive \(m\sqrt{d_{\rm eff}}\) term. The original first separation condition is not needed for this restricted corollary.

**Proof.** For \(m,k\ge2\), the elementary bounds

\[
K\le6k,\quad M^2\le72k(m+k),\quad
\Lambda\le4(m+k),\quad N^2\le24mk(m+k)
\]

follow from \(r\le k-1\), \(d_a\le m-1\), \(\log k\le k/2\), and \((1+c\sqrt x)^2\le2+2c^2x\). Consequently

\[
B_0^2\le144mk(m+k),\qquad B_0/A_0\le3/8,
\qquad \sqrt K\le B_0/(2\sqrt2). \tag{22}
\]

Condition (21) implies \(R\ge B_0\). Choose

\[
\eta=\min\{1/4,B_0/R\},\qquad U=B_0/\eta=\max\{4B_0,R\}\le4R.
\]

The second separation condition gives
\(\Delta>\sqrt{2A}\,R>8R\ge2U\). Moreover, either branch of the choice of \(\eta\) gives

\[
\eta D\le (B_0/A_0)R\le3R/8.
\]

Theorem 7 now bounds the singleton error by

\[
2\eta D+5U+8\sqrt K
\le(3/4+20+2\sqrt2)R\lt 24R,
\]

and the multiple-block error by \(U\le4R\). These are the claimed universal constants. \(\square\)

For general \(\sigma\), replace every length by its ratio to \(\sigma\), and replace (21) by \(D_{\rm cell}/\sigma\ge144/(mk^2)\). This is exactly the scaling convention in the classification question.

### 8. Boundary of the positive theorem

The positive argument uses first-order stationarity and positive semidefiniteness of the individual diagonal Hessian blocks. It does not rely on the structural classification or auxiliary association propositions of [CSXZ24]. The affine rigidity and normalized singleton interaction estimate are inherited tools, and the bounded-function Gaussian inequality follows from the classical covariance representation [BGH01]. The new weak-center localization, weighted weak-label control, two-fit coverage and complete reassignment proof remove the residual at a polynomial noise scale.

The large-cell corollary recovers exactly the original error form under its stated additional lower bound on the cell radius. It supplies no uniform extension of the pure square-root cell-radius multiple-fit error below that bound. Part I proves that such a uniform extension is impossible under the assumptions of the introduction.


## Part III. Stable groups, purity and normalized negative curvature

### 1. Model and principal conclusions

Let \(P\) be a probability measure on \(\mathbb R^d\) with finite second moment. Fit
\[
 f_B(x)=\sum_{i=1}^k a_i\phi_\sigma(x-\beta_i),\qquad
 L(B)=-E_P\log f_B(X),                                      \tag{1.1}
\]
where \(k\ge2\), \(\sigma>0\), the weights \(a_i>0\) are fixed and sum to one, and the fitted centers are finite. Coincident centers are allowed. Define
\[
 \psi_i(x)=\frac{a_i e^{-\|x-\beta_i\|^2/(2\sigma^2)}}
 {\sum_j a_j e^{-\|x-\beta_j\|^2/(2\sigma^2)}},\quad
 M_{ij}=E_P\psi_i\psi_j,\quad d_{ij}=\|\beta_i-\beta_j\|/\sigma.
\]
Let \(E=\operatorname{span}\{\beta_i-\beta_j:i,j\in[k]\}\), \(r=\dim E\le k-1\), and \(\ell=\log(1/a_{\min})\). For \(\eta\ge0\), put
\[
 R_\eta=(1+\eta)r,\qquad
 K_\eta=(\sqrt{R_\eta}+\sqrt{R_\eta+2\ell})^2
 \le4(R_\eta+\ell).                                        \tag{1.2}
\]
In the original equal-weight model, \(\ell=\log k\).

For a nonempty proper group \(G\subset[k]\), let
\[
 q_G=\sum_{i\in G}\psi_i,\quad W_G=E_Pq_G>0,\quad
 T_G=\frac1{W_G}\sum_{i\in G,j\notin G}d_{ij}^2M_{ij}.        \tag{1.3}
\]
Write \(H_G\) for the Hessian at zero of the function which sends \(v\in\mathbb R^d\) to \(L\) with every \(\beta_i\), \(i\in G\), replaced by \(\beta_i+v\). A stationary configuration is not needed for this definition.

**Theorem 1 (stable group interaction).** If
\[
 H_G\succeq-\eta W_G\sigma^{-2} I_d,                         \tag{1.4}
\]
then \(T_G\le K_\eta\). The conclusion uses no Gaussian assumption on \(P\), no first-order stationary condition, and no lower bound on \(W_G\). It holds for arbitrary within-group geometry and fixed positive fitting weights.

Now suppose
\[
 P=\sum_{s=1}^m\pi_s P_s,\qquad \pi_s>0,\qquad
 \sum_s\pi_s=1,                                            \tag{1.5}
\]
and each source law satisfies the following bounded-function variance inequality with one common finite constant \(C\):
\[
 \operatorname{Var}_{P_s}(h)\le C E_{P_s}\|\nabla h\|
 \quad\text{for every smooth }h:\mathbb R^d\to[0,1]
 \text{ with bounded first and second derivatives}.          \tag{1.6}
\]
Set \(b=C/\sigma\). For \(P_s=N(\theta_s,\Sigma_s)\) with \(\|\Sigma_s\|_{\rm op}\le\tau^2\), including singular covariances, one can take
\[
 C=c\tau,\qquad c=\sqrt{\pi/8}.                             \tag{1.7}
\]
The classical variance inequality used here is proved in Section 3 and is not claimed as a new Gaussian inequality.

**Theorem 2 (purity and mass of a separated stable group).** Suppose (1.4)--(1.6) hold and \(d_{ij}\ge\rho>0\) for all \(i\in G,j\notin G\). Set
\[
 p_{sG}=E_{P_s}q_G,\qquad
 \varepsilon=K_\eta(\rho^{-2}+b\rho^{-1}).                   \tag{1.8}
\]
Then
\[
 \sum_s\pi_s p_{sG}(1-p_{sG})\le\varepsilon W_G.             \tag{1.9}
\]
Consequently, when \(\varepsilon\lt 1\),
\[
 \max_s p_{sG}\ge1-\varepsilon,\qquad
 W_G\ge\pi_{\min}(1-\varepsilon).                           \tag{1.10}
\]
For every \(\delta>0\),
\[
 \sum_{s:p_{sG}\le1-\delta}\pi_s p_{sG}
 \le (\varepsilon/\delta)W_G.                              \tag{1.11}
\]
No assignment of true means to fitted Voronoi cells is assumed.

**Theorem 3 (a complete coarse partition).** Form the graph on \([k]\) with an edge when \(d_{ij}\lt \rho\), and let its connected components be \(G_1,\ldots,G_q\). Suppose (1.4) holds for every proper \(G_a\), with the same \(\eta\). If \(\varepsilon\lt 1/2\), then \(q\le m\), every group has mass at least \(\pi_{\min}(1-\varepsilon)\), and each group captures at least \(1-\varepsilon\) of a distinct source component. A group of size \(g\) has diameter at most \((g-1)\rho\sigma\).

Furthermore, write \(p_{sa}=E_{P_s}q_{G_a}\) and assign source label \(s\) to a maximizing group \(a(s)\), breaking ties deterministically. Then
\[
 \sum_s\pi_s(1-p_{s,a(s)})\le\varepsilon,\qquad
 \sum_a\left|W_{G_a}-\sum_{s:a(s)=a}\pi_s\right|
 \le2\varepsilon.                                         \tag{1.12}
\]
If \(\varepsilon\lt \pi_{\min}/2\), every source has a unique maximizing group with \(p_{s,a(s)}>1/2\), and every group receives at least one source. Thus this assignment gives nonempty partitions of both the fitted and source index sets. A block may contain several fitted centers and several source components; excluding such blocks or refining them at the original error scale is not part of this theorem.

For heterogeneous Gaussian sources and a positive-semidefinite full likelihood Hessian, the explicit choice
\[
 \rho=4(K_0+1)(1+\tau/\sigma)                              \tag{1.13}
\]
gives \(\varepsilon\lt 1/4\). Hence there are at most \(m\) groups, each of mass greater than \(3\pi_{\min}/4\). In particular, for equal true and fitted weights and matched spherical covariance, the group separation scale is \(O(k)\sigma\), independent of ambient dimension, true separation, and true positions. The maximum group diameter is \(O(k^2)\sigma\).

For every prescribed \(0\lt \epsilon\lt 1\), one may instead take
\[
 \rho\ge\max\{\sqrt{2K_\eta/\epsilon},\;2bK_\eta/\epsilon\}
                                                               \tag{1.14}
\]
to ensure \(\varepsilon\le\epsilon\). Strict inequalities give strict conclusions at thresholds. For equal source weights, choosing \(\epsilon\lt 1/(2m)\) gives the two-sided nonempty coarse partition at a scale \(O(mk)\sigma\) in the matched spherical case.

### 2. Proof of the distribution-free group theorem

Work first in units \(\sigma=1\). At every \(x\), define the internal and external conditional posterior means \(b_G,b_O\), covariance matrices \(C_G,C_O\), and entropies using probabilities \(\psi_i/q\) and \(\psi_j/(1-q)\), respectively; here \(q=q_G\in(0,1)\). Let
\[
 z=x-b_G(x),\quad u=(1-q)(b_O-b_G),\quad
 V=(1-q)\{\|b_O-b_G\|^2+\operatorname{tr}C_G+
                                      \operatorname{tr}C_O\}.
                                                               \tag{2.1}
\]
Then \(E_{\nu_G}V=T_G\), where \(d\nu_G=q\,dP/W_G\), and
\[
 \|u\|^2\le(1-q)V.                                         \tag{2.2}
\]
All fitted differences and \(u\) lie in \(E\). Let \(\Pi\) denote orthogonal projection onto \(E\).

Direct differentiation of the fitted likelihood along a common translation gives the exact identity
\[
 H_G=W_G I_d-E_P\big[q C_G+q(1-q)zz^T\big].                 \tag{2.3}
\]
Indeed the first derivative of the log fitted density is \(q v^Tz\), and its second derivative is
\(-q\|v\|^2+q v^TC_Gv+q(1-q)(v^Tz)^2\). The matrices \(C_G\) have range in \(E\). From (1.4), after projecting and taking the trace,
\[
 A:=E_{\nu_G}\operatorname{tr}C_G\ge0,\quad
 S:=E_{\nu_G}(1-q)\|\Pi z\|^2\ge0,\quad A+S\le R_\eta.
                                                               \tag{2.4}
\]

Here is an entropy calculation that also permits unequal fixed fitting weights. Let \(p_i=\psi_i/q\), \(i\in G\), and let \(D(\psi\Vert a)=\sum_j\psi_j\log(\psi_j/a_j)\). The exact likelihood ratio identity, averaged first over \(j\) and then over \(i\in G\), gives
\[
 V=2u^Tz+2(1-q)\operatorname{tr}C_G+2\mathcal E,             \tag{2.5}
\]
where
\[
 \mathcal E=\log q+\sum_{i\in G}p_i\log(p_i/a_i)
                    -D(\psi\Vert a)\le\ell.                \tag{2.6}
\]
To verify the last inequality, use \(\log q\le0\), \(D(\psi\Vert a)\ge0\), and
\(\sum_i p_i\log(p_i/a_i)\le\sum_i p_i\log(1/a_i)\le\ell\).
For equal fitting weights this term is exactly
\(\log q+H(\psi)-H(p)\), recovering the same bound \(\log k\).
One may also verify (2.5) by observing that the averaged within-group squared-distance contribution is \(2q\operatorname{tr}C_G\), while averaging \((\bar b-\beta_i)^T(x-\beta_i)\) gives \(u^Tz+\operatorname{tr}C_G\).

Write \(T=E_{\nu_G}V\). Cauchy--Schwarz, (2.2), and (2.4) imply
\[
 E_{\nu_G}u^Tz\le\sqrt{TS}\le\sqrt{T(R_\eta-A)}.
\]
Averaging (2.5) now gives
\[
 T\le2\sqrt{T(R_\eta-A)}+2A+2\ell.                         \tag{2.7}
\]
If \(T\le4R_\eta\), then \(T\le K_\eta\). Otherwise the function
\(A\mapsto\sqrt{T(R_\eta-A)}+A\) is decreasing on \([0,R_\eta]\): its derivative is \(1-\sqrt T/(2\sqrt{R_\eta-A})\lt 0\) in the interior. Thus (2.7) implies
\(T\le2\sqrt{TR_\eta}+2\ell\). Solving the quadratic inequality in \(\sqrt T\) proves \(T\le K_\eta\). If \(R_\eta=0\), (2.7) directly gives \(T\le2\ell\); in fact all fitted centers then coincide and \(T=0\). Rescaling space restores \(\sigma\).

For fixed finite centers all posterior functions and their first two spatial derivatives are bounded. Parameter derivatives of \(\log f_B\) over a compact neighborhood are dominated by a fixed multiple of \(1+\|X\|^2\). Finite second moment therefore justifies the differentiation and integrations above. There is no division by zero, since \(0\lt q\lt 1\) and \(W_G>0\).

### 3. Gaussian variance and the cut inequality

For a standard Gaussian \(Z\) and a smooth \(h\in[0,1]\) with bounded first two derivatives,
\[
 \operatorname{Var}(h(Z))\le c E\|\nabla h(Z)\|,
 \qquad c=\sqrt{\pi/8}.                                    \tag{3.1}
\]
This is a classical Gaussian covariance/isoperimetric consequence; the covariance interpolation below is also described by Bobkov, Götze, and Houdré, *Bernoulli* 7 (2001), 439--451, DOI [10.2307/3318495](https://doi.org/10.2307/3318495). We give the calculation to fix all constants used here.

Let \(Z,Y\) be independent standard Gaussians and \(Z_t=tZ+\sqrt{1-t^2}Y\). Gaussian integration by parts gives
\[
 \frac d{dt}E[h(Z)h(Z_t)]
       =E\langle\nabla h(Z),\nabla h(Z_t)\rangle,
       \qquad 0\lt t\lt 1.                                      \tag{3.2}
\]
The second-derivative terms from integration by parts in \(Z\) and \(Y\) cancel. Conditional integration by parts in \(Y\) gives
\[
 E_Y\nabla h(tz+\sqrt{1-t^2}Y)
  =\frac{E_Y[Yh(tz+\sqrt{1-t^2}Y)]}{\sqrt{1-t^2}}.
\]
For any unit vector \(v\), boundedness \(0\le h\le1\) implies
\(\left|E[(v^TY)h]\right|\le E[(v^TY)_+]=1/\sqrt{2\pi}\).
This holds for the vector direction of the conditional expectation as well, so its norm is at most \(1/\sqrt{2\pi}\). Integrating (3.2), bounded by
\(E\|\nabla h(Z)\|/[\sqrt{2\pi}\sqrt{1-t^2}]\), proves (3.1). The bound is integrable at \(t=1\); continuity and dominated convergence justify the endpoint. Smooth approximations to a central halfspace show that the constant is sharp. This sharpness concerns the classical inequality, not novelty of the present application.

For \(X=\theta+\Sigma^{1/2}Z\), the chain rule gives
\[
 \operatorname{Var}(h(X))\le c E\|\Sigma^{1/2}\nabla h(X)\|
                          \le c\tau E\|\nabla h(X)\|.       \tag{3.3}
\]
The calculation remains valid for singular \(\Sigma\).

For any group \(G\), variance decomposition and differentiation of the posterior give
\[
 \sum_s\pi_s p_{sG}(1-p_{sG})
 =E_P[q_G(1-q_G)]+\sum_s\pi_s\operatorname{Var}_{P_s}(q_G),
                                                               \tag{3.4}
\]
\[
 q_G(1-q_G)=\sum_{i\in G,j\notin G}\psi_i\psi_j,\qquad
 \nabla q_G=\sigma^{-2}\sum_{i\in G,j\notin G}
                \psi_i\psi_j(\beta_i-\beta_j).              \tag{3.5}
\]
The internal terms cancel algebraically in (3.5), before any inequality is applied. Applying (1.6) and the triangle inequality yields, at every configuration,
\[
 \boxed{\sum_s\pi_s p_{sG}(1-p_{sG})
       \le\sum_{i\in G,j\notin G}(1+b d_{ij})M_{ij}.}        \tag{3.6}
\]
In particular this argument does not approximate a union of fitted Voronoi cells by a convex set.

### 4. Proof of the mass, purity, and coarse partition conclusions

For \(d\ge\rho\), \((1+bd)/d^2\le\rho^{-2}+b\rho^{-1}\). Apply this scalar inequality in (3.6), then Theorem 1, to prove (1.9). The weights \(\omega_s=\pi_sp_{sG}/W_G\) form a probability distribution. Hence
\(\sum_s\omega_s(1-p_{sG})\le\varepsilon\), proving the first inequality of (1.10). Its second follows from \(W_G\ge\pi_sp_{sG}\) for the maximizing source. Restricting the sum to \(p_{sG}\le1-\delta\) proves (1.11).

Across distinct graph components all distances are at least \(\rho\). If there is only one component, all conclusions about mass, source assignment, and group count hold directly. Otherwise apply (1.10) to each component. If \(\varepsilon\lt 1/2\), each has an anchor source with \(p_{sG}>1/2\), and two groups cannot share that source, since their responsibilities sum to one. This proves the group-count bound. The diameter bound follows by a simple path with at most \(g-1\) edges.

Summing (1.9) over all groups gives
\[
 \sum_s\pi_s\left(1-\sum_a p_{sa}^2\right)\le\varepsilon.    \tag{4.1}
\]
Since \(\sum_a p_{sa}^2\le\max_a p_{sa}\), the first part of (1.12) follows. Put \(t_a=\sum_{s:a(s)=a}\pi_s\). Then
\[
 \sum_a|W_{G_a}-t_a|
 \le\sum_s\pi_s\sum_a|p_{sa}-\mathbf1_{a=a(s)}|
 =2\sum_s\pi_s(1-p_{s,a(s)}),
\]
proving the second. Equation (4.1) also gives the pointwise bound
\(1-\max_a p_{sa}\le\varepsilon/\pi_s\). Thus \(\varepsilon\lt \pi_{\min}/2\) makes the maximizing group unique. Each group's anchor is assigned back to that group, so the source blocks are nonempty.

For (1.13), with \(h=\tau/\sigma\),
\[
 K_0\rho^{-2}\le1/64,\qquad
 c h K_0\rho^{-1}\lt c/4\lt 3/16.
\]
Thus \(\varepsilon\lt 13/64\lt 1/4\). The constants are intentionally conservative. Formula (1.14) bounds the two summands of \(\varepsilon\) separately by \(\epsilon/2\).

### 5. Negative curvature with a responsibility normalization

The preceding statements have direct contrapositives that do not require exact stationarity. For a fixed partition with cross-group distance at least \(\rho\), define \(\varepsilon_\eta=K_\eta(\rho^{-2}+b\rho^{-1})\). If \(\varepsilon_\eta\lt 1/2\) and the partition has more than \(m\) groups, then at least one group satisfies
\[
 \lambda_{\min}(H_G)\lt -\eta W_G/\sigma^2.                    \tag{5.1}
\]
The same conclusion for a specified group holds if \(\varepsilon_\eta\lt 1\) and
\(W_G\lt \pi_{\min}(1-\varepsilon_\eta)\). More directly, it holds whenever the observed source impurity exceeds \(\varepsilon_\eta W_G\).

Indeed each violation contradicts Theorem 2 or 3 if the corresponding group translation Hessians all satisfy (1.4). For a witnessing unit vector \(v\), make the full parameter displacement \(V_i=v\) for \(i\in G\) and zero otherwise. Then
\[
 D^2L[V,V]=v^TH_Gv,
 \qquad \sum_i(E_P\psi_i)\|V_i\|^2=W_G.                    \tag{5.2}
\]
Thus (5.1) is a negative Rayleigh quotient bounded above by \(-\eta\) for the responsibility-weighted, \(\sigma^2\)-scaled Hessian. In Euclidean parameter norm it is bounded above by \(-\eta W_G/(|G|\sigma^2)\); no uniform lower bound on this absolute curvature is claimed. At a stationary point, a strictly negative bound certifies a strict saddle. Such a certificate must not be replaced by a floating-point absolute eigenvalue tolerance when \(W_G\) is small.

### 6. An unconditional singleton association inequality

Specialize to equal fitting weights and matched spherical Gaussian source components. Suppose that for every source mean \(\theta_s\) there is \(j\ne i\) with
\(\|\theta_s-\beta_j\|\le\|\theta_s-\beta_i\|\). This includes coincident fits and ties. Under source \(s\),
\[
 A(X)=\sigma^{-2}(\beta_j-\beta_i)^T
                       (X-(\beta_i+\beta_j)/2)
\]
is a symmetric Gaussian plus a nonnegative mean. Pointwise
\(\psi_i(X)\le(1+e^{A(X)})^{-1}\). The logistic function is decreasing and its values at \(t\) and \(-t\) sum to one. Consequently \(E_s\psi_i\le1/2\). The cut inequality (3.6) now gives
\[
 w_i\le2\sum_{j\ne i}(1+c d_{ij})M_{ij}.                    \tag{6.1}
\]
This formula retains a nonzero term at small distances. It does not invoke the association propositions in Chen--Song--Xi--Zhang.

If \(H_{ii}\succeq0\), \(K=K_0\), and \(\rho=\min_{j\ne i}d_{ij}>0\), Theorem 1 and (6.1) imply
\[
 1\le2K(\rho^{-2}+c\rho^{-1}),\qquad
 \rho\le cK+\sqrt{c^2K^2+2K}.                              \tag{6.2}
\]
Thus a fitted center with no strict true-mean Voronoi association cannot be farther than \(O(k)\sigma\) from every other fitted center at a positive-semidefinite configuration. This is a necessary-condition theorem, not a claim that a center near a fitted neighbor is correctly associated.

### 7. Dependence and scope

Under positive semidefiniteness of all diagonal Hessian blocks, the group cross-interaction bound follows directly by summing Part II's singleton estimate and discarding nonnegative internal edges. The common-translation proof above has a weaker premise: only the translation Hessian of the specified group is constrained. The posterior variance-to-cut bridge then yields the separated-group conclusions. Its extensions to heterogeneous Gaussians and other source laws satisfying (1.6) share this same mechanism.

The group mass lower bound is a bound for an entire separated group, not for every individual fitted center. The coarse partition can contain many fitted centers and many true components in the same block. Its absence of a true-separation premise does not make it a uniform strengthening of the finer geometric classification. The negative-curvature statements use responsibility normalization and do not promise an absolute Euclidean curvature gap when group mass is small.


## Computational diagnostics and their role

The proofs in Parts I–III are analytic. Finite quadrature calculations are supplied separately to make the small angular curvature and the distinction between full and restricted Hessians inspectable. For the Part I family, the complete five-dimensional gradient and Hessian were evaluated at \(a=10,12,16\). Their least eigenvalues were approximately \(5.5181\times10^{-11}\), \(1.3634\times10^{-15}\), and \(1.7236\times10^{-27}\). Increased arithmetic precision and quadrature order left the small eigenvalues consistent. These are finite numerical diagnostics without interval bounds. In particular, these numerical values of \(a\) do not meet the large first separation threshold of the classification question; that requirement is satisfied by the analytic sufficiently-large-\(a\) construction, not by these experiments.

The variance-to-cut identities were additionally checked by exact rational arithmetic on finite posterior configurations and by finite Gaussian quadrature examples. These computations verify implementation and illustrative instances, not universal inequalities. The exact derivative identities and the self-contained analytic proofs supply the mathematical conclusions.

## References

- **[CSXZ24]** Yudong Chen, Dogyoon Song, Xumei Xi and Yuqian Zhang. *Local Minima Structures in Gaussian Mixture Models*. IEEE Transactions on Information Theory **70**(6), 4218–4257, 2024. DOI: https://doi.org/10.1109/TIT.2024.3374716. Mathematical text inspected: https://arxiv.org/html/2009.13040v3. Typeset journal full text not inspected.
- **[JZBWJ16]** Chi Jin, Yuchen Zhang, Sivaraman Balakrishnan, Martin J. Wainwright and Michael I. Jordan. *Local Maxima in the Likelihood of Gaussian Mixture Models: Structural Results and Algorithmic Consequences*. Advances in Neural Information Processing Systems **29**, 2016. Official proceedings: https://proceedings.neurips.cc/paper/2016/file/3875115bacc48cca24ac51ee4b0e7975-Paper.pdf.
- **[BGH01]** Sergey G. Bobkov, Friedrich Götze and Christian Houdré. *On Gaussian and Bernoulli covariance representations*. Bernoulli **7**(3), 439–451, 2001. DOI: https://doi.org/10.2307/3318495. Author PDF: https://www-users.cse.umn.edu/~bobko001/papers/2001_Bernoulli_BGH.pdf.
- **[ZXFD26]** Mo Zhou, Weihang Xu, Maryam Fazel and Simon S. Du. *Global Convergence of Gradient EM for Over-Parameterized Gaussian Mixtures*. arXiv:2506.06584v2, 18 August 2026. https://arxiv.org/html/2506.06584v2.
- **[WCF26]** Jingxing Wang, Vasileios Charisopoulos and Maryam Fazel. *Local linear convergence of gradient methods for overparameterized Gaussian mixtures*. arXiv:2605.30936v1, 29 May 2026. https://arxiv.org/html/2605.30936v1.
- **[Mena26]** Gonzalo Mena. *On model-based clustering with entropic optimal transport*. arXiv:2605.03240v1, 5 May 2026. https://arxiv.org/html/2605.03240v1.

The literature comparison is limited to the accessible versions and identified results above. The construction resolves the explicitly quantified classification question stated here; it does not establish a global priority claim, an algorithmic recovery guarantee, a finite-sample theorem, or a result with learned weights or variance.
