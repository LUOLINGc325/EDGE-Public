# Positive-sky polarization ambiguity in finite pulsar timing arrays

## Abstract

We study the Earth-term covariance of a finite pulsar timing array when the angular intensity of a tensor gravitational-wave background is unknown. For every array and every prescribed integer m >= 2, we characterize exactly the covariance changes obtainable by changing only sky harmonics above degree m. After identical directions are identified, let N be the number of distinct directions. Harmonics of degrees m+1 through N+m already control every non-antipodal pair correlation independently; diagonal and antipodal entries remain fixed. The proof isolates pair denominators on the complex algebraic sphere and then turns polynomial degree into an exact finite-dimensional surjectivity certificate. Consequently, every sufficiently small normalized isotropic tensor-breathing mixture has exactly the same full array covariance as a smooth strictly positive pure tensor sky with all angular moments through degree m unchanged. The amplitude interval depends on the array and m. With a common temporal spectrum and zero-mean Gaussian models, the ambiguity extends to all finite observation laws. The result concerns exact identifiability in the stated angular model, not the sensitivity of a particular experiment.

A constructive Gram certificate and a necessary upper bound on the mixing coefficient complement the local theorem. The explicit certificate uses only rational arithmetic apart from a common logarithmic factor; the upper bound follows from positivity and prescribed quadratic moments.

## 1. Question, scope, and relation to previous work

Pulsar timing measures correlations between responses along finitely many lines of sight. Different gravitational-wave polarizations have different directional responses, but angular intensity is another unknown entering the same covariance. We ask a precise inverse question: after every low angular multipole through an arbitrary fixed order has been specified, can the remaining angular intensity of an ordinary tensor background exactly imitate a transverse-scalar contribution?

The directional response formula, the isotropic tensor and breathing overlap functions, and the low-degree character of the breathing response are established results [1,2]. Pair-response dual maps and the finite-dimensional observable sky space are also established [3,4]. Recent work reports generic pair rank, linear angular-cutoff scaling, and approximate harmonic representations of observable maps [5,6]. We do not claim these as new. Small-scale leakage has also been analyzed as an inverse reconstruction bias [7], and general polarized forward correlations including finite-distance effects have been developed [8]. Neither a truncated estimator's leakage nor a more general forward formula alone supplies the positive inverse-model identity proved here.

Our contribution is the simultaneous set of quantifiers in Theorem 3.3 and Theorem 4.1: every finite array geometry, every fixed finite low-multipole exclusion, an explicit finite upper angular degree, and a strictly positive sky realizing the full tensor-breathing covariance equality. The geometry classification includes repeated and antipodal directions. The elementary dimension lower bound only confirms the order of our sufficient cutoff; it does not identify the exact smallest cutoff.

For orientation, Section 2 fixes the response convention, Section 3 proves the rank theorem, and Section 4 turns that theorem into positive skies. Section 5 states the statistical model required for equal observation laws. Sections 6 and 7 provide a computable example and a necessary amplitude ceiling.

The problem is researcher-formulated from the finite-array and angular-model limitations in [1,3,4,6]. It is not presented as a verbatim conjecture from those sources. Our literature comparison is limited to the sources and versions identified in the accompanying source record. No global priority claim or external peer-review claim is made.

We fix the Earth-term model. In particular, we do not retain coherent pulsar propagation phases depending on frequency and distance. The optional diagonal-only incoherent pulsar correction is addressed separately in Section 5. The mixture coefficient below refers to our explicitly normalized covariance kernels; a physical energy-density fraction requires a separate polarization normalization.

## 2. Response kernels and elementary identities

### Definition 2.1. Array, measure, and polynomial spaces

Let p_1,...,p_N be distinct real unit vectors in R^3, with N >= 1. Repeated directions in an original finite list are merged at this stage and restored by repeating rows and columns at the end. Let sigma be uniform probability measure on the real unit sphere S^2.

For u in S^2, put


$$
\mu_a=p_a\cdot u,\qquad d_a=1+\mu_a,\qquad c_{ab}=p_a\cdot p_b.
$$


