# Flat photometry and resonant astrometric motion: positive stellar-surface realizations under linear limb darkening

**Research manuscript, version 2 — 29 November 2026**

## Abstract

Can simultaneous photometry exclude stellar surface structure as the origin of an astrometric signal at the stellar rotation frequency? We answer this question for a static, rigidly rotating spherical star with an otherwise unrestricted positive intensity map. At every strictly interior viewing inclination, every sufficiently small, zero-mean, finite Fourier trajectory in two sky coordinates admits an exact realization by such a surface while the measured photometry remains constant. The construction applies to every known linear limb-darkening law with nonnegative coefficients, including both endpoint laws. It produces a finite spherical-harmonic map with an explicit positivity certificate and a sufficient maximum degree of at most \(\max(10,M+5)\) for temporal orders through \(M\). For isotropic emission, two globally photometrically invisible odd degrees per temporal order suffice; their associated-Legendre Wronskians never vanish at an interior inclination. For nonzero linear limb darkening, an even-degree spectral identity reduces the construction to a second-order interpolation problem. A positive Jacobi-weight correction supplies the missing low-order modes without altering the prescribed interpolation data. A continuous full-matrix right inverse then gives a positive realization radius uniform across all normalized linear limb laws on every compact interior inclination set. Separately, we classify the exact joint photometric and first-moment image in the isotropic finite-degree model, including two exceptional inclinations at low degree. A nonzero highest visible astrometric harmonic then identifies inclination when a fixed surface cutoff is imposed. Together these results distinguish positive-surface observational ambiguity from identifiability introduced by a finite-degree assumption. The ambiguity concerns rotation-commensurate frequencies; it does not establish nonidentifiability of planets at unrelated frequencies or of more restricted physical spot models.

## 1. Question, setting, and relation to previous work

A rotating inhomogeneous stellar surface can move the observed photocenter even when the stellar center remains fixed. Simultaneous photometry is valuable because its disk-integrated signal constrains the same surface. Whether it excludes a proposed astrometric interpretation is nevertheless an inverse-problem question: do the two observables leave physically nonnegative alternatives with exactly the required trajectory?

Photometric nonuniqueness and its dependence on inclination and limb darkening are established features of stellar-surface inversion [Luger et al., 2021]. Recent work develops the complementary information in first moments. Taaki, Corrales, and Hero [2026] give an analytic harmonic forward model, rank formulas, and an inclination discussion. Deagan and Montet [2026] establish complementary degree selection and examine joint recoverability numerically. We use these existing selection rules as background, rather than treating them as new discoveries. The authors' `jittermap` software also contains limb-darkened forward kernels [Taaki, software revision 0991860]; a forward implementation is not part of the contribution claimed here.

Our main question is a range problem. It asks whether the photometrically silent part of the surface class can generate an arbitrary specified finite astrometric Fourier signal, and whether the realizing surface can be everywhere positive. A nontrivial null space alone does not answer that question: a null space may project onto only a restricted family of trajectories, and a signed harmonic construction may fail physical positivity. We give explicit right inverses and a quantitative positivity budget. We then prove that the conclusion survives every prescribed nonnegative linear limb-darkening law, and that a common positive amplitude neighborhood can be chosen over the whole normalized law family when inclination stays in a compact interior set.

The positive-surface result is a worst-case statement in a specified class. We do not impose a finite number of circular spots, a temperature–contrast relation across wavelengths, differential rotation, or a spot-evolution law. The target frequencies are integer multiples of the stellar rotation frequency. A projected circular orbit at the rotation period lies in this class, as does a finite Fourier truncation of a rotation-commensurate signal. An exact eccentric Kepler orbit, with infinitely many harmonics, would require a convergence theorem not supplied here. Planets with an unrelated orbital frequency are also outside the asserted ambiguity.

We additionally examine the effect of fixing a finite surface cutoff. In the isotropic model, the last visible Fourier harmonics carry inclination-dependent constraints. They make inclination recoverable in some finite-degree cases, despite the unrestricted-surface realization theorem. This is a useful distinction between a chosen model class and the information contained in the observations before that choice is made.

The main results are organized as follows. Section 2 defines the physical observables and their differential representation. Section 3 develops the harmonic blocks. Section 4 gives the exact isotropic joint image and rank classification. Section 5 constructs positive surfaces in the all-view photometric null space. Section 6 proves finite-cutoff inclination recovery. Section 7 proves the linear-limb-darkening extension. Section 8 states the observational consequences and limits. The appendices derive the integer kernel moments and the Jacobi interpolation needed by the proofs.

## 2. Exact observables and a potential for the first moment

### 2.1. Surface and viewing geometry

Let \(I:S^2\to\mathbb R\) be a continuous intensity map in the rotating body frame. Physical maps satisfy \(I\geq0\). Signed maps will be used when discussing linear operators, then a positive constant will restore a strictly positive physical surface.

We assume a unit spherical photosphere, rigid rotation at angular frequency \(\omega\gt 0\), a fixed spin axis, and no occultation. The projected stellar angular radius is the unit of astrometric displacement. Multiplying the final trajectory by that angular radius restores angular units.

Let \(o\in S^2\) be the observer direction, and write \(\mu=n\cdot o\) for a surface point \(n\). For a known nonnegative angular emission law \(w:[0,1]\to\mathbb R\), define

\[
F_{w,I}(o)=\int_{\mu\gt 0} I(n)\mu w(\mu)\,d\Omega(n),
\tag{2.1}
\]

\[
N_{w,I}(o)=\int_{\mu\gt 0}I(n)\mu w(\mu)
\bigl[n-\mu o\bigr]\,d\Omega(n).
\tag{2.2}
\]

The flux is \(F\); the tangent vector \(N\) is the unnormalized first moment. When \(F\gt 0\), the actual photocenter is

\[
C_{w,I}(o)=N_{w,I}(o)/F_{w,I}(o).
\tag{2.3}
\]

Jointly observing flux and photocenter is equivalent to observing flux and first moment, because \((F,C)\leftrightarrow(F,FC)\) is invertible for positive flux. This distinction matters: the surface-to-first-moment map is linear, while the surface-to-photocenter map generally is not. All linear rank statements below concern \((F,N)\). Our realization constructions have exactly constant flux, so their normalized photocenters are obtained without any small-contrast linearization.

We use inclination \(i\) measured from the rotation axis and write

\[
c=\cos i,\qquad s=\sin i.
\]

The principal results assume \(0\lt i\lt \pi/2\), equivalently \(0\lt c\lt 1\). The observer's body-frame rotation track is

\[
o(\phi)=(s\cos\phi,s\sin\phi,c).
\]

Choose tangent vectors

\[
e_X=(-\sin\phi,\cos\phi,0),\qquad
e_Y=(c\cos\phi,c\sin\phi,-s),
\tag{2.4}
\]

and write \(X=N\cdot e_X\), \(Y=N\cdot e_Y\). Here \(X\) is longitudinal and \(Y\) is colatitudinal. They represent fixed sky axes when the body rotates: if its physical rotation is \(\alpha\), the body-frame viewing phase is \(\phi=-\alpha\), and rotation by \(\alpha\) carries both vectors in (2.4) to their initial sky-frame directions. Reversing the sign of phase only conjugates Fourier coefficients.

### 2.2. Gradient representation

For its argument range \(-1\leq t\leq1\), define a scalar kernel

\[
K_w(t)=
\begin{cases}
\displaystyle\int_0^t u w(u)\,du,&t\gt 0,\\
0,&t\leq0,
\end{cases}
\qquad
G_{w,I}(o)=\int_{S^2}I(n)K_w(n\cdot o)\,d\Omega(n).
\tag{2.5}
\]

**Proposition 2.1.** If \(w\) is continuous, then

\[
N_{w,I}=\nabla_{S^2}G_{w,I}.
\tag{2.6}
\]

Consequently, along the rotation track,

\[
X=\frac1s\partial_\phi G,\qquad Y=\partial_iG=-s\partial_cG.
\tag{2.7}
\]

