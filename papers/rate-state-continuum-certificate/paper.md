# Finite certificates for continuum rate-and-state stability
## Unbounded elasticity, quantitative decay, and certified approximation

**Academic manuscript v2 — 29 November 2026.** The claims concern local linear quasistatic stability.

### Abstract

A stable finite fault matrix need not provide a decay estimate for the underlying continuum. We give a quantitative certificate for a scalar, single-state rate-and-state model with bounded measurable heterogeneous materials and a possibly unbounded self-adjoint elastic operator. If the relaxation rate and the squared isolated critical frequency have the same ordering, a uniform elastic margin above the local weakening stiffness implies a bound on the complete closed-right-half-plane resolvent. An explicit squared-resolvent inversion then yields exponential decay with constants independent of the high-frequency elastic spectrum. We specialize the theorem to planar antiplane elasticity, prove that a fully finite Fourier collocation discretization converges and eventually inherits the same margin, and obtain convergence uniformly over all nonnegative times. A homogeneous infinite-fault example shows why positivity on every nonzero displacement, or stability at every nonzero Fourier frequency, cannot replace a uniform margin. A finite Fourier-block certificate controls the omitted tail, encloses the continuum stiffness margin with an explicit O(J⁻¹) error, and is complete for every strictly positive margin. Rigorous coefficient enclosures make this certificate computable under stated input assumptions. An exact rational example passes although the elementary local-foundation test fails. The finite-dimensional material-ordering principle is treated as shared background; the contribution is the closed connection between finite evidence, continuum decay and convergent approximation.

## 1. Scope and relation to existing work

Rate-and-state critical stiffness and the conversion of a homogeneous spatial Fourier mode to a spring-slider problem are classical [1,2]. Heterogeneous-fault stability has been studied through eigenvalue analysis and reduced models [3]. Recent finite-asperity and finite-fault work emphasizes that loading, boundaries and the base state matter [4]. None of these facts license replacing a continuum stability argument by a list of discrete eigenvalues.

Continuum friction and stable discretizations are also established subjects. Duru et al. derive continuous and discrete energy estimates for dynamic antiplane rupture [5]. Stiernström et al. develop a linearized frictional adjoint and a dual-consistent discretization [6]. Continuum linear stability and positive direct-effect requirements are also classical [9]; rigorous viscoelastic contact solvability has been treated by different variational methods [10]. The present result is a sufficient, quantitative decay certificate for a time-independent quasistatic linearization with spatially heterogeneous materials. It does not settle general elastodynamic or time-dependent frictional well-posedness. Aldam et al. analyze a distinct geometry-induced instability involving normal-stress feedback [7]; that mechanism is not present in this model.

Our hypotheses permit arbitrary spatial oscillations of bounded material fields and do not require them to commute with elasticity. They require positive direct effect, positive relaxation and velocity weakening everywhere. Mixed velocity-strengthening regions, inertia, evolving normal stress, multiple internal states at one point and nonlinear rupture lie outside the theorem.

## 2. Model and legitimate operator realization

Let H=L²(X,μ;C), where the measure space is nonzero and sigma-finite. The inner product is conjugate linear in its first argument. Real measurable functions satisfy


$$
0< a_-\le a\le a_+,\qquad
0< r_-\le r\le r_+,\qquad
0< e_-\le e\le e_+ .
\tag{2.1}
$$


Their multiplication operators are A,R,E. Set B=E+AR, b_+=e_++a_+r_+, and ν=er/a. Let K be a densely defined positive self-adjoint operator. Its closed form is denoted k, with form domain V=D(K^{1/2}). A form inequality K−E≥δI means


$$
k[u,u]-\langle u,Eu\rangle\ge\delta\|u\|^2
\quad(u\in V),\qquad \delta>0.
\tag{2.2}
$$


The linear equations are


$$
A\dot u=-Ku+Bz,\qquad \dot z=\dot u-Rz.
\tag{2.3}
$$


For the usual one-state aging law, let V_0>0 be the steady speed, D_c the state-evolution distance, σ the fixed effective normal stress, and α_f,β_f the dimensionless friction coefficients. Linearizing θ'=1−vθ/D_c and setting z=−V_0δθ gives (2.3) with


$$
a=\sigma\alpha_f/V_0,\quad r=V_0/D_c,\quad
e=\sigma(\beta_f-\alpha_f)/D_c,\quad
B=\sigma\beta_f/D_c .
\tag{2.4}
$$


Thus ν=[(β_f−α_f)/α_f](V_0/D_c)^2. All inequalities in (2.1) refer to the chosen fixed units; the explicit norm constants below are written after nondimensionalization. No inference about empirical parameter distributions is made.

Put y=z−u. On the state space H⊕H define


$$
G\binom u y=
\binom{A^{-1}(B-K)u+A^{-1}By}{-Ru-Ry},
\qquad D(G)=D(K)\oplus H.
\tag{2.5}
$$


