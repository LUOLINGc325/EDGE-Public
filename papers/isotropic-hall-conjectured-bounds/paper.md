# Sharp isotropic Hall bounds from field-defect identities

## Abstract

We prove the fixed-volume-fraction Hall bounds conjectured by Kern and Milton for three-dimensional two-phase composites in the weak-field regime. The proof applies to measurable uniformly elliptic periodic coefficients and does not assume geometric isotropy. Two exact identities express the gaps to the proposed bounds through phase trace variances, skew fields, a solenoidal Fourier defect, and effective-conductivity anisotropy. Eliminating the volume fraction proves the conjectured fraction-free bounds. A direct countable coated-sphere construction attains the upper curve within the same periodic PDE class, and attains the lower curve when the conductivity contrast is at most four. Consequently, the previously proposed positive isotropic Hall-coefficient optimum is proved globally; the same value is the exact optimum of its absolute value. The strict enhancement threshold is $1+\sqrt3$. Contrast greater than $25$ is necessary, but is not proved sufficient, for isotropic sign reversal. The construction allows arbitrarily small length scales. No claim is made about finite-field behavior, finite-scale fabrication, or the complete effective-property set.

## 1. Problem, scope, and relation to previous work

Let $a>b>0$ be scalar phase conductivities. The high-conductivity phase has weak-field Hall conductivity $S_1>0$, and the low-conductivity phase has Hall conductivity zero. The sign convention is

$$
K(x,B)=\sigma(x)I+S_1\chi(x)[B]_\times,\qquad [B]_\times v=B\times v,
$$

so the high-phase Hall coefficient is $A_1=-S_1/a^2$. All effective Hall statements concern the derivative at $B=0$.

Kern and Milton [1] proposed fixed-volume-fraction bounds (arXiv supplement, Eqs. (49)–(50)) and fraction-free bounds (arXiv Eqs. (23)–(25), published Eqs. (3.17)–(3.19)). Their construction already identified coated spheres as attaining the proposed upper curve and as the candidate for maximal positive isotropic enhancement. The candidate maximum and its contrast transition were also calculated in that supplement. The broad materials-science comparison [2, Section 2.1] leaves this isotropic optimality as a hypothesis, while establishing different, anisotropic and uniaxial limits.

The contribution here is a proof that the proposed bounds hold for every coefficient in the stated continuum class, together with exact defect identities, an anisotropy penalty, a self-contained attainment argument in that class, and absolute-value optimality within the effectively isotropic class. We do not claim that the cofactor sensitivity formula, the coated-sphere geometry, its response curve, or the candidate positive maximum is new. Nor do we identify the isotropic optimum with the generally larger optimum over anisotropic materials. The known Schulgasser trace-preserving isotropization [4] is also not claimed as new; the direct anisotropy term here is an exact field-defect and stability statement, not a claim of optimal anisotropic tensor bounds.

Write $\langle F\rangle=\int_Q F(x)\,dx$ on the unit-volume torus $Q=\mathbb R^3/\mathbb Z^3$. Set

$$
d=a-b,\quad \sigma=b+d\chi,\quad
f=\langle\chi\rangle,\quad g=1-f.
$$

The indicator $\chi:Q\to\{0,1\}$ is measurable. Initially $0< f<1$; pure phases are treated separately.

For each coordinate load let $u_j\in H^1_{\rm per}(Q)$ have mean zero and solve

$$
\langle\sigma(e_j+\nabla u_j)\cdot\nabla\varphi\rangle=0
\quad(\varphi\in H^1_{\rm per}(Q)).
\tag{1.1}
$$

Use the column-gradient convention

$$
E_{ij}=\delta_{ij}+\partial_i u_j,\qquad J=\sigma E,\qquad C=\langle J\rangle.
$$

The symmetric matrix $C$ is the zero-field effective conductivity. Define

$$
s=\tfrac13\operatorname{tr}C,\qquad
q=\frac{s-b}{d},\qquad
h=\frac{\operatorname{tr}S^*}{3S_1},\qquad
\operatorname{dev}C=C-sI.
\tag{1.2}
$$

These trace quantities are defined even when $C$ or $S^*$ is anisotropic. A scalar effective Hall coefficient is used only when both

$$
C=sI,\qquad S^*=S_{\rm eff}I.
\tag{1.3}
$$

In that case $h=S_{\rm eff}/S_1$, $A^*=-S_{\rm eff}/s^2$, and

$$
\frac{A^*}{A_1}=\frac{a^2h}{s^2}.
\tag{1.4}
$$


## 2. Main statements

For $0< f<1$, put

$$
L_f(q)=\frac{3q^2/f-q}{2}
       +\frac{3b(q-f)^2}{2fgd},
\tag{2.1}
$$


$$
U_f(q)=
\frac{dq^2+(a+2b)q+3b-3b(1-q)^2/g}{2(a+2b)}.
\tag{2.2}
$$


