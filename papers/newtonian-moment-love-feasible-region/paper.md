# Sharp moment–Love regions for Newtonian fluid bodies

Two-layer completeness above the quadrupole and exact quadrupolar regions

# Abstract

Consider the static tidal response of a spherical Newtonian fluid whose density is positive, bounded at the center, nonincreasing with radius, and piecewise continuously differentiable on a finite partition as specified in Section 2.1. We determine the exact attainable pair consisting of one normalized radial mass moment and the potential Love number of any fixed integer degree $\ell\ge3$. For $n=2\ell+1$, $p=n/(n-3)$, and normalized moment $0< b<1$, the response takes precisely the values


$$
\frac{3}{n-3}b^p< K_\ell<\frac{3b}{n-3b}.
$$


Every interior value is realized by a positive, finite-density two-layer ball; neither endpoint is attained in the stated regular class. At $b=1$, the density is homogeneous and $K_\ell=3/(n-3)$. Thus two layers are complete for this single-multipole scalar inverse problem, without an assertion about simultaneous responses at different degrees. The quadrupole is exceptional. We resolve the sharpness question following Ragazzo's established bound on normalized gravitational rigidity by identifying a $r^{-2/3}$ singular limiting profile and an explicit bounded-center approximation that preserves mass and inertia exactly. Its deficit has a closed formula and decays as the $13/3$ power of the core radius. For quadrupolar normalized moments up to $35/39$, we also determine the complete response interval and realize every interior value by a finite-layer profile, without a uniform bound on the number of layers. A density-contrast-two rational example verifies that the unit factor valid for higher multipoles fails at the quadrupole. The results concern the static Newtonian fluid model; they impose no relativistic, elastic, or dynamical-stability conclusion.

# 1. Problem, meaning, and contributions

A tidal Love number describes the induced gravitational multipole of a body under a weak external tidal field. Even in a spherical, nonrotating, inviscid Newtonian model, the response depends on the entire radial density profile. A measured or simulated response therefore need not identify an internal structure uniquely. We ask a precise converse question: after fixing one normalized radial mass moment, which static Love responses can actually occur among all monotone density profiles?

The answer distinguishes necessary inequalities from a complete attainable set. A useful bound need not be optimal, and a formal limiting profile need not be admissible at a finite density. We establish both universal bounds and exact positive, finite-density realizations for every strict interior point.

The following parts have different historical status.

* The physical tidal field equation and the modified logarithmic slope are established tools. We use the normalization and equations of Yip and Leung [YL17], converting their apsidal constants to potential Love numbers.
* The pairing of degree $\ell$ with a radial moment of order $2\ell-2$, its normalization exponent, and stationarity at the homogeneous limit are established in [CSLL14, YL17]. We do not claim these combinations as new.
* General two-layer Love formulas are available in [DM18, CMS23]. Our constructive contribution is their fixed-moment parametrization and proof that their range equals the range over all admissible monotone densities when $\ell\ge3$.
* Ragazzo [R20] already proved both quadrupolar comparison inequalities and the constant $C$ below. Our quadrupolar contribution is its sharpness in the bounded-center class, exact core-moment matching, the explicit convergence law, and the complete fixed-moment quadrupolar region for $0< b\le35/39$.

The proposed main mathematical contribution is the complete global feasible region and two-layer sufficiency for every integer $\ell\ge3$. This strengthens local stationarity and selected-model comparisons to exact necessary and sufficient restrictions under the stated density assumptions. It does not extend those assumptions to realistic relativistic neutron stars or establish that high radial mass moments are directly measurable.

# 2. Density class and physical normalization

## 2.1 Admissible profiles

Let $R\gt 0$. An admissible profile is a function $\rho:[0,R]\to[0,\infty)$ which is nonincreasing, has a finite positive central limit $\rho_c$, and is positive for $0\le r< R$. On a finite partition of $[0,R]$, it is continuously differentiable up to the one-sided endpoints. Downward density jumps are allowed. Its value at isolated points is immaterial. Set $\rho=0$ outside $R$. In particular, a nonzero surface density and its final jump to vacuum are allowed.

This class includes finitely many constant-density layers, smooth bounded profiles, and the matched-core families constructed below. A singular point mass or an unbounded central power law is not in the class. The word monotone refers to radial density; it is not a certificate of radial dynamical stability for an unspecified equation of state.

Write


$$
M_j(r)=\int_0^r\rho(s)s^j\,ds,\qquad m(r)=4\pi M_2(r),\qquad
\bar\rho(r)=\frac{3M_2(r)}{r^3},\qquad f(r)=\frac{\rho(r)}{\bar\rho(r)}.
\tag{2.1}
$$


Fix an integer $\ell\ge2$ and put


$$
n=2\ell+1,\quad a=\ell-1,\quad p=\frac{n}{n-3}=\frac{n}{2a},\quad
c=\frac{3}{n-3}=p-1.
\tag{2.2}
$$


The truncated normalized mass moment is


$$
b(r)=\frac n3\frac{M_{n-1}(r)}{r^{n-3}M_2(r)}.
\tag{2.3}
$$


We write $b=b(R)$. For $\ell=2$, this is $b=5I/(2mR^2)$, where $I=(8\pi/3)M_4(R)$ is the spherical moment of inertia. For $\ell\gt 2$, it is a different, explicitly specified radial mass moment, not the ordinary inertia and not the induced tidal multipole.

## 2.2 Potential Love numbers

