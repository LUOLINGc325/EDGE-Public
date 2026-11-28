# Unbounded Same-Sign Verdet Enhancement in Three-Phase Ideal Reiterated Laminates

## Plain-language overview

Can a mixture rotate the polarization of light more strongly per unit magnetic field than every material from which it is made? In the ideal model studied here, the answer changes when a third material is allowed. We give an explicit layered construction in which all three constituent materials have the same normalized magneto-optic response, yet the composite has the opposite sign and a larger magnitude. Increasing the contrast between the material parameters produces arbitrarily large enhancement in the weak-field coefficient.

The construction uses five successive lamination levels. Three build an anisotropic prototype; a reflected copy and a final rotated copy then make both effective tensors exactly uniaxial. This last step matters because the Faraday response must be normalized using the actual transverse permittivity of a uniaxial medium. The proof tracks that physical normalization throughout, rather than reading a single entry of an anisotropic tensor as a Verdet constant.

Every member of the family has finite positive material parameters. The unbounded conclusion compares different members with increasing contrast; it makes no prediction of infinite rotation for a fixed material sample. The order of limits is also part of the result: for each fixed contrast, the ideal quasistatic, successively homogenized weak-field coefficient is defined first, and only then is the contrast increased. Loss, finite-wavelength propagation and quantitative fabrication tolerances require separate analysis.

## Abstract

We construct a four-phase composite whose normalized axial magneto-optic response has magnitude greater than three times that of every constituent, although every zero-field constituent permittivity is strictly positive. The construction addresses the multiphase Verdet non-enhancement conjecture stated by Kern and Milton. Its precise setting is the ideal reiterated-laminate constitutive model, with isotropic constituents, a spatially uniform applied magnetic field, and response evaluated to first order in that field.

The four-phase witness has a rigorously certified response below −3 when the constituent maximum magnitude is one. We further construct a three-phase family with all constituent normalized responses equal to +1. A depth-five finite symmetrization produces an exactly uniaxial effective medium with normalized response asymptotic to \(-1125^{-1/4}\sqrt K\), where the finite constituent contrast is \(K^4\). A two-by-two block calculation proves the three rational limits underlying this result; exact arithmetic and an independent interface-equation calculation corroborate them. The point K=100 has response below −3/2 and sign opposite to every constituent. Common scaling produces an equivalent family with all zero-field permittivities at least one. The unbounded conclusion concerns weak-field coefficients across increasing material contrasts; it does not assert divergence for fixed materials or a finite-wavelength device.

## 1. Introduction and scope of the result

The effective magneto-optic response of a composite depends on the local electromagnetic fields as well as on the material coefficients. In three dimensions, this dependence permits behavior that cannot be inferred from scalar volume averages. Hall-coefficient sign reversal in structured media is an established example [2,3]. That phenomenon alone does not answer whether a properly normalized Faraday response can exceed the strongest constituent response.

Kern and Milton [1] established non-enhancement results for two-phase uniaxial media and for certain multiphase parameter regimes. Their Section 4.4 explicitly asks whether Verdet non-enhancement holds irrespective of the number of phases in the quasistatic non-resonant regime. We address that question by giving a reproducible counterexample within the ideal reiterated-laminate model underlying the effective-medium construction.

The conclusion concerns an absolute enhancement ratio. Following the sign convention of [1], the physical Verdet constant is

\[
V=-\frac{\pi}{\lambda_0}\frac{\gamma_{\parallel}}{\sqrt{\epsilon_{\perp}}}.
\tag{1}
\]

We remove the common dimensional prefactor and define the normalized signed magneto-optic response

\[
\nu=\frac{S_{33}}{\sqrt{\sigma_{\perp}}}.
\tag{2}
\]

Here \(\sigma\) is the zero-field permittivity tensor, written in conductivity notation to make the laminate algebra transparent, and \(S\) denotes the first-order magneto-optic coefficient. The correspondence is \(\epsilon_{\perp}=\sigma_{\perp}\) and \(\gamma_{\parallel}=S_{33}\). Consequently, ratios of absolute Verdet constants equal ratios of absolute normalized responses. A negative value of \(\nu\) must not be identified with a convention-independent sign for the physical Verdet constant.

Two complementary results are established. An explicit four-phase witness satisfies \(|\nu|>3\max_i|\nu_i|\), with a simple rational inequality certificate. A three-phase family then shows that equal, same-sign constituent normalized responses do not admit a universal finite enhancement bound independent of material contrast. Both results use finite symmetrization of the full effective tensors. Their proofs distinguish the actual uniaxial Faraday quantity from intermediate anisotropic scalar expressions. We do not claim that the laminate formula, reflection arguments, or the general possibility of Hall sign reversal are new. The new conclusions concern the specific Verdet counterexamples and the proved asymptotic family, within the model stated below.

### Reading guide and notation

Sections 3–5 establish the constitutive algebra and the exact finite uniaxialization. Section 6 supplies a rational four-phase counterexample. Sections 7–9 prove the stronger same-sign three-phase result, with the cancellation in (T17), the positive expression (T21) and the factored invariant (T28) as the central steps. Section 10 treats openness of the four-phase construction. Readers primarily interested in the unbounded family can start with Theorem 2 and then use Sections 3–5 for its constitutive foundations.

| Symbol | Meaning |
|---|---|
| \(\sigma_i,S_i\) | Scalar zero-field permittivity and first-order coefficient of constituent \(i\) |
| \(\nu_i=S_i/\sqrt{\sigma_i}\) | Constituent response after removing the common dimensional prefactor |
| \(A,S\) | Zero-field and first-order tensors of an anisotropic intermediate block |
| \(n,f\) | Nonzero layer normal and fraction assigned to the first block |
| \(c=A_{33},\ N=(AS)_{33}\) | Two axial quantities evaluated before reflection |
| \(a,b,h\) | Diagonal transverse zero-field entries and axial first-order entry after reflection |
| \(p=\sqrt{ab}\) | Common transverse entry after the final balancing lamination |
| \(\nu=h/\sqrt p\) | Actual normalized axial response of the final uniaxial medium |
| \(K>3,\ \kappa=K^4\) | Family parameter and constituent zero-field contrast |

A subscript \(K\) indicates the member of the three-phase family. All square and fourth roots of positive zero-field quantities denote their positive real values. The symbol \(S_i\) is scalar for a constituent, whereas \(S\) is a matrix for a composite; no symmetry of the composite \(S\) is assumed.

## 2. Constitutive model and main theorem

