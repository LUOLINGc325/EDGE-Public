# How much forward current can an equilibrium superconducting diode retain?

目标读者：凝聚态物理、超导电路与统计物理研究者。

## 摘要

An equilibrium diode can have a high current ratio and a vanishingly small forward current. We find sharp resource limits in three settings. For a lower envelope of freely offset quadratic wells on the full negative domain we solve the joint finite branch and stiffness problem, including repeated appearances. A last-contact construction extends to uncertainty in each curvature. For a phase-biased Josephson graph we determine the zero-temperature frontier for any specified list of disjoint cut energies, allowing arbitrary auxiliary circuitry. For classical phase variables at fixed positive temperature the forward current at integer ratio at least $m$ is asymptotic, at its optimum, to $m^3/\beta$ times a single Fourier coefficient of the normalized equilibrium partition function of the limiting series elements. Each cut contributes a factorial suppression and a finite quadratic winding stiffness gives a Gaussian one. In a pure winding mixture of fixed common stiffness precisely $m+1$ distinct winding offsets are necessary and sufficient at large $m$, compared with $m^2$ at zero temperature. We give the leading coefficient also between integer thresholds. All results concern complete-domain equilibrium response.

## 精确命题

Write $A,B$ for the larger and smaller opposite extrema of the free-energy derivative in magnitude, with $A\ge B\gt 0$, and $\eta=(A-B)/(A+B)$. What is the largest $A/B$ with at most $N$ positive-curvature quadratic wells of arbitrary depths and locations, at fixed finite stiffness contrast $\kappa$, on the full negative domain? How does the answer change when each local curvature varies within a prescribed interval? For a periodic terminal response, how large can $A$ be at a required $A/B$ with given bare Josephson cut energies or a quadratic winding stiffness bound? We specify separate variational classes. The periodic problem uses a full turn and no selectable subset of phase.

## 正文

### Why the resource and the ensemble matter

The difference of two unequal-curvature wells can change sign twice. Counting visible segments as separate states can then overprice asymmetry. At nonzero temperature there is a different trap. The current is a logarithmic derivative, so a rapidly decreasing spectrum of Boltzmann weights does not by itself give the same cutoff for current.

Hosur [1] relates the equilibrium obstruction to a perfect diode to equal endpoint energies and discusses two competing branches and finite harmonic content. A finite Fourier cutoff controls an observable. A microscopic bound on a junction energy constrains the Hamiltonian before relaxation. Seoane Souto, Leijnse and Schrade [2] used interference of nonsinusoidal junctions to raise efficiency. Haenel and Can [3] constructed a triangular Fourier taper in an array with a chosen winding prescription. Bozkurt and collaborators [4] synthesized phase energies with positive two-junction arms. We use that architecture and the classical Fejér profile as ingredients. For a degree-$n$ current the classical Fejér inequality applied to $1+j/B$ already gives $A/B\le n$ [8]. We also use the classical scalar factorization [9] and positive Toeplitz moment theorem [10]. We hold fixed disjoint resources **inside** a graph while varying the rest, and at positive temperature include every internal equilibrium phase.

Thermal weighting of fluxoid sectors, the Bessel spectrum of a chain and fluctuation-induced attenuation of harmonics are established effects [5–7]. Our question concerns the optimized current remaining after those costs, even with arbitrary phase shifts and positive mixtures. We control a nonnegative combination of the partition function and its derivative, then invert the transfer within the positive moment cone. In the pure common-stiffness winding class, the hypothesis that $m$ offsets suffice for arbitrarily large integer targets $m$ forces the wrong phase at the next harmonic, even though its size is exponentially small.

Specific predecessors deserve separate credit. For parallel arrays [11] uses roots-of-unity quadrature and positive inverse design, [12] treats the envelope of current-biased stable states, and [13] gives the sharp highest-harmonic amplitude relation. In [14], Parts III, IV and VIII give spectral isolation, the two-endpoint optimization and a finite positive construction with an extra harmonic for strict slack under external filtering. In particular the function $p(u)$ below is already the limit of $m$ times the top-coefficient minimum in [14, Part IV] at target $m-1+u$. We rederive that step for clarity. Neither the Gaussian Fourier transform nor the polynomial extremum nor the use of a singular Toeplitz matrix is a new ingredient. The question here involves internal equilibrium integration followed by a logarithmic derivative. We obtain a necessary and sufficient response test for arbitrary graphs with specified cuts, the physical optimum at those resources, and an obstruction in the phase of the first omitted moment that settles the least number of common-stiffness shifts.

The two well problems are addressed first. The graph and temperature sections give independent realizations of the resource question. At zero temperature the graph proof constructs a lower envelope of translates of a series energy. At positive temperature Gaussian winding kernels are sums over translates of quadratic energies. These are different ensembles. We make no identification of a thermally mixed branch with a disconnected interval of a zero-temperature minimum.

### Exact stiffness and branch frontier for freely offset quadratic wells

#### The observable and the answer

Consider up to $N$ wells

$$
 f_i(q)=k_i(q-m_i)^2/2-E_i,\qquad k_i,E_i\gt 0,\qquad
 \max_i k_i/\min_i k_i\le\kappa,\qquad \kappa\ge1 .
$$

Let $F=\min_i f_i$. On the **entire** set $F\lt 0$ let $A,B$ be the essential suprema of $F',-F'$, respectively. Both are positive by the outer zeroes. One-sided limits from open active pieces count. Isolated ties do not. Reflect the coordinate if necessary so that $A\ge B$. No order, shared intercept, connectedness or single appearance is assumed.

**Theorem.** For $1\le k\le\kappa$ define

$$
 C_1(k)=1,\qquad
 C_n(k)=\max_{1\le j\le k} T_{k/j}(C_{n-1}(j)),\qquad
 T_r(c)=
 \begin{cases}
 \sqrt{1+rc^2}, & 1\le r\le1+2/c,\\
 2r(c+1)/(r+1)-1, & r\ge1+2/c .
 \end{cases}                                                    \tag{1}
$$

The maximum of $A/B$ is $C_N(\kappa)$, and the maximum of $(A-B)/(A+B)$ is $(C_N(\kappa)-1)/(C_N(\kappa)+1)$. Every finite pair admits a maximizer with $N$ genuine active pieces, each well used once in nondecreasing stiffness order. The optimization in (1) also admits a list of at most linearly many scalar candidates below.

We recall the append construction for the lower bound and claim no novelty for that direction. The issue is whether hidden crossings, recurrences or arbitrary offsets can do better. The proof controls the *height at a given distance from a zero*, which retains the joint constraints lost when only a current bound is passed to a smaller family.

#### A family of height majorants

For $t\ge0$ put

$$
 L(c,k,t)=\max_{0\le z\le t}(cz-kz^2/2).
$$

This is a rising parabola until $t=c/k$ and a constant thereafter. For the moment define $W_0=0$ and successively, for $1\le k\le\kappa$,

$$
 k=\frac{2(W_{n-1}(x)+x)}{x^2},\qquad x=x_n(k)\gt 0,\qquad
 c_n(k)=kx_n(k)-1,\qquad
 W_n(t)=\max_{1\le k\le\kappa} L(c_n(k),k,t).                 \tag{2}
$$

Here are elementary induction details for (2). Each $W$ is continuous, bounded and nondecreasing with $W(0)=0$, $W(t)/t$ nonincreasing for $t\gt 0$, and $W(t)+\kappa t^2/2$ convex. These facts hold for $W_0$. Given them for $W_{n-1}$, the right side of the root equation is continuous and strictly decreasing from infinity to zero, since it is $2(1+W_{n-1}(x)/x)/x$. Its inverse $x_n(k)$ is continuous and decreasing. Then

$$
 c_n(k)=1+2W_{n-1}(x_n(k))/x_n(k)\ge1,\qquad
 c_n(k)^2/k=2W_{n-1}(x_n(k))+1/k.                           \tag{3}
$$

Thus $c_n$ is continuous and nondecreasing, while $c_n(k)^2/k$ is decreasing. The claimed properties of $W_n$ follow by compact maximization since each $L$ has them, including convexity after adding $\kappa t^2/2$ (the first derivatives match at the join). Increasing $W_{n-1}$ can only increase each $x_n(k)$, hence $c_n(k)$ and $W_n$; starting at $W_1\ge W_0$ gives $W_n\ge W_{n-1}$ at every step. Also

$$
 x_n(1)=1+\sqrt n,\quad c_n(1)=\sqrt n,\quad
 W_n(t)\le n/2,\quad W_n(t)=n/2\text{ for }t\ge\sqrt n.       \tag{4}
$$

Indeed the proposed root at $k=1$ lies on the preceding plateau of height $(n-1)/2$, starting with $W_0=0$. The maximal peak height occurs at $k=1$ by (3), proving (4).

#### Why the majorant covers every switch pattern

Suppose $H$ is the maximum of zero and at most $n$ downward quadratics of curvatures $k\in[1,\kappa]$, $H(t)=0$ for $t\le0$, and $H'\ge-1$ almost everywhere. We claim $H(s)\le W_n(s)$ for all $s\ge0$. The case $n=0$ is immediate. For the induction it suffices, by continuity and the finite number of pieces after merging duplicates, to consider $s\gt 0$ inside an open positive piece with active quadratic $v$ of curvature $k$.