The change (u,z)↔(u,y) is bounded and invertible. It avoids products such as KR on an unspecified domain. A bounded measurable R need not map D(K) into itself.

### Proposition 2.1 — Generation

G generates an analytic strongly continuous semigroup T(t). In the equivalent norm


$$
\|(u,y)\|_A^2=\langle u,Au\rangle+\|y\|^2
\tag{2.6}
$$


one has $\|T(t)\|_A\le e^{P_0t}$, where


$$
P_0=\left[(b_+/a_-)^2+(b_+^2+r_+^2)/a_-\right]^{1/2}.
\tag{2.7}
$$


**Proof.** Write G=G_0+P, where G_0=diag(−A^{-1}K,−R). The map (u,y)↦(A^{1/2}u,y) is an isometry from (2.6) to the usual product norm. It transforms the first diagonal operator to −A^{-1/2}KA^{-1/2}. This is the self-adjoint operator associated with the closed positive form k[A^{-1/2}v,A^{-1/2}w]. Its operator domain is {v:A^{-1/2}v∈D(K)}: testing the form against A^{1/2}D(K^{1/2}) gives exactly that condition. Consequently G_0 generates an analytic contraction semigroup by the spectral theorem.

Under the same isometry, P has multiplication blocks B/A, B/√A, −R/√A,0. The norm of this block operator is at most the Frobenius norm of the matrix of the three displayed uniform bounds, namely P_0. The bounded perturbation theorem, or its convergent Duhamel series, gives generation and the growth bound. Bounded perturbation also preserves analyticity. These are standard semigroup facts [8]; the material and domain identification above is part of the present argument. ∎

## 3. Ordered materials and a full resolvent certificate

Let S be the joint essential range of (r,ν). We call the materials ordered if


$$
(r_1-r_2)(\nu_1-\nu_2)\ge0
\quad\text{for every }(r_1,\nu_1),(r_2,\nu_2)\in S.
\tag{3.1}
$$


The equivalent product-measure almost-everywhere condition follows because failure is an open condition on a pair of essential values; sigma-finiteness lets positive-measure neighborhoods be restricted to finite positive measure. Conversely, the joint essential range is a closed full-measure support, so the range condition implies the almost-everywhere one. Equal relaxation rates or equal ν values are allowed. Constant friction ratio (β_f−α_f)/α_f yields ν proportional to r² and therefore satisfies (3.1).

For Re s≥0 define the closed pencil on D(K)


$$
M(s)=K+sA-Bs(s+R)^{-1}
=(K-E)+h(s),\quad
h(s)=A(s^2+\nu)(s+R)^{-1}.
\tag{3.2}
$$


Here ν denotes its multiplication operator. Every term added to K is bounded for a fixed s. No polynomial involving KR is needed.

### Lemma 3.1 — A separating relaxation value

For every real t there exists ρ∈[r_-,r_+] such that

$$
(r-\rho)(\nu-t)\ge0\quad\text{almost everywhere}.
\tag{3.3}
$$


**Proof.** If both subsets of S given by ν< t and ν>t are nonempty, (3.1) implies that every r in the first is no larger than every r in the second. Choose ρ between their supremum and infimum. If the lower subset is empty take ρ=r_-; if the upper subset is empty take ρ=r_+. Points with ν=t impose no condition. ∎

### Lemma 3.2 — Rotated coercivity

Assume (3.1) and (2.2). For s=x+iy, x≥0, y≠0, take t=x²+y² and ρ from Lemma 3.1. Then, with ζ=1−iρ/y,


$$
\operatorname{Re}\langle u,\zeta M(s)u\rangle
\ge\delta\|u\|^2\quad(u\in D(K)).
\tag{3.4}
$$


**Proof.** Direct multiplication gives, pointwise,


$$
\operatorname{Re}(\zeta h(s))
=\frac{a}{(x+r)^2+y^2}
\{(r-\rho)(\nu-t)+x(\nu+t+2r\rho)+2rx^2\}\ge0.
\tag{3.5}
$$


All terms on the right are nonnegative. The form of K−E is real and its coefficient in Re ζ is one. Adding its lower bound proves (3.4). ∎

### Theorem 3.3 — Uniform closed-half-plane resolvent

Define

$$
L=a_++b_+/r_-,\quad y_0=\delta/(2L),\quad
H_M=\max\left\{\frac2\delta,\,
\frac{\sqrt{1+(r_+/y_0)^2}}{\delta}\right\}.
\tag{3.6}
$$

For every Re s≥0, M(s) is bijective D(K)→H and

$$
\|M(s)^{-1}\|\le H_M.
\tag{3.7}
$$


The entire closed right half-plane belongs to the resolvent set of G, and in the ordinary product norm

