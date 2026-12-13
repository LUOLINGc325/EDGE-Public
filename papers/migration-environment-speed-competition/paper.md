# Environmental speed, optimal growth and competitive exclusion under fixed migration

For readers in parabolic dynamics, stochastic processes and mathematical ecology.

## 摘要

Fix an irreducible migration generator on at least two sites or a reflecting elliptic diffusion on a connected bounded domain. As the speed of an irreducible finite-state Markov environment varies, which sets of speeds sustain a population with logistic crowding? For reversible migration only the empty set, the whole positive axis and initial intervals occur. For every irreversible migration the possibilities are the empty set, the full positive axis and every finite union of bounded relatively open intervals. We realize all compatible contact orders at their endpoints, using arbitrarily weak forcing in two fixed spatial patterns plus a constant. Even on three sites one pattern can be insufficient for weak forcing. In the irreversible case every nonempty finite optimal set for linear growth is realizable too. The converse rests on finiteness of all critical points for nonconstant finite-chain curves at arbitrary amplitude. Given the spatial model, a single trajectory of a chain of unknown rates suffices for eventual almost sure recovery of the critical counts, multiplicities, locations to vanishing error and global ties. Uniform counting is impossible. For periodic or mixing continuous environments under matched mean-square and response bounds, we characterize infinite optimal sets accumulating at zero by bounded local multiplicity in log speed. A positive superposition of retraced pulses enables simultaneous interpolation and splitting of arbitrarily close contacts. The condition on response has a two-time correlation test for weak profiles. At matched temporal roughness alone, arbitrarily large finite groups can instead tie exactly for the global optimum in successively slower windows.

In finite space the dimension of the product of the two centered spaces bounds weak-signal level counts. On a fixed three-site cycle the state cost of $K$ tied maxima grows linearly in $K$. Reciprocal competition changes even the reversible case. Under identical migration, matched temporal means and variances at every site and just one spatial pattern, we prescribe both species' entire exclusion sets as arbitrary disjoint compact finite unions of intervals and isolated points. The forcing is periodic, competition sufficiently close to neutrality, and the conclusion concerns global attraction including at critical contacts.

## 精确命题

Let $\Omega$ be a bounded connected smooth domain. Fix real smooth coefficients on its closure with $D$ symmetric uniformly positive and
$$
L=\operatorname{div}(D\nabla)+b\cdot\nabla,\qquad \nu\cdot D\nabla u=0 .
$$
Assume a smooth strictly positive stationary probability density $\rho$, and put $\pi=\rho\,dx$. Irreversibility means failure of self-adjointness on $L^2(\pi)$. For a jointly measurable stationary ergodic bounded potential $V$ consider
$$
u_t=Lu+V(\omega t,\cdot)u,\qquad
\Lambda(\omega)=\lim_{t\to\infty}t^{-1}\log\|U_\omega(t,0)\|_{\infty\to\infty}.
$$
The limit is almost sure for each fixed $\omega>0$. A uniform initial phase is understood in the periodic case. Time-Lipschitz profiles below are interpreted up to spatial null sets. In the optimization problem we seek equality of sets $\arg\max_{\omega>0}\Lambda(\omega)=E$, including exclusion of every speed outside $E$.

## 正文

### 1. Results and context

**Guide to the results.** The main results are Theorems 7 and 10–16. The following distinctions matter.

* Theorems 7, 11 and 15 start with a given pair of generators. Finiteness in Theorem 7 allows arbitrary amplitudes. The explicit degree bound in Theorem 15 uses smallness after a static change of ground state.
* Theorems 10 and 13 fix migration and allow the environmental generator to be chosen. Theorem 14 allows the positions of entire groups to be chosen. The exact constructions can use new coefficients at different operating amplitudes.
* Theorem 16 returns to a periodic clock. It fixes migration and even a single common spatial pattern. The competition coefficient is chosen on the weak-competition side of neutrality, depending on the two requested exclusion sets and the contact orders.

Section 17 quantifies the number of possible contacts at fixed complexity. Section 18 treats a coupled system. For instance, one species can lose exactly on $[1,2]\cup\{5\}$ and the other exactly on $[3,4]$, with coexistence everywhere else. Both can grow alone at every speed and have the very same migration and temporal variances. This is possible even under reversible migration, when either isolated exponent is nonincreasing. Sections 2–14 first develop the reflecting diffusion case. Section 15 proves a reversibility dichotomy in both finite and continuous space. Section 16 tests the infinite classification from correlations and constructs arbitrarily dense groups beyond its range. There are three questions. Which speed sets are possible? Can they be identified from one given environment? Which of them matter for an actual density with competition for resources?

With irreversible migration, for example, the speeds $(0,1)\cup(1,2)\cup(3,4)$ can be exactly the speeds giving positive long-run mean biomass. At $1$ the growth rate may touch zero to any prescribed even order, while at $2,3,4$ it may cross to any prescribed odd orders. The spatial diffusion, drift and crowding coefficient can all be fixed in advance. By comparison, in reversible migration a population cannot persist over $(3,4)$ alone. Even for irreversible migration the number of spatial patterns matters. Two fixed real patterns always suffice for the finite diagrams, whereas a single weak pattern fails for an open family on three sites (Proposition 13a). For another example, all $e^{-3j}$ and $e^{-3j-1/j}$, $j\ge1$, can tie for the global optimum with no other winners. Section 12 treats such coalescing pairs, including independent small displacements. Section 13 distinguishes eventual recovery of every tie for each finite-chain input from a uniform decision after finitely many observations. Section 14 proves the biomass conclusions.

**Optimal speeds.** For any given irreversible diffusion every nonempty finite set of positive speeds can be the entire optimal set under finite-state Markov switching, yet a nonconstant curve from such a clock has only finitely many critical speeds. Periodic or continuously moving random clocks admit even infinite optimal sets. We start with widely separated targets to retain stronger temporal regularity.

**Theorem 1 (exact synthesis).** Fix an irreversible $L$ as above and $0 < \alpha < 1$. There exists $R>1$ depending only on $L,\alpha$ such that for every nonempty finite or infinite list
$$
E=\{\omega_1,\omega_2,\ldots\},\qquad \omega_1>0,\quad 0 < \omega_{j+1}\le\omega_j/R ,
$$
the desired equality holds separately for a periodic potential and for a stationary mixing regenerative potential. The latter is an observable of a continuous-state Markov process. The maximizers satisfy $\Lambda''(\omega_j) < 0$. Potentials are spatially smooth, supported in a common compact subset of the interior, centered in space at each environmental time and centered in the stationary environment at each spatial point. They can be made arbitrarily small in the uniform temporal $C^\alpha$ norm with values in any given spatial $C^k$. The fast limit is zero and the slow limit positive.

* For a finite list, the common maximum strictly exceeds both limits. The temporal paths can be smooth. A third realization uses a stationary finite directed Markov cycle with small spatially smooth potentials, without temporal continuity.
* For an infinite list, one single forcing realizes the whole list. The common maximum necessarily equals the slow limit. The clock in the random assertion has a continuously moving phase and random holding times. We make no finite-state assertion for an infinite list.

In particular one can prescribe exactly any positive finite number of global optima and also obtain countably many. The construction actually sets the values relative to the slow limit and the first derivatives separately at all the designated speeds. It does not rule out lower local maxima.

**Theorem 2 (obstruction for fixed profiles).** Write $C=(-L)^{-1}$ on centered functions. Suppose
$$
\langle v,C^3v\rangle_\pi>0\quad\text{for every nonzero real centered }v. \tag{1}
$$
For every fixed spatially centered periodic profile $r$, Lipschitz in time in spatial sup norm and nonconstant in time as an $H$-valued map, the speeds maximizing growth for $V=\epsilon r$ cannot accumulate at zero for any sufficiently small nonzero $\epsilon$, with threshold depending on $r$. Condition (1) holds for some irreversible reflecting diffusions. In contrast, for each $\alpha < 1$ the construction in Theorem 1 also gives a **fixed** $C^\alpha$ profile with infinitely many strict local maxima above both limits simultaneously for all sufficiently small nonzero amplitudes (Corollary 6). These last peaks need not be equal or global. In Theorem 2 even local maxima cannot accumulate at zero.

Liu and Lou [10] study two-parameter level sets. Oriented cancellation of slow geometric corrections has antecedents in population dynamics [11]. Analyticity via dependence on transition probabilities appears for positive random matrix products in Peres [12]. High-rate invariant-measure expansions for Markov-modulated ODEs are treated in [13] and finite-dimensional growth coefficients in [2]. Our finiteness proof needs derivative control on both ends for a reflecting PDE even with boundary-incompatible potentials. The synthesis proof uses a weighted remainder and a positive superposition on log scales.

The distinction between a prescribed maximum set and a count of peaks matters. A count of strict local maxima can survive a small perturbation even if only one is globally optimal. An absolute error, however small, can hide all but finitely many of a sequence of gains tending to zero.

Liu, Lou, Peng and Zhou [1] prove frequency monotonicity in symmetric or suitably symmetrizable periodic parabolic settings. Monmarché, Schreiber and Strickler [2] analyze slow and fast switching and intermediate benefits in patch systems. In particular the finite-dimensional fast coefficient, its sign and variance mechanism for varying diagonal growth in [2, Theorem 3(1), Proposition 7 and (28)] are prior results. The frequency-reduction manuscript [3, §§5,7,8,10 and Appendix B] gives the resolvent witness, reversibility results and a question about the number and location of optima for a prescribed environment. Lawley, Mattingly and Reed [4, final block construction, Example 3.4 in the Duke manuscript] already give arbitrarily many stability transitions by rescaling independent blocks of a switched ODE. Cappelletti, Howells and Xu [19, Proposition 42] obtain arbitrarily many stability changes with separately chosen extreme regimes in switching stochastic reaction networks. Bai, He and Ni [5, Proposition 3.2] control principal modes and parameter derivatives at large spatial diffusion in a nonlinear competition study. We vary only environmental speed, keeping the spatial operator fixed.

Earlier work [6,7] gives separated finite local peaks for finite migration and a one-peak witness for reflecting transport. We also take as prior the finite multiplicity construction for quenched cyclic switching [8]. We reuse its mass normalization below with proof. For the direct problem §13 is restricted to finite chains. For the inverse problem we ask which **entire optimal sets** can occur. A fixed gap ratio independent of cardinality, exact positioning, the infinite case and the temporal regularity issue require additional control at small speeds.

In the nonlinear application, time-averaging inequalities and random scalar growth alternatives have substantial precedents [14,15]. Two-parameter level topology and its biological consequences occur in [10], and system-level classifications in [18]. Simulation of stochastic growth sensitivities is studied in [16]. Grouping for interpolation has classical counterparts in holomorphic trace theory [17]. Our interpolation has the additional constraint that the function must be the growth exponent of the fixed spatial equation, with control of the sign everywhere outside the interpolation regions.

### 2. Growth as a causal response

Put $H=L^2_0(\pi)$ (complexified when needed), $P$ the centering projection, $A=-L$ on $H$, $T(t)=e^{-tA}$. The stationary current $\rho b-D\nabla\rho$ is divergence free and tangent to the boundary by stationarity and integration by parts. The current term in the form is skew, bounded by a constant times $\|f\|_2\|\nabla f\|_2$ on the diagonal. The real part is the diffusion energy and dominates $\gamma\|f\|_2^2$ for some $\gamma>0$ by Poincaré. The closed sectorial form on centered $H^1$ gives the conormal operator with compact inverse. The rotated forms for small angles retain half the lower bound. Hence for $w$ in a narrow sector around the positive ray, and $u>0$,
$$
K_w(u)=w^{-1}T(u/w),\qquad
\|K_w(u)\|\le c_0 |w|^{-1}e^{-c_1u/|w|}.
\tag{2}
$$
We use the sectorial form and analytic semigroup theorems [9]. Also $\|(A+i s)^{-1}\|\le c/(1+|s|)$ for real $s$, by the numerical range sector and coercivity. Constants denoted by $c$ may change.

Let $V=\epsilon r$ with uniformly bounded, spatially centered real $r$. Use environmental time $x$ and the bilinear integral pairing $(\ ,\ )$ for analytic formulas. Use bounded strongly measurable $H$-valued maps with the actual supremum norm so evaluation is defined. For any bounded measurable input history set
$$
F_p(y)=p+P(py)-(p,y)y,\qquad
Y(x)=\epsilon\int_0^\infty K_w(u)F_{r(x-u)}(Y(x-u))\,du .
\tag{3}
$$
On the unit ball of bounded $H$-valued maps both the bound and the Lipschitz constant of $F_p$ are at most $3\|p\|_\infty$. For $|\epsilon|$ small, (2) gives contraction with constant at most $1/2$ and $\|Y\|_\infty\le c|\epsilon|\|r\|_\infty$. Picard iteration gives joint holomorphy in $\epsilon,w$ on this disk and sector. Indeed the kernels are holomorphic in the integrable operator norm by local exponential domination and Cauchy's formula. We never translate a path by complex time.

At real $w=\omega$ and real amplitude, start from $u(0)=1$ and put $m=\int u\,d\pi$. Then $u/m-1$ solves (3) with the past cut off at time zero, by variation of constants, and $(\log m)'=\epsilon(r,u/m-1)$ in physical time. The unit ball is invariant by the integral bound up to first exit. Solutions from zero and from the full past converge exponentially in physical time by convolution with the exponential in (2) and Gronwall. Positivity gives the operator norm by evaluating on $1$. It lies between $m(t)$ and a constant times $m(t)$ for $t\ge1$ by comparison over the last unit interval, the bounded heat kernel at time one for smooth uniformly elliptic reflection, and $m(t-1)\le e^{\|V\|_\infty}m(t)$. Here one can also use the positive-time $L^1$ to $L^\infty$ smoothing from the bounded-domain Sobolev inequality and the energy identity for the semigroup and its adjoint. Indeed the Nash inequality $\|f\|_2^{2+4/d}\le c(\|\nabla f\|_2^2+\|f\|_2^2)\|f\|_1^{4/d}$ applied to $e^{-t}T_{\mathrm{full}}(t)f$ gives $1$ to $2$ smoothing by integrating the differential inequality for its squared norm. Apply the adjoint bound and split time one in half. Thus stationarity and ergodicity give
$$
\Lambda(w)=\epsilon\,\mathbb E(r(0),Y(0)),\qquad
B(w)=\lim_{\epsilon\to0}\Lambda(w)/\epsilon^2
=\mathbb E\int_0^\infty(r(0),K_w(u)r(-u))\,du . \tag{4}
$$
These formulas define holomorphic extensions, with error $O(|\epsilon|)$ after division by $\epsilon^2$, uniformly in the sector. At a constant input $p$ let $y_p=\epsilon C F_p(y_p)$ be the small fixed point, and $\ell(p)=\epsilon(p,y_p)$. For paths continuous at zero almost surely the slow limit is $\Lambda_0=\mathbb E\ell(r(0))$. In fact subtract the frozen equation in (3) on the real axis, use stationarity to absorb the contraction term in mean norm, then use dominated convergence on $r(-wt)-r(0)$ and $y_{r(-wt)}-y_{r(0)}$. The quadratic slow coefficient is $\mathbb E(r,Cr)>0$ for nonzero input by coercivity. For paths with a bounded primitive taking values in a fixed finite-dimensional subspace of $D(A)$ with bounded graph norm, integration by parts gives $K_w*r=O(1/|w|)$ at the fast end. Use $\|K_w'(u)f\|\le c |w|^{-2}e^{-c_1u/|w|}\|Af\|$ and include the endpoint term. Absorbing the nonlinear term proves the zero fast limit.

### 3. A tunable quadratic contact

Hereafter $m(s)=\min(s^2,1)$ for real $s\ge0$. For a complex centered spatial mode $z$, define
$$
\beta_z(s)=\tfrac12\operatorname{Re}\langle z,(A+is)^{-1}z\rangle_\pi .
$$
The inner product here is sesquilinear, linear in the second variable. For complex $s$ use the analytic extension obtained by averaging the scalar resolvent expression with its reflected conjugate, retaining the outer factor $1/2$. The sector may be narrowed throughout. For $s=t+i\delta$, $|\delta|\le c|t|$ with small $c$, the formula $R(s)=R(t)(I-\delta R(t))^{-1}$ for $R(t)=(A+it)^{-1}$ extends the real bound into both sectors. By (4), $\beta_z$ is the time-averaged coefficient for $\operatorname{Re}(ze^{ix})$. It is positive on the real axis for $z\ne0$ and tends to zero at either infinity.

There is a smooth compactly supported centered $z$ with $\beta_z'(0)>0$. Otherwise conjugation and polarization force $C^2$ to be self-adjoint since the derivative is $\operatorname{Im}\langle z,C^2 z\rangle/2$. Compact self-adjoint $C^2$ would decompose $H$ into nonzero eigenspaces since it is injective. On each, the invariant restriction of $C$ has spectrum in the open right half-plane, and square a nonzero real scalar. The scalar must be positive and the simple roots force the positive scalar square root. Thus $C$ would be self-adjoint, contrary to hypothesis. Compactly supported test functions are dense after subtracting the mean times a fixed interior bump of integral one.

**Lemma 3.** There is also a real smooth compactly supported centered $v$ such that
$$
D_0(s)=\beta_v(0)-\beta_v(s)\asymp m(s),\qquad s>0 .
\tag{5}
$$

*Proof.* Choose an interior point $x_0$, unit vector $e$, and localized real oscillations $f_n$ given by a fixed nonzero smooth bump at radius $n^{-1/2}$ times $\cos(n e\cdot(x-x_0))$, normalized in $L^2(\pi)$. Put $\lambda=n^2 e^\top D(x_0)e$. For $k=1,\ldots,4$, $\|A^k f_n/\lambda^k-f_n\|_2=O(n^{-1/2})$, using the full differential expression before centering. Indeed the leading terms differentiating only the oscillation have multiplier $(n^2 e^\top D(x)e)^k$. A cutoff derivative costs at most $n^{1/2}$ in place of $n$, lower-order terms lose at least one power, and the leading coefficient varies by $O(n^{-1/2})$. The rescaled squared cosine has average tending to $1/2$ against the bump squared, so normalization preserves these bounds. The mean of $f_n$ tends to zero by localization. For $v=A^3 f_n/\lambda^3$, stationarity centers $v$ and $\lambda^j C^j v=f_n+o(1)$ for $0\le j\le3$, with the constant projected out for $j=3$.

Set $s=\lambda t$, $t>0$. For $t\ge1$,
$\lambda(A+i\lambda t)^{-1}v=v/(1+it)+o(1)$ uniformly by the resolvent bound and $\|(A-\lambda)v\|=o(\lambda)$. For $0 < t\le1$ the identity
$$
C-(A+is)^{-1}=isC^2+s^2(I+isC)^{-1} C^3
$$
eliminates the linear term upon taking the real quadratic form. The operators $(I+isC)^{-1}=I-is(A+is)^{-1}$ are uniformly bounded and $(I+i\lambda t C)^{-1}v=v/(1+it)+o(1)$ by $\lambda Cv=v+o(1)$. Hence $2\lambda D_0(\lambda t)=t^2/(1+t^2)+o(1)m(t)$ uniformly. Fix a sufficiently large $n$. This proves (5). In particular $D_0$ has a positive quadratic coefficient at zero. At infinity it tends to $d=\beta_v(0)>0$, with convergence in two derivatives on compact subintervals after dilation $D_0(Ms)$, $M\to\infty$, by the sector estimate. $\square$

Choose $K$ large and fixed. The excess
$$
F(s)=\beta_z(s)-\beta_z(0)+K^{-1}\big(\beta_z(-Ks)-\beta_z(0)\big)
$$
has $F'(0)=0$, is positive somewhere by the initial increase of $\beta_z$, and has a negative limit at infinity. We construct
$$
G_a(s)=F(s)-bD_0(ls)-aD_0(Ms),\qquad a\approx a_*>0 ,
\tag{6}
$$
with $b,l,M>0$, so $G_{a_*}$ has just one zero $s_*>0$ on the positive axis, a nondegenerate maximum, and is negative elsewhere. Outside any open neighborhood of $s_*$, $G_{a_*}\le-c m(s)$ with $c>0$ depending on that neighborhood.

