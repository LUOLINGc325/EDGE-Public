# A nonaxisymmetric family with no nonzero exact field and every pressure force in the weak closure

Fix $0<t_-<r_*<t_+<1$. Start from circular tori $X_0(r,\theta,\phi)$ with $R=1+r\cos\theta,\ z=r\sin\theta,\ \Phi=\phi$. The reference outward unit normal is $e_r$. Choose an integer $n\ge3$, set $h(\phi)=\cos(n\phi)$, and define an embedded torus and its family of Euclidean parallel offsets by
$$
  S_\eta=X_0(r_*,\theta,\phi)+\eta h(\phi)e_r,\qquad
  X_\eta(r,\theta,\phi)=S_\eta+(r-r_*)n_\eta(\theta,\phi),
       \qquad t_-\le r\le t_+ ,
$$
where $n_\eta$ is the outward unit normal of $S_\eta$. All fields and coordinates below are physical Euclidean ones. The strong comparison uses the fixed label $s=r^2$.

**Theorem.** For all sufficiently small $\eta\ne0$, the only smooth solenoidal exact equilibrium tangent to every prescribed torus of $X_\eta$, with $P=P(s)$, is $B=0,\ P=\mathrm{constant}$. Pressure and energy may vary arbitrarily with $\eta$. On the same prescribed foliation, for every smooth $P(s)$ there is a sequence of smooth, individually nowhere-zero, tangent solenoidal fields with bounded energy and zero weak field whose Lorentz forces converge to $\nabla P$ in distributions. For fixed $P$ the energy budgets can be uniform as $\eta\to0$, and convergence of the integrated forces against smooth tests on the closed shell can also be achieved. This is a statement about forces of a sequence.

The normal coordinates are regular on the whole closed interval for small $\eta$ by smooth closeness to the compact reference embedding. The corrugated generating torus has discrete rotation symmetry of order $n$ about the vertical axis and depends nontrivially on its azimuth. Any continuous rotation axis of a compact torus is unique. Its surface centroid would be fixed by every rotation, and two distinct axes through that point generate $SO(3)$, forcing a connected rotational orbit surface to be a sphere. For $n\ge3$ the discrete rotation would have to preserve the unique axis, which would then be the given vertical one. This excludes continuous rotational symmetry of the generating torus. The magnetic measurements below therefore apply to genuinely three-dimensional prescribed geometries.

## A vacuum first variation for arbitrary pressure

We derive the pressure-independent part of the obstruction. Take any $C^3$-close embedding $X$, $\varepsilon=\|X-X_0\|_{C^3}$, with a nontrivial exact tangent field, $E=\int|B|^2$. Use the period-normalized tangent harmonic frame $\xi_i$, $B=c_i(s)\xi_i$, $Q=cc^{\mathsf T}$, and the geometric matrices $G,D$ of the circular estimate. They give $P'=D:Q-G:Q'/2$, $\|G-G_0\|_{C^1}+\|D-D_0\|_{C^0}\le C\varepsilon$. Write $u=c_1^2,\ h_1=c_1c_2,\ v=c_2^2$. The two-point pressure measurement, the field-strength trace, and Cauchy–Schwarz give
$$
 \operatorname{osc}P/E\le C\varepsilon,\quad
 c\le (u+v)/E\le C,\quad
 \int_I u/E\le C\varepsilon,\quad
 \int_I |h_1|/E\le C\sqrt{\varepsilon}.
$$
These four bounds hold on the closed full shell for every exact profile. The proof of the trace and the positive $u$ moment is given in [the winding and shear estimate](rotational-transform-and-shear.md). [Normal-force identity and pressure-oscillation estimate](near-circular-pressure-and-force.md)

