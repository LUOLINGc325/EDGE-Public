# Magnetic winding, a Fourier obstruction, and three-dimensional near-saturation on toroidal shells

This note uses dimensionless Euclidean coordinates and the sign convention $(\operatorname{curl}B)\times B=\nabla P$. Fix $0<t_-<t_+<1$, $I=[t_-^2,t_+^2]$, $s=t^2$, and $R=1+\sqrt{s}\cos\theta$. The reference embedding $X_0$ has meridional coordinates $(R,z)=(1+\sqrt{s}\cos\theta,\sqrt{s}\sin\theta)$ and physical cylindrical angle $\phi$. Write $\varepsilon=\|X-X_0\|_{C^3}$ for the whole prescribed foliation and $E=\int_{\Omega_X}|B|^2\,dx$. Constants may depend on the fixed radius ratios. We work with smooth fields up to both boundaries. [Near-circular pressure estimate](near-circular-pressure-and-force.md) · [Exact axisymmetric boundary layer](exact-boundary-layer.md)

## 1. Where a magnetic field can wind poloidally

For a nontrivial exact equilibrium with $B$ tangent to the leaves and $P=P(s)$, put $J=|\det(X_s,X_\theta,X_\phi)|$ and define the two angular fluxes
$$
 F^a(s)=\frac1{(2\pi)^2}\int_{\mathbb T^2}JB^a\,d\theta\,d\phi,\qquad
 w(s)=\frac{|F^\theta|}{\sqrt{(F^\theta)^2+(F^\phi)^2}}.
$$
For all sufficiently small $\varepsilon$, $F$ is nonzero on every leaf. If a field line is closed with poloidal and toroidal homology $(u,v)\ne(0,0)$, then $F$ is parallel to $(u,v)$. In particular $w=|\iota|/\sqrt{1+\iota^2}$ for its rotational transform $\iota=u/v$, with $w=1$ when $v=0$. Indeed, $\alpha=J(B^\theta d\phi-B^\phi d\theta)$ is closed by solenoidality and has period class $F^\theta d\phi-F^\phi d\theta$. Its contraction with $B$ is zero. The same class controls the asymptotic direction of an unbounded lift of a field line since the remaining exact part has a bounded periodic primitive.

**Theorem 1.** Every such equilibrium satisfies
$$
 \int_I w(s)^2\,ds\le C\varepsilon,\qquad
 |P(b)-P(a)|
 \le CE\{\varepsilon^2+\varepsilon[w(a)^2+w(b)^2]\}
 \quad(a,b\in I).                                                     \tag{1}
$$
Consequently the leaves with $w\ge q>0$ have total label width at most $C\varepsilon/q^2$. A transform bounded away from zero on the whole fixed interval prevents approach to the reference foliation. Zero transform throughout the shell gives $\operatorname{osc}P\le C\varepsilon^2E$. If a pressure difference between two leaves is at least $c\varepsilon E$ for fixed $c>0$, one of those two leaves has $w$ bounded below independently of $\varepsilon$. The first bound in (1) has the optimal exponent even among exact equilibria, as verified in Section 4.

Here are details of the proof. Use the normalized harmonic fields of the frozen pressure estimate. With angular indices $a,b$, let $h_{ab}=X_a\cdot X_b$, $A^{ab}=Jh^{ab}$, $\lambda_1=2s(1-s)^{-1/2}d\theta$, and $\lambda_2=d\phi$. The mean-zero periodic solutions of
$$
 \operatorname{div}_{z}\{A(\lambda_i+d_z u_i)\}=0,\qquad z=(\theta,\phi),