**Theorem 2.1 (fixed fraction and exact defects).** Every coefficient specified in Section 1 satisfies

$$
L_f(q)\le h\le U_f(q)
-\frac{|\operatorname{dev}C|^2}{3d(a+2b)}.
\tag{2.3}
$$

Here and below the matrix norm is Frobenius. More precisely, let

$$
\begin{split}
V_1&=\langle\chi(\operatorname{tr}E-3q/f)^2\rangle,\\
V_2&=\langle(1-\chi)(\operatorname{tr}E-3(1-q)/g)^2\rangle,\\
W_1&=\langle\chi|\operatorname{skew}E|^2\rangle,\qquad
W_2=\langle(1-\chi)|\operatorname{skew}E|^2\rangle,\\
\Phi_i&=V_i+2W_i,\\
D_J&=\langle|J-C|^2-2\operatorname{tr}\operatorname{Cof}(J-C)\rangle.
\end{split}
\tag{2.4}
$$

Then all these quantities are nonnegative and

$$
6d(h-L_f)=a\Phi_1+b\Phi_2,
\tag{2.5}
$$


$$
6d(a+2b)(U_f-h)
=D_J+2|\operatorname{dev}C|^2+bd\Phi_2.
\tag{2.6}
$$

For $C=sI$, (2.1)–(2.3) prove the conjectured fixed-fraction functions in [1].

**Theorem 2.2 (fraction-free bounds).** Put

$$
U(q)=q-\frac{a-b}{2a+b}q(1-q),
\tag{2.7}
$$


$$
L_{\rm lo}(q)=q-\frac{a-b}{a+2b}q(1-q),\qquad
L_{\rm hi}(q)=q-\frac{3(\sqrt a-\sqrt b)}{2(\sqrt a+\sqrt b)}q(1-q).
\tag{2.8}
$$

Then $0\le q\le1$ and

$$
h\le U(q),\qquad
h\ge
\begin{cases}
L_{\rm lo}(q),&1< a/b\le4,\\
L_{\rm hi}(q),&a/b\ge4.
\end{cases}
\tag{2.9}
$$

The formula $h\ge L_{\rm hi}(q)$ is valid at all contrasts, including $a/b<4$, but is then weaker. The two branches agree at $a/b=4$.

The upper curve is attained for every $s\in[b,a]$ by an actual measurable periodic coefficient satisfying (1.3). The lower curve $L_{\rm lo}$ is likewise attained for every $s$ when $a/b\le4$. Attainability of $L_{\rm hi}$ at higher contrast is not asserted.

**Theorem 2.3 (signed and absolute isotropic Hall optima).** In the class (1.3), allowing pure phases, the largest signed ratio and the largest absolute ratio coincide:

$$
\max\frac{A^*}{A_1}
=\max\left|\frac{A^*}{A_1}\right|
=M(r),\qquad r=\frac ab,
$$

where

$$
M(r)=
\begin{cases}
1,&1\le r\le1+\sqrt3,\\[1mm]
\dfrac{r^2(r+2)^2}{4(r-1)(r+1)(2r+1)},&r>1+\sqrt3.
\end{cases}
\tag{2.10}
$$

Thus strict enhancement occurs exactly when $r>1+\sqrt3$. Above that threshold, the attaining conductivity is

$$
s_{\rm opt}=\frac{2b(a+b)}a.
\tag{2.11}
$$

If one excludes pure phases and $r\le1+\sqrt3$, the value $1$ is a supremum, not an interior two-phase maximum.

**Corollary 2.4 (necessary reversal contrast).** In the class (1.3), $h<0$, equivalently reversal relative to the nonzero phase Hall coefficient, requires $a/b>25$. This is a necessary condition only.

The results remain valid in the explicitly defined joint effective-property closure in Section 8. This extension does not require differentiation to commute with a homogenization limit.

## 3. Continuum identities and the Hall derivative

### 3.1. Correctors and energy

On the mean-zero periodic $H^1$ space, Poincare's inequality makes $\|\nabla v\|_2$ a Hilbert norm. The bilinear form
$\langle\sigma\nabla v\cdot\nabla w\rangle$ is bounded and coercive because $b\le\sigma\le a$. The Riesz representation theorem, or equivalently Lax–Milgram, gives unique correctors in (1.1).

Testing the $j$-th corrector against $u_i$ gives

$$
\langle E^\top\sigma E\rangle=C,\qquad C=C^\top.
\tag{3.1}
$$

For a load $\xi$, its corrector minimizes
$\langle\sigma|\xi+\nabla v|^2\rangle$. The zero trial function and
$\langle\nabla v\rangle=0$ imply

$$
bI\preceq C\preceq aI,\qquad b\le s\le a.
\tag{3.2}
$$

Also

