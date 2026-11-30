# Pressure variation and force error near circular toroidal foliations in three dimensions

## Abstract

The magnetic energy needed to sustain a pressure difference depends on the geometry of the prescribed magnetic surfaces. Consider a toroidal shell whose entire foliation is a dimensionless $C^3$ perturbation of size $\varepsilon$ of concentric circular tori. Every smooth static ideal-MHD equilibrium tangent to those leaves satisfies
$$
     R_0^3\,\operatorname{osc}p\ \le\ C\varepsilon E_{\rm mag},
     \qquad E_{\rm mag}=(2\mu _0)^{-1}\int_\Omega |B|^2\,dx .
$$
Here $R_0$ is the reference major radius and $C$ depends only on the two reference radius ratios. The pressure can vary nonmonotonically and can concentrate its change at either boundary. No bound on current enters the estimate. For trial fields whose magnetic field and current are tangent to the leaves, the sharp limiting uniform relative force error is an explicit function of outer radius and pressure direction. A transverse magnetic-energy identity gives a finite-perturbation error estimate of square-root order. Explicit fields also distinguish the two tangency hypotheses. With only magnetic tangency the sharp strong-norm bound fails on thin shells, and bounded-energy fields can reproduce the prescribed pressure force against every smooth compactly supported test on any reference shell.

## 1. Geometry, units and results

Scale lengths by $R_0$. Fix $0<t_-<t_+<1$, $I=[t_-^2,t_+^2]$, and use the dimensionless leaf label $s=r^2$. The reference embedding of $I\times\mathbb T^2$ is
$$
  X_0(s,\theta,\phi)=\bigl(R\cos\phi,R\sin\phi,r\sin\theta\bigr),
       \qquad R=1+r\cos\theta,\quad r=\sqrt{s}.
$$
Let $X$ be a smooth embedding of the same closed parameter domain with
$\|X-X_0\|_{C^3}\le\varepsilon$. Its angular dependence is unrestricted. All suprema on the shell include both boundaries. The hypothesis specifies a transverse parametrization of every leaf. A distance between outer boundaries alone does not supply these data.

For any $B_*>0$, write $B$ for the physical field divided by $B_*$, $P=\mu _0p/B_*^2$ up to an additive constant, and
$\mathcal E=\int_\Omega |B|^2\,dx$ in scaled coordinates. The equilibrium equation is $(\operatorname{curl}B)\times B=\nabla P$, with $P=P(s)$. For a trial field that is divergence free and has both $B$ and $\operatorname{curl}B$ tangent to each leaf, define
$$
 \mathfrak r(s)=\max_{\Sigma_s}\frac{|(\operatorname{curl}B)\times B-\nabla P|}
                                           {|\nabla s|},
 \qquad \mathcal R_1=\int_I\mathfrak r(s)\,ds .
$$
These definitions allow $P'$ to vanish. If $P'$ has fixed nonzero sign $\tau$, set $\rho_s=\mathfrak r(s)/|P'(s)|$ and $\rho=\max_I\rho_s$. This is the relative error of the complete force vector.

**Theorem 1.** There are $C<\infty$ and $\varepsilon_0>0$, depending only on $t_-,t_+$, for which every such trial field and every prescribed $C^1$ pressure satisfy
$$
       \operatorname{osc}_I P\ \le\ C\bigl(\mathcal R_1+\varepsilon\mathcal E\bigr)
                       \qquad(0\le\varepsilon\le\varepsilon_0).                 \tag{1}
$$
In particular, a smooth exact equilibrium with $B$ tangent satisfies the dimensional estimate in the abstract. Indeed, wherever $B\ne0$, the tangential part of its force vanishes only if its current is tangent. At points of the zero set this follows by continuity from its complement or from the field vanishing on an open set. Thus (1) applies to all such exact fields. Any pressure difference between any two prescribed leaves, including the two boundaries, is bounded by the same right hand side. At fixed nonzero pressure difference this gives an energy lower bound of order $1/\varepsilon$.

