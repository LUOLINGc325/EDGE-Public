# A quadratic pressure obstruction near noncircular toroidal foliations

Use the dimensionless shell, leaf pressure $P(s)$, integrated force residual $\mathcal R_1$, energy $\mathcal E=\int |B|^2$, and a smooth embedding $X:I\times\mathbb T^2\to\mathbb R^3$ as in [the circular estimate](near-circular-pressure-and-force.md). The closed interval $I$ stays away from the magnetic axis. Trial fields are solenoidal and both the field and its curl are tangent to the leaves. An exact equilibrium tangent to the leaves has this latter property by force balance and continuity.

Let $X_0$ be a regular toroidal shell of revolution about the $z$ axis. Its meridian is an embedded family in $R>0$, parametrized once around by $\theta$, with physical azimuth $\phi$. Use $H=\Delta^*s=s_{RR}+s_{zz}-s_R/R,\ Y=s_R^2+s_z^2,\ W=R^2$ on any shell of revolution. Introduce the projection on embeddings
$$
   (\Pi X)(s,\theta,\phi)=\int_0^{2\pi}
           {\rm Rot}_{-\alpha}X(s,\theta,\phi+\alpha)\,\frac{d\alpha}{2\pi},
   \qquad \delta=\|X-\Pi X\|_{C^3}.
$$
Assume $\|X-X_0\|_{C^3}\le\varepsilon_0$ for a small constant depending on $X_0$. The comparison uses the parametrization of the entire foliation. The mean geometry $\bar X=\Pi X$ is an embedded shell of revolution. It can have a smooth azimuthal shift depending on $s,\theta$.

**Theorem.** Suppose $W,1,Y,H$ are linearly independent on every meridian of $X_0$. Then
$$
       \operatorname{osc}_I P\le C_{X_0}
                      \bigl(\mathcal R_1+\delta^2\mathcal E\bigr).                 \tag{1}
$$
The condition holds throughout a $C^3$ neighborhood among shells of revolution of every fixed compact shell of concentric homothetic noncircular ellipses, of any fixed nonzero eccentricity and tilt. The three-dimensional perturbations in (1) may have all angular modes. An exact equilibrium at fixed nonzero pressure difference thus requires energy at least of order $\delta^{-2}$. Attainment of the quadratic bound remains open. In the axisymmetric subfamily (1) gives constant pressure exactly.

A second version covers references of lower rank. Suppose $X_0$ admits a meridional signed measure $\mu_s$ of mass one annihilating $1/W,Y/W,H/W$. Assume uniformly bounded total variation. Either a $C^1$ density on a fixed angular chart or a finite sum of point masses on $C^1$ trajectories with $C^1$ weights suffices for the regularity below. Then
$$
       \operatorname{osc}_I P\le C_{X_0,\mu}\{\mathcal R_1+
       [\|\Pi X-X_0\|_{C^3}+\delta^2]\,\mathcal E\}.                            \tag{2}
$$
In particular (2) applies to a reference circular shell with its three-point witness and to the noncircular parallel curves below. The linear power for general perturbations of circles is attained by the rotationally invariant construction in [the exact sharpness note](exact-boundary-layer.md).

## Averaging the geometric force coefficients

Fix angular periods $d\theta,d\phi$. Write $h_{ab}=X_a\cdot X_b$, $J=|\det(X_s,X_\theta,X_\phi)|$, $A^{ab}=Jh^{ab}$. For each prescribed period $\lambda_i$ the normalized periodic corrector solves
$$
       \partial_a[A^{ab}(\lambda_{i,b}+\partial_b u_i)]=0,\qquad \int u_i=0.
$$
The two tangent representatives $\xi_i=h^{ab}(\lambda_{i,b}+\partial_bu_i)X_a$ give $B=c_i(s)\xi_i$. With $Q=cc^{\mathsf T}$, $\beta_i=\xi_i^\flat$,
$$
 G_{ij}=\xi_i\cdot\xi_j,\quad
 D_{ij}=\tfrac12[d\beta_i(\xi_j,X_s)+d\beta_j(\xi_i,X_s)],\quad
 (\operatorname{curl}B)\times B=f\nabla s,\quad f=D:Q-\tfrac12G:Q'.
