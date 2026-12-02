# Critical center layers and uniform temporal crossover in Carreau pipe dispersion

## Abstract

We study Taylor–Aris dispersion in a circular pipe under an explicitly assumed local scalar inverse-viscosity diffusion law. Retaining the actual Carreau constitutive inverse, we resolve the large-Carreau-number coefficient across the threshold \(n=1/5\): an integrable power-law branch, a critical logarithm with finite constant, and a center-controlled power. A uniform expansion across the critical index gives a moving-window crossover and its next constant term. For measurable mobilities comparable to \(\varepsilon+x^\alpha\), we construct the natural continuous conservative stationary reversible Markov process and prove matching variance bounds, uniformly in time, the regularization floor, and the mobility profile; the same mobility determines the shear. The critical variance is of order \(t\log(2+\min\{t,\varepsilon^{-1/2}\})\), while above criticality a matched power crosses to a finite-floor linear regime. An exact model reduction retains both radial shear and spatially varying axial molecular diffusion. Finally, when the high-shear viscosity ratio satisfies \(\beta C^q\to b\lt \infty\), we identify its limiting mobility and the exact leading coefficients in all three static regimes. The conclusions concern stationary transverse initialization in this constitutive model, and establish variance laws rather than a Gaussian limit or experimental validation.

## 1. Problem, main results and relation to existing work

A large long-time dispersion coefficient is useful only after the transverse dynamics has mixed on the observation scale. In a strongly shear-thinning fluid, the outer power-law description and the low-shear center of the pipe generate very different diffusivities under an inverse-viscosity assumption. A small center area can therefore control a transport coefficient, and a limit taken in the rheological parameter need not be uniform in time.

The starting physical model and its ordinary steady-cell representation are due to the shear-dependent analysis of Boyko and Stone [B26]. We retain their local scalar assumption rather than attempting to derive it microscopically. Their integrable power-law expression contains the factor \((5n-1)(7n+1)\). That expression and the visible factor \(5n-1\) are prior work. A rational formula continued through its pole cannot substitute for the center-layer calculation.

Write
\[
q=(1-n)/n,\qquad \alpha=q/2,\qquad
C=\lambda_CGa/(2\mu_0),\qquad 0\lt n\lt 1.
\]
Section 2 proves, for zero high-shear plateau,
\[
\mathcal B_n(C)\sim
\begin{cases}
\dfrac{32n^4}{3(3n+1)^2(5n-1)(7n+1)}\,C^q,&n\gt 1/5,\\[2mm]
C^4\log C/72,&n=1/5,\\[1mm]
\dfrac{64n^4}{5(1+n)^2(1+3n)^2(3-5n)(1-5n)}\,C^{2/n-6},&n\lt 1/5.
\end{cases}
\]
The first branch recovers the known integrable power-law coefficient. At criticality we additionally determine
\[
\mathcal B_{1/5}(C)/C^4=\log C/72-1/480+o(1).
\]
A single finite-primitive calculation gives a remainder uniform for \(q\in[3,5]\). With \(L=\log C\) and \(q=4+z/L\), the next finite term throughout any bounded \(z\)-window is
\[
\frac{\mathcal B_{4+z/L}(C)}{C^{4+z/L}}
=\frac{L}{72}\frac{e^z-1}{z}
+\frac{20-29e^z}{4320}+O_M(L^{-1}),\qquad |z|\le M,
\]
where the quotient takes its continuous value at zero.

The main time-dependent theorem is not inferred from these steady coefficients. Section 3 uses a genuine closed Dirichlet form and the same actual mobility \(h\) in both diffusion and velocity. It proves matching variance bounds for the entire measurable class
\(c_-(\varepsilon+x^\alpha)\le h(x)\le c_+(\varepsilon+x^\alpha)\).
The constants depend on \(\alpha,c_-,c_+\), chosen before the profile, floor and time. The proof compares the exact variance kernel with a resolvent, then proves two-sided variational estimates, including the critical logarithmic lower bound. No uniform spectral gap, eigenfunction expansion into a discrete spectrum, or assumed covariance tail is required.

Section 4 determines a second distinguished limit. If \(\beta C^q\to b\lt \infty\), the normalized actual mobility converges to the uniquely determined profile
\[
b h_b(x)+x^{-(1-n)/2}h_b(x)^n=1.
\]
With \(a_b=\int_0^1(1-x)h_b(x)\,dx\), the critical leading coefficient is \(2a_b^2\), and the center-controlled coefficient is \(2a_b^2J_q^\infty\). Thus a nonzero finite scaled plateau changes the coefficient while preserving the corresponding center exponent. The iterated large-\(b\) limit is distinguished explicitly from a fixed-positive-\(\beta\) limit.

Section 5 returns to the pressure-driven model without changing its transverse generator or axial noise. For each finite \(C\), it recovers
\(D_{\rm eff}=D_0(\mathcal A+{\rm Pe}^2\mathcal B)\) exactly. Uniformly on bounded \(\beta C^q\) ranges, it identifies the intermediate critical or anomalous window and its final finite-\(C\) linear variance.

### Prior methods and scope of the increment

General Green–Kubo, covariance, spectral and cell formulas are established tools. Alexandre, Guérin and Dean [AGD21] treat generalized Taylor dispersion with spatially varying diffusion and give finite-time and long-time formulas. Young and Jones [YJ91] already discuss anomalous shear dispersion, including logarithmic enhancement and examples with an initially mixed transverse distribution. Neither stationarity nor the existence of a \(t\log t\) law is claimed here as a new discovery.

Vedel, Hovad and Bruus [VHB14] analyze transient dispersion from a point concentration, using ordinary transverse diffusion. Feng and Chu [FC26] study a dominant-mode memory closure for a reduced rod-transport model. Xue and Mani [XM26] give a rigorous moment-matched closure, with constant positive transverse diffusivity, a positive Poincaré constant, and a constant-diffusivity pipe benchmark. Their resolvent and transient-response methods, including the ordinary pipe variance formulas, are also prior work. The present theorems address a distinct problem: a profile-uniform degenerating transverse family, coupled to the actual rheological shear, and the competition between center regularization, finite viscosity plateau and observation time.

Camassa, Lin and McLaughlin [CLM10] derive exact all-time variance formulas and anomalous-to-Taylor transitions for pipe and channel flows with constant molecular diffusivity, including transversely uniform initial data. Coti Zelati and Gallay [CG23] prove enhanced-dissipation and Taylor-dispersion decay estimates for parallel shear flows with constant molecular diffusivity; their modewise decay problem differs from the coupled, spatially degenerating mobility family considered here.

Closed-form representation, continuous functional calculus, measure representation and spectral theorems are standard analytical inputs. Section D.2 gives an explicit stationary continuous-process construction for the particular form. No strong-Markov or Hunt property is needed or asserted here. We prove the model-dependent inequalities explicitly. The comparison with earlier papers is limited to the specified models and retrieved materials; it is not a certification of worldwide priority.

### Reading guide and conventions

Section 2 provides the exact inverse, finite integrals, three static branches and the critical uniform expansion. Section 3 proves the autonomous uniform temporal theorem. Section 4 adds the distinguished positive-plateau coefficients. Section 5 derives the exact physical normalization and observational window. The notation \(\sim\) denotes ratio tending to one; \(\asymp\) denotes two positive multiplicative bounds with the explicitly stated parameter dependence. An infinite nonnegative energy is retained as \(+\infty\), never converted to a real-valued zero. The Newtonian endpoint is treated separately.



## 2. Static coefficients and the critical index

This section gives complete proofs for the static problem. All limits in the
large parameter \(C\) mean \(C\to+\infty\). Except in the explicitly uniform
results, constants may depend on the fixed constitutive index \(n\).

### S.1. Actual constitutive inverse and cell quantities