$$
\langle E\rangle=I,\qquad
\langle\chi E\rangle=\frac{C-bI}{d},\qquad
\langle\sigma|E|^2\rangle=3s.
\tag{3.3}
$$

In particular $\langle\chi\operatorname{tr}E\rangle=3q$ and
$\langle(1-\chi)\operatorname{tr}E\rangle=3(1-q)$.
No assumption $C=sI$ was used.

### 3.2. Cofactors at $H^1$ regularity

Our convention is $\operatorname{Cof}X=(\operatorname{adj}X)^\top$. The $3\times3$ identities

$$
2\operatorname{tr}\operatorname{Cof}X
=(\operatorname{tr}X)^2-\operatorname{tr}(X^2),
\qquad
|X|^2-\operatorname{tr}(X^2)=2|\operatorname{skew}X|^2
\tag{3.4}
$$

hold for all real matrices, including singular matrices.

For smooth periodic potentials, integration by parts cancels the quadratic gradient terms in each $2\times2$ minor; the linear derivative terms have zero mean. Hence

$$
\langle\operatorname{Cof}E\rangle=I.
\tag{3.5}
$$

Approximate each $u_j$ in periodic $H^1$ by smooth periodic functions. Their gradients converge in $L^2$. Every cofactor entry is quadratic, and

$$
|\operatorname{Cof}X-\operatorname{Cof}Y|
\le c(|X|+|Y|)|X-Y|
$$

for a fixed dimensional constant $c$. Cauchy–Schwarz therefore gives $L^1$ convergence of cofactors and proves (3.5) for our correctors. No cubic determinant integrability is required.

For later use, quadratic polarization gives

$$
\operatorname{tr}\operatorname{Cof}(X+Y)
=\operatorname{tr}\operatorname{Cof}X+
 \operatorname{tr}\operatorname{Cof}Y+
 \operatorname{tr}X\operatorname{tr}Y-\operatorname{tr}(XY).
\tag{3.6}
$$


### 3.3. Sensitivity formula

The following derivation records why the fields just constructed control the physical weak-field response. It is the established cofactor formula [3,4], proved here in the required coefficient class.

For fixed $v\in\mathbb R^3$, perturb the local tensor to
$K_t=\sigma I+tS_1\chi[v]_\times$. On the mean-zero Hilbert space the associated operator is $T_0+tT_1$, with $T_0^{-1}$ bounded and $T_1$ bounded. For sufficiently small real $t$,

$$
(T_0+tT_1)^{-1}
=(I+tT_0^{-1}T_1)^{-1}T_0^{-1}
$$

has a convergent operator-norm Neumann expansion. Correctors, and then effective coefficients, are differentiable at zero. Real coercivity is also unchanged by the skew perturbation.

Let $E_t$ be the perturbed primal corrector. Since the columns of $K_tE_t$ are divergence-free,

$$
C_t=\langle E^\top K_tE_t\rangle.
$$

At $t=0$, the term $\langle E^\top\sigma\dot E_0\rangle$ vanishes by (1.1) and symmetry of $\sigma I$. Thus

$$
\left.\frac{dC_t}{dt}\right|_{0}
=\langle E^\top S_1\chi[v]_\times E\rangle.
\tag{3.7}
$$

The polynomial matrix identity

$$
X^\top[v]_\times X=
[\operatorname{Cof}(X)^\top v]_\times
\tag{3.8}
$$

holds without invertibility assumptions. Consequently the full Hall conductivity tensor is

$$
S^*=S_1\langle\chi\operatorname{Cof}(E)^\top\rangle,\qquad
h=\tfrac13\langle\chi\operatorname{tr}\operatorname{Cof}E\rangle.
\tag{3.9}
$$

Products are integrable by $E\in L^2$. When (1.3) holds, differentiating the matrix inverse gives $A^*=-S_{\rm eff}/s^2$, proving (1.4).

## 4. Exact gaps to the fixed-fraction bounds

### 4.1. A solenoidal matrix inequality

**Lemma 4.1.** If $F\in L^2(Q;\mathbb R^{3\times3})$ has zero mean and every column is divergence-free, then

$$
D(F):=\langle|F|^2-2\operatorname{tr}\operatorname{Cof}F\rangle\ge0.
\tag{4.1}
$$


To prove this first take a finite real Fourier sum. For each nonzero frequency $k$, the sine and cosine coefficient matrices $M$ satisfy $k^\top M=0$. Choose an orthogonal matrix $R$ whose first column is $k/|k|$. The first row of $R^\top MR$ is zero. Both the norm and the cofactor trace are invariant under this simultaneous rotation. For

$$
\widetilde M=
\begin{pmatrix}0&0&0\\p&y&w\\r&k_0&z\end{pmatrix}
$$

one has the exact identity

$$
|\widetilde M|^2-2\operatorname{tr}\operatorname{Cof}\widetilde M
=p^2+r^2+(y-z)^2+(w+k_0)^2.
\tag{4.2}
$$