Let $x\gt s$ be the right endpoint of the **last** positive open piece on which $v$ is active. Keep zero and all other quadratics active on positive open pieces after $x$, calling their maximum $V$. Then $V=H$ on $[x,\infty)$ by continuity, even if some later components are disconnected. Every retained quadratic has derivative at least $-1$ at a later active point and hence everywhere to its left. Thus $V'\ge-1$ also before $x$ and $V=0$ on the negative half-line. This works if no other piece follows, with $V=0$. Therefore $v(x)=H(x)=V(x)\le W_{n-1}(x)=y$. Since $v(0)\le0$ and $v'(x)\ge-1$ by the last inward limit, interpolation and backward Taylor expansion give

$$
 v(s)\le\min\left\{
      \frac{s}{x}y+\frac{k}{2}s(x-s),\quad
      y+(x-s)-\frac{k}{2}(x-s)^2
      \right\}.                                             \tag{5}
$$

The first bound increases with $k$ and the second decreases. They agree at $k_* = 2(y+x)/x^2$.

* If $1\le k_*\le\kappa$, the minimum is bounded above by the common value at $k_*$, namely $c_n(k_*)s-k_*s^2/2\le W_n(s)$.
* If $k_*\gt \kappa$, then $x\lt x_n(\kappa)$. The first bound at $\kappa$ equals $s[W_{n-1}(x)/x+\kappa x/2]-\kappa s^2/2$. The bracket is a secant slope from zero of a convex function and cannot decrease if $x$ is increased to $x_n(\kappa)$. At that point the bound is $c_n(\kappa)s-\kappa s^2/2\le W_n(s)$.
* If $k_*\lt 1$, then $x\gt 1+\sqrt n$. By (4) the second bound is at most $n/2-(x-s-1)^2/2$. For $s\ge\sqrt n$ this suffices. For $s\lt \sqrt n$ it is at most $n/2-(\sqrt n-s)^2/2=L(\sqrt n,1,s)$.

This proves the claim without counting separate appearances of a well as additional wells.

To apply it choose $q_*$ where the inward derivative $F'(q_*^-)=A$ comes from an actual negative-energy piece. Such an endpoint exists since each open piece has increasing slope. Write $b=\min_i k_i$ and translate and rescale via

$$
 v_i(t)=\frac b{B^2}\bigl[F(q_*)-f_i(q_*-(B/b)t)\bigr].
$$

Take their maximum with zero, discarding any quadratic with no positive values at $t\gt 0$. Every $v_i(0)\le0$, hence each retained positive interval lies on the right. On the right where the resulting maximum $H$ is positive, the original energy is strictly below $F(q_*)\le0$, so $H'\ge-1$ almost everywhere. Elsewhere the bound is automatic. Also $H'(0^+)=A/B$. The preceding claim and $L(c,k,t)\le ct$ give $A/B\le c_N(\kappa)$.

#### Reduction to the sharp one-step law

For $n\ge2$ fix $k$, set $x=x_n(k)$ and choose a maximizing $j$ for $W_{n-1}(x)$. It suffices to consider $j\le k$. Indeed $x_n(k)\ge x_{n-1}(k)\gt c_{n-1}(k)/k$, so the preceding $k$-profile has reached its plateau. By (3) higher stiffness profiles have smaller peak height. For each $j\le k$, replace $W_{n-1}$ in (2) by $L(c,j,\cdot)$, with $c=c_{n-1}(j)$. The new positive root is at most $x$, with equality for a maximizing $j$. With $r=k/j$, the root lies on or beyond $c/j$ precisely when

$$
 \frac{2[L(c,j,c/j)+c/j]}{(c/j)^2}=j(1+2/c)\ge k.
$$

On the plateau $kx-1$ for that profile's root equals $\sqrt{1+rc^2}$, while on the rising part the root is $2(c+1)/(k+j)$. These are exactly (1), and $c_1=1$. This proves $c_n=C_n$.

Unrolling (1) permits exactly the products of $N-1$ ratios at most $\kappa$, with starting stiffness $\kappa$ divided by the product. Since $T_r(c)$ increases strictly with $r$, an optimal list spends the full product for $N\ge2$. For clarity the attaining construction is recalled here. Starting with curvature one and boundary currents $-1,1$, append according to the maximizing ratios in (1), equivalently any optimizing list $r_i\ge1$ with product $\kappa$ for $N\ge2$. Suppose the last active well of curvature $j$ runs from slope $-1$ to its right zero at slope $c$, and no earlier negative interval extends further right. Switch at its slope

$$
 u=\max\{0,((r-1)c-2)/(r+1)\}\lt c .
$$

In a coordinate $z$ from that switch, add the well of curvature $rj$ with the same negative value there and slope $-1$. Its difference from the old last well is $j(r-1)z^2/2-(u+1)z$. This is positive on the left. On the right the difference is negative through the old right zero at $z=(c-u)/j$, except for possible equality at that zero, because $(r-1)(c-u)\le2(u+1)$. Thus the new well takes over, reaches its own right zero at or after the old one, and meets no other negative competitors beyond the latter. Its terminal slope is $\sqrt{1+r(c^2-u^2)}=T_r(c)\gt c$; the reverse bound remains one. The switch leaves a positive-length piece of the old last well, preserving every earlier piece. This proves attainment on the complete domain.

#### Finite candidate evaluation

For $N=1$ or $\kappa=1$ the answer is respectively $1$ or $\sqrt N$. Otherwise the optimization over $N-1$ ratios of product $\kappa$ is compact. The following list suffices, ignoring entries that violate their displayed conditions. A block of $m-1$ initial unit ratios gives current $\sqrt m$. A high step means $r\ge1+2/c$ at input $c$.

1. After $m-1$ unit ratios, take $N-m$ equal high steps with $r=\kappa^{1/(N-m)}$, for $1\le m\lt N$ and $r\ge1+2/\sqrt m$. This gives $(1+\sqrt m)[2r/(1+r)]^{N-m}-1$.
2. After $N-2$ unit ratios take one last low step $\kappa\le1+2/\sqrt{N-1}$. This gives $\sqrt{1+(N-1)\kappa}$.
3. After $m-1$ unit ratios, $1\le m\le N-2$, take one strictly low nonunit ratio $p=(D^2-1)/m$ followed by $h=N-m-1$ equal high steps of ratio $r=(D+1)/(D-1)$. Use all roots

$$
 \kappa=\frac{D^2-1}{m}\left(\frac{D+1}{D-1}\right)^h,
 \qquad \sqrt{m+1}\lt D\lt \sqrt m+1.
$$

The value is $(D+1)[2r/(1+r)]^h-1$. The logarithmic derivative of the right side of the root equation is $2(D-h)/(D^2-1)$, giving at most two roots per $m$.

Take the largest listed value. To verify completeness, $T_r(c)$ is continuously differentiable across its join (the two partial derivatives there are $c^2/[2(c+1)]$ in $r$ and $(c+2)/(c+1)$ in $c$) and strictly increasing in $c$. For fixed input $c$ put $D=T_p(c)$. Always

$$
 \frac{d\log D^2}{d\log p}\lt 1:
$$

on the low branch this equals $1-D^{-2}$; on the high branch it equals $2(D+1)/[D(p+1)]\lt 1$, using $p\ge1+2/c$ and $D\ge c+1$. If $p\gt 1$ is followed by a low step $r$ (including the join), decreasing $\log p$ and increasing $\log r$ equally strictly increases the next squared output $1+rD^2$ to first order, contradicting maximality. Thus all steps following the first nonunit ratio are strictly high. For consecutive high steps, $\log(c+1)$ gains $\log(2r/(1+r))$ per step, with marginal $1/(1+r)$ in $\log r$. Equality of adjacent marginals under a product-preserving variation forces equal ratios, valid even at the join by differentiability. This gives case 1 if the first nonunit step is high. If strictly low, either it is last or, with $D=\sqrt{1+mp}$, its marginal in $\log(D+1)$ is $(D-1)/(2D)$. Equating this to $1/(1+r)$ gives case 3. Every listed choice is feasible, since the high threshold decreases along a growing current sequence.

The exact frontier is for a global representation by fixed quadratic wells. It does not equate the number of such wells with a count of bands, microscopic states, or dynamical switching channels.

#### The stiffness needed to exploit exponentially many current ratios

For $N\ge2$ put $r_0=\kappa^{1/(N-1)}$. At $r_0\ge3+2\sqrt2$,

$$
 \frac{1+C_N(\kappa)}{2^N}=(1+1/r_0)^{1-N}. \tag{6}
$$

Indeed, for a maximizing list with an initial block of $m-1\ge1$ unit ratios followed by high steps of common ratio $r$, transfer an infinitesimal log budget from the first high step to the last unit step. The derivative of $\log(C_N+1)$ in this direction cannot be positive. Thus $(\sqrt m-1)/(2\sqrt m)\le1/(1+r)$, giving $r\le3+2\sqrt2$. If the first nonunit step is strictly low, its ratio is at most three, and any following high step has $r=(D+1)/(D-1)\le3+2\sqrt2$ by the stationary condition. Above this threshold for $r_0$ only the all-high equal list survives. Continuity includes equality. Consequently if $(N-1)/r_0\to\lambda\in[0,\infty]$ as $N\to\infty$, the left side tends to $e^{-\lambda}$, also for infinite $\lambda$ by bounding the ratio above with the formula at $\max(r_0,3+2\sqrt2)$. Retaining a fixed nonzero fraction of the ideal exponential gain requires a contrast growing at least as $(cN)^{N-1}$ for some $c\gt 0$.

