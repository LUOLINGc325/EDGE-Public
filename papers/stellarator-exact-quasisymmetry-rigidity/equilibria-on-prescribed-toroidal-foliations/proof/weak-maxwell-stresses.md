# Weak Maxwell stresses on a prescribed toroidal foliation

Let a smooth compact Euclidean shell be parametrized by $X:[s_-,s_+]\times\mathbb T^2\to\overline\Omega$, with $s$ a regular leaf label. A magnetic trial field is smooth, solenoidal and tangent to every leaf. Write $S(M)=M-\tfrac12(\operatorname{tr}M)\mathbf1$. The topology is weak $L^2$ for fields and weak-star finite Radon measures on the closed shell for their second moments. Thus the energy is bounded and possible concentrations at a leaf or a boundary are included.

**Closure theorem.** The pairs obtainable as
$$
     B_j\rightharpoonup b,\qquad (B_j\otimes B_j)\,dx
                          \stackrel{*}{\rightharpoonup} M
$$
are exactly those satisfying
$$
 b\in L^2,\quad b\cdot\nabla s=0,\quad \operatorname{div} b=0,\qquad
 M=M^{\mathsf T},\quad M\nabla s=0,\qquad C=M-(b\otimes b)\,dx\succeq0 .        \tag{1}
$$
The tensor inequality is an inequality of measures. The energies converge to $\operatorname{tr}M(\overline\Omega)$. The weak bulk Lorentz forces realizable with prescribed weak mean $b$ are precisely $\operatorname{div}S(M)$ in $\mathcal D'(\Omega)$ for (1). In particular a specified pressure force reduces to the convex feasibility problem $\operatorname{div} S(M)=\nabla P$. Bounds on force in strong norms or on the current require additional information.

Necessity of (1) follows by passing the linear constraints to the limit and applying weak lower semicontinuity to $\int\zeta|a\cdot B_j|^2\,dx$ for $\zeta\ge0$ and smooth vector tests $a$. Bounded energy gives a convergent subsequence of the stresses. For solenoidal fields the force is exactly $\operatorname{div}S(B\otimes B)$, so convergence of the second moments gives distributional convergence of the forces. We prove sufficiency by an explicit recovery.

## Angular stream functions

Write $y=(\theta,\phi)$, with period $2\pi$, $J=|\det(X_s,X_\theta,X_\phi)|$, and $E_a=\nabla s\times\nabla y^a$. The torus angle differentials are globally defined. The map $E:\mathbb R^2\to T\Sigma_s$ having columns $E_1,E_2$ is a smooth frame. For a smooth tangent covariance density $C(x)$ write $C=EHE^{\mathsf T}$. First take $H$ positive definite. There are finitely many nonzero integer vectors $k_l\in\mathbb Z^2$ and smooth real amplitudes $a_l$ on the parameter shell such that
$$
                      H=\sum_l a_l^2 k_l k_l^{\mathsf T}.                       \tag{2}
$$
At $H_*>0$, the three dyads of $H_*^{1/2}e_i$, where the $e_i$ make angles $0,2\pi/3,4\pi/3$, are a basis of symmetric $2\times2$ matrices and give $H_*$ with all weights $2/3$. Perturb the three directions to rational ones, clearing denominators and rescaling weights. The resulting linear decomposition has positive smooth coefficients in a neighborhood. Cover the compact matrix image by finitely many such neighborhoods, and choose a smooth square partition of unity subordinate to their preimages by normalizing ordinary smooth cutoffs by the square root of the sum of their squares. Multiplication by these cutoffs times the positive square roots of the local coefficients gives (2). Integer rescalings of the vectors, compensated in $a_l$, make all $k_l$ distinct up to sign.

For smooth $b$ satisfying (1), set
$$
 \psi_N=\frac{\sqrt2}{N}\sum_l a_l(s,y)\sin(N k_l\cdot y),\qquad
 B_N=b+\nabla s\times\nabla\psi_N .