Orthogonality of distinct real Fourier modes turns the integral in (4.1) into a sum of nonnegative terms, each with the positive normalization factor for that mode. For a general $L^2$ field, rectangular Fourier truncations preserve zero mean and the column-divergence constraint and converge in $L^2$; continuity of integrals of quadratic expressions proves (4.1).

This proof also specifies the nullspace: $D(F)=0$ precisely when every real sine and cosine coefficient has $p=r=0$, $y=z$, and $w=-k_0$ in such a rotated frame. For infinitely many modes this follows from Parseval and nonnegativity of every summand. Apply the lemma to $F=J-C$ to obtain $D_J\ge0$.

### 4.2. Lower identity

Set

$$
N_1=\langle\chi|E|^2\rangle,\qquad
N_2=\langle(1-\chi)|E|^2\rangle.
$$

Combining (3.4), the phase means of $\operatorname{tr}E$, (3.5), and (3.9), gives

$$
N_1=\frac{9q^2}{f}+\Phi_1-6h,\qquad
N_2=\frac{9(1-q)^2}{g}+\Phi_2-6(1-h).
\tag{4.3}
$$

The energy identity is $aN_1+bN_2=3s$. Substitute (4.3) and $s=b+dq$:

$$
6d\,h=
\frac{9aq^2}{f}+\frac{9b(1-q)^2}{g}-6b-3s
+a\Phi_1+b\Phi_2.
\tag{4.4}
$$

The rational identity

$$
L_f(q)=\frac{3}{2d}
\left(\frac{aq^2}{f}+\frac{b(1-q)^2}{g}-b\right)-\frac q2
\tag{4.5}
$$

is equivalent to (2.1). Equation (4.4) is exactly (2.5).

### 4.3. Upper identity, including anisotropy

Since $J=\sigma E$, the two-phase energy identity gives

$$
\langle|J|^2\rangle
=a^2N_1+b^2N_2=3as-bdN_2,
$$

and

$$
\langle\operatorname{tr}\operatorname{Cof}J\rangle
=3a^2h+3b^2(1-h).
$$

For symmetric $C$,

$$
|C|^2=3s^2+|\operatorname{dev}C|^2,\qquad
\operatorname{tr}\operatorname{Cof}C
=3s^2-\tfrac12|\operatorname{dev}C|^2.
$$

The zero mean of $J-C$ and (3.6) therefore imply

$$
D_J=3as+3s^2-6b^2-bdN_2
-6d(a+b)h-2|\operatorname{dev}C|^2.
\tag{4.6}
$$

Substitute the second formula in (4.3). The remaining scalar numerator equals

$$
3d\left(dq^2+(a+2b)q+3b-\frac{3b(1-q)^2}{g}\right).
$$

This is $6d(a+2b)U_f(q)$, and (2.6) follows.

### 4.4. Equality and quantitative statements

The lower equality $h=L_f$ holds exactly when $E$ is symmetric almost everywhere and its trace is constant separately in each phase, with constants $3q/f$ and $3(1-q)/g$. These are field conditions, not a classification of all possible microstructures.

The unpenalized upper equality $h=U_f$ holds exactly when $C=sI$, $D_J=0$, and $\Phi_2=0$. In the anisotropy-penalized inequality (2.3), equality requires $D_J=\Phi_2=0$. The Fourier nullspace in Section 4.1 describes the former condition.

For example, if $h-L_f\le\varepsilon$, $\varepsilon\ge0$, then

$$
\Phi_1\le\frac{6d\varepsilon}{a},\qquad
\Phi_2\le\frac{6d\varepsilon}{b}.
$$

If $U_f-h\le\varepsilon$, then

$$
D_J\le6d(a+2b)\varepsilon,\qquad
|\operatorname{dev}C|^2\le3d(a+2b)\varepsilon,\qquad
\Phi_2\le\frac{6(a+2b)\varepsilon}{b}.
\tag{4.7}
$$

These estimate field and tensor defects. They are not estimates of distance between fabricated geometries.

## 5. Eliminating the phase fraction

Write $t=d/b>0$. Direct subtraction of (2.1) from (2.2) yields

$$
U_f-L_f=
\frac{\bigl((3+gt)q-3f\bigr)
\bigl(f(2t+3)-(3+(3-f)t)q\bigr)}
{2fgt(t+3)}.
\tag{5.1}
$$

The two roots in $q$ are ordered because their difference is

$$
\frac{2fgt^2}{(3+gt)(3+(3-f)t)}>0.
$$

Thus $L_f\le U_f$ implies

$$
\frac{3f}{3+gt}\le q\le
\frac{f(2t+3)}{3(t+1)-ft}.
\tag{5.2}
$$