The tensor and breathing kernels are, almost everywhere,


$$
K^T_{ab}(u)=
 \frac{2(c_{ab}-\mu_a\mu_b)^2-(1-\mu_a^2)(1-\mu_b^2)}
 {4(1+\mu_a)(1+\mu_b)},\qquad
 K^B_{ab}(u)=\frac{(1-\mu_a)(1-\mu_b)}4.                 \tag{2.1}
$$


Values at the finitely many denominator zeros may be chosen arbitrarily. Integrals and L2 classes are independent of these choices. For a nonnegative integrable sky intensity w, its Earth-term tensor covariance is


$$
C^T(w)_{ab}=\int_{S^2}w(u)K^T_{ab}(u)\,d\sigma(u).    \tag{2.2}
$$


Write P_L for the restrictions to S^2 of real polynomials in three variables of degree at most L. The usual harmonic decomposition gives


$$
P_L=\bigoplus_{\ell=0}^{L}{\cal Y}_{\ell},\qquad
 \dim P_L=(L+1)^2.
$$


For L >= m, define H_{m,L}=P_L intersect P_m^\perp, with orthogonality in L2(sigma). Thus h in H_{m,L} changes none of the angular moments through degree m. Throughout the main results m is an integer at least two. Let


$$
E=\{\{a,b\}:a< b,\ p_a\ne-p_b\}.
$$


### Lemma 2.2. Boundedness, covariance positivity, and exceptional pairs

The tensor kernels have bounded measurable representatives with absolute value at most one. Both K^T(u) and K^B(u) are positive semidefinite almost everywhere. Moreover,


$$
K^T_{aa}=K^B_{aa}=(1-\mu_a)^2/4,                       \tag{2.3}
$$

and if p_b=-p_a, then

$$
K^T_{ab}=K^B_{ab}=(1-\mu_a^2)/4.                       \tag{2.4}
$$


**Proof.** Choose an orthonormal frame (e_1,e_2,u). The transverse tensor polarization tensors are e_1e_1^T-e_2e_2^T and e_1e_2^T+e_2e_1^T. Contracting them with p_ap_a^T/[2(1+mu_a)] gives two real responses F_a^+,F_a^cross. Their Gram matrix is exactly (2.1); expanding the two contractions gives its numerator. The squared response length is (1-mu_a)^2/4 <= 1. Cauchy-Schwarz proves the bound and the Gram representation proves positivity. The breathing matrix is the outer product of the vector (1-mu_a)/2. Substitution gives (2.3) and (2.4). All assertions are needed only away from finitely many points. QED.

### Lemma 2.3. Pointwise deficit and isotropic integrals

For a non-antipodal distinct pair,


$$
J_{ab}:=K^B_{ab}-K^T_{ab}
 =\frac{((p_a\times p_b)\cdot u)^2}{2d_ad_b}\ge0
 \quad\hbox{almost everywhere}.                        \tag{2.5}
$$


Let A=C^T(1) and B_ab=integral K^B_ab. Both diagonals are 1/3. For a distinct pair, put x=(1-c_ab)/2 in (0,1]. Then


$$
B_{ab}=\frac13-\frac{x}{6},\qquad
 A_{ab}=\frac13-\frac{x}{6}+x\log x,\qquad
 b_{ab}:=B_{ab}-A_{ab}=-x\log x,                        \tag{2.6}
$$

with b_ab=0 at x=1. The same difference is zero for identical directions.

**Proof.** Expanding the Gram determinant of p_a,p_b,u gives


$$
((p_a\times p_b)\cdot u)^2
 =(1-\mu_a^2)(1-\mu_b^2)-(c_{ab}-\mu_a\mu_b)^2.
$$


Subtraction in (2.1) proves (2.5). Uniform sphere first moments are zero and second moments are delta_ij/3, giving B_ab=(1+c_ab/3)/4 and the diagonal value.

For completeness, the familiar logarithm in (2.6) can be evaluated directly from (2.5). Rotate p_a to the north pole and put t=mu_a, c=c_ab, s=sqrt(1-c^2). Then mu_b=ct+s sqrt(1-t^2) cos(phi), and the triple product is s sqrt(1-t^2) sin(phi). Set U=1+ct, V=s sqrt(1-t^2). For U>|V|,