### An exact frontier under within-well stiffness uncertainty

#### Model and result

Let $N\ge1$ be an integer and $\alpha,\kappa\ge1$ finite. Consider the minimum $F$ of at most $N$ wells on the line, each with a negative minimum and a locally absolutely continuous first derivative, with

$$
 k_i\le f_i''(q)\le\alpha k_i\quad\text{almost everywhere},\qquad
 1\le k_i\le\kappa.
$$

Multiplying all energies by a common positive factor is harmless. For example, certified relative errors $|f_i''/b_i-1|\le\rho\lt 1$ in nominal stiffnesses of contrast at most $\kappa$ fit this class after rescaling, with $\alpha=(1+\rho)/(1-\rho)$. We optimize over the allowable stiffnesses, not over assignments of a fixed prescribed list. Write $A,B$ for the essential suprema of $F',-F'$ on the full set $F\lt 0$. Coercivity, convexity of each well and a negative minimum give finite positive currents in both directions.

The following scalar recursion gives the exact maximum of $\max(A/B,B/A)$. A maximizing family may be taken with at most **one change of curvature in each well**. The value is also the supremum for real analytic wells under the same curvature bounds. No bound on the number of crossings is imposed. The parameter $\alpha$ controls variation within a single well, whereas $\kappa$ controls the spread of its allowed lower stiffness across wells. Their product alone need not give a sharp characterization.

#### Recursion

Set $W_0(t)=0$ for $t\ge0$. At step $n$, for each $x\gt 0$ write

$$
 y=W_{n-1}(x),\qquad \lambda=2(y+x)/x^2,\qquad K=\alpha\kappa.
$$

Construct a short list or one-parameter family $\mathcal V_n(x)$ of profiles $v$. All have $v(x)=y$. Specify $p=v'(x)$ and the positive curvature magnitude $a=-v''$, extending any end pieces to infinity.

* If $\lambda\ge K$, use $a=K$ and $p=y/x-Kx/2$.
* If $\lambda\le1$, use $a=1$ and $p=-1$.
* For $1\le\lambda\le K$, take each $k\in[\max(1,\lambda/\alpha),\min(\kappa,\lambda)]$ and $p=-1$. If $\alpha\gt 1$, set

$$
 z=x\sqrt{\frac{\lambda/k-1}{\alpha-1}},\qquad
 a(t)=\begin{cases}\alpha k&t\lt z,\\ k&t\gt z.\end{cases}
$$

For $\alpha=1$ use $k=\lambda$ and $a=k$ throughout. At coincident rules the profiles agree on $[0,x]$; either allowed extension suffices.

For $0\le s\le x$ the evaluation formula is

$$
 v(s)=y-(x-s)p-\int_s^x (t-s)a(t)\,dt.                         \tag{U1}
$$

The integral uses constant pieces only. Now put $W_n(0)=0$ and, for $s\gt 0$,

$$
 W_n(s)=\max_{s\le x\le s+1+\sqrt n}\ \max_{v\in\mathcal V_n(x)}
                  \max(0,v(s)).                              \tag{U2}
$$

The desired maximum ratio is

$$
 P_N=\max_{2/K\le x\le1+\sqrt N,\ \lambda\ge1}\quad
            \max_{v\in\mathcal V_N(x)} v'(0),\qquad
 v'(0)=p+\int_0^x a(t)\,dt .                                  \tag{U3}
$$

This is a finite-depth optimization over compact scalar intervals. It does not presume that its evaluation cost grows linearly in $N$.

#### Proof of the height recursion

Work with the maximum $H$ of zero and at most $n$ reflected wells, i.e. downward profiles $v_i$ with $k_i\le -v_i''\le\alpha k_i$. Require $H=0$ on $(-\infty,0]$ and $H'\ge-1$ almost everywhere. Any profile with no positive values may be omitted. The zero function is admissible. Each $H$ is locally Lipschitz, compactly supported and $H(t)+Kt^2/2$ is convex, as a maximum of convex functions. At every positive contact $v_i(t)=H(t)\gt 0$,

$$
 v_i(t-\delta)\le H(t-\delta)\le H(t)+\delta
$$

for $\delta\gt 0$, so $v_i'(t)\ge-1$, even for isolated contacts. This persists at limits of positive contacts.

We claim $W_n(s)$ is precisely the largest admissible height at $s$, with an attaining family of the indicated piecewise quadratic form. First, $H\le n/2$. Indeed, the total descending variation of $H$ is at most $n/2$: at differentiability points with negative derivative, an active profile has that same derivative in $[-1,0]$. Each profile contributes at most $\int_{-1}^0(-u)\,du=1/2$ over its entire interval of such slopes since $-v_i''\ge1$. Integrating to the right where $H$ vanishes proves the bound. Also any positive active slope $d$ satisfies $d^2/(2K)\le n/2$ by following that same profile a distance $d/K$ to the right using the lower second derivative bound $-K$. Thus these envelopes have a common Lipschitz constant for each $n$; so does their pointwise supremum.

Assume the claim through $n-1$, starting with zero. At $s\gt 0$ with $H(s)\gt 0$ choose any contacting profile $u$ and let $x\ge s$ be the supremum of all its positive contacts. Retain zero and every other profile having some positive contact strictly after $x$. Their maximum $V$ equals $H$ on $[x,\infty)$ by continuity. Before $x$, every retained profile has derivative at least $-1$ by monotonicity of its derivative and the later contact bound. Therefore $V$ is admissible at level $n-1$, even if positive contacts accumulate or the positive domain is disconnected. In particular $u(x)=V(x)\le y$, $u'(x)\ge-1$, and $u(0)\le0$.

Write $a_0=-u''\in[k,\alpha k]$, $M=\int_0^x t a_0(t)\,dt$, and $J_s(a)=\int_s^x(t-s)a(t)\,dt$. Equation (U1) applied to $u$ at $s$ and zero gives

$$
 u(s)\le y-J_s(a_0)-(x-s)\max\{-1,(y-M)/x\}.                  \tag{U4}
$$

Replacing $u(x)$ by $y$ in this expression is valid because the right side is a minimum of two affine functions of $y$ with slopes $1$ and $s/x$. Equivalently the objective in (U4), after omitting constants independent of $a_0$, is

$$
 \frac{x-s}{x}\min(M,y+x)-J_s(a_0).                           \tag{U5}
$$

If $\lambda\ge K$ then $M\le y+x$ always. The coefficient of $a_0(t)$ in (U5) is nonnegative, so $a=K$ maximizes (U5). If $\lambda\le1$, $M\ge y+x$ always and $a=1$ maximizes it. In the middle range nominal values $k\lt \lambda/\alpha$ are dominated by the constant curvature $\lambda$ at nominal value $\lambda/\alpha$ (when this case is possible), by the same nonnegative coefficient. Nominal values $k\gt \lambda$ are likewise dominated by the constant $\lambda$ at nominal value $\lambda$. For each remaining $k$ one may impose $M=y+x$ without loss: below the threshold increase $a_0$ toward $\alpha k$ until equality, and above it decrease toward $k$ until equality. The first move has nonnegative coefficients and the second cannot increase $J_s$.

At this fixed weighted mass, the minimizing $J_s$ is obtained by putting all excess curvature at the left, exactly the rule at $z$ in the recursion. Indeed, $J_s(a)=\int_0^x t a(t) w_s(t)\,dt$ with $w_s(t)=(t-s)_+/t$ nondecreasing on $(0,x]$. For the proposed $a$, the difference $a_0-a$ is nonpositive before $z$ and nonnegative after it. Subtracting the constant $w_s(z)$ from the weight proves $J_s(a_0)\ge J_s(a)$ by equality of weighted masses; at $z=0,x$ the mass already forces constant curvature. This argument is simultaneous for **all** $s\in[0,x]$ with the same $x$ and profile. In each case the recursion chooses the optimizing $p$ in (U4), so one listed $v$ dominates $u$ on that whole interval. Finally, $(n-1)/2+(x-s)-(x-s)^2/2$ bounds $u(s)$ above by (U1); a positive value requires $x-s\lt 1+\sqrt n$. This proves the upper side of (U2).

Conversely take a maximizing family $V$ at height $W_{n-1}(x)$ and add a listed $v$. Each has $v(0)\le0$ and $v'(0)\gt 0$. For the middle case this follows from $v(0)=0$ and concavity with $v(x)=y\ge0$; for $\lambda\le1$ use $x\ge2$ and $v'(0)=x-1$; for $\lambda\ge K$ use $v'(0)=y/x+Kx/2$. Thus no negative coordinate becomes positive. Left of $x$, $v'\ge p\ge-1$. Right of $x$, if $p=-1$ then $v(t)\le y-(t-x)\le V(t)$. Otherwise $a=K$ and $v(t)+Kt^2/2$ is the line through the values of $V(t)+Kt^2/2$ at $0,x$. Convexity puts that line below the latter function to the right of $x$. Hence the enlarged family remains admissible on the entire line, proving sharpness. The maxima in (U2) exist: $W_{n-1}$ is continuous by induction and the common Lipschitz bound, all profile parameters range over compact closed sets for $x\ge s\gt 0$, and (U1) varies continuously within each closed rule. This completes the induction.