To see this, maximize $(F-bD_0(l\,\cdot))/D_0(M\,\cdot)$. For $0\le b\le b_0$ small and $M$ large the maximum is uniformly positive and restricted to the interior of a fixed compact interval $I\subset(0,\infty)$. Indeed near zero $F=O(s^2)$ and (5) bounds the positive part of the ratio by $c(s^2+M^{-2})$, while the numerator is negative at infinity. Take $l$ small enough that $D_0(ls)$ has positive derivative on $I$, then $M$ large enough that $y=D_0(ls)/D_0(Ms)$ still has positive derivative there. The ratio becomes $h(y)-by$ with $h=F/D_0(M\,\cdot)$ in this coordinate. For all but a null set of $b$, critical points are nondegenerate by Sard's theorem applied to $h'$. For all but a null set the maximum is unique, since different maximizing $y$ give distinct subgradients of the convex maximum as a function of $b$. Choose such a $b>0$, and let $a_*$ be the maximum. The strict gap outside a neighborhood follows from the same endpoint bounds and compactness. This proves the assertion.

### 4. Retracing and control of the slow remainder

We first justify a local estimate, including for complex speed, so that speed derivatives can be controlled on all scales. For a smooth compact temporal input $p$ in a fixed finite-dimensional spatial test space, integrate $(p,Y)/\epsilon$ over the line, subtracting the integrated frozen density $(p,y_p)/\epsilon$. Denote the result by $J_\epsilon(p,w)$, using analytic continuation at zero amplitude. A path composed of excursions from zero each followed by the same excursion in reverse, at any constant multiple of the forward speed, will be called retraced. We include in this definition any additional straight-line segments $p(x)=q(x)v$ starting and ending at zero, since a one-form on such a line integrates as a scalar primitive difference even if the speeds vary.

**Lemma 4.** For retraced $p$ supported in a fixed interval, with bounded $C^2$ norm,
$$
|J_\epsilon(p,w)|\le c\,m(|w|),\qquad
|J_\epsilon(p,w)-J_0(p,w)|\le c|\epsilon|\,m(|w|).
\tag{7}
$$

*Proof.* Write $y(x)=y_{p(x)}$ and $B(x)=\partial_y F_{p(x)}(y(x))$. The frozen equation and its differentiated contraction give $\|y\|_{C^2}=O(|\epsilon|)$. Put
$$
h=-(I-\epsilon CB)^{-1}C y'.
$$
This is pointwise in $x$, is $O(|\epsilon|)$ in $C^1$, and depends linearly on $p'$ at fixed $p$. Inserting $y+wh$ into (3) leaves sup residual $O(|\epsilon|\,|w|^2)$ for $|w|\le1$. Indeed the first two kernel moments are $C,wC^2$ by semigroup integration or analytic continuation, the absolute second moment is $O(|w|^2)$, and the linear coefficient on the right is $-Cy'+\epsilon CBh=h$. Shrink the amplitude disk so $y+wh$ remains in the ball for $|w|\le1$. Contraction bounds the error by twice the residual. The integrated linear term vanishes because $(p,h)dx$ is a one-form in $p$ integrated on retraced paths. For larger speeds use boundedness. Cauchy's estimate in $\epsilon$ on a smaller fixed disk gives the second assertion. $\square$

**Realizing (6) with compact pulses.** We describe the approximation including the norm of its error. For every $\delta>0$ there is a family of real smooth pulses $p_a$ supported in a fixed interval $[0,T]$, continuous in $a$ near $a_*$, and a constant $H_*>0$ such that $\int p_a=0$, all are retraced in the sense of Lemma 4, and in the sector
$$
|J_0(p_a,w)/H_*-G_a(w)|\le\delta\,m(|w|).
\tag{8}
$$
Use a long train $\operatorname{Re}(ze^{ix})$ of length $P=2\pi N$ with a smooth cutoff to zero on unit end strips, followed by its exact reversal at speed $K$. Append two real cosine trains in mode $v$ of length $P$ each with frequencies $l,M$ and coefficients $\sqrt b,\sqrt a$, cut off the same way. They follow straight lines in the space of inputs and return to zero. Repeat the entire construction with opposite sign, and take $H_*=2P$. These functions and their first three derivatives are bounded independently of $N$. Their primitives are bounded independently of $N$ in the graph norm by integrating the nonzero frequencies, including at the finitely many end strips.

Here are details of uniformity in (8). On compact speed annuli, replacing each train by its uncut continuation into the past incurs integrated error $O(1+|w|)$ per train, by the exponential tail in (2) and the bounded end strips. The integral of each harmonic product equals length times its period mean plus a bounded endpoint error on these annuli. At large $|w|$ the unfrozen integrals divided by $2P$ are $O(1/|w|)$ by the primitive estimate, and the frozen averages converge with error $O(1/P)$. At small $|w|$, Taylor-expand $p(x-u)$ in the quadratic convolution through order two. The integrated constant cancels, the linear term vanishes by retracing, and the quadratic coefficient is $\int(p,C^3p'')\,dx/(2P)$. This converges to the coefficient of (6) by the same harmonic averaging. The remainder after normalization is uniformly $O(|w|^3)$ by (2). These three estimates, uniform for $a$ in a small compact neighborhood, prove (8). They also explain why an absolute error alone would not suffice.

### 5. Separating pulses without losing small peaks

We normalize $\omega_1=1$ temporarily, writing $u_j=\omega_j/\omega_1$. Fix $0 < \eta < 1$ such that $p=2\alpha+\eta < 2$. Let
$$
n_j=\lceil u_j^{\eta-1}\rceil,\qquad
W_j=n_j u_j^{1+2\alpha},\qquad
u_j^p\le W_j\le2u_j^p .
$$
For each $j$ take $n_j$ copies of a pulse of duration $T t_j$, with independently adjustable parameters per **group** $a_j$ near $a_*$ and $q_j$ near $1$:
$$
t_j=u_j/(s_*q_j),\qquad
r_j(x)=u_j^\alpha\sqrt{s_*q_j}\ p_{a_j}(x/t_j).
\tag{9}
$$
Thus the quadratic integral of a single isolated copy has scale $u_j^{1+2\alpha}$ and argument $s_*q_j w/u_j$. Allocate fixed slots in increasing index order with zero guards of length at least $G u_j$ on each side of each pulse, where $G$ is a large constant. Slot lengths $(2G+cT)u_j$ with $c>\max 1/(s_*q_j)$ suffice. Their sum is finite since $n_j u_j\le2u_j^\eta$. Place a zero interval of length one at the end of the resulting block, whose total length we denote by $B_*$. The endpoints and any accumulation point have value zero. Rescaling each smooth pulse and using the zero boundary values across slots shows uniform $C^\alpha$ continuity: for different slots bound each value by a constant times distance to its own boundary to power $\alpha$. This holds in every fixed spatial $C^k$.

Repeat the block periodically, or traverse it at speed one and wait at its end for a fresh independent exponential time of mean one before restarting. In the second case the phase on $[0,B_*]$ is Markov. Its invariant law is length measure on the moving part plus a unit atom at the holding point, divided by $B_*+1$, by the renewal reward formula (equivalently balance the unit flux with the departure rate at the atom). Every start has probability at least $e^{-B_*}$ to be at that atom at time $B_*$, giving mixing by the common-atom coupling. Take the stationary two-sided version. Let $D_*$ be $B_*$ or $B_*+1$, respectively. The clock laws and slot boundaries do not depend on the adjustable parameters. A sum over pulses integrated in one block gives $D_*$ times the expectation of a function of the current phase supported in the pulses. All paths have bounded spatial graph-norm primitives by the zero pulse integrals.

**Lemma 5 (weighted separation).** Define
$$
\mathcal H(w)=\frac{D_*}{H_*}\frac{\Lambda(w)-\Lambda_0}{\epsilon^2},
\qquad
S(w)=\sum_j W_j m(|w|/u_j).
$$
Given any $\kappa>0$, the pulse accuracy, guard length and positive upper bound for $|\epsilon|$ can be chosen in that order so that throughout a fixed narrow sector,
$$
\left|\mathcal H(w)-\sum_j W_j G_{a_j}(s_*q_j w/u_j)\right|
\le \kappa S(w).
\tag{10}
$$
The constants are uniform for the indicated parameter boxes, $R\ge2$, all list lengths and both clocks. The same estimate with an enlarged constant depending only on derivative order holds on the positive axis after one or two applications of $w\partial_w$ to the difference.

*Proof.* Treat each pulse first with zero past before its start. Rescale (3) to its own coordinates. Its effective amplitude is $\epsilon u_j^\alpha\sqrt{s_*q_j}$ and its speed $w/t_j$. Equations (7)–(9), including the Jacobian $t_j$, give total error at most $(c\delta+c_\delta|\epsilon|) S(w)$ after normalization. In this expression $c$ depends on the parameter boxes and $s_*$ but not the chosen pulse length. The frozen terms are exactly additive.