$$
give $\omega_i=\lambda_i+d_z u_i$, $\xi_i=h^{ab}\omega_{i,b}X_a$, and $B=c_i(s)\xi_i$. This represents every solenoidal field tangent with tangent current. An exact field tangent to pressure leaves has tangent current wherever $B\ne0$, and tangency extends across its zero set by continuity or by vanishing on an open set. Put $Q=cc^{\mathsf T}$, $G_{ij}=\xi_i\cdot\xi_j$, and $D_{ij}=[d\beta_i(\xi_j,X_s)+d\beta_j(\xi_i,X_s)]/2$, where $\beta_i=\xi_i^\flat$. The scalar normal force $f$, defined by $(\operatorname{curl}B)\times B=f\nabla s$, obeys
$$
 f=D:Q-\tfrac12G:Q',\qquad \|G-G_0\|_{C^1}+\|D-D_0\|_{C^0}\le C\varepsilon.
$$
On $X_0$, $G_0=R^{-2}\operatorname{diag}(4s,1)$, $D_{0,11}=-2R^{-2}-2R^{-3}$, and $D_{0,12}=D_{0,22}=0$. Uniform positivity and boundedness of $G,J$ give $E\asymp\int_I |c|^2ds$.

For an exact field, $f=P'$ and the frozen estimate gives $\operatorname{osc}P\le C\varepsilon E$. At a fixed angular point define $q=G:Q$. Direct differentiation gives $q'=(\partial_sG+2D):Q-2P'$. The matrix term has absolute value at most $Cq$. Integrating in either direction from an arbitrary $s_0$ and applying Gronwall gives $\sup_I q\le C(q(s_0)+\operatorname{osc}P)$. Integration in $s$ on the left and absorption of $C\varepsilon E$ give a lower bound for $q(s_0)$. Starting instead at a point of average size gives the upper bound. Thus
$$
 c_*E\le |c(s)|^2\le C_*E \quad \hbox{for every }s\in I.                      \tag{2}
$$
In particular a field vanishing on one whole leaf must vanish on the whole shell.

Set $l=1-\sqrt{s}$, $L=1+\sqrt{s}$ and use the two circular extremal radii with weights $(-l^2,L^2)/(l^2+L^2)$. Their mass $e(s)=(L^2-l^2)/(L^2+l^2)$ is smooth. They kill $G_0$ and their measurement of $D_0:Q$ is $\kappa c_1^2$ with $\kappa=2(1/l-1/L)/(l^2+L^2)>0$. At the same fixed angular samples on $X$ the weighted metric is $O_{C^1}(\varepsilon)$, and the error in the weighted $D$ is $O(\varepsilon)$. Integrate the force identity over $I$ and integrate by parts in the $Q'$ and $eP'$ terms. Equation (2) bounds the traces. Subtracting any fixed value of $P$ when integrating $eP'$ gives
$$
 \int_I c_1^2\,ds\le C(\operatorname{osc}P+\varepsilon E)\le C\varepsilon E.  \tag{3}
$$
The normalized fluxes satisfy
$$
 (F^\theta,F^\phi)
  =\left(c_1,\frac{c_2}{2\sqrt{1-s}}\right)+O(\varepsilon)|c|.
$$
Indeed $J_0=R/2$, $B_0^\theta=2c_1/R$ and $B_0^\phi=c_2/R^2$. The coefficient matrix above is uniformly invertible for small $\varepsilon$. Consequently $w\le C(|c_1|/|c|+\varepsilon)$ and $|c_1|/|c|\le C(w+\varepsilon)$. Equations (2) and (3) prove the integral bound in (1).

### Cancellation under toroidal averaging

Write $\overline{H}(s,\theta)=(2\pi)^{-1}\int H(s,\theta,\phi)\,d\phi$. We claim
$$
  \|\overline{G}_{12}\|_{C^1}+
  \|\overline{D}_{12}\|_{C^0}+\|\overline{D}_{22}\|_{C^0}\le C\varepsilon^2.   \tag{4}
