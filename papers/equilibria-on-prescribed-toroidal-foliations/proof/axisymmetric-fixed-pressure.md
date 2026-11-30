# Fixed pressure on nearly circular axisymmetric toroidal shells

## Result

Use the dimensionless variables of the reference manuscript. Fix $0<t_-<t_+<1$, let $I=[t_-^2,t_+^2]$, and prescribe $P\in C^\infty(I)$ with $m=\min_I|P'|>0$. The derivative here is with respect to $s$. The reference torus has meridional coordinates $R=1+\sqrt{s}\cos\theta,\ z=\sqrt{s}\sin\theta$. Let every physical leaf be a surface of revolution about the reference axis. Suppose the embedding of the **entire** closed shell satisfies $\|X-X_0\|_{C^3}\le\varepsilon$. Allow arbitrary smooth solenoidal magnetic fields tangent to the leaves that satisfy $(\operatorname{curl}B)\times B=\nabla P(s)$.

For each fixed subinterval $J\subset I$ of positive length, write $\mathcal E(J)=\int_{\{s\in J\}}|B|^2\,dx$. There are positive constants such that, for all sufficiently small $\varepsilon>0$,
$$
 c_1\exp(c_2/\varepsilon)
 \ \le\ \inf_{X,B}\mathcal E(J)\
 \le\ C_1\exp(C_2/\varepsilon).
 \tag{1}
$$
The infimum uses the prescribed $P$ and all the axisymmetric foliations above. The lower bound holds on every individual subinterval without a boundary condition on the field. The same family of exact solutions gives the upper bound for every $J$, including $I$. Thus $\log\inf\mathcal E(J)$ has order $\varepsilon^{-1}$. The constants in the two exponentials need not coincide. A fixed physical choice of field and length units multiplies the energy by a constant.

The lower bound covers fields with no symmetry assumption on $B$. Rotational symmetry of the foliations forces it in this setting. The upper example is axisymmetric, so it also gives an upper bound for the larger class with unrestricted embeddings.

## A constraint that forces exponential growth

In meridional polar coordinates $r^2=(R-1)^2+z^2$, the physical graphs take the form
$$
 r=r_\varepsilon(s,\theta)=\sqrt{s}+O_{C^3}(\varepsilon).
 \tag{2}
$$
Indeed, composing the close embedding with the two physical angular coordinates gives an angular diffeomorphism close to the identity on each torus. Inverting it gives a radial graph with the stated control, and rotation invariance removes its $\phi$ dependence. Since $r_\varepsilon$ increases strictly with $s$, the inverse physical label $s(R,z)$ has derivatives through order two within $O(\varepsilon)$ of those of $r^2$ at corresponding points. All geometric constants below are uniform up to the two boundaries.

The pressure gradient is nonzero everywhere. The force equation and magnetic tangency therefore give current tangency. On each torus the one-form $\omega=B^\flat|_{\Sigma_s}$ is closed by current tangency and its dual vector has zero divergence for the density $dA/|\nabla s|$ by three-dimensional solenoidality. Rotation about the axis preserves the metric and this density and acts trivially on the torus periods by isotopy. The difference of the rotated one-form and $\omega$ is consequently $du$ with zero weighted divergence of its dual. Testing against $u$ gives $\int_{\Sigma_s}|\nabla_\Sigma u|^2\,dA/|\nabla s|=0$. Thus $B$ is axisymmetric.

There are smooth real flux functions $H(s),F(s)$ with
$$
 B=H(s)\,\nabla s\times\nabla\phi+F(s)\,\nabla\phi,\qquad
 \nabla\phi=e_\phi/R.
$$
Tangency first gives a meridional multiple of the nonvanishing vector $\nabla s\times\nabla\phi$. Solenoidality makes its coefficient $H$ constant on each meridional loop. The meridional current of the toroidal component is $\nabla(R B_\phi)\times\nabla\phi$, so current tangency gives the same statement for $F=R B_\phi$. Define $U=H^2,\ V=F^2$, and let $\Delta^*=\partial_R^2-R^{-1}\partial_R+\partial_z^2$. Taking a primitive $\psi'(s)=H(s)$ and computing the current gives the pointwise normal equation
$$
 \tfrac12|\nabla s|^2 U'+(\Delta^*s)U+\tfrac12 V'+R^2P'=0 .
 \tag{3}
$$
This computation involves no division by a field coefficient. In fact the magnetic force is $-[(\Delta^*\psi)\nabla\psi+F\nabla F]/R^2$.

Fix any leaf and use the three graph points with $\theta=\pi,\pi/2,0$. At the reference embedding their radii are $1-t,1,1+t$, with $t=\sqrt{s}$, and
$$
 |\nabla s|^2=4s,\qquad \Delta^*s=2+2/R.
