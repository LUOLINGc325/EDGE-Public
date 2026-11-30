# Global period bounds and an exact resource frontier for electrothermal networks

A finite-dimensional theory for strictly PTC thermal states

# Abstract

Consider a finite Ohmic network driven by independent constant sources, with electrical variables eliminated instantaneously and with one local thermal state for each temperature-dependent resistor. We assume strictly positive logarithmic resistance sensitivities, positive local heat capacities, and fixed reciprocal linear heat exchange. We identify coordinates in which the entire electrical heating field is a gradient. The antisymmetric part of the transformed Jacobian consequently depends only on heat exchange, heat capacity, and local logarithmic sensitivity mismatch. A circulation estimate gives a lower bound on the period of every nonconstant periodic orbit in a rectangular working domain, without restricting its amplitude or the strength of the electrical feedback. If the sensitivity ratio is at most $\kappa>1$ and the norm of normalized mutual heat coupling is at most $\nu>0$ throughout that domain, the period satisfies


$$
P\ge P_*(\kappa,\nu)
 :=\frac{4\pi\sqrt{\kappa}}{\nu(\kappa-1)}.
$$


This is the exact infimum over the stated design class: a two-state, strictly PTC resistor family with positive bath conductances has stable periodic orbits whose periods approach the bound while $\kappa$ and $\nu$ remain fixed. The result concerns a resource-constrained class of designs, not the shortest period of a fully specified device. The mathematical period-estimation tools have substantial prior history; the contribution studied here is their physical reduction and sharp realization within the electrothermal model. No claim of first electrothermal oscillation, experimental validation, external peer review, or machine-checked proof is made.

# 1. Question, assumptions, and relation to existing work

Thermal feedback makes even a resistive DC circuit dynamical. Changing a resistor's temperature changes both its resistance and the current distribution, and therefore changes the Joule heating at other sites. A natural design question is whether sufficiently strong electrical drive, a more elaborate electrical graph, or more components can make thermal oscillations arbitrarily fast while prescribed thermal coupling and sensitivity resources remain bounded. We answer this question for an explicitly delimited smooth model.

The mathematical contract is as follows. There are $n\ge1$ active resistors, each with its own scalar temperature rise $\theta_i$ relative to a common bath reference. The open working domain is a nonempty rectangle


$$
D=I_1\times\cdots\times I_n\subset\mathbb R^n.
$$


On $I_i$, the resistance $r_i$ is $C^2$, and


$$
r_i(\theta_i)>0,\qquad
 a_i(\theta_i):=\frac{d}{d\theta_i}\log r_i(\theta_i)>0.
 \tag{1.1}
$$


The local heat capacity $c_i$ is positive and $C^1$. Each $r_i,c_i$ depends only on its own temperature. Fixed positive resistors with no dynamic thermal state are permitted. Such ballast resistors have zero temperature coefficient in this model and are not members of the strictly PTC active set.

Let $k_{ij}=k_{ji}\ge0$, $k_{ii}=0$, and let $h_i>0$. Set


$$
K_{ij}=-k_{ij}\ (i\ne j),\qquad
 K_{ii}=h_i+\sum_{j\ne i}k_{ij}.
 \tag{1.2}
$$


Thus $K$ is symmetric positive definite. The thermal equations are


$$
c_i(\theta_i)\dot\theta_i
 =p_i(\theta)-(K\theta)_i,
 \qquad p_i=r_i i_i^2.
 \tag{1.3}
$$


The currents are the instantaneous solution of a well-posed linear resistive network with fixed independent DC sources. Section 2 states the exact affine variational contract, which includes fixed-current, fixed-voltage, and compatible mixed independent sources. There are no electrical capacitors, inductors, controlled sources, switching laws, hysteresis, or delays in this contract. General coupled heat-capacity matrices, nonlinear mutual heat exchange, distributed heat equations, and non-Ohmic conduction are not included in the main theorem.

Intrinsic electrothermal limit cycles are not new. Elmer [1] already studied ballast-resistor oscillations without an external oscillatory circuit; its abstract distinguishes bulk and boundary mechanisms. Uniform electrothermal arrays and stability were studied in [2]. A recent distributed ceramic model [3] studies nonlinear DC thermal feedback and instability. Thermal neuristor networks [4] have a different model involving electrical capacitance and hysteretic switching; their oscillations do not establish or contradict the smooth contract above. Heat-mediated network feedback is also central to superconducting-network work [5]. We do not claim priority for PTC oscillators or for using periods to learn thermal parameters.

