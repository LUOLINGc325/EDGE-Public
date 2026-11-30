# The sharp boundary rate for the relative force error

Fix $0<t_-<t_+<1$, $I=[t_-^2,t_+^2]$, $s_-=t_-^2$, $s_b=t_+^2$, and a smooth prescribed $P$ with $\min_I|P'|>0$. Use the dimensionless geometry, magnetic energy $\mathcal E$, harmonic basis and complete relative force error $\rho$ of [Pressure variation and force error near circular toroidal foliations](near-circular-pressure-and-force.md), based on the concentric circular embedding $X_0$. Write $p=P'$, $b=|p|$, $\tau=\mathrm{sgn}\,p$ and $e(s)=e_\tau(\sqrt{s})$, where
$$
 e_+(t)=\frac{t^2(9-t^2)^2}{54-27t^2+36t^4+t^6},
 \qquad e_-(t)=\frac{2t}{1+t^2}.
$$

**Theorem.** For every smooth embedding with $\|X-X_0\|_{C^3}\le\varepsilon\le\varepsilon_0(I)$, and every smooth solenoidal field for which $B$ and $\mathrm{curl}\,B$ are tangent to its leaves,
$$
 \rho\ \ge\ e(s_b)-C_{I,P}\{\varepsilon(1+\mathcal E)
                          +\varepsilon\log(\mathrm e/\varepsilon)\}.             \tag{1}
$$
At $\varepsilon=0$ use the continuous limiting expression. For either pressure direction there are smooth embeddings $X_\eta$, each of whose leaves has no continuous rotational symmetry, with $c\eta\le\|X_\eta-X_0\|_{C^3}\le C\eta$, and smooth solenoidal double-tangent trials of uniformly bounded energy, such that
$$
        \rho(X_\eta,B_\eta,P)\ \le\ e(s_b)-c_{I,P}\eta\log(1/\eta)               \tag{2}
$$
for all sufficiently small $\eta>0$. Both harmonic coefficients of these trials are nonzero. In particular the worst downward displacement has order $\varepsilon\log(1/\varepsilon)$ at bounded energy, with a fixed energy cap large enough to include the displayed trials. A linear estimate fails even on the intermediate, axisymmetric family used below.

## 1. A cancellation after toroidal averaging

Use the basis of the cited paper, normalized by the cohomology classes $\lambda_1=2s(1-s)^{-1/2}d\theta$, $\lambda_2=d\phi$. Its force identity and reference matrices are
$$
 B=c_i(s)\xi_i,\quad Q=cc^{\mathsf T}=\begin{pmatrix}u&w\\w&v\end{pmatrix},
 \quad f=D:Q-\tfrac12 G:Q',\quad
 G_0=\operatorname{diag}(4s,1)/R^2,\quad D_{0,11}=-(2+2/R)/R^2,                \tag{3}
$$
where the other entries of $D_0$ vanish. The full Lorentz force is $f\nabla s$. The cited paper proves uniform $O(\varepsilon)$ control of $G-G_0$ in $C^1$ and $D-D_0$ in $C^0$.

Let a bar denote average in the *reference angular coordinate* $\phi$ at fixed $s,\theta$. Then
$$
                         \|\overline G_{12}\|_\infty\le C_I\varepsilon^2.       \tag{4}
$$
Here and throughout $G$ is pulled back by the embedding at which it is evaluated. To verify the quadratic remainder, fix $0<\alpha<1$. At each $s$ write $A=Jh^{-1}$, with $h$ the tangential metric and $J$ the volume density. The coefficients depend smoothly on the first jets of the embedding as $C^{1,\alpha}(\mathbb T^2)$ functions, with uniform local bounds from $C^3$. The periodic map $-\partial_a A^{ab}\partial_b$ is invertible from mean-zero $C^{2,\alpha}$ to mean-zero $C^{0,\alpha}$, with a uniform inverse near the compact reference family. Its inverse depends smoothly on $A$ by the inverse-operator identity. Applying it to $\partial_a(A^{ab}\lambda_{i,b})$ gives the potentials of the weighted harmonic forms. Consequently $X\mapsto G(s,\cdot)$ has a first variation with a uniform $O(\|X-X_0\|_{C^3}^2)$ remainder in the supremum norm.