$$
Subtract the middle sample of (3) from the other two. For the two unknowns $(U,P')$, the reference matrix with columns $\Delta^*s$ differences and $R^2$ differences has determinant
$$
 \det\begin{pmatrix}
 2t/(1-t)& t(t-2)\\
 -2t/(1+t)&t(2+t)
 \end{pmatrix}=\frac{12t^3}{1-t^2}.
$$
On $t_-\le t\le t_+$ the perturbed matrix thus has a uniformly bounded inverse. Each difference of $|\nabla s|^2$ is $O(\varepsilon)$ by (2), and $V'$ cancels exactly. Consequently
$$
 \varepsilon |U'(s)|\ \ge\ k\bigl(U(s)+|P'(s)|\bigr)
 \quad(s\in I)
 \tag{4}
$$
for a geometric $k>0$. In particular $U'$ never vanishes and has one sign throughout the entire shell, including when the pressure increases outward.

For $J=[s_1,s_2]$ let $L=s_2-s_1$. Traverse $J$ in the direction of increasing $U$, writing $x$ for the distance in the $s$ coordinate from the starting end. Equation (4) and $U\ge0$ give $U(x)\ge m[\exp(kx/\varepsilon)-1]$. The meridional contribution to the magnetic energy, the volume Jacobian and the bounds on $R$ give $\mathcal E(J)\ge c\int_J U\,ds$. In particular
$$
 \mathcal E(J)\ \ge\ \frac{cmL}{2}\,[\exp(kL/(2\varepsilon))-1].
 \tag{5}
$$
This proves the lower side of (1). Several localized changes separated by intervals of small $U'$, or oscillating $H,F$ of arbitrarily high frequency, still have to satisfy the same pointwise scalar inequality. A large constant in $F^2$ drops out of (3).

## An exact sequence for every prescribed profile

Choose $0<a<t_-<t_+<b<1$ and work first in the fixed meridional auxiliary annulus $a<r<b$. Extend $p(t)=P(t^2)$ from the physical interval to a smooth function on $\mathbb R$ with bounded derivatives. A dot denotes its $t$ derivative. We seek a positive function $q$ and set
$$
 \psi=\delta q,\qquad t=a+\delta\log q,\qquad
 P_{\rm phys}(\psi)=p(t).
 \tag{6}
$$
Choose the toroidal flux function to satisfy $F F_\psi=-\psi/\delta^2$ on the physical range of $\psi$. The Grad–Shafranov equation $\Delta^*\psi+F F_\psi+R^2(P_{\rm phys})_\psi=0$ is then exactly
$$
 L_\delta q+
 \delta R^2\,\frac{\dot p(a+\delta\log q)}q=0,\qquad
 L_\delta=\delta^2\Delta^*-1.
 \tag{7}
$$
We use a large positive growing solution of the homogeneous equation to keep the coefficient in (7) regular.

### Positive homogeneous solution

There is an exact $L_\delta q_0=0$ satisfying, for all sufficiently small $\delta>0$,
$$
 q_0=e^{(r-a)/\delta}A_\delta,\qquad
 0<c\le A_\delta\le C
$$
on the entire auxiliary annulus, with $A_\delta=A_0+O_{C^4}(\delta)$ on any fixed compact interior subannulus. Here $A_0$ is smooth and positive. We give the estimates to specify how derivatives are controlled.

Conjugating by $E=e^{(r-a)/\delta}$ gives
$$
 L_\delta(Ev)=E[\delta T v+\delta^2\Delta^*v],\qquad
 T=2\partial_r+\Delta^*r,\qquad \Delta^*r=1/(rR).
$$
Fix $N=4$. Solve $T A_0=0,\ A_0(b,\theta)=1$ and $T A_j=-\Delta^*A_{j-1},\ A_j(b,\theta)=0$ for $1\le j\le N$. These smooth radial transport solutions exist on the closed annulus, and $A_0$ has positive minimum. Put $q_N=E\sum_{j=0}^N\delta^j A_j$ and solve $L_\delta q_0=0$ with the values of $q_N$ on both boundary circles. The operator is elliptic with strictly negative zeroth-order coefficient. The residual $L_\delta q_N=E\delta^{N+2}\Delta^*A_N$ is controlled by the positive barrier $W=C\delta^{N+1}E A_0(1+b-r)$, because $T[A_0(1+b-r)]=-2A_0$. For a fixed sufficiently large $C$, the maximum principle applied to $W\pm(q_0-q_N)$ gives $|q_0-q_N|\le C'\delta^{N+1}E$. This proves the two-sided bounds for $A_\delta$.

On a ball of radius $\delta$ at an interior point, divide $q_0-q_N$ and its equation by the value of $E$ at the centre and rescale the coordinates by $\delta$. The scaled operator is uniformly elliptic with smooth uniformly bounded coefficients, $E$ varies by a bounded factor, and the scaled right-hand side is $O(\delta^{N+2})$ in each fixed Hölder norm needed. Interior estimates give $|D^j(q_0-q_N)|\le C_j\delta^{N+1-j}E$, $0\le j\le4$, on fixed interior subannuli. Differentiating $E^{-1}(q_0-q_N)$ through order four yields the stated estimate on $A_\delta$.