$$
The shape maps $X\mapsto G$ into $C^1$ and $X\mapsto D$ into $C^0$ admit first-order expansions at $X_0$ with these quadratic remainder bounds. To see this explicitly write $H=X-X_0$, $A=A_0+A_1[H]+A_{\rm rem}$. Smooth metric algebra gives $A_{\rm rem}=O(\varepsilon^2)$ in angular $W^{2,\infty}$, with its $s$ derivative $O(\varepsilon^2)$ in angular $W^{1,\infty}$. Solve the linearized equation
$$
 \operatorname{div}(A_0 d_z v_i)=-\operatorname{div}(A_1[H]\omega_{i,0})
$$
at zero mean. The equation with principal matrix $A$ for $u_i-u_{i,0}-v_i$ has divergence source $-A_{\rm rem}\omega_{i,0}-(A-A_0)d_zv_i$. Uniform periodic elliptic estimates, also after one $s$ derivative, give $O(\varepsilon^2)$ in angular $W^{3,p}$ and $O(\varepsilon^2)$ for the $s$ derivative in $W^{2,p}$, $p>2$. For instance the differentiated equation adds the source $-(\partial_sA)d_z(u_i-u_{i,0}-v_i)$. These bounds, Sobolev embedding, and the definitions of $G,D$ give the claimed expansions.

The action $X\mapsto {\rm Rot}_{-\gamma}X(s,\theta,\phi+\gamma)$ fixes $X_0$ and shifts each scalar $G_{ij},D_{ij}$ by $\phi\mapsto\phi+\gamma$. Averaging its linearization replaces $H$ by the equivariant displacement $\overline H_{\rm rot}$. On every equivariant embedding near $X_0$, $\xi_2=\nabla\varphi$ for the physical cylindrical angle $\varphi=\phi+\gamma_0(s,\theta)$. This vacuum field has the two prescribed periods. The uniqueness of the scalar elliptic solve identifies it with $\xi_2$. Its ambient one-form is closed. The invariant one-form $\beta_1$ has $\beta_1(X_\phi)=0$, since its zero-mean potential is independent of $\phi$. Hence $\xi_1\cdot \xi_2=0$ and $\iota_{\xi_2}d\beta_1=0$. It follows that $G_{12},D_{12},D_{22}$ vanish identically along $X_0+\tau\overline H_{\rm rot}$. The toroidal average of each first variation is therefore zero. The quadratic remainders give (4).

For three fixed angles $\theta_i=\pi,\pi/2,0$, choose smooth circular weights $v_i(s)$ with unit mass killing $R_i^{-2}$ and $R_i^{-3}$. The linear system is nonsingular since a polynomial $aR^3+bR+c$ cannot have three distinct positive roots. Correct the weights along $d=(1,0,-1)$ by setting
$$
 v_i^*=v_i-d_i
 \frac{\sum_j v_j\overline G_{22}(s,\theta_j)}
      {\overline G_{22}(s,\theta_1)-\overline G_{22}(s,\theta_3)} .
$$
The denominator stays bounded away from zero and $v^*-v=O_{C^1}(\varepsilon)$. Let $S_H=\sum v_i^*\overline H(s,\theta_i)$. Then $S_{G,22}=0$, $S_{G,11}=O_{C^1}(\varepsilon)$, $S_{D,11}=O(\varepsilon)$, and the other three needed estimates follow from (4). Integrating $P'=S_D:Q-S_G:Q'/2$ on $[a,b]$ gives
$$
 |P(b)-P(a)|
 \le C\varepsilon\left[c_1(a)^2+c_1(b)^2+\int_a^b c_1^2\,ds\right]
     +C\varepsilon^2 E.
$$
Here integration by parts uses (2) for the mixed traces. Equations (2) and (3) and the flux comparison prove the endpoint bound in (1).

## 2. A genuine three-dimensional corrugation that forbids exact equilibrium

Let $Y$ be an axisymmetric family close to $X_0$, with the true cylindrical angle $\phi$ as toroidal coordinate. The frozen axisymmetric exact sequence $Y_\delta$ is allowed. Choose an interior leaf $s_*$ and a real smooth $h$ with $h(s_*)=h'(s_*)=0$, $h''(s_*)=1$. Let $J,R$ in the following angle definition be evaluated on this one leaf of $Y$. Set
$$
 L_*=\frac1{2\pi}\int_0^{2\pi}J/R^2\,d\theta,\qquad
 \Theta(\theta)=L_*^{-1}\int_0^\theta J/R^2\,d\vartheta.