These are the familiar Hashin–Shtrikman conductivity restrictions, recovered here from compatibility of the two field-defect identities. They are not a new conductivity bound. They in particular give $0< q<1$ when $0< f<1$.

At fixed $q$, solve (5.2) for $f$:

$$
f_{\min}=\frac{3(t+1)q}{2t+3+tq}
\le f\le
f_{\max}=\frac{(t+3)q}{3+tq}.
\tag{5.3}
$$

The function $U_f(q)$ strictly decreases with $f$ for $q<1$, since its only variable term is a negative multiple of $1/(1-f)$. Substitution of $f_{\min}$ gives

$$
U_{f_{\min}}=q-\frac{t}{2t+3}q(1-q)
=\frac{s-b}{a-b}\frac{a+b+s}{2a+b},
\tag{5.4}
$$

which proves the upper bound.

For the lower bound set $x=\sqrt{1+t}=\sqrt{a/b}>1$. By (4.5),

$$
L_f=\frac{3}{2t}
\left(\frac{x^2q^2}{f}+\frac{(1-q)^2}{1-f}-1\right)-\frac q2.
\tag{5.5}
$$

The expression being minimized is strictly convex in $f\in(0,1)$ and has its unconstrained minimum at

$$
f_0=\frac{xq}{1+(x-1)q}.
$$

For completeness the exact Cauchy–Schwarz gap is

$$
\frac{x^2q^2}{f}+\frac{(1-q)^2}{g}
-\bigl(xq+1-q\bigr)^2
=\frac{\bigl(xqg-(1-q)f\bigr)^2}{fg}.
\tag{5.6}
$$

All relevant denominators are positive, and

$$
f_0-f_{\min}
=\frac{xq(x-1)(2x-1)(1-q)}
{(1+(x-1)q)(2x^2+1+(x^2-1)q)}>0,
\tag{5.7}
$$


$$
f_{\max}-f_0
=\frac{q(x-1)(x-2)(1-q)}
{(3+(x^2-1)q)(1+(x-1)q)}.
\tag{5.8}
$$

When $1< x\le2$, the admissible interval ends at or before the minimizer, so its minimum occurs at $f_{\max}$ and equals

$$
L_{\rm lo}(q)=q-\frac{t}{t+3}q(1-q)
=\frac{s-b}{a-b}\frac{s+2b}{a+2b}.
\tag{5.9}
$$

When $x\ge2$, $f_0$ is admissible and substitution gives $L_{\rm hi}$. Equation (5.6) also proves the latter lower bound for every $x>1$. This proves Theorem 2.2's inequalities.

## 6. Attainment by actual periodic coefficients

### 6.1. Filling the cell with coated balls

There exist countably many balls $B_m=B(c_m,R_m)$ compactly contained in the open cube $(0,1)^3$, with disjoint interiors, whose union has full measure. One may apply the Vitali covering theorem to all balls compactly contained in the cube.

An elementary alternative is useful: in any open remainder $O$, disjoint dyadic cubes with closures in $O$ cover it except for a null set. Select a finite collection of such cubes with total volume at least $|O|/2$, and put a closed ball of radius one third of the side length into each. The ball-to-cube volume ratio is $4\pi/81$, so at least $(2\pi/81)|O|$ is removed. The new remainder is open. Repeating this finite operation makes the remainder volume tend geometrically to zero; successive closed balls are disjoint. Either argument supplies the required family.

Fix $0<\theta<1$. In every ball use a low-$b$ core of radius $\theta^{1/3}R_m$ and a high-$a$ shell. The total low-phase fraction is $\theta$, so $f=1-\theta$. Values on the null remainder are immaterial. Set

$$
T=2a+b+\theta d,\quad
\beta=\frac{2a+b}{T},\quad
\gamma=\frac{\theta d}{T},\quad
\ell=\frac{3a}{T}.
\tag{6.1}
$$

For $y=x-c_m$, define the vector potential inside the ball by

$$
v(x)=c_m+
\begin{cases}
\ell y,&|y|<\theta^{1/3}R_m,\\
\bigl(\beta+\gamma R_m^3/|y|^3\bigr)y,
&\theta^{1/3}R_m<|y|< R_m.
\end{cases}
\tag{6.2}
$$

The correction is $w_m=v-x$. Direct algebra gives

$$
\beta+\gamma=1,\quad
\ell=\beta+\gamma/\theta,\quad
b\ell=a(\beta-2\gamma/\theta).
\tag{6.3}
$$

Each component is harmonic separately in core and shell: the non-affine term is a multiple of $y_j/|y|^3$. Equations (6.3) give continuity of potential and normal flux at the core interface, and zero correction on the outer boundary. The outer flux is

$$
n^\top J=s\,n^\top,\qquad
s=a(\beta-2\gamma)=a-\theta d\ell.
\tag{6.4}
$$


### 6.2. The infinite assembly solves the PDE

