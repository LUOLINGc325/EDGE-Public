# Gyrokinetic growth under magnetic shear, kinetic instability thresholds and the cost of moment bounds

目标读者为研究回旋动力学、无穷维谱与动理学矩方法的读者。

## 摘要

How reliably can a local mode or a finite collection of velocity moments predict the fastest growing disturbance of a plasma? We prove that constrained free-energy bounds converge to the positive spectral height on periodic and sheared magnetic field lines, with computable two-sided enclosures in an electrostatic Maxwellian model. On a family of strongly sheared lines that retains a fixed unstable local mode, the whole-line growth exponent is at most of order $L(1+|\log L|)$ as the shear length $L$ vanishes. On a single harmonic, a curved-field resonance survives at large temperature drive in a regime where a fluid quadratic predicts stability. Resolving this exponentially weak growth to fixed relative accuracy by unclosed Hermite–Laguerre constraints requires order $\gamma^{-2+o(1)}$ in the growth rate $\gamma$. For equal density and temperature drive at short wavelengths we determine both limiting kinetic cutoffs. One results from a collision of two real roots and the other from contact with the drift continuum. They delimit a finite band whose minimum wavenumber coefficient exceeds the fluid quadratic prediction by a factor greater than two.

## 精确命题

Theorem A concerns all finite sets of kinetic species satisfying (A1)–(A2) in the two spatial classes of A1. Its computational assertion uses the effective inputs in A6. Part B fixes a single spatial Fourier mode and magnetic drift scale. For all fixed $b,\tau>0$ and real $k,N$, a root with $\log\operatorname{Im}z=-cG+o(G)$ exists as $G\to+\infty$. With (B2.1), exactly one growing root exists for every $G\ge12$. For zero parallel streaming and $0 < b\le1/2$, B3 locates the large-drive density threshold between growth and strict absence of growing modes. In the window (B2.1), Theorem C gives the minimum ordered depth at each fixed relative tolerance greater than zero. Parts B and C concern the full local velocity law unless a cutoff or loss is explicitly specified.

Part D takes $k=0$, $N=G$ and both $b,G$ large. Equation (D.2) counts all growing roots away from two limiting thresholds. Equation (D.9) gives peak dimensional growth in the specified short-wave sector. Theorem E proves (C2)'s order exponent for the rectangular rows of A on the harmonic (B2.1). Theorem F gives a common finite order excluding any fixed positive growth for a sufficiently compressed response profile on a line without magnetic mirrors. F2 bounds the whole positive spectrum by $CL(1+|\log L|)$ for bounded drift coefficients and at least quadratic growth of each scaled Larmor parameter at infinity.

## 正文

### Background and structure of the argument

The physical free energy gives instantaneous bounds even when normal modes are a poor description of early transients. Helander and Plunk's bounds apply to a broader class including nonlinear effects. Costello and Plunk proposed constraining a linear energy maximization by additional eigenmode equations. Their discussion of arbitrarily many velocity rows and geometry along the field poses a limit question. Exact satisfaction of infinitely many equations does not by itself justify taking a limit of suprema. For example, on a cell with a constant local positive production direction, finitely many scalar linear tests on the entire space leave infinitely many spatial multiples of that direction. Part A uses velocity rows with values along the field, controls escaping sequences and supplies the finite estimates needed for certification. The comparison with general spectral computation is likewise specific. Rather than assuming an external bound that converts a small residual to a spectral distance for a nonnormal operator, we use transport compactness for the response and a finite count for existence. The argument uses established Hilbert space and analytic Fredholm theory.

Parts B and C address a different precision requirement in the same physical energy. Quasineutrality reduces one harmonic of (A2) with one kinetic species, constant coefficients and adiabatic response to B1 after absorbing the species weight into the field. In fact the squared prefactor of $J_0$ in A2 is then $1/(1+\tau)$. Part B uses this harmonic in isolation. Part C uses polynomial rows adapted to its drift and source. It does not assume that the two row families in A and C have equal complexity. Part E proves a separate matching theorem for the rectangular rows. Both cost theorems use the remote root asymptotics of B. Part D varies the Larmor parameter with the drive to identify the short-wave band. The independent field-line argument in A needs no local dispersion approximation. Part F returns to the spatial problem, where even a true local growth rate gives no uniform lower bound. A reader interested in shear may go directly from A to F, using the example in B2.

### A. From constrained growth to uniform spectral certificates on magnetic field lines

#### A1. Scope and claims

A linear electrostatic kinetic disturbance can concentrate at short parallel wavelengths, have a large real frequency, or move into a distant part of a sheared field line. An energy estimate on a fixed set of spatial modes need not detect those possibilities. We give bounds that retain the original positive free energy, permit an unrestricted distribution beyond the tested velocity moments, and control all three escapes.

We treat the collisionless, low-flow Maxwellian equations with finitely many kinetic species. Electrons may be kinetic. We use an arc-length coordinate $l$, with the following alternatives.

1. All coefficients have period $L$. We ask for the worst growth over the entire Bloch interval, including both endpoints (which are equivalent). This also describes the problem on the infinite periodic line.
2. On the real line the finite-Larmor-radius parameters $b_j(l)$ tend to infinity at both ends for every kinetic species. No periodicity is required. This is relevant when magnetic shear drives the perpendicular wave number to infinity. Drift coefficients may grow without bound along this line.

Take the spectral parameter $z$ with time factor $e^{-izt}$. For a kinetic evolution operator $A$ with generator $-iA$, write
$$
 g=\sup(\{0\}\cup\{\operatorname{Im}z:z\in\sigma(A)\}).
$$
In case 1 the energy equality is imposed within each fiber, then the supremum over phases is taken for both heights. Let $U_N$ be the supremum, including zero, of the heights allowed by the field-valued moment equations of orders $0,\ldots,N$ in both velocities and the exact energy identity, defined below. All positive parts here concern amplitude in the free-energy norm. The corresponding exponential rate of squared norm is twice as large.

**Theorem A (spectral and dynamical certification).** Under the coefficient and positivity assumptions in A2,

* $U_N\downarrow g$. For periodic coefficients this holds with the supremum over phases taken **before** the limit. For every fixed positive excess above $g$, finitely many retained velocity rows exclude all larger heights simultaneously.
* The positive part of the long-time operator-norm growth exponent equals $g$, including the infinite periodic-line evolution. In either geometry every $\epsilon>0$ admits a finite prefactor for the bound $e^{(g+\epsilon)t}$. This statement does not bound the prefactor uniformly as $\epsilon$ decreases.
* Under the effective input specification in A6, for every rational $d>0$ a finite algorithm returns rational $0\le l_* \le g\le u_*$ with $u_*-l_* < d$. The upper certificate uses finite necessary conditions on original-energy witnesses. The lower certificate, when positive, counts genuine characteristic values. Neither a simplicity assumption nor a lower bound on the distance to any unknown spectral point is required.

Thus a positive performance ceiling separated from the fastest growth can be checked without guessing a parallel box length, a frequency band or the number of unstable branches. We do not decide equality with a prescribed threshold, certify decay on the stable side, or assert a practical time bound for the exhaustive algorithm.

#### A2. Physical normalization and the free transport domain

Use $u_j=(2T_j/m_j)^{1/2}>0$, $x=v_\parallel/u_j$, $s=v_\perp^2/u_j^2$, and
$$
 d\mu=\pi^{-1/2}e^{-x^2-s}\,dx\,ds,\qquad -\infty < x < \infty,\quad 0 < s < \infty.
$$
Here $T_j$ is temperature. Put $C=\sum n_j e_j^2/T_j$ over all responding species, with signed charge $e_j$. An adiabatic species contributes only to $C$. For kinetic species write $h_j=\sqrt{n_jT_j}\,h_j^{\mathrm{phys}}/F_{Mj}$, $\phi=\sqrt C\,\delta\varphi^{\mathrm{phys}}$, where $F_{Mj}d^3v=n_jd\mu$ after gyrophase integration. Define
$$
 q_j=e_j\sqrt{\frac{n_j}{T_j C}}J_0(\sqrt{2b_j(l)s}),\quad
 b_j=\frac{k_\perp^2u_j^2}{2\Omega_j^2},\quad
 (Q\phi)_j=q_j\phi,\qquad \Omega_j=e_jB/m_j .
$$
The underlying spaces are the sum of kinetic $L^2(B^{-1}dl\,d\mu)$ spaces and the scalar field space $L^2(B^{-1}dl)$. Use inner products linear in the second argument. Quasineutrality gives $\phi=Q^*h=\sum_j\int\bar q_j h_j\,d\mu$. Thus the entropy norm squared minus the electrostatic response is
$$
 \|h\|^2-\|\phi\|^2=\langle h,Ph\rangle,\qquad P=I-QQ^* .
$$
Overall factors common to the energy and production cancel. Require
$$
 \sup_l\sum_j\|q_j(l,\cdot)\|_\mu^2\le1-\delta,\qquad 0 < \delta\le1.
 \tag{A1}
$$
A positive adiabatic fraction suffices. With all species kinetic this holds, for example, when one positive-weight species has $b_j$ bounded below by a positive constant, by continuity, strict $|J_0(t)| < 1$ for $t>0$, and decay at infinity. We exclude loss of coercivity.