$$
\frac1{2\pi}\int_0^{2\pi}
 \frac{V^2\sin^2\phi}{U+V\cos\phi}\,d\phi
 =U-\sqrt{U^2-V^2}.
$$


Indeed V^2 sin^2(phi)=(U+V cos(phi))(U-V cos(phi))-(U^2-V^2); the remaining reciprocal integral equals 1/sqrt(U^2-V^2), obtained by the substitution tan(phi/2). Degenerate t values have measure zero and the bounded kernel permits their omission. Since U^2-V^2=(t+c)^2,


$$
\int J_{ab}\,d\sigma
 =\frac14\int_{-1}^{1}\frac{1+ct-|t+c|}{1+t}\,dt
 =\frac{1-c}{2}\log\frac{2}{1-c}=-x\log x.
$$


For the middle equality, split at t=-c. The first part has constant integrand 1+c; the second is (1-c)(1-t)/(1+t). The polynomial terms cancel. Antipodal and coincident cases follow from Lemma 2.2, without division by s. QED.

These established overlap values [1,2] are included to fix conventions and make Example 6.2 reproducible; the main interpolation proof can equivalently define b by the integrals.

## 3. Exact rank above any fixed low-multipole cutoff

### Lemma 3.1. Real-sphere identities extend to the complex algebraic sphere

If a real polynomial Q in three variables vanishes on the real unit sphere, then it vanishes at every z in C^3 with z dot z=1, where the dot product is bilinear, not Hermitian.

**Proof.** Divide Q, viewed as a polynomial in its third variable, by the monic polynomial z_3^2+z_1^2+z_2^2-1. The remainder is A(z_1,z_2)z_3+B(z_1,z_2). At every real point (z_1,z_2) in the open unit disk, evaluation at the two real values z_3=plus or minus sqrt(1-z_1^2-z_2^2) gives A=B=0. A polynomial in two variables that vanishes on an open disk is identically zero: fix one variable on an interval, use the univariate root bound, and then repeat for the coefficients. Thus the remainder is zero. Evaluation of the resulting divisibility identity proves the assertion. QED.

### Lemma 3.2. Independence modulo every finite polynomial space

For every finite degree r, if q in P_r and real coefficients t_ab satisfy


$$
\sum_{\{a,b\}\in E}t_{ab}K^T_{ab}+q=0
 \quad \sigma\hbox{-almost everywhere},
                                                               \tag{3.1}
$$

then all t_ab are zero and q is zero on the sphere.

**Proof.** Put D(u)=product_{j=1}^N d_j(u), and let


$$
n_{ab}=\tfrac14[2(c_{ab}-\mu_a\mu_b)^2
                   -(1-\mu_a^2)(1-\mu_b^2)].
$$


Multiplying (3.1) by D gives the polynomial identity


$$
Q=\sum_{\{a,b\}\in E}t_{ab}n_{ab}
             \prod_{j\ne a,b}d_j+qD=0.                 \tag{3.2}
$$


Choose any polynomial representative of q. The identity first holds almost everywhere on the real sphere. A continuous function nonzero at a sphere point is nonzero on an open spherical patch of positive measure, so Q vanishes everywhere there. Lemma 3.1 extends (3.2) to z dot z=1.

Fix a pair in E, set c=p_a dot p_b in (-1,1), and define


$$
x_0=-\frac{p_a+p_b}{1+c},\quad
 n=\frac{p_a\times p_b}{\sqrt{1-c^2}},\quad
 y_0=\sqrt{\frac{1-c}{1+c}}n,\quad z=x_0+i y_0.          \tag{3.3}
$$


Direct calculation gives z dot z=1 and d_a(z)=d_b(z)=0. If a real unit vector r also satisfies 1+r dot z=0, then r dot y_0=0 and r dot (p_a+p_b)=1+c. It lies in the plane spanned by p_a,p_b. In this plane the specified line intersects the unit circle in exactly the two points p_a,p_b: resolving along the normalized sum and difference vectors fixes the sum coordinate and leaves the two opposite difference coordinates. Hence every d_j(z) with j different from a,b is nonzero.