For \(0\lt n\leq1\) and \(0\leq\beta\leq1\), define on the real line
\[
H_{n,\beta}(s)
=s\{\beta+(1-\beta)(1+s^2)^{(n-1)/2}\}.
\tag{S2a}
\]
At the boundary \(\beta=1\), \(H_{n,1}(s)=s\) and \(W_{n,1}=1\) for every index; the inverse and comparison arguments below include this boundary.
The zero-plateau case is denoted by \(H_n=H_{n,0}\).
Its derivative and logarithmic derivative are
\[
H_n'(s)=(1+s^2)^{(n-3)/2}(1+ns^2)\gt 0,\qquad
\frac{sH_n'(s)}{H_n(s)}
=\frac{1+ns^2}{1+s^2}\in[n,1]\quad(s\gt 0).
\tag{S2}
\]
The derivative of \(H_{n,\beta}\) is
\(\beta+(1-\beta)H_n'\gt 0\). Both maps are continuous and odd, and
\(H_n(s)\sim s^n\) as \(s\to+\infty\). Hence \(H_{n,\beta}\) is a
strictly increasing continuous bijection of \(\mathbb R\). Write
\(s_{n,\beta}=H_{n,\beta}^{-1}\) for its actual inverse. It is continuous,
strictly increasing, odd, and nonnegative on the nonnegative half-line.

Define the fluidity by its everywhere regular reciprocal formula:
\[
W_{n,\beta}(t)
=\{\beta+(1-\beta)(1+s_{n,\beta}(t)^2)^{(n-1)/2}\}^{-1}.
\tag{S3a}
\]
It is positive and continuous, \(W_{n,\beta}(0)=1\), and
\(s_{n,\beta}(t)=tW_{n,\beta}(t)\). Only at \(t\ne0\) is this also
the quotient \(s_{n,\beta}(t)/t\). In particular, a division convention
at zero is not used to define the endpoint.

For \(0\lt n\lt 1\), set
\[
q=\frac{1-n}{n}\gt 0,\qquad \alpha=\frac q2,\qquad
a(q)=\frac1{(\alpha+1)(\alpha+2)}
=\frac4{(q+2)(q+4)}.
\]
In the zero-plateau case, suppress \(\beta\) in the notation. The
constitutive equation gives
\[
W_n(t)=(1+s_n(t)^2)^{(1-n)/2},\qquad
W_n(t)^{2/q}=t^2+W_n(t)^{-2}.
\tag{S3}
\]
Indeed \(W^{2(q+1)/q}=1+t^2W^2\); dividing by the positive \(W^2\)
gives (S3). It remains valid at \(t=0\).

For \(x,y\in[0,1]\), let
\[
k(x,y)=\min(x,y)\{1-\max(x,y)\},\qquad
(Th)(x)=\int_0^1k(x,y)h(y)\,dy.
\]
For \(C\gt 0\), define
\[
w_C(x)=W_n(C\sqrt x),\qquad f_C=Tw_C,\qquad
\mathcal A_n(C)=\int_0^1w_C(x)\,dx,\qquad
\mathcal B_n(C)=\int_0^1\frac{f_C(x)^2}{xw_C(x)}\,dx.
\tag{S1}
\]
For a positive plateau the same definitions use \(W_{n,\beta}\) and
are denoted by \(\mathcal A_{n,\beta},\mathcal B_{n,\beta}\).
The energy integrand is understood by its continuous extension at
zero; changing its value at this one point does not change the integral.

For every integrable \(h\), splitting the Green kernel at \(y=x\) gives
\[
(Th)(x)=(1-x)\int_0^xyh(y)\,dy
       +x\int_x^1(1-y)h(y)\,dy.
\tag{S1b}
\]
This proves the endpoint values and the positivity/order properties
of \(T\). For continuous \(h\), differentiation of the two primitives
gives
\[
(Th)'(x)=\int_x^1h(y)\,dy-\int_0^1yh(y)\,dy,\qquad
-(Th)''(x)=h(x).
\tag{S1c}
\]
Thus \(Th\) is the unique twice continuously differentiable solution
of this equation with zero values at both endpoints: the difference
of two solutions has zero second derivative and is affine with zero
endpoint values. Moreover
\[
\frac{(Th)(x)}x\longrightarrow\int_0^1(1-y)h(y)\,dy
\quad\hbox{as }x\downarrow0.
\tag{S1d}
\]
For general integrable \(h\), this endpoint formula also follows by
dominated convergence, since \(0\leq k(x,y)/x\leq1\) for \(x\gt 0\).

If \(h\) is continuous and strictly positive, choose \(0\lt m\leq h\leq M\).
The order property gives
\[
\frac m2x(1-x)\leq(Th)(x)\leq\frac M2x(1-x).
\]
Consequently its cell energy is finite and strictly positive, with
\[
\frac{m^2}{48M}\leq
\int_0^1\frac{(Th)^2}{xh}\,dx
\leq\frac{M^2}{48m}.
\tag{S1e}
\]
All the finite-\(C\) quantities above are therefore genuine finite
integrals. At the independent Newtonian endpoint \(n=1\), one has
\(W_{1,\beta}=1\), \(T1=x(1-x)/2\), and exactly
\[
\mathcal A_{1,\beta}=1,\qquad \mathcal B_{1,\beta}=\frac1{48}.
\tag{S1f}
\]

### S.2. Constitutive and Green error bounds

The power identity (S3) immediately implies
\[
\max(1,t^q)\leq W_n(t)\leq(1+t^2)^{q/2}
\leq K_q(1+t^q),\qquad
K_q=2^{\max(q/2-1,0)},\quad t\geq0.
\tag{S4}
\]
For the last inequality, use subadditivity of \(u^{q/2}\) when
\(q/2\leq1\), and the two-term convexity bound when \(q/2\geq1\).
Thus, with \(\varepsilon=C^{-q}\) and \(C\geq1\),
\[
\frac12(\varepsilon+x^\alpha)
\leq C^{-q}w_C(x)
\leq K_q(\varepsilon+x^\alpha),\qquad x\in[0,1].
\tag{S5}
\]

Define \(E_n(t)=W_n(t)-t^q\geq0\). For \(t\geq1\), rewrite (S3) as
\[
W_n(t)=t^q\{1+t^{-2}W_n(t)^{-2}\}^{q/2}.
\]
Here \(0\leq t^{-2}W_n(t)^{-2}\leq t^{-2q-2}\leq1\). The
mean-value theorem for \(u\mapsto(1+u)^{q/2}\) gives
\[
0\leq E_n(t)\leq
M_qt^{-q-2},\qquad
M_q=\frac q2\max(1,2^{q/2-1}).
\tag{S6}
\]
Since \(E_n\) is bounded on \([0,1]\), the nonnegative integral
\[
L_n=\int_0^\infty tE_n(t)\,dt
\]
is finite. In particular \(W_n(t)/t^q\to1\).

The power-source Green solution is
\[
T(x^\alpha)=a(q)x(1-x^{\alpha+1}).
\]
It can be obtained from (S1b), or checked by two differentiations and
the endpoint values. Put
\[
G_C(x)=\frac{f_C(x)}{C^qx}\quad(x\gt 0),\qquad
G_C(0)=C^{-q}\int_0^1(1-y)w_C(y)\,dy .
\]
The endpoint definition is its actual continuous extension. Using
\(0\leq k(x,y)/x\leq1\), then \(t=C\sqrt y\), yields
\[
\begin{split}
0&\leq G_C(x)-a(q)(1-x^{\alpha+1})\\
&\leq C^{-q}\int_0^1E_n(C\sqrt y)\,dy
=2C^{-q-2}\int_0^CtE_n(t)\,dt
\leq2L_nC^{-q-2}.
\end{split}
\tag{S7}
\]
The same bound at \(x=0\) follows from (S1d). Applying the same
one-dimensional error integral to the average gives the more precise
mean-diffusivity estimate
\[
0\leq \mathcal A_n(C)-\frac{C^q}{\alpha+1}
\leq2L_nC^{-2},
\qquad
\mathcal A_n(C)\sim\frac{2n}{1+n}C^q .
\tag{S8}
\]

### S.3. The exact core integral and three static regimes

The substitution \(x=(t/C)^2\) gives the exact master identity
\[
\mathcal B_n(C)
=2C^{2q-4}\int_0^C\frac{t^3}{W_n(t)}
                 G_C(t^2/C^2)^2\,dt .
\tag{S12}
\]
There is no endpoint singularity in this finite substitution:
\(f_C(x)=C^qxG_C(x)\), \(G_C\) is continuous, and \(w_C\geq1\).
The transformed integrand also has a continuous zero value at \(t=0\).

Let
\[
J_q(C)=\int_0^C\frac{t^3}{W_n(t)}\,dt,\qquad
\delta_C=2L_nC^{-q-2},
\]
and replace \(G_C(t^2/C^2)\) in (S12) by
\(a(q)\{1-(t/C)^{q+2}\}\), obtaining \(\widetilde{\mathcal B}_n(C)\).
Because both the error and the latter factor are nonnegative,
\[
0\leq\mathcal B_n(C)-\widetilde{\mathcal B}_n(C)
\leq2C^{2q-4}(2a(q)\delta_C+\delta_C^2)J_q(C).
\tag{S13}
\]
Splitting \(J_q\) at \(1\) and using \(W_n(t)\geq t^q\) shows, for
\(C\geq2\), that \(J_q(C)\) is bounded by a constant times
\(C^{4-q}\), \(\log C\), or \(1\), according as \(q\lt 4\), \(q=4\),
or \(q\gt 4\). Thus the unnormalized replacement errors are respectively
\(O(C^{-2})\), \(O(C^{-2}\log C)\), and \(O(C^{q-6})\).

### The integrable branch

If \(q\lt 4\), equivalently \(1/5\lt n\lt 1\), then
\[
\frac{\mathcal B_n(C)}{C^q}
=\int_0^1\frac{xG_C(x)^2}{C^{-q}w_C(x)}\,dx.
\]
For \(x\gt 0\), the integrand converges to
\(a(q)^2x^{1-\alpha}(1-x^{\alpha+1})^2\).
By (S4) and (S7), its absolute value is bounded uniformly for \(C\geq1\)
by a constant times \(x^{1-\alpha}\), which is integrable exactly when
\(\alpha\lt 2\). Dominated convergence therefore proves
\[
\begin{split}
\lim_{C\to\infty}\frac{\mathcal B_n(C)}{C^q}
&=a(q)^2\left\{\frac1{2-\alpha}-\frac23+\frac1{\alpha+4}\right\}\\
&=\frac{32n^4}
{3(3n+1)^2(5n-1)(7n+1)} .
\end{split}
\tag{S9}
\]
The equality follows by integrating the three powers in the expanded
square. For \(\alpha\geq2\), that nonnegative power-source integrand
instead has a divergent improper integral: its square factor tends to
one at zero, so it is bounded below by a positive multiple of
\(x^{1-\alpha}\) near zero. Continuing the rational expression in (S9)
across \(n=1/5\) does not evaluate this divergent integral.

### A finite primitive, including its removable branches

Set \(s=s_n(C)\), \(Z=1+s^2\), and \(m=(5n-1)/2\).
First changing variables \(t=H_n(s)\), and then \(y=s^2\), gives
\[
2J_q(C)=\int_0^{s_n(C)^2}
y(1+y)^{(5n-7)/2}(1+ny)\,dy.
\tag{S15a}
\]
These are finite substitutions between continuously differentiable,
strictly increasing maps; their Jacobians follow from (S2).
Define
\[
P_r(Z)=
\begin{cases}(Z^r-1)/r,&r\ne0,\\ \log Z,&r=0.\end{cases}
\]
For fixed \(Z\gt 0\), continuity at \(r=0\) follows either from
differentiating \(Z^r\) in \(r\), or from the integral
\(P_r(Z)=\int_1^Z v^{r-1}\,dv\).
Expanding the polynomial numerator in (S15a) and integrating gives,
for every \(0\lt n\lt 1\),
\[
2J_q(C)=nP_m(Z)+(1-2n)P_{m-1}(Z)+(n-1)P_{m-2}(Z).
\tag{S15b}
\]
This formula includes the logarithmic cases without dividing by zero.

### The critical index and its finite constant

At \(n=1/5\), so that \(q=4\), (S15b) becomes
\[
J_4(C)=\frac1{10}\log Z+\frac1{10}
       -\frac3{10Z}+\frac1{5Z^2}.
\tag{S15}
\]
The constitutive endpoint relation is
\[
C=Z^{1/10}(1-Z^{-1})^{1/2}.
\]
As \(C\to\infty\), also \(Z\to\infty\), and thus
\[
J_4(C)-\log C\longrightarrow\frac1{10}.
\]
In the expanded square defining \(\widetilde{\mathcal B}\), the other
two integrals are
\[
M_1(C)=\int_0^C\frac{t^9}{W_{1/5}(t)}\,dt,\qquad
M_2(C)=\int_0^C\frac{t^{15}}{W_{1/5}(t)}\,dt.
\]
The tail limit \(W_{1/5}(t)/t^4\to1\) implies
\(M_1(C)/C^6\to1/6\) and \(M_2(C)/C^{12}\to1/12\).
For completeness, split either integral at a sufficiently large fixed
threshold, use \(1\pm\eta\) bounds for \(t^4/W_{1/5}(t)\) on the tail,
divide by the indicated power, and then let \(\eta\downarrow0\).
Since \(a(4)=1/12\), (S12)--(S13) now give
\[
\begin{split}
\frac{\mathcal B_{1/5}(C)}{C^4}-\frac{\log C}{72}
&\longrightarrow
\frac1{72}\left\{\frac1{10}-\frac13+\frac1{12}\right\}\\
&=-\frac1{480}.
\end{split}
\tag{S10}
\]
In particular \(\mathcal B_{1/5}(C)\sim C^4\log C/72\).

### The center-controlled branch

If \(0\lt n\lt 1/5\), then \(q\gt 4\), and \(t^3/W_n(t)\) is integrable over
\([0,\infty)\), by (S4). In (S15b), all three exponents \(m,m-1,m-2\)
are strictly negative. Letting \(Z\to\infty\) is consequently legitimate
and gives
\[
J_q(\infty)
=-\frac{n}{5n-1}-\frac{1-2n}{5n-3}-\frac15
=\frac2{5(3-5n)(1-5n)}.
\tag{S17}
\]
Equivalently, one may pass to the nonnegative improper integral in
(S15a) before evaluating its three convergent terms. No analytic
continuation of a divergent integral is involved.

For each fixed \(t\), (S7) implies
\(G_C(t^2/C^2)\to a(q)\). For \(C\geq1\), the same bound gives a
constant upper bound for \(G_C\). Extend the integrand in (S12) by
zero for \(t\gt C\); it is then dominated by a fixed constant times the
integrable \(t^3/W_n(t)\). Dominated convergence and (S17) yield
\[
\begin{split}
\lim_{C\to\infty}\frac{\mathcal B_n(C)}{C^{2q-4}}
&=2a(q)^2J_q(\infty)\\
&=\frac{64n^4}
{5(1+n)^2(1+3n)^2(3-5n)(1-5n)} .
\end{split}
\tag{S11}
\]
Since \(2q-4=2/n-6\), this is the stated anomalous static exponent.
It holds for every fixed \(n\in(0,1/5)\), with no restriction to the
compact index window considered next.

### U. Uniform passage through the critical index

Write \(n=(q+1)^{-1}\) and restrict only in this section to
\[
3\leq q\leq5,\qquad C\geq1,\qquad
k(q)=\frac{2q-3}{5(3q-2)}.
\]
Every occurrence of \(O(\cdot)\) in this section has one constant
independent of both \(q\) and \(C\), unless a subscript is displayed.
Define the removable quotient
\[
Q(C,q)=
\begin{cases}(C^{q-4}-1)/(q-4),&q\ne4,\\
\log C,&q=4.
\end{cases}
\tag{U0}
\]
We will prove
\[
\boxed{\quad
\frac{\mathcal B_q(C)}{C^q}
=2a(q)^2\left[
Q(C,q)+k(q)C^{q-4}-\frac13+\frac1{q+8}
\right]+O(C^{-5}).
\quad}
\tag{U1}
\]
Here \(\mathcal B_q\) means \(\mathcal B_{1/(q+1)}\).

### Uniform constitutive estimates

On \(q\in[3,5]\), the explicit constant in (S6) is at most
\(5\sqrt2\). On \(0\leq t\leq1\), \(0\leq E_n(t)\leq4\sqrt2\).
It follows that
\[
L_n\leq2\sqrt2+\frac{5\sqrt2}{3}
=\frac{11\sqrt2}{3}.
\]
Using \(W_n(t)\geq t^q\), we therefore have the simultaneous estimates
\[
\begin{split}
0&\leq E_n(t)\leq Kt^{-q-2},\\
\left|\frac{t^3}{W_n(t)}-t^{3-q}\right|
&=\frac{t^3E_n(t)}{W_n(t)t^q}
\leq Kt^{1-3q}\qquad(t\geq1),\\
0&\leq G_C(x)-a(q)(1-x^{(q+2)/2})
\leq KC^{-q-2}\qquad(x\in[0,1]).
\end{split}
\tag{U7}
\]

### Uniform finite part of the core integral

Let \(d=4-q\in[-1,1]\),
\(m=d/(2(q+1))\), and \(Z=1+s_n(C)^2\).
The exact endpoint identity is
\[
C=Z^{1/(2(q+1))}(1-Z^{-1})^{1/2},
\qquad C^d=Z^m(1-Z^{-1})^{d/2}.
\tag{U9}
\]
For \(C\geq1\), necessarily \(Z\gt 2\): at \(Z=2\), the square of the
right side in the first identity is \(2^{1/(q+1)-1}\lt 1\), and the
map is strictly increasing.

The finite primitive (S15b), with its logarithmic interpretation at
\(d=0\), gives
\[
J_q(C)=
\frac{Z^m-1}{d}+k(q)
-\frac{q-1}{3q-2}Z^{m-1}+\frac15Z^{m-2}.
\tag{U10}
\]
The first term at \(d=0\) is \(\log Z/(2(q+1))\).
Subtracting the corresponding finite expression involving \(C^d\)
gives
\[
J_q(C)=
\begin{cases}(C^{4-q}-1)/(4-q),&q\ne4,\\
\log C,&q=4,
\end{cases}
+k(q)+R_q(C),
\tag{U8}
\]
where, for \(y=Z^{-1}\),
\[
R_q(C)=Z^m F_d(y)
-\frac{q-1}{3q-2}Z^{m-1}+\frac15Z^{m-2},\qquad
F_d(y)=
\begin{cases}
[1-(1-y)^{d/2}]/d,&d\ne0,\\
-\tfrac12\log(1-y),&d=0.
\end{cases}
\tag{U13}
\]
The integral identity
\[
F_d(y)=\frac12\int_0^y(1-v)^{d/2-1}\,dv
\]
both justifies the removable value and, for \(0\leq y\leq1/2\),
gives \(0\leq F_d(y)\leq\sqrt2\,y\), uniformly in \(d\in[-1,1]\).
The other coefficients in (U13) are uniformly bounded, so
\[
|R_q(C)|\leq K Z^{m-1}.
\]
Since \(2-3q\lt 0\), (U9) also gives
\[
C^{2-3q}
=Z^{m-1}(1-Z^{-1})^{(2-3q)/2}\geq Z^{m-1}.
\]
We have proved the genuinely uniform core estimate
\[
|R_q(C)|\leq KC^{2-3q}.
\tag{U14}
\]
This proof only rearranges finite integrals and continuous removable
expressions, including at \(q=4\).

### The two weighted moments and Green replacement

Put
\[
M_1(q,C)=\int_0^C\frac{t^{q+5}}{W_n(t)}\,dt,\qquad
M_2(q,C)=\int_0^C\frac{t^{2q+7}}{W_n(t)}\,dt .
\]
Multiplying the reciprocal estimate in (U7) by \(t^{q+2}\) and
\(t^{2q+4}\), respectively, gives
\[
\left|M_1-\frac{C^6}{6}\right|\leq K,\qquad
\left|M_2-\frac{C^{q+8}}{q+8}\right|
\leq KC^{6-q}.
\tag{U15}
\]
Indeed, on \([1,C]\), the error integrands are bounded by
\(Kt^{3-2q}\) and \(Kt^{5-q}\).
The first integral is bounded uniformly because \(3-2q\leq-3\);
the second is at most \(KC^{6-q}/(6-q)\), with \(6-q\geq1\).
The intervals \([0,1]\) give a uniform bounded error, using
\(W_n\geq1\) and the positive exponents.

For \(q\geq3\), the same elementary split gives \(J_q(C)\leq C\):
its part below \(1\) is at most \(1/4\), and the remaining integrand
is at most \(1\). Combining this fact, (S13), and (U7) proves
\[
\frac{\mathcal B_q(C)}{C^q}
=2a(q)^2C^{q-4}
\{J_q(C)-2C^{-q-2}M_1+C^{-2q-4}M_2\}
+O(C^{-5}).
\tag{U19}
\]
For example, the leading replacement error after normalization is
\(O(C^{q-4}C^{-q-2}J_q(C))=O(C^{-5})\).
The square-error term is smaller. Substituting (U8), (U14), and
(U15) into (U19), the three additional errors have sizes
\(O(C^{-2q-2})\), \(O(C^{-6})\), and \(O(C^{-2q-2})\).
All are \(O(C^{-5})\) throughout \(q\in[3,5]\).
Finally
\[
C^{q-4}\frac{C^{4-q}-1}{4-q}=Q(C,q)
\]
with the same continuous value at \(q=4\). This proves (U1).

### Moving critical windows, including their next constant

Define the entire real divided difference
\[
\mathcal F(z)=
\begin{cases}(e^z-1)/z,&z\ne0,\\1,&z=0.\end{cases}
\]
If \(q=q(C)\in[3,5]\) and \((q-4)\log C\to z\in\mathbb R\),
then necessarily \(q\to4\). Since
\(Q(C,q)=\log C\,\mathcal F((q-4)\log C)\), (U1) gives
\[
\frac{\mathcal B_q(C)}{C^q\log C}
\longrightarrow \frac{\mathcal F(z)}{72}.
\tag{U2}
\]
The remaining terms vanish after division by \(\log C\), since
\(C^{q-4}\) stays bounded on such a path.

The uniform estimate also yields the following sharper statement,
which fixes the finite term throughout each bounded moving window.
For every fixed \(M\lt \infty\), uniformly for \(|z|\leq M\), set
\(L=\log C\) and \(q=4+z/L\). For all sufficiently large \(C\),
these indices belong to \([3,5]\), and
\[
\boxed{\quad
\frac{\mathcal B_{4+z/L}(C)}{C^{4+z/L}}
=\frac{L}{72}\mathcal F(z)
 +\frac{20-29e^z}{4320}+O_M(L^{-1}).
\quad}
\tag{U3}
\]
To prove this with a uniform remainder, put \(A(q)=2a(q)^2\).
The rational functions \(A(q),k(q)\), and \(1/(q+8)\) have bounded
first and second derivatives on \([3,5]\). Taylor's theorem therefore
holds uniformly in \(|z|\leq M\), and
\[
A(4)=\frac1{72},\qquad A'(4)=-\frac7{864},
\qquad k(4)=\frac1{10}.
\]
Using \(C^{q-4}=e^z\), the \(L^0\) term in (U1) is exactly
\[
-\frac7{864}z\mathcal F(z)
+\frac1{72}\left(\frac{e^z}{10}-\frac14\right)
=\frac{20-29e^z}{4320}.
\]
The Taylor remainder in the coefficient multiplying
\(L\mathcal F(z)\) is \(O_M(L^{-1})\); the other coefficient
remainders have the same or smaller order. The \(O(C^{-5})\)
remainder is smaller still. At \(z=0\), (U3) recovers the exact
critical finite term \(-1/480\).

### S.4. Positive-plateau comparison and its distinct uses

Fix \(0\lt n\lt 1\), \(C\gt 0\), and \(0\leq\beta\leq1\). Define
\[
\Delta=\beta\{W_n(C)-1\}\geq0,\qquad
\theta=(1+\Delta)^{-1/n}.
\]
We claim that
\[
\theta W_n(t)\leq W_{n,\beta}(t)\leq W_n(t),
\qquad 0\leq t\leq C .
\tag{S18}
\]
First \(H_{n,\beta}\geq H_n\) on the nonnegative half-line, so their
inverses have the reverse order. Next, on \(0\leq s\leq s_n(C)\),
\[
H_{n,\beta}(s)
=H_n(s)\left\{1+\beta\left(\frac{s}{H_n(s)}-1\right)\right\}
\leq(1+\Delta)H_n(s).
\]
At \(s=0\) the displayed factor is interpreted by its continuous
value \(1\). Its upper bound follows because
\(s/H_n(s)=(1+s^2)^{(1-n)/2}\) is increasing.
The two inverse comparisons consequently give
\[
s_n(t/(1+\Delta))\leq s_{n,\beta}(t)\leq s_n(t).
\]
To finish, integrate (S2) between \(rs\) and \(s\), for
\(0\lt r\leq1\), obtaining
\[
rH_n(s)\leq H_n(rs)\leq r^nH_n(s).
\]
With \(r=(1+\Delta)^{-1/n}\), this implies
\(s_n(t/(1+\Delta))\geq\theta s_n(t)\).
Dividing by \(t\gt 0\) proves (S18); its \(t=0\) instance is direct.

The positivity of the Green kernel transfers (S18) to
\(\theta f_{C,0}\leq f_{C,\beta}\leq f_{C,0}\).
Bounding numerator and denominator of the positive energy integrand
in the appropriate directions, then integrating, gives
\[
\theta^2\leq
\frac{\mathcal B_{n,\beta}(C)}{\mathcal B_{n,0}(C)}
\leq\theta^{-1},
\tag{S19}
\]
because both energies are finite and the denominator is strictly
positive. This two-sided comparison does not assert monotonicity of
\(\mathcal B\) in \(\beta\).

There are three different consequences, with different hypotheses.

1. If \(C\geq1\) and \(\beta C^q\leq b_0\lt \infty\), then (S4) gives
   \(\Delta\leq2K_qb_0\). Thus the actual normalized profile satisfies
   \[
   \frac{(1+2K_qb_0)^{-1/n}}2(C^{-q}+x^\alpha)
   \leq C^{-q}W_{n,\beta}(C\sqrt x)
   \leq K_q(C^{-q}+x^\alpha).
   \tag{S20}
   \]
   These constants precede the choices of \(C,\beta,x\).

2. If \(\beta=\beta(C)\in[0,1]\) eventually and
   \(\beta(C)C^q\to0\), then \(\Delta\to0\).
   The squeeze in (S19) proves
   \(\mathcal B_{n,\beta(C)}(C)/\mathcal B_{n,0}(C)\to1\),
   so each fixed-index leading equivalent (S9), (S10), or (S11)
   transfers to this joint limit.

3. At \(n=1/5\), preservation of the additive constant in (S10)
   follows from the sufficient stronger condition
   \(\beta(C)C^4\log C\to0\). The functions
   \((1+\Delta)^{-2/n}\) and \((1+\Delta)^{1/n}\) differ from
   \(1\) by \(O(\Delta)\) near zero. Since
   \(\mathcal B_{1/5,0}(C)/C^4=O(\log C)\), (S19) gives
   \[
   \frac{\mathcal B_{1/5,\beta(C)}(C)
         -\mathcal B_{1/5,0}(C)}{C^4}
   =O(\beta(C)C^4\log C)=o(1).
   \tag{S21}
   \]

These parameter-path conclusions require no measurability of the
function \(C\mapsto\beta(C)\). A fixed positive plateau and
\(C\to\infty\) lie outside the bounded-\(\beta C^q\) window.
None of the three comparison consequences transfers the
zero-plateau uniform \(O(C^{-5})\) remainder in (U1) to a positive
plateau.

The endpoint \(\beta=1\) is included: \(H_{n,1}(s)=s\) and \(W_{n,1}=1\). The same monotone inverse comparison remains valid.


## 3. Uniform temporal crossover

### D.1. Exact model, quantifiers, and statement

Fix three constants
\[
\alpha\gt 0,\qquad 0\lt c_-\le c_+\lt \infty.
\tag{D1}
\]
For each \(\varepsilon\in[0,1]\), let \(h:(0,1)\to(0,\infty)\) be measurable and satisfy
\[
c_-(\varepsilon+x^\alpha)\le h(x)\le c_+(\varepsilon+x^\alpha)
\quad\text{for almost every }x\in(0,1).
\tag{D2}
\]
All constants in the comparison results below are chosen after
\((\alpha,c_-,c_+)\), and before \((\varepsilon,h,t)\).
In particular, neither smoothness of \(h\) nor bounds on its derivatives
are assumed. Its value at an endpoint has no effect on any definition.
The class is nonempty: \(h(x)=c_-(\varepsilon+x^\alpha)\) is an example.

Use the probability measure \(m(dx)=dx\) on \([0,1]\). Define
\[
u_h(x)=\int_x^1h(y)\,dy,\qquad
g_h(x)=u_h(x)-\int_0^1u_h(y)\,dy,\qquad
p_h(x)=4xh(x).
\tag{D3}
\]
Thus the same actual function \(h\) determines both the velocity and the
transverse mobility. In \(L^2(m)\), set
\[
\begin{split}
\mathcal D_h={}&\{v\in L^2(m):v\in AC_{\rm loc}((0,1]),
\ \int_0^1p_h(x)|v'(x)|^2\,dx\lt \infty\},\\
\mathcal E_h(v,w)={}&\int_0^1p_h(x)v'(x)w'(x)\,dx.
\end{split}
\tag{D4}
\]
No Dirichlet boundary value is imposed at either endpoint. The form
therefore specifies the natural no-flux realization, rather than a
killed process. Let \(A_h\) be its associated nonnegative self-adjoint
operator and \(P_t=e^{-tA_h}\).
Section D.2 constructs the form and verifies that it has an associated
continuous conservative stationary reversible Markov process \(X\), started with law \(m\).
Define the actual additive displacement and its variance by
\[
Z_t=\int_0^tg_h(X_s)\,ds,\qquad V_h(t)=\mathbb E_m[Z_t^2].
\tag{D5}
\]
The mean of \(Z_t\) is zero. These are random variables of that constructed process;
the variance is not defined to equal the desired spectral formula.

**Theorem D1 (uniform temporal crossover).** There exist constants
\(0\lt c\le C\lt \infty\), depending only on the fixed data in (D1), such that
every profile in (D2) satisfies
\[
ct^2\le V_h(t)\le Ct^2\qquad(0\lt t\le1).
\tag{D6}
\]
For every \(t\ge1\),
\[
V_h(t)\asymp
\begin{cases}
t,&0\lt \alpha\lt 2,\\[1mm]
t\log\!\left(2+\min\{t,\varepsilon^{-1/2}\}\right),&\alpha=2,\\[1mm]
t\min\!\left\{t^{(\alpha-2)/(\alpha-1)},
\varepsilon^{-(\alpha-2)/\alpha}\right\},&\alpha\gt 2.
\end{cases}
\tag{D7}
\]
Here and below \(\asymp\) means two inequalities with such uniform
positive constants. At \(\varepsilon=0\), every displayed negative power
of \(\varepsilon\) is interpreted as \(+\infty\) inside a minimum; it is
never interpreted as an ordinary real number. Thus no floor truncation
occurs when \(\varepsilon=0\).

For \(\alpha\ge2\), the floor truncation time is
\(t_\varepsilon=\varepsilon^{-(\alpha-1)/\alpha}\), with the same infinity
convention. For every individual profile,
\[
\lim_{t\to\infty}\frac{V_h(t)}t=2I_h,
\qquad
I_h:=\int_0^1\frac{F_h(x)^2}{4xh(x)}\,dx\in(0,+\infty],
\qquad F_h(x)=\int_0^xg_h(y)\,dy.
\tag{D8}
\]
The integral in (D8) is an extended nonnegative integral. It is finite
if \(\varepsilon\gt 0\), or if \(\varepsilon=0\) and \(\alpha\lt 2\); it is infinite
if \(\varepsilon=0\) and \(\alpha\ge2\). The theorem does not assert a Gaussian
limit, a uniform speed of convergence in (D8), or the same result for a
nonstationary point injection.

### D.2. The closed form and the actual conservative process

For every \(\delta\gt 0\), (D2) bounds \(p_h\) from above and below by positive
constants on \([\delta,1]\). The derivative of a form representative is
therefore well-defined almost everywhere and independent of its choice.
If \(v_n\) is Cauchy for
\[
\|v\|_{\mathcal D_h}^2=\|v\|_2^2+\mathcal E_h(v,v),
\tag{D9}
\]
then \(v_n\to v\) and \(\sqrt{p_h}\,v_n'\to q\) in \(L^2(0,1)\).
On each \([\delta,1]\), the derivatives also converge in \(L^2\).
The elementary weak-derivative closure of \(H^1([\delta,1])\) identifies
the derivative of the limit there as \(q/\sqrt{p_h}\). Exhausting
\((0,1]\) proves \(v\in\mathcal D_h\) and convergence in (D9).
This proves closedness. Lipschitz functions belong to \(\mathcal D_h\),
so the domain is dense in \(L^2(m)\).

For completeness, regularity at the degenerate endpoint can be checked
without prescribing a trace there. If \(v\in\mathcal D_h\), there is a
sequence \(\delta_j\downarrow0\) with
\(\delta_j|v(\delta_j)|^2\to0\): otherwise \(L^2\)-integrability would
contradict the divergence of \(\int_0 dx/x\).
Set \(v_j(x)=v(\delta_j)\) for \(x\le\delta_j\), and \(v_j(x)=v(x)\) above it.
Each \(v_j\) belongs to \(H^1([0,1])\), and
\[
\begin{split}
\|v_j-v\|_2^2&\le
2\int_0^{\delta_j}|v|^2+2\delta_j|v(\delta_j)|^2\longrightarrow0,\\
\mathcal E_h(v_j-v,v_j-v)&=
\int_0^{\delta_j}p_h|v'|^2\longrightarrow0.
\end{split}
\tag{D10}
\]
Thus \(\mathcal D_h\cap C([0,1])\) is dense in the form norm.
Lipschitz functions are uniformly dense in \(C([0,1])\), proving the
other half of regularity. The locally absolutely continuous chain
rule gives \(\mathcal E_h(\eta\circ v,\eta\circ v)\le\mathcal E_h(v,v)\)
for every normal contraction \(\eta\). The form is symmetric and
strongly local because it contains only the derivative product.

The closed-form representation theorem now supplies the unique
nonnegative self-adjoint operator \(A_h\) and its symmetric Markov
semigroup. Constants are in the domain and have zero energy, so
\(1\in D(A_h)\), \(A_h1=0\), and \(P_t1=1\). This is conservativity,
not merely sub-Markovianity. Symmetry then gives
\(\int P_tf\,dm=\int f\,dm\).

We now construct a continuous stationary reversible Markov process
whose actual two-time law is the semigroup just obtained. This only
uses the stationary area law; no assertion about a distinguished
exceptional initial point or a strong-Markov extension is required.

**Step 1: positive two-time laws.** Put \(S=[0,1]\). For a finite
continuous tensor sum \(W(x,y)=\sum_i a_i(x)b_i(y)\), define
\[
\Lambda_t(W)=\sum_i\langle a_i,P_tb_i\rangle.
\tag{C1}
\]
This functional is well-defined and positive. Indeed, take finite
continuous partitions of unity \(\chi_j\) in the x-coordinate with
mesh tending to zero, and sample points \(x_j\) in their supports.
The sampled sums \(W^{(n)}(x,y)=\sum_j\chi_{n,j}(x)W(x_{n,j},y)\) converge uniformly
to W. For a fixed tensor representation, their displayed functional
values converge to (C1) by \(L^2\)-contractivity of \(P_t\) and uniform
approximation of each \(a_i\). If \(W=0\), all sampled sections vanish,
which proves representation independence. If \(W\ge0\), each sampled
section is nonnegative, and positivity preservation by \(P_t\) makes
each approximating value nonnegative. Also \(\Lambda_t(1)=1\), so
\(|\Lambda_t(W)|\le\|W\|_\infty\). The tensor algebra is uniformly
dense in \(C(S^2)\), since it contains constants and separates points.
Its positive norm-one extension and Riesz representation give a
probability measure \(\pi_t\) on \(S^2\). Both marginals are m, by
\(P_t1=1\) and invariance. Standard Borel disintegration provides a
probability kernel \(K_t\) with \(\pi_t(dx,dy)=m(dx)K_t(x,dy)\), and
\(K_tf=P_tf\) m-almost everywhere. Equality first holds for a
countable uniformly dense set of continuous f and then for every
bounded Borel f. Semigroup composition gives
\(K_{s+t}=K_sK_t\) m-almost everywhere. Null-set changes are harmless
because m is invariant. For rational s and t the null sets may be
combined countably. At time zero take \(K_0(x,\cdot)=\delta_x\).

**Step 2: an actual rational-time path law.** For a finite increasing
list of nonnegative rational times, take the iterated kernel law,
starting the first coordinate with m and using the intervening
\(K_{t_{i+1}-t_i}\). Invariance and the almost-everywhere composition
identities make these finite laws consistent under deletion of
coordinates; at each such deletion the preceding marginal is m.
They are stationary, and symmetry of \(P_t\) makes them reversible.
There is a probability measure \(\mathbb P\) on the actual compact
metrizable product \(\Omega=S^{\mathbb Q_+}\) with these finite
projections. To see existence directly, integrate continuous cylinder
functions against their finite laws. Consistency makes this a
well-defined positive norm-one functional. The cylinder algebra
contains constants and separates points, hence is uniformly dense in
\(C(\Omega)\). Extend and apply Riesz representation. This proves
existence rather than only uniqueness of a projective family. Write
\(Y_r(\omega)=\omega(r)\) for its rational coordinates.

**Step 3: a continuity estimate derived from the same form.** Let
\(M_\kappa f(x)=e^{\kappa x}f(x)\), and write \(p=4xh\). Bounded smooth
multipliers preserve the actual form domain by the local product
rule and \(p\le8c_+\). For every real form vector v,
\[
\mathcal E_h(M_\kappa v,M_{-\kappa}v)
=\mathcal E_h(v,v)-\kappa^2\int_0^1p(x)v(x)^2\,dx.
\tag{C2}
\]
The strongly continuous semigroup
\(S_t^\kappa=M_{-\kappa}P_tM_\kappa\) has generator
\(-B_\kappa=-M_{-\kappa}A_hM_\kappa\), with dense domain
\(M_{-\kappa}D(A_h)\). For vectors in this domain its orbit remains
in the domain, and the squared norm is differentiable. The defining
form equation and (C2) give
\[
\frac{d}{dt}\|S_t^\kappa v\|_2^2
=-2\langle B_\kappa S_t^\kappa v,S_t^\kappa v\rangle
\le16c_+\kappa^2\|S_t^\kappa v\|_2^2.
\]
Gronwall's inequality and density therefore prove
\[
\|M_{-\kappa}P_tM_\kappa\|_{2\to2}
\le e^{8c_+\kappa^2t}.
\tag{C3}
\]
Under the actual two-time law of Y,
\[
\mathbb E e^{\kappa(Y_t-Y_s)}
=\langle1,M_{-\kappa}P_{t-s}M_\kappa1\rangle
\le e^{A_*\kappa^2(t-s)},\qquad A_*=8c_+.
\tag{C4}
\]
For rational \(0\le s\lt t\), optimizing the positive and negative
Chernoff bounds and then integrating the tail yields
\[
\mathbb P(|Y_t-Y_s|\gt r)
\le2e^{-r^2/[4A_*(t-s)]},\qquad
\mathbb E|Y_t-Y_s|^4\le64A_*^2(t-s)^2.
\tag{C5}
\]
The fourth moment is zero when s=t. These estimates follow from the
original mobility-controlled form; they do not posit Gaussian
increments or independent radial increments.

**Step 4: the continuous modification.** On a dyadic mesh of size
\(2^{-n}\) in \([0,N]\), the probability that any adjacent increment
exceeds \(2^{-n/8}\) is at most
\(64A_*^2N2^{-n/2}\), by (C5) and a union bound. Its sum over n is
finite. Borel--Cantelli, simultaneously for all positive integers N,
shows that almost every path eventually satisfies those adjacent
bounds on every compact time interval. Dyadic chaining then gives
\(|Y_r-Y_s|\le C_N(\omega)|r-s|^{1/8}\) for dyadic r,s in that interval:
approximate both endpoints at the first mesh smaller than their
separation, and sum the two geometric chains of finer increments.
The finitely many coarser levels can be absorbed into the finite
constant \(C_N(\omega)\).
Extend this dyadic path continuously, and define a fixed zero path
on the null complement of the countably specified good event. The
extension is [0,1]-valued. Defining it through the explicit lower
dyadic approximations to t makes \(X_t(\omega)\) jointly measurable
as a pointwise limit of measurable step processes. For every fixed
rational r, (C5) says that the dyadic approximations to \(Y_r\)
converge in \(L^4\); on the good event they converge to \(X_r\).
Uniqueness of a probability limit gives \(X_r=Y_r\) almost surely.
Countability makes these identities simultaneous at all rational
times. Continuity then gives marginal law m at every real time.

**Step 5: real-time stationarity and the Markov property.** The
passage to real times must not treat an \(L^2\) semigroup output as
a continuous function. The necessary fact is the following: for
every \(a\in L^2(m)\) and \(s_j\to s\),
\[
a(X_{s_j})\longrightarrow a(X_s)\quad\text{in }L^2(\mathbb P).
\tag{C6}
\]
To prove it, approximate a in \(L^2(m)\) by a continuous function b.
Stationary marginals make the two errors exactly \(\|a-b\|_2\),
at \(s_j\) and s alike; continuity of X and boundedness of b give
\(b(X_{s_j})\to b(X_s)\) in \(L^2\). Let \(\|a-b\|_2\) tend to zero.
In particular, if \(t_j\to t\), strong continuity of \(P_t\) gives
\[
(P_{t_j}f)(X_{s_j})\longrightarrow(P_tf)(X_s)
\quad\text{in }L^2(\mathbb P)
\quad(f\in L^2(m)).
\tag{C7}
\]
Indeed, the varying-semigroup error has \(L^2(\mathbb P)\) norm
\(\|P_{t_j}f-P_tf\|_2\), and the remaining error is (C6).
Now approximate a finite ordered list of real past times, the
present time s, and a later time s+t by ordered rational lists.
Apply the rational-time conditional Markov identity, multiply by
a product of bounded past-coordinate test functions, and pass to
the limit using (C6)--(C7). Products also converge in \(L^2\), since
their factors are uniformly bounded. Thus the identity holds
against all such finite past cylinder tests. The monotone-class
theorem extends it to the natural past sigma-field, proving
\[
\mathbb E[f(X_{s+t})\mid\sigma(X_r:0\le r\le s)]
=(P_tf)(X_s)
\quad\text{for bounded Borel }f.
\tag{C8}
\]
Any Borel version of \(P_tf\) gives the same random variable because
the marginal is m. The same passage preserves stationary and
time-reversed finite-dimensional laws. We have therefore constructed
the claimed continuous, conservative, stationary, reversible Markov
process from the actual form. Every subsequent covariance and
variance identity concerns this one process. No Hunt or
strong-Markov property is used in D1--D44 or the physical reduction.

One can also read the no-flux condition directly from the operator.
If \(v\in D(A_h)\) and \(f=A_hv\), testing first with smooth compactly
supported functions gives \(-(p_hv')'=f\) as a distribution.
Moreover \(p_hv'\in L^2\), since \(p_h\) is bounded and its weighted
derivative energy is finite. Hence \(p_hv'\) has an \(H^1\) representative
and endpoint traces. Integration by parts against arbitrary
\(H^1([0,1])\) tests shows that both traces are zero. Thus the natural
flux conditions are consequences of the form construction even when
\(h\) is merely measurable.

Finally, \(\ker A_h\) consists exactly of constants. Indeed, zero form
energy forces \(v'=0\) on every compact subinterval of \((0,1]\), and
these intervals overlap. In particular the centered observable has
no zero-mode component.

### D.3. The shear primitive and a uniform nondegeneracy bound

Fubini's theorem gives the actual Green representation
\[
F_h(x)=(1-x)\int_0^xyh(y)\,dy
+x\int_x^1(1-y)h(y)\,dy
=\int_0^1\min(x,y)[1-\max(x,y)]h(y)\,dy.
\tag{D11}
\]
Consequently \(F_h(0)=F_h(1)=0\), \(F_h'=g_h\), and \(F_h''=-h\)
almost everywhere. Define
\[
m_0=\frac{c_-}{(\alpha+1)(\alpha+2)},\qquad
a=\min\left\{\frac14,\frac{m_0}{4c_+}\right\}\gt 0.
\tag{D12}
\]
Applying the positive Green kernel to \(c_-x^\alpha\) and to \(2c_+\)
proves, throughout \([0,1]\),
\[
m_0x(1-x)\le F_h(x)\le c_+x(1-x).
\tag{D13}
\]
For the lower bound we used
\(T(x^\alpha)=(x-x^{\alpha+2})/[(\alpha+1)(\alpha+2)]\)
and \(x^{\alpha+1}\le x\).
Also
\[
g_h(0)=\int_0^1(1-y)h(y)\,dy\ge m_0,\qquad
g_h(x)\ge m_0/2\quad(0\le x\le a),
\tag{D14}
\]
because \(g_h'=-h\) and \(h\le2c_+\). Therefore
\[
0\lt q_0:=\frac{am_0^2}{4}\le\|g_h\|_2^2\le4c_+^2=:q_1.
\tag{D15}
\]
The same derivative identity proves \(g_h\in\mathcal D_h\) and
\[
\mathcal E_h(g_h,g_h)=4\int_0^1xh(x)^3\,dx
\le16c_+^3=:e_1.
\tag{D16}
\]
In particular the observable cannot degenerate along a choice of
\(\varepsilon\) or of an oscillatory measurable profile.

### D.4. Resolvent, spectral variance, and exact scalar comparison

Write \(g=g_h\). For \(\lambda\gt 0\), let
\[
R_h(\lambda)=\langle g,(\lambda+A_h)^{-1}g\rangle.
\tag{D17}
\]
Riesz representation in the form Hilbert space with inner product
\(\lambda\langle v,w\rangle+\mathcal E_h(v,w)\) proves both variational
identities
\[
\begin{split}
R_h(\lambda)&=
\sup_{0\ne v\in\mathcal D_h}
\frac{\langle g,v\rangle^2}{\lambda\|v\|_2^2+\mathcal E_h(v,v)},\\
&=\sup_{v\in\mathcal D_h}
\{2\langle g,v\rangle-\lambda\|v\|_2^2-\mathcal E_h(v,v)\}.
\end{split}
\tag{D18}
\]
For example, the first equality is Cauchy--Schwarz in that Hilbert
space, with equality at \((\lambda+A_h)^{-1}g\); optimizing the scale
of a test vector proves the second equality.

The spectral theorem supplies the finite positive spectral measure
\(\nu_h\) of the actual pair \((A_h,g_h)\), supported on \([0,\infty)\).
Its total mass is \(\|g_h\|_2^2\), and \(\nu_h(\{0\})=0\) by the last
paragraph of D.2. Stationarity and the Markov property yield
\[
\mathbb E_m[g(X_0)g(X_s)]=\langle g,P_sg\rangle
=\int e^{-s\xi}\,d\nu_h(\xi),\qquad
R_h(\lambda)=\int\frac{d\nu_h(\xi)}{\lambda+\xi}.
\tag{D19}
\]
Since \(g\) is bounded, the time integrals defining \(Z_t\) can be
interchanged with expectation. The nonnegative spectral integrands
then allow Tonelli's theorem. Direct integration gives
\[
V_h(t)=2\int_0^t(t-s)\langle g,P_sg\rangle\,ds
=t^2\int\Phi(t\xi)\,d\nu_h(\xi),
\quad
\Phi(z)=\begin{cases}2(z-1+e^{-z})/z^2,&z\gt 0,\\1,&z=0.\end{cases}
\tag{D20}
\]
For every \(z\ge0\),
\[
\frac1{1+z}\le\Phi(z)\le\frac2{1+z},\qquad \Phi(z)\le1.
\tag{D21}
\]
For the upper rational bound, multiply through by \(z^2(1+z)/2\)
and use \((1+z)e^{-z}\le1\). For the lower rational bound the
difference is
\(H(z)=z^2-2+2(1+z)e^{-z}\), which has \(H(0)=0\) and
\(H'(z)=2z(1-e^{-z})\ge0\). Finally
\(\Phi(z)=2\int_0^1(1-s)e^{-zs}\,ds\le1\).
These arguments also verify the continuous value at zero. Integrating
the bounds yields the exact resolvent sandwich
\[
tR_h(1/t)\le V_h(t)\le2tR_h(1/t)\qquad(t\gt 0).
\tag{D22}
\]
This step is the reason that the dynamic conclusions below do not
follow merely from a divergent steady coefficient.

### D.5. A cutoff inequality for all regimes

For \(0\lt \delta\le1/4\), choose the specific piecewise linear cutoff
\[
\chi_\delta(x)=
\begin{cases}
0,&x\le\delta,\\
x/\delta-1,&\delta\lt x\lt 2\delta,\\
1,&x\ge2\delta.
\end{cases}
\tag{D23}
\]
Let \(F_\delta=\chi_\delta F_h\), \(g_\delta=F_\delta'\) almost
everywhere, and \(r_\delta=g_h-g_\delta\). Both observables have mean
zero because their primitives vanish at both endpoints.
The remainder is supported on \([0,2\delta]\). From (D13), boundedness
of \(g_h\), and \(|\chi_\delta'|\le1/\delta\),
\[
\|r_\delta\|_2^2\le K\delta,
\qquad
\int_0^1\frac{F_\delta^2}{p_h}
\le K\int_\delta^1\frac{x}{\varepsilon+x^\alpha}\,dx.
\tag{D24}
\]
Here and subsequently \(K\) can change from line to line but retains
the quantifier dependence specified in D.1.

Integration by parts and weighted Cauchy--Schwarz show
\[
|\langle g_\delta,v\rangle|
=\left|\int_0^1F_\delta v'\right|
\le\left(\int\frac{F_\delta^2}{p_h}\right)^{1/2}
\mathcal E_h(v,v)^{1/2}.
\tag{D25}
\]
The integral only involves a compact interval away from zero, so
the statement holds on the full form domain. Two-dimensional
Cauchy--Schwarz, applied to the separate \(L^2\) and energy terms,
now proves
\[
R_h(\lambda)\le
K\left\{\frac\delta\lambda+
\int_\delta^1\frac{x}{\varepsilon+x^\alpha}\,dx\right\}
\quad(\lambda\gt 0, 0\lt \delta\le1/4).
\tag{D26}
\]
If the untruncated nonnegative integral \(I_h\) is finite, integration
by parts also holds for \(F_h\) itself and gives
\[
R_h(\lambda)\le I_h
\le K\int_0^1\frac{x}{\varepsilon+x^\alpha}\,dx.
\tag{D27}
\]
To justify the first integration by parts on all of \(\mathcal D_h\),
use the approximants (D10). The integrals of \(F_hv_j'\) converge by
weighted Cauchy--Schwarz with finite \(I_h\), while their pairings
with \(g_h\) converge in \(L^2\). This does not presume a square-integrable
untruncated Poisson solution.

There is also a uniform baseline lower bound for all \(0\lt \lambda\le1\).
Testing (D18) with the actual observable and using (D15)--(D16) gives
\[
R_h(\lambda)\ge
\frac{\|g_h\|_2^4}{\lambda\|g_h\|_2^2+\mathcal E_h(g_h,g_h)}
\ge\frac{q_0^2}{q_1+e_1}=:r_0\gt 0.
\tag{D28}
\]
This bound will explicitly cover the cases in which a scale is too
large for a local cutoff.

### D.6. Supercritical powers: \(\alpha\gt 2\)

Set
\[
\theta=\frac{\alpha-2}{\alpha-1},\quad
\rho=\frac{\alpha-2}{\alpha},\quad
d=\max\{\lambda^{1/(\alpha-1)},\varepsilon^{1/\alpha}\}
\quad(0\lt \lambda\le1).
\tag{D29}
\]
Then \(0\lt d\le1\) and, including \(\varepsilon=0\),
\[
d^{2-\alpha}=
\min\{\lambda^{-\theta},\varepsilon^{-\rho}\}.
\tag{D30}
\]
For the dynamic upper bound, first suppose
\(\lambda^{1/(\alpha-1)}\le1/4\) and put
\(\delta=\lambda^{1/(\alpha-1)}\) in (D26). Since
\[
\int_\delta^1x^{1-\alpha}\,dx
\le\frac{\delta^{2-\alpha}}{\alpha-2},
\qquad \delta/\lambda=\delta^{2-\alpha},
\]
we obtain \(R_h(\lambda)\le K\lambda^{-\theta}\).
When that scale exceeds \(1/4\), use \(\delta=1/4\) instead; the
parameter \(\lambda\) is then bounded below by a fixed positive
constant, and the same result follows after increasing \(K\).

For \(\varepsilon\gt 0\), split (D27) at
\(e=\varepsilon^{1/\alpha}\). The two pieces are bounded by
\[
\int_0^e x/\varepsilon\,dx=\tfrac12\varepsilon^{-\rho},
\qquad
\int_e^1x^{1-\alpha}\,dx
\le(\alpha-2)^{-1}\varepsilon^{-\rho}.
\]
Thus \(R_h(\lambda)\le K\varepsilon^{-\rho}\). Combining the two
independent upper bounds gives \(R_h(\lambda)\le Kd^{2-\alpha}\);
the floor bound is simply omitted when \(\varepsilon=0\).

For the lower bound, for any \(0\lt \delta\le a\) use the genuine form
test function
\(v_\delta(x)=(1-x/\delta)_+\). Equations (D2) and (D14) imply
\[
\langle g_h,v_\delta\rangle\ge m_0\delta/4,
\quad\|v_\delta\|_2^2=\delta/3,
\quad
\mathcal E_h(v_\delta,v_\delta)
\le2c_+\varepsilon+\frac{4c_+}{\alpha+2}\delta^\alpha.
\tag{D31}
\]
If \(d\le a\), set \(\delta=d\). Both
\(\lambda d\le d^\alpha\) and \(\varepsilon\le d^\alpha\), so (D18)
gives \(R_h(\lambda)\ge c d^{2-\alpha}\).
If \(d\gt a\), then \(d^{2-\alpha}\le a^{2-\alpha}\), a constant,
and (D28) supplies the same bound. We have proved
\[
R_h(\lambda)\asymp
\min\{\lambda^{-\theta},\varepsilon^{-\rho}\}
\qquad(\alpha\gt 2, 0\lt \lambda\le1).
\tag{D32}
\]

### D.7. The critical logarithm: \(\alpha=2\)

Let \(d=\max\{\lambda,\sqrt\varepsilon\}\), so
\(d^{-1}=\min\{\lambda^{-1},\varepsilon^{-1/2}\}\).
The dynamic upper bound in (D26), with \(\delta=\lambda\) when
\(\lambda\le1/4\) and a fixed cutoff otherwise, gives
\[
R_h(\lambda)\le K\log(2+\lambda^{-1}).
\tag{D33}
\]
For a positive floor, the full integral is explicit:
\[
\int_0^1\frac{x}{\varepsilon+x^2}\,dx
=\frac12\log(1+\varepsilon^{-1}).
\]
It is bounded by a constant times \(\log(2+\varepsilon^{-1/2})\).
The two upper bounds therefore yield
\(R_h(\lambda)\le K\log(2+d^{-1})\).

The lower bound requires more than one center hat. For \(0\lt d\lt a/2\),
define the truncated potential
\[
w_d(x)=
\begin{cases}
\displaystyle\int_d^a\frac{F_h(s)}{p_h(s)}\,ds,&0\le x\le d,\\[2mm]
\displaystyle\int_x^a\frac{F_h(s)}{p_h(s)}\,ds,&d\lt x\lt a,\\[2mm]
0,&a\le x\le1.
\end{cases}
\tag{D34}
\]
It is a continuous, globally absolutely continuous form vector.
Its derivative is \(-F_h/p_h\) on \((d,a)\) and zero elsewhere.
Consequently exact integration by parts gives
\[
\langle g_h,w_d\rangle
=\mathcal E_h(w_d,w_d)
=J_d:=\int_d^a\frac{F_h(x)^2}{p_h(x)}\,dx.
\tag{D35}
\]
Because \(\varepsilon\le d^2\le x^2\) on this interval,
\(F_h(x)\asymp x\), and (D2) bounds \(h(x)\) between constant
multiples of \(x^2\),
\[
c\log(a/d)\le J_d\le C\log(a/d).
\tag{D36}
\]
The upper pointwise estimate \(F_h/p_h\le K/x^2\) also gives
\[
0\le w_d(x)\le K/\max\{x,d\}\quad(x\lt a),
\qquad
\|w_d\|_2^2\le K/d,
\qquad
\lambda\|w_d\|_2^2\le K.
\tag{D37}
\]
Inserting the test vector into (D18) proves
\[
R_h(\lambda)\ge\frac{J_d^2}{J_d+K}
\ge c\log(a/d)
\quad(d\lt a/2).
\tag{D38}
\]
The last inequality uses \(J_d\ge c\log2\gt 0\), so its constant
is independent of \(d\). Since
\(\log(2+d^{-1})\le\log(1+2a)+\log(a^{-1})+\log(a/d)\)
when \(d\lt a/2\), (D38), or (D38) together with the baseline (D28),
controls the desired logarithm. When \(d\ge a/2\), that logarithm
is uniformly bounded and (D28) suffices directly. Thus
\[
R_h(\lambda)\asymp
\log\!\left(2+\min\{\lambda^{-1},\varepsilon^{-1/2}\}\right)
\quad(\alpha=2, 0\lt \lambda\le1).
\tag{D39}
\]
The truncated construction is valid when the untruncated Poisson
potential is not in \(L^2\), including the zero-floor critical case.

### D.8. Subcritical behavior, the zero-frequency energy, and short times

If \(0\lt \alpha\lt 2\), (D27) is uniformly finite because
\(\int_0^1x^{1-\alpha}dx=(2-\alpha)^{-1}\).
Together with (D28), this proves
\[
R_h(\lambda)\asymp1\qquad(0\lt \alpha\lt 2, 0\lt \lambda\le1).
\tag{D40}
\]
Combining (D32), (D39), and (D40) with (D22), at \(\lambda=1/t\),
proves every long-time comparison in (D7).

We next prove the exact extended identity needed for (D8):
\[
\lim_{\lambda\downarrow0}R_h(\lambda)
=\int_{(0,\infty)}\xi^{-1}\,d\nu_h(\xi)=I_h.
\tag{D41}
\]
For an increasing sequence of compact intervals
\([\delta,1-\delta]\uparrow(0,1)\), take the form vector with derivative
\(-F_h/p_h\) on that interval and zero off it, fixing its additive
constant at the right endpoint. Its pairing with \(g_h\) and its
energy both equal
\(I_\delta=\int_\delta^{1-\delta}F_h^2/p_h\).
Consequently
\[
\sup_{v\in\mathcal D_h}\{2\langle g_h,v\rangle-\mathcal E_h(v,v)\}
\ge\lim_{\delta\downarrow0}I_\delta=I_h.
\]
If \(I_h\lt \infty\), (D27)'s weighted pairing inequality gives the reverse
bound by completing the scalar square. If \(I_h=\infty\), the displayed
lower bound already proves equality as an extended number.
The affine variational formula (D18) shows that its increasing
limit as \(\lambda\downarrow0\) is exactly this supremum: one inequality
is immediate, and the other follows by fixing any single form
vector before taking the limit. The spectral expression in (D19)
and monotone convergence establish (D41).

For \(\xi\gt 0\),
\[
\frac{t^2\Phi(t\xi)}t
=\frac2\xi\left[1-\frac{1-e^{-t\xi}}{t\xi}\right]
\uparrow\frac2\xi.
\tag{D42}
\]
Indeed \((1-e^{-z})/z=\int_0^1e^{-zs}ds\) decreases in \(z\).
There is no atom at \(\xi=0\). Monotone convergence in (D20) and
(D41) therefore prove (D8), including the infinite limit.
For the claimed finiteness classification, use (D13): near zero,
\(F_h(x)^2/p_h(x)\asymp x/(\varepsilon+x^\alpha)\).
With a positive floor this is integrable; with zero floor it is
\(x^{1-\alpha}\), whose exact integrability threshold is \(\alpha\lt 2\).
The part bounded away from zero is always integrable.

For the pure-power benchmark \(h(x)=x^\alpha\), \(\varepsilon=0\),
\(0\lt \alpha\lt 2\), direct integration gives
\[
F_h(x)=\frac{x-x^{\alpha+2}}{(\alpha+1)(\alpha+2)},\qquad
I_h=\frac{1}{6(2-\alpha)(\alpha+2)^2(\alpha+4)}.
\tag{D43}
\]
To check the constant before simplification, multiply
\([1/(2-\alpha)-2/3+1/(\alpha+4)]\) by
\([4(\alpha+1)^2(\alpha+2)^2]^{-1}\).
The independent constant-profile case \(h=1\) gives \(I_h=1/192\).

Finally, the upper short-time bound in (D6) follows from
\(\Phi\le1\) and (D15). For the lower bound, (D18) tested with
\(v=g_h\), followed by (D22), gives
\[
V_h(t)\ge
\frac{t^2\|g_h\|_2^4}{\|g_h\|_2^2+t\mathcal E_h(g_h,g_h)}
\ge\frac{q_0^2}{q_1+e_1}t^2\qquad(0\lt t\le1).
\tag{D44}
\]
All constants in this argument depend only on (D1). This completes
the proof of Theorem D1.



## 4. A distinguished positive-plateau limit

The small-plateau comparison does not determine the coefficient when the viscosity plateau and center regularization compete. This section resolves that joint limit.

Fix \(0\lt n\lt 1\), \(q=(1-n)/n\), and \(\alpha=q/2\). For \(0\le\beta\le1\), use the actual inverse law
\[
H_{n,\beta}(s)=s\{\beta+(1-\beta)(1+s^2)^{(n-1)/2}\},\qquad
W_{n,\beta}(t)=H_{n,\beta}^{-1}(t)/t,\quad W_{n,\beta}(0)=1.
\tag{B1}
\]
The Green operator \(T\) is unchanged.

### Theorem B1. Limiting mobility and center slope

For every \(b\ge0\) and \(x\gt 0\), the equation
\[
b h_b(x)+x^{-(1-n)/2}h_b(x)^n=1
\tag{B2}
\]
has a unique positive solution. Set \(h_b(0)=0\) and
\[
a_b=\int_0^1(1-x)h_b(x)\,dx.
\tag{B3}
\]
Then \(h_b\) is continuous and
\[
0\lt h_b(x)\le x^\alpha,\qquad
h_b(x)=x^\alpha(1-bh_b(x))^{1/n},\qquad
h_b(x)/x^\alpha\longrightarrow1\quad(x\downarrow0).
\tag{B4}
\]
For every finite \(B\ge0\), a constant \(m_B\gt 0\), depending only on \(n,B\), gives
\(m_Bx^\alpha\le h_b(x)\le x^\alpha\) for \(0\le b\le B\) and \(0\le x\le1\). In particular \(a_b\gt 0\).

If \(C\to\infty\), \(0\le\beta(C)\le1\), and \(\beta(C)C^q\to b\lt \infty\), then the actual normalized mobility
\[
h_C(x)=C^{-q}W_{n,\beta(C)}(C\sqrt{x})
\tag{B5}
\]
converges to \(h_b\) pointwise for \(x\gt 0\) and in \(L^1(0,1)\). With continuous extensions at zero,
\[
\sup_{0\le x\le1}\left|\frac{Th_C(x)}x-\frac{Th_b(x)}x\right|\longrightarrow0.
\tag{B6}
\]

**Proof.** The left side of (B2), as a function of positive \(h\), increases continuously from zero to infinity. This proves existence, uniqueness and continuous dependence for \(x\gt 0\). Dropping its first term gives \(h_b\le x^\alpha\), hence continuity at zero. Rearrangement gives (B4), using \(1/n=q+1\). If \(h_b=x^\alpha z\), its equation is
\[
b x^\alpha z+z^n=1.
\tag{B7}
\]
Its root is at least the positive solution \(m_B\) of \(B m_B+m_B^n=1\). The center equivalent follows from (B4) and \(h_b(x)\to0\).

For fixed \(x\gt 0\), substitute \(s=C^{q+1}\sqrt{x}\,h_C(x)\) into \(H_{n,\beta}(s)=C\sqrt{x}\). The exact identity is
\[
1=\beta C^q h_C+
(1-\beta)x^{-(1-n)/2}h_C^n
\left(1+\frac1{C^{2(q+1)}x h_C^2}\right)^{(n-1)/2}.
\tag{B8}
\]
The finite-plateau comparison, boundedness of \(\beta C^q\), and the zero-plateau envelope give fixed positive \(c,K\) such that, for all sufficiently large \(C\),
\[
c(C^{-q}+x^\alpha)\le h_C(x)\le K(C^{-q}+x^\alpha),\qquad0\lt x\le1.
\tag{B9}
\]
At fixed positive \(x\), subsequential limits are positive and satisfy (B2), by (B8). Uniqueness proves pointwise convergence. The upper bound is an integrable domination, yielding \(L^1\) convergence.

For \(k(x,y)=\min(x,y)(1-\max(x,y))\), one has \(0\le k(x,y)/x\le1\) for \(x\gt 0\). Therefore
\[
\left|T(h_C-h_b)(x)/x\right|\le\|h_C-h_b\|_{L^1}.
\tag{B10}
\]
The continuous value at zero is the corresponding \((1-y)\)-weighted integral. This proves (B6). \(\square\)

### Theorem B2. Exact leading constants at finite plateau scale

Along every path in Theorem B1, the actual shear enhancement satisfies
\[
\begin{array}{ll}
0\lt q\lt 4:&
\displaystyle\frac{\mathcal B_{n,\beta(C)}(C)}{C^q}
\longrightarrow\mathcal B[h_b]
:=\int_0^1\frac{(Th_b(x))^2}{x h_b(x)}\,dx,\\[2mm]
q=4:&
\displaystyle\frac{\mathcal B_{n,\beta(C)}(C)}{C^4\log C}
\longrightarrow2a_b^2,\\[2mm]
q\gt 4:&
\displaystyle\frac{\mathcal B_{n,\beta(C)}(C)}{C^{2q-4}}
\longrightarrow2a_b^2J_q^\infty,\qquad
J_q^\infty=\frac{2(q+1)^2}{5(3q-2)(q-4)}.
\end{array}
\tag{B11}
\]
Simultaneously,
\[
\mathcal A_{n,\beta(C)}(C)/C^q\longrightarrow\int_0^1h_b(x)\,dx.
\tag{B12}
\]
At \(b=0\) these formulas reduce to the zero-plateau branches. For \(b\gt0\), the formulas identify the finite-plateau coefficients through \(h_b\) and \(a_b\). For \(q\ge4\), strict decrease of \(a_b\), proved in Corollary B3, makes the coefficient strictly smaller than its \(b=0\) value. This goes beyond the leading-equivalence condition \(\beta C^q\to0\).

**Proof.** Equation (B12) follows from \(L^1\) convergence. Homogeneity gives exactly
\[
\mathcal B_{n,\beta}(C)/C^q=\int_0^1(Th_C)^2/(x h_C).
\tag{B13}
\]
For \(q\lt 4\), (B9) bounds this integrand by a constant times \(x^{1-\alpha}(1-x)^2\), since \(Th_C\le K'x(1-x)\) and \(h_C\ge c x^\alpha\). The bound is integrable, so dominated convergence proves the first branch.

For \(q\ge4\), use the exact transformation
\[
\mathcal B_{n,\beta}(C)
=2C^{2q-4}\int_0^C\frac{t^3}{W_{n,\beta}(t)}
A_C(t^2/C^2)^2\,dt,\qquad A_C(x)=Th_C(x)/x.
\tag{B14}
\]
The functions \(A_C\) are uniformly bounded and converge uniformly to \(A_b=(Th_b)/x\). For each fixed \(t\), \(W_{n,\beta(C)}(t)\to W_n(t)\) by continuity of the inverse law, and \(A_C(t^2/C^2)\to a_b\). The plateau bound also gives a fixed \(K''\) with
\[
1/W_{n,\beta(C)}(t)\le K''/W_n(t),\qquad0\le t\le C.
\tag{B15}
\]
If \(q\gt 4\), \(t^3/W_n(t)\) is integrable on \((0,\infty)\). Extend the integrand by zero beyond \(C\) and apply dominated convergence. The value \(J_q^\infty\) was obtained from the finite inverse-variable primitive in the static analysis, without analytic continuation of a divergent integral.

For \(q=4\), fix \(0\lt \gamma\lt 1\) and \(T\ge1\). On \(T\le t\le C^\gamma\), the local plateau comparison uses
\(\beta(C)(W_n(C^\gamma)-1)=O(C^{-4(1-\gamma)})\to0\).
Thus \(W_{n,\beta(C)}/W_n\to1\) uniformly there. Also \(W_n(t)/t^4\to1\) uniformly for \(t\ge T\) as \(T\to\infty\), and
\[
\sup_{T\le t\le C^\gamma}|A_C(t^2/C^2)-a_b|\longrightarrow0.
\tag{B16}
\]
This follows from (B6) and continuity of \(A_b\) at zero. The integral in (B14) over \([T,C^\gamma]\), divided by \(\log C\), consequently tends to \(\gamma a_b^2\), after \(T\to\infty\). The integral over \([0,T]\) is uniformly bounded. By (B15), the remaining interval contributes at most \(K(1-\gamma)\log C\), with \(K\) independent of \(C,\gamma\). Nonnegativity gives a normalized lower limit at least \(\gamma a_b^2\) and an upper limit at most \(\gamma a_b^2+K(1-\gamma)\). Sending \(\gamma\uparrow1\) proves the middle branch. \(\square\)

### Corollary B3. Monotonicity and the iterated large-\(b\) limit

The center coefficient \(a_b\) is continuous and strictly decreasing in \(b\ge0\), with
\[
a_0=\frac4{(q+2)(q+4)},\qquad b a_b\longrightarrow\frac12.
\tag{B17}
\]
For \(0\lt q\lt 4\),
\[
b\,\mathcal B[h_b]\longrightarrow\frac1{48}\qquad(b\to\infty).
\tag{B18}
\]

**Proof.** Increasing \(b\) strictly lowers the positive root in (B2), at every \(x\gt 0\); its continuous dependence and domination by \(x^\alpha\) prove continuity and strict monotonicity of the integral. For \(b\gt 0\), put \(z_b=b h_b\). Then
\[
z_b+b^{-n}x^{-(1-n)/2}z_b^n=1.
\tag{B19}
\]
The root \(z_b(x)\) increases to \(1\) for each \(x\gt 0\), and lies between zero and one. Dominated convergence yields \(b a_b\to\int_0^1(1-x)\,dx=1/2\). The value \(a_0\) is obtained by integrating \((1-x)x^\alpha\).

For \(b\ge1\), \(z_b\ge z_1=h_1\ge m_1x^\alpha\), while \(Tz_b\le T1=x(1-x)/2\). When \(q\lt 4\), the same integrable bound as above proves \(\mathcal B[z_b]\to\mathcal B[1]=1/48\). Homogeneity gives \(\mathcal B[z_b]=b\mathcal B[h_b]\). \(\square\)

This is an iterated limit: first \(C\to\infty\) with \(\beta C^q\to b\lt \infty\), then \(b\to\infty\). It establishes neither a uniform error for arbitrary paths \(\beta C^q\to\infty\) nor the separate fixed-positive-\(\beta\) asymptotics. Transient comparison constants are uniform on a fixed bounded \(b\)-range, not over all \(b\ge0\).

## 5. Returning to the same physical Carreau model

### Model and normalization

Let \(a,G,\mu_0,\lambda_C,D_0\gt 0\) denote the radius, constant axial pressure-gradient magnitude, zero-shear viscosity, Carreau time and reference tracer diffusivity. Assume
\[
\mu(\dot\gamma)=\mu_0\{\beta+(1-\beta)[1+(\lambda_C\dot\gamma)^2]^{(n-1)/2}\},
\quad0\lt n\le1,\quad0\le\beta\le1,\qquad
D(r)=D_0\mu_0/\mu(\dot\gamma(r)).
\tag{P1}
\]
The last equality is an explicit local scalar assumption, used in [B26], and is not asserted to be a universal microscopic Stokes--Einstein law. The flow is steady, fully developed and laminar with no slip. Radial Fick diffusion has no flux through the wall; transverse initialization is the invariant uniform area law.

Define
\[
C=\frac{\lambda_CGa}{2\mu_0},\quad
u_c=\frac{Ga^2}{8\mu_0},\quad
{\rm Pe}=\frac{u_ca}{D_0},\quad
x=(r/a)^2,\quad w_C(x)=W_{n,\beta}(C\sqrt{x}).
\tag{P2}
\]
The reference \(u_c\) is the mean Newtonian velocity, not its centerline value. Uniform area becomes the probability measure \(dx\), because \(2r\,dr/a^2=dx\).

### Proposition P1. Exact flow and transverse reduction

The actual velocity and diffusion are
\[
U(r)=2u_c\int_x^1w_C(y)\,dy,\qquad D(r)=D_0w_C(x).
\tag{P3}
\]
For \(0\lt n\lt 1\), put \(h_C=C^{-q}w_C\) and
\[
\tau=\frac{D_0C^q}{a^2}t_{\rm phys}.
\tag{P4}
\]
The radial generator is
\[
4\frac{d}{dx}\left(xh_C(x)\frac{d}{dx}\right)=-A_{h_C},
\tag{P5}
\]
with the natural conservative realization constructed in the dynamic section. Thus one and the same \(h_C\) determines transverse motion and the axial observable \(g_{h_C}\).

**Proof.** Radial force balance gives \(\mu(\dot\gamma)\dot\gamma=Gr/2\), where \(\dot\gamma=-dU/dr\ge0\). On writing \(s=\lambda_C\dot\gamma\), this is \(H_{n,\beta}(s)=Cr/a\). Hence
\(\dot\gamma=Gr\,W_{n,\beta}(Cr/a)/(2\mu_0)\).
Integrate from \(r\) to \(a\) and substitute \(r'\,dr'=a^2dy/2\) to get (P3). The constitutive inverse also gives its diffusion identity.
Under \(\partial_r=(2r/a^2)\partial_x\), the radial Fick operator becomes
\[
r^{-1}\partial_r(rD\partial_r)=
(4D_0/a^2)\partial_x(xw_C\partial_x).
\]
The time change gives (P5). Uniform area, natural zero flux and energy \(4\int xh_C|v'|^2\) identify exactly the boundary realization already constructed. \(\square\)

### Proposition P2. Exact total axial variance

Let \(X_\tau\) be the stationary continuous radial Markov process for \(h_C\), and let \(B_\tau\) be an independent standard real Brownian motion on the product probability space. The mean-centered axial displacement satisfies
\[
Y(t_{\rm phys})/a=
2{\rm Pe}\int_0^\tau g_{h_C}(X_s)\,ds+
\int_0^\tau\sqrt{2h_C(X_s)}\,dB_s.
\tag{P6}
\]
Therefore
\[
\operatorname{Var}Y(t_{\rm phys})/a^2=
4{\rm Pe}^2V_{h_C}(\tau)+2\tau\int_0^1h_C(x)\,dx.
\tag{P7}
\]

**Proof.** Equation (P3) and the same time change (P4) give \(2{\rm Pe}\) as the centered drift coefficient. Scaling the physical axial diffusion \(D_0w_C\) gives the stochastic integral in (P6). For each fixed finite \(C\), \(h_C\) is bounded and positive, so that integral is well defined in \(L^2\). Conditional on the full radial path, its mean is zero by independence of \(B\). Its covariance with the centered drift functional is therefore zero. The Itô isometry and stationarity give
\[
\mathbb E\int_0^\tau2h_C(X_s)\,ds=2\tau\int_0^1h_C.
\]
This proves (P7), retaining the spatially varying molecular diffusion. \(\square\)

### Corollary P3. The steady coefficient is recovered exactly

For fixed finite \(C\gt 0\),
\[
I_{h_C}=\frac{\mathcal B_{n,\beta}(C)}{4C^q},\qquad
\int_0^1h_C=\frac{\mathcal A_{n,\beta}(C)}{C^q}.
\tag{P8}
\]
Consequently
\[
\lim_{t_{\rm phys}\to\infty}
\frac{\operatorname{Var}Y(t_{\rm phys})}{2t_{\rm phys}}
=D_0\{\mathcal A_{n,\beta}(C)+{\rm Pe}^2\mathcal B_{n,\beta}(C)\}.
\tag{P9}
\]

**Proof.** The primitive of \(g_h\) equals \(Th\). Homogeneity in the energy
\(I_h=\int(Th)^2/(4xh)\) proves (P8). Finite \(C\) makes this energy finite.
The dynamic long-time result is \(V_{h_C}(\tau)/\tau\to2I_{h_C}\);
inserting this and (P4) into (P7) proves (P9). This is a variance-slope conclusion and does not assert a central limit theorem. \(\square\)

### Corollary P4. The actual uniform transient window

Fix \(0\lt n\lt 1\) and \(b_0\lt \infty\). For \(C\ge1\) and \(0\le\beta\le1\)
with \(\beta C^q\le b_0\),
\[
h_C(x)\asymp C^{-q}+x^{q/2},\qquad0\le x\le1,
\tag{P10}
\]
with constants depending only on \(n,b_0\). Hence for \(\tau\ge1\),
\[
V_{h_C}(\tau)\asymp
\begin{cases}
\tau,&q\lt 4,\\
\tau\log(2+\min\{\tau,C^2\}),&q=4,\\
\tau\min\{\tau^{(q-4)/(q-2)},C^{q-4}\},&q\gt 4.
\end{cases}
\tag{P11}
\]
For \(0\lt \tau\le1\), \(V_{h_C}(\tau)\asymp\tau^2\), with the same uniformity.

**Proof.** The zero-plateau envelope gives
\(C^{-q}W_n(C\sqrt{x})\asymp C^{-q}+x^{q/2}\).
The plateau parameter \(\Delta=\beta(W_n(C)-1)\) is bounded in terms of
\(n,b_0\); the earlier inverse comparison proves (P10). Substitute
\(\alpha=q/2\), \(\varepsilon=C^{-q}\) in the full dynamic theorem. At
\(q=4\), \(\varepsilon^{-1/2}=C^2\); at \(q\gt 4\),
\(\varepsilon^{-(\alpha-2)/\alpha}=C^{q-4}\), and the branches meet at
\(\tau=C^{q-2}\). \(\square\)

For \(q\gt 4\), the range \(1\ll\tau\ll C^{q-2}\) has
\[
V_{h_C}(\tau)\asymp\tau^{\,2-2/(q-2)}.
\tag{P12}
\]
In physical time it is
\[
\frac{a^2}{D_0C^q}\ll t_{\rm phys}\ll\frac{a^2}{D_0C^2}.
\tag{P13}
\]
The endpoint ratio increases, while both endpoints decrease if \(a,D_0\)
are held fixed. The widening is therefore relative or dimensionless,
not an unlimited increase in the duration of a physical-time interval.
The same endpoints describe the critical logarithmic window at \(q=4\).

The molecular term in (P7) cannot be discarded. Shear dominance requires
the actual ratio \({\rm Pe}^2V_{h_C}(\tau)/(\tau\int h_C)\) to be large.
Furthermore
\[
C/{\rm Pe}=4\lambda_C D_0/a^2,
\tag{P14}
\]
so varying pressure alone changes both parameters at their fixed ratio.

At the Newtonian boundary \(n=1\), \(W_{1,\beta}\equiv1\),
\(\mathcal A=1\), and \(\mathcal B=1/48\), independently of \(\beta\).
No expression containing \(2/q\) is used at \(q=0\).
When \(G=0\), there is no shear and the variance is \(2D_0t_{\rm phys}\);
this follows directly from the model without the \(C^q\) normalization,
which is not invoked at \(C=0\).



## 6. Limitations and conclusions

The model assumes a straight circular pipe, steady fully developed laminar flow, scalar inverse-viscosity tracer diffusion, natural radial no-flux, and the stationary uniform-area initial law. It does not establish the microscopic diffusion law, tensor diffusion, nonstationary injection, turbulence, or empirical device performance. All time-dependent results concern variance. A central limit theorem, exact transient asymptotic constants for the whole measurable comparison class, and uniform rates of approach to the long-time slope are not asserted.

The static finite-\(b\) theorem is a fixed-index joint limit. It does not transfer the zero-plateau \(O(C^{-5})\) remainder to positive plateaus, or give a single error estimate for unbounded \(b\). The large-\(b\) corollary is explicitly iterated. Likewise, constants in the temporal comparison may depend on the fixed exponent and comparison constants. The result is uniform in the regularization floor and time, not in every possible rheological index simultaneously.

Within these assumptions, the center layer resolves the failed outer-power substitution, and the actual transverse dynamics determines when the enhanced coefficient describes a finite observation window. The exact physical bridge retains the molecular noise and the pressure relation between \(C\) and \({\rm Pe}\). It therefore distinguishes a large eventual coefficient from transport measured before that eventual regime.

## References

[B26] E. Boyko and H. A. Stone. Taylor–Aris dispersion in shear-rate-dependent fluid flows. *Journal of Fluid Mechanics* **1037**, R4 (2026). DOI: [10.1017/jfm.2026.11682](https://doi.org/10.1017/jfm.2026.11682). Relevant material: model and local scalar diffusion assumption, §§2–3, Table 1.

[AGD21] A. Alexandre, T. Guérin and D. S. Dean. Generalized Taylor dispersion for translationally invariant microfluidic systems. *Physics of Fluids* **33**, 082004 (2021). DOI: [10.1063/5.0057584](https://doi.org/10.1063/5.0057584). Author version: [arXiv:2105.06212v2](https://arxiv.org/abs/2105.06212). Relevant material: equations (22)–(30), Appendix A.

[YJ91] W. R. Young and S. Jones. Shear dispersion. *Physics of Fluids A* **3**, 1087–1101 (1991). DOI: [10.1063/1.858090](https://doi.org/10.1063/1.858090). Relevant material: §IV, especially the anomalous and logarithmic regimes.

[VHB14] S. Vedel, E. Hovad and H. Bruus. Time-dependent Taylor–Aris dispersion of an initial point concentration. *Journal of Fluid Mechanics* **752**, 107–122 (2014). DOI: [10.1017/jfm.2014.324](https://doi.org/10.1017/jfm.2014.324).

[FC26] J. Feng and X. Chu. Dominant-mode closure for transient Taylor dispersion of reduced Brownian-rod transport in plane power-law channels. *Physical Review Fluids* **11**, 104501 (2026). DOI: [10.1103/y447-xmgm](https://doi.org/10.1103/y447-xmgm). The model and approximation were checked; no equation-by-equation verification of that entire paper is claimed.

[XM26] W. Xue and A. Mani. Moment-matching closure models for Taylor dispersion. [arXiv:2611.15127v1](https://arxiv.org/abs/2611.15127) (2026). Relevant material: §§2.1, 3.1.1, 5.1 and 5.3. A preprint, not used as a published-journal benchmark.

[FOT10] M. Fukushima, Y. Oshima and M. Takeda. *Dirichlet Forms and Symmetric Markov Processes*, second revised and extended edition. De Gruyter. DOI: [10.1515/9783110218091](https://doi.org/10.1515/9783110218091). Chapter 7 DOI: [10.1515/9783110218091.369](https://doi.org/10.1515/9783110218091.369). The publisher's bibliographic record and indexed chapter introduction were checked; full-chapter access was subscription restricted. The classical regular-Dirichlet-form association theorem provides background and a stronger realization route; the present proof uses the explicit stationary continuous Markov construction in D.2 instead.

[CLM10] R. Camassa, Z. Lin and R. M. McLaughlin. The exact evolution of the scalar variance in pipe and channel flow. *Communications in Mathematical Sciences* **8**(2), 601–626 (2010). DOI: [10.4310/CMS.2010.v8.n2.a13](https://doi.org/10.4310/CMS.2010.v8.n2.a13). Relevant material: equation (2.1), §§3–4 and the uniform transverse initial law.

[CG23] M. Coti Zelati and T. Gallay. Enhanced dissipation and Taylor dispersion in higher-dimensional parallel shear flows. *Journal of the London Mathematical Society* **108**(4), 1358–1392 (2023). DOI: [10.1112/jlms.12782](https://doi.org/10.1112/jlms.12782). Relevant material: equation (1.1), Theorems 1.1–1.3; official full-text HTML.
