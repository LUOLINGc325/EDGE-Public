# Exact orbital identifiability from multiband stellar photometry and astrometry

Positive surface realizations and pointwise spectral constraints

# Abstract

Simultaneous photometry and astrometry do not automatically separate a rotating stellar surface from an achromatic displacement of the stellar center. We give an exact classification in a spherical, rigidly rotating model with finitely many known spectral templates, template-dependent linear limb laws, and arbitrary known pointwise affine constraints on the template amplitudes. The classification is local around a strictly positive uniform surface and concerns displacement at the rotation frequency. Two explicitly specified matrix images determine whether neither, one, or both sky coordinates can be hidden. Necessity follows from a rotational moment identity. Sufficiency is physical: at every nonpolar inclination, including an equatorial view, degree-six surface polynomials independently realize five complex moment amplitudes; sufficiently small realizations preserve strict positivity and all imposed pointwise constraints. Dual certificates recover both coordinates algebraically in one regime and the transverse coordinate by an exact photometric-derivative identity in another. The algebraic recovery is global over the admitted maps; derivative recovery requires its stated nonzero denominator. A weak form yields a two-parameter recovery system with a deterministic uniform-error bound and no differentiation of the measured data. For $q$ free coverage contrasts, generic coefficients have transitions at $b=\lfloor3q/2\rfloor$ and $b=2q$. Polar views have a separate circular ambiguity criterion. An exact three-band example changes from complete fundamental ambiguity to complete recovery when pointwise total coverage is fixed. These results describe information in the stated model, not the prevalence of adverse stellar surfaces or a practical planet-detection threshold.

# 1. Problem and contribution boundary

An unresolved active star is measured through integrated light and a light-weighted position. Surface structure can therefore perturb a position estimate without moving the stellar center. Existing work studies this effect through statistical activity models, spherical-harmonic null spaces, and multicolor subtraction. Our question is more specific: for fixed known spectral responses and fixed pointwise constraints on the surface components, which common center displacements are excluded by the full simultaneous data, and which are exactly realizable by positive surfaces?

Taaki, Corrales, and Hero [1] develop the joint surface-mapping forward model and analyze inclination-dependent degeneracies. Deagan and Montet [2] study complementary surface information in photometry and astrometry. Kaplan-Lipkin and collaborators [3] use a multicomponent solar model and multiband activity correlations. Luger and collaborators [4] analyze rotational-light-curve degeneracies, normalization, and limb darkening. None of the model ingredients, the idea of multiband subtraction, or the existence of activity-induced astrometric contamination is claimed here as new. Photometry-derived activity proxies also have an established history: Aigrain, Pont, and Zucker [5] derive the FF′ prescription in a spot model, while Eriksson and Lindegren [6] relate rotation-induced radial velocity and photocenter under common weighting. Our moment identity relates adjacent angular powers of the same map; the subsequent multiband certificate cancels the admitted component maps exactly. It is not a claim that photometric derivatives or velocity–photocenter relations are new. The generic matrix-rank tool used below belongs to the established theory of Sylvester matrices and minimal bases [7].

The contribution is a necessity-and-sufficiency theorem that connects a finite matrix criterion to the actual positive surface model. A range test alone would not establish sufficiency: integrated moments of a common rotating surface need not be independently assignable. The main technical step proves the particular five-moment surjectivity required by the range test, uniformly in the sense of holding at every nonpolar inclination. The second essential point is to retain pointwise mixture constraints. Independent positive spectral amplitudes and area fractions summing to one can have different information content even with identical spectral coefficients.

All positions below are measured in units of the known stellar angular radius. We use the exact centroid, first moment divided by flux. The hiding statements do not linearize that quotient. Their small-amplitude restriction ensures positivity, while flux preservation and observed position identities remain exact.

# 2. Physical model and notation

## 2.1 Geometry and rotation

Let the stellar surface be the unit sphere $S^2$ with area measure $d\Omega$. The spin axis is $e_z$. Write


$$
c=\cos i,\qquad s=\sin i=\sqrt{1-c^2},\qquad k=(s,0,c),
$$


where $k$ is the direction toward the observer and $i\in[0,\pi]$. At a nonpolar view, $s\gt 0$, choose the orthonormal sky basis


$$
e_\theta=(c,0,-s),\qquad e_\varphi=(0,1,0).
$$


The $e_\theta$ line is parallel to the projected spin axis; its sign is a convention. The $e_\varphi$ line is transverse to that projection. A static scalar map $h$ is seen at phase $\phi$ as


$$
h_\phi(n)=h(R_z(-\phi)n).
$$


For physical time $t$, $\phi=\Omega t$ with known $\Omega\gt 0$. Put $\mu=n\cdot k$ and $\mu_+=\max(\mu,0)$. For integers $r\ge1$, define the flux moments and tangent first moments


$$
X_r[h](\phi)=\int_{S^2}\mu_+^r h_\phi(n)\,d\Omega,
$$


$$
Y_r[h](\phi)=\int_{S^2}\bigl[n-(n\cdot k)k\bigr]\mu_+^r h_\phi(n)\,d\Omega.
$$


Componentwise application defines these quantities for vector-valued maps. Continuous maps suffice throughout. A uniform scalar map $\gamma$ has $X_r=2\pi\gamma/(r+1)$ and $Y_r=0$.

## 2.2 Spectral templates and pointwise constraints

There are $d\ge1$ radiance components and $b\ge1$ observed bands. Let $P,Q\in\mathbb R^{b\times d}$ have nonnegative entries. The intensity in band $a$ is


$$
I_a(n,\mu)=\sum_{j=1}^{d}(P_{aj}+Q_{aj}\mu)\,B_j(n),\qquad \mu\ge0.
$$


Each component has a known linear center-to-limb response in each band. The law is a modeling assumption; the coefficients are not inferred in this paper. Let $\beta\in(0,\infty)^d$ and let $T\in\mathbb R^{d\times q}$ have full column rank, where $q\ge1$. The admissible maps are


$$
B(n)=\beta+Th(n),\qquad h:S^2\to\mathbb R^q\ \text{continuous},\qquad B_j(n)\gt 0.
$$