At z, n_ab(z)=(1-c)^2/2, which is nonzero. In (3.2), every other pair term still contains at least one of d_a,d_b, and the qD term contains both. Thus evaluation isolates t_ab n_ab(z) product_{j!=a,b} d_j(z)=0, giving t_ab=0. Repeat for every pair. Equation (3.1) gives q=0. This evaluates the multiplied polynomial, never the singular rational kernel. QED.

### Theorem 3.3. All-geometry finite-band interpolation

For every array of N distinct directions and every integer m >= 2, the real linear map


$$
{\cal A}:H_{m,N+m}\longrightarrow {\mathbb R}^{E},
 \qquad ({\cal A}h)_{ab}=\int hK^T_{ab}\,d\sigma,        \tag{3.4}
$$

is onto. On the full symmetric covariance matrix, its image is exactly the subspace with arbitrary non-antipodal off-diagonal entries and zero diagonal and antipodal entries. In particular, its rank is |E|.

**Proof.** Suppose t annihilates the image of (3.4), and put f=sum_E t_ab K^T_ab. Since f is bounded, it belongs to L2. Let q be its orthogonal projection onto P_m and g=f-q. The annihilator assumption says g is orthogonal to H_{m,N+m}; the projection says it is orthogonal to P_m. Therefore g is orthogonal to P_{N+m}.

The function Dg agrees almost everywhere with a polynomial of degree at most max(N+2,N+m)=N+m. The first term has degree at most four plus N-2, and the second has degree at most N+m. Consequently,


$$
0=\langle g,Dg\rangle=\int Dg^2\,d\sigma.              \tag{3.5}
$$


All d_j are nonnegative on the real sphere, and D is positive outside the finitely many points -p_j. The nonnegative integrand has zero integral, so g=0 almost everywhere. Lemma 3.2 applied to f-q now gives t=0. A finite-dimensional proper image has a nonzero annihilator, so the image is all R^E. Lemma 2.2 shows the other matrix entries vanish because their kernels belong to P_2, contained in P_m. QED.

### Corollary 3.4. Necessary angular dimension

Any cutoff L giving onto interpolation after fixing P_m must satisfy


$$
(L+1)^2-(m+1)^2\ge |E|.                               \tag{3.6}
$$


For distinct directions there are at most floor(N/2) antipodal pairs. Thus |E|=N^2/2+O(N), and for fixed m the required cutoff is at least of order N. The sufficient cutoff N+m has the same order. The rank and counting scale in generic arrays have predecessors [3,5]; our assertion adds exact finite sufficiency after arbitrary low-mode exclusion and the complete exceptional-pair classification. No exact optimum cutoff constant is claimed.

**Proof.** The rank of a linear map is at most the dimension of its domain. Antipodal pairing is a matching because all directions are distinct. QED.

## 4. Strictly positive tensor skies with mixed-polarization covariance

### Theorem 4.1. Exact local ambiguity while all low moments are fixed

For every finite array and every integer m >= 2 there exist epsilon_0>0 and a real h in H_{m,N+m} such that, for all 0 <= epsilon <= epsilon_0,


$$
w_\epsilon=1+\epsilon h\ge\tfrac12,\qquad
 \int w_\epsilon q\,d\sigma=\int q\,d\sigma
 \quad(q\in P_m),                                     \tag{4.1}
$$

and


$$
C^T(w_\epsilon)=(1-\epsilon)A+\epsilon B.              \tag{4.2}
$$


One can take epsilon_0 <= 1. Every w_epsilon is smooth and has angular harmonic degree at most N+m. The theorem also applies to an original array with repeated directions by restoring the corresponding rows and columns.