#### Proof of the current formula and analytic sharpness

Take any differentiability point $q_*$ with $F(q_*)\lt 0$ and $F'(q_*)\gt 0$. Form $v_i(t)=[F(q_*)-f_i(q_*-Bt)]/B^2$, discard profiles with no positive values for $t\gt 0$, and take the maximum with zero. Its positive set lies to the right since all $v_i(0)\le0$ and each positive interval is connected. On that set the original energy is below $F(q_*)$, so $H'\ge-1$ and $H'(0^+)=F'(q_*)/B$. Among finitely many profiles one $u$ has positive contacts tending to zero from the right, hence $u(0)=0$ and $u'(0)=H'(0^+)$. Apply the preceding last-contact proof at its last contact $x\gt 0$. A listed profile dominates $u$ simultaneously on $[0,x]$, and must equal zero at the origin. Thus $\lambda\ge1$ (strictly smaller would force $v(0)\lt 0$) and $v'(0)\ge u'(0)$. Since $y\le(N-1)/2$ this requires $x\le1+\sqrt N$. For $0\lt x\lt 2/K$ the only rule is $\lambda\gt K$ and its slope $W_{N-1}(x)/x+Kx/2$ cannot decrease when $x$ increases to $2/K$: it is the secant slope from zero of the convex function $W_{N-1}(x)+Kx^2/2$, convex as a supremum. This proves $A/B\le P_N$. Reflection proves the reverse bound.

The maximum in (U3) exists by the same compactness argument, with $x=2/K$ feasible. Its profile has $v(0)=0$ and positive initial slope. The preceding construction produces an admissible $H$ with $H'(0^+)\ge P_N$. Discard identically nonpositive profiles and undo reflection by taking $f_i(q)=-v_i(-q)$. The full negative domain then has $B\le1$ and $A\ge P_N$, the latter also following by integrating near zero. The ratio bound forces equality.

Finally convolve each maximizing profile with a centered Gaussian of variance $\epsilon^2$. This gives real analytic profiles (the Gaussian integral extends to complex arguments by quadratic growth), retains the individual curvature bounds by averaging, and changes each profile uniformly by at most $K\epsilon^2/2$ by Taylor's inequality. All strictly positive peaks persist for small $\epsilon$. Let $H_\epsilon$ be their maximum with zero and $e=\|H_\epsilon-H\|_\infty$. Semiconvexity gives at differentiability points

$$
 H_\epsilon'(t)\ge
 \frac{H_\epsilon(t)-H_\epsilon(t-\delta)}{\delta}-K\delta/2
 \ge -1-2e/\delta-K\delta/2 .
$$

Taking $\delta=\epsilon$ bounds the full reverse current by $1+o(1)$, including any new active pieces. For each fixed small $t\gt 0$ the forward current is at least $[H_\epsilon(t)-H_\epsilon(0)]/t$ since the derivative vanishes almost everywhere outside the positive set. Letting first $\epsilon$ and then $t$ decrease to zero proves the asserted analytic supremum. This statement requires no preservation of individual switch locations.

### A sharp current bound from disjoint junction cuts

Consider a finite connected graph with two terminals at phases $0,t$, internal phases on the circle, fixed edge offsets $\gamma_e$, and energy

$$
 H=\sum_e J_e[1-\cos(\phi_{u(e)}-\phi_{v(e)}-\gamma_e)],\qquad J_e\gt 0.
$$

Minimize globally over all internal phases, including all windings, or use the free energy at positive temperature with product Haar reference measure. Denote the resulting function by $F(t)$. The full-period currents $A=\operatorname{ess\,sup} F'$, $B=-\operatorname{ess\,inf} F'$ are in energy units. Here $m$ names a cut capacity, unrelated to the block index of (6). Electrical currents are obtained by multiplying by $2e/\hbar$. We orient the terminals so $A\ge B\gt 0$, omitting the constant case. These extrema describe the equilibrium phase response. No metastable switching current is used.

Let $C_i$, $1\le i\le d$, be any pairwise edge-disjoint cuts, each the entire edge boundary of a vertex set containing the terminal at $t$ and excluding the grounded one. Set

$$
 M_i=\sum_{e\in C_i}J_e,\quad m=\min_i M_i,\quad
 T(u)=\sum_i\arcsin(u/M_i),\quad
 P(u)=\sum_i[M_i-\sqrt{M_i^2-u^2}]\quad (|u|\le m).
$$

**Theorem.** At zero or positive temperature,

$$
 A\le m,\qquad a:=T(A)\le\pi,\qquad
 P(A)-P(B)\le B[2\pi-a-b],\qquad b:=T(B). \tag{C1}
$$

For each prescribed list of positive cut energies and each $0\lt A\le m$ with $T(A)\le\pi$, the least possible $B$ in the closure of zero-temperature graph responses is the unique root in $(0,A]$ of the last equality. The limit is over finite graphs retaining the designated cuts and their exact capacities. Other junctions and fixed offsets are unrestricted. The bound does not assume a Fourier cutoff on the **relaxed** current.

**Necessity.** The energy is periodic and Lipschitz after minimization or thermal averaging, by comparison at fixed internal phases. At a differentiability point, translate every phase in set $i$ by $h_i$, adding translations for vertices in several sets. This changes the terminal phase by $\sum_i h_i$. No edge experiences two changes. Use the translated minimizer, or the translated Gibbs distribution as a trial law with unchanged entropy. Orient each cut edge from the shifted side to the other, changing the sign of its offset if needed. Writing $c_i,p_i$ for the sums of the expected edge cosines and sines weighted by $J_e$, respectively, gives

$$
 F(t+\textstyle\sum_i h_i)-F(t)
 \le\sum_i[c_i(1-\cos h_i)+p_i\sin h_i],\qquad
 c_i^2+p_i^2\le M_i^2.
$$

Varying one $h_i$ through zero from both sides forces $p_i=F'(t)$. Take differentiability points with derivatives tending to $A$, pass to a limit $t_*$ modulo $2\pi$, and replace each $c_i$ by its upper bound. Thus $A\le m$ and, for $\alpha_i=\arcsin(A/M_i)$,

$$
 F(t_*+\textstyle\sum_i h_i)-F(t_*)
 \le\sum_i M_i[\cos\alpha_i-\cos(\alpha_i+h_i)]. \tag{C2}
$$

If $a\gt \pi$, taking $h_i=-2\pi\alpha_i/a$ would strictly decrease the energy over one full period. Hence $a\le\pi$. Put $h_i=-\alpha_i-\arcsin(B/M_i)$ and use periodicity to advance by $z=2\pi-a-b\ge0$. Since $F'\ge-B$ almost everywhere, (C2) gives $-Bz\le P(B)-P(A)$. For fixed $A$, the difference $P(A)-P(B)-Bz$ is positive at zero, nonpositive at $A$, and has derivative $-z\lt 0$ for $0\lt B\lt A$. This proves the root assertion.

The comparison also works for a phase-independent interaction or constraints invariant under the translations used above. In a finite quantum version, it suffices that changing the internal frame by a unitary with the terminal shift changes the Hamiltonian by the displayed cut terms as operators, with each pair of expected quadratures in the disk of radius $M_i$ for every trial state. The variational proof uses unitary invariance of the entropy and requires no commutativity of these operators.

**Series energy.** For the reverse construction take a series chain with individual junction energies $M_i$ and set

$$
 K(t)=\min_{\sum_i x_i=t\ \mathrm{mod}\ 2\pi}\sum_i M_i(1-\cos x_i).
$$

It is even and nondecreasing in circular distance from zero. Indeed for $t\in[0,\pi]$ the absolute principal angles have sum at least $t$, and one may shrink them to nonnegative angles summing to $t$. On $[0,\min(\pi,T(m))]$ one has

$$
 K(T(u))=P(u),\qquad K'(T(u))=u \tag{C3}
$$

for $0\le u\le m$ with $T(u)$ in this interval, taking the derivative from inside at its right endpoint.

To verify this global branch selection, consider $0\lt t\lt \min(\pi,T(m))$. If $d=1$ the formula is immediate. Otherwise a minimizing allocation has no zero angle, as moving a small amount from a positive angle to a zero one would lower energy. All $M_i\sin x_i$ agree at some $u\gt 0$. At most one angle can exceed $\pi/2$. If one does, say $x_k=\pi-\arcsin(u/M_k)$, then each other angle is smaller than $\arcsin(u/M_k)$ since their total with $x_k$ is below $\pi$. Thus $M_k=m$ and

$$
 t=\pi+\sum_{i\ne k}\arcsin(u/M_i)-\arcsin(u/m).
$$