This includes independent template amplitudes ($q=d,T=I$). If the amplitudes represent filling fractions, impose $\mathbf1^T\beta=1$ and $\mathbf1^TT=0$. Then $\mathbf1^TB(n)=1$ pointwise; positivity also gives $0\lt B_j\lt 1$ when $d\gt 1$. More general known linear equalities are handled by choosing the columns of $T$ in their null space. The case $q=0$ is the trivial uniform surface and is excluded only to simplify notation.

Define


$$
A=PT,\qquad C=QT,\qquad f_0=\pi(P+2Q/3)\beta.
$$


Assume each entry of $f_0$ is positive. The effective matrices $A,C$ can be signed even though the physical response matrices $P,Q$ are nonnegative. With $x_r=X_r[h]$ and $y_r=Y_r[h]$, the measured band flux and intrinsic first moment are


$$
f(\phi)=f_0+A x_1(\phi)+C x_2(\phi),\qquad N(\phi)=A y_1(\phi)+C y_2(\phi). \tag{2.1}
$$


Strictly positive components and a nonzero response in each band imply $f_a(\phi)\gt 0$ for every phase. The center trajectory is an arbitrary achromatic vector $p(\phi)$ in the sky plane. The observed centroid and flux-weighted observed position are


$$
z_a(\phi)=p(\phi)+\frac{N_a(\phi)}{f_a(\phi)},\qquad J_a(\phi)=f_a(\phi)z_a(\phi)=f_a(\phi)p(\phi)+N_a(\phi). \tag{2.2}
$$


Only $f$ and $z$, hence $J$, are data. If positions use angle rather than unit stellar radius, the intrinsic term in (2.2) is multiplied by that radius; the derivative recovery term below receives the same factor.

## 2.3 What it means to hide a displacement

Let $\zeta_\theta,\zeta_\varphi\in\mathbb C$ and


$$
p_\zeta(\phi)=\operatorname{Re}\{(\zeta_\theta e_\theta+\zeta_\varphi e_\varphi)e^{-i\phi}\}.
$$


A direction $\zeta$ is locally hidden if a real polynomial map $h$ exists such that for every sufficiently small real $\varepsilon$, the positive map $B=\beta+\varepsilon Th$ with zero center displacement has exactly the same complete flux and centroid functions as the uniform map $\beta$ with center displacement $\varepsilon p_\zeta$. Equivalently,


$$
f(\phi)=f_0,\qquad N(\phi)=\varepsilon f_0p_\zeta(\phi). \tag{2.3}
$$


The product on the right is bandwise. The definition is about the rotation frequency and a neighborhood of a positive uniform baseline. It does not assert that a signal at an unrelated frequency is hidden or that large amplitudes are attainable.

# 3. Two moment lemmas

## Lemma 3.1. Rotational moment identity

For every continuous map and every nonpolar view,


$$
\frac{d}{d\phi}X_{r+1}[h]=-(r+1)sY_{r,\varphi}[h],\qquad r\ge1. \tag{3.1}
$$


**Proof.** Change variables by the rotation, so the map is fixed and the viewing direction becomes $k_\phi=R_z(-\phi)k$. Its derivative is $-sR_z(-\phi)e_\varphi$. The function $u\mapsto u_+^{r+1}$ is continuously differentiable for $r\ge1$. Its derivative on $[-1,1]$ is bounded. Differentiation under the integral is therefore valid by dominated convergence and gives the stated tangent component. Returning to the fixed sky coordinates gives the minus sign in (3.1). No derivative of $h$ is required. $\square$

For a complex fundamental amplitude, our convention is $g(\phi)=\operatorname{Re}(\widehat g e^{-i\phi})$. Thus (3.1) gives


$$
\widehat Y_{1,\varphi}=\frac{i}{2s}\widehat X_2,\qquad \widehat Y_{2,\varphi}=\frac{i}{3s}\widehat X_3. \tag{3.2}
$$


The same equations for the first Fourier coefficients hold for any continuous map, even if its other harmonics are present.

## Lemma 3.2. Five-moment positive realization

At every $c\in(-1,1)$, any vector


$$
v=(\widehat X_1,\widehat X_2,\widehat X_3,\widehat Y_{1,\theta},\widehat Y_{2,\theta})\in\mathbb C^5
$$


is realized by a real spherical polynomial of degree at most six having only azimuthal order one. The map from prescribed complex amplitudes to complex polynomial coefficients is complex-linear; taking the real part yields a real-linear realization by real surface maps. Any finite family of such perturbations can be added with sufficiently small real amplitude to $\beta$ through $T$, preserving $B_j\ge\beta_j/2$ everywhere and every pointwise affine equality already encoded by $T$.

**Proof.** Let $P_\ell$ denote the Legendre polynomial normalized by $P_\ell(1)=1$ and set


$$
H_\ell(n)=(n_x+i n_y)P_\ell'(n_z),\quad b_\ell(c)=P_\ell'(c),
$$


$$
a_\ell(c)=cP_\ell'(c)-(1-c^2)P_\ell''(c),\qquad \ell=1,\ldots,6.
$$


These are degree-$\ell$, azimuthal-order-one spherical polynomials. Rotation multiplies $H_\ell$ by $e^{-i\phi}$. Put


$$
h_{r\ell}=2\int_0^1\mu^rP_\ell(\mu)\,d\mu.
$$


The following values are at phase zero, equivalently the complex fundamental amplitudes before taking the real part. Their complete complex phase functions carry the factor $e^{-i\phi}$. Direct hemisphere integration gives


$$
X_r[H_\ell]=\pi s h_{r\ell}b_\ell(c),\qquad Y_r[H_\ell]=\frac{\pi h_{r+1,\ell}}{r+1}\bigl(a_\ell(c)e_\theta+i b_\ell(c)e_\varphi\bigr). \tag{3.3}
$$


