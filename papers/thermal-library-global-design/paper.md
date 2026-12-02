# Sharp constitutive limits and exact architecture design for passive thermal rectifiers

**Research manuscript | 29 November 2026**

## Abstract

How much thermal rectification can passive geometry create from a prescribed temperature response? We prove a sharp finite-bias constitutive bound for arbitrary connected two-terminal Fourier networks and for spatially heterogeneous symmetric conductivity tensors on multidimensional domains. Under a common logarithmic sensitivity budget, the diodicity is bounded by an explicit scalar crossing value; the symmetric budget gives $D\le\exp[\alpha(T_h-T_c)/2]$. The known exponential two-material value is thereby a universal upper bound in these model classes. Every admissible reference geometry attains the bound through a fixed two-material partition at one level of its linear harmonic potential. The proof normalizes both operating states at a common reference temperature and applies linear energy comparison after a Kirchhoff transformation; it does not assume nonlinear network monotonicity or general nonlinear PDE uniqueness. For an arbitrary finite material library in one dimension, we also characterize its exact optimum by a scalar initial-value problem and reconstruct an attaining measurable architecture. With prescribed inventories and ordered logarithmic slopes, one spatial ordering simultaneously maximizes forward throughput and minimizes reverse leakage. Finally, quantitative finite-layer constructions and oscillatory positive constitutive examples give a linear worst-case layer requirement at fixed contrast. A constant passive resistance at every interface forces the optimized gain of those examples to vanish as their temperature frequency grows, although their ideal-contact optimum stays above $4/3$; the vanishing-contact and increasing-frequency limits do not commute. Exact rational certificates and separately labeled numerical diagnostics accompany the proofs.

## Motivation and relation to prior work

Two-segment Fourier rectifiers and material-resistance matching have a substantial literature [1,3–5,7,11]. Graded designs [6], perturbation formulas [8], and multilayer studies [9,16] already go beyond the simplest two-segment calculation. Geometry-independent nonrectification questions for homogeneous bulk materials have been studied in [14], and two-port diffusive reciprocity and thermal diode behavior in [15]. These precedents motivate a finite-bias question for spatially heterogeneous media: can passive geometry overcome a prescribed constitutive sensitivity budget, and can an exact bound be realized without tailoring the geometry itself?

Section 7 answers this question for arbitrary finite Fourier networks and for symmetric uniformly elliptic tensor fields on admissible domains. The bound depends on the two common temperature-dependent slope envelopes, not on topology, dimension or the reference conductivity scale. A single harmonic level partitions any reference geometry into two fixed responses attaining the same bound. The tensor proof uses quadratic-form inequalities and therefore does not require conductivity tensors at distinct temperatures to commute. This is a sharp result for an envelope class. It does not claim that every concrete finite material library reaches the envelope bound or that its chain optimum remains exact across all topologies.

The symmetrical exponential two-material ratio is already given by Kobayashi [7, Eq. (17)], using half the reservoir-temperature difference as the bias parameter. We do not claim that formula or example as new. The assertion here is its upper-bound validity for every device in the stated network and heterogeneous tensor classes, together with attainability on each reference geometry. Kirchhoff transformations, linear Dirichlet principles, Rayleigh comparison and scalar flow interchange are classical tools; the common normalization and the simultaneous fixed spatial construction are proved explicitly. The weak-state formulation supplies its own tensor argument and does not rely on an unverified anisotropic uniqueness assertion from another model.

Sections 1–6 first solve a complementary design problem: fix an entire finite material library and both reservoir temperatures, while allowing every spatial material assignment in one dimension. The method in [6] uses approximate forward and reverse profiles as a design guide before checking the resulting device. Here the two actual profiles are reparametrized together to produce a scalar comparison problem with a matching fixed architecture. This is a theorem about a precise admissible design class, not a claim that graded or multilayer rectification is new. Nonmonotone conductivity also has existing material applications [12].

Some public descriptions of two-segment optimization state a conductivity-independent coincident-interface rule [10,11]. Section 5 disproves the unrestricted mathematical rule for positive smooth laws. The complete proofs of those two papers were not available in this study; we do not identify an error in an unseen step or invalidate additional hypotheses that their full texts might impose. The counterexample and the all-bilayer separation are proved without relying on that literature dispute.

Ideal optimization leaves material amounts and interface costs unconstrained. Section 8 gives a simultaneous two-current sorting theorem at fixed inventories when all conductivity ratios are ordered. Section 9 then quantifies how fabrication restrictions change the ideal problem. Numerical studies have already examined multilayer advantages [16] and the effects of thermal contacts [17,18]. Our result concerns an analytic positive two-material family, an all-stack inequality and two noncommuting optimized limits for one stated constant-resistance interface law. It does not predict the performance of measured materials or temperature-dependent contacts. The literature search was bounded; missing full texts and unresolved global priority are not converted into claims of exhaustive novelty.

## 1. Model

Fix reservoir temperatures $a\lt b$ and length $L\gt 0$. A finite nonempty library consists of positive $C^1$ functions $k_1,\ldots,k_n:[a,b]\to(0,\infty)$. Let $0\lt m\le k_j(T)\le M$ for all $j,T$. An architecture is any measurable selection $j(x)$ on $[0,L]$, with optional measurable temperature-independent area $A(x)$ bounded above and below by positive constants. Its effective axial conductivity is $k(x,T)=A(x)k_{j(x)}(T)$. The positive forward and reverse heat currents $J_f,J_r$ and their absolutely continuous profiles satisfy

$$u'=-J_f/k(x,u),\quad u(0)=b,\ u(L)=a;\qquad v'=J_r/k(x,v),\quad v(0)=a,\ v(L)=b.$$

We optimize $R=J_f/J_r$. The conventional diodicity is $D=\max(R,R^{-1})$. Reflection preserves the architecture class and exchanges the currents, so the suprema of $R$ and $D$ coincide. Uniform positive bounds and uniform temperature Lipschitz continuity imply existence and uniqueness by the shooting proof in Appendix A. In particular, both profiles are strictly monotone and $v$ has a Lipschitz inverse.

For Sections 1–6, the physical assumptions are steady local scalar Fourier conduction, perfect temperature continuity at interfaces, no internal heat sources, and no heat loss through the sides. There are no prescribed material fractions, material costs, interface penalties, minimum layer thicknesses, or current constraints. A common temperature-independent area profile is permitted; multidimensional heat bypass, arbitrary contact jumps, hysteresis, nonlocal transport, and radiation are not included in this initial model. Section 7 separately specifies network and multidimensional models; Section 8 fixes material inventories, and Section 9 adds explicit fabrication and contact constraints.

## 2. The scalar extremal problem

Define

$$r(s,t)=\max_{1\le j\le n}\frac{k_j(s)}{k_j(t)}.$$

Extend each $k_j$ by clamping its temperature argument to $[a,b]$. This is only an auxiliary device for the shooting proof. The extension remains positive, bounded, and globally Lipschitz. Hence $r$ and $1/r$ are positive, bounded, and Lipschitz. For $q\ge0$, let $w_q$ solve

$$w_q'(t)=-\frac{q}{r(w_q(t),t)},\qquad w_q(a)=b,\qquad a\le t\le b.\tag{2.1}$$

### Lemma 2.1 (one scalar root)

There is exactly one $q_*\gt 0$ such that $w_{q_*}(b)=a$. Moreover $1\le q_*\le M/m$.

**Proof.** Global existence, uniqueness, and continuous dependence follow from boundedness and Lipschitz continuity of the field. If $q_2\gt q_1\ge0$, put $z=w_{q_2}-w_{q_1}$. A bounded measurable divided difference gives

$$z'=c(t)z-\frac{q_2-q_1}{r(w_{q_2},t)},\qquad z(a)=0.$$

Variation of constants shows $z(t)\lt 0$ for every $t\gt a$. Thus the shooting endpoint is strictly decreasing. It starts at $b$ when $q=0$. Since $r\le M/m$, the endpoint at $q=M/m$ is at most $b-(b-a)=a$. The intermediate value theorem gives a unique positive root.

For a fixed library material $k_i$, let $K_i(T)=\int_a^T k_i(s)\,ds$, and let $z_i(t)$ be the unique solution of $K_i(z_i(t))+K_i(t)=K_i(b)$. It decreases from $b$ to $a$ and satisfies

$$z_i'=-\frac{k_i(t)}{k_i(z_i)}\le-\frac1{r(z_i,t)}.$$

Scalar comparison therefore gives $z_i\le w_1$, in particular $a\le w_1(b)$. Strict decrease of the shooting endpoint implies $q_*\ge1$. At the root, $w_{q_*}$ is strictly decreasing from $b$ to $a$, so only physical temperatures are visited and the root is independent of the auxiliary extension. $\square$

### Theorem 2.2 (global optimum and explicit realizing architecture)

For every admissible architecture, $R\le q_*$ and $D\le q_*$. There is a measurable pure-material architecture with area one and length $L$ attaining $R=q_*$. Thus $q_*$ is the exact global optimum over arbitrary material arrangements, with no bound on the number of interfaces.

**Upper bound.** Reparametrize the actual pair of operating states by reverse temperature: set $U(t)=u(v^{-1}(t))$ and $i(t)=j(v^{-1}(t))$. The chain rule for absolutely continuous functions and the positive derivative of $v$ give

$$U'(t)=-R\frac{k_{i(t)}(t)}{k_{i(t)}(U(t))}\le-\frac{R}{r(U(t),t)},\quad U(a)=b,\ U(b)=a.\tag{2.2}$$

The area factor cancels exactly. Scalar comparison with (2.1) yields $U\le w_R$. If $R\gt q_*$, Lemma 2.1 gives $w_R(b)\lt a=U(b)$, a contradiction. Reflection proves the diodicity assertion.

**Attainment.** Along $w=w_{q_*}$ choose $i(t)$ as the smallest index attaining $r(w(t),t)$. This is Borel measurable because the finitely many ratio functions are continuous. Put

$$J_r=\frac1L\int_a^b k_{i(t)}(t)\,dt,\qquad X(t)=\frac1{J_r}\int_a^t k_{i(s)}(s)\,ds.\tag{2.3}$$

The map $X$ is a bi-Lipschitz increasing bijection from $[a,b]$ to $[0,L]$. Define $v=X^{-1}$, $u=w\circ v$, and $j(x)=i(v(x))$. Then, almost everywhere,

$$v'=J_r/k_{j(x)}(v),\qquad u'=-q_*J_r/k_{j(x)}(u).$$

Both pairs of boundary conditions hold. Hence this physical architecture has $J_f=q_*J_r$. No relaxed or temperature-switching material is used: once $j(x)$ is reconstructed it is fixed for both orientations. The function $i(t)$ is a construction coordinate, not an active temperature-dependent switch. $\square$

### Theorem 2.3 (complete optimal-selection criterion)

An admissible architecture attains $R=q_*$ if and only if

$$\frac{k_{i(t)}(U(t))}{k_{i(t)}(t)}=r(U(t),t)\quad\text{for almost every }t\in[a,b].\tag{2.4}$$

**Proof.** Write its differential equation as $U'=F_R(U,t)-d(t)$, with $F_R(s,t)=-R/r(s,t)$ and

$$d(t)=R\left[\frac{k_{i(t)}(t)}{k_{i(t)}(U(t))}-\frac1{r(U(t),t)}\right]\ge0.$$

For $Z=w_R-U$, a bounded measurable divided difference yields $Z'=c(t)Z+d(t)$ and $Z(a)=0$. Thus

$$Z(b)=\int_a^b \exp\!\left(\int_s^b c(\tau)\,d\tau\right)d(s)\,ds.$$

If $R=q_*$, both endpoints at $b$ equal $a$, so the strictly positive weight forces $d=0$ almost everywhere. Conversely, (2.4) makes $U=w_R$ by uniqueness, and its terminal condition forces $R=q_*$. $\square$

## 3. Finite fabrication and constitutive uncertainty

### Proposition 3.1 (finite-layer supremum)

The supremum over finite stacks equals $q_*$. This theorem does not assert finite-stack attainment for a general $C^1$ library, and gives no universal finite interface bound.

**Proof.** Take an attaining measurable selection $j(x)$ from Theorem 2.2. Since it has finitely many values, regularity of Lebesgue measure on a compact interval gives selections $j_N$, constant on finitely many intervals, with the measure of $\{j_N\ne j\}$ tending to zero. With area one,

$$\int_0^L\sup_{T\in[a,b]}\left|k_{j_N(x)}(T)^{-1}-k_{j(x)}(T)^{-1}\right|dx\longrightarrow0.$$

For trial currents in the compact interval $[m(b-a)/L,M(b-a)/L]$, Gronwall's inequality gives uniform convergence of the forward and reverse shooting endpoints. Each endpoint is strictly monotone in trial current and has a unique root; bracketing on either side of the limiting root proves convergence of both physical currents. The reverse currents are bounded away from zero, so their ratios converge to $q_*$. The upper bound already holds for every finite stack. $\square$

### Proposition 3.2 (conductivity scale and local mixtures)

Multiplying each library law $k_j$ by its own positive constant leaves $q_*$ unchanged. Adding temperature-independent local arithmetic mixtures or harmonic mixtures of these laws cannot increase the optimum, provided the resulting effective law satisfies the uniform positive bounds and temperature regularity of Section 1. Finite repetitions of these mixing operations, subject to the same admissibility conditions, also cannot increase it.