$$
These are the weighted harmonic representation and its normal flux equation. [Sato and Abe, Theorems 1.7–1.9](https://arxiv.org/html/2608.11547v1#S1.SS3) · [signs and force identity](near-circular-pressure-and-force.md)

For a scalar coefficient array let $\langle\,\cdot\,\rangle$ denote the coordinate $\phi$ average. Control of the $Q'$ term uses the estimate
$$
 \|\langle G(X)\rangle-G(\bar X)\|_{C^1}
 +\|\langle D(X)\rangle-D(\bar X)\|_{C^0}\le C\delta^2.                          \tag{3}
$$
Here $C^1$ includes $s,\theta$. To verify the quadratic remainder write $X_t=\bar X+tV,\ V=X-\bar X,\ 0\le t\le1$. This segment stays in one elliptic neighborhood. The derivatives $\dot A,\ddot A$ are bounded by $C\delta,C\delta^2$ in angular $W^{2,\infty}$, and their $s$ derivatives obey the same bounds in angular $W^{1,\infty}$. This follows since $A$ is a smooth function of the first derivatives of the embedding. After one and two differentiations of the corrector equation the divergence sources, up to sign, are
$$
       \dot A(\lambda_i+\nabla u_i),\qquad
       \ddot A(\lambda_i+\nabla u_i)+2\dot A\nabla\dot u_i .
$$
The torus inverse on zero-mean functions has uniform elliptic estimates. Differentiation of those equations once in $s$ also differentiates $A$ on the left, giving an extra divergence source $(\partial_s A)\nabla\partial_t^j u_i$. Consequently, for $p>2$ and $j=1,2$,
$$
 \sup_s\bigl(\|\partial_t^j u_i\|_{W^{3,p}}+
              \|\partial_s\partial_t^j u_i\|_{W^{2,p}}\bigr)\le C_p\delta^j .
$$
These estimates follow first for difference quotients and then by uniqueness, including at the one-sided transverse endpoints. Sobolev embedding and the formulas for $G,D$ bound their second $t$ derivatives by $C\delta^2$ in $C^1,C^0$ respectively. The metric, the prescribed periods and the zero-mean normalization intertwine the action $X\mapsto{\rm Rot}_{-\alpha}X(s,\theta,\phi+\alpha)$ with ordinary angular translation on $G,D$. At $\bar X$ the first variation is linear in $V$, and its $\phi$ average is therefore its value on $\Pi V=0$. Taylor's formula proves (3).

On the mean geometry use physical azimuth $\Phi$. The two fixed-period fields are $k(s)\nabla s\times\nabla\Phi,\ \nabla\Phi$ for a smooth nonzero $k$ normalizing the meridional period. Indeed the angle shift has zero meridional winding and adding its exact differential preserves the periods. The other field has zero toroidal period. The three possibly nonzero coefficients are
$$
    G_{22}=1/W,\qquad G_{11}=k^2Y/W,\qquad
    D_{11}=-k^2H/W-kk'Y/W .
$$
Thus regularity of the weight in case (1) uses only three derivatives of the mean embedding. On its meridian set $v=(1,1/W,Y/W,H/W)^{\mathsf T}$, $M_s=\int vv^{\mathsf T}\,d\theta/(2\pi)$, and take
$$
    d\mu_s=v^{\mathsf T}M_s^{-1}(1,0,0,0)^{\mathsf T}\,d\theta/(2\pi).
$$
The least eigenvalue has a uniform positive lower bound on the reference by independence and compactness, hence also on the mean geometry by $C^3$ closeness. Both the density and its $s$ derivative stay bounded, since $v$ and $\partial_s v$ do. The unit-mass measure kills the three mean columns. For (2) keep the given reference measure. The first-variation estimates above compare the mean and reference columns with error $O(\|\bar X-X_0\|_{C^3})$ in the same two norms.

Integrate the averaged columns against $\mu_s$, obtaining $S_G,S_D$. By (3), $\|S_G\|_{C^1(I)}+\|S_D\|_{C^0(I)}\le C b$ with $b=\delta^2$ in (1) or $b=\|\bar X-X_0\|_{C^3}+\delta^2$ in (2). The derivative includes moving meridional samples where applicable. At any fixed angular point $z_*$, $q=G(s,z_*):Q$ obeys $q'=(G_s+2D):Q-2P'-2(f-P')$. The two reference fields are uniformly linearly independent at every point, which persists on nearby shells. Hence $q\asymp|Q|$, $\int_I |Q|\asymp\mathcal E$. Integrating the identity from a point of average-size $q$ gives $\sup|Q|\le C(\mathcal E+\operatorname{osc}P+\mathcal R_1)$. Integrate the weighted force identity on any interval $[a,d]\subset I$, and integrate $S_G:Q'$ by parts. Its two boundary terms and the integrals of $S_D:Q,S_G':Q$ give
$$
 |P(d)-P(a)|\le C\mathcal R_1+Cb(\mathcal E+|Q(a)|+|Q(d)|).
$$
The trace bound and absorption prove (1)–(2) at both boundaries for arbitrary smooth pressure profiles.

## All concentric homothetic ellipses

Let $s=a x^2+2c x y+b y^2$, $x=R-A,\ y=z-z_0,\ A>0$, with its quadratic form positive definite. Write $d=a-c^2/b>0,\ y'=y+(c/b)x$, so that $s=d x^2+b(y')^2$. Take $0<s_-<s_+$ with $\sqrt{s_+/d}<A$. At each $R$ pair the two points with opposite $y'$. Their averages satisfy
$$
 \overline H=2(a+b-d)+2dA/R,\qquad
 \overline Y=4(b+c^2/b)s+
                 4[d^2-d(b+c^2/b)](R-A)^2 .
$$
Take four radii $R_i=A+\sqrt{s/d}\,t_i,\ t_i=-1,-1/2,1/2,1$, let $p(R)=\prod_i(R-R_i)$, and split each weight
$$
            w_i=\frac{R_i^3(R_i-2A)}{2A p'(R_i)}
$$
equally between the paired points. At a tip use the whole weight. The meridional measure has mass one and annihilates $1/W,Y/W,H/W$. Indeed for four nodes $\sum R_i^k/p'(R_i)$ is zero for $k=0,1,2$, one for $k=3$, and $\sum R_i=4A$ for $k=4$. These identities kill $R^{-3},R^{-2},(R-A)^2/R^2$ with the displayed weights. The nodes and weights are smooth on the entire shell. For example at $A=2,\sqrt{s/d}=1$ the weights are $(8,-45,125,-72)/16$, giving a force residual of at least $8/125$ times $|P'|$ in the scalar normal-force coefficient.

To verify the full-rank hypothesis of (1), the measure proves $W\notin\operatorname{span}(1,Y,H)$. For a noncircular ellipse, in a principal-axis angular parametrization $Y$ has a nonzero second harmonic and $R-A$ a nonzero first harmonic. The third harmonic of $RY$ is therefore nonzero. The functions $R$ and $RH=2(a+b)R-s_R$ have only harmonics of degree at most one. Any identity $\alpha+\beta Y+\gamma H=0$, multiplied by $R$, gives $\beta=0$. If $H$ were constant, $s_R$ would be proportional to $R$. The zero mean of $s_R$ and positive mean of $R$ force that proportionality constant to vanish. Positive definiteness rules out $s_R\equiv0$. This proves independence at all tilts and all nonzero eccentricities. The Gram matrix loses rank at the circular limit. The exact Solov'ev-type foliation $s=(R^2-1)^2+R^2z^2$ has $H=10W$, so it fails the displayed rank condition and admits $P'=-10$. [Direct reconstruction](reconstruction-and-finite-witnesses.md)

## An infinite-dimensional family of parallel curves

Let the reference meridians be the smooth parallel offsets of a positively curved closed plane curve in $R>0$, with label $s$ its signed Euclidean distance, increasing outwards. Take any compact regular shell of offsets of positive curvature contained in $R>0$. Assume the generating curve has no reflection symmetry across a horizontal line $z=z_*$. Every offset has the same property, since the inverse normal offset commutes with such reflections. Here $Y=1$ and $H=\kappa-n_R/R$, with outward normal $n$ and curvature $\kappa>0$. On the upper and lower graphs between the radial tips $l,L$ one has
$$
            (n_R/R)'=H/R,
$$
by $dn/d\ell=\kappa\,d(R,z)/d\ell$ in signed arclength. If the values of $H$ agreed on both graphs at every radius, the common left-tip datum $n_R(l)=-1$ would force the two $n_R$'s to agree. The graph slopes would then be opposite, implying reflection symmetry. Thus there is an interior radius $r$ with $\Delta=H_+(r)-H_-(r)\ne0$ on each leaf.

Around any leaf keep that $r$ fixed. Use the right tip $L(s)$ and the two points at radius $r$, with weights
$$
 w_L=\frac{L^2}{L^2-r^2},\qquad
 w_+=\frac{r^2(H_--H_L)}{(L^2-r^2)\Delta},\qquad
 w_-=-\frac{r^2}{L^2-r^2}-w_+ .
$$
They add to one and annihilate $1/W,H/W$. The three sample trajectories and weights are smooth on a small neighborhood. A finite compact cover and a smooth partition of unity patch these explicit certificates, producing the measures of (2). This condition involves the observed meridian alone. For an explicit class take support functions about $(A,z_0)$ of the form $h(\alpha)=h_0+\lambda\sin(2\alpha)+e(\alpha)$, where $\lambda\ne0$, $e$ is any smooth even periodic function, and $3|\lambda|+\|e+e''\|_\infty<h_0$. Then $h+h''>0$, and choosing $A$ sufficiently large keeps the curve in $R>0$. A horizontal reflection would require $h(\alpha)-h(-\alpha)=2(z_*-z_0)\sin\alpha$, which is incompatible with the nonzero second harmonic. Regular parallel offsets simply add their signed distance to $h$.

Smooth exact nonaxisymmetric equilibria with nested pressure tori are known, including analytic families connected to an axisymmetric equilibrium. On every regular leaf of such an axisymmetric limiting equilibrium with $P'\ne0$, the force identity gives $W\in\operatorname{span}(1,Y,H)$. This distinguishes that limit from the reference geometries of (1). The estimate restricts the energy and pressure difference on prescribed foliations. [Landreman](https://arxiv.org/abs/2609.26742) · [de Lacy and Sato](https://arxiv.org/abs/2611.16688)