$$
\|(s-G)^{-1}\|\le C_G
:=\sqrt2 H_M\sqrt{a_+^2+(b_+/r_-)^2}+1/r_-.
\tag{3.8}
$$


**Proof.** For a real x≥0, h(x)>0 and M(x)≥δI; hence its inverse has norm at most δ^{-1}. Differentiating only the bounded part of (3.2) gives

$$
M'(s)=A-BR(s+R)^{-2},\qquad \|M'(s)\|\le L
\quad(\operatorname{Re}s\ge0).
$$

For |y|≤y_0 the bounded perturbation M(x+iy)−M(x) has norm at most δ/2; the Neumann series proves inverse norm at most 2/δ.

For |y|≥y_0, (3.4) and Cauchy–Schwarz give

$$
\|M(s)u\|\ge
\delta[1+(r_+/y_0)^2]^{-1/2}\|u\|.
$$

A closed operator with this lower bound has closed range. Its adjoint is M(\bar s), on the same domain, and has the same lower bound. Its adjoint kernel is zero, so the range is dense as well as closed. This proves bijectivity, including exclusion of continuous and residual spectrum, and proves (3.7).

For (s−G)(u,y)=(f,g), the second equation gives

$$
y=(s+R)^{-1}(g-Ru),
\quad
M(s)u=Af+B(s+R)^{-1}g .
\tag{3.9}
$$

The inverse in (3.7) maps H into D(K), so these are legitimate resolvent formulas. Since $\|R(s+R)^{-1}\|\le1$,

$$
\|u\|\le H_M(a_+\|f\|+(b_+/r_-)\|g\|),\quad
\|y\|\le\|u\|+\|g\|/r_- .
$$

The triangle and Cauchy–Schwarz inequalities yield (3.8). ∎

## 4. Explicit exponential decay, independent of elastic cutoff

Put

$$
\kappa_A=\max(\sqrt{a_+},1)\max(1/\sqrt{a_-},1),\quad
C_*=\kappa_A C_G,\quad
\gamma=(2C_*)^{-1},\quad
W=\max(2P_0,1/C_*),
\tag{4.1}
$$

and

$$
M_*=\max\left\{
\exp(P_0C_*+1/2),\quad
\frac4\pi\left(C_*W+\frac1{C_*W}\right)
\right\}.
\tag{4.2}
$$


### Theorem 4.1 — Quantitative continuum stability

Under (2.1), (2.2) and (3.1),

$$
\|T(t)\|_A\le M_*e^{-\gamma t}\qquad(t\ge0).
\tag{4.3}
$$

The constants depend only on the material bounds and δ. They do not depend on dimension, the top of the elastic spectrum, an elastic mesh size or the material oscillation length.

**Proof.** Norm equivalence turns (3.8) into the weighted resolvent bound C_* on Re s≥0. The resolvent identity, applied at i Im s, extends it to the strip Re s≥−γ, with bound 2C_*.

For every real x and |ω|≥2P_0, the self-adjoint operator G_0 in the weighted space has
$\|(x+i\omega-G_0)^{-1}\|\le|\omega|^{-1}$.
The Neumann series for P therefore gives

$$
\|(x+i\omega-G)^{-1}\|_A\le2/|\omega|.
\tag{4.4}
$$

This estimate is needed on horizontal contour segments and on the line x=−γ.

Choose c>P_0. The Laplace transform and Fubini identity for a strongly continuous semigroup give

$$
\int_0^\infty t e^{-st}T(t)\,dt=(s-G)^{-2}
\quad(\operatorname{Re}s=c).
$$

The squared resolvent is integrable along that vertical line by (4.4). Fourier inversion, first applied to each vector, gives the inverse formula for tT(t). Shift the vertical contour from c to −γ. The rectangle lies in the resolvent set; the horizontal integrals vanish because their bounded length times the squared-resolvent norm is O(|ω|^{-2}). Thus for t>0

$$
tT(t)=\frac1{2\pi}\int_{\mathbb R}
 e^{(-\gamma+i\omega)t}(-\gamma+i\omega-G)^{-2}\,d\omega .
\tag{4.5}
$$

The integral is absolutely convergent in operator norm. Near ω=0 use 2C_*; for |ω|≥W use 2/|ω|. The integral of the squared norms is at most
$8C_*^2W+8/W$.
Consequently

$$
\|T(t)\|_A\le e^{-\gamma t}
\frac4{\pi t}(C_*^2W+1/W).
$$

For t≥C_* this is bounded by the second term in (4.2). For 0≤t≤C_*, Proposition 2.1 gives
$e^{P_0t}\le e^{P_0C_*+1/2}e^{-\gamma t}$.
This proves (4.3). In particular, the proof does not infer decay merely from the absence of eigenvectors. ∎

The estimates are deliberately conservative certificates, not optimal decay rates. A prescribed lower bound δ is essential to uniformity over an elastic family.