The right side is at least $\min(\pi,T(m))$. In fact, on $(0,m)$ its derivative multiplied by $\sqrt{m^2-u^2}$ equals
$\sum_{i\ne k}\sqrt{(m^2-u^2)/(M_i^2-u^2)}-1$, a nonincreasing function, so the minimum is at an endpoint. This excludes the supplementary angle. The principal branch gives (C3) by differentiation since $P'=uT'$; the boundary values follow by continuity. In particular $K$ is convex on $[-a,a]$.

**Sharpness.** Choose the root $B$ in (C1), so $K(a)-K(b)=Bz$. The desired periodic profile on $[0,2\pi]$ is

$$
 F_*(t)=
 \begin{cases}
 -Bt,&0\le t\le z,\\
 -Bz+K(t-z-b)-K(b),&z\le t\le2\pi.
 \end{cases}
$$

It joins continuously through the period, and (C3) gives exactly $A,B$ as its extremal slopes, including when $z=0$. We claim

$$
 F_*(t)=\min_{0\le s\le z}\{-Bs+K(t-s-b)-K(b)\}. \tag{C4}
$$

For $t\le z$ equality is obtained at $s=t$. If $s\le t$, put $h=t-s$. For $h\le 2b$, use the tangent of $K$ at $-b$; for $2b\le h\le z$ the circular distance of $h-b$ is at least $b$. If $s\gt t$, put $h=s-t$. We require $K(b+h)\ge K(b)+Bh$. This follows from convexity up to $b+h=a$, and afterwards from $a\le b+h\le 2\pi-a$ and $K(a)=K(b)+Bz$.

For $t\ge z$ put $r=t-z-b\in[-b,a]$ and $v=z-s\in[0,z]$. Equality is obtained at $v=0$. We require $K(r+v)+Bv\ge K(r)$. Up to $r+v=a$ use convexity and the lower slope $-B$; for $a\le r+v\le 2\pi-a$ use $K(r+v)\ge K(a)$. In the last range $w=2\pi-r-v\in[b,a]$, and

$$
 K(r)-K(w)\le K(a)-K(b)-B(w-b)
 =B(2\pi-a-w)\le Bv .
$$

This proves (C4), including competing windings.

The restricted control variable can be replaced by a free circular phase $y$. Define the continuous periodic energy

$$
 V(y)=\max_t\{F_*(t)-K(t-y)\}.
$$

By (C4), $V(s+b)=-Bs-K(b)$ for $0\le s\le z$ (each indicated branch touches). Consequently $F_*=\min_y[V(y)+K(t-y)]$. A controller implementing $V$ is connected from the free end of the chain to ground. Each designated cut is a single chain edge.

For completeness the controller can be approximated, up to constants, by finite positive circuits using the established phase-shifted double-junction architecture of Bozkurt et al. [4]. Two equal junctions in series of strength $w\gt 0$ give, after minimizing their internal phase, $w\,U(y-\gamma)$ up to a constant, with $U(y)=-2|\cos(y/2)|$. Every nonconstant Fourier coefficient of $U$ is nonzero, as direct integration gives $\widehat U(n)=4(-1)^n/[\pi(4n^2-1)]$ for integral $n$. Approximate $V$ uniformly by real trigonometric polynomials. Divide each nonzero-frequency coefficient of a polynomial by the corresponding $\widehat U(n)$ and add a constant large enough to make the resulting density positive. Its normalized circular convolution with $U$ is the polynomial up to a constant. Positive Riemann sums give the required parallel arms with uniform error tending to zero. The designated $M_i$ remain unchanged; the controller's total strength and number of arms have no imposed upper bound.

Uniform convergence of energies suffices here for convergence of both current extrema. Every approximating terminal energy and $F_*$ is $m$-semiconcave on the real lift, by varying only the weakest designated junction with the other phase drops held fixed in the variational infimum. For any two such periodic energies $f,g$ within $\epsilon$ uniformly, a differentiability point $t$ of $f$ has

$$
 f'(t)\le [f(t)-f(t-h)]/h+mh/2
 \le \operatorname{ess\,sup}g'+2\epsilon/h+mh/2 \qquad(h\gt 0).
$$

Interchanging $f,g$ and reflecting phase bounds both extrema differences by $2\sqrt{m\epsilon}$ for $\epsilon\gt 0$. This establishes sharpness in the claimed closure. No thermal attainment follows from this zero-temperature synthesis.

**Consequence for arbitrary graph size.** Write $\delta=B/A$ and $W=\sum_e J_e$. If the terminal graph distance is $d$, use the $d$ successive distance-ball cuts about the driven terminal. An edge crosses at most one. Since

$$
 P(A)-P(B)+B(a+b)=\sum_i\int_{-B}^{A}\frac{u+B}{\sqrt{M_i^2-u^2}}\,du ,
$$

(C1) and Cauchy–Schwarz imply

$$
 \frac{A}{W}\le\frac{4\pi\delta}{d^2(1+\delta)^2}. \tag{C5}
$$

Replacing each $M_i$ in the integral by $W/d$ gives a stronger necessary test by convexity and monotonic decrease in $M_i$. In particular, unbounded harmonic generation and arbitrary parallel complexity cannot sustain a fixed nonzero fraction of total Josephson energy as forward current while $\delta$ vanishes. The sharpness proof fixes a **list of cuts**, not $W$ or the graph distance of the whole construction. Equation (C5) is a necessary condition only.

### The positive-temperature frontier

A free-energy minimum can change branches at a cusp. At a fixed positive temperature the equilibrium sum weights the branches instead. We ask what happens to the **largest usable forward current** at a required ratio, even allowing unlimited complexity away from the measured resources. In this section $m$ is a positive integer harmonic index, independent of the smallest cut energy used above.

Use normalized circular convolution, $\widehat f_n=\int f(t)e^{-int}\,dt/(2\pi)$, and probability measures for shifts. Let $\beta\gt 0$ be fixed. Consider either or both of the following restrictions.

1. A quadratic winding energy with stiffness at most $K$. Its full equilibrium factor, before mean normalization, is

$$
 \sum_{w\in\mathbb Z}\exp[-\beta k(t-s-2\pi w)^2/2],\qquad 0\lt k\le K .
$$

An additive energy offset gives a positive weight. The basic class permits any finite sum of such shifted factors. Every winding equilibrates. The unwrapped finite-well observable in (1) has different boundary conditions.
2. A classical Josephson graph with $d\ge1$ designated edge-disjoint cuts as in (C1), at prescribed capacities $M_i$. Extra internal junctions, graph size and static offsets cost nothing in this optimization. With both restrictions, put the quadratic element in series, integrating the common phase. With only the quadratic restriction set $d=0$. With only the cuts put $1/K=0$.

The winding factor is the positive-periodic Gaussian arising from a harmonic inductive energy with all integer lifts. The mixed model is a product followed by an integral of Boltzmann factors. It neither adds currents of independent parallel samples nor takes a minimum over the series phase. Denote the resulting partition function divided by its circular mean by $Z$, the free energy by $-\beta^{-1}\log Z$ up to a constant, and its derivative by $j$. Define $A=\max j$, $B=-\min j$ in the chosen orientation. For each $r\ge1$ let $\mathcal A(r)$ be the supremum of $A$ subject to $B\gt 0$ and $A/B\ge r$. With $I_n$ the modified Bessel functions of the first kind, set

$$
 D_n=e^{-n^2/(2\beta K)}\prod_{i=1}^d\frac{I_n(\beta M_i)}{I_0(\beta M_i)},\qquad
 p(u)=
 \begin{cases}u/2,&0\lt u\le1/2,\\
 (1-\sqrt{(1-u)/2})^2,&1/2\le u\le1.
 \end{cases}
$$

**Theorem T.** For each fixed $0\lt u\le1$, as $m\to\infty$,

$$
 \mathcal A(m-1+u)=(1+o(1))\,\frac{m^3D_m}{\beta p(u)} . \tag{T1}
$$

In particular the integer threshold has leading constant one. This is a pointwise asymptotic in $u$. For the pure winding model with all stiffnesses equal to $K$, the least number of distinct shifts in a finite positive mixture reaching $A/B\ge m$ is **exactly $m+1$ for all sufficiently large $m$**. These $m+1$ shifts can simultaneously attain the leading current in (T1). They count offsets modulo $2\pi$, not individual lifts.

This differs substantially from sending the number of ground-state sectors to infinity. At target $\eta=(m-1)/(m+1)$ a finite quadratic stiffness incurs a Gaussian factor. Each fixed Josephson cut costs another factorial factor since

$$
 I_m(x)=\frac{(x/2)^m}{m!}\big[1+O_x(1/m)\big].
$$

For a graph with terminal distance at least $d$ and total coupling at most $W$, the cuts from the first $d$ distance balls give the further upper estimate

$$
 A\le (1+o(1))\,\frac{m^3}{\beta}
 \frac{(\beta W/(2d))^{dm}}{(m!)^d}
 \quad (A/B\ge m)
 \tag{T2}
$$

at fixed $W,d,\beta$, without any winding element. No sharpness at fixed total cost is asserted. At zero temperature the designated-cut frontier (C1) instead gives, at $B/A=1/m$, the leading attainable $A\sim4\pi/(m\sum_i M_i^{-1})$ in closure by expansion at zero. The order of limits matters.

#### Transfer through cuts

