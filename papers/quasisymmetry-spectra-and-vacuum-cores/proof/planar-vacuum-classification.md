# Exact Boozer quasisymmetry around a planar vacuum magnetic axis

The proof uses the vacuum equations and closed magnetic surfaces.

## Theorem

Let B be a smooth nonvanishing divergence-free and curl-free field in a connected Euclidean domain. Suppose an inner solid torus is foliated off a smooth embedded closed magnetic axis Γ by smooth nested magnetic tori shrinking to Γ, with the usual smooth marked Boozer angles and toroidal flux on the regular tori. Assume Γ is contained in a plane. On each sufficiently small regular torus suppose |B| is a function of Mθ−Nζ for some coprime integers with M≥1. The helicity and profile may initially be chosen separately on every torus.

There are cylindrical coordinates about a single straight line, with azimuth φ and radius R, in which
\[
                  B=C\nabla\phi=C e_\phi/R,\qquad C\ne0
\]
throughout the connected vacuum domain. The axis Γ is a circle. If B is smooth up to and tangent to the entire boundary of a bounded smooth domain, the same rotation preserves that domain. In particular a noncircular planar axis cannot support such volumetric quasisymmetry, and a planar-axis vacuum configuration with genuine poloidal winding cannot be exactly quasisymmetric even on a whole arbitrarily thin core.

No transform, shear, twist, irrational-density or transverse Morse condition is imposed. In a marking with a physically unwound longitude, the surviving field has zero transform. An integral change of longitude can change its numerical representation. The proof never divides by Mι−N, a pressure derivative, a current or a Hessian eigenvalue.

## 1. A vacuum symmetry action at the physical axis

Put E=|B|² and β=B♭. On any small torus a meridional fibre in a physical disk transverse to Γ is a primitive meridian. For completeness, the longitudinal angle of a sufficiently thin physical tube has nonzero derivative on B. Its restriction to each small compact magnetic torus is therefore a circle fibration over the axial circle. The induced first-homology map to that circle is onto. Indeed the magnetic torus bounds a solid core, its boundary generates the longitude of that core, and the core contains Γ itself, which winds once around the reference tube. Consequently the fibre is connected, and is a primitive meridian: it generates the kernel of projection to the longitudinal circle, which agrees with the kernel of inclusion into the solid core. The phase Mθ−Nζ winds nontrivially on it, hence the disk's intersection with the torus realizes its full strength range. Shrinking the torus at any axis point gives a single constant E₀>0 on the entire axis. In vacuum
\[
 \nabla_B B=\tfrac12\nabla E,\qquad
 \nabla E|_\Gamma=2E_0\,\kappa n
\]
wherever the curvature κ is positive, with principal normal n. Some point of the closed axis has positive curvature. The two opposite normal rays there thus have distinct values of E on every sufficiently small torus. Each such torus has a nonzero angular Fourier mode. Its primitive Fourier line is unique, and is locally constant in the radial label because any nonzero coefficient stays nonzero nearby. Connectedness fixes the line on a whole punctured core.

Use the associated primitive generator H=N∂θ+M∂ζ. The Boozer formulas are
\[
 B=(\iota\partial_\theta+\partial_\zeta)/\mathcal J,\quad
 \beta=K\,d\psi+I\,d\theta+G\,d\zeta,\quad
 \mathcal J=(G+\iota I)/E .
\]
Here dβ=0 gives Kθ=I′ and Kζ=G′. Angular integration gives I′=G′=Kθ=Kζ=0, on rational as well as irrational leaves. Thus H preserves B, β and Euclidean volume, and β(H) is constant. Since it preserves E, β and volume, it commutes with the smooth vector field Y defined by i_Y vol=dE∧β. This Y is transverse to Γ at a point of nonzero curvature. A short Y-flow pulls the already smooth nonzero H from outside the axis to a neighborhood of that point. Agreement on the complement of points whose short flow segment meets Γ, a dense set since the swept set is at most two-dimensional, gives agreement everywhere off the axis. Commutation with B then transports this extension around the closed orbit. The flow keeps Γ invariant by continuity from the invariant shrinking tori. Any shorter isotropy period on Γ would fix neighboring regular points moved by Y, so the action period stays primitive there. In particular curvature is positive on the whole axis by invariance of the nonzero Y along its H-orbit. Near-axis H-orbits are homotopic to the axis orbit, so the longitudinal winding gives M=1 in the original marking.

Rescale B and H by nonzero constants so that both equal the arclength tangent T on Γ. Then E=β(H)=1 on Γ and β(H)=1 everywhere in the core. The closed form (H×B)♭ is exact in the solid core. Closedness follows from [H,B]=0 and the two volume-preserving properties, and the period on the core vanishes because H and B are parallel there. Write this form as dΦ. Every regular torus is a level set in the weak sense that Φ is constant on it. No regularity of Φ as a magnetic label is needed.