One can obtain (3.3) from the usual zonal convolution identity and a tangential derivative. For a finite, independent verification that requires no general spherical-harmonic machinery, use $n=x e_\theta+y e_\varphi+z k$ on the observer's northern hemisphere. Substitute $n_z=-sx+cz$ and $n_x+i n_y=cx+sz+i y$ into the six explicit polynomials listed in Appendix A. Odd powers of $x$ or $y$ integrate to zero, and the remaining monomials have the exact values (A.1). Expanding and collecting gives (3.3) and the following complete coefficient table. The calculation uses $s^2=1-c^2$ and rational arithmetic.

| $\ell$ | $h_{1\ell}$ | $h_{2\ell}$ | $h_{3\ell}$ |
|---:|---:|---:|---:|
| 1 | $2/3$ | $1/2$ | $2/5$ |
| 2 | $1/4$ | $4/15$ | $1/4$ |
| 3 | $0$ | $1/12$ | $4/35$ |
| 4 | $-1/24$ | $0$ | $1/32$ |
| 5 | $0$ | $-1/96$ | $0$ |
| 6 | $1/64$ | $0$ | $-1/320$ |

Let $M(c)$ be the real $5\times6$ matrix whose column $\ell$ is


$$
\bigl(h_{1\ell}b_\ell,\ h_{2\ell}b_\ell,\ h_{3\ell}b_\ell,\ h_{2\ell}a_\ell/2,\ h_{3\ell}a_\ell/3\bigr)^T.
$$


The physical five-moment map is $\operatorname{diag}(\pi s,\pi s,\pi s,\pi,\pi)M(c)$. For $y=c^2$, two maximal minors are


$$
\det M_{\widehat4}=\frac{(1-c^2)^3}{5242880}\,U(y),\qquad
\det M_{\widehat6}=\frac{(1-c^2)^3}{1835008}\,V(y), \tag{3.4}
$$


where deleting column $j$ is denoted by $\widehat j$, and


$$
U(y)=28413y^4-41895y^3+19935y^2-2677y+64,
$$


$$
V(y)=1323y^3-2030y^2+987y-128.
$$


The following integer identity certifies that these polynomials have no common root:


$$
7(517293y^2-3469781y+2028790)U(y)
$$


$$
+(-77766381y^3+516966282y^2-277446771y+4112230)V(y)=382532480. \tag{3.5}
$$


Equations (3.4)-(3.5) prove rank five for every $|c|\lt 1$, including $c=0$. Thus the coefficient vector


$$
z=M^T(MM^T)^{-1}\operatorname{diag}((\pi s)^{-1},(\pi s)^{-1},(\pi s)^{-1},\pi^{-1},\pi^{-1})v \tag{3.6}
$$


is well-defined, and $h=\operatorname{Re}\sum_{\ell=1}^6z_\ell H_\ell$ realizes $v$.

For explicit global positivity, define


$$
d_\ell=\text{the sum of absolute coefficients of }P_\ell',\qquad
(d_1,\ldots,d_6)=(1,3,9,25,135/2,357/2).
$$


Since $|n_x+i n_y|\le1$ and $|n_z|\le1$, $|H_\ell(n)|\le d_\ell$. For $q$ maps with coefficients $z_{j\ell}$ put $K_j=\sum_\ell d_\ell|z_{j\ell}|$. Then


$$
|(Th(n))_a|\le L_a:=\sum_{j=1}^q|T_{aj}|K_j.
$$


For every index with $L_a\gt 0$, require $|\varepsilon|\le\beta_a/(2L_a)$; indices with $L_a=0$ impose no restriction. All these finitely many bounds are positive. They give $B_a\ge\beta_a/2$ globally. Equalities encoded by $T$ are unchanged exactly. This is a computable sufficient radius, not an optimal contrast budget. $\square$

# 4. Exact ambiguity classification

Define the real matrices and vector


$$
D=[A\ C],\qquad
E=\begin{pmatrix}A&C&0\\0&A/2&C/3\end{pmatrix},\qquad
g_0=\begin{pmatrix}0\\f_0\end{pmatrix}. \tag{4.1}
$$


Images in the following theorem are real column spaces. Real and complex feasibility agree for the real target vectors: take real parts of any complex solution.

## Theorem 4.1. Complete local classification at every nonpole

Under the model in Section 2 with $s>0$, a complex fundamental sky amplitude $\zeta=(\zeta_\theta,\zeta_\varphi)$ is locally hidden exactly when


$$
\zeta_\theta=0\ \text{or}\ f_0\in\operatorname{im}D,
$$


$$
\zeta_\varphi=0\ \text{or}\ g_0\in\operatorname{im}E. \tag{4.2}
$$


Every feasible amplitude is realized with component maps of degree at most six, through the same prescribed $T$, with $B_j\ge\beta_j/2$ at sufficiently small amplitude. Conversely, infeasibility excludes any continuous positive map satisfying (2.3), not just degree-six maps.

Since $g_0\in\operatorname{im}E$ implies $f_0\in\operatorname{im}D$, there are exactly three regimes:

| Condition | Hidden fundamental displacements |
|---|---|
| $f_0\notin\operatorname{im}D$ | Only the zero displacement |
| $f_0\in\operatorname{im}D$, $g_0\notin\operatorname{im}E$ | Exactly the sufficiently small signals parallel to the projected spin |
| $g_0\in\operatorname{im}E$ | Every sufficiently small two-dimensional fundamental signal |

**Proof of necessity.** Consider any map giving (2.3) for a nonzero amplitude and take fundamental coefficients. Let $u_r=\widehat X_r[h]\in\mathbb C^q$ and $v_r=\widehat Y_{r,\theta}[h]$. Constant flux and the meridional output give


$$
Au_1+Cu_2=0,\qquad Av_1+Cv_2=f_0\zeta_\theta. \tag{4.3}
$$


If $\zeta_\theta\ne0$, the second equation implies $f_0\in\operatorname{im}D$. The transverse identity (3.2) gives


$$
\frac{i}{s}(Au_2/2+Cu_3/3)=f_0\zeta_\varphi. \tag{4.4}
$$


If $\zeta_\varphi\ne0$, equations (4.3)-(4.4), after division by $-is\zeta_\varphi$, give $g_0\in\operatorname{im}E$. Taking Fourier coefficients is legitimate for continuous periodic functions; (3.1) justifies the derivative coefficient. If a proposed surface has other harmonics, these do not alter the necessary fundamental equations.