$$
In the last integrand $J,R$ are functions of $\vartheta$. Fix integers $n\ge2,m\ge1$, $0<\gamma<1$, and write
$$
 k=(1+\gamma\cos m\Theta)\cos n\phi,\qquad
 X^\eta(s,\theta,\phi)=Y\big(s+\eta h(s)k(\theta,\phi),\theta,\phi\big).       \tag{5}
$$
For small nonzero $\eta$, this is an embedded foliation. One can take $h$ supported in the interior to keep the same physical domain. With $Y$ extended to a buffer and $h(s_+)\ne0$, the outer boundary also acquires the corrugation. The physical surfaces in the original $Y$ chart satisfy $s_{\rm old}=s+\eta h(s)k$. Thus a fixed new leaf has distinct original radii at the same poloidal angle and different physical toroidal angles. A potential axis of rotational symmetry for the foliation must already preserve the untouched embedded torus $s_*$. Its sole continuous rotation axis is the original axis. Indeed a compact surface has a fixed centroid under its symmetry group, and two distinct continuous rotation axes through that center generate $SO(3)$. A connected $SO(3)$-invariant smooth surface is a sphere. Any connected rotation group preserving the nested family preserves each leaf since a compact group of increasing maps of an interval fixes each point. Formula (5) breaks rotations about the remaining axis.

**Theorem 2.** For fixed $m,n$ and all sufficiently near-circular families (5) with $\eta\ne0$, every smooth solenoidal exact equilibrium with $B$ tangent and $P=P(s)$ satisfies $B=0$ and $P=\mathrm{constant}$. The obstruction on $s_*$ holds for arbitrary period coefficients and their transverse derivatives. It is exactly linear in $\eta$ on that leaf, including for finite small $\eta$.

At $s_*$ the positions, the two tangents, the transverse vector and its angular derivatives all agree with those on $Y$. Only the transverse second derivative of $X$ changes, by $\eta kY_s$. In particular
$$
  A^\eta=A^Y=A,\qquad \partial_s A^\eta-\partial_s A^Y=\eta kA .