For a vector \(v\in\mathbb R^3\), let \([v]_\times\) be the antisymmetric matrix satisfying \([v]_\times w=v\times w\). At zero field, a homogeneous block has a real symmetric positive-definite tensor \(A\). Its weak-field constitutive law is represented by

\[
C(t,b)=A+t[Sb]_\times+O(t^2).
\tag{3}
\]

The magnetic-field direction \(b\) is an axial vector. For the lossless optical version, replace \(t\) by \(it\). All first-order homogenization identities below are unchanged by this scalar factor. We assume a common scalar magnetic permeability, so that the applied magnetic field entering the constitutive coefficients is uniform. Spatially varying magnetic permeability is outside the model.

An ideal reiterated laminate is defined recursively. At each node, two already homogenized blocks are combined by the exact rank-one laminate constitutive law. Rotations and reflections act on these homogenized blocks. The recursion describes ideal separation of successive geometric scales. It does not assert equality with an arbitrary finite-period specimen, and no finite-scale manufacturing error estimate is part of the result.

**Theorem 1.** In this ideal reiterated-laminate constitutive model, there is a depth-six composite made from exactly four isotropic phases with positive zero-field parameters

\[
(\sigma_1,\sigma_2,\sigma_3,\sigma_4)
=\left(1,160000,\frac1{160000},\frac{81}{25}\right)
\tag{4}
\]

and magneto-optic coefficients

\[
(S_1,S_2,S_3,S_4)
=\left(1,400,-\frac1{400},\frac95\right).
\tag{5}
\]

Its effective tensors are uniaxial:

\[
A_{\mathrm{fin}}=\operatorname{diag}(p,p,c),\qquad
S_{\mathrm{fin}}=\operatorname{diag}(s_\perp,s_\perp,h),
\quad p,c>0,
\tag{6}
\]

and satisfy

\[
\nu_{\mathrm{fin}}=\frac h{\sqrt p}<-3,
\qquad
\max_i\frac{|S_i|}{\sqrt{\sigma_i}}=1.
\tag{7}
\]

In an open neighborhood of these primary input parameters, applying the same reflection and balancing rule preserves \(\nu_{\mathrm{fin}}<-3\max_i|\nu_i|\). The constituent normalization need not remain equal to one in that neighborhood.

The theorem is a statement about the weak-field coefficient. All four optical constituent tensors also remain positive definite for sufficiently small nonzero field. In the normalization \(C_i(B)=\sigma_iI+i[S_iB]_\times\), the condition \(\|B\|<1/400\) is sufficient: their eigenvalues are \(\sigma_i\) and \(\sigma_i\pm S_i\|B\|\). One may restrict to a smaller neighborhood when taking the first-order limit.

## 3. Rank-one lamination and the weak-field coefficient

Consider blocks \((A,S_A)\) and \((D,S_D)\), with volume fraction \(f\in(0,1)\) assigned to the first block and a nonzero layer normal \(n\). The normal need not be a unit vector. Put

\[
d=n^T[(1-f)A+fD]n,
\qquad U=\frac{n n^T(A-D)}d.
\tag{8}
\]

Since \(A,D\) are positive definite, \(d>0\). The zero-field localization matrices are

\[
E_A=I-(1-f)U,\qquad E_D=I+fU.
\tag{9}
\]

For a prescribed average electric field \(e\), their weighted average is \(e\), their tangential components agree, and their normal fluxes agree. These conditions determine the fields uniquely. Averaging the flux gives

\[
A_* =fA+(1-f)D-
\frac{f(1-f)(A-D)n n^T(A-D)}d.
\tag{10}
\]

The corresponding first-order coefficient is

\[
S_*=f\operatorname{adj}(E_A)S_A
+(1-f)\operatorname{adj}(E_D)S_D.
\tag{11}
\]

Here \(\operatorname{adj}(E)=\operatorname{Cof}(E)^T\); the transpose matters. To prove (11), differentiate the effective constitutive relation at the symmetric zero-field state. The relevant cancellation gives

\[
\delta C_*=fE_A^T\delta C_AE_A+(1-f)E_D^T\delta C_DE_D.
\tag{12}
\]

We provide that cancellation explicitly. For arbitrary mean fields \(x,y\), let \(E_i(t)x\) and \(E_i(t)y\) be their phase fields, with phase fractions \(f_i\). Tangential continuity implies that \(E_i(t)y-y\) is parallel to \(n\), and its weighted mean is zero. The normal component of \(C_i(t)E_i(t)x\) is independent of the phase. Therefore

\[
y^TC_*(t)x
=\sum_i f_i\,[E_i(t)y]^T C_i(t)E_i(t)x.
\tag{12a}
\]

Indeed, replacing the first factor on the right by \(y\) changes the sum by a common normal flux multiplied by a weighted zero-mean scalar. The remaining sum is the defining averaged flux.

Differentiate (12a) at zero field. The vectors \(\delta E_i x\) and \(\delta E_i y\) are parallel to \(n\), and each family has weighted mean zero. Hence the term containing \(\delta E_i y\) vanishes by normal-flux continuity for the zero-field solution with mean \(x\). The term containing \(\delta E_i x\) also vanishes: because \(A_i=A_i^T\), it can be written with \(A_iE_i y\) as the flux, and normal-flux continuity for mean \(y\) gives the same cancellation. Only the term containing \(\delta C_i\) remains, which proves (12) for arbitrary \(x,y\). This uses an ordinary bilinear transpose; the identical algebra accommodates the factor \(i\) in the optical perturbation.

The algebraic identity

\[
E^T[v]_\times E=[\operatorname{adj}(E)v]_\times
\tag{13}
\]

then yields (11). It can first be verified for invertible \(E\) and extended to every matrix as a polynomial identity. The argument applies equally to the imaginary antisymmetric optical perturbation.

For computational purposes, \(U\) has rank at most one, so

\[
\operatorname{adj}(E_A)
=[1-(1-f)\operatorname{tr}U]I+(1-f)U,
\]

\[
\operatorname{adj}(E_D)
=[1+f\operatorname{tr}U]I-fU.
\tag{14}
\]

These formulas follow from \(U^2=(\operatorname{tr}U)U\). Equations (8), (10), (11), and (14) therefore involve only rational operations when all input entries are rational.

Positive definiteness is preserved at every step. If \(m>0\) is a common lower bound on the smallest eigenvalues of \(A,D\), the energy at the minimizing laminate fields obeys

\[
e^TA_*e\ge m\bigl(f\|E_Ae\|^2+(1-f)\|E_De\|^2\bigr)
\ge m\|e\|^2.
\tag{15}
\]