### Corollary 4.2 — A smaller explicit prefactor

Let $A_{\rm inv}=(4/\pi)(C_*^2W+1/W)$. For every splitting time $\tau>0$, the same proof gives

$$
\|T(t)\|_A\le
\max\{e^{(P_0+\gamma)\tau},A_{\rm inv}/\tau\}\,e^{-\gamma t}.
\tag{4.6}
$$

Indeed use the growth bound up to $\tau$ and (4.5) after $\tau$. The choice $\tau=C_*$ retains (4.2). The alternative $\tau=(P_0+\gamma)^{-1}$ gives

$$
M_{\rm alt}=\max\{e,\ A_{\rm inv}(P_0+\gamma)\}.
\tag{4.7}
$$

Either bound, or their minimum, is valid. This removes an unnecessarily large exponential prefactor while leaving the decay rate and all hypotheses unchanged.

## 5. A physical nonlocal operator and a sharp warning about margins

### Proposition 5.1 — Planar antiplane elasticity

For two identical quasistatic elastic half-spaces with shear modulus μ_s, the restoring shear traction for an antiplane slip Fourier component is $-(\mu_s/2)|\xi|\widehat u(\xi)$. Indeed the harmonic extension into either half-space is its boundary displacement times e^{−|\xi||y|}; symmetric opposite displacements ±u/2 have slip u, and differentiating their extensions gives that traction. Therefore a local loading foundation k_0>0 gives

$$
K=k_0I+\kappa|D|,\qquad \kappa=\mu_s/2.
\tag{5.1}
$$

On the line, D(K)=H¹(R), and the form domain is H^{1/2}(R). On the 2π-periodic line, the same definitions use Fourier modes n∈Z. This is a positive self-adjoint operator. If ordered materials satisfy the form margin (2.2), Theorem 4.1 applies. A simple sufficient check is k_0≥e_++δ. A less conservative form inequality can be used instead. No necessity or optimal stiffness formula for this fixed geometry is claimed.

### Proposition 5.2 — Strict positivity without a uniform margin can fail

On H=L²(R), take constant a,r,e>0 and

$$
K=eI+\kappa|D|,\quad \kappa>0 .
\tag{5.2}
$$

For every nonzero u∈H^{1/2}(R),
$\langle u,(K-E)u\rangle>0$,
because a nonzero L² Fourier transform cannot be supported only at ξ=0. Nevertheless, the semigroup is not exponentially stable.

**Proof.** A Fourier fiber has characteristic polynomial

$$
a s^2+\kappa|\xi|s+r(e+\kappa|\xi|).
\tag{5.3}
$$

For every ξ≠0 both roots have negative real part: the quadratic has positive coefficients, its real-root case has negative sum and positive product, and its nonreal roots have negative real part. As ξ→0 the roots tend to
$\pm i\omega_0,\ \omega_0=\sqrt{er/a}$.

For a rigorous spectral witness, choose a normalized Fourier bump supported in 0<|ξ|<ε, multiply it by a nonzero eigenvector of the 2×2 matrix fiber at ξ=0, and normalize the resulting state. These states belong to D(G); on their support G(ξ)−G(0) is O(ε). Hence
$\|(i\omega_0-G)v_\epsilon\|\to0$, while $\|v_\epsilon\|=1$.
The point iω_0 belongs to approximate spectrum. Exponential semigroup decay would make its Laplace resolvent bounded on the imaginary axis, a contradiction.

This imaginary point is not an eigenvalue: substituting iω_0 into (5.3) gives $\kappa|\xi|(r+i\omega_0)$, which is nonzero for ξ≠0; ξ=0 has measure zero. The obstruction is genuine continuum spectrum, not an omitted constant eigenmode. ∎

This example refutes the stronger assertion with only pointwise form positivity. It is not a new physical instability mechanism: it identifies the precise logical gap between individual mode stability and uniform continuum decay.

## 6. A convergent fully finite Fourier collocation family

The continuum theorem permits measurable coefficients. For this concrete approximation result assume a,r,e are continuous real functions on T=R/(2πZ), retain (2.1) and (3.1), and use K from (5.1) with κ>0. Assume K−E≥δI in the continuum form sense.

Let N≥0, m=2N+1, x_j=2πj/m, and H_N=span{e^{inx}:|n|≤N}. Normalize the L² norm by 1/(2π). The discrete Fourier transform is unitary between the nodal norm m^{-1}Σ|u(x_j)|² and H_N. Define:

* K_N is the restriction of K to H_N, with Fourier eigenvalues k_0+κ|n|.
* A_N,R_N,E_N multiply nodal values by a(x_j),r(x_j),e(x_j), followed by trigonometric interpolation.
* B_N=E_N+A_NR_N.
* G_N is (2.5) with these finite operators.