The normalized winding factor has coefficient $e^{-ins}e^{-n^2/(2\beta k)}$ by unfolding its Gaussian integral. For the graph, integrate also over the driven terminal angle, which is exactly the integral defining a Fourier coefficient of the partition function. Average over translations by independent uniform angles $h_i$ of the vertex sets defining the cuts. These preserve product Haar measure, change the terminal by $\sum h_i$, and give a disjoint sum of cosine terms, one per translated set, with resultant strengths $0\le L_i\le M_i$. Thus for each initial configuration the integral factors into terms of modulus $I_n(\beta L_i)$ in the numerator and $I_0(\beta L_i)$ at zero frequency, with a common positive weight from the unchanged energy. In fact the normalized terminal density is a probability mixture of translates of convolutions of the normalized circular densities $e^{\beta L_i\cos t}/I_0(\beta L_i)$, by the same averaging with any test function of the terminal. No nested-cut or tree assumption is used.

The ratio $I_n(x)/I_0(x)$ increases on $x\gt 0$ for $n\ge1$. Indeed, the modified Bessel equations give

$$
 [x(I_n'I_0-I_nI_0')]'=n^2 I_n I_0/x\gt 0,
$$

with zero boundary term at zero. Both equations and the factorial estimate follow from the series $I_n(x)=\sum_{\ell\ge0}(x/2)^{n+2\ell}/[\ell!(n+\ell)!]$ by differentiation and term comparison. Consequently

$$
 |\widehat Z_n|\le D_n,\qquad
 \rho_n:=D_{n+1}/D_n\longrightarrow0,\qquad \rho_{n+1}=O(\rho_n). \tag{T3}
$$

For (T2) one can replace $D_n$ at positive indices by $(\beta W/(2d))^{dn}/(n!)^d$ using the same series to bound $I_n(x)/I_0(x)\le(x/2)^n/n!$ and the arithmetic-geometric mean. The normalized $Z$ has a uniform positive lower bound in each class. For the cuts this follows from the bounded $L_i$. For the winding factor take the positive minimum of the normalized wrapped Gaussian at $K$ and convolve with another probability Gaussian if $k\lt K$. Thus $A$ is uniformly bounded by (T3) and $B=O(1/m)$ for the indicated thresholds.

For the reverse direction let $G$ denote the normalized convolution with coefficients exactly $D_{|n|}$, using a single junction per cut and stiffness $K$ when present. Every $G*\mu$ with a positive probability shift law $\mu$ is in the $C^1$ closure of admissible normalized partition functions. In the pure winding case approximate by atomic measures. In the cut case, connect the free end of the chain to ground by an auxiliary circuit realizing an approximate phase law. First approximate $\mu$ weakly by strictly positive continuous densities. It suffices to approximate their continuous log potentials up to constants by thermal junction free energies. Uniform convergence of normalized convolutions and first derivatives follows from uniform continuity of $G,G'$ and weak convergence, using a finite net of translates. The log derivative is then continuous under this approximation.

Here are details ensuring that physical junction multiplicities can be integral. A parallel arm consisting of two identical series junctions of energy $J$ contributes

$$
 -\beta^{-1}\log I_0(2\beta J\cos(t/2))
$$

up to an additive constant, by integration over the intermediate phase. Write $g(z)=I_0(2\sqrt z)$ and $g'/g=\sum b_j z^j$ near zero. Then $zg''+g'=g$ gives $b_0=1$ and $(j+1)b_j=-\sum_{i=0}^{j-1}b_i b_{j-1-i}$ for $j\ge1$, so $(-1)^jb_j\gt 0$. Hence the coefficient of $\cos(nt)$ first occurs at order $J^{2n}$ with nonzero multiplier. Taylor remainders at each fixed order are uniform in $t$. Summing $n$ equally spaced shifts eliminates all lower nonconstant harmonics. Rotate the group to the desired phase and repeat it an integer number of times of order $J^{-2n}$, rounded to the nearest integer for the desired amplitude. The uniform nonconstant error is $O_n(J^2)$ for a fixed target. Approximate a trigonometric polynomial one harmonic at a time and use uniform polynomial density. This construction leaves the chain cuts unchanged. Its auxiliary resources need not remain bounded.

#### A full equilibrium response test at any fixed temperature

There is a converse to the mixture reduction that also orders the different resultant amplitudes. It allows a test of a proposed response at **all** harmonics, independently of whether its extrema are large.

**Theorem R.** Fix the resources of Theorem T at positive temperature. Here the entire response set uses fixed terminal labels, both orientations and the zero response. The orientation convention for ratios applies only to optimization. Let $j$ be a real continuous periodic function of mean zero. Normalize
$$
 Z(t)=c\exp\left(-\beta\int_0^t j(v)\,dv\right)
$$
to mean one. Then $j$ belongs to the uniform closure of the equilibrium responses of this class if and only if for every $\ell\ge0$
$$
 \left[\frac{\widehat Z_{s-t}}{D_{|s-t|}}\right]_{0\le s,t\le\ell}\succeq0. \tag{R1}
$$
Equivalently, the normalized partition functions in the $C^1$ closure are exactly $G*\mu$ for probability measures $\mu$. Thus an arbitrary Josephson graph behind the prescribed cuts cannot produce a response outside the closure obtained from a chain with just one junction per prescribed cut followed by an unrestricted auxiliary circuit. No analogous reduction of each internal state is asserted.

**Proof.** For the Gaussian factor, decreasing stiffness from $K$ simply convolves the maximum-stiffness density with another probability measure. For a cut, write $R=\beta M_i$, $r=\beta L_i$. For $0\le r\le R$, the sequence
$$
 \frac{I_{|n|}(r)}{I_{|n|}(R)}\frac{I_0(R)}{I_0(r)}\quad(n\in\mathbb Z)
$$
is the Fourier sequence of a probability law. This positivity also follows from the classical angular exit law in [15, Theorem 1.1] in dimension two, with Laplace parameter $1/2$ and normalization by the zeroth moment. To verify positivity directly, take trigonometric polynomial boundary data $f$ on the circle of radius $R$. Its extension with each mode $e^{in\theta}$ multiplied by $I_{|n|}(s)/I_{|n|}(R)$ at radius $s$ solves $\Delta v=v$ in the disk, including the origin by the power series. With nonnegative data a negative interior minimum is impossible since the Laplacian there would be nonnegative. Evaluation at $(r,0)$ divided by the extension of the constant one is therefore a positive unital functional. Its values on the modes are the stated multipliers. For completeness, positivity on squared moduli gives positive semidefinite Toeplitz matrices of all orders. Conversely, for any such sequence $a_n$, $a_0=1$, the densities
$$
 \sum_{|n|\le l}(1-|n|/(l+1))a_n e^{int}
$$
are nonnegative by the quadratic form on a vector of exponentials and have mean one. A weakly convergent subsequence of the resulting probabilities represents all moments in the limit. This proves the assertion, including $r=0$.

It follows that each conditional factor with a smaller resultant is a probability mixture of translates of the full factor. Products of Fourier multipliers correspond to convolutions, and positive mixtures preserve (R1). Weak compactness and the smooth positive kernel make the image closed in $C^1$. Conversely (R1) supplies the shift law by the same density argument, and the finite realizations above prove sufficiency. Uniform convergence of currents implies convergence of normalized $Z$ in $C^1$ by the reconstruction formula, and the reverse follows by strict positivity. This proves both equivalences.

For instance, put $a_n=\widehat Z_n/D_n$ for $n\ge0$. Already the $3\times3$ Toeplitz determinant at $\ell=2$ requires $|a_2-a_1^2|\le1-|a_1|^2$. A small pair of harmonics can violate this despite obeying both separate magnitude bounds. Take $\widehat Z_1=0.8D_1$, $\widehat Z_2=0$, and all higher positive coefficients zero, with $D_1\lt 1/2$. This defines a strictly positive $Z$, yet $0.64\gt 0.36$. Thus the test discriminates among smooth periodic equilibrium proposals even outside the large-ratio limit.

#### Proof of the optimal coefficient

Use $b=\beta B$, $a=\beta A$, put the current maximum at zero and write

$$
 H=Z-Z'/b\ge0,\qquad
 \widehat H_0=1,\quad \widehat H_n=(1-in/b)\widehat Z_n,\quad
 H(0)\ge(m+u)Z(0). \tag{T4}
$$

The estimate $\operatorname{osc}\log Z\le2\pi b$ follows by integrating $(\log Z)'\le b$ forward around the circle. Thus $Z=1+O(b)$ uniformly. Summing (T4) on the $m$th roots of unity and keeping the nonnegative term at zero gives

$$
 (m+u)Z(0)\le m+2m\sum_{\ell\ge1}(1+\ell m/b)D_{\ell m}.
$$

Since $b=O(1/m)$, use first the same inequality with $m$ replaced **on the right** by $\lfloor m/2\rfloor$. The gap is of order $m$ and this gives $b=O(mD_{\lfloor m/2\rfloor})$. Hence $mb=o(1)$ and the original inequality gives $b=O_u(m^2D_m)$. In particular $a=O(m^3D_m)$ by the same grid with $1+a/b$ on the left in place of $m+u$. More precisely, if $b=o(m^2D_m)$ then the grid inequality gives only $a=O(m^3D_m)$. To obtain the needed little-oh, use the grid of size $m+1$:

$$
 a Z(0)\le (m+1)b+O(m^2D_{m+1}).
$$

This also shows $a\le(1+o(1))mb$ whenever $b\gtrsim m^2D_m$.

It remains to consider sequences with $b\ge c m^2D_m$ for some $c\gt 0$. Truncate $H$ at degree $m$ and add the constant $\epsilon=2\sum_{n\gt m}(1+n/b)D_n=O(\rho_m/m)$. Dividing by $1+\epsilon$ gives a nonnegative polynomial $P$ with mean one and $P(0)\ge m+u-o(1)$. Factor it as

$$
 P(t)=\left|\sum_{j=0}^m v_j e^{ijt}\right|^2,\qquad
 \sum |v_j|^2=1,\qquad \sum v_j=\sqrt{P(0)} .
$$

This is the classical Fejér–Riesz factorization. One proof multiplies by the monomial of the actual degree, pairs reciprocal conjugate roots, splits the even-multiplicity unit-circle roots equally and fixes the positive scale on the circle. Pad by zeros and adjust a common phase. Then $w_j=\sqrt{m+1}v_j$ obey

$$
 \sum_{j=0}^m|w_j-1|^2
 =2(m+1)-2\sqrt{(m+1)P(0)}\le 1-u+o(1).
$$

In particular $|w_0w_m|\ge p(u)-o(1)$. Indeed, minimizing $xy$ for nonnegative $x,y$ with $(1-x)^2+(1-y)^2\le1-u$ gives either $x=y=1-\sqrt{(1-u)/2}$ or $x+y=1$ with $xy=u/2$, the latter possible for $u\le1/2$. This follows by differentiating on the boundary circle, which misses both axes. Therefore

$$
 (p(u)-o(1))/m\le|\widehat H_m|\le (1+m/b)D_m .
$$

This bounds $b$ by $(1+o(1))m^2D_m/p(u)$ and proves the upper bound. All estimates through this point also apply to (T2) using its indicated majorant. No truncation of the physical current was assumed.

#### A positive finite construction at the same cost

Let $x,y$ be minimizing endpoints just found. Take the real coefficient vector $(x,1,\ldots,1,y)$ of length $m+1$, then append a coefficient $t_m=\rho_m^{3/2}$ at degree $m+1$. If $u\lt 1$, first move each endpoint toward 1 by the fraction $m^{-1/3}$. Let $P$ be the squared modulus of the corresponding polynomial, divided by its coefficient vector's squared norm. It has mean one, is even, and for $u\lt 1$,

$$
 P(0)\ge m+u+c_u m^{-1/3}.
$$

Indeed before appending, the squared sum divided by the squared norm is $m+1-[(1-x')^2+(1-y')^2]+O(1/m)$ for the adjusted endpoints $x',y'$. Appending the small positive coefficient increases it. For $u=1$ the corresponding quotient is $(m+1+t_m)^2/(m+1+t_m^2)\ge m+1+t_m$ for large $m$. In both cases,

$$
 P_m:=\widehat P_m=(p(u)+o(1))/m,\quad
 P_{m+1}=O(t_m/m),\quad
 |P_k|\le C(m+2-k)/m\quad(1\le k\le m+1).
$$

All $P_k$ here denote Fourier coefficients. Set

$$
 \zeta_m=\sqrt{\rho_{m-1}+\sqrt{\rho_m}},\qquad
 b_*=(1-\zeta_m)mD_m/P_m,\qquad
 \nu_k=i b_*P_k/(kD_k)\quad(1\le k\le m+1).
$$

We need a probability law with these moments. We have $|\nu_m|=1-\zeta_m$ and

$$
 \sum_{1\le k\le m+1,\ k\ne m}|\nu_k|
 =O(\rho_{m-1}+\sqrt{\rho_m})=o(\zeta_m).
$$

For $m/2\le k\lt m$ this follows by retaining $\rho_{m-1}$ in $D_m/D_k$ and bounding every other consecutive ratio by $1/2$, summing with the linear factor $m+2-k$. For $k\lt m/2$ the geometric suppression absorbs any polynomial factor, with the finitely many initial ratios absorbed into a constant. The last coefficient costs $O(t_m/\rho_m)$. Use mass $1-\zeta_m$ on a rotated uniform $m$-point grid with the specified $m$th moment, and the remaining mass as a density $\zeta_m+2\operatorname{Re}\sum_{1\le k\le m+1,k\ne m}\nu_k e^{ikt}$. This is positive for large $m$.

We may realize these first $m+1$ moments by at most $m+2$ atoms, and can **reduce this to $m+1$**. Increase $b_*$ with $P$ fixed to the largest value making the Toeplitz matrix $(\nu_{j-k})_{0\le j,k\le m+1}$ positive semidefinite, with $\nu_0=1$ and $\nu_{-j}=\overline{\nu_j}$. This value exists, lies between $b_*$ and $mD_m/P_m$, and makes the matrix singular. To see sufficiency, represent the matrix by Gram vectors indexed from 0 through $m+1$. Shifting the first $m+1$ vectors one step preserves all their inner products, hence defines an isometry of spans, extendible to a unitary on the full span. The spectral measure in the initial unit vector, with sign of angle chosen to match $\nu_k$, gives the required moments, with at most the rank many atoms. This is the finite trigonometric moment construction.

Call the enlarged parameter $b'$ and use the atomic measure in $Z=G*\mu$. For the unconstrained higher moments use only their unit bound. Uniformly in phase,