**Theorem 2.** Fix a smooth pressure on $I$ with $\min_I|P'|>0$. For every family $X_\varepsilon\to X_0$ as above and every corresponding sequence of double-tangent solenoidal trials with $\varepsilon\mathcal E_\varepsilon\to0$,
$$
 \liminf_{\varepsilon\to0}\rho_\varepsilon\ \ge\
 e_\tau(t_+),\qquad
 e_+(t)=\frac{t^2(9-t^2)^2}{54-27t^2+36t^4+t^6},
 \qquad e_-(t)=\frac{2t}{1+t^2}.                                               \tag{2}
$$
For every such geometric family there are fields of uniformly bounded energy reaching the right hand side in the limit. Both harmonic coefficients can be chosen nonzero. No uniform bound on $\operatorname{curl}B_\varepsilon$ or on transverse derivatives of the coefficients is required for the lower bound. For $0<\varepsilon(\mathcal E+\operatorname{osc}P)\le1$ a quantitative version is
$$
 \rho\ \ge\ e_\tau(t_+)-C_{I,P}
              \sqrt{\varepsilon(\mathcal E+\operatorname{osc}P)} .              \tag{3}
$$
The constants in (3) allow the pressure profile to be fixed. In (1) they are independent of that profile. Sharpness in (2) concerns the value of the limiting force error. The argument below gives the stability rate in (3) and the necessary energy scale in (1). The sharp stability rate and the matching axisymmetric equilibrium for variable pressure are proved separately. [Sharp force-error rate](sharp-force-error-rate.md) · [Exact boundary layer](exact-boundary-layer.md)

## 2. The weighted harmonic forms under perturbations of the foliation

Let $a,b$ be angular indices, $h_{ab}=X_a\cdot X_b$, $J=|\det(X_s,X_\theta,X_\phi)|$, and $A^{ab}=Jh^{ab}$. These are all evaluated in the same fixed angular charts. For a tangent field the two kinematic constraints become
$$
 d_\Sigma\omega=0,\qquad
 \partial_a(A^{ab}\omega_b)=0,\qquad
 B=h^{ab}\omega_b X_a,\quad \omega=B^\flat|_{\Sigma_s}.
$$
The first identity is normal-current tangency, and the second is three-dimensional solenoidality. The natural leaf measure is $J\,d\theta d\phi=dA_\Sigma/|\nabla s|$. We fix periods by using
$$
 \lambda_1=\frac{2s}{\sqrt{1-s}}\,d\theta,\qquad \lambda_2=d\phi .
$$
For $i=1,2$, solve on the periodic torus, with the ordinary coordinate mean of $u_i$ equal to zero,
$$
 \partial_a\bigl(A^{ab}(\lambda_{i,b}+\partial_b u_i)\bigr)=0,\qquad
 \omega_i=\lambda_i+d_\Sigma u_i,\qquad \xi_i=h^{ab}\omega_{i,b}X_a.           \tag{4}
$$
Uniform ellipticity gives existence and uniqueness by coercivity on mean-zero functions. Subtracting the periods of any closed form leaves an exact form. Applying (4) and uniqueness to its potential gives $B=c_i(s)\xi_i$ for all the fields under consideration. Conversely every such choice is solenoidal and has tangent current. On the circular shell these $\xi_i$ equal $\nabla s\times\nabla\phi=2r\,e_\theta/R$ and $\nabla\phi=e_\phi/R$. The first restricts to $2s\,d\theta/R$, whose angular average is $2s/\sqrt{1-s}$.

Here is the regularity needed for evaluating at moving points. Fix $p>2$. The coefficients $A-A_0$ have angular $W^{2,\infty}$ norm at most $C\varepsilon$, and $\partial_s(A-A_0)$ has angular $W^{1,\infty}$ norm at most $C\varepsilon$, uniformly up to the boundary. The same assertions hold for the metric factors of (4). Subtract the two equations (4) and apply periodic elliptic estimates to the mean-zero difference. In divergence form the source is the divergence of $-(A-A_0)(\lambda_i+d_\Sigma u_{i,0})$. Uniform $W^{1,p}$ estimates, followed by differentiating in the angles twice, give
$$
 \sup_s\|u_i-u_{i,0}\|_{W^{3,p}(\mathbb T^2)}\le C_p\varepsilon .