**Proof.** On its argument interval, \(K_w\) has a continuous derivative, because its two derivatives at zero both vanish. The derivative is \(t w(t)\) for \(t\gt 0\) and zero otherwise. Let \(o(\tau)\) be any continuously differentiable curve on the unit sphere with \(o(0)=o\) and tangent \(v=o'(0)\). The arguments \(n\cdot o(\tau)\) remain in \([-1,1]\). The mean-value bound for \(K_w\), boundedness of the curve derivative on a small interval, and compactness provide an integrable dominating bound for the difference quotients. Differentiation under the integral therefore gives

\[
\left.\frac d{d\tau}G(o(\tau))\right|_{\tau=0}
=\int_{\mu\gt 0}I(n)\mu w(\mu)(n\cdot v)\,d\Omega(n)
=N_{w,I}(o)\cdot v,
\]

where the last equality uses \(o\cdot v=0\). This identifies the spherical gradient with (2.2). The coordinate formulas follow from the unit vectors (2.4). No extension of the limb law beyond its physical interval or derivative of a visibility indicator is needed. \(\square\)

For isotropic emission \(w=1\),

\[
K_1(t)=\tfrac12t_+^2.
\]

For a linear limb law

\[
w(t)=a+bt,\qquad a,b\geq0,\quad a+b\gt 0,
\tag{2.8}
\]

we have

\[
K_w(t)=\tfrac a2t_+^2+\tfrac b3t_+^3.
\tag{2.9}
\]

The common parametrization \(w(t)=1-u+ut\), \(0\leq u\leq1\), is included.

## 3. Harmonic blocks and exact coefficient formulas

### 3.1. Harmonic convention and real surfaces

Let

\[
H_{\ell m}(\theta,\varphi)
=P_\ell^m(\cos\theta)e^{im\varphi},\qquad 0\leq m\leq\ell,
\tag{3.1}
\]

where \(P_\ell^m\) uses the Condon–Shortley convention. We do not normalize the harmonics; a different normalization rescales columns without changing any rank or range statement. A real degree-\(L\) surface is written as

\[
I=\sum_{\ell=0}^L a_{\ell0}P_\ell(\cos\theta)
+\sum_{m=1}^L\operatorname{Re}
\left\{\sum_{\ell=m}^L a_{\ell m}P_\ell^m(\cos\theta)e^{im\varphi}\right\},
\tag{3.2}
\]

with real \(a_{\ell0}\) and complex \(a_{\ell m}\) for \(m\gt 0\). This convention has \((L+1)^2\) real degrees of freedom. It avoids an extra factor of two when reconstructing a real signal from its positive-frequency amplitudes.

For an axisymmetric kernel, the degree-\(\ell\) convolution multiplier is its Legendre integral:

\[
\int_{S^2}K(n\cdot o)H_{\ell m}(n)d\Omega(n)
=2\pi H_{\ell m}(o)\int_{-1}^1K(t)P_\ell(t)dt.
\tag{3.3}
\]

To see this, rotate the polar axis to \(o\). The rotated harmonic remains in degree \(\ell\); azimuthal integration leaves only its order-zero component. Evaluating the same expansion at the pole identifies that coefficient with \(H_{\ell m}(o)\), because \(P_\ell(1)=1\). Integration in \(t\) proves (3.3).

### 3.2. Isotropic multipliers

For \(w=1\), set

\[
p_\ell=\int_0^1tP_\ell(t)dt,\qquad
q_\ell=\frac12\int_0^1t^2P_\ell(t)dt.
\tag{3.4}
\]

Flux has multiplier \(2\pi p_\ell\), and the potential \(G\) has multiplier \(2\pi q_\ell\). Direct integration gives

\[
p_0=\frac12,\ p_1=\frac13,\qquad
q_0=\frac16,\ q_1=\frac18,\ q_2=\frac1{15}.
\]

For integers \(k\geq1\),

\[
p_{2k}=\frac{(-1)^{k+1}(2k-2)!}{2^{2k}(k-1)!(k+1)!},
\qquad p_{2k+1}=0,
\tag{3.5}
\]

\[
q_{2k+1}=\frac{(-1)^{k-1}(2k-2)!}{2^{2k+1}(k-1)!(k+2)!},
\qquad q_{2k+2}=0.
\tag{3.6}
\]

Appendix A proves these formulas from Rodrigues' identity. Thus all odd degrees at least three are invisible to flux for every viewing direction. The first moment sees degrees one, two, and every odd degree, but no even degree at least four. The degree-zero potential has zero gradient.

For the positive-frequency amplitudes of a degree-\(L\) map, (2.7) and (3.3) give

\[
F_m=2\pi\sum_{\ell=m}^L p_\ell a_{\ell m}P_\ell^m(c),
\tag{3.7}
\]

\[
X_m=\frac{2\pi im}{s}\sum_{\ell=m}^L q_\ell a_{\ell m}P_\ell^m(c),\qquad
Y_m=-2\pi s\sum_{\ell=m}^Lq_\ell a_{\ell m}(P_\ell^m)'(c).
\tag{3.8}
\]

For \(m=0\), the coefficients are real, \(X_0=0\), and the flux and derivative formulas continue to apply.

Define scaled coordinates for \(m\gt 0\),

\[
f_m=F_m/(2\pi),\quad u_m=sX_m/(2\pi im),\quad v_m=-Y_m/(2\pi s).
\]

Their coefficient matrix is

\[
B_m(c)=\begin{bmatrix}
p_mP_m^m(c)&\cdots&p_LP_L^m(c)\\
q_mP_m^m(c)&\cdots&q_LP_L^m(c)\\
q_m(P_m^m)'(c)&\cdots&q_L(P_L^m)'(c)
\end{bmatrix}.
\tag{3.9}
\]

For every \(L\), including the exceptional small degrees, the exact joint image is obtained by requiring \((f_m,u_m,v_m)\in\operatorname{col}B_m\) independently at each \(m\gt 0\). Its kernel consists exactly of \(B_m a_m=0\) with the real convention (3.2); for \(m=0\), use the flux and derivative rows only. This is an algebraic membership description without a numerical rank tolerance.

## 4. The joint image in a fixed isotropic degree class

### 4.1. Exact image equations for interior inclinations

We first state the classification for degrees large enough to have a uniform pattern. The low-degree cases follow separately.

**Theorem 4.1.** Suppose \(0\lt c\lt 1\).

For odd \(L\geq5\), the joint image consists exactly of the following data:

1. \(X_0=0\), while \(F_0,Y_0\) are arbitrary real numbers.
2. For \(1\leq m\leq L-2\), the complex triple \((F_m,X_m,Y_m)\) is arbitrary.
3. At \(m=L-1\), \(F_m,X_m\) are arbitrary and
   \[
   Y_m=i\frac{1-Lc^2}{(L-1)c}X_m.
   \tag{4.1}
   \]
4. At \(m=L\), \(F_m=0\), \(X_m\) is arbitrary, and \(Y_m=-icX_m\).
5. All higher orders vanish.

For even \(L\geq6\), put \(d=L-1\). The joint image consists exactly of:

1. \(X_0=0\), with arbitrary real \(F_0,Y_0\).
2. Arbitrary triples for \(1\leq m\leq L-3\).
3. At \(m=L-2=d-1\), arbitrary \(F_m,X_m\) and
   \[
   Y_m=i\frac{1-dc^2}{(d-1)c}X_m.
   \tag{4.2}
   \]
4. At \(m=L-1=d\), arbitrary \(F_m,X_m\) and \(Y_m=-icX_m\).
5. At \(m=L\), arbitrary \(F_m\) and \(X_m=Y_m=0\).
6. All higher orders vanish.

**Proof.** At order zero, degree zero supplies a flux coefficient and degree one supplies a nonzero derivative coefficient, so both \(F_0,Y_0\) are free.

For \(m=1\), use columns of degrees \(1,3,5\). Only the first has a nonzero flux multiplier. Its associated Legendre value is \(P_1^1(c)=-s\neq0\). The two remaining columns have a nonsingular value–derivative matrix by Lemma 5.1 below, so all three outputs are free. For \(m=2\), the same argument uses degrees \(2,3,5\) and \(P_2^2(c)=3s^2\neq0\).

For \(m\geq3\), let \(r\) be the least odd degree at least \(m\) and let \(e\) be the least even degree at least \(m\). The columns \(r,r+2\) have zero flux multiplier and independent potential value and derivative by Lemma 5.1. The degree-\(e\) column has zero potential multiplier and a nonzero flux coefficient: its associated Legendre value is a nonzero multiple of \(s^m\) if \(e=m\), or of \(cs^m\) if \(e=m+1\). Whenever these three columns are present, the block is surjective onto three complex outputs. The unrestricted order ranges in the statement are precisely those for which the required degrees are available.

At the final orders, only one astrometrically visible degree \(d\) remains. The identities

\[
P_d^d(c)=K_ds^d,\qquad P_d^{d-1}(c)=K'_dcs^{d-1},
\]

with nonzero constants \(K_d,K'_d\), give

\[
\frac{Y_d}{X_d}=-ic,\qquad
\frac{Y_{d-1}}{X_{d-1}}=i\frac{1-dc^2}{(d-1)c}
\]

when the denominators are nonzero; the resulting linear constraints hold also when the amplitudes vanish. Equations (3.5)–(3.6) identify the remaining flux-only columns. Their required values are nonzero at interior inclinations, so the free coefficients in the statement can all be attained. This proves necessity and sufficiency. \(\square\)

The kernel is therefore fully specified by (3.7)–(3.9), together with the ranks below. A concrete basis follows by choosing the pivot columns used in the proof, assigning any remaining coefficient freely, and solving for those pivots. Different temporal orders are independent; no additional cross-order compatibility equation occurs.

### 4.2. Exact ranks and the low-degree exceptions

**Theorem 4.2.** The real ranks of the isotropic operators at \(0\lt c\lt 1\) are:

| Maximum degree \(L\) | Flux | First moment \((X,Y)\) | Joint |
|---:|---:|---:|---:|
| 0 | 1 | 0 | 1 |
| 1 | 3 | 3 | 4 |
| 2 | 5 | 7 | 8 |
| 3 | 5 | 11 | 14, or 12 if \(c^2=32/65\) |
| 4 | 9 | 11 | 20, or 18 if \(c^2=1/7\) |
| Odd \(L\geq5\) | \(2L-1\) | \(4L-3\) | \(6L-4\) |
| Even \(L\geq6\) | \(2L+1\) | \(4L-7\) | \(6L-6\) |

The joint nullity is \((L+1)^2\) minus the last column.

**Proof.** For the large-degree joint ranks, order zero contributes two real dimensions and every positive order contributes twice its complex rank in Theorem 4.1. For photometry, the highest visible degree is the greatest even degree at most \(L\); every order up to it has a nonzero column. For astrometry, order zero contributes one. Orders one and two have independent value–derivative columns from degrees \((1,2)\) and \((2,3)\), respectively. For higher orders, two odd columns are independent whenever available; the last two visible orders each have only one. Counting gives the stated individual ranks.

For completeness, the small-degree ranks can be obtained from exact minors of (3.9). At \(L=1,m=1\) there is one nonzero column. At \(L=2,m=1\), degrees one and two have a nonzero Wronskian; \(m=2\) has one nonzero column. This gives the first three nonconstant cases.

At \(L=3,m=1\), direct substitution of the degree-one through degree-three Legendre polynomials gives

\[
\det B_1(c)=\frac{(1-c^2)^{3/2}}{15360}(65c^2-32).
\tag{4.3}
\]

At its sole interior zero, the degrees one and two still have rank two, so this block loses exactly one complex dimension. The \(m=2\) block has rank two and \(m=3\) has rank one throughout the interior. The real joint rank is therefore 14, with a drop of two at \(c^2=32/65\).

At \(L=4,m=1\), the minor on columns \(1,2,3\) is (4.3), while that on \(1,2,4\) is

\[
\frac{c(1-c^2)^{3/2}}{768}(7c^2-3).
\tag{4.4}
\]

These two minors cannot vanish simultaneously in the interior, so this block always has rank three. At \(m=2\), columns \(2,3,4\) give

\[
\det B_2(c)=-\frac5{512}(1-c^2)^3(7c^2-1).
\tag{4.5}
\]

At its only interior zero, the degree-two and degree-three potential columns remain independent, leaving rank two. Orders three and four have ranks two and one, respectively: at order three the degree-three astrometric column and degree-four flux column are independent for an interior inclination. Thus the joint rank is 20, with a drop of two at \(c^2=1/7\). All determinant coefficients here use the middle row \(q_\ell P_\ell^m\) in (3.9), without a factor of \(m\). \(\square\)

The full image of every low-degree exceptional case is still exactly (3.9). Equations (4.3)–(4.5) specify where its dimension changes, and the surviving columns specify its exact linear constraints. The classification is thus valid at the exceptional points, not merely away from an unspecified exceptional set.

### 4.3. Endpoint geometry and sampling

The principal realization theorems will use interior inclinations. Endpoint behavior is recorded here to prevent accidental extension of the rank formulas. At the equator, the parity identity

\[
P_\ell^m(-c)=(-1)^{\ell+m}P_\ell^m(c)
\]

separates the value and derivative rows. For \(L\geq4\), order zero has free \(F,Y\) and zero \(X\); orders one and two have arbitrary triples. At odd orders \(m\geq3\), only \(X\) is available. At even orders \(m\geq4\), \(X=0\), while flux is available if an even degree at least \(m\) is present and \(Y\) is available if an odd degree at least \(m+1\) is present. These support statements are sufficient because the lowest available degrees have nonzero coefficients in the corresponding rows.

At \(L=1\), the equatorial order-one constraint is \(X=(3i/8)F\), \(Y=0\). At \(L=2\), that relation remains but \(Y\) is free; order two satisfies \(X=(16i/15)F\), \(Y=0\). At \(L=3\), order one is unrestricted and order two retains \(X=(16i/15)F\) with free \(Y\). These statements give the endpoint ranks:

| Equatorial degree | Flux | First moment | Joint |
|---:|---:|---:|---:|
| 0 | 1 | 0 | 1 |
| 1 | 3 | 3 | 4 |
| 2 | 5 | 7 | 8 |
| 3 | 5 | 11 | 14 |
| Even \(L\geq4\) | \(L+3\) | \(2L+3\) | \(3L+6\) |
| Odd \(L\geq5\) | \(L+2\) | \(2L+5\) | \(3L+7\) |

At a pole, flux is constant and the only possible nonconstant first moment is a rotating order-one circle. In a consistent phase convention it satisfies \(Y_1=-iX_1\), with no mean first moment or higher harmonic. For \(L\geq1\) the three ranks are therefore \(1,2,3\); for \(L=0\) they are \(1,0,1\). Southern inclinations follow by reflection.

These statements concern complete phase information. For a degree-\(L\) surface, each linear observable \(F,X,Y\) is a trigonometric polynomial of order at most \(L\). The normalized photocenter \(N/F\) need not have finite Fourier support when the flux is nonconstant. Values of each linear observable at \(2L+1\) distinct phases identify that observable's coefficients: after multiplication by \(e^{iL\phi}\), a vanishing trigonometric polynomial becomes a polynomial of degree at most \(2L\) with \(2L+1\) distinct roots. Thus the same image and rank results hold for any such complete sampling. Fewer phases can impose additional aliasing and are not covered by the rank table.

## 5. Positive realizations with globally flat isotropic photometry

### 5.1. Two invisible degrees per temporal order

For \(m\geq1\), let \(r_m\) be the least odd integer at least \(\max(3,m)\), and put \(t_m=r_m+2\). Both degrees have zero photometric multiplier. To determine their astrometric image, define

\[
H_m(c)=\begin{bmatrix}
q_{r_m}P_{r_m}^m(c)&q_{t_m}P_{t_m}^m(c)\\
q_{r_m}(P_{r_m}^m)'(c)&q_{t_m}(P_{t_m}^m)'(c)
\end{bmatrix}.
\tag{5.1}
\]

**Lemma 5.1.** The matrix \(H_m(c)\) is nonsingular for every \(m\geq1\) and \(0\lt c\lt 1\).

**Proof.** Every \(q\) factor in (5.1) is nonzero by (3.6). For \(W(f,g)=fg'-gf'\), direct computation gives

\[
W(P_3^1,P_5^1)=\frac{135}{8}c(1-c^2)(35c^4-14c^2+3).
\tag{5.2}
\]

The final factor equals \(35(c^2-1/5)^2+8/5\), so the Wronskian is positive. For odd \(m\geq3\), set \(A_m=(-1)^m(2m-1)!!\). The formulas

\[
P_m^m=A_ms^m,\quad
P_{m+2}^m=A_m\frac{2m+1}{2}\bigl((2m+3)c^2-1\bigr)s^m
\]

give

\[
W(P_m^m,P_{m+2}^m)
=A_m^2(2m+1)(2m+3)c(1-c^2)^m\gt 0.
\tag{5.3}
\]

For even \(m\geq2\), write \(B_m=A_m(2m+1)\). Now

\[
P_{m+1}^m=B_mcs^m,\quad
P_{m+3}^m=B_m\frac{2m+3}{6}c\bigl((2m+5)c^2-3\bigr)s^m,
\]

and therefore

\[
W(P_{m+1}^m,P_{m+3}^m)
=\frac{B_m^2(2m+3)(2m+5)}3c^3(1-c^2)^m\gt 0.
\tag{5.4}
\]

The common weight derivative cancels in each Wronskian. The associated-Legendre formulas follow directly from their lowest-degree polynomials or the three-term recurrence. These cases exhaust the chosen pairs. \(\square\)

### 5.2. Exact photocenter realization and positivity

Prescribe a real zero-mean trajectory

\[
C_*(\phi)=\sum_{m=1}^M\operatorname{Re}
\left\{\begin{pmatrix}x_m\\y_m\end{pmatrix}e^{im\phi}\right\}.
\tag{5.5}
\]

For an amplitude scale \(A\gt 0\), define

\[
v_m=\begin{pmatrix}s x_m/(im)\\-y_m/s\end{pmatrix},\qquad
\begin{pmatrix}\alpha_m\\\beta_m\end{pmatrix}
=\frac A2H_m(c)^{-1}v_m.
\tag{5.6}
\]

Let

\[
h(\theta,\varphi)=\sum_{m=1}^M\operatorname{Re}
\left\{[\alpha_mP_{r_m}^m(\cos\theta)
+\beta_mP_{t_m}^m(\cos\theta)]e^{im\varphi}\right\},
\qquad I=A+h.
\tag{5.7}
\]

**Theorem 5.2.** For \(0\lt i\lt \pi/2\), the map (5.7) has flux \(F_I=\pi A\) at every observer direction, and its exact normalized photocenter on the inclination-\(i\) rotation track is \(C_*\).

Define

\[
U_{\ell m}=\max_{-1\leq z\leq1}|P_\ell^m(z)|,
\]

\[
\mathcal B_i(C_*)=\frac12\sum_{m=1}^M
\left[U_{r_m,m}|(H_m^{-1}v_m)_1|
+U_{t_m,m}|(H_m^{-1}v_m)_2|\right].
\tag{5.8}
\]

If \(\mathcal B_i(C_*)\lt 1\), then

\[
I\geq A\bigl(1-\mathcal B_i(C_*)\bigr)\gt 0
\tag{5.9}
\]

everywhere. The sufficient degree bound is \(L_1=5\) for \(M=1\), and \(L_M=2\lfloor M/2\rfloor+3\) for \(M\geq2\).

**Proof.** Every perturbation degree in (5.7) is odd and at least three, so (3.5) makes its flux zero at every viewing direction. The constant contributes \(\pi A\). The two rows of (5.6), substituted into (3.8), give \(X_m=\pi A x_m\) and \(Y_m=\pi A y_m\). The normalized photocenter is therefore exactly (5.5). There is no approximation in the flux denominator.

The triangle inequality applied to (5.7) gives \(|h|\leq A\mathcal B_i\), proving (5.9). The largest degree among the selected pairs gives the stated bandwidth. \(\square\)

The budget is finite and homogeneous in the target amplitudes. Every nonzero target therefore has a nonempty interval of admissible scale factors: \(\varepsilon C_*\) has a positive realization whenever \(0\lt \varepsilon\lt 1/\mathcal B_i(C_*)\). More generally, the intensity margin \(I\geq\delta A\), with fixed \(0\lt \delta\lt 1\), follows when \(\varepsilon\mathcal B_i(C_*)\leq1-\delta\). This gives an explicit neighborhood of zero in the full \(4M\)-real-dimensional trajectory space.

No numerical maximization is needed to certify positivity. Rodrigues' expansion yields the finite bound

\[
U_{\ell m}\leq
\sum_{j=0}^{\lfloor(\ell-m)/2\rfloor}
\frac{(2\ell-2j)!}{2^\ell j!(\ell-j)!(\ell-m-2j)!}.
\tag{5.10}
\]

Indeed \(P_\ell^m(z)=(-1)^m(1-z^2)^{m/2}D^mP_\ell(z)\); the prefactor has magnitude at most one and the displayed sum bounds the derivative polynomial by the sum of its absolute coefficients.

The bandwidth in Theorem 5.2 is a sufficient constructive bound in the all-direction photometric null space. It is not asserted to be the minimum possible cutoff among all maps that are flux-invisible at just one inclination.

## 6. What a fixed surface cutoff can identify

The positive realization theorem permits additional harmonic degrees to supply otherwise missing responses. Imposing a fixed maximum degree removes that freedom.

**Theorem 6.1.** In the isotropic model, fix a known maximum degree \(L\geq3\), and let \(d\) be the largest odd integer at most \(L\). If the first-moment harmonic of order \(d\) is nonzero, then

\[
Y_d=-icX_d.
\tag{6.1}
\]

With the longitudinal and colatitudinal sky axes known, \(c=iY_d/X_d\) is uniquely determined. The same conclusion follows from the ellipse's minor-to-major axis ratio without labeling the axes. For \(d\geq5\), a nonzero order-\(d-1\) component also identifies \(c\) when the oriented axes are known, through

\[
\frac{Y_{d-1}}{X_{d-1}}
=i\frac{1-dc^2}{(d-1)c}.
\tag{6.2}
\]

**Proof.** At order \(d\), only degree \(d\) is astrometrically visible; an even degree above it has zero \(q\) multiplier. The sectoral polynomial is \(P_d^d(c)=K_d(1-c^2)^{d/2}\). Equation (3.8) therefore gives

\[
\frac{Y_d}{X_d}
=\frac{i(1-c^2)}d\frac{(P_d^d)'(c)}{P_d^d(c)}=-ic.
\]

If \(X_d\neq0\), the two real components are in quadrature with amplitude ratio \(c\in(0,1)\), so the observed ellipse determines \(c\). The nonzero-signal assumption implies \(X_d\neq0\), because \(P_d^d(c)\neq0\).

For \(d\geq5\), only degree \(d\) is visible at order \(d-1\). Substitution of \(P_d^{d-1}(c)=K'_dc(1-c^2)^{(d-1)/2}\) gives (6.2). The real function multiplying \(i\) has derivative

\[
\frac{-1/c^2-d}{d-1}\lt 0,
\]

so it is injective. At \(d=3\), degree two is also visible at order two; the second assertion would be false without its stated restriction. \(\square\)

This is conditional identifiability within a fixed degree class. It does not assert that every surface has a nonzero top harmonic, or that a degree cutoff is known from the observations. It also gives a direct test of inclination-independent column-space claims: the full order-\(d\) output lies on the graph \(Y_d=-icX_d\), which changes with inclination. Deleting one of these two rows produces a surjective reduced map but discards the inclination-dependent graph relation. Full row rank after that deletion does not make the original full image independent of inclination.

There is no conflict with Theorem 5.2. Adding higher odd degrees supplies a second value–derivative column and reproduces a finite trajectory at a different inclination. A finite-degree assumption can therefore create identifiability that the broader positive-surface class does not have.

## 7. Positive realizations for every nonnegative linear limb law

The isotropic construction exploits a global photometric null space. A nonzero linear limb-darkening term changes that null space. We now construct a surface that is photometrically invisible along the specified rotation track, which is the required observational condition. Except in the pure endpoint laws, we do not claim invisibility at every viewing inclination.

### 7.1. A spectral differential identity

Fix \(w(t)=a+bt\), with \(a,b\geq0\), \(a+b\gt 0\). The flux and potential multipliers, without their common factor \(2\pi\), are

\[
p_\ell^w=a\int_0^1tP_\ell(t)dt+b\int_0^1t^2P_\ell(t)dt,
\]

\[
q_\ell^w=\frac a2\int_0^1t^2P_\ell(t)dt+
\frac b3\int_0^1t^3P_\ell(t)dt.
\tag{7.1}
\]

For even \(\ell\geq4\), the quadratic moment vanishes and Appendix A gives

\[
\frac{\int_0^1t^3P_\ell(t)dt}{\int_0^1tP_\ell(t)dt}
=-\frac6{(\ell-3)(\ell+4)}.
\tag{7.2}
\]

Hence

\[
p_\ell^w=ap_\ell,\qquad
q_\ell^w=-\frac{2bp_\ell}{\ell(\ell+1)-12}.
\tag{7.3}
\]

In particular \(q_\ell^w\neq0\) if \(b\gt 0\).

**Lemma 7.1.** Suppose \(b\gt 0\) and a perturbation \(h\) contains only even degrees \(\ell\geq4\). Its flux and potential satisfy

\[
F_{w,h}=\frac a{2b}(\Delta_{S^2}+12)G_{w,h}.
\tag{7.4}
\]

**Proof.** Every degree-\(\ell\) harmonic has spherical Laplacian eigenvalue \(-\ell(\ell+1)\). Multiplying its potential coefficient \(2\pi q_\ell^w\) by \(a[12-\ell(\ell+1)]/(2b)\) gives \(2\pi ap_\ell\) by (7.3), exactly the flux coefficient. Linearity proves (7.4). When \(a=0\), both sides are identically zero, so the identity remains valid. \(\square\)

For a potential component \(g_m(c)e^{im\phi}\),

\[
\Delta_{S^2}(g_m(c)e^{im\phi})
=\left[(1-c^2)g_m''-2cg_m'
-\frac{m^2}{1-c^2}g_m\right]e^{im\phi}.
\tag{7.5}
\]

Consequently, if its value and first derivative at \(c=c_0\) are prescribed as \(J_0,J_1\), zero flux on that track is ensured by setting

\[
J_2=g_m''(c_0)
=\frac{2c_0J_1+\bigl(m^2/(1-c_0^2)-12\bigr)J_0}{1-c_0^2}.
\tag{7.6}
\]

When \(a=0\), zero flux holds automatically for this even-degree class; choosing the same second derivative is still permissible.

### 7.2. Interpolating the required value and derivatives

We need to realize the three prescribed numbers \(J_0,J_1,J_2\) by a combination of the allowed even degrees. Let

\[
\varepsilon=m\bmod2,\qquad e_m=m+\varepsilon,
\qquad W_m(t)=t^\varepsilon(1-t^2)^{m/2}.
\tag{7.7}
\]

The number \(e_m\) is the least even degree at least \(m\). Associated Legendre polynomials of even degree have the form

\[
P_{e_m+2j}^m(t)=W_m(t)R_j(t^2),\qquad j=0,1,\ldots,
\tag{7.8}
\]

where \(R_j\) is a real polynomial of degree exactly \(j\). The polynomials \(R_j\) are orthogonal for the positive weight

\[
\rho_m(z)=z^{\varepsilon-1/2}(1-z)^m,
\qquad 0\lt z\lt 1.
\tag{7.9}
\]

Appendix B supplies the derivation, including the endpoint integrability and the omitted-low-degree condition.

**Lemma 7.2.** For every \(m\geq1\), every \(c_0\in(0,1)\), and every complex triple \((J_0,J_1,J_2)\), there is a function

\[
g_m(t)=\sum_{\ell\in E_m}\gamma_{\ell m}P_\ell^m(t)
\]

with \(g_m^{(r)}(c_0)=J_r\) for \(r=0,1,2\), where

\[
E_m=
\begin{cases}
\{4,6,8,10\},&m=1,2,\\
\{e_m,e_m+2,e_m+4\},&m\geq3.
\end{cases}
\tag{7.10}
\]

The coefficients can be chosen by an explicit complex-linear rule in the prescribed triple.

**Proof.** Write \(z_0=c_0^2\). Since \(W_m(c_0)\gt 0\) and the map \(t\mapsto t^2\) has nonzero derivative at \(c_0\), prescribing the first three derivatives of \(W_m(t)Q(t^2)\) is equivalent to prescribing \(Q(z_0),Q'(z_0),Q''(z_0)\). Explicitly, let \(W,W',W''\) denote the values of \(W_m\) and its derivatives at \(c_0\), and set

\[
Q_0=J_0/W,
\]

\[
Q_1=\frac{J_1-W'Q_0}{2c_0W},\qquad
Q_2=\frac{J_2-W''Q_0-(4c_0W'+2W)Q_1}{4c_0^2W}.
\tag{7.11}
\]

The quadratic Taylor polynomial

\[
J(z)=Q_0+Q_1(z-z_0)+\tfrac12Q_2(z-z_0)^2
\tag{7.12}
\]

has the required polynomial derivative data.

If \(m\geq3\), then \(e_m\geq4\), so all degrees in the second line of (7.10) are allowed. Since \(R_0,R_1,R_2\) have distinct degrees with nonzero leading coefficients, they span all quadratic polynomials. Expand \(J\) in that basis and take \(Q=J\).

For \(m=1,2\), the missing degree is \(e_m=2\). The allowed degrees \(4,6,8,10\) correspond to \(R_1,R_2,R_3,R_4\). They span exactly the degree-at-most-four polynomials with zero \(\rho_m\)-weighted integral: \(R_0\) is a nonzero constant, and orthogonality removes precisely its coefficient. Define

\[
D_m(z_0)=\int_0^1(z-z_0)^4\rho_m(z)\,dz\gt 0,
\tag{7.13}
\]

\[
Q(z)=J(z)-
\frac{\int_0^1J(v)\rho_m(v)\,dv}{D_m(z_0)}(z-z_0)^4.
\tag{7.14}
\]

The denominator is finite and strictly positive because the weight is integrable and positive on \((0,1)\), and the fourth power vanishes at only one point. The correction has zero value and first two derivatives at \(z_0\), while it makes the weighted integral vanish. Thus \(Q\) belongs to the required span. Expanding it in \(R_1,\ldots,R_4\) gives the desired coefficients. Every step is linear in \((J_0,J_1,J_2)\); the denominators depend only on \(m,c_0\). \(\square\)

The even fourth power in (7.14) is useful because it has a positive weighted integral for every interpolation point. A cubic correction would preserve the same data but its weighted integral could vanish at special points. The extra allowed degree makes this elementary construction valid throughout the interior.

### 7.3. Reconstruction of a positive intensity map

For the uniform surface \(I=A\), the flux under (2.8) is

\[
F_{w,A}=A f_w,\qquad
f_w=\pi\left(a+\frac{2b}3\right)\gt 0.
\tag{7.15}
\]

The first moment of the constant is zero.

**Theorem 7.3.** Fix \(0\lt i\lt \pi/2\), a known law \(w(t)=a+bt\) with \(a,b\geq0\), \(a+b\gt 0\), and a finite zero-mean trajectory \(C_*\) as in (5.5). There is an explicitly constructible finite harmonic perturbation \(h\), linear in \(C_*\), such that

\[
F_{w,A+h}(o(\phi))=Af_w,\qquad
C_{w,A+h}(o(\phi))=C_*(\phi).
\tag{7.16}
\]

For every target, a sufficiently small positive scalar multiple of that target has a strictly positive realizing surface. A sufficient degree bound is

\[
L\leq\max(10,M+5).
\tag{7.17}
\]

This is a sufficient bound, not a minimum-degree assertion.

**Proof for \(b\gt 0\).** For each order \(m\), prescribe the potential value and derivative

\[
J_0=Af_w\frac{s x_m}{im},\qquad
J_1=-Af_w\frac{y_m}s,
\tag{7.18}
\]

and choose \(J_2\) by (7.6). Lemma 7.2 gives

\[
g_m(t)=\sum_{\ell\in E_m}\gamma_{\ell m}P_\ell^m(t)
\]

with exactly those data. Since every \(\ell\in E_m\) is even and at least four, (7.3) gives a nonzero potential multiplier. Define surface coefficients

\[
\eta_{\ell m}=\frac{\gamma_{\ell m}}{2\pi q_\ell^w},
\qquad
h(\theta,\varphi)=\sum_{m=1}^M\operatorname{Re}
\left\{\sum_{\ell\in E_m}\eta_{\ell m}
P_\ell^m(\cos\theta)e^{im\varphi}\right\}.
\tag{7.19}
\]

Equation (3.3), now using the weighted kernel, shows that \(G_{w,h}\) has order-\(m\) amplitude exactly \(g_m\). Equations (7.4)–(7.6) make the order-\(m\) flux zero along the viewing track. There is no order-zero perturbation. Thus the total flux is (7.15). Equations (2.7) and (7.18) give \(X_m=Af_w x_m\), \(Y_m=Af_w y_m\); dividing by the exact flux proves (7.16).

Define the finite computable budget

\[
\mathcal B_{i,a,b}^{\mathrm{lin}}(C_*)
=\frac1A\sum_{m=1}^M\sum_{\ell\in E_m}
U_{\ell m}|\eta_{\ell m}|.
\tag{7.20}
\]

The dependence of \(\eta\) on \(A\) is linear, so the budget is independent of the chosen positive baseline scale. The triangle inequality yields

\[
A+h\geq A\left(1-\mathcal B_{i,a,b}^{\mathrm{lin}}(C_*)\right).
\]

Consequently the map is strictly positive if the budget is less than one. The construction and budget are homogeneous in the target. Scaling a nonzero target by any positive \(\varepsilon\lt 1/\mathcal B^{\mathrm{lin}}(C_*)\) proves existence of a positive realization. Bound (5.10) can replace every \(U_{\ell m}\) in this certificate.

The degrees for \(m=1,2\) are at most ten. For \(m\geq3\), the maximum is \(e_m+4=m+\varepsilon+4\leq m+5\). This proves (7.17). \(\square\)

**The endpoint \(a=0,b\gt 0\).** The preceding construction applies unchanged. Here every even degree at least four has zero flux multiplier, so the perturbation is in fact photometrically invisible at all inclinations. The second-derivative condition is an unnecessary but harmless constraint in this endpoint case.

**The endpoint \(b=0,a\gt 0\).** Both flux and first moment are multiplied by the same constant \(a\), so the normalized photocenter is the isotropic one. Apply Theorem 5.2. Its degree bound satisfies (7.17). One must use this separate construction rather than divide by the vanishing multiplier in (7.19).

The explicit branch in Theorem 7.3 is pointwise in inclination and limb law. Its even-degree coefficients contain denominators proportional to \(b\), so that particular formula can become large as \(b\) tends to zero. Section 7.4 proves that this behavior is an artifact of retaining one restricted set of degrees: a continuous right inverse using the entire finite degree class has a uniform positive-surface radius over all normalized linear limb laws when inclination stays in a nonempty compact subset of the interior. No uniform extension to pole-on or equator-on viewing is claimed.


### 7.4. A uniform right inverse across all linear limb laws

Multiplying a limb law by a positive constant scales flux and first moment equally and leaves the normalized photocenter unchanged. We therefore normalize the family as

\[
w_u(t)=1-u+ut,\qquad 0\leq u\leq1.
\tag{7.21}
\]

Fix an integer \(M\geq1\), put \(L=\max(10,M+5)\), and let \(K\) be a nonempty compact subset of \((0,1)\) for the cosine \(c\) of the viewing inclination. For \(1\leq m\leq M\), define the full response matrix

\[
\mathcal A_m(c,u)=2\pi
\begin{bmatrix}
p_m^{w_u}P_m^m(c)&\cdots&p_L^{w_u}P_L^m(c)\\
\displaystyle\frac{imq_m^{w_u}P_m^m(c)}{\sqrt{1-c^2}}&\cdots&
\displaystyle\frac{imq_L^{w_u}P_L^m(c)}{\sqrt{1-c^2}}\\
-\sqrt{1-c^2}q_m^{w_u}(P_m^m)'(c)&\cdots&
-\sqrt{1-c^2}q_L^{w_u}(P_L^m)'(c)
\end{bmatrix}.
\tag{7.22}
\]

The input coefficients use the unnormalized harmonics of (3.1), and the output is the unscaled triple \((F_m,X_m,Y_m)\). Thus the definition is independent of any numerical normalization chosen by a verification program. The multipliers are those of (7.1).

**Theorem 7.4.** The matrix \(\mathcal A_m(c,u)\) has full row rank three for every \(1\leq m\leq M\), \(c\in K\), and \(u\in[0,1]\). Consequently

\[
\mathcal R_m(c,u)=\mathcal A_m(c,u)^*
\bigl[\mathcal A_m(c,u)\mathcal A_m(c,u)^*\bigr]^{-1}
\tag{7.23}
\]

is a continuous right inverse on \(K\times[0,1]\). Here the star denotes conjugate transpose. Define the finite-dimensional variational constant

\[
\delta_{K,M}=\min_{\substack{1\leq m\leq M\\c\in K,\;0\leq u\leq1}}
\sigma_{\min}\bigl(\mathcal A_m(c,u)\bigr)\gt 0.
\tag{7.24}
\]

Let

\[
V_{\ell m}=
\sum_{j=0}^{\lfloor(\ell-m)/2\rfloor}
\frac{(2\ell-2j)!}{2^\ell j!(\ell-j)!(\ell-m-2j)!},
\qquad
B_L=\left(\sum_{m=1}^M\sum_{\ell=m}^LV_{\ell m}^2\right)^{1/2}.
\tag{7.25}
\]

For a target (5.5), write

\[
\|C_*\|_{\mathrm{coef},2}=
\left[\sum_{m=1}^M\bigl(|x_m|^2+|y_m|^2\bigr)\right]^{1/2}.
\]

If

\[
\|C_*\|_{\mathrm{coef},2}
\leq\frac{\delta_{K,M}}{2\pi B_L},
\tag{7.26}
\]

then for every \(c\in K\) and every \(u\in[0,1]\), a continuously chosen degree-at-most-\(L\) intensity map satisfies

\[
I\geq\tfrac12,\qquad
F_{w_u,I}(o(\phi))=\pi(1-u/3),\qquad
C_{w_u,I}(o(\phi))=C_*(\phi).
\tag{7.27}
\]

The radius is uniform in the normalized limb coefficient, including both endpoint laws, and in the stated compact inclination set.

**Proof: full row rank in the mixed-law interior.** Suppose \(0\lt u\lt 1\), so \(a=1-u\gt 0\) and \(b=u\gt 0\). Lemma 7.2 allows arbitrary values of \(g_m,g_m',g_m''\) at the chosen \(c\), using only even degrees in the range of (7.22). On that subspace, the transformation from these three complex data to the measured triple is

\[
(g,g',g'')\longmapsto
\left(
\frac a{2b}\left[(1-c^2)g''-2cg'
+\left(12-\frac{m^2}{1-c^2}\right)g\right],
\frac{im}{\sqrt{1-c^2}}g,
-\sqrt{1-c^2}g'
\right).
\]

It is invertible: the last two outputs determine \(g,g'\), and the coefficient of \(g''\) in the first output is nonzero. These potential functions come from actual surface coefficients because their even-degree multipliers are nonzero. Hence the response matrix is surjective onto the three outputs.

**Proof: the isotropic endpoint.** At \(u=0\), the odd-degree pair in Lemma 5.1 supplies arbitrary \((X_m,Y_m)\) with zero flux. All required degrees are at most \(L\). To add an independent flux output, use degree one when \(m=1\), degree \(m\) when \(m\) is even, and degree \(m+1\) when \(m\geq3\) is odd. Its flux multiplier is nonzero by (3.5). Its associated Legendre value is a nonzero multiple of \(s^m\) or \(cs^m\), so it is nonzero on the interior. Choose this column to obtain any desired flux and then correct its two first moments using the flux-zero pair. This gives full row rank.

**Proof: the pure linear endpoint.** At \(u=1\), the high even-degree subspace has zero flux and nonzero potential multipliers. Lemma 7.2 therefore supplies arbitrary \((X_m,Y_m)\) in that subspace. An independent nonzero flux column is degree one for \(m=1\), and otherwise the least odd degree \(r\geq m\). Its flux coefficient is \(\int_0^1t^2P_r(t)dt\): it equals \(1/4\) for \(r=1\), and equals \(2q_r\neq0\) for odd \(r\geq3\). Its associated Legendre value is again a nonzero multiple of \(s^m\) or \(cs^m\). Assigning flux with this column and correcting its first moments proves full row rank also at \(u=1\).

**Proof: continuity and the uniform bound.** All entries in (7.22) are continuous on the compact parameter set because \(K\) stays inside \((0,1)\). Full row rank makes \(\mathcal A_m\mathcal A_m^*\) positive definite. Its inverse and (7.23) are continuous, and direct multiplication gives \(\mathcal A_m\mathcal R_m=\mathrm{Id}_3\). Equivalently, the least singular value is the minimum of \(\|\mathcal A_m^*z\|_2\) on the unit sphere in \(\mathbb C^3\). It is strictly positive at every parameter value. Continuity, compactness, and the finite range of \(m\) prove (7.24). This argument establishes positivity of the exact variational minimum, without inferring it from a grid.

For the uniform baseline \(I=1\), let \(F_0(u)=\pi(1-u/3)\leq\pi\). Select the coefficient vector at order \(m\) by

\[
\eta_m=\mathcal R_m(c,u)
\begin{pmatrix}0\\F_0(u)x_m\\F_0(u)y_m\end{pmatrix},
\qquad
h=\sum_{m=1}^M\operatorname{Re}
\left\{\sum_{\ell=m}^L\eta_{\ell m}
P_\ell^m(\cos\theta)e^{im\varphi}\right\}.
\tag{7.28}
\]

The right-inverse identity gives zero flux perturbation and the required first moments. Moreover

\[
\|\mathcal R_m\|_{2\to2}
=\frac1{\sigma_{\min}(\mathcal A_m)}
\leq\frac1{\delta_{K,M}}.
\]

For example, the equality follows by computing
\(\mathcal R_m^*\mathcal R_m=(\mathcal A_m\mathcal A_m^*)^{-1}\).
Stacking all coefficient vectors therefore yields

\[
\left(\sum_{m=1}^M\|\eta_m\|_2^2\right)^{1/2}
\leq\frac\pi{\delta_{K,M}}\|C_*\|_{\mathrm{coef},2}.
\]

Equation (5.10), the inequality \(|\operatorname{Re}z|\leq|z|\), and Cauchy–Schwarz imply

\[
\|h\|_\infty
\leq\sum_{m,\ell}V_{\ell m}|\eta_{\ell m}|
\leq\frac{\pi B_L}{\delta_{K,M}}\|C_*\|_{\mathrm{coef},2}
\leq\tfrac12.
\]

Thus \(I=1+h\geq1/2\), and dividing the exact first moments by the exact constant flux proves (7.27). The coefficient choice is continuous in \((c,u)\) and linear in the target amplitudes. \(\square\)

The constant \(\delta_{K,M}\) is specified by a finite-dimensional variational problem. No numerical value or computed lower certificate for it is asserted here. A sampled minimum singular value is not a certified lower bound on this continuum minimum. The result also does not extend to a compact set containing \(c=0\) or \(c=1\), nor does it assert optimality of either the degree bound or the target-radius estimate.

## 8. Observable consequences, verification, and limitations

### 8.1. Exact ambiguity and a two-model comparison

Consider two idealized models with the same angular stellar radius, baseline intensity, known limb law, and rotation frequency. The first has a uniform surface and a center displacement \(C_*(\phi)\). The second has a fixed center and the positive rotating map furnished by Theorem 7.3. Translation of the uniform disk changes its photocenter by \(C_*\) and does not change its integrated flux in the assumed distant-source geometry. Both models therefore yield the same flux and the same two-axis photocenter for all phases.

For \(M=1\), every projected circular-orbit ellipse, at every sky orientation and phase, is a two-coordinate sinusoid. The theorem produces a nontrivial small-amplitude interval of exact alternatives when its frequency equals the stellar rotation frequency. The ambiguity is not caused by cadence, noise, or a first-order flux approximation. A stronger physical prior or an additional observable is needed to distinguish these two members of the allowed model class.

The statement is compatible with successful planet detection in a restricted population or at well-separated frequencies. It gives no occurrence probability for the constructed maps. It does not model the magnetic dynamics that would create them, or establish that such maps are typical. Strict positivity is a necessary physical condition and is enforced exactly; it is not a complete model of stellar activity.

The first construction, for isotropic emission, is stronger in one respect: its flux perturbation vanishes at all viewing directions. Under mixed linear limb darkening, our second construction only cancels the flux on the designated rotation track. Multi-inclination observations of the same static map could therefore add information beyond that theorem. Simultaneous multicolor constraints with a shared temperature law, spectroscopy, occultations, or a known small spot family are likewise outside the proved class.


**Proposition 8.1 (frequency boundary).** For a static surface rotating rigidly at angular frequency \(\omega\), a fixed viewing geometry, and a fixed limb law, the surface-induced normalized photocenter is rotation-periodic whenever its flux is positive. If a nonzero single-frequency trajectory

\[
C_\nu(t)=\operatorname{Re}\{z e^{i\nu t}\},\qquad
z\in\mathbb C^2\setminus\{0\},\quad\nu\gt 0,
\]

is identical to that photocenter for all real time, then \(\nu/\omega\) is an integer.

**Proof.** The rotating intensity map returns to itself after \(T=2\pi/\omega\). The integrals defining both flux and first moment therefore have period \(T\), and their quotient has the same period when the denominator is positive. Choose a coordinate of \(z\) which is nonzero. A scalar sinusoid of frequency \(\nu\) can have period \(T\) only if its two sine–cosine coefficients are unchanged by the phase rotation through \(\nu T\). A nonzero vector in that plane is fixed only when \(e^{i\nu T}=1\). Hence \(\nu/\omega\in\mathbb Z\). \(\square\)

A continuous rotation-periodic photocenter has Fourier coefficients on the integer rotation-frequency lattice, but it need not be a finite trigonometric polynomial. Even a finite-degree surface can yield infinitely many such harmonics after division by a nonconstant positive flux. Proposition 8.1 concerns exact equality for all time; it makes no claim about finite-time approximation, finite observed samples, cadence aliasing, or extra motion of the stellar center.

### 8.2. Why the exact image matters

The image equations in Theorem 4.1 retain information lost by rank alone. Two operators may have the same rank while their column spaces occupy different graphs in the data coordinates. Equation (6.1) supplies an explicit example: the top-harmonic graph depends on inclination, although either single retained coordinate is freely attainable. Conversely, Lemma 5.1 shows exactly how adding two invisible degrees restores arbitrary two-coordinate amplitudes while preserving flat photometry. The distinction provides a direct way to audit whether inclination information comes from an observable constraint or from an imposed cutoff.

The parity-sensitive ranks and the two low-degree exceptional inclinations are also useful for validating implementations. They concern the same isotropic first-moment setting used by Taaki et al. [2026], with \(c=\sin\beta\) in that paper's inclination convention. The full image relations, rather than a comparison of numerical ranks alone, provide the precise model-level test. The established practical benefit of combining photometry and astrometry is unaffected: access to additional surface components and nonuniqueness of some physical interpretations can coexist.

### 8.3. Independent finite diagnostics

Two complementary programs check different parts of the argument. The preliminary direct-quadrature program, supplied as `independent_quadrature.py`, builds harmonic response matrices by direct Cartesian-rotated visible-hemisphere quadrature, rather than by the analytic multipliers. Its degree-zero through degree-ten joint ranks agree with Theorem 4.2 at a generic inclination, at the equator, and at both exceptional interior inclinations. It also checks 48 odd-degree invisible pairs at selected orders and inclinations.

The case's `verify_model.py` separately evaluates exact polynomial identities, builds analytic harmonic response matrices, and compares 594 individual kernels with direct hemisphere integration over three limb laws and three inclinations. Its rank table reaches degree twelve at four interior inclinations. It also checks 1,672 finite full-row-rank cases and constructs multi-harmonic numerical examples by least squares. Those examples verify forward agreement independently of the explicit weighted-jet coefficient rule; the numerical function does not claim to implement every step of Lemma 7.2. Neither its sampled smallest singular value nor the other finite checks supply a lower certificate for the variational constant in Theorem 7.4.

A separate exact Cartesian-monomial hemisphere integration rechecks the rational positive surface in Appendix C without importing the analytic response or Legendre-moment functions. This finite example gives an exact flux identity and a global coefficient-based intensity bound. It is distinct from the least-squares example illustrated below.

![Illustrative positive surface and finite forward-integration check at cos(i)=3/5 and linear limb coefficient u=0.6. The trajectory is a numerical multi-harmonic example; the sampled surface plot is not the positivity proof.](figures/positive_surface_demo.png)

![Isotropic joint ranks at c=1/3, with the two exceptional low-degree values marked. The exact ranks are proved in Theorem 4.2; the plot is an implementation diagnostic.](figures/joint_rank.png)

These checks diagnose formulas and normalization; they do not replace the continuum proofs. A finite mesh cannot establish positivity everywhere or rule out an unsampled Wronskian zero. The relevant universal claims follow from the explicit Wronskians, coefficient bounds, positive-weight interpolation, and compactness proof. The exact finite certificate in Appendix C checks a concrete nonzero instance of those conclusions.

### 8.4. Scope of the theoretical conclusion

The main theorems establish local surjectivity onto every prescribed finite resonant astrometric spectrum inside a positive-surface class with known linear limb darkening and exactly constant photometry. For a fixed maximum temporal order and a compact interior inclination set, Theorem 7.4 gives a continuous right inverse and a positive signal radius uniform over all normalized nonnegative linear limb laws. The rank and cutoff results are proved for isotropic emission. We have not derived the corresponding full rank classification for general nonlinear limb laws, unknown limb parameters, non-rigid rotation, time-dependent surfaces, or infinite-frequency targets. The explicit degree bounds are not claimed optimal. Resolving those questions requires separate proofs and may change both the accessible image and the physical constraints.

## Appendix A. Rodrigues derivation of the kernel integrals

Let

\[
I_a(\ell)=\int_0^1 t^aP_\ell(t)dt
\]

for nonnegative integers \(a\) and \(\ell\gt a\). Rodrigues' formula is

\[
P_\ell(t)=\frac1{2^\ell\ell!}D^\ell(t^2-1)^\ell.
\tag{A.1}
\]

Write \(Q_\ell(t)=(t^2-1)^\ell\). All derivatives of \(Q_\ell\) of order less than \(\ell\) vanish at \(t=1\). Integrating by parts repeatedly, the upper endpoint contributes nothing. At the lower endpoint the derivative of \(t^a\) vanishes until the \(a\)-th derivative is reached. After \(a+1\) integrations, the remaining integral is zero because the next derivative of \(t^a\) vanishes. The result is

\[
I_a(\ell)=
\frac{(-1)^{a+1}a!}{2^\ell\ell!}
Q_\ell^{(\ell-a-1)}(0).
\tag{A.2}
\]

The polynomial \(Q_\ell\) is even. Thus (A.2) vanishes if \(\ell-a-1\) is odd. Otherwise put \(\ell-a-1=2j\) and expand

\[
Q_\ell(t)=\sum_{j=0}^\ell
\binom\ell j(-1)^{\ell-j}t^{2j}.
\]

The sole contributing coefficient gives

\[
I_a(\ell)=
\frac{(-1)^{a+1+\ell-j}a!(\ell-a-1)!}
{2^\ell j!(\ell-j)!},
\qquad j=\frac{\ell-a-1}{2}.
\tag{A.3}
\]

Taking \(a=1\) yields (3.5), with the two low values computed separately. Taking \(a=2\) and dividing by two yields (3.6), again keeping the low values separate. These formulas prove nonvanishing of every coefficient used in the right inverses.

For even \(\ell=2k\geq4\), substitute \(a=3\) and \(a=1\) in (A.3). Their ratio is

\[
\frac{I_3(2k)}{I_1(2k)}
=-\frac{6(2k-4)!(k-1)!(k+1)!}
{(2k-2)!(k-2)!(k+2)!}
=-\frac6{(2k-3)(2k+4)}.
\tag{A.4}
\]

This is (7.2). The range \(\ell\geq4\) avoids every exceptional low coefficient and every zero denominator. No Gamma-function identity or analytic continuation is needed.

For the positivity bound, Rodrigues' polynomial expansion gives

\[
P_\ell(t)=2^{-\ell}
\sum_{j=0}^{\lfloor\ell/2\rfloor}
\frac{(-1)^j(2\ell-2j)!}
{j!(\ell-j)!(\ell-2j)!}t^{\ell-2j}.
\]

Differentiating \(m\) times, discarding terms of degree below \(m\), and taking the sum of absolute coefficients proves (5.10). This finite expression is deliberately conservative; its role is to provide a closed positivity certificate, not a sharp photometric-contrast bound.

## Appendix B. Positive-weight interpolation after removing the lowest even degree

Fix \(m\geq1\), let \(\varepsilon=m\bmod2\), and set \(e_m=m+\varepsilon\). The associated Legendre formula

\[
P_\ell^m(t)=(-1)^m(1-t^2)^{m/2}D^mP_\ell(t)
\tag{B.1}
\]

shows that for even \(\ell=e_m+2j\), the derivative polynomial has parity \(\varepsilon\) and degree \(\varepsilon+2j\). It therefore equals \(t^\varepsilon R_j(t^2)\), with \(R_j\) of degree exactly \(j\) and nonzero leading coefficient. This proves (7.8).

For distinct degrees of the same order, associated Legendre polynomials are orthogonal on \([-1,1]\). One may derive this directly from their self-adjoint differential equation

\[
\frac d{dt}\left[(1-t^2)\frac d{dt}P_\ell^m\right]
-\frac{m^2}{1-t^2}P_\ell^m
=-\ell(\ell+1)P_\ell^m.
\tag{B.2}
\]

Multiply the equation for one degree by the other polynomial, subtract, and integrate. The integrated Wronskian boundary term vanishes: each polynomial has the factor \((1-t^2)^{m/2}\), and the additional \((1-t^2)\) in the boundary term cancels the possible derivative singularity. Distinct eigenvalues then force the inner product to vanish.

For two even degrees, substitute (7.8) in that inner product. Their product is even, so the substitution \(z=t^2\) gives

\[
\int_{-1}^1P_{e_m+2j}^m(t)P_{e_m+2k}^m(t)dt
=\int_0^1R_j(z)R_k(z)
 z^{\varepsilon-1/2}(1-z)^m\,dz.
\tag{B.3}
\]

The weight is strictly positive on \((0,1)\), integrable at zero because \(\varepsilon-1/2\gt -1\), and integrable at one because \(m\geq1\). Thus (7.9) is an ordinary positive orthogonality weight. The polynomial \(R_0\) is a nonzero constant, so within polynomials of degree at most four, its orthogonal complement is exactly

\[
\left\{Q:\deg Q\leq4,\ \int_0^1Q(z)\rho_m(z)dz=0\right\}
=\operatorname{span}\{R_1,R_2,R_3,R_4\}.
\tag{B.4}
\]

The equality follows both from orthogonality and from dimension: the integral is a nonzero linear functional, leaving dimension four, and the four polynomials have distinct positive degrees.

For \(m=1,2\), the lowest even degree is two, which is excluded from the spectral identity (7.4). Formula (B.4) translates that exclusion into a single moment constraint on \(Q\). Starting with any quadratic that has the required value, first derivative, and second derivative at \(z_0\), equation (7.14) removes exactly that moment. Its correction preserves those three data because \((z-z_0)^4\) and its first two derivatives vanish at \(z_0\). Its denominator cannot be zero: a nonnegative continuous polynomial which is positive except at one point has strictly positive integral against the positive weight. This proves the low-order interpolation without an unverified generic-rank assumption.

All integrals in the construction reduce to finitely many moments

\[
\int_0^1z^{k+\varepsilon-1/2}(1-z)^m dz,
\]

which can be evaluated by expanding the integer power \((1-z)^m\) and integrating powers of \(z\). Explicitly the moment is

\[
\sum_{j=0}^m(-1)^j\binom mj
\frac1{k+\varepsilon+j+1/2}.
\tag{B.5}
\]

The alternating expression is an exact evaluation formula; positivity of (7.13) is proved from its integral, not inferred from a floating-point evaluation of that sum. Complex prescribed data cause no difficulty: (B.4), the moment correction, and the expansion in the real polynomial basis all extend complex-linearly, and taking real parts in (7.19) gives an actual real intensity map.


## Appendix C. An exact rational positive-surface certificate

This example is a finite exact certificate, independent of a floating-point inverse. Set

\[
c=\frac35,\quad s=\frac45,\quad
w(t)=\frac25+\frac35t,
\]

and define the real perturbation

\[
h(\theta,\varphi)=
\left[r_4P_4^1(\cos\theta)+r_6P_6^1(\cos\theta)
+r_8P_8^1(\cos\theta)\right]\sin\varphi,
\tag{C.1}
\]

with

\[
r_4=\frac{1046894375}{9370647},\qquad
r_6=-\frac{7355375000}{15137199},\qquad
r_8=\frac{8674062500}{7666893}.
\tag{C.2}
\]

Let \(p_\ell^w,q_\ell^w\) be (7.1), let \(v_\ell=P_\ell^1(3/5)\), and let \(v'_\ell=(P_\ell^1)'(3/5)\). Direct exact arithmetic yields

\[
\sum_{\ell\in\{4,6,8\}}r_\ell p_\ell^w v_\ell=0,
\qquad
\sum_{\ell\in\{4,6,8\}}r_\ell\frac{q_\ell^w v_\ell}{s}=\frac25,
\qquad
\sum_{\ell\in\{4,6,8\}}r_\ell s q_\ell^w v'_\ell=-\frac4{25}.
\tag{C.3}
\]

For example, the first-moment response to the sine surface in (C.1) is a cosine in \(X\) and a sine with opposite derivative sign in \(Y\), by (2.7). Thus (C.3) gives a zero flux perturbation, \(X_h=(4\pi/5)\cos\phi\), and \(Y_h=(8\pi/25)\sin\phi\). A direct integration in observer-frame Cartesian coordinates gives the same three rational multiples of \(\pi\), without using the multiplier formulas.

The sum of absolute derivative-polynomial coefficients gives the global bound

\[
\|h\|_\infty\leq
\sum_{\ell\in\{4,6,8\}}|r_\ell|V_{\ell1}
=\frac{94942671875}{65529}.
\]

Choose

\[
\epsilon=\frac{65529}{474713359375},\qquad I=1+\epsilon h.
\tag{C.4}
\]

The product of \(\epsilon\) and the displayed bound is exactly \(1/5\). Consequently

\[
I\geq\frac45,\qquad F_{w,I}=\frac{4\pi}5,
\qquad
C_{w,I}(\phi)=\epsilon
\begin{pmatrix}\cos\phi\\[2pt](2/5)\sin\phi\end{pmatrix}.
\tag{C.5}
\]

These are exact identities and a global intensity certificate, not deductions from sampled surface values. The degree-eight example is specific to this inclination and law; the universal low-order construction in Lemma 7.2 uses degrees through ten so that no exceptional interpolation point must be excluded. The conservative amplitude in (C.4) is a reproducible witness and is not an optimal physical contrast limit.

## References

- Luger, R., Foreman-Mackey, D., Hedges, C., and Hogg, D. W. (2021). *Mapping Stellar Surfaces. I. Degeneracies in the Rotational Light-curve Problem*. The Astronomical Journal **162**, 123. DOI: [10.3847/1538-3881/abfdb8](https://doi.org/10.3847/1538-3881/abfdb8). Author manuscript: [arXiv:2102.00007](https://arxiv.org/abs/2102.00007).
- Taaki, J. S., Corrales, L., and Hero, A. O. III (2026). *Using Astrometry to Break Degeneracies in Stellar Surface Mapping*. The Astrophysical Journal **1003**, 226. DOI: [10.3847/1538-4357/ae66f7](https://doi.org/10.3847/1538-4357/ae66f7). Author manuscript: [arXiv:2601.11737v2](https://arxiv.org/html/2601.11737v2).
- Deagan, C., and Montet, B. T. (2026). *Inferring hemispheric asymmetries of stellar active regions through the information content of astrometric signals*. Monthly Notices of the Royal Astronomical Society **548**, stag675. DOI: [10.1093/mnras/stag675](https://doi.org/10.1093/mnras/stag675). Author manuscript: [arXiv:2601.11707v2](https://arxiv.org/html/2601.11707v2).

- Taaki, J. S. `jittermap`, author software, fixed revision `0991860c1cf459829fccb37744bcd2e1a60cb63b`. [Repository snapshot](https://github.com/xiaziyna/jittermap/tree/0991860c1cf459829fccb37744bcd2e1a60cb63b).

## Verification status

The results in this version are written mathematical proofs with supporting finite numerical diagnostics. They have not been claimed to be Lean-verified or externally peer-reviewed. The associated research records track literature verification, version-specific independent reviews, numerical evidence, and any further revisions separately from the scientific statements.