### Exact semilinear solution and its label

Impose the same Dirichlet boundary data as $q_0$ in (7) and write $q=q_0+w$. The inverse of $L_\delta$ with zero boundary data has sup-norm operator bound one by the maximum principle. For $\|w\|_\infty\le M\delta$, positivity of $q_0$ gives $q_0+w\ge c/2$ once $\delta$ is sufficiently small. The function $R^2\dot p(a+\delta\log u)/u$ and its $u$ derivative are uniformly bounded on $u\ge c/2$. Hence
$$
 w\ \longmapsto\
 L_\delta^{-1}\!\left[-\delta R^2
 \frac{\dot p(a+\delta\log(q_0+w))}{q_0+w}\right]
$$
maps this closed ball in $C^0$ to itself for a fixed sufficiently large $M$, and its Lipschitz constant is $O(\delta)$. The contraction gives a positive exact solution with $\|w\|_\infty\le M\delta$. Elliptic regularity gives smoothness for each $\delta>0$.

For clarity, fix a compact interior subannulus $K$ whose interior contains $t_-\le r\le t_+$, and put $d=\min_K(r-a)>0$. For $x\in K$ write $Q_0=q_0(x)\ge c e^{d/\delta}$. On balls of radius $2\delta$ around $x$, set $y=(x'-x)/\delta,\ b_0(y)=q_0(x')/Q_0,\ v(y)=w(x')/Q_0$. On the unit ball $b_0$ and its reciprocal have uniformly bounded derivatives through any fixed order by the homogeneous equation, interior estimates and the two-sided exponential bounds. The scaled equation for $v$ has right-hand side
$$
 -\frac{\delta R(x')^2}{Q_0^2}\,
 \frac{\dot p\bigl(a+\delta\log Q_0+\delta\log(b_0+v)\bigr)}{b_0+v}.
$$
Here $b_0+v$ has a uniform positive lower bound and $\|v\|_\infty\le M\delta/Q_0$. Interior $W^{2,p_*}$ estimates with $p_*>2$ first give a $C^{1,\alpha}$ bound $C\delta/Q_0$ on a smaller ball. The right-hand side then has $C^{1,\alpha}$ norm at most $C\delta/Q_0^2$. Interior Schauder estimates give a $C^3$ bound $C\delta/Q_0$ on a further smaller ball. Applying this at its centre to $v/b_0$ gives
$$
 |D^j(w/q_0)(x)|\le C_j\delta^{1-j}e^{-d/\delta}
 \qquad(0\le j\le3).
$$
It follows that $t=r+\delta\log A_\delta+\delta\log(1+w/q_0)=r+O_{C^3(K)}(\delta)$.

Thus $\partial_r t>0$ throughout a fixed neighbourhood of the target shell. The buffer and the inverse function theorem give smooth closed leaves $r=r_\delta(t,\theta)=t+O_{C^3}(\delta)$ for the whole prescribed interval, including both ends. Revolving about the axis and parametrizing by $s=t^2$ gives $\|X_\delta-X_0\|_{C^3}\le C_g\delta$.

### Field and energy

On the physical shell define
$$
 q_+=e^{(t_+-a)/\delta},\qquad
 F(\psi)=\sqrt{4q_+^2-\psi^2/\delta^2},\qquad
 B=\nabla\psi\times\nabla\phi+F(\psi)\nabla\phi.
$$
Since $q\le q_+$ on the shell, $F^2\ge3q_+^2$, with positivity also in an open neighbourhood for each $\delta$. The auxiliary annulus was used to solve (7), which does not require a real $F$ there. Equation (7) proves exact force balance on the physical shell, and (6) gives precisely $P(s)$ on every physical leaf. In particular this construction handles both signs of $P'$ without changing $P$ with $\delta$.

Since $\nabla\psi=q\nabla t$, the toroidal lower bound and the uniform volume, $R$, and $\nabla t$ bounds give
$$
 c\,e^{2(t_+-a)/\delta}\le\mathcal E(I)
 \le C\,e^{2(t_+-a)/\delta}.
$$
Taking $\delta=\varepsilon/C_g$, with $C_g$ enlarged if necessary, yields the upper side of (1). Applying (5) to the actual comparison distance of this sequence also gives $\|X_\delta-X_0\|_{C^3}\ge c_g\delta$ for small $\delta$. The estimate concerns the energy exponent order. It leaves the optimal constant multiplying $1/\varepsilon$ in the logarithm open.

## Sources

The positive transport and barrier construction specializes the growing linear solution to zero pressure forcing. The nonlinear correction in (7) enforces the prescribed pressure throughout the shell. [Weighted harmonic representation](near-circular-pressure-and-force.md) · [Exact equilibria with a concentrating pressure profile](exact-boundary-layer.md)