$$
 -Z'/b'=P-1+O(mD_{m+2}/b')=P-1+O(\rho_m\rho_{m+1}/m),\qquad
 Z=1+O(m b').
$$

The second bound follows by summing the prescribed moments and the tail. Therefore the achieved ratio is at least

$$
 P(0)-1-O(m^2 b'+\rho_m\rho_{m+1})\gt m-1+u.
$$

Indeed $m^2 b'=o(t_m)$ by the explicit factorial or Gaussian ratios, and $\rho_m\rho_{m+1}=o(t_m)$. The same estimates give $\beta A\ge(1-o(1))m^3 D_m/p(u)$. Strict slack permits the finite physical approximations described above for each $m$. This proves (T1).

#### Why one fewer quadratic shift fails at an integer target

Assume along an unbounded sequence that $A/B\ge m$ is achieved with at most $m$ shifts of the common-stiffness winding factor. Write $D_k=e^{-\lambda k^2}$, $\lambda=1/(2\beta K)\gt 0$, and $\mu_k=\widehat Z_k/D_k$ for their probability moments after translating the current peak to zero. Put $h=D_m/D_{m-1}$. From (T4), $|\widehat H_k|\le1$ and the crude grid bound on $b$ give

$$
 \sum_{k=1}^{m-1}|\mu_k|\le \sum_{k=1}^{m-1}\frac{b}{kD_k}=O(m^2 h).
$$

The order-$m$ Toeplitz matrix on indices $0,\ldots,m$ is singular. Deleting its other off-diagonals except the corner pair changes the operator norm by $O(m^2h)$ by row sums. Hence $|\mu_m|=1-O(m^2h)$. Using $|\widehat H_m|\le1$ first gives $b\ge (1-o(1))mD_m$. Now the tail in the nonnegative-polynomial argument above is $O(\rho_m)$ and $m\rho_m=o(1)$. At $u=1$ the same argument forces $\sum |w_j-1|^2=o(1)$. Thus $\widehat H_m=(1+o(1))/m$ and $\widehat H_{m-1}=(2+o(1))/m$ as complex numbers. It follows that

$$
 b\sim m^2 D_m,\qquad \mu_m=i+o(1),\qquad
 \mu_{m-1}=(2i+o(1))h,\qquad \mu_1=o(h).
$$

A second use of singularity recovers the phase of the next harmonic to sufficient accuracy. Eliminate indices $1,\ldots,m-1$ by a Schur complement. Their block is within $O(m^2h)$ of the identity, and the two coupling rows have Euclidean norms $O(m^2h)$. Thus the singular two-by-two complement differs from the unit-diagonal corner matrix by $O(m^4h^2)$, giving $1-|\mu_m|^2=O(m^4h^2)=o(h)$. With $X=e^{-is}$ under the shift law, expand $\mathbb E[X^{1-m}(X^m-\mu_m)^2]$, whose modulus is at most $1-|\mu_m|^2$. This yields

$$
 \mu_{m+1}=2\mu_m\mu_1-\mu_m^2\overline{\mu_{m-1}}+o(h)=(-2i+o(1))h .
$$

Consequently $\operatorname{Re}\widehat H_{m+1}\sim-2(m+1)D_{m+1}h/b$. Summing $H$ on the grid of size $m+1$ now gives a contradiction. Its average is at least $H(0)/(m+1)\ge Z(0)=1-O(b)$, whereas it equals $1+2\operatorname{Re}\widehat H_{m+1}+O(mD_{2m+2}/b)$. The negative term dominates both errors since $D_{m+1}h/(mD_m)$ decays only exponentially in $m$ while $b$ decays as a Gaussian times a polynomial. This proves the count assertion. It uses the common stiffness and cannot be inferred from a Fourier degree cutoff.

### The same winding offsets at zero temperature

For comparison with the thermal count, fix $K\gt 0$ and take the minimum over all $w\in\mathbb Z$ and at most $N$ offsets of $e_i+K(t-s_i-2\pi w)^2/2$, with arbitrary constant $e_i$. Use a full period. For an integer $m\ge1$, the least number of offsets allowing $A/B\ge m$ is $m^2$. At that minimal count the maximum forward current is $2\pi K/(m+1)$. With no limit on offset count the supremum at the same target is $4\pi K m/(m+1)^2$.

Indeed, each lifted parabola is active on an interval, since all pairwise differences are affine. Each offset therefore contributes at most one arc modulo a period. The current rises with slope $K$ on each and jumps only downward. Immediately before a peak $A$, the current dominates the backward ramp $A-Kh$ at distance $h$, so its positive area is at least $A^2/(2K)$. This ramp fits in one period since the rise from $-B$ to $A$ needs at least $(A+B)/K$. Each arc supplies negative area at most $B^2/(2K)$. The zero integral gives $N\ge m^2$. Equality forces each arc to start at $-B$ and reach zero, with all positive area in a single rise from zero to $A$. Indeed each arc then starts at $-B$ and the arc reaching $A$ exhausts the positive budget. Hence $K\,2\pi=NB+A$ and $A=mB$.

Take $m^2-1$ rises from $-B$ to zero and one from $-B$ to $mB$, all at slope $K$, with $B=2\pi K/(m^2+m)$. Their integral vanishes. The periodic primitive minus $Kt^2/2$ is concave on the line because the derivative jumps downward at joins. Consequently extending every quadratic piece globally gives a majorant touching on that piece. The resulting minimum is precisely the primitive, and periodic translates give all lifts. This proves attainment. For unrestricted count the integrated ramp with floor $-B$ gives $(A+B)^2/(2K)\le2\pi B$, yielding the stated upper bound. At $m=1$ a single offset already attains this bound. For $m\gt 1$ take $N\gt m^2$ and replace the zero endpoints of the $N-1$ short rises by $-B\sqrt{(N-m^2)/(N-1)}$. Take the remaining rise from $-B$ to $mB$ and choose $B$ so all lengths sum to $2\pi$. Areas again balance and the same majorant argument works. Now $2\pi K/B=m+1+(N-1)(1-\sqrt{(N-m^2)/(N-1)})$ tends to $(m+1)^2/2$.

Thus in this particular common-stiffness model the minimum count falls from $m^2$ at zero temperature to $m+1$ at fixed positive temperature for large $m$, while the optimal useful signal falls from algebraic to Gaussian scale. This compares separately optimized families with arbitrary constant offsets of energy, equivalently arbitrary positive thermal weights at each chosen positive temperature. It makes no assertion that warming one fixed device improves its ratio. The square-count argument is a periodic counterpart of the equal-curvature area bound and is included to hold the physical model fixed across the comparison.

### Scope and physical tests

The stiffness optimization is invariant under a common change of energy and coordinate units. A count of wells requires a specified physical representation. A collection of local quadratic fits away from crossings does not certify the hypothesis. The bounds with variable curvature require control throughout the relevant continuation of each well as stated. In the periodic case the derivative uses phase in radians, with physical current $2e/\hbar$ times that derivative. A check of (C1) needs two full equilibrium extrema and independently specified cut energies. Violation would rule out the stated equilibrium graph with those resources, without selecting a microscopic explanation. A large switching ratio alone would not do so.

At positive temperature $k_{\mathrm{B}}T=1/\beta$ in the energy units used here. The winding sum presumes that changes of winding are sampled in equilibrium. Frozen winding, charging terms, driven dynamics, a distribution of effective temperatures and slow switching of metastable states lie outside Theorem T. Arbitrarily fine tuning, unconstrained auxiliaries and unrestricted static offsets enter its lower bound. No finite-resource accuracy or relaxation time for these auxiliaries is claimed. The integer result counts distinguishable offsets of the common-stiffness Gaussian mixture, not the number of physical Josephson junctions. Neither the large-ratio equivalent nor the example below estimates an experimental switching current.

A concrete finite test uses one cut of energy $M$ and $A=M$. Then (C1) requires $\sqrt{1-s^2}\le s(3\pi/2-\arcsin s)$ for $s=B/M$. In particular $s=1/5$ is excluded, since the left side exceeds $0.97$ and the right side is at most $3\pi/10$. The coarser periodic slope constraint $(1+s)^2\le4\pi s$ permits that value. Thus a cut can rule out responses which pass a curvature-only test. The necessity is conditional on the specified cut and the equilibrium observable.

For instance, at $d=1$ and fixed $\beta M=1$, without a winding element, the optimum at $A/B\ge m$ has $\beta\mathcal A(m)\sim m^3/[2^m m! I_0(1)]$. The ratio of the optimal currents at successive integer targets is asymptotic to $1/(2m)$. Thus a gain in efficiency from $(m-1)/(m+1)$ to $m/(m+2)$ can have a large current cost even when there is no cap on the number of auxiliary arms. All bounds above are proved analytically.

## 参考文献

1. P. Hosur, [Thermodynamic constraints on perfect equilibrium superconducting diodes](https://doi.org/10.1103/p9rp-wc9d), Phys. Rev. B **114**, L020505 (2026). [Author manuscript](https://arxiv.org/abs/2512.21384).
2. R. Seoane Souto, M. Leijnse and C. Schrade, [Josephson Diode Effect in Supercurrent Interferometers](https://doi.org/10.1103/PhysRevLett.129.267702), Phys. Rev. Lett. **129**, 267702 (2022). [Author manuscript](https://arxiv.org/abs/2205.04469).
3. R. Haenel and O. Can, [Superconducting diode from flux biased Josephson junction arrays](https://arxiv.org/abs/2212.02657) (2022 preprint).
4. A. M. Bozkurt, J. Brookman, V. Fatemi and A. R. Akhmerov, [Double-Fourier engineering of Josephson energy-phase relationships applied to diodes](https://doi.org/10.21468/SciPostPhys.15.5.204), SciPost Phys. **15**, 204 (2023). [Author manuscript](https://arxiv.org/abs/2307.04830).
5. J. A. Bert, N. C. Koshnick, H. Bluhm and K. A. Moler, [Fluxoid fluctuations in mesoscopic superconducting rings](https://doi.org/10.1103/PhysRevB.84.134523), Phys. Rev. B **84**, 134523 (2011).
6. D. Dantchev and J. Rudnick, [Manipulation and amplification of the Casimir force through surface fields using helicity](https://doi.org/10.1103/PhysRevE.95.042120), Phys. Rev. E **95**, 042120 (2017).
7. F. Yang, C. Y. Dong, J. A. Robinson and L. Q. Chen, [Superconducting Decoherence and Thermal Quenching of the Josephson Diode Effect in Low-Dimensional Josephson Systems](https://arxiv.org/abs/2602.16242) (2026 author manuscript).
8. S. Ruscheweyh, [Z. Anal. Anwend. **5**, 169–177 (1986), Eq. (6)](https://doi.org/10.4171/ZAA/191).
9. M. A. Dritschel and J. Rovnyak, [The operator Fejér–Riesz theorem](https://arxiv.org/abs/0903.3639) (2009 preprint).
10. Z. Yang and L. Xie, [Frequency-selective Vandermonde decomposition of Toeplitz matrices with applications](https://arxiv.org/abs/1605.02431) (2016 preprint).
11. [Sharp current-resource laws for phase-engineered Josephson diode arrays](https://github.com/LUOLINGc325/EDGE-Public/blob/c436fcbc3bd14225617ca25ab60b2950278678da/papers/josephson-diode-resource-frontier/paper.md), research manuscript, 2026.
12. [Sharp coupling-budget boundary and rigidity in fully stable Josephson arrays](https://github.com/LUOLINGc325/EDGE-Public/blob/c436fcbc3bd14225617ca25ab60b2950278678da/papers/josephson-array-stable-envelope/paper.md), research manuscript, 2026.
13. [Sharp energy costs for nearly ideal Josephson diodes with arbitrary transparency mixtures](https://github.com/LUOLINGc325/EDGE-Public/blob/c436fcbc3bd14225617ca25ab60b2950278678da/papers/josephson-harmonic-frontier/paper.md), research manuscript, 2026.
14. [Physical resource and fabrication-tolerance limits for phase-averaged Josephson rectification](https://github.com/LUOLINGc325/EDGE-Public/blob/c436fcbc3bd14225617ca25ab60b2950278678da/papers/phase-averaged-josephson-spectral-cost/paper.md), research manuscript, 2026.
15. Y. Hamana and H. Matsumoto, [Brownian hitting to spheres](https://doi.org/10.2969/jmsj/91429142), J. Math. Soc. Japan **76**, 1307–1319 (2024). [Author manuscript](https://arxiv.org/abs/2301.03756).

## 文献可得性与查新范围

Comparison uses the cited author versions or accessible article sections, especially the finite-harmonic argument of [1], the interferometer constructions of [2–4], and the equilibrium weights and chain expansions in [5–6]. For [7] we distinguish fluctuation averages of phase harmonics from an exact logarithmic derivative of a phase-integrated partition function. Access to every final publisher PDF and exhaustive priority are not asserted.