**Proof.** Individual multiplicative constants cancel in every ratio $k_j(s)/k_j(t)$; the reconstructed lengths can change. For an arithmetic mixture $h(T)=\sum_j a_j k_j(T)$ with $a_j\ge0$, not all zero, $h(s)/h(t)$ is a convex combination of $k_j(s)/k_j(t)$ with weights proportional to $a_jk_j(t)$. For a harmonic mixture $h(T)=(\sum_j a_j/k_j(T))^{-1}$ the corresponding weights are proportional to $a_j/k_j(s)$. Both ratios are at most $r(s,t)$. The upper-bound proof of Theorem 2.2 therefore still applies, while the original pure choices remain available and attain it. Repeating the interval-preserving ratio property proves the last statement. The mixing coefficients must be independent of temperature. $\square$

### Proposition 3.3 (uniform calibration certificate)

Suppose another library with the same index set satisfies $|\log\widetilde k_j(T)-\log k_j(T)|\le\varepsilon$ for every $j,T$. Its optimum obeys

$$e^{-2\varepsilon}q_*\le\widetilde q_*\le e^{2\varepsilon}q_*.\tag{3.1}$$

**Proof.** The maximum-ratio functions obey $e^{-2\varepsilon}r\le\widetilde r\le e^{2\varepsilon}r$. At trial parameter $e^{2\varepsilon}q_*$, the tilde field is everywhere at most the original field at $q_*$. Its endpoint is therefore at most $a$, and strict shooting monotonicity gives the upper bound. The reverse comparison gives the lower bound. Clamping preserves the uniform multiplicative inequalities. $\square$

This is a stability guarantee, not a claim of an optimal error constant. It concerns temperature-dependent shape uncertainty; arbitrary positive temperature-independent scale errors have no effect on the optimum by Proposition 3.2.

## 4. Ordered libraries and constitutive envelopes

If the library contains $k_+$ and $k_-$ such that

$$\partial_T\log k_-(T)\le\partial_T\log k_j(T)\le\partial_T\log k_+(T)$$

for every material and temperature, then $k_+$ maximizes the ratio when $s\gt t$, and $k_-$ maximizes it when $s\lt t$. The optimal path has exactly one diagonal crossing, since $w_{q_*}-t$ is strictly decreasing. Thus one segment of $k_+$ followed by one of $k_-$ attains the global optimum; their length ratio is fixed by matching the thermal integrals at the crossing. This is a sufficient ordering hypothesis for two-segment optimality, not a universal assertion for every library.

A more general constitutive-envelope theorem is useful when only bounds on the material temperature sensitivity are available. If an arbitrary measurable spatial law satisfies $m(T)\le\partial_T\log k(x,T)\le M(T)$, put $K_\pm(T)=\exp\int_a^T (M\text{ or }m)$. Let $\tau_*$ uniquely solve

$$\frac{\int_{\tau_*}^b K_+}{\int_a^{\tau_*}K_+}=\frac{\int_a^{\tau_*}K_-}{\int_{\tau_*}^b K_-}=:R_*.$$

Then every such architecture has $D\le R_*$, and an appropriate two-segment device using $K_+,K_-$ attains equality when these laws are available. A complete proof and the original operating-interval equality characterization are given in Appendix A. The exponential example $R_*=\exp[a_0(b-a)/2]$ for $|\partial_T\log k|\le a_0$ is prior work as a two-material formula; the assertion here is universal optimality under that pointwise budget.


## 5. A smooth library for which four layers beat every bilayer

Normalize the temperature interval to $[0,1]$. This is an affine temperature coordinate, not a claim that a physical reservoir is at absolute zero. Multiplying both conductivities by a positive dimensional reference and reversing the affine normalization gives an ordinary positive-temperature model.

Define

$$p(T)=T(1-T)(T-1/2)^2,\qquad c=\frac{2000}{807},\qquad B(T)=T-cp(T),$$

$$k_0(T)=1,\qquad k_1(T)=B'(T)=\frac{8000T^3-12000T^2+5000T+307}{807}.\tag{5.1}$$

### Lemma 5.1 (positive smooth constitutive laws)

Throughout $[0,1]$, $k_1\ge307/807\gt 0$. Also, writing $d(T)=cp(T)$,

$$0\le d(T)\le\delta:=\frac{125}{3228}\lt 1,\quad d(1-T)=d(T),\quad B(0)=0,\ B(1/2)=1/2,\ B(1)=1.$$

**Proof.** Direct polynomial expansion gives

$$k_1(T)-\frac{307}{807}=\frac{1000}{807}T\left[8(T-3/4)^2+1/2\right]\ge0.$$

The product definition of $p$ proves nonnegativity and symmetry, while

$$p(T)=\frac1{64}-\left[(T-1/2)^2-1/8\right]^2\le\frac1{64}$$

proves the bound. In particular $B$ is strictly increasing. $\square$

### Proposition 5.2 (equal interface temperatures need not maximize diodicity)

Consider a bilayer with $k_0$ on the left and $k_1$ on the right. With forward and reverse interface temperatures $u,v$, its length ratio satisfies

$$\frac{\ell_0}{\ell_1}=\frac{1-u}{B(u)}=\frac{v}{1-B(v)}.\tag{5.2}$$

At $u=1/4$ and $v=4/5$, both length ratios equal $1076/317$, while $J_f/J_r=15/16$. Thus its diodicity is $16/15\gt 1$. If instead $u=v=t$, equation (5.2) reduces to $B(t)=1-t$. Its unique solution is $t=1/2$, and that device has diodicity one.

**Proof.** Integrate Fourier's law separately on each constant-material segment to obtain (5.2). Substituting the rational values verifies the three stated ratios. Strict monotonicity of $B(t)+t$ and its value one at $1/2$ prove uniqueness. The equal-interface current ratio is then $(1-t)/t=1$. $\square$

This compares the same material laws and reservoir temperatures while varying only the layer-length ratio. Reflection gives an orientation with $J_f/J_r=16/15$. The statement does not rely on an arbitrary designation of the higher-current orientation.

### Theorem 5.3 (all-bilayer upper bound)

Every bilayer built from this library, in either order and with arbitrary positive lengths and temperature-independent area, has

$$D\le\frac{1+\delta}{1-\delta}=\frac{3353}{3103}\lt 1.081.\tag{5.3}$$

The same bound covers single-material devices and zero-length limits. It is not asserted to be the sharp bilayer constant.

**Proof.** For constant area, orient the two distinct materials as in Proposition 5.2 and put $w=1-u$. Use $B(T)=T-d(T)$ and symmetry of $d$ in (5.2) to obtain

$$w[1-v+d(v)]=v[1-w-d(w)],\qquad v-w=wd(v)+vd(w)\ge0.$$

Consequently $J_f/J_r=w/v\le1$ and

$$D=\frac vw=\frac{1+d(v)}{1-d(w)}\le\frac{1+\delta}{1-\delta}.$$

Reflection handles the opposite order. Two copies of the same material give a separable law and $D=1$. For varying positive area, replace each length by its resistance-coordinate length $\int dx/A(x)$; the same segment identities hold. $\square$

### Theorem 5.4 (rational four-layer separation)

The four-layer order $(k_1,k_0,k_1,k_0)$ with lengths

$$\left(\frac{47243}{344320},\ \frac{13}{40},\ \frac{214511}{653670},\ \frac2{15}\right)\tag{5.4}$$

has

$$D\gt \frac{23}{20}=1.15\gt \frac{3353}{3103}.\tag{5.5}$$

All lengths can be divided by their sum $77286097/83669760$ to obtain total length one; the current ratio is unchanged.

**Proof.** Set reverse interface temperatures to

$$0,\quad 7/40,\quad1/2,\quad13/15,\quad1.$$

The four lengths are respectively $B(7/40)$, $1/2-7/40$, $B(13/15)-B(1/2)$, and $1-13/15$. Integrating the segment laws therefore constructs a reverse state with $J_r=1$.

For the forward shooting problem use trial current $q=23/20$. At the first interface, its temperature $u_1$ satisfies $B(u_1)=1-q\ell_1$. The exact identity

$$1-q\ell_1-B(7/8)=\frac{36711}{6886400}\gt 0$$

implies $u_1\gt 7/8$. The second segment has conductivity one, so

$$u_2=u_1-q\ell_2\gt 7/8-q(13/40)=401/800.$$

At the third interface, strict monotonicity of $B$ and

$$B(401/800)-q\ell_3-B(23/150)=\frac{24613820381}{2677432320000}\gt 0$$

give $u_3\gt 23/150$. The final segment drops the temperature by $q\ell_4=23/150$. Hence the trial endpoint remains strictly above zero. Strict decrease of the forward shooting endpoint with current shows the physical current is strictly greater than $23/20$. Since $J_r=1$, (5.5) follows. All intermediate trial temperatures stay inside $(0,1)$, so the auxiliary extension used for shooting introduces no physical assumption. $\square$

The strict gap in (5.5) is an exact rational result. It proves that searching only over bilayers can miss better designs even with two fixed smooth positive materials. It does not prove that three layers are insufficient, that four layers are always sufficient, or that (5.4) is globally optimal.

## 6. Computation, certificates, and practical interpretation

The reproducibility code separates exact rational arithmetic from numerical exploration. The exact script verifies the positivity identities, all-bilayer bound, rational unequal-interface example, layer integrals, and both strict positive gaps in Theorem 5.4. These finite checks support the displayed certificate; the universal quantifiers are justified by the written proofs.

Numerical integration of the scalar extremal equation for (5.1) gives $q_*\approx1.1654999$. The particular rational stack (5.4) gives approximately $1.1654775$, while a numerical one-interface optimization gives approximately $1.0804811$. These are exploratory diagnostics, not rigorous error-enclosed optimal-value certificates. Neither the rounded values nor numerical switching counts are used in any proof.

The selector for this example is determined by the sign of $k_1(s)-k_1(t)$. Direct factorization gives

$$k_1(s)-k_1(t)=\frac{1000}{807}(s-t)\bigl[8(s^2+st+t^2)-12(s+t)+5\bigr].$$

Thus the non-diagonal equality locus is $2(s-t)^2+6(s+t-1)^2=1$. Numerical trajectories cross it twice and cross the diagonal once. This observation motivates the four-layer certificate, but the number of optimal switches is not a theorem here.

The design consequence is precise: if all material logarithmic slopes are ordered between two library members, a two-segment design attains the global optimum. When that ordering fails, the scalar comparison method remains valid and the rational example shows that additional layers can provide a strict improvement. Changes in overall length, fixed area, or a material's conductivity scale affect the attainable heat-current magnitude and optimized fractions, but not the unconstrained best ratio. These claims do not optimize throughput, material cost, reliability, or interface losses.

## 7. Sharp constitutive bounds across network topology and spatial geometry

### 7.1. Main result and constitutive data

The constitutive bound of Appendix A does not depend on a device being a single chain. It extends to arbitrary passive Fourier networks and to multidimensional symmetric conductivity tensors. Moreover, an extremizer can be constructed on every reference geometry by solving one linear harmonic problem and assigning two materials according to one level of its potential.

Let \(m,M\in C([a,b])\), with \(m\le M\), and define

\[
K_+(T)=\exp\!\left(\int_a^T M(s)\,ds\right),\qquad
K_-(T)=\exp\!\left(\int_a^T m(s)\,ds\right).
\tag{7.1}
\]

For \(\tau\in(a,b)\), write

\[
L_\pm(\tau)=\int_a^\tau K_\pm(T)\,dT,\qquad
U_\pm(\tau)=\int_\tau^b K_\pm(T)\,dT.
\tag{7.2}
\]

There is a unique \(\tau_*\in(a,b)\) satisfying

\[
\frac{U_+(\tau_*)}{L_+(\tau_*)}
=\frac{L_-(\tau_*)}{U_-(\tau_*)}
=:R_*.
\tag{7.3}
\]

The existence, uniqueness and inequality \(R_*\ge1\) are recalled in Section 7.4. Quantities \(L_\pm,U_\pm\) without an argument below are evaluated at \(\tau_*\).

**Theorem 7.1 (sharp bound independent of topology and dimension).** Suppose every constituent of a finite connected two-terminal Fourier network satisfies

\[
m(T)\le\partial_T\log k_e(T)\le M(T)
\qquad (a\le T\le b).
\tag{7.4}
\]

Then its diodicity satisfies

\[
D\le R_*.
\tag{7.5}
\]

The same conclusion holds for every admissible pair of swapped-boundary weak steady states in the continuum model of Section 7.7 when its symmetric positive-definite conductivity tensor satisfies

\[
m(T)A(x,T)\preceq\partial_T A(x,T)\preceq M(T)A(x,T).
\tag{7.6}
\]

No commutation assumption on tensors at different temperatures is required. The constant is sharp already for a two-segment path. More strongly, every reference network admits an attaining material assignment if each rod crossing one specified harmonic level may be subdivided once, and every reference continuum geometry admits an attaining fixed two-material partition under the hypotheses of Theorem 7.7.

In particular, the uniform symmetric sensitivity constraint gives

\[
|\partial_T\log k_e|\le\alpha
\quad\Longrightarrow\quad
D\le \exp\!\left(\frac{\alpha(b-a)}2\right),
\qquad \alpha\ge0.
\tag{7.7}
\]

