# Finite positive-mass lenses with identical wave-optics magnitudes and different phases

**Research manuscript. 29 November 2026.**

## Abstract

We construct a continuous one-parameter family of smooth, strictly positive, circularly symmetric thin-lens surface densities with equal finite projected mass and identical amplification magnitudes at every real frequency. The common reference is a subcritical Plummer lens. Each new response differs from the reference by a rational all-pass factor with precisely two zeros in the causal half-plane. All profiles have the same central convergence and, for the prescribed on-axis point source, the same unique nondegenerate geometric image and magnification. The phase difference is not an overall time shift, constant phase, or amplitude normalization. The proof uses an explicit causal convolution of the arrival-area derivative, a global weighted density estimate on the entire half-line, and monotone inversion to a physical surface density. An explicit sufficient parameter threshold is given. The result establishes a physical-realizability obstruction to phase recovery from exact amplification magnitudes in this lens class. We then prove exact amplitude injectivity for smooth nonnegative finite-mass radial profiles with subcritical, nonincreasing enclosed mean convergence, and a more general sufficient condition in terms of upward variation of the arrival-area derivative. The constructed equal-magnitude family crosses this uniqueness class, so magnitude data cannot certify the prior itself. Finally, the normalized potentials converge uniformly to the reference at order $b^{-2}$ while the complex responses retain an order-one gap at frequencies moving to infinity; on each fixed finite band the responses converge. These are exact information and stability statements in the stated model, without an observational detection forecast.

## 0. Question, prior work, and the exact scope

Can two physically admissible gravitational thin lenses have exactly the same amplification magnitude at every frequency but different phases? Suyama and Kapadia identify this realizability question after deriving a phase-magnitude relation with a possible Blaschke factor [S1]. A causal transfer function can be multiplied by an all-pass factor without changing its boundary magnitude, but this observation alone does not supply a nonnegative finite-mass lens. This manuscript closes that latter construction problem in a precisely stated radial class.

The relevant physical observable is the complex amplification factor. Frequency-dependent amplification and phase modulation both appear in wave-optics gravitational-wave inference; the work of Jung and Shin provides a concrete point-lens example [S2]. Our result concerns the information retained if only its magnitude is specified. It neither invalidates complex-waveform inference nor changes a detection forecast restricted to a specified parametric lens family.

The arrival-area representation used below is established lensing machinery, not a new transform. It appears explicitly in Meena's wave-optics degeneracy analysis [S3], with earlier diffraction work by Ulmer and Goodman [S4]. Likewise, all-pass factors and the phase-magnitude ambiguity are established analytic tools [S1]. The new mathematical content claimed here is their exact realization inside a class satisfying smoothness, strict positivity of the projected density, finite equal total mass, fixed central convergence, and identical on-axis one-image geometry, with a proof covering the complete unbounded lens plane.

The construction remains compatible with the Kramers-Kronig necessary conditions used by Tanaka and collaborators [S5]: both members are causal physical responses. Recent low-frequency work [S6] addresses density-profile information in a Born expansion; the present equality is an exact full-frequency magnitude equality. An arXiv-indexed full-text record of [S6] was checked for its Born expansion, power-law tails, and post-Born applicability analysis. The original PDF and latest-version metadata were not verified. We make no global priority claim beyond the sources actually checked.

Single-image lens reconstruction from a full time-domain response has been investigated by Savastano and collaborators in a linear weak-lensing setting [S7]. Enclosed mean convergence is also an established physical variable in wave-optics analyses [S8]. The uniqueness theorem here supplies a sufficient condition on the physical radial profile for exact, nonperturbative recovery from absolute magnitudes alone. General minimum-phase reconstruction remains an established analytic principle [S1]. Related warnings about high-frequency approximations occur in [S9]; our stability statement specifies exact input and output norms and separates fixed bands from the entire frequency axis.

The model is scalar diffraction by a static, weak-field, single thin lens. All coordinates, masses, times, and frequencies in the mathematical construction are dimensionless. The normalization of the projected mass is stated explicitly in (1.8). The source is a single specified point on the symmetry axis. The reconstructed profiles may have fine, nonmonotone radial structure. A positive projected mass distribution does not by itself prove the existence of a dynamically stable spherical three-dimensional halo. Neither compact support, uniqueness of images for off-axis sources, nor finite-resolution detectability is asserted.

**Principal statement.** For every real $b\ge10^9$, the explicit construction below yields a reference $\kappa_0$ and a distinct profile $\kappa_b$ such that


$$
\kappa_0(r)=\frac{3/4}{(1+r^2/2000)^2},\qquad
\int_{\mathbb R^2}\kappa_b\,d^2x
=\int_{\mathbb R^2}\kappa_0\,d^2x=1500\pi,
$$


and


$$
F_b(w)=\frac{1+b^2-w^2+2iw}{1+b^2-w^2-2iw}F_0(w)
\quad\text{for every }w\in\mathbb R.
$$


Both densities are smooth and strictly positive, with central convergence $3/4$. The specified axial source has one nondegenerate image of magnification $16$ for both lenses. The responses are normalized by the same earliest arrival and by $F(0)=1$. Their magnitudes are identical, while at $w=\sqrt{1+b^2}$ their phases differ by $\pi$ modulo $2\pi$. The threshold is deliberately conservative and is not claimed sharp.

**Additional statements.** Under the same fixed units and axis-source observation conventions, equality of the complete magnitude spectra uniquely determines two candidate radial profiles when each is smooth, nonnegative, of finite mass, has central convergence below one, and has nonincreasing enclosed mean convergence. These are sufficient assumptions; no necessary-and-sufficient classification is asserted. In the constructed ambiguity family, the origin-normalized potentials satisfy $\sup_r|\psi_b(r)-\psi_0(r)|\le32/b^2$, whereas $\sup_{w\in\mathbb R}|F_b(w)-F_0(w)|\ge2$. For every finite $\Omega\ge0$ and $b^2\ge2\Omega^2$, the finite-band discrepancy is at most $56\Omega/b^2$.

The first five modules prove radial inversion, convolution estimates, global positivity, physical regularity and mass, and the exact diffraction identity. Module 6 proves the physical uniqueness conditions and the inability of magnitude data to verify those priors. Module 7 proves the uniform potential bounds, fixed-band convergence and full-frequency discontinuity. The quantitative inequality in (3.8), rather than a plotted sample, is the positivity certificate.

For the explicit family in Modules 1–5 and 7, fix $R=1000$, $q=3/4$, and $b\ge10^9$, and write $z(t)=1+t/R$. Module 6 treats general profiles with its own stated assumptions. All limiting estimates are for a fixed $b$ unless uniformity is stated.


## Notation and reading route

| Symbol | Meaning |
| --- | --- |
| $r$ and $u=r^2/2$ | Physical radius and radial area coordinate. |
| $t$ and $T$ | Arrival time and arrival-time map; $T$ is written as a function of $u$ in Module 6. |
| $A(t)$ and $h(t)=A'(t)$ | Area divided by $2\pi$ and its time derivative; $A$ is the inverse arrival map in the area coordinate. |
| $\kappa(r)$ and $\rho_h(t)$ | Surface density at a physical radius and at the corresponding arrival coordinate. Equal $t$ for different lenses need not mean equal $r$. |
| $m(r)$ and $M$ | Enclosed-mass normalization in Module 1, and $M=\int_0^\infty g(u)du$ in Module 6; projected mass is $\pi m(\infty)=2\pi M$. |
| $s$ and $w$ | Laplace frequency and real physical frequency, related by $s=-iw$ on the boundary. |
| $b$ | The real parameter of the explicit all-pass family. |

For the main mechanism, read Modules 1 and 5 first; Modules 2–4 supply the global admissibility proof. Module 6 gives the contrasting uniqueness class, and Module 7 separates finite-band convergence from full-frequency uniform behavior. Every conclusion remains subject to the assumptions stated with it.

## Module 1. Radial inversion and the finite-mass reference lens

### 1.1. Lens and arrival-area conventions

For a circularly symmetric surface density $\kappa(r)$, set


$$
m(r)=2\int_0^r \kappa(\rho)\rho\,d\rho,
 \qquad \psi'(r)=\frac{m(r)}r,
 \qquad T(r)=\frac{r^2}{2}-\psi(r).
$$


Thus $\Delta\psi=2\kappa$. The dimensionless projected mass is


$$
\int_{\mathbb R^2}\kappa(|x|)\,d^2x
 =\pi\lim_{r\to\infty}m(r).
$$


We choose $\psi(0)=0$, so $T(0)=0$. In the construction below, $T$ is strictly increasing for $r\gt 0$, and this convention is exactly the minimum-arrival-time normalization.

Suppose $h\in C^\infty([0,\infty))$, $h\gt 0$, and


$$
A(t)=\int_0^t h(u)\,du\longrightarrow\infty.
$$