The following is the differential form of the electrostatic equations in [Geodesic extended modes in low magnetic shear tokamaks and stellarators, §2.1, (2.14)–(2.22)](https://doi.org/10.1017/S0022377826102293), with its signed frequencies and the arc-length derivative at fixed energy and magnetic moment expressed in local velocities. Specifically, $x^2+s$ and $s/B$ are invariants of streaming. Together with $\dot l=u_jx$ these give $\dot s=u_jxs(\log B)'$ and $\dot x=-u_js(\log B)'/2$, extended through $x=0$. Write
$$
 \begin{split}
 V &= x\partial_l+(\log B)'(-s\partial_x/2+xs\partial_s),\\
 T_j^0&=-iu_j V+M_j,\qquad M_j=\kappa_{1j}(l)x^2+\kappa_{2j}(l)s,\\
 W_j&=w_j+w_j^T(x^2+s-3/2).
 \end{split}
$$
Here $M_j$ is the real magnetic drift frequency, with curvature and magnetic-strength terms, and $W_j$ the real density and temperature drive. Densities, temperatures and the signed $w_j,w_j^T$ are constant along the line. Substitution of the normalization into the response equation with source $(z-W_j)e_j F_{Mj}J_0\delta\varphi^{\mathrm{phys}}/T_j$ gives
$$
 (z-T)h=(z-W)Q\phi,\qquad
 zPh=(T-WQQ^*)h,\qquad A=P^{-1}(T-WQQ^*).
 \tag{A2}
$$
Here $T$ denotes free transport with real drift, realized below. The mathematical class allows real smooth drift coefficients, smooth positive $B$ with upper and positive lower bounds, and smooth nonnegative $b_j$, all obeying the chosen spatial alternative. A physical equilibrium imposes further relations between these coefficients. The theorem only needs the displayed ones. The full velocity space is retained, including particles turning in magnetic wells. On the line the solution convention is finite energy and the transport resolvent in the upper half-plane. In particular no artificial reflecting ends are introduced.

The divergence of $V$ for Lebesgue measure is $x(\log B)'$, canceled by differentiating $B^{-1}$; the Maxwellian is invariant. The smooth flow of $u_jV$ on $s>0$ is complete: the speed is bounded on each fixed energy shell, and $s/B$ is constant and positive. On each finite trajectory segment the phase integral of $M_j$ is finite. Pullback along the backward flow times the phase $e^{-i\int M_j\,dt}$ along the segment defines a strongly continuous unitary group (check continuity first on smooth compact supports and then by density). Its self-adjoint frequency operator extends $T_j^0$. In the periodic fiber use periodic representatives and add $u_j\theta x$ to $M_j$, $|\theta|\le\pi/L$, from the phase $e^{i\theta l}$. This term also enters only in the real phase. In the following, the letter $T$ includes this term when appropriate.

Smooth test functions compactly supported in the open velocity domain and, on the line, in space, periodic in a cell, are a graph core. Indeed this dense class is invariant under the group, with support in a common compact set on bounded time intervals for each original test. For a smooth time mollifier of compact support, convolving a group orbit maps the Hilbert space boundedly to the generator domain in graph norm by differentiating the mollifier. On the stated tests the convolution is again such a test by smooth dependence on the flow. Approximate arbitrary initial data first for a fixed mollifier; shrinking the mollifier for data in the generator domain then gives graph approximation. The resolvent for $\operatorname{Im}z>0$ is the backward-orbit integral $-i\int_0^\infty e^{izt}e^{-itT}dt$. This selects the past response for passing particles and propagates through turns with a single flow. No assertion about pointwise traces of arbitrary $L^2$ data at a separatrix is needed.

After multiplying both fields and distributions by $B^{-1/2}$, use flat spatial measure throughout. The streaming expression in brackets becomes $V+x(\log B)'/2$, since the inverse multiplication is by $B^{1/2}$. All pointwise charge maps are unchanged. Let $H_p,L_k$ be orthonormal real Hermite and Laguerre polynomials in their respective marginal measures, $H_0=L_0=1$. Products $H_p L_k$ times smooth compactly supported spatial functions (or Fourier tests on the cell) are also a graph core. Here are details to handle the unbounded coefficients. Each such product is in the domain by cutting it off smoothly in the invariants $x^2+s$ and $s/B$, bounding the former above and the latter away from zero, then taking the cutoffs to one. No streaming derivative falls on these cutoffs. For a smooth compactly supported test in the first core, repeated integration by parts with
$$
 -\tfrac12\partial_x^2+x\partial_x,\qquad
 -s\partial_s^2+(s-1)\partial_s
$$
gives coefficients decreasing faster than any power of $1+p+k$, also for its spatial derivative, uniformly on its compact spatial support. The two polynomial eigenvalues are $p,k$. Multiplication by $x,s$ has tridiagonal coefficients of size $O(\sqrt{1+p}),O(1+k)$. The operator $\partial_x$ lowers order with coefficient $\sqrt{2p}$ and $s\partial_s L_k=k(L_k-L_{k-1})$ for the standard Laguerre sign. Thus all terms of transport converge in norm for the polynomial sums. Their differential limits are identified on compact supports by distributional convergence. Fourier approximation in the cell converges with the needed first derivative. This proves the core claim.

Finally $WQ$ is bounded since the velocity factors have finite Maxwellian moments and $J_0$ is bounded. The domain of $A$ is ${\mathrm{Dom}}\,T$. In free-energy coordinates $P^{1/2}h$ its free part is $P^{-1/2}TP^{-1/2}$, self-adjoint on the inverse image of ${\mathrm{Dom}}\,T$: testing the adjoint against $P^{1/2}v$, $v\in{\mathrm{Dom}}\,T$, gives exactly that domain. The remaining perturbation is bounded with norm at most $\delta^{-1}\|WQ\|\|Q\|$. Thus the evolution exists and has a common exponential bound for all phases.


#### A3. Moment witnesses and the real-frequency barrier

A witness has $\|h\|=1$, $\phi=Q^*h$, $y=\operatorname{Im}z>0$ and satisfies
$$
 \langle (\bar z-T)f,h\rangle
 =\langle f,(z-W)Q\phi\rangle,\qquad
 y\langle h,Ph\rangle=-\operatorname{Im}\langle h,WQ\phi\rangle .
 \tag{A3}
$$
The first equation is tested in each species against $H_pL_k$, $0\le p,k\le N$, times **every** smooth spatial test as in A2. The identity is imposed once on the whole distribution. There is no assumption on the untested residual. The exact eigenvectors are admissible by self-adjointness of $T$. We give estimates also for genuine normalized approximate solutions with
$$
 \mathcal L(z)h=(zP-T+WQQ^*)h=f_0,\qquad \|f_0\|\le d_0,
 \tag{A4}
$$
where the right side adds $\langle f,f_0\rangle$ in the row and $\operatorname{Im}\langle h,f_0\rangle$ in the energy relation. For witnesses take $d_0=0$ with rows restricted.

Fix a positive test level $\epsilon$, a known $K\ge\max(1,\|WQ\|)$, and $d_0\le\min(1,\epsilon\delta/2)$. On $y\ge\epsilon$,
$$
 y\le Y=(K+1)/\delta,\qquad
 \|\phi\|\ge b_*=\epsilon\delta/(2K).
 \tag{A5}
$$
If these inequalities are impossible there is nothing to exclude. On the line choose a smooth real $\chi\in[0,1]$, compactly supported, equal to one on a central interval outside which $\sup\|q(l)\|_\mu\le b_*/2$ (the velocity norm includes all species). This is possible by dominated convergence and decay of $J_0$ for large argument. On a cell set $\chi=1$. Put $v=\chi h,\ F=\chi Q\phi$, and work on a periodic box containing the support with an open buffer, or the original cell. Then
$$
 \operatorname{Re}\langle v,F\rangle-\|F\|^2
 =\|\chi\phi\|^2-\|Q\chi\phi\|^2
 \ \ge D_*=\delta b_*^2/4 .
 \tag{A6}
$$
The same inequality holds on a cell uniformly in the Bloch phase. In particular it is legitimate to localize even though the original energy identity is global.

Use normalized Fourier coefficients in the box with wave numbers $n=2\pi m/L_{\mathrm{box}}$, $m\in\mathbb Z$. Write $T=-iu_jx\partial_l+S_j$, with all other terms in $S_j$, including the phase term. For any retained velocity polynomial $G$ of species $j$, the velocity pairing $[G,v_j]=\int\bar G v_jd\mu$ satisfies
$$
 z[G,v_j]_n-n u_j[xG,v_j]_n
 =z[G,F_j]_n+R_{G,n},\qquad
 \|R_G\|_{\ell^2}\le B_G ,
 \tag{A7}
$$
where $n u_j$ denotes multiplication. For example take
$$
 B_G=\sup_{l\in{\mathrm{supp}}\chi}\|S_j(l)^\dagger G\|_\mu
       +u_j\|\chi'\|_\infty\|xG\|_\mu
       +(K+1)\|G\|_\mu .
$$
The dagger is the velocity adjoint with $l$ held fixed. Its polynomial expression follows from integration by parts; $s\partial_s$ gives no boundary term. Indeed the remainder consists of the tested $S_j v_j$, $+iu_jx\chi'h_j$, $-W_jF_j$ and $\chi f_{0,j}$. This derivation on weak tests only moves velocity derivatives onto polynomials and uses Parseval. It does not bound the norm of $xh$, or assume a uniform bound for all orders.

**Finite angular inequality.** For any $u>0,\eta>0$, some integers $J,C_0$ work for all real $a,c$ with $a^2+c^2=1$. Let $X$ be the Hermite matrix of multiplication by $x$, $m\in\mathbb C^{J+2}$, $f\in\mathbb C$, and
$$
 E=\Pi_{0:J}\big[(aI-cuX)m-af e_0\big].
$$
Only the displayed input coordinates are used. Then
$$
 \operatorname{Re}(\bar m_0 f)-|f|^2
 \le \eta(\|m\|^2+|f|^2)+C_0\|E\|^2 .
 \tag{A8}
$$
In fact the same choice works on any compact positive interval of speeds. If this failed, take $C_0=J\to\infty$ and violating vectors normalized by $\|m\|^2+|f|^2=1$, padding by zeros. Take subsequences so the scalar data and speeds converge, and $m$ converges weakly. Each fixed row of $E$ tends to zero by the bounded left side. The limit function satisfies $(a-cux)m=af$ in the velocity variable: polynomials are a core for multiplication by $x$, by the same compact test approximation as in A2. When $ac\ne0$, a nonzero right side gives a nonintegrable squared pole at $a/(cu)$, so $m=f=0$. If $a=0$ then $m=0$; if $c=0$ then $m=f$. In every case the limiting left side is nonpositive, whereas the violating sequence has left side greater than $\eta$. This proves (A8).

Project $F$ in $s$ onto orders through $k_0$ with omitted norm at most $D_*/4$, uniformly over $\|\chi\phi\|\le1$. This is possible by compactness of the $q$ profiles on the box. There is only the zeroth Hermite component of $F$. Choose $\eta\le D_*/8$. For $|\operatorname{Re}z|>0$ put
$$
 r_n^2=(\operatorname{Re}z)^2+n^2,\quad a=\operatorname{Re}z/r_n,\quad c=n/r_n .
$$
Apply (A8) for each species, wave number and retained Laguerre row $k\le k_0$, taking $m$ from $v$ and $f$ from $F$. By (A7),
$$
 \sum\|E\|^2\le \frac{D_J^2}{|\operatorname{Re}z|^2},\qquad
 D_J=\left(\sum_j\sum_{k\le k_0,\,p\le J} B_{H_pL_k,j}^2\right)^{1/2}+2Y ,
 \tag{A9}
$$
where the sum over $j$ is over all species. The last term pays for $iy(v-F)$. Summing (A8), the omitted cross term costs at most $D_*/4$, and the omitted negative square can be dropped. Thus
$$
 D_*\le D_*/4+2\eta+C_0D_J^2/|\operatorname{Re}z|^2 .
$$
Consequently $|\operatorname{Re}z|\le R$ for any $R>\sqrt{2C_0/D_*}D_J$. This uses only the rows through $N_0=\max(J,k_0)$. It includes all real parallel phase velocities, even those diverging with the frequency.

#### A4. Spatial compactness and the spectral problem

For bounded $|z|\le Z$, any fixed velocity polynomial $G$ can be approximated in velocity norm by $xP_1$, $P_1$ polynomial. Indeed the orthogonal complement of $x$ times polynomials is the kernel of the adjoint of multiplication on its polynomial core, and the zero set of $x$ is null. From (A7) with test $P_1$,
$$
 \left(\sum_{|n|>M}|[G,v_j]_n|^2\right)^{1/2}
 \le\|G-xP_1\|_\mu+
 \frac{2Z\|P_1\|_\mu+B_{P_1}}{u_j M}.
 \tag{A10}
$$
The cost of reducing the first term is more retained velocity rows. We use this in two ways.

First, along a sequence of witnesses with $N\to\infty$, take a weakly converging subsequence of the normalized $h$. For the fixed $\chi$, each low velocity moment of $v$ converges strongly in spatial norm by (A10) and convergence of its finitely many low Fourier coefficients. Approximating $q(l)$ uniformly in velocity norm on the box by finitely many polynomial rows with bounded spatial coefficients shows that $\chi Q^*h$ converges strongly. This follows by multiplying the strongly converging moments by these coefficients and bounding the leftover operator by the uniform profile error. The lower bound $\|\chi Q^*h\|\ge b_*/2$ persists in the limit. For periodic problems also take a converging subsequence of phases. The $z$'s have a convergent subsequence by A3. In every fixed row the equation passes to the limit: variation in the phase multiplies a fixed test by a multiple of $x$, and all other pairings use fixed Hilbert vectors. By the core property the limit belongs to ${\mathrm{Dom}}\,T$ and solves (A2). This proves that positive limiting heights are genuine eigenmode heights even for projected witnesses.

Second, for $R_T(z)=(z-T)^{-1}$, both
$$
 Q^*R_T(z),\qquad (WQ)^*R_T(z)
 \tag{A11}
$$
are compact for $|\operatorname{Im}z|\ge\epsilon,\ |z|\le Z$, with a common finite-rank **output** approximation to any accuracy in this region and for all phases. Indeed for $h=R_T(z)f,\ \|f\|\le1$, use $\|h\|\le1/\epsilon$. In (A7) set $F=0$, replace $K+1$ by $1$, and divide the first two terms of $B_G$ by $\epsilon$. In (A10) multiply the first term by $1/\epsilon$ and replace $2Z$ by $Z/\epsilon$. The same profile argument applies to $q$ and $Wq$ on each box. Outside increasing intervals on the line both profile norms tend uniformly to zero, by the Bessel decay and Maxwellian polynomial majorants. Thus after enlarging the box the omitted field output in norm is arbitrarily small. The approximants take values in finite spans of spatial coefficient functions times box Fourier modes, extended by zero outside. The same argument works at $\bar z$, essential for controlling input tails.

Write the pencil on the field as
$$
 D(z)=I-\mathcal K(z),\quad
 \mathcal K(z)=Q^*R_T(z)(z-W)Q .
 \tag{A12}
$$
It is analytic in the upper half-plane and $\mathcal K$ is compact. Solving $\mathcal L(z)h=f$ amounts to solving $D(z)\phi=Q^*R_T(z)f$ and then $h=R_T(z)[f+(z-W)Q\phi]$. A nonzero field null vector gives a nonzero kinetic solution by this formula. Conversely a kinetic null vector with zero field would vanish by self-adjointness. The compact Fredholm alternative proves invertibility whenever no eigenvector exists. The high imaginary region is invertible by (A5) and this alternative. Analytic Fredholm theory now gives isolated positive-height spectral points of finite multiplicity in each individual geometry or fiber.

The lower bound $U_N\ge g$ in a fiber or on the sheared line follows from (A3) and this characterization. The preceding weak-limit argument gives the reverse limit inequality: an excess bounded away from zero would yield a sequence of witnesses and then a genuine eigenvalue with that excess. Nested tests give monotonicity. No restriction on the number of distinct branches in the union over phases is needed.

#### A5. Uniform growth in time

For each $s_0>g$, the inverse of $\mathcal L(z)$ is uniformly bounded on $y\ge s_0$, simultaneously over the periodic phases if present. Otherwise there would be normalized $h\in{\mathrm{Dom}}\,T$ with $\|\mathcal L(z)h\|\to0$ there, since we already have invertibility. Apply (A4)–(A10) with $\epsilon=s_0$; all the rows are now available. The same nonzero weak limit solves the excluded problem. Since $z-A=P^{-1}\mathcal L(z)$, these estimates are also uniform for the resolvent of $A$ in the equivalent energy norm.

For clarity, on the infinite periodic line the spatial Floquet transform is the Fourier series of translates by $mL$ with the cell phase removed. Parseval makes it unitary with normalized phase measure. The free group decomposes into the stated fiber groups: translation commutes with the full flow and phase, and applying the series to a compact test gives the additional factor from the displacement, precisely the phase term $u_j\theta x$ in $T$. Multiplication operators $P,WQQ^*$ act fiberwise. Equivalently one can apply the transform on compact tests and use the core and self-adjointness for $T$. The fibers are measurable, as follows from their explicit flows and strong continuity of the free resolvents in phase. Products and inverses on the resolvent set in (A12) are measurable as well; for example inversion of bounded invertible operators can be approximated strongly via $(D^*D+\lambda I)^{-1}D^*$ as $\lambda\downarrow0$, using polynomial approximation for fixed $\lambda$. The uniform inverse bound therefore gives an inverse on the line. Conversely any fiber eigenvector can be approximated in its transport graph by a periodic smooth test. Viewed in neighboring fibers that test still has small residual since its $x$ moment in norm is finite. Multiplication by a normalized indicator of a sufficiently short phase interval produces unit approximate solutions in the direct integral. Hence no extremal growth from a measure-zero choice of phase is lost.

The Hilbert-space Gearhart–Prüss resolvent criterion applied to the generator $-iA$ gives growth bound at most $g$ by shifting to any $s_0>g$. This is the half-plane criterion, not a deduction from a bound at one point. For the supremum of the fiber evolution norms the same conclusion follows by applying the criterion to a Hilbert direct sum of fibers: if the uniform estimate at a given excess failed, take a countable sequence violating every prefactor. The common crude group estimate ensures strong continuity on that sum; the uniform inverse bounds give the contradiction at a smaller excess. The reverse positive-part inequality follows from the spectral bound or the fiber eigenvectors. Submultiplicativity gives the long-time logarithmic norm limit. This proves the dynamical claim without assuming completeness of unstable plus continuum modes.


#### A6. Effective inputs and a finite exclusion certificate

By computable data we mean the following. All scalar inputs, including signed charges and drive coefficients, are supplied by certified rational enclosures at requested precision, with positive lower bounds where used in divisors. We are given $L$ in the cell case, a lower bound in (A1), the species constants, bounds on $B,B^{-1}$, and uniform rational polynomial or interval approximations on every requested compact spatial interval for $B,B'$, the drift coefficients and $b_j$. Such approximations must include effective uniform error control, for instance through moduli of continuity and pointwise enclosures. Periodic approximations use a rescaled unit cell for general L. Smoothness as assumed above is a mathematical promise. On the line also supply $R(A_0)$ such that all $b_j(l)\ge A_0$ for $|l|\ge R(A_0)$. A computable tail bound directly for $q,Wq$ suffices instead. These are requirements on the prescribed geometry and plasma parameters, not on its spectrum. The effective arguments below are existence algorithms using certified arithmetic; their size may be very large.

We explain how to carry out all approximations in A3–A4 with finite bounds.

1. Maxwellian moments are Gaussian moments times factorials. A global upper bound for $K$ follows by $|J_0|\le1$. The velocity profile $q$, and $Wq$, are effectively approximable on a compact spatial box, uniformly there in velocity norm. For example expand $J_0(\sqrt{2bs})=\sum_{k\ge0}(-bs/2)^k/(k!)^2$. If $b\le B_0$, the $k$-th term in norm is bounded by $(B_0/2)^k\sqrt{(2k)!}/(k!)^2$; multiplication by $W$ costs at most a known constant times $1+k$ by the same moments. The ratios eventually lie below $1/2$ with an effective cutoff. Converting the polynomial to orthonormal coordinates is finite. For tail estimates one can avoid special-function asymptotics: the arcsine integral representation $J_0(t)=\pi^{-1}\int_{-1}^1 e^{itr}(1-r^2)^{-1/2}dr$ gives $|J_0(t)|\le 8/\sqrt{t}$ for $t\ge1$ by removing end pieces of length $1/t$ and integrating by parts on the two monotone halves of the remainder. Each end integral is at most $2/\sqrt t$; each middle half costs at most $2/\sqrt t$ before the factor $1/\pi$. The same loose bound holds for $0 < t < 1$. Its square against $1+|W|^2$ yields a computable constant times $b^{-1/2}$, using the integrable weight $s^{-1/2}$. This supplies the line cutoff for either profile. A smooth cutoff with explicit derivative bound can be built by integrating a normalized smooth bump on a unit interval. Cover its support by a larger rational box.
2. For (A8) choose rational $\eta>0$, enclose the finitely many speeds in a compact rational positive interval, and enumerate $J=C_0=1,2,\ldots$. Real quantifier elimination tests the universal polynomial inequalities in $a,c,u$ and real and imaginary parts of the finite vector. Hermite multiplication uses only algebraic entries $\sqrt{(p+1)/2}$. The compactness proof establishes termination even on this enlarged speed interval. The $B_G$ bounds require only local bounds on the displayed coefficients, the phase and polynomial moments. Choose outward rational upper bounds in A7–A9. For (A10) enumerate polynomials until the strictly requested error for $G-xP_1$ holds, using Maxwellian inner products. A rational spatial frequency cutoff then suffices. One may take a larger integer number of modes from a lower bound on $2\pi/L_{\mathrm{box}}$.
3. We detail a useful finite-rank operation. Suppose $\|h\|\le H$ and (A10) or its resolvent version is available. For output with profile $q$ or $Wq$, multiply the distribution by $\chi$. Replace the profile on its support by a sum $\sum_i a_i(l)G_i$ with uniform error less than $\xi/(3H)$. Replace each spatial moment of $\chi h$ by finitely many Fourier coefficients so that the sum of its error times $\|a_i\|_\infty$ is below $\xi/3$. The resulting output is a finite sum of explicit spatial functions times scalar inner products of $h$ with known $L^2$ vectors (the velocity tests times the box Fourier functions and $\chi$). All coefficients, norms and these analysis vectors are computable. Projecting the output onto a finite orthonormal family of step functions on the box incurs arbitrarily small further error. Indeed each of the finitely many profile-times-Fourier functions can be approximated in $L^2$ by step functions with a common mesh, and its multiplier has magnitude bounded by $H$ times the analysis vector norm. Thus the combined error can be kept below $\xi$. On the line extend by zero. Where the unlocalized field is needed, add the exterior tail cost separately. All such estimates are uniform over the indicated witnesses once the maximum of the finitely many required row orders is reached.

**Upper procedure.** Fix a positive rational $t$ and test $y\ge t$. If the test height exceeds a certified upper bound from (A5), exclusion is immediate. Otherwise use $\epsilon=t$ and A3 to get a compact rectangle containing all possible witnesses past the required order. Enlarge endpoints outward using rationals, keeping the lower height $t$. For a Bloch phase use $\theta=(\pi/L)\beta,\ -1\le\beta\le1$. Use step 3 on the localized charge $\chi Q^*h$, to error $< b_*/8$ with $b_*$ rounded down if needed. Obtain a fixed finite-rank map $F_0$ with
$$
                  \|F_0 h\|\ge 3b_*/8 .
 \tag{A13}
$$
This condition, proved for the entire candidate region, is the additional information needed when switching from field equations to scalar tests. The original field equations are infinite in the spatial variable.

For precision on the implementation, choose a computable orthonormal kinetic basis consisting of velocity polynomials times cell Fourier functions, or in the line case Fourier functions supported on successive unit intervals with disjoint interiors. Include every species. This basis is used only for the coordinates of $h$; its discontinuous members need not be transport tests. The computable core tests are velocity polynomials times Fourier functions in a cell. On the line take compactly supported smooth cutoffs equal to one on successively larger intervals, times trigonometric polynomials on a larger box, with rational complex coefficients. They approximate every smooth compactly supported spatial test with its first derivative by periodic smooth extension and Fourier approximation followed by the cutoff. These countable families are graph dense by A2. For each test the residual row has the form of a finite sum of scalar products with computable Hilbert vectors, with multipliers affine in $z,\beta$. This follows directly from A2–A3, including $QQ^*$ and the bounded product $WQ$; the tests have compact spatial support on the line. Norms and basis coefficients of the vectors can be approximated from the compact coefficient and velocity estimates above.

At stage $m$, approximate the first $m$ residual rows and all components of $F_0$ in finitely many basis coordinates to uniform absolute error $< 2^{-m}$ per row and $< 2^{-m}$ in output norm for $F_0$, on $\|h\|\le1$ and the entire rectangle and phase interval. To do so bound the squared norm of each unprojected vector minus its finite coefficient square sum by interval enclosures, increasing the projection and precision until the bound is small enough. Then approximate the finite coefficients by rationals allowing for the bounded multipliers. This search terminates by Parseval. Enforce on the finite coordinates
$$
 \|\mathbf h\|\le1,\quad
 |\text{approximated row}|\le 2^{-m},\qquad
 \|\text{approximated }F_0\mathbf h\|\ge b_*/4
 \tag{A14}
$$
for $2^{-m} < b_*/8$, with $b_*$ a fixed rational lower bound. This is a finite real-algebraic existence test including the continuous variables $z,\beta$; square the nonnegative inequalities. Use at least as many field rows as were needed for A13 and for the selected tests. A true witness at that order would project to feasible coordinates. Hence an empty test certifies $g\le t$, as well as exclusion at that order.

If $t>g$ and the search never terminates, pad the finite solutions by zeros in the Hilbert basis. They have a weakly convergent subsequence, with convergent frequency and phase. Each fixed exact row tends to zero. The limit is nonzero by the finite rank of $F_0$ and (A14). The graph core then gives an eigenvector at height at least $t$, a contradiction. No step equates padding a relaxed sequence for a compactness argument with a closure imposed on the unknown distribution.

#### A7. Positive lower certificates, multiplicities and termination

Fix one geometry or one fiber. Take any compact rational rectangle $\mathcal B$ in $y\ge\epsilon>0$, with $|z|\le Z$. We describe finite tests that never report an unsupported positive lower bound and eventually recognize any such rectangle whose boundary contains no singularity and whose interior contains a characteristic value.

**Two-sided compression.** For any positive rational $\alpha$, construct a finite field projection $P_b$ onto step functions as in A6 so that
$$
 \|\mathcal K(z)-P_b\mathcal K(z)P_b\| < \alpha
       \quad(z\in\mathcal B).
 \tag{A15}
$$
Indeed, for the left tail apply (A11) and A6 step 3 to $Q^*R_T(z)$, paying a factor $Z\|Q\|+K$ for the source. For the right tail use
$$
 \mathcal K(z)^*=[\bar z Q^*-(WQ)^*]R_T(\bar z)Q
$$
and the same procedure. Arrange both errors below $\alpha/2$ on a common box with a common step refinement, extending by zero on the line. The orthogonal projection is at least as accurate as the exhibited output approximation. This proves (A15) with a computable rank independent of $z$ in the rectangle. The adjoint calculation avoids a nonuniform assumption on how an arbitrary input field projects.

**Matrix entries without solving an infinite system exactly.** At a rational complex point $\zeta$ on the boundary and for a basis field $e$ of the compression, enumerate finite combinations $v$ of the graph core with rational complex coefficients until
$$
          \|(\zeta-T)v-(\zeta-W)Qe\| < \lambda
$$
is verified by upper enclosures. Use dovetailing over candidates and enclosure precisions. The residual is computable by compact support, the polynomial moments and the Bessel expansions. Existence follows from self-adjointness and graph density. Thus $v$ differs from the true inverse response by at most $\lambda/\epsilon$. Apply $P_b Q^*$, then round entries, making the total matrix error as small as requested by the Frobenius bound. The derivative of the true response has the uniform estimate
$$
 \|\mathcal K'(z)\|\le
 \|Q\|\left[\epsilon^{-2}(Z\|Q\|+K)+\epsilon^{-1}\|Q\|\right].
 \tag{A16}
$$
The first term uses the derivative of the resolvent and the second the explicit $z$ in the source. This bound also holds after compression. A rational piecewise-linear interpolation of vertex matrices on a fine subdivision of the four edges now gives a closed continuous loop $B(z)$ on the finite field subspace, extended by zero on its complement, with
$$
              \|\mathcal K(z)-B(z)\| < \sigma
              \quad(z\in\partial\mathcal B).
 \tag{A17}
$$
For instance take $\sigma=2^{-m}$, compression, vertex and interpolation errors each below $\sigma/3$. The interpolation error for exact vertices is bounded by the mesh length times (A16).

**Boundary test.** Require $\sigma < 1/4$ and the smallest singular value of $I-B(z)$ on the finite subspace to exceed $2\sigma$ everywhere on the boundary. This is decidable by real-algebraic positivity over each segment. Retain a nonempty field subspace even for coarse accuracies. On its orthogonal complement $I-B=I$. Compute the integer winding around zero of the finite determinant on the positively oriented boundary. For example the determinant is a complex polynomial of the real segment parameter with rational real and imaginary coefficients. Choose a rational direction avoiding vertex values and tangencies, isolate real polynomial roots of the rotated imaginary part on each open edge and count oriented crossings of the positive ray. A segment of constant argument excludes only one line. For every other segment the derivative of the argument has a nonzero polynomial numerator and hence only finitely many exceptional directions. This supplies a terminating choice without a numerical phase-unwrapping convention.

Here is why the winding counts true singularities although the interpolated loop is not analytic. Put $P_c=I-P_b$. The block $I-P_c\mathcal K(z)P_c$ on the complement is analytically invertible throughout the rectangle by (A15), with $\alpha < 1$. The finite Schur complement $S(z)$ of this block in $I-\mathcal K(z)$ is analytic, and singular precisely when the full operator is singular. On the boundary join $B(z)$ to $\mathcal K(z)$ linearly. The complementary block remains invertible by (A15); the entire boundary operator stays invertible by (A17) and the singular-value test. Its finite Schur determinants thus give a homotopy from $\det(I-B)$ on the finite subspace to $\det S$, avoiding zero. By the scalar argument principle the winding counts the zeros of $\det S$ with orders. A positive result proves existence in the interior, including when distinct zeros coalesce. No labeling of branches is used.

If the true boundary is invertible, its inverse norm has a finite maximum by continuity. Eventually (A17) makes the singular-value test succeed, even as the dimension changes. Thus the test detects interior eigenvalues in every isolating rectangle. In the Bloch problem enumerate rational normalized phases $\beta$, including endpoints. To justify this step, $R_{T_\theta}(z)$ is strongly continuous in phase at each fixed nonreal $z$. For inputs of the form $(z-T_{\theta_0})v$ with $v$ in the common smooth core, the resolvent difference tends to zero by the bound on $(\theta-\theta_0)u_jxv_j$; density and the common inverse bound extend the conclusion. Now (A15) is uniform in phase, and each fixed compression is continuous by this strong continuity. Hence the field operator is norm continuous, uniformly on compact contours by (A16). For a small phase change the same complementary block and a boundary homotopy preserve the zero count. Therefore every strictly smaller target height than a positive fiber eigenvalue can be crossed at a rational normalized phase. This argument does not require an eigenvalue branch differentiable in phase.

**Combination.** Begin with lower bound zero and a rational upper bound from (A5) or the crude group estimate. Dovetail the exclusion searches for all positive rational $t$ with the lower searches on all such rectangles, phases and precision levels. Lower the upper bound when an exclusion succeeds; raise the lower bound to the bottom height of any positively counted rectangle if larger. Every rational $t>g$ is eventually certified as an upper bound. For any $0 < t < g$, some fiber or line eigenvalue lies higher, and an isolating rectangle above $t$ exists by discreteness in that problem. A lower bound above $t$ is then eventually found. If $g=0$, no lower search is needed to meet an absolute tolerance. This proves termination for every prescribed width and completes Theorem A.

#### A8. What is certified

The preceding upper and lower calculations answer different questions about the same kinetic system. An upper certificate excludes every distribution consistent with enough field moments and the energy budget in the target region. A positive lower certificate proves a true growing mode. In periodic geometry the latter is a Bloch mode, not necessarily a square-integrable eigenfunction on the full repeated line. The long-time conclusion is about the exponential bound on linear evolution; it does not exclude large finite-time gain, determine subcritical turbulence or predict nonlinear heat flux.

[Costello and Plunk, §5](https://doi.org/10.1017/S0022377825100767) discuss the infinite-constraint principle and extending the constraints to differential equations along the field. [Mandell, Dorland and Landreman](https://doi.org/10.1017/S0022377818000041) develop the Hermite–Laguerre representation and closure schemes. [A Ritz variational principle for local collisionless gyrokinetic instabilities](https://doi.org/10.1017/S0022377825100457) already treats passing and trapped responses in a broader physical setting. The [2026 EPFL workshop abstract by Costello and Plunk](https://indico.epfl.ch/event/12/contributions/228/) explicitly reports geometric applications and a tight infinite-constraint limit. We therefore assign no priority to that qualitative limit. The abstract alone does not specify an effective finite tolerance argument in the two geometries above. We do not claim the representation, field reduction, classical compactness and spectral tools, or the qualitative idea of adding moments. The point specific to the present system is that charge independent of parallel velocity, coercivity, and the all-angle inequality (A8) permit a uniform frequency exclusion even for the *relaxed* witnesses. The spatial estimate (A10) and decaying gyroaverage then keep a finite observable nonzero. They supply the missing tail information for both a finite moment exclusion and an independent two-sided field compression. This is also why enforcing finitely many scalar equations across the entire spatial domain without any tail information would be a different proposal.

In particular the line algorithm has no fixed minimum shear built into its estimates beyond the actual decay input. A long region of small $b_j$ may entail a large cost, especially with kinetic electrons. No uniform complexity as shear tends to zero is suggested. The theorem gives no conclusion for a completely general nonperiodic line lacking decay, for a singular polarization metric or for collisional or electromagnetic extensions.

### B. An instability beyond every algebraic order at fixed Larmor parameter

This section concerns a single spatial Fourier mode. It tests the distinction between absolute growth accuracy and a decision at zero. All frequencies below are measured in units of a positive magnetic drift frequency. The sign convention is $\exp(-izt_{\mathrm{phys}})$, with time rescaled accordingly.

#### B1. The full Maxwell tail

Use the probability measure
$$
 d\mu=\pi^{-1/2}e^{-x^2-s}\,dx\,ds,\qquad x\in\mathbb R,\quad s\ge0,
$$
and the following real quantities:
$$
 t=\Omega=x^2+kx+s/2,\quad T=x^2+s-3/2,\quad
 q=J_0(\sqrt{2bs}),\quad
 \Gamma=\int q^2d\mu=e^{-b}I_0(b),\quad
 d=1+\tau-\Gamma,\quad p=(t-N-GT)q/d .
$$
Here $b,\tau>0$, $k,N\in\mathbb R$ are fixed, and the temperature drive $G>0$ increases. The identity for $\Gamma$ follows by averaging two plane waves over their directions against a two-dimensional normalized Gaussian. In detail, the directional average of $e^{i\sqrt{2b}\,e\cdot v}$ is $q$ at $s=|v|^2$. Averaging the product with its conjugate over $\pi^{-1}e^{-|v|^2}d^2v$ gives the directional average of $\exp[-b(1-\cos\theta)]$ with $\theta$ the relative angle. Scaling the perpendicular Gaussian gives $\int e^{-\lambda s}q^2ds=\lambda^{-1}\Gamma(b/\lambda)$. Thus
$$
 \int Tq^2d\mu=b\Gamma'(b),\qquad
 c=-b\Gamma'(b)/d>0,
$$
where strict negativity of the derivative follows from the directional integral.

This is the constant-background, electrostatic, collisionless model with adiabatic electrons of [Plunk et al. (2014), Eq. (8)](https://doi.org/10.1063/1.4868412). Their $x_\parallel=x,\ x_\perp^2=s,\ b=k_\perp^2\rho^2$, and $(k,N,G)=(\omega_\parallel,\omega_*,\eta\omega_*)/\omega_{d0}$. The temperature drive can also be set independently in the flat-density limit. In particular the high-drive limit at fixed positive $N$ sends $\eta$ to infinity.

Take the inner product linear in its second argument. Writing the Maxwell-normalized kinetic unknown as $h$, the modal equation is
$$
 (z-t)h=(z-N-GT)q\phi,\qquad (1+\tau)\phi=\langle q,h\rangle.
$$
Then $u=h-q\phi$ satisfies $Au=zu$, where
$$
 A=M_t+p\langle q,\cdot\rangle,\qquad
 \phi=\langle q,u\rangle/d .
$$
Here $M_t$ has its maximal multiplication domain in $L^2(\mu)$ and the added term is bounded. The transformation and its inverse preserve that domain. The original energy $\|h\|^2-(1+\tau)|\phi|^2$ becomes $\|u\|^2+|\langle q,u\rangle|^2/d$. Define the signed density $F$ by pushing $(t-N-GT)q^2d\mu$ forward under $t$, and set
$$
 D(z)=d-\int_{-k^2/4}^{\infty}\frac{F(t)}{z-t}\,dt .
$$
Throughout $\Im z>0$, the resolvent of $M_t$ exists. Solving for the scalar amplitude in the rank-one perturbation shows that precisely the zeros of $D$ give spectrum there, with eigenvector $(z-M_t)^{-1}p$ and $\langle q,u\rangle=1$. Away from those zeros the same scalar solve gives a bounded inverse. A simple zero gives a simple eigenvalue by the resolvent formula.

**High-drive assertion.** For each fixed $(b,\tau,k,N)$ as above and all sufficiently large $G$, there is a growing eigenvalue with
$$
 R=cG+O(1),\qquad
 z=R+i\gamma_0+o(\gamma_0),\quad
 \gamma_0=-\frac{\pi F(R)}{P'(R)}>0,\qquad
 \lim_{G\to\infty}G^{-1}\log\Im z=-c.
$$
Here $P(x)=d-\mathrm{pv}\int F(t)/(x-t)\,dt$, and $R$ is its unique zero in $[cG/2,2cG]$ for large $G$. In fact
$$
 \log\Im z=-R+|k|\sqrt R+\tfrac52\log R+O(1).
$$
This assertion locates one branch for arbitrary fixed parallel streaming. The assertion about the *entire* unstable spectrum in B2 below uses a narrower parameter set.

**Proof.** Put $a_0=k^2/4$, $r=t+a_0$. For $r>0$ use both roots $x=-k/2+\sigma\sqrt{r-s/2}$, $\sigma=\pm1$. With $v=\sqrt{r-s/2}$, the density is
$$
 F(t)=\frac{e^{-t-2a_0}}{2\sqrt\pi}
 \sum_{\sigma=\pm1}\int_0^{2r}
 \frac{ e^{-s/2+\sigma k v} q(s)^2}{v}
 \big[t-N-G(t+2a_0+s/2-\sigma kv-3/2)\big]ds .
 \tag{B1.1}
$$
The density is $O_G(\sqrt r)$ at the endpoint. For real $t$ large and $G$ large, the bracket is negative with magnitude between fixed positive multiples of $Gt$ uniformly in $s$. For $0\le s\le r$, $1/v\le\sqrt{2/r}$. For $r < s\le2r$, the integral of $1/v$ is $O(\sqrt r)$ and the exponential has the extra factor $e^{-r/2}$. For a lower bound restrict to a fixed interval starting at zero on which $q^2\ge1/2$, choosing the sign maximizing $\sigma k$. Consequently
$$
 -F(t)\asymp G\sqrt t\,e^{-t+|k|\sqrt t} .
 \tag{B1.2}
$$
Throughout B, comparison constants may depend on fixed model parameters.

We detail boundary error control because an algebraic expansion of a real frequency alone cannot determine this sign of growth. Substituting $s=2r\ell$ in (B1.1) gives an analytic continuation of $F$ to $\Re r>0$ using the principal square root. The factor $(1-\ell)^{-1/2}$ is integrable. On a disc $|z-X|\le X/2$ centered at large positive $X$, the continued density has modulus at most
$$
 C (1+G)(1+X)^2\exp[-X/2+C\sqrt X],
$$
by the plane-wave integral for $J_0$, $\Re r>0$, and $|v|=O(\sqrt X)$. Its derivatives on smaller concentric discs obey Cauchy estimates. Let $L=3X/4,\ U=5X/4$. Continue the principal value near $X$ by using
$$
 \int_L^U\frac{F(t)-F(z)}{z-t}\,dt+
 F(z)\log\frac{z-L}{U-z}
$$
for the local part of the integral, with the logarithm real along the interior real interval. For $|z-X|\le X/8$, this expression is exponentially small times $1+G$, by integration of the derivative on the line segment joining $t$ and $z$. The physical upper-half-plane function continues there as
$$
 D_+(z)=P(z)+i\pi F(z).
 \tag{B1.3}
$$
Indeed the original integral has boundary imaginary part $-\pi F(x)$ and the subtraction in $D$ reverses the sign.

Write $M_j=\int t^jF(t)dt$, so $M_0=dcG+O(1)$ and $\int |t|^j|F(t)|dt=O_j(1+G)$. On the complement of $[L,U]$, $|z-t|\ge X/8$, and the omitted moments on $[L,U]$ are exponentially small. Expanding the complementary integral by one term and differentiating the analytic remainder by Cauchy estimates on $|z-X|\le X/16$ gives, for each fixed $j\ge0$,
$$
 \partial_z^j\left(P(z)-d+\frac{M_0}{z}\right)
 =O_j((1+G)X^{-2-j}).
 \tag{B1.4}
$$
This also holds for $D_+$. More generally uniformly up to the real boundary from above, $|z|\asymp G$ implies $D(z)=d-dcG/z+O(G^{-1})$. Outside the positive-axis sector already covered, the distance to $[-a_0,\infty)$ is bounded below by a positive multiple of $|z|$ for large $|z|$, so the same expansion is immediate. The argument also gives the estimate with remainder $O((1+G)/|z|^2)$ after retaining $M_0$ whenever $|z|$ is large.

Thus $P$ changes sign and is strictly increasing in the stated interval for large $G$. Its root satisfies $R=M_0/d+O(1)$, with $P'(R)=d/R+O(R^{-2})$. Throughout $|z-R|\le1$, $D_+'(z)=d/R+O(R^{-2})$, $D_+''(z)=O(R^{-2})$. For $w$ in any fixed bounded set we therefore have
$$
 \frac{D_+(R+\gamma_0 w)}{P'(R)\gamma_0}=w-i+o(1)
$$
uniformly. Rouché's theorem on any fixed circle about $i$ of radius less than one gives the claimed zero in the original upper half-plane. Formula (B1.2) and the derivative estimate give the logarithmic asymptotics. This argument never infers growth from a pole on a lower continuation sheet. $\square$

#### B2. Root count, false stability under velocity truncation, and a loss scale

**Finite-drive assertion.** Set
$$
 k=0,\qquad b=1/2,\qquad N=3/2,\qquad \tau=1 .
 \tag{B2.1}
$$
For every real $G\ge12$ there is exactly one upper-half-plane zero, counted with multiplicity. In particular, in this model there is no terminal interval of complete stability as $\eta=G/N$ increases. The lower endpoint here is a sufficient bound, with no assertion of optimality. In the large-$G$ limit the positive spectral height $\gamma$ is the imaginary part in B1.

**Proof.** Let $w(t)>0$ on $t>0$ be the density obtained from $q^2d\mu$. At fixed $t$, the conditional variable $\ell=s/(2t)\in[0,1]$ has probability density proportional to
$$
 \frac{e^{-t\ell}J_0^2(2\sqrt{bt\ell})}{\sqrt{1-\ell}} .
$$
Writing $m(t)$ for its mean, one has
$$
 F(t)/w(t)=(1-G)(t-3/2)-Gt m(t).
 \tag{B2.2}
$$
This quotient is strictly negative at and above $3/2$, and tends to $(G-1)3/2>0$ at zero.

For $0 < t\le3/2$, $\theta=2\sqrt{bt\ell}\le\sqrt3$. In this range
$$
 0\le H(\theta)=\theta J_1(\theta)/J_0(\theta) < 11/4.
$$
Indeed the alternating series gives $J_0(\theta)\ge1-\theta^2/4>0$ and $J_1(\theta)\ge0$. The denominator decreases while the numerator has derivative $\theta J_0(\theta)\ge0$. At $\theta=\sqrt3$, putting $v=3/4$, the ratio is bounded above by
$$
 \frac{2v(1-v/2+v^2/12)}{1-v+v^2/4-v^3/36} < 11/4
$$
by the same series. Differentiating the normalized conditional integral is valid on this range and gives
$$
 t m'(t)=-t\operatorname{Var}(\ell)-\operatorname{Cov}(\ell,H(\theta)).
$$
Since $\ell^2\le\ell$ and the variance of a variable in an interval of length $h$ is at most $h^2/4$ by comparison with its midpoint,
$$
 1+m+t m'\ge 1+m-\tfrac32m(1-m)-11/16
 \ge 1-1/24-11/16 > 1/12 .
$$
Consequently (B2.2) has strictly negative derivative there for all $G\ge12$. There is one sign change, at a simple zero $a\in(0,3/2)$. Define $W(t)=F(t)/(a-t)$ with the removable value at $a$. This is positive and integrable, and $W_0=\int_0^\infty W$.

For $B=-b\Gamma'/\Gamma=b(1-I_1(b)/I_0(b))$ one has $B\ge3/8$, since the power series term by term give $I_1(b)\le(b/2)I_0(b)$. Also $\Gamma\ge e^{-1/2}>3/5$ (the exponential series yields $e^{1/2}\le1+1/2+(1/8)/(1-1/6) < 5/3$). The moment identity of B1 gives
$$
 M_0=\Gamma[-1/2+(G-1/2)B]
 >\frac35\left[-\frac12+\frac{23}{2}\frac38\right]
 >\frac32\frac75> a d .
$$
Thus $W_0\ge M_0/a>d$ and $D_+(a)=d-W_0 < 0$. At $x\le0$,
$$
 D(x)=d+\int_0^\infty\frac{F(t)}{t-x}\,dt
 \ge d+\frac{M_0}{a-x}>0,
$$
by comparing the weight on the two sides of $a$.

For completeness, continuity of the upper trace at zero follows from $F(t)=\sqrt t\,f(t)$ with $f$ analytic near zero, as is seen from (B1.1). On a small interval $[0,h]$, subtract $f(z)$ in the integrand to get a continuous divided difference. The remaining integral of $\sqrt t/(z-t)$ equals $-2\sqrt h+O(\sqrt{|z|})$ near zero by $t=v^2$ and direct integration (the logarithm of $(\sqrt z+\sqrt h)/(\sqrt z-\sqrt h)$ on the upper-side branch is bounded). B1 supplies continuity elsewhere on the positive axis and convergence to $d$ on the large upper semicircle. The real-axis image from left to right starts positive, enters the upper half-plane for $0 < x < a$, crosses the negative axis at $a$, and returns through the lower half-plane for $x>a$, by (B1.3). Its winding with the large arc is one. The argument principle applies by shifting the real segment slightly upwards, since the boundary is continuous and nonvanishing, uniformly separated from zero on compact sets. Hence the zero is unique and simple. $\square$

**A sharp leading order for a hard resonance cutoff.** With (B2.1), restrict the velocity measure to $t\le U$, without renormalizing. One may keep $d$ fixed or recompute $d_U=1+\tau-\int_0^U w$, using the chosen denominator consistently in $p$ and the dispersion function. Write $d_U=d$ for the first convention. Let $G\to\infty$, $U=U(G)\to\infty$, and fix $0 < \epsilon < 1$.

- If $U\le(1-\epsilon)R$, the truncated problem has no growing spectrum for all sufficiently large $G$.
- If $U\ge(1+\epsilon)R$, it has a growing root with imaginary part $(1+o(1))\gamma$.

Here the cutoff is in the *drift frequency* $t=x^2+s/2$. The result is about a hard cut of that continuum. It supplies no blanket statement about a finite numerical quadrature or a closure.

To prove the first assertion, put $X=(1-\epsilon/2)R>U$. The cut dispersion function satisfies
$$
 D_U(X)=d_U-\int_0^U\frac{F(t)}{X-t}dt
 =d-\frac{M_0}{X}+o(1)\longrightarrow d-\frac{d}{1-\epsilon/2} < 0.
$$
Indeed $d_U=d+o(1)$, the discarded zeroth moment is $o(G)$ by Maxwell integrability, and the error of replacing $(X-t)^{-1}$ by $X^{-1}$ is bounded after integration by $O(G)/(X(X-U))$.

Suppose there were a nonreal zero $z$. From
$$
 \frac{D_U(z)}{z-a}=\int_0^U\frac{W(t)}{z-t}dt-
 \frac{\int_0^U W(t)dt-d_U}{z-a}
$$
and its imaginary and real parts one obtains the positive measure
$$
 d\lambda(t)=\frac{W(t)\,dt}{|z-t|^2},\quad 0 < t < U,\quad
 \lambda([0,U])=\frac{\int_0^U W-d_U}{|z-a|^2},\quad
 \int t\,d\lambda=a\lambda([0,U]).
$$
The function $|z-t|^2/(X-t)$ has second derivative $2|X-z|^2/(X-t)^3>0$ here. Jensen's inequality gives $\int_0^U W/(X-t)\ge(\int_0^U W-d_U)/(X-a)$, contradicting $D_U(X) < 0$. The same rank-one resolvent argument as in B1 excludes other growing spectrum.

For the second assertion use the circles $z=R+\gamma_0 w'$ with $|w'-i|=\delta$, $0 < \delta < 1$ fixed. The omitted mass of $w$ and the omitted dispersion integral are $o(\gamma_0/R)$ uniformly there, by (B1.1)–(B1.2) with $k=0$ and separation $|z-t|\ge\epsilon R/2$ for $t\ge U$. This follows even for unbounded $U/R$ since each tail is bounded by a polynomial in $G,R$ times $e^{-(1+\epsilon)R}$. The rescaled function in B1 again tends uniformly to $w'-i$, proving the claim.

**Uniform loss.** For the explicit Krook model $i\dot u=(A-i\nu I)u$, $\nu\ge0$, the entire spectrum translates by $-i\nu$. In (B2.1) at $G\ge12$, growth is therefore present exactly for $\nu < \gamma$, and $\log\gamma/G\to-c$. In particular, any fixed positive loss, or positive loss decaying only as a power of $G$, eventually removes growth in this family. This statement requires scalar relaxation on the transformed time-evolution variable. A conserving collision operator or a term on $h$ alone in the generalized equation can give a different answer.

**Relation to prior stability claims.** Magnetic drift resonance and the Nyquist test already appear in [Biglari, Diamond & Rosenbluth (1989), §II](https://doi.org/10.1063/1.859206), with a small Larmor-radius expansion. [Ivanov & Adkins (2023)](https://doi.org/10.1017/S0022377823000077) analyze the simultaneous streaming and drift resonances. [Plunk et al. (2014), §III](https://doi.org/10.1063/1.4868412) discuss the strongly driven approximation, its FLR cutoff and short-wave exceptions. [Smolyakov, Yagi & Kishimoto (2002)](https://doi.org/10.1103/PhysRevLett.89.125005) already identify short-wavelength instabilities. [Podavini et al. (2025), §3.2 and Appendix A](https://doi.org/10.1017/S0022377825000479) compare resonant finite-Larmor-radius dispersion with Z-pinch simulations. None of those physical mechanisms or numerical comparisons is credited to the present derivation. [Jarmén (1997)](https://doi.org/10.1088/0031-8949/56/6/016) reports an upper temperature-gradient threshold in a toroidal kinetic description. Only its abstract and first-page formulation were accessible for comparison, so the equivalence of its numerical prescription and equation to ours has not been established. The conclusion proved here concerns the explicit full integral in B1. It fixes the wavenumber, determines the side of the real axis for a remote resonant root, counts all growing roots in (B2.1), and identifies a truncation scale where the exact stability verdict changes. The exponentially weak sign can be smaller than neglected physical effects. It alone implies neither substantial transport nor the absence of stable regimes in an actual device.

**Ordering and physical interpretation.** In the units of [Plunk et al. (2014), §III B–C](https://doi.org/10.1063/1.4868412), $R_{\mathrm{eff}}/L_T=2G$. Their Eq. (12) uses the expansion $\omega/\omega_*^T\ll1$, with $\omega_*/\omega$ of order unity, and drops exponentially small corrections. On our branch $z/G\to c>0$ and $N/z\to0$ with fixed $b$. Hence that expansion cannot adjudicate the sign here, and there is no contradiction within its ordering. Large $G$ here is a ratio of frequencies in the reduced equation. For example, to keep both the thermal gyro-radius small compared to $L_T$ and the mode frequency low compared to the ion cyclotron frequency, one can take $G\rho/R_{\mathrm{eff}}\to0$ at fixed $k_y\rho$ in the local scaling of their §III. These two smallness conditions do not control errors at the accuracy of $\gamma$. In particular, an adiabatic electron response is imposed as a model assumption. At fixed mass ratio and fixed parallel wavenumber in drift units, electron transit need not remain fast compared with the growing real frequency. For zero parallel wavenumber the Boltzmann response here is a prescribed closure. The result is a statement about the stability decision in that closure.

### B3. When density drive restores strict modal stability

The large-drive question changes if the density drive grows with the temperature drive. [Gupta et al., Eq. (4.2)](https://arxiv.org/abs/2602.09827) study the Z-pinch version of the same integral. Choosing the wave direction so that $2\omega_d>0$ in their notation, one divides their frequencies by $2\omega_d$ and sets
$$
 k=0,\quad b=(k_\perp\rho_i)^2/2,\quad N=L_B/(2L_n),\quad G=L_B/(2L_T).
$$
Their fixed-$\eta$ scans have $N=G/\eta$, whereas flat density has $N=0$. Their discussion of growth decreasing to zero at fixed wavenumber motivates distinguishing strict spectral stability from a positive rate tending to zero. We do not identify roots across different parameter scans by their plotted branches.

**Density threshold.** Fix $k=0,\ 0 < b\le1/2,\ \tau>0$. Write $\beta=-b\Gamma'/\Gamma\in(0,1/2)$, use $d\nu=q^2d\mu$, and set
$$
 S=\int t(T+\beta)\,d\nu,\qquad
 N_c(G)=\inf_{r>0}
 \frac{d+\int(t-GT)/(t+r)\,d\nu}{\int 1/(t+r)\,d\nu}.
 \tag{B3.1}
$$
Then $S>0$. For all sufficiently large $G$, simultaneously for every $N\ge0$, the number of roots in the open upper half-plane, counting multiplicity, is one for $N < N_c(G)$ and zero for $N\ge N_c(G)$. Furthermore
$$
 N_c(G)=\beta G+\frac{2\sqrt{dSG}}{\Gamma}+O(1).
 \tag{B3.2}
$$
The infimum is attained at a finite $r>0$ for large $G$. Stability here excludes exponential modal growth. It permits neutral spectrum.

**Proof.** The conditional mean $m(t)$ in B2 is independent of $N,G$. Write $f(t)=F(t)/w(t)=t-N-G[t(1+m(t))-3/2]$. The derivative estimate of B2 holds for all the indicated $b$, since $\theta\le\sqrt3$ on $0 < t\le3/2$. For $3/2\le t\le 3$, continuity and strict positivity of $m$ give $f < 0$ for large $G$, uniformly in $N\ge0$. For $t\ge3$ use $t-3/2\ge t/2$. Thus $N\ge3G/2$ gives a negative density throughout, excluding upper roots by the imaginary part. Otherwise there is exactly one crossing $a$ from positive to negative, with $W=F/(a-t)>0$ and $W_0>d$ uniformly for large $G$. For the latter inequality integrate just on $[3,4]$, where $-f(t)\ge(G/2-1)t$.

For $0\le N < 3G/2$, an upper root forces $D(-r)>0$ for every $r>0$. Indeed, the positive measure in the cutoff argument of B2 now uses the full half-line, has mean $a$ after normalization and total mass $(W_0-d)/|z-a|^2$. Apply strict Jensen to $|z-t|^2/(t+r)$, whose second derivative is $2|z+r|^2/(t+r)^3>0$. It gives
$$
 D(-r)=d-W_0+(a+r)\int W(t)/(t+r)\,dt>0.
$$
Conversely $N < N_c(G)$ gives strict positivity all the way through $r=0$, since $\int d\nu/t$ is finite and positive. Together with $D_+(a) < 0$, the winding argument in B2 gives exactly one root. For the endpoint and to ensure $N_c(G) < 3G/2$, it remains to verify the asymptotic minimum.

The pushforward of $(T+\beta)d\nu$ has zero total and a single change from negative to positive, by the same derivative bound on $t(1+m(t))-3/2+\beta$ and positivity beyond $3/2$. Subtracting its crossing point from $t$ in the first moment shows $S>0$. Likewise
$$
 H(r)=-\int(T+\beta)/(t+r)\,d\nu>0\quad(r\ge0)
$$
by the strictly decreasing weight. Subtract $\beta G$ in the quotient in (B3.1). The remainder is
$$
 \frac{d+\int t/(t+r)\,d\nu+G H(r)}{\int 1/(t+r)\,d\nu}.
$$
On every fixed compact $r$-interval starting at zero it is bounded below by a positive constant times $G$. As $r\to\infty$ one has $H(r)=S/r^2+O(r^{-3})$, $\int d\nu/(t+r)=\Gamma/r+O(r^{-2})$, using the finite absolute moments. Thus for large $r$ the remainder is bounded below by a constant times $r+G/r$. A trial at $r=\sqrt{GS/d}$ costs $O(\sqrt G)$. Continuity and these bounds give an interior minimum at $r\asymp\sqrt G$, where the remainder is uniformly $(dr+GS/r)/\Gamma+O(1)$. Minimizing proves (B3.2). At equality the attained minimum gives $D(-r)=0$, which contradicts the strict Jensen condition for any upper root. This completes the classification. $\square$

In particular $N=G$ is eventually stable in this wavenumber range, whereas $N=0$ remains unstable. On the separating ray $N=\beta G$ the growing root satisfies $z/\sqrt G\to i\sqrt{S/d}$. Indeed $M_0=O(1)$, $M_1=-GS+O(1)$, and on a small fixed circle around $i\sqrt{S/d}$ one has $D(\sqrt G\,\zeta)=d+S/\zeta^2+O(G^{-1/2})$ by expanding the denominator twice and using the positive scaled imaginary part. Rouché's theorem and uniqueness give the claim. In terms of the ratio of the drives, $G/N_c(G)$ tends to $1/\beta$ at fixed positive $b$. This does not justify exchanging the large-drive and long-wavelength limits. The moving threshold is a property of the exact local integral. It makes no prediction of nonlinear flux, and does not analyze a changing wavenumber or the full short-wavelength cutoff law.

**Comparison with a fluid discriminant.** In these variables the heuristic quadratic in Gupta et al. (3.5)–(3.8) is
$$
 d z^2+[\Gamma(N-\beta G)-K_1/2]z+(N K_1+G K_2)/2=0,
$$
where $K_1=2\int t\,d\nu$ and $K_2=2\int tT\,d\nu$. These are the pressure moments in that calculation. Equivalently they follow by differentiating the perpendicular Gaussian integral in B1 once and twice and using $\int x^2d\mu=1/2,\ \int x^4d\mu=3/4$. At $N=\beta G+\xi\sqrt G$ with bounded $\xi$, the discriminant divided by $G$ is $\Gamma^2\xi^2-4dS+O(G^{-1/2})$. Thus both leading terms of the **upper** boundary and the square-root growth scale on the central ray are already suggested by the quadratic. The exact result is asymmetric. Below the fluid lower boundary the quadratic returns to real roots, whereas (B3.1) still gives one growing root down to zero density drive. This distinction relies on retaining the resonant tail.

### C. What ordered energy information can resolve

#### C.1. An information threshold

We use the fixed window of Part B, $k=0,\ b=1/2,\ \tau=1,\ N=3/2$, in the limit $G\to+\infty$. Write $t=x^2+s/2,\ T=x^2+s-3/2,\ p=(t-N-GT)q/d$. Inner products are linear in the second entry. The operator after the charge change is
$$
 A=M_t+p\langle q,\cdot\rangle,\qquad
 E(u)=\|u\|^2+|\langle q,u\rangle|^2/d.
$$
Indeed $u=h-q\langle q,h\rangle/(1+\tau)$ gives $h=u+q\langle q,u\rangle/d$ and the dispersion residual normalized to one at infinity is $D/d=1-\langle q,(z-t)^{-1}p\rangle$. At integer order $n\ge0$ impose precisely
$$
 V_n=\operatorname{span}\{t^j q,t^j p:0\le j\le n\},\quad
 (A-z)u\perp V_n,\qquad y\|u\|^2=\operatorname{Im}\langle u,p\langle q,u\rangle\rangle,\quad y=\operatorname{Im}z>0 .
 \tag{C1}
$$
Here $0\ne u\in\operatorname{Dom}M_t$. The last equality is the full physical energy balance because the $q$ row enforces the charge part of that balance. Nothing is prescribed in the orthogonal tail. The representation uses polynomial tests of the drift frequency with two source channels. It differs from either a zero-tail spectral method or a rectangular two-index truncation. The $G$-dependent span is specified at each drive.

Let $U_n$ be the supremum of feasible heights, adjoining zero. Write $\gamma$ for the true growth in Part B. For any fixed $\lambda>1$ set $n_\lambda=\min\{n:U_n\le\lambda\gamma\}$.

**Theorem C.** In the indicated window,
$$
 \lim_{G\to\infty}\frac{\log(1+n_\lambda)}{G}=2c,\qquad c=-b\Gamma'(b)/d.
 \tag{C2}
$$
In particular the ordered test cost is $\gamma^{-2+o(1)}$ on a logarithmic scale. This does not estimate the time required by a dispersion solver. The lower bound allows arbitrary processing of the exact feasibility problem (C1) and only concerns its supremum. It is not a lower bound for every algorithm that knows the Maxwellian.

The original motivation comes from Costello and Plunk (2025, §5). An inverse-square growth scale for Hermite resolution already occurs in the slab estimate of Frei, Hoffmann and Ricci (2022, §7, Eq. (7.4), DOI 10.1017/S0022377822000344). We also exclude from the present contribution our earlier slab calculation in the unpublished study *A global critical crossover and sharp moment cost at quadratic kinetic marginality*, §7, “Sharp relative-accuracy cost”. No result from that calculation is assumed here. The issue here is whether the *two-sided optimum* still obeys that law for a genuine exponentially weak branch on a moving resonant surface with two independent velocity channels. The lower proof constructs a perturbation undetectable by the ordered data. The upper proof excludes every frequency above the requested relative height.

#### C.2. Exact transfer of a finite set of data

Denote by $M(t)\,dt$ the real two-by-two Gram measure of the columns $q,p$ for multiplication by $t$. Thus $M_{12}=F/d$. Suppose a positive matrix measure on the real line with the same moments through degree $2n+2$ replaces it. Use multiplication on the full matrix-measure $L^2$ space with the two constant coordinate vectors $q',p'$. A true nonreal root in the upper half-plane of
$$
 1-\int (z-t)^{-1}\,dM'_{12}(t)=0
$$
is feasible for (C1). In fact $u'=(z-t)^{-1}p'$ is an eigenvector with charge one. The primed span through degree $n+1$ is isometric to $V_{n+1}$ by moment equality, including any null relations. Project $u'$ onto that span and transport the projection. All row tests are preserved, since multiplication of a test needs just one more degree. Restore exactly the lost squared norm by adding a vector in $\operatorname{Dom}M_t\cap V_{n+1}^\perp$, possible by projecting a domain vector outside the finite span. This preserves the charge and the source moment and hence the energy equality. No change of the physical velocity measure is made in the final witness.

For $t$ sufficiently large and $G\ge12$, there are fixed constants $C,m$ with
$$
 M(t)\succeq C^{-1}e^{-t}(1+t)^{-m}I .
 \tag{C3}
$$
To see this, change variables from $x$ to $t$ on both signs. The measure on $0 < s < 2t$ has density $e^{-t-s/2}/\sqrt{\pi(t-s/2)}$. Restrict to $0 < s < s_0$ with $q^2\ge1/2$. The two columns after removing $q$ are $1,A_t+B s$, where $A_t=(t-N-G(t-3/2))/d,\ B=-G/(2d)$. The Gram matrix of $1,s$ on this fixed interval is positive definite and the inverse change has norm at most $C(1+t)$, uniformly in $G$. This proves (C3), for example with $m=3$. The conditional spread in perpendicular energy is essential to this argument.

#### C.3. A movable point mass invisible to the tests

Here and below $R$ is the real principal-value zero near $cG$ from Part B. For $L=2n+2$ let $K_L$ be the scalar polynomial reproducing kernel through degree $L$ for $w(v)=\sqrt v\,e^{-4v}$ on $v\ge0$. Set $v=t-R+1$ and
$$
 h_L(t)=\mathbf{1}_{v\ge0}w(v)K_L(v,1).
$$
It reproduces the point $R$ on all polynomials of degree at most $L$, by translation. We need the uniform estimate
$$
 |h_L(t)|\le C\sqrt{L+1}\,\mathbf{1}_{v\ge0}\,e^{-2(v-1)} .
 \tag{C4}
$$
For $P_j$ orthonormal in $w$, the functions $x P_j(x^2)e^{-2x^2}$ are exactly the normalized odd Hermite functions at the corresponding scale, up to signs. Their orthonormality follows by substitution on both half-lines. The ordinary oscillator functions $\psi_j$ satisfy the diagonal Mehler identity
$$
 \sum_{j\ge0}r^j|\psi_j(x)|^2=
 [\pi(1-r^2)]^{-1/2}\exp[-(1-r)x^2/(1+r)] .
$$
Taking $r=1-1/(2L+3)$ bounds the sum through $2L+1$ by $C\sqrt{L+1}$ also after the fixed dilation. Apply Cauchy–Schwarz at $x=\sqrt v,1$ and restore the weight to get (C4). Starting the auxiliary half-line at $R-1$ avoids a large correction among thermal particles.

Fix $0 < \epsilon < 2$, and take $n=\lfloor e^{(2-\epsilon)R}\rfloor$. For $a=(1,-1)^\top$ define
$$
 dM'=M(t)dt+\sigma aa^\top(\delta_R-h_L(t)dt),\qquad
 \sigma=\sigma_0 e^{-R}(1+R)^{-m}(L+1)^{-1/2}.
$$
By (C3)–(C4), this is positive for a sufficiently small fixed $\sigma_0>0$, since $(1+t)^m e^{-(t-R)}/(1+R)^m$ stays bounded for $t\ge R-1$. It has all required moments. Its dispersion function is
$$
 D(z)/d+\frac{\sigma}{z-R}-\sigma\int\frac{h_L(t)}{z-t}\,dt .
 \tag{C5}
$$
Let $a_R\sim1/R$ be the derivative of the real principal value of $D/d$ at $R$, and set $Y=(\sigma/a_R)^{1/2}$. Then $\log Y=-(1-\epsilon/4)R+O(\log R)$. On the circle $|z-R-iY|=Y/2$, Part B's continuation gives $D(z)/d=a_R(z-R)+o(a_RY)$. Indeed $D_+(R)/d=-ia_R\gamma_0$, $D_+'(R)/d=a_R+O(R^{-2})$, and the quadratic remainder is $O(Y^2/R^2)$ by (B1.3)–(B1.4), with $\gamma_0=o(Y)$. By (C4) the integral term including $\sigma$ costs at most $C\sigma\sqrt{L+1}(1+|\log Y|)=o(a_RY)$, splitting at distance one from $\operatorname{Re}z$. The function $a_R(z-R)+\sigma/(z-R)$ has modulus at least a constant times $a_R Y$ there, by factoring its numerator. It has just one zero and no pole inside. Rouché's theorem gives a genuine root of (C5) of height at least $Y/2$. By C.2, $U_n\ge Y/2$, exponentially larger than $\gamma$. Monotonicity in $n$, then $\epsilon\downarrow0$, proves the required lower limit.

#### C.4. Uniform exclusion above the target height

Here $n=\lceil e^{(2+\epsilon)R}\rceil$. We first record a lower bound for the true residual, uniform in the closed region $y\ge\lambda\gamma$. On a fixed compact subset of the closed upper half-plane, $D/G$ converges uniformly to $-\int F_\infty(t)/(z-t)\,dt$, with upper boundary values, where $F_\infty$ is the pushforward of $-Tq^2d\mu$. This follows by linearity and continuity of the two coefficient transforms. For clarity, the densities at the left endpoint are $\sqrt t$ times smooth functions by (B1.1) with $k=0$. Their zero extensions are locally Hölder of exponent $1/2$. Subtracting the value at the real part in a symmetric interval of radius $r$ gives a remainder bounded by $C\sqrt r$, uniformly from above, while the constant term converges to its upper boundary integral. This proves the continuity used here.

The limiting density has positive total $dc$ and a single crossing $a$ from positive to negative by the strictly monotone test in B2, with $1/G=0$. Its transform has no zero in that closed half-plane. For an interior zero the imaginary part would give $\int F_\infty/|z-t|^2=0$, and then the real part would give $\int(a-t)F_\infty/|z-t|^2=0$, impossible. For real $x\le0$, the decreasing weight $1/(t-x)$ gives integral against $F_\infty$ at least $dc/(a-x)>0$. On the positive axis the boundary imaginary part only vanishes at $a$, where the real integral has strict sign.

For large $|z|$, B1 gives
$$
 D(z)=d-M_0/z+O((1+G)/|z|^2).
$$
Thus outside a fixed large compact set, when $|z-R|\ge\delta R$ with fixed small $\delta>0$, the leading difference has size at least $c_\delta(1+G/|z|)$ for large $G$, dominating the remainder after increasing the compact set. Inside $|z-R| < \delta R$, (B1.4) gives $\operatorname{Re}D_+'(z)\ge d/(2R)$ by choosing $\delta$ sufficiently small. Integrate along the segment from the true zero, whose height is $\gamma$, to obtain
$$
 \inf_{y\ge\lambda\gamma}|D(z)/d|
 \ \ge\ C_\lambda\gamma/R .
 \tag{C6}
$$
The argument excludes a small residual far away from the branch, not just a second true eigenvalue.

Normalize any (C1) witness to charge one, possible since $y>0$. Its norm is at most $\|p\|/y$ by energy balance, and $\|p\|=O(1+G)$. For every polynomial $H$ of degree at most $n+1$ with $H(z)=1$, testing with the conjugate polynomial of $(1-H(t))/(z-t)$ times $q$ yields
$$
 |D(z)/d|\le 2\|p\|\ \|Hq\|/y .
 \tag{C7}
$$
Indeed the tested difference between $u$ and $(z-t)^{-1}p$ has zero pairing with $(1-H)q$ in the bilinear integral, and each vector has norm at most $\|p\|/y$.

Choose a fixed large $K$. For $|z|\ge KG$, use $H(t)=(t/z)^j,\ j=\lceil G\rceil$. Since $0\le t\le x^2+s$, the latter having gamma law of shape $3/2$ and rate one, $\|t^j q\|\le(Cj)^j$ by the gamma recurrence. Increasing $K$ ensures $\|Hq\|\le e^{-4R}$ for large $G$.

For $|z|\le KG$, write $L_0=A_0 n$, with $A_0$ a sufficiently large absolute constant, and take
$$
 H(t)=\frac{T_n(1-2t/L_0)}{T_n(1-2z/L_0)}
$$
with $T_n$ the Chebyshev polynomial. The numerator has bounded $L^2(\mu)$ norm. It is bounded by one on the interval, and on $t>L_0$ by $(4t/L_0)^n$, to which the same gamma estimate applies. For the denominator let $1-2z/L_0=\cos(\theta+i v)$, $\theta,v$ real. If $|v|\le1$, its real part shows $1-\cos\theta\le C_K(G/n+v^2)$, and the imaginary part gives
$$
 y/n\le C_K |v|(\sqrt{G/n}+|v|).
$$
Hence $n|v|\ge c_K\min(y\sqrt{n/G},\sqrt{ny})$, also true for larger $|v|$ in this region. For $y\ge\lambda\gamma$ this grows at least as $e^{\epsilon R/3}$ for large $G$ by B1. The denominator is bounded below by $\sinh(n|v|)$. Consequently $\|Hq\|\le e^{-4R}$ throughout this region too. Equations (C6) and (C7) are incompatible since $\gamma=e^{-R+O(\log R)}$. This proves the upper limit in (C2). $\square$

The two experiments answer different questions. A velocity cutoff in B can remove the true branch. A finite set of unclosed energetic rows in C retains the branch but can allow a much greater height. Absolute enclosures such as those in A remain consistent with both facts. Neither a small computed growth nor failure of a finite upper bound to reach zero is by itself a stability test.

### D. Both short-wavelength cutoffs at equal density and temperature drive

[Gupta et al. (2026), §§3.2, 4.2 and Figs. 4, 6–8](https://arxiv.org/pdf/2602.09827v1) derive a fluid scaling for the minimum unstable wavenumber, display a finite band numerically and discuss the importance of resonance. In a localised model Rodríguez and Zocco (2025, §§4.5–4.6, (4.12)–(4.14)) already used a fluid discriminant for the short-wave return to instability and estimated a further stabilising cutoff from magnetic drift resonance. Both mechanisms and their linear scales therefore have precedents. Here we determine the two leading constants for the full local kinetic integral of Gupta et al. and count *all* growing roots in separated windows. The two limiting edges have different origins. At the high-wavenumber end of the limiting band the root meets the drift continuum. At its low-wavenumber end two negative real roots coalesce outside it.

#### D1. The band and its units

Use the model of B1 and notation of B3, now without the small-$b$ restriction. Take
$$
 k=0,\qquad N=G,\qquad A_0=1+\tau,\qquad
 K=k_\perp\rho_i=\sqrt{2b},\qquad
 \lambda=G\Gamma(b)/A_0 .
$$
Fix $\tau>0$. With $b,G\to\infty$ one has $\lambda K/G\to 1/(A_0\sqrt\pi)$. Define
$$
 \begin{aligned}
 w(t)&=\sqrt2 e^{-3t/2} I_0(t/2),&
 m(t)&=\tfrac12[1-I_1(t/2)/I_0(t/2)],\\
 f(t)&=[1/2-t(1+m(t))]w(t),&
 C[g](z)&=\int_0^\infty\frac{g(t)}{z-t}\,dt .
 \end{aligned}
$$
Let $a$ be the unique positive zero of $f$ and set
$$
 H(r)=C[f](-r),\qquad
 \lambda_-^{-1}=\int_0^\infty\frac{f(t)}{a-t}\,dt,\qquad
 \lambda_+^{-1}=\max_{r>0} H(r).
 \tag{D.1}
$$

**Band theorem.** One has $0 < \lambda_- < \lambda_+ < 8$. For every fixed $\epsilon>0$, once both $b$ and $G$ are sufficiently large, the number of open upper-half-plane zeros of B1, counted with multiplicity, is
$$
 \begin{cases}
 1,&\lambda_-+\epsilon\le\lambda\le\lambda_+-\epsilon,\\
 0,&0 < \lambda\le\lambda_--\epsilon\quad\text{or}\quad\lambda\ge\lambda_++\epsilon .
 \end{cases}
 \tag{D.2}
$$
The last assertion includes arbitrarily small and arbitrarily large $\lambda$. It allows neutral modes. In the interior the growing root converges locally uniformly as a function of $\lambda$ to the unique growing root $Z(\lambda)$ of
$$
 1-\lambda C[f](z)=0 .
 \tag{D.3}
$$
In particular the limiting interval in $K/G$, in increasing order, has endpoints
$$
 \frac{1}{A_0\sqrt\pi\,\lambda_+},\qquad
 \frac{1}{A_0\sqrt\pi\,\lambda_-}.
 \tag{D.4}
$$
We give a finite-$b$ criterion at the first edge below. The theorem does not classify the entire shrinking transition region at the second edge.

#### D2. Averaging up to the resonant boundary

Write $w_b$ for the pushforward density of $q^2d\mu/\Gamma$ under $t$, $m_b$ for the conditional mean of $\ell=s/(2t)$ and $f_b=[1/2-t(1+m_b)]w_b$. Keeping the $t$ term of B1 exactly gives
$$
 \mathcal D(z)=D(z)/A_0
 =1-\delta_b z C[w_b](z)-\lambda C[f_b](z),
 \qquad \delta_b=\Gamma/A_0=\lambda/G .
 \tag{D.5}
$$
In particular the sign of the upper trace's imaginary part at $x>0$ is that of $g_{b,G}(x)=f_b(x)+xw_b(x)/G$.

The limiting probability law has independent $x^2,s$ with density $e^{-v}/\sqrt{\pi v}$ for each. Indeed the Laplace transform of $s$ is $\Gamma(b/(1+p))/[(1+p)\Gamma(b)]\to(1+p)^{-1/2}$ for $p\ge0$ by B1. Here we use the classical large-argument expansions [DLMF §10.17](https://dlmf.nist.gov/10.17) and [§10.40](https://dlmf.nist.gov/10.40),
$$
 \Gamma(b)=(2\pi b)^{-1/2}(1+O(b^{-1})),\qquad
 J_0(y)^2=\frac{1+\sin(2y)}{\pi y}+O(y^{-2})\quad(y\ge1).
$$
Changing variables to $t,\ell$ in the limiting law gives joint density $\sqrt2 e^{-t(1+\ell)}/(\pi\sqrt{\ell(1-\ell)})$. Integration with $2\ell=1-\cos\theta$ gives $w,m$ above. Thus $m'=-\operatorname{Var}(\ell\mid t)$, so $[t(1+m)]'\ge1-t/4>0$ up to $1/2$. Since $0 < m < 1$, $a\in(1/4,1/2)$ is simple, with $f$ positive before it and negative after it. Also $\int f=1/2-\mathbb E(x^2+s)=-1/2$.

Weak convergence alone would miss roots arbitrarily close to the real axis. For $j=0,1$ put $w_{b,j}=w_b m_b^j$. With $u=\sqrt\ell$ and $L=2\sqrt{bt}$,
$$
 w_{b,j}(t)=\frac{4\sqrt t\,e^{-t}}{\sqrt\pi\,\Gamma}
 \int_0^1\frac{u^{2j+1}e^{-tu^2}J_0(Lu)^2}{\sqrt{1-u^2}}\,du .
$$
The bound $J_0(y)^2\le C/(1+y)$ yields $w_{b,j}\le C e^{-t}$ uniformly for $b\ge1$. On each compact subinterval of $(0,\infty)$,
$$
 w_{b,j}=w m^j+O(b^{-1/4}).
 \tag{D.6}
$$
Indeed after factoring out $1/L$ inside the integral the region $u < 1/L$ costs $O(1/L)$ in the rescaled integral, also for the proposed leading term. On the rest the squared Bessel remainder costs $O(\log(2L)/L)$ by integrating $1/(Lu\sqrt{1-u^2})$. The sine term costs $O(L^{-1/2})$. Remove the last interval of length $1/L$ using integrability, then integrate by parts once on what remains. The endpoint values and integrated absolute derivative of $u^{2j}e^{-tu^2}/\sqrt{1-u^2}$ there are $O(\sqrt L)$. The constant term gives $wm^j$ with a relative normalization error $O(1/b)$.

Consequently $w_b,f_b$ converge in $L^1$ with any fixed polynomial weight. Their Cauchy transforms converge locally uniformly off $[0,\infty)$ and their upper traces converge uniformly on compact subintervals of $(0,\infty)$. To see the latter, the derivative of either density is $O(b)$ on a slightly larger subinterval by differentiation of the $u$ integral and boundedness of $J_0,J_0'$ on the real axis. In the principal value for the difference, subtract its central value within $|t-x| < b^{-2}$, costing $O(b^{-1})$. Out to a fixed small distance the remaining cost is $O(b^{-1/4}\log b)$ by (D.6). Farther away use $L^1$ convergence. The imaginary parts follow from (B1.3).

#### D3. Counting through both edges

First, $H(r)\to-\infty$ at zero since $f(0)>0$, and $H(r)=1/(2r)+O(r^{-2})$ at infinity. Its maximum is positive and attained. At any critical point,
$$
 H'(r)=\int_0^\infty\frac{f(t)}{(t+r)^2}\,dt=0,\qquad
 H''(r)=-2\int_0^\infty\frac{f(t)}{(t+r)^3}\,dt < 0 .
$$
For the strict sign subtract $1/(a+r)$ from the extra weight $1/(t+r)$ and use the sign change. Thus there is exactly one critical point $r_*$, a nondegenerate maximum. With $W=f/(a-t)>0$ continuously extended,
$$
 H(r)=\int W-(a+r)\int\frac{W(t)}{t+r}\,dt < \lambda_-^{-1}.
$$
Evaluation at $r_*$ gives the strict gap.

On the negative axis write
$$
 B_b(r)=1-\delta_b\int_0^\infty\frac{r w_b(t)}{t+r}\,dt,
 \qquad H_b(r)=C[f_b](-r),\qquad
 \mathcal D(-r)=B_b(r)-\lambda H_b(r).
$$
Here $1-\delta_b\le B_b\le1$. The maximum of $H_b/B_b$ over $r\ge0$ tends to $H(r_*)$. Indeed convergence holds with two derivatives on compact subintervals of $(0,\infty)$, and the ratio is $O(1/r)$ uniformly at infinity. For any $b\to\infty$, $r\to0$ including $r=0$, one has $H_b(r)\to-\infty$. On $0 < t < 1/8$ use $f_b\ge w_b/4$ and Fatou's lemma with $w(0)>0$, while the complementary integral stays bounded. At fixed $b$ the endpoint value exists by B2. This proves compact localization. Strict concavity near $r_*$ now gives a unique maximizing $r_b\to r_*$ for large $b$. Define
$$
 \lambda_{+,b}=B_b(r_b)/H_b(r_b)\longrightarrow\lambda_+ .
 \tag{D.7}
$$
For large $b$, $\mathcal D(0)>0$ and $\mathcal D(-\infty)=1-\delta_b>0$. Below $\lambda_{+,b}$ the negative axis is free of zeros. At equality there is a double zero, and above it there are at least two zeros counting multiplicity.

On the positive axis all zeros of $g_{b,G}$ lie in $[1/4,1]$ for $G>2$ by $0 < m_b < 1$. They are finite in number by real analyticity and all approach $a$ by (D.6). Uniformly over these zeros $x$ the boundary estimate gives
$$
 \mathcal D_+(x)=1+O(\delta_b)-\lambda(\lambda_-^{-1}+o(1))\quad\text{in }\mathbb R .
$$
Hence all crossings are positive for $\lambda\le\lambda_--\epsilon$ and negative for $\lambda\ge\lambda_-+\epsilon$, even for unbounded $\lambda$. In the first case the net change of argument along the positive axis is zero. In the second it is $2\pi$, since the imaginary part starts positive and ends negative, successive sign changes cancel in pairs and tangencies contribute zero. This uses no monotonicity of the oscillatory conditional mean.

As in B2 the trace is continuous at zero and approaches a positive constant on the large upper semicircle for each fixed pair $b,G$. Indent the contour into the upper half-plane at each negative real zero. These zeros are isolated and confined to a compact subset of the negative axis for that pair. A zero of order $j$ contributes $-j\pi$ on the clockwise indentation by local analytic factorization. The remaining real segments can be approximated from above as in B2. Thus the upper root count equals the positive-axis contribution in turns minus half the total negative-axis multiplicity. Nonnegativity of this count forces exactly two negative roots counting multiplicity whenever $\lambda\ge\lambda_{+,b}$ in the separated regime, leaving no growing root. This proves (D.2) and, throughout $\lambda\ge\lambda_-+\epsilon$ for any fixed $0 < \epsilon < \lambda_+-\lambda_-$, the exact criterion $\lambda < \lambda_{+,b}$ for growth.

The same count applies to (D.3) off its two thresholds. At the origin $C[f](z)=f(0)\log(-z)+O(1)$ on the upper side, by subtracting $f(0)$ locally, so a small indentation has vanishing argument change. At infinity $C[f]\to0$ uniformly up to the boundary by exponential decay of $f,f'$ and local subtraction as in B1. The limiting count is one inside and zero outside. At either threshold an open upper zero would persist under a small perturbation into the stable interval by Rouché's theorem. Hence neither threshold has such a zero. Simplicity and compact convergence in D2 give the asserted interior root convergence by the same theorem on small circles, using a finite cover on compact parameter intervals.

The limiting onset laws can also be read off locally. Let $c_a=C[f]_+'(a)$ on the upper continuation of B1, so $\Im c_a=-\pi f'(a)>0$. Inverting $C[f](Z)=1/\lambda$ gives, from inside the band,
$$
 \begin{aligned}
 Z(\lambda)&=a-\frac{\lambda-\lambda_-}{\lambda_-^2 c_a}
             +O((\lambda-\lambda_-)^2),\\
 Z(\lambda)&=-r_*+i\sqrt{\frac{2(\lambda_+-\lambda)}{-\lambda_+^2 H''(r_*)}}
             +O(\lambda_+-\lambda),
 \end{aligned}
$$
at the respective ends. The second expansion follows by taking a local analytic square root after factoring the double zero of $H(r_*)-H(r)$. In each case the branch with positive imaginary part is fixed by uniqueness.

#### D4. Peak physical growth in the short-wave range

Let $h(b,G)$ be the supremum of the positive imaginary parts of the roots, with zero included. Extend $h_\infty(\lambda)=\Im Z(\lambda)$ by zero outside the open band. For any lower bound $b_0(G)\to\infty$ with $b_0(G)=o(G^2)$, take $b\ge b_0(G)$. Then
$$
 \sup_{b\ge b_0(G)}
 \left|\frac{K}{G}h(b,G)-
 \frac{h_\infty(\lambda)}{A_0\sqrt\pi\,\lambda}\right|\longrightarrow0.
 \tag{D.8}
$$
Indeed by (D.2) both terms vanish outside a fixed compact subinterval of $(0,\infty)$ in $\lambda$. There, roots at height at least $c>0$ stay bounded uniformly. Use $z C[w_b]=1+C[t w_b]$ in (D.5), split at $t=|z|/2$ and bound the denominators below by $|z|/2$ on the first part and $c$ on the tail. The uniform exponential bounds give $\mathcal D=1-\delta_b+o(1)$ as $|z|\to\infty$. Thus if $\lambda$ tends to either endpoint and heights fail to vanish, a subsequence would give a growing zero of (D.3) at that endpoint. This is excluded by D3. Interior convergence, continuity of the extended height and $K\lambda/G\to 1/(A_0\sqrt\pi)$ prove (D.8) by subsequences.

For $k_y\ne0$, in Gupta et al. (2.10), $2|\omega_d|=|k_y|\rho_i v_{\mathrm{th}}/L_B$. Reversing direction uses the conjugate root for the opposite frequency unit. The dimensional growth $\gamma_{\mathrm{phys}}$ in units $v_{\mathrm{th}}/L_B$ is therefore $(|k_y|/k_\perp) K h(b,G)$. At each fixed $K$ it is maximized for $|k_y|=k_\perp$. At $k_y=0$ the frequency normalization degenerates, with zero growth by continuity. In the maximizing direction
$$
 \lim_{G\to\infty}\ \sup_{b\ge b_0(G)}
 \frac{L_B\gamma_{\mathrm{phys}}}{G v_{\mathrm{th}}}
 =\frac{1}{A_0\sqrt\pi}
 \max_{\lambda_-\le\lambda\le\lambda_+}\frac{h_\infty(\lambda)}{\lambda}>0 .
 \tag{D.9}
$$
Every fixed interior $\lambda$ is realized for large $G$ since $\Gamma$ decreases continuously and $b\sim G^2/(2\pi A_0^2\lambda^2)$. This proves attainability in the limit. By compactness every asymptotically maximizing sequence approaches the interior maximizer set in $\lambda$ and every member is so realized. Likewise the infimum and supremum of unstable $K/G$ in this domain tend to (D.4), by squeezing with (D.2). These statements concern the short-wave domain only. The model prescribes Boltzmann electrons and yields no nonlinear transport estimate.

#### D5. Size of the kinetic correction

For $N=G$ the B3 fluid quadratic divided by $A_0$ tends at fixed $\lambda$ to
$$
 z^2+\tfrac12\lambda z+\tfrac98\lambda=0 .
$$
Indeed $\beta\to1/2$ by the limiting mean of $s$ (or the Bessel expansion), and $\mathbb E[t(x^2+s-1/2)]=9/8$ under the independent limiting law. Polynomial moments converge by the Laplace formula in D2 or the bound $q^2/\Gamma\le C/\sqrt s$. The nonzero discriminant threshold is $\lambda=18$. Thus the quadratic gives $K/G=1/(18\sqrt\pi A_0)$ at its lower wavenumber cutoff. Separately, formula (3.17) as printed in [Gupta et al., v1](https://arxiv.org/pdf/2602.09827v1) gives $1/(18 A_0)$ for $\eta=1$ since $L_B/L_n=2G$. The factor $\sqrt\pi$ between these expressions arises already within the fluid comparison, using (3.12)–(3.16).

Here is a rational check separating the kinetic coefficient from both. Represent $1/(1+t)$ by its Laplace integral and use the two independent gamma variables to obtain
$$
 H(1)=\int_0^\infty
 \frac{e^{-p} h_1(p)}{\sqrt{(1+p)(1+p/2)}}\,dp,\qquad
 h_1(p)=\frac{1}{2(1+p)}+\frac1{2+p}-\frac12 .
$$
The square root lies between $1+7p/10$ and $1+3p/4$ by squaring. Take $d_1=1/16$, $p_j=j d_1$, $v_j=h_1(p_{j+1})$. Since $h_1$ decreases to $-1/2$ and $1-d_1\le e^{-d_1}\le(1+d_1)^{-1}$, right endpoints for $h_1$ and sign-dependent bounds for its multiplier give
$$
 H(1)\ge
 d_1\sum_{j=0}^{79}v_j
 \begin{cases}
 (1-d_1)^{j+1}/(1+3p_{j+1}/4),&v_j\ge0,\\
 (1+d_1)^{-j}/(1+7p_j/10),&v_j < 0
 \end{cases}
 -\frac{(1+d_1)^{-80}}{9}
 >\frac{629}{5000}>\frac18 .
$$
The subtracted term bounds the negative tail beyond $5$. The last finite comparison uses rational arithmetic, with the first case for $j=0,\ldots,21$. Hence $\lambda_+ < 8$ and the kinetic minimum coefficient exceeds the quadratic prediction by a factor greater than $18/8$, and the printed coefficient by a factor greater than $18/(8\sqrt\pi)$. At the opposite end the quadratic retains growth for every $0 < \lambda < 18$, including the region of strict kinetic exclusion below $\lambda_-$. As numerical orientation, solving for $a$ and $H'(r_*)=0$ and integrating (D.1) gives $a\simeq0.3431$, $r_*\simeq0.7983$, $\lambda_-\simeq0.7283$ and $\lambda_+\simeq6.8022$. The proof uses the integral definitions and the rational inequality above.

### E. Sharp cost for the rectangular Hermite–Laguerre rows of A

In (B2.1), with $G\to+\infty$, work directly with $h$ on the single spatial harmonic, in the original Maxwell law. Put $W=N+GT$, $\phi=\langle q,h\rangle/(1+\tau)$ and
$$
 \begin{aligned}
 \mathcal P_n&=\operatorname{span}\{H_i(x)L_j(s):0\le i,j\le n\},\\
 \langle (\bar z-t)v,h\rangle&=\langle v,(z-W)q\phi\rangle \quad(v\in\mathcal P_n),\\
 y(\|h\|^2-(1+\tau)|\phi|^2)&=-\operatorname{Im}\langle h,Wq\phi\rangle .
 \end{aligned}
 \tag{E1}
$$
Take nonzero $h\in L^2(\mu)$, $y=\operatorname{Im}z>0$. These are exactly (A3) on this harmonic in the local normalization. The rectangular test functions are independent of the drives, the frequency and the location of the resonance. In particular the charge is retained exactly even though $q$ is not polynomial.

**Theorem E.** For the supremum of admissible heights in (E1), the least order $n^\square_\lambda$ giving an upper bound at most $\lambda\gamma$, at any fixed $\lambda>1$, satisfies
$$
 \lim_{G\to\infty}\frac{\log(1+n^\square_\lambda)}{G}=2c .
 \tag{E2}
$$
Imposing the additional condition $h\in\mathrm{Dom}\,M_t$ gives the same limit. The square has $(1+n)^2$ rows, so that its log row count divided by $G$ tends to $4c$. The distinction between an order and a number of rows matters. This is a cost of certifying a relative upper bound with free untested moments. It does not prescribe resolution for a closed spectral scheme such as those discussed in Mandell, Dorland and Landreman (2018) or Frei, Hoffmann and Ricci (2022).

#### E1. Perturbing parallel energy at fixed perpendicular energy

The two-column transfer of C leaves the mixed polynomial data unspecified. Instead we preserve the data conditionally. Write $v=x^2$, keeping the two signs of $x$ equally probable, and let
$$
 \nu(dv)=e^{-v}(\pi v)^{-1/2}dv,\qquad d\mu=e^{-s}ds\,\nu(dv)
$$
with the sign average understood. Choose $s_0>0$ so that $q^2\ge1/2$ on $[0,s_0]$. Fix $0 < \epsilon < 2$, $n=\lfloor e^{(2-\epsilon)R}\rfloor$, $L=n+2$. For $s\le s_0$ change just the conditional law of $v$, setting
$$
 \nu_s'=\nu+\sigma(\delta_{V_s}-h_{L,s}(v)dv),\qquad
 V_s=R-s/2,\qquad
 \sigma=\sigma_0 e^{-R}(1+R)^{-2}(L+1)^{-1/2}.
 \tag{E3}
$$
Here $h_{L,s}$ is the reproducing density of C.3 translated to reproduce $V_s$ on $[V_s-1,\infty)$. For large $G$ the endpoint is positive. By (C4) the ratio of the absolute continuous correction to the density of $\nu$ is bounded by
$C\sigma_0(1+R)^{-2}\sqrt v\,e^{-(v-V_s)}$ on that half-line. Thus a fixed small $\sigma_0>0$ suffices for positivity. Outside this interval in $s$ leave the law unchanged. At **each** $s$ all powers of $x$ through $2n+4$ have identical conditional averages, including the odd powers. Consequently the full Gram matrix of
$$
 \mathcal S_n=\mathcal P_n+t\mathcal P_n+\operatorname{span}\{q,Wq\}
$$
is preserved, because every product has degree in $x$ at most $2n+4$. Coefficients in $s$ need not be polynomial.

For a true upper root in the changed law take $h'=(z-W)q/(z-t)$ with unit field. The energy follows by taking the imaginary part of the full equation against $h'$. Project $h'$ onto the changed $\mathcal S_n$ and transport to the original $\mathcal S_n$ by its Gram isometry. Restore the original norm of $h'$ by a component perpendicular to $\mathcal S_n$ as in C.2. This is possible in the multiplication domain because $\mathcal S_n$ is finite dimensional and lies in that domain. The charge, both sides of every tested equation, the drive moment and the energy are preserved. Thus the final witness uses the specified Maxwell law.

For existence of such a root, $\Gamma$ is unchanged and the modified residual is
$$
 D_{\mathrm{new}}(z)=D(z)+\frac{\sigma A_R}{z-R}+\mathcal E(z),\qquad
 A_R=\int_0^{s_0}e^{-s}q^2[N+G(R+s/2-3/2)-R]\,ds\asymp GR .
$$
Indeed all added atoms lie on the same drift surface $t=R$. Let $a_R$ be as in C.3 and $Y=(\sigma A_R/(d a_R))^{1/2}$. On $|z-R-iY|=Y/2$,
$$
 |\mathcal E(z)|\le C\sigma G(1+R)\sqrt{L+1}(1+|\log Y|)=o(d a_R Y).
$$
To obtain the bound use (C4) and integrate $(1+t)e^{-2(t-R)}/|z-t|$ from $R-1$, splitting at distance one from the real part. Here $\log Y=-(1-\epsilon/4)R+O(\log R)$. The same continuation estimate as in C.3 gives $D=d a_R(z-R)+o(d a_R Y)$ on the circle. The two leading terms after adding the atom have one zero inside and modulus at least a fixed multiple of $d a_R Y$ on the circle. Rouché's theorem and the transfer give a feasible height at least $Y/2\gg\lambda\gamma$. This proves the lower limit by nesting.

#### E2. Exclusion without testing the exact charge row

Conversely take $n=\lceil e^{(2+\epsilon)R}\rceil$ and suppose $y\ge\lambda\gamma$. Normalize a witness to $\phi=1$, possible by energy and strict positivity. Writing $h_0=(z-W)q/(z-t)$, we have
$$
 \|h\|\le C(1+G)/y,\qquad
 \|h_0\|\le C(1+(1+G)/y)
$$
by (E1) and $h_0=q+(t-W)q/(z-t)$. Neither estimate increases with the real frequency.

Take the Taylor polynomial $q_m$ from A6 with $m=\lceil G\rceil$. Then $\|q_m\|_4\le C$ and $\|q-q_m\|_2\le e^{-4R}$ for large $G$. Indeed the norm in $L^4$ of term $j$ is $(b/2)^j((4j)!)^{1/4}/(j!)^2$ with successive ratio $O(1/j)$. There exists a polynomial $H$ with $H(z)=1$, degree at most $p=\lfloor n/4\rfloor$ and $\|H(t)\|_4\le e^{-4R}$. To see this, use C.4 with degree $p$ in place of $n$ for the Chebyshev polynomial, and degree $\lceil G\rceil$ for the monomial at $|z|\ge KG$. The tail bounds there hold in fourth norm by $\|t^j\|_4\le(Cj)^j$ from the gamma recurrence, increasing $A_0,K$. The denominator estimate still has $p|v|\ge e^{\epsilon R/3}$ in the Chebyshev region for large $G$.

Test with the conjugate of $q_m(1-H)/(z-t)$, a polynomial in the two variables of degrees at most $2p$ and $p+m$, both at most $n$. Subtract the equation of $h_0$. Since $D(z)=\langle q,h-h_0\rangle$, the bilinear cancellation gives
$$
 |D(z)|\le(\|q-q_m\|_2+\|q_m\|_4\|H\|_4)(\|h\|+\|h_0\|).
$$
This contradicts (C6) for large $G$, uniformly in the frequency. Letting $\epsilon$ decrease proves (E2). $\square$

The lower bound is already forced by parallel resolution. The construction preserves arbitrarily high **finite** perpendicular degrees at the same parallel order. Conversely the upper bound can use perpendicular degree comparable to the parallel one. No assertion of optimal perpendicular degree follows.

### F. Suppression on a strongly sheared line despite a fixed unstable local mode

Consider the second geometry of A with constant $B$ and a length $L>0$ in fixed units. All velocities, weights and drives are fixed. In $\xi=l/L$ take fixed smooth profiles for $b_j(L\xi)$ and $\kappa_{ij}(L\xi)$, satisfying (A1) and $b_j(L\xi)\to\infty$ as $|\xi|\to\infty$. Thus the entire region of appreciable gyroaveraged response contracts in physical space as $L\downarrow0$. Write $g_L,U_{N,L}$ for the heights defined in A1. We retain spatial streaming on the whole line.

The stabilizing influence of shear and the importance of parallel correlation are familiar from Plunk et al. (2014) and Roberg-Clark et al. (2021). The latter's discussion of tunnelling across narrow shear spikes illustrates why our assumption is global. The result below concerns the whole positive spectrum and its constrained upper estimates, including arbitrarily large parallel frequencies and both signs of real frequency.

#### F1. A common finite order for an interval of shear lengths

**Theorem F.** For every $\epsilon>0$ there are a finite order $N$ and a length $L_0>0$ such that no order-$N$ witness with $y\ge\epsilon$ exists for **any** $0 < L\le L_0$. In particular
$$
 \sup_{0 < L\le L_0}g_L\le\sup_{0 < L\le L_0} U_{N,L}\le\epsilon .
$$
For rational $\epsilon>0$ and effective data of A6 in the fixed coordinate, such $N$ and a rational $L_0$ can be computed. For bounded drifts and at least quadratic growth of $b_j$ as specified in F2 we also have $g_L=O(L(1+|\log L|))$.

Use the unitary change of variables to $\xi$, multiplying both unknowns by $\sqrt L$. First apply (A5) in physical frequency, with the same $K,\delta$, to obtain $y\le Y$ and $\|\phi\|\ge b_*$ independent of $L$. Choose the cutoff $\chi$ of (A6) once in $\xi$. Multiply the tested equation by $L$. In the variable $\xi$ this replaces $z,M,W$ by
$$
 \zeta=a+iLy=Lz,\qquad LM,\qquad LW,
$$
and leaves parallel streaming unchanged. For $0 < L\le1$, use (A7)–(A9) with the original $D_*,Y$, upper bounds for $M$ on the fixed box at $L=1$ and the original bound for $WQ$. We obtain a fixed finite starting order and a uniform bound on $|a|$. This step uses the **physical** charge lower bound, even though $\operatorname{Im}\zeta$ may vanish in the limit. Now (A10) and step 3 of A6 give a common finite rank $F_0$ satisfying (A13), after increasing the starting order.

If the assertion failed, take normalized witnesses at orders tending to infinity with $L\to0$. Extract a weak limit of $h$ and a limit $a_*$ of $a$. The weak limit is nonzero by (A13). Each compactly supported spatial test times a fixed velocity polynomial passes to the limit, since $M$ is locally bounded in its coefficients and the scaled terms vanish on the test vectors. By the core in A2 the limit satisfies
$$
 (a_*-u_j x D_\xi)h_j=a_* (Q\phi)_j,\qquad D_\xi=-i\partial_\xi .
$$
Take the spatial Fourier transform. For $a_*\ne0$ at almost every nonzero frequency $k$, the right side is constant in $x$ at fixed $s$. Unless zero, division by $a_*-u_j kx$ violates square integrability. For $a_*=0$ the product $kx$ is nonzero almost everywhere. Both cases force $h=0$, a contradiction. In particular there is no unexamined zero-frequency subspace on the line.

For the effective assertion use exactly (A14) with the scaled residual rows. At stage $m$ include the closed ranges $0\le L\le1/m$, $\epsilon\le y\le Y$ and the bounded interval for $a$, enclosing upper endpoints outwards. The multipliers include $Ly$, still polynomial in bounded real variables. All row errors can therefore be bounded as in A6 on the fixed box for each test. Retain the same $F_0$. If no stage excludes, weak compactness of the padded feasible vectors gives the preceding impossible nonzero solution at $L=0$. The first empty stage supplies $L_0=1/m$ and the maximum of the starting order and the orders used in those rows.

#### F2. A quantitative bound on the whole spectrum

Assume in addition that the drift coefficients are bounded uniformly on the line and in $L$, and that $b_j(L\xi)\ge c_j\xi^2$ outside a fixed interval, with $c_j>0$. In fixed units, for $0 < L\le 1/2$,
$$
 g_L\le CL(1+|\log L|).
$$
This bound applies to the positive long-time amplitude exponent as well. No optimality of the power is assumed. The estimate below is for the actual spectrum. It does not give a row count.

By A4 it suffices to consider a growing eigenmode. In the unitary coordinate $\xi=l/L$, let $\|h\|=1$, $F=Q\phi$, $a=L\operatorname{Re}z$, $y=\operatorname{Im}z$. A hat denotes unitary Fourier transform in $\xi$, with frequency $k$. Write $\rho(x)=e^{-x^2}/\sqrt\pi$. The function $f_j=\widehat F_j(k,s)$ is independent of $x$. The equation gives
$$
 (a-ku_jx)\widehat h_j=a f_j+L\widehat E_j,
 \qquad E=Mh-WF-iy(h-F),\qquad
 \|E/(1+x^2+s)\|\le C.
$$
This holds distributionally and then almost everywhere by local integrability. The bound follows from the coefficient assumptions and (A5). No velocity moment of $|h|^2$ is needed. Let $m_j=\int\widehat h_j\rho\,dx$. By the charge relation,
$$
 \operatorname{Re}\langle m,f\rangle=\|\phi\|^2,\qquad
 \|f\|^2\le(1-\delta)\|\phi\|^2,
$$
using the species sum and measure $dk\,e^{-s}ds$.

Here is the needed angular estimate. For each species, suppress the index and put
$$
 A(k,s)=\|\widehat h\|_{L^2(\rho)}+
       \|\widehat E/(1+x^2+s)\|_{L^2(\rho)}.
$$
Thus $\|A\|\le C$. For $|k|\ge L$ set $d=L/|k|\le1$, $r=a/(ku_j)$. We claim
$$
 \operatorname{Re}(\bar m f)\le (1+\delta/2)|f|^2
       +C\sqrt d\,(1+s) A |f|.
$$
Indeed integrate the equation divided by $ku_j(r-x)$ outside $|x-r|\le d$, bounding the missing integral of $\widehat h$ by Cauchy–Schwarz. This gives
$$
 m=B_d(r)f+O(\sqrt d\,(1+s)A),\qquad
 B_d(r)=r\int_{|x-r|>d}\frac{\rho(x)}{r-x}\,dx .
$$
For the error use $\sup_x(1+x^2+s)^2\rho(x)\le C(1+s)^2$ and the integral $2/d$ of $|r-x|^{-2}$ outside the hole. Uniformly in $d$, $B_d(r)\to1$ as $|r|\to\infty$. On $|x|\le |r|/2$ use dominated convergence. The tail with $|x-r|\ge1$ costs at most $|r|$ times its Gaussian mass. On $d < |x-r| < 1$ subtract $\rho(r)$ by symmetry and bound the result by $2|r|\sup_{|x-r| < 1}|\rho'(x)|$. Hence the claimed estimate holds for $|r|>R$ with fixed large $R$.

On $|r|\le R$ the same subtraction gives $|B_d(r)|\le C_R|r|$. Take the $L^2(\rho)$ norm of
$(r-x)\widehat h=r f+L\widehat E/(ku_j)$ on the missing interval. Its Gaussian mass is at least $c_R d$, so
$$
 c_R'\sqrt d\,|r f|\le C_R d (1+s) A .
$$
This proves the claim also at bounded phase velocities, including $r=0$.

For summation we need a bound uniform in $k$ for $j_0=1,2$,
$$
 \|(1+s)^{j_0} f(k,\cdot)\|_{L^2(e^{-s}ds)}\le C\|\phi\| .
 \tag{F1}
$$
Here and in the proof of (F1) take a single species. Put $R(\xi)=\sqrt{b_j(L\xi)}$. For compactly supported $\phi$, squaring the left side gives a quadratic form in $\phi$ with phases of modulus one and, up to constants, the kernel
$$
 \int_0^\infty (1+s)^{2j_0} e^{-s} J_0(\sqrt{2s}R)J_0(\sqrt{2s}S)\,ds,\quad
 R=R(\xi),\quad S=R(\eta).
$$
Its absolute value is bounded by
$$
 C e^{-(R-S)^2/4}/(1+\sqrt{RS}).
$$
Indeed replace the weight by $e^{-ps}$. Averaging two planar waves of lengths $\sqrt2 R,\sqrt2 S$ over their directions against the planar density $e^{-p|v|^2}/\pi$, then integrating the Gaussian, gives the angular average of
$p^{-1}\exp[-((R-S)^2+2RS(1-\cos\theta))/(2p)]$.
Apply $(1-\partial_p)^{2j_0}$ at $p=1$ under the integral. Absorb the resulting polynomial into half the exponential and integrate using $1-\cos\theta\ge2\theta^2/\pi^2$ for $|\theta|\le\pi$. This gives the bound.

The set $m\le S < m+1$ has length at most $C(m+1)$ by the growth hypothesis, for integers $m\ge0$. The kernel bound thus has uniformly bounded integral in $\eta$. For $R\ge2$ and $R/2\le S\le2R$ the denominator absorbs the length factor and the Gaussian sums uniformly over the unit bins. Elsewhere use $|R-S|\ge S/2$ when $S$ is outside this comparable range, handling bounded $R,S$ separately. Symmetry and the Schur test prove (F1), extended by density to almost every $k$ using Plancherel. Globally $\|(1+s)^{j_0}f\|\le C\|\phi\|$ by $|J_0|\le1$.

For $|k| < L$ bound the cross term by $C\sqrt L\|\phi\|$ from (F1) and $\|m\|\le1$. For $|k|\ge L$ sum the angular estimate. Cauchy–Schwarz bounds its error by a constant times
$$
 \|A\|\left(\int_{|k|\ge L}\frac{L}{|k|}\|(1+s) f(k,\cdot)\|^2\,dk\right)^{1/2}
 \le C\sqrt{L(1+|\log L|)}\,\|\phi\|
$$
by (F1) up to unit frequency and the global estimate thereafter. Summing species gives
$$
 \|\phi\|^2\le(1+\delta/2)(1-\delta)\|\phi\|^2+
 C\sqrt{L(1+|\log L|)}\,\|\phi\|.
$$
Absorbing the first term yields $\|\phi\|\le C\sqrt{L(1+|\log L|)}$.

There is a second small factor in energy production. Write $m_W=\int W\widehat h\,\rho\,dx$ species by species. For $|k|\ge L$ integrate outside the same interval with weight $W$ to get
$$
 m_W=B_{W,d}(r,s) f+O(\sqrt d\,(1+s)^2 A),\qquad
 B_{W,d}=r\int_{|x-r|>d}\frac{W(x,s)\rho(x)}{r-x}\,dx .
$$
The error bound follows as above since $|W|\le C(1+x^2+s)$ and $\sup_x (1+x^2+s)^4\rho(x)\le C(1+s)^4$. The first term has **zero** contribution to the pointwise imaginary part of $\bar m_W f$ because $B_{W,d}$ is real. On $|k| < L$ use $\|m_W/(1+s)\|\le C$ by Cauchy–Schwarz in $x$. Repeating the frequency estimates using (F1) with both powers, and using (A3) and Plancherel, gives
$$
 y\delta\le|\operatorname{Im}\langle m_W,f\rangle|
 \le C\sqrt{L(1+|\log L|)}\,\|\phi\|
 \le CL(1+|\log L|).
$$
All pairings with $W$ here are defined by integrating against the Maxwellian, with $W$ applied to $F$ in the full Hilbert space. This proves the rate.

#### F3. The same central dispersion at every shear

Take one kinetic species, $b(l)=1/2+(l/L)^2$, $M=x^2+s/2$ and the response and drives of (B2.1) with **fixed** $G\ge12$. The frozen central equation at zero parallel wave number has one growing root $z_0$ with $\gamma=\operatorname{Im}z_0>0$ for every $L$. Yet for every $r>0$, $g_L < r\gamma$ for all sufficiently small $L$. For effective inputs and rational $r>0$, find a positive rational lower bound on $\gamma$ by enumerating rational rectangles strictly above the axis until the scalar dispersion has a nonzero winding number with a certified nonzero boundary. This terminates by B2 and isolation. Integration on such a boundary has an effective tail by Maxwell moments and the positive height, and a derivative bound follows by the same denominator estimate. Use Theorem F with any rational tolerance below $r$ times the lower bound. This certifies a separation from the local prediction without claiming exact stability for finite $L$.

At the other extreme the central mode has a finite-time consequence. As $L\to\infty$ there are unit free-energy states $v_L$ for which
$$
 \|e^{-iA_L t}v_L\|_{P_L}=(1+o(1)) e^{\gamma t}
 \qquad(0\le t\le c_0\log L)
$$
for some fixed $c_0>0$. Take the central velocity eigenfunction multiplied by $L^{-1/4}\psi(l/\sqrt L)$ for a smooth compactly supported unit packet $\psi$, and normalize. The normalization stays bounded above and away from zero by (A1). The velocity eigenfunction has all polynomially weighted norms finite since its denominator is separated from the real axis. The streaming residual costs $O(L^{-1/2})$. On the support, the change in $b$ is $O(L^{-1})$ and hence the changes of $Q,WQ$ in operator norm restricted there are $O(L^{-1})$ by the differentiable Bessel series in A6. Applying $P_L^{-1}$ to the residual of (A2) shows $\|(A_L-z_0)v_L\|_{P_L}=O(L^{-1/2})$. Duhamel's formula and A2's common bound $e^{Ct}$ give relative error at most $C' L^{-1/2}t e^{\max(C-\gamma,0)t}$, which tends uniformly to zero for small enough $c_0$.

Thus a frozen growing root gives no positive shear-independent lower bound for long-time growth, although it predicts arbitrarily large finite amplification along the weak-shear family. Landreman, Plunk and Dorland (2015) demonstrated transient amplification numerically in a different, weakly collisional slab. Our packet estimate does not assert a growing eigenvalue for large finite $L$, nor does it exclude one. The coefficients in this example prescribe a linear model. No equilibrium reconstruction, collision threshold or nonlinear confinement prediction is inferred.

## 参考文献

- Costello and Plunk (2025). [Tightening energetic bounds on linear gyrokinetic instabilities](https://doi.org/10.1017/S0022377825100767).
- Helander and Plunk (2021). [Upper Bounds on Gyrokinetic Instabilities in Magnetized Plasmas](https://doi.org/10.1103/PhysRevLett.127.155001).
- Colbrook, Roman and Hansen (2019). [How to Compute Spectra with Error Control](https://doi.org/10.1103/PhysRevLett.122.250201).
- [Geodesic extended modes in low magnetic shear tokamaks and stellarators](https://doi.org/10.1017/S0022377826102293) (2026), §2.1.
- [Gearhart–Prüss growth-bound criterion, Theorem 2.1 and equation (2.4)](https://arxiv.org/pdf/2007.04711).
- Plunk, Helander, Xanthopoulos and Connor (2014). [Collisionless microinstabilities in stellarators. III. The ion-temperature-gradient mode](https://doi.org/10.1063/1.4868412).
- Biglari, Diamond and Rosenbluth (1989). [Toroidal ion-pressure-gradient-driven drift instabilities and transport revisited](https://doi.org/10.1063/1.859206).
- Ivanov and Adkins (2023). [An analytical form of the dispersion function for local linear gyrokinetics in a curved magnetic field](https://doi.org/10.1017/S0022377823000077).
- Smolyakov, Yagi and Kishimoto (2002). [Short Wavelength Temperature Gradient Driven Modes in Tokamak Plasmas](https://doi.org/10.1103/PhysRevLett.89.125005).
- Podavini et al. (2025). [Energetic bounds on gyrokinetic instabilities. Part 5. Contrasting optimal and normal modes over the geometric landscape](https://doi.org/10.1017/S0022377825000479).
- Jarmén (1997). [Toroidal ion temperature gradient mode stability at large temperature gradients](https://doi.org/10.1088/0031-8949/56/6/016). Access limited as stated in B2.
- Frei, Hoffmann and Ricci (2022). [Local gyrokinetic collisional theory of the ion-temperature gradient mode](https://doi.org/10.1017/S0022377822000344).
- Mandell, Dorland and Landreman (2018). [Laguerre–Hermite pseudo-spectral velocity formulation of gyrokinetics](https://doi.org/10.1017/S0022377818000041).
- [A Ritz variational principle for local collisionless gyrokinetic instabilities](https://doi.org/10.1017/S0022377825100457) (2025).
- Costello and Plunk (2026). [Thermodynamic bounds on linear gyrokinetic microinstabilities](https://indico.epfl.ch/event/12/contributions/228/), EPFL workshop abstract.
- Gupta et al. (2026). [Scaling laws for the cutoff wavenumber of the short-wavelength ion-temperature-gradient mode in a Z-pinch](https://arxiv.org/abs/2602.09827), preprint.
- Roberg-Clark, Plunk and Xanthopoulos (2021). [Calculating the linear critical gradient for the ion-temperature-gradient mode in magnetically confined plasmas](https://doi.org/10.1017/S0022377821000507).
- Landreman, Plunk and Dorland (2015). [Generalized universal instability: transient linear amplification and subcritical turbulence](https://doi.org/10.1017/S0022377815000495).
- NIST Digital Library of Mathematical Functions, [§10.17](https://dlmf.nist.gov/10.17) and [§10.40](https://dlmf.nist.gov/10.40).
- Rodríguez and Zocco (2025). [The kinetic ion-temperature-gradient-driven instability and its localisation](https://doi.org/10.1017/S0022377824001120).