The general period-estimation tools also have clear antecedents. Yorke [6] obtained the classical Lipschitz estimate. Herzog and Kunstmann [7, Theorem 1.4] prove $LP\ge2\pi$ for a Lipschitz perturbation of an arbitrary gradient system; their result directly covers the constant-sensitivity, constant-capacity abstract estimate used below. They cite Mawhin and Walter [8]. Current work on certified minimal periods includes [9]. We provide the short circulation argument needed for variable sensitivities and capacities, without claiming priority for that general ODE lemma. The scientific distinction is the exact electrical cancellation, the resulting thermal resource formula, and the sharp stable realization inside the stated physical class.

# 2. Electrical elimination and a heating potential

Let $m\ge n$ be the total number of resistive branches, and let $R$ be their positive diagonal resistance matrix. The first $n$ entries are active. Represent the fixed circuit constraints as


$$
Bi=b,
 \tag{2.1}
$$


where the affine feasible set is nonempty, $B,b$ are independent of temperature, and $e\in\mathbb R^m$ is a fixed branch electromotive-force vector. Redundant constraints may be removed. The currents minimize


$$
\mathcal E(R)
 =\min_{Bi=b}\{i^{\mathsf T}Ri-2e^{\mathsf T}i\}.
 \tag{2.2}
$$


For a Kirchhoff network, $B$ is an incidence constraint after any compatible ideal-voltage components have been reduced to supernodes; prescribed voltage offsets contribute to $e$, and independent prescribed currents contribute to $b$. Inconsistent ideal-source constraints are excluded. The Euler equation says that $Ri-e$ is orthogonal to every feasible loop-current variation, which is the corresponding voltage law. One may alternatively take (2.1)-(2.2) as the exact electrical contract; the theorem needs only that contract, and the sharp example is an ordinary series circuit.

**Lemma E1 (electrical heating potential).** Put $q_i=\log r_i$ for the active resistors, keeping all other resistances fixed. The minimizer in (2.2) is unique and smooth in $q$, and


$$
\frac{\partial\mathcal E}{\partial q_i}=r_i i_i^2=p_i,
 \qquad
 H_{ij}:=\frac{\partial p_i}{\partial q_j}=H_{ji}.
 \tag{2.3}
$$


*Proof.* Choose a fixed feasible $i_0$ and a full-column-rank matrix $Z$ whose columns span $\ker B$. Every feasible current is $i_0+Zx$. The Hessian in $x$ is $2Z^{\mathsf T}RZ$, which is positive definite. Thus


$$
x=(Z^{\mathsf T}RZ)^{-1}Z^{\mathsf T}(e-Ri_0)
 \tag{2.4}
$$


is the unique minimizer and is smooth for positive resistances. If $\ker B=\{0\}$, the current is the fixed vector $i_0$, with the same conclusion. Differentiating the minimized objective, all terms involving the derivative of the current vanish by stationarity along the affine feasible set. The remaining derivative with respect to $q_i$ is $r_i i_i^2$. Symmetry follows from equality of the mixed second derivatives of the smooth scalar $\mathcal E$. $\square$

The source-work term in (2.2) matters. For a voltage source driving a series circuit, the minimized value is negative total Joule power, not positive total power. Nevertheless its resistance derivative is the positive heating in (2.3). Replacing (2.2) with unsigned total dissipated power for every bias would give the wrong voltage-bias sign.

# 3. Coordinates that remove electrical circulation

Choose a reference point in each $I_i$ and define


$$
z_i=\Phi_i(\theta_i)
 :=\int^{\theta_i}\sqrt{a_i(s)c_i(s)}\,ds.
 \tag{3.1}
$$


Each $\Phi_i$ is a strictly increasing $C^2$ diffeomorphism onto an open interval. Hence $\Phi$ maps $D$ onto an open convex rectangle $U$. Write $\theta=\Phi^{-1}(z)$ and $\widehat{\mathcal E}(z)=\mathcal E(R(\theta))$.

**Theorem E2 (purely thermal antisymmetric derivative).** The transformed ODE is $\dot z=F(z)$, where


$$
F_i(z)=\sqrt{\frac{a_i}{c_i}}\,[p_i-(K\theta)_i],
 \qquad
 \nabla_z\widehat{\mathcal E}
 =\left(\sqrt{\frac{a_i}{c_i}}p_i\right)_{i=1}^n.
 \tag{3.2}
$$


The matrix $Q(z)=\tfrac12(DF(z)-DF(z)^{\mathsf T})$ is independent of the electrical graph, bias, and current distribution once $a,c,K$ at that state are specified. Its entries are