At one fixed poloidal angle let $H=\langle G\rangle,\ N=\langle D\rangle$ be averages over $\phi$. Set $\alpha=H_{12}/H_{22},\ \beta=H_{11}/H_{22},\ W=v+2\alpha h_1+\beta u$. The reference is diagonal and the toroidal harmonic field is vacuum. Hence $H_{22}\ge c,\ H_{22},\beta=O_{C^1}(1),\ \alpha=O_{C^1}(\varepsilon),\ N_{11}=O(1),\ N_{12},N_{22}=O(\varepsilon)$. Averaging the force and differentiating $W$ give
$$
 W'=-2P'/H_{22}+(2N_{11}/H_{22}+\beta')u+
       (4N_{12}/H_{22}+2\alpha')h_1+(2N_{22}/H_{22})v .
$$
On every subinterval the signed integral of $P'/H_{22}$ is bounded by $C\operatorname{osc}P$ by integration by parts after subtracting a pressure constant. The other terms cost $C\varepsilon E$ by the preceding integral estimates. Thus $\operatorname{osc}(W/E)\le C\varepsilon$. Since $W=H:Q/H_{22}\asymp u+v$, there is a constant $c\le A\le C$ depending on the field such that
$$
                       \|v/E-A\|_{L^1(I)}\le C\varepsilon.                       \tag{1}
$$

For every angular position now subtract the toroidal mean of the exact force equation. Define $K^\perp=K-\langle K\rangle$. Pressure disappears, and all entries satisfy $D^\perp=O_{C^0}(\varepsilon),\ G^\perp=O_{C^1}(\varepsilon)$ because the reference coefficients are invariant. Test the resulting equation in $s$ with $\zeta\in W^{1,\infty}_0(I)$. The $u,u'$ terms divided by $E$ cost $C\varepsilon^2\|\zeta\|_{W^{1,\infty}}$ after integration by parts. The $h_1,h_1'$ terms cost $C\varepsilon^{3/2}\|\zeta\|_{W^{1,\infty}}$. Integrate the $v'$ term as $(v-AE)'$ at cost $C\varepsilon^2\|\zeta\|_{W^{1,\infty}}$ by (1). Replacing $D_{22}^\perp v/E$ by $A D_{22}^\perp$ has the same cost. In particular
$$
  \sup_{\theta,\phi}
       \left|\int_I\zeta(s)D_{22}^\perp(s,\theta,\phi)\,ds\right|
                  \le C\varepsilon^{3/2}\|\zeta\|_{W^{1,\infty}} .               \tag{2}
$$
This finite-geometry estimate is independent of pressure, energy and current.

If $X_\eta=X_0+\eta Y+o_{C^3}(\eta)$ admits a sequence of nontrivial exact fields, divide (2) by $|\eta|$ along it. The shape map $X\mapsto D_{22}$ is differentiable into $C^0$ by differentiation of the period-normalized elliptic problem on the fixed angular torus. Its first variation commutes with rotations, and the toroidal mean of this variation equals the variation in the rotationally averaged displacement. On every axisymmetric shell near $X_0$ the marked toroidal field is exactly the physical vacuum $\nabla\Phi$, so this mean derivative vanishes. Hence the full first variation $dD_{22}(X_0)[Y]$ must vanish. The derivative estimate including the transverse coordinate is proved in [the geometric averaging note](noncircular-shells.md).

For completeness, differentiate the toroidal marked field at fixed physical points, calling its Eulerian derivative $b$. The reference is $B_0=\nabla\Phi$. Solenoidality gives $\operatorname{div}b=0$, and the differentiated Lorentz force gives $(\operatorname{curl}b)\times B_0=dD_{22}[Y]\nabla s=0$. Thus $\operatorname{curl}b=fB_0$, and taking divergence shows $\partial_\Phi f=0$. The Eulerian variation and its curl have zero rotation-frame mean because the marked vacuum on the averaged displacement stays equal to the same physical $B_0$. Consequently $\operatorname{curl}b=0$. The periods of $b^\flat$ vanish by its zero rotational mean, using closedness to identify poloidal periods at every azimuth. Therefore $b=\nabla q,\ \Delta q=0$, with a single-valued potential on the interior shell. Differentiating tangency, with material normal displacement $a=Y\cdot e_r$ and Eulerian label variation $-2ra$, yields
$$
                        \partial_r q=R^{-2}\partial_\phi a.                     \tag{3}
$$
Subtracting the toroidal mean in (2) extends the necessary condition to every pressure profile, including constant pressure. [Fixed-pressure first variation](first-order-vacuum-compatibility.md)

## The same parallel shell in the two topologies

For the normal family above, $\dot n\cdot e_r=0$ since $n_\eta$ has unit length. Thus $a=h(\phi)$ on every leaf. For the complex Fourier representative $h=e^{in\phi}$, equation (3) requires the corresponding mode $q_n=in\,r/R+k(\theta)$ because $\partial_r(r/R)=1/R^2$. At $\theta=\pi/2$ the meridional expression of the Euclidean Laplacian gives
$$
  r^2\Delta_n q_n =
  in\,[r+(1-n^2)r^3]+k''(\pi/2)-r k'(\pi/2)-n^2r^2 k(\pi/2).                 \tag{4}
$$
Indeed the mode operator is $\partial_{rr}+(r^{-1}+\cos\theta/R)\partial_r+r^{-2}\partial_{\theta\theta}-(\sin\theta/(rR))\partial_\theta-n^2/R^2$. The nonzero cubic coefficient in (4) contradicts harmonicity on every open subinterval. Taking a hypothetical sequence $\eta\to0$ of exceptional parameters contradicts (3). The first-variation argument is stable under $o_{C^3}(\eta)$ changes for the nonexistence conclusion. More generally the kernel of the continuous linear map $Y\mapsto dD_{22}(X_0)[Y]$ is a proper closed subspace by this example. Its complement is open dense among first-variation directions. This is genericity in directions at the reference embedding.

For the weak realization retain the actual parallel family $X_\eta$. Its label $r-r_*$ is signed distance, its normal is constant along normal rays, and its volume density $J_\eta(r,y)$ and inverse stay uniformly bounded. Let $\widetilde P(r)=P(r^2)$. Take $M_\eta=m_\eta(\mathbf1-n_\eta\otimes n_\eta)$ where $\partial_r(J_\eta m_\eta)=-J_\eta\widetilde P'$ and choose the positive integration constant uniformly for the fixed pressure. Then $m_\eta>0$ and $m_\eta$ is uniformly bounded. The closure and its zero-mean nowhere-zero construction yield the asserted sequence and both boundary tractions. The smooth force limits arise from the second moments, while the fields themselves converge weakly to zero. [Construction and boundary conditions](weak-maxwell-stresses.md)