Each $w_m$, extended by zero, belongs to $H^1_0(Q;\mathbb R^3)$. In the shell put $k=\gamma(R_m/|y|)^3$. The electric field is

$$
E=(\beta+k)I-3k\,nn^\top.
$$

Its radial and tangential eigenvalues are $\beta-2k$ and $\beta+k$; all field eigenvalues in both phases lie between $3b/T$ and $3a/T$. Thus

$$
\int_{B_m}|\nabla w_m|^2\le c_1|B_m|,\qquad
\int_{B_m}|w_m|^2\le c_2R_m^2|B_m|,
$$

with constants independent of $m$. Since the balls are disjoint, $\sum_m|B_m|=1$, and their radii are bounded, the partial sums of $w_m$ are Cauchy in $H^1_0(Q)$. Their limit $w$ is a periodic corrector candidate. Each local correction is odd about its ball center, so its mean is zero, as is the mean of $w$.

For each ball let $F_m=J-sI$ on that ball and extend it by zero. The local PDE and (6.4) show that every column of this extension is distributionally divergence-free. The fields $F_m$ have disjoint supports and $\|F_m\|_2^2\le c_3|B_m|$; hence $\sum_mF_m$ converges in $L^2$. Its limit is $J-sI$ almost everywhere and is divergence-free. This proves the global weak corrector equation. No sum of the ball surface areas is used.

The mean flux needs its own calculation. The zero boundary correction gives the mean of $E$ on each ball as $I$, while the core contribution is $\theta\ell I$. Therefore the mean of $J$ on that ball is

$$
aI-d\theta\ell I=sI.
$$

Summing volume-weighted means gives $C=sI$. Coercivity and uniqueness from Section 3 identify this candidate with the actual periodic corrector.

### 6.3. Full Hall isotropy and the entire upper curve

Since $E=\ell I$ in the low-phase cores, (3.5) and (3.9) give the full tensor identity

$$
\frac{S^*}{S_1}=(1-\theta\ell^2)I.
\tag{6.5}
$$

There is also a direct check. In a shell, spherical averaging of the cofactor gives $(\beta^2-k^2)I$. Radial integration, divided by the entire outer-ball volume, gives

$$
(1-\theta)(\beta^2-\gamma^2/\theta)I.
$$

Using (6.3),

$$
(1-\theta)(\beta^2-\gamma^2/\theta)+\theta\ell^2
=(\beta+\gamma)^2=1,
$$

which independently verifies (6.5). The distribution of centers and radii need not be rotationally invariant.

Here

$$
q=1-\theta\ell,\qquad
\ell-1=\frac{dq}{2a+b}.
$$

It follows that

$$
h=1-\theta\ell^2
=q-\frac{d}{2a+b}q(1-q)=U(q).
\tag{6.6}
$$

The function

$$
s(\theta)=a-\frac{3ad\theta}{2a+b+\theta d}
$$

has derivative $-3ad(2a+b)/(2a+b+\theta d)^2<0$, and ranges from $a$ to $b$ as $\theta$ ranges from zero to one. For a prescribed $s\in(b,a)$,

$$
\theta=\frac{(a-s)(2a+b)}{d(2a+s)}.
\tag{6.7}
$$

Pure phases give the endpoints. Thus this is exact attainment within the measurable periodic class, not merely an assertion about an unspecified closure.

### 6.4. The low-contrast lower curve

Reverse core and shell. Use high-$a$ cores of fraction $\eta\in(0,1)$, and low-$b$ shells. The same matching equations give

$$
\ell_-=\frac{3b}{a+2b-\eta d},\qquad
s=b+\eta d\ell_-,\qquad
h=\eta\ell_-^2.
\tag{6.8}
$$

The denominator is at least $3b>0$. The same $H^1$ and flux arguments apply. With $q=\eta\ell_-$,

$$
h=q\frac{s+2b}{a+2b}=L_{\rm lo}(q).
\tag{6.9}
$$

The conductivity increases continuously from $b$ to $a$, so every point is realized. This matches the universal lower bound only for $a/b\le4$. At higher contrast (6.9) remains a realizable curve but does not establish sharpness of $L_{\rm hi}$.

Both constructions can involve arbitrarily small balls. They prove neither finite-feature exact attainment nor complete finite-field isotropy.

## 7. Absolute optimality, maximization, and reversal

Put

$$
c_+=\frac{a-b}{2a+b}<\tfrac12,\qquad
c_-=\frac{3(\sqrt a-\sqrt b)}{2(\sqrt a+\sqrt b)}<\tfrac32.
$$

Since the weaker lower branch $h\ge L_{\rm hi}$ is always valid,

$$
U+L_{\rm hi}
=q\bigl(2-(c_++c_-)(1-q)\bigr)\ge2q^2\ge0.
$$

Together with $h\le U$, this proves