Let $H(r)$ denote the radial part of the total perturbed gravitational potential at degree $\ell$. Away from density jumps, its standard static Newtonian equation is


$$
H''+\frac2rH'-\left(\frac{\ell(\ell+1)}{r^2}
+\frac{4\pi r^2\rho'}{m}\right)H=0.
\tag{2.4}
$$


A regular central solution is proportional to $r^\ell$ to leading order. At a density interface $s$, $H$ is continuous and


$$
\Delta H'(s)=\frac{4\pi s^2\Delta\rho(s)}{m(s)}H(s).
\tag{2.5}
$$


For $r\gt R$, write $H=A r^\ell+B r^{-\ell-1}$. The potential Love number is


$$
K_\ell=\frac{B}{A R^{2\ell+1}}.
\tag{2.6}
$$


This convention gives $K_\ell=c$ for a homogeneous fluid ball. The apsidal constant denoted $k_\ell$ in [YL17] equals $K_\ell/2$. All statements here use $K_\ell$.

Define the corrected slope and its affine transform by


$$
y=\frac{rH'}H-3f,\qquad z=\frac{\ell+1+y}{n}.
\tag{2.7}
$$


Both $y$ and $z$ are continuous at a density jump, because the jump in $rH'/H$ is $3\Delta f$. With $t=\log r$, their state equations are


$$
\dot z=nz(1-z)+6f\left(\frac an-z\right),\qquad
\dot b=nf-(3f+n-3)b.
\tag{2.8}
$$


Their central limits are


$$
f\longrightarrow1,\qquad b\longrightarrow1,\qquad
z\longrightarrow z_c:=\frac{n-3}{n}=\frac1p.
\tag{2.9}
$$


The surface density correction has already been included in $z$, so


$$
K_\ell=\frac{1-z(R)}{z(R)}.
\tag{2.10}
$$


The physical field equation, corrected logarithmic slope, and surface matching follow from [YL17, equations (14), (19), (22)–(25)] after the stated factor-of-two conversion. The $z$ equation is their affine change of variable. The $b$ equation follows here by differentiating (2.3). These displayed transformations fix the boundary convention and make the later proofs explicit.

## 2.3 Central well-posedness and positivity

For completeness, the boundary $r=0$ corresponds to $t=-\infty$ and cannot be treated as an ordinary finite-time initial condition. Here is a construction of the bounded central branch. Start the scalar $z$ equation at $r=\eta\gt 0$ with value $z_c$, and then let $\eta\downarrow0$.

At $z=z_c$ the right side of (2.8) is $6a(1-f)/n\ge0$, while at $z=1$ it is $6f(a/n-1)\le0$. Standard scalar comparison on compact intervals gives $z_c\le z\le1$. Near the center $f=1+O(r)$, because the first smooth piece has a finite derivative. On this invariant interval,


$$
\partial_z\{nz(1-z)+6f(a/n-z)\}=n(1-2z)-6f\le6-n-6f.
\tag{2.11}
$$


For sufficiently small $r$, $f\ge5/6$, so this derivative is at most $1-n<0$. Two cutoff solutions therefore contract by a factor at most $(r_0/r)^{n-1}$ between $r_0$ and $r$ in that central region. On any later compact interval their difference obeys a finite Gronwall estimate. Thus the cutoff family is Cauchy on every compact subset of $(0,R]$ and defines the canonical central branch. Its central limit and the associated uniqueness are verified next.

To identify its central value, put $u=z-z_c$. Its equation is


$$
\dot u=-nu+6(1-f)u-nu^2+\frac{6a}{n}(1-f).
\tag{2.12}
$$


The preceding contraction and $1-f=O(r)$ imply $u=O(r)$ by variation of constants, uniformly for the cutoff solutions. Hence the limiting branch satisfies (2.9). The same contraction proves uniqueness among solutions with that central limit. At a finite number of interfaces the solution is glued continuously; coefficients remain bounded on compact positive-radius intervals. The upper boundary is strict: starting below $1$, the scalar deficit $1-z$ has a linear variation-of-constants representation with nonnegative forcing, and it cannot vanish at a finite radius. Therefore


$$
0< z_c\le z(r)<1\quad(0< r\le R).
\tag{2.13}
$$


Conversely, from $y=nz-\ell-1$, define a nonzero potential on each smooth piece by integrating $H'/H=(y+3f)/r$. The central estimates give $H/r^\ell$ a finite positive limit; the field equation and (2.5) follow by differentiation and interface limits. Thus the scalar branch describes the physical regular tidal solution rather than an unrelated auxiliary model.

# 3. Two elementary consequences of density monotonicity

**Lemma 3.1 (moment order).** At every positive radius, apart from the arbitrary choice of interface representatives,


$$
0\le f(r)\le b(r)\le1.
\tag{3.1}
$$


If the density is positive at the chosen interior point, then $f(r)\gt 0$. The equality $b(r)=1$ is equivalent to the density being constant almost everywhere on $(0,r)$.

*Proof.* Since $\rho(s)\ge\rho(r)$ for $s< r$,


$$
nM_{n-1}(r)\ge\rho(r)r^n,
$$


which gives $b\ge f$. For the other inequality, let $\mu=-d\rho$ be the finite nonnegative measure consisting of the negative ordinary derivative and the downward interface jumps. Integration by parts gives


$$
3M_2(r)=\rho(r)r^3+\int_{(0,r)}s^3\,d\mu(s),\quad
nM_{n-1}(r)=\rho(r)r^n+\int_{(0,r)}s^n\,d\mu(s).
\tag{3.2}
$$


The convention for a jump at $r$ cancels in both formulas; one may equivalently use the inside limit. Since $s^n\le r^{n-3}s^3$, division proves $b\le1$. The kernel is strictly positive for $0< s< r$, so equality implies no positive variation measure in that interval. The converse is immediate. $\square$

If a profile is not constant almost everywhere, there is an interval below its actual surface on which both $b<1$ and $b\gt f$. Indeed, select two positive radii with different density values and then a later interval of positive length. Each relevant defining integral then contains a positive measure set with density greater than the current density. This observation supplies strictness below, including for piecewise constant profiles.

**Lemma 3.2 (universal upper response).** For every $\ell\ge2$,


$$
K_\ell\le\frac{3b}{n-3b}.
\tag{3.3}
$$


For an admissible profile that is not constant almost everywhere the inequality is strict.

*Proof.* Set $w=z-1+3b/n$. Direct substitution into (2.8) gives


$$
\dot w=S+q_w w,\quad
S=\frac9n(1-b)(b-f)\ge0,\quad
q_w=-n+6(b-f)-nw.
\tag{3.4}
$$


For finite $t_0< t$, variation of constants is valid along the actual solution:


$$
w(t)=e^{\int_{t_0}^t q_w}\,w(t_0)
+\int_{t_0}^t e^{\int_s^t q_w}\,S(s)\,ds.
\tag{3.5}
$$


The coefficient $q_w\to-n<0$ and $w\to0$ as $t_0\to-\infty$. Consequently the first term vanishes. The improper integral exists, because it equals the finite left side after the vanishing boundary term is removed. All of its integrands are nonnegative, hence $w\ge0$. This yields $z\ge1-3b/n$ and (3.3). For a profile that is not constant almost everywhere, $S$ is strictly positive on an interval and the exponential kernel is positive, so $w(R)\gt 0$. $\square$

For $\ell=2$, (3.3) is the lower normalized-rigidity bound already proved in [R20, Theorem 4.1]. The proof above displays its extension to the mass moment appropriate to each higher degree.

# 4. The normalized response equation and the high-degree barrier

Define


$$
\Gamma_\ell(r)=c\,b(r)^p\frac{z(r)}{1-z(r)}
=\frac{c\,b(r)^p}{K_\ell(r)},
\tag{4.1}
$$


where the second expression refers to the body truncated at $r$. It is positive and tends to $1$ at the center. Differentiating (4.1) using (2.8) gives


$$
\dot\Gamma=A Q_p(b,\Gamma),\qquad
A=\frac{3f}{p(p-1)b^p},
\tag{4.2}
$$


with


$$
Q_p(b,G)=(p-1)^2b^{2p}+B_p(b)G-(2p-1)G^2,
\tag{4.3}
$$



$$
B_p(b)=p^3b^{p-1}-(p-1)(p^2+2p-2)b^p.
\tag{4.4}
$$


This calculation involves real powers only at strictly positive $b$.

**Lemma 4.1 (barrier polynomial).** If $1< p\le2$ and $0< b\le1$, then $Q_p(b,1)\le0$. If $1< p<2$ and $b<1$, the inequality is strict.

*Proof.* First $Q_p(1,1)=0$. Differentiation gives


$$
\partial_bQ_p(b,1)=p(p-1)b^{p-2}T_p(b),
\tag{4.5}
$$



$$
T_p(b)=2(p-1)b^{p+1}+p^2-(p^2+2p-2)b.
\tag{4.6}
$$


Here $T_p(1)=0$ and


$$
T_p'(b)=2(p-1)(p+1)b^p-(p^2+2p-2)
\le p(p-2)\le0.
\tag{4.7}
$$


Thus $T_p(b)\ge0$ for $b\le1$, and $Q_p(b,1)\le Q_p(1,1)=0$. When $p<2$ the derivative bound is strict, giving strictness for $b<1$. $\square$

**Theorem 4.2 (sharp high-degree lower response).** For every integer $\ell\ge3$,


$$
K_\ell\ge c b^p.
\tag{4.8}
$$


Equality holds in the admissible class precisely for a profile that is homogeneous almost everywhere.

*Proof.* In this range $1< p\le7/4<2$. Let $D=1-\Gamma$, $H=-Q_p(b,1)\ge0$, and


$$
q=(2p-1)(1+\Gamma)-B_p(b).
$$


The exact difference of the two quadratics gives


$$
\dot D+AqD=AH.
\tag{4.9}
$$


Near the center, $q\to p^2$ and $Aq\to3p/(p-1)=n\gt 0$. Since $D\to0$, the central boundary term in the integrating-factor formula vanishes just as in (3.5). We obtain $D\ge0$, without presuming its sign in the derivation. If the density is not constant almost everywhere, then $b<1$ and $f\gt 0$ on an interval below the surface. Lemma 4.1 gives $H\gt 0$ there, so $D(R)\gt 0$. A homogeneous profile has $b=1$, $z=z_c$, and $\Gamma=1$, proving both directions. $\square$

The restriction on degree is structural. For $\ell=2$ we have $p=5/2$, so (4.7) no longer has the required sign. Section 6 gives a regular two-layer witness to the actual failure, not just a failure of the proof.

# 5. Exact feasible region and two-layer completeness

**Theorem 5.1 (complete high-multipole region).** Fix an integer $\ell\ge3$, $n=2\ell+1$, and $0< b<1$. Over all admissible density profiles with this exact normalized moment, the potential Love number takes precisely the open interval


$$
\mathcal I_\ell(b)=\left(
\frac3{n-3}b^{n/(n-3)},\ \frac{3b}{n-3b}
\right).
\tag{5.1}
$$


Every member of this interval is attained by a positive finite-density two-layer profile. The interval endpoints belong to the closure but are not attained. If $b=1$, the only response is $3/(n-3)$ and the density is homogeneous up to an overall scale and changes on null sets.

*Proof of necessity.* Lemma 3.1 implies that $b<1$ excludes a homogeneous profile. Strict necessity follows from Lemma 3.2 and Theorem 4.2. The endpoints are distinct because


$$
L_p(b):=b^{p-1}[p-(p-1)b]<1\quad(0< b<1).
\tag{5.2}
$$


Indeed $L_p(1)=1$ and $L_p'(b)=p(p-1)b^{p-2}(1-b)\gt 0$.

*Constructive sufficiency.* Set $R=1$. For


$$
0< x< b^{1/(n-3)},\qquad d=\frac{1-b}{b x^3-x^n},
\tag{5.3}
$$


choose density $1+d$ on $[0,x)$ and density $1$ on $[x,1]$. The denominator in (5.3) is positive, so the profile is positive, finite and monotone for every interior $x$. Direct integration gives


$$
\frac{1+d x^n}{1+d x^3}=b.
\tag{5.4}
$$


Thus the prescribed moment holds exactly throughout the family.

For reference, its response can be written as


$$
v=\frac{n+(n-3)d}{n+(n-3)d+3d x^n},\qquad
z=v-\frac3{n(1+d x^3)},\qquad K_\ell=\frac{1-z}{z}.
\tag{5.5}
$$


These formulas are the standard two-layer solution, in a convenient normalization; general two-layer formulas precede this work [DM18, CMS23]. To verify (5.5), set $v=(rH'/H+\ell+1)/n$ before the final surface correction. The homogeneous core has $v=1$. Its density jump changes $v$ to $[n+(n-3)d]/[n(1+d)]$. On the constant outer layer, $\dot v=nv(1-v)$, so $v/(1-v)$ is multiplied by $x^{-n}$. At the outer surface subtract $3/[n(1+d x^3)]$. This is (5.5).

The response is continuous for all interior $x$ and has positive denominators. As $x\downarrow0$,


$$
dx^3\longrightarrow\frac{1-b}{b},\qquad dx^n\longrightarrow0,
\quad z\longrightarrow1-\frac{3b}{n},
$$


so $K_\ell\to3b/(n-3b)$. In the other limit, $x\uparrow b^{1/(n-3)}$, we have $d\to\infty$ and


$$
z\longrightarrow\frac{n-3}{n-3+3x^n},\qquad
K_\ell\longrightarrow\frac3{n-3}b^{n/(n-3)}.
$$


Given any strictly intermediate target, choose two interior radii with responses on opposite sides of it and apply the intermediate value theorem on the closed interval between those radii. This proves exact finite realization. No monotonicity of the response in $x$ and no uniqueness of the realizing core radius is needed or asserted. The statement at $b=1$ follows from Lemma 3.1. $\square$

The two closure mechanisms have different meanings. The high-response endpoint corresponds to a central point-mass limit surrounded by a uniform envelope. The low-response endpoint corresponds, after a harmless density-scale normalization, to a homogeneous core with an arbitrarily tenuous atmosphere. Both limits leave the regular class, explaining why the endpoint inequalities are strict.

Two-layer completeness is a scalar, fixed-degree statement. It does not claim that one two-layer profile can reproduce the complete tidal spectrum of an arbitrary body, several mass moments at once, finite-frequency data, or a prescribed equation of state.


**Corollary 5.2 (the inverse moment interval).** Fix $\ell\ge3$ and $0< K< c$. The moments compatible with this exact potential Love number form precisely


$$
\frac{nK}{3(1+K)}< b<\left(\frac Kc\right)^{1/p}.
\tag{5.6}
$$


Every interior moment is realized by a positive finite-density two-layer profile. To prove the statement, solve the two strict inequalities in (5.1) for positive $b$, using the strict monotonicity of positive real powers. This interval is nonempty: at its upper endpoint $b_0=(K/c)^{1/p}<1$, (5.2) gives $3b_0/(n-3b_0)\gt K$, so its lower endpoint lies below $b_0$. Theorem 5.1 then gives both directions. At $K=c$ only $b=1$ is possible. No positive admissible response exceeds $c$, since (3.3) and $b\le1$ imply $K_\ell\le c$.

# 6. The quadrupole exception and an exact regular witness

At $\ell=2$, set $\Gamma_2=(3/2)b^{5/2}/K_2$. The upper response bound of Lemma 3.2 still applies, but the unit lower-response factor in (4.8) does not.

Take $R=1$, density $2$ on $[0,1/2)$, and density $1$ on $[1/2,1]$. Formula (5.5) gives exactly


$$
b=\frac{11}{12},\qquad z=\frac{1544}{3405},\qquad K_2=\frac{1861}{1544},
\tag{6.1}
$$


and


$$
\Gamma_2^2=\frac{5998988699}{5984618688}
=1+\frac{14370011}{5984618688}\gt 1.
\tag{6.2}
$$


The witness uses only two finite densities with ratio $2$. This gives an exact elementary certificate for the quadrupolar exception. Ragazzo [R20] already supplied numerical nonuniform examples with $\Gamma_2\gt 1$; the existence of the exception is not newly claimed here. Likewise the rule of thumb in [CMS23] uses an approximate inequality, so (6.2) is not presented as a refutation of a theorem in that paper.

# 7. Ragazzo's quadrupolar constant and its sharpness

Ragazzo [R20, Theorem 4.2] proved


$$
\Gamma_2\le C:=\frac{8575}{8112}\sqrt{\frac{35}{39}}
=\frac{21}{16}\left(\frac{35}{39}\right)^{5/2}
\approx1.00140073399577864.
\tag{7.1}
$$


The following remark in that paper asks whether this bound is sharp and which limiting density maximizes it. We retain the original attribution of the upper bound and answer that sharpness question by an explicit admissible sequence.

## 7.1 The upper barrier, recalled with its proof

For $p=5/2$, put $\beta=\sqrt b$. Eight times the quadratic in (4.3) is


$$
P(\beta,G)=18\beta^{10}+(125\beta^3-111\beta^5)G-32G^2.
\tag{7.2}
$$


Its positive root is


$$
G_1(\beta)=\frac{\beta^3}{64}
\left(125-111\beta^2+5\sqrt5\sqrt{117\beta^4-222\beta^2+125}\right).
\tag{7.3}
$$


For $0<\beta\le1$, the other root is negative. An interior stationary point of $G_1$ must satisfy $P=P_\beta=0$. Since


$$
P_\beta=180\beta^9+(375\beta^2-555\beta^4)G,
$$


such a point obeys


$$
G=\frac{180\beta^7}{555\beta^2-375}.
\tag{7.4}
$$


The denominator must be positive. Substitution into $P=0$ and multiplication by its nonzero squared denominator leaves, apart from nonzero scalar and positive powers of $\beta$, the factors $(\beta^2-1)(39\beta^2-35)$. Consequently the only interior stationary point is $\beta_*=\sqrt{35/39}$. The continuous extension has $G_1(0)=0$, $G_1(1)=1$, and $G_1(\beta_*)=C\gt 1$. For an exact check of the strict comparison, $C^2-1=7194659/2566377216\gt 0$. The maximum is therefore $C$, uniquely at $\beta_*$. It follows that $P(\beta,C)\le0$.

Apply the exact deficit equation (4.9), now with $D=C-\Gamma$ and $q=(2p-1)(C+\Gamma)-B_p(b)$. Near the center its coefficient is strictly positive and the boundary term vanishes. The nonnegative forcing $-Q_p(b,C)$ proves $\Gamma\le C$. Because it is strictly positive for $b$ close to $1$, the integral is strictly positive for every bounded-center profile. Thus


$$
\Gamma_2< C
\quad\text{for each admissible profile}.
\tag{7.5}
$$


This is consistent with a sharp supremum rather than a regular maximum.

## 7.2 A singular equality profile

The formal profile $\rho(r)=r^{-2/3}$ on $(0,1]$ has


$$
f=\frac79,\qquad b=\frac{35}{39},\qquad z=\frac7{15},\qquad K_2=\frac87.
\tag{7.6}
$$


Indeed the power-law potential branches are $r^{5/3}$ and $r^{-8/3}$; the nonsingular branch gives the stated $z$. Then $\Gamma_2=C$. The profile has finite mass and inertia but infinite central density. It is not an admissible maximizing profile. Power-law fluid responses have historical antecedents discussed in [MT98]; the contribution here is identifying their role in this exact extremal problem and constructing a regular sequence that attains the supremum in the limit.

## 7.3 An exact two-moment matched core

Let


$$
u=\sqrt{\frac7{13}},\qquad d=\frac2{7u^3},\qquad0<\varepsilon\le1.
\tag{7.7}
$$


Define the density on $R=1$ by


$$
\rho_\varepsilon(r)=
\begin{cases}
\varepsilon^{-2/3}(1+d),&0\le r< u\varepsilon,\\
\varepsilon^{-2/3},&u\varepsilon\le r\le\varepsilon,\\
r^{-2/3},&\varepsilon< r\le1.
\end{cases}
\tag{7.8}
$$


Every member is admissible. Since $du^3=2/7$ and $du^5=2/13$,


$$
\int_0^\varepsilon\rho_\varepsilon r^2dr=\frac37\varepsilon^{7/3},\qquad
\int_0^\varepsilon\rho_\varepsilon r^4dr=\frac3{13}\varepsilon^{13/3}.
\tag{7.9}
$$


These are exactly the moments of the omitted singular core. Consequently $f=7/9$ and $b=35/39$ throughout $[\varepsilon,1]$. Total mass and inertia are independent of $\varepsilon$.

For the scaled two-layer core, define


$$
B=5+2d,\qquad v_0=\frac6{13},\qquad
z_0=\frac{B}{B+v_0}-\frac7{15},\qquad
h_0=\frac{14v_0-B}{14B-v_0}.
\tag{7.10}
$$


The two-layer transfer formula gives $z(\varepsilon)=z_0$. We have $0< z_0<7/15$ and $h_0\gt 0$. For example, $B<14v_0$ is equivalent to $u^3\gt 52/133$, whose exact squared certificate is


$$
343\cdot17689-2704\cdot2197=126639\gt 0.
\tag{7.11}
$$


Also $B\gt 5$ and $v_0=6/13$ show $z_0\gt 0$ and $h_0<7/6$.

On the outer shell, the state equation factors as


$$
\dot z=-5\left(z-\frac7{15}\right)\left(z+\frac25\right).
\tag{7.12}
$$


Solving this scalar equation with its actual interface value gives


$$
\frac{z(r)-7/15}{z(r)+2/5}
=-h_0\left(\frac\varepsilon r\right)^{13/3}.
\tag{7.13}
$$


Writing $h=h_0\varepsilon^{13/3}$ at the surface, we obtain


$$
z(1)=\frac{7/15-(2/5)h}{1+h},\qquad
\frac{\Gamma_2(\rho_\varepsilon)}C
=\frac{8(7-6h)}{7(8+21h)},
\tag{7.14}
$$


and hence the exact positive deficit


$$
C-\Gamma_2(\rho_\varepsilon)
=C\frac{195h_0\varepsilon^{13/3}}
{7(8+21h_0\varepsilon^{13/3})}.
\tag{7.15}
$$


**Theorem 7.1 (sharp quadrupolar supremum).** The supremum of $\Gamma_2$ over admissible profiles is $C$. It remains $C$ when $R=1$, $M_2=3/7$, and $M_4=3/13$ are all fixed exactly. It is not attained by any admissible bounded-center profile. The family (7.8) has deficit $\Theta(\varepsilon^{13/3})$, with the exact coefficient and denominator in (7.15).

*Proof.* The upper bound and nonattainment are (7.1) and (7.5). Equations (7.9) and (7.15) give the constrained lower sequence and its strict positive convergence law. $\square$

The exponent here is the convergence exponent of this explicitly specified construction. We do not assert an optimal convergence rate over all regularizations or all finite density budgets.


# 8. The complete quadrupolar region below the critical moment

Write $b_*=35/39$ and retain the potential Love normalization. The global quadrupolar bound becomes sharp at each fixed moment below this threshold, even within the subclass with a finite number of constant-density layers.

**Theorem 8.1 (complete lower-moment quadrupolar region).** For every fixed $0< b\le b_*$, the values of $K_2$ over all admissible profiles with this exact moment form precisely


$$
\mathcal I_2(b)=\left(\frac{3b^{5/2}}{2C},\ \frac{3b}{5-3b}\right).
\tag{8.1}
$$


Every interior value is also attained by a positive, bounded-center, nonincreasing finite-layer profile. The number of layers is finite for each realizing profile; no uniform layer-count bound and no two-layer sufficiency at the quadrupole are asserted. Both endpoints are sharp but unattained. At $b=b_*$, equivalently $I/(mR^2)=14/39$, the interval is


$$
\frac87< K_2<\frac76.
\tag{8.2}
$$


*Proof.* Necessity and nonattainment follow from Lemma 3.2 and (7.5). It remains to give exact-moment sequences at both ends and then fill the interval.

## 8.1 Exact-moment endpoint sequences

For the upper $K_2$ endpoint, the two-layer family (5.3) remains valid with $n=5$. Sending its core radius to zero gives $K_2\to3b/(5-3b)$ at the prescribed moment. For the lower $K_2$ endpoint at $b=b_*$, use (7.8) directly: every member has exactly this moment and $K_2\to8/7$ by (7.14).

For $0< b< b_*$, let $s_0=\sqrt{b/b_*}<1$. For $0< s< s_0$, set


$$
D_b(s)=1-b+bs^3-s^5=(1-b)(1-s^3)+s^3(1-s^2)\gt 0,
\tag{8.3}
$$



$$
\delta_b(s)=\frac{(9/7)s^3(b-b_*s^2)}{D_b(s)}\gt 0.
\tag{8.4}
$$


As $s\uparrow s_0$, $\delta_b(s)\to0$. Restrict to a tail where $\delta:=\delta_b(s)<1$. Put $\rho(r)=\rho_\varepsilon(r/s)$ on $[0,s]$, and $\rho(r)=\delta$ on $(s,1]$, where $\rho_\varepsilon$ is (7.8). This profile is admissible: the inner profile ends at density $1$, the atmosphere has positive smaller density, and the actual outer radius remains $1$.

Writing $A_j=\int_0^1\rho(r)r^j\,dr$, direct integration gives


$$
3A_2=\frac97s^3+\delta(1-s^3),\qquad
5A_4=\frac{15}{13}s^5+\delta(1-s^5).
\tag{8.5}
$$


Equation (8.4) is exactly the solution of $5A_4=b(3A_2)$, so every member has the required moment, independently of $\varepsilon$.

To evaluate its response, write $z_\varepsilon$ for (7.14). The uncorrected state immediately outside $s$ is $v_s=z_\varepsilon+7\delta/15$, because the mean density inside the scaled base profile is $9/7$. The same constant-layer propagation used in (5.5) gives


$$
v_R=\frac{v_s}{v_s+(1-v_s)s^5},\qquad
z_R=v_R-\frac{3\delta}{5[\delta+(9/7-\delta)s^3]}.
\tag{8.6}
$$


All denominators are positive: (7.14) gives $0< z_\varepsilon<7/15$, and $0<\delta<1$ gives $0< v_s<14/15<1$. As $\varepsilon\downarrow0$ and $s\uparrow s_0$, jointly,


$$
z_R\longrightarrow\frac{7}{7+8s_0^5},\qquad
K_2\longrightarrow\frac87s_0^5
=\frac{3b^{5/2}}{2C}.
\tag{8.7}
$$


The case $b=b_*$ must be treated separately as above. At that boundary $s_0=1$ and (8.4) tends to $1$, not $0$, as $s\uparrow1$. No thin-atmosphere limit at $s_0=1$ is used.

## 8.2 Filling every interior response

Choose two members of the preceding endpoint sequences whose responses bracket any target strictly inside (8.1). Both have the same exact moment $b$ and a positive constant central core. Multiplying a density by a positive constant leaves $f$, $b$, and $K_2$ unchanged. Normalize each witness to $3A_2=1$; it then has $5A_4=b$. For $0\le t\le1$, their convex mixture remains nonincreasing, positive up to radius $1$, and piecewise continuously differentiable with a finite partition. Both linear moment constraints remain exact.

Let $r_0\gt 0$ be the smaller of the witnesses' constant-core radii. Every mixture is constant on $[0,r_0]$, and its corrected state there is $z(r_0)=2/5$. On $[r_0,1]$ the densities and means depend continuously on $t$ in essential supremum norm. The means have a uniform positive lower bound, since each normalized mixture has positive enclosed mass at $r_0$. Thus their ratio $f_t$ also depends continuously on $t$ in that norm.

On the finite logarithmic interval $[\log r_0,0]$, the state equation (2.8) is uniformly Lipschitz in $z$ for $z\in[2/5,1]$, with bounded coefficients, and its forcing depends continuously on $f_t$. The integral equation and Gronwall's inequality therefore imply continuity of $z_t(1)$ and of $K_2(t)$. This argument crosses the common finite set of interfaces using the continuity of $z$. The intermediate value theorem gives a mixture with exactly the target response and moment. This proves full attainability in the admissible class.

## 8.3 Exact realization with finitely many constant layers

The low-response witnesses above contain a power-law shell. Fix one such admissible witness. Keep its constant central core and all its jump locations, and approximate each continuous monotone segment uniformly by monotone step functions. Choose endpoint representatives consistently; essential supremum convergence is sufficient. After normalization to $3A_2=1$, these positive finite-layer profiles $\sigma_j$ converge to the normalized witness in essential supremum norm, and their moments $b_j=5A_4(\sigma_j)$ tend to $b$. The same common-core Gronwall argument gives convergence of their Love numbers.

The small moment error can be corrected exactly. If $b_j< b$, mix $\sigma_j$ with normalized uniform density, whose moment is $1$, using weight


$$
\lambda_j=\frac{b-b_j}{1-b_j}.
\tag{8.8}
$$


If $b_j\gt b$, mix it with a fixed normalized positive two-layer profile of moment $b/2$, using weight


$$
\lambda_j=\frac{b_j-b}{b_j-b/2}.
\tag{8.9}
$$


Such a two-layer profile exists by (5.3) with $n=5$, irrespective of the high-degree bound. If $b_j=b$, leave the profile unchanged. The weights are in $[0,1]$ and tend to zero. Each corrected mixture is a positive nonincreasing finite step profile with $3A_2=1$, $5A_4=b$ exactly, and has a common constant central core after shrinking $r_0$ if necessary. Its response converges to that of the selected witness.

Consequently finite-layer profiles can be chosen arbitrarily near the lower response endpoint at exactly the prescribed moment. The upper-end witnesses already have two layers. Convex mixtures of two finite step profiles have finitely many steps, using the union of their interfaces. Repeating Section 8.2 within this finite-step pair realizes every interior response with a finite-layer profile. This completes the proof of Theorem 8.1. $\square$

# 9. Verification, interpretation, and limits

The principal results are analytic. An independent exact-arithmetic program also propagates both the physical potential and the corrected slope through finite constant-density layers, with rational radii and densities. It compares the two formulations exactly, checks the response inequalities after clearing positive powers, and verifies fixed-moment two-layer identities. Its finite set of cases supports implementation consistency; it is not a substitute for the universal proof.

The two independent propagation representations agree in 2,133 exact comparisons, including 855 fixed-moment two-layer cases. A separate exact rational certificate verifies (6.1)–(6.2), and symbolic identities check the change of variables, barrier derivatives, and the moment-compensating atmosphere formula. The matched-core convergence formula can be evaluated at arbitrary precision; its proof is the closed-form calculation above.

The scientific scope is deliberately precise:

1. All results concern the linear, static, Newtonian, spherical fluid response, with the specified monotone radial density class.
2. A prescribed sound-speed law, a fixed material equation of state, positive relativistic causality bounds, finite shear rigidity, rotation, or dynamical stability can restrict the feasible region further. None is imposed here.
3. Two-layer sufficiency is for the pair $(b,K_\ell)$ at one selected $\ell$. It is not a simultaneous spectral realization theorem.
4. At the quadrupole, the complete fixed-$b$ upper envelope of $\Gamma_2$ for $35/39< b<1$ has not been determined here. The global constant $C$ is not asserted sharp at every such $b$.
5. The literature search is finite. The absence of an equivalent theorem in the sources checked is not a certificate of global priority or external peer review.

# 10. Relation to the closest literature

Ragazzo [R20] is the direct source for the quadrupolar upper constant, the lower rigidity bound, and the explicitly stated sharpness question. The new regular construction is compatible with that theorem and supplies its missing extremal sequence. Theorem 8.1 additionally characterizes each fixed-moment section below the critical moment and proves finite-layer attainability. Chan et al. [CSLL14] and Yip–Leung [YL17] establish the correct multipolar moment pairing and local stationarity of its normalized response. The present high-degree theorem concerns a nonlocal optimum over an entire monotone density class, with an exact realization of each interior point.

Damiani–Mathis [DM18] and Consorzi et al. [CMS23] provide two-layer formulas. Formula (5.5) is an equivalent transfer expression, not a newly discovered solvable model. Consorzi et al. use two-layer analysis and randomly layered numerical models to investigate an approximate quadrupolar rule of thumb. The factor $C^{2/5}\approx1.000560058$ gives the corresponding best global multiplicative correction to the inertia-side inequality; its numerical size should not be confused with the conceptual completeness of the high-multipole region.


The normalization can be compared exactly with the closest references. In [R20], $b=(R_I/R)^2$ and $K_2=(3/2)(R_I/R)^5\gamma_I/\gamma$, hence $\Gamma_2=\gamma/\gamma_I$. For the moment--Love combination of [YL17],


$$
U_\ell=\frac{K_\ell}{2}\left(\frac n3\right)^p b^{-p},\qquad
U_\ell^{\rm hom}=\frac c2\left(\frac n3\right)^p,\qquad
\Gamma_\ell=\frac{U_\ell^{\rm hom}}{U_\ell}.
\tag{10.1}
$$


Thus the normalized quantity is established prior work; the present claim is its exact global feasible set and finite-layer attainability under the declared hypotheses.

Yagi–Yunes [YY13] is a broad scientific comparison for the scientific problem of relating internal structure, inertia, and tidal response. Its relativistic near-universality for selected neutron-star and quark-star equations of state has different assumptions and observational applications. The present theorem provides exact restrictions in a larger Newtonian density class but does not replace its relativistic results.

Recent bounds on dynamical Love coefficients from passivity and surface impedance [MS26], and the related CompactHedron work [ALSS26], concern frequency-expansion or mode-spectral moments at fixed angular degree. Those are distinct from the background radial density moments used here. We do not infer novelty merely from that terminological difference; the source audit compares the actual formulas and assumptions.

# References

[R20] C. Ragazzo. The theory of figures of Clairaut with focus on the gravitational modulus: inequalities and an improvement in the Darwin–Radau equation. *São Paulo Journal of Mathematical Sciences* 14 (2020), 1–48. DOI: [10.1007/s40863-019-00162-3](https://doi.org/10.1007/s40863-019-00162-3). Author version: [arXiv:1811.07759v2](https://arxiv.org/html/1811.07759v2), revised 13 March 2022.

[CSLL14] T. K. Chan, Y.-H. Sham, P. T. Leung, L.-M. Lin. Multipolar universal relations between f-mode frequency and tidal deformability of compact stars. *Physical Review D* 90 (2014), 124023. DOI: [10.1103/PhysRevD.90.124023](https://doi.org/10.1103/PhysRevD.90.124023). Author version: [arXiv:1408.3789](https://arxiv.org/abs/1408.3789).

[YL17] K. L. S. Yip, P. T. Leung. Tidal Love numbers and moment–Love relations of polytropic stars. *Monthly Notices of the Royal Astronomical Society* 472 (2017), 4965–4981. DOI: [10.1093/mnras/stx2363](https://doi.org/10.1093/mnras/stx2363). Author version: [arXiv:1709.02469v1](https://arxiv.org/html/1709.02469v1).

[DM18] C. Damiani, S. Mathis. Influence of stellar structure, evolution, and rotation on the tidal damping of exoplanetary spin-orbit angles. *Astronomy & Astrophysics* 618 (2018), A90. DOI: [10.1051/0004-6361/201732538](https://doi.org/10.1051/0004-6361/201732538). Appendix B contains the all-degree two-layer response.

[CMS23] A. Consorzi, D. Melini, G. Spada. Relation between the moment of inertia and the $k_2$ Love number of fluid extra-solar planets. *Astronomy & Astrophysics* 676 (2023), A21. DOI: [10.1051/0004-6361/202346352](https://doi.org/10.1051/0004-6361/202346352). Author version: [arXiv:2307.03583v1](https://arxiv.org/html/2307.03583v1).

[MT98] C. Murali, S. Tremaine. Linear response of galactic haloes to adiabatic gravitational perturbations. *Monthly Notices of the Royal Astronomical Society* 296 (1998), 749–762. DOI: [10.1046/j.1365-8711.1998.01453.x](https://doi.org/10.1046/j.1365-8711.1998.01453.x). Its introduction credits earlier fluid power-law responses to Lynden-Bell (1985); that earlier chapter was not independently checked in full for this study.

[YY13] K. Yagi, N. Yunes. I-Love-Q: unexpected universal relations for neutron stars and quark stars. *Science* 341 (2013), 365–368. DOI: [10.1126/science.1236462](https://doi.org/10.1126/science.1236462). Author version: [arXiv:1302.4499v3](https://arxiv.org/html/1302.4499v3), incorporating the correction discussed in the 2014 erratum, DOI: [10.1126/science.1250349](https://doi.org/10.1126/science.1250349).

[MS26] D. McLoughlin, M. P. Solon. Bounds on Love Numbers and Quasinormal Modes from the Surface Impedance. [arXiv:2611.33285v1](https://arxiv.org/html/2611.33285v1), 24 November 2026. Preprint; no formal publication was verified in this study.

[ALSS26] T. Apostolidis, A. Longo, B. Salehian, L. Santoni. Toward the CompactHedron: Bounds on Neutron Stars from Microscopic Principles. [arXiv:2609.36025v1](https://arxiv.org/html/2609.36025v1), 2026. Preprint; no formal publication was verified in this study.