**Proof.** On E, let b_ab=B_ab-A_ab. Theorem 3.3 gives h with Acal h=b. Lemma 2.2 gives zero difference on every exceptional entry. Hence (4.2) holds on the entire matrix. Orthogonality gives (4.1), including integral w_epsilon=1. A polynomial on a compact sphere is bounded. If h is nonzero, take epsilon_0=min(1,1/(2||h||_infinity)); if h=0, take epsilon_0=1. This proves positivity and all simultaneous quantifiers. Identical directions have identical Earth-term response functions, so duplication preserves the equality. QED.

The positive interval is local and array-dependent. It is not a statement that a fixed nonzero mixture fraction is indistinguishable for all arrays or all low cutoffs. In particular, a high angular cutoff can have a large right-inverse norm despite exact surjectivity, consistently with the suppression of high harmonics described in [6].

### Corollary 4.2. Local image around any positive continuous sky

Let w_0 be continuous with w_0>=delta>0. Within the affine class having its P_m moments fixed, the tensor covariance image contains a neighborhood of C^T(w_0) in the subspace of non-antipodal off-diagonal entries; all exceptional entries are fixed.

**Proof.** Choose one preimage h_e in H_{m,N+m} for each standard coordinate vector of R^E. For a desired change v, set h=sum_e v_e h_e. Then ||h||_infinity <= sum_e |v_e| ||h_e||_infinity. This is less than delta/2 in a neighborhood of zero. Thus w_0+h remains positive, its low moments remain fixed, and its covariance has the prescribed change. Theorem 3.3 also proves that no other entries can change. QED.

A tensor-breathing mixture based on the same positive angular profile w_0 is a particular application, since both exceptional kernels agree pointwise. The corrective polynomial has finite degree even when w_0 itself does not.

## 5. Observation laws and what the result does not imply

### Corollary 5.1. Equality of finite Gaussian observation laws

Take zero-mean stationary Gaussian models whose common temporal covariance is a specified scalar positive-definite kernel R(t-s). Suppose the vector covariance is R(t-s) times the angular matrix in (4.2), with angularly uncorrelated waves and an unpolarized tensor component. The pure-tensor sky w_epsilon and the isotropic tensor-breathing mixture then induce the same joint law of every finite collection of pulsar measurements. Applying the same measurable observation operation, or adding the same independent measurement-noise law, preserves the equality.

**Proof.** Every covariance entry at every pair of times agrees by (4.2); all means are zero. The characteristic function of a finite Gaussian vector is exp(-t^T Sigma t/2), including the singular case. Equality of finite covariance matrices therefore gives equality of every finite-dimensional law. Pushforward and convolution with an identical independent law preserve equality. QED.

The customary diagonal-only incoherent pulsar self contribution can be added consistently: its sky dependence is through the same quadratic diagonal kernels, so (4.1) preserves it. This observation is a model statement. It does not justify replacing exact coherent distance-dependent pulsar terms by diagonal terms outside the approximation.

For testing the two matching models, the sum of type-I and type-II errors is exactly one. If a scalar parameter equals zero under the matching pure-tensor sky and equals epsilon under the mixture, any estimator has worst-case absolute risk at least epsilon/2 and squared risk at least epsilon^2/4 on this two-point class. The constant estimator epsilon/2 attains both bounds on that two-point class. For the testing claim, writing the rejection probability as E[phi] under the common law gives E[phi]+E[1-phi]=1, including randomized tests. For estimation, |z|+|z-epsilon|>=epsilon and (z^2+(z-epsilon)^2)/2=(z-epsilon/2)^2+epsilon^2/4; integrating under the same law bounds the larger of the two risks. The constant midpoint estimator gives equality. These are elementary statistical consequences of equal laws, not separate new estimation techniques.

Our conclusion permits the pure-tensor nuisance sky to depend on the array and epsilon. It preserves all finitely many low angular coefficients, but permits higher coefficients up to the stated cutoff. It does not cover an imposed smaller angular bandlimit, distinct known tensor and scalar spectral shapes, non-Gaussian higher-order observables, or exact coherent pulsar phases. It does not establish an ambiguity of a specified size in current data and does not invalidate analyses conditional on their stated angular priors.

## 6. A polynomial certificate with exact arithmetic

### Proposition 6.1. A computable right inverse