The second inequality uses the weighted average identity in (9). Thus no zero-field denominator vanishes in the construction. Rescaling the normal by a nonzero real number leaves all formulas unchanged.

For comparison, the full non-symmetric constitutive tensor satisfies the interface-derived formula

\[
C_*=fC_A+(1-f)C_D-
\frac{f(1-f)(C_A-C_D)n n^T(C_A-C_D)}
{n^T[(1-f)C_A+fC_D]n}.
\tag{16}
\]

The rightmost difference matrix is not transposed. Differentiating (16) supplies another route to (11); the accompanying independent verification instead solves the underlying interface equations directly.

## 4. Reflection transformations and exact axial decoupling

If \(R\) is orthogonal, the transformed block is

\[
(A,S)\mapsto(RAR^T,RSR^T).
\tag{17}
\]

This remains true for an improper rotation or reflection. Indeed, \(b'=\det(R)Rb\) because the magnetic field is axial, whereas

\[
R[v]_\times R^T=\det(R)[Rv]_\times.
\]

Substituting \(b=\det(R)R^Tb'\) cancels the two determinant factors. Consequently \(S\) transforms as an ordinary second-order tensor in (17). Ignoring the axial character of the magnetic field would give an incorrect reflection rule. Isotropic constituent tensors are invariant under these operations, so reflections introduce no new material types.

Write a general zero-field tensor and first-order coefficient in blocks as

\[
A=\begin{pmatrix}B_0&q\\q^T&c\end{pmatrix},
\qquad
S=\begin{pmatrix}T&r\\s^T&z\end{pmatrix},
\qquad c>0.
\tag{18}
\]

Take \(R_z=\operatorname{diag}(1,1,-1)\). Laminate the block and its \(R_z\) reflection with equal fractions along \(e_3\). In (8), \(d=c\), the trace of \(U\) is zero, and only the first two entries of its third row can be nonzero. They equal \(2q^T/c\). Substitution into (10) gives

\[
A_1=\operatorname{diag}(B,c),\qquad
B=B_0-qq^T/c>0.
\tag{19}
\]

The notation \(\operatorname{diag}(B,c)\) denotes a two-by-two block and a scalar block. Applying (11) shows that \(S_1\) is also block diagonal and that

\[
(S_1)_{33}=z+q^Tr/c
=h:=\frac{(AS)_{33}}c.
\tag{20}
\]

Block elimination gives

\[
\det A_1=\det A=c\det B.
\tag{21}
\]

This is the first exact response-preserving step. In particular, it is not permissible merely to read \(S_{33}\) from the original anisotropic block and interpret it as its eventual uniaxial axial response; the correction in (20) is essential.

For completeness, the entire first-order tensor after this operation is \(S_1=\operatorname{diag}(T,h)\), with the same transverse block \(T\) as in (18). The top-right blocks of the two reflected contributions cancel directly. Their bottom-left blocks are respectively \(s^T+q^TT/c\) and its negative, so they also cancel. Their bottom-right entries agree and equal \(z+q^Tr/c\). This component calculation shows that no symmetry assumption on \(S\) is being made: a composite first-order coefficient need not be symmetric even when the constituent coefficients are isotropic.

For the second reflection, write

\[
B=\begin{pmatrix}u&v\\v&w\end{pmatrix},
\qquad u>0,\quad uw-v^2>0.
\]

Use \(R_y=\operatorname{diag}(1,-1,1)\), equal fractions, and layer normal \(e_1\). Now \(d=u\), and the only possible nonzero entry of \(U\) is \(U_{12}=2v/u\). Equations (10) and (11) yield

\[
A_2=\operatorname{diag}(a,b,c),\qquad
a=u,\quad b=w-v^2/u=\det B/u,
\tag{22}
\]

\[
S_2=\operatorname{diag}(s_1,s_2,h),\qquad ab=\det B.
\tag{23}
\]

The transverse off-diagonal entries cancel between the reflected copies. The third row of each localization adjugate is unchanged, which proves preservation of \(h\). Both \(a\) and \(b\) are strictly positive. This procedure is compatible with the reflection approach in Supplement A of [1], but the following finite balancing step provides the exact uniaxial realization used here.

The remaining diagonal coefficients can also be read off without an eigenvector calculation. If \(T=(T_{ij})_{i,j=1}^2\), they are \(s_1=T_{11}+(v/u)T_{21}\) and \(s_2=T_{22}\). In particular, their values are rational whenever the prototype data are rational. Although these coefficients do not enter the enhancement inequality, retaining them is necessary to verify that the final medium is uniaxial in its full first-order tensor, rather than only in the selected axial response.

## 5. A finite balancing lamination

Let \(R_{90}\) be a ninety-degree rotation about \(e_3\). Laminate \((A_2,S_2)\) with its rotated copy along \(e_1\), assigning the first copy the fraction

\[
f_* =\frac{\sqrt a}{\sqrt a+\sqrt b}.
\tag{24}
\]

The normal response is a harmonic mean and the other transverse response is an arithmetic mean:

\[
(A_{\mathrm{fin}})_{11}
=\frac{ab}{f_*b+(1-f_*)a},
\qquad
(A_{\mathrm{fin}})_{22}=f_*b+(1-f_*)a.
\tag{25}
\]

The denominator is \(\sqrt{ab}\), so both transverse components equal \(p=\sqrt{ab}\). The axial component remains \(c\).

The weak-field tensor becomes uniaxial in this same step; an additional averaging layer is unnecessary. The localization matrices are diagonal with first entries

\[
e_A=\sqrt{b/a},\qquad e_D=\sqrt{a/b},
\]

and other entries equal to one. The special fraction satisfies

\[
f_*e_A=1-f_*,\qquad (1-f_*)e_D=f_*.
\tag{26}
\]

Consequently, (11) gives

\[
(S_{\mathrm{fin}})_{11}=f_*s_1+(1-f_*)s_2,
\]

\[
(S_{\mathrm{fin}})_{22}
=f_*e_As_2+(1-f_*)e_Ds_1
=f_*s_1+(1-f_*)s_2,
\tag{27}
\]

while its axial entry is \(h[f_*e_A+(1-f_*)e_D]=h\). This proves (6) exactly. The operation is finite and uses a fraction strictly between zero and one.

Combining the preceding identities gives the useful invariant expression

\[
\nu_{\mathrm{fin}}
=\frac h{(ab)^{1/4}}
=\frac{(AS)_{33}}{(\det A)^{1/4}A_{33}^{3/4}}.
\tag{28}
\]

All positive roots in this expression are uniquely specified. Equation (28) is not merely a proxy for an unavailable isotropic limit: the two reflections and the balancing operation explicitly realize it in the chosen ideal model.

## 6. Four-phase prototype and exact arithmetic witness

Denote by \(L_f^n(X,Y)\) the laminate of blocks \(X,Y\), assigning fraction \(f\) to \(X\). Starting with the isotropic phases in (4)–(5), define

\[
X_1=L_{3/10}^{(1,0,0)}(1,2),
\]

\[
X_2=L_{47/100}^{(-1,2,-250)}(X_1,3),
\]

\[
X_3=L_{7/20}^{(-1,3,-250)}(X_2,4).
\tag{29}
\]

The constituent fractions in this rank-three prototype are

\[
\left(\frac{987}{20000},\frac{2303}{20000},
\frac{371}{2000},\frac{13}{20}\right).
\tag{30}
\]

They are positive and sum to one. Each subsequent operation combines copies with these same fractions; therefore (30) also describes the final material composition. The full construction consists of the three prototype levels, two reflection levels, and one balancing level, giving depth six.

The normalization is exact: \(S_i^2=\sigma_i\) for every phase. Hence the four constituent normalized responses are \(1,1,-1,1\). Apply (19)–(24) to the rational tensors of \(X_3\). The key exact quantities are

\[
h=-\frac{2311712943578059241641740341195213841233907}
{108423540015232710972392986298739848203385},
\tag{31}
\]

\[
ab=\frac{30978188878300562900939936280849803307859614297}
{13552942501904088871549123287342481025423125}.
\tag{32}
\]

Their numerators and denominators can be obtained exclusively by rational operations using (8)–(14). The complete matrices at every rational stage are supplied in the accompanying certificate, so these values can be checked without reconstructing a numerical optimization.

Cross multiplication proves

\[
h<-21,\qquad 0\lt ab<2300.
\tag{33}
\]

Therefore

\[
h^4>21^4=194481>186300=81\cdot2300>81ab.
\tag{34}
\]

Because \(h<0\) and \(ab>0\), taking the positive fourth root gives \(h/(ab)^{1/4}<-3\). Equations (28) and (34) complete the main inequality in Theorem 1.

For orientation, decimal evaluations are

| Quantity | Approximate value |
|---|---:|
| \(c\) | 0.00445469582592365946147 |
| \(a\) | 2.62798785935591436997 |
| \(b\) | 869.759283575031011033 |
| \(p=\sqrt{ab}\) | 47.8091710636911110206 |
| \(h\) | −21.3211350897902849622 |
| \(f_*\) | 0.0521042008604308505130 |
| \(\nu_{\mathrm{fin}}\) | −3.08357641274317787521 |

These decimals illustrate the size of the response; none is used to infer its strict sign or enhancement. In particular, the exact fourth-power ratio is approximately \(90.41049766387348\), comfortably above \(3^4=81\).

## 7. A same-sign three-phase family

The four-phase witness already answers the unrestricted non-enhancement question negatively. A separate parametric construction strengthens that conclusion: three distinct phases suffice, every constituent can have the same normalized response, and no finite enhancement bound independent of material contrast survives in this model.

For a real parameter \(K>3\), take

\[
(\sigma_1,\sigma_2,\sigma_3)=(1,K^2,K^{-2}),\qquad
(S_1,S_2,S_3)=(1,K,K^{-1}).
\tag{T1}
\]

Thus \(\nu_i=S_i/\sqrt{\sigma_i}=1\) for all three phases. Define

\[
Y_1=L_{1/2}^{e_1}(1,2),\qquad
Y_2=L_{1/2}^{(0,2,-K)}(Y_1,3),
\]

\[
Y_3=L_f^{(0,3,-K)}(Y_2,1),\qquad
f=\frac13+\frac2K.
\tag{T2}
\]

The final operation reuses phase 1; it does not add a fourth material. The condition \(K>3\) gives \(0\lt f<1\). The phase fractions in the prototype, and in the final symmetrized medium, are

\[
\left(1-\frac{3f}{4},\frac f4,\frac f2\right)
=\left(\frac34-\frac{3}{2K},\frac1{12}+\frac1{2K},\frac16+\frac1K\right).
\tag{T3}
\]

All are positive and their sum is one.

**Theorem 2.** Let \((A_K,S_K)\) be the rank-three prototype (T2), and set

\[
c_K=(A_K)_{33},\qquad
N_K=(A_KS_K)_{33}.
\tag{T4}
\]

Then

\[
K^2c_K\longrightarrow30,\qquad
KN_K\longrightarrow-2,\qquad
\det A_K\longrightarrow\frac23
\quad(K\longrightarrow\infty).
\tag{T5}
\]

One equal-fraction \(R_z\) reflection lamination followed by the balancing lamination of Section 5 gives a depth-five medium whose two effective tensors are uniaxial and whose normalized axial response satisfies

\[
\boxed{\frac{\nu_K}{\sqrt K}\longrightarrow
-1125^{-1/4}.}
\tag{T6}
\]

Every member has finite positive constituent parameters. For every finite \(M>0\), some member satisfies \(\nu_K<-M\) while all constituent responses equal \(+1\). The effective physical Verdet constant then has the sign opposite to all constituent physical Verdet constants, irrespective of the common sign convention in (1).

For the layer-depth statement, observe that \(Y_1\) has diagonal tensors and that both subsequent normals have zero first component. The localization matrices remain block diagonal between the \(x\) direction and the \(yz\) plane, as do both effective tensors. The \(R_z\) operation therefore diagonalizes them completely. The second reflection of Section 4 would be an identity operation and is omitted. The three prototype levels, one reflection level, and one balancing level give depth five. Positivity at every finite \(K\) follows from Section 3, without taking a degenerate constituent limit inside any fixed composite.

## 8. A two-dimensional block proof of the asymptotics

The proof below computes the needed invariants through short factored identities. Expanded polynomial certificates are supplied for reproducibility, but no large polynomial identity is needed to understand the limiting mechanism.

### 8.1. The second-stage eigenvalues

After the first layer, the \(yz\) blocks of the zero-field and first-order tensors are scalar:

\[
\tau I_2,\quad \rho I_2,\qquad
\tau=\frac{K^2+1}{2},\quad
\rho=\frac{K(K+1)}{K^2+1}.
\tag{T7}
\]

Their \(xx\) entries are \(2K^2/(K^2+1)\) and \((K+1)/2\), respectively. The second layer has transverse direction \((K,2)\) and normal direction \((2,-K)\) in the \(yz\) plane. In the corresponding orthonormal basis its two blocks are

\[
\operatorname{diag}(\alpha,\beta),\qquad
\operatorname{diag}(\theta,\eta),
\tag{T8}
\]

where

\[
\alpha=\frac{\tau+K^{-2}}2,\qquad
\beta=\frac{2\tau K^{-2}}{\tau+K^{-2}},
\]

\[
\theta=\frac\beta2\left(\frac\rho\tau+K\right),\qquad
\eta=\frac{\rho+K^{-1}}2.
\tag{T9}
\]

The first pair consists of an arithmetic and a harmonic mean. For the second pair, the normal localization entries are \(\beta/\tau\) and \(\beta K^2\); their two-dimensional adjugates act in the transverse direction. Formula (11) then gives (T9). This also follows by noting that a three-dimensional localization matrix of the form \(\operatorname{diag}(1,E_2)\) has adjugate \(\operatorname{diag}(\det E_2,\operatorname{adj}E_2)\).

The elementary limits are

\[
\frac\alpha{K^2}\to\frac14,\quad
K^2\beta\to2,\quad K\theta\to1,\quad\eta\to\frac12,
\]

\[
\Delta:=\alpha\beta=\frac{K^2+1}{2K^2}\to\frac12.
\tag{T10}
\]

These follow directly from (T7)–(T9). In particular, the products obey \(\alpha\theta/K\to1/4\) and \(K^2\beta\eta\to1\).

### 8.2. Coordinates aligned with the third layer

Write \(H=K^2+4\), \(D=K^2+9\), and use the third-layer transverse and normal unit vectors

\[
t_3=\frac{(K,3)}{\sqrt D},\qquad
n_3=\frac{(3,-K)}{\sqrt D}.
\]

The coordinates of the second-layer transverse vector in this basis are \((C,Q)\), with

\[
C=\frac{K^2+6}{\sqrt{HD}},\qquad
Q=\frac K{\sqrt{HD}},\qquad C^2+Q^2=1.
\tag{T11}
\]

The second-layer normal has coordinates \((-Q,C)\). Thus write its blocks as

\[
T=\begin{pmatrix}w&v\\v&u\end{pmatrix},\qquad
G=\begin{pmatrix}r&s\\s&g\end{pmatrix},
\tag{T12}
\]

where

\[
w=\alpha C^2+\beta Q^2,\quad
v=(\alpha-\beta)CQ,\quad
u=\alpha Q^2+\beta C^2,
\]

\[
r=\theta C^2+\eta Q^2,\quad
s=(\theta-\eta)CQ,\quad
g=\theta Q^2+\eta C^2.
\tag{T13}
\]

All expressions in (T13) are rational functions of \(K\); only \(C^2,Q^2,CQ\) occur. Moreover, \(T\) and \(G\) commute because they have the same eigenvectors. Let \(M=TG\), which is therefore symmetric.

For the third layer put

\[
d=(1-f)u+f,\qquad
H_0=f\Delta+(1-f)u,\qquad
\mathcal L=Ku-3fv.
\tag{T14}
\]

Directly from (T10)–(T13),

\[
u\to\frac14,\quad \frac vK\to\frac14,\quad
d\to\frac12,\quad H_0\to\frac13.
\tag{T15}
\]

One additional cancellation is needed. The exact identity

\[
u-\frac vK
=\frac{-6\alpha+\beta(K^2+6)(K^2+7)}{HD}
\tag{T16}
\]

shows that \(K(u-v/K)\to0\): its numerator is \(O(K^2)\) and \(HD\) is of order \(K^4\). Since \(3f=1+6/K\),

\[
\mathcal L=K(u-v/K)-6v/K\longrightarrow-\frac32.
\tag{T17}
\]

The independent \(xx\) entry of the prototype is

\[
x=f\left(\frac{K^2}{K^2+1}+\frac1{2K^2}\right)+(1-f)
\longrightarrow1.
\tag{T18}
\]

### 8.3. The axial coefficient and determinant

In the \((t_3,n_3)\) basis, the third zero-field block is

\[
\widehat T=
\begin{pmatrix}
fw+(1-f)-f(1-f)v^2/d&fv/d\\
fv/d&u/d
\end{pmatrix}
=
\begin{pmatrix}
H_0/u+f^2v^2/(ud)&fv/d\\
fv/d&u/d
\end{pmatrix}.
\tag{T19}
\]

The second equality uses \(wu-v^2=\Delta\). Consequently,

\[
\det A_K=x\det\widehat T=xH_0/d\longrightarrow\frac23.
\tag{T20}
\]

The laboratory \(z\)-axis has coordinates \((3,-K)/\sqrt D\) in this plane. Completing a square in (T19) gives the exact positive expression

\[
c_K=\frac1D\left[\frac{9H_0}{u}
+\frac{\mathcal L^2}{ud}\right].
\tag{T21}
\]

Using (T15) and (T17),

\[
K^2c_K\longrightarrow
9\frac{1/3}{1/4}
+\frac{(-3/2)^2}{(1/4)(1/2)}
=12+18=30.
\tag{T22}
\]

This form exposes the finite contribution of each term and avoids subtracting several quantities of order one to infer a small positive axial parameter.

### 8.4. The first-order invariant

The two plane localization matrices for the last layer are

\[
E_T=\begin{pmatrix}1&0\\-(1-f)v/d&1/d\end{pmatrix},\qquad
E_I=\begin{pmatrix}1&0\\fv/d&u/d\end{pmatrix}.
\tag{T23}
\]

Multiplying their adjugates by (T19) gives two short identities:

\[
\widehat T\operatorname{adj}(E_T)
=\frac1d\begin{pmatrix}fw+1-f&fv\\v&u\end{pmatrix},
\]

\[
\widehat T\operatorname{adj}(E_I)
=\frac1d\begin{pmatrix}H_0&fv\\0&u\end{pmatrix}.
\tag{T24}
\]

By (11), the plane block of the product of the final zero-field and first-order tensors is therefore

\[
\widehat T\widehat G=\frac1d\left\{
f\begin{pmatrix}
fM_{tt}+(1-f)r&fM_{tn}+(1-f)s\\
M_{tn}&M_{nn}
\end{pmatrix}
+(1-f)\begin{pmatrix}H_0&fv\\0&u\end{pmatrix}
\right\}.
\tag{T25}
\]

The use of \(M_{tn}\) in both places is justified by the commutation established after (T13).

Define the scalar

\[
\mathcal B=(3f,-K)M(3,-K)^T.
\tag{T26}
\]

Contracting (T25) with the laboratory axis gives

\[
\boxed{N_K=\frac{f\mathcal B+(1-f)
\{3f(3r-Ks)+K\mathcal L+9H_0\}}{Dd}.}
\tag{T27}
\]

Every term can now be controlled without expanding a high-degree numerator. Since \(M\) has eigenvalues \(\alpha\theta\) and \(\beta\eta\),

\[
\mathcal B=\alpha\theta(3fC-KQ)(3C-KQ)
+\beta\eta(3fQ+KC)(3Q+KC).
\tag{T28}
\]

The exact relation \(C-KQ=6/\sqrt{HD}\), together with \(3f=1+6/K\), gives

\[
K(3fC-KQ)\to6,\qquad 3C-KQ\to2.
\]

The first term of (T28) thus tends to \((1/4)\cdot6\cdot2=3\). Both brackets in its second term, after division by \(K\), tend to one, and \(K^2\beta\eta\to1\); hence the second term tends to one. We have proved \(\mathcal B\to4\).

Likewise, (T13) gives \(r\to0\) and \(Ks\to-1/2\). In (T27), all numerator terms other than \((1-f)K\mathcal L\) are therefore bounded. Since \(D/K^2\to1\),

\[
KN_K\longrightarrow
\frac{(2/3)(-3/2)}{1/2}=-2.
\tag{T29}
\]

This completes the proof of all three limits in (T5).

The choice \(f=1/3+2/K\) has a visible role in these identities. Its leading value makes the laboratory axial projection nearly cancel, while its \(2/K\) correction leaves the finite negative limit of \(\mathcal L\). The axial zero-field entry is then of order \(K^{-2}\), and the first-order invariant is of order \(K^{-1}\) with negative sign. The mechanism is a controlled geometric cancellation in a positive-definite laminate, rather than a zero in a laminate denominator.

### 8.5. Normalization and the unbounded conclusion

The single reflection gives \(h_K=N_K/c_K\) and \(a_Kb_K=\det A_K/c_K\). The balancing identity (28) then yields

\[
\frac{\nu_K}{\sqrt K}
=\frac{KN_K}{(\det A_K)^{1/4}(K^2c_K)^{3/4}}
\longrightarrow
\frac{-2}{(2/3)^{1/4}30^{3/4}}
=-1125^{-1/4}.
\tag{T30}
\]

The constant is strictly negative. Given any \(M>0\), the definition of the limit provides a finite \(K\) with \(\nu_K<-M\). For example, for all sufficiently large \(K\), one has \(-\nu_K>\tfrac12 1125^{-1/4}\sqrt K\), and the right-hand side exceeds \(M\) when \(K\) is chosen large enough. This proves the quantified unboundedness assertion; it does not assert that every value just above \(K=3\) already exhibits enhancement.

The material contrast is \(\kappa_K=K^4\), so along this family

\[
|\nu_K|\sim1125^{-1/4}\kappa_K^{1/8}.
\tag{T31}
\]

This is an achieved asymptotic growth law, not a claimed optimal exponent for composites at fixed contrast. Every member individually has a finite response and finite contrast. The theorem rules out a single finite upper bound that would apply to this whole collection of positive-parameter media while depending only on the common constituent normalized response.

The separate effective quantities also have simple scales: \(h_K/K\to-1/15\) and \(p_K/K\to1/\sqrt{45}\), where \(p_K=\sqrt{\det A_K/c_K}\). Thus the axial first-order coefficient grows linearly in \(K\), while its normalization by \(\sqrt{p_K}\) removes only a square-root factor. This gives a direct interpretation of (T30) without suggesting a fixed-contrast divergence.

## 9. A finite rational example and a positive-permittivity rescaling

### 9.1. The point \(K=100\)

At \(K=100\), the last prototype fraction is \(53/150\); the phase fractions are \(147/200\), \(53/600\), and \(53/300\). The exact rational values are

\[
h_{100}=-\frac{446681357712832720282193}{73150813299546186622150},
\]

\[
a_{100}b_{100}
=\frac{325757868264561084476173713293}{1463016265990923732443000000}.
\tag{T32a}
\]

Cross multiplication gives

\[
h_{100}<-6,\qquad 0\lt a_{100}b_{100}<225.
\tag{T32}
\]

Therefore

\[
16h_{100}^4>16\cdot6^4=20736
>18225=81\cdot225>81a_{100}b_{100},
\]

and hence

\[
\nu_{100}<-\frac32,
\qquad \nu_1=\nu_2=\nu_3=1.
\tag{T33}
\]

Thus this finite example simultaneously exhibits strict magnitude enhancement and a sign opposite to every constituent. Its numerical value is \(-1.58076469801407077402712409600\ldots\). The complete rational values and the positive difference certificates are included in `results/threephase_exact_certificate.json`. They are also independently reproduced by the interface-equation algorithm.

| \(K\) | Contrast \(K^4\) | Normalized effective response \(\nu_K\) |
|---:|---:|---:|
| 100 | \(10^8\) | −1.58076469801407 |
| 400 | \(2.56\times10^{10}\) | −3.38056703963901 |
| 10000 | \(10^{16}\) | −17.2522526917387 |
| 1000000 | \(10^{24}\) | −172.666549545698 |

The table evaluates exact rational invariants followed by the positive fourth root. It illustrates the proven limit; it is not its proof. The original four-phase \(>3\) result of Section 6 remains valid independently of this family.

### 9.2. Removing the tendency of the smallest scalar parameter to zero

For each fixed \(K\), multiply every constituent \(\sigma_i\) by \(K^2\) and every \(S_i\) by \(K\). The three scalar pairs become

\[
(\sigma'_1,\sigma'_2,\sigma'_3)=(K^2,K^4,1),\qquad
(S'_1,S'_2,S'_3)=(K,K^2,1).
\tag{T34}
\]

All zero-field parameters are now at least one. At each recursive step, common scaling of the zero-field tensors cancels from the localization matrices, while the effective zero-field tensor scales by \(K^2\) and the first-order tensor by \(K\). The reflection and balancing fractions are unchanged. Therefore \(\nu'_i=\nu_i=1\) and \(\nu'_K=\nu_K\) exactly. The unbounded family consequently does not depend on allowing a constituent zero-field parameter to approach zero; it still requires unbounded contrast.

For the scaled optical constituents \(C'_i(B)=\sigma'_iI+i[S'_iB]_\times\), the ratios \(\sigma'_i/|S'_i|\) are \(K,K^2,1\). Thus \(\|B\|<1\) is a common sufficient positivity domain for the constituent tensors. This is a statement about constituent positivity, not a uniform error estimate for truncating the effective response at first order. The theorem takes the weak-field coefficient separately for each finite \(K\) and then studies those coefficients as \(K\to\infty\). It does not exchange these limits, claim a uniform nonlinear remainder, or assert arbitrary rotation at a fixed nonzero field in a fixed-size device.

More explicitly, for each fixed finite \(K\) we first adopt the quasistatic, successively homogenized constitutive model and take the derivative at \(B=0\); only after that construction do we let \(K\to\infty\). No fixed finite wavelength or fixed absolute geometric scale is asserted to remain valid throughout this limit. Positive constituent tensors and positive laminate denominators exclude poles in the electrostatic laminate calculation. They do not, by themselves, exclude dielectric Mie or Bragg resonances at finite wavelength. Those dynamical effects are outside the chosen model, rather than ruled out by the positivity calculation.


## 10. Openness of the four-phase counterexample family

The witness is not an isolated equality obtained by choosing rounded decimal data. Let the primary parameters consist of the four positive scalar zero-field coefficients, their real magneto-optic coefficients, the three prototype fractions in \((0,1)\), and the three nonzero layer normals. Around the values in (4), (5), and (29), these form an open admissible parameter domain.

Each rational laminate operation is continuous there because its denominator is strictly positive. Positive definiteness persists, the Schur complement remains positive definite, and the positive square roots in (24) vary continuously. Thus the map from primary parameters to \((a,b,h)\) and to the final uniaxial response is continuous. The same is true of

\[
m=\max_i\frac{|S_i|}{\sqrt{\sigma_i}}.
\]

At the witness, \(m=1\) and

\[
F=h^4-81m^4ab>0.
\tag{35}
\]

Continuity implies that \(F>0\), \(h<0\), and \(a,b>0\) throughout a sufficiently small neighborhood. Applying the same reflection operations and choosing the balancing fraction by (24) at each parameter point gives \(\nu_{\mathrm{fin}}<-3m\). This proves the last assertion of Theorem 1.

The qualification concerning the symmetrization rule is substantive. The argument permits perturbations of the primary inputs followed by the stated exact balancing choice; it does not claim that arbitrary independent perturbations of all six fabrication levels preserve exact uniaxiality. Nor does continuity provide a numerical manufacturing tolerance, a bound on finite scale separation, or an estimate of nonlocal corrections. It establishes an open family inside the specified ideal constitutive construction.

## 11. Reproducibility and independent verification

The script `code/exact_fourphase.py` uses SymPy rational arithmetic to generate the prototype, both mirror laminations, their zero-field tensors, and all three columns of the weak-field coefficient. It checks positive definiteness at each rational stage, verifies the Schur-complement and determinant identities, and proves (33)–(34) by exact comparisons. It also verifies the generic symbolic balancing identities (26)–(27). Its default output is `results/fourphase_exact_certificate.json`; the option `--output-dir` directs a reproduction to a separate directory.

That certificate contains the complete rational matrices, \(c\), the transverse Schur complement, \(a,b,h\), the exact value of \(h^4-81ab\), and its positive numerator and denominator. The difference is approximately \(21509.73296236757\). Recording the complete fractions prevents rounding or cancellation in strongly anisotropic intermediate tensors from being mistaken for a proof.

An independent implementation, `code/exact_interface_check.py`, avoids both the rank-one effective-tensor formula and the adjugate update. At each of the three prototype and two reflection stages it solves the six-by-six interface system for the phase fields. If its system is written as \(M(t)X(t)=r\), it solves

\[
M_0X_0=r,\qquad M_0X_1=-M_1X_0
\tag{36}
\]

over the rationals, and then differentiates the averaged flux. For three independent magnetic-field directions, the recovered antisymmetric derivatives agree exactly with all columns of \(S\) in the primary certificate. The zero-field tensors also agree entry by entry. The result is recorded in `results/exact_interface_check.json`.

These two calculations check different implementations of the same constitutive problem. They support the written proof and guard against cofactor transposition, reflection-sign, and numerical-conditioning errors. They are not substitutes for that proof. The final balancing step is established by the closed identities in Section 5, rather than by a tolerance-based isotropy test.

A reproduction does not require any optimization package or random seed. Begin with the four scalar pairs in (4)–(5), form their multiples of the identity matrix, and apply the three operations in (29) in the stated order. Apply the two fixed reflections next. The certificate can then be checked before computing any square root: all denominator signs, tensor equalities, and inequalities in (33) are rational statements. Only after these checks is the algebraic balancing fraction needed. This separation makes it possible to audit the numerical witness and the general uniaxialization argument independently. It also distinguishes the proof-relevant inputs from the exploratory computations that led to them.


The three-phase script `code/exact_threephase.py` performs a full three-by-three rational laminate recursion and checks its exact equality with the reduced identities (T20), (T21), and (T27). It records the degrees and leading coefficients of the reduced rational functions and verifies seventeen auxiliary and principal finite limits. Its certificate includes the complete tensors before and after the single reflection, positive finite-point certificates, and exact values at K=100, 400, 10000, and 1000000. It supports the same `--output-dir` reproduction option as the four-phase script.

The independent `code/threephase_interface_check.py` applies the six-by-six interface method with symbolic K. It obtains the same three rational invariants and the limits 30, −2, and 2/3 without the adjugate update, and it checks the four finite parameter points. Its output is `results/threephase_interface_check.json`; the primary reduction certificate is `results/threephase_exact_certificate.json`. The readable limit argument in Section 8 is logically complete without accepting a symbolic limit command as a proof: it derives each limit from the short factorizations and elementary products. The degree data provide a separate arithmetic check.

The mixed-sign four-phase witness establishes magnitude enhancement. It does not establish sign reversal relative to all constituents; that stronger same-sign conclusion belongs to Theorem 2.

## 12. Interpretation, limitations, and attribution

Both constructions depend on three-dimensional localization and the order of the laminate operations. The prototype produces an axial first-order coefficient after reflection that is determined by \((AS)_{33}/A_{33}\), rather than by a scalar mixture of the constituent \(S_i\). The subsequent operations retain this coefficient while converting the transverse zero-field response to a geometric mean. The resulting normalization can exceed every constituent value even though the constituent zero-field parameters and all effective zero-field tensors remain positive.

There is no negative-permittivity quasistatic pole in the algebra: every laminate denominator is positive. For the four-phase witness, the material contrast is large,

\[
\frac{\max_i\sigma_i}{\min_i\sigma_i}=25\,600\,000\,000.
\tag{37}
\]

This is an existence result, not an identification of a readily available four-material system. Loss, causal dispersion across a frequency interval, magnetic saturation, spatial dispersion, and achievable scale separation are not assessed. A monochromatic positive-definite constitutive specification does not establish a broadband material prescription.

For the four-phase witness, if one additionally wants every dimensionless zero-field parameter to be at least one, multiply all \(\sigma_i\) by \(160000\) and all \(S_i\) by \(400\). The localization matrices are unchanged, effective zero-field tensors scale by \(160000\), and effective first-order coefficients scale by \(400\). Every local and effective normalized response is therefore invariant. This observation concerns the common scaling symmetry of the model; it does not remove the high contrast or provide a realistic material catalogue.

Standard reiterated homogenization supplies the background interpretation of the recursively defined blocks, but this theorem is deliberately restricted to the ideal constitutive model. It neither proves that a finite periodic realization attains the displayed coefficients exactly nor quantifies how close a finite-wavelength experiment would be. The strict arithmetic margin and the parameter-space openness statement should not be read as such estimates.

The result targets the unrestricted multiphase extension of the Verdet bound. It does not contradict a two-phase theorem or a bound whose additional parameter restrictions exclude this witness. The three-phase construction proves sufficiency of three distinct phases and the absence of a contrast-independent finite bound. It does not determine the optimal enhancement at fixed contrast or a sharp contrast-dependent bound. The previously established two-phase non-enhancement theorem is a literature result, not reproved here.

The rank-one homogenization law and its cofactor representation belong to the established effective-medium framework used in [1,3]. The first reflection construction follows the same structural idea as Supplement A of [1]. Earlier Hall metamaterial work [2,3] provides context for geometric sign reversal. The contributions established here are the fully specified four-phase Verdet enhancement witness and its rational certificate, followed by a same-sign three-phase family with a finite exact uniaxial realization and a proved unbounded asymptotic response. No external priority judgment or journal acceptance is implied by this manuscript.

## 13. Current literature comparison and access boundaries

The directly relevant source is the formal Advanced Materials article [1], whose Section 4.4 leaves the unrestricted multiphase Verdet claim as a conjecture. The present results decide its negative direction in the stated ideal model. They preserve the published two-phase and conditional multiphase conclusions. The novelty claim concerns this normalized quantity and the same positive, weak-field quasistatic setting; it does not concern the first occurrence of Faraday enhancement or Hall sign reversal.

The closest follow-up is Kern and Milton's *Further fundamental bounds on the Hall effect in three-dimensional metamaterials* [4]. The technically inspected version, arXiv:2509.19513v1, supplies two-phase isotropic bounds and multiphase uniaxial bounds that incorporate phase fractions. Its multiphase section and conclusion do not contain the counterexamples or the same-sign unbounded family proved here. The formal Proceedings of the Royal Society A publication was identified, but its final full text was unavailable to the literature audit. The comparison therefore explicitly concerns the accessible preprint; equality with the formal final version is not assumed.

The official KOZWaves 2026 abstract by Kern, Welters, and Milton [5] states a two-phase Verdet non-enhancement result. Only that abstract was available for this comparison; it is not treated as a complete proof or as an unrestricted multiphase theorem. The 2026 gold-nanodisc study [6] attributes enhancement to coupled localized-plasmon and lattice resonances and compares its structures with continuous gold films. That resonant setting and reference quantity differ from the positive, non-resonant quasistatic bound considered here.

The historical Hall references [2,3] remain essential for attribution. For [3], the consulted arXiv v2 text predates an APS correction notice concerning a direction; no identity between the entire preprint and corrected final text is asserted. The limited historical comparison does not rely on that corrected direction.

The documented search was performed on 28 November 2026 using both bibliographic/title queries and targeted combinations of “Verdet,” “multiphase,” “three-phase,” “quasistatic,” “counterexample,” and the benchmark authors. No equivalent result was found in the retrieved primary-source material. This is a bounded literature finding, not a proof of worldwide priority or coverage of unpublished work. Direct access to the formal RSPA final text and to every corrected source version remains a stated limitation. The older two-phase result, the known laminate algebra, and the accessible multiphase bounds are explicitly excluded from the new-contribution claim.

## References

[1] C. Kern and G. W. Milton, “Limits to the Hall Effect and Other Nonreciprocal Effects in Three-Dimensional Metamaterials,” *Advanced Materials* **38**, e17068 (2026). DOI: [10.1002/adma.202517068](https://doi.org/10.1002/adma.202517068). Author manuscript and supplementary derivations: [arXiv:2509.01593](https://arxiv.org/html/2509.01593v1).

[2] M. Kadic, R. Schittny, T. Bückmann, C. Kern, and M. Wegener, “Hall-Effect Sign Inversion in a Realizable 3D Metamaterial,” *Physical Review X* **5**, 021030 (2015). DOI: [10.1103/PhysRevX.5.021030](https://doi.org/10.1103/PhysRevX.5.021030).

[3] C. Kern, “Sign reversal of the effective Hall coefficient in laminates,” *Physical Review B* **108**, 235303 (2023). DOI: [10.1103/PhysRevB.108.235303](https://doi.org/10.1103/PhysRevB.108.235303).

[4] C. Kern and G. W. Milton, “Further fundamental bounds on the Hall effect in three-dimensional metamaterials,” *Proceedings of the Royal Society A* **482**(2337), 20251062 (2026). DOI: [10.1098/rspa.2025.1062](https://doi.org/10.1098/rspa.2025.1062). Technical version inspected: [arXiv:2509.19513v1](https://arxiv.org/html/2509.19513v1); the formal final full text was not obtained.

[5] Kern, Welters, and Milton, “Limits to the Faraday effect and other nonreciprocal effects in 3D composites,” *KOZWaves 2026*, official abstract booklet, p. 21. [Official booklet](https://www.kozwaves2026.org/booklet_050126.pdf). Abstract only.

[6] Mulay et al., “Exceptionally high Verdet constant in gold nanodisc arrays,” *Nanoscale Advances* (2026). DOI: [10.1039/d6na00610h](https://doi.org/10.1039/d6na00610h). The audit obtained PubMed metadata and indexed official PMC sections; direct PMC reading encountered a site-access check.