**Proof of sufficiency.** For a permitted nonzero $\zeta_\theta$, choose real $v_1^*,v_2^*$ with $Av_1^*+Cv_2^*=f_0$ and set $v_r=\zeta_\theta v_r^*$. If $\zeta_\theta=0$, take $v_1=v_2=0$. For a permitted nonzero $\zeta_\varphi$, choose real $u_1^*,u_2^*,u_3^*$ with $E(u_1^*,u_2^*,u_3^*)^T=g_0$ and put $u_r=-is\zeta_\varphi u_r^*$. If $\zeta_\varphi=0$, take all $u_r=0$. These choices solve (4.3)-(4.4) simultaneously.

For each free component $j$, apply Lemma 3.2 to $(u_{1j},u_{2j},u_{3j},v_{1j},v_{2j})$. The resulting $h_j$ contains only the fundamental; hence the complete flux perturbation vanishes and the complete intrinsic position is $f_0p_\zeta$, with no extra harmonics. Lemma 3.2 also gives the positive interval in $\varepsilon$. Dividing by the unchanged positive $f_0$ proves exact centroid equality. The bottom block of $E$ takes values in $\operatorname{im}D$, proving the implication between the two membership conditions. $\square$

**Interpretation.** Any real two-dimensional fundamental ellipse, including a line or circle, is the sky projection of some circular trajectory after a choice of radius, orbital plane, phase, and orientation. The theorem establishes ambiguity for such displacement signals at the stellar rotation frequency. It does not prove a complete Keplerian or multi-body observational equivalence, since transit, radial-velocity, spectral-line, and occultation information are absent from the model.

# 5. Dual certificates and exact recovery

## Theorem 5.1. Algebraic recovery of both coordinates

If $f_0\notin\operatorname{im}D$, there exists a real vector $\ell\in\mathbb R^b$ such that


$$
\ell^TA=\ell^TC=0,\qquad \ell^Tf_0\ne0.
$$


For every admissible map and every center trajectory,


$$
p(\phi)=\frac{\ell^TJ(\phi)}{\ell^Tf_0}. \tag{5.1}
$$


The same formula is valid at polar views.

**Proof.** In a finite-dimensional real inner-product space, the orthogonal complement of the column space of $D$ is its left null space. Since $f_0$ is outside that column space, its orthogonal projection onto the left null space has nonzero inner product with $f_0$. Use this projection as $\ell$. Equation (2.1) gives $\ell^Tf=\ell^Tf_0$ and $\ell^TN=0$ for both coordinates. Apply (2.2). The denominator is a nonzero constant independent of the surface. $\square$

## Theorem 5.2. Transverse recovery by a moment derivative

If $g_0\notin\operatorname{im}E$, there are real vectors $a,v\in\mathbb R^b$ satisfying


$$
A^Ta=0,\qquad C^Ta+A^Tv/2=0,\qquad C^Tv=0,\qquad v^Tf_0\ne0. \tag{5.2}
$$


For every admissible map at a nonpolar view,


$$
v^TN_\varphi=\frac1s\frac{d}{d\phi}(a^Tf). \tag{5.3}
$$


Consequently, wherever $v^Tf(\phi)\ne0$,


$$
p_\varphi(\phi)=\frac{v^TJ_\varphi(\phi)-s^{-1}\frac{d}{d\phi}(a^Tf(\phi))}{v^Tf(\phi)}. \tag{5.4}
$$


The denominator is nonzero throughout a sufficiently small uniform neighborhood of the baseline. The formula applies to arbitrary center time functions; only the hiding theorem was restricted to the fundamental frequency.

**Proof.** Separate $g_0$ from the image of $E$ using its orthogonal complement. Write the resulting left-null vector as $(a,v)$. The three block equations give (5.2), and its inner product with $g_0$ is $v^Tf_0\ne0$. From (2.1) and (5.2),


$$
a^Tf=a^Tf_0+a^TCx_2=a^Tf_0-\tfrac12v^TAx_2,
$$


$$
v^TN_\varphi=v^TAy_{1,\varphi}=-\frac1{2s}v^TAx_2',
$$


where Lemma 3.1 was used in the second equality. This proves (5.3); the apparently nonsmooth first power of $\mu_+$ has canceled before differentiation. Substituting (2.2) gives (5.4). Continuity of the flux as a bounded linear functional of the maps implies $v^Tf$ stays away from zero near the baseline. More explicitly, if $\sup_\phi|v^T(f-f_0)|\lt |v^Tf_0|$, it cannot vanish. No such assertion is made for all distant positive maps. $\square$

Equations (5.1) and (5.4) need neither a surface reconstruction nor an assumed spot count. They do require known response matrices, known surface-constraint subspace, and, for (5.4), known orientation and rotation phase. Pointwise differentiation is not a stable operation under unrestricted uniform photometric error; no pointwise noise guarantee is inferred from (5.4).

Moving derivatives from data to test functions is a standard weak-form technique, also used in data-driven equation discovery [8]. Here it is applied after the exact activity cancellation of Theorem 5.2.

## Theorem 5.3. Weak recovery without differentiating the data

Choose the certificate $(a,v)$ of Theorem 5.2, with its sign chosen so that $v^Tf_0\gt 0$. Write $D_0(\phi)=v^Tf(\phi)$ and $W(\phi)=a^Tf(\phi)$. For every continuous center trajectory and every continuously differentiable periodic test function $\psi$,


$$
\int_0^{2\pi}\psi D_0p_\varphi\,d\phi
=\int_0^{2\pi}\psi v^TJ_\varphi\,d\phi
+\frac1s\int_0^{2\pi}\psi' W\,d\phi. \tag{5.5}
$$


In particular, suppose $D_0\ge d_0\gt 0$ on a complete rotation and $p_\varphi(\phi)=\theta_1\cos\phi+\theta_2\sin\phi$. Define $h(\phi)=(\cos\phi,\sin\phi)^T$ and