For tensors, the corresponding hypothesis is
\(-\alpha A\preceq\partial_T A\preceq\alpha A\).
The familiar two-material exponential value remains a valid sharp bound after adding passive branches, cycles or bridge connections, and after changing the spatial geometry. Consequently any device in these model classes attaining diodicity \(D\) requires

\[
\alpha\ge\frac{2\log D}{b-a}.
\tag{7.8}
\]

The proofs use the classical Kirchhoff transformation and the linear Dirichlet variational principle, including Rayleigh monotonicity. The common normalization of the two operating states and the simultaneous attaining material assignment are established below. Theorem 7.1 concerns a shared constitutive sensitivity envelope; it does not assert that the scalar optimum \(q_*\) of Section 2 remains the exact unrestricted-network optimum for every nonordered finite material library.

### 7.2. Finite networks and their stationary states

Let \(G=(V,E)\) be a finite connected undirected graph, allowing parallel edges, with distinct terminals \(s,t\). Each edge \(e=\{i,j\}\) is a homogeneous rod of length \(\ell_e\gt 0\) and positive \(C^1\) conductivity \(k_e:[a,b]\to(0,\infty)\). A fixed cross-section can be absorbed in its axial conductivity. Define

\[
\Phi_e(T)=\int_a^T k_e(\theta)\,d\theta.
\tag{7.9}
\]

Its heat flow from vertex \(i\) to vertex \(j\) is

\[
I_{e,i\to j}(T)=
\frac{\Phi_e(T_i)-\Phi_e(T_j)}{\ell_e}.
\tag{7.10}
\]

At every internal vertex the sum of outward flows is zero. Forward operation prescribes \(T_s=b,T_t=a\), and reverse operation prescribes \(T_s=a,T_t=b\). Their positive hot-terminal currents are \(J_f,J_r\), respectively. The graph, lengths, constitutive laws and material assignment are fixed in both operations. A finitely segmented rod is represented by inserting degree-two vertices with perfect thermal contact.

**Lemma 7.2 (existence, uniqueness and positive current).** Each orientation has exactly one stationary temperature vector in \([a,b]^V\), and its terminal current is positive.

**Proof.** For each internal vertex \(i\), let

\[
f_i(T)=\sum_{e\ni i}\frac{\Phi_e(T)}{\ell_e}.
\]

This is strictly increasing. With terminal temperatures fixed, the map on the internal temperature cube whose \(i\)-th coordinate is

\[
\mathcal T_i(T)=f_i^{-1}\!\left(
\sum_{e=\{i,j\}}\frac{\Phi_e(T_j)}{\ell_e}\right)
\tag{7.11}
\]

is continuous and takes values in \([a,b]\). Indeed, its inverse argument lies between \(f_i(a)\) and \(f_i(b)\). A Brouwer fixed point gives the Kirchhoff equations. If there are no internal vertices, existence is immediate.

For uniqueness, let \(U,V\) be two solutions with the same boundary data and put \(d_i=U_i-V_i\). For each edge incident to vertex \(i\), define

\[
a_{e,i}=\frac1{\ell_e}\int_0^1
k_e\bigl(V_i+\theta(U_i-V_i)\bigr)\,d\theta\gt 0.
\tag{7.12}
\]

Subtracting the two balance equations gives \(Bd=0\) on the internal vertices, where

\[
B_{ii}=\sum_{e\ni i}a_{e,i},\qquad
B_{ji}=-\sum_{e=\{i,j\}}a_{e,i}\quad(i\ne j).
\tag{7.13}
\]

The matrix is generally not symmetric. Its transpose has the weighted Dirichlet-Laplacian form

\[
(B^{\mathsf T}z)_i=
\sum_{\substack{e=\{i,j\}\\j\text{ internal}}}
a_{e,i}(z_i-z_j)
+\sum_{\substack{e=\{i,j\}\\j\in\{s,t\}}}a_{e,i}z_i.
\tag{7.14}
\]

If a vector in its kernel has a positive maximum, equality in the corresponding row forces every adjacent internal value to equal that maximum and excludes a terminal neighbor. Propagation along a path to a terminal is a contradiction. Applying the same argument to the negative of the vector excludes a negative minimum. Thus \(B^{\mathsf T}\), and hence \(B\), is nonsingular; therefore \(U=V\).

Finally, for any stationary state define its positive secant conductances

\[
g_e=\frac{\Phi_e(T_i)-\Phi_e(T_j)}{\ell_e(T_i-T_j)}
\quad(T_i\ne T_j),
\tag{7.15}
\]

and use \(g_e=k_e(T_i)/\ell_e\) when the temperatures agree. The same vector solves a linear network with conductances \(g_e\gt 0\). Since \(s\) and \(t\) are connected, its effective conductance \(C(g)\) is positive, giving \(J=(b-a)C(g)\gt 0\). Internal vertices in a passive branch attached only through one terminal may equal that terminal's temperature; strict interior temperatures are not required. \(\square\)

### 7.3. Shared scalar envelopes and a linear comparison

For a positive edge-conductance vector \(c\), denote its unit-potential effective conductance by

\[
C(c)=\min_{H_s=1,\ H_t=0}
\sum_{e=\{i,j\}}c_e(H_i-H_j)^2.
\tag{7.16}
\]

Each unordered edge appears once. The minimizer is the unique linear harmonic potential. Formula (7.16) immediately implies \(C(d)\le C(c)\) when \(d_e\le c_e\) for every edge.

**Lemma 7.3 (shared-envelope current bounds).** Suppose positive continuous functions \(h_-,h_+\) and positive constants \(c_e\) satisfy

\[
c_eh_-(T)\le \frac{k_e(T)}{\ell_e}\le c_eh_+(T)
\quad(e\in E,\ T\in[a,b]).
\tag{7.17}
\]

Set \(I_\pm=\int_a^b h_\pm(T)\,dT\). Each orientation then satisfies

\[
C(c)I_-\le J\le C(c)I_+,
\tag{7.18}
\]

and consequently \(D\le I_+/I_-\).

**Proof.** Let \(U\) be an actual stationary temperature vector and define
\(P_+(T)=\int_a^T h_+(\theta)\,d\theta\). If \(U_i\ne U_j\), put

\[
d_e^+=
\frac{\Phi_e(U_i)-\Phi_e(U_j)}
{\ell_e\bigl(P_+(U_i)-P_+(U_j)\bigr)};
\tag{7.19}
\]

when the temperatures agree, put
\(d_e^+=k_e(U_i)/(\ell_eh_+(U_i))\).
Integration of (7.17) gives \(0\lt d_e^+\le c_e\). The transformed vector \(Z_i=P_+(U_i)\) solves exactly the linear Kirchhoff equations with conductances \(d^+\), because its edge flow \(d_e^+(Z_i-Z_j)\) equals the original flow (7.10). Its terminal gap is \(I_+\), so

\[
J=I_+C(d^+)\le I_+C(c).
\tag{7.20}
\]

The same construction with \(P_-(T)=\int_a^T h_-\) gives \(d_e^-\ge c_e\) and
\(J=I_-C(d^-)\ge I_-C(c)\). Both constructions are valid in either orientation, and the constants \(c_e,I_\pm\) are common to the two states. Dividing their bounds proves the diodicity assertion. \(\square\)

This argument uses Rayleigh monotonicity only after transformation and freezing at an actual state. It does not assume a general comparison theorem for two nonlinear thermal networks whose conductivities depend differently on their operating temperatures.

### 7.4. Proof of the sharp constitutive bound

The left ratio in (7.3) decreases continuously and strictly from infinity to zero, while the right ratio increases strictly from zero to infinity. This proves existence and uniqueness of \(\tau_*\). To see \(R_*\ge1\), note that \(K_+/K_-\) is nondecreasing. Hence, for every \(\tau\in(a,b)\),

\[
U_+(\tau)L_-(\tau)-L_+(\tau)U_-(\tau)
=\int_\tau^b\!\int_a^\tau
\bigl(K_+(r)K_-(s)-K_+(s)K_-(r)\bigr)\,ds\,dr
\ge0.
\tag{7.21}
\]

At \(\tau_*\), this says \(R_*^2\ge1\). If \(M-m\) is positive somewhere, continuity gives strict inequality on a positive-measure set of pairs \((s,r)\), so \(R_*\gt 1\).

At \(\tau=\tau_*\), define the shared positive continuous envelopes

\[
h_+(T)=
\begin{cases}
K_-(T)/K_-(\tau),&a\le T\le\tau,\\
K_+(T)/K_+(\tau),&\tau\le T\le b,
\end{cases}
\qquad
h_-(T)=
\begin{cases}
K_+(T)/K_+(\tau),&a\le T\le\tau,\\
K_-(T)/K_-(\tau),&\tau\le T\le b.
\end{cases}
\tag{7.22}
\]

Integrating (7.4) from \(\tau\) to \(T\), with inequalities reversed when \(T\lt \tau\), gives

\[
h_-(T)\le\frac{k_e(T)}{k_e(\tau)}\le h_+(T).
\tag{7.23}
\]

Take \(c_e=k_e(\tau)/\ell_e\) in Lemma 7.3. The two integrals are

\[
I_+=\frac{L_-}{K_-(\tau)}+\frac{U_+}{K_+(\tau)},\qquad
I_-=\frac{L_+}{K_+(\tau)}+\frac{U_-}{K_-(\tau)}.
\tag{7.24}
\]

Because \(L_-=R_*U_-\) and \(U_+=R_*L_+\), they satisfy \(I_+=R_*I_-\). Formula (7.18) proves the network bound in Theorem 7.1.

For sharpness, take a two-edge path with laws \(K_+,K_-\) and edge lengths proportional to \(L_+,U_-\). In reverse operation both edge integrals divided by their lengths give the same current, with interface temperature \(\tau_*\). In forward operation the corresponding integrals are \(U_+=R_*L_+\) and \(L_-=R_*U_-\), so the interface temperature is again \(\tau_*\), and the current is multiplied by \(R_*\). Positive multipliers on the two laws are absorbed into their respective lengths. This is one fixed passive device realizing both states.

For \(m=-\alpha,M=\alpha\), symmetry gives \(\tau_*=(a+b)/2\), and direct integration gives \(R_*=e^{\alpha(b-a)/2}\) when \(\alpha\gt 0\). For \(\alpha=0\), all laws are temperature-independent and \(R_*=1\). This proves (7.7). The continuum assertion and its stronger fixed-geometry sharpness are proved in Section 7.7.

### 7.5. Equality on a fixed graph of homogeneous rods

Continue to use (7.22), and let \(H\) be the unit harmonic potential for
\(c_e=k_e(\tau_*)/\ell_e\). An edge is called active when \(H_i\ne H_j\).

**Proposition 7.4 (complete network equality criterion).** For the chosen forward orientation, \(J_f/J_r=R_*\) if and only if the forward and reverse temperature vectors \(U,V\) satisfy both conditions below:

1. On every active edge, throughout the closed temperature interval between \(U_i\) and \(U_j\),
   \[
   \frac{k_e(T)}{k_e(\tau_*)}=h_+(T),
   \qquad
   P_+(U_i)=I_+H_i.
   \tag{7.25}
   \]
2. On every active edge, throughout the closed temperature interval between \(V_i\) and \(V_j\),
   \[
   \frac{k_e(T)}{k_e(\tau_*)}=h_-(T),
   \qquad
   P_-(V_i)=I_-(1-H_i).
   \tag{7.26}
   \]

The potential identities in (7.25)–(7.26) hold at all vertices. Equivalently, it is enough to require the stated material identities on all active traversed intervals; they imply these potential identities. Inactive edges carry no heat in either extremizing state and are unrestricted within the original envelope.

**Proof.** Suppose first that \(d\le c\) and \(C(d)=C(c)\). Evaluating both Dirichlet energies at the \(c\)-harmonic potential gives

\[
C(d)\le\sum_e d_e(H_i-H_j)^2
\le\sum_e c_e(H_i-H_j)^2=C(c).
\tag{7.27}
\]

Both inequalities are equalities, so \(H\) is also \(d\)-harmonic and
\((c_e-d_e)(H_i-H_j)^2=0\) on every edge. Thus \(d_e=c_e\) on active edges. Conversely, changing conductances only on zero-drop edges leaves both the Kirchhoff equations of \(H\) and its energy unchanged.

When \(d\ge c\), evaluate first at the \(d\)-harmonic potential. Equality \(C(d)=C(c)\) forces that potential to minimize the \(c\)-energy and forces the same edgewise zero-deficit condition. Uniqueness identifies it with \(H\), giving the same criterion.

Apply these facts to the transformed conductances \(d^+,d^-\) in Lemma 7.3. Equality \(d_e^+=c_e\) on an active edge is equality in the integral of the continuous nonnegative deficit \(c_eh_+-k_e/\ell_e\), hence equality at every temperature in its nondegenerate traversed interval. The lower-envelope argument is identical. The normalized transformed potentials are then \(H\) and \(1-H\), respectively.

Finally, (7.18) gives
\(J_f\le I_+C(c)\) and \(J_r\ge I_-C(c)\).
Since \(I_+/I_-=R_*\), their ratio equals \(R_*\) exactly when both individual bounds are equalities. This proves the criterion. \(\square\)

The critical harmonic level is

\[
\theta_0=\frac{P_+(\tau_*)}{I_+}
=1-\frac{P_-(\tau_*)}{I_-}.
\tag{7.28}
\]