$$
|h|\le U(q)
\tag{7.1}
$$

for every coefficient in Section 1 as a bound on normalized trace. For (1.3) it is a bound on the scalar Hall response. The positive attaining construction in Section 6 proves that the absolute and signed isotropic maxima coincide.

By (5.4),

$$
\frac{a^2U(q)}{s^2}
=\frac{a^2}{d(2a+b)}
\left(1+\frac as-\frac{b(a+b)}{s^2}\right).
\tag{7.2}
$$

Its derivative has the sign of $2b(a+b)-as$. The critical point is (2.11), and it lies strictly below $a$ exactly when
$r^2>2(r+1)$, equivalently $r>1+\sqrt3$; it always exceeds $b$.
Below or at that threshold the maximum occurs at $s=a$ and equals one. Above it, substitution of (2.11) gives

$$
\frac{a^2(a+2b)^2}{4b(a-b)(a+b)(2a+b)},
$$

which is (2.10). This is now a global optimum because the universal inequality and a matching continuum construction have both been proved. The scalar candidate formula itself appeared in [1].

If $a=b$, the zero-field corrector is $E=I$, $s=a$, and $h=f$. Hence the maximum is again one. This separate case avoids dividing by $d=0$.

For sign reversal, put $x=\sqrt{a/b}$. If $x\le5$, then $c_-\le1$, so

$$
h\ge L_{\rm hi}=q(1-c_-+c_-q)\ge0.
$$

At $x=5$ this lower bound is $q^2$. This proves Corollary 2.4 but provides no construction with negative $h$ immediately above $a/b=25$.

For a rational example take $a=4$, $b=1$, $S_1=1$. Then

$$
s_{\rm opt}=\frac52,\quad
\theta=\frac37,\quad
h=\frac5{12},\quad
\frac{A^*}{A_1}=\frac{16}{15}.
\tag{7.3}
$$

These are exact quantities; they do not describe noise, power, or the Hall mobility of an engineered device.

## 8. An explicitly defined effective-property closure

Fix $a>b>0$ and $S_1>0$. Let $\mathcal P$ consist of the triples
$(f,C,S^*)$ obtained from actual measurable periodic indicators as in Section 1, including pure phases. Define $\overline{\mathcal P}$ as the Euclidean closure in
$\mathbb R\times\mathbb R^{3\times3}\times\mathbb R^{3\times3}$.
Thus this is joint convergence of the fraction, the zero-field effective tensor, and its already computed first derivative. It is not a claim that arbitrary homogenization convergence commutes with differentiation.

For a convergent sequence with limiting $0< f<1$, all functions in (2.3) are continuous in $f$, $s$, and $C$. Since (2.3) was proved for anisotropic approximants as well, it passes to the limit, including when $C_n\to sI$ but $C_n\ne s_nI$. The fraction-free inequalities are continuous without denominators involving $f$, and also pass to the limit. The identities involving microscopic fields are not assigned to a closure point without such fields; only the resulting effective-property inequalities are extended.

At $f\to0$ or $f\to1$, the limiting triples are necessarily the pure-phase ones. Indeed, using either constant reference conductivity $b$ or $a$ in the weak equation and testing with $u_j$ gives respectively

$$
\|\nabla u_j\|_2\le\frac db\sqrt f,\qquad
\|\nabla u_j\|_2\le\frac db\sqrt{1-f}.
\tag{8.1}
$$

For example the first estimate follows from
\(b\|\nabla u_j\|_2^2
\le d|\langle\chi e_j\cdot\nabla u_j\rangle|\);
the second uses $\sigma-a=-d(1-\chi)$.
Thus $E\to I$ in $L^2$ at either endpoint. The cofactor continuity estimate in Section 3 gives

$$
C\to bI,\ S^*\to0\quad(f\to0),\qquad
C\to aI,\ S^*\to S_1I\quad(f\to1).
$$

The fraction-free bounds and Theorem 2.3 therefore hold throughout the isotropic part of $\overline{\mathcal P}$. The maxima are already attained in $\mathcal P$, so taking this closure does not increase them.

## 9. Algebraic rank-three representation

This section gives a finite algebraic representation of the same attaining pair. It is not needed to justify the PDE attainment in Section 6, and no interchange of a scale-separation limit with a Hall derivative is asserted.

For constant tensors $C$ and $A$, a flat laminate with fraction $\rho$ of $C$ and normal $n$ has the algebraic effective tensor

$$
\mathcal L_{\rho,n}(C,A)
=\rho C+(1-\rho)A
-\frac{\rho(1-\rho)(C-A)nn^\top(C-A)}
{n^\top((1-\rho)C+\rho A)n}.
\tag{9.1}
$$

