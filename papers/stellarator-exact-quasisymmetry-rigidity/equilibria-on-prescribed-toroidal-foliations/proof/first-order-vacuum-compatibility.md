# A first-order vacuum compatibility condition and an explicit analytic three-dimensional obstruction

Use the dimensionless coordinates, marked harmonic fields, and quadratic interior pressure estimate for near-circular shells. [Pressure and force estimates](near-circular-pressure-and-force.md) · [Interior pressure estimate](interior-fixed-pressure.md)

Throughout $J\subset I$ is a fixed closed sub-shell. The pressure $P(s)$ is fixed, smooth and monotone on $J$, with nonzero change on a compact subinterval of its interior. Both directions of monotonicity are allowed. Write $\varepsilon=\|X-X_0\|_{C^3}$, $\delta=\|X-\Pi X\|_{C^3}\le2\varepsilon$ with $\Pi$ denoting rotational-frame toroidal averaging. The magnetic energies of the exact solutions may grow arbitrarily fast.

**Theorem.** Suppose $X_t=X_0+tY+o_{C^3}(t)$, with a smooth first variation $Y$, and suppose a sequence $t\downarrow0$ admits exact equilibria tangent to these prescribed leaves at the fixed pressure. In the physical coordinates of the reference shell, let $s=r^2$, $R=1+r\cos\theta$, and let $a=Y\cdot e_r$ be the normal displacement. On the interior of $J$ there exists a single-valued harmonic function $q$ such that
$$
                 \partial_r q= R^{-2}\partial_\phi a.                           \tag{1}
$$
In particular, each nonzero toroidal Fourier mode of the first-order normal displacement must obey (1) with a harmonic potential of that mode. For any integer $n\ge3$, the analytic radial graphs
$$
 X_t=X_0+t\,R^2r^2\cos(n\phi)\,e_r                                              \tag{2}
$$
violate (1) on every open sub-shell. Hence, for all sufficiently small $t>0$, (2) admits no exact equilibrium with this fixed pressure at any magnetic energy. The same conclusion holds after any $o_{C^3}(t)$ change in (2). The criterion is a necessary first-order test. Attainability of the universal quadratic energy lower bound on other genuinely three-dimensional families remains open.

## 1. A finite-geometry test on the marked toroidal harmonic field

Let $u=c_1^2$, $h=c_1c_2$, $v=c_2^2$, $e=\int_J(u+v)$. The latter is uniformly comparable with the magnetic energy on $J$. The previous interior theorem implies for every fixed $L\Subset\operatorname{int}J$
$$
 e^{-1}\int_Lu\le C m,\qquad e^{-1}\int_L|h|\le C\sqrt m,\qquad
 e^{-1}\int_J |P'|\le C_P m,\qquad
 m=\delta^2+\varepsilon e^{-d/\varepsilon}.                                     \tag{3}
$$
Here and below $d>0$ may be decreased depending only on the fixed intervals. For the third bound, apply the pressure estimate on an interior subinterval with a fixed positive pressure change, then multiply by the constant ratio of $\int_J|P'|$ to that change. The middle bound uses Cauchy–Schwarz. In particular $e\to\infty$ uniformly for small $\varepsilon$ along any exact family.

At a fixed angular point $z_*$, $q_*(s)=G(s,z_*):(cc^{\mathsf T})\asymp u+v$ satisfies
$$
   |q_*'+2P'|\le Cq_* .
$$
Indeed $q_*'+2P'=(\partial_sG+2D):(cc^{\mathsf T})$. At some point of $J$, $q_*\ge c_J e$; at another, $q_*\le C_J e$, by averaging. Gronwall in both directions and $\int_J|P'|=o(e)$ give
$$
                        c_J e\le u+v\le C_J e \quad\hbox{on }J                 \tag{4}
$$
after shrinking the geometric neighborhood. This bound depends on the energy and the pressure profile alone.

Fix a polar angle and take the ordinary toroidal mean there, denoting $H=\langle G\rangle$, $N=\langle D\rangle$. Set
$$
 \alpha=H_{12}/H_{22},\qquad \beta=H_{11}/H_{22},\qquad
 W=v+2\alpha h+\beta u.