$$
Tangency and divergence hold identically. Each correction has zero flux increment around both marked cycles on each leaf, since contraction with the natural leaf area form $J\,d\theta\wedge d\phi$ is, up to the orientation sign, $d_\Sigma\psi_N$. In particular the two increments of $b$ are preserved exactly. The leading oscillation is $\sqrt2\sum_l a_l\cos(Nk_l\cdot y)\,Ek_l$ with a uniform $O(N^{-1})$ correction for fixed amplitudes. Angular integration kills the linear terms, the distinct mixed frequencies, and the oscillatory half of each square. The remaining moment is (2) in the frame $E$. This works up to both boundaries. For smooth tests the errors averaged in the angles tend to zero uniformly in $s$, by integration by parts. In particular the second moments restricted to each boundary surface converge weakly to the prescribed smooth boundary values.

For a smooth positive semidefinite $H$, first use $H+\alpha\mathbf1_2$, then let $\alpha\downarrow0$ diagonally. The two boundary tests may be included in the diagonal sequence. To handle a measure $C$, express its angular coefficient measure by the smooth left inverse $E^\dagger$, with $C=E(E^\dagger C (E^\dagger)^{\mathsf T})E^{\mathsf T}$. In the parameter cylinder push the measure slightly into the interior in $s$, convolve with a nonnegative smooth approximate identity periodic in $y$ of smaller support than that inward shift, and divide the resulting coordinate density by $J$ to give a density relative to $dx$. The push can be the affine contraction of the closed interval to a compact interior subinterval. These smooth positive semidefinite densities converge to the entire original measure, including its boundary mass. Smooth approximations of $b$ are obtained by convolving its two densities $Jb^a$ in $(s,y)$, extending by zero in the transverse variable, then dividing by $J$ and using the basis $X_a$. This preserves $\partial_a(Jb^a)=0$ and gives strong $L^2$ convergence. Apply the finite construction at each stage and diagonalize the weak tests on the compact shell, including total trace. The energy convergence gives the uniform $L^2$ bound required for all weak field tests.

For smooth target data, weak convergence of both boundary stresses also gives convergence of the volume forces tested up to the boundary, by the divergence theorem. In general bulk stress limits alone do not determine boundary traces. Extending a smooth stress by zero gives the distribution $\mathbf1_\Omega\operatorname{div}S-(Sn)\,dA_{\partial\Omega}$, with $n$ the outward boundary normal.

## Nonvanishing trials

For zero weak mean, every covariance in (1) has a bulk recovery by fields which are individually nowhere zero. For a fixed smooth stage of (2) choose smooth periodic functions $h_l(u)$ on a second circle, with disjoint closed supports, nonempty open gaps and $\langle h_l^2\rangle_u=1$. Choose a smooth unit covector $p(u)\in\mathbb R^2$ perpendicular to $k_l$ on a neighborhood of each support, connecting the prescribed constants through the gaps. At frequencies $K,N$ take
$$
   B_{K,N}=E\!\left\{\eta\,p(Ks)+
   d_y\!\left[\frac{\sqrt2}{N}\sum_l h_l(Ks)a_l(s,y)\sin(Nk_l\cdot y)\right]\right\}. \tag{3}
$$
Here $d_y$ is the vector of angular derivatives. Both terms are exactly solenoidal and tangent, since the first angular covector has leafwise constant coefficients and the second is a stream derivative. At most one wave is active. Its leading covector is parallel to $k_l$, and the angular-amplitude derivative error is $O(N^{-1})$, uniformly in $K$ at this stage. For $N$ sufficiently large relative to $\eta^{-1}$, the projection onto $p(Ks)$ is at least $\eta/2$ everywhere. In gaps the covector is exactly $\eta p(Ks)$. First average the angular frequency $N$, then the radial frequency $K$, then send $\eta\downarrow0$. The diagonal sequence has zero weak field, covariance $EHE^{\mathsf T}$ and each member is nowhere zero. The regularization and measure approximation above extend this bulk assertion to (1). Zero flux for each field would obstruct this construction. A smooth field with both leaf periods of its contraction with $J\,d\theta\wedge d\phi$ zero has an exact stream differential and hence zeros at extrema.