$$
Q_{ii}=0,\qquad
 Q_{ij}=\frac{K_{ij}(a_j-a_i)}
 {2\sqrt{a_i a_j c_i c_j}}\quad(i\ne j).
 \tag{3.3}
$$


*Proof.* The chain rule gives $\dot z_i=\sqrt{a_i c_i}\dot\theta_i$, which gives the first part of (3.2). By E1,


$$
\partial_{z_i}\widehat{\mathcal E}
 =p_i\,a_i\,\frac{1}{\sqrt{a_i c_i}}
 =\sqrt{a_i/c_i}\,p_i.
$$


Thus the electrical contribution has symmetric Jacobian, including the derivatives of its state-dependent prefactor. For $i\ne j$, the derivative of the remaining thermal term is


$$
\partial_{z_j}\left[-\sqrt{a_i/c_i}(K\theta)_i\right]
 =-\frac{K_{ij}\sqrt{a_i}}
 {\sqrt{c_i a_j c_j}}.
$$


Subtract the transposed expression and divide by two. The diagonal derivatives cancel automatically in the antisymmetric part. This proves (3.3). $\square$

In (3.3), a sensitivity mismatch is a mismatch of *local logarithmic derivatives*. Identical nonlinear material laws at different temperatures can have different $a_i$. It is therefore inaccurate to replace this quantity by a binary assertion that two different materials are necessary.

# 4. A circulation estimate for finite-amplitude cycles

For a matrix, $\|\cdot\|_2$ denotes the Euclidean operator norm.

**Lemma G1 (circulation period estimate).** Let $U\subset\mathbb R^n$ be open and convex, let $F\in C^1(U;\mathbb R^n)$, and suppose


$$
\sup_{z\in U}\|\tfrac12(DF-DF^{\mathsf T})\|_2\le\Omega\lt \infty.
$$


Every nonconstant $P$-periodic solution of $\dot z=F(z)$ contained in $U$ satisfies $\Omega P\ge2\pi$. If $\Omega=0$, no such solution exists.

*Proof.* Let $\bar z=P^{-1}\int_0^Pz(t)\,dt$ and $u(t)=z(t)-\bar z$. Convexity puts the filled cone $\bar z+s u(t)$, $0\le s\le1$, in $U$. Define


$$
H(s)=\int_0^P F(\bar z+s u(t))\cdot s u'(t)\,dt.
 \tag{4.1}
$$


Differentiation in $s$ and periodic integration by parts in $t$ give


$$
H'(s)=2s\int_0^P u'(t)\cdot
 Q(\bar z+s u(t))u(t)\,dt.
 \tag{4.2}
$$


Indeed the two terms before integration by parts are $s u'\cdot DF\,u$ and $F\cdot u'$; the latter becomes $-s u'\cdot DF^{\mathsf T}u$. We have $H(0)=0$, and the ODE gives


$$
H(1)=\int_0^P|z'(t)|^2\,dt=:\mathcal A.
$$


Since $\int_0^1 2s\,ds=1$, (4.2), Cauchy-Schwarz, and the mean-zero periodic Wirtinger inequality imply