Let $T_\gamma X(s,\theta,\phi)=\mathrm{Rot}_{-\gamma}X(s,\theta,\phi+\gamma)$, where the rotation is about the reference axis. This action fixes $X_0$ and translates the argument of $G(X)$ by $\gamma$, by invariance and uniqueness of the normalized harmonic representatives. Thus the toroidal average of the linear term at $X_0$ is its first variation in the direction $\int T_\gamma(X-X_0)\,d\gamma/(2\pi)$. This last direction gives a family of equivariant embeddings through $X_0$. On every nearby equivariant embedding, the physical azimuth $\psi=\phi+\gamma_0(s,\theta)$ has $d_\Sigma\psi$ in the second prescribed period class. The field $\nabla\psi$ is the corresponding toroidal harmonic field. The meridional field $\nabla s\times\nabla\psi$ is solenoidal, its current is toroidal, and the leaf restriction of its dual has zero toroidal period and nonzero meridional period. A scalar depending on $s$ normalizes its latter period. The two fields are pointwise orthogonal, so $G_{12}=0$ along every such family. The averaged linear term vanishes, proving (4). Only the undifferentiated estimate (4) is needed.

## 2. Contact measurements on the outer interval

If $\Delta=e(s_b)-\rho>0$, then $\rho<1$. Fix $\theta_*$ and write $G_*=\bar G(s,\theta_*)$, $q_*=G_*:Q$, and $M=1+\mathcal E$. Positivity gives $q_*\asymp |Q|$, $\int_I|Q|\le C\mathcal E$. The exact identity
$$
 q_*'=(G_*'+2\bar D(s,\theta_*)):Q-2\bar f(s,\theta_*)
$$
gives $\sup|Q|+\sup|q_*'|\le C_{I,P}M$. Indeed $|\bar f|\le2b$, and integration from a point with $q_*\le C\mathcal E$ first bounds $\sup q_*$, after which the identity bounds $\sup|q_*'|$.

Set $l=1-\sqrt{s}$, $L=1+\sqrt{s}$ and $m=3lL(l+L)/(2(l^2+lL+L^2))$. Use circles of fixed $\theta=\pi,0$ for $l,L$, respectively, and, when needed, the upper-half angular coordinate of the reference radius $m$. The circles and their weights vary smoothly in $s$. For increasing pressure define the smooth positive $U=U(s)$ by the reference optimizer
$$
        h_*(s,R)=A_*(s)R^{-2}-2U(s)/(p(s)R^3).
$$
Here $h_*$ is the increasing-pressure Chebyshev solution of the cited paper. Explicitly, with $d_{\rm c}=2m/3$, $g=(R-d_{\rm c})/R^3$, one has $A_*=2/[g(m)+g(l)]$ and $U=pA_*d_{\rm c}/2$. Its residual $1-h_*$ at $l,m,L$ is $e,-e,e$. For decreasing pressure put $U=0$.

For increasing pressure take three signed measurements. The first, $\mu_L$, has weights $(l^2,-m^2)/(l^2+m^2)$ at $l,m$. The second, $\mu_R$, has weights $(-m^2,L^2)/(m^2+L^2)$ at $m,L$. Both have total variation one, annihilate $R^{-2}$, and have opposite nonzero $R^{-3}$ moments. The third, $\mu_0$, is their convex combination with zero $R^{-3}$ moment. It still has total variation one because the two contributions at $m$ have the same sign. For decreasing pressure use the single measurement with weights $(-l^2,L^2)/(l^2+L^2)$ at $l,L$. Its mass is $e$, it annihilates $R^{-2}$, and its $R^{-3}$ moment is negative. In each case the weights act on the toroidal averages.

For any of these measurements put $S_G=\mu(\bar G)$, $S_D=\mu(\bar D)$, $d_\mu=-2\mu(R^{-3})$. By (3), the baseline $S_D:Q$ is $d_\mu u$, with error $O(\varepsilon M)$ for the actual embedding. The reference $S_G$ vanishes. Thus $\|S_G\|_{C^1(I)}\le C\varepsilon$. Uniform positivity gives $(G_*)_{22}\ge c_I>0$ even if the toroidal field coefficient vanishes. Eliminate the second diagonal coefficient by setting
$$
 \lambda=\frac{(S_G)_{22}}{(G_*)_{22}},\qquad H=S_G-\lambda G_*,\qquad
 Z_\mu=-\frac{\tau}{2}\{H_{11}(u-U)+2H_{12}w\}.
$$
We have $H_{22}=0$, $\|\lambda\|_{C^1}+\|H\|_{C^1}\le C\varepsilon$, and $\|H_{12}\|_\infty\le C\varepsilon^2$ by (4). In particular
$$
 |Z_\mu|\le C\varepsilon |u-U|+C\varepsilon^2M,\qquad
 Z_\mu'=-\tfrac{\tau}{2}S_G:Q'+O(\varepsilon M).                              \tag{5}