For nonsymmetric tensors the two factors $C-A$ in this product are not transposes. Formula (9.1) follows by writing the two fields as $E_i=I+n z_i^\top$, imposing the mean-field equation $\rho z_1+(1-\rho)z_2=0$, and imposing normal-flux continuity. Where the inverses exist, direct multiplication or the rank-one inverse identity gives

$$
\rho(A-\mathcal L_{\rho,n}(C,A))^{-1}
=(A-C)^{-1}-\frac{(1-\rho)nn^\top}{n^\top A n}.
\tag{9.2}
$$


Set $A(B)=aI+S_1[B]_\times$, begin with $C_0(B)=bI$, and perform three such algebraic operations with normals $e_1,e_2,e_3$, using

$$
\rho_1=\frac{2+\theta}{3},\quad
\rho_2=\frac{1+2\theta}{2+\theta},\quad
\rho_3=\frac{3\theta}{1+2\theta}.
\tag{9.3}
$$

They belong to $(0,1)$, their product is $\theta$, and the three accumulated weights
$1-\rho_1,\ \rho_1(1-\rho_2),\ \rho_1\rho_2(1-\rho_3)$
all equal $(1-\theta)/3$. Iterating (9.2), using $e_i^\top A(B)e_i=a$, yields

$$
C_3(B)=A(B)-\theta
\left((A(B)-bI)^{-1}-\frac{1-\theta}{3a}I\right)^{-1}.
\tag{9.4}
$$

At zero, each intermediate scaled inverse has the form $d^{-1}I-a^{-1}\sum_i w_i e_ie_i^\top$, with $0\le w_i<1$, and is bounded below by $(d^{-1}-a^{-1})I\succ0$. The laminate normal denominators are positive there. Thus all denominators and inverse matrices remain nonsingular in a neighborhood of $B=0$. The final inner matrix at zero is the positive scalar
$T/(3ad)$ times $I$. Differentiating this finite matrix formula at zero gives

$$
C_3(0)=(a-\theta d\ell)I,\qquad
\left.\frac d{dt}C_3(tv)\right|_{t=0}
=S_1(1-\theta\ell^2)[v]_\times.
\tag{9.5}
$$

These are precisely (6.4)–(6.5). At the example (7.3), the fractions are $17/21,13/17,9/13$. The exact algebraic verification accompanying this article also computes the layer fields and their cofactor response, independently checking (9.5).

## 10. Limits of the conclusion

The proven model is positive, scalar, uniformly elliptic two-phase conduction in three dimensions, with only one Hall-active phase and a weak magnetic field. The isotropic optimization imposes isotropy of both the zero-field effective conductivity and the first-order Hall tensor. The generalized inequalities in Section 2 concern the trace when either tensor is anisotropic.

The fixed-fraction formulas are valid outer bounds; we do not claim that every point between them is realizable. At high contrast the fraction-free lower bound may likewise fail to be sharp. The condition $a/b>25$ is necessary for reversal and is not a complete reversal criterion. The countable sphere assemblies give exact attainment in the measurable periodic class but do not establish a finite minimum feature size, experimental robustness, or optimality at finite field. The cofactor and Fourier tools are established mathematics; the new step is their exact combination that closes the stated conjectures.

## References

[1] C. Kern and G. W. Milton, Further fundamental bounds on the Hall effect in three-dimensional metamaterials, Proceedings of the Royal Society A 482(2337), 20251062 (2026). DOI: https://doi.org/10.1098/rspa.2025.1062. Public preprint and supplement: https://arxiv.org/html/2509.19513v1. The fixed-fraction target formulas here are identified using that supplement; published main-text numbering is used only for the fraction-free targets.

[2] C. Kern and G. W. Milton, Limits to the Hall Effect and Other Nonreciprocal Effects in Three-Dimensional Metamaterials, Advanced Materials 38(61), e17068 (2026). DOI: https://doi.org/10.1002/adma.202517068. Official full text: https://advanced.onlinelibrary.wiley.com/doi/10.1002/adma.202517068.

[3] M. Briane and G. W. Milton, Homogenization of the three-dimensional Hall effect and change of sign of the Hall coefficient, Archive for Rational Mechanics and Analysis 193, 715–736 (2009). DOI: https://doi.org/10.1007/s00205-008-0200-y.

[4] C. Kern, Sign reversal of the effective Hall coefficient in laminates, Physical Review B 108, 235303 (2023). DOI: https://doi.org/10.1103/PhysRevB.108.235303. Corrected public text: https://arxiv.org/html/2310.08404v2.

[5] M. Briane and G. W. Milton, Bounds on strong field magneto-transport in three-dimensional composites, Journal of Mathematical Physics 52, 103705 (2011). DOI: https://doi.org/10.1063/1.3644377. Public text: https://arxiv.org/html/1105.3858v1.

[6] G. W. Milton, The Theory of Composites, Cambridge University Press (2002). DOI: https://doi.org/10.1017/CBO9780511613357. Background on classical coated spheres and composite variational methods.