Define $r(t)=\sqrt{2A(t)}$ and define $T(r)$ uniquely by


$$
A(T(r))=\frac{r^2}{2}.
$$


For the endpoint use of the inverse-function theorem, extend $h$ smoothly to a neighborhood of zero, keeping it positive there, and extend $A$ by integration. Such a local extension is available for a smooth half-line function; the functions actually constructed below are already real analytic near zero. Since $A'(0)=h(0)\gt 0$, its local inverse is smooth across zero. Consequently $T(r)$ is a smooth function of $r^2$ at the origin, and $T(|x|)$ is smooth on the whole plane. For $r\gt 0$,


$$
T'(r)=\frac{r}{h(T(r))}\gt 0.
$$


Taking $\psi=r^2/2-T$, direct differentiation gives


$$
m(r(t))=2A(t)\left(1-\frac1{h(t)}\right),\tag{1.1}
$$


and


$$
\rho_h(t):=\kappa(r(t))
 =1-\frac1{h(t)}+\frac{A(t)h'(t)}{h(t)^3}.\tag{1.2}
$$


At $t=0$, the last term vanishes and


$$
\kappa(0)=1-\frac1{h(0)}.
$$


These formulas extend smoothly to the origin. Notice that $\rho_h$ is the density expressed in the arrival-time coordinate. Comparing two functions $\rho_h(t)$ at the same $t$ need not mean comparing their densities at the same physical radius.

The area of the sublevel set $\{x:T(|x|)\le t\}$ is $2\pi A(t)$. Therefore $h(t)$ is its area derivative divided by $2\pi$.

### 1.2. A genuine positive Plummer reference

Let $x(t)\ge0$ be the unique solution of


$$
\frac tR=x-q\log(1+x).\tag{1.3}
$$


The right-hand side vanishes at zero, tends to infinity, and has derivative


$$
1-\frac q{1+x}\in[1-q,1).
$$


In particular, $x$ is smooth, and


$$
\frac tR\le x(t)\le\frac{t}{R(1-q)}=\frac{4t}{R}.
\tag{1.4}
$$


Set


$$
A_0(t)=Rx(t),\qquad
 H(t)=A_0'(t)=\frac{1+x(t)}{1+x(t)-q}.
\tag{1.5}
$$


Then


$$
H(0)=4,\qquad 1\lt H(t)\le4,\qquad H(t)\longrightarrow1,
 \qquad A_0(t)\le4t.
\tag{1.6}
$$


Applying (1.2), or differentiating the explicit potential, gives


$$
\psi_0(r)=Rq\log\left(1+\frac{r^2}{2R}\right),
 \qquad
 \kappa_0(r)=\frac{q}{\left(1+r^2/(2R)\right)^2}.
\tag{1.7}
$$


Its enclosed mass is


$$
m_0(r)=2Rq\frac{r^2/(2R)}{1+r^2/(2R)},
 \qquad m_0(\infty)=2Rq=1500.
\tag{1.8}
$$


The total projected mass is accordingly $1500\pi$, not $1500$. In arrival-time coordinates,


$$
\rho_0(t):=\kappa_0(\sqrt{2A_0(t)})
 =\frac{q}{(1+x(t))^2}
 \ge\frac{3}{4(1+4t/R)^2}
 \ge\frac{3}{64z(t)^2}.
\tag{1.9}
$$


This reference is used exactly. Replacing its arrival-area derivative by a guessed rational tail would not preserve the sign of the physical density and is not part of the argument.

### 1.3. Uniform derivative estimates

Differentiating (1.5) gives


$$
H'(t)=-\frac{q(1+x)}{R(1+x-q)^3},
\tag{1.10}
$$



$$
H''(t)=\frac{q(1+x)[2(1+x)+q]}{R^2(1+x-q)^5}.
\tag{1.11}
$$


Because $1+x-q\ge(1-q)(1+x)=(1+x)/4$ and $1+x\ge z(t)$,


$$
|H'(t)|\le\frac{48}{Rz(t)^2},\qquad
 0\lt H''(t)\le\frac{2112}{R^2z(t)^3}.
\tag{1.12}
$$


In particular,


$$
H'(0)=-\frac{48}{R},\qquad
 \int_0^\infty |H'(t)|\,dt=H(0)-H(\infty)=3.
\tag{1.13}
$$


We also use the simple global bound


$$
A_0(t)|H'(t)|
 \le192\frac{t/R}{(1+t/R)^2}\le48.
\tag{1.14}
$$


## Module 2. An all-pass convolution and explicit errors

### 2.1. Definition and integration by parts

For $v\ge0$, define the real kernel


$$
K_b(v)=e^{-v}\left(\cos(bv)-\frac{\sin(bv)}b\right).
\tag{2.1}
$$


Set


$$
h_b(t)=H(t)-4\int_0^tK_b(v)H(t-v)\,dv,
 \qquad A_b(t)=\int_0^t h_b(u)\,du.
\tag{2.2}
$$


All these functions are real and smooth on the closed half-line. Write


$$
d_b=h_b-H,\qquad D_b=A_b-A_0.
$$


The identity


$$
K_b(v)=\frac1b\frac{d}{dv}\bigl(e^{-v}\sin(bv)\bigr)
$$


and integration by parts give the exact formula


$$
d_b(t)=-\frac4b\left[
 4e^{-t}\sin(bt)+
 \int_0^t e^{-v}\sin(bv)H'(t-v)\,dv
 \right].
\tag{2.3}
$$


Differentiating this expression, rather than estimating a derivative of an absolute-value bound, gives


$$
d_b'(t)=L_b(t)+\mathcal R_b(t),\qquad
 L_b(t)=-16e^{-t}\cos(bt),
\tag{2.4}
$$


where


$$
\mathcal R_b(t)=\frac4b\left[
 \left(4-H'(0)\right)e^{-t}\sin(bt)
 -\int_0^t e^{-v}\sin(bv)H''(t-v)\,dv
 \right].
\tag{2.5}
$$


The derivative term $L_b$ is not small as $b\to\infty$. Global positivity below explicitly controls this term instead of treating it as an $O(b^{-1})$ error.

### 2.2. Weighted estimates

For $0\le v\le t$,


$$
\frac{z(t)}{z(t-v)}\le1+\frac vR.
\tag{2.6}
$$


Also $e^{-t}\le z(t)^{-k}$ for $k=2,3$, since
$\log z(t)\le t/R$ and $k/R\lt 1$. Let


$$
M_2=\int_0^\infty e^{-v}(1+v/R)^2\,dv
 =1+\frac2R+\frac2{R^2}\lt 1.003,
$$



$$
M_3=\int_0^\infty e^{-v}(1+v/R)^3\,dv
 =1+\frac3R+\frac6{R^2}+\frac6{R^3}\lt 1.004.
$$


Combining (1.12), (2.3), and (2.6),


$$
|d_b(t)|
 \le\frac4{bz(t)^2}\left(4+\frac{48}{R}M_2\right)
 \lt \frac{17}{bz(t)^2}.
\tag{2.7}
$$


Likewise (2.5) gives


$$
|\mathcal R_b(t)|
 \le\frac4{bz(t)^3}
 \left(4+\frac{48}{R}+\frac{2112}{R^2}M_3\right)
 \lt \frac{17}{bz(t)^3}.
\tag{2.8}
$$


Tonelli's theorem, applied to the nonnegative absolute-value bound in (2.3), yields


$$
\int_0^\infty |d_b(t)|\,dt
 \le\frac4b\left(4+\int_0^\infty|H'(t)|\,dt\right)
 =\frac{28}{b}.
\tag{2.9}
$$


Consequently


$$
|D_b(t)|\le\frac{28}{b}\quad\text{for all }t\ge0.
\tag{2.10}
$$


For completeness, the signed integral is also explicit. Fubini is legitimate by the same absolute-integrability estimate, and $\int_0^\infty e^{-v}\sin(bv)\,dv=b/(1+b^2)$. Hence


$$
D_b(\infty)=\int_0^\infty d_b(t)\,dt
 =-\frac4b\frac{b}{1+b^2}(4-3)
 =-\frac4{1+b^2}.
\tag{2.11}
$$


For every $b\ge34$, (2.7) implies


$$
h_b(t)\ge\frac12,\qquad A_b(t)\ge\frac t2.
\tag{2.12}
$$


Thus the inverse construction in Module 1 applies globally to $h_b$. We have not yet inferred physical positivity merely from (2.12); that requires the next module.

## Module 3. Strict physical positivity on the entire plane

Define the density in its own arrival-time coordinate by


$$
\rho_b(t)=1-\frac1{h_b(t)}+
 \frac{A_b(t)h_b'(t)}{h_b(t)^3}.
\tag{3.1}
$$


### 3.1. Isolating the non-small oscillatory term

For $b\ge34$, let


$$
E_b(t)=\rho_b(t)-\rho_0(t)-\frac{A_0(t)L_b(t)}{H(t)^3}.
$$


We prove the explicit bound


$$
|E_b(t)|\le\frac{620000}{bz(t)^2}.
\tag{3.2}
$$


To check it without hidden asymptotic notation, write $h=h_b$, $A=A_0$, $d=d_b$, $D=D_b$, $L=L_b$, and $r=\mathcal R_b$. The exact decomposition is


$$
\begin{aligned}
 E_b={}&\left(\frac1H-\frac1h\right)
 +AH'\left(h^{-3}-H^{-3}\right)+DH'h^{-3}\\
 &+AL\left(h^{-3}-H^{-3}\right)+DLh^{-3}
 +(A+D)rh^{-3}.
\end{aligned}
\tag{3.3}
$$


Because $H\ge1$ and $h\ge1/2$,


$$
\left|H^{-1}-h^{-1}\right|\le2|d|,
 \qquad h^{-3}\le8,
 \qquad |h^{-3}-H^{-3}|\le48|d|.
\tag{3.4}
$$


The last estimate is the mean-value theorem for $u^{-3}$ on $[1/2,\infty)$. After multiplication by $z(t)^2$, the six terms in (3.3) have the following upper bounds:

| Term | Bound after multiplication by $z(t)^2$ |
| --- | ---: |
| $H^{-1}-h^{-1}$ | $34/b$ |
| $AH'(h^{-3}-H^{-3})$ | $39168/b$ |
| $DH'h^{-3}$ | $10.752/b$ |
| $AL(h^{-3}-H^{-3})$ | $26112/b$ |
| $DLh^{-3}$ | $3584/b$ |
| $(A+D)rh^{-3}$ | $544000/b+3808/b^2$ |

Here the second row uses $A|H'|\le48$; the third uses $48/R=0.048$; the fourth uses $A e^{-t}\le4t e^{-t}\le4/e\lt 2$; and the fifth uses $z^2 e^{-t}\le1$. For the last row,


$$
z^2A|r|\le\frac{17A}{bz}
 \le\frac{68t}{bz}\le\frac{68R}{b}=\frac{68000}{b},
$$


and $z^2|D r|\le476/b^2$. Multiplication by $h^{-3}\le8$ gives the displayed bound. The sum of the coefficients of $b^{-1}$ is $612908.752$. Since $b\ge1$, including $3808/b^2$ keeps the sum below $620000/b$. This proves (3.2).

### 3.2. Controlling the full oscillatory envelope

We claim


$$
\frac{16A_0(t)e^{-t}}{H(t)^3}
 \le\frac34\rho_0(t)
 \qquad(t\ge0).
\tag{3.5}
$$


First let $0\le t\le10$. By (1.4), $0\le x\le1/25$. Since $(1+x)/(1+x-q)$ decreases with $x$,


$$
H(t)\ge\frac{104}{29},\qquad
 \rho_0(t)\ge\frac{1875}{2704},\qquad A_0(t)\le4t.
$$


Using $t e^{-t}\le1/e$, the ratio of the left-hand side of (3.5) to $\rho_0$ is at most


$$
\frac{64}{e}\left(\frac{29}{104}\right)^3
 \frac{2704}{1875}
 =\frac{48778}{24375e}\lt \frac34.
\tag{3.6}
$$


For example, the last strict inequality follows already from $e\gt 27/10$, which follows from the first five terms of the exponential series.

Now let $t\ge10$. From $H\ge1$, $A_0\le4t$, and (1.9), the same ratio is bounded above by


$$
f(t)=\frac{256}{3}\,t\left(1+\frac{t}{250}\right)^2e^{-t}.
$$


This function decreases on $[10,\infty)$, because


$$
\frac{f'(t)}{f(t)}=\frac1t+\frac{2}{250+t}-1
 \le\frac1{10}+\frac2{260}-1\lt 0.
$$


Moreover,


$$
f(10)=\frac{2560}{3}\left(\frac{26}{25}\right)^2e^{-10}
 \lt \frac{2560}{3}\left(\frac{26}{25}\right)^2\left(\frac25\right)^{10}
 \lt \frac1{10},
\tag{3.7}
$$


where $e\gt 5/2$ is sufficient. This proves (3.5) for the unbounded tail as well as for the central region.

### 3.3. Positive density, without a compact-domain gap

Combining (3.2), (3.5), and (1.9),


$$
\begin{aligned}
 \rho_b(t)
 &\ge\frac14\rho_0(t)-\frac{620000}{bz(t)^2}\\
 &\ge\left(\frac3{256}-\frac{620000}{b}\right)\frac1{z(t)^2}\gt 0
 \qquad (b\ge10^9).
\end{aligned}
\tag{3.8}
$$


The final coefficient is at least $0.01109875$. Because $t\mapsto r_b(t)=\sqrt{2A_b(t)}$ covers all radii, the density reconstructed from $h_b$ is strictly positive at every point of the lens plane. Formula (3.8) is a global analytic certificate. No numerical sampling, truncated radius interval, or unproved remainder sign is used.


## Module 4. Smooth finite mass and the specified geometrical image

### 4.1. Reconstruction at every radius, including the origin

For $b\ge10^9$, let $t_b(r)$ be the unique solution of


$$
A_b(t_b(r))=\frac{r^2}{2}.
$$


Define


$$
\psi_b(r)=\frac{r^2}{2}-t_b(r),\qquad
 \kappa_b(r)=\rho_b(t_b(r)).
\tag{4.1}
$$


The hypotheses of the inverse construction hold by (2.12). Smoothness on the whole plane follows because $t_b(r)$ is a smooth function of $r^2$, including at zero. Equations (1.1)–(1.2) show that $\Delta\psi_b=2\kappa_b$, and (3.8) shows that $\kappa_b$ is strictly positive everywhere. The convention $\psi_b(0)=0$ holds by construction.

The enclosed mass satisfies


$$
m_b(r_b(t))=2A_b(t)\left(1-\frac1{h_b(t)}\right),
 \qquad r_b(t)=\sqrt{2A_b(t)}.
\tag{4.2}
$$


Its derivative with respect to physical radius is $2r\kappa_b(r)\gt 0$ for $r\gt 0$, and its value at zero is zero. Thus $m_b(r)\gt 0$ for all $r\gt 0$. In particular, (4.2) also implies $h_b(t)\gt 1$ for $t\gt 0$. This is a consequence of the proved physical positivity, not an assumption used to obtain it.

Since $d_b(0)=0$,


$$
h_b(0)=H(0)=4,\qquad
 \kappa_b(0)=\kappa_0(0)=\frac34.
\tag{4.3}
$$


The two profiles are not identical. For any smooth arrival-area derivative $h$ with $h(0)=c$, expansion of (1.2) and $A(T(r))=r^2/2$ gives


$$
\kappa(r)=1-\frac1c+\frac{h'(0)}{c^3}r^2+O(r^4).
\tag{4.4}
$$


From (2.4)–(2.5), $d_b'(0)=-16$. Therefore, for every fixed admissible $b$,


$$
\kappa_b(r)-\kappa_0(r)=-\frac14r^2+O(r^4)
 \qquad(r\to0).
\tag{4.5}
$$


The implicit constant in the remainder may depend on $b$; no uniform small-radius expansion in $b$ is asserted.

### 4.2. Equality of the finite total masses

We have $H(t)\to1$ and $d_b(t)=O(t^{-2})$ by (2.7), so $h_b(t)\to1$. Also $D_b$ is bounded by (2.10), and $A_0(t)\le4t$. At equal arrival-time coordinates, subtracting (1.1) for the two lenses yields


$$
\begin{aligned}
 m_b(r_b(t))-m_0(r_0(t))
 ={}&2D_b(t)\left(1-\frac1{h_b(t)}\right)\\
 &+2A_0(t)\frac{d_b(t)}{H(t)h_b(t)}.
\end{aligned}
\tag{4.6}
$$


The first term tends to zero because $D_b$ is bounded and $h_b\to1$. The second tends to zero because it is $O(t\cdot t^{-2})$ and both denominators are bounded away from zero. Since both radius maps tend to infinity, (1.8) and (4.6) imply


$$
\lim_{r\to\infty}m_b(r)=\lim_{r\to\infty}m_0(r)=1500.
\tag{4.7}
$$


Strict positivity of the densities and the radial mass identity now give the genuine finite integrals


$$
\int_{\mathbb R^2}\kappa_b(|x|)\,d^2x
 =\int_{\mathbb R^2}\kappa_0(|x|)\,d^2x
 =1500\pi.
\tag{4.8}
$$


No infinite mass sheet, negative surface mass, or cancellation between positive and negative tails is present. The perturbed density need not be radially decreasing. Positivity here concerns the physical projected surface density in the thin-lens model; it is not a claim of a particular three-dimensional equilibrium distribution.

### 4.3. Tail decay and the physical Green potential

The construction also has sufficient decay to define the usual gravitational Green potential, rather than merely a formal solution of Poisson's equation. The upper counterparts of (3.2) and (3.5) imply


$$
0\lt \rho_b(t)\le\frac74\rho_0(t)+\frac{620000}{bz(t)^2}
 \le\left(\frac{21}{16}+\frac{620000}{b}\right)z(t)^{-2}.
$$


For $b\ge34$, (2.7) also gives $h_b\le9/2$, hence $r_b(t)^2=2A_b(t)\le9t$. At the corresponding physical radius,


$$
0\lt \kappa_b(r)\le
 \left(\frac{21}{16}+\frac{620000}{b}\right)
 \left(1+\frac{r^2}{9R}\right)^{-2}.
\tag{4.9}
$$


In particular, $\kappa_b(r)=O(r^{-4})$ and
$\int_{\mathbb R^2}\kappa_b(|y|)\log(2+|y|)\,d^2y\lt \infty$. The same statements are immediate for $\kappa_0$. For either profile, the normalized Green integral


$$
\psi_{\mathrm{G}}(x)=\frac1\pi\int_{\mathbb R^2}
 \kappa(|y|)\log\frac{|x-y|}{|y|}\,d^2y
\tag{4.10}
$$


is well defined. Logarithmic singularities at zero and at $y=x$ are locally integrable against the bounded smooth density; (4.9) controls the tail. The circular mean identity


$$
\frac1{2\pi}\int_0^{2\pi}
 \log|r-\rho e^{i\theta}|\,d\theta=\log\max(r,\rho)
$$


then gives, for $r\gt 0$,


$$
\psi_{\mathrm{G}}(r)
 =2\int_0^r\kappa(\rho)\rho\log\frac r\rho\,d\rho,
 \qquad \psi_{\mathrm{G}}'(r)=\frac{m(r)}r.
\tag{4.11}
$$


This is the same radial derivative and the same origin normalization as the reconstructed potential. Therefore $\psi_{\mathrm{G}}=\psi$ exactly. Both lenses are produced by their stated positive surface densities through the standard thin-lens gravitational potential.

### 4.4. Exactly one image for the chosen on-axis source

For the source at the origin, geometrical images are the stationary points of $t_b(|x|)$. For $r\gt 0$,


$$
t_b'(r)=\frac{r}{h_b(t_b(r))}\gt 0.
\tag{4.12}
$$


There are therefore no stationary circles or other nonzero stationary points. The origin is the unique geometrical image and the strict global minimum. It is nondegenerate because


$$
D^2[t_b(|x|)]_{x=0}=\frac1{h_b(0)}I_2=\frac14 I_2.
\tag{4.13}
$$


The determinant of the lens-map Jacobian is $1/16$, so the absolute geometrical magnification is $16$. Exactly the same statements hold for the reference lens. Both minimum-arrival times are zero, and both earliest-image geometrical amplitudes are $4$.

This proves one-image behavior for the specified axial source only. It does not say that either density has no critical curves for other source positions, or that the entire Fermat surface is convex.

## Module 5. Exact diffraction response, all-pass ambiguity, and zeros

### 5.1. The diffraction integral and its Abel boundary value

For $\operatorname{Re}s\gt 0$, define the normalized diffraction response of a monotone radial arrival surface by


$$
\mathcal F_h(s)=\frac{s}{2\pi}
 \int_{\mathbb R^2}e^{-sT(|x|)}\,d^2x.
\tag{5.1}
$$


The area formula in Module 1 gives


$$
\mathcal F_h(s)=s\int_0^\infty e^{-st}h(t)\,dt.
\tag{5.2}
$$


Both $H$ and $h_b$ are bounded. Thus the integrals converge absolutely for $\operatorname{Re}s\gt 0$, and define analytic functions there. Furthermore, $H'\in L^1$, while (2.4), (2.8), and (1.13) show that $h_b'\in L^1$. Integration by parts therefore gives


$$
\mathcal F_h(s)=h(0)+\int_0^\infty e^{-st}h'(t)\,dt.
\tag{5.3}
$$


The right-hand side extends continuously to the entire closed half-plane $\operatorname{Re}s\ge0$ by dominated convergence. For real physical frequency $w$, define


$$
F_h(w)=\lim_{\epsilon\downarrow0}\mathcal F_h(\epsilon-iw)
 =h(0)+\int_0^\infty e^{iwt}h'(t)\,dt.
\tag{5.4}
$$


For $w\ne0$, this is also the Abel-regularized value of the usual thin-lens integral


$$
\frac{w}{2\pi i}\int_{\mathbb R^2}e^{iwT(|x|)}\,d^2x.
$$


Indeed, replacing the regularized prefactor $\epsilon-iw$ by $-iw$ multiplies (5.1) by $(-iw)/(\epsilon-iw)$, which tends to one. At zero frequency the continuous definition applies. Since $h(t)\to1$,


$$
F_h(0)=h(0)+\int_0^\infty h'(t)\,dt=1.
\tag{5.5}
$$


This treats the infinite-area diffraction integral explicitly and does not assume that $h-1$ is integrable. The Plummer reference has a gravitational logarithmic tail, for which that stronger assumption would be inappropriate.

### 5.2. The exact rational multiplier

For $\operatorname{Re}s\gt 0$, the Laplace transform of (2.1) is


$$
\widehat K_b(s)
 =\frac{s+1}{(s+1)^2+b^2}-\frac1{(s+1)^2+b^2}
 =\frac{s}{(s+1)^2+b^2}.
\tag{5.6}
$$


The convolution theorem is applicable because $K_b$ is integrable and $H$ is bounded. Equation (2.2) consequently implies


$$
\mathcal F_b(s)=B_b(s)\mathcal F_0(s),
 \qquad
 B_b(s)=\frac{(s-1)^2+b^2}{(s+1)^2+b^2}.
\tag{5.7}
$$


Here $\mathcal F_0$ is the reference response and $\mathcal F_b$ is the response of the reconstructed, strictly positive finite-mass lens. This latter physical realization is what distinguishes (5.7) from an abstract all-pass construction on arbitrary causal functions.

The two poles of $B_b$, namely $-1\pm ib$, lie in the left half-plane. Its two zeros, $1\pm ib$, lie in the open right half-plane. Boundary continuity extends (5.7) to every real physical frequency. Explicitly, with $C(w)=1+b^2-w^2$,


$$
B_b(-iw)=\frac{C(w)+2iw}{C(w)-2iw},\qquad
 |B_b(-iw)|=1\quad(w\in\mathbb R).
\tag{5.8}
$$


The denominator cannot vanish for real $w$. Thus


$$
|F_b(w)|=|F_0(w)|\quad\text{for every }w\in\mathbb R,
 \qquad F_b(0)=F_0(0)=1.
\tag{5.9}
$$


### 5.3. Zero counting is exact

Since $H'\le0$ and $\int|H'|=3$, (5.3) gives


$$
|\mathcal F_0(s)-4|\le3
 \quad(\operatorname{Re}s\ge0).
\tag{5.10}
$$


In particular, $\operatorname{Re}\mathcal F_0(s)\ge1$, so $\mathcal F_0$ has no zeros in the closed right half-plane. The perturbed response therefore has exactly the two simple zeros $s=1\pm ib$ in the open right half-plane and no boundary zeros. In physical complex-frequency coordinates $s=-iw$, those two zeros are $w=\pm b+i$, in the upper half-plane.

The comparison is thus between a zero-free response and a response with a genuine nontrivial Blaschke factor, both produced by smooth positive finite-mass lenses with the same single geometrical image for the source under consideration.

### 5.4. The phase difference is not a time-origin or scale convention

At the explicit real frequency


$$
w_* =\sqrt{1+b^2},
$$


equation (5.8) yields


$$
F_b(w_*)=-F_0(w_*),\qquad |F_0(w_*)|\ge1.
\tag{5.11}
$$


The phases differ by $\pi$ modulo $2\pi$ there, while their magnitudes agree exactly. More generally, a continuous unwrapped phase of the multiplier for $w\ge0$ is


$$
\Theta_b(w)=2\operatorname{Arg}\bigl(1+b^2-w^2+2iw\bigr),
\tag{5.12}
$$


where the argument is chosen continuously from zero and lies in $(0,\pi)$ for $w\gt 0$. It increases strictly, because


$$
\Theta_b'(w)=
 \frac{4(1+b^2+w^2)}{(1+b^2-w^2)^2+4w^2}\gt 0.
\tag{5.13}
$$


It starts at zero, equals $\pi$ at $w_*$, and tends to $2\pi$ as $w\to\infty$.

For a separate check that no trivial convention is responsible, suppose


$$
F_b(w)=c\,e^{iwT_*}F_0(w)
$$


for a fixed nonzero complex $c$, real $T_*$, and every real $w$. At $w=0$, (5.5) gives $c=1$. Since $F_0$ has no real zeros, division gives $B_b(-iw)=e^{iwT_*}$. The left side tends to one as $w\to+\infty$. Such a limit for the right side forces $T_*=0$, contradicting $B_b(-iw_*)=-1$. Thus the responses cannot be related by a constant amplitude, constant phase, or an overall time shift. Their common normalization already sets the first arrival to zero.

## The resulting precise theorem

**Theorem.** Let $R=1000$, $q=3/4$, and $b\ge10^9$. Define the reference profile by (1.7), and define $\kappa_b$ by the explicit convolution (2.2) followed by the unique monotone inversion (4.1). Then:

1. Both profiles are smooth circularly symmetric surface densities on $\mathbb R^2$, strictly positive at every finite radius, with central value $3/4$.
2. Both have enclosed-mass limit $m(\infty)=1500$ and finite total projected mass $1500\pi$. They are distinct profiles.
3. For the fixed source on their symmetry axis, both lenses have exactly one geometrical image. It is the nondegenerate global-minimum image at the origin, with magnification $16$. Both minimum arrival times are normalized to zero.
4. Their exact Abel-defined scalar thin-lens diffraction responses satisfy

$$
F_b(w)=\frac{1+b^2-w^2+2iw}{1+b^2-w^2-2iw}F_0(w)
   \quad(w\in\mathbb R).
$$

   In particular their absolute magnitudes agree at every real frequency, including the unit zero-frequency limit.
5. The reference response is zero-free in the closed causal half-plane. The new response has exactly two simple zeros in its interior. The phase difference is nontrivial, equals $\pi$ at $w=\sqrt{1+b^2}$, and is not explained by any overall time shift or constant factor.

**Proof.** Modules 1–3 construct the profiles and prove strict physical positivity with explicit constants. Module 4 proves the regularity, distinctness, finite equal masses, and the statement about the chosen geometrical image. Module 5 proves the exact diffraction identity, including its boundary meaning, its zeros, and the nontrivial phase difference. Each conclusion applies to the same functions and the same parameter range. $\square$

## Scope of the construction

The conclusion concerns a prescribed on-axis point source and the scalar thin-lens model. The reconstructed densities may contain fine radial structure and are not required to decrease with radius. The result does not identify a realistic population frequency for such lenses, prove dynamical stability of a three-dimensional lens, or claim that common monotone parametric galaxy profiles exhibit the same ambiguity. It establishes an exact physical-realizability obstruction under smoothness, strict projected-density positivity, finite equal total mass, equal central density, and equal one-image geometrical data. The numerical constant on $b$ is an explicit sufficient condition, not a sharp threshold.


## Module 6. A physical uniqueness class and its separation from the ambiguity family

This section establishes sufficient physical conditions for uniqueness under the same observation map. It keeps the same observation map: the entire real-frequency absolute magnitude of the scalar, axial-source, thin-lens diffraction response, in fixed dimensionless units, with first arrival zero and zero-frequency response one. The conclusions are sufficient uniqueness criteria and an exact comparison with the constructed ambiguity family. They are not a necessary-and-sufficient classification of all profiles, and no optimality is claimed for the variation threshold below.

The complex-analysis and Fourier-uniqueness arguments are standard tools, proved here to specify their hypotheses. Phase–magnitude and Blaschke mechanisms already appear explicitly in [S1]; they are not claimed as new here. The physical content is the condition on an actual nonnegative finite-mass lens, its translation to the arrival-area response, and its contrast with positive finite-mass lenses outside that condition.

Reconstruction from a full response is also an established objective. In particular, [S7, Section V.1, equations (50)–(51)] formulates recovery of a symmetric lens potential from the full time-domain integral at known impact parameter in a linear weak-lensing approximation. Theorem 6.6 instead concerns the absolute magnitude alone and uses no weak-lensing expansion. It does not claim to be the first single-image profile-reconstruction result.

### 6.1. Physical profiles and the observation map

Write $u=r^2/2$. Let


$$
g\in C^\infty([0,\infty)),\qquad g\ge0,\qquad
 M:=\int_0^\infty g(u)\,du\lt \infty,
 \qquad g(0)\lt 1.
\tag{6.1}
$$


The corresponding surface density is $\kappa(r)=g(r^2/2)$. Its enclosed-mass function and total projected mass are


$$
m(r)=2\int_0^{r^2/2}g(v)\,dv,
 \qquad \int_{\mathbb R^2}\kappa(|x|)\,d^2x=2\pi M.
\tag{6.2}
$$


Define the average enclosed surface density by


$$
a(u)=\frac1u\int_0^u g(v)\,dv\quad(u\gt 0),
 \qquad a(0)=g(0).
\tag{6.3}
$$


The identity $a(u)=\int_0^1g(uv)\,dv$ makes its smooth extension at zero explicit. Assume, in addition, that


$$
a'(u)\le0\quad(u\ge0).
\tag{6.4}
$$


Then


$$
0\le a(u)\le g(0)\lt 1,
 \qquad a(u)\le\frac Mu\longrightarrow0.
\tag{6.5}
$$


For the point source on the symmetry axis, define its minimum-normalized arrival time in the area coordinate by


$$
T(u)=\int_0^u(1-a(v))\,dv.
\tag{6.6}
$$


Indeed, the radial potential derivative is $m(r)/r$, so the derivative of $r^2/2-\psi(r)$ with respect to $u$ is $1-m(r)/r^2=1-a(u)$. Equation (6.6) fixes the additive constant by $T(0)=0$. It also gives


$$
1-g(0)\le T'(u)=1-a(u)\le1.
\tag{6.7}
$$


Thus $T$ is a smooth, strictly increasing bijection of the nonnegative half-line onto itself. Let its inverse be $A(t)$, and set


$$
h(t)=A'(t)=\frac1{1-a(A(t))}.
\tag{6.8}
$$


As in the radial construction, $2\pi A(t)$ is the area of the arrival-time sublevel set, so $h$ is the normalized arrival-area derivative.

#### Proposition 6.1. Monotone average density gives a monotone response kernel

Under (6.1) and (6.4),


$$
1\le h(t)\le h(0)=\frac1{1-g(0)}\lt \infty,
 \qquad h(t)\longrightarrow1,
\tag{6.9}
$$


and


$$
h'(t)=\frac{a'(A(t))}{(1-a(A(t)))^3}\le0,
 \qquad \int_0^\infty|h'(t)|\,dt=h(0)-1.
\tag{6.10}
$$


**Proof.** The bounds and limit follow from (6.5), (6.8), and $A(t)\to\infty$. Differentiating (6.8) and using $A'=h$ gives the displayed derivative. Integrating $-h'$ on $[0,L]$, then letting $L\to\infty$, gives its absolute integral. This also covers the vacuum profile, where $h\equiv1$. $\square$

For $\operatorname{Re}s\gt 0$, define


$$
\mathcal F_h(s)=s\int_0^\infty e^{-st}h(t)\,dt.
\tag{6.11}
$$


This is precisely the radial scalar diffraction integral after the change from area to arrival time. Integration by parts gives


$$
\mathcal F_h(s)=h(0)+\int_0^\infty e^{-st}h'(t)\,dt.
\tag{6.12}
$$


Because $h'\in L^1$, the right-hand side is analytic in the open right half-plane and continuous on its closure. Its real-frequency response is the Abel boundary value


$$
F_h(w)=\mathcal F_h(-iw),\qquad w\in\mathbb R.
\tag{6.13}
$$


At zero, $F_h(0)=h(0)+\int h'=1$. There is no freely adjustable amplitude normalization in this definition.

#### Corollary 6.2. A uniform positive real part

For every profile in Proposition 6.1 and every $s$ with $\operatorname{Re}s\ge0$,


$$
|\mathcal F_h(s)-h(0)|\le h(0)-1,
 \qquad \operatorname{Re}\mathcal F_h(s)\ge1.
\tag{6.14}
$$


**Proof.** Apply the triangle inequality to (6.12) and use (6.10). $\square$

The condition on the average density includes the ordinary radially nonincreasing surface-density class. In fact, if $g$ is nonincreasing, then $g(u)\le a(u)$, and


$$
a'(u)=\frac{g(u)-a(u)}u\le0\quad(u\gt 0).
\tag{6.15}
$$


The smooth limit covers zero. The average-density assumption is the assumption used in the proof; pointwise monotonicity of $g$ is only a sufficient way to ensure it.

### 6.2. Bounded analytic magnitude uniqueness, with infinity treated explicitly

The following analytic lemma is the exact uniqueness tool needed here.

#### Lemma 6.3. Uniformly positive-real responses are determined by their boundary magnitudes and normalization

Let $\mathcal F_1,\mathcal F_2$ be analytic in $\{s:\operatorname{Re}s\gt 0\}$ and continuous at every finite point of its closure. Suppose there are constants $c_j,C_j\gt 0$ such that


$$
\operatorname{Re}\mathcal F_j(s)\ge c_j,
 \qquad |\mathcal F_j(s)|\le C_j
 \quad(\operatorname{Re}s\ge0),
\tag{6.16}
$$


and suppose $\mathcal F_j(0)=1$. If


$$
|\mathcal F_1(iy)|=|\mathcal F_2(iy)|
 \quad\text{for all }y\in\mathbb R,
\tag{6.17}
$$


then $\mathcal F_1=\mathcal F_2$ in the closed right half-plane.

**Proof.** Positivity of the real parts makes the principal analytic logarithms $\operatorname{Log}\mathcal F_j$ well defined in the open right half-plane. Let


$$
L(s)=\operatorname{Log}\mathcal F_1(s)
       -\operatorname{Log}\mathcal F_2(s),
 \qquad U(s)=\operatorname{Re}L(s).
$$


The two-sided bounds $c_j\le|\mathcal F_j|\le C_j$ imply that $U$ is a bounded real harmonic function. By (6.17), its continuous value on every finite boundary point is zero.

To address the point at infinity without imposing an unstated boundary condition there, map the unit disk to the right half-plane by


$$
s=\frac{1+\zeta}{1-\zeta},\qquad |\zeta|\lt 1,
$$


and set $u(\zeta)=U((1+\zeta)/(1-\zeta))$. The function $u$ is bounded and harmonic in the disk. For every angle $\theta\ne0\pmod{2\pi}$, the point $e^{i\theta}$ maps to the finite imaginary-axis point $i\cot(\theta/2)$. Consequently


$$
\lim_{\rho\uparrow1}u(\rho e^{i\theta})=0
 \quad\text{for every such }\theta.
\tag{6.18}
$$


The omitted boundary point corresponds exactly to infinity.

Fix an arbitrary $\zeta_0$ with $|\zeta_0|\lt 1$. For $|\zeta_0|\lt \rho\lt 1$, the ordinary Poisson formula on the circle of radius $\rho$, entirely inside the disk, gives


$$
u(\zeta_0)=\frac1{2\pi}\int_0^{2\pi}
 \frac{\rho^2-|\zeta_0|^2}
      {|\rho e^{i\theta}-\zeta_0|^2}
 u(\rho e^{i\theta})\,d\theta.
\tag{6.19}
$$


For $\rho\ge(1+|\zeta_0|)/2$, the Poisson kernels in this integral have a bound depending only on $\zeta_0$. The function $u$ is bounded independently of $\rho$. Thus dominated convergence applies to (6.19). Its integrand tends to zero at every angle except the one exceptional point in (6.18), a set of measure zero. Therefore $u(\zeta_0)=0$. Since $\zeta_0$ was arbitrary, $U\equiv0$.

An analytic function with identically zero real part is an imaginary constant, by the Cauchy–Riemann equations. Thus $L$ is constant. Along the positive real axis as $s\downarrow0$, continuity and $\mathcal F_j(0)=1$ give $L(s)\to0$. The constant is therefore zero, which proves equality in the open half-plane. Continuity proves the boundary equality. $\square$

The boundedness of $U$ is essential in this argument. A bare assertion of zero real part on the finite boundary would not exclude a term proportional to $\operatorname{Re}s$, and would not justify discarding the point at infinity. Here the uniform positive lower bounds in (6.16), together with the upper bounds, provide precisely the control required by (6.19).

### 6.3. Recovering the arrival-area derivative and the density

For completeness, the transform uniqueness step can be proved directly with an integrable Gaussian kernel.

#### Lemma 6.4. Fourier injectivity for integrable functions

If $f\in L^1(\mathbb R;\mathbb C)$ and


$$
\widehat f(\xi):=\int_{\mathbb R}f(t)e^{-i\xi t}\,dt=0
 \quad\text{for every }\xi\in\mathbb R,
$$


then $f=0$ almost everywhere.

**Proof.** For $\epsilon\gt 0$, let


$$
G_\epsilon(x)=\frac1{\sqrt{4\pi\epsilon}}
 e^{-x^2/(4\epsilon)}
 =\frac1{2\pi}\int_{\mathbb R}
 e^{-\epsilon\xi^2}e^{i\xi x}\,d\xi.
\tag{6.20}
$$


The last equality is the elementary Gaussian integral. Fubini is justified by
$\|f\|_1\int e^{-\epsilon\xi^2}d\xi\lt \infty$, and yields


$$
(f*G_\epsilon)(x)=\frac1{2\pi}\int_{\mathbb R}
 \widehat f(\xi)e^{-\epsilon\xi^2}e^{i\xi x}\,d\xi=0.
$$


The Gaussians form an approximate identity in $L^1$. Explicitly,


$$
\|f*G_\epsilon-f\|_1
 \le\int_{\mathbb R}G_\epsilon(y)
       \|f(\mathord\cdot-y)-f\|_1\,dy\longrightarrow0.
\tag{6.21}
$$


To verify the last limit, translations are continuous in $L^1$: approximate $f$ in $L^1$ by a continuous compactly supported function, for which this continuity follows directly. Split the integral in (6.21) into $|y|\lt \delta$, where translation continuity gives an arbitrarily small bound, and $|y|\ge\delta$, where the integrand is at most $2\|f\|_1G_\epsilon(y)$ and the Gaussian tail tends to zero. Therefore the zero functions $f*G_\epsilon$ converge to $f$ in $L^1$, proving the claim. $\square$

#### Lemma 6.5. Equality of responses determines a bounded continuous arrival-area derivative

Let $h_1,h_2$ be bounded continuous functions on $[0,\infty)$, with responses defined by (6.11). If $\mathcal F_{h_1}(s)=\mathcal F_{h_2}(s)$ for every $\operatorname{Re}s\gt 0$, then $h_1=h_2$ everywhere.

**Proof.** Fix $\sigma\gt 0$ and extend


$$
f(t)=\begin{cases}
 e^{-\sigma t}(h_1(t)-h_2(t)),&t\ge0,\\
 0,&t\lt 0.
 \end{cases}
$$


This function is integrable because the $h_j$ are bounded. For every real $\xi$,


$$
\widehat f(\xi)=
 \frac{\mathcal F_{h_1}(\sigma+i\xi)
       -\mathcal F_{h_2}(\sigma+i\xi)}{\sigma+i\xi}=0.
$$


Lemma 6.4 gives $f=0$ almost everywhere. Positivity of the exponential weight and continuity of the $h_j$ imply equality at every nonnegative time, including zero by the one-sided limit. $\square$

#### Theorem 6.6. Exact amplitude uniqueness within the monotone-average-density class

Let $g_1,g_2$ each satisfy (6.1) and (6.4). Use the same fixed units, the source on the symmetry axis, the normalization $T_j(0)=0$, and the physical responses (6.11)–(6.13). If


$$
|F_{h_1}(w)|=|F_{h_2}(w)|
 \quad\text{for every }w\in\mathbb R,
\tag{6.22}
$$


then $g_1=g_2$, and hence $\kappa_1=\kappa_2$ at every radius. No a priori equality of the two total masses is required.

**Proof.** Proposition 6.1 and (6.12) provide finite upper bounds on the responses, and Corollary 6.2 provides the common lower real-part bound one. Also $\mathcal F_{h_j}(0)=1$. Lemma 6.3 therefore applies to (6.22), giving equality of the complex responses. Lemma 6.5 gives $h_1=h_2=:h$.

It follows that $A_1(t)=A_2(t)=\int_0^t h(v)\,dv$, so their inverse arrival functions $T_1,T_2$ coincide. Equation (6.8) then recovers


$$
a(u)=1-\frac1{h(T(u))},\qquad
 g(u)=\frac{d}{du}\bigl[u\,a(u)\bigr].
\tag{6.23}
$$


Both identities hold at positive $u$, and their smooth limits determine the value at zero. Thus the surface densities coincide everywhere. $\square$

Theorem 6.6 is a statement about two profiles both belonging to the specified class. It does not assert that a magnitude spectrum certifies that the generating lens belongs to this class.

### 6.4. A larger analytic sufficient class from upward variation

Let now


$$
h\in C^1([0,\infty)),\quad h(t)\gt 0,\quad
 h\text{ bounded},\quad h(t)\to1,\quad h'\in L^1(0,\infty).
\tag{6.24}
$$


This is an abstract arrival-area assumption. When a physical radial lens is under discussion, its separately required nonnegative-density and finite-mass conditions remain in force; (6.24) alone is not asserted to guarantee them.

Define the total upward and downward variations by


$$
V_+(h)=\int_0^\infty \max(h'(t),0)\,dt,
 \qquad
 V_-(h)=\int_0^\infty \max(-h'(t),0)\,dt.
\tag{6.25}
$$


The endpoint relation gives


$$
V_+-V_-=1-h(0),\qquad
 \|h'\|_1=h(0)-1+2V_+.
\tag{6.26}
$$


#### Proposition 6.7. Upward-variation control excludes phase ambiguity within the class

Under (6.24),


$$
\operatorname{Re}\mathcal F_h(s)\ge1-2V_+(h)
 \quad(\operatorname{Re}s\ge0).
\tag{6.27}
$$


Consequently, the map $h\mapsto |F_h|$ is injective on the set of functions satisfying (6.24) and $V_+(h)\lt 1/2$. For physical monotone-radial-arrival lenses whose arrival-area derivatives belong to this set, the same observation map uniquely determines their surface densities.

**Proof.** The integration-by-parts formula (6.12) still applies, and the triangle inequality together with (6.26) gives


$$
\operatorname{Re}\mathcal F_h(s)
 \ge h(0)-\|h'\|_1=1-2V_+(h).
$$


If $V_+\lt 1/2$, this is a uniform positive lower bound on the whole closed half-plane. The upper bound $|\mathcal F_h|\le h(0)+\|h'\|_1$ is finite, and $\mathcal F_h(0)=1$. For any two such functions with equal real-frequency magnitudes, Lemmas 6.3 and 6.5 give equality of the functions. If they arise from physical monotone radial arrival surfaces, the reconstruction (6.23), or equivalently


$$
\kappa(\sqrt{2A(t)})
 =1-\frac1{h(t)}+\frac{A(t)h'(t)}{h(t)^3},
\tag{6.28}
$$


then gives equality of the densities. $\square$

This is a sufficient variation criterion. It is not a sharp characterization of zero-free responses or of uniquely recoverable physical lenses. The equality case $V_+=1/2$ is not included in the injectivity assertion.

#### Proposition 6.8. A causal-half-plane zero requires substantial upward variation

If a function satisfying (6.24) has $\mathcal F_h(s_*)=0$ at some $\operatorname{Re}s_*\gt 0$, then


$$
V_+(h)\gt \frac12.
\tag{6.29}
$$


In particular, the weaker necessary inequality $V_+(h)\ge1/2$ always holds.

**Proof.** Let $\sigma=\operatorname{Re}s_*\gt 0$. At such a zero, (6.12) implies


$$
h(0)=\left|\int_0^\infty e^{-s_*t}h'(t)\,dt\right|
 \le\int_0^\infty e^{-\sigma t}|h'(t)|\,dt
 \lt \|h'\|_1.
$$


The final inequality is strict: $h'$ cannot vanish almost everywhere because then $h\equiv1$ and the response is one; on a set of positive measure in $(0,\infty)$, one has $|h'|\gt 0$ and $e^{-\sigma t}\lt 1$. Substituting (6.26) proves $1\lt 2V_+$. $\square$

### 6.5. The constructed fiber crosses the uniqueness class

Recall the initial positive finite-mass construction. Its reference profile is


$$
\kappa_0(r)=\frac{3/4}{(1+r^2/2000)^2}.
$$


It is radially nonincreasing and therefore satisfies (6.1) and (6.4). Its arrival-area derivative $H$ decreases from four to one. The constructed profiles $\kappa_b$, for every $b\ge10^9$, have smooth bounded positive arrival-area derivatives $h_b\to1$, with $h_b'\in L^1$, and exact responses


$$
\mathcal F_b(s)=
 \frac{(s-1)^2+b^2}{(s+1)^2+b^2}\mathcal F_0(s).
\tag{6.30}
$$


The reference response is zero-free in the closed right half-plane, while $\mathcal F_b$ has the two simple zeros $s=1\pm ib$. Proposition 6.8 therefore gives


$$
V_+(h_b)\gt \frac12.
\tag{6.31}
$$


In particular, none of these profiles belongs to the monotone-average-density class. If it did, Proposition 6.1 would give $V_+(h_b)=0$, a contradiction. Thus their nontrivial phase freedom is accompanied by a definite failure of the sufficient physical uniqueness condition, rather than by a hidden violation of positivity or finite mass.

#### Corollary 6.9. Magnitude data cannot certify membership in the uniqueness class

Let $\mathcal C$ be the physical class defined by (6.1) and (6.4). Let $\mathcal B$ be any broader admissible class of smooth nonnegative finite-mass radial lenses with the same observation conventions, containing both $\kappa_0$ and at least one of the constructed $\kappa_b$. Denote the observed magnitude function by


$$
\mathscr M(\kappa):w\longmapsto |F_\kappa(w)|.
$$


There is no binary decision rule


$$
D:\mathscr M(\mathcal B)\longrightarrow\{0,1\}
$$


which correctly decides membership in $\mathcal C$ for every lens in $\mathcal B$, meaning


$$
D(\mathscr M(\kappa))=\mathbf1_{\{\kappa\in\mathcal C\}}
 \quad\text{for every }\kappa\in\mathcal B.
\tag{6.32}
$$


**Proof.** The reference belongs to $\mathcal C$, the constructed profile does not, and their entire real-frequency magnitude functions are identical by (6.30). The same input to $D$ would therefore have to produce both one and zero. $\square$

The same argument applies if the magnitude data are supplemented only by the common total mass $1500\pi$, the common central density $3/4$, and the common one-image axial magnification $16$, because the construction preserves all these quantities. This does not prohibit a rule that sometimes reports “undetermined,” or the use of additional phase, source-position, or independent physical information. It says precisely that an exact match to a monotone subcritical reference spectrum is not itself a sound certificate that the generating lens satisfies that prior. Class-conditional uniqueness and data-based verification of class membership are distinct statements.

### 6.6. Logical scope of the boundary established here

The exact statements proved in this section are: amplitude injectivity when both candidate lenses satisfy the stated mean-density condition; a larger sufficient analytic class with $V_+\lt 1/2$; a necessary strict inequality $V_+\gt 1/2$ for any causal-half-plane zero under the stated regularity; and an explicit equal-magnitude fiber containing lenses on both sides of the physical sufficient condition. Neither mean-density monotonicity nor the numerical variation threshold is claimed to be necessary for all possible uniqueness statements. The theorem uses the full continuum of real frequencies and does not assert numerical stability or recovery from finitely many noisy measurements.

## Module 7. Uniformly close potentials and a moving-frequency phase gap

The explicit family also separates two different stability questions. On every fixed finite frequency interval its complete complex responses approach the reference response. Uniform convergence over all frequencies fails even though the normalized gravitational potentials converge uniformly over the whole lens plane.

### 7.1. A stronger area and potential estimate

**Proposition 7.1.** For every admissible $b$, the profiles constructed in Modules 1–5 satisfy


$$
\sup_{t\ge0}|A_b(t)-A_0(t)|\le\frac{32}{b^2},
 \qquad
 \sup_{r\ge0}|\psi_b(r)-\psi_0(r)|\le\frac{32}{b^2}.
 \tag{7.1}
$$


In addition, $A_b(t)\lt A_0(t)$ for every $t\gt 0$, and $\psi_b(r)\lt \psi_0(r)$ for every $r\gt 0$. The potentials in this statement are normalized at the origin as before. Each individual potential has a logarithmic tail; the bounded quantity in (7.1) is their difference.

**Proof.** Integrating the causal convolution in (2.2), and using the primitive of $K_b$, gives the exact identity


$$
D_b(t)=-\frac4b\int_0^t e^{-v}\sin(bv)H(t-v)\,dv.
 \tag{7.2}
$$


For fixed $t$, put $f_t(v)=e^{-v}H(t-v)$ on $[0,t]$. Equation (1.12) and $H\ge1$ give


$$
f_t'(v)=-e^{-v}\{H(t-v)+H'(t-v)\}\lt 0,
$$


because $H+H'\ge1-48/1000\gt 0$. Integration by parts, with $-\cos(bv)/b$ as a primitive of $\sin(bv)$, therefore yields


$$
\left|\int_0^t f_t(v)\sin(bv)\,dv\right|
 \le\frac{f_t(0)+f_t(t)+\int_0^t|f_t'(v)|\,dv}{b}
 =\frac{2H(t)}b\le\frac8b.
 \tag{7.3}
$$


Equations (7.2)–(7.3) prove the first inequality, including $t=0$. Now fix $r\ge0$, and let $t_b=T_b(r)$ and $t_0=T_0(r)$ be the respective inverse arrival coordinates. Since $A_b(t_b)=A_0(t_0)=r^2/2$,


$$
|A_0(t_b)-A_0(t_0)|=|D_b(t_b)|\le32/b^2.
$$


As $A_0'=H\ge1$, the left side is at least $|t_b-t_0|$. Finally $\psi_b-\psi_0=-(T_b-T_0)$, proving the second inequality. For the strict ordering, use $(1-\cos(bv))/b$ as a primitive of the sine in (7.2). The integral there equals


$$
\frac{f_t(t)(1-\cos(bt))}{b}
 +\frac1b\int_0^t(-f_t'(v))(1-\cos(bv))\,dv\gt 0
 \quad(t\gt 0).
$$


The strict inequality follows from $-f_t'\gt 0$ and the factor $1-\cos(bv)$ being positive on a set of positive measure in every nonempty interval. Hence $D_b(t)\lt 0$, so at fixed $r\gt 0$ one has $T_b(r)\gt T_0(r)$ and $\psi_b(r)\lt \psi_0(r)$. This comparison uses the same physical radius, in contrast with comparisons of $\rho_b(t)$ and $\rho_0(t)$. $\square$

### 7.2. Fixed-band convergence and failure of uniform spectral continuity

**Theorem 7.2.** For every finite $\Omega\ge0$ and every $b\ge10^9$ satisfying $b^2\ge2\Omega^2$,


$$
\sup_{|w|\le\Omega}|F_b(w)-F_0(w)|
 \le\frac{56\Omega}{b^2}.
 \tag{7.4}
$$


Nevertheless,


$$
\sup_{w\in\mathbb R}|F_b(w)-F_0(w)|\ge2
 \quad\text{for every }b\ge10^9.
 \tag{7.5}
$$


Thus the exact diffraction map is not continuous at the reference potential when inputs are measured by the uniform distance between origin-normalized potentials and outputs by the uniform distance over all real frequencies, even within the smooth positive equal-mass class constructed here. This is a statement about the specified mathematical norms; it is not a claim of instability in a fixed detector band.

**Proof.** Write $C=1+b^2-w^2$. Equation (5.8) gives


$$
|B_b(-iw)-1|=\frac{4|w|}{\sqrt{C^2+4w^2}}.
 \tag{7.6}
$$


On the stated band, $C\ge1+b^2/2$, so (7.6) is at most $8\Omega/b^2$. From (5.10), $|F_0(w)|\le7$ everywhere, proving (7.4). At the moving frequency $w_b=\sqrt{1+b^2}$, the exact multiplier equals $-1$. As $|F_0(w_b)|\ge1$,


$$
|F_b(w_b)-F_0(w_b)|=2|F_0(w_b)|\ge2.
$$


This proves (7.5). Letting $b\to\infty$ in (7.1) establishes the asserted failure of continuity. The exceptional frequencies move to infinity, consistently with (7.4). $\square$

### 7.3. A continuous family in one magnitude fibre

For $b_1\ne b_2$ in $[10^9,\infty)$, the two response functions have different zero pairs $1\pm i b_1$ and $1\pm i b_2$ in the right half-plane. Consequently the responses, and hence their physical density profiles, are distinct. Every member has the same real-frequency magnitude as the Plummer reference.

On each compact parameter interval, $K_b(v)$ and all its parameter and time derivatives are smooth. Differentiation under the finite-interval convolution in (2.2) gives joint smoothness of $h_b(t)$ and $A_b(t)$ in $b,t$. The positive lower bound on $h_b$ permits the parameter-dependent inverse-function theorem, including the origin using the extension in Module 1. Therefore $T_b(r)$, $\psi_b(r)$ and $\kappa_b(r)$ vary smoothly with $b$ on compact spatial sets. No convergence of their high derivatives as $b\to\infty$ is asserted.

Continuity also holds in the uniform potential-difference metric. Put $g_b(v)=e^{-v}\sin(bv)/b$. Dominated convergence gives $\|g_b-g_c\|_{L^1}\to0$ as $c\to b\gt 0$. Equation (7.2) and $H\le4$ imply $\sup_t|A_b(t)-A_c(t)|\le16\|g_b-g_c\|_{L^1}$. Since both area derivatives are at least $1/2$, the inverse comparison gives $\sup_r|\psi_b(r)-\psi_c(r)|\le32\|g_b-g_c\|_{L^1}\to0$.

The equal-magnitude preimage is therefore a continuous family of distinct positive equal-mass lenses, not merely an isolated pair. Proposition 7.1 shows that this family accumulates at the reference in the uniform metric on normalized potential differences.

## References and access scope

- **[S1]** T. Suyama and S. J. Kapadia, *Phase-magnitude relation in gravitational lensing: Reformulation and applications of the Kramers-Kronig relation*, Physical Review D **112**, 063529 (2025). DOI: [10.1103/mwy4-wspz](https://doi.org/10.1103/mwy4-wspz). The Introduction and analytic formulas were checked in the [author's complete arXiv version 2506.02430v1](https://arxiv.org/html/2506.02430v1); official publication metadata were checked separately. The final publisher PDF was not obtained.
- **[S2]** S. Jung and C. S. Shin, *Gravitational-Wave Fringes at LIGO: Detecting Compact Dark Matter by Gravitational Lensing*, Physical Review Letters **122**, 041103 (2019). DOI: [10.1103/PhysRevLett.122.041103](https://doi.org/10.1103/PhysRevLett.122.041103). Complete [author version 1712.01396v2](https://arxiv.org/html/1712.01396v2) and official metadata checked; the authors mark this as the published version.
- **[S3]** A. K. Meena, *Which gravitational lensing degeneracies are broken in wave-optics?*, Physical Review D **110**, 103024 (2024). DOI: [10.1103/PhysRevD.110.103024](https://doi.org/10.1103/PhysRevD.110.103024). [Author version arXiv:2409.00145v2](https://arxiv.org/html/2409.00145v2). Complete author version checked, particularly the arrival-area representation and the distinction among lensing degeneracies. No result here is inferred from a merely similar title.
- **[S4]** A. Ulmer and J. Goodman, *Femtolensing: Beyond the Semiclassical Approximation*, Astrophysical Journal **442**, 67 (1995). DOI: [10.1086/175422](https://doi.org/10.1086/175422). Historical attribution and metadata checked; this manuscript derives its required radial formulas directly rather than assuming an inaccessible proof.
- **[S5]** S. Tanaka, G. Prabhu, S. J. Kapadia, and T. Suyama, *Toward model-independent identification of lensed gravitational waves using Kramers-Kronig relation*, Physical Review D **112**, 103508 (2025). DOI: [10.1103/mk9b-pthd](https://doi.org/10.1103/mk9b-pthd). Complete [author version 2504.21320v1](https://arxiv.org/html/2504.21320v1) and official publication metadata checked.
- **[S6]** S. Tanaka and T. Suyama, *A universal connection between lens density profiles and low-frequency wave optics in gravitational-wave lensing*, [arXiv:2609.09704](https://arxiv.org/abs/2609.09704) (2026). The arXiv-indexed full-text record was checked, including Sections 2–3.5, the conclusion, and appendices, for scope and overlapping claims. Some multiline equations were incompletely extracted. The original PDF and latest-version metadata were not verified, so an exhaustive theorem-by-theorem comparison with this source is not asserted.

- **[S7]** S. Savastano, G. Tambalo, H. Villarrubia-Rojo, and M. Zumalacárregui, *Weakly lensed gravitational waves: Probing cosmic structures with wave-optics features*, Physical Review D **108**, 103532 (2023). DOI: [10.1103/PhysRevD.108.103532](https://doi.org/10.1103/PhysRevD.108.103532). Complete [author version 2306.05282v2](https://arxiv.org/html/2306.05282v2), especially Section V.1, and official publication metadata checked. The publication year follows the journal record, not the later date shown by the HTML renderer.

- **[S8]** H. G. Choi, C. Park, and S. Jung, *Small-scale shear: Peeling off diffuse subhalos with gravitational waves*, Physical Review D **104**, 063001 (2021). DOI: [10.1103/PhysRevD.104.063001](https://doi.org/10.1103/PhysRevD.104.063001). Complete [author version 2103.08618v3](https://arxiv.org/html/2103.08618v3), especially Section II.3 and Section VI.3, and official publication metadata checked.
- **[S9]** G. Tambalo, M. Zumalacárregui, L. Dai, and M. H.-Y. Cheung, *Gravitational wave lensing as a probe of halo properties and dark matter*, Physical Review D **108**, 103529 (2023). DOI: [10.1103/PhysRevD.108.103529](https://doi.org/10.1103/PhysRevD.108.103529). Complete [author version 2212.11960v3](https://arxiv.org/html/2212.11960v3), especially Section IV and Appendix E, and official publication metadata checked.

This is a theoretical manuscript, without external peer review or a machine-checked Lean proof. The accompanying numerical diagnostics support reproduction of the displayed construction; the proofs of its continuous-domain claims are the analytic arguments above.