$$
Differentiating the difference equation once in $s$ introduces
$-(\partial_s A)\nabla_\Sigma(u_i-u_{i,0})$ in its divergence source and the corresponding derivatives of the preceding source. These quantities are $O(\varepsilon)$ in angular $W^{1,p}$. The same estimates give
$$
 \sup_s\|\partial_s(u_i-u_{i,0})\|_{W^{2,p}(\mathbb T^2)}
       \le C_p\varepsilon .
$$
Difference quotients in $s$ justify this differentiation, with one-sided quotients at the boundaries. The inverse is uniform because the Poincaré inequality and ellipticity hold on the same fixed torus. Two-dimensional Sobolev embedding now controls $\xi_i$, its first angular derivatives and its first transverse derivative in the supremum norm to $O(\varepsilon)$, after pullback by $X$.

Write $\beta_i=\xi_i^\flat$, $Q=cc^{\mathsf T}$, and set
$$
 G_{ij}=\xi_i\cdot\xi_j,\qquad
 D_{ij}=\tfrac12\bigl[d\beta_i(\xi_j,X_s)+d\beta_j(\xi_i,X_s)\bigr].
$$
One can replace $X_s$ by $\nabla s/|\nabla s|^2$, since their difference is tangent and $d_\Sigma\omega_i=0$. With $A:B=\sum_{ij}A_{ij}B_{ij}$, the Lorentz force is $f\nabla s$, with
$$
 f=D:Q-\tfrac12G:Q'.                                                          \tag{5}
$$
Indeed $((\operatorname{curl}B)\times B)^\flat=\iota_B dB^\flat$, and the terms $dc_i\wedge\beta_i$ evaluated on $(B,X_s)$ give $-G:Q'/2$. In particular $\mathfrak r=\max|f-P'|$. The estimates following (4) give
$$
 \|G-G_0\|_{C^1}+\|D-D_0\|_{C^0}\le C\varepsilon.                             \tag{6}
$$
Throughout the reference shell $G_0=\operatorname{diag}(4s,1)/R^2$. For small $\varepsilon$, both $G$ and $J$ have uniform positive lower and finite upper bounds. Thus for every angular point $G:Q\asymp |c|^2$, and $\int_I |c|^2ds\asymp\mathcal E$. This comparison also permits fields with zeros. In this normalization all constants depend only on the fixed reference interval and the angular charts.


## 3. Signed measurements and transverse magnetic energy

On a circular leaf let $l=1-r,\ L=1+r$. A direct cylindrical calculation gives
$$
 D_{0,11}=-(2+2/R)/R^2,\qquad D_{0,12}=D_{0,22}=0 .
$$
For the first set of points take radii $R_1=l,\ R_2=3d/2,\ R_3=L$, where
$$
 d=\frac{lL(l+L)}{l^2+lL+L^2},\qquad
 w_i^+=\frac{R_i^3/\prod_{j\ne i}(R_i-R_j)}
                 {\sum_k |R_k^3/\prod_{j\ne k}(R_k-R_j)|}.
$$
Use any fixed toroidal angle, taking the interior point on $0<\theta<\pi$. All points and weights depend smoothly on $s$ on the fixed compact interval. The three-point identities for degree-zero and degree-one interpolation give $\sum w_i^+R_i^{-3}=\sum w_i^+R_i^{-2}=0$. Hence $\sum w_i^+G_0=\sum w_i^+D_0=0$. Their sum is $e_+(r)>0$. To verify the normalization, put $g(R)=(R-d)/R^3$. The values at $l,L$ are a common positive $m$, and its sole interior stationary point $3d/2$ has value $M>m$. The residual of $2g/(M+m)$ takes the signed values $+e,-e,+e$ at the three points, $e=(M-m)/(M+m)$. Integrating it against the weights gives $\sum w_i^+=e$. Substitution gives the formula for $e_+$ in (2).

For the second set use radii $l,L$ and weights
$$
 (w_1^-,w_2^-)=\frac{(-l^2,L^2)}{l^2+L^2}.
$$
Their sum is $e_-(r)>0$, and $\sum w_i^-G_0=0$. Their $R^{-3}$ moment is negative, which gives the favorable sign
$$
       \sum_i w_i^-D_0:Q
       =\kappa(s)c_1^2,\qquad
       \kappa(s)=\frac{2(1/l-1/L)}{l^2+L^2}>0 .                                \tag{7}
