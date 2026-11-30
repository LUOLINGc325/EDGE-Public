# A computable whole-volume rotation bound for sheared equilibria with scalar pressure

The measured input is a marked fit of the flux foliation, the Cartesian magnetic field and scalar pressure, with certified spectral tails. For each prescribed accuracy the theorem gives a terminating search for one finite spectral test. Passing that test gives one Euclidean rotation axis for every angle of a full turn and for the complete closed plasma. The classification input is the finite-pressure rotational rigidity theorem. Its hypotheses enter in Section 2. [Finite-pressure rotational rigidity theorem](../../euclidean-rotational-rigidity-exact-quasisymmetry/paper.md)

## 1. Data and closed admissibility conditions

Fix numerical units. Write \(Q=\overline{\mathbb D}^2\times\mathbb T\), \(q=(x,y,\phi)\), \(s=x^2+y^2\). Use Euclidean distance on the disk and chordal distance on the unit circle, combined in the product Euclidean norm. Supply one marked embedding \(X:Q\to\mathbb R^3\), three Cartesian components \(U=B\circ X\), and a scalar function \(\Pi\) on \([0,1]\) with physical pressure \(p\circ X=\Pi(s)\). The transverse chart is regular in \(x,y\), including the core \(x=y=0\). Thus this class specifies a quantitatively controlled, nondegenerate disk foliation. The polar angle has no value on its core.

For the uniform theorem all scalar prior bounds, including \(l,L,p_*,f_-,f_+,v_*\), are rational or supplied with computable real names. The algorithms for coefficient tails and interval witnesses are uniform input promises.

1. On the square \([-1,1]^2\) times the circle, the components of \(X,U\) admit tensor Chebyshev expansions in \(x,y\) and real sine/cosine expansions in \(\phi\). The coefficients of \(\Pi\) on \([0,1]\) use rescaled Chebyshev polynomials. All real coefficients \(a_i\) belong to specified intervals \([-w_i,w_i]\). The nonnegative bounds are uniformly computable and, for each integer \(k\ge0\) and positive rational \(\eta\), a supplied algorithm finds a cutoff \(N\) with
   \[
   \sum_{|i|>N} (1+|i|)^{2k}w_i<\eta .
   \]
   Here \(|i|\) is the sum of frequencies/degrees, with each component and sine/cosine multiplicity counted. A finite-parameter specification is \(w_i=A\exp[-\rho |i|^\sigma]\), with positive rational \(A,\rho\) and \(0<\sigma\le1\) rational. The polynomial number of indices per shell gives the effective tails by the integral test. In particular \(\sigma=1/2\) permits a non-quasianalytic smooth prior. Markov's inequality for Chebyshev derivatives, with the known scale factors for \([0,1]\), bounds every mixed derivative by a constant times the displayed summand. The extension over the square is a prior on the data representation. Only the physical disk carries the MHD equations. Finitely many unqualified measurements cannot certify an infinite tail.