$$
G=\int_0^{2\pi}D_0hh^T\,d\phi,\qquad
r=\int_0^{2\pi}h\,v^TJ_\varphi\,d\phi
+\frac1s\int_0^{2\pi}h' W\,d\phi.
$$


Then $G\theta=r$, $\lambda_{\min}(G)\ge\pi d_0$, and $\theta=G^{-1}r$. Neither integral differentiates observed data.

For continuous perturbed data $\widetilde f,\widetilde J_\varphi$, assume


$$
\max_a\|\widetilde f_a-f_a\|_\infty\le\epsilon_f,\qquad
\max_a\|\widetilde J_{a,\varphi}-J_{a,\varphi}\|_\infty\le\epsilon_J.
$$


Construct $\widetilde G,\widetilde r$ from those data by the same integrals and let $\nu=\|v\|_1$, $\alpha=\|a\|_1$. If $\nu\epsilon_f\lt d_0/2$, then $\widetilde G$ is invertible and


$$
\|\widetilde G^{-1}\widetilde r-\theta\|_2
\le\frac{\nu\epsilon_J+\alpha\epsilon_f/s+\nu\epsilon_f\|\theta\|_2}
{d_0/2-\nu\epsilon_f}. \tag{5.6}
$$


**Proof.** Multiply $D_0p_\varphi=v^TJ_\varphi-W'/s$ by $\psi$ and integrate by parts. The boundary term vanishes because $W$ and $\psi$ are periodic. The derivative of $W$ exists by the cancellation established in Theorem 5.2, even for merely continuous surface maps. This proves (5.5). Substituting the two entries of $h$ gives $G\theta=r$. For any $u\in\mathbb R^2$,


$$
u^TGu\ge d_0\int_0^{2\pi}(u^Th)^2\,d\phi=\pi d_0\|u\|_2^2.
$$


Since $\|h\|_2=\|h'\|_2=1$, the data errors give


$$
\|\widetilde G-G\|_{\mathrm{op}}\le2\pi\nu\epsilon_f,
$$


$$
\|\widetilde r-r\|_2\le2\pi(\nu\epsilon_J+\alpha\epsilon_f/s).
$$


The smallest eigenvalue of $\widetilde G$ is at least $\pi d_0-2\pi\nu\epsilon_f\gt 0$. Finally,


$$
\widetilde G^{-1}\widetilde r-\theta
=\widetilde G^{-1}\bigl[(\widetilde r-r)-(\widetilde G-G)\theta\bigr],
$$


which yields (5.6). $\square$

The bound concerns the continuous integrals as defined. Finite sampling requires a separate quadrature-error allowance; the theorem does not supply one for arbitrary continuous errors. It also assumes an exactly fundamental center component. The more general weak identity (5.5) remains valid for other continuous center trajectories. The factors $1/s$ and $1/d_0$ display the expected losses near a pole or a vanishing recovery denominator. No assertion of optimal statistical efficiency is made.


# 6. Exact examples and the role of coverage constraints

## 6.1 Two known linear limb laws for one common map

Let $d=q=1$, $T=1$, $\beta=1$, and let two distinct $u_1,u_2\in[0,1]$ give column vectors $P_a=1-u_a$, $Q_a=u_a$. The columns $P,Q$ are independent. Since $f_0=\pi P+(2\pi/3)Q$, the meridional criterion is satisfied. If $Px+Qy=0$, independence forces $x=y=0$, so the possible lower block of $E$ under zero upper block is only $\operatorname{span}Q$. It does not contain $f_0$. Exactly the meridional fundamental remains hidden at a nonpolar view.

This is a single common amplitude map model. It should not be substituted for independent color-dependent spot and facular maps. The next example shows why extra components matter.

## 6.2 Three bands, two independent components

Take


$$
P=\begin{pmatrix}1&1\\1&2\\2&1\end{pmatrix},\qquad
Q=\begin{pmatrix}1&3\\2&1\\1&1\end{pmatrix},\qquad \beta=(1/2,1/2)^T. \tag{6.1}
$$


First let $T=I_2$. Then $E$ is square and


$$
\det E=-49/18,
$$


$$
f_0/\pi=(7/3,5/2,13/6)^T.
$$


Thus $g_0$ is in the image of $E$: all sufficiently small fundamental sky trajectories can be hidden in the three bands. One exact solution of


$$
E(u_1,u_2,u_3)^T=(0,f_0/\pi)^T
$$


is


$$
u_1=(0,-1)^T,\qquad u_2=(1,0)^T,\qquad u_3=(5/2,1)^T. \tag{6.2}
$$


These coefficients, Lemma 3.2, and its positivity bound provide a physical construction. Appendix B gives one full rational-polynomial realization, with a global positivity bound and direct hemisphere integration. They describe independent positive template amplitudes, not fixed total area fractions.

## 6.3 Identical spectra with fixed total coverage

Keep (6.1) and $\beta$, but impose $T=(1,-1)^T$. Now $B_1+B_2=1$ pointwise. The effective columns are


$$
A=(0,-1,1)^T,\qquad C=(-2,1,0)^T.
$$


The determinant and a left-null witness are


$$
\det[A\ C\ f_0/\pi]=-35/3,\qquad \ell=(1,2,2)^T,
$$


$$
\ell^TA=\ell^TC=0,\qquad \ell^Tf_0=35\pi/3.
$$


Both center coordinates are therefore recovered exactly by


$$
p(\phi)=\frac{3}{35\pi}\bigl(J_1(\phi)+2J_2(\phi)+2J_3(\phi)\bigr). \tag{6.3}
$$


This is not a change of observational noise or band count. The same nonnegative spectra admit complete fundamental ambiguity when the component amplitudes vary independently and complete recovery when their sum is fixed. The constraint changes the set of physical nuisance maps.

## 6.4 A four-band sufficient condition, not a universal minimum

For independent components, if $[P\ Q]$ has full column rank $2d$, constant total flux implies $u_1=u_2=0$. The transverse null image is then contained in $\operatorname{im}Q$. Since $P\beta$ is not in that image, $g_0\notin\operatorname{im}E$. The transverse coordinate has a recovery certificate, while the meridional direction remains hidden because $f_0\in\operatorname{im}[P\ Q]$.

