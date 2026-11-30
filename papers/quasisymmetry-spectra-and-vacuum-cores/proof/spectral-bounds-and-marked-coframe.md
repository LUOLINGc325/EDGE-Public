# Finite observations and physical angles for a helicity-independent quasisymmetry test

## Scope and notation

Let \(S\) be an interval of regular nested tori with a marked meridian, and give \(S\) a finite positive measure \(\nu\) with full support. Use normalized Haar measure on \(\mathbb T^2=(\mathbb R/2\pi\mathbb Z)^2\). Write \(b(s,\theta,\zeta)=|B|\), \(b_k(s)\) for the coefficient of \(\exp(i k\cdot(\theta,\zeta))\), and \(w_k=\int_S |b_k|^2\,d\nu\). Throughout this appendix \(k\) is the actual angular Fourier covector. The main paper's label \((m,n)\) for \(\exp(i(m\theta-n\zeta))\) therefore gives \(k=(m,-n)\). Both signs of \(k\) enter Parseval's identity. A line \(h\) consists of all nonzero multiples of a primitive integer vector, with opposite primitive generators identified. The unique forbidden line has meridional index \(m=0\). Set \(W_h=\sum_{k\in h}w_k\), \(F=W_{\rm forbidden}\), and
\[
 E=\sum_{k\ne0}w_k,\qquad D=E-\sup_{h\ {\rm allowed}}W_h,\qquad
 P=E^2-\sum_{h\ {\rm allowed}}W_h^2 .
\]
A single line is used across the radial interval. The angular mean is allowed to depend on \(s\). The angular norm uses probability Haar measure. The radial and angular RMS is \(\sqrt{D/\nu(S)}\). With a probability radial measure it is \(\sqrt D\). The full radial integrals below use this specified measure and angular Haar probability. A comparison with physical Euclidean volume is given in the coframe section. A magnetic field of angularly constant strength passes the scalar test. An inference about a Euclidean symmetry of the vector field requires an applicable physical rigidity theorem, including its treatment of this case.

## Spectral distance and a finite tensor test

For a fixed \(h\), the best \(L^2\) fit is orthogonal projection onto the angular mean and the modes on \(h\). Its squared error is \(E-W_h\). The line energies form a nonnegative summable sequence. A positive supremum is attained. If the supremum is zero every allowed line is a minimizer. The union of these projection spaces is closed. Indeed if \(b_j\to b\) strongly and \(D(b_j)\to0\), any nonzero mode \(k\) of \(b\) has \(w_k(b_j)\to w_k(b)>0\). An optimal line omitting \(k\) would cost at least \(w_k(b_j)\). Thus \(k\) is allowed, every sequence of optimal lines is eventually the line through \(k\), and all modes of \(b\) outside it vanish. If there is no such \(k\), \(b\) is angularly constant. In particular \(\sqrt D\) is a distance and is 1-Lipschitz in the full \(L^2\) norm. When \(D<E/2\), the maximizing line has more than half of the total nonzero-mode energy and is unique.