Choose any basis q_1,...,q_M of P_m, where M=(m+1)^2. Append the functions K^T_e, e in E, to form a list f_1,...,f_{M+|E|}. Let D=product_a d_a and let s_i=Df_i, interpreted by their polynomial representatives. Define


$$
G_{ij}=\int s_i s_j\,d\sigma,\qquad
 y=(0,\ldots,0,b_e:e\in E),\qquad c=G^{-1}y.
                                                               \tag{6.1}
$$


Then G is positive definite, and


$$
h=D\sum_i c_i s_i                                      \tag{6.2}
$$

is a polynomial of degree at most 2N+m satisfying


$$
\int hq\,d\sigma=0\quad(q\in P_m),\qquad
 \int hK^T_e\,d\sigma=b_e\quad(e\in E).                 \tag{6.3}
$$


If the directions and the chosen polynomial basis have rational coefficients, every entry of G is rational. Thus its construction and inversion use exact rational arithmetic; the target b is permitted to contain logarithms. This constructive bound is larger than the sufficient bound N+m in Theorem 3.3.

**Proof.** Lemma 3.2 and independence of the q_i show that the f_i are linearly independent in L2. Since D is strictly positive almost everywhere, the s_i are also independent. Hence for every nonzero vector v, v^T Gv=integral (sum_i v_i s_i)^2>0. The matrix is therefore invertible. Each s_i has degree at most N+m because m>=2, so (6.2) has degree at most 2N+m. Moreover integral h f_j=sum_i c_i integral s_i s_j=y_j. The rationality claim follows from the uniform sphere monomial identity


$$
\int u_1^{2a}u_2^{2b}u_3^{2c}\,d\sigma
 =\frac{(2a-1)!!(2b-1)!!(2c-1)!!}{(2a+2b+2c+1)!!},    \tag{6.4}
$$

and zero for any odd exponent, with (-1)!!=1. One derivation integrates the same even monomial against the radial three-dimensional Gaussian in Cartesian and polar coordinates and cancels the radial factor; the one-dimensional factors follow by integration by parts. Odd moments vanish by reflection. Thus the computation needs no numerical sphere quadrature. QED.

The mechanism is a standard Gram right inverse after the independence theorem has supplied invertibility. Its purpose is to make a finite exact certificate available, not to claim that Gram inversion itself is new.

### Example 6.2. Three orthogonal directions

Take p_1=(1,0,0), p_2=(0,1,0), p_3=(0,0,1), m=2, and denote the sphere coordinates by X,Y,Z. Use


$$
(q_1,\ldots,q_9)=(1,X,Y,Z,X^2,Y^2,XY,XZ,YZ),
 \quad D=(1+X)(1+Y)(1+Z).
$$


Let S_i=Dq_i for i<=9. For the pair XY, set


$$
S_{10}=\tfrac14(-1+X^2+Y^2+X^2Y^2)(1+Z),
$$

and define S_11,S_12 by the analogous XZ and YZ pairs. In this order, put


$$
\begin{split}
 c={}&(30429/94,\,-22995/188,\,-22995/188,\,-22995/188,\,
 0,\,0,\\
 &-36351/752,\,-36351/752,\,-36351/752,\,
 176337/188,\,176337/188,\,176337/188),\\
 H={}&D\sum_{i=1}^{12}c_iS_i .
 \end{split}                                             \tag{6.5}
$$


Using (6.4) gives integral Hq_i=0 for all nine low basis elements and integral H K^T_e=1/2 for each of the three pairs. These finite rational identities can be checked either directly from (6.5) or by the exact Gram system Gc=(0,...,0,1/2,1/2,1/2). The expanded polynomial has degree eight and 63 nonzero monomials; the sum of the absolute coefficients in that expansion is 1737855/94 < 18488.

For this array, b_e=(log 2)/2. Hence


$$
w_\epsilon=1+\epsilon(\log 2)H,\qquad
 0\le\epsilon\le\frac1{36976}                            \tag{6.6}
$$