We detail the estimate for the remaining interactions. Write $h=|w|$, $s_j=h/u_j$. At a point in a pulse subtract from the full solution the solution with only that pulse present. For the latter use zero input everywhere outside that occurrence. By (2)–(3) their norm difference divided by $|\epsilon|$ is at most
$$
c\int_0^\infty h^{-1} e^{-c'v/h}
    \|r(x-v)\|_\infty\,{\mathbf{1}}_{\{\text{different occurrence}\}}\,dv .
\tag{11}
$$
Indeed the inhomogeneous term uses the difference of inputs and boundedness of $Y$. The iterated Lipschitz kernel has factor $c|\epsilon|$ at each convolution, and summing the exponential convolution series only reduces the decay exponent by $c|\epsilon|$. The same bound holds on a fixed small complex amplitude disk. Multiply by the norm of the current input and take expectation. For two different pulses of indices $i,j$ the distance is at least $G(u_i+u_j)$, including across a block boundary. Reserve half the exponential for this distance. By $2ab\le a^2+b^2$, stationarity and integration of the remaining exponential, the absolute interaction in the normalization of (10) is bounded by
$$
c_\delta\sum_j W_j e^{-c''G/s_j}.
\tag{12}
$$
The estimate uses $D_*\mathbb E[{\mathbf{1}}_{j}\|r\|_\infty^2]\le c_\delta W_j$ for the group indicator. Thus it applies equally to infinitely many occurrences and random waiting times. Since the interaction extends analytically across $\epsilon=0$, its difference from its quadratic-response value is bounded by $c_\delta|\epsilon| S(w)$ by Cauchy's estimate, for $G\ge1$.

For the quadratic interaction itself split the groups at $s_j=H$, $H>1$. Terms with at least one $s_j\le H$ satisfy (12) with an additional factor $e^{-c'''G/H}$ by reserving another fraction of the exponential and reducing $c''$. For pairs with both $s_j>H$, restrict the input to these fast groups. Its primitive $P_f$ resetting to zero at each pulse end satisfies
$$
D_*\mathbb E\big(\|P_f\|_2^2+\|AP_f\|_2^2\big)
\le c_\delta\sum_{s_j>H}W_j u_j^2 .
$$
Integration by parts in $K_w*r_f$ bounds its stationary $L^2$ norm by $c/h$ times the graph-norm $L^2$ size of $P_f$, using (2), the endpoint term and Minkowski's inequality. Pair with $r_f$ and use $u_j < h/H$ to obtain the bound $c_\delta H^{-1}\sum_{s_j>H}W_j$ after normalization. The isolated contributions to subtract obey the same bound, using the individual primitive on the whole line and ordinary time $L^2$ in place of stationary $L^2$. Thus choose $\delta$ small, then $H$ large, $G$ large, and finally $|\epsilon|$ small. Differentiation follows from Cauchy's estimates on circles of radius a fixed fraction of the speed, where $S$ changes by at most a constant factor. $\square$

### 6. Simultaneous interpolation and global exclusion

Write $g_{a,q}(x)=G_a(s_* q x)$, $D_x=x\partial_x$, $g=g_{a_*,1}$. On small fixed parameter boxes, $|D_x^k g_{a,q}(x)|\le C m(x)$ for $k=0,1,2$ by (6), its zero initial slope, and sector bounds. At the central parameters $g(1)=D_xg(1)=0$ and $D_x^2g(1) < 0$. The map
$$
(a,q)\longmapsto\big(g_{a,q}(1),D_xg_{a,q}(1)\big)
$$
has triangular derivative with diagonal entries $-D_0(Ms_*)$ and $D_x^2g(1)$, both negative. Use the two outputs as local coordinates $(y,z)$, and fix a sufficiently small closed square $[-d_*,d_*]^2$ in those coordinates. More precisely first choose a short log interval $|\log x|\le b_*$ with strictly negative second log derivative, then shrink the square so that throughout it
$$
D_x^2 g_{a,q}(x)\le-c_*\quad (|\log x|\le b_*),\qquad
g_{a,q}(x)\le-c_* m(x)\quad (|\log x|\ge b_*)
\tag{13}
$$
for some $c_*>0$. The second assertion follows from the weighted gap after (6) and uniform weighted continuity in parameters.

Inside window $j$, $|\log(\omega/u_j)|\le b_*$, the relative weight of all other groups is bounded by
$$
\sum_{i\ne j} W_i m(\omega/u_i)/W_j
\le 2 e^{2b_*}\sum_{k\ge1} R^{-k(2-p)}
      +2\sum_{k\ge1} R^{-kp} .
\tag{14}
$$
The first sum is for larger speeds $u_i$, the second for smaller ones. Choose $R$ large for disjoint windows and small (14), and $\kappa$ small in (10). Thus in window $j$, $\mathcal H/W_j$ and its first two log derivatives differ from the corresponding $g_{a_j,q_j}(\omega/u_j)$ and derivatives by less than $\min(d_*/8,c_*/2)$. Outside all windows $\mathcal H\le-(c_*-\kappa)S < 0$. All choices are independent of the list length.

Set $h_*=0$ for an infinite list, and $h_*=(d_*/4)\min_j W_j$ for a finite one. Impose
$$
\mathcal H(u_j)=h_*,\qquad (w\partial_w)\mathcal H(u_j)=0 .
\tag{15}
$$
Divide the residuals by $W_j$. Each has strictly opposite signs on the corresponding opposite faces of its coordinate square. The residuals are continuous in the product topology: the clocks are fixed, convergence of parameters gives uniform convergence of inputs by the $O(u_j^\alpha)$ tails, and (3) and Cauchy's formula give convergence of values and derivatives. For a finite list the Poincaré–Miranda theorem gives (15). Equivalently, subtract the residual vector from the coordinate vector and project onto the box. Brouwer gives a fixed point, and the face signs exclude a boundary fixed point. For an infinite list, solve the first $n$ pairs with all remaining coordinates zero. Diagonal subsequence compactness and continuity give a simultaneous solution. Strict concavity of $t\mapsto\mathcal H(e^t)$ in each window gives its unique maximum exactly at $u_j$. Together with the exterior estimate this proves global equality and nondegeneracy. Formula (4) and the slow and fast limits complete the endpoint assertions. The slow quadratic coefficient is bounded below uniformly in the parameter choices for a given list by the nonzero first train and compactness, so the amplitude can be taken small before interpolation. To undo normalization replace $r(x)$ by $r(x/\omega_1)$, stretching the clock times accordingly. This proves the periodic and regenerative parts of Theorem 1.

**Corollary 6.** For either of these clocks there is also one profile independent of $\epsilon$ realizing strict local maxima above both endpoints in every window for all sufficiently small nonzero amplitudes, even for an infinite list.

Indeed fix $(y_j,z_j)=(d_*/2,0)$ in all groups. At their centers the normalized excesses $\mathcal H(u_j)/W_j$ exceed $3d_*/8$, the window boundary values are negative by (13) and (10), and the second log derivatives inside are strictly negative. All estimates are uniform. The physical gains relative to the slow limit are at least a fixed positive multiple of $\epsilon^2 W_j$. This argument does not use equalization.

### 7. Finite lists with a finite-state Markov environment

Use the finite periodic family in §§5–6, before the parameters are chosen. For the finite list the positive target $h_*$ gives uniform exterior slack even as $\omega$ tends to zero. We show how to recover (15) by reselecting the parameters for a single finite cycle. Mere approximation of an equal-height curve would not give equality.

First take the limit at zero amplitude of the normalized periodic excess. Inequality (10), the face inequalities, negative curvature and the exterior bound still hold with the same margins. Approximate the periodic input by a finite Fourier sum uniformly across the compact parameter box, retaining zero mean. This is possible by uniform smoothness for this finite list. By (2) and (4), uniform approximation in spatial sup norm gives uniform approximation of quadratic response throughout the sector and at the slow limit. All retained coefficients are continuous in the coordinates.

Take $m$ equally spaced states over period $B_*$, with jump rate $m/B_*$ forward in environmental time, and use the values of the Fourier sum on those states. For $m$ exceeding twice its degree there is neither aliasing nor a constant component. For each nonzero harmonic $k$, conditioning on the current state gives the past multiplier $\exp(-u\zeta_{m,k})$ with
$$
\zeta_{m,k}=(m/B_*)(1-e^{-2\pi i k/m})\longrightarrow 2\pi i k/B_* .
$$
Integration and spatial pairing in (4) replace each periodic resolvent $(A+2\pi i k w/B_*)^{-1}$ by $(A+w\zeta_{m,k})^{-1}$. Orthogonality preserves the slow coefficient. The tilted resolvents have norm at most $c_k/(1+|w|)$ on a slightly smaller sector, uniformly for large $m$, by the resolvent identity and the bound of §2. Thus convergence is uniform even at both ends by a second use of the identity. Cauchy estimates transfer it to the first two log derivatives.

Now choose a small nonzero amplitude. The $O(|\epsilon|)$ remainder in (4) and its two log derivatives is uniform over the parameter box, also for this chain. The slow formula holds since a stationary path has almost surely no jump at zero. The fast limit is zero: for $Z=K_\omega*r$ the finite centered chain gives
$$
\mathbb E\|Z\|^2\le c\int_0^\infty\int_0^\infty
 e^{-\gamma(t+s)}e^{-c_m\omega|t-s|}\,dt\,ds\longrightarrow0
$$
by conditioning on the nearer past state and exponential mixing of the reversed chain. Absorb the nonlinear term of (3) in mean norm. The slow limit is positive by the nonzero quadratic slow coefficient. With normalization $B_*/H_*$, the total perturbation in values and log derivatives can be made smaller than $h_*/2$ and arbitrarily small compared with $\min W_j$ times the strict face and curvature margins. The exterior is then strictly below $h_*$. The same box argument imposes (15) on the exact chain exponent. The common excess is $\epsilon^2 H_* h_*/B_*>0$. Rescale the jump rate inversely with $\omega_1$. This proves the remaining assertion of Theorem 1.

### 8. Why the endpoint regularity matters

We prove Theorem 2. Identify the stationary average with period average, denoted by an overbar. Temporal Lipschitz regularity into spatial sup norm implies Lipschitz regularity in the Hilbert space. The following proof differentiates only Hilbert-valued paths almost everywhere. Write $\mathcal K_w$ for convolution by (2), and suppress the time argument in pointwise operations. Set
$$
y=y_r,\quad f=\epsilon F_r(y),\quad
B=\epsilon\partial_y F_r(y),\quad d=Y-y .
$$
The frozen contraction gives Lipschitz bounds $O(|\epsilon|)$ on $y,f,B$ in $H,H,\mathcal L(H)$ respectively. Since $y=Cf$, (2) gives
$$
d=(\mathcal K_w-C)f+\mathcal K_w(Bd)+O(|\epsilon|\|d\|_\infty^2),
\qquad \|d\|_\infty=O(|\epsilon|\,|w|).
$$
The latter estimate follows directly by absorbing the Lipschitz term in (3). Use the bilinear transpose to put $g=(I-CB)^{-\mathsf t}r$, uniformly bounded and Lipschitz in $H$. Then
$$
\overline{(r,d)}
=\overline{(g,(\mathcal K_w-C)f)}
+\overline{(g,(\mathcal K_w-C)(Bd))}
+O(|\epsilon|\|d\|_\infty^2).
$$
In the second term shift the time difference to $g$ to obtain $O(|\epsilon|^2 |w|^2)$. In the first, use $f(x-u)-f(x)=-\int_0^u f'(x-v)\,dv$ and shift $v$ to $g$. Replacing $g(x+v)$ by $g(x)$ costs $O(|\epsilon|\,|w|^2)$ by the absolute second moment. Consequently
$$
(\Lambda(w)-\Lambda_0)/\epsilon^2=w\,a(\epsilon)+O(|w|^2),
\qquad a(\epsilon)=-\epsilon^{-1}\overline{(g,C^2f')}.
\tag{16}
$$
All bounds hold for complex amplitudes in a small disk. The coefficient is analytic across zero, for example as a locally uniform limit of the normalized difference divided by $w$.

At zero amplitude the normalized expression is $B_{\mathrm{quad}}(w)-B_{\mathrm{quad}}(0)$ from (4). A second expansion of the shifted $g=r$ in the integrated difference gives
$$
B_{\mathrm{quad}}(w)-B_{\mathrm{quad}}(0)=w a(0)-w^2 Q+o(|w|^2),\qquad Q=\overline{(r',C^3r')}>0.
$$
Indeed $\|r(\cdot+v)-r-vr'\|_{L^2_x H}=o(v)$ by translation continuity of the derivative, and the second kernel moment is $2w^2C^3$. Exponential domination gives the little-oh uniformly in a smaller sector. Positivity follows from (1) and nonconstancy. Apply Cauchy's estimate in amplitude to the remainder of (16) after subtracting the linear term, then in speed on fixed relative circles. On the positive axis the derivative of the normalized excess is
$$
a(\epsilon)-2Q\omega+o(\omega)+O(|\epsilon|\omega).
$$
For each fixed sufficiently small real nonzero amplitude it has constant nonzero sign near zero, whether or not $a(\epsilon)$ vanishes. This excludes local as well as global accumulation.

For instance take the annulus $1 < r < 2$ with reflecting radial boundary, uniform area law and $L=r^{-1}\partial_r(r\partial_r)+\partial_{\theta\theta}+\sigma\partial_\theta$, $0 < |\sigma| < 1/\sqrt3$. This is the divergence model with radial diffusivity one, tangential diffusivity $r^2$ and rotation drift. Radial Neumann modes times angular harmonics diagonalize $A$ with eigenvalues $\lambda_k+n^2-i\sigma n$, $\lambda_k\ge0$, excluding the constant. Their arguments have absolute value strictly below $\pi/6$, so all inverse cubes have positive real part. The drift is skew and nonzero. This verifies (1) in an irreversible family. $\square$

### 9. Finite-state clocks have only finitely many critical speeds

**Theorem 7.** Let the environment be any irreducible finite continuous-time Markov chain of generator $\omega Q$ and stationary law $\nu$. Allow arbitrary real smooth state potentials $V_i$ on the closure, with no conormal compatibility condition, centering, smallness or irreversibility assumption. Either all differences $V_i-V_j$ are spatial constants and the growth curve is constant, or its derivative has only finitely many zeros on $(0,\infty)$ and is strictly negative for all sufficiently large speeds. In particular, for a fixed irreversible diffusion every nonconstant finite-chain curve has a finite maximizing set (possibly empty), and every positive integer occurs as its cardinality by Theorem 1. We do not assert that every local maximum has equal height.

*Analyticity including zero.* In this proof time is physical. For any switching history let $U$ be the corresponding positive evolution. There are a fixed duration $T_0$ and constants $0 < c < C_0$ such that
$$
c\,\pi(f)\le U(t+T_0,t)f\le C_0\,\pi(f),\qquad f\ge0 .
\tag{17}
$$
Indeed the free semigroup tends to projection onto constants in $L^1$ to $L^\infty$ norm by sandwiching the centered spectral gap between the two smoothing estimates in §2. Compare with constant potentials $\pm\max_i\|V_i\|_\infty$ over a sufficiently long fixed interval.

Consequently histories agreeing on the last $t$ units give normalized terminal states differing by $O(e^{-a t})$ in sup norm, $t\ge T_0$, independently of earlier positive initial data. For a direct proof, normalize both outputs of the first block to mass one. Their ratio is then bounded above and below uniformly. Under a further full block the ratio at each point is an average of its former values with probability weights dominating $c/C_0$ times the same probability measure, namely the previous denominator times $\pi$ divided by its mass, by (17). Its oscillation thus contracts by $1-c/C_0$ without intermediate normalizations. Shorter blocks cannot increase the oscillation. At the end, normalizing again only costs a bounded factor by the ratio lower bound and (17) on the last full block. This constructs a unique stationary normalized direction by starting from $1$ in the infinite past. The almost-sure exponent is the mean instantaneous log mass rate by ergodicity, as in §2. The construction and estimate also apply with a fixed strictly positive smooth bounded weight in the normalization.

Approximate the instantaneous rate at zero by starting from $1$ at $-n$ with integer $n$. The difference between successive approximations is bounded by $c'e^{-a n}$ pathwise, adjusting constants for short times. For $q>\max_i(-Q_{ii})$, generate the chain on $[-n-1,0]$ by a stationary discrete chain with transition $I+Q/q$ at Poisson times of rate $q\omega$. Conditional on the count, the ordered uniform times and discrete chain have no speed dependence. Therefore the expected difference extends to an entire function of $z$ bounded by
$$
c'e^{-a n}\exp\{q(n+1)(|z|-\operatorname{Re}z)\}.
$$
The telescoping series gives a bounded holomorphic extension on $|z|-\operatorname{Re}z < a/(2q)$. This includes zero, and disks of radius $c_2\sqrt{\omega}$ about every sufficiently large positive $\omega$ for fixed small $c_2$. In particular the $k$th derivative is $O_k(\omega^{-k/2})$. At zero the law freezes in the starting state, so the value is the stationary average of frozen principal exponents.

*Fast response.* Put $\bar V=\sum_i\nu_i V_i$, and take the positive principal pair $(\lambda,h)$ of $L+\bar V$. Existence and simplicity follow by compact positive-time smoothing, (17) for the constant potential and the positive compact operator theorem, with regularity by elliptic bootstrapping. The adjoint eigenfunction $h^*$ relative to $\pi$ is also positive and smooth. Normalize $\mu=hh^*\pi$ to mass one. The operator
$$
\mathcal L f=h^{-1}(L+\bar V-\lambda)(hf)
$$
is a reflecting diffusion with invariant law $\mu$, the same diffusion matrix and smooth drift. Write $D_i=V_i-\bar V$ in this proof only, and $\mu f=\int f\,d\mu$. Normalizing $u/h$ to $\mu$-mass one yields a stationary direction $y$ satisfying
$$
\dot y=\mathcal L y+(D_i-\mu(D_i y))y,\qquad
\Lambda-\lambda=\mathbb E\mu(D_i y).
\tag{18}
$$
It is continuous at jumps and bounded above and below by constants independent of speed by (17). On stationary unit intervals $y$ is in $L^2_t H^1$ with time derivative in $L^2_t H^{-1}$ (dual of $H^1$). This follows by the energy identity with bounded reaction, first on each interjump interval, adding the identities using continuity. Expectation and stationarity give
$$
\mathbb E\mu(\nabla y^\top D\nabla y)
=\mathbb E\{\mu(D_i y^2)-\mu(D_i y)\mu(y^2)\}=O(1).
\tag{19}
$$

Here is the averaging estimate used below. For a family $F_i(y)$ with $\sum_i\nu_i F_i(y)=0$ pointwise in $y$, consisting of finite sums of products of $\mu(f y)$ and $\mu(f y^2)$ with smooth coefficients $f$, solve $-Q H=F$ with zero $\nu$-mean on this finite index space. The same polynomial description holds for $H$. Stationarity, the chain compensator and the derivative along (18) give
$$
\omega\mathbb E F_i(y)=\mathbb E\left[\frac{d}{dt}H_i(y)\right]_{\mathrm{flow}}.
\tag{20}
$$
Here the right side means expected continuous drift, with state held fixed in differentiating. One may integrate over a unit interval to obtain this identity. For the linear tests the weak spatial form bounds the derivative by $c_f(1+\|\nabla y\|_2)$, for the quadratic ones by $c_f(1+\|\nabla y\|_2^2)$ using $2fy$ as a test. The latter chain rule follows by time regularization in the energy space, or first working on positive-length interjump intervals and passing to the endpoints. The factors are bounded, so (19) gives $\mathbb E F_i(y)=O(\omega^{-1})$. Apply this to the right side of (19) to conclude
$$
\mathbb E\|y-1\|_{H^1}^2=O(\omega^{-1})
\tag{21}
$$
by Poincaré. Also for any smooth $f$, $\mathbb E\mu(f(y-1))=O(\omega^{-1})$. Indeed solve $\mathcal L^*\phi=f-\mu f$ in the centered space relative to $\mu$ by coercivity, with smooth conormal solution by elliptic regularity. The stationary derivative of $\mu(\phi y)$ expresses this mean through a centered reaction test of (20).

Take $-Q g=D_\bullet$, $\sum\nu_i g_i=0$ pointwise in space. For the linear observable $\mu(g_i y)$ the same drift identity gives
$$
\omega(\Lambda-\lambda)=
\mathbb E\mu(g_i\mathcal L y)+
\mathbb E\{\mu(g_iD_i y)-\mu(g_i y)\mu(D_i y)\}.
\tag{22}
$$
The brace equals $\sum_i\nu_i\operatorname{Cov}_\mu(g_i,D_i)+O(\omega^{-1})$ in expectation. Subtract its state average using (20), expand that average around $y=1$, use the smooth linear mean estimate for the linear terms and (21) for the quadratic products.

The first term of (22) needs care at the reflecting boundary. In weak form the stationary current is tangent, so integration by parts onto $g_i$ yields a volume pairing of $y-1$ with the smooth formal adjoint applied to $g_i$, and a boundary pairing with the smooth negative conormal flux of $g_i$ times the invariant density. Both coefficient families are centered in $i$. The volume term is $O(\omega^{-1})$ by (20). For the boundary term, write $b_i$ for its centered coefficient with respect to surface measure. In a smooth normal collar replace the trace by its average at distances $0 < t < d$ against $d^{-1}\chi(t/d)$ with $\chi$ smooth compactly supported in $(0,1)$ of integral one. By integrating the normal derivative and Cauchy–Schwarz the expected error is at most $c\sqrt d\,(\mathbb E\|\nabla y\|_2^2)^{1/2}$. The replacement is a centered volume test $\mu(f_{i,d}(y-1))$ after dividing by the collar Jacobian and density. It has $\|f_{i,d}\|_1=O(1)$ and $\|f_{i,d}\|_{H^1}=O(d^{-3/2})$, preserved by the finite Poisson inverse. Its expected value is bounded by
$$
c\,\omega^{-1}(1+d^{-3/2}\omega^{-1/2})
$$
by (20), since the reaction pairs with the $L^1$ norm and the weak diffusion form costs the $H^1$ norm times $\mathbb E\|\nabla y\|_2$. Taking $d=\omega^{-1/2}$ gives $O(\omega^{-3/4})$ including the replacement error. In particular no boundary condition on the state potentials was used.

We have proved
$$
\Lambda(\omega)=\lambda+\frac{b_0}{\omega}+O(\omega^{-7/4}),\qquad
b_0=\frac12\sum_{i,j}\nu_i Q_{ij}\operatorname{Var}_\mu(g_j-g_i).
\tag{23}
$$
The coefficient follows by expanding the squared differences and using $\nu Q=0$ and $Q1=0$. It is strictly positive unless the $g_i$ differ by constants along every edge, which by irreducibility and $-Qg=D_\bullet$ forces every $D_i$ to be constant in space. In that exceptional case a scalar integrating factor gives constant growth.

Finally, one cannot simply differentiate the real remainder. Apply the degree-eleven interpolation derivative formula to $\Lambda-\lambda-b_0/\omega$ at the twelve nodes $\omega+j\omega^{1/3}$, $0\le j\le11$. The derivative weights are constants divided by $\omega^{1/3}$ by rescaling. Taylor's formula through degree eleven and the analytic twelfth derivative bound give
$$
\Lambda'(\omega)+b_0/\omega^2
=O(\omega^{-7/4-1/3})+O(\omega^{-6+11/3})=o(\omega^{-2}).
$$
Thus the derivative is eventually negative. On the remaining compact interval including zero the analytic derivative is not identically zero and hence has finitely many zeros. This proves Theorem 7. $\square$

### 10. No minimum ratio for a finite list

**Theorem 8 (removing the large-gap condition).** In Theorem 1 every nonempty finite set of distinct positive speeds is realizable, with no separation requirement and with all three kinds of environments specified there. For an infinite decreasing list it suffices that $\inf_j\log(\omega_j/\omega_{j+1})>0$ if the desired temporal Hölder exponent is below $1/2$. The positive lower bound on the log gaps can be arbitrarily small. Constants in the construction may depend on it.

We prove this by producing a positive background of excitations whose excess cancels on the entire log axis. Small signed changes of a loss density are then possible even though individual pulse weights have to be nonnegative.

**A positive integral and a loss kernel.** Put $t=\log w$ for real $w>0$. Choose $2\alpha < p < 1$ sufficiently close to one (use any $\alpha$ in $(0,1/2)$ for the finite case). For the $z$ of §3 the integral
$$
I_+(p)=\int_0^\infty [\beta_z(s)-\beta_z(0)]s^{-p-1}\,ds
$$
is positive: it is $\beta'_z(0)/(1-p)+O(1)$ as $p\uparrow1$. The analogous integral $I_-(p)$ for $-s$ is finite for this fixed $p$. Choose the reversal factor $K$ so large that $I_+(p)+K^{p-1}I_-(p)>0$. Thus $f(t)=e^{-pt}F(e^t)$ for (6)'s forward and reverse pair has positive integral. It and its derivatives through order three are bounded in absolute value by a constant times
$$
J(t)=e^{-pt}m(e^t)
$$
by analyticity in a strip and the canceled first derivative.

For $v_n,\lambda_n$ as in the proof of Lemma 3, set
$$
d_n(s)=2\lambda_n[\beta_{v_n}(0)-\beta_{v_n}(\lambda_n s)],\quad
k_n(t)=e^{-pt}d_n(e^t).
$$
Then $k_n$ is comparable to $J$ and converges to
$k(t)=e^{-pt}e^{2t}/(1+e^{2t})$ with the errors and their first three derivatives bounded by $o(1)J(t)$. To justify derivatives, use both resolvent signs in the proof of Lemma 3 and their average in the real spatial quadratic form. The linear terms cancel exactly. The large-argument residual estimate and small-argument $C^3$ identity there are uniform in a fixed narrow sector by the two-sector resolvent bound. In log coordinates the weighted assertion follows on a smaller strip by Cauchy's formula.

**Building local changes.** For each real smooth compactly supported bump $b$ and any required accuracy we can choose a real smooth compactly supported density $l$ such that $k_n*l$ approximates $b$, for all sufficiently large $n$, in the norm
$$
\|a\|_{\mathrm{loc}}=\sum_{m\in\mathbb Z}\max_{0\le j\le2}
\sup_{m\le t\le m+1}|a^{(j)}(t)|.
$$
Indeed with Fourier phase $e^{-i\xi t}$, the substitution $u=e^{2t}$ and Euler's beta integral give $\widehat k(\xi)=\pi/[2\sin(\pi(p+i\xi)/2)]$, nonzero on the real line. Smoothly truncate $\widehat b$ to larger compact sets by dilating a cutoff equal to one near zero. The inverse transforms converge in the Schwartz topology. Divide a fixed truncation by $\widehat k$, then invert to obtain a real Schwartz density. Cut it off in physical space. The convolution error is small since translation increases the displayed norm by at most a factor two and the discarded density has small $L^1$ norm. Finally take $n$ large, using convergence in the displayed norm. The same argument works for a fixed finite family of bumps.

Translate the target log list so its top point is $-T$ with $T$ to be chosen large. Denote the resulting points by $t_j$. Choose a smooth nonnegative compact bump $b$ with unique maximum $b(0)=1$, $b''(0) < 0$, supported in a radius smaller than one third of the minimum log gap (any fixed radius for one point). Use a small common window $|t-t_j|\le\rho_*$ of strict concavity, and two more bumps $b_1,b_2$ in that radius of support equal to $1,t$ near zero respectively. For coordinates $|y_j|,|z_j|\le d_*$ with $d_*>0$ sufficiently small,
$$
P(t)=-1+\sum_j(b+y_j b_1+z_j b_2)(t-t_j)
$$
has jets $(P(t_j),P'(t_j))=(y_j,z_j)$, curvature bounded strictly below zero on the windows and values bounded strictly below zero off them. All bounds are uniform. Approximate these three bumps by convolutions as above, taking error so small that the sum of translated errors in uniform $C^2$ is below one eighth of the minimum of $d_*$ and the two strict margins. This is possible because the number of translates seen in each unit interval in the error norm is bounded in terms of the log gap. Denote the corresponding sum of translated densities by $l_*(x)$. Its sup norm and first derivative are uniformly bounded by compact support and separation, independently of $T$ and the number of centers.

Fix $n$ and write $k_*=k_n$. With $A_*=\int f/\int k_*>0$ choose $\tau>0$ so small that
$$
a(x)=A_*+\tau\big(1/\textstyle\int k_*-l_*(x)\big)
$$
lies in a fixed compact subinterval of $(0,\infty)$. The whole-line superposition
$$
P_0(t)=\int_{\mathbb R}[f(t-x)-a(x)k_*(t-x)]\,dx
$$
approximates $\tau P$ to the chosen fractional accuracy multiplied by $\tau$. In particular the orientation of the signed perturbation has been obtained using positive excitation and positive loss.

**Making a finite-duration block.** Keep only $x\le0$ and subtract an extra $C_*k_*(t)$ at zero. When $t\le0$ the omitted integral and its first two derivatives are bounded by $C e^{(2-p)t}$ because $t-x\le0$ in the omitted part. When $t\ge0$ the retained integral and derivatives are bounded by $C e^{-pt}$. Since $k_*\asymp J$, a fixed sufficiently large $C_*>0$ makes the modified function no larger than $P_0$ for $t\le0$ and at most $-e^{-pt}$ for $t\ge0$. In the target windows the modification is arbitrarily small in two derivatives on taking $T$ sufficiently large, by the first bound and the derivative bounds on $k_*$. All constants before $T$ were independent of the translation.

Replace the retained integral by a left or right rectangle sum at $x_i=-i\Delta$, $i\ge0$, with the endpoint zero included. Use the right endpoint on each cell. The errors through two derivatives are at most $C\Delta\min(1,e^{-pt})$ by integrating the absolute $x$-derivative over the retained half-line and using $J$ and the bound on $a'$. Absorb the extra loss by increasing $a(0)$ at the single sample by $C_*/\Delta$. Fix $\Delta$ small enough to keep the strict margins. The sum is the log-normalized excess $e^{-pt}$ times the model
$$
\sum_{i\ge0}\Delta \sigma_i^p [F(w/\sigma_i)-a_i d_n(w/\sigma_i)],\qquad \sigma_i=e^{-i\Delta},
\tag{24}
$$
where $i$ in the exponent is the nonnegative integer index, and $a_i$ are the sampled coefficients including the endpoint change.

We explain why the same weighted estimate (10) realizes (24). Take fixed slots with duration $(2G+T_{\mathrm{pulse}})\sigma_i$ per copy, where $T_{\mathrm{pulse}}$ is the common duration of the unscaled family below. In (8) use only the forward and reverse pair and one real cosine train at frequency $\lambda_n$, with mode $\sqrt{2\lambda_n a_i}\,v_n$ (here $v_n$ denotes the spatial test in Lemma 3). The resulting profile is $F-a_i d_n$. The proof of (8) is unchanged since $n,\Delta$ and the coefficient bounds are now fixed. Use pulses at duration scale $\sigma_i$, with $N_i=\lceil \sigma_i^{p-2\alpha-1}\rceil$ repetitions and amplitude $(\Delta \sigma_i^p/(\sigma_iN_i))^{1/2}\le\sqrt\Delta\,\sigma_i^\alpha$. The total slot length is finite since $p>2\alpha$. In (11)–(12) only summability, the guards, uniform pulse bounds and the energy per group are used. Here that energy factor is exactly $\Delta \sigma_i^p$. No small-interference estimate (14) is used. After log normalization the error and two derivatives are bounded by a constant times
$$
\kappa\sum_{i\ge0}\Delta J(t+i\Delta)\le C_\Delta\kappa\min(1,e^{-pt}).
$$
Choose $\kappa$ last so the outside signs, window curvature and face margins persist. All estimates hold as well for the zero-amplitude limit. Continuity in the product topology follows as in §6, because each sampled coefficient depends on finitely many coordinates and the small slots have uniformly vanishing amplitudes.

For an infinite list impose zero value and derivative of the log-normalized excess at all $t_j$ by the box argument of §6. For a finite list choose $h>0$ so small that subtracting $h e^{-pt}$ preserves all face signs in the windows. This subtraction only strengthens the exterior and curvature inequalities. Set the resulting jets equal to zero. At a zero of value and derivative, multiplication by $e^{pt}$ preserves strict negative curvature. Hence the unnormalized $\mathcal H$ has precisely the desired maximizers with common excess $h$ for finite lists, zero for infinite ones. Rescale environmental time to undo the initial translation of the targets.

For finite lists one may truncate the slot sequence, filling all discarded slots with zeros in the same block. Uniform input convergence gives uniform absolute convergence of $\mathcal H$ on the full positive axis, including the subtraction of the slow limit, and convergence in two log derivatives on the windows by (3)–(4). Take the absolute error in $\mathcal H$ below $h/2$ for the exterior. On the finitely many compact windows the factors $e^{-pt}$ and their first two derivatives are bounded, so the window margins persist as well, before solving the finite box problem. This gives smooth temporal paths. For the finite cycle apply §7 to this truncated periodic family at the quadratic limit, preserving the positive slack and the window margins for $e^{-pt}(\mathcal H-h)$, then solve the same finite box problem after the chain and amplitude have been fixed. This completes Theorem 8. $\square$

### 11. A criterion for general temporal moduli

Let $\psi$ be continuous increasing in the non-strict sense, concave on $[0,1]$, with $\psi(0)=0$, $\psi(1)=1$. A profile has modulus $O(\psi)$ if its temporal sup-norm increments are bounded by a constant times $\psi$ of the time difference for differences at most one.

**Corollary 9.** For every fixed irreversible $L$ satisfying (1), the following are equivalent.

* $\psi(s)/s\to\infty$ at zero.
* There is a single periodic spatially smooth profile of modulus $O(\psi)$, centered as in Theorem 1, giving infinitely many strict local maxima accumulating at zero above both endpoint limits for all sufficiently small nonzero amplitudes.

The sufficiency holds for every irreversible $L$, also with the mixing regenerative clock. With amplitude-dependent tuning one can instead impose the exact infinite global maximum set on a sufficiently sparse sequence.

Indeed choose a large $B>1$, then $R$ much larger and $c=\sqrt{2B}$. Start with $u_1=1$ and choose each $u_{j+1}\le u_j/R$ so small that $\psi(u_{j+1})\ge c^j u_{j+1}$. Use $\lceil 2^{1-j}/u_j\rceil$ copies in (9) and replace $u_j^\alpha$ by $c^{j-1}u_j$. Slot lengths sum since $u_j\le2^{1-j}$. The modulus bound follows from concavity, since $\psi(u)\min(1,h/u)\le\psi(h)$, and from zero endpoints across slots. Now
$$
B^{j-1}u_j^2\le W_j\le2B^{j-1}u_j^2.
$$
In (14) the two bounds become $2e^{2b_*}\sum_{k\ge1}B^{-k}$ and $2\sum_{k\ge1}(B/R^2)^k$. The separation and interpolation proofs apply with arbitrarily small interference and uniformly vanishing amplitudes. Corollary 6 gives the single-profile statement. Conversely, if the ratio does not diverge, concavity bounds it above, so the profile is Lipschitz. Constant profiles give no strict peaks and Theorem 2 excludes the others. $\square$

### 12. Critical levels, coalescing targets and their perturbations

We now prescribe a whole sign diagram, including every contact order. Count multiplicities in every interval. For $0 < p < 1$ consider two real conditions on a bounded stationary ergodic environment and its growth rate,
$$
\begin{split}
\mathbb E\|V(s)-V(0)\|_\infty^2 &\le C |s|^p\qquad (|s|\le1),\\
\sup_{x\le t\le x+1}|\Lambda(e^t)-\Lambda_0|&\ge c e^{p x}\qquad (x\le x_0).
\end{split}\tag{25}
$$
The first limits temporal roughness in mean square. The second asks that the response be visible at that scale somewhere in each slow window. It gives no lower bound at a specified point.

**Theorem 10 (level classification).** Fix any irreversible $L$ of §1.

* For nonconstant finite-chain curves with negative fast limit the positive zeros form a finite multiset. Conversely every finite multiset in $(0,\infty)$ occurs exactly, with negative fast limit and nonzero slow limit. At an odd order the curve crosses zero, at an even order it touches without crossing. The sign starts negative at the fast end and flips precisely at the odd multiplicities. One can use a directed Markov cycle, or smooth periodic or regenerative forcing for the realization.
* Fix $0<\alpha<1/2$. For each $p<1$ sufficiently close to one, the following classification holds among sufficiently weak bounded stationary ergodic potentials satisfying (25), with $\Lambda_0=0$ and negative fast limit. A nonempty infinite multiset is the complete list of positive zeros if and only if it is bounded above and
$$
N=\sup_{x\in\mathbb R}\#\{\omega_j:\ x\le\log\omega_j\le x+1\}<\infty .
\tag{26}
$$
Both periodic and mixing regenerative realizations are possible, with $C^\alpha$ temporal paths. In both parts the potentials can be arbitrarily small with smooth spatial dependence. They consist of a centered profile as in Theorem 1 plus a common scalar. For an empty finite list use a small negative shift of a nonconstant curve so that the whole curve is negative.
* For a nonempty list, prescribing only even orders prescribes exactly the global maximizing set, with any such orders. One can remove the scalar for the optimization assertion. Conversely for sufficiently weak bounded stationary ergodic potentials satisfying (25) with a fast limit strictly below the slow limit, every infinite maximizing set satisfies (26), counting orders of contact. Thus pairs with log gaps tending to zero are allowed, even arbitrarily fast. The bound on the number per unit window replaces a minimum distance.

The construction permits **independent small changes of the local equations**. Within each group of nearby targets the normalized Newton interpolation coefficients of orders below the group size are local coordinates realized by varying the same family of potentials. The inverse is Lipschitz in the sup norm of these coefficients with a bound independent of the internal distances in a group, for the normalized map specified below. For a finite list the parametrization is real analytic. In particular a contact of order $q$ can split into any $q$ sufficiently close real roots, with repetitions allowed. This last conclusion holds simultaneously throughout the list, with no additional roots. We make no uniform claim about the cost of constructing the original family as $N$ grows.

**Necessity from temporal increments.** Finiteness for chains follows from Theorem 7, including analyticity at zero. For weak stationary inputs we prove, on a fixed narrow complex sector,
$$
|\Lambda(w)-\Lambda_0|\le C'|w|^p,\qquad 0<|w|\le1 ,
\tag{27}
$$
from just the first inequality of (25). Remove the spatial mean at each time, which adds its expectation to growth independent of speed. Write the remainder as $\epsilon r$ as in §2 and let $r_x=r(x)$, $y_x=y_{r_x}$, $U_x=F_{r_x}(y_x)$, $B_x=F_{r_x}'(y_x)$, $d_x=Y(x)-y_x$. These frozen maps of $r_x$ are bounded and Lipschitz in the spatial sup norm, with values in $H$ or its bounded operators. Stationarity and (3) give
$$
d_0=\epsilon\int_0^\infty K_w(u)
 [U_{-u}-U_0+B_{-u}d_{-u}-(r_{-u},d_{-u})d_{-u}]\,du .
$$
Before linearizing, the contraction and Minkowski's inequality give $\|d_0\|_{L^2(\mathbb P;H)}=O(|w|^{p/2})$. Indeed the term with the frozen increments costs this amount by (2), and the full nonlinear difference costs at most half the unknown norm. This also identifies the slow limit in mean.

Here is the cancellation needed to recover the full power. Let $g(r_0)$ be a bounded Lipschitz $H$-valued test whose evaluations on the input are measurable, with norm $\|g\|_{\mathrm{Lip}}$ equal to the sum of the bound and the Lipschitz constant on the input ball. For any bounded linear operator $M$ set
$$
I(s)=\mathbb E(g(r_0),M(U_{-s}-U_0)).
$$
By splitting the double increment into two steps and shifting one by stationarity,
$|I(2s)-2I(s)|\le C\|M\|\|g\|_{\mathrm{Lip}}\,s^p$ for $0 < s\le1$. This is Cauchy–Schwarz applied to a product of two increments. Iterate towards unit scale. Since $2^{p-1}<1$ and $I$ is bounded, $|I(s)|\le C\|M\|\|g\|_{\mathrm{Lip}}\,s^p$ for all $s>0$.

Put $D(g)=\mathbb E(g(r_0),d_0)$. Pair the equation for $d_0$ with the test and use the last estimate with $M=K_w(u)$. The quadratic term costs $O(|w|^p)\|g\|_{\mathrm{Lip}}$. In the linear term replace $g(r_0)$ by $g(r_{-u})$ at the same cost by Cauchy–Schwarz, (2) and the mean square bound on $d$. Shift time and use $\int K_w=C$ to obtain
$$
D(g)=D\big(\epsilon B^\top C^\top g\big)+O(|w|^p)\|g\|_{\mathrm{Lip}}.
$$
Transposes refer to the bilinear pairing and $B$ acts pointwise in the input. Only the inclusion test $g(r)=r$ and its iterates under this map are needed. Their evaluations are measurable by joint measurability, the frozen Picard iteration, multiplication and integration in space and bounded linear operations in the separable space $H$. The test map on the right has norm below one half for small $|\epsilon|$ by the frozen Lipschitz bounds. Iteration and (4) give (27).

Consequently the translates $e^{-p x}(\Lambda(e^{x+z})-\Lambda_0)$ are a normal family in a horizontal strip as $x\to-\infty$, locally bounded there by (27). A subsequential limit has real sup norm at least $c$ on $[0,1]$ by (25). If the number of zeros there were unbounded along a sequence, pass to such a limit and surround the interval by a rectangle in the strip whose boundary avoids the zeros of the limit. The argument principle gives a bounded count along the subsequence, a contradiction. At the fast end strict separation excludes zeros, and compact subintervals have finite count by analyticity. Infinite maximizers must therefore attain the slow limit. This proves necessity. Without the lower bound we do not infer (26).

**Grouping and interpolation.** Work in the translated log coordinate of §10, with largest target at $-T$. Write $\eta=1/(4N)$, using (26) also for nonempty finite lists. Join consecutive log targets at distance less than $\eta$, including repetitions. Each group has size $q\le N$ and span less than $1/4$, since the first $N+1$ of a larger group would lie in a unit interval. Distinct groups are at distance at least $\eta$. For nodes $a_1\le\cdots\le a_q$ of a group use the core $[a_1-\eta/5,a_q+\eta/5]$ and expand to an outer interval with padding $\eta/3$. Put
$$
P_0=1,\quad P_j(t)=\prod_{i=1}^j(t-a_i),\qquad
P(t)=s P_q(t)+\sum_{j=0}^{q-1}y_j P_j(t)
\tag{28}
$$
on the core, with $s$ the sign required just to its right. Extend by the same polynomial blended smoothly to the two desired constants $s(-1)^q,s$ in the two padding strips, with a fixed smooth cutoff rescaled to those strips and taking values between zero and one. Fill the gaps with those constants, starting with $-1$ on the far right. Here $P_j$ and $y_j$ are local to each group. All derivatives of each fixed order are bounded uniformly over the entire line for $\|y\|_\infty\le 2d$, even for complex parameters. Choose $d>0$ small depending on $N$. For real parameters the required signs off all cores have a uniform positive margin since the product there in the blending strips has modulus at least $(\eta/5)^q$. On a core the order-$q$ derivative equals $s q!$.

Use the divided difference at the prefix $a_1,\ldots,a_{j+1}$, with coincident points interpreted by Taylor coefficients. On (28) this functional returns $y_j$ by Newton interpolation. On any smooth function its norm is bounded by the supremum of the order-$j$ derivative on the core divided by $j!$, from the iterated fundamental theorem of calculus (the integral of that derivative over the simplex of convex weights, of volume $1/j!$). Equivalently for real functions subtract the interpolating polynomial and apply Rolle's theorem with multiplicities, and rotate the output for complex functions. No inverse power of an internal separation enters.

**From the templates to actual potentials.** We specify all limits for this use of §10. Take $p>2\alpha$ as there. For any small $\delta>0$ approximate $P$ in uniform $C^{N+1}$ by $k_n*l*P$, simultaneously for the entire complex box. Indeed take $\widehat l(\xi)=\chi(\xi/M)/\widehat k(\xi)$ with real even smooth compactly supported $\chi$ equal to one near zero. This gives a real Schwartz $l$. First take $M$ large, since $k*l$ is a dilated integrable kernel of mass one with first absolute moment $O(M^{-1})$, and then take $n$ large by convergence in $L^1$. Apply this to the derivatives of $P$. Put
$$
a(x)=\int f/\int k_n-\tau(l*P)(x)
$$
where the quotient means the ratio of the two full integrals. Fix $\tau>0$ small enough that the real parts remain bounded away from zero. The whole-line normalized model of §10 is then within $\tau\delta$ of $\tau P$. Keep the half-line $x\le0$ and the extra loss $C_* k_n$ there as in §10. Choose $C_*$ to dominate the omitted tail on $t\le0$ for real parameters and ensure the bound $-e^{-pt}$ on $t\ge0$. Choose $T$ so large that on $t\le-T+1$ this change costs at most $\tau\delta$ through order $N+1$, also for complex parameters.

Now take the mesh small, then the pulse precision, guard lengths and amplitude as in (24) and (10), so each new error in log normalization is below $\tau\delta\min(1,e^{-pt})$ through order $N+1$. Here and below $\delta$ can be arbitrarily small before the construction. The derivative estimates in §10 hold for any fixed order by the same strip bounds and Cauchy estimates. For complex parameters use the holomorphic square root of the loss coefficient in the right half-plane, multiplying the **real cosine**. Equations (3), (7)–(12) use bilinear extensions and norm bounds, so the proofs hold with uniform constants on the enlarged complex box. In the quadratic model the coefficient is the square of that multiplier. Dependence on the parameters along every complex line is holomorphic by the integrals, uniform convergence of slot tails and Picard iteration. This refers to analytic continuations of real responses.

Put $h=0$ for infinite lists. For finite lists choose a small nonzero $h$ whose sign is opposite to the required far-left sign. It can be fixed so subtraction of $h e^{-pt}$ costs at most $\tau\delta$ through order $N+1$ from the leftmost core's left endpoint to $t=0$, and at most $\tau\delta e^{-pt}$ in value for $t\ge0$. To the left of all cores it reinforces the sign. Thus
$$
Z_y(t)=\tau^{-1} e^{-pt}\big(\mathcal H(e^t)-h\big)
\tag{29}
$$
is within $5\delta$ of $P$ on all cores through order $N+1$. For real parameters it has the required signs off them. Indeed up to $-T+1$ use closeness before the level shift, on $[-T+1,0]$ use $P=-1$ and the one-sided tail adjustment, and beyond zero use the negative bound. For finite lists the unnormalized exterior slack is positive uniformly in the parameters, bounded below by $|h|$ sufficiently far left, by a positive constant to the right and by compact margins in between. Truncate and, for chains, approximate at the quadratic limit then take the final amplitude as in §§7 and 10. These operations cost at most another $\delta$ on the cores in (29), preserving half the exterior slack. Uniformity for the enlarged box follows from the same sup bounds, sector estimates and bilinearity, with the opposite Fourier harmonics paired without complex conjugation of parameters. Only after calibration add the constant $-\Lambda_0-\epsilon^2 H_*h/D_*$ to the potential and undo the time translation. This multiplies $Z_y$ by a positive constant times $e^{pt}$ to give the actual growth rate in these coordinates. The offset is $O(\epsilon^2)$ and can vary with the parameters.

**Exact solution and stability.** Form the vector of all prefix divided differences of $Z_y$ on the cores. It is $y+E(y)$ with $\|E(y)\|_\infty\le6\delta$ throughout the enlarged box. On the box of radius $d$, Cauchy's estimate on lines gives Lipschitz constant at most $12\delta/d$ for $E$, including for the infinite list by taking the sup over scalar outputs. Choose $\delta$ initially to make this less than $1/4$ and to keep the signs and order-$q$ derivative margins. The equation $y=b-E(y)$ is a contraction into that box for every real $\|b\|_\infty\le d/2$. The inverse has Lipschitz constant at most $4/3$ and in finite dimensions is analytic by the inverse function theorem. For $b=0$ the interpolation conditions give precisely the prescribed zeros with at least the prescribed orders. There are no extras or higher orders, since the order-$q$ derivative does not vanish on the core. Furthermore, move each interpolation node by a sufficiently small amount, in any group, including separating repeated nodes. For the same $Z_y$ the divided differences change by at most a constant times the maximum displacement by the simplex formula and the uniform derivative bounds. This holds on the enlarged parameter box. The same contraction with a slightly larger error gives the moved zeros exactly, with parameter displacement bounded by a constant times the node displacement. The displacements are taken smaller than the core padding, with each grouping held fixed. The real exterior signs remain valid and the derivative argument still excludes extras. This proves the perturbation assertion.

Finally the infinite realizations satisfy (25). A unit log window sufficiently far left contains a point outside all outer intervals by the group span bound and separation. There $|Z_y|$ is bounded below uniformly. For the input bound, extend each pulse by zero and sum its integrated squared increments. At two times at most two different occurrences contribute, so Cauchy–Schwarz costs at most a factor two. Stationary averaging over starts gives a bound by
$$
C\sum_{i\ge0}\Delta\sigma_i^p\min(1,|s|^2/\sigma_i^2)\le C' |s|^p.
$$
Indeed each copy has the rescaled derivative and support bounds of §10, with mean start count per unit time $1/D_*$ per slot, also under random waiting. The sum is geometric on each side of $|s|$. Time dilation changes only the constants. This completes the proof. $\square$

### 13. Recovery from one environmental trajectory

Consider the given-input problem in [3, §10] for the finite-state class in §9. Assume the spatial model and state potentials are known, with access to finite-time solutions. Observe the states and jump times of a single chain of unknown generator $Q$ in environmental time, from any initial distribution. Replaying a segment at speed $w$ means using its states at environmental times $wt$ as the coefficients of the given PDE in physical time. Estimating growth and sensitivities by simulation has precedents in discrete random matrix models [16]. Here the target includes the number and order of all contacts on the open half-line, even ties between distant peaks.

**Theorem 11.** There is a single procedure for all nonconstant models of Theorem 7. For each such model the following hold almost surely for all sufficiently large integers $n$. It recovers the exact number, order along the axis, multiplicities as zeros of $\Lambda'$, and types of all critical speeds. It identifies which are global maximizers, including the empty case. The same procedure recovers the zeros with multiplicities and intervening signs of $\Lambda-c$ for any fixed specified level $c$. Each location has error $O((\log n)^{3m+2}/\sqrt n)$ for its respective multiplicity $m$. The number of observed environmental time units and the number of finite-time solves are both $O(n(\log n)^3)$. No lower bounds on gaps, curvatures or mixing rates are inputs. The assertions are pointwise in the model. When the generator is unknown and only the trajectory supplies information about its rates, even locally in some families with fixed potentials and fixed transition graph, no uniformly consistent count of global maximizers is possible.

*Replaying the path.* Put $d=\lceil\log n\rceil$. Use $n$ successive blocks of environmental duration $d^3$, with a preceding gap of duration $d^2$ for each block. Partition $[0,d]$ into $d^2$ cells of length $1/d$. On each cell use the $d+1$ affinely mapped roots of the Chebyshev polynomial of degree $d+1$. At each node $w$, start a solution from $1$ on the last $wd^2$ units of each block, replayed over physical duration $d^2$. Average the terminal log mass rates $\pi(V_i u)/\pi(u)$ over blocks. Errors up to $n^{-1}$ in each rate are harmless. We count solves, without a discretization cost bound for spatial approximation.

The rates are bounded by $\max_i\|V_i\|_\infty$ and their stationary means differ from $\Lambda(w)$ by $O(e^{-a d^2})$ by (17). Conditional on the preceding blocks, each new block has law within $O(e^{-b d^2})$ in total variation of a stationary block for some $b>0$. Indeed the transition matrix at time one is strictly positive, so integer steps contract total variation geometrically, and the path after the gap is generated from the state there. Successively replacing the conditional laws shows that the joint error against independent stationary blocks is $O(n e^{-b d^2})$. For the independent law Hoeffding's inequality at deviation $d/\sqrt n$ and a union bound over all nodes give failure probability at most $C d^3 e^{-c_1d^2}$ for some $c_1>0$. Both errors are summable. Thus the nodal error is almost surely eventually $O(d/\sqrt n)$ even when reusing the record across stages.

Interpolate separately on the cells by degree $d$ polynomials $P_n$, taking either cell at a shared endpoint, also for derivatives. For each fixed $k\ge0$,
$$
\sup_{[0,d]}|P_n^{(k)}-\Lambda^{(k)}|=O_k(d^{3k+2}/\sqrt n).
$$
In fact §9 gives uniform boundedness on disks of fixed positive radius centered anywhere on the ray. Taylor truncation at each midpoint thus has error smaller than every inverse power of $n$, also through any fixed derivative order, by summing the tail in powers of $O(1/d)$. The interpolant of the residual nodal data has sup norm bounded by $(2d+1)$ times the largest residual by discrete cosine orthogonality at these roots. Each differentiation costs at most $2d^3$ by the polynomial Markov inequality after rescaling. This proves the estimate, which also applies deterministically if one replaces the block averages by the corresponding stationary finite-time expectations for known $Q$.

*Counting and localization.* Take $F=\Lambda'$ or $F=\Lambda-c$ and write $\widehat F$ for the corresponding cellwise estimate. Use a grid of mesh at most $1/n$ on $[1/d,d]$ including both endpoints. Retain points with $|\widehat F|\le\tau=d^6/\sqrt n$. Group consecutive retained points across gaps of at most $1/d$. Off fixed small disjoint neighborhoods of the positive zeros, $|F|$ on this grid is bounded below by a fixed inverse power of $d$ for large $n$. At zero this follows from analyticity and finite vanishing order. At infinity use (23) and the derivative asymptotic, including when $c=\lambda$. On the intermediate compact set use continuity. In particular both choices of $F$ have finitely many positive zeros.

Near a zero $x$ of order $m$, $|F(w)|\asymp|w-x|^m$. Since the error is $o(\tau)$, all grid points within $c_2\tau^{1/m}$ of $x$ are retained for small enough $c_2>0$, and none in its neighborhood farther than $C_2\tau^{1/m}$ for large enough $C_2$. This gives precisely one group per zero eventually. Its diameter $D_n$ satisfies $D_n\asymp\tau^{1/m}$, so rounding $\log\tau/\log D_n$ to the nearest integer recovers $m$. Use arbitrary defaults at early stages when undefined. The signs in the gaps are read at grid points nearest their midpoints, including the two outer gaps. In the rightmost gap the inverse-power bound still applies. The signs determine all critical types, including stationary points without a turn.

In each group minimize $|\widehat F^{(m-1)}|$ over its retained points. A grid point within $1/n$ of $x$ is among them. Since $F^{(m-1)}$ has a simple zero there, the derivative error bound through order $m$ for $\Lambda$ gives the asserted location rate. At the estimated local maxima evaluate $P_n$ and compare also with $P_n(0)$. Retain all these local maxima within $1/d$ of the largest compared value. All errors here are $o(1/d)$ and there are finitely many true values. The fast limit is strictly beaten by some finite speed by (23), and zero itself is excluded. This proves the positive assertions, with no observable stopping guarantee.

*An obstruction to uniform counting.* Choose a weak centered cycle from §7 with precisely two nondegenerate global maxima $a < b$, both strictly above the two limits. Write $G$ for its curve and $r=b/a$. Add a label with multipliers $1,r,r^{-1}$ refreshed at environmental Poisson rate $\eta>0$ with probabilities
$$
(1-\delta,\delta p,\delta(1-p)),\qquad 0 < p < 1.
$$
Between refreshments multiply the cycle rate by the current multiplier. Leave the potentials unchanged. The stationary distribution is the product of the label law and the uniform cycle law. As $\eta\downarrow0$, uniformly for $p$ on compact subintervals, the curve converges on each bounded speed interval including zero to
$$
(1-\delta)G(w)+\delta p G(rw)+\delta(1-p)G(w/r).
$$
Indeed (17) permits truncating the physical history with uniformly exponentially small error. On a bounded interval of speeds the chance of a refresh in this history tends uniformly to zero. The convergence holds through two derivatives by the common complex bounds of §9, using a common Poisson majorant and Cauchy's formula with normal-family compactness. The fast limit zero is uniform as well. Conditional on the label path, the stationary cycle is a uniform cycle run with a clock bounded below in rate by $1/r$ times its original rate. Thus the covariance estimate of §7 still holds with $c_m/r$, since the potentials have zero cycle mean. The same small-amplitude absorption applies, independently of the label parameters.

For small fixed $\delta>0$ the limiting mixture has just two contenders for the global maximum, one in each of two disjoint strictly concave neighborhoods. This follows from the strict exterior gap and stability of the derivative signs at their endpoints. The height near $a$ minus that near $b$ is
$$
\delta\{p[G(b)-G(rb)]+(1-p)[G(a/r)-G(a)]\}+O(\delta^2)
$$
since both critical points move by $O(\delta)$. The two brackets have opposite strict signs. Fix two interior values of $p$ with opposite outcomes, then fix $\eta>0$ sufficiently small to preserve those outcomes and the two-contender property throughout the interval between them. The heights vary continuously by finite-history approximation. A boundary point of the positive-difference set inside the interval gives a tie approached by unique winners. For any finite record length the path laws there converge in total variation, by coupling the label draws at common refresh times, also for stationary starts. Thus for each record length the supremum error probability for the exact count is at least $1/2$ over this family, since the two answers differ for arbitrarily close laws. The same argument rules out any almost surely finite stopping rule with a fixed error bound below $1/2$ at every input. At the tie truncate the rule at a deterministic time by which it returns the correct answer with probability above $1/2$. This event retains probability above $1/2$ for sufficiently close unique winners.

For comparison, the location exponent $1/2$ cannot be improved uniformly even in the one-parameter family of common rate scalings of a fixed cycle with a single optimal speed $a$. Multiplying its jump rate $q$ by $1+s$ moves the optimum to $a/(1+s)$. On a stationary record of length $T$ the likelihood ratio against the original law is $(1+s)^N e^{-qTs}$ for jump count $N$, with second moment $e^{qTs^2}$ by the Poisson formula. For $s=h/\sqrt T$ and fixed sufficiently small $h>0$, Cauchy–Schwarz bounds total variation by $\tfrac12\sqrt{e^{qh^2}-1}<1/2$. Hence the two disjoint location balls of radii a third of the displacement cannot both be correct with probability exceeding $3/4$. This lower bound concerns uniform improvement over the scaling family. The proved upper guarantees remain pointwise. This proves Theorem 11. $\square$

### 14. Persistence windows and critical powers of mean biomass

Fix any smooth crowding coefficient $c(x)>0$ on the closure, independent of speed. Use the same reflection and consider
$$
u_t=Lu+V(\omega t,x)u-c(x)u^2,\qquad
B_c(\omega)=\lim_{T\to\infty}T^{-1}\int_0^T \pi(u(t))\,dt .
$$
Here persistence means $B_c>0$. A uniform lower bound on every late-time population is a different property. The time-averaging inequality and its equality mechanism have antecedents in [14, Theorems 6.1–6.2]. For asymptotic alternatives in random Fisher and Kolmogorov equations see [15]. We include the reduction to handle jumps and quantify the mean uniformly down to arbitrarily small positive growth.

**Theorem 12.** At each fixed speed for the stationary ergodic environments considered here, the above limit exists almost surely, is deterministic and is the same for every nonzero nonnegative continuous initial state. With $\Lambda_+=\max(\Lambda,0)$ one has
$$
B_c\asymp\Lambda_+,\qquad
|\pi(c)B_c-\Lambda_+|\le C\epsilon\Lambda_+\quad
\text{if }\|V\|_\infty\le\epsilon\ll1 .
$$
The comparison constants depend only on $L,c$ and an upper bound on the potential norm. In particular the relative estimate on the positive set requires no lower cutoff on growth. Positive growth gives a unique strictly positive stationary solution on the driving flow, attracting in sup norm almost surely. Negative growth gives exponential decay. At zero growth the time average of the sup norm vanishes.

For each fixed irreversible $L$, the persistence sets attainable over irreducible finite chains are **exactly** the full positive half-line, the empty set and all finite unions of bounded relatively open intervals in that half-line. Endpoints may coincide across a neutral puncture, and the first interval may begin at zero. Weak potentials suffice. At each finite positive boundary the mean has order $|\omega-\omega_*|^m$ on the persistent side or sides. All positive integer orders of the correct parity can be prescribed independently, odd at crossings and even at punctures. The infinite realizations in Theorem 10 likewise give persistence precisely on the positive components with the prescribed boundary orders.

*Proof.* Write $V_t=V(\omega t,\cdot)$. By (17) and the contraction following it, the stationary unit-mass direction $z$ satisfies
$$
z_t=Lz+(V_t-a)z,\qquad a(t)=\pi(V_t z(t)),\qquad
0 < d\le z\le D_1,\qquad \mathbb E a=\Lambda .
$$
The argument in §9 uses only a potential bound for these facts. Solutions exist globally by local mild iteration, positivity and comparison with a large constant. For each trajectory of a bounded potential, comparison first gives an upper bound on the solution by the larger of its initial maximum and the ratio of the potential bound to the minimum crowding. After a fixed positive smoothing time they have strictly positive minima by (17) applied with potential $V_t-cu$. Reset time there. Sub- and supersolutions $Az$ result from taking $A'=A(a-kA)$ with $k=D_1\max c$ and $k=d\min c$, respectively, and choosing positive initial constants bracketing $u/z$. For $S(t)=\int_0^t a(s)\,ds$,
$$
A(t)=\frac{e^{S(t)}}{A(0)^{-1}+k\int_0^t e^{S(s)}\,ds},\qquad
\lim_{t\to\infty} t^{-1}\int_0^t A(s)\,ds=\frac{\Lambda_+}{k}.
$$
Indeed the log of the denominator divided by $t$ tends to $\Lambda_+$ by $S(t)/t\to\Lambda$, bounding above by an exponential envelope and below by the initial constant and the integral over the last unit. This proves the nonpositive assertions and the two-sided bounds on lower and upper averages.

Suppose $\Lambda>0$. Start at time $-T$ from a constant $M\ge\|V\|_\infty/\min c$, $M>0$. The value at each fixed later time decreases as $T$ increases, yielding a stationary entire solution $U$. The limit commutes with evolution by bounded convergence in the mild equation, with continuity in space by positive-time smoothing. At time zero the scalar lower comparison from initial value $M/D_1$ has limit
$$
\left(k\int_{-\infty}^0\exp\left(-\int_s^0 a(r)\,dr\right)\,ds\right)^{-1}>0
$$
by backward ergodicity. Thus $\mathbb E\min_x U(0,x)>0$. For attraction, bracket $u$ by multiples $qU$ starting with factors below and above one. Choose $q'=q(1-q)\min_x(cU)$. The residual of $qU$ is $q(1-q)U(\min_x(cU)-cU)$, with the required signs. Both factors converge exponentially to one by ergodicity. This proves attraction, and uniqueness by stationarity of the difference of two such solutions. Hence $B_c=\mathbb E\pi U$ by the ergodic theorem.

For the relative estimate take $M=\epsilon/\min c$, $m=\pi U$ and $v=U/m$. Now $z,v$ are normalized outputs for potentials $V_t$ and $V_t-cU$ of size $O(\epsilon)$. For clarity, choose a fixed duration $T_1$ such that $P_1=e^{T_1 L}$ has sup norm at most $1/4$ on centered inputs by §9. For any potential $W$ of size $O(\epsilon)$ the raw evolution $R_W$ over that block satisfies
$$
\|R_W-P_1\|\le C\epsilon,\qquad
\|R_W-R_{\widetilde W}\|\le C\int_{\mathrm{block}}\|W-\widetilde W\|_\infty\,dt
$$
in sup operator norm by variation of constants. For positive unit-mass inputs $f,g$ in a fixed sup ball containing $1,z,v$ by (17), the denominators $\pi R_W f$ equal $1+O(\epsilon)$ and differ by $O(\epsilon)\|f-g\|_\infty$ at common $W$. Thus $f\mapsto R_W f/\pi R_W f$ contracts such pairs by a factor at most $1/2$ and at fixed input has the same potential dependence up to a constant. Comparison with the free fixed point $1$ and iteration give $\|v-1\|_\infty=O(\epsilon)$. Comparing with $z$ and using stationarity gives
$$
\mathbb E\|v-z\|_\infty\le \tfrac12\mathbb E\|v-z\|_\infty+C\mathbb E\|U\|_\infty,\qquad
\mathbb E\|U\|_\infty\le C B_c .
$$
The bounded stationary rate $(\log m)'=\pi(V_t v)-m\pi(cv^2)$ has zero mean. Indeed its time average converges to its mean and the log increment divided by time tends to zero in probability by stationarity, without any log moment assumption. Subtracting from $\Lambda=\mathbb E\pi(V_t z)$ gives $\Lambda=\pi(c)B_c+O(\epsilon B_c)$ as claimed.

Finally in (18), take the stationary derivative of $\mu(\log y)$ and use invariance of $\mu$ to obtain
$$
\Lambda-\lambda=\mathbb E\mu\big(\nabla\log y^\top D\nabla\log y\big).
$$
The positive bounds on $y$ justify the chain rule as in (19), and $\mathbb E\mu(D_i)=0$. Equality forces $y=1$ almost everywhere by connectedness and normalization, hence all $D_i$ spatially constant by (18) and positive state probabilities. Therefore a nonconstant chain curve with $\lambda\ge0$ gives persistence everywhere. With $\lambda<0$ its positive set is bounded above by the fast limit and has finitely many endpoints by Theorem 7. Constant curves give either the full or empty set and can be obtained with small constant potentials. Conversely, prescribe the distinct positive endpoints with the stated parities in Theorem 10. Starting with a negative terminal sign, the signs then give exactly the specified intervals. At each boundary the local Taylor expansion and the two-sided biomass comparison give the asserted power. $\square$

There is a directly measurable consequence of these orders. Add constant mortality $\delta>0$, replacing $V$ by $V-\delta$. The linear exponent shifts by exactly $-\delta$. At any boundary of order $m$, write $K=|\Lambda^{(m)}(\omega_*)|/m!$. On each formerly persistent side the boundary retreats by $(\delta/K)^{1/m}(1+o(1))$ as $\delta\downarrow0$, by local strict monotonicity and Taylor expansion. In the finite constructions all endpoint conclusions hold jointly for small $\delta$, since the slow and fast limits are nonzero and there are no other zeros. For an infinite list this statement is local at each fixed boundary.

There is also robustness to state-dependent changes. In a finite-chain realization with nonzero endpoint limits and finitely many zeros, keep $Q$ fixed and perturb the state potentials by at most $\delta$ in sup norm within the smooth class. The sign diagram can change only within $C\delta^{1/m}$ of each zero of order $m$. Indeed linear comparison with the shifts $\pm\delta$ bounds the exponent change everywhere by $\delta$, so Taylor expansion and the exterior gap suffice. Each simple zero persists uniquely with the same orientation. To see this, the holomorphic bound in §9 is uniform for these perturbations by (17), giving a common second derivative bound near the zeros. Real differences of step $\sqrt\delta$ bound the first derivative change there by $O(\sqrt\delta)$. Strict monotonicity and opposite endpoint signs on a fixed small neighborhood then give uniqueness and existence. Thus when all positive zeros are simple, the number and ordering of persistence windows are stable. This applies to the realizations having only simple endpoints and no other zeros. An extra even contact outside the closure of the positive set could instead open a new window under a small upward shift.

### 15. A reversibility dichotomy with two fixed spatial profiles

For the results specified below the theory extends to the case where space consists of finitely many sites, with $L$ any irreducible row Markov generator acting on columns, $\pi L=0$, and sitewise multiplication and crowding. Assume at least two sites. The environmental chain still has its own generator $Q$. Its size is free. The two numbers of states play different roles. Throughout this section a real spatial profile means a fixed vector or function multiplied by a time-dependent scalar. We allow an additional common scalar shift when specifying a level.

**Theorem 13.** For either reflecting diffusion or finite spatial migration, the obtainable persistence sets under irreducible finite-state environmental switching are as follows.

* For reversible $L$ they are the empty set, the whole positive axis and $(0,a)$ for arbitrary $a>0$. Every nonconstant growth curve has strictly negative derivative everywhere on the positive axis.
* For irreversible $L$ they are exactly the sets of Theorem 12. All conclusions of Theorems 10–12 apply also to irreversible finite migration, with the spatial smoothness and support requirements omitted. In **both** spatial settings there exist two real centered spatial profiles $u,v$, fixed solely by $L$, such that all the level and optimization realizations of Theorem 10 and the persistence realizations of Theorem 12 can use
$$
V(s)=b_0+b_1(s)u+b_2(s)v
$$
with a constant scalar $b_0$. The profiles for reflecting diffusion are smooth and supported in a fixed compact subset of the interior. This assertion concerns two patterns and need not confine their union to two sites.

For example a persistence set equal to a single bounded interval separated from zero is possible exactly when $L$ is irreversible. Finite-space reversibility and the single-peak converse, and reversible diffusion without boundary, are treated in [3, §7 and Appendix B]. In [6] modulating just two sites of an irreversible system suffices for many strict local peaks. Here we require all zeros, multiplicities and exterior signs simultaneously. The spatial profiles below work even for infinite lists satisfying (26), with the other assumptions of Theorem 10.

**Reversible case.** We supply an entropy argument to obtain the derivative sign with reflection or jumps. In environmental time write $B=L+V(s)$. At speed $w$ take stationary positive forward and backward directions $f,g$ with $\pi f=\pi(fg)=1$. Use (17) forward from the past and backward from the future for the adjoint, which here has the same instantaneous operator. Before the second normalization the backward direction may have its own scalar rate. Differentiating its pairing with $f$ cancels the discrepancy and gives
$$
w f'=(B-a)f,\qquad -w g'=(B-a)g,\qquad
a=\pi(V f),\quad \mathbb E a=\Lambda(w).
$$
Directions are bounded above and below. For speed $z$ write $f_z,a_z$ for the corresponding forward quantities along the same environmental path. The stationary log derivative of $\pi(gf_z)$ has zero mean, whence
$$
\Lambda(z)-\Lambda(w)=\frac{z-w}{w}
\left[\Lambda(w)-\mathbb E\frac{\pi(g B f_z)}{\pi(g f_z)}\right].
$$
Here and in the next identities one can integrate over a unit environmental interval before taking expectations, using the weak spatial form. As $z\to w$, $f_z\to f$ pointwise in time in spatial $L^2$, almost surely, by truncating the past with uniformly exponentially small error for speeds near $w$ and using strong continuity of finite products on the finitely many interjump intervals. In the diffusion case the integrated energy bound of §9 is uniform there, giving weak convergence in the joint space $L^2$ of probability and time with values in $H^1$. The test $g/\pi(g f_z)$ converges strongly in that space by bounded convergence applied with the fixed integrable weight $\|g\|_{H^1}^2$. Thus $\Lambda'(w)=-\mathbb E\pi(g f')$.

Take the stationary derivative of $\pi(fg\log(f/g))$. By the product rule, stationarity of $\pi(fg)$ and the equations,
$$
-2w\Lambda'(w)=-\mathbb E\pi\big((g Lf-f Lg)\log(f/g)\big).
$$
The right side in the diffusion case is $\mathbb E\pi(fg\,\nabla\log(f/g)^\top D\nabla\log(f/g))$. In the finite case put $r_i=f_i/g_i$. It equals
$$
\tfrac12\mathbb E\sum_{i,j}\pi_i L_{ij}g_i g_j(r_j-r_i)(\log r_j-\log r_i).
$$
The weak chain rule follows as in (19), since the arguments stay in a positive compact interval and the derivatives of the integrand are bounded there. Equality forces $g$ proportional to $f$ at almost every time. Then $(fg)'=0$ by the equations, so $f$ is constant in time by its normalization. All states occur, hence the differences of their potentials are spatial constants. This proves strictness otherwise. A small two-state environment with spatially nonconstant potential difference, shifted by its negative exponent at $a$, realizes $(0,a)$. Constant potentials give the remaining possibilities.

**Finite spatial preliminaries.** The coercivity in §2 follows from $\operatorname{Re}\langle h,-Lh\rangle_\pi=\tfrac12\sum\pi_i L_{ij}|h_j-h_i|^2$ and connectivity. The positive matrix $e^L$ gives (17). For the transformed migration matrix in (18) the off-diagonal rates become $\mathcal L_{ij}=L_{ij}h_j/h_i$ and its stationary law is $\mu$. In (19) use the preceding quadratic form for that matrix, with $y$ in place of $h$. The finite Poisson argument (20)–(22) is unchanged. The first term of (22) is directly $O(w^{-1})$ by (20) with the centered coefficients $\mathcal L^* g_i$, using the environmental index $i$ here. This proves (23) with error $O(w^{-2})$ before differentiation, hence Theorem 7 by the same interpolation. In §14 the log identity now reads
$$
\Lambda-\lambda=\mathbb E\sum_{k\ne l}\mu_k\mathcal L_{kl}
\big[y_l/y_k-1-\log(y_l/y_k)\big],
$$
by stationarity of $\mu$ for $\mathcal L$. It has exactly the same equality condition. All other direction, comparison, concentration and recovery arguments in §§13–14 use only these bounds, positivity and (17), apart from the construction of examples.

**Two real losses.** For a real centered spatial test $u$ write
$$
D_u(s)=\beta_u(0)-\beta_u(s),\qquad
M_u(q)=\int_0^\infty D_u(s)s^{-1-q}\,ds,\qquad 0 < \operatorname{Re}q < 2 .
$$
The sector estimates give $|D_u(s)|\le C\|u\|_2^2 m(|s|)$, including the cancellation at zero for real tests. Thus $M_u$ is analytic and is a continuous quadratic form in $u$. For any nonzero $u$ it is not identically zero, since $q M_u(q)\to\beta_u(0)>0$ as real $q\downarrow0$.

In finite space there exists an eigenvalue $\lambda=a+i b$ of $A$ with $a>|b|$. Indeed the trace of $A^2$ equals the trace of $L^2$, strictly positive by the diagonal squares and nonnegative off-diagonal products. Rotate a right eigenvector so its real and imaginary parts are orthogonal, with nonzero real part. Let $u_*$ be this real part scaled to norm $\sqrt 2$. For a real eigenvalue simply take a real eigenvector. Resolving the real part as a sum of the eigenvector and its conjugate gives
$$
D_{u_*}(s)=\operatorname{Re}\left(\frac1\lambda-\frac{\lambda}{\lambda^2+s^2}\right)
=\frac{a s^2(s^2+a^2-3b^2)}{|\lambda|^2|\lambda^2+s^2|^2}.
$$
For $\theta=\arg\lambda$,
$$
M_{u_*}(q)=\frac{\pi|\lambda|^{-1-q}\cos((1+q)\theta)}{2\sin(\pi q/2)} .
$$
Indeed integrate the two conjugate rational kernels separately by the beta integral, continued from positive real $\lambda$ to the right half-plane. This transform is zero-free for $0 < \operatorname{Re}q < 1$ and positive on the real interval $(0,1]$. The real kernel can be negative initially, but changes sign at most once from negative to positive.

We need two properties in either space. First, for each $q$ in $0 < \operatorname{Re}q < 1$ some real test has $M_u(q)\ne0$. This follows above for finite space. In a diffusion use $u=\sqrt{2\lambda_n}\,v_n$ from Lemma 3. Then $\lambda_n^q M_u(q)$ tends to $\pi/(2\sin(\pi q/2))$ by the weighted estimate there and dominated convergence. Second, on an open nonempty set of tests $u$, uniformly for real $r$ near one,
$$
\int_t^\infty e^{-r y} D_u(e^y)\,dy\ \ge c\min(1,e^{-rt})\qquad(t\in\mathbb R).
$$
For the finite witness this follows from positivity of the full integral, the single-sign-change property and the positive limit of $D_{u_*}$ at infinity. In the diffusion case take one large fixed $n$ as above, for which $D_u(s)$ is comparable to $m(s/\lambda_n)$ on the real axis. Openness follows by integrating the polarized norm bound for $D$. In the diffusion case restrict this open set further to a neighborhood where $D_u(s)$ remains comparable to $m(s)$ on the real axis, possible by the same bound with $n$ fixed.

Fix $v$ real with $(C^2-(C^2)^*)v\ne0$ by irreversibility. Use the space of real centered tests, in the diffusion case smooth ones supported in a fixed compact interior set containing the tests for this skew pairing and all sufficiently large localized modes. Give it its complete smooth topology. Select $u$ in the preceding open set with $\langle u,(C^2-(C^2)^*)v\rangle_\pi\ne0$ and $M_u(q)\ne0$ at every zero of $M_v$ in that strip. Indeed these are countably many open dense requirements by analyticity, nontriviality of the respective linear or quadratic forms and the Baire theorem. These two tests are now fixed. Choosing $z=u\pm i v$ gives the positive initial derivative in §3 with the appropriate sign.

**Joint inversion and the upper cutoff.** Use $F,f,p$ as in §10 with this $z$ and put $k_j(t)=e^{-pt}D_j(e^t)$ for $j=u,v$. Their transforms $M_j(p+i\xi)$ have no common zero. In the approximation of §12 replace the single inverse multiplier by
$$
\widehat l_j=\frac{\chi(\xi/M)\overline{\widehat k_j(\xi)}}
{|\widehat k_u(\xi)|^2+|\widehat k_v(\xi)|^2}.
$$
These again give real Schwartz densities and $\sum k_j*l_j*P$ approximates $P$ through the required orders. Choose positive constants $A_u,A_v$ such that $\sum A_j\int k_j=\int f$, possible with $A_v$ small since $\int k_u>0$. Set $a_j=A_j-\tau l_j*P$, retaining positive real parts by choosing $\tau$ small. As in §12 this realizes the normalized template on the line.

After retaining $x\le0$ add $C_*e^{\gamma x}$ to $a_u(x)$ there, where $\gamma=(1-p)/2$. The additional subtracted function divided by $C_*$ is
$$
e^{\gamma t}\int_t^\infty e^{-(p+\gamma)y}D_u(e^y)\,dy .
$$
For $p$ sufficiently close to one it is bounded below by a positive constant times $e^{\gamma t}$ on $t\le0$ and $e^{-pt}$ on $t\ge0$, with corresponding upper bounds also for each fixed number of derivatives by the sector estimates. It thus dominates the omitted tail $O(e^{(2-p)t})$ on the left and the retained $O(e^{-pt})$ bound on the right after choosing $C_*$ large. Translation far enough left preserves every core margin.

Both losses are realized by separate real cosine trains at unit frequency, with spatial vectors $\sqrt{a_j}\,j$ for $j=u,v$. The rectangle estimate, compact pulse realization, guard estimates and holomorphic inverse in §12 require only the upper kernel bounds, bounded coefficient derivatives and the strict margins just obtained. Specifically (8) uses the retraced pair and these two straight-line trains, and (10) uses the weights in (24), independently of the sign of each loss. Thus no individual lower bound as in (5) is needed. This proves the full realization and perturbation conclusions, with (27) unchanged. For the lower bounds of §13 in finite space take two double contacts or one double contact in this finite-cycle construction, removing the scalar. The maxima are nondegenerate, the slow and fast limits strictly lower, and the potentials have zero cycle mean as required there. This proves the theorem. $\square$

**Proposition 13a (sharpness of the two-profile bound).** Even among irreversible three-site generators, one real spatial profile cannot suffice in general, allowing arbitrary bounded stationary ergodic temporal modulation and arbitrary bounded stationary spatially constant offsets on the same ergodic flow. In fact for some such generators every sufficiently weak one-profile signal has growth at most the slow limit, strictly below unless temporally constant after spatial centering. The smallness threshold is uniform over the temporal signal and the direction of the spatial profile.

Take $L=\Pi-I+\delta(R-I)$, where $\Pi$ averages the three sites and $R$ cyclically permutes them, with small fixed $\delta>0$. The invariant law is uniform and detailed balance fails. For every real centered unit $v$,
$$
D_v(s)\ge c m(s),\qquad s\ge0 .
$$
Indeed at $\delta=0$ this is $s^2/(2(1+s^2))$ for $D_v$. The quotient by $m$ extends jointly continuously at both ends for small $\delta$, by the real resolvent expansions and cancellation of the linear term. Use compactness.

Ignore scalar offsets, which shift all rates equally, and write $V=\epsilon v a(s)$ with $a$ real and $|a|\le1$. Write $\nu$ for the spectral measure of the stationary scalar signal, so $\mathbb E a(0)a(t)=\int\cos(t\xi)\,d\nu(\xi)$. This is Bochner's theorem, with mean-square continuity following by integrating the squared translation difference on a fixed interval and using stationarity and bounded convergence. Put $J_w=\int m(w|\xi|)\,d\nu(\xi)$ for real $w>0$. By (4), the quadratic coefficient of $\Lambda(w)-\Lambda_0$ is $-2\int D_v(w|\xi|)\,d\nu(\xi)\le-2cJ_w$.

For clarity we verify a uniform remainder on this same scale. In the notation of (27) use the real speed $w$ and complex amplitude on a fixed small disk. Put $H(s)=\mathbb E|a(-s)-a(0)|^2$. Then $\int_0^\infty\|K_w(s)\|H(s)\,ds\le C J_w$ by (2) and $1-\cos t\le 2m(|t|)$. The contraction estimate for $d$ now gives $\mathbb E\|d_0\|^2\le C|\epsilon|^2 J_w$ by Cauchy–Schwarz. In estimating $I(s)$, regard the test $g$ and frozen $U$ as functions of the scalar argument. Subtract inside the expectation the integral
$$
\int_{a(0)}^{a(-s)}(g(x),M U'(x))\,dx .
$$
It has zero expectation by stationarity, being a primitive difference. The remainder is bounded in expectation by $C\|g\|_{\mathrm{Lip}}\|M\|H(s)$ since $U'$ is uniformly bounded by the differentiated frozen contraction. Replacing the test in the linear term as in §12 costs at most $C|\epsilon|\|g\|_{\mathrm{Lip}}J_w$ before its outer amplitude factor, by Cauchy–Schwarz. The quadratic term costs at most $C|\epsilon|^2\|g\|_{\mathrm{Lip}}J_w$ there. The same iteration of the transpose test map thus gives $|D(g)|\le C|\epsilon|\|g\|_{\mathrm{Lip}}J_w$, hence $|\Lambda(w)-\Lambda_0|\le C|\epsilon|^2J_w$. The frozen mean is the slow limit by this bound. Cauchy's estimate yields a remainder $O(|\epsilon|^3J_w)$ after the quadratic term on a smaller disk. This proves strict loss for all positive speeds when $J_w>0$. Otherwise the signal is constant in time up to null sets, since its spectral measure is then supported at zero. In particular a bounded persistence interval separated from zero with no other persistence is impossible with a single weak profile for this irreversible generator.

The obstruction persists if one also adds a sufficiently small **time-independent spatial potential** $B$. Indeed conjugate $L+B$ by its positive eigenvector and subtract its principal eigenvalue as in (18). The transformed migration generator and its stationary law vary continuously at $B=0$ by simplicity. The compactified quotient argument therefore still gives the same positive lower bound up to a factor two for its real centered unit vectors. The contraction constants and the scalar spectral estimate can likewise be chosen uniformly on a small compact neighborhood. Centering the modulated vector in the new stationary law changes only a scalar signal, with its remaining norm bounded by a fixed multiple of the original norm. The same argument permits all sufficiently small perturbations of the migration rates about the chosen generator, still away from detailed balance by shrinking the neighborhood. In particular, for this open family of irreversible three-site generators, **any two sufficiently weak state potentials** under stationary ergodic switching have no growth above the slow limit at any speed. Take the first as $B$ and modulate the difference by a zero-one signal. The slow-regime test of [3, Theorem 6.1(c)] concerns two-state periodic or Markov forcing. Our all-speed conclusion here is for the indicated open family and does not claim monotonicity or settle the arbitrary-amplitude two-state question.

### 16. An input criterion and arbitrarily dense groups of global maxima

There are two issues with the lower inequality of (25). It refers to an output, and it is not clear whether comparable roughness of the input alone would do as well. We give a covariance criterion for the weak family and show that the distinction matters even for the **exact global optimum**, with no variation of the spatial operator.

**Theorem 14.** Fix a bounded spatially centered stationary ergodic profile $r$ satisfying the first bound in (25), $0 < p < 1$. Define from its two-time correlations and the free semigroup alone
$$
J_r(w)=\int_0^\infty\mathbb E\big(r(0),T(u)[r(-wu)-r(0)]\big)\,du,\qquad w>0.
$$
The following are equivalent.

* $\liminf_{x\to-\infty} e^{-px}\sup_{x\le t\le x+1}|J_r(e^t)|>0$.
* The second bound of (25) for $\epsilon r$ holds with $c=c_0\epsilon^2$, $c_0>0$, uniformly for all sufficiently small nonzero real amplitudes, with a common $x_0$.

Hence in the infinite maximum-set classification one can replace (25) by its first bound and the correlation test on the profile, at sufficiently small amplitude depending on the profile. For sufficiency one may tune the profile at the operating amplitude, with uniform constants in the test and the amplitude restriction for the constructed family for a given list.

In contrast, in either spatial setting of Theorem 13 fix any irreversible migration operator, $0 < \alpha<1/2$, and $p$ sufficiently close to one from below with $p>2\alpha$. In each of countably many groups prescribe **any nonempty finite list** of distinct offsets in $[-1/4,1/4]$ and positive even orders at these offsets. There is no bound on the group sizes or orders. There are log centers $t_j\downarrow-\infty$, with gaps exceeding any prescribed sequence of finite lower bounds, such that the speeds obtained by exponentiating all the translated offsets are exactly the global maximizers, of exactly those contact orders. Both the periodic and mixing regenerative realizations are possible with the same centers, separately tuned. Only the two fixed spatial patterns of Theorem 13 are needed. The potentials are arbitrarily weak, smooth in space for diffusions, centered as in Theorem 1 and temporally $C^\alpha$. In fact for each realization
$$
\mathbb E\|V(s)-V(0)\|_\infty^2\asymp |s|^p\quad(s\to0),\qquad
\Lambda(w)-\Lambda_0=o(w^p)\quad(w\downarrow0).
\tag{30}
$$
The two-sided increment constants can depend on the amplitude. This gives sharp failure of the local count restriction without a response condition. The group centers here are chosen sufficiently sparse, not prescribed at arbitrary distances.

*Proof of the test.* The proof of (27) gives its bound on a small **complex amplitude disk** for $V=\epsilon r$, with constants uniform on the disk. The frozen formula and (4) identify the second coefficient of the excess as $J_r$, with the constant and linear terms zero. Cauchy's formula thus gives
$$
\big|(\Lambda(w)-\Lambda_0)/\epsilon^2-J_r(w)\big|\le C|\epsilon|w^p,\qquad 0 < w\le1 .
$$
This proves both directions. The contraction radii and constants can be taken uniformly with bounds on $\|r\|_\infty$ and its mean-square increment constant. In the infinite construction of Theorem 10 the strict lower estimate for the normalized excess sufficiently far left off the outer intervals persists at zero amplitude and uniformly in the parameter box. Thus the selected inputs satisfy the correlation test before multiplication by the operating amplitude, even though exact interpolation need only hold at that amplitude.

*An approximation with vanishing relative error.* Use the two real tests $u,v$ of §15 and their complex combination $z$ to form the positive-integral pair $F$ of §10, $f(t)=e^{-pt}F(e^t)$. We first make a single loss with no Mellin zero on the working line. Choose
$$
d_0(s)=D_u(s)+\zeta D_v(e^b s),\quad |b|\le1,\quad \zeta=a'e^{-pb}>0.
$$
On $q=p+i\xi$ the combined transform is $M_u(q)+a'e^{i b\xi}M_v(q)$. Fix $a'$ so small that the two moduli differ at zero frequency. The difference of their squared moduli (meaning $|M_u|^2-(a')^2|M_v|^2$) is real analytic, so equality can occur at only countably many nonzero frequencies. At each, both moduli are nonzero by §15 and the phase condition excludes only countably many $b$. Choose a remaining $b$. For all sufficiently small $a'$ the strict weighted tail bounds of §15 hold for this $d_0$ at exponents $p$ and $p+\beta$, $\beta=(1-p)/2$, uniformly in that dilation, by integrating the upper loss bounds. In particular $k(t)=e^{-pt}d_0(e^t)$ has positive integral, though it need not be pointwise positive. We have $|k|+|f|\le C J(\operatorname{Re}t)$ in a strip for $J(t)=e^{-pt}\min(e^{2t},1)$. Put $A_0=\int f/\int k$.

For each smooth positive density $a$ on $(-\infty,0]$ in a fixed compact subinterval of $(0,\infty)$ with uniformly bounded first derivative, consider
$$
P_a(t)=\int_{-\infty}^0[f(t-x)-a(x)k(t-x)]\,dx-C_*\int_{-\infty}^0 e^{\beta x} k(t-x)\,dx.
\tag{31}
$$
For any $\xi>0$ we can realize, with a common choice of slots, the following approximation to (31) in a fixed narrower strip. Put $Z(t)=e^{-pt}D_*(\Lambda(e^t)-\Lambda_0)/\epsilon^2$ with no common pulse division. Then
$$
|Z(t)-P_a(t)|\le\xi\min(1,e^{-p\operatorname{Re}t}),\qquad
\sup_{\operatorname{Re}t\le-R}|Z(t)-P_a(t)|\longrightarrow0
\tag{32}
$$
uniformly in that strip, in the densities and at all sufficiently small amplitudes. The same statement holds in each fixed derivative order on the real line, with a constant factor depending on the order.

Here are the details of (32). Subdivide each interval $[-j-1,-j]$, $j=0,1,\ldots$, into $M_j$ equal parts of width $\Delta_j=1/M_j$ and use right endpoints $x$, $\sigma=e^x$. The quadrature error in the strip is bounded by a constant times the sum over cells of $\Delta_j^2 J(\operatorname{Re}t-x)$ by the first derivative bounds. Take $M_j$ uniformly large and tending to infinity. The index $j$ here labels mesh intervals independently of the groups used below. Include the last term by sampling $a_*(x)=a(x)+C_*e^{\beta x}$, with the same quadrature estimate. For each ordinary cell take a retraced pulse as in (24) with coefficient $a_*(x)$, using two successive real trains in modes $u,v$ of frequencies $1,e^b$ and coefficients $\sqrt{a_*(x)},\sqrt{\zeta a_*(x)}$ respectively, with the same loss weight as in $d_0$. Use pair normalization $H_j=2P_j$ and duration $O(H_j)$, where $P_j$ is the length of one forward train. Take $H_j$ large enough that the relative errors of (8) are uniformly small and tend to zero as $j\to\infty$. The unscaled pulses and their first two time derivatives are bounded independently of length, in any fixed spatial norm. Take guards of unscaled length $G_j$, uniformly large and tending to infinity.

With cell mass $B=\Delta_j$ take
$$
N_x=\left\lceil B\sigma^{p-1-2\alpha}/H_j\right\rceil,\qquad
A_x^2=\frac{B\sigma^p}{N_x\sigma H_j}\le \sigma^{2\alpha}.
$$
Use $N_x$ copies of amplitude $A_x$ at time scale $\sigma$. One can take $M_j,H_j,G_j$ growing arbitrarily slowly after their initial choices. Indeed (8) requires only convergence, and taking $H_j$ through integer multiples of $4\pi$ tending to infinity suffices. The sum of slot durations is bounded by a constant times
$$
1+\sum_{j\ge0}(H_j+G_j)(M_j e^{-j}+e^{-(p-2\alpha)j}/H_j),
$$
finite for polynomial growth. The Hölder and centering assertions follow as in §5. For an isolated copy the normalized nonlinear error has the additional factor $O(|\epsilon|A_x)$, uniformly in training length. In Lemma 4 all sup estimates before integration are independent of length, so its constant after integration is $O(H_j)$, canceled here by the normalization. The response is paired only on the support of the input.

For interactions, use (11)–(12) directly, with the two reserved distances now $G_j\sigma$ for the corresponding occurrences, each with its own index and scale. After log normalization the error is bounded by a constant times the sum of
$$
B e^{-p y}\exp(-c G_j e^{-y}),\qquad y=\operatorname{Re}t-x.
$$
Indeed the integrated squared size per cell is bounded by $C B\sigma^p$ by the copy identity, uniformly in the cells. The sum is uniformly small relative to $\min(1,e^{-p\operatorname{Re}t})$ on the left half-strip by taking large guards: split at a large fixed positive $y$ and use the exponentially summable upper tail. On the right half-strip this argument alone does not give arbitrary relative accuracy as $\operatorname{Re}t\to+\infty$. Use there the fast-group primitive argument of §5. The primitives of the unscaled pulses are uniformly bounded in graph norm independent of length by (8), and the total squared norms of the input and its primitive times $D_*$ are uniformly bounded by $C\sum B\sigma^p$. Consequently all quadratic interactions, including subtraction of isolated ones, are bounded by $C e^{-\operatorname{Re}t}$ before log normalization, with constants independent of the guards. The nonlinear difference is bounded by $C|\epsilon|$ there before log normalization by (11), stationarity and Cauchy's estimate in amplitude. First choose the right cutoff large, next the common lower bound on guards to cover the remaining bounded right region, then the amplitude small. As $\operatorname{Re}t\to-\infty$ all interaction, isolated and quadrature errors tend to zero after log normalization. Here $e^{-p y}\exp(-c G_j e^{-y})\le C J(y)$ for $G_j\ge1$. Each error is dominated by an absolutely summable translate bound $C\sum BJ(\operatorname{Re}t-x)$. Outside a fixed range of $|y|$ the sum is uniformly small, while inside it the mesh, pulse errors and $A_x$ tend to zero and $G_j$ to infinity. This proves (32), including derivatives by Cauchy's formula.

*Design at successively smaller signal levels.* On the entire real line $f-A_0 k$ has integral zero. For group $j$, form on $[-1/2,1/2]$ the negative monic product with the prescribed roots repeated according to their orders. Add the Newton coefficients in a sufficiently small real cube as in (28), and interpolate to the constant $-1$ outside $[-1,1]$, retaining strict negative margins off the core. Denote the result by $-1+B_j$. Write $q_j$ for its total order on the core. Choose $\delta_j>0$ so that any error at most $10\delta_j$ through order $q_j$ on the core and in value elsewhere preserves the face signs of all prefix divided differences, negativity off the core and strict negativity of the order-$q_j$ derivative on the core. This is possible by §12. We may assume $\delta_j<1/100$. Use §10 with the fixed zero-free transform to choose a compactly supported smooth density $l_j$ with
$$
\|k*l_j-B_j\|_{C^{q_j}(\mathbb R)}<\delta_j .
$$
Use linearity on the finitely many coefficient functions for uniformity and continuity in the cube. These bounds may cost arbitrarily large norms. Choose $\gamma_j>0$ decreasing to zero so small that $\gamma_j\|l_j\|_{C^1}\le\min(2^{-j},A_0/4)$ uniformly. Take $\gamma_1\le1$. The full density on $x\le0$ will be
$$
a(x)=A_0+\gamma(x)/\!\int k-\sum_{j\ge1}\gamma_j l_j(x-t_j).
\tag{33}
$$
The smooth positive function $\gamma$ is nondecreasing, equal to $\gamma_j$ on broad plateaus about $t_j$, equal to $\gamma_1$ to the right of the first plateau, and satisfies $|(\log\gamma)'|\le b_0 < \min(p,2-p)$ for a fixed positive $b_0$. It can be extended constantly on the right. Take all translated supports disjoint and strictly to the left of zero. Thus (32) can be prepared independently of all centers and plateau lengths.

To see that the choices can be made simultaneously, let $D=k*\gamma/\int k$ on the full line. The log slope bound gives $c\gamma(t)\le D(t)\le C\gamma(t)$ with fixed $c,C>0$, if $b_0$ is chosen sufficiently small. Indeed
$$
|D(t)/\gamma(t)-1|\le\frac{\int |k(y)|(e^{b_0|y|}-1)\,dy}{\int k}<1/2
$$
by dominated convergence. This avoids assuming positivity of the loss at every speed. Around each center choose a radius $R_j>1$ containing the density support in local coordinates, so large that outside it
$$
\gamma_j |(k*l_j)(t-t_j)|\le \varepsilon_j\gamma(t).
$$
Indeed $\gamma(t)\ge\gamma_j e^{-b_0|t-t_j|}$ and the convolution has exponential tails. Choose positive $\varepsilon_j$ with sum below $c/8$. Require all these neighborhoods disjoint. Extend each plateau far enough beyond the neighborhood that $D$ differs from $\gamma_j$ there by less than $\delta_j\gamma_j$ through order $q_j$, by differentiating the convolution kernel and using the same integrable tails applied to derivatives of $k$ and to $\gamma(x)/\gamma_j-1$. Also require that on neighborhood $j$ the sum of all other translated terms after convolution, through order $q_j$, is below $\delta_j\gamma_j$. For each pair $i,j$ impose the individual bounds $2^{-i}\delta_j\gamma_j$ for the influence of $i$ on $j$, and conversely. They are met by moving the later center sufficiently far left, since each pair involves only finitely many derivatives.

Before the cut at zero, the whole-line model is $-D+\sum_j\gamma_j(k*l_j)(t-t_j)$. Choose $C_*$ as in §15 so (31) only decreases it for $t\le0$ and gives at most $-e^{-pt}$ on the right. The modification costs $O_j(e^{\beta t})$ through any required fixed order on the far left. Use the density bounds from (33) and fix the cutoff constant before selecting the mesh or the centers. First fix (32) with $\xi < \min(1/2,c\gamma_1/8)$. Put the first neighborhood so far left that both the modification and the errors in (32) are below $\delta_1\gamma_1$ there through order $q_1$. To place each next plateau, keep $\gamma=\gamma_j$ until the value error in (32) is below $c\gamma_{j+1}/8$ everywhere farther left. Only then decrease to $\gamma_{j+1}$ going left, over as long a smooth transition as necessary. Place the next neighborhood still farther left to meet the derivative and pairwise bounds, allowing the full prescribed plateau padding on both sides. These are finitely many constraints at each step, with no maximum gap. This proves that $Z$ is strictly negative outside all cores and, in each neighborhood, $Z/\gamma_j$ has the required accuracy relative to $-1+B_j$ on its core and in value off the core. Explicitly the five errors on neighborhood $j$ come from template approximation, plateau convolution, other groups, cutting at zero and physical realization, each at most $\delta_j\gamma_j$. Off the neighborhoods on $t\le0$ one has $Z(t)\le-3c\gamma(t)/4$. All estimates are uniform over the coordinate cubes. Use the larger error bounds for the two clocks at every choice so their centers agree.

Impose all prefix divided differences equal to zero by the finite-box and diagonal argument of §6. Coordinatewise continuity follows from compact support at each group, vanishing amplitudes of the later slots and (3). Rolle's theorem in each core excludes extra zeros and higher multiplicities. Equivalently at a non-node in a core, the Hermite remainder is the product of the node differences times a strictly negative order-$q_j$ derivative at an intermediate point divided by $q_j!$. The scalar excess therefore has exactly the claimed maximal points. Since $a(x)\to A_0$ as $x\to-\infty$ by (33), (31) tends to zero on the left by translation and dominated convergence. This and (32) give the second assertion in (30). For the increment upper bound use the proof ending §12 with weights $B\sigma^p$. For the lower bound take all cells with $|s|\le\sigma\le2|s|$. Their masses sum to at least a fixed positive constant for small $s$ by mesh refinement. On the central part of each forward train both evaluation times are on its uncut harmonic with phase difference between $1/2$ and $1$ in absolute value. Integration of the squared spatial $L^2(\pi)$ norm of the difference over complete periods there gives at least a fixed positive multiple of $N_x A_x^2\sigma H_j=B\sigma^p$ for each cell, since the harmonic is nonzero. Stationary averaging and the fixed amplitude factor give the desired lower bound in spatial sup norm. This proves Theorem 14. $\square$

### 17. A finite complexity bound and its sharp order on three sites

Here the generators are chosen before taking a weak-signal limit. They can be nonnormal and need not be diagonalizable. We count real zeros on the positive axis, with multiplicity. In particular a global maximum costs at least two zeros of its level equation.

**Theorem 15.** Fix irreducible spatial and environmental generators $L,Q$ on $n,m\ge2$ states, respectively, and let $d=(n-1)(m-1)$. Remove the static background and scalar shifts as specified below. For every sufficiently weak nonzero remaining potential the following bounds for the **actual growth curve** hold simultaneously.

* Every horizontal level has at most $d$ contacts, counting orders. There are at most $\lfloor d/2\rfloor$ distinct global maximizers and at most $2d-2$ critical speeds counted with multiplicity.
* One can replace $d$ throughout by the degree $D$ of the reduced denominator of the quadratic response (34) of the remaining direction. The smallness threshold is uniform over directions, including directions approaching cancellation of poles, with the conjugated generator fixed. With the original bound $d$ it can be taken uniformly over compact families of irreducible generators and static backgrounds. On such compact families and for any fixed bound on the remaining potential, even outside the weak regime, the level and critical counts have a finite uniform bound for nonconstant curves.
* The compressed level and global optimizer bounds are attained. Fix the same unit-rate three-site directed cycle for all $K\ge1$. An irreducible $4K$-state environmental chain can realize exactly $K$ equal nondegenerate global maxima above both endpoint limits with $D=2K$. One slightly lower level has exactly $2K$ simple contacts. The potentials may be arbitrarily weak, using the two spatial Fourier patterns of the three-cycle.

Consequently on this fixed three-site system the least number of environmental states allowing $K$ global optima on a nonconstant curve, with one environmental generator fixed for arbitrarily small signals (small in absolute norm, so static backgrounds stay bounded), lies between $K+1$ and $4K$. The same bounds hold for attaining $K$ bounded persistence windows with disjoint closures in the positive axis and with both endpoint limits negative. The bound on the state cost concerns the number of optima, with their positions left free. We do not assert a generator-independent weak threshold when rates or stationary probabilities degenerate.

*Normalization and degree.* Take $\bar V=\sum_i\nu_i V_i$ and use the conjugated generator $\mathcal L$, invariant probability $\mu$ and fast limit $\lambda$ of §9. Replace $V_i-\bar V$ by $R_i=V_i-\bar V-\mu(V_i-\bar V)$. The removed scalar process has stationary mean zero. The curve is constant if $R=0$. Otherwise set $\epsilon=\|R\|_{L^2(\nu\otimes\mu)}$ and $r=R/\epsilon$. Then $r$ belongs to the double-centered tensor product $H_Q\otimes H_L$ of the mean-zero spaces for $\nu,\mu$. On these spaces set $A=-\mathcal L$ and $S=-Q^*$, the adjoint being taken in $L^2(\nu)$ for the environmental factor. Conditional expectation of the past given the present in (4) gives
$$
B_r(w)=\left(r,(I\otimes A+wS\otimes I)^{-1}r\right)_{\nu\otimes\mu}.
\tag{34}
$$
Indeed in physical lag $t$ the two semigroups are $e^{-wtS}$ and $e^{-tA}$, and their tensor product integrates to the inverse. Each centered generator has a positive coercivity bound by §15. Thus the determinant has no nonnegative real zeros, has degree $d$ and yields a rational function with numerator of degree at most $d-1$. We have $B_r(0)>0$ and
$$
B_r(w)=b_r/w+O(w^{-2}),\qquad b_r=(r,(S^{-1}\otimes I)r)>0 .
$$
The coefficient is bounded away from zero on the unit sphere by coercivity and compactness. After cancellation the denominator degree is $1\le D\le d$, the numerator has degree $D-1$, and the derivative numerator has degree at most $2D-2$.

*Transferring the count to nonzero amplitude.* Put $G=(\Lambda-\lambda)/\epsilon^2$. The remainder estimate needed for large $w$ follows from forward conditioning in (3). The random factor $F_{r(-u)}(Y(-u))$ is measurable in the history through time $-u$. Hence even for complex $w$ in the sector of §2,
$$
G(w)=\int_0^\infty \mathbb E\left(
(e^{uQ}r)_{i(-u)},K_w(u)F_{r(-u)}(Y(-u))
\right)_\mu\,du ,
$$
where $i$ denotes the environmental state, $r(s)=r_{i(s)}$ and $K_w$ now uses $\mathcal L$. The first factor decays as $C e^{-c u}$ by environmental centering. In the second factor replacing $F_{r(-u)}(Y(-u))$ by $r(-u)$ costs $O(\epsilon)$ before applying the kernel. This gives
$$
|G(w)-B_r(w)|\le C\epsilon/(1+|w|).
$$
Cauchy's estimate on circles of radius proportional to $w$ gives $|G'(w)-B_r'(w)|\le C\epsilon/w^2$ on the real ray for $w\ge1$. Thus $G'<0$ beyond a fixed cutoff for all sufficiently small $\epsilon$.

At bounded speeds, including zero, the Poisson construction of §9 gives local holomorphic boundedness for $G$ itself. In fact the instantaneous rate from normalized initial direction $1$ is $\epsilon(r,Y)$ after removal of the shifts. Its sup bound is $C\epsilon^2$ and the difference of successive finite-past approximations at lengths $j,j+1$ is at most $C\epsilon^2 e^{-c j}$ by the contraction estimate following (3), starting with a direction discrepancy $O(\epsilon)$. Thus division by $\epsilon^2$ is harmless in the Poisson series. All constants so far can be uniform for compact families as stated, since the invariant probabilities, principal transforms and centered coercivity bounds vary continuously and remain nondegenerate.

Suppose a bound fails along a sequence $\epsilon\to0$. Pass to a convergent subsequence of the data including the unit directions. On every bounded speed interval including zero, normal-family compactness and convergence on the real positive axis imply locally uniform complex convergence to the limiting rational response, also for derivatives. For fixed generators and background, the reduced denominators up to normalization have only finitely many possibilities, being divisors of the same determinant. Take one fixed divisor along the subsequence. The limiting denominator degree is therefore at most its degree $D$. For varying data in compact sets use the ambient degree $d$ instead.

All critical points lie in a common compact interval, so counting in small complex neighborhoods of the zeros of the limiting derivative by the argument principle gives the asserted derivative bound, including any zeros moving towards zero. For level equations normalize the levels by the same affine transformation as $G$. Only bounded normalized levels need be considered, so take a subsequential limit $\ell$. If $\ell\ne0$ all roots remain bounded and the limiting numerator for $B_r-\ell$ has degree at most $D$ (or $d$). If $\ell=0$, the numerator has degree at most $D-1$ (or $d-1$) and at most one simple root can escape to infinity by strict tail decrease. These facts give the bound in both cases. In using the argument principle one may enlarge the fixed cutoff slightly to avoid any limiting root at its endpoint.

For the assertion at bounded arbitrary amplitude it remains to treat $\epsilon$ bounded away from zero. In §15 the finite-space proof of (23) has uniform constants on the resulting compact data set. In fact the finite Poisson inverses, generator norms, state potentials and the positive block bounds in (17) are uniformly controlled there. The coefficient in (23) has a positive minimum by its equality criterion. Thus the same interpolation argument gives a common strictly decreasing tail. The Poisson series in §9 gives locally uniform convergence on bounded speed intervals along converging data, by continuity of each finite-history expectation and uniform summability. The limit is nonconstant by Theorem 7. The same zero-count argument on a compact interval and at most one tail crossing prove uniform finiteness.

*Sharp construction.* Let $L f(x)=f(x+1)-f(x)$ on the three-cycle and let $\phi(x)=\exp(2\pi i x/3)$, so $-L\phi=(a-i b)\phi$ with $a=3/2$, $b=\sqrt3/2$. Partition the environmental states into $K$ four-cycles, indexed by $j=1,\ldots,K$. For $T>1$ set $s_j=T^{j-1}$. Run a forward cycle at rate $1/s_j$ in group $j$ and, in addition, reset to a uniform environmental state at rate $\eta=T^{-K}$. These rules specify $Q$ before speed multiplication. Its invariant law is uniform. Let $\psi_j$ vanish outside group $j$ and equal $\exp(\pi i l/2)$ at position $l=0,1,2,3$ in the group. Then $-Q^*\psi_j=(\eta+(1+i)/s_j)\psi_j$. For positive weights $p_j$ use the double-centered input
$$
r_p=\sum_{j=1}^K\sqrt{2Kp_j}\operatorname{Re}(\psi_j\phi).
$$
The products and their conjugates are orthogonal with squared norm $1/K$. Without imposing unit normalization, (34) gives
$$
B_{r_p}(w)=\sum_{j=1}^K p_j H_{\eta s_j}(w/s_j),\qquad
H_\delta(t)=\operatorname{Re}\frac{1}{a-i b+(1+\delta+i)t}.
$$
In particular the reduced degree is at most $2K$. The function $H_0$ has positive derivative at zero since $2ab>a^2-b^2$, and tends to zero at infinity. Let $h=\max_{t\ge0}H_0(t)>b_*=H_0(0)>0$ and choose a compact interval $I$ inside the positive axis with the maximum interior and both endpoint values strictly smaller than $h$.

On $s_j I$ the maximum of $B_{r_p}$ converges as $T\to\infty$ to
$$
(Mp)_j=h p_j+b_*\sum_{l>j}p_l .
$$
Indeed the earlier terms tend to zero, later ones to their frozen values, and the current term converges after rescaling on $I$. Convergence is uniform on compact weight boxes. The triangular system $Mp=\mathbf 1$ has the strictly positive solution $p_j^*=h^{-1}(1-b_*/h)^{K-j}$, with slow value $b_*\sum p_j^*=1-(1-b_*/h)^K<1$. Use coordinates $Mp=\mathbf 1+y$ with $\|y\|_\infty\le\rho$ so small that weights remain positive, the slow value remains strictly below one and all limiting window endpoint values remain strictly below one.

Fix $T$ large so the windows are disjoint, the endpoint gaps persist and the maximum errors are below $\rho/4$. Then use the actual potential $\sigma r_p$ for any sufficiently small $\sigma>0$. By §2 the scaled exponent $\Lambda/\sigma^2$ differs uniformly from $B_{r_p}$ by less than $\rho/4$ and preserves all strict endpoint gaps, including the slow gap. Its fast limit is zero. The vector of its window maxima minus one is continuous in $y$ and differs from $y$ by less than $\rho/2$. The box argument of §6 sets all these maxima equal to one simultaneously. Each window contributes at least a double zero of $\Lambda/\sigma^2-1$. The compressed bound applies uniformly since $\|r_p\|$ is bounded and normalization does not affect the degree. Thus $D=2K$, all $K$ maxima are nondegenerate and there are no other contacts. The endpoint gaps and continuity exclude larger values anywhere. Lowering the level slightly gives two simple crossings near each maximum and no others. Subtract that physical level as a common constant for the persistence assertion of §14. Conversely $K$ separated bounded positive windows with both limits negative require at least $2K$ contacts. The ambient bound $2(m-1)$ gives the stated lower bound on states, just as for $K$ global maximizers. $\square$

### 18. Global selection in a system with reciprocal competition

There are precedents for stability boundaries and selection in competition-diffusion systems [5,22,26], parabolic persistence and attraction criteria [20,21], invasion tests and threshold geometry in switched nonspatial models [23,24], and conclusions in time average at criticality [25]. None of the stability implications of a sign test are assumed below.

We ask whether one can control the outcome between interacting populations when **neither population on its own needs a nonmonotone growth curve**. We use identical migration and symmetric competition, with a single common spatial pattern. Write
$$
u_t=Lu+u(V_1-u-\beta v),\qquad
v_t=Lv+v(V_2-v-\beta u),\qquad 0 < \beta<1 .
$$
Here $V_i=V_i(wt,x)$ and the reflection is unchanged. In finite space the products are sitewise. Each species starts nonnegative, continuous and not identically zero. For the next theorem all potentials are periodic with a common period in environmental time. Use the supremum norm over space for convergence. Exclusion of species one means $u\to0$ and convergence of $v$ to its positive periodic solution in isolation, and conversely for exclusion of species two.

**Theorem 16 (prescribing both exclusion sets).** Fix either spatial operator of §15, reversible or irreversible. Fix even the spatial pattern $h$, any nonzero centered real smooth test supported in the interior in the diffusion case, any nonzero real centered vector in finite space. Let $E_1,E_2$ be disjoint compact subsets of $(0,\infty)$ each a finite union of closed intervals and points, allowing the empty set. Then for all $\beta<1$ sufficiently close to one there are arbitrarily weak environments of the form
$$
V_i(s,x)=\epsilon^2 M+\epsilon h(x)b_i(s)
$$
such that the following hold simultaneously.

* The $b_i$ are real zero-mean trigonometric polynomials with the same period, the same mean square and the same set of nonzero frequencies. The two species thus have identical temporal means and variances at each location. Both survive in isolation at **every** speed.
* At precisely the speeds in $E_i$ species $i$ is excluded. At all speeds outside $E_1\cup E_2$ there is a unique strictly positive periodic pair attracting every indicated initial condition. The assertion includes both tails of speeds.
* Prescribe any odd positive orders at the endpoints of the nontrivial components of $E_i$ and any even positive orders at its isolated points. These are exactly the orders of the corresponding rare-invader growth zeros, with no other zeros. At neutral endpoints and isolated points actual exclusion still holds.

The threshold for $\beta$ can depend on the sets and orders. There is no assumption of near-neutrality relative to the final amplitude. One fixes $\beta$ before taking $\epsilon$ small. The two exclusion sets specify which species loses, so one may prescribe a finite succession of either winner separated by coexistence regions. We do not assert a classification for all competition strengths.

**Global dynamics at weak forcing.** Here we give the needed reduction, since signs of two linear exponents by themselves would not settle a general competition problem. At any fixed speed suppose both isolated growth rates are positive. Write $U,V$ for the positive single-species periodic solutions, available by §14. The invasion rates are
$$
I_1=\Lambda[V_1-\beta V],\qquad I_2=\Lambda[V_2-\beta U],
$$
where the brackets specify the physical-time potential for the linear equation. For every fixed $0 < \beta<1$, if the two potential norms are sufficiently small depending only on $L,\beta$, both positive invasion rates give global convergence to coexistence, and $I_i\le0$ implies exclusion of species $i$. We prove these claims uniformly in the sense of a speed-independent smallness threshold.

The scalar upper bounds by comparison give global existence and eventual sup bounds $2\eta$ for both components when $\eta>0$ bounds the potential norms. Entire periodic resident solutions have sup bounds $\eta$. Any positive solution of a linear equation with potential bounded by $C\eta$ has, after a sufficiently long time, maximum divided by minimum at most $1+C'\eta$. Indeed normalize to mass one, apply (17) for a uniform sup bound and then the fixed-block contraction and comparison with $1$ in §14. For an entire bounded normalized direction there is no initial transient. This applies also along either component of a competing pair after the upper bounds hold. The same argument gives the estimate for invasion directions. Choose $\eta$ small so that every such ratio times $\beta$ is strictly less than one, with a common margin. Solutions preserve the order increasing in $u$ and decreasing in $v$ by parabolic comparison, or by the cooperative system for differences with the second sign reversed.

Suppose first $I_1\le0$. Decrease the initial second component if necessary so that $v\le V$ for all time, leaving the first component unchanged. This bounds the original $u$ above and $v$ below. We can start after smoothing when minima are positive. Use the unit-mass periodic invasion direction $z$ for species one and its log mass rate $a(t)$ with mean $I_1$. Set
$$
R=\max(u/z),\qquad S=\max\log(V/v),\qquad W=\log R+S .
$$
The logarithmic maximum inequalities are
$$
(\log R)'\le a-R\min z+\beta\max(V-v),\qquad
S'\le-\min V(1-e^{-S})+\beta\max u .
$$
For example at a maximum of $u/z$ the transformed diffusion is nonpositive and $u=Rz$. At the other maximum $v=V e^{-S}$. Equivalently compare with scalar multiples of the reference solutions over a short time interval, which also proves the upper derivative inequalities at a reflecting boundary. In finite space use the nonnegative off-diagonal entries. As $\max(V-v)\le\max V(1-e^{-S})$, the ratio bounds give
$$
W'\le a-c[R+\max(V-v)]
$$
for some $c>0$. These inequalities can be integrated using upper right derivatives. If $I_1<0$, then $W$ tends to minus infinity and $R\le e^W$ tends to zero. If $I_1=0$, subtract the bounded periodic primitive of $a$ from $W$. The result is nonincreasing. Either it tends to minus infinity, or $\int^\infty R<\infty$. In the second case $R$ tends to zero as well, since its logarithm has derivative bounded above. Indeed any fixed positive lower value along an unbounded sequence forces a uniform positive integral on preceding unit intervals, which can be chosen disjoint. Thus $u\to0$. For large time bracket $v$ by scalar populations with potentials $V_2-\delta,V_2$ for arbitrarily small $\delta>0$. Their positive periodic solutions approach one another uniformly as $\delta\downarrow0$, since $(1-\delta/\min_{t,x} V)V$ is a lower solution for the shifted equation. This proves convergence to $V$ also for the original data by comparison. Interchange the species for $I_2\le0$. The two alternatives cannot both hold.

If both $I_i>0$, the resident bounds and the two positive periodic solutions of the scalar logistic equations with the invasion potentials give a positive invariant time-dependent rectangle. Its lower components are those two invasion solutions and its upper components are $U,V$. At the lower face the other component is at most its resident value, and at the upper face the cross term can only decrease growth. Each lower component lies below the corresponding upper one by scalar comparison and attraction. In the competitive order the two opposite corners give monotone bounding iterates of the period map. Compact positive-time smoothing and continuity yield periodic fixed points. For uniqueness and attraction consider any two ordered solutions $(u_+,v_-),(u_-,v_+)$, and put
$$
P=\max\log(u_+/u_-),\qquad Q_*=\max\log(v_+/v_-).
$$
The same maximum comparison yields, after the common ratio estimates apply,
$$
(P+Q_*)'\le
-(\min u_--\beta\max u_-)(e^P-1)
-(\min v_--\beta\max v_-)(e^{Q_*}-1).
$$
Indeed the positive cross term in the first inequality is at most $\beta\max v_-(e^{Q_*}-1)$ and the other is treated in the same way. Bracket any solution and a periodic positive pair together by ordered solutions, taking componentwise minima and maxima at a positive time in the appropriate order. Since $P+Q_*$ becomes nonincreasing, both lower components stay uniformly positive by comparison of ratios to the periodic pair. The inequality now gives exponential convergence in the two ratios. This proves the claimed global alternative. In particular it handles actual feedback in both directions.

**The two invasion responses.** We justify the following expansion for any compact parameter family of the displayed trigonometric forcings with fixed frequencies, common $M>0$ and bounded coefficients. Let $B_i(w)$ be the quadratic coefficient in (4) for $h b_i$. Then
$$
\begin{split}
I_1/\epsilon^2&=(1-\beta)M+B_1-\beta B_2+O(\epsilon),\\
I_2/\epsilon^2&=(1-\beta)M+B_2-\beta B_1+O(\epsilon).
\end{split} \tag{35}
$$
The errors are uniform on the whole positive half-line in value, and on each compact speed interval through any fixed number of derivatives. For smooth periodic solutions we use period averages, denoted by angle brackets in this section.

Indeed $B_i\ge0$ by the positive resolvent forms, or by an energy calculation. Hence the isolated exponents are $\epsilon^2(M+B_i+O(\epsilon))>0$ uniformly by (4). In fact each resident is uniformly $O(\epsilon^2)$ in sup norm. To see this, the normalized resident direction differs from $1$ by $O(\epsilon)$ by the preceding ratio bound since the crude resident bound is $O(\epsilon)$. Spatial centering gives $\pi(V_1 U)/\pi U=O(\epsilon^2)$ pointwise in time. The scalar mass equation and $\pi(U^2)\ge(\pi U)^2$ imply the improved bound by periodicity, and likewise for $V$. By §14, or the relative estimate there with unit crowding, $\langle\pi V\rangle=\epsilon^2(M+B_2+O(\epsilon))$ and similarly for $U$. In the invasion potential the spatially centered part of $V$ is $O(\epsilon^3)$ pointwise. Discarding it changes the exponent by at most its sup norm times $\beta$ by comparison, and the mean contributes its time average exactly. This proves the global value estimates.

For clarity we establish the derivative assertion without differentiating a real remainder. Work on a compact positive speed interval in environmental time $s$ with period rescaled to $2\pi$, absorbing the corresponding fixed factor into $w$ throughout this local argument. Seek a resident $\epsilon^2 Y$, $Y=d+Z$ with $\langle\pi Z\rangle=0$, satisfying
$$
(w\partial_s-L)Z=\epsilon h b_i Y+\epsilon^2(M-Y)Y .
$$
First project the right side to zero space-time mean. The inverse on that subspace is holomorphic and locally bounded in $w$ on a common complex neighborhood of the interval. Here are details of the spaces. Use absolutely summable Fourier coefficients in spatial $L^r$, $r>\max(2,\dim\Omega)$, for the right side. The inverse maps to absolutely summable coefficients in $W^{2,r}$ with the conormal condition and hence into bounded continuous functions with absolutely convergent spatial sup-norm series. In finite space use ordinary vector norms. Indeed the zero mode uses the centered elliptic inverse. For $k\ne0$ the resolvent $(ikw-L)^{-1}$ has $L^r$ norm $O(1/|k|)$ there. For real $w$ this follows by pairing $-Lf$ with $|f|^{r-2}\bar f$ against $\pi$. The diffusion term has real part at least $\int |f|^{r-2}|\nabla f|_D^2\,d\pi$ and imaginary part bounded by a fixed multiple of this energy by differentiating the test. The stationary current contributes at most half the energy plus $C\|f\|_r^r$ by Young's inequality. Thus the real part against the equation bounds the energy by $C(\|\mathrm{rhs}\|_r\|f\|_r^{r-1}+\|f\|_r^r)$. The imaginary part then gives the asserted estimate for large $|k|$. For bounded nonzero $k$ use the spectral gap and elliptic Fredholm theory. A small complex neighborhood follows by the resolvent identity. The standard elliptic estimate with conormal boundary gives the uniform $W^{2,r}$ bound since $|k|\|f\|_r$ is controlled. The argument applies first to smooth data and then by density. This proves the claimed mapping property, with holomorphy also following from those uniform bounds on slightly larger neighborhoods.

With $d$ the space-time mean of $Y$, the projected equation is now a contraction near $Z=0$ for bounded $d$ and small complex $\epsilon$, by the product estimate from the absolute Fourier sums. Its solution is analytic and
$$
Z=\epsilon d(w\partial_s-L)^{-1}h b_i+O(\epsilon^2).
$$
The remaining constant equation, the average of the right side divided by $\epsilon^2$, extends analytically to $d(M+B_i(w)-d)=0$ at $\epsilon=0$. The positive branch has simple root $M+B_i(w)\ge M$, so the analytic implicit function theorem gives the desired periodic resident, positive for real parameters and hence equal to the attracting one. Compactness gives uniform neighborhoods and bounds for the given family. In the linear invasion problem remove the time-dependent spatial mean and apply (3) to the remaining analytic centered input $\epsilon h b_1-\beta\epsilon^2 P Y_2$ or its counterpart. The same contraction works for holomorphically varying inputs. Formula (4) and the resident expansion give (35) in a complex neighborhood and hence the derivative estimates. Rescaling the period merely multiplies the speed variable by a fixed positive factor.

**Synthesis with matched variances.** In log speed $t$ define $H(t)=\beta_h(e^t)$ as in §3. Its limits are a positive number and zero. The derivative $H'$ decays exponentially at both ends with every fixed number of derivatives by the sector estimates. Its Fourier transform is analytic in a strip, nonzero at zero and thus has only isolated real zeros. We claim that every real smooth compactly supported function can be approximated in uniform $C^q(\mathbb R)$ for fixed $q$ by finite real sums
$$
\sum_j d_j H(t+\log\lambda_j),\qquad \lambda_j>0,\qquad\sum_j d_j=0 .
$$
Cut the target Fourier transform smoothly to a large compact set and remove small symmetric neighborhoods of the finitely many zeros there by a smooth real even cutoff. This gives arbitrarily small weighted $L^1$ error with weight $(1+|\xi|)^q$. Divide by the transform of $H'$ on the remaining support to obtain a real Schwartz convolution density after inversion. Truncate that density in physical space and take rectangle sums against translates of $H'$, using bounded derivatives. Finally replace each translated derivative by a difference quotient of two translates of $H$. This proves the claim, also simultaneously for a fixed finite family of functions with the same list of translates. Perturb $\lambda_j$ to distinct positive integer multiples of one common frequency by choosing a fine enough grid. Uniform continuity of the required derivatives preserves the accuracy.

Construct a smooth compactly supported real template $J(t)$ which equals $-1$ on the prescribed boundaries of $\log E_1$ and $1$ on those of $\log E_2$, dipping below $-1$ in the first interiors and rising above $1$ in the second. Elsewhere require $|J|<1$. At each marked point use a small translated signed monomial of the prescribed order added to the corresponding level, oriented according to the adjacent regions. Use disjoint short neighborhoods. On the gaps blend by smooth cutoffs to constants in the appropriate open range and to zero on the outer tails. For empty lists the same prescription uses no marked points. Vary the lower Taylor coefficients independently on the cores by adding cutoff polynomials as in (28) for coincident nodes. Take their common box small enough to retain the strict exterior margins and the strict sign of the highest specified derivative in each core.

Approximate this affine family by the last claim, using $q$ at least the highest prescribed order and one, and preserving the zero sum for all parameters. Write $d_j(y)$ for the resulting affine weights. Choose fixed $C_j>1+\sup_y |d_j(y)|$ and take the respective cosine coefficients at $\lambda_j$ to be
$$
\sqrt{C_j+d_j(y)/2},\qquad \sqrt{C_j-d_j(y)/2}.
$$
If necessary include a common nonzero frequency with zero difference. The quadratic Fourier rule (4) gives $B_1-B_2$ equal to the approximating sum. The zero sum of weights gives exactly equal mean squares. Take $M=1/(1-\beta)$. The two leading expressions in (35) are then
$$
1+(B_1-B_2)+(1-\beta)B_2,\qquad
1-(B_1-B_2)+(1-\beta)B_1 .
$$
Choose $\beta$ sufficiently close to one to make the last terms small in uniform $C^q$ in log speed for these fixed trains. Then take $\epsilon$ sufficiently small, using (35) on the whole axis for values and on the cores for derivatives. All choices precede calibration. On each core impose vanishing of the lower jets of the appropriate invasion rate divided by $\epsilon^2$, with a change of sign in the residual for species two. The residual on the corresponding faces has the sign of its coordinate, since the approximation errors can successively be made smaller than a quarter of each preselected margin. Use the box argument of §6. The highest signed derivative excludes any other zero in the core, and the exterior inequalities give the prescribed signs everywhere else. The global alternative proved above converts these signs, including zeros, to exactly the claimed nonlinear outcomes. $\square$

### 19. Scope and limitations

Realization chooses the forcing, possibly as a function of amplitude. The fixed-profile results of §§6, 8 and 11 use different quantifiers. The power bounds (25) delimit the bounded-count classification. In Theorem 14 we choose the centers after the finite groups have been specified. We do not classify infinite sets for all rough inputs. The local inverse bound concerns normalized interpolation coefficients after design, without a bound on the chain size for arbitrary prescribed positions, the spatial frequencies or the conditioning of an arbitrary outside parametrization. Section 17 addresses cost for counts alone in a finite spatial model. Section 18 uses smooth periodic time variation and a competition coefficient selected after the desired outcome sets. Its conclusions need not extend to arbitrary forcing strengths, strongly competing species or random switching. The recovery theorem assumes full recording of the chain and access to solutions with specified accuracy. It gives neither a uniform finite stopping certificate nor a spatial solver complexity bound. The single-species population threshold uses mean biomass and the exponent along the realized environment. For a general stationary clock we do not infer pointwise extinction from a vanishing average. Section 18 uses periodicity to obtain its stronger critical conclusion.

## 参考文献

1. S. Liu, Y. Lou, R. Peng and M. Zhou. [Monotonicity of the principal eigenvalue for a linear time-periodic parabolic operator](https://doi.org/10.1090/proc/14653). Proc. Amer. Math. Soc. 147 (2019), 5291–5302.
2. P. Monmarché, S. J. Schreiber and É. Strickler. [Impacts of tempo and mode of environmental fluctuations on population growth: slow- and fast-limit approximations of Lyapunov exponents for periodic and random environments](https://doi.org/10.1007/s11538-025-01443-z). Bull. Math. Biol. 87 (2025), 81.
3. Anonymous. [Reversibility and frequency reduction in periodic and random positive systems](https://doi.org/10.5281/zenodo.23911074). Evidence Press, v0.1.0-candidate (2026), [source text](https://github.com/ipitchford/reversibility-frequency-reduction/tree/0299e7591b85dfecad4c29290bc704105574507b).
4. S. D. Lawley, J. C. Mattingly and M. C. Reed. [Sensitivity to switching rates in stochastically switched ODEs](https://doi.org/10.4310/CMS.2014.v12.n7.a9). Commun. Math. Sci. 12 (2014), 1343–1352. [Duke manuscript](https://dukespace.lib.duke.edu/server/api/core/bitstreams/28a528d8-021f-435b-a750-983777e2b21f/content).
5. X. Bai, X. He and W.-M. Ni. [Dynamics of a periodic-parabolic Lotka–Volterra competition-diffusion system in heterogeneous environments](https://doi.org/10.4171/JEMS/1296). J. Eur. Math. Soc. 25 (2023), 4583–4637.
6. [Arbitrarily many frequency optima for a fixed irreversible generator](https://github.com/LUOLINGc325/EDGE-Public/blob/aa60da7dfded3eaa33aa152e7c94486b83ef6be9/papers/floquet-many-frequency-optima/paper.en.md). Research manuscript.
7. [反射扩散的周期与 Markov 切换频率分类](https://github.com/LUOLINGc325/EDGE-Public/blob/aa60da7dfded3eaa33aa152e7c94486b83ef6be9/papers/reflecting-diffusion-frequency-classification/paper.zh.md). Research manuscript.
8. Arbitrarily many quenched growth optima for a fixed irreversible diffusion. Unpublished preceding manuscript (2026). The arguments needed here are included in §§2–3 and 7.
9. E. M. Ouhabaz. [Analysis of Heat Equations on Domains](https://press.princeton.edu/books/hardcover/9780691120164/analysis-of-heat-equations-on-domains-lms-31). Princeton University Press, 2005.
10. S. Liu and Y. Lou. [Classifying the level set of principal eigenvalue for time-periodic parabolic operators and applications](https://doi.org/10.1016/j.jfa.2021.109338). J. Funct. Anal. 282 (2022), 109338.
11. S. Tănase-Nicola and I. Nemenman. [Fitness in time-dependent environments includes a geometric phase contribution](https://doi.org/10.1098/rsif.2011.0695). J. R. Soc. Interface 9 (2012), 1354–1362.
12. Y. Peres. [Domains of analytic continuation for the top Lyapunov exponent](https://www.numdam.org/item/AIHPB_1992__28_1_131_0.pdf). Ann. Inst. H. Poincaré Probab. Statist. 28 (1992), 131–148.
13. P. Monmarché and É. Strickler. [Asymptotic expansion of the invariant measure for Markov-modulated ODEs at high frequency](https://doi.org/10.1017/jpr.2024.107). J. Appl. Probab. 62 (2025), 898–924.
14. J. Mierczyński and W. Shen. [Time averaging for nonautonomous/random linear parabolic equations](https://doi.org/10.3934/dcdsb.2008.9.661). Discrete Contin. Dyn. Syst. B 9 (2008), 661–699.
15. G. Hetzer, W. Shen and S. Zhu. [Asymptotic behavior of positive solutions of random and stochastic parabolic equations of Fisher and Kolmogorov types](https://doi.org/10.1023/A:1012932212645). J. Dyn. Differ. Equ. 14 (2002), 139–188.
16. D. Steinsaltz, S. Tuljapurkar and C. Horvitz. [Derivatives of the stochastic growth rate](https://doi.org/10.1016/j.tpb.2011.03.004). Theor. Popul. Biol. 80 (2011), 1–15.
17. A. Hartmann. [Traces of certain classes of holomorphic functions on finite unions of Carleson sequences](https://doi.org/10.1017/S0017089599970507). Glasgow Math. J. 41 (1999), 103–114.
18. S. Liu. [Asymptotic and global analysis of principal eigenvalues for linear time-periodic parabolic systems](https://doi.org/10.1016/j.matpur.2025.103781). J. Math. Pures Appl. 203 (2025), 103781.
19. D. Cappelletti, A. Howells and C. Xu. [Stability of randomly switching stochastic reaction networks with asymptotically linear transition rates](https://arxiv.org/abs/2507.09421v2). Preprint, 2025.
20. J. Mierczyński, W. Shen and X.-Q. Zhao. [Uniform persistence for nonautonomous and random parabolic Kolmogorov systems](https://doi.org/10.1016/j.jde.2004.02.014). J. Differ. Equ. 204 (2004), 471–510.
21. J. A. Langa, J. C. Robinson, A. Rodríguez-Bernal and A. Suárez. [Permanence and asymptotically stable complete trajectories for nonautonomous Lotka–Volterra models with diffusion](https://doi.org/10.1137/080721790). SIAM J. Math. Anal. 40 (2009), 2179–2216.
22. Z. Li, B. Dai and Y. Chen. [Coexistence and competitive exclusion in a time-periodic Lotka–Volterra competition-diffusion system](https://doi.org/10.1016/j.jde.2023.08.010). J. Differ. Equ. 374 (2023), 654–698.
23. M. Benaïm and C. Lobry. [Lotka–Volterra with randomly fluctuating environments or “How switching between beneficial environments can make survival harder”](https://doi.org/10.1214/16-AAP1192). Ann. Appl. Probab. 26 (2016), 3754–3785.
24. F. Malrieu and P.-A. Zitt. [On the persistence regime for Lotka–Volterra in randomly fluctuating environments](https://doi.org/10.30757/ALEA.v14-35). ALEA Lat. Am. J. Probab. Math. Stat. 14 (2017), 733–749.
25. D. H. Nguyen and É. Strickler. [A method to deal with the critical case in stochastic population dynamics](https://doi.org/10.1137/20M131134X). SIAM J. Appl. Math. 80 (2020), 1567–1589.
26. Z. Li and M. Wang. [Diffusion contrast induced dynamics in a time-periodic competition-diffusion system with equal total resources](https://arxiv.org/abs/2608.16052). Preprint, 2026.

## 文献可得性与查新范围

The comparison uses the relevant text or theorem passages in [1,2,4–8,11,13,14,16,17,19,23–26], including author versions where applicable. For [3] we used the linked source version and release metadata, without a byte comparison to the DOI deposit. For [9] we used bibliographic information and standard form theory. For [10,12,15,18,20–22] the comparisons are limited to abstracts, metadata or accessible passages. No priority claim depends on the absence of a particular theorem from a partial text.