$$
This follows also from $J^\eta=(1+\eta h'k)J^Y(s+\eta hk,\theta,\phi)$, since adding multiples of $Y_s$ to the angular tangents leaves the determinant unchanged. The induced metric and its transverse derivative agree on $s_*$.

At this leaf take any $c=(c_1,c_2)$, put $B=c_i\xi_i$, and let $v$ denote the zero-mean solution of
$$
  \mathcal Lv=-\operatorname{div}_z(k J B^a)=-J B^a\partial_a k,\qquad
  \mathcal L=\partial_a(A^{ab}\partial_b).
$$
The potential $v$ equals $c_i(\partial_s u_i^\eta-\partial_s u_i^Y)/\eta$, by differentiation of the harmonic equations. The transverse covariant components $\beta_i(X_s)$ and their angular derivatives agree on the same leaf. In $d\beta_i(\xi_j,X_s)$ only the term $-\xi_j^a\partial_s\omega_{i,a}$ changes. The metric term multiplying $Q'$ agrees exactly. For any full coefficient profiles $c(s)$ the scalar forces therefore satisfy the following exact identities at $s_*$:
$$
 f_{X^\eta}[c]-f_Y[c]=-\eta B^a\partial_a v,\qquad
 \int_{\mathbb T^2}J k\,(f_{X^\eta}[c]-P')\,d\theta\,d\phi
 =\eta\int_{\mathbb T^2} A^{ab}\partial_a v\partial_b v\,d\theta\,d\phi.       \tag{6}
$$
The axisymmetric comparison force $f_Y[c]$ and $P'$ integrate to zero against $Jk$, at any $c'$. Integration by parts uses $\partial_a(J B^a)=0$ and the equation for $v$.

To determine the kernel, axial invariance, closedness and solenoidality give $B^\phi=e/R^2$ and $B^\theta=d/J$ for real constants $d,e$ on this leaf. Both vanish only for $B=0$. In the angle $\Theta$, $R^2B\cdot\partial=e\partial_\phi+\lambda\partial_\Theta$ with $\lambda=d/L_*$. Hence
$$
 R^2 B^a\partial_a k=-en\sin n\phi
 -\frac{\gamma}{2}\left[(en+\lambda m)\sin(n\phi+m\Theta)
                    +(en-\lambda m)\sin(n\phi-m\Theta)\right].                \tag{7}
$$
If $e\ne0$, the central term survives. If $e=0,d\ne0$, both sidebands survive. At $en=\pm\lambda m$, the corresponding sideband disappears and the central harmonic still survives. Angular variation of $A$ can mix poloidal modes in $v$. The operator preserves toroidal frequencies, so the force change has only the toroidal pair $\pm n$ and has zero toroidal mean at every $\theta$. Also $R^2(f_{X^\eta}-f_Y)=-\eta(e\partial_\phi+\lambda\partial_\Theta)v$, whose Fourier coefficients vanish at every resonance $ej+\lambda\ell=0$ in the angles $(\Theta,\phi)$, including the full mean. The nonzero quadratic form in (6) detects the remaining harmonics.

For $c\ne0$, (7) and ellipticity give strictly positive energy on the right of (6) before multiplication by $\eta$. For fixed $n,m,\gamma$ this positive quadratic form has a positive minimum at $|c|=1$, uniform for $Y$ converging in $C^3$ to $X_0$. This last assertion follows by compactness of unit directions and continuity of the zero-mean elliptic solve in coercive norms. Thus $\max|f_{X^\eta}-P'|\ge c_{m,n}|\eta||c|^2$ on that leaf for every $c'$ and $P'$. Exact balance forces $c(s_*)=0$. Applying (2) to the exact field on $X^\eta$ proves Theorem 2. With $Y=Y_\delta$, fixed $n$ and $|\eta|\asymp\delta$, the obstruction acts at the same deformation scale as the exact axisymmetric construction.

## 3. Strong approximation on physically corrugated shells

Let $Y_\delta$, $B_\delta$, $P_\delta$ be the frozen exact axisymmetric sequence. Choose a fixed closed band $J_*\Subset\operatorname{int}I$ and $h$ supported in its interior, with the jet from Section 2. In (5) take $Y=Y_\delta$, $m=1$, $n\to\infty$ and $\eta=\delta n^{-3}$. The fixed band lies a positive distance from the active outer boundary layer. For each $\delta,n$, use the exact coefficients $c_i^\delta(s)$ of the frozen field in the harmonic basis of the *new* geometry:
$$
 \widetilde B_{\delta,n}(X^\eta)=c_i^\delta(s)\xi_i(X^\eta),\qquad
 \widetilde P_{\delta,n}(X^\eta)=P_\delta(s).
$$
These are Euclidean magnetic fields on the physically specified leaves. Solenoidality, tangency and current tangency are exact. The scalar pressure oscillation agrees with that of the exact frozen sequence. The energy tends to the same positive limit as $\delta\downarrow0$, uniformly in $n\ge2$, by the metric, Jacobian and harmonic-field estimates in Section 1.

**Theorem 3.** These smooth triples have $\|X^\eta-X_0\|_{C^3}\asymp\delta$, $\operatorname{osc}\widetilde P_{\delta,n}\asymp\delta E$, and for every fixed $0<\alpha<1$
$$
 \max_s\max_{\Sigma_s}
 \frac{|(\operatorname{curl}\widetilde B_{\delta,n})\times\widetilde B_{\delta,n}
          -\nabla\widetilde P_{\delta,n}|}{|\nabla s|}
 \le C_\alpha\delta n^{-1+\alpha}.                                            \tag{8}
$$
For any positive requested tolerances $\tau_\delta$, the integers $n(\delta)$ can also be chosen so that the full uniform force error divided pointwise by $|\nabla\widetilde P_{\delta,n}|$ is at most $\tau_\delta$. Every individual corrugated foliation excludes a nontrivial exact equilibrium by (6) and (2).

Indeed the actual graph displacement in $s_{\rm old}$ has size comparable to $\delta n^{-3}$ somewhere in the band and its third derivative in physical $\phi$ has size comparable to $\delta$. On this band the map from physical meridional radius to $s_{\rm old}$, together with its inverse, has a uniform $C^4$ bound for the frozen sequence. Thus the nonaxisymmetric part has two-sided $C^3$ size comparable to $\delta$ in the physical radial graph. The angular displacement in $C^0$ tends to zero faster. The graph estimate also gives the indicated lower bound for the embedding norm since $X_0$ is equivariant. The upper bound follows from uniform $C^4$ bounds for $Y_\delta$ and (5).

For the upper error bound, the geometry difference $X^\eta-Y_\delta$ is $O(\delta/n)$ in $C^2$ and $O(\delta)$ in $C^3$, hence $O_\alpha(\delta n^{-1+\alpha})$ in $C^{2,\alpha}$. For two such embeddings separated by $d$ in $C^{2,\alpha}$, the difference of their $A$ is $O(d)$ in angular $C^{1,\alpha}$, with $s$ derivative $O(d)$ in angular $C^{0,\alpha}$. Subtract the periodic harmonic equations and apply divergence-form Schauder estimates. They give $O(d)$ in angular $C^{2,\alpha}$ for the differences of $u_i$. Differentiating once in $s$ gives $O(d)$ in angular $C^{1,\alpha}$ for the differences of their transverse derivatives. These estimates control $G,D$ in supremum norm by $O(d)$. All ellipticity and coefficient bounds are uniform here.

On $J_*$ the WKB coefficients and their first derivatives stay bounded independently of $\delta$. In fact $c_2=I(\psi)$, $JB^\theta=\psi_s$, and $c_1$ is $\psi_s$ times the smooth uniformly $C^1$ factor $\overline{h_{\theta\theta}/J}^{\,\theta}\sqrt{1-s}/(2s)$, where the bar here denotes the $\theta$ average. This follows by taking the poloidal period of $B^\flat$. Here $\psi_s=K e^{(t-t_+)/\delta}/(2t)$, and the distance to $t_+$ absorbs the factors $1/\delta$ produced by derivatives on the fixed band. Outside $J_*$ the geometry and all the harmonic data agree exactly. The force formula and exact balance on $Y_\delta$ now prove (8). The frozen pressure satisfies $|P_\delta'(s)|=|A|K^2e^{2(t-t_+)/\delta}/(2t)$ with fixed nonzero scalar $A$, so its minimum is at least $c e^{-2(t_+-t_-)/\delta}$. Taking $C_\alpha\delta n^{-1+\alpha}\le \tau_\delta c e^{-2(t_+-t_-)/\delta}$ gives the claimed pointwise relative estimate. The residual here is a supremum of the complete physical force vector.

The field itself breaks continuous axial symmetry. The unchanged shell boundary forces any possible continuous rotational symmetry axis to be the vertical axis by the compact torus argument in Section 2. At a label with $h(s)\ne0$, compare the physical angles $\phi=\pm\pi/(2n)$. The two points have the same $s_{\rm old}=s$ and the same $\theta$. Tangency to (5) gives $B^{s_{\rm old}}=\eta h(\partial_\phi k)B^\phi$ there because $\partial_\theta k=0$. The right sides have opposite signs. An axisymmetric field would have identical old-coordinate components at the two points. This contradicts $B^\phi$ bounded below on the band, which follows from the uniform harmonic comparison and $I(\psi)/R^2$ bounded below. This example uses increasing angular frequency. A nonaxisymmetric displacement of order $\delta$ in $C^0$ at a fixed toroidal frequency is a different approximation question.

## 4. Check of the WKB construction and its winding

The frozen construction reduces exactly to $\delta^2\Delta^*\psi-(1+A\delta R^2)\psi=0$, with $I(\psi)^2=I_0^2-\psi^2/\delta^2$, $P=-A\psi^2/(2\delta)$, $0<K<I_0$ and fixed $A\ne0$. In the auxiliary annulus $a<r<b$ away from the axis and $R=0$, $|\nabla r|=1$, $\Delta^*r=1/(rR)$. Conjugation by $e^{(r-b)/\delta}$ therefore gives $\delta T+\delta^2\Delta^*$, $T=2\partial_r+1/(rR)-AR^2$. Solve $Ta_0=0$ with terminal value one and $Ta_j=-\Delta^*a_{j-1}$ with zero terminal values through $N\ge4$. The function $a_0$ has a uniform positive minimum. Take the elliptic Dirichlet solution with data of the expansion at both boundaries. The comparison barriers $C\delta^{N+1}e^{(r-b)/\delta}a_0(1+b-r)$ dominate the signed remainder because $T[a_0(1+b-r)]=-2a_0$, and $1+A\delta R^2>0$ for sufficiently small $\delta$ for either sign of $A$.

After division by $e^{(r(x)-b)/\delta}$, on each interior ball of radius $\delta$ the solution remainder is $O(\delta^{N+1})$ and its rescaled equation has right-hand side $O(\delta^{N+2})$ in every fixed rescaled Hölder norm. Interior elliptic estimates and the product rule bound the first four relative derivatives of orders $j$ by $C_j\delta^{N+1-j}$. Thus the exact amplitude equals $a_0+O_{C^4}(\delta)$ on a closed buffer around the target. The leaf label $t=r+\delta\log a_\delta$ has $\partial_rt=1+O(\delta)$, so $Y_\delta$ is $O_{C^4}(\delta)$ from the circular embedding. Its inverse meridional radial chart is uniformly $C^4$ on smaller buffers. The normalized poloidal flux is $\psi=\delta K e^{(t-t_+)/\delta}$, and $I^2\ge I_0^2-K^2>0$ on the physical shell. Direct substitution gives exact force balance. Its pressure oscillation is $|A|K^2\delta(1-e^{-2(t_+-t_-)/\delta})/2$, while bounded convergence gives $E\to4\pi^2 I_0^2(\sqrt{1-t_-^2}-\sqrt{1-t_+^2})>0$. The frozen oscillation bound also gives a matching lower bound for the actual comparison distance.

For this field $F^\theta=\psi_s$ and $F^\phi=I(\psi)\overline{J/R^2}^{\,\theta}$ is bounded above and below by positive constants on the whole shell. Hence $w(s)\asymp e^{(t-t_+)/\delta}$ and $\int_I w^2ds\asymp\delta$. This verifies sharpness of the winding budget in (1). For comparison the known integer-$2$ family satisfies $w=2/\sqrt5$ on every regular leaf, and the integer-$\pm N$ and zero-transform families fall under the separate conclusions of (1). Their published exact three-dimensional structure is compatible with these bounds. Approaching the specified circular foliation on a fixed-thickness shell and attaining a linear pressure difference impose the additional winding and localization conditions proved here. [Landreman, sections 2–3](https://arxiv.org/html/2609.26742v2) · [Issan, José, Landreman, Citrin and Tracey, sections 2–3](https://arxiv.org/html/2611.07672v1)

The Fourier obstruction concerns the explicit deformations (5). The approximation supplies smooth, genuinely three-dimensional fields with arbitrarily small strong force error. Existence of a genuinely nonaxisymmetric exact family at the linear pressure scale on these fixed-thickness near-circular shells remains unresolved by these arguments.