If \(m(\tau_*)\lt M(\tau_*)\), the two one-sided logarithmic derivatives of \(h_+\) at \(\tau_*\) differ. A \(C^1\) homogeneous material therefore cannot equal \(h_+\) on a temperature interval straddling \(\tau_*\). Proposition 7.4 implies that an active edge of an exactly extremizing homogeneous-edge graph cannot cross \(H=\theta_0\). Each active terminal-to-terminal path must meet this level at a vertex, or the crossed rod must be subdivided there. This is an exact-attainment obstruction. It does not give a uniform gap for a family of graphs whose conductances are allowed to degenerate without lower bounds.

### 7.6. A single potential-level partition attains the bound on any reference network

Fix an arbitrary connected reference network with positive conductances \(c_e\). Regard its edges as rods of lengths \(\ell_e\) and temperature-independent axial factors \(a_e=c_e\ell_e\). Extend its unit harmonic potential \(H\) linearly along each rod. Choose two scalar material laws

\[
k_+(T)=A_+K_+(T),\qquad
k_-(T)=A_-K_-(T),\qquad A_+,A_-\gt 0.
\tag{7.29}
\]

Their values at \(\tau_*\) need not agree. Define the two piecewise scalar functions

\[
h_f(T)=
\begin{cases}
k_-(T),&T\lt \tau_*,\\
k_+(T),&T\gt \tau_*,
\end{cases}
\qquad
h_r(T)=
\begin{cases}
k_+(T),&T\lt \tau_*,\\
k_-(T),&T\gt \tau_*.
\end{cases}
\tag{7.30}
\]

The values assigned at \(\tau_*\) do not affect the integrals. Let

\[
P_f(T)=\int_a^T h_f,\quad
P_r(T)=\int_a^T h_r,\quad
I_f=P_f(b),\quad I_r=P_r(b).
\tag{7.31}
\]

Both primitives are strictly increasing and bi-Lipschitz. Formula (7.3) gives

\[
I_f=A_-L_-+A_+U_+
=R_*(A_+L_++A_-U_-)=R_*I_r.
\tag{7.32}
\]

Set

\[
\theta=
\frac{A_-U_-}{A_+L_++A_-U_-}.
\tag{7.33}
\]

Then

\[
\frac{P_f(\tau_*)}{I_f}=\theta,
\qquad
\frac{P_r(\tau_*)}{I_r}=1-\theta.
\tag{7.34}
\]

**Theorem 7.5 (attaining design on every reference graph).** Assign the fixed conductivity \(a_ek_+(T)\) where \(H\gt \theta\), and \(a_ek_-(T)\) where \(H\lt \theta\). On any rod identically at \(H=\theta\), choose either law; both constructed states are constant there and its heat flow is zero. Each crossed rod requires at most one inserted interface vertex. The resulting passive device attains \(D=R_*\), with

\[
U=P_f^{-1}(I_fH),\qquad
V=P_r^{-1}\bigl(I_r(1-H)\bigr),
\tag{7.35}
\]

and

\[
J_f=I_fC(c),\qquad J_r=I_rC(c).
\tag{7.36}
\]

**Proof.** The profiles in (7.35) have the required swapped terminal values. At \(H=\theta\), both equal \(\tau_*\), so every inserted interface has perfect temperature continuity in both operations. On \(H\gt \theta\), one has \(U\gt \tau_*\) and \(V\lt \tau_*\). Hence the assigned law \(k_+\) equals \(h_f(U)\) and \(h_r(V)\). On \(H\lt \theta\), the analogous identities hold with \(k_-\).

On each material segment, differentiating the two primitive identities gives forward flux equal to \(I_f\) times the reference unit flux, and reverse flux equal to \(-I_r\) times that flux. Thus Kirchhoff balance holds at every original vertex. Along a split rod the reference flux is unchanged across its new degree-two vertex, so balance also holds there. Formulas (7.36) follow, and (7.32) gives \(J_f/J_r=R_*\). \(\square\)

The construction fixes a spatial assignment before either operation is applied. The material is not switched in response to the operating temperature. A level partition may have several connected components; the theorem does not claim that its interface is geometrically connected. The only reference computation is linear, even though the realized thermal device has nonlinear constitutive laws.

### 7.7. Symmetric tensors, weak solutions and exact fixed-domain designs

Let \(\Omega\) be a bounded connected Lipschitz domain with disjoint terminal boundary sets \(\Gamma_s,\Gamma_t\) of positive surface measure, with traces understood in the Sobolev sense. Assume the unit Dirichlet class

\[
\mathcal V_{1,0}=
\{w\in H^1(\Omega):w|_{\Gamma_s}=1,\ w|_{\Gamma_t}=0\}
\tag{7.37}
\]

is nonempty, and that its homogeneous counterpart satisfies the Poincaré inequality. Two separated relatively open terminal patches of positive surface measure are a sufficient standard setting. The remaining boundary is thermally insulated. These hypotheses exclude incompatible prescribed boundary jumps of infinite energy.

Let \(A(x,T)\) be measurable in \(x\), symmetric, uniformly bounded and uniformly elliptic for \(T\in[a,b]\), and continuously differentiable in \(T\). A forward weak steady state is a function \(U\in H^1(\Omega)\), taking values in \([a,b]\), with terminal traces \(b,a\), such that

\[
\int_\Omega\nabla\varphi^{\mathsf T}
A(x,U)\nabla U\,dx=0
\tag{7.38}
\]

for every \(\varphi\) with zero terminal traces. The natural boundary condition on the rest of the boundary is zero normal heat flux. Reverse states \(V\) have terminal traces \(a,b\) and satisfy the analogous identity. The comparison theorem below is asserted for each such pair; it does not require or assert uniqueness of general nonlinear tensor steady states.

For any admissible \(\psi\in\mathcal V_{1,0}\), define

\[
J_f=\int_\Omega\nabla\psi^{\mathsf T}A(x,U)\nabla U\,dx,
\qquad
J_r=-\int_\Omega\nabla\psi^{\mathsf T}A(x,V)\nabla V\,dx.
\tag{7.39}
\]

The weak equations make these definitions independent of \(\psi\). They are the positive heat currents supplied at the respective hot terminals. For a symmetric uniformly elliptic coefficient field \(B\), define

\[
C(B)=\min_{w\in\mathcal V_{1,0}}
\int_\Omega\nabla w^{\mathsf T}B\nabla w\,dx.
\tag{7.40}
\]

The stated boundary assumptions and ellipticity give a unique minimizer and \(C(B)\gt 0\).

**Theorem 7.6 (tensor weak-state bound).** If (7.6) holds for almost every \(x\) and every \(T\in[a,b]\), every forward and reverse weak-state pair defined above satisfies \(D\le R_*\).

