# A magnetic-potential proof of quasi-poloidal exclusion at a smooth vacuum core

This lemma provides the zero-poloidal-index case when comparing helical strength assumptions on nested vacuum tori. It uses the physical meridian and a primitive longitude. The quasi-poloidal obstruction and the role of axis curvature are classical. See [Madan et al., Appendix A, including the earlier sources](https://arxiv.org/html/2601.13980v1#A1).

**Lemma.** Let a smooth vacuum field in a Euclidean solid-torus core satisfy \(\operatorname{curl}B=0\) and \(\operatorname{div}B=0\), with a regular, embedded, closed magnetic axis \(\Gamma\) on which \(B\) is nowhere zero. Suppose smooth regular magnetic tori enclosing the axis shrink to it, with their usual marked Boozer coordinates \((\theta,\zeta)\). Precisely, along any sequence tending to the core the enclosing compact solid tori \(W_j\) contain \(\Gamma\) in their interiors and eventually lie in every tubular neighborhood of \(\Gamma\). The marked meridian bounds in the core, and the longitude is a generator. There is no sequence of such tori tending to the axis on which \(|B|\) on each individual torus is a function of its own Boozer longitude \(\zeta\) alone. The statement includes a constant strength profile on a torus. The profiles and origins of longitude may vary freely among the tori.

**Proof.** Put \(\beta=B^\flat\), so \(d\beta=0\), and orient \(\Gamma\) by the field. Its circulation
\[
 C=\oint_\Gamma\beta=\int_\Gamma |B|\,dl
\]
is positive. Take a sufficiently small solid core with \(\Gamma\) representing its primitive generator. Equivalently this primitivity follows for a small enclosing solid torus \(W\) in a tubular neighborhood \(U\) of \(\Gamma\) since the composite \(H_1(\Gamma)\to H_1(W)\to H_1(U)\) is an isomorphism of copies of \(\mathbb Z\). The periods of \(\beta\) on the core lie in \(C\mathbb Z\). Its path integral defines the smooth circle-valued magnetic potential \(t\in\mathbb R/C\mathbb Z\) with \(dt=\beta\).

On a connected regular torus the Boozer covariant leaf form is \(I\,d\theta+G\,d\zeta\), with constant coefficients on that torus. The period on its meridian is zero, and an oriented marked longitude has period \(C\). Thus \(I=0,\ G=C/(2\pi)\), with the opposite sign for a reversed longitude. Integration on the torus gives \(t=G\zeta+\mathrm{const}\pmod C\). A longitude-only strength therefore takes one common value on the whole intersection of that torus with \(t=t_0\), even if that intersection has multiple components.

Fix \(x_0\in\Gamma\), put \(t_0=t(x_0)\), and take a sufficiently small disk \(S\) through \(x_0\) in the level of a local real lift of \(t=t_0\). Since \(dt=B^\flat\), this disk is transverse to the axis and \(T_{x_0}S=B(x_0)^\perp\). If \(d(E|_S)_{x_0}\ne0\), where \(E=|B|^2\), there are two short smooth arcs in \(S\) leaving \(x_0\) on which \(E-E(x_0)\) has strictly opposite signs at every positive arc parameter. Fix their endpoints off \(\Gamma\). They are outside every sufficiently small enclosing \(W_j\), while \(x_0\) is inside. Each arc must intersect the same boundary torus \(\partial W_j\) at a positive parameter. The two strength values there are different, contrary to its longitude-only profile. This proves \(\nabla_\perp E(x_0)=0\) under the putative sequence. The argument applies at every point of the axis.

Writing \(T\) for the oriented unit tangent and \(l\) for arclength, the normal part of the vacuum identity \((B\cdot\nabla)B=\nabla E/2\) on \(\Gamma\) gives
\[
  \tfrac12\nabla_\perp E=|B|^2\,dT/dl .
\]
The entire axis would be straight, in contradiction to its being a regular embedded closed curve in Euclidean space. ∎

**Corollary for helicities varying between tori.** Suppose that on *every* sufficiently small regular torus the strength has some primitive single helical Fourier line, allowing \(M=0\), in the phase \(M\theta-N\zeta\). Then on a smaller full core all these profiles are nonconstant, their poloidal index is nonzero, and they have one common unoriented primitive line in the marking. Indeed a longitude-only or constant leaf arbitrarily close to the axis would give the excluded sequence. At each remaining leaf some nonzero Fourier coefficient persists on a radial neighborhood by smoothness in marked Boozer charts. Its integer wavevector determines the unique allowed line on that neighborhood. Connectedness gives a single line, which can be oriented so \(M\ge1\).

This argument requires only regular-surface Boozer data, so a possibly singular radial coefficient in a polar Boozer coframe at the axis never enters. The obstruction concerns exact surfaces approaching a closed nonzero core. It gives no exclusion for one specified torus at finite radius, no bound for small nonzero spectral errors, and no statement about magnetic fields whose purported core is singular.