has all P_2 moments equal to the uniform sky and satisfies (4.2). Since |X|,|Y|,|Z|<=1 and 0< log 2<1, the coefficient sum proves w_epsilon>1/2 throughout this interval. The rational identities, coefficients and bound are supplied with an exact-arithmetic script. They certify this example independently of a floating-point integration grid. Degree eight belongs to the explicit construction (6.2); Theorem 3.3 separately guarantees a solution of degree at most five. The displayed interval is conservative and is not an estimate of an observable experimental ambiguity.

## 7. A necessary ceiling from positivity and fixed quadratic moments

The local existence theorem does not extend to every mixture fraction. The next estimate gives a quantitative obstruction using just one non-antipodal pair.

### Lemma 7.1. A third-moment bound from isotropic quadratic moments

Let alpha,beta,zeta be the coordinates along any orthonormal frame. For any nonnegative probability density w whose moments through degree two agree with the uniform sphere, and r=1/sqrt(3),


$$
\int w\,\alpha\zeta^2\,d\sigma\le\frac{r}{3}.           \tag{7.1}
$$


**Proof.** Set Z=zeta^2, so 0<=Z<=1-alpha^2. Pointwise,


$$
\alpha Z\le\frac r4(\alpha+r)^2+\frac r2 Z.             \tag{7.2}
$$


The right side minus the left side is affine in Z. At Z=0 it is nonnegative. At Z=1-alpha^2 it equals (alpha-r)^2(alpha+7r/4), which is nonnegative because alpha>=-1 and 7r/4>1. An affine function nonnegative at both endpoints is nonnegative throughout the interval. Integration of (7.2), using integral w alpha=0 and integral w alpha^2=integral w zeta^2=1/3, gives r/3. QED.

### Proposition 7.2. A strict upper bound on a matching mixture

Suppose w is nonnegative, integrable, has the uniform P_2 moments, and satisfies C^T(w)=(1-epsilon)A+epsilon B for a scalar 0<=epsilon<=1. For every distinct non-antipodal pair, set c=p_a dot p_b, x=(1-c)/2, and s=sqrt((1+c)/2). Then


$$
(1-\epsilon)(-x\log x)
 \ge \frac{1-c^2}{6(1+s/\sqrt3)^2},\qquad
 \epsilon\le
 1-\frac{1-c^2}{6(1+s/\sqrt3)^2(-x\log x)}<1.           \tag{7.3}
$$


These are necessary pairwise conditions. Their minimum over E is an array-level ceiling; no optimality of that ceiling for simultaneous full-array matching is asserted. If E is empty, the conditions are vacuous and A=B.

**Proof.** Resolve u along the unit bisector of p_a+p_b, the unit vector along p_a-p_b, and the unit normal to their plane, obtaining coordinates alpha,beta,zeta. Both s and t=sqrt((1-c)/2) lie strictly between zero and one. Then


$$
d_ad_b=(1+s\alpha)^2-t^2\beta^2
 \le(1+s\alpha)^2,\qquad
 ((p_a\times p_b)\cdot u)^2=(1-c^2)\zeta^2.
$$


Since the quadratic breathing kernel has its integral fixed, (2.5) and the assumed covariance equality give integral w J_ab=(1-epsilon)(B_ab-A_ab). Away from the two null points, positive denominators yield


$$
\int wJ_{ab}\,d\sigma
 \ge\frac{1-c^2}{2}\int
       \frac{w\zeta^2}{(1+s\alpha)^2}\,d\sigma.          \tag{7.4}
$$


The measure dnu=3w zeta^2 d sigma is a probability measure. Lemma 7.1 gives integral alpha dnu<=r. The function phi(a)=(1+sa)^(-2) is convex and decreasing on [-1,1], since its first derivative is -2s/(1+sa)^3 and its second is 6s^2/(1+sa)^4. Jensen's inequality therefore gives integral phi(alpha)dnu>=phi(integral alpha dnu)>=phi(r). Substitute this into (7.4) and use b_ab=-x log x>0 to obtain (7.3). The same inequality for the uniform sky implies the subtracted ratio is at most one, so the necessary interval is consistent with epsilon=0. Positivity of the ratio makes the endpoint strictly less than one. QED.