$$
\begin{aligned}
 \mathcal A
 &\le\Omega\int_0^P|u'||u|\,dt\\
 &\le\Omega\left(\int_0^P|u'|^2dt\right)^{1/2}
              \left(\int_0^P|u|^2dt\right)^{1/2}\\
 &\le\Omega\frac{P}{2\pi}\mathcal A.
 \end{aligned}
 \tag{4.3}
$$


Nonconstancy gives $\mathcal A>0$, so division proves the result. $\square$

For completeness, the vector Wirtinger inequality in (4.3) follows by applying the scalar inequality to every component and summing. In the scalar Fourier expansion, mean zero removes frequency zero, and differentiation multiplies the $k$-th Fourier energy by $(2\pi k/P)^2\ge(2\pi/P)^2$. The inequality extends from trigonometric polynomials to $H^1$ periodic functions by the usual density argument. Our $C^2$ trajectory satisfies this regularity.

The lemma needs a bound throughout the filled cone, not just on the orbit. A bound on the full convex domain is a convenient sufficient condition. An orbit-only maximum obtained from finitely sampled temperatures does not justify this proof.

**Theorem G2 (global electrothermal period bound).** Under the assumptions of Sections 1-2, define


$$
\Omega_D=\sup_{\theta\in D}
 \left\|\left(\frac{K_{ij}(a_j-a_i)}
 {2\sqrt{a_i a_j c_i c_j}}\right)_{i,j=1}^n\right\|_2,
 \tag{4.4}
$$


with zero diagonal. If $0\lt \Omega_D\lt \infty$, every nonconstant periodic orbit contained in $D$, with period $P$, obeys


$$
P\ge\frac{2\pi}{\Omega_D}.
 \tag{4.5}
$$


If $\Omega_D=0$, there are no nonconstant periodic orbits in $D$. If the supremum is infinite, this estimate supplies no positive numerical period bound.

*Proof.* Apply E2 and G1 on the rectangular image $U$. The coordinate change is injective and does not change time, nonconstancy, or periods. $\square$

# 5. Thermal resources and an exact design-class infimum

Define the nonnegative symmetric mutual-coupling matrix


$$
W_{ii}(\theta)=0,\qquad
 W_{ij}(\theta)=\frac{k_{ij}}{\sqrt{c_i(\theta_i)c_j(\theta_j)}}
 \quad(i\ne j).
 \tag{5.1}
$$


Its norm is a rate: if conductance is in watts per kelvin and capacity is in joules per kelvin, $\|W\|_2$ is in inverse seconds. The ratio of logarithmic sensitivities is dimensionless when all temperatures use the same units.

**Lemma R1 (resource norm estimate).** Suppose throughout $D$


$$
\frac{\max_i a_i(\theta_i)}{\min_i a_i(\theta_i)}\le\kappa,
 \qquad \|W(\theta)\|_2\le\nu,
 \qquad \kappa\ge1,\quad\nu\ge0.
 \tag{5.2}
$$


Then


$$
\Omega_D\le\beta(\kappa)\nu,
 \qquad
 \beta(\kappa)=\frac{\sqrt\kappa-1/\sqrt\kappa}{2}.
 \tag{5.3}
$$


*Proof.* For any pair, the ratio $a_i/a_j$ lies between $1/\kappa$ and $\kappa$, and


$$
|Q_{ij}|=\frac{W_{ij}}2
 \left|\sqrt{a_i/a_j}-\sqrt{a_j/a_i}\right|
 \le\beta(\kappa)W_{ij}.
$$


For every real vector $x$, componentwise absolute values give
$|Qx|\le\beta W|x|$, and hence
$\|Qx\|_2\le\beta\|W\|_2\|x\|_2$. Take the operator norm and then the supremum. This uses the nonnegativity of $W$, not a generally false entrywise monotonicity assertion for arbitrary signed matrices. $\square$

**Theorem R2 (exact period-resource frontier).** Fix $\kappa>1$ and $\nu>0$. Consider all finite networks, local materials, capacities, rectangles, and nonconstant periodic orbits satisfying the stated electrical and thermal contract and (5.2). The infimum of their positive periods is


$$
\boxed{\displaystyle
 \inf P=P_*(\kappa,\nu)
 =\frac{4\pi\sqrt\kappa}{\nu(\kappa-1)}.}
 \tag{5.4}
$$


The same infimum results if the admissible periodic orbits are required to be orbitally asymptotically stable. For $\kappa=1$ or $\nu=0$, no nonconstant periodic orbit is possible; with the extended-real convention, the infimum over that empty class is $+\infty$.

*Proof of the lower bound.* G2 and R1 give $P\ge2\pi/[\beta(\kappa)\nu]$, which is (5.4). If either resource factor is zero, $Q=0$ throughout $D$, and G2 excludes a cycle. The stable realization proving the reverse infimum inequality is in Section 6. $\square$

Two consequences clarify the quantifiers. First, changing the drive, electrical graph, or number of electrical components cannot violate (5.4) while the uniform resource bounds and the working-domain hypothesis remain valid. They may still affect existence, stability, amplitude, or the actual period. Second, for any observed cycle frequency $\omega_{\mathrm{cyc}}=2\pi/P$ in this model with a known positive upper bound $\nu$,


$$
\kappa\ge
 \left(\sqrt{1+(\omega_{\mathrm{cyc}}/\nu)^2}
             +\omega_{\mathrm{cyc}}/\nu\right)^2.
 \tag{5.5}
$$


This follows by solving $\sqrt\kappa-1/\sqrt\kappa\ge2\omega_{\mathrm{cyc}}/\nu$. It is a necessary domain-wide sensitivity resource, not an estimator of a unique microscopic material law. A violation of the bound rejects at least one assumption or parameter bound; it cannot identify a unique omitted mechanism.

# 6. Positive-parameter stable realizations approaching the frontier

We work in dimensionless units for the construction. For physical units, choose temperature, resistance, capacity, and time scales $\Theta_0,R_0,C_0,t_0>0$, and choose a voltage scale such that $V_0^2/R_0=C_0\Theta_0/t_0$. Dimensionless conductances multiply $C_0/t_0$, sensitivities divide by $\Theta_0$, and periods multiply by $t_0$. Thus the construction has a positive-dimensional realization and (5.4) retains its stated units.

Place a fixed resistor $r_0=4$ and two active resistors in series across the constant voltage $V=6$. The active heating powers are exactly


$$
p_1=\frac{36r_1}{(4+r_1+r_2)^2},\qquad
 p_2=\frac{36r_2}{(4+r_1+r_2)^2}.
 \tag{6.1}
$$


The ballast resistor is held outside the dynamic thermal subsystem. It is passive and positive, but is not strictly PTC in this idealized model.

Take any $0\lt a\lt b$, unit capacities, and


$$
k=\frac{2ab}{3(a+b)},\qquad
 K_0=\begin{pmatrix}2a/3&-k\\-k&2b/3\end{pmatrix}.
 \tag{6.2}
$$


Its bath conductances are


$$
h_1=\frac{2a^2}{3(a+b)}>0,\qquad
 h_2=\frac{2b^2}{3(a+b)}>0.
 \tag{6.3}
$$


Let $K_\mu=K_0-\mu I$. For sufficiently small $|\mu|$, both bath conductances remain positive. Define


$$
\theta^*(\mu)=K_\mu^{-1}\binom11,
 \quad
 r_1=e^{a(\theta_1-\theta_1^*(\mu))},\qquad
 r_2=e^{b(\theta_2-\theta_2^*(\mu))}.
 \tag{6.4}
$$


The inverse has positive entries because the two-dimensional matrix has positive diagonal, negative off-diagonal, and positive determinant. Therefore $\theta^*(\mu)>0$, and (6.1) gives $p_1=p_2=1$ at this equilibrium. The resistance laws are strictly PTC and smooth everywhere. A sufficiently small cycle around this equilibrium is contained in the physical rectangle $(0,\infty)^2$.

**Lemma H1 (linear crossing and nonzero cubic coefficient).** In the coordinates


$$
u=\sqrt a(\theta_1-\theta_1^*(\mu)),\qquad
 v=\sqrt b(\theta_2-\theta_2^*(\mu)),
$$


the Jacobian at the equilibrium is


$$
J_\mu=\begin{pmatrix}\mu&-\omega\\\omega&\mu\end{pmatrix},
 \qquad
 \omega=\frac{\sqrt{ab}(b-a)}{3(a+b)}>0.
 \tag{6.5}
$$


In the original-time planar radial convention, the cubic Hopf coefficient at $\mu=0$ is


$$
\ell_{\mathrm{rad}}=-\frac{2a^2+ab+2b^2}{72}\lt 0.
 \tag{6.6}
$$


*Proof.* Differentiating (6.1) in the logarithms of $r_1,r_2$ at $(1,1)$ gives


$$
H=\begin{pmatrix}2/3&-1/3\\-1/3&2/3\end{pmatrix}.
$$


The thermal Jacobian is $H\operatorname{diag}(a,b)-K_\mu$. Conjugation by $\operatorname{diag}(\sqrt a,\sqrt b)$ gives (6.5) using (6.2).

Here are explicit derivative data to make (6.6) reproducible. Set $U=\sqrt a\,u$, $V=\sqrt b\,v$. At the origin,


$$
\begin{aligned}
 \frac{36e^U}{(4+e^U+e^V)^2}
 ={}&1+\frac{2U-V}{3}
 +\frac{U^2-2UV-V^2}{12}\\
 &+\frac{-8U^3+3U^2V-6UV^2+V^3}{108}
 +O((|U|+|V|)^4).
 \end{aligned}
 \tag{6.7}
$$


Let $f,g$ be the nonlinear remainders in
$\dot u=-\omega v+f(u,v)$,
$\dot v=\omega u+g(u,v)$ at $\mu=0$. Their derivatives are


$$
\begin{array}{lll}
 f_{uu}=a\sqrt a/6,& f_{uv}=-a\sqrt b/6,& f_{vv}=-b\sqrt a/6,\\
 g_{uu}=-a\sqrt b/6,&g_{uv}=-b\sqrt a/6,&g_{vv}=b\sqrt b/6,
 \end{array}
 \tag{6.8}
$$


and


$$
f_{uuu}=-4a^2/9,\quad f_{uvv}=g_{uuv}=-ab/9,
 \quad g_{vvv}=-4b^2/9.
 \tag{6.9}
$$


The original-time radial coefficient formula is


$$
\begin{aligned}
 \ell_{\mathrm{rad}}={}&\frac{f_{uuu}+f_{uvv}+g_{uuv}+g_{vvv}}{16}\\
 &+\frac{f_{uv}(f_{uu}+f_{vv})-g_{uv}(g_{uu}+g_{vv})
 -f_{uu}g_{uu}+f_{vv}g_{vv}}{16\omega}.
 \end{aligned}
 \tag{6.10}
$$


The quadratic numerator on the second line is zero upon substitution of (6.8). The first line gives (6.6). Different normalizations of a complex Hopf eigenvector or of time change the numerical coefficient by a positive factor. For example, the convention in Kuznetsov [10] with normalized complex eigenvectors gives $2\ell_{\mathrm{rad}}/\omega$; the sign and nondegeneracy used here are the same. $\square$

**Proposition H2 (stable cycles and fixed-resource sharpness).** For every fixed $0\lt a\lt b$, the family (6.1)-(6.4) has, for all sufficiently small $\mu>0$, an orbitally asymptotically stable small periodic orbit with fundamental period $P_\mu$, where


$$
P_\mu\longrightarrow 2\pi/\omega\quad\text{as }\mu\downarrow0.
 \tag{6.11}
$$


To see this, the vector field and the equilibrium branch are smooth in $\mu$. Equations (6.5)-(6.6) give a simple imaginary pair, crossing speed $d\operatorname{Re}\lambda/d\mu=1$, and a strictly negative first cubic coefficient. The planar supercritical Hopf theorem [10] therefore applies. In its radial normal form, the leading equation is $\dot\rho=\mu\rho+\ell_{\mathrm{rad}}\rho^3+\text{higher-order terms}$, so the small cycle is on the $\mu>0$ side and is attracting. Its amplitude tends to zero and its angular rate tends to $\omega$, giving (6.11). Positivity of the equilibrium and of both bath conductances persists near zero; shrinking the parameter interval puts the whole cycle in $(0,\infty)^2$. This is an analytic existence and stability argument, not a conclusion inferred from numerical integration.

For prescribed $\kappa>1,\nu>0$, now choose


$$
a=\frac{3\nu}{2}(1+1/\kappa),\quad
 b=\kappa a=\frac{3\nu}{2}(1+\kappa),\quad k=\nu.
 \tag{6.12}
$$


Then $b/a=\kappa$, $\|W\|_2=k=\nu$, and


$$
K_\mu=
 \begin{pmatrix}\nu(1+1/\kappa)&-\nu\\-\nu&\nu(1+\kappa)\end{pmatrix}-\mu I.
 \tag{6.13}
$$


The bath conductances are $\nu/\kappa-\mu$ and $\nu\kappa-\mu$, both positive for sufficiently small $0\lt \mu\lt \nu/\kappa$. Crucially, $\kappa$, $\nu$, and


$$
\|Q\|_2=\omega=\frac{\nu(\kappa-1)}{2\sqrt\kappa}
 \tag{6.14}
$$


are constant along this family. Equation (6.11) proves that stable admissible periods approach $P_*$. Together with the lower bound, this completes R2. $\square$

The family changes the bath diagonal conductances and the resistance prefactors in (6.4); it does not keep the complete device fixed. The fixed voltage is not swept. The infimum is approached as a cycle shrinks to the Hopf equilibrium; no nonzero-amplitude cycle attaining equality has been asserted. For every $\kappa>1$ the construction works after redesign, but it does not assert that an arbitrary fixed device oscillates under arbitrarily small mismatch.

# 7. Local spectra and the exact canonical gradient boundary

Two supplementary conclusions help distinguish the global statement from weaker local claims.

**Proposition L1 (local imaginary-part bound).** At an equilibrium let $A=\operatorname{diag}(a_i)$, $C=\operatorname{diag}(c_i)$, and $H$ be as in E1. The linearization in temperature is


$$
J=C^{-1}(HA-K).
 \tag{7.1}
$$


Every eigenvalue satisfies $|\operatorname{Im}\lambda(J)|\le\|Q\|_2$, with (3.3) evaluated at the equilibrium. If $Q=0$ there, all eigenvalues are real, but they need not be negative.

*Proof.* The derivative of $C^{-1}$ multiplies the zero equilibrium residual, so (7.1) holds even for variable capacity. Conjugate by $S=(AC)^{1/2}$. The electrical part of $SJS^{-1}$ is
$\operatorname{diag}(\sqrt{a_i/c_i})H\operatorname{diag}(\sqrt{a_i/c_i})$, which is symmetric. Its skew part is exactly $Q$. For a normalized complex eigenvector $v$, the symmetric part contributes a real number to $v^*(SJS^{-1})v$, while the absolute imaginary part of $v^*Qv$ is at most $\|Q\|_2$. If $Q=0$, the similar matrix is real symmetric. $\square$

**Proposition C1 (canonical thermal potential).** The thermal one-form in the coordinates (3.1) is closed throughout $D$ if and only if


$$
K_{ij}\,[a_i(\theta_i)-a_j(\theta_j)]=0
 \quad\text{for every }\theta\in D,\ i\ne j.
 \tag{7.2}
$$


On each connected component of the mutual-heat graph with at least two vertices, this is equivalent to all $a_i$ being the same positive constant on their intervals. Isolated vertices have no such restriction. In this case the full transformed field is a gradient and has no nonconstant periodic orbit.

*Proof.* The thermal one-form pulls back to


$$
\sum_i a_i(\theta_i)(K\theta)_i\,d\theta_i.
 \tag{7.3}
$$


Its cross derivatives are $a_iK_{ij}$ and $a_jK_{ji}$, giving (7.2). On a nonzero thermal edge, fix $\theta_j$ and vary $\theta_i$ independently in the product domain; equality forces $a_i$ to be constant. Reversing the roles forces $a_j$ to be the same constant. Connectivity propagates it. Conversely these constant values make all cross derivatives equal. A potential is $a_*\theta^{\mathsf T}K\theta/2$ on each nontrivial component, and $\int^{\theta_i}a_i(s)h_i s\,ds$ on an isolated vertex. Subtracting this thermal potential from $\widehat{\mathcal E}$ gives a potential $\Psi$ with $F=\nabla\Psi$. Along a trajectory, $d\Psi/dt=|F|^2$; integrating over a period excludes nonconstancy. $\square$

This is a characterization of this canonical gradient representation. Failure of (7.2) does not prove a cycle exists or rule out every other Lyapunov function. Equality of sensitivities at one equilibrium only has the local spectral implication in L1; it does not establish the domain-wide condition in C1.

# 8. Verification, interpretation, and limits

The accompanying programs separately record exact symbolic residuals and floating-point diagnostics. The exact computations check the heating derivatives, coordinate cancellation on a finite mixed-source example, the two-state Jacobian, bath positivity identities, the Taylor coefficients, and the Hopf coefficient. Numerical integration illustrates stable cycles and convergence of their periods toward the analytic bound. Such finite computations neither prove the universal quantifiers of G2/R2 nor certify existence by interval arithmetic. The proofs above carry those claims. No Lean statements have been compiled for this manuscript.

The recorded symbolic run passes 64 finite checks. For a numerical illustration, fix $\kappa=4,\nu=1$, so $a=15/8,b=15/2$, $\omega=3/4$, and $P_*=8\pi/3$. The measured periods are:

| $\mu$ | Measured $P$ | $P/P_*$ |
|---:|---:|---:|
| 0.02000 | 8.5385653663 | 1.0192161637 |
| 0.01000 | 8.4560149832 | 1.0093624376 |
| 0.00500 | 8.4163162331 | 1.0046237484 |
| 0.00250 | 8.3968318166 | 1.0022979674 |
| 0.00125 | 8.3871774540 | 1.0011455628 |

Each parameter was integrated at two tolerances. All five runs met the stated final-12-cycle period and section-coordinate convergence criteria; the largest period difference after tightening tolerances was below $3.6\times10^{-12}$. These are empirical convergence diagnostics, not rigorous error bounds. The archived event file contains 3,248 section crossings from the ten integrations. The numerical evidence agrees with, but is not needed for, the analytic infimum proof.

![Numerical approach to the period frontier and representative stable cycles. The theorem supplies the lower bound; the displayed integrations are floating-point diagnostics.](figures/period_frontier.png)

The resource quantity $\nu$ measures mutual thermal coupling divided by heat capacity, not total bath damping. Increasing a bath conductance changes stability but does not create an antisymmetric derivative in these coordinates. The second resource is the spread of local logarithmic sensitivity. Their product controls circulation even when the symmetric electrical feedback is large. The exact-class infimum shows that the bound cannot be uniformly strengthened using only these two resource ceilings.

As a conceptual comparison, Ohga, Ito and Kolchinsky [11] derive a network-wide thermodynamic bound connecting Markov cross-correlation asymmetry and oscillatory coherence to cycle affinity. That work and the present result both identify a physical resource behind circulation and prove a sharp limitation. Their stochastic dynamics, measured quantities, and resources differ; our theorem neither extends their Markov theorem nor resolves its original conjecture. This comparison motivates the question of a physical speed limit rather than borrowing a novelty claim.

The principal practical limitations are explicit. There is no bound here for trajectories leaving the certified domain. Parameter uncertainty must be handled by valid upper bounds on that domain. Very small capacities or large sensitivity ratios can make the estimate weak. The ideal ballast is thermally excluded; an additional finite thermal state would require inclusion in the model and could change the resources. No distributed thermal limit, hysteretic phase transition, nonlinear mutual heat transfer, active feedback bias, experimental material fabrication, or noise robustness is established. Full texts of [1], [2], and [8] were not obtained in the present literature check; their abstracts or verified citations were used only within the access scope stated in the source record. The exact global resource frontier has not been found in the inspected sources, which is not a certificate of global priority.

# References

1. F. J. Elmer. *Limit cycles of the ballast resistor caused by intrinsic instabilities*. Zeitschrift für Physik B **87**, 377-386 (1992). DOI: [10.1007/BF01309291](https://doi.org/10.1007/BF01309291). Abstract inspected; full text unavailable in this check.
2. G. Storti-Gajani, A. Premoli and A. Brambilla. *Electrothermal stability of uniform arrays of one-port elements*. International Journal of Circuit Theory and Applications **37**, 67-85 (2009). DOI: [10.1002/cta.496](https://doi.org/10.1002/cta.496). Abstract and institutional metadata inspected; full text unavailable in this check.
3. R. N. Krikkis. *Electrothermal Instabilities in Barium-Titanate-Based Ceramics*. J **7**, 153-168 (2024). DOI: [10.3390/j7020009](https://doi.org/10.3390/j7020009).
4. Y. Zhang et al. *Collective dynamics and long-range order in thermal neuristor networks*. Nature Communications **15**, 6986 (2024). DOI: [10.1038/s41467-024-51254-4](https://doi.org/10.1038/s41467-024-51254-4).
5. I. Bonamassa et al. *Interdependent superconducting networks*. Nature Physics **19**, 1163-1170 (2023). DOI: [10.1038/s41567-023-02029-z](https://doi.org/10.1038/s41567-023-02029-z). Author manuscript: [arXiv:2207.01669](https://arxiv.org/abs/2207.01669).
6. J. A. Yorke. *Periods of periodic solutions and the Lipschitz constant*. Proceedings of the American Mathematical Society **22**, 509-512 (1969). DOI: [10.1090/S0002-9939-1969-0245916-7](https://doi.org/10.1090/S0002-9939-1969-0245916-7).
7. G. Herzog and P. C. Kunstmann. *Minimal periods for semilinear parabolic equations*. Archiv der Mathematik **122**, 559-573 (2024). DOI: [10.1007/s00013-024-01970-6](https://doi.org/10.1007/s00013-024-01970-6). In particular Theorem 1.4 and its proof in Section 6.
8. J. Mawhin and W. Walter. *A general symmetry principle and some implications*. Journal of Mathematical Analysis and Applications **186**, 778-798 (1994). DOI: [10.1006/jmaa.1994.1333](https://doi.org/10.1006/jmaa.1994.1333). Identified through [7]; original full text unavailable in this check.
9. J. P. Parker and D. Goluskin. *Computation of minimal periods for ordinary differential equations*. [arXiv:2510.13650v2](https://arxiv.org/abs/2510.13650), revised 23 June 2026. Preprint, not treated as a formally published flagship article.
10. Y. A. Kuznetsov. *Andronov-Hopf bifurcation*. Scholarpedia **1**(10), 1858 (2006), revision 90964. DOI: [10.4249/scholarpedia.1858](https://doi.org/10.4249/scholarpedia.1858). The planar coefficient and supercritical Hopf statement are used with the normalization explained in Section 6.
11. N. Ohga, S. Ito and A. Kolchinsky. *Thermodynamic Bound on the Asymmetry of Cross-Correlations*. Physical Review Letters **131**, 077101 (2023). DOI: [10.1103/PhysRevLett.131.077101](https://doi.org/10.1103/PhysRevLett.131.077101).