For smooth covariance with strictly positive trace one can also match the boundary traction in the nowhere-zero construction. Cut off the radial packets in endpoint layers of width tending to zero, starting and stopping their periodic schedule inside an open gap. In those layers insert a single angular packet with fixed $k$, taking its boundary amplitude to be $\sqrt{\operatorname{tr}M}/|Ek|$, and tapering it to zero before the bulk schedule starts. Rotate the small bias inside an inactive gap so it is perpendicular to the boundary packet. At each endpoint the weak trace of $|B|^2$ is $\operatorname{tr}M$, as follows by angular averaging. Each endpoint layer can be chosen to have vanishing total energy by choosing its width after fixing the bounded amplitudes for the smooth stage. A phase shift and choice of the radial frequency place both faces of the interior schedule inside gaps. Tangential fields have $S(B\otimes B)n=-|B|^2n/2$, so matching this scalar trace suffices for tests up to the boundary. The two individual boundary covariance matrices in this variant may differ from the prescribed ones.

For prescribed nonzero $b$, nonvanishing can genuinely fail. Take $H_0(y)=\cos\theta+\cos\phi$, $b=E\,d_yH_0$, and $M=b\otimes b\,dx$. Any recovery would converge strongly to $b$ in $L^2$, by convergence of total trace. After extracting a subsequence this holds in angular $L^2$ on almost every fixed leaf. On a small coordinate disk about the strict maximum of $H_0$, the angular covector $E^{-1}B_j$ is closed by leafwise solenoidality and has a local potential $g_j$. After adjusting constants, $g_j\to H_0$ strongly in $W^{1,2}$ on the disk by Poincaré. On an annulus whose concentric circles lie below the value on a smaller central disk by a fixed margin, Fubini and a further subsequence give strong $W^{1,2}$ convergence of the traces on one such circle. One-dimensional Sobolev embedding makes that convergence uniform. Interior $L^2$ convergence supplies points where $g_j$ exceeds its entire boundary trace. Its maximum on the enclosed disk is interior, so $B_j$ vanishes there. This argument allows arbitrary leaf periods at every stage. It rules out a universal nowhere-zero strengthening for arbitrary means.

## Scalar pressure and parallel surfaces

For any toroidal generating surface take a compact regular two-sided family of its Euclidean normal offsets and use the distance label $s$, so $n=\nabla s,\ |n|=1,\ \nabla_n n=0$. In normal coordinates let $J(s,y)>0$ be the volume density. For $M=m(\mathbf1-n\otimes n)$ one has $S(M)=-m n\otimes n$ and
$$
      \operatorname{div}S(M)=-J^{-1}\partial_s(mJ)\,n.
$$
This follows from $\partial_s J=J\operatorname{div} n$. Given any smooth $P(s)$, take
$$
      m(s,y)=J(s,y)^{-1}
             \left[C_0-\int_{s_-}^sJ(v,y)P'(v)\,dv\right]
$$
with $C_0$ larger than the supremum of the integral. Then $m>0$, and (3) realizes $\nabla P$ weakly with bounded energy, zero weak magnetic field and individually nowhere-zero tangent solenoidal fields. Normalizing the endpoint packets as above permits every smooth test up to the boundary.

Conversely, on any regular foliation with $n=\nabla s/|\nabla s|$, the tangential part of $\operatorname{div}S(m(\mathbf1-n\otimes n))$ is $-m\nabla_n n=-m\nabla_\Sigma\log|\nabla s|$. A strictly positive isotropic tangent covariance balancing leaf pressure therefore forces $|\nabla s|$ to be constant on each connected leaf. Relabel by integrating $1/|\nabla s|$ in $s$. The new unit normal is a distance gradient with straight integral curves and the foliation is a family of parallel offsets over its regular range. For other geometries anisotropic tensors remain available in the convex problem (1).

This proof uses the classical oscillatory-wave mechanism of compensated compactness. In leaf coordinates the constraint on the density is ordinary two-dimensional divergence, and every tangent polarization admits an orthogonal nonzero wave covector. The fully three-dimensional symbol of leafwise divergence drops rank in the purely transverse direction. The stream construction handles the geometry and boundary directly. General results on PDE-constrained Young measures and the stress constructions of the Euler differential-inclusion literature provide the relevant context. The present calculation concerns a kinematic trial sequence and its distributional Lorentz force. [Murat](https://www.numdam.org/item/ASNSP_1978_4_5_3_489_0/) · [Tartar](https://www.numdam.org/item/SEDP_1978-1979____A9_0/) · [Fonseca and Müller](https://doi.org/10.1137/S0036141098339885) · [Arroyo-Rabasa](https://doi.org/10.1007/s00205-021-01683-y) · [De Lellis and Székelyhidi](https://doi.org/10.4007/annals.2009.170.1417)
