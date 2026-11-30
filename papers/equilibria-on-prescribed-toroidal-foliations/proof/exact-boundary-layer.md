# Exact equilibria attaining the linear pressure-oscillation scale

This note constructs a family of exact scalar-pressure equilibria in a fixed-thickness neighbourhood of the reference shell in the frozen manuscript *Pressure variation and force error near circular toroidal foliations in three dimensions*. The family is axisymmetric and therefore belongs to the full class in Theorem 1. For deformation size at most $C\delta$, its pressure oscillation is asymptotic to a positive constant times $\delta$ and its magnetic energy converges to a positive constant. This proves optimality of the linear exponent over that class. The construction lets the pressure profile vary with $\delta$.

## Exact Grad–Shafranov equation

Work in the manuscript's dimensionless variables. Let $(R,\phi,z)$ be cylindrical coordinates, $r^2=(R-1)^2+z^2$, and fix
$$
0<a<t_-<t_+<b<1,\qquad A\ne0,\qquad 0<K<I_0.
$$
The auxiliary meridional annulus is $a<r<b$. Write
$$
\Delta^*=\partial_R^2-\frac{1}{R}\partial_R+\partial_z^2,\qquad
L_\delta=\delta^2\Delta^*-(1+A\delta R^2).
$$
The Grad–Shafranov equation for
$$
B=\nabla\psi\times\nabla\phi+I(\psi)\nabla\phi
$$
in the manuscript's sign convention is $\Delta^*\psi+I I'+R^2 P'=0$, where these primes are derivatives in $\psi$. Take
$$
I(\psi)=\sqrt{I_0^2-\psi^2/\delta^2},\qquad
P(\psi)=-A\psi^2/(2\delta).
$$
Then $L_\delta\psi=0$ is exactly Grad–Shafranov wherever $I^2>0$. This is the classical axisymmetric reduction. [Shafranov's original toroidal equilibrium paper](https://www.jetp.ras.ru/cgi-bin/dn/e_010_04_0775.pdf)

## Relative estimate for the growing solution

Use meridional polar coordinates $R=1+r\cos\theta,\ z=r\sin\theta$. Since $|\nabla r|=1$, for any smooth $q$,
$$
L_\delta(e^{(r-b)/\delta}q)
=e^{(r-b)/\delta}\bigl[\delta Tq+\delta^2\Delta^*q\bigr],
\quad
T=2\partial_r+\Delta^*r-AR^2,\quad \Delta^*r=\frac{1}{rR}.
$$
Choose an integer $N\ge4$. Let $a_0,\ldots,a_N$ solve the transport equations
$$
Ta_0=0,\quad a_0(b,\theta)=1,\qquad
Ta_j=-\Delta^*a_{j-1},\quad a_j(b,\theta)=0\quad(1\le j\le N).
$$
These are one-dimensional terminal-value problems in $r$ with smooth periodic dependence on $\theta$. The leading amplitude $a_0$ is strictly positive with a positive lower bound on the closed auxiliary annulus. Set
$$
u_N=e^{(r-b)/\delta}\sum_{j=0}^N\delta^j a_j.
$$
For small $\delta$, $u_N$ is positive and $L_\delta u_N=e^{(r-b)/\delta}\delta^{N+2}\Delta^*a_N$.

Solve the smooth elliptic Dirichlet problem $L_\delta u=0$ with boundary data $u_N$ at both $r=a$ and $r=b$. For each $\delta>0$ sufficiently small, existence follows from the usual Dirichlet theory for a uniformly elliptic scalar operator with strictly negative zeroth-order coefficient. The solution is smooth, and positivity follows from the maximum principle. Constants below are uniform in $\delta$.

For $w=u-u_N$, a positive comparison function is
$$
V=C\delta^{N+1}e^{(r-b)/\delta}a_0(1+b-r).
$$
Indeed $T[a_0(1+b-r)]=-2a_0$. For $C$ large and $\delta$ small this gives $L_\delta V\le-|L_\delta u_N|$. The boundary values of $w$ vanish. Applying the maximum principle to $V\pm w$ yields
$$
|w|\le C'\delta^{N+1}e^{(r-b)/\delta}.
$$

Fix an intermediate closed annulus strictly inside $a<r<b$ whose interior contains the entire target annulus $t_-\le r\le t_+$. For every point $x$ in the intermediate annulus use a meridional ball of radius $\delta$ around $x$, with $\delta$ smaller than the fixed buffer. In $y=(x'-x)/\delta$ the rescaled operator is uniformly elliptic with uniformly bounded smooth coefficients. The bound on $w$, divided by $e^{(r(x)-b)/\delta}$, is $O(\delta^{N+1})$ on the ball. The rescaled right-hand side, divided by the same factor, is $O(\delta^{N+2})$ in any fixed Hölder norm needed for interior estimates. This follows from smoothness of $r,a_N$ away from the excluded axis and $|r(x')-r(x)|\le \delta$ on the ball. Interior estimates on the half ball give
$$
|D^j w(x)|\le C_j\delta^{N+1-j}e^{(r(x)-b)/\delta},
\qquad 0\le j\le4.
$$
Leibniz' rule applied to $e^{(b-r)/\delta}w$ gives the same relative bound $\delta^{N+1-j}$ after removing the exponential. Consequently
$$
a_\delta=e^{(b-r)/\delta}u=a_0+O_{C^4}(\delta)
$$
on that fixed intermediate annulus. The estimate uses a finite transport expansion and an exact elliptic solution.

## Regular foliation and energy

Define $\psi=\delta K e^{(b-t_+)/\delta}u$ and label its leaves by
$$
t=t_++\delta\log\!\frac{\psi}{\delta K}=r+\delta\log a_\delta.
$$
Because $a_0$ has a positive lower bound, $t-r=O_{C^4}(\delta)$ on the intermediate annulus. In particular $\partial_r t=1+O(\delta)$ uniformly. The buffer allows every $t\in[t_-,t_+]$ to be represented by a unique smooth radius $r_\delta(t,\theta)$ for each $\theta$. The inverse function theorem and differentiation of the implicit equation give $r_\delta(t,\theta)-t=O_{C^4}(\delta)$ up to both target boundaries. Parametrizing these surfaces with $s=t^2$, the embedding differs from the manuscript's $X_0$ by $O_{C^4}(\delta)$, since $t_->0$. The entire closed shell is embedded and regularly foliated.

On the closed physical shell,
$$
\psi/\delta=K e^{(t-t_+)/\delta}\le K,\qquad I^2\ge I_0^2-K^2>0.
$$
For each fixed $\delta$ this strict inequality also holds in a neighbourhood of both physical boundaries. The magnetic field is smooth, solenoidal and tangent to the leaves. Force balance holds exactly. Since $B$ never vanishes, the exact force equation also gives current tangency. The leafwise pressure profile and oscillation are
$$
P(t)=-\frac{AK^2\delta}{2} e^{2(t-t_+)/\delta},\quad
\operatorname{osc}P=\frac{|A|K^2\delta}{2}
       \bigl(1-e^{-2(t_+-t_-)/\delta}\bigr).
$$
The sign of $A$ selects either direction of pressure variation.

The poloidal field is uniformly bounded since $\nabla\psi=(\psi/\delta)\nabla t$. The toroidal field is bounded above and below by positive constants. Away from the outer boundary, the pullbacks converge pointwise to $I_0\nabla\phi$. The volume forms converge uniformly under the close embeddings, and dominated convergence gives
$$
\mathcal E_\delta=\int_{\Omega_\delta}|B|^2\,dx\ \longrightarrow\
4\pi^2 I_0^2\bigl(\sqrt{1-t_-^2}-\sqrt{1-t_+^2}\bigr)>0.
$$
The limit follows by integrating $I_0^2/R^2$ against $rR\,dr\,d\theta\,d\phi$. Thus $\operatorname{osc}P/\mathcal E_\delta$ is of order $\delta$. Theorem 1 implies a lower bound of order $\delta$ on the actual $C^3$ comparison distance for these embeddings, which already have an upper bound of that order. A bound with $\varepsilon^{1+\gamma}$ for any $\gamma>0$ would fail. Rescaling $B$ by $(\operatorname{osc}P)^{-1/2}$ and $P$ by $(\operatorname{osc}P)^{-1}$ gives unit pressure oscillation and energy of order $\varepsilon^{-1}$.

The sequence exploits the absence of a current bound. On the outer leaf,
$$
|\nabla I|=\frac{K^2|\nabla t|}{\delta\sqrt{I_0^2-K^2}},
$$
and the toroidal-field contribution $\nabla I\times\nabla\phi$ to the poloidal current has magnitude of order $1/\delta$. The azimuthal current from the poloidal field cannot cancel it.

This is a sharpness result for the unrestricted profiles and geometry class in Theorem 1. The normalized pressure profiles concentrate at the boundary, so the construction gives no saturation example for a fixed smooth pressure profile. It also leaves separate the rate in the finite-perturbation minimax estimate and the same sharpness question with genuinely nonaxisymmetric exact equilibria required.