For the two-component example, append the row $(1,1)$ to $P$ and $(2,4)$ to $Q$. Then $\det[P\ Q]=7$, so the condition holds. This is a verified sufficient example. It is not a claim that four bands are necessary for every response pair, nor that a chosen real instrument supplies those coefficients.

# 7. Polar views

## Theorem 7.1. Exact polar alternative

At either pole, a static surface has constant flux in every band and its intrinsic centroid rotates as a circle with the stellar spin. Around the same baseline, a nonzero sufficiently small common co-rotating circle is hidden if and only if $f_0\in\operatorname{im}D$. If $f_0\notin\operatorname{im}D$, Theorem 5.1 recovers both coordinates for arbitrary center trajectories. Noncircular fundamental trajectories cannot be hidden by a static surface at a pole.

**Proof.** Rotation about the line of sight preserves each radial kernel and simply rotates the sky first moment. Hence all band fluxes are constant and each band moment has a single circular polarization. Differences of such moments have the same polarization, proving the circular restriction. At the north pole, the two azimuthal-order-one maps $H_1,H_3$ give scalar circular amplitudes


$$
\begin{pmatrix}Y_1\\Y_2\end{pmatrix}
=\pi\begin{pmatrix}1/4&1/4\\2/15&8/35\end{pmatrix}
\begin{pmatrix}z_1\\z_3\end{pmatrix},\qquad
\det=\pi^2/42. \tag{7.1}
$$


They have zero flux perturbation and independently prescribe both intrinsic circular moments of each free map. Consequently any desired common circle is realizable exactly when its band-amplitude vector $f_0$ belongs to $\operatorname{im}[A\ C]$. Positivity and pointwise constraints are preserved by the same finite-polynomial bound as before. At the south pole, reflection reverses the polarization in an oriented local sky frame and the same invertibility argument applies. Algebraic recovery was already independent of inclination. $\square$

The limit $s\to0$ in the nonpolar formulas is not a substitute for this argument. The rank of the five-moment map changes at the pole.

# 8. Generic band counts with fixed total coverage

## Theorem 8.1. A three-range band-count law

Fix $q\ge1$, $d=q+1$, and $\beta\gt 0$ with $\mathbf1^T\beta=1$. Let the first $q$ rows of $T$ form $I_q$ and its last row be $-\mathbf1_q^T$. Let all entries of $P,Q$ vary freely over the strictly positive orthant. For each fixed $b,q,\beta$, outside a proper real algebraic subset of this coefficient space, every nonpolar view has the following classification:

| Number of bands | Generic information at the rotation frequency |
|---|---|
| $1\le b\le\lfloor3q/2\rfloor$ | Both sky coordinates can be hidden by positive coverage-preserving maps. |
| $\lfloor3q/2\rfloor\lt b\le2q$ | Only the coordinate parallel to projected spin can be hidden; the transverse coordinate is recoverable near the baseline. |
| $b\ge2q+1$ | Both coordinates are recovered by the algebraic formula (5.1). |

The complement of the exceptional set is open and dense within the strictly positive parameter orthant. Hiding has the exact local meaning of Section 2.3; the high-band recovery formula is global over admissible maps. Genericity does not bound the positivity radius or the conditioning of recovery.

**Proof.** Write $w=f_0/\pi$. We prove that the relevant rank conditions have strictly positive physical witnesses and then exclude the zeros of appropriate minors. The argument is constructive; dimension counting by itself would not suffice.

First, the rank of $E$ equals that of


$$
S(A,C)=\begin{pmatrix}A&C&0\\0&A&C\end{pmatrix},
$$


because


$$
\operatorname{diag}(I_b,2I_b)E\operatorname{diag}(I_q,I_q,3I_q/2)=S(A,C). \tag{8.1}
$$


We show that $D$ and $E$ simultaneously attain the bounds $\min(b,2q)$ and $\min(2b,3q)$. Use three pairs of small blocks:


$$
A_S=C_S=(1),
$$


$$
A_1=\begin{pmatrix}1\\0\end{pmatrix},\qquad C_1=\begin{pmatrix}0\\1\end{pmatrix},
$$


$$
A_2=\begin{pmatrix}1&0\\0&1\\0&0\end{pmatrix},\qquad
C_2=\begin{pmatrix}0&0\\1&0\\0&1\end{pmatrix}. \tag{8.2}
$$


Their respective values of $(b,q)$ are $(1,1)$, $(2,1)$, and $(3,2)$. The corresponding $S$ matrices have ranks $2$, $3$, and $6$. For the last block, its action is


$$
(x_1,x_2,y_1,y_2,z_1,z_2)\mapsto
(x_1,x_2+y_1,y_2,y_1,y_2+z_1,z_2),
$$


whose kernel is zero. Each block's $D$ has full row rank. Rectangular block diagonal pairs produce direct sums of these maps after row and column permutations, so ranks add.

For $q=2k$, use $k$ copies of the last block, with $3k$ bands. For $q=2k+1$, use $k$ last blocks and the scalar block for $3k+1$ bands. Both constructions give full row rank $2b$ for $S$ at $b=\lfloor3q/2\rfloor$ and full row rank for $D$. Deleting any band means deleting its top and bottom rows in $S$; independence is retained. This gives the two maximal ranks at every smaller $b$.

For the high-band construction, even $q$ uses the same square collection. Odd $q=2k+1$ uses $k$ last blocks and the $(2,1)$ block, with $b=3k+2=\lceil3q/2\rceil$. Now $S$ has full column rank $3q$ and $D$ still has full row rank. Append a coordinate row outside the current row space of $D$ until its rank is $2q$, splitting that row between $A$ and $C$. Such a coordinate row exists whenever the row space is proper. Appending rows does not reduce the full column rank of $S$. Further bands may have zero rows in $A,C$. This proves simultaneous maximal ranks for every size. All these effective-matrix witnesses have zero-one entries.

Next the physical baseline can vary independently. Put $\gamma=(\beta_1,\ldots,\beta_q)^T$ and write the last columns of $P,Q$ as $t,u$. Prescribing the effective differences gives