$$
For the derivative use $G_*:Q'=q_*'-G_*':Q$, which is bounded by $CM$. The derivative of $H_{11}U$ is $O_{I,P}(\varepsilon)$, and derivatives of $H$ multiply $Q$, whose size is bounded by $CM$.

Since $b\rho\ge\tau\mu(p-\bar f)$, the force identity gives
$$
              Z_\mu'\ \ge\ b[\mu(1)-\rho]-\tau d_\mu u-C\varepsilon M.          \tag{6}
$$
For increasing pressure, all three measures are supported with the signs of the optimal reference residual, so $b\mu(1)-d_\mu U=b e$. The right side of (6) is $b(e-\rho)-d_\mu(u-U)-C\varepsilon M$. Here $d_{\mu_L}<0$, $d_{\mu_R}>0$, and $d_{\mu_0}=0$. For decreasing pressure, its right side is $b(e-\rho)+d_\mu u-C\varepsilon M$, with $d_\mu>0$. All nonzero slopes have absolute value bounded below on the fixed interval.

Let $J$ be the closed outer interval of length $\min(|I|,\Delta/[2\max_I|e'|])$. It has length at least $c_I\Delta$ and $e-\rho\ge\Delta/2$ on it. We may assume $\Delta>K\varepsilon M$, where $K=K_{I,P}$ is a sufficiently large constant. For increasing pressure, (6) gives $Z_{\mu_0}'\ge c\Delta$ throughout $J$. All zeros of $u-U$ in $J$ are in the band $|Z_{\mu_0}|\le C\varepsilon^2 M$ by (5). The inverse image of this band is an interval of length at most $C\varepsilon^2M/\Delta$, possibly empty. Its complement has at most two intervals, and $u-U$ has a fixed strict sign on each. There we choose $\mu_L$ if $u>U$ and $\mu_R$ if $u<U$. For decreasing pressure, $u=c_1^2\ge0$ throughout, and we use its single measurement on all of $J$.

On each resulting sign interval, (5) and (6) yield
$$
       Z_\mu'\ \ge\ c\{\Delta+|Z_\mu|/\varepsilon\},\qquad |Z_\mu|\le C\varepsilon M.
$$
Indeed the signed $u-U$ cost is at least $c|u-U|$. Using (5) then costs at most $C\varepsilon M$, absorbed by the choice of $K$. The function $y\mapsto\mathrm{sgn}(y)\log(1+|y|/(\varepsilon\Delta))$ has derivative $1/(\varepsilon\Delta+|y|)$, including at zero. Composition with $Z_\mu$ therefore bounds each such interval's length by $C\varepsilon\log(1+CM/\Delta)$. Summing gives
$$
 c\Delta\le |J|\le C\varepsilon\log(1+CM/\Delta)+C\varepsilon^2 M/\Delta .
$$
When $\Delta>K\varepsilon M$, this implies $\Delta\le C\varepsilon\log(\mathrm e/\varepsilon)$. The complementary case gives $\Delta\le K\varepsilon M$. This proves (1).

## 3. Realizing the logarithmic loss

Work first in physical cylindrical coordinates on a neighborhood of the circular shell. Write $R=1+r\cos\theta$, $Z=r\sin\theta$, and set
$$
 H_0(r,\theta)=-\tfrac14+\tfrac12 r\cos\theta\log r+\tfrac14r^2\cos^2\theta,
 \qquad s_\eta=r^2+\eta H_0(r,\theta).
$$
The neighborhood is bounded away from $r=0$ and $R=0$. The identity $4(r\partial_r H_0-H_0)=R^2$ gives, exactly,
$$
 |\nabla s_\eta|^2=4s_\eta+\eta R^2+\eta^2|\nabla H_0|^2,\qquad
 \Delta^*s_\eta=2+2/R+\eta\Delta^*H_0,\quad
 \Delta^*=\partial_{RR}-R^{-1}\partial_R+\partial_{ZZ}.                         \tag{7}
$$
Inverting $s_\eta(r,\theta)=s$ for $r$ gives an axisymmetric embedding of $I\times\mathbb T^2$ at $C^3$ distance comparable to $\eta$ from $X_0$. The lower comparison follows already at $\theta=\pi/2$, where $H_0=-1/4$.

For any profiles $u,v>0$ use the actual field
$$
 B=\sqrt u\,\nabla s_\eta\times\nabla\phi+\sqrt v\,\nabla\phi .
$$
It is solenoidal, both field and current are tangent, and its scalar Lorentz coefficient is
$$
 f=-[u\Delta^*s_\eta+\tfrac12u'|\nabla s_\eta|^2+\tfrac12v']/R^2.
$$
Given a bounded $A(s)$, choose
$$
 v(s)=V-4su(s)-2\int_{s_-}^s p(\sigma)A(\sigma)\,d\sigma .
$$
In both constructions below $V$ can be fixed independent of $\eta$ to keep $1\le v\le C$. From (7),
$$
 \frac{f}{p}=\frac{A}{R^2}-\frac{2u}{pR^3}-\frac{\eta u'}{2p}
                      +O_{I,P}(\eta |u|+\eta^2|u'|).                            \tag{8}
$$
The angular radius on the displaced leaf differs from $1+\sqrt{s}\cos\theta$ by $O(\eta)$. In each use of (8) below $A,u$ are uniformly bounded and $|u'|\le C/\eta$, so the reference radius may be used on the right with error $O(\eta)$.

For increasing pressure let $U,A_*$ be the smooth reference optimizer from §2. Fix $0<d_0<1/2$ and put
$$
 k=\frac{2p(s_b)}{U(s_b)},\qquad d(s)=d_0\exp[-k(s_b-s)/\eta],\qquad
 u=U(1-d),\qquad A=A_*(1-d).
$$
Then $-\eta u'/(2p)=d+O(\eta)$ uniformly because $kU(s)/(2p(s))$ equals one at $s_b$, and $(s_b-s)d(s)\le C\eta$. Consequently $f/p=d+(1-d)h_*+O(\eta)$, giving $\rho_s\le e(s)-e(s)d(s)+C\eta$.

For decreasing pressure let $A_0=2l^2 L^2/(l^2+L^2)$, so that $h_0=A_0/R^2$ has reference error $e(s)$. Choose a fixed $\gamma>0$ so small that $2\gamma/(1-t_+)^3\le\tfrac12\min_I e$. Take the same $d(s)$ with $k=2/\gamma$, and put $u=\gamma b d$, $A=(1-d)A_0$. Now $-\eta u'/(2p)=d+O(\eta)$, while $-2u/p=2\gamma d$. Formula (8) gives $\rho_s\le(1-d)e(s)+2\gamma d/(1-t_+)^3+C\eta\le e(s)-\tfrac12(\min e)d+C\eta$. Both constructed fields have uniformly bounded magnetic energy.

Since $\min_I e'>0$, for either pressure direction these estimates give constants $a_1,a_2>0$ such that, with $x=s_b-s$,
$$
 e(s_b)-\rho \ \ge\ \inf_{x\ge0}\{a_1x+a_2 e^{-kx/\eta}\}-C\eta
   =\frac{a_1\eta}{k}\{1+\log(a_2k/(a_1\eta))\}-C\eta
$$
for small $\eta$. This proves (2) on the axisymmetric family.

Finally add the Cartesian displacement $\eta^2 e_Z\cos(3\phi)$ to its embedding and keep the same coefficient functions in the period-normalized harmonic basis for the new geometry. In the axisymmetric embedding the meridional coefficient in that basis is $\sqrt u$ times a uniformly $C^1$-bounded period ratio, bounded away from zero. The other coefficient is $\sqrt v$. Thus $Q=O(1)$ and $Q'=O(1/\eta)$. For the decreasing profile this also follows directly from $(\sqrt u)'/\sqrt u=b'/(2b)+k/(2\eta)$. The uniform estimates behind (3), obtained by subtracting the two leaf equations and their transverse derivatives, give
$$
 \|G_X-G_Y\|_{C^1}+\|D_X-D_Y\|_{C^0}\le C\|X-Y\|_{C^3}
$$
for two smooth embeddings in a fixed small $C^3$ neighborhood of $X_0$. The transferred field is solenoidal and double-tangent, and its scalar force changes by $O(\eta^2)(|Q|+|Q'|)=O(\eta)$. Its energy remains bounded, so (2) holds on the displaced family.

Each new leaf has a threefold symmetry about the reference axis. Its meridional sections at $\phi=0,\pi/3$ are vertically shifted by opposite nonzero amounts, excluding continuous rotations about that axis. A compact torus has no second continuous rotation axis in this situation. Indeed every symmetry fixes its area centroid, and conjugating a different putative axis by the threefold rotation would produce two distinct continuous axes through that point. The closure of the rotations they generate is $\mathrm{SO}(3)$. The orbit of any leaf point distinct from the centroid would then be a sphere contained as an open and closed subset of the connected embedded leaf. This excludes the torus and completes the proof.