For the orthogonal-pair geometry of Example 6.2 this necessary ceiling is about 0.758, far above the conservative constructive interval (6.6). The gap is not a contradiction: neither number is asserted to be the largest feasible fraction. The ceiling assumes exact fixed quadratic moments and does not apply unchanged when those constraints are relaxed.

## 8. Verification and remaining questions

The universal results have analytic proofs. The accompanying exact-arithmetic example checks a 12 by 12 rational Gram system, nine low moments, three pair moments, the coefficient norm and the polynomial degree. It supports reproducibility of the explicit construction; it is not a numerical substitute for the all-array proof. No proof-assistant verification is claimed.

The exact minimum angular cutoff, useful geometry-dependent bounds on the positive mixture interval, the full constrained optimum between the constructive lower interval and the necessary ceiling, and an exact coherent finite-distance extension are not resolved here. The local covariance image theorem deliberately makes no global claim about large mixture fractions. These limitations separate a finite-array model-identifiability statement from a numerical sensitivity forecast.

## References

[1] J. R. Gair, J. D. Romano, and S. R. Taylor, Mapping gravitational-wave backgrounds of arbitrary polarisation using pulsar timing arrays, Physical Review D 92, 102003 (2015). DOI: https://doi.org/10.1103/PhysRevD.92.102003. Author manuscript: https://arxiv.org/abs/1506.08668.

[2] N. J. Cornish, L. O'Beirne, S. R. Taylor, and N. Yunes, Constraining Alternative Theories of Gravity Using Pulsar Timing Arrays, Physical Review Letters 120, 181101 (2018). DOI: https://doi.org/10.1103/PhysRevLett.120.181101. Accepted manuscript: https://link.aps.org/accepted/10.1103/PhysRevLett.120.181101.

[3] Y. Ali-Haimoud, T. L. Smith, and C. M. F. Mingarelli, Fisher formalism for anisotropic gravitational-wave background searches with pulsar timing arrays, Physical Review D 102, 122005 (2020). DOI: https://doi.org/10.1103/PhysRevD.102.122005. Author manuscript: https://arxiv.org/abs/2006.14570.

[4] Y. Ali-Haimoud, T. L. Smith, and C. M. F. Mingarelli, Insights into searches for anisotropies in the nanohertz gravitational-wave background, Physical Review D 103, 042009 (2021). DOI: https://doi.org/10.1103/PhysRevD.103.042009. Author manuscript: https://arxiv.org/abs/2010.13958.

[5] V. Domcke, G. Franciolini, and M. Pieroni, Cosmic Variance in Anisotropy Searches at Pulsar Timing Arrays, Physical Review Letters 137, 061003 (2026). DOI: https://doi.org/10.1103/5jmr-4dj7. Author manuscript: https://arxiv.org/abs/2508.21131. The technical comparison uses the retrieved author manuscript, not a line-by-line comparison with the publisher's final text.

[6] D. Agarwal, J. D. Romano, Y. Ali-Haimoud, and T. L. Smith, Addressing leakage and mode suppression in angular power spectrum estimation for gravitational-wave backgrounds using pulsar timing arrays, Physical Review D 114, 063048 (2026). DOI: https://doi.org/10.1103/cm48-4k18. Author manuscript: https://arxiv.org/abs/2602.20075.

[7] F. Semenzato, N. Bellomo, A. Raccanelli, and C. M. F. Mingarelli, Bias from small-scale leakage in Pulsar Timing Array maps, Journal of Cosmology and Astroparticle Physics 09 (2026) 021. DOI: https://doi.org/10.1088/1475-7516/2026/09/021. Author manuscript: https://arxiv.org/abs/2510.24857v2.

[8] R. C. Bernardo, G.-C. Liu, and K.-W. Ng, Correlations for an anisotropic polarized stochastic gravitational wave background in pulsar timing arrays, Journal of Cosmology and Astroparticle Physics 04 (2024) 034. DOI: https://doi.org/10.1088/1475-7516/2024/04/034. Author manuscript: https://arxiv.org/abs/2312.03383v2.