Writing \(M=\sup W_h\) over allowed lines gives \(\sum W_h^2\le ME\) and \(\sum W_h^2\ge M^2\). Consequently
\[
 ED\le P\le (E+M)D\le2ED.
\]
In particular \(P=0\) characterizes the same closed set, including \(E=0\). The fixed-helicity Fourier leakage is a standard stellarator metric. Physical-space triple-product diagnostics with no prescribed helicity also precede this result. The unknown-line distance here uses a common line across the measured tori. [Rodríguez, Paul and Bhattacharjee, §2 and table 1](https://doi.org/10.1017/S0022377821001331)

For \(b\in L^2(S;H^1(\mathbb T^2))\), let \(g=(\partial_\theta b,\partial_\zeta b)^{\mathsf T}\) and \(G=\int gg^{\mathsf T}\). All unmarked integrals in this paragraph use the fixed radial and angular measures. Parseval and the two-dimensional Gram determinant give
\[
 G=\sum_{k\ne0} w_k kk^{\mathsf T},\qquad
 \det G=\tfrac12\sum_{k,l\ne0}\det(k,l)^2w_kw_l
       =\tfrac12\iint\det(g(X),g(Y))^2\,dX\,dY.
\]
Truncating the Fourier sum or expanding the two scalar products proves the identities. Each nonzero integer determinant has absolute value at least one. Expanding \(P\) into \(F^2\) and twice the sum over unordered distinct lines yields
\[
 P\le F^2+2\det G .
\]
If the Fourier support lies in \(|k|_2\le N\), \(N\ge1\), the reverse estimate \(F^2+2\det G\le N^4P\) follows from \(|\det(k,l)|\le N^2\). Thus the three independent entries of \(G\), together with \(F\), give four integrated observables for an exact unknown-helicity test. \(F\) is the angular variance of the poloidal average, integrated in \(s\). If \(\det G>0\) and the derivatives are continuous, two points have noncollinear angle gradients. They can lie on different surfaces. If all the energy is on the forbidden line, \(F\) detects it. Gradient structure tensors for Fourier orientation have a classical precedent. [Bigün and Granlund, ICCV 1987, pp. 433–438](https://www2.hh.se/staff/josef/publ/publications/bigun87london.pdf)

In the physical coframe the two angle derivatives are evaluations along its dual translation vector fields. The poloidal average can likewise be obtained by integrating once around the closed, period-\(2\pi\) poloidal translation orbit. If \(F>0\) and the data are continuous, there is a regular surface with two such circles having different averages. Thus failure of the scalar test can be witnessed by two noncollinear gradient evaluations or by two unequal circle averages. The points or circles depend on the field.

There is a sharp reverse modulus under explicit angular regularity. Let \(S_t=\sum_{k\ne0}|k|^{2t}w_k\) and \(t>1\). Choose a unit vector perpendicular to an optimal line. Its Rayleigh quotient in \(G\) is at most the first-derivative energy outside that line. Hölder's inequality there gives
\[
 \lambda_{\min}(G)\le S_t^{1/t}D^{1-1/t},\qquad
 F^2+2\det G\le D^2+2 S_1 S_t^{1/t}D^{1-1/t}.
\]
The other eigenvalue is at most \({\rm tr}\,G=S_1\), and \(F\le D\). If \(D=0\) the inequality follows by the exact characterization. On the unit radial mass example \(3+\cos\theta+N^{-t}\cos(\theta+N\zeta)\), \(S_t\) is bounded, \(D=N^{-2t}/2\) and \(\det G=N^{2-2t}/4\) for \(N\ge2\). Thus no larger power of \(D\) works uniformly under this Sobolev bound.

If \(A_\sigma=\sum_{k\ne0}e^{2\sigma|k|}w_k<\infty\) for \(\sigma>0\) and \(D>0\), put \(L=\log(A_\sigma/D)\). Under the off-line probability \(w_k/D\), the random variable \(X=|k|\) has \(\Pr(X>u)\le\min(1,e^{L-2\sigma u})\). Integrating \(2u\Pr(X>u)\) above and below \(L/(2\sigma)\) yields
\[
 \det G \le \frac{S_1D}{4\sigma^2}(L^2+2L+2).
\]
In the preceding example replace \(N^{-t}\) by \(e^{-\sigma\sqrt{1+N^2}}\). The analytic energy remains bounded, while \(\det G/D=N^2/2\) and \(L\) grows proportionally to \(N\). The logarithmic square has sharp uniform order. These norm bounds refer to the stated marked frequency norm.

High angular frequency limits the reverse comparison at the single-derivative endpoint. On one torus \(3+\cos\theta+N^{-1}\cos(\theta+N\zeta)\) has \(D=1/(2N^2)\), \(F=0\), and \(\det G=1/4\). For a finite Fourier box with omitted energy \(R_N\), the squared distance of the retained data satisfies \(0\le D-D_N\le R_N\), by projection separately for each line. Also \(0\le P-P_N\le2ER_N\), by the nonnegative pair expansion and the bound \(E^2-(E-R_N)^2\). A uniform angular \(H^s\) bound gives \(R_N\le N^{-2s}\|b\|_{L^2(S;\dot H^s)}^2\) for the Euclidean frequency cutoff. An unrestricted finite set of frequencies cannot detect every scalar field. Adding an arbitrarily small cosine outside the set, on a line different from an existing mode, leaves all its observations fixed. Its amplitude can be chosen exponentially small to preserve a prescribed uniform angular strip bound.

## Recovering the angles on regular physical tori

Work on an oriented toroidal annulus with a regular label \(s\), physical volume form \(\Omega\), and a nonvanishing tangent magnetic field. Assume \({\rm div}\,B=0\) and that \({\rm curl}\,B\) is tangent to each leaf. These hypotheses hold on the regular pressure leaves of an isotropic ideal MHD equilibrium with nonzero pressure gradient. Choose \(T\) with \(ds(T)=1\). On a leaf put \(\omega=(\iota_T\Omega)|_{\rm leaf}\), \(\alpha=-\iota_B\omega\), and \(\beta=B^\flat|_{\rm leaf}\). The leaf density \(\omega\) is independent of the choice of \(T\), and
\[
 \iota_B\Omega=ds\wedge\alpha,\qquad
 d_{\rm leaf}\alpha=d_{\rm leaf}\beta=0,\qquad
 \alpha\wedge\beta=|B|^2\omega .
\]
The first closedness follows by differentiating \(\iota_B\Omega\), and the second by restricting \(dB^\flat=\iota_{{\rm curl} B}\Omega\).

Use oriented marked generators \(\gamma_1,\gamma_2\) of the homology of the leaf. Form the two-by-two period matrix \(A_{ij}=\int_{\gamma_j}\eta_i\), where \((\eta_1,\eta_2)=(\alpha,\beta)\). The wedge pairing on the marked torus gives \(\det A=\int\alpha\wedge\beta>0\). Integrating \(2\pi A^{-1}(\alpha,\beta)^{\mathsf T}\) from a base point, modulo \(2\pi\), defines angular coordinates. Their differential is invertible. The map between compact connected tori has degree one by its action on the two marked cycles, hence is a diffeomorphism. Each of \(\alpha,\beta\) has leaf-constant components in these angles. These are the contravariant flux representation and the covariant Boozer representation. A flux label with nonzero toroidal-flux derivative can be normalized to toroidal flux per radian to recover the conventional coefficient one in \(d\theta-\iota\,d\zeta\). The Haar density is
\[
 \frac{\alpha\wedge\beta}{\int_{\rm leaf}\alpha\wedge\beta}
 =\frac{|B|^2\omega}{\int_{\rm leaf}|B|^2\omega}.
\]
If \(d\nu=q(s)\,ds\), \(q(s)>0\), write \(H_s\) for angular Haar probability and \(Z_s=\int_{T_s}|B|^2\omega\). In physical coordinates the density ratio is
\[
 \frac{dV}{d(\nu H_s)}=\frac{Z_s}{q(s)|B|^2}.
\]
Here \(dV=ds\,\omega\) denotes the Euclidean volume measure. When this ratio lies between \(j_->0\) and \(j_+<\infty\), the unnormalized squared best error integrated against \(dV\) lies in \([j_-D,j_+D]\). This follows by applying the density bounds to each trial profile before taking the infimum. For normalized volume RMS one divides by total physical volume before taking the square root. Positivity of Haar and physical densities also gives equality of their exact zero sets on regular leaves under the stated continuity assumptions.

Base-point choices give leafwise angular translations. Markings preserving the meridian give unimodular reindexings preserving the distinction \(m=0\). The full \(D,P,F\) and \(\det G\) are invariant under these choices. A finite frequency box and its measured labels transform with the marking. An arbitrary area-preserving reparametrization, for instance \(\theta'=\theta+\epsilon\sin\zeta,\ \zeta'=\zeta\), gives a single cosine sidebands on distinct lines. Putting the physical coframe into the construction matters.

There is no divisor involving the rotational transform or its derivative in the coframe argument. A common regular physical trivialization for a family fixes cycles, paths on the reference cover, and a base section. On every compact interior shell, periods, their inverses and the angular differentials depend continuously on the input in the corresponding norms, provided the physical coframe stays nondegenerate. They depend analytically on parameters when the pulled-back coframe and densities do so, for example as continuous functions on the shell in a common parameter neighbourhood. One can compute each fixed Fourier coefficient by integrating \(b\exp(-ik\cdot\Theta)\) with the physical Haar density. On a cut fundamental domain a lift of \(\Theta\) is obtained by path integration, and the exponential is single-valued. Each fixed coefficient then depends analytically on the parameters, without differentiating the inverse angular map. Regular Boozer normal forms and a separate near-axis result are already established. [Burby, Duignan and Meiss, theorems 5.3 and 2.3](https://arxiv.org/abs/2103.02888)


## A finite detector for a compact analytic family

Let \(K\) be a compact subset of an open set \(U\subset\mathbb R^p\). Suppose all the individual observations to be used below are real analytic on \(U\). The argument is local in a parameter manifold if a common extension exists in each chart.

**Finite zero-set lemma.** Given any collection \(\{f_\lambda\}\) of real analytic functions on \(U\), a finite subcollection has the same common zero set on \(K\). At each \(x\in K\) the ideal of germs that the collection generates in the ring of convergent real power series is finitely generated. Its generators are combinations of a finite number of the original germs. Select those original functions and denote their common zero set in a neighbourhood by \(V\). Choose a locally finite stratification compatible with \(V\) by connected real analytic submanifolds. Shrink around \(x\) until only strata incident to \(x\) can meet the neighbourhood. For every selected stratum \(C\subset V\) and every \(f_\lambda\), the function \(f_\lambda\) vanishes on \(V\) in some neighbourhood of \(x\), by the germ identity. If \(x\in\overline C\), this gives a nonempty relatively open subset of \(C\) where its analytic restriction vanishes. The identity theorem on connected \(C\) gives \(f_\lambda=0\) on the whole stratum. This supplies a common neighbourhood for the local zero-set equality even when the neighbourhoods in the individual germ identities differ. Points where a selected function is nonzero have an empty local common zero set. A finite cover of \(K\) completes the proof. With a common open real parameter domain, compactness alone suffices for this lemma. If \(K\) is semianalytic, the observations may instead have individual open real neighbourhoods of \(K\). In the same local proof stratify \(V\cap K\). Every observation is analytic along each connected stratum, which suffices for the identity theorem. Complex extension radii may shrink with frequency or with the shell. [Bierstone and Milman, §2, especially corollary 2.11](https://doi.org/10.1007/BF02699126)

For the full regular interval \(0<s<1\), fix nested compact subintervals \(I_j\) whose interiors exhaust it. Use the original radial measure restricted to \(I_j\). For each \(j,N\) let \(P_{j,N}\) be the above nonnegative polynomial built from the energies of \(0<|k|\le N\) on \(I_j\). These functions increase with \(j,N\) by the pair expansion. Each is analytic if the individual fixed-mode shell energies are analytic. This holds, for example, for the bounded parameter-analytic data on each regular shell in the preceding section. The family need not have an angular analytic strip reaching the magnetic axis. The common zero set of all \(P_{j,N}\) is the zero set of the full \(P\). Indeed \(P_{j,N}\uparrow P\) along a cofinal sequence by monotone convergence. Equivalently every forbidden mode or pair of incompatible modes with positive energy is eventually captured. Full radial support and continuity of individual coefficients turn almost-everywhere absence into pointwise absence on every regular leaf.

The lemma gives **one compact interior shell \(I_J\) and one finite bandwidth \(N\)** for which \(P_{J,N}=0\) is equivalent on \(K\) to exact single-line or angularly constant strength throughout the whole regular interval. Take the largest indices among the finite subcollection. The shell and the bandwidth depend on the family. An arbitrarily prescribed inner shell cannot certify a general smooth radial profile. A smooth radial bump supported outside it can introduce another helicity. For a connected region of radial analyticity in a compatible marking, vanishing of a fixed Fourier coefficient on an open shell does continue throughout that region by the identity theorem.

There is a version with a finite number of scalar Fourier observations. Assume that at each member \(q\) of a fixed countable dense radial set the evaluations \(b_k(q)\) are analytic functions of the parameters, and that \(b_k(s)\) is continuous in \(s\). Use \(|b_k(q)|^2\) for forbidden \(k\), and \(|b_k(q)|^2|b_l(q')|^2\) for pairs on distinct allowed lines and all pairs \(q,q'\) of the dense set. These analytic observations characterize the same global zero set. The two radii may be different. The lemma gives fixed, finitely many mode-and-radius observations that decide exact symmetry for the family. Their nonnegative sum gives a finite experimental diagnostic if the stated Fourier coefficients can be measured. A Fourier coefficient on a leaf is an angular integral. For arbitrary functions, a predetermined list of angular point samples does not give those integrals exactly. This selection theorem gives existence and supplies no a priori values of the required indices.

If \(K\) is also semianalytic, let \(Z=\{x\in K:P(x)=0\}\) and first assume \(Z\ne\varnothing\). The finite detector is analytic and \(Z=K\cap\{P_{J,N}=0\}\) is compact semianalytic. Its Euclidean distance function on \(K\) has compact subanalytic graph. The compact Łojasiewicz inequality applied to these two functions gives
\[
 {\rm dist}(x,Z)\le C P_{J,N}(x)^\gamma
 \le C P(x)^\gamma
 \le C(2E(x)D(x))^\gamma .
\]
The finite set of modes on \(I_J\) removes the need for a global uniform energy bound in the estimate by \(D\). Projection onto the restricted data gives \(D_{J,N}\le D\), so \(P_{J,N}\le 2 E_{J,N}D\). The finite analytic energy \(E_{J,N}\) is bounded on \(K\). A Hölder physical parametrization \(X(x)\) gives \({\rm dist}_{\rm phys}(X(x),X(Z))\le C' D(x)^{\gamma\beta}\) with its Hölder exponent \(\beta\). A Lipschitz parametrization has \(\beta=1\). A physical state metric needs to specify how domains, fields and embeddings are compared. Mere continuity gives its modulus of continuity. If \(Z\) is empty, the finite detector has a positive minimum on \(K\). Finitely many sampled coefficients give an analogous inequality for their own analytic diagnostic. No comparison of pointwise radial sampling with integrated noise follows from continuity alone. [Bierstone and Milman, theorem 6.4 and remark 6.5](https://doi.org/10.1007/BF02699126)

There is a simpler sufficient condition for analyticity of the full \(P\). On the real Hilbert space \(L^2(S\times\mathbb T^2)\) it is a continuous homogeneous quartic polynomial. For the line projections \(\Pi_h\), absolute convergence and the norm bound for its multilinear terms follow by Cauchy–Schwarz from
\[
 \sum_h |\langle\Pi_h u,\Pi_h v\rangle
                \langle\Pi_h w,\Pi_h z\rangle|
 \le \|u\|\,\|v\|\,\|w\|\,\|z\|.
\]
Thus parameter analyticity as an \(L^2\)-valued map suffices. Angular smoothness or a uniform angular complex strip is unnecessary for this statement. Under the weaker individual-mode hypotheses the finite analytic detector already proves the error bound.

The compactness and analyticity conditions delimit the assertions. In the analytic one-parameter family \(3+\cos\theta+t^q\cos\zeta\), a parameter-distance exponent for squared \(D\) can be at most \(1/(2q)\) near zero. Replacing \(t^q\) by the smooth flat function \(\exp(-1/t^2)\), extended by zero at \(t=0\), destroys every positive power estimate for parameter distance. A single noncompact analytic family also defeats any universal finite bandwidth. For \(t\in[0,\infty)\) put
\[
 b_t=3+\cos\theta+
 \sum_{j\ge1}e^{-j^2}\,\frac{\sin(\pi(t-j))}{\pi(t-j)}
                    \cos(j\theta+\zeta),
\]
with the removable values filled in. The Gaussian gives joint analyticity on compact complex neighbourhoods. At \(t=0\) the field strength is single-line. At each positive integer \(n\) only the added mode \((n,1)\) survives. Therefore \(D(n)=e^{-2n^2}/2\), every fixed bandwidth misses some symmetry failure, and the distance to the exact parameter set \(\{0\}\) tends to infinity along the integers. These examples are kinematic analytic or smooth scalar families. They establish the limits of the proposed functional argument. They furnish no family of exact nonaxisymmetric quasisymmetric isotropic MHD equilibria.

## What the physical implication requires

In a metric family of exact equilibria, assume every sequence with \(D\to0\) has a subsequence convergent in the physical state topology, that the limiting scalar defect is zero, and that every such limit satisfies all hypotheses of a theorem turning the scalar test into physical rotational symmetry. A subsequence bounded away from the rotational set would then have a rotational limit, a contradiction. Entire-family compactness is sufficient. The weaker sequential compactness near the zero level is enough. Continuity of the defect in a common marked \(L^2\) representation guarantees passage to the limit. It also suffices that every finite interior-shell detector is continuous along the convergent subsequences and bounded above by a quantity tending to zero. For example \(P_{j,N}\le2E_{j,N}D\) suffices if the finitely many shell energies remain bounded along that subsequence. Arbitrary noncompact families require a separate coercive estimate to exclude escaping almost-symmetric sequences.

The regular coframe and Fourier arguments use neither magnetic shear nor an extension to a solid torus. To claim rotational symmetry of a solid-torus equilibrium one must observe or continue the single line on the connected full regular region and verify the physical theorem's axis, boundary, rotational-transform, pressure and regularity hypotheses in the limit. The exhausting-shell finite-determination result supplies the first step for the stated analytic families. A theorem about an isolated regular shell supplies no extension of an MHD equilibrium across its axis. A nonconstant transform in each member of a sequence can converge to a constant. A closed shear hypothesis, a uniform quantitative nondegeneracy condition sufficient for the physical theorem, or an independent limiting theorem is needed at this step. Sato's exact asymmetric weakly quasisymmetric fields with zero rotational transform admit an anisotropic MHD interpretation. Their assumptions illustrate the importance of specifying the equilibrium class. Establishing rigidity for shear-free isotropic equilibria would require separate evidence. [Sato, §§4–5](https://doi.org/10.1038/s41598-022-15594-9)


## An axis RMS obstruction with a physical benchmark

Consider a smooth MHS-integrable nonvanishing field near a nondegenerate elliptic magnetic axis \(\Gamma\) as in the near-axis Boozer normal-form theorem. The theorem gives smooth coordinates \((x,y,\zeta)\) through the axis. On each regular torus \(x=r\cos\theta,\ y=r\sin\theta\) give standard Boozer angles \((\theta,\zeta)\). Let \(b_0(\zeta)=|B|(0,0,\zeta)\). Smoothness implies \(\|b_r-b_0\|_{L^2(\mathbb T^2)}=O(r)\). The nonconstant part of \(b_0\) has \(m=0\) and is orthogonal to every allowed line. The distance to each fixed line-and-mean subspace is 1-Lipschitz. Thus for its RMS error \(d_h(r)\),
\[
  |d_h(r)-\sigma_\Gamma|\le\|b_r-b_0\|_2,\qquad
  \sigma_\Gamma^2=\langle b_0^2\rangle_\zeta-\langle b_0\rangle_\zeta^2 ,
\]
uniformly over every allowed helicity, including a helicity that varies with \(r\). The same bound holds for their optimum. The polar angle need not extend to the axis itself. [Burby, Duignan and Meiss, theorem 2.3 and the identification of the polar Boozer angles](https://arxiv.org/abs/2103.02888)

The limiting longitude measure has a direct physical expression. The covariant meridional period tends to zero on the shrinking meridian. Along the axis the longitudinal component of \(B^\flat\) is the limit \(G_0\,d\zeta\) of the regular covariant toroidal period divided by \(2\pi\). This follows, for example, by pulling \(B^\flat\) back along the loops \(\theta=\theta_0\) at radius \(r\), which converge in \(C^1\) to the axis in the near-axis chart. Orient the axis by \(B\), and write \(dl\) for physical arclength. Then \(d\zeta/(2\pi)=b_0\,dl/\int_\Gamma b_0\,dl\), with the consistent orientation, and
\[
 \sigma_\Gamma^2=
 \frac{\int_\Gamma b_0^3\,dl}{\int_\Gamma b_0\,dl}
 -\left(\frac{\int_\Gamma b_0^2\,dl}{\int_\Gamma b_0\,dl}\right)^2.
\]
This obstruction depends only on the strength and arclength along the physical axis. When \(\sigma_\Gamma>0\), all sufficiently near-axis regular surfaces have positive best unknown-helicity RMS error.

The surface result gives a bound integrated over the full radial range. Denote by \(D_\nu\) the squared minimum using \(d\nu(r)\,dH_r\), where \(H_r\) is the angular Haar probability on the \(r\)-surface. If \(\|b_r-b_0\|_2\le\omega(r)\) for \(0<r\le r_0\), then
\[
 D_\nu\ \ge\ \int_{(0,r_0]}(\sigma_\Gamma-\omega(r))_+^2\,d\nu(r).
\]
This follows for each trial line before taking the infimum over lines. If \(d\nu\ge c\,r\,dr\), \(\omega(r)\le Lr\) with \(L>0\), and \(r_0\ge\sigma_\Gamma/L\), integration gives \(D_\nu\ge c\sigma_\Gamma^4/(12L^2)\). Otherwise the integral on the available interval gives the corresponding truncated bound. The radial measure here is the actual measure of the diagnostic expressed in the smooth near-axis radius. For an unnormalized Euclidean-volume estimate, multiply the lower bound by a lower bound for the physical density ratio on the observed inner region, as in the coframe section. The measure normalization and transverse modulus enter any numerical claim.

For the sheared Landreman ellipse of the companion paper use \(a=1,\ b=5/4,\ S=5/4,\ \epsilon=9/16,\ \lambda=1\). In the source angular parameter \(\tau\),
\[
 dl=\sqrt{(41+9\cos2\tau)/32}\,d\tau,\qquad
 b_0\,dl=\tfrac12\cosh((9/32)\sin2\tau)\,d\tau .
\]
The source gives \(\psi=(X^2+Y^2)/2\) and a nonzero Cartesian coordinate Jacobian on the axis in its equations (38) and (48), verifying transverse nondegeneracy for this example. The uniform-angle measure \(d\tau/(2\pi)\) would generally give different moments. The physical limiting RMS satisfies the certified enclosure
\[
 0.03540798097054290<\sigma_\Gamma<0.03540798097054331 .
\]
The same source ellipse has limiting optimal maximum-norm error \(1/20\). Its sheared equilibrium is an independently supplied test case. [Landreman, §3](https://arxiv.org/html/2609.26742v2#S3) · [Near-axis uniform-error theorem, §§2–3](axis-strength-uniform-error.md)

For a rational verification put \(\kappa=9/41\), \(g=9/32\), and
\[
 I_j=\left\langle(1+\kappa\cos2\tau)^{-j/2}
                  \cosh(g\sin2\tau)^{j+1}\right\rangle_\tau,\quad j=0,1,2 .
\]
Then \(\sigma_\Gamma^2=(8/41)[I_2/I_0-(I_1/I_0)^2]\). Odd powers of the cosine integrate to zero, and the remaining terms are nonnegative. Expand the cosine factor through degree \(2d=24\) and the hyperbolic factor through sine degree \(2n=20\). Write \(\cosh(u)^p=2^{-p}\sum_{v=0}^{p}{p\choose v}\cosh((p-2v)u)\). The circle moments that enter are \((2d)!(2n)!/[4^{d+n}d!n!(d+n)!]\). The absolute binomial coefficients are bounded by one for \(j=0,1,2\). The geometric and exponential tails together are bounded above, for each \(I_j\), by
\[
 \frac{3}{1-\kappa^2}\left[\kappa^{26}+
                         \frac{(3g)^{22}}{22!}\right]<2.38\,10^{-17}.
\]
Here \(\exp(3g)<3\). Substitution of the rational lower and upper moment bounds in the two variance terms proves the displayed enclosure by integer cross multiplication. [Rational RMS certificate](../reproduction/axis_rms_certificate.py)

The finite-family restrictions, the use of integrated derivatives and the exact-equilibrium assumption give experimentally different claims. A nonzero two-gradient determinant can falsify a common line in observed angular data. A family-specific finite spectral test can certify the zero set within that family. A conclusion about physical rotational symmetry additionally depends on the independent global theorem.
