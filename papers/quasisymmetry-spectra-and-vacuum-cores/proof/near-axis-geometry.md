# A closed magnetic axis from a strength spectrum with unknown helicity

## Statement

Let a smooth isotropic equilibrium in a Euclidean tube satisfy \({\rm div}\,B=0\) and \(({\rm curl}\,B)\times B=\nabla p\), absorbing the constant permeability into \(p\). Its embedded closed magnetic axis \(\gamma(s)\) is parametrized by oriented arclength \(0\le s\le L\). Assume \(\nabla p=0\) and \(b=|B|=B_*>0\) on the axis. Write \(T=\gamma'\), \({\boldsymbol\kappa}=T'\) and \(\nu=2\pi/L\).

Assume a marked smooth Cartesian Boozer chart \(X(x,y,\zeta)\) through the axis. In this chart \(x=r\cos\theta,\ y=r\sin\theta,\ \psi=\psi_0+r^2/2\). The nested field lines have \(d\theta/d\zeta=\iota(r)\), with finite limit \(\iota_0\). On regular leaves the restriction of \(B^\flat\) has the form \(I(r)d\theta+G(r)d\zeta\). The longitude increases along \(B\). Its limit on the axis satisfies \(B_*\,ds=G(0)d\zeta\) by restriction to fixed-\(\theta\) longitudinal loops, hence \(\zeta=\nu s\) up to an additive origin. The scale of \(\psi\) and hence of \(r\) is fixed throughout. This chart hypothesis is available for the appropriate elliptic integrable systems. It can also be verified directly for a particular field. [Burby, Duignan and Meiss, Theorem 2.3](https://arxiv.org/abs/2103.02888)

On the \(r\)-surface let \(d(r)\) be the minimum RMS error of fitting \(b\) by a periodic function of one primitive \(m\theta-n\zeta,\ m\ne0\), including an arbitrary mean. Use angular Haar probability and optimize over all such lines. Put
\[
 q(s)=\partial_x(b\circ X)(0,0,\nu s)-i\partial_y(b\circ X)(0,0,\nu s),
 \qquad q_j=L^{-1}\int_0^L q(s)e^{-ij\nu s}\,ds ,
\]
\[
 \Delta^2=\tfrac12\big(\|q\|_2^2-\max_{j\in\mathbb Z}|q_j|^2\big).
\]
Axis \(L^2\) norms use \(ds/L\). Operator norms on matrices are Euclidean. Let \(H=\nabla^2\psi|_{T^\perp}>0\) in physical space.

**Theorem.** Suppose \(H=a^{-2}{\rm Id}\) along the whole axis for a fixed \(a>0\). Put \(\epsilon=\sqrt2\,\Delta/(B_*a)\). If \(L\epsilon\le\pi\), there is a planar Euclidean circle \(C\) such that
\[
 d_H(\gamma,C)\ \le\ \left(\frac{2}{\sqrt3}+\frac1{2\pi}\right)L^2\epsilon .
 \tag{1}
\]
Every rotation about the perpendicular axis through the centre of \(C\) displaces \(\gamma\) by at most twice the right side in Hausdorff distance. Vanishing first-order leakage forces a circular magnetic axis. The result applies in three dimensions and allows points of zero curvature. Its geometric conclusion concerns the axis.

**Finite measurements.** Assume that \(M_3\) bounds the absolute third directional derivative of \(b\circ X\) along every unit Cartesian transverse ray in the measured tube. One may substitute either of the following upper bounds for \(\Delta\) in (1), including its smallness test:
\[
 U_r=\frac{d(r)}{r}+\frac{M_3r^2}{6},\qquad
 U_J=\frac{\sqrt{D_\mu}+(M_3/6)\sqrt{\int_J r^6\,d\mu}}
                 {\sqrt{\int_J r^2\,d\mu}} .
 \tag{2}
\]
Here \(D_\mu\) is the full integrated squared error for one common line, with any finite positive radial measure, and \(J\) is any measured inner interval with positive second moment on which the derivative bound holds. No probability normalization of \(\mu\) is implicit. Upper bounds on the full RMS from noise and omitted Fourier energy can be used in (2). Physical volume and product Haar require their measured density conversion. The chain rule permits \(M_3\le K_3V_1^3+3K_2V_1V_2+K_1V_3\), where \(K_j\) bound physical derivatives of \(b\) and \(V_j\) bound transverse ray derivatives of \(X\).

## Proof

**1. The measured transverse harmonic.** To first order the strength is \(B_*+r\operatorname{Re}(q(s)e^{i\theta})+O(r^2)\) uniformly in both angles. Projection onto a line with \(|m|=1\) retains exactly one complex longitude coefficient of \(q\) and its real-field conjugate. A line with \(|m|>1\) retains none of this term. Thus the best first-order RMS is \(\Delta\). Every fixed-line distance is 1-Lipschitz, giving \(\lim_{r\downarrow0}d(r)/r=\Delta\), uniformly in the fixed-line approximation error before minimization. With the convention \(e^{i(m\theta-n\zeta)}\), \(q_j\) labels \((1,-j)\).

Projection onto \(|m|=1\) commutes with each off-line projection and kills the entire quadratic transverse Taylor term. For every trial line with linear error \(\Delta_h\), its surface RMS is at least \(r\Delta_h-M_3r^3/6\). In the product norm on \(J\), the triangle inequality gives at least \(\sqrt{\int_Jr^2 d\mu}\,\Delta_h-(M_3/6)\sqrt{\int_Jr^6 d\mu}\). Minimization proves (2).

Force balance on the axis gives \(\nabla b=B_*{\boldsymbol\kappa}\) from \((B\cdot\nabla)B-\nabla(b^2/2)=\nabla p\). Let \(V\) have columns the normal projections of \(X_x,X_y\) on the axis. The axis lies in the critical locus of \(\psi\), so \(T\) is in the Hessian kernel. Differentiating \(\psi\circ X=\psi_0+(x^2+y^2)/2\) yields \(V^THV={\rm Id}\). The pair \((\operatorname{Re}q,-\operatorname{Im}q)\) is \(B_* V^T{\boldsymbol\kappa}\). In particular
\[
 |q|=B_*\sqrt{{\boldsymbol\kappa}^T H^{-1}{\boldsymbol\kappa}},
 \qquad \Delta\ge\frac{{\rm sd}_{ds/L}(|q|)}{\sqrt2}.
 \tag{3}
\]
The inequality uses \(|q_j|\le\langle |q|\rangle\) for every \(j\). Equation (3) is a physical lower bound for arbitrary positive transverse Hessians.

**2. Rotation of the transverse frame.** For clarity the calculation also allows elliptical sections. Choose a consistent meridional orientation so that the polar decomposition \(V=ES\) has positive orthonormal normal frame \(E=(e_1,e_2)\) with \(e_1\times e_2=T\) and positive symmetric matrix \(S\). Write \(J_0(u_1,u_2)=(-u_2,u_1)\), \(w=e'_1\cdot e_2\), and \({\rm sk}(A)=(A_{21}-A_{12})/2\).

Use nearest-point coordinates \(\gamma(s)+E(s)u\). Since \(\partial_s(\gamma+Eu)=(1-{\boldsymbol\kappa}\cdot Eu)T+EwJ_0u\), the transverse field-line variational equation in physical arclength is
\[
 u'=\left(B_*^{-1}E^T(DB)E-wJ_0\right)u .
\]
Only the linearization at \(u=0\) is displayed. In Boozer variables the nearest-point transverse displacement is \(u=S(s)(x,y)^T+O(r^2)\). Replacing the physical longitudinal location of \(X\) by its nearest axis point changes it by \(O(r)\) and its normal displacement at first order by zero. More explicitly the longitude along the section at fixed \(s\) is \(\nu s+O(r)\). From an initial section \(s_0\) to \(s\), field-line evolution in \((x,y)\) is rotation by \(\iota(r)[\nu(s-s_0)+O(r)]\). Differentiation of the limiting linear transfer \(S(s)\exp[\nu\iota_0(s-s_0)J_0]S(s_0)^{-1}\) gives the same variational matrix \(S'S^{-1}+\nu\iota_0 S J_0 S^{-1}\). Its skew part yields
\[
 w=\tfrac12\lambda-{\rm sk}(S'S^{-1}+\nu\iota_0 S J_0 S^{-1}),
 \qquad \lambda=\frac{({\rm curl}\,B)\cdot T}{B_*}.
 \tag{4}
\]
In the tube extend \(\lambda=({\rm curl}\,B)\cdot B/b^2\). The exact identity \({\rm curl}\,B=\lambda B+(B/b^2)\times\nabla p\) and its divergence give \(B\cdot\nabla\lambda=-\nabla p\cdot{\rm curl}(B/b^2)=0\) on the axis. Hence \(\lambda\) is constant there. With \(H=a^{-2}{\rm Id}\) we have \(S=a\,{\rm Id}\) and \(w=\lambda/2-\nu\iota_0\) is constant. This is the physical use of the circular transverse Hessian.

**3. From a fitted mode to a circle.** Choose a maximizing \(j\), let \(k=|q_j|/(B_*a)\), and rotate the normal frame through the phase \(-\arg q_j-j\nu s\). Then its normal spin is the constant \(W=w-j\nu\). In this frame the components of \({\boldsymbol\kappa}\) differ from \((k,0)\) by a vector with RMS \(\epsilon\). The maximum is attained by square summability. It is positive since a closed regular curve cannot have identically zero curvature.

For the orthonormal frame \({\cal F}=(T,f_1,f_2)\) the equation \({\cal F}'={\cal F}A\) has \(A\) skew with lower entries \((A_{21},A_{31},A_{32})=(\kappa_1,\kappa_2,W)\). Compare with the constant \(A_0\) having lower entries \((k,0,W)\). Use the same initial position and frame, obtaining \({\cal F}_0\) and its unit-speed helix \(h\). The operator norm of a skew three-by-three matrix is the Euclidean norm of its three independent entries. Differentiating \({\cal F}{\cal F}_0^T\) and using orthogonal invariance gives \(\|{\cal F}(s)-{\cal F}_0(s)\|\le\int_0^s\|A-A_0\|\,du\). Integrating the tangent error and applying Cauchy–Schwarz to \((s-u)\|A-A_0\|\) gives
\[
 \sup_{0\le s\le L}|\gamma(s)-h(s)|\le\eta,\qquad \eta=L^2\epsilon/\sqrt3 .
\]
Set \(v=\sqrt{k^2+W^2}\). The helix projects onto a circle \(C\) of radius \(\rho=k/v^2\) with angular speed \(v\). Its velocity along its axis is \(W/v\), as follows by projecting its tangent on the constant vector \((WT+k f_2)/v\) of the reference solution. Choose the projection plane through \(h(0)\). Since \(\gamma(L)=h(0)\), the endpoint drift satisfies \(L|W|/v\le\eta\). Every corresponding point of the projected arc is within \(2\eta\) of \(\gamma(s)\).

Fenchel's total curvature inequality gives \(2\pi\le\int_0^L|\boldsymbol\kappa|\,ds\le L(k+\epsilon)\). Thus \(k\ge\pi/L\) under the smallness hypothesis. If \(vL<2\pi\), the missing arc has angle at most \(L\epsilon\) and each of its points lies within \(\rho L\epsilon/2\le L^2\epsilon/(2\pi)\) of an endpoint. If \(vL\ge2\pi\) the projection covers the circle. These estimates give (1). The rotation assertion follows by the triangle inequality and invariance of \(C\).

**Calibration for imperfectly circular sections.** Instead assume \(\|S/a-{\rm Id}\|_\infty\le\beta<1\). The same bound (1) and its smallness test hold with
\[
 \epsilon_*=\sqrt{e_\kappa^2+e_w^2},\qquad
 e_\kappa=\frac{\sqrt2\Delta+\beta\|q\|_2/(1-\beta)}{B_*a},\qquad
 e_w=\frac{\beta\|S'\|_2}{a(1-\beta)}
          +\frac{2\nu|\iota_0|\beta^2}{(1-\beta)^2}.
 \tag{5}
\]
Here \(\|S'\|_2\) uses the pointwise operator norm. Indeed in the polar frame the strength pair equals \(B_* S E^T{\boldsymbol\kappa}\). Replacing \(S^{-1}\) by \(a^{-1}{\rm Id}\) costs at most \(\beta\|q\|_2/[aB_*(1-\beta)]\) in curvature RMS. In (4), \(S'/a\) is symmetric, so the first skew term is bounded by \(\|S'\|\beta/[a(1-\beta)]\). For eigenvalues \(s_1,s_2\) of \(S\), \({\rm sk}(S J_0 S^{-1})-1=(s_1-s_2)^2/(2s_1s_2)\). This proves the spin error about the constant \(\lambda/2-\nu\iota_0\). After the same integer phase rotation, the RMS of the total skew-matrix error is bounded by (5). The helix comparison is unchanged. Uncontrolled ellipticity and its variation remove these estimates on the physical frame.

## An exact vacuum benchmark and collapse of a tube

In units with \(L=2\pi\), let \(F\) be an entire primitive of
\[
 F'(w)=\exp(i[w+\tfrac14\sin(2w)]) .
\]
Its derivative is antiperiodic with shift \(\pi\), so \(F\) is \(2\pi\)-periodic. The curve \(\gamma(s)=F(s)\) is unit speed with signed curvature \(1+\tfrac12\cos(2s)>0\). Embed the tube as \(({\rm Re}\,F(s+it),{\rm Im}\,F(s+it),z)\), put \(\psi=(t^2+z^2)/2\), and take \(B=B_*\nabla s\), \(p\) constant. For \(|t|\le1/10\), the tangent angle of the \(t\)-curve is \(s+\tfrac14\sin(2s)\cosh(2t)\) and increases by one full turn with positive derivative. Thus each curve is simple and strictly convex. For a given outward support normal its support value has derivative \(-|F'|\) with respect to \(t\), since \(\partial_tF=i\partial_sF\). The nested support curves are disjoint. This verifies the embedded collar.

The physical metric is \(|F'|^2(ds^2+dt^2)+dz^2\). The single-valued field has \(B^\flat=B_*ds\), \(\iota_B dV=B_*dt\wedge dz=B_*d\psi\wedge d\theta\), where \(t=r\cos\theta,\ z=r\sin\theta\). Hence its curl and divergence vanish and \((\theta,s)\) are Boozer angles. Here \(B_0=B_*\), \(a=1\), and \(\iota=0\). The exact strength is
\[
 b=B_*\exp\!\left(t+\tfrac14\cos(2s)\sinh(2t)\right).
\]
It has \(q=B_*(1+\tfrac12\cos2s)\) and \(\Delta=B_*/4\). The amplitude lower bound (3) is attained. For the exponent \(f\) at \(|t|\le1/10\), \(e^f<5/4,\ |f'|<13/8,\ |f''|<1/4,\ |f'''|<5/2\), using \(e^{1/5}<5/4\). The formula \((e^f)'''=e^f(f'''+3f'f''+(f')^3)\) gives \(M_3<11B_*\). Consequently \(d(r)\ge B_* r/5\) on \(0<r\le1/10\) and a tube of radius \(R\le1/10\) has \(D_{r\,dr}\ge B_*^2R^4/100\).

As \(R\downarrow0\), the normalized Haar and Euclidean-volume RMS errors tend to zero even after division by \(B_*\), by uniform convergence of \(b\) to \(B_*\). The compact tube domains converge in Hausdorff distance to this fixed noncircular curve. Their distance from the class of nonempty compact sets invariant under a full Euclidean rotation group stays bounded below. Indeed a bounded Hausdorff-convergent sequence of such sets has a convergent subsequence of axes, since the midpoint of a point and its half-turn image is a bounded point on each axis. The limit set inherits the full rotation group. A rotation-invariant Jordan curve must coincide with the orbit circle of any of its points off the rotation axis, since a proper subset of a Jordan curve cannot itself be a Jordan curve. The exhibited vacuum has constant pressure and zero transform and the tube volumes tend to zero. This obstruction concerns unscaled strength errors without minor-radius or volume control.

## Scope and precedents

The classical identity \(B_1=B_0\kappa X_1\), the single-phase first-order condition and the coupling of curvature, torsion and elliptical cross-section geometry precede this estimate. The quantitative conclusions here are the optimized first harmonic, its finite-radius error, the explicit rotation bound for a closed axis with calibrated section shape, and the exact vacuum example. Neither a passage from axis closeness to full-domain symmetry nor stability for uncalibrated finite-pressure equilibria follows from these estimates. [Landreman, Sengupta and Plunk, equations (2.4)–(2.7)](https://doi.org/10.1017/S0022377818001344) · [Mikhailov, Nührenberg, Nührenberg and Shafranov, 2011](https://info.fusion.ciemat.es/OCS/EPS2011PAP/pdf/P5.043.pdf)