2. Specify positive rational lower bounds for \(J=\det DX,\ |U|\) on \(Q\), and constants \(0<l<L\) with
   \[
   l\,d_Q(q,q')\le |X(q)-X(q')|\le L\,d_Q(q,q') \quad(q,q'\in Q).
   \]
   A transverse orientation is chosen so \(J>0\). Fix \(\mu _0>0\) computable and \(-\Pi'(s)\ge p_*>0\) throughout \([0,1]\). Increasing pressure can instead be prescribed with the opposite fixed sign.
3. Set \(\Omega^\mathrm{cl}=X(Q)\) and \(C=(DX)^{-1}U\). Impose \(xC^x+yC^y=0\), \(\operatorname{div}B=0\) and \((\operatorname{curl}B)\times B=\mu_0\nabla p\) throughout \(\Omega^\mathrm{cl}\). These are closed equalities in physical coordinates. For evaluation, \((D_{\rm phys}B)\circ X=DU(DX)^{-1}\) and \((\nabla_{\rm phys}p)\circ X=(DX)^{-\mathsf T}d(\Pi(s))\). Tangency holds at the outer boundary. For fixed \(\phi\), continuity and tangency along the two coordinate axes give \(C^x=C^y=0\) at the core. There \(C^\phi\ne0\) by the field lower bound. The core is a closed magnetic orbit, and is precisely the critical circle of the pressure.
4. Let \(f(s)\) be the derivative of toroidal flux per radian, and \(\iota(s)\) the marked transform given in Section 2. Require \(0<f_-\le f(s)\le f_+\). Fix a rational interior compact interval \(I_*\) and require \({\rm osc}_{I_*}\iota\ge v_*>0\). Finally, give positive computable rational witnesses \(a_{I,h}\), uniformly in each nondegenerate closed rational interval \(I\Subset(0,1)\) and rational \(h\), and require
   \[
   \int_I|\iota(s)-h|^2\,ds\ge a_{I,h}.
   \tag{1}
   \]
   The interval oscillation excludes a globally constant irrational transform. Equation (1) excludes a rational plateau on any open interval, while allowing an irrational plateau with admissible witnesses. Every individual continuous transform with no rational plateau has strictly positive integrals. A class needs common lower bounds. The simple finite-parameter choice \(|\iota'|\ge m>0\) with one sign implies (1) with \(m^2|I|^3/12\), and gives \(v_*=m|I_*|\). Indeed, \(\int_I(\iota-h)^2\ge (2|I|)^{-1}\int_I\int_I(\iota(s)-\iota(t))^2\,ds\,dt\). All bounds here concern the physical flux surfaces in the supplied foliation.

Call the coefficient tuples meeting these conditions \(K\). Different gauges of the physical fit can represent the same equilibrium. No parametrization or enumeration of exact MHD solutions is required for the search. An ordinary fixed \(C^k\) ball by itself would give a limiting field with only finite regularity, while the invoked classification requires smoothness.

## 2. Physical observation

On each regular torus put \(x=\sqrt s\cos\vartheta,\ y=\sqrt s\sin\vartheta\). The physical area form per unit \(ds\) is \(\omega=(J/2)\,d\vartheta\wedge d\phi\). Define the leaf one-forms
\[
 \alpha=(J/2)(C^\phi d\vartheta-C^\vartheta d\phi),\qquad
 \beta=U\cdot(X_\vartheta d\vartheta+X_\phi d\phi),\qquad
 C^\vartheta=(xC^y-yC^x)/s.
\]
Divergence gives \(d_{\rm leaf}\alpha=0\). Force balance gives tangency of \(\operatorname{curl}B\) on every regular pressure surface, hence \(d_{\rm leaf}\beta=0\). Write \(A\) for their period matrix, with rows \(\alpha,\beta\), columns positively marked meridian and longitude. Then
\[
 \det A=Z(s)=\int (J/2)|U|^2\,d\vartheta\,d\phi>0,\quad
 f(s)=A_{11}/(2\pi),\quad \iota(s)=-A_{12}/A_{11}.
\]
Indeed \(\alpha\wedge\beta=|U|^2\omega\), and integrating \(\iota_BdV=ds\wedge\alpha\) on a fixed longitude slice gives the flux formula. The meridional integral for \(f\) only uses \(JC^\phi/2\) at \(\phi=0\) and extends continuously to \(s=0\). The actual normalized toroidal flux is \(\int_0^s f/\int_0^1f\). In particular the pressure derivative with respect to physical toroidal flux is nonzero. Each limit in \(K\) has the primary theorem's embedded closed domain, core, smooth fields, regular Boozer charts, pressure and shear assumptions.

Integrating \(2\pi A^{-1}(\alpha,\beta)^{\mathsf T}\) gives angles \(\Theta\) modulo \(2\pi\), from base point \((0,0)\). The differential is invertible and the map has degree one by its periods. The two forms have constant leaf components in these coordinates, giving the covariant and contravariant Boozer representations. Haar probability is \(dH_s=|U|^2\omega/Z(s)\). A change of base point changes Fourier phases, preserving their powers. All computations involving \(1/s\) take place on compact interior shells, with computable lower bounds on all denominators. This construction divides by neither a shear nor a resonance divisor. [Physical coframe and spectral identities](spectral-bounds-and-marked-coframe.md)

Use the probability radial measure \(d\nu=f(s)ds/\int_0^1 f\), and \(b=|U|\). For \(k\ne0\), integrate \(b_k(s)=\int b\, e^{-ik\cdot\Theta}\,dH_s\). Use increasing closed \(I_j=[1/(j+2),1-1/(j+2)]\), \(j\ge1\). Define \(d_j\) using exactly the modes \(0<|k|_2\le j\) integrated over \(I_j\) with the original measure. From their total power subtract the maximum power on one allowed primitive integer line (nonzero meridional index), taking zero for the maximum of no nonzero allowed powers. The unrestricted counterpart is \(D=E-\max_h W_h\). Then \(0\le d_j\uparrow D\). For each trial line the missing off-line power is nonnegative and bounded above by the total omitted power, which tends to zero by Parseval and monotone convergence. Thus \(D=0\) is exactly one allowed global helicity, including angularly constant strength. The full support of \(\nu\) and continuity on each regular shell promote almost-everywhere mode identities to every regular leaf. No strength or angle is fitted on the core.

## 3. The rotation bound and its computation

Let \(c=\int_Q XJ/\int_QJ\) be the Euclidean volume centroid, with measure \(dx\,dy\,d\phi\). For \(S=Q,\partial Q\) write \(G_S=\{(X(q),U(q),\Pi(s)):q\in S\}\), using the maximum of the position, vector and scalar block norms in the chosen units. For a unit \(n\) and rotation matrix \(R=R(n,t)\) through angle \(t\), act by
\[
 g_{n,t}(x,u,p)=(c+R(x-c),Ru,p).
\]
Define
\[
 H_Y(n)=\max_{0\le t\le2\pi}\max_{S=Q,\partial Q}d_H(G_S,g_{n,t}G_S),
 \qquad {\cal R}(Y)=\min_{n\in\mathbb S^2}H_Y(n).
 \tag{2}
\]
All maxima and minima are attained. The projections in (2) control the whole closed domain and its boundary. For any rotated position that belongs to the original domain, graph discrepancy \(\eta\) also gives ordinary pointwise field discrepancy at most \((1+L_B)\eta\), where \(L_B\) bounds \({\rm Lip}(U)/l\) in the reference metric. Choose a graph point within \(\eta\) and use the bi-Lipschitz inequality. The same argument treats pressure. A preserving rotation fixes the volume centroid, so its line passes through \(c\). Consequently the finite-pressure rotational rigidity theorem gives
\[
                     D(Y)=0\ \Longrightarrow\ {\cal R}(Y)=0\quad(Y\in K).
 \tag{3}
\]

**Theorem.** From the prior specification and a positive rational \(\varepsilon\), an algorithm returns an integer \(j\) and a positive rational \(\delta\) such that, for every \(Y\in K\),
\[
 d_j(Y)\le\delta\quad\Longrightarrow\quad {\cal R}(Y)<\varepsilon.
 \tag{4}
\]
In particular \(D\le\delta\) suffices. There is a continuous nondecreasing computable function \(\omega\), determined by the prior data, with \(\omega(0)=0\) and \({\cal R}(Y)\le\omega(D(Y))\). The result applies for non-quasianalytic tails and has no finite parameter-dimension condition. Data error can be handled by an upper enclosure for \(d_j\) in (4) when the true equilibrium satisfies the specified priors.

**Proof.** The product \(P=\prod_i[-w_i,w_i]\) is effectively compact for testing open covers. For specificity, write \(a_i=w_i t_i\) with \(t_i\in[-1,1]\), and work on the fixed Hilbert cube of the \(t_i\). An enumerated collection of open rational cylinders covers this cube precisely when a finite subcollection does. For any finite list, pass to its maximum coordinate index. Coverage of the finite cube by finitely many rational open boxes is decidable by rectangular subdivision including faces. Thus a true cover can be certified by enumeration. Coordinates with zero weights cause no problem. Coordinatewise convergence gives convergence in each \(C^k\) norm by the effective tails. Evaluating the functions, derivatives and integrals on compact coordinate sets, to prescribed accuracy, uses finitely many coefficients. Uniform quadrature follows from derivative bounds or computable moduli. In particular disk, circle, sphere and products have finite computable nets with arbitrarily small certified radii.

The complement of \(K\) is effectively open in this cube. A strict failure of a geometry bound, a pressure inequality, tangency, or a Cartesian PDE equality has a witness in dense computable points (or point pairs), by continuity. One computes with \(DX^{-1}\) in the open region where its determinant is positive, and enumerates violations of its lower bound separately. A failed toroidal-flux bound has the same kind of witness. The strict failure of an inequality (1), or of the oscillation lower bound, is semidecidable by interval quadrature or finite nets on its particular compact interior shell. There are countably and effectively many conditions. No decision of an exact equality or membership in \(K\) is used. Outside the valid set, period and phase integrals, wherever needed, are evaluated on fixed loops and fixed cut-rectangle paths, first along \(\vartheta\) and then along \(\phi\). These are continuous computable extensions of the formulas to an open neighborhood of every valid tuple by inverting only where the indicated denominators have positive lower bounds on that shell. An arbitrary extension off \(K\) may depend on the cut. Its restriction to \(K\) is the physical observation. This also explains how each relative open condition below is enumerated by ambient cylinders. The centroid uses the positive volume lower bound. The maxima and minima in (2) are computable on \(K\) by finite nets, and locally wherever these formulas have valid denominators. On a regular shell, each \(d_j\) is computable by the integral formulas and a maximum over finitely many lines. For a local computation that reads finitely many coefficient intervals and obtains a strict inequality with margin, the same computation certifies an open cylinder. Exhaustion of precisions, finite coordinates and rational cylinders enumerates all such strict tests.

For \(j=1,2,\ldots\) consider the cover test
\[
 P\ \subset\
 (P\setminus K)\ \cup\ \{ {\cal R}<\varepsilon\}\
                          \cup\ \{d_j>2^{-j}\}.
 \tag{5}
\]
The last two sets mean the ambient open enumerations just described, exact upon restriction to \(K\). Dovetail the finite-cylinder certificate searches for all \(j\). At any \(Y\in K\) with \({\cal R}\ge\varepsilon\), (3) gives \(D>0\), hence \(d_j>2^{-j}\) for some \(j\). These open sets are increasing on \(K\), since \(d_j\) increases. Compactness yields one \(j\) covering all of the compact bad set. For that \(j\) the cube in (5) has a finite cylinder subcover. Return any certified \(j\) and \(\delta=2^{-j}\). Each particular cover search is a semidecision. The combined algorithm is total on the stated input promises. It works even when \(K\) is empty.

Choose a positive rational \(H\) bounding \(\max(2\sup|X|,\sup|U|)\) on the prior box, and a rational \(B_*\ge2H\). Matching each graph point with its own rotated image gives \({\cal R}\le B_*\). Run (4) with tolerances \(r_m=B_*2^{-m}\), \(m\ge1\). Reduce the returned thresholds to positive rationals \(\delta_m\le2^{-m}\) with \(\delta_{m+1}\le\delta_m/2\). Set \(\omega(t)=B_*\) for \(t\ge\delta_1\), prescribe \(\omega(\delta_m)=2r_m\), interpolate linearly between successive nodes and put \(\omega(0)=0\). On \([\delta_{m+1},\delta_m]\) the true defect is at most \(r_m\), the smaller endpoint value of the interpolant. Replacing all segments below \(\delta_m\) by the constant value \(2r_m\) approximates the function uniformly to \(2r_m\). Finite rational breakpoints hence suffice to compute \(\omega\) as a continuous real function. ∎

**Finding the axis from data.** Formula (2) permits a finite posterior calculation. Let the sphere, angle and the two reference sets have net radii \(h_n,h_t,h_q\), respectively, and let \(L_G\) bound the Lipschitz constants of the two reference graph maps. Evaluate their finite Hausdorff distances and choose the direction with smallest sampled worst-angle error. For the selected \(\widehat n\), exact centroid and exact sample values, Rodrigues' formula yields
\[
 H_Y(\widehat n)\le {\cal R}(Y)+5Hh_n+Hh_t+4L_Gh_q.
 \tag{6}
\]
Indeed \(\|R(n,t)-R(n',t)\|\le5|n-n'|\), and at fixed direction the bound is \(|t-t'|\). The Hausdorff sampling error is at most \(2L_Gh_q\) at each compared direction. Angle samples under-estimate the maximum by at most \(Hh_t\). Uniform enclosures of sample objectives with error \(e\) add \(2e\) for selection. A centroid uncertainty \(h_c\) costs at most \(2h_c\) in each affected objective. All mesh constants come from the supplied bounds. This yields an observable line and an upper error certificate even when several directions fit equally well. It is also possible to run the same proof for any prescribed fixed order of Cartesian field and pressure derivatives by attaching their derivative tensors to the graphs, with the orthogonal tensor action of \(R\). Uniform derivative tails and \(DX^{-1}\) give the required graph bounds.

The search in (5) has no supplied numerical running-time estimate. No instance of its covering algorithm has been executed here, and this argument gives no Hölder exponent or numerical tolerance for a published equilibrium.

## 4. Exact equilibria in the priors and a closure counterexample

Use \(\mu_0=1\), cylindrical coordinates \((R,\phi,z)\), and the Grad–Shafranov operator \(\Delta^*=\partial_{RR}-R^{-1}\partial_R+\partial_{zz}\). Put
\[
 u=R^2-A,\quad \Psi=u^2+z^2,\quad p=9-8\Psi,\quad
 F(\Psi)=\sqrt{C_0-4\Psi},\qquad
 B=\nabla\Psi\times\nabla\phi+F(\Psi)\nabla\phi .
 \tag{7}
\]
Take \(A=4,\ 0\le\Psi\le1,\ C_0>4\). One has \(\Delta^*\Psi=8R^2+2,\ FF'=-2\), hence \(\Delta^*\Psi+FF'+R^2p'=0\), the exact unforced isotropic equilibrium equation. The field is divergence free by its construction. In components \(B_R=-2z/R,\ B_z=4u,\ B_\phi=F/R\). Along a field line \((\dot u,\dot z)=(-4z,4u)\) and \(\dot\phi=F/(A+u)\), giving
\[
 |\iota|=\frac{4\sqrt{A^2-\Psi}}{\sqrt{C_0-4\Psi}},\qquad
 \frac{d\log|\iota|}{d\Psi}
 =\frac{4A^2-C_0}{2(C_0-4\Psi)(A^2-\Psi)} .
 \tag{8}
\]
This follows by integrating \((A+\sqrt\Psi\cos\vartheta)^{-1}\) over one poloidal turn.

For \(C_0=16\), the chart \(u=x,\ z=-y\) gives \(s=\Psi,\ J=1/2,\ f=1/|\iota|\). One may take \(l=1/5,\ L=3,\ |U|\ge1,\ 1/5\le f\le1/3,\ |\iota'|\ge3/8\). For the metric bound use \(|X-X'|^2=(R-R')^2+(y-y')^2+RR'|e^{i\phi}-e^{i\phi'}|^2\) and \(\sqrt3\le R\le\sqrt5\). The Cartesian components extend to uniform complex neighborhoods of the transverse square, since both square-root arguments stay away from zero there. For instance, transverse Bernstein ellipses of parameter \(11/10\) keep \(|x|,|y|<1.01\). The longitude uses only first harmonics. Cauchy bounds on these explicit expressions give computable exponential coefficient envelopes. This is an equilibrium with scalar pressure gradient and magnetic shear with \(D={\cal R}=0\). Invariance under longitude rotations gives \(\Theta(\vartheta,\phi+t)=\Theta(\vartheta,\phi)+(0,t)\) by closedness and the marked periods of the invariant coframe.

There are infinitely many independent physical equilibria even on this exact-rotation side. In variables \(u,z\) the operator is \(\Delta^*=L+\partial_{zz}\) with \(L=4(A+u)\partial_{uu}\). For each \(n\ge3\) write the polynomial
\[
 h_n(u,z)=\sum_{j=0}^{n-1}\frac{(-1)^jz^{2j}}{(2j)!}L^j u^n .
\]
It satisfies \(\Delta^*h_n=0,\ h_n(u,0)=u^n\), and has order at least \(n\) at the origin. Let \(M_n\) be the finite sum of the absolute monomial coefficients weighted by \(4^{\text{total degree}}\). For \(|b_n|\le\eta 2^{-n}/(1+M_n)\), put \(h=\sum b_nh_n\) and replace \(\Psi\) in (7) by \(u^2+z^2+h\), using \(C_0=16\). These still solve the exact equation. Their pressure restrictions to \(z=0\) distinguish the sequences in a common physical neighborhood, so the freedom represents actual physical data.

For sufficiently small fixed \(\eta>0\) all members have common priors. Here are the uniform estimates behind this assertion. On smaller complex polydisks the series for \(h\) and each of its derivatives are \(O(\eta)\) by Cauchy's estimate. With \(w=(u,z)\), set \(T(w)=I+\int_0^1(1-t)\nabla^2h(tw)\,dt\). Then \(w'=T(w)^{1/2}w\) has \(\Psi=|w'|^2\) on real points. The binomial series gives a holomorphic near-identity map. Writing it as \(w+e(w)\) gives uniform inverse contractions \(w\mapsto v-e(w)\) on a larger polydisk for \(v\) in a fixed neighborhood of the unit square (choose \(\sup\|De\|<1/2\) and \(\sup|e|\) smaller than the intervening margin). Taking \(w'=(x,-y)\) gives the oriented reference charts and uniform analytic tails for \(X,U,\Pi\). The lower global metric bound persists by the \(C^1\) closeness to the original chart and the bounded ratio of shortest reference path length to \(d_Q\). In this mark \(\iota=-1/f\), since the poloidal part of \(\iota_B dV\) is \(d\Psi\wedge d\phi\). In the \(w'\)-disk, \(f\) is a fixed constant times the circular average of \(g=(F/R)|\det D_{w'}(R,z)|\). For any \(C^2\) integrand, with \(e=(\cos\vartheta,\sin\vartheta)\),
\[
 \frac{d}{ds}\langle g(\sqrt s e)\rangle
 =\tfrac12\int_0^1\langle e^{\mathsf T}D^2g(t\sqrt s e)e\rangle\,dt .
\]
It follows by subtracting the zero average of \(Dg(0)e\), and remains valid at zero. Thus \(f,\iota\) stay \(C^1\)-close on the full closed flux interval and the strict shear lower bound persists after decreasing it. All remaining inequalities of the base example can be given positive margins. The smallness conditions can be satisfied by reducing a positive dyadic \(\eta\), using the stated majorants, inverse iteration and the base margins.

**Why a closed shear prior matters.** Keep the very same smooth chart and pressure in (7), but set \(C_{0,j}=4A^2+1/j\). Formula (8) gives strict shear on every regular torus of every member, yet the analytic sequence converges on one complex neighborhood to \(|\iota|\equiv2\), an entire rational plateau. Domain, field nonvanishing, pressure gradient and all derivative priors remain uniformly controlled. In this sequence all graph rotation defects are exactly zero. The counterexample concerns closedness of the shear assumptions.

**Nonsymmetric states arbitrarily close to zero leakage.** Landreman's explicit sheared equilibria in his Section 3 have \(\psi=(X_1^2+X_2^2)/2,\ p=p_a-\psi/\lambda^2\), a regular Cartesian transverse chart and positive toroidal field component. Use \(\lambda=1,\ S=5/4\), small ellipticity \(e\ge0\) (his \(\epsilon\)) and one fixed sufficiently small positive boundary \(k_b^2=2\psi_b\). The square-root and inverse-trigonometric formulas extend uniformly in a complex neighborhood of the rescaled square and longitude at \(e=0\), after fixing \(k_b\) sufficiently small. At \(e=0\) the field is axisymmetric. In the flux-period formula of the companion calculation, at \(e=0\) the axis derivative in \(k^2=2\psi\) is
\[
 \partial_{k^2}\log|\iota|(0,0)
 =\tfrac12-\tfrac14(1+2/S^2)=-7/100 .
\]
Indeed at \(e=0\) the ratio is \(N_0/D_0\), with \(N_0=(1-k^2)^{-1/2}\) and
\[
 D_0=\Big\langle[2(S+\arctan(k\cos\chi/\sqrt{1-k^2}))\sqrt{1-k^2\sin^2\chi}]^{-1}\Big\rangle_\chi .
\]
Expanding through \(k^2\) and using the angular means of \(\cos^2\chi,\sin^2\chi\) gives the two stated terms. The period factors are jointly analytic in \(e,k^2\) near zero because the displayed angular integrals in the companion calculation are analytic in \(e,k\), even in \(k\) by the half-period shift of the poloidal angle. Consequently the shear stays strictly bounded away from zero on a common \(0\le k^2\le k_b^2,\ 0\le e\le e_0\), also in \(s=k^2/k_b^2\). The embedding and its inverse retain their uniform metric bounds by closeness to the \(e=0\) embedding. The pressure slope in \(s\) is \(-k_b^2/2\). Equations (43), (48) and (53) of the source give the closed chart and its flux bound after reversing a transverse orientation as necessary. These form one common admissible class, and the priors can also be broadened to include the independent equilibria above. For \(e>0\) the unique pressure-critical circle is a planar noncircular ellipse, whose Euclidean stabilizer contains no full circle of rotations. Hence \({\cal R}>0\) and \(D>0\). On each fixed interior shell the degree-one angles and their inverses converge to the axisymmetric ones. An omitted radial cap has squared-strength integral bounded by its length times \(f_+\sup|U|^2/f_-\). Fitting the limiting allowed line therefore proves \(D\to0\) as \(e\downarrow0\). These small errors occur in real nonaxisymmetric scalar-pressure equilibria on closed solid tori. The independently varied profiles above belong to the axisymmetric solutions. This nonsymmetric example supplies a finite-parameter branch. A sharp order along that branch and a power law for the full class remain open. [Landreman, equations (31)–(54)](https://arxiv.org/html/2609.26742v2#S3) · [Flux-period computation](axis-strength-uniform-error.md)