These material matrices commute in the nodal representation and retain positive bounds and the ordering exactly. They are not the unrelated compressions P_NAP_N and P_NRP_N. Let P_N be orthogonal Fourier projection and J_N the inclusion.

### Lemma 6.1 — Strong consistency of nodal multiplication

For each continuous f, the operators

$$
F_Nv=I_N(fv),\quad v\in H_N
$$

are uniformly bounded by ||f||∞, and J_NF_NP_N→M_f strongly on H.

**Proof.** Exact discrete orthogonality gives
\(\|F_Nv\|^2=m^{-1}\sum_j|f(x_j)v(x_j)|^2
\le\|f\|_\infty^2\|v\|^2\).
For continuous g, each fixed Fourier coefficient of I_Ng tends to the corresponding coefficient of g by Riemann sums. Also
$\|I_Ng\|^2=m^{-1}\sum_j|g(x_j)|^2\to\|g\|^2$.
Bounded norms and density of Fourier modes imply weak convergence, and convergence of norms upgrades it to strong convergence. Apply this to g=fv for a fixed trigonometric polynomial v. Uniform bounds and polynomial density then give the assertion for every H datum. The same proof applies to 1/a, b and the products used in G_N. ∎

### Lemma 6.2 — Eventual inheritance of the form margin

For every δ' with 0<δ'<δ there exists N_0 such that

$$
K_N-E_N\ge\delta'I\qquad(N\ge N_0).
\tag{6.1}
$$


**Proof.** Otherwise choose increasing N and unit vectors u_N∈H_N with
$\langle u_N,(K_N-E_N)u_N\rangle<\delta'$.
Since ||E_N||≤e_+, their nonnegative K energies are bounded by e_++δ'. Thus u_N is bounded in H^{1/2}(T). Fourier-tail estimates give compactness in L²: for |n|>J the squared tail is bounded by a constant/J. A subsequence converges strongly to u with ||u||=1.

Lemma 6.1 and uniform boundedness imply E_Nu_N→Eu. The nonnegative Fourier energy is lower semicontinuous (apply the finite Fourier sums then let the sum grow). Consequently

$$
\langle u,(K-E)u\rangle
\le\liminf\langle u_N,(K_N-E_N)u_N\rangle
\le\delta',
$$

contradicting the continuum lower bound δ. ∎

### Theorem 6.3 — Convergence and uniform decay of the finite systems

Take δ'=δ/2. All N≥N_0 satisfy Theorem 4.1 with the same constants calculated from δ/2 and the continuum material bounds. For every v∈H⊕H,

$$
\sup_{t\ge0}
\|J_N T_N(t)P_N v-T(t)v\|\longrightarrow0.
\tag{6.2}
$$

Here P_N and J_N act on both components.

**Proof.** The generator growth bounds from Proposition 2.1 are uniform in N, with the same norm-equivalence constants in the ordinary product norm. Trigonometric polynomials in both components form a core for G: they are a graph core for K, and all other coefficients are bounded. On a fixed core vector, K_N agrees with K for sufficiently large N, and Lemma 6.1 gives G_NP_Nv→Gv.

For precision one can extend each finite generator to all of H⊕H by taking zero on H_N^\perp in each component. The resulting semigroup is J_NT_N(t)P_N+(I−P_N), is strongly continuous and has a uniform exponential growth bound. On every core vector its generators converge to G. The strong Trotter–Kato core theorem [8, Theorem III.4.8] therefore gives convergence uniformly on compact time intervals. The extra term (I−P_N)v tends to zero.