On the smooth quotient disk, dΦ=0 at the centre. If the first nonzero homogeneous term of Φ−Φ(0) exists, choose a ray in the physical transverse disk on which that term is nonzero. Every sufficiently small enclosing leaf intersects that ray, so its value has the same strict sign. The first homogeneous term consequently has one sign in all directions and has even degree. The same argument works in any smooth local section of the free action. The Hessian is semidefinite; if it vanishes then Φ−Φ(0)=O(r⁴), including the case flat to all orders. The conclusion includes an interval on which H and B are parallel.

## 2. A first-order identity before any Hessian normalization

Use the magnetic potential s modulo the length of Γ, so ds=β and Hs=1. This is possible since β is closed and its period on Γ is its length in the present normalization. On the quotient choose ξ=E−1 and a second coordinate v so the oriented volume form is ds dξ dv. Here dξ is nonzero on the entire axis, and i_H vol induces the area form used to choose v. Write F(s,ξ,v) for the Euclidean position; all quotient coordinates are constant on the H-orbits. Along Γ, with Frenet binormal b and torsion τ,
\[
 T=F_s,\quad W=F_\xi=a n+w b/a,\quad V=F_v=b/a,\quad
                       a=1/(2\kappa)>0 .
\]
Indeed β annihilates both transverse derivatives, dξ(W)=1, dξ(V)=0 and det(T,W,V)=1. The real function w(s) is periodic. Set A=Φξξ, J=Φξv, S=Φvv at the quotient centre. They are constants along the entire axis and form a semidefinite matrix. The identity dΦ=(H×B)♭ gives
\[
                 B=(1+\xi)F_s+\Phi_v F_\xi-\Phi_\xi F_v .
\]
At the axis this implies
\[
 B_\xi=T+W'+JW-AV,\qquad B_v=V'+SW-JV .
\]
Primes denote arclength derivatives. Since dβ=0, Bξ·V−Bv·W=0 by commutation of coordinate derivatives. The Frenet formulas give W′·V−V′·W=2τ+w′/a². Therefore
\[
 \boxed{\quad w'=A-2Jw+S w^2 + S a^4-2a^2\tau. \quad}                 \tag{1}
\]
For a planar axis τ=0. In (1), the first three terms are the Hessian quadratic form on (1,−w). If S≠0, adding S a⁴ makes the integrand everywhere strictly of the sign of S, which contradicts periodicity of w. If S=0, semidefiniteness gives J=0, and periodicity then gives A=0. This includes both orientations, rank one and rank zero. Hence Φ−Φ(0)=O(r⁴) on a planar axis. More generally the same Hessian conclusion holds on a space axis if ∮τ κ⁻² ds=0.

## 3. Independent second-order calculation in fixed physical coordinates

The exact vector identity H=(B+B×∇Φ)/E and H(E)=0 now give B(E)=O(r³). Write the planar tubular coordinates as γ(s)+x n(s)+y b, with arclength s now denoting the geometric coordinate in this chart. The Euclidean metric is
\[
 (1-\kappa x)^2ds^2+dx^2+dy^2 .
\]
Write B=∇t locally for the multivalued vacuum potential, normalized so t=s on Γ. All its derivatives are periodic. Write p=κ′/κ. The axis equations Δt=0 and B(E)=O(r³) prescribe the quadratic Taylor term of t as (−p x²+p y²)/2. Explicitly, for a provisional quadratic term (h x²+2jxy+k y²)/2, the axis Laplace equation gives h+k=0. The terms of degree one in B(E) are 2(κ′+κh)x+2κj y, yielding h=−p and j=0. Denote the cubic term by (a₃x³+3b₃x²y+3c₃xy²+d₃y³)/6. Then
\[
 \begin{split}
 E&=1+2\kappa x+A_2 x^2+D_2 y^2+O(r^3),\\
 A_2&=3\kappa^2-p'+p^2,\qquad D_2=p'+p^2 .
 \end{split}
\]
For h₀=1−κx the physical Laplacian is h₀⁻¹∂ₛ(tₛ/h₀)+h₀⁻¹∂ₓ(h₀tₓ)+tᵧᵧ. Its x coefficient gives a₃+c₃=−2κ′. In B(E)=tₛ Eₛ/h₀²+tₓ Eₓ+tᵧ Eᵧ the sum of the x² and y² coefficients is
\[
 A_2'+D_2'+4\kappa\kappa'+\kappa(a_3+c_3)-2p A_2+2p D_2=0.
\]
Substitution yields (κ²+4p²)′=0. At the maximum and the minimum of κ on the closed curve, p=0. Both extreme curvatures are therefore equal. A closed embedded planar curve of positive constant curvature is a circle. The calculation also provides an independent direct check of the low-order plane specialization of the [earlier Frenet identity](../../euclidean-rotational-rigidity-exact-quasisymmetry/proof/CHARACTERISTIC_AXIS.md).

## 4. From a circular vacuum axis to the pure toroidal field

Let K be the ordinary rotation generator around the normal through the circle centre, normalized to agree with H on Γ. The following circular-axis argument uses only the periodicity of H, div H=0, [H,B]=0 and L_H β=0. It is included to specify the hypotheses of the [all-order axis lemma](../../euclidean-rotational-rigidity-exact-quasisymmetry/proof/MAGNETIC_AXIS.md).

Scale H and K together to take K=∂φ. Then X=H−K vanishes on Γ, div X=0 and (∇X+∇Xᵀ)B=0 since K is Killing. In orthonormal cylindrical components write X=(u,V,w), Tₚ=(u,w), x=R−R₀, y=Z−Z₀, e_R=(1,0), h=(B_R,B_Z)/Bφ, and Sₚ=∇Tₚ+∇Tₚᵀ with planar derivatives. Here h=O(r). The three strain relations and divergence give
\[
 \nabla V=-S_p h-(\partial_\phi T_p-Ve_R)/R,\quad
 \operatorname{div}T_p=-h^T S_p h/2,\quad
             \partial_\phi V+u=-R\operatorname{div}T_p .
\]
If a lowest nonzero transverse degree k≥1 existed on the closed axis, the first equation would give V_k=0, the next two would give u_k=0 and ∂ᵧw_k=0. Thus w_k=c(φ)x^k. If h=G(φ)(x,y)ᵀ+O(r²), the coefficient of x^(k−1) in the planar curl of the first equation gives
\[
                    c'/R_0 + (kG_{11}-G_{22})c=0 .
\]
Every nonzero real solution has fixed sign. On the other hand the time-2π map of H is the identity. Its leading vertical displacement is x^k∫₀²πc(φ)dφ, while the errors in R and the azimuthal clock during a circuit have order at least k+1. This holds also at k=1 because the leading vertical term is independent of y. The resulting zero mean is impossible. Therefore X, and hence [K,B]=−[X,B], vanish to every transverse order.

Vacuum implies ΔB=0 in Cartesian coordinates. The commutator is real analytic and vanishes in an open circular tube. In a smaller ordinary tube with meridional disk, rotational invariance and dβ=0 give
\[
                   B=C\nabla\phi+\nabla v(R,Z)
\]
with single-valued v on the disk and C a constant. Indeed RBφ is constant and the meridional component is curl free. Choose a compact inner solid core W bounded by a magnetic torus in this tube. The divergence theorem and tangency yield
\[
      0=\int_{\partial W}v B\cdot n=\int_W B\cdot\nabla v
        =\int_W|\nabla v|^2 .
\]
The constant C is nonzero. The identity B=C∇φ propagates analytically through the connected domain with the rotation axis line removed, which is still connected because a path can locally detour around a line in an open three-dimensional set. The line cannot meet the domain, as the displayed field would be singular there. If the field is smooth to a bounded magnetic boundary, it also stays away from that line on the closure. K is everywhere a smooth nonzero multiple of B, hence is tangent to the boundary, and its complete circular flow preserves the domain.

## 5. Physical scope and tests

Every pure field C eφ/R in a thin torus of revolution around a circle R=R₀, Z=Z₀ supplies a vacuum realization. Any nested family obtained by rotating meridional ovals works. For example toroidal flux through the meridional disk uses the positive density C/R when C>0; its area angle makes Boozer coordinates with ζ=φ, ι=0 and |B|=|C|/R depending on the poloidal angle. All field lines close. A magnetic axis in this example means the core of the specified foliation; isolated ellipticity was never required.

Sengupta and collaborators give genuinely three-dimensional Euclidean vacuum fields with exact nested surfaces around noncircular axes, including an explicit planar-axis family with axis transform √2/7 and magnetic shear. Equation (11) and Appendix A.5 identify that member. The theorem rules out every exact positive-poloidal-index single-helicity *core* for this planar member. Their construction establishes flux surfaces and vacuum balance and offers a physical comparison; it makes no claim of exact core quasisymmetry. Plunk and Helander rule out global quasi-axisymmetry perturbatively near a vacuum-axisymmetric configuration. Their single-surface solutions have different hypotheses. [Sengupta et al., sections on nested surfaces and axis transform](https://arxiv.org/html/2610.28466v1#A5) · [Plunk and Helander](https://doi.org/10.1017/S0022377818000259) · [Sengupta et al., near a surface](https://arxiv.org/abs/2011.08149)

The known first-order sigma equation of Garren–Boozer theory already rules out a nonresonant elliptic planar vacuum axis within its regular expansion. Here (1) retains a general semidefinite Hessian, including singular and completely flat cases, and the next physical order and harmonic continuation identify the actual field. A curved nonplanar axis with nonzero torsion integral requires additional equations. The statement also allows the outer vacuum to lack a global flux foliation, provided it connects to the nested core. [Landreman, Sengupta and Plunk](https://doi.org/10.1017/S0022377818001344)