$$
The averaged estimates give $\alpha=O_{C^1}(\delta^2)$, $\beta=O_{C^1}(1)$, $N_{12},N_{22}=O(\delta^2)$, $N_{11}=O(1)$, and $H_{22}\ge c>0$. The exact force equation yields
$$
 W'=-2P'/H_{22}+(2N_{11}/H_{22}+\beta')u+
              (4N_{12}/H_{22}+2\alpha')h+(2N_{22}/H_{22})v .
$$
By (3), $\|W'\|_{L^1(L)}\le C m e$. As $W=H:(cc^{\mathsf T})/H_{22}\asymp u+v$, (4) bounds $A=W(s_*)/e$ away from zero and infinity for any $s_*\in L$. On $L$, $W/e=A+O(m)$ uniformly, whence
$$
                      \|v/e-A\|_{L^1(L)}\le C m.                              \tag{5}
$$

Use the original, unaveraged, exact normal-force equation at any fixed angles $z$, with a test $\eta\in W^{1,\infty}_0(L)$. Its coefficient $G_{12}$ has $C^1$ norm and $D_{12}$ has $C^0$ norm at most $C\delta$: both vanish at $\Pi X$, and their dependence on $X$ is uniformly Lipschitz in the indicated norms. All other required $G$ and $D$ norms are uniformly bounded. Integrate by parts on the derivatives of $u,h,v$, replacing $v'$ by $(v-Ae)'$. After dividing by $e$, (3)–(5) bound the $P',u,u',v'$ contributions by $C m\|\eta\|_{W^{1,\infty}}$, and the $h,h'$ contributions by $C\delta\sqrt m\|\eta\|_{W^{1,\infty}}\le C m\|\eta\|_{W^{1,\infty}}$. In the remaining term $\int\eta D_{22}v/e$, replacing $v/e$ by $A$ costs the same order. Division by $A\ge c_J$ gives the finite estimate
$$
 \sup_{z\in\mathbb T^2}\left|\int_L\eta(s) D_{22}(X;s,z)\,ds\right|
      \ \le\ C_{P,J,L}(\delta^2+\varepsilon e^{-d/\varepsilon})
                       \|\eta\|_{W^{1,\infty}(L)}.                              \tag{6}
$$
This estimate gives a geometry-only obstruction for arbitrary exact equilibrium energies.

The shape differentiability estimate for the marked harmonic forms gives
$$
 D_{22}(X_t)=t\,dD_{22}(X_0)[Y]+o_{C^0}(t)
$$
because the unperturbed marked toroidal field is vacuum. Here $\delta=O(t)$ and $\varepsilon=O(t)$. Divide (6) by $t$ and pass to the given sequence to conclude
$$
                              dD_{22}(X_0)[Y]=0                                \tag{7}
$$
throughout the interior of $J$, at every angular point. The estimate allows arbitrarily large currents and magnetic energies.

## 2. Translation of the shape derivative into a harmonic equation

For the purpose of differentiating at $t=0$, use the straight deformation $F_t=(X_0+tY)\circ X_0^{-1}$. Write $\xi_{2,t}$ for its marked toroidal harmonic field and $b$ for its Eulerian derivative at fixed physical points on each interior sub-shell. Equivalently,
$$
 b=\left.\frac{d}{dt}(\xi_{2,t}\circ F_t)\right|_0
              -(Y\cdot\nabla) B_0,\qquad B_0=\nabla\Phi=e_\Phi/R ,
$$
where $\Phi=\phi$ is the reference physical azimuth and $Y$ on the right is read at $X_0^{-1}(x)$. The elliptic shape estimates give this derivative with the local derivatives entering divergence and curl. Each $\xi_{2,t}$ is divergence free and double tangent, and its scalar Lorentz force is $D_{22}(X_0+tY)$. Since $\operatorname{curl} B_0=0$, differentiation at fixed physical points gives
$$
 \operatorname{div} b=0,\qquad
        (\operatorname{curl}b)\times B_0=dD_{22}(X_0)[Y]\,\nabla s .
$$
The pullback and normal-vector contributions vanish because the reference scalar force is identically zero. By (7), $\operatorname{curl} b=f B_0$. Taking divergence shows $R^{-2}\partial_\Phi f=0$.

The Eulerian first variation $Y\mapsto b$ is linear and commutes with rotations. For the invariant displacement $\Pi Y$, the marked toroidal harmonic field on each perturbed shell is exactly the restriction of the same physical vacuum $\nabla\Phi$. Its Eulerian derivative vanishes. Therefore the rotation-frame averages of $b$ and its curl vanish. Since $fB_0$ is invariant, this implies $\operatorname{curl} b=0$. The closed form $b^\flat$ has zero periods: its toroidal integral vanishes by the rotation average, and its poloidal integral is independent of toroidal angle by closedness and vanishes on averaging. These cycles generate the first homology of the open shell. Thus $b=\nabla q$ with a single-valued $q$, and solenoidality gives $\Delta q=0$.

The Eulerian variation of the leaf label is $-Y\cdot\nabla s=-2ra$. Differentiating $\xi_{2,t}\cdot\nabla s_t=0$ yields $2r\,\partial_r q=2r\,R^{-2}\partial_\Phi a$, proving (1).

## 3. An analytic normal mode fails the test

For (2), write the displacement as $a=\operatorname{Re}(R^2r^2e^{in\phi})$. A corresponding complex $n$-mode of $q$, with the same real-part convention, must satisfy
$$
 q_n(r,\theta)=A r^3+k(\theta),\quad A=in/3\ne0.
$$
For the toroidal Fourier mode $n$, the physical three-dimensional Laplacian in meridional polar coordinates acts by
$$
 \Delta_n=\partial_{rr}
 +\left(\frac1r+\frac{\cos\theta}{R}\right)\partial_r
 +\frac{1}{r^2}\partial_{\theta\theta}
 -\frac{\sin\theta}{rR}\partial_\theta-\frac{n^2}{R^2}.
$$
Consequently $r^2R^2\Delta_n(Ar^3+k)$ equals
$$
 A\,[9r^3R^2+3r^4R\cos\theta-n^2r^5]
 +R^2 k''-rR\sin\theta\,k'-n^2r^2 k .
$$
For each fixed $\theta$ the $k$-terms have degree at most two in $r$, while the coefficient of $r^3$ in the first bracket is $9A\ne0$. The polynomial cannot vanish on an open interval. The radial graphs remain smooth embedded shells of fixed thickness since their meridional radial derivative stays positive for small $t$. Their radial displacement varies with azimuth on every leaf. For $n\ge3$ they have discrete $n$-fold rotation symmetry and admit no continuous rotation symmetry. Indeed a compact surface of revolution of genus one has a unique rotation axis, since rotations around two distinct axes generate either an unbounded group of Euclidean isometries or all rotations about a common fixed point, forcing a sphere in the latter case. The discrete $2\pi/n$ rotation would therefore preserve this unique axis, which for $n\ge3$ must be the physical vertical axis. Formula (2) varies with azimuth around that axis. This completes the obstruction for genuinely three-dimensional analytic foliations.