For the infinite-time tail, norm equivalence and Theorem 4.1 bound both terms in (6.2) by a common constant times e^{−γ't}||v||, with γ'>0 and constants independent of large N. Given any error tolerance, first choose a common large time, and then use compact-time convergence. This proves (6.2). No convergence rate in N is asserted for merely continuous coefficients. ∎

A practical sufficient certificate k_0≥e_++δ holds for every N, so that N_0=0 in that special case. For the sharper continuum form certificate, Lemma 6.2 is eventual and does not provide an a priori computable N_0. Finite-matrix margin checks can be used at a chosen resolution; they alone do not prove a continuum margin.

## 7. Finite information that certifies the continuum margin

The preceding stability theorem uses a continuum form margin. This section supplies a finite certificate for that premise, with a controlled bound on the unresolved Fourier tail. It applies to the physical periodic operator (5.1), with k_0>0, κ>0 and real bounded e. Positivity of e is retained when the dynamical theorem is invoked.

Write $\mathcal C=K-E$ and

$$
\lambda_0=\inf_{\substack{u\in H^{1/2}(T)\\\|u\|=1}}
\langle u,\mathcal C u\rangle .
\tag{7.1}
$$

For J≥0 let P_J project onto |n|≤J and Q_J=I−P_J. Define the exact Hermitian finite matrix

$$
L_J=P_J(K-E)P_J|_{H_J},\qquad
\alpha_J=\lambda_{\min}(L_J),\qquad
h_J=k_0+\kappa(J+1)-e_+ .
\tag{7.2}
$$

Its entries in the Fourier basis are

$$
(L_J)_{mn}=(k_0+\kappa|n|)\mathbf1_{m=n}
-\widehat e(m-n),\qquad |m|,|n|\le J.
\tag{7.3}
$$

This matrix is a Toeplitz potential compression, not the aliased full-band collocation matrix E_N of Section 6.

Any certified number $\beta_J\ge\|P_JEQ_J\|$ is admissible. A universal choice is

$$
\beta=(e_+-e_-)/2,
\tag{7.4}
$$

because $P_JcI Q_J=0$ and one may subtract $c=(e_++e_-)/2$. A tighter coupling bound can be used when the Fourier coefficients are known.

### Theorem 7.1 — Finite low-frequency block and infinite-tail enclosure

For every J,

$$
b_J\le\lambda_0\le\alpha_J,\qquad
b_J=\frac{\alpha_J+h_J-
\sqrt{(h_J-\alpha_J)^2+4\beta_J^2}}2.
\tag{7.5}
$$

In particular, the finite inequalities

$$
0<\delta<\min(\alpha_J,h_J),\qquad
(\alpha_J-\delta)(h_J-\delta)\ge\beta_J^2
\tag{7.6}
$$

certify $K-E\ge\delta I$ on the entire continuum form domain.

**Proof.** For u=p+q, p=P_Ju, q=Q_Ju, the Fourier multiplier K has no cross term. The high-frequency elastic form is at least $[k_0+\kappa(J+1)]\|q\|^2$. Therefore

$$
\langle u,\mathcal C u\rangle
\ge\alpha_J\|p\|^2+h_J\|q\|^2
-2\beta_J\|p\|\,\|q\|.
\tag{7.7}
$$

The right side is the real two-by-two quadratic form with matrix
$\begin{pmatrix}\alpha_J&-\beta_J\\-\beta_J&h_J\end{pmatrix}$.
Its smaller eigenvalue is b_J. Since $\|p\|^2+\|q\|^2=\|u\|^2$, this proves the lower bound. Restricting the Rayleigh quotient to H_J proves the upper bound. The shifted two-by-two matrix is positive semidefinite under (7.6): its diagonal entries are positive and its determinant is nonnegative. This proves the margin assertion. The block estimate is an elementary Schur-complement argument; no general matrix inequality is claimed as new. ∎

### Theorem 7.2 — Explicit error and completeness of the hierarchy

Use the fixed bound $\beta=(e_+-e_-)/2$. Whenever $h_J>\alpha_J$,

$$
0\le\alpha_J-\lambda_0
\le\frac{\beta^2}{h_J-\alpha_J}.
\tag{7.8}
$$

In particular, if $\kappa(J+1)>e_+-e_-$, then

$$
0\le\alpha_J-\lambda_0
\le\frac{(e_+-e_-)^2}
{4[\kappa(J+1)-(e_+-e_-)]}.
\tag{7.9}
$$

Thus the finite enclosure converges to the bottom of the true continuum form spectrum with a certified O(J^{-1}) bound. If $\lambda_0>0$, every fixed $0<\delta<\lambda_0$ is certified by (7.6) for all sufficiently large J. Conversely, any successful certificate proves $\lambda_0\ge\delta>0$.

**Proof.** With d=h_J−α_J>0,

$$
\alpha_J-b_J
=\frac{\sqrt{d^2+4\beta^2}-d}{2}
=\frac{2\beta^2}{\sqrt{d^2+4\beta^2}+d}
\le\frac{\beta^2}{d}.
$$

Theorem 7.1 gives (7.8). The constant Fourier mode lies in H_J, so
$\alpha_J\le k_0-\widehat e(0)\le k_0-e_-$.
Hence $h_J-\alpha_J\ge\kappa(J+1)-(e_+-e_-)$, giving (7.9).

If $\lambda_0>0$, then α_J≥λ_0, while h_J→∞. For δ<λ_0, choose J sufficiently large that
$h_J>\delta+\beta^2/(\lambda_0-\delta)$, with strict inequality. Then both inequalities in (7.6) hold, with a strict determinant surplus. The converse follows from Theorem 7.1. ∎

Completeness here concerns the **form certificate** $K-E>0$ with a uniform lower bound. It is not a necessary-and-sufficient classification of all dynamically stable faults.

### Lemma 7.3 — Certified sampling of the finite matrix

Suppose e is continuous, known global bounds e_± are valid, set $E_{\rm abs}=\max(|e_-|,|e_+|)$, and assume a certified nonnegative, nondecreasing modulus of continuity $\omega_e:[0,\infty)\to[0,\infty)$ is available:

$$
|e(x)-e(y)|\le\omega_e(d_T(x,y)),\qquad
\omega_e(h)\to0\quad(h\downarrow0).
$$

At M equally spaced points, M≥4J+1, suppose the real sampled values have absolute errors at most ε_s. Set h=2π/M and use their discrete Fourier coefficients for |\ell|≤2J. Every coefficient error is at most

$$
q_{J,M}=\omega_e(h)+2J E_{\rm abs}h+\varepsilon_s+\varepsilon_{\rm ar} .
\tag{7.10}
$$

Here ε_ar is a certified bound for any additional coefficient-evaluation error, including phases and summation; it is zero for exact evaluation. Conjugate coefficient pairs must be computed or enclosed consistently. The resulting Hermitian approximation $\widetilde L_{J,M}$ obeys

$$
\|\widetilde L_{J,M}-L_J\|\le(2J+1)q_{J,M}.
\tag{7.11}
$$


**Proof.** On each sampling cell, compare $e(x)e^{-i\ell x}$ with its left-endpoint value. The first factor changes by at most ω_e(h), and the phase by at most |\ell|h; its multiplier has modulus at most E_abs. The sample error contributes ε_s, and the separately certified arithmetic error contributes ε_ar. Integrating and summing the normalized cells proves (7.10). A matrix with d=2J+1 rows and entries bounded in modulus by q has norm at most dq, by Cauchy–Schwarz, proving (7.11). Real samples ensure the coefficient conjugacy and hence Hermitian symmetry. ∎

If a rigorously enclosed finite eigenvalue satisfies

$$
|\lambda_{\min}(\widetilde L_{J,M})-\widehat\alpha|
\le\varepsilon_{\rm eig},
$$

then a certified low-block bound is

$$
\alpha^-=\widehat\alpha-(2J+1)q_{J,M}
-\varepsilon_{\rm eig}.
\tag{7.12}
$$

Replace α_J in (7.6) by α^-. The certificate remains sufficient. For fixed J, convergent sample and eigenvalue enclosures make the loss tend to zero as M and arithmetic accuracy increase. The strict surplus in Theorem 7.2 therefore implies eventual success whenever a true positive margin exists.


More generally, if $\alpha_J\in[\alpha^-,\alpha^+]$, then

$$
b(\alpha^-)\le\lambda_0\le\alpha^+,\qquad
b(a)=\frac{a+h_J-\sqrt{(h_J-a)^2+4\beta^2}}2.
\tag{7.12a}
$$

The function b is nondecreasing: increasing a increases the comparison quadratic form. Since $\alpha^-\le\alpha_J\le k_0-e_-$, the same rationalization as in Theorem 7.2 gives, whenever its denominator is positive,

$$
\alpha^+-b(\alpha^-)\le
(\alpha^+-\alpha^-)
+\frac{\beta^2}{\kappa(J+1)-(e_+-e_-)}.
\tag{7.12b}
$$

Thus the width explicitly separates certified data/matrix error from unresolved-frequency error.

This is an effective certification procedure only when global material bounds, a certified modulus, converging sample enclosures and rigorous finite-matrix eigenvalue enclosures are supplied. Bare continuity and a finite floating-point sample do not certify unseen subgrid material variation. The exact coefficient hierarchy in Theorem 7.2 itself permits L∞ e; the sampling implementation uses the stronger, explicit continuity information.

### Proposition 7.4 — A rational certificate beyond the local foundation test

Take

$$
a=r=1,\quad e(x)=1+\frac45\cos x,\quad
K=\frac32 I+3|D|.
\tag{7.13}
$$

The material bounds are $e_-=1/5,\ e_+=9/5$, and material order holds because r is constant. The elementary pointwise foundation test fails:

$$
k_0-e_+=-\frac3{10}<0.
\tag{7.14}
$$

Nevertheless J=0 already certifies a continuum margin δ=1/4. Indeed

$$
\alpha_0=\frac12,\qquad h_0=\frac{27}{10},\qquad
\|P_0EQ_0\|^2=\left\|\frac45\cos x\right\|^2=\frac8{25},
$$

and

$$
\left(\frac12-\frac14\right)
\left(\frac{27}{10}-\frac14\right)-\frac8{25}
=\frac{117}{400}>0.
\tag{7.15}
$$

All inequalities are exact rational statements. Theorem 7.1 proves $K-E\ge I/4$; Theorem 4.1 and Corollary 4.2 give full continuum exponential decay; Theorem 6.3 gives a convergent finite collocation family with a common decay estimate for all sufficiently large resolutions.

The example is a mathematical material field with positive direct effect and positive weakening, not a fit to a measured fault. Its point is that the global nonlocal elastic operator can certify stability when a test using only the maximum local weakening and the loading foundation cannot.

### Corollary 7.5 — A closed chain from finite evidence to continuum dynamics

For the ordered continuous material class of Section 6, any successful finite certificate (7.6), including a rigorous sampled certificate (7.12), establishes:

1. a true continuum form margin;
2. the complete closed-half-plane resolvent bound (3.8);
3. explicit exponential decay with (4.2) or (4.7);
4. eventual uniform exponential bounds for the stated fully finite Fourier discretizations;
5. convergence for every fixed initial datum uniformly over all nonnegative times.

This implication follows by applying Theorems 7.1, 3.3, 4.1 and 6.3 in that order. It closes the premise that remained external to the initial continuum theorem. It does not turn an arbitrary unvalidated discrete eigenvalue computation into a continuum guarantee.

## 8. Reproducible checks and limits

The proof is analytic. Finite arithmetic checks can verify the rotation identity, the scalar endpoint spectrum and the dimension-independent constants; they do not replace the operator and convergence arguments. The companion executable JavaScript record distinguishes exact integer certificate checks from floating-point diagnostics. Arithmetic is evidence for the worked example, not a proof of the infinite-dimensional theorems.

The results establish sufficient stability certificates and one continuum counterexample to a stronger false implication. They do not classify all heterogeneous faults, optimize decay rates, guarantee arbitrary finite-element schemes, or infer nonlinear stability. The continuum-to-discrete theorem uses continuous sampled materials and the specific Fourier scheme. Section 7 supplies finite sufficient evidence for its continuum form-margin premise, with explicit tail and data-error control. Neither empirical validation nor external peer review has taken place.

## References and source scope

[1] J. R. Rice and A. L. Ruina, “Stability of Steady Frictional Slipping,” Journal of Applied Mechanics 50,343–349 (1983). DOI: https://doi.org/10.1115/1.3167042. Classical critical-stiffness background; indexed primary excerpts available.

[2] J. C. Gu, J. R. Rice, A. L. Ruina and S. T. Tse, “Slip motion and stability of a single degree of freedom elastic system with rate and state dependent friction,” Journal of the Mechanics and Physics of Solids 32,167–196 (1984). DOI: https://doi.org/10.1016/0022-5096(84)90007-3. Classical finite-state background; author-source excerpts available.

[3] Y. Luo and J.-P. Ampuero, “Stability of faults with heterogeneous friction properties and effective normal stress,” Tectonophysics 733,257–272 (2018). DOI: https://doi.org/10.1016/j.tecto.2017.11.006. Institutional primary abstract examined; full publisher text was not obtained.

[4] R. C. Viesca and D. I. Garagash, “Linear and nonlinear stability of rate-and-state faults,” arXiv:2512.18729v3, 21 October 2026. https://arxiv.org/html/2512.18729v3. Full primary HTML inspected, especially the model, linearization and finite-fault scope.

[5] K. Duru, K. L. Allison, M. Rivet and E. M. Dunham, “Dynamic rupture and earthquake sequence simulations using the wave equation in second-order form,” Geophysical Journal International 219,796–815 (2019). DOI: https://doi.org/10.1093/gji/ggz319. Author-hosted 34-page PDF obtained; continuous energy and discretization scope inspected.

[6] V. Stiernström, M. Almquist and E. M. Dunham, “Adjoint-based inversion for stress and frictional parameters in earthquake modeling,” Journal of Computational Physics 519,113447 (2024). DOI: https://doi.org/10.1016/j.jcp.2024.113447. Publisher metadata/abstract and indexed primary text examined; direct institutional PDF retrieval timed out.

[7] M. Aldam et al., “Frictional Sliding without Geometrical Reflection Symmetry,” Physical Review X 6,041023 (2016). DOI: https://doi.org/10.1103/PhysRevX.6.041023. Official 14-page full PDF examined. Its normal-stress feedback differs from the fixed-normal-stress setting here.

[8] K.-J. Engel and R. Nagel, One-Parameter Semigroups for Linear Evolution Equations, Springer (2000), DOI: https://doi.org/10.1007/b97696. Standard bounded perturbation and strong Trotter–Kato theorems. Publisher metadata and indexed theorem text checked; direct author-hosted whole-book download timed out. The specific resolvent estimates and quantitative inversion proof are supplied in this manuscript.


[9] J. R. Rice, N. Lapusta and K. Ranjith, “Rate and state dependent friction and the stability of sliding between elastically deformable solids,” Journal of the Mechanics and Physics of Solids 49,1865–1898 (2001). DOI: https://doi.org/10.1016/S0022-5096(01)00042-4. Publisher abstract and indexed primary text inspected; full publisher retrieval was blocked.

[10] F. Pătrulescu and M. Sofonea, “Analysis of a rate-and-state friction problem with viscoelastic materials,” Electronic Journal of Differential Equations 2017,No.299,1–17. Primary full PDF: https://ejde.math.txstate.edu/Volumes/2017/299/patrulescu.pdf. Abstract, model and weak-solvability scope inspected. This is a different nonlinear viscoelastic contact formulation.