$$
Both signed measures have total variation one. Transport each sample by its fixed parameter coordinates to $X(s,\theta_i(s),\phi_i)$. With $S_G=\sum w_iG$, $S_D=\sum w_iD$, (6) and the bounded derivatives of the trajectories and weights imply
$$
 \|S_G\|_{C^1(I)}\le C\varepsilon,\qquad
 \|S_D-S_{D,0}\|_{C^0(I)}\le C\varepsilon .                                    \tag{8}
$$
This use of the transverse derivative is essential even when $c'$ is arbitrarily large.

A separate estimate controls traces of the magnetic field. At one fixed angular coordinate $z_*$, put $q_*(s)=G(s,z_*):Q(s)$. Formula (5) gives the exact identity
$$
 q_*'=(\partial_s G+2D)(s,z_*):Q -2P'-2\bigl(f(s,z_*)-P'\bigr).
$$
At some $s_0$, $q_*(s_0)\le C\mathcal E$ by averaging. Integrate from $s_0$ to any $s$, taking the primitive of the signed pressure derivative before taking absolute values. Uniform positivity of $G(s,z_*)$ gives
$$
      \sup_I |Q|\le C\bigl(\mathcal E+\operatorname{osc}P+\mathcal R_1\bigr).   \tag{9}
$$
Neither a boundary condition nor a trace estimate for the current enters (9).

**Proof of Theorem 1.** Divide the positive-mass three-point measure by $e_+(r)$, giving mass one and bounded total variation. The cancellation estimates (8) still hold. On every subinterval $[a,b]\subset I$, integrate its weighted version of (5) in $s$. Integration by parts gives
$$
 |P(b)-P(a)|
 \le \int_a^b \frac{\mathfrak r(s)}{e_+(\sqrt s)}\,ds
       +C\varepsilon\!\left(\int_a^b|Q|\,ds+|Q(a)|+|Q(b)|\right).              \tag{10}
$$
The derivative of the mass-normalizing factor is included in $S_G'$. Substitute (9) and take the supremum over both endpoints. For $C\varepsilon<1/2$, the term involving $\varepsilon\operatorname{osc}P$ is absorbed on the left. This proves (1), including boundary-to-boundary pressure differences. In physical units $\mathcal E=2\mu_0 E_{\rm mag}/(B_*^2R_0^3)$ and $\operatorname{osc}P=\mu_0\operatorname{osc}p/B_*^2$. The factor 2 is absorbed in the geometric constant.

A cutoff version quantifies pressure gradients on interior shells. Take any nonnegative $\eta\in W^{1,\infty}_0(I)$ and a pressure of fixed sign $\tau=\operatorname{sgn}P'$. Combining the corresponding signed measure with (5), (7) and (8) yields
$$
 \int_I \eta\!\left[e_\tau(\sqrt s)|P'|-\mathfrak r
               + {\bf1}_{\tau=-}\kappa(s)c_1^2\right]ds
 \ \le\ C\varepsilon\int_I (\eta+|\eta'|)|c|^2\,ds .                           \tag{11}
$$
The sign follows by multiplying the weighted difference $P'-f$ by $\tau$. Formula (11) also quantifies the additional cost of a nonzero poloidal coefficient for outward-decreasing pressure. One may take $\eta=1$ on any compact interior interval to estimate its integrated pressure change. Formula (10) supplies the endpoints that a compactly supported cutoff omits.

## 4. Sharp limiting force error

For fixed nonnegative $\eta$ in (11) with $\int\eta|P'|>0$, dropping the nonnegative poloidal term gives
$$
 \rho\ge\frac{\int\eta e_\tau(\sqrt s)|P'|}{\int\eta|P'|}
       -\frac{C\varepsilon(\|\eta\|_\infty+\|\eta'\|_\infty)\mathcal E}
                    {\int\eta|P'|}.
$$
Take the limit along any sequence with $\varepsilon\mathcal E\to0$, then localize $\eta$ successively closer to the outer edge. The functions $2r/(1+r^2)$ and $e_+(r)$ increase strictly for $0<r<1$. For the latter, $M/m=(3+r^2)^3/[27(1-r^2)^2]$ increases there. This proves the lower half of (2).

There are two useful finite-perturbation estimates. Let $0<a\le |I|/4$ and use a smooth cutoff supported in an outer interval of width $O(a)$, of mass comparable to $a$ and with derivative $O(1/a)$. Formula (11) gives
$$
 \rho\ge e_\tau(t_+)-
    C_{I,P}\bigl(a+\varepsilon\mathcal E/a^2\bigr).                             \tag{12}
$$
Optimizing yields a cube-root loss when only the integral of $|Q|$ is used. The trace identity improves this bound for the full relative residual. Since $e_\tau(t_+)<1$, it suffices to treat $\rho\le1$. For monotone $P$ this gives $\mathcal R_1\le\operatorname{osc}P$. On the outer interval $[s_+-a,s_+]$, $s_+=t_+^2$, integrate (5) directly with the signed weights. The boundary terms are bounded using (9). Their size is at most $C\varepsilon(\mathcal E+\operatorname{osc}P)$. Since $\min_I|P'|>0$, division by the pressure change across this interval gives
$$
 \rho\ge e_\tau(t_+)-
    C_{I,P}\bigl(a+\varepsilon(\mathcal E+\operatorname{osc}P)/a\bigr).
$$
For sufficiently small $\varepsilon(\mathcal E+\operatorname{osc}P)$, choose $a$ proportional to its square root. For larger values up to one enlarge the constant and use $\rho\ge0$. This proves (3). A fixed shortfall below the limiting error thus requires magnetic energy of order at least $1/\varepsilon$.

To establish sharpness, first use the circular shell. Put $u=c_1^2,v=c_2^2$. Formula (5) becomes
$$
 \frac f{P'}=\frac{\mathcal A(s)}{R^2}+\frac{\mathcal C(s)}{R^3},\qquad
 \mathcal C=-\frac{2u}{P'},\quad v'=-2P'\mathcal A-4u-4su'.
$$
For $P'>0$, take $f/P'=2(R-d)/[(M+m)R^3]$. This fixes smooth $u>0$ and $v'$. Add a constant to the integral of $v'$ to keep $v>0$. The resulting single smooth field attains $e_+(\sqrt{s})$ on every leaf. For $P'<0$, take $\mathcal A=2l^2L^2/(l^2+L^2)$ and $\mathcal C=b>0$ constant. Then $u=-bP'/2>0$ and the same integration produces $v>0$. Its error differs from the optimal two-point value by at most $b/(1-t_+)^3$ on every leaf. The coefficients and their first derivatives have uniform bounds as $b\downarrow0$, and the integration constant for $v$ can be chosen uniformly.

For each circular trial use exactly the same coefficient functions $c_i(s)$ with the perturbed forms in (4). The resulting field is exactly divergence free and double tangent. By (5) and (6), the uniform change in its scalar force is at most $C\varepsilon(\|Q\|_\infty+\|Q'\|_\infty)$. The energies remain bounded, and $\min |P'|>0$ allows division. For the decreasing profiles we may take $b=\varepsilon$ for positive $\varepsilon$. The base meridional component is then bounded below by a positive multiple of $\sqrt\varepsilon$, whereas the deformation error in the field is $O(\varepsilon)$. Thus even the two nonzero components in the reference angular parametrization can be retained on sufficiently close shells. If a purely toroidal circular field is admitted, $b=0$ realizes the decreasing reference optimum exactly. At $t_+=1/2$ the two limiting relative errors are respectively $1225/3169$ and $4/5$. [Reference circular optimization](circular-shell-minimax.md)


## 5. What magnetic tangency alone permits

Both conclusions below use the same Euclidean circular shell and smooth fields. Use $r$ as the transverse variable, $n=e_r$, and $P_r=dP(r^2)/dr$.

**A strong-norm example on thin shells.** On $r\in[r_*-d,r_*+d]$, take an axisymmetric toroidal field $B=F e_\phi/R$, with
$$
       F^2=C-2\int_{r_*}^r R(\sigma,\theta)^2 P_\sigma\,d\sigma>0 .
$$
Solenoidality and magnetic tangency hold exactly. Direct differentiation gives
$(\operatorname{curl}B)\times B=-\nabla F^2/(2R^2)$. Its normal component equals $P_r$ everywhere. The remaining, meridional component of the relative error has supremum at most
$$
 \frac{2d\,r_+R_{\max}}{r_-R_{\min}^2}\,
                     \frac{\max|P_r|}{\min|P_r|},
 \qquad r_\pm=r_*\pm d,\quad R_{\min}=1-r_+,\quad R_{\max}=1+r_+.
$$
Indeed $\partial_\theta F^2=4\sin\theta\int_{r_*}^r\sigma R(\sigma,\theta)P_\sigma d\sigma$. With $r_*$ fixed and $P_r$ a nonzero constant, the bound tends to zero with $d$, while $e_\tau(r_+)$ tends to the strictly positive $e_\tau(r_*)$. Choose $d$ sufficiently small to obtain strict failure of the sharp value (2) for this larger class even in the complete force norm. Adding a sufficiently small constant multiple of $e_\theta/R$ preserves tangency and solenoidality, gives two nowhere-zero components, and preserves the strict inequality by continuity. For a fixed such shell the Piola pushforward of this example by $X\circ X_0^{-1}$ preserves solenoidality and tangency, and converges in $C^1$ to the reference field. The same strict comparison therefore holds for genuinely three-dimensional perturbations as well.

**Weak force relaxation on every reference shell.** For any smooth $P(r^2)$, solve
$$
 \partial_r(rR m)=-rR P_r
$$
with a sufficiently large positive integration constant to make $m=m(r,\theta)>0$ smoothly on the closed shell. Define
$$
 \psi_k=R\sqrt{2m}\,\frac{\sin(k\phi)}{k},\qquad
 B_k=\frac{\partial_\phi\psi_k}{R}\,e_\theta+
             \left(\sqrt m-\frac{\partial_\theta\psi_k}{r}\right)e_\phi .
$$
The two stream-function terms cancel in the divergence, and the additional toroidal component is independent of $\phi$. The fields are exactly tangent, uniformly bounded in $L^\infty$, and nowhere zero for large $k$. The leading physical components are $\sqrt{2m}\cos(k\phi)$ and $\sqrt m$. Consequently their Maxwell stresses satisfy
$$
    B_k\otimes B_k-\tfrac12|B_k|^2I
      \ \rightharpoonup\ -m\,n\otimes n\qquad\text{in }L^2 .
$$
This follows by testing the individual sine and cosine modes. Since $(n\cdot\nabla)n=0$ and $\operatorname{div}n=1/r+\cos\theta/R$, the divergence of the limiting stress equals $\nabla P$. Every smooth compactly supported vector test therefore sees the force error tend to zero. By compactness of $L^2$ into local $H^{-\delta}$, the errors converge strongly in local $H^{-1-\delta}$ for every $\delta>0$. This construction refutes a positive estimate in that weak topology for general magnetically tangent solenoidal trials. It does not imply strong force convergence on an arbitrary fixed thick shell.

## Scope and comparison

Sato and Abe's weighted harmonic representation and normal flux equation put steady Euler fields on given toroidal foliations into a two-coefficient form. Their Bernoulli sign corresponds to $-P$ in our convention. Their Theorems 1.7–1.9 and 1.11 give the structural input used here. We derived (4) in a prescribed-period gauge to control how the coefficients of (5) move with the entire foliation. The circular optimal residual is the reference computation from which the signed samples are transported. The additional estimates (8)–(11), the trace control and the limiting equality (2) concern perturbations in all three spatial dimensions. [Sato and Abe](https://arxiv.org/html/2608.11547v1#S1.SS3) · [Circular calculation and exact profiles](reconstruction-and-finite-witnesses.md)

Palumbo considered drift tangency and the associated geometric and isodynamic restrictions, including an axisymmetric construction. Our estimates assume scalar pressure and impose a geometrically specified family of magnetic leaves. They place a bound on pressure oscillation even when the magnetic strength varies freely along each leaf. They use neither quasisymmetry nor a near-axis expansion. The $C^3$ geometry bound measures the full embedding in units of $R_0$, including transverse derivatives. A small $C^4$ or $C^{4,\alpha}$ bound therefore suffices. A rigid translation can make this chosen comparison norm positive while the translated configuration retains its circular geometry. This only weakens the upper bound in (1). No conclusion about equilibrium from a single perturbed outer boundary is claimed. [Palumbo](https://www.princeton.edu/~vnd/Palumbo1968.pdf)