**Proof.** For fixed \(x\) and a nonzero vector \(z\), the positive scalar function
\(f_z(T)=z^{\mathsf T}A(x,T)z\) satisfies
\(m(T)f_z(T)\le f_z'(T)\le M(T)f_z(T)\).
Integrating and using (7.22) proves the Loewner sandwich

\[
h_-(T)A(x,\tau_*)\preceq A(x,T)
\preceq h_+(T)A(x,\tau_*).
\tag{7.41}
\]

This scalar-quadratic-form argument does not use matrix commutation.

For the actual forward state \(U\), let \(Z=P_+(U)\). The Sobolev chain rule gives
\(\nabla Z=h_+(U)\nabla U\).
Consequently \(Z\) solves the linear elliptic problem with frozen coefficient

\[
B_+(x)=\frac{A(x,U(x))}{h_+(U(x))}
\preceq A(x,\tau_*).
\tag{7.42}
\]

Its terminal values are \(I_+,0\), so \(Z/I_+\) is the minimizer in (7.40) for \(B_+\). Taking it as the unit test potential in (7.39) gives

\[
J_f=I_+C(B_+)\le I_+C\bigl(A(\cdot,\tau_*)\bigr).
\tag{7.43}
\]

The inequality follows directly from (7.40). The lower transformation \(P_-(U)\) gives the frozen coefficient
\(B_-=A(x,U)/h_-(U)\succeq A(x,\tau_*)\), hence

\[
J_f\ge I_-C\bigl(A(\cdot,\tau_*)\bigr).
\tag{7.44}
\]

The same argument for \(V\), with terminal roles reversed, bounds \(J_r\) by these identical constants. Dividing and using \(I_+/I_-=R_*\) proves the result. \(\square\)

The upper bound is attainable on every reference domain, not only on a thin-rod approximation.

**Theorem 7.7 (exact attaining partition on every reference domain).** Let \(A_0(x)\) be any fixed symmetric uniformly elliptic tensor field on the preceding domain. Let \(H\) minimize (7.40) for \(A_0\), with terminal values \(1,0\), and use the two scalar laws (7.29) and threshold (7.33). Set

\[
A_*(x,T)=
\begin{cases}
A_0(x)k_+(T),&H(x)\gt \theta,\\
A_0(x)k_-(T),&H(x)\lt \theta.
\end{cases}
\tag{7.45}
\]

Choose either law on \(\{H=\theta\}\). Then the same fixed tensor field \(A_*\) has the two weak steady states (7.35), with

\[
J_f=I_fC(A_0),\qquad
J_r=I_rC(A_0),\qquad D=R_*.
\tag{7.46}
\]

**Proof.** The linear weak maximum principle gives \(0\le H\le1\). The inverses of \(P_f,P_r\) are bi-Lipschitz, so the functions (7.35) belong to \(H^1(\Omega)\), have the required traces, and lie in \([a,b]\). They both equal \(\tau_*\) on \(\{H=\theta\}\).

On \(\{H\gt \theta\}\), the inequalities \(U\gt \tau_*\), \(V\lt \tau_*\) imply
\(A_*(x,U)=A_0h_f(U)\) and
\(A_*(x,V)=A_0h_r(V)\). The same identities hold on \(\{H\lt \theta\}\) with the other material. The chain rule therefore yields, almost everywhere off the level set,

\[
A_*(x,U)\nabla U=I_fA_0\nabla H,
\qquad
A_*(x,V)\nabla V=-I_rA_0\nabla H.
\tag{7.47}
\]

A Sobolev function has zero weak gradient almost everywhere on a level set. Thus \(\nabla H=0\) almost everywhere on \(\{H=\theta\}\), and both identities remain valid there regardless of the chosen material. This also handles a positive-measure level set and the possible jump of \(h_f,h_r\) at \(\tau_*\) when the two materials have different conductivity values at that temperature.

Equation (7.47) proves the two weak balance equations and the insulating boundary condition, since \(H\) is \(A_0\)-harmonic. It gives the currents in (7.46), and (7.32) gives their ratio. Each spatially assigned material has logarithmic derivative equal to \(M\) or \(m\), so \(A_*\) satisfies (7.6). \(\square\)

For a constant isotropic \(A_0\), this is a two-material scalar design in an arbitrary admissible domain. For a varying or anisotropic \(A_0\), it is a two-response design on a fixed background tensor field. Neither case uses an active material change between the two operations.

The tensor hypothesis includes genuinely noncommuting temperature responses. For example, in two dimensions let

\[
A(T)=Q(\omega T)
\begin{pmatrix}\rho&0\\0&1\end{pmatrix}
Q(\omega T)^{\mathsf T},\qquad \rho\gt 0,
\tag{7.48}
\]

where \(Q\) is the planar rotation matrix. In its rotating frame, congruence of \(\partial_TA\) by \(\operatorname{diag}(\rho^{-1/2},1)\) gives a matrix with zero diagonal and off-diagonal entry \(\omega(\rho-1)/\sqrt\rho\). Its eigenvalues are

\[
\pm\frac{|\omega|\,|\rho-1|}{\sqrt\rho}.
\tag{7.49}
\]

Thus (7.7) applies with
\(\alpha=|\omega|\,|\rho-1|/\sqrt\rho\), although \(A\) and \(\partial_TA\) do not commute when \(\rho\ne1\) and \(\omega\ne0\). This verifies the scope of the hypothesis; it does not assert that one spatially uniform rotating material rectifies in every geometry.

### 7.8. An exact bridge-network certificate and the scope of the result

Consider the four-vertex reference graph with terminals \(s=0,t=1\), edges

\[
(0,2),\ (2,1),\ (0,3),\ (3,1),\ (2,3),
\tag{7.50}
\]

and corresponding conductances \((1,4,3,1,5)\). This is a Wheatstone bridge. The internal harmonic equations are

\[
10H_2-5H_3=1,\qquad -5H_2+9H_3=3,
\]

so

\[
H=(1,0,24/65,35/65),\qquad C(c)=131/65.
\tag{7.51}
\]

Take the normalized temperature interval \([0,1]\), put \(\alpha=2\log2\), and use

\[
k_+(T)=e^{\alpha(T-1/2)},\qquad
k_-(T)=e^{-\alpha(T-1/2)}.
\tag{7.52}
\]

Then \(\tau_*=\theta=1/2\), \(R_*=2\), \(I_f=2/\alpha\), and \(I_r=1/\alpha\). The three rods crossing \(H=1/2\) are subdivided at these fractions of their original lengths, measured from the first listed endpoint:

| Oriented reference rod | Fraction at the interface |
| --- | ---: |
| \(0\to2\) | \(65/82\) |
| \(3\to1\) | \(1/14\) |
| \(2\to3\) | \(17/22\) |

Assign \(k_+\) on the higher-potential portions and \(k_-\) on the lower-potential portions. To verify the resulting currents exactly, use the material primitives

\[
\Psi_+(T)=\frac{e^{\alpha(T-1/2)}}\alpha,
\qquad
\Psi_-(T)=-\frac{e^{-\alpha(T-1/2)}}\alpha.
\tag{7.53}
\]

For the profiles (7.35), on the \(k_+\) phase one has

\[
\alpha\Psi_+(U)=2H,
\qquad \alpha\Psi_+(V)=\frac32-H;
\tag{7.54}
\]

on the \(k_-\) phase,

\[
\alpha\Psi_-(U)=2H-2,
\qquad \alpha\Psi_-(V)=-\frac12-H.
\tag{7.55}
\]

Thus on every material segment, the forward primitive increment is \((2/\alpha)\Delta H\), and the reverse increment is \(-(1/\alpha)\Delta H\). All original and inserted node balances reduce to rational identities. The exact terminal currents are

\[
J_f=\frac{262}{65\alpha},\qquad
J_r=\frac{131}{65\alpha},\qquad D=2.
\tag{7.56}
\]

The accompanying rational certificate verifies 53 assertions concerning the reference harmonic equations, subdivision fractions, segment currents and every internal node balance. It uses no numerical root-finding. This certifies the displayed finite example; the universal graph and continuum results follow from the preceding proofs.

The extension has explicit limits. It concerns steady local Fourier transport, a fixed reciprocal symmetric conductivity field, perfect interfaces, and fixed reservoir boundary data. Nonlocal transport, radiative exchange, convection, active forcing, hysteresis, and antisymmetric transport tensors are outside the theorem. The exact fixed-graph construction permits subdivisions of crossed rods; a graph with indivisible homogeneous edges need not attain the bound. In the continuum, the comparison applies to every admissible weak-state pair, while the construction explicitly supplies one such pair on each reference geometry. General nonlinear tensor uniqueness is not needed. Finally, a common sensitivity envelope gives a topology-independent sharp bound, whereas exact optimization over an arbitrary nonordered finite material library remains the distinct problem defined in Section 2.

## 8. Exact material inventories: one ordering optimizes both currents

The free-design theorem in Section 2 permits each material amount to change. We now fix those amounts. The two feasible sets should not be conflated: the conductivity-scale invariance of the unconstrained optimum does not imply invariance at fixed material inventories.

### Theorem 8.1 (simultaneous directional-current rearrangement)

Fix positive $C^1$ laws $k_1,\ldots,k_n$ on $[a,b]$, a common constant cross section, and prescribed lengths $\ell_i\ge0$ with $\sum_i\ell_i=L\gt 0$. Suppose

$$\partial_T\log k_1(T)\ge\cdots\ge\partial_T\log k_n(T)
\quad (a\le T\le b).\tag{8.1}$$

Let $S$ place material $1$, then $2$, through $n$ from left to right, with these lengths, omitting zero-length blocks. For every measurable pure-material architecture $A$ with the same individual material lengths,

$$J_f(A)\le J_f(S),\qquad J_r(A)\ge J_r(S),\qquad
D(A)\le R(S).\tag{8.2}$$

Forward operation is hot on the left. Thus the same fixed architecture maximizes forward heat throughput and diodicity while minimizing reverse leakage. These assertions include arbitrary fragmentation of each prescribed material amount, not only permutations of $n$ preformed blocks.

The proof uses an adjacent-interchange argument for scalar autonomous flows. The interchange and approximation tools are classical; the statement concerns their simultaneous consequence for the two actual Fourier operating states.

### Lemma 8.2 (adjacent cooling-flow interchange)

Clamp every conductivity outside $[a,b]$ and let $\Phi_i^s$ denote the cooling flow $T'=-J/k_i(T)$ over length $s$, for a fixed trial current $J\ge0$. If $k_i/k_j$ is nondecreasing, then for all $s,t\ge0$ and initial temperatures $y$,

$$\Phi_j^t(\Phi_i^s(y))\ge\Phi_i^s(\Phi_j^t(y)).\tag{8.3}$$

**Proof.** For $J=0$ this is equality. Otherwise use the increasing global coordinate $z=P_i(T)=\int_a^T k_i(\theta)\,d\theta$. In this coordinate the $i$-flow translates by $-Js$. The $j$-flow $\Psi_t$ solves

$$z'=-J h(z),\qquad
h(z)=\frac{k_i(P_i^{-1}(z))}{k_j(P_i^{-1}(z))}.$$

The function $h$ is positive, bounded and nondecreasing; clamping preserves the ratio order. Implicit differentiation of the autonomous flow integral gives

$$\Psi_t'(z)=\frac{h(\Psi_t(z))}{h(z)}\le1,$$

because $\Psi_t(z)\le z$. Hence
$\Psi_t(z-Js)\ge\Psi_t(z)-Js$. Applying $P_i^{-1}$ proves (8.3). All maps used are increasing, so composing with any common prefix or suffix preserves the inequality. $\square$

**Proof of Theorem 8.1 for finite stacks.** Exchange each inverted pair of neighboring material blocks. Lemma 8.2 increases the forward shooting endpoint at every trial current, without changing any material length. Finitely many exchanges produce $S$; adjacent copies of a material can be merged. Writing $E_A(J)$ for the forward endpoint,

$$E_S(J)\ge E_A(J)\quad\text{for every }J\ge0.$$

Each endpoint is continuous and strictly decreasing in $J$, with one physical root at $a$. At the root for $A$, $E_S(J_f(A))\ge a$; therefore $J_f(S)\ge J_f(A)$.

Reverse operation equals forward cooling on the reflected stack. The reflection of $S$ is in the opposite material order. Reversing the adjacent exchanges shows that this order minimizes each shooting endpoint over the same inventories. Consequently $J_r(S)\le J_r(A)$. Apply the forward ratio inequality also to the reflection of $A$, whose inventories are unchanged. Both $R(A)$ and $R(A)^{-1}$ are at most $R(S)$, proving the diodicity assertion and $R(S)\ge1$.

**Extension to measurable architectures.** Approximate a finite-valued measurable selection in measure by selections constant on finitely many intervals. Their material-length vectors approach $(\ell_1,\ldots,\ell_n)$. Correct each approximant by cutting subinterval pieces from surplus materials and relabeling them as deficit materials. The total relabeled length equals one half of the $\ell^1$ inventory discrepancy and tends to zero. The corrected approximants are finite stacks with the exact inventories and still converge in measure to $A$.

Uniform positivity and temperature Lipschitz continuity imply convergence of the reciprocal conductivity fields in the integral over $x$ of the temperature-supremum norm. Gronwall's inequality gives uniform convergence of forward and reverse shooting endpoints on the common compact physical current interval $[m(b-a)/L,M(b-a)/L]$. Strict endpoint monotonicity then gives convergence of both physical roots. Every corrected approximant has the same sorted comparison stack $S$, so (8.2) passes to the limit. $\square$

For power-law conductivities $k_i(T)=c_iT^{p_i}$ on a strictly positive absolute-temperature interval, (8.1) sorts by decreasing $p_i$. For exponential laws $k_i(T)=c_i e^{a_iT}$ it sorts by decreasing $a_i$. Positive scales $c_i$ and inventories affect the optimal currents, but not this ordering. These are mathematical constitutive classes; no fit to measured materials is asserted.

The ordering theorem is not asserted for a nonordered library; Section 5 already supplies a counterexample to unrestricted two-layer optimality. Nor is a complete uniqueness classification asserted: proportional laws can make several arrangements equivalent. For variable positive area, the proof applies to fixed resistance-coordinate inventories $\int\mathbf 1_{j=i}\,dx/A(x)$, not automatically to fixed physical volumes.

## 9. Fabrication complexity and singular contact-resistance limits

The preceding global optimum permits arbitrary material arrangements and perfect interfaces. We now quantify the layer count needed to exploit that optimum and show that even direction-independent constant contact resistances can change the limiting answer. Throughout this section the reservoir temperature interval and total bulk length are normalized to \([0,1]\), and the cross-sectional area is one unless stated otherwise. Affine temperature normalization is a change of units, not a zero-absolute-temperature assumption. All material laws are positive and single-valued; no hysteresis or active modulation is introduced.

### 9.1. A quantitative finite-layer construction

For a finite positive \(C^1\) material library, define

\[
\beta=\max_j\sup_{T\in[0,1]}\left|\frac{d}{dT}\log k_j(T)\right|,
\qquad
\chi=\max_j\frac{\max_{T\in[0,1]}k_j(T)}{\min_{T\in[0,1]}k_j(T)}.
\tag{9.1}
\]

Both quantities are unchanged by multiplying each material law by an arbitrary positive constant. Let \(q_*\) be the global no-contact optimum from Theorem 2.2, and let \(D_m\) be the supremum of diodicity over no-contact stacks with at most \(m\) layers and unrestricted positive layer lengths.

**Theorem 9.1 (sensitivity-controlled layer count).** For every integer \(m\ge1\),

\[
\max\left\{1,q_*\exp\left[-\frac{2\beta(1+\chi^2)}m\right]\right\}
\le D_m\le q_*.
\tag{9.2}
\]

**Proof.** Clamp the temperature arguments of every material to \([0,1]\). This preserves positivity and the logarithmic Lipschitz constant \(\beta\). All individual ratios and their maximum \(r(s,t)\) lie in \([\chi^{-1},\chi]\); the shooting argument also gives \(q_*\le\chi\).

Put

\[
\delta=\frac{2\beta(1+\chi^2)}m,\qquad q=q_*e^{-\delta},\qquad t_l=l/m.
\]

Starting from \(U(0)=1\), construct a trajectory sequentially. At each \(t_l\), choose a material \(i_l\) maximizing \(k_j(U(t_l))/k_j(t_l)\), and keep this choice fixed until \(t_{l+1}\). On that interval evolve

\[
U'=-q\frac{k_{i_l}(t)}{k_{i_l}(U)}.
\tag{9.3}
\]

The clamped positive Lipschitz fields give a unique trajectory. Because \(q\le q_*\le\chi\), its speed satisfies \(|U'|\le q\chi\le\chi^2\). Within a grid interval, each function \(\log k_j(U(t))-\log k_j(t)\) changes from its value at \(t_l\) by at most \(\beta(1+\chi^2)/m\). The same bound holds for the maximum of these functions. At the initial point the selected material realizes that maximum; therefore

\[
\frac{k_{i_l}(U(t))}{k_{i_l}(t)}\ge e^{-\delta}r(U(t),t).
\]

Consequently

\[
U'\ge-\frac{qe^\delta}{r(U,t)}=-\frac{q_*}{r(U,t)}.
\]

Scalar comparison yields \(U(t)\ge w_{q_*}(t)\ge0\); the derivative in (9.3) is negative, so also \(U\le1\). Thus the constructed trajectory is physical, although the clamp made its initial construction unconditional.

Now freeze the piecewise-constant selector \(i(t)=i_l\). For this fixed function consider the separate shooting problem

\[
U_p'=-p\frac{k_{i(t)}(t)}{k_{i(t)}(U_p)},\qquad U_p(0)=1.
\]

Its endpoint is continuous and strictly decreasing in \(p\), by the divided-difference argument of Lemma 2.1. At \(p=q\) the endpoint is nonnegative. At \(p=\chi\), the derivative is at most \(-1\), so the endpoint is nonpositive. Hence a unique root \(p\in[q,\chi]\) has endpoint zero; this root trajectory stays in \([0,1]\).

Set

\[
J_r=\int_0^1k_{i(t)}(t)\,dt,\qquad
X(t)=J_r^{-1}\int_0^t k_{i(s)}(s)\,ds.
\]

The reconstruction from Theorem 2.2 produces a fixed physical architecture with ratio \(p\). Each grid interval maps to a positive-length spatial interval, so this architecture has at most \(m\) layers. It gives \(D_m\ge q\). A single material gives diodicity one, and the upper bound is Theorem 2.2. ∎

For an unnormalized temperature window of length \(\Delta\), the exponent in (9.2) contains \(\beta\Delta\) in place of \(\beta\). The estimate controls multiplicative error in \(q_*\), not the relative error in a potentially very small excess \(q_*-1\). It gives no universal positive lower bound on the physical thickness of each constructed layer.

### 9.2. Exact replication in temperature and space

**Theorem 9.2 (periodic lifting).** Let \(k_1,\ldots,k_r\) be positive \(C^1\) functions on \(\mathbb R\) with period one. For an integer \(N\ge1\), define \(k_{j,N}(T)=k_j(NT)\) on \([0,1]\). If \(q_N\) denotes the unrestricted no-contact optimum of this library, then

\[
q_N=q_1\qquad(N\ge1).
\tag{9.4}
\]

**Proof.** Let \(w\) be the root trajectory for the base library:

\[
w'=-q_1/r_1(w,t),\qquad w(0)=1,\qquad w(1)=0.
\]

For \(t\in[l/N,(l+1)/N]\), where \(0\le l\le N-1\), put \(s=Nt-l\) and

\[
w_N(t)=\frac{N-1-l+w(s)}N.
\tag{9.5}
\]

These formulas agree at the cell boundaries and remain in \([0,1]\). Periodicity gives

\[
r_N(w_N(t),t)
=\max_j\frac{k_j(N-1-l+w(s))}{k_j(l+s)}
=r_1(w(s),s).
\]

Also \(w_N'=w'(s)\). Thus \(w_N\) solves the new extremal shooting problem at parameter \(q_1\) and has endpoints one and zero. Uniqueness of the scalar root proves (9.4). ∎

The lifting is realized by one fixed device, not by changing the material assignment when the reservoirs are reversed. To see this directly, take a base device of length one with profiles \(u_1,v_1\), material assignment \(j_1\), and currents \(J_f,J_r\). Repeat its spatial pattern in \(N\) cells, each of length \(1/N\). On cell \(l\), for \(s=Nx-l\), set

\[
u_N(x)=\frac{N-1-l+u_1(s)}N,
\qquad
v_N(x)=\frac{l+v_1(s)}N.
\tag{9.6}
\]

The endpoints match. Their derivatives equal \(u_1'(s),v_1'(s)\), and integer periodicity makes the local conductivities identical to the base values. The global currents are therefore exactly \(J_f,J_r\). Both the temperature drop and the length of a cell decrease by \(1/N\), so there is no additional current multiplier. A base \(m\)-layer architecture yields at most \(mN\) layers after replication.

### 9.3. A two-material family requiring arbitrarily many layers

Consider

\[
k_0(T)=1,\qquad k_{1,N}(T)=1+\epsilon\sin(2\pi NT),
\qquad 0\lt \epsilon\lt 1.
\tag{9.7}
\]

The constitutive functions are real analytic and positive. The oscillatory family is a theoretical design example, not a claim of measured material realizability.

**Proposition 9.3 (explicit base bilayer).** For \(N=1\), an equal-length bilayer with \(k_0\) on the left and \(k_{1,1}\) on the right has ratio

\[
Q(\epsilon)=\frac{1-\tau}{\tau}\gt 1,
\quad
2\tau+\frac{\epsilon}{2\pi}(1-\cos(2\pi\tau))=1.
\tag{9.8}
\]

At \(\epsilon=1/2\), it satisfies \(Q(1/2)\gt 4/3\).

**Proof.** Write

\[
B(T)=T+\frac{\epsilon}{2\pi}(1-\cos(2\pi T)).
\]

Then \(B'=k_{1,1}\gt 0\), \(B(0)=0\), and \(B(1)=1\). The function \(B(T)+T\) increases strictly from zero to two. Its value at \(1/2\) exceeds one, so the unique root of \(B(\tau)+\tau=1\) lies in \((0,1/2)\).

Both directional states have interface temperature \(\tau\). In reverse operation the flat-layer integral is \(\tau\) and the second-layer integral is \(1-B(\tau)=\tau\), giving \(J_r=2\tau\). In forward operation the integrals are \(1-\tau\) and \(B(\tau)=1-\tau\), giving \(J_f=2(1-\tau)\). This proves (9.8) for the same two physical layer lengths.

When \(\epsilon=1/2\), evaluate the root equation minus one at \(\tau_0=3/7\). Its value is

\[
-\frac17+\frac{1+\cos(\pi/7)}{4\pi}\gt 0.
\]

Indeed, \(\cos z\ge1-z^2/2\) and \(\pi\lt 22/7\) imply

\[
1+\cos(\pi/7)-\frac{4\pi}7
\ge2-\frac{\pi^2}{98}-\frac{4\pi}7
\gt 2-\frac{(22/7)^2}{98}-\frac{4(22/7)}7
=\frac{248}{2401}\gt 0.
\tag{9.9}
\]

Thus \(\tau\lt 3/7\), and \(Q(1/2)\gt 4/3\). ∎

By (9.6), the frequency-\(N\) library with \(\epsilon=1/2\) has a \(2N\)-layer device, each layer of length \(1/(2N)\), with exactly the ratio \(Q(1/2)\gt 4/3\). Its global optimum is a common number \(q_0=q_1\ge Q(1/2)\gt 4/3\), independent of \(N\). All material conductivities remain in \([1/2,3/2]\).

**Theorem 9.4 (universal bound under a layer cap).** For the library (9.7), every no-contact stack with \(m\) layers after merging adjacent identical materials satisfies

\[
D\le\frac{1+a}{1-a},\qquad
a=\frac{\lfloor m/2\rfloor\epsilon}{\pi N},
\tag{9.10}
\]

provided \(a\lt 1\). The bound applies to every choice of positive layer lengths.

**Proof.** Set

\[
F_N(T)=\frac{1-\cos(2\pi NT)}{2\pi N},\qquad
0\le F_N\le d_N:=\frac1{\pi N},\qquad F_N(0)=F_N(1)=0.
\tag{9.11}
\]

Let \(\alpha_i\in\{0,1\}\) identify the material on layer \(i\), and let \(u_i,v_i\) be its interface temperatures. Integrating the two Fourier laws layer by layer and summing gives the exact identities

\[
J_f=1+\epsilon\sum_{i=1}^{m-1}(\alpha_{i+1}-\alpha_i)F_N(u_i),
\]

\[
J_r=1-\epsilon\sum_{i=1}^{m-1}(\alpha_{i+1}-\alpha_i)F_N(v_i).
\tag{9.12}
\]

After merging identical neighbors, the increments alternate between \(+1\) and \(-1\). Each sign occurs at most \(h=\lfloor m/2\rfloor\) times. Each sum therefore lies in \([-h d_N,h d_N]\). Both currents lie in \([1-a,1+a]\), proving (9.10). ∎

For arbitrary positive, temperature-independent area \(A(x)\), and independent positive multipliers \(c_0,c_1\) of the two material laws, replace each physical layer length by

\[
z_i=\int_{\text{layer }i}\frac{dx}{A(x)c_{\alpha_i}}.
\]

Then (9.12) has \(J_fZ,J_rZ\) on its left, where \(Z=\sum_i z_i\), and the same ratio bound follows. This transformation does not preserve fixed physical material fractions, minimum physical layer thicknesses, or heat-current targets; no equivalence of those constrained problems is asserted.

**Corollary 9.5 (linear worst-case layer complexity).** In the family \(\epsilon=1/2\), achieving \(D\ge7/6\) requires

\[
m\ge2\left\lceil\frac{2\pi N}{13}\right\rceil,
\tag{9.13}
\]

while \(2N\) layers achieve \(D\gt 4/3\). In particular, no fixed layer cap retains a fixed nonzero gain along this fixed-contrast family.

**Proof.** If the denominator condition in (9.10) fails, then \(h\ge2\pi N\), which is already stronger than the claim. Otherwise, \((1+a)/(1-a)\ge7/6\) implies \(a\ge1/13\); substituting \(a=h/(2\pi N)\) gives (9.13). The construction is Proposition 9.3 and (9.6). ∎

For this family, \(\chi=3\) and

\[
\pi N\le\beta_N\le2\pi N.
\tag{9.14}
\]

The lower estimate evaluates the derivative at a point where sine is zero and cosine is one; the upper estimate uses \(k_{1,N}\ge1/2\). Therefore a fixed nontrivial performance target requires \(\Theta(\beta_N)\) layers and is achievable with that order. The linear sensitivity dependence of the constant-accuracy construction in Theorem 9.1 cannot be uniformly replaced by a sublinear one at fixed contrast. This is a worst-case order result, not an assertion that the constants in (9.2) are optimal.

At constant area and total bulk length one, a prescribed minimum physical layer thickness \(\ell_{\min}\gt 0\) imposes \(m\le\lfloor1/\ell_{\min}\rfloor\). The best ratio then tends to one along the same family, even though the unrestricted optimum remains \(q_0\gt 4/3\).

### 9.4. Positive contact resistance and an all-layer collapse bound

Retain (9.7) with \(\epsilon=1/2\). A contact device consists of \(K\ge1\) bulk layers of total physical length one. At every internal interface there is a direction-independent, temperature-independent resistance \(\rho\gt 0\), producing a temperature drop of magnitude \(J\rho\) in the direction of heat flow. There are no reservoir contact resistances. Adjacent layers may have the same material: an explicitly retained contact prevents automatic merging. Put

\[
s=K-1,\qquad C=s\rho.
\tag{9.15}
\]

This is a specific interface law. It does not include temperature-dependent, asymmetric, hysteretic, or nonlocal interface transport. A contact under this law is exactly represented by a conductivity-one ideal segment of length \(\rho\). Thus existence and uniqueness follow from the baseline shooting theorem; all physical bulk and contact temperatures remain in the reservoir interval.

**Theorem 9.6 (uniform contact obstruction).** Every device in this contact model satisfies

\[
D-1\le\frac{2s}{\pi N},\qquad
D-1\le\frac4{3\rho s+2}.
\tag{9.16}
\]

When \(s=0\), actually \(D=1\). Uniformly over all finite layer counts, labels, and positive bulk lengths,

\[
D-1\le\sqrt{\frac8{3\pi\rho N}}.
\tag{9.17}
\]

**Proof.** Integrate each bulk layer and add the contact temperature drops. Using (9.11), one obtains

\[
J_f(1+C)=1+\tfrac12 S_f,\qquad
J_r(1+C)=1+\tfrac12 S_r.
\tag{9.18}
\]

Here \(S_f\) sums \(F_N\) at the left bulk temperature minus \(F_N\) at the right bulk temperature over the sine-material layers. The reverse sum \(S_r\) uses the opposite signs. These expressions do not telescope across contacts, where the two temperatures differ.

For \(K\ge2\), any interior-layer summand lies in \([-d_N,d_N]\). In forward operation the first-layer summand, if present, is nonpositive because \(F_N(1)=0\); the last-layer summand is nonnegative because \(F_N(0)=0\). Their contributions and the \(K-2\) possible interior contributions give \(|S_f|\le(K-1)d_N=s d_N\). The reverse orientation has the opposite endpoint signs and gives the same bound for \(S_r\). This argument does not require alternating material labels. Therefore \(|S_f-S_r|\le2s d_N\).

Since every bulk conductivity lies in \([1/2,3/2]\), the total temperature drop also yields

\[
\frac1{C+2}\le J_f,J_r\le\frac1{C+2/3}.
\tag{9.19}
\]

In particular,

\[
\min(J_f,J_r)(1+C)\ge\frac{1+C}{C+2}\ge\tfrac12.
\]

Subtract (9.18) and divide by this lower bound to obtain the first inequality of (9.16). Taking the current ratio in (9.19) gives

\[
D\le\frac{C+2}{C+2/3}=1+\frac4{3C+2},
\]

which is the second inequality. For \(s\ge1\), bound its right side by \(4/(3\rho s)\); the minimum of this and \(2s/(\pi N)\) is at most the square root of their product, proving (9.17). A single homogeneous layer has the same integrated conductivity in both directions and therefore \(D=1\). ∎

The square-root expression is an upper bound; a matching lower rate is not proved. It is already enough to show that any fixed positive per-interface resistance suppresses all possible finite-layer designs as the temperature oscillation frequency grows. A target \(D\ge1+\gamma\), with \(\gamma\gt 0\), necessarily obeys

\[
s\ge\frac{\pi N\gamma}{2},\qquad
3\rho s\le\frac4\gamma-2,
\]

and hence

\[
\rho N\le\frac{8-4\gamma}{3\pi\gamma^2}.
\tag{9.20}
\]

Thus a fixed positive target gain requires \(\rho=O(N^{-1})\) along this family. Equation (9.20) is a necessary compatibility condition, not a sufficient design theorem or a sharp crossover curve.

### 9.5. Noncommuting architecture and contact limits

Let \(G_N(\rho)\) be the supremum of diodicity over all finite stacks in the contact model of Section 9.4. At zero contact resistance, identical neighbors may be merged. Write \(q_0\) for the common no-contact global optimum; by Proposition 9.3 and Theorem 9.2, \(q_0\gt 4/3\).

**Theorem 9.7 (noncommutation of limits).** For each fixed integer \(N\ge1\),

\[
\lim_{\rho\downarrow0}G_N(\rho)=q_0,
\tag{9.21}
\]

whereas for every fixed \(\rho\gt 0\),

\[
\lim_{N\to\infty}G_N(\rho)=1.
\tag{9.22}
\]

Consequently

\[
\lim_{\rho\downarrow0}\lim_{N\to\infty}G_N(\rho)=1
\quad\ne\quad
\lim_{N\to\infty}\lim_{\rho\downarrow0}G_N(\rho)=q_0\gt 4/3.
\tag{9.23}
\]

**Proof.** Insert a conductivity-one segment of length \(\rho\) at every contact. Conductivity one belongs to the original library, so this gives an ordinary no-contact finite stack of total length \(1+C\). Rescaling its spatial coordinate uniformly to length one multiplies both currents by the same factor and preserves diodicity. Therefore

\[
G_N(\rho)\le q_N=q_0.
\tag{9.24}
\]

For the reverse small-contact inequality, fix \(\eta\gt 0\). Proposition 3.1 supplies a finite no-contact stack with ratio larger than \(q_0-\eta\). Keep its positive bulk lengths fixed and add resistance \(\rho\) at its finitely many interfaces. Each bulk layer-flow map is given by a strictly increasing conductivity primitive and its inverse. These maps and the contact translations depend continuously on trial current and on \(\rho\). Their finite composition therefore has continuously varying shooting endpoints, strictly monotone in current. For all sufficiently small \(\rho\), the unique current roots lie in a common compact positive interval, by (9.19). Bracketing each root on both sides proves convergence of both currents and of their ratio to the no-contact values. Hence

\[
\liminf_{\rho\downarrow0}G_N(\rho)\ge q_0-\eta.
\]

Letting \(\eta\downarrow0\) and using (9.24) proves (9.21).

A single constant-material layer gives \(G_N(\rho)\ge1\). Theorem 9.6 gives the upper bound \(1+\sqrt{8/(3\pi\rho N)}\), so the squeeze theorem proves (9.22), and the iterated limits follow. ∎

No claim that adding a contact decreases every individual device's diodicity is needed. The theorem compares optimized design classes and uses the exact insertion representation specific to constant passive contacts.

### 9.6. A separate bounded-sensitivity obstruction for relative gain

The fixed absolute gain in Sections 9.3–9.5 comes with temperature sensitivity of order \(N\). A different statement remains true with a common sensitivity bound, provided the performance objective is the fraction of the available excess rather than a fixed absolute gain.

**Proposition 9.8 (relative-gain obstruction under uniform first-derivative control).** Fix \(0\lt c\le1/2\), and in (9.7) set \(\epsilon_N=c/N\). Let \(q_N\) be the unrestricted no-contact optimum and \(D_{m,N}\) the optimum with at most \(m\) layers. Then the whole family has

\[
1-c\le k_{j,N}\le1+c,
\qquad
\left|\frac{d}{dT}\log k_{1,N}(T)\right|
\le\frac{2\pi c}{1-c},
\tag{9.25}
\]

while

\[
q_N-1=\Theta(N^{-1}),\qquad
\frac{D_{m,N}-1}{q_N-1}\le\min\{1,m/N\}.
\tag{9.26}
\]

The implicit constants in the first relation may depend on \(c\), which is fixed.

**Proof.** The bounds in (9.25) follow directly by differentiating (9.7). In the base bilayer let \(x=1/2-\tau\). Equation (9.8) becomes

\[
x=\frac{\epsilon}{2\pi}\cos^2(\pi x),\qquad
0\lt x\le\frac{\epsilon}{2\pi}.
\]

For \(\epsilon\le1/2\), the elementary inequality \(|\sin z|\le|z|\) implies

\[
\cos^2(\pi x)\ge1-(\epsilon/2)^2\ge15/16.
\]

Consequently

\[
Q(\epsilon)-1=\frac{4x}{1-2x}\ge\frac{15\epsilon}{8\pi}.
\tag{9.27}
\]

Apply the periodic replication identity at amplitude \(\epsilon_N\). It gives \(q_N-1\ge15c/(8\pi N)\). The global conductivity-ratio bound gives \(q_N-1\le2\epsilon_N/(1-\epsilon_N)=O(N^{-1})\), proving the first part of (9.26).

For \(m\le N\), put \(h=\lfloor m/2\rfloor\). Theorem 9.4 and (9.27) give

\[
\frac{D_{m,N}-1}{q_N-1}
\le\frac{16h}{15N}\frac1{1-h\epsilon_N/(\pi N)}
\le\frac{32h}{25N}\le\frac mN.
\]

The middle bound follows from \(h\le N\), \(\epsilon_N\le1/2\), and \(\pi\gt 3\), which make the denominator at least \(5/6\). For \(m\gt N\), the subset relation \(D_{m,N}\le q_N\) gives the bound one. This proves (9.26). ∎

Thus uniform positive conductivity and a uniform first-derivative bound do not provide a finite layer cap capturing a fixed fraction of every library's available excess. The absolute excess in this bounded-sensitivity construction vanishes; it must not be confused with the constant-gain family used for the contact noncommutation theorem. None of these examples establishes an empirical material gain, a sharp contact scaling function, or a model for nonlinear interface transport.

## 10. Interpretation, limitations and reproducibility

The constitutive bound is a restriction on passive steady local Fourier transport with two terminals, no internal sources, and no lateral heat loss. The network theorem allows branches, cycles and bridge connections. The continuum theorem allows spatial heterogeneity and symmetric temperature-dependent anisotropy, but assumes a uniformly elliptic tensor, a finite-energy terminal trace class, and an existing pair of weak states in the reservoir interval. It neither proves general nonlinear PDE uniqueness nor covers antisymmetric transport tensors, radiation, ballistic transport, hysteresis, transient operation or actively varied material assignments. A nonrectifying homogeneous-material model and a heterogeneous finite-sensitivity bound are different statements.

Attainability refers to the complete sensitivity-envelope class. In a prescribed finite library the available temperature laws may not include the two extremes, and arbitrary multidimensional architecture optimization for that exact library remains open here. The fixed-geometry construction may require several disconnected interface components, anisotropic background factors, or rod subdivisions. It does not preserve a separately imposed material inventory or minimum feature size. Section 8 treats fixed inventories under its additional ordering assumption; Section 9 treats specific one-dimensional fabrication restrictions. These results should not be transferred between feasible sets without checking the constraints.

The constant-contact obstruction is particularly informative because it does not arise from a conductivity contrast that diverges: all bulk values stay between $1/2$ and $3/2$. The constitutive temperature frequency and its sensitivity increase, however. In that regime adding sufficiently many ideal interfaces remains useful, while any fixed resistance per interface ultimately defeats every finite-stack design. The square-root collapse estimate is not proved optimal. In the separate bounded-sensitivity construction, only the fraction of the available excess is obstructed, and the absolute excess itself tends to zero.

The analytic proofs carry the universal quantifiers. The exact polynomial certificate from Section 5 uses rational arithmetic; the Wheatstone construction uses 53 rational checks on its specified graph and split segments. An independent implementation of the fixed-inventory comparison evaluates 864 prescribed and fragmented exponential-law architectures, checking 2,592 directional and ratio inequalities. A further script checks the periodic layer construction and contact inequalities on explicitly listed finite examples. Floating-point evaluations are diagnostics, not proofs of the global statements. Source code, machine-readable outputs and reproduction commands are provided with the manuscript. No Lean kernel verification is asserted by these calculations.

## Appendix A. General slope envelopes, well-posedness, and exact equality

This appendix supplies the general constitutive-class result. Its notation is local: $m(T),M(T)$ are slope functions, whereas the $m,M$ of Section 1 are positive conductivity bounds.

### A.1. Physical model and scope

Let the spatial interval be \([0,\ell]\), where \(\ell\gt 0\), and let \(T_c\lt T_h\) be the two reservoir temperatures. Temperature may be dimensional; derivatives with respect to temperature carry reciprocal-temperature units. Let

\[
k:[0,\ell]\times[T_c,T_h]\to(0,\infty)
\]

be an effective axial thermal conductivity. A fixed positive cross-sectional area can be absorbed in \(k\): if total heat current is the observable, replace the material conductivity by area times conductivity. The area must be independent of temperature and of the direction of operation.

We impose the following regularity assumptions. The function \(k\) is measurable in position. For almost every position it is continuously differentiable in temperature. There are constants \(0\lt k_0\le k_1\lt \infty\) with

\[
k_0\le k(x,T)\le k_1.
\tag{A.1.1}
\]

Two continuous real functions \(m,M\) on \([T_c,T_h]\), satisfying \(m\le M\), bound the constitutive slope:

\[
m(T)\le \partial_T\log k(x,T)\le M(T)
\quad\text{for almost every }x\text{ and every }T\in[T_c,T_h].
\tag{A.1.2}
\]

The constants \(k_0,k_1\) establish well-posedness for each individual device. They are not fixed resource constraints shared by the optimization class. Only \(m,M,T_c,T_h,\ell\) are fixed in that class. This distinction is essential to the attainability claim: imposing additional global upper/lower conductivity budgets can restrict the optimal construction.

The forward state \(u\) and reverse state \(v\) solve

\[
u'(x)=-\frac{J_f}{k(x,u(x))},\qquad
u(0)=T_h,\quad u(\ell)=T_c,
\tag{A.1.3}
\]

\[
v'(x)=\frac{J_r}{k(x,v(x))},\qquad
v(0)=T_c,\quad v(\ell)=T_h,
\tag{A.1.4}
\]

where \(J_f,J_r\gt 0\). Profiles are absolutely continuous and satisfy their differential equations almost everywhere. The directional current ratio is

\[
R=J_f/J_r.
\tag{A.1.5}
\]

We do not assume in advance that the chosen forward orientation is the better orientation. Reflecting the device converts \(R\) to \(1/R\). The conventional diodicity is \(D=\max(R,R^{-1})\).

The model excludes radiation loss, internal heat sources, convection, time modulation, state hysteresis, independent thermal contact jumps, nonlocal phonon transport, and multidimensional bypass paths. A temperature-dependent interface resistance is not included merely by calling it an extra segment: it needs a constitutively valid local-layer representation satisfying the same assumptions. The claims below are not universal laws for every thermal diode mechanism.

### A.2. Existence, uniqueness, and the crossing state

#### Proposition A.2.1 (well-posed stationary states)

Under (A.1.1)--(A.1.2), each orientation has exactly one positive current and one absolutely continuous temperature profile solving (A.1.3) or (A.1.4). Both profiles remain within the reservoir interval, \(u\) is strictly decreasing, \(v\) is strictly increasing, and

\[
\frac{k_0(T_h-T_c)}{\ell}\le J_f,J_r\le
\frac{k_1(T_h-T_c)}{\ell}.
\tag{A.2.1}
\]

**Proof.** Extend \(k(x,T)\) to all real temperatures by clamping \(T\) to \([T_c,T_h]\). The extension remains measurable in \(x\), positive and bounded, and uniformly Lipschitz in \(T\). Uniform Lipschitz continuity follows from \(|k_T|\le k_1\max(\|m\|_\infty,\|M\|_\infty)\) inside the interval and the 1-Lipschitz clamp. For fixed \(q\ge0\), the Caratheodory initial-value problem

\[
w_q'=-q/k(x,w_q),\qquad w_q(0)=T_h
\]

has a unique global solution; its derivative is bounded. Its endpoint depends continuously on \(q\), by the usual integral inequality and Gronwall's lemma. At \(q=0\), \(w_q(\ell)=T_h\). At \(q=k_1(T_h-T_c)/\ell\), integrating \(w_q'\le-q/k_1\) gives \(w_q(\ell)\le T_c\). Hence an intermediate value yields the required current.

For strict monotonicity of the endpoint, let \(q_2\gt q_1\ge0\), set \(z=w_{q_2}-w_{q_1}\), and write

\[
z'=a(x)z-\frac{q_2-q_1}{k(x,w_{q_2})},\qquad z(0)=0,
\]

where the bounded measurable divided-difference coefficient \(a(x)\) is chosen from the map \(-q_1/k(x,\cdot)\). Variation of constants gives \(z(x)\lt 0\) for every \(x\gt 0\). Therefore the selected current is unique. It is positive since the reservoirs differ. Its solution is strictly decreasing, so with the required endpoints it stays in the physical temperature interval. The reverse problem is identical after reflecting position. Finally integrate \(-u'=J_f/k(x,u)\) and the analogous reverse equation to obtain (A.2.1). ∎

#### Proposition A.2.2 (unique actual crossing)

There is exactly one \(x_*\in(0,\ell)\) such that

\[
u(x_*)=v(x_*)=:\tau\in(T_c,T_h).
\tag{A.2.2}
\]

Moreover \(u\gt v\) to the left of \(x_*\) and \(u\lt v\) to the right.

**Proof.** The difference \(u-v\) is continuous, has opposite signs at the endpoints, and is strictly decreasing because

\[
(u-v)'=-J_f/k(x,u)-J_r/k(x,v)\lt 0
\]

almost everywhere, with a negative bound on every nonempty interval. ∎

### A.3. Exact architecture-independent optimum

Define the positive extremal material laws

\[
K_+(T)=\exp\!\left(\int_{T_c}^T M(s)\,ds\right),\qquad
K_-(T)=\exp\!\left(\int_{T_c}^T m(s)\,ds\right).
\tag{A.3.1}
\]

Multiplying either law by a positive constant does not change any ratio below. For \(t\in(T_c,T_h)\), write

\[
A(t)=\frac{\int_t^{T_h}K_+(T)\,dT}{\int_{T_c}^{t}K_+(T)\,dT},\qquad
B(t)=\frac{\int_{T_c}^{t}K_-(T)\,dT}{\int_t^{T_h}K_-(T)\,dT}.
\tag{A.3.2}
\]

The function \(A\) decreases strictly from infinity to zero, and \(B\) increases strictly from zero to infinity. Consequently there is exactly one \(\tau_*\in(T_c,T_h)\) with

\[
A(\tau_*)=B(\tau_*)=:R_*.
\tag{A.3.3}
\]

Equivalently, define normalized primitives

\[
F_\pm(t)=\frac{\int_{T_c}^tK_\pm(T)\,dT}{\int_{T_c}^{T_h}K_\pm(T)\,dT}.
\]

Then \(\tau_*\) is the unique solution of \(F_+(\tau_*)+F_-(\tau_*)=1\), and \(R_*=F_-(\tau_*)/F_+(\tau_*)\).

#### Theorem A.3.1 (sharp bound over every admissible one-dimensional architecture)

For every device in Section A.1, with its actual crossing temperature \(\tau\),

\[
\frac{J_f}{J_r}\le\min\{A(\tau),B(\tau)\}\le R_*.
\tag{A.3.4}
\]

The bound \(R_*\) is attained by a two-segment device consisting of positive multiples of \(K_+\) and \(K_-\). It is independent of device length and of the number of layers. In particular,

\[
D\le R_*.
\tag{A.3.5}
\]

**Proof of the upper bound.** On \((0,x_*)\), \(u\gt v\), so the upper constitutive slope inequality gives

\[
\frac{k(x,u)}{k(x,v)}\le\frac{K_+(u)}{K_+(v)}.
\tag{A.3.6}
\]

Let \(P_+(T)=\int_{T_c}^T K_+(s)\,ds\). Equations (A.1.3)--(A.1.4) and (A.3.6) imply

\[
\frac{d}{dx}\{P_+(u)+R P_+(v)\}
=J_f\left\{\frac{K_+(v)}{k(x,v)}-\frac{K_+(u)}{k(x,u)}\right\}\le0.
\tag{A.3.7}
\]

Integrating to \(x_*\) yields

\[
(1+R)P_+(\tau)\le P_+(T_h),
\]

which is \(R\le A(\tau)\).

On \((x_*,\ell)\), \(u\lt v\). The lower slope inequality, with the integration interval reversed, gives

\[
\frac{k(x,u)}{k(x,v)}\le\frac{K_-(u)}{K_-(v)}.
\tag{A.3.8}
\]

The same computation with \(P_-(T)=\int_{T_c}^T K_-(s)\,ds\), now integrated from \(x_*\) to \(\ell\), gives

\[
R P_-(T_h)\le(1+R)P_-(\tau),
\]

or \(R\le B(\tau)\). Strict opposite monotonicity of \(A,B\) proves the second inequality in (A.3.4): for \(\tau\lt \tau_*\), \(B(\tau)\lt R_*\), and for \(\tau\gt \tau_*\), \(A(\tau)\lt R_*\).

**Attainment.** Put

\[
L_+=\int_{T_c}^{\tau_*}K_+,\quad U_+=\int_{\tau_*}^{T_h}K_+,
\quad L_-=\int_{T_c}^{\tau_*}K_-,\quad U_-=\int_{\tau_*}^{T_h}K_-.
\]

They are strictly positive and satisfy \(U_+/L_+=L_-/U_-=R_*\). Choose

\[
\ell_+=\ell\frac{L_+}{L_++U_-},\qquad
\ell_-=\ell\frac{U_-}{L_++U_-}.
\tag{A.3.9}
\]

Use \(K_+\) on \([0,\ell_+)\) and \(K_-\) on \((\ell_+,\ell]\). In reverse operation both segments carry the same current

\[
J_r=L_+/\ell_+=U_-/\ell_-=(L_++U_-)/\ell,
\]

with interface temperature \(\tau_*\). In forward operation they carry

\[
J_f=U_+/\ell_+=L_-/\ell_-=R_*J_r,
\]

again with interface temperature \(\tau_*\). Integration of the strictly increasing primitives constructs the profiles uniquely. Thus this is an admissible exact attaining device. The positive functions \(K_\pm\) have finite positive extrema on the compact temperature interval, so (A.1.1) holds for some device-specific bounds. Reflection of an admissible device is admissible and exchanges the two currents; applying (A.3.4) to both orientations gives (A.3.5). ∎

#### Proposition A.3.2 (nontriviality and the zero-width envelope)

Always \(R_*\ge1\). If \(m=M\) throughout the interval, every admissible device has \(R=1\). If \(m\lt M\) somewhere, then \(R_*\gt 1\).

**Proof.** The ratio \(K_+/K_-\) is nondecreasing because its logarithmic derivative is \(M-m\ge0\). For each interior \(t\), cross-multiplying the two normalized primitives and integrating over \(s\lt t\lt r\) gives \(F_+(t)\le F_-(t)\). If \(M-m\) is positive somewhere, continuity gives a nonempty interval of strict increase. For each interior \(t\), a positive-measure set of pairs \(s\lt t\lt r\) straddles some of this strict increase; consequently \(F_+(t)\lt F_-(t)\). At \(\tau_*\) their sum is one, proving the assertions about \(R_*\). When \(m=M\), the two orientation bounds give \(R\le1\) and \(R^{-1}\le1\). Equivalently, (A.1.2) forces a separable law \(k(x,T)=a(x)K_+(T)\), whose nonrectification is established prior background [2]. ∎

### A.4. Equality: a local operating-state characterization

#### Theorem A.4.1 (necessary and sufficient equality conditions)

For the chosen orientation, \(R=R_*\) if and only if all three conditions hold:

1. The actual crossing temperature is \(\tau_*\).
2. For almost every \(x\lt x_*\), \(\partial_T\log k(x,T)=M(T)\) for every \(T\) between \(v(x)\) and \(u(x)\).
3. For almost every \(x\gt x_*\), \(\partial_T\log k(x,T)=m(T)\) for every \(T\) between \(u(x)\) and \(v(x)\).

No condition is imposed on unvisited temperatures beyond the original envelope. In particular, equality does not require every local constitutive law to equal an extreme material globally.

**Proof.** If \(R=R_*\), the strict monotonicity argument in Theorem A.3.1 forces \(\tau=\tau_*\). Both integral inequalities (A.3.7) and its \(K_-\) counterpart must be equalities. Their integrands are nonpositive almost everywhere, so they vanish almost everywhere on the respective spatial intervals. Positivity of \(J_f,k,K_\pm\) then gives equality in (A.3.6) or (A.3.8). On the left, equality means

\[
\int_{v(x)}^{u(x)}\bigl[M(T)-\partial_T\log k(x,T)\bigr]\,dT=0.
\]

The integrand is continuous and nonnegative, hence is zero on the whole closed temperature interval. The right-hand argument is identical using \(\partial_T\log k-m\). Conversely, conditions 2 and 3 make the integrated potential inequalities exact; condition 1 therefore gives \(R=A(\tau_*)=B(\tau_*)=R_*\). ∎

### A.5. Known exponential extremizer as a universal corollary

#### Corollary A.5.1 (uniform symmetric slope budget)

Suppose \(|\partial_T\log k(x,T)|\le a\) with \(a\ge0\). Then

\[
D\le\exp\{a(T_h-T_c)/2\}.
\tag{A.5.1}
\]

For \(a\gt 0\), the bound is attained by two equal-length segments with conductivities

\[
k_A(T)=c\exp\{a(T-T_0)\},\qquad
k_B(T)=c\exp\{-a(T-T_0)\},
\quad T_0=(T_h+T_c)/2,
\tag{A.5.2}
\]

for any \(c\gt 0\). For \(a=0\), all devices are nonrectifying.

**Proof.** Use \(m=-a,M=a\) in Theorem A.3.1. Symmetry gives \(\tau_*=T_0\); direct integration gives \(A(T_0)=B(T_0)=\exp\{a(T_h-T_c)/2\}\). The mirrored constitutive laws in (A.5.2) give equal thermal integrals on the two segments and have the common interface temperature \(T_0\) in both orientations. ∎

The formula and example (A.5.2) are explicitly present in Kobayashi [7], Section III.B.3, equation (17), after restoring a temperature scale. That paper uses \(\Delta T=(T_h-T_c)/2\). Thus (A.5.1) cannot be presented as a newly discovered two-material formula. The assertion proved here is that no admissible graded or multilayer local one-dimensional device exceeds this value under the same pointwise logarithmic-slope budget.

A direct design consequence is the necessary material-sensitivity cost

\[
a\ge\frac{2\log D}{T_h-T_c}.
\tag{A.5.3}
\]

Increasing length, changing a temperature-independent cross-sectional profile, or adding layers cannot evade (A.5.3) while retaining the same constitutive slope budget and model. A claimed violation diagnoses failure of at least one assumption, measurement/model uncertainty, or a stronger constitutive response; it does not automatically identify which alternative physical mechanism is present.


## References

1. C. Dames. Solid-State Thermal Rectification With Existing Bulk Materials. *Journal of Heat Transfer* 131, 061301 (2009). [doi:10.1115/1.3089552](https://doi.org/10.1115/1.3089552).
2. D. B. Go and M. Sen. On the Condition for Thermal Rectification Using Bulk Materials. *Journal of Heat Transfer* 132, 124502 (2010). [doi:10.1115/1.4002286](https://doi.org/10.1115/1.4002286).
3. T.-M. Shih et al. Maximal rectification ratios for idealized bi-segment thermal rectifiers. *Scientific Reports* 5, 12677 (2015). [doi:10.1038/srep12677](https://doi.org/10.1038/srep12677).
4. Y. Yang, H. Chen, H. Wang, N. Li, and L. Zhang. Optimal thermal rectification of heterojunctions under Fourier law. *Physical Review E* 98, 042131 (2018). [doi:10.1103/PhysRevE.98.042131](https://doi.org/10.1103/PhysRevE.98.042131).
5. H. Kang, F. Yang, and J. J. Urban. Thermal Rectification via Heterojunctions of Solid-State Phase-Change Materials. *Physical Review Applied* 10, 024034 (2018). [doi:10.1103/PhysRevApplied.10.024034](https://doi.org/10.1103/PhysRevApplied.10.024034).
6. M. G. Naso, E. Vuk, and F. Zullo. On the optimization of heat rectification in graded materials. *International Journal of Heat and Mass Transfer* 143, 118520 (2019). [doi:10.1016/j.ijheatmasstransfer.2019.118520](https://doi.org/10.1016/j.ijheatmasstransfer.2019.118520).
7. W. Kobayashi. Thermal-rectification coefficients in solid-state thermal rectifiers. *Physical Review E* 102, 032142 (2020). [doi:10.1103/PhysRevE.102.032142](https://doi.org/10.1103/PhysRevE.102.032142).
8. C. Zhang, M. An, Z. Guo, and S. Chen. Perturbation theory of thermal rectification. *Physical Review E* 102, 042106 (2020). [doi:10.1103/PhysRevE.102.042106](https://doi.org/10.1103/PhysRevE.102.042106); author manuscript [arXiv:2004.06890](https://arxiv.org/abs/2004.06890).
9. F.-Y. Du, W. Zhang, H.-Q. Wang, and J.-C. Zheng. Enhancement of thermal rectification by asymmetry engineering of thermal conductivity and geometric structure for multi-segment thermal rectifier. *Chinese Physics B* 32, 064402 (2023). [doi:10.1088/1674-1056/acc78c](https://doi.org/10.1088/1674-1056/acc78c).
10. M.-J. Huang and H.-Y. Liao. An investigation into the thermal rectification in one-dimensional asymmetric systems. *Applied Thermal Engineering* 245, 122856 (2024). [doi:10.1016/j.applthermaleng.2024.122856](https://doi.org/10.1016/j.applthermaleng.2024.122856).
11. W.-C. Wang, J.-C. Zheng, and H.-Q. Wang. Generalized thermal rectifier model with optimal thermal rectification ratio and its application to Ga2O3-based semiconductors. *Journal of Physics: Condensed Matter* 37, 395901 (2025). [doi:10.1088/1361-648X/ae05e0](https://doi.org/10.1088/1361-648X/ae05e0).
12. W.-C. Wang, Z.-Q. Lin, S.-W. Yang, J.-C. Zheng, and H.-Q. Wang. Thermal rectification by nanoscale design: overcoming bulk limitations. *Physical Chemistry Chemical Physics* 28, 26576-26581 (2026). [doi:10.1039/d6cp02578a](https://doi.org/10.1039/d6cp02578a).
13. Y. Li et al. Temperature-Dependent Transformation Thermotics: From Switchable Thermal Cloaks to Macroscopic Thermal Diodes. *Physical Review Letters* 115, 195503 (2015). [doi:10.1103/PhysRevLett.115.195503](https://doi.org/10.1103/PhysRevLett.115.195503); author manuscript [arXiv:1505.00971](https://arxiv.org/abs/1505.00971).

14. Y. Wang, A. Vallabhaneni, J. Hu, B. Qiu, Y. P. Chen, and X. Ruan. Phonon Lateral Confinement Enables Thermal Rectification in Asymmetric Single-Material Nanostructures. *Nano Letters* 14, 592–596 (2014). [doi:10.1021/nl403773f](https://doi.org/10.1021/nl403773f).
15. Y. Li, J. Li, M. Qi, C.-W. Qiu, and H. Chen. Diffusive nonreciprocity and thermal diode. *Physical Review B* 103, 014307 (2021). [doi:10.1103/PhysRevB.103.014307](https://doi.org/10.1103/PhysRevB.103.014307); [author manuscript](https://arxiv.org/abs/1912.10252).
16. T. Swoboda, K. Klinar, S. Abbasi, G. Brem, A. Kitanovski, and M. Muñoz Rojo. Thermal rectification in multilayer phase change material structures for energy storage applications. *iScience* 24, 102843 (2021). [doi:10.1016/j.isci.2021.102843](https://doi.org/10.1016/j.isci.2021.102843).
17. K. Vozel and A. Kitanovski. Numerical study of macroscopic thermal diodes: Influence of interface topography and contact resistance. *iScience* 28, 113724 (2025). [doi:10.1016/j.isci.2025.113724](https://doi.org/10.1016/j.isci.2025.113724).
18. Thermal rectification mechanism of one-dimensional composite structure with interface thermal contact resistance. *Acta Physica Sinica* 69 (2020). [doi:10.7498/aps.69.20191409](https://doi.org/10.7498/aps.69.20191409). Publisher metadata and abstract consulted.