$$
P=[t+A_1,\ldots,t+A_q,t],\qquad Q=[u+C_1,\ldots,u+C_q,u],
$$


$$
w=t+2u/3+A\gamma+(2/3)C\gamma. \tag{8.3}
$$


For any fixed $A,C$, choose $u$ and then $t$ coordinatewise large enough that all physical coefficients are strictly positive. Varying $t$ through an open upper orthant makes the attainable $w$ contain an open upper orthant. Hence attainable baselines cannot all belong to any prescribed proper linear subspace. This verifies physical admissibility of the rank witnesses and of the augmented-rank witnesses used next.

Let $K=\{v\in\mathbb R^b:(0,v)\in\operatorname{im}E\}$. The projection of $\operatorname{im}E$ to its top $b$ coordinates has image $\operatorname{im}D$ and kernel $\{0\}\oplus K$. Rank-nullity therefore gives


$$
\dim K=\operatorname{rank}E-\operatorname{rank}D. \tag{8.4}
$$


In the middle range, maximal ranks imply $\dim K=3q-b\lt b$. Equation (8.3) supplies strictly positive spectra with $w\notin K$, equivalently


$$
\operatorname{rank}[E\ (0,w)^T]=3q+1.
$$


In the high range, $\dim\operatorname{im}D=2q\lt b$, and (8.3) supplies strictly positive spectra with


$$
\operatorname{rank}[D\ w]=2q+1.
$$


For completeness, these generic claims can be encoded by a single nonzero polynomial. Let $\mathcal R_r(M)$ be the sum of the squares of all $r\times r$ minors of $M$. Multiply $\mathcal R_{\min(b,2q)}(D)$ and $\mathcal R_{\min(2b,3q)}(E)$, including the corresponding augmented-rank factor in the middle or high range. Each factor is a nonzero polynomial in the entries of $P,Q$, with the fixed real coefficients $\beta$. The constructions above prove this without assuming arbitrary independent baseline fluxes. Their product $\Delta$ is nonzero. Set $\Sigma=\{\Delta=0\}$. A nonzero real polynomial cannot vanish on an open set, so its complement is open and dense in the positive orthant.

Outside $\Sigma$, the low range has $E$ surjective, the middle range has $D$ surjective but $(0,w)\notin\operatorname{im}E$, and the high range has $w\notin\operatorname{im}D$. Theorem 4.1 and Theorems 5.1–5.2 give exactly the three rows, including strictly positive coverage-preserving realizations. $\square$

The block Sylvester rank argument is an elementary special case of established generic-rank theory [7]. The contribution here is its connection, through the positive surface realization theorem, to a physical ambiguity and recovery classification. For example, $q=1$ has transitions at $b=1,2,3$; $q=2$ has transitions at $b=3,4,5$. A repeated or otherwise constrained set of real passbands can lie in the exceptional set. The theorem does not assert that increasing filter count alone guarantees generic coefficients. At a pole the separate circular criterion applies: generically a co-rotating circle can be hidden for $b\le2q$, and both coordinates are algebraically recoverable for $b\ge2q+1$.


# 9. Scope, reproducibility, and remaining questions

The results give a complete local fundamental classification for finite known spectral templates with linear limb laws and known affine map constraints. They hold at every nonpolar inclination, including the equator, and have a separate exact polar statement. The sufficient surfaces are positive finite polynomials. The main range criteria are not inferred from numerical grids.

They do not cover unknown spectra, arbitrary nonlinear limb laws, differential rotation, evolving activity, an unknown spin direction, occultation, radial velocity, resolved line profiles, or the finite-amplitude optimum under a prescribed spot model. A static surface produces rotation-periodic observables; an exact all-time statement at the rotation frequency is distinct from finite-cadence or finite-window aliasing. The construction does not estimate how often adverse surfaces occur. Likewise, the example matrices are exact nonnegative response laws, not calibrated passbands for a particular mission.

The finite arithmetic certificates recompute the coefficient table, both maximal minors, the Bezout identity, the polar determinant, and the spectral examples. A separate exact monomial integrator verifies the full positive three-band counterexample. Further checks construct positive witnesses across a finite range of band and component counts and verify the weak integral system. Such diagnostics support implementation; the all-inclination and all-size claims rest on the analytic identities and proofs above. No theorem has been checked by a proof-assistant kernel in this manuscript version.

The weak recovery bound and generic band-count law answer two quantitative structural questions within the admitted model. The remaining questions include finite-cadence error bounds, spectra constrained by radiative transfer, parameter uncertainty, and the largest ambiguity amplitude under a prescribed contrast or spot-geometry budget. These require further assumptions or analysis.

# Appendix A. Finite integration certificate

For nonnegative integers $p,q,r$, integration on the observer hemisphere gives


$$
\int_{z\ge0,\,x^2+y^2+z^2=1}x^{2p}y^{2q}z^r\,d\Omega
=\frac{\Gamma(p+1/2)\Gamma(q+1/2)\Gamma((r+1)/2)}{\Gamma(p+q+(r+3)/2)}. \tag{A.1}
$$


Any monomial odd in $x$ or $y$ has integral zero. To prove (A.1), write $x=\sqrt{1-z^2}\cos\alpha$, $y=\sqrt{1-z^2}\sin\alpha$, $0\le z\le1$, $0\le\alpha\lt 2\pi$, and $d\Omega=d\alpha\,dz$. The angular integral is $2\,\mathrm B(p+1/2,q+1/2)$ and the $z$ integral is $\mathrm B((r+1)/2,p+q+1)/2$; their product is (A.1). Half-integer gamma values reduce every required entry to a rational multiple of $\pi$.

The six Legendre polynomials used in the proof are


$$
P_1(t)=t,\quad P_2(t)=(3t^2-1)/2,\quad P_3(t)=(5t^3-3t)/2,
$$


$$
P_4(t)=(35t^4-30t^2+3)/8,
$$


$$
P_5(t)=(63t^5-70t^3+15t)/8,
$$


$$
P_6(t)=(231t^6-315t^4+105t^2-5)/16.
$$


For example, $H_1=cx+sz+i y$ in observer coordinates. Formula (A.1) immediately gives $X_1=(2\pi/3)s$, $X_2=(\pi/2)s$, $X_3=(2\pi/5)s$, $Y_{1,\theta}=\pi c/4$, and $Y_{2,\theta}=2\pi c/15$, exactly the first column of the scaled matrix in Lemma 3.2. The other five columns are obtained by the same finite substitution of the displayed polynomials. Their coefficients, minors, and the identity (3.5) are explicit polynomial equalities, so they can be verified without floating-point approximation.

# Appendix B. A strictly positive three-band circular counterexample

Use the independent-component response matrices (6.1), $T=I_2$, $c=3/5$, $s=4/5$, and $\varepsilon=1/65536$. Define


$$
B_j(n)=\frac12+\varepsilon n_x g_j(n_z),
$$


where


$$
\begin{aligned}
g_1(z)={}&\frac{38355751875}{6489472}z^4
-\frac{5513790625}{1216776}z^3
-\frac{2204120625}{1179904}z^2\\
&+\frac{1910172625}{1622368}z
+\frac{82255725}{1622368},
\end{aligned}
$$



$$
\begin{aligned}
g_2(z)={}&\frac{7266590625}{1622368}z^4
-\frac{982730875}{304194}z^3
-\frac{447055875}{294976}z^2\\
&+\frac{340076875}{405592}z
+\frac{4955625}{101398}.
\end{aligned}
$$


The sums of absolute coefficients are $527130072275/38936832$ and $98437360625/9734208$, respectively. Since $|n_x|,|n_z|\le1$, the entire sphere obeys


$$
B_1(n)\ge\frac{748752038701}{2551764221952}\gt \frac14,
\qquad B_2(n)\ge\frac{220533167119}{637941055488}\gt \frac14.
$$


To check the complete observations, substitute $n=(s\mu+cu,v,c\mu-su)$ with $\mu\ge0$ into these polynomials and the moment integrands. Apply (A.1) term by term. The complex fundamental amplitudes of the perturbation maps $n_xg_j(n_z)$ are


$$
\widehat x_1/\pi=(0,-4/5)^T,\quad
\widehat x_2/\pi=(4/5,0)^T,\quad
\widehat x_3/\pi=(2,4/5)^T.
$$


The same finite integration gives the meridional moments satisfying


$$
P\widehat y_{1,\theta}+Q\widehat y_{2,\theta}=f_0.
$$


Equation (3.2), or direct integration of the transverse moment, gives


$$
P\widehat y_{1,\varphi}+Q\widehat y_{2,\varphi}=i f_0.
$$


The upper block condition in (6.2) gives $P\widehat x_1+Q\widehat x_2=0$. Each perturbation has only the fundamental. It follows for every real phase that all three complete fluxes equal $f_0$, and all three exact centroids equal


$$
z_a(\phi)=\varepsilon(\cos\phi\,e_\theta+\sin\phi\,e_\varphi).
$$


Thus the entire simultaneous data agree with those of a uniform star whose center follows that circle. The polynomials have degree five in Cartesian coordinates, within the general degree-six bound. The coefficient-sum estimate proves positivity without a sampled grid. These maps have independent component amplitudes; imposing $B_1+B_2=1$ would change the model and invalidates this particular counterexample.

# References

1. J. S. Taaki, L. Corrales, and A. O. Hero III. Using Astrometry to Break Degeneracies in Stellar Surface Mapping. *The Astrophysical Journal* **1003**, 226 (2026). DOI: [10.3847/1538-4357/ae66f7](https://doi.org/10.3847/1538-4357/ae66f7). Author version: arXiv:2601.11737v2.
2. C. Deagan and B. T. Montet. Inferring hemispheric asymmetries of stellar active regions through the information content of astrometric signals. *Monthly Notices of the Royal Astronomical Society* **548**(2), stag675 (2026). DOI: [10.1093/mnras/stag675](https://doi.org/10.1093/mnras/stag675). Author version: arXiv:2601.11707v2.
3. A. Kaplan-Lipkin and collaborators. Multiwavelength Mitigation of Stellar Activity in Astrometric Planet Detection. *The Astronomical Journal* **163**, 205 (2022). DOI: [10.3847/1538-3881/ac56e0](https://doi.org/10.3847/1538-3881/ac56e0). Author version: arXiv:2112.06383v2.
4. R. Luger and collaborators. Mapping stellar surfaces I: Degeneracies in the rotational light curve problem. *The Astronomical Journal* **162**, 123 (2021). DOI: [10.3847/1538-3881/abfdb8](https://doi.org/10.3847/1538-3881/abfdb8). Author version: arXiv:2102.00007v2.
5. S. Aigrain, F. Pont, and S. Zucker. A simple method to estimate radial velocity variations due to stellar activity using photometry. *Monthly Notices of the Royal Astronomical Society* **419**, 3147-3158 (2012). DOI: [10.1111/j.1365-2966.2011.19960.x](https://doi.org/10.1111/j.1365-2966.2011.19960.x). Its corrected geometric formula is in DOI: [10.1093/mnras/stad1737](https://doi.org/10.1093/mnras/stad1737) (2023).
6. U. Eriksson and L. Lindegren. Limits of ultra-high-precision optical astrometry: Stellar surface structures. *Astronomy & Astrophysics* **476**, 1389-1400 (2007). DOI: [10.1051/0004-6361:20078031](https://doi.org/10.1051/0004-6361:20078031).

7. P. Van Dooren and F. M. Dopico. Robustness and perturbations of minimal bases. *Linear Algebra and its Applications* **542**, 246–281 (2018). DOI: [10.1016/j.laa.2017.05.011](https://doi.org/10.1016/j.laa.2017.05.011).

8. D. A. Messenger and D. M. Bortz. Weak SINDy: Galerkin-Based Data-Driven Model Selection. *Multiscale Modeling & Simulation* **19**(3), 1474–1497 (2021). DOI: [10.1137/20M1343166](https://doi.org/10.1137/20M1343166). Author version: arXiv:2005.04339v3.
