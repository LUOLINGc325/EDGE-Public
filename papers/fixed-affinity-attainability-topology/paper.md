# When periodic kinetic control enlarges stationary design: a graph classification and a quadratic resource law

# Abstract

We consider finite connected simple reaction networks with fixed forward/reverse rate ratios and independently controlled positive symmetric rate prefactors. The time mean of the unique attracting periodic state need not be realizable by any constant choice of those prefactors. We characterize exactly the graphs on which this failure is impossible for every fixed driving: they are the trees and the graphs consisting of one simple cycle. On each other cactus graph, fixed ratios and arbitrarily small smooth periodic modulation suffice to move the mean outside even the closed convex hull of all stationary states, while the sum of the symmetric prefactors stays constant. On non-cactus graphs, positive finite controls and a finite period produce a strict cut obstruction for the mean. A four-state triangle with a leaf gives an explicit realization for every activity range $K>1$. For that fixed model, the supremum of the mean leaf imbalance over all periods and measurable waveforms has the matching scale $\Theta((K-1)^2)$ as $K\downarrow1$, and the same order holds under the constant-sum restriction. An independent four-state example has a rational finite-period certificate at period four and activity range fifteen. Complete proofs of the underlying stationary-design results are retained, including the cactus log-convexity criterion, strict probe blind spots, exact cut budgets, and holding/fluctuation bounds. The graph classification and the uniform resource exponent are the new dynamic conclusions; the numerical constants in the resource bounds are not claimed optimal.

# 1. The design question and its boundaries

At fixed chemical driving, changing a symmetric rate prefactor speeds up both directions of an elementary transition without changing their ratio. This is an idealized kinetic-control model. A stationary design asks which probability or normalized concentration vectors can solve the balance equations for one constant collection of prefactors. A periodic design asks which vectors arise after sampling the long-run periodic state at a uniformly random phase. These are distinct inverse problems because average currents contain correlations between prefactors and concentrations.

Write $\mathcal P(G,r)$ for the stationary set with arbitrary strictly positive constant activities, without an upper bound. The periodic controllers in the present work are more restricted: each activity lies in a finite interval $[1,K]$, the graph and every edge ratio stay fixed, and the period is finite and positive. Our positive results outside $\overline{\mathcal P(G,r)}$ are therefore stronger than failure to reproduce a mean within the same control box. Conversely, the no-advantage theorem on a single cycle promises some constant positive realization, and does not promise a realization inside the original box.

Raz, Subasi, and Jarzynski [14] prove an equivalence between nonequilibrium steady states and stochastic pumps when rates can be redesigned. Their discussion identifies additional restrictions on periodic control and the combination of time-dependent control with fixed driving as questions left by that general construction. We keep every edge ratio unchanged in both the dynamic system and its static comparator. We study mean occupations only; we do not solve simultaneous matching of probability currents and entropy production under those restrictions.

The no-pumping results of Rahav, Horowitz, and Jarzynski [15], and the topological current restrictions of Chernyak and Sinitsyn [16], provide essential context. In particular, barrier-only variation around a common detailed-balance state cannot change that equilibrium. We retain this obstruction on every graph. Our counterexamples have a fixed nonzero cycle affinity; they are not counterexamples to an instantaneous-detailed-balance theorem. The topology in our theorem concerns stationary realizability of a mean vector, rather than the dimension of a pumped-current space. The nonequilibrium no-go extension of Maes, Netočný, and Thomas [18] instead modulates node escape rates while preserving branching probabilities. Its control class differs from independently varying symmetric edge prefactors, so fixed nonzero affinity alone is not the distinction from all no-go results.

Recent static molecular-machine design work of Yang and Dill [17] identifies the special response structure of dead ends. Our four-state example separates a corresponding static leaf equality from a periodic mean: joint modulation of a cycle edge and a leaf edge makes the time mean violate that equality. It does not dispute their constant-rate response calculation. Their traffic budget and our constant sum of symmetric prefactors are different quantities. In this paper, $\sum_e\psi_e$ is precisely a rate-prefactor sum; it is not the average number of jumps, entropy production, energy consumption, or a model of controller cost.

The stationary cactus classification in Appendix A is retained as a dependency and for comparison. It has overlapping independent derivations and related weighted-regression and graph-arrangement antecedents. No second originality credit is assigned to that static classification, to circulation feasibility, to the group inverse, or to standard perturbation theory. The additional dynamic graph boundary is different: a triangle with one leaf is a cactus, yet already supports a mean outside the closed static convex hull.

## 1.1 Results at a glance

| Statement | Quantifiers and conclusion | Boundary |
| --- | --- | --- |
| Theorem T | For every fixed positive edge-ratio vector and every bounded positive periodic control, the mean is stationary-realizable exactly on trees and single simple cycles. | Universal over the driving; detailed-balanced driving is an obstruction on every graph. |
| Theorem T, proper cactus direction | On each cactus containing a cycle and at least one additional edge, every $K>1$ permits a smooth constant-prefactor-sum controller whose mean leaves the closed static convex hull. | The period and small modulation amplitude may depend on the graph and $K$. |
| Theorem BR.1 | A fixed triangle-plus-leaf graph with ratios $(4,4,4,1)$ gives an explicit positive mean gap at every $K>1$. | A finite-amplitude analytic bound, not only a formal second-order expansion. |
| Theorem BR.2 | Over all admissible periods and waveforms in that fixed model, the largest mean leaf imbalance is $\Theta((K-1)^2)$. | The constants are explicit but are not matched or claimed best. |
| Finite-period certificate | A second four-state graph has a strict mean cut obstruction at period $4$, with activities in $[1,15]$. | It proves a genuine finite protocol; it does not identify the smallest possible period or range. |

## 1.2 Reading guide and completeness

The topology proof first treats a common equilibrium and the invariant flux cone on a cycle. It then constructs a nonzero correlation at an equilibrium attachment to a driven cactus cycle, and finally extends an ordinary convexity obstruction on a theta to all non-cactus graphs. The explicit four-state response gives both a finite-amplitude implementation and a period-uniform upper bound. The final dynamic section gives a separate exact Poisson-equation certificate, useful when a perturbation expansion is not desired. Appendix A supplies the complete stationary model and proofs used in the argument. All claims concern an ideal finite-state linear model with strictly positive controls. There is no laboratory validation, proof-assistant verification, or external peer review asserted here.

# 2. The dynamic graph classification

## Scope and notation

Let $G=(V,E)$ be a finite connected simple graph, and write $n=|V|$. For an oriented edge $e=(i,j)$, define


$$
a_e=\sqrt{r_e}>0,\qquad
c_e^{\mathsf T}p=a_ep_i-a_e^{-1}p_j,\qquad
B_e=\mathbf e_j-\mathbf e_i,\qquad
L_e=B_ec_e^{\mathsf T}.
$$


Positive activities give the generator


$$
L(\psi)=\sum_{e\in E}\psi_eL_e
$$


in the column convention. Let $\mathcal P(G,r)$ denote all normalized strictly positive stationary states for arbitrary positive constant activities. There is no fixed box restriction in this comparison set. The periodic controls below do have a finite box


$$
1\leq\psi_e(t)\leq K,
$$


and we use their unique attracting periodic probability solution. Averages are over a full period. A periodic mean outside $\overline{\mathcal P(G,r)}$ is consequently also outside the stationary set achievable with the same activity box.

**Theorem T (universal absence of dynamic mean advantage).** The following properties of $G$ are equivalent:

1. $G$ is a tree or a single simple cycle.
2. For every positive ratio vector $r$, every finite $K\geq1$, and every measurable periodic activity vector with values in $[1,K]^E$, the mean of the attracting periodic state belongs to $\mathcal P(G,r)$.
3. The same means always belong to $\overline{\mathcal P(G,r)}$.

For every other connected simple graph, there are fixed positive ratios, a finite $K$, and a bounded periodic activity control whose mean is outside $\overline{\mathcal P(G,r)}$. If $G$ is a cactus with a cycle and is not itself a single cycle, the stronger statement holds: for every $K>1$, there is such a smooth control, with $\sum_e\psi_e(t)$ exactly constant, whose mean lies outside the closed convex hull of $\mathcal P(G,r)$. Ratios $r_e=4$ along one directed cycle and $r_e=1$ on all other edges suffice, independently of $K$. Only the period and the small control amplitude may depend on the graph and $K$.

This is a classification with a universal quantifier over the driving. Detailed-balanced driving has a common equilibrium on every graph. It does not say that all driving on any other graph exhibits an advantage. The non-cactus construction proves existence for some finite $K$, not every $K>1$. It classifies means; it does not classify currents, entropy production, or an entire reachable set.

## T0. Existence and uniqueness of the periodic state

Fix a period $T>0$. For bounded measurable $T$-periodic activities with a positive lower bound, $L(t)$ is a conservative generator. Its fundamental matrix $U(t,s)$ is stochastic. On any fixed positive time interval of length $h>0$, the finite connected graph and the uniform lower bound on each directed rate imply a strictly positive lower bound on every entry of $U(s+h,s)$, uniformly in $s$. Indeed, choose a simple path between each pair of vertices and integrate the ordered jump times for this path. The no-extra-jump factor is bounded below by $\exp(-Mh)$, where $M$ bounds all exit rates, and the product of path rates is bounded below by a positive constant. The diagonal has the no-jump lower bound.

The common lower bound $\alpha$ gives an $\ell^1$ contraction by $1-n\alpha$ on zero-sum vectors, with the zero-factor case treated separately. Applied to the one-period matrix $U(T,0)$, this proves existence, uniqueness, positivity, and attraction of its fixed probability vector and the associated periodic trajectory. This uses a classical positivity argument, not a new contribution.

## T1. Trees and cycles

On a tree, the ratios define a unique positive normalized detailed-balance vector $\pi$ by multiplying ratios along paths. Each $L_e\pi=0$, so $\pi$ is the common solution for every control and is the attracting periodic state by T0.

On a cycle, orient all edges cyclically. If $\prod_e r_e=1$, the same common-equilibrium argument applies. Otherwise, reverse the orientation if necessary so that $\prod_e r_e>1$. Put


$$
d_i=a_ip_i-a_i^{-1}p_{i+1}.
$$


The cone


$$
\mathcal C=\{p\in\Delta_V:d_i\geq0\text{ for every }i\}
$$


is nonempty. Here $\Delta_V$ is the probability simplex. The stationary state of constant positive activities has equal signed currents, and their sign is positive because multiplying $r_ip_i>p_{i+1}$ around the cycle agrees exactly with $\prod_i r_i>1$. The flux dynamics are


$$
\dot d_i
=a_i\psi_{i-1}d_{i-1}
 +a_i^{-1}\psi_{i+1}d_{i+1}
 -(a_i+a_i^{-1})\psi_id_i.
$$


This is a cooperative irreducible linear system. Hence $\mathcal C$ is invariant. Iterating the period map from a point of $\mathcal C$ and using T0 puts the periodic solution in $\mathcal C$. Its vector $d$ is never zero, because $d_i=0$ for all $i$ would force $\prod_i r_i=1$. Strong positivity over a full period therefore gives $d_i(t)>0$ at every time. Linearity yields $d_i(\bar p)>0$. Taking the constant activities


$$
\psi_i=\frac1{d_i(\bar p)}
$$


realizes a unit circulation, proving that $\bar p$ belongs to $\mathcal P(G,r)$, not merely its closure.

## T2. Proper cactus graphs: fixed-total small-amplitude rectification

Assume that $G$ is a cactus, contains a cycle $C$, and is not equal to that cycle. There is a vertex $v$ of $C$ adjacent to a vertex $w$ outside $C$. Choose $e=(v,w)$ and choose the next oriented cycle edge $f=(v,u)$. Give every edge of $C$ ratio $4$ in its cyclic direction and every edge outside $C$ ratio $1$. Let $b>0$ and set


$$
L_0=b\sum_{e\in E}L_e.
$$


The uniform probability vector $\pi_i=1/n$ is stationary: the constant current $3b/(2n)$ on $C$ conserves mass, while all other currents vanish. The generator $L_0$ is irreducible, and its restriction to


$$
\mathcal H=\left\{x:\sum_i x_i=0\right\}
$$


is Hurwitz. In fact, its symmetric part is minus a connected weighted graph Laplacian, so $e^{tL_0}|_{\mathcal H}$ contracts exponentially in the Euclidean norm.

Every stationary state $q$ for arbitrary positive constant activities satisfies $q_i=q_j$ on every edge outside $C$. To see this, cactus circulations are constant around each cycle and zero on bridges. Outside $C$, every cycle has product ratio $1$, so its constant current must be zero; otherwise, multiplying all strict edge inequalities gives $1>1$ or $1\lt 1$. Thus every outside edge has zero current, hence equal endpoint concentrations. The same equalities hold on the closed convex hull of $\mathcal P(G,r)$.

Now use


$$
\begin{aligned}
\psi_f(t)&=b+\varepsilon\cos(\omega t),\\
\psi_e(t)&=b-\varepsilon\cos(\omega t),\\
\psi_g(t)&=b\qquad\text{for all other edges }g.
\end{aligned}
$$


Their sum is exactly $b|E|$. With $D=L_f-L_e$, the periodic equation is


$$
\dot p=(L_0+\varepsilon\cos(\omega t)D)p.
$$


Its small-$\varepsilon$ periodic solution has the uniform expansion


$$
p(t)=\pi+\varepsilon x_1(t)+O(\varepsilon^2),
$$


where


$$
x_1(t)=\operatorname{Re}\!\left[
\left((i\omega I-L_0)|_{\mathcal H}\right)^{-1}
cB_f e^{i\omega t}
\right],
\qquad c=\frac{3}{2n}.
$$


The expansion is in the uniform norm over the period. One elementary justification uses the periodic Green operator on $\mathcal H$,


$$
(\mathcal G h)(t)=\int_0^\infty e^{sL_0}h(t-s)\,ds.
$$


Its norm is finite by exponential contraction. The equation


$$
p-\pi
=\varepsilon\mathcal G[\cos(\omega t)D\pi]
 +\varepsilon\mathcal G[\cos(\omega t)D(p-\pi)]
$$


has a convergent Neumann expansion for sufficiently small $|\varepsilon|$. Also, $D\pi=cB_f$ because $L_e\pi=0$. This argument gives an actual periodic probability solution by uniqueness from T0; for small $\varepsilon$, its coordinates remain positive.

Set


$$
h^{\mathsf T}=\mathbf e_v^{\mathsf T}-\mathbf e_w^{\mathsf T},
\qquad
H_e(s)=c\,h^{\mathsf T}\left((sI-L_0)|_{\mathcal H}\right)^{-1}B_f.
$$


There exists $\omega>0$ such that $\operatorname{Re}H_e(i\omega)\lt 0$. The following gives a constructive asymptotic reason. Write $M=\|L_0\|_2$. For $\omega>M$, expand the resolvent in its norm-convergent Neumann series. Since all matrices are real, odd inverse powers have zero real part. The first real term is


$$
\operatorname{Re}H_e(i\omega)
=-\frac{c\,h^{\mathsf T}L_0B_f}{\omega^2}
 +O(\omega^{-4}).
$$


In a cactus, $w$ cannot be adjacent to $u$: the triangle with vertices $v,u,w$ would share the edge $f$ with $C$, contradicting the cactus property. Therefore


$$
\begin{aligned}
h^{\mathsf T}L_0B_f
&=-L_0[v,v]+L_0[v,u]+L_0[w,v]-L_0[w,u]\\
&=b\bigl(\deg_{\mathrm{outside}\,C}(v)+4\bigr)>0.
\end{aligned}
$$


Here $\deg_{\mathrm{outside}\,C}(v)$ counts the edges incident to $v$ that are not edges of $C$. For complete quantitative control, the absolute remainder is at most


$$
\frac{2cM^3}{\omega^4(1-M^2/\omega^2)}.
$$


This follows from $\|h\|_2\|B_f\|_2=2$ and summing the real terms involving $L_0^3,L_0^5,\ldots$. Choosing $\omega>M$ so that this bound is smaller than half the displayed leading term ensures a strictly negative real part.

Consequently,


$$
\left\langle\cos(\omega t)h^{\mathsf T}p(t)\right\rangle
=\frac{\varepsilon}{2}\operatorname{Re}H_e(i\omega)
 +O(\varepsilon^2),
$$


which is nonzero for all sufficiently small positive $\varepsilon$. Suppose the mean were in the closed convex hull of $\mathcal P(G,r)$. It would then have equal concentrations on all outside edges. At $w$, which has no edges to a different vertex of $C$ because otherwise cactus structure fails, averaging its equation would give


$$
\begin{aligned}
0
&=(L_0\bar p)_w
  -\varepsilon\left\langle\cos(\omega t)h^{\mathsf T}p(t)\right\rangle\\
&=-\varepsilon\left\langle\cos(\omega t)h^{\mathsf T}p(t)\right\rangle.
\end{aligned}
$$


The contribution from $f$ is zero at $w$, and all baseline incident currents vanish under the assumed outside equalities. This contradicts the nonzero covariance. Thus the mean is outside that closed convex hull. It is separated by the continuous linear functional


$$
q\longmapsto(L_0q)_w,
$$


which vanishes on the hull and is a nonzero order-$\varepsilon^2$ quantity on the constructed mean.

For any specified $K>1$, take $b=(K+1)/2$ and sufficiently small


$$
0\lt \varepsilon\lt \frac{K-1}{2}.
$$


Every activity then lies in $[1,K]$. This proves the strengthened cactus statement without deleting any edge, invoking an occupation-measure relaxation, or changing edge ratios.

## T3. Non-cactus graphs: a strict ordinary convexity gap

This step extends the theta construction in Appendix A from a geometric interpolation to an ordinary convex interpolation. The static construction is retained in Appendix A and is not a new contribution of the dynamic classification.

A non-cactus connected simple graph contains a theta with three internally disjoint paths from $U$ to $V$. Designate a middle path of length $k\geq2$. Set


$$
x_U^A=x_U^B=1,\qquad x_V^A=1,\qquad x_V^B=9.
$$


On a low or high path of length $m$, give the first edge ratio $R$ and the remaining edges ratio $1$, with $R=1/16$ on the low path or $R=16$ on the high path. Put


$$
x_j^\tau=\left(1-\frac jm\right)R+\frac jm x_V^\tau,
\qquad\tau\in\{A,B\}.
$$


On the middle path, use first ratio $16$, last ratio $1/4$, and all intervening ratios $1$; put


$$
x_j^A=8-\frac{2j}{k},\qquad
x_j^B=16+\frac{2j}{k}.
$$


The constant path currents $(-2,1,1)$ at $A$ and $(-1,-1,2)$ at $B$ have exactly the corresponding signs, so $\psi=q/d$ gives positive finite endpoint activities.

The unnormalized ordinary midpoint


$$
m=\frac{x^A+x^B}{2}
$$


has $m_U=1$, $m_V=5$, and every middle interior coordinate equal to $12$. Its first middle edge points inward since $16-12=4>0$, and its last points inward since $12/4-5=-2\lt 0$. Thus the set $W$ of middle interior vertices has a strict one-way cut. Attach all remaining vertices by a forest and copy the theta-root coordinate along each tree, setting its ratios and activities to $1$. Include the forest vertices rooted in $W$ in $W$. For each remaining edge crossing $W$, choose a fixed ratio to make its current strictly inward at $m$; choose ratio $1$ for other extra edges. Turn all extra edges on with the same sufficiently small positive activity $\delta$. Endpoint stationary vectors vary continuously at $\delta=0$ because the spanning theta-plus-forest graph is connected. Their same fixed ordinary convex combination still has the strict cut for sufficiently small positive $\delta$.

More precisely, if


$$
Z_A=\sum_i x_i^A,\qquad Z_B=\sum_i x_i^B
$$


for the forest-extended endpoints, then normalized $m$ equals


$$
\lambda p^A+(1-\lambda)p^B,
\qquad\lambda=\frac{Z_A}{Z_A+Z_B}.
$$


This uses ordinary convexity after normalization and does not confuse equal unnormalized weights with equal normalized probabilities. All endpoint generators use every edge with a strictly positive finite activity.

Let $A,B$ be these two generators, and let $\pi_A,\pi_B$ be their stationary vectors, with strict-cut target


$$
q=\lambda\pi_A+(1-\lambda)\pi_B.
$$


Periodically use $A$ for duration $\lambda T$ and $B$ for duration $(1-\lambda)T$. Uniform exponential relaxation under each fixed generator gives


$$
\|\bar p_T-q\|_1
\leq\frac{C_A/\operatorname{gap}_A+C_B/\operatorname{gap}_B}{T},
$$


where the finite constants are uniform in the starting probability vector. This bound follows by integrating the two semigroup transients over the corresponding segments of the unique periodic trajectory; no assumption on its initial point is needed. Therefore, for sufficiently large but finite $T$, the mean retains the strict cut and lies outside $\overline{\mathcal P(G,r)}$.

Rescale both activity vectors by their common positive minimum, and scale the phase times inversely, to put every activity in $[1,K]$ for a finite $K$. This rescaling leaves the means unchanged. Specifically, if activities are divided by $\gamma$, phase times are multiplied by $\gamma$.

## Proof closure and attribution

T1 proves that property 1 implies property 2, and property 2 implies property 3 immediately. A connected simple graph not satisfying property 1 is either a proper cactus with a cycle or a non-cactus graph. T2 or T3 contradicts property 3, proving the equivalence.

All statements are finite-state and involve positive activities and finite periods. General non-cactus small-$K$ thresholds and the exact optimal mean set remain open.

# 3. An explicit finite-amplitude implementation and its optimal resource exponent

## 3.1 Model and the static obstruction

Use vertices $0,1,2,3$, oriented edges $01,12,20,03$, and fixed forward/reverse rate ratios

$$
r_{01}=r_{12}=r_{20}=4,\qquad r_{03}=1.
$$

For an oriented edge $e=(i,j)$, define

$$
A_e=(e_j-e_i)(\sqrt{r_e}e_i^T-r_e^{-1/2}e_j^T).
$$

The population vector is a column probability vector and obeys

$$
\dot p(t)=\sum_e\psi_e(t)A_ep(t).
$$

The leaf equation is exactly

$$
\dot p_3=\psi_{03}(p_0-p_3).
\tag{BR1}
$$

Consequently every stationary state for any strictly positive constant activities satisfies $p_3=p_0$. The complete convex hull, and the closure of the convex hull, of all these stationary states lie in that same affine hyperplane. This statement does not impose an upper activity bound.

## 3.2 Explicit periodic control for every activity range

Let $K>1$ and set

$$
b=\frac{K+1}{2},\qquad
\eta=\min\left\{\frac1{128},\frac{K-1}{2(K+1)}\right\}>0.
\tag{BR2}
$$

Use the smooth $2\pi/b$-periodic activities

$$
\psi_{01}(t)=b(1+\eta\cos bt),\quad
\psi_{03}(t)=b(1-\eta\cos bt),\quad
\psi_{12}(t)=\psi_{20}(t)=b.
\tag{BR3}
$$

All four activities lie strictly between $1$ and $K$. Indeed $b\eta\le(K-1)/4$, so their extreme possible values are bounded by $(K+3)/4>1$ and $(3K+1)/4\lt K$. Their sum is the constant $4b=2(K+1)$; no variation of total symmetric activity is needed.

**Theorem BR.1.** Under (BR2)–(BR3), there is a unique probability-valued periodic trajectory $p^{\rm per}$. It attracts every probability-valued trajectory exponentially. Its period average obeys the explicit finite-amplitude bound

$$
\overline p^{\rm per}_3-\overline p^{\rm per}_0
\ge\frac{\eta^2}{200}>0.
\tag{BR4}
$$

Thus the mean state lies outside even the closed convex hull of all constant-activity stationary states, despite fixed edge ratios, a finite positive activity floor and ceiling, and a constant symmetric-prefactor sum. In particular, its $\ell^1$ distance from that closed convex hull is at least $\eta^2/200$.

### Proof: an explicit contraction and resolvent certificate

Rescale time by $s=bt$ and put

$$
L_0=A_{01}+A_{12}+A_{20}+A_{03}
=\begin{pmatrix}
-7/2&1/2&2&1\\
2&-5/2&1/2&0\\
1/2&2&-5/2&0\\
1&0&0&-1
\end{pmatrix},
$$


$$
D=A_{01}-A_{03}
=\begin{pmatrix}
-1&1/2&0&-1\\
2&-1/2&0&0\\
0&0&0&0\\
-1&0&0&1
\end{pmatrix},\qquad
\pi=\tfrac14(1,1,1,1)^T.
\tag{BR5}
$$

Then $L_0\pi=0$, all columns of $L_0,D$ sum to zero, and

$$
f=D\pi=(-3/8,3/8,0,0)^T,\qquad
\|f\|_2=3\sqrt2/8,\qquad
\|D\|_2\le\|D\|_F=\sqrt{17/2}\lt 3.
\tag{BR6}
$$

Let $H=\{x:\mathbf1^Tx=0\}$. The symmetric part of $-L_0$ is the graph Laplacian of the triangle with each edge weight $5/4$, together with the bridge of weight $1$. The unweighted triangle-plus-leaf Laplacian has eigenvalues $0,1,3,4$. Increasing the three triangle weights adds a positive-semidefinite matrix. Therefore

$$
x^TL_0x\le-\|x\|_2^2\quad(x\in H),\qquad
\|e^{sL_0}|_H\|_2\le e^{-s}\quad(s\ge0).
\tag{BR7}
$$

This spectral assertion can alternatively be checked from the explicit unweighted Laplacian characteristic polynomial $\lambda(\lambda-1)(\lambda-3)(\lambda-4)$.

On the Banach space of continuous $2\pi$-periodic functions into $H$, with the supremum Euclidean norm, define

$$
x(s)=\int_0^\infty e^{uL_0}\cos(s-u)f\,du,
\quad
(\mathcal Th)(s)=\int_0^\infty e^{uL_0}\cos(s-u)Dh(s-u)\,du.
$$

Then $\|x\|_\infty\le\|f\|_2$, $\|\mathcal T\|\le3$, and the equation

$$
h=\eta x+\eta\mathcal Th
\tag{BR8}
$$

has a unique solution for $\eta\le1/128$. Differentiating the variation-of-constants expression shows that $p=\pi+h$ solves the original rescaled ODE. Moreover

$$
\|h\|_\infty\le\frac{\eta\|f\|_2}{1-3\eta}
\le\frac{3\sqrt2}{1000}\lt \frac14.
\tag{BR9}
$$

It is therefore a strictly positive probability vector at every time. For any two solutions, their difference $z\in H$ satisfies

$$
\frac{d}{ds}\|z\|_2^2
\le-2(1-3\eta)\|z\|_2^2.
$$

This proves uniqueness and global exponential attraction at rate at least $b(1-3\eta)$ in original time. Positivity and mass preservation of arbitrary probability initial data also follow directly from the Markov-generator form with positive activities.

The first-order response is $x(s)=\Re(ze^{is})$, where the following exact complex rational vector solves $(iI-L_0)z=f$:

$$
z=\frac1{55988}
\begin{pmatrix}
-4563+771i\\
4512-1563i\\
1947-1875i\\
-1896+2667i
\end{pmatrix}.
\tag{BR10}
$$

Its coordinates sum to zero. Thus

$$
\left\langle\cos s\,(x_0-x_3)\right\rangle
=\tfrac12\Re(z_0-z_3)=-\frac{2667}{111976},
\tag{BR11}
$$

where angle brackets denote uniform period average. From (BR8), the remainder $R=h-\eta x$ obeys

$$
\|R\|_\infty
\le\frac{9\sqrt2\,\eta^2}{8(1-3\eta)}.
\tag{BR12}
$$

Taking the average of the exact bridge equation
$p_3'=(1-\eta\cos s)(p_0-p_3)$ gives

$$
\overline p_3-\overline p_0
=-\eta\left\langle\cos s\,(p_0-p_3)\right\rangle
=\frac{2667}{111976}\eta^2+\mathcal R,
\quad
|\mathcal R|\le\frac94\frac{\eta^3}{1-3\eta}.
\tag{BR13}
$$

The factor $\sqrt2$ for the functional $p_0-p_3$ and (BR12) give the final error bound; no unbounded-time asymptotic is being substituted for a finite-amplitude statement. At $0\lt \eta\le1/128$,

$$
\frac94\frac{\eta}{1-3\eta}\le\frac9{500},
\qquad
\frac{2667}{111976}-\frac9{500}
=\frac{81429}{13997000}>\frac1{200}.
$$

Equation (BR4) follows. For any static-convex-hull point $q$, $q_3-q_0=0$, and
$\|\overline p-q\|_1\ge|\overline p_3-\overline p_0|$, proving the distance claim. $\square$

## 3.3 The quadratic resource scale is optimal over all periodic controls

For this same fixed graph and fixed ratios, let $D_{\rm all}(K)$ be the supremum of $|\bar p_3-\bar p_0|$ over all finite positive periods, all measurable periodic activities in $[1,K]$, and their periodic probability trajectories. The same upper bound below holds for any closed controlled trajectory, since the trajectory and its controls can be periodically extended. Let $D_{\rm sum}(K)$ restrict this class by the pointwise constraint $\sum_e\psi_e=2(K+1)$.

**Theorem BR.2.** For $0\lt \varepsilon=K-1\le1/32$,

$$
\frac{\varepsilon^2}{3400}
\le D_{\rm sum}(K)\le D_{\rm all}(K)
\le\frac87\varepsilon^2.
\tag{BR14}
$$

In particular, the largest possible mean bridge disequilibrium has the sharp order $\Theta((K-1)^2)$ near constant activity. This is an exponent statement with explicit, nonmatching constants, not a formula for the exact optimum.

**Proof.** The construction of Theorem BR.1 is in the constant-sum class. For $\varepsilon\le1/32\lt 2/63$, its minimum in (BR2) is $\eta=\varepsilon/[2(K+1)]$. Hence

$$
D_{\rm sum}(K)\ge\frac{\varepsilon^2}{800(K+1)^2}
\ge\frac{\varepsilon^2}{3400},
$$

because $K+1\le65/32$ and $800(65/32)^2\lt 3400$.

For the universal upper bound, write $\psi_e=1+\delta_e$, $0\le\delta_e\le\varepsilon$, and $L(t)=L_0+H(t)$ with $H=\sum_e\delta_e A_e$. Since each triangle edge matrix has Euclidean norm $\sqrt{17/2}$ and the bridge matrix has norm $2$,

$$
\|H(t)\|_2\le\varepsilon(3\sqrt{17/2}+2)\lt 11\varepsilon.
\tag{BR15}
$$

The forcing on $\pi$ is considerably smaller than this general operator bound:

$$
H(t)\pi=\frac38
\begin{pmatrix}
\delta_{20}-\delta_{01}\\
\delta_{01}-\delta_{12}\\
\delta_{12}-\delta_{20}\\
0
\end{pmatrix},\qquad
\|H(t)\pi\|_2\le\frac{3\sqrt2}{8}\varepsilon.
\tag{BR16}
$$

To check the last inequality, three real numbers in an interval of length $\varepsilon$ have the sum of their three squared pairwise differences at most $2\varepsilon^2$; order them and expand the middle number's contribution.

Put $q=p-\pi$. Periodically extend the given closed trajectory and controls to all real times. Its boundedness and (BR7) permit variation of constants from the infinite past:

$$
q(t)=\int_0^\infty e^{uL_0}\{H(t-u)\pi+H(t-u)q(t-u)\}\,du.
$$

Taking the supremum norm and using $11\varepsilon\lt 1$ yields

$$
\|q\|_\infty\le
\frac{3\sqrt2}{8}\frac{\varepsilon}{1-11\varepsilon}.
\tag{BR17}
$$

Average the bridge equation (BR1). Since $\pi_0=\pi_3$,

$$
\bar p_3-\bar p_0
=\left\langle\delta_{03}(p_0-p_3)\right\rangle,
$$

and therefore

$$
|\bar p_3-\bar p_0|
\le\sqrt2\varepsilon\|q\|_\infty
\le\frac34\frac{\varepsilon^2}{1-11\varepsilon}
\le\frac87\varepsilon^2
$$

for $\varepsilon\le1/32$. This proof is independent of period, waveform, phase, and the constant-sum constraint. $\square$



# 4. A finite-period certificate without numerical matrix exponentials

## 4.1 A group-inverse identity for a two-phase protocol

Let $A$ and $B$ be irreducible column generators, with stationary probability vectors $\pi_A,\pi_B$. Define

$$
G_A=(A+\pi_A\boldsymbol1^T)^{-1}-\pi_A\boldsymbol1^T,
 \quad
 G_B=(B+\pi_B\boldsymbol1^T)^{-1}-\pi_B\boldsymbol1^T.
$$

The inverses exist: on the zero-sum subspace the generators are invertible, and on the stationary line the displayed rank-one modification is the identity. Direct multiplication gives

$$
G_AA=AG_A=I-\pi_A\boldsymbol1^T,
 \qquad G_A\pi_A=0,
$$

and the analogous identities for $B$.

Run $A$ for duration $\tau>0$, then $B$ for duration $\tau$, and repeat. Let $p_0$ be the unique periodic state at the start of the first phase and $p_1$ its state at the switch. Integration of the two equations, followed by multiplication by the respective group inverses, yields the **exact** mean identity

$$
\bar p=\frac{\pi_A+\pi_B}{2}
       +\frac{(G_A-G_B)(p_1-p_0)}{2\tau}.
 \tag{P2}
$$

It does not approximate the propagators or assume that either phase has equilibrated.

For a row vector $h$, write $\operatorname{osc}(h)=\max_jh_j-\min_jh_j$. Since $p_0,p_1$ are probability vectors,

$$
h\bar p\geq h(\pi_A+\pi_B)/2
       -\frac{\operatorname{osc}(h(G_A-G_B))}{2\tau}.
 \tag{P3}
$$

This finite-time certificate is a direct Poisson-equation identity; no novelty is asserted for the group inverse itself.

## 4.2 A period-four, activity-range-fifteen exact certificate

Use the four-state graph of Appendix A with edges

$$
01,12,20,03,32,
 \qquad\sqrt r=(1/4,1,1/4,4,1/2).
$$

Use the following two activity vectors:

$$
a=(30/7,15,1,15/11,15/2),\qquad
 b=(34/7,1,68/7,17/2,17/16).
 \tag{P4}
$$

These are the endpoint activities of Appendix A multiplied by $15/2$ and $17/2$, respectively. Every entry belongs to $[1,15]$. Their stationary vectors are unchanged:

$$
\pi_A=(2/15,1/15,2/15,2/3),\qquad
 \pi_B=(2/61,1/61,18/61,40/61).
$$

Use $a$ for two time units and $b$ for two time units. The cycle repeats every four units. The corresponding generators are

$$
A=\begin{pmatrix}
 -1621/154&120/7&1/4&15/44\\
 15/14&-225/7&15&0\\
 4&15&-121/4&15/4\\
 60/11&0&15&-45/11
 \end{pmatrix},
\quad
 B=\begin{pmatrix}
 -1037/14&136/7&17/7&17/8\\
 17/14&-143/7&1&0\\
 272/7&1&-311/56&17/32\\
 34&0&17/8&-85/32
 \end{pmatrix}.
$$


For the singleton cut $\{3\}$, the two inward unit currents are the rows

$$
h_1=(4,0,0,-1/4),\qquad h_2=(0,0,2,-1/2).
$$

Put $c=(\pi_A+\pi_B)/2=(76,38,196,605)/915$. Exact rational arithmetic gives

$$
h_1c=611/3660,\qquad h_2c=179/1830,
$$

and, with $D=G_A-G_B$,

$$
\operatorname{osc}(h_1D)=\frac{1415266159}{4243080456},
 \qquad
 \operatorname{osc}(h_2D)=\frac{1098833329}{3119912100}.
 \tag{P5}
$$

The included script reconstructs the generators directly from (P4) and verifies all group-inverse identities and fractions exactly.

**Theorem P4 (a strictly nonstationary periodic mean under a fixed finite box).** The unique attracting period-four probability trajectory of (P4) has a mean $\bar p$ with

$$
h_1\bar p\geq\frac{7090456957}{84861609120}>0,
 \qquad
 h_2\bar p\geq\frac{121853591}{12479648400}>0.
 \tag{P6}
$$

Consequently $\bar p$ lies outside the closure of the stationary set obtainable with **any** constant strictly positive activities, even without a finite upper bound. Its distance to that closure in the ambient $\ell^\infty$ norm is at least

$$
\delta=\frac{121853591}{31199121000}>0.
 \tag{P7}
$$


**Proof.** Section T0 supplies a genuine unique positive periodic trajectory. Equation (P3), with $\tau=2$, and the exact quantities (P5) give (P6). At any positive state for which both inward unit currents are positive, every choice of positive activities makes the derivative of $p_3$ strictly positive; that state cannot be stationary. These strict inequalities also persist in a neighborhood, excluding the closure of the stationary set. The Lipschitz constants of the two rows in the $\ell^\infty$ norm are $17/4$ and $5/2$. The smaller of the two guaranteed margin-to-Lipschitz ratios in (P6) is exactly (P7). Every point at distance strictly smaller than $\delta$ therefore still has both inward currents strictly positive and is not stationary. Taking the supremum of these excluded radii gives the claimed distance. $\square$

The theorem is an exact finite-period realization, not an occupation-measure relaxation or a numerical periodic solution. It supplies a periodic mean that is impossible for every static controller, while the instantaneous activity ratios and the absolute activity range remain finite. It does **not** identify the exact periodic mean, show it equals the original geometric midpoint, prove an optimal activity threshold, or prove optimality of the period or separation constant.

## 4.3 Slow protocols and convex combinations: the precise available statement

For fixed irreducible generators $L_j$, stationary vectors $\pi_j$, positive fractions $\lambda_j$ summing to one, and the protocol that runs generator $j$ for $T\lambda_j$, let $p_j$ be the successive switch states of the unique periodic orbit. With $G_j$ the corresponding group inverses,

$$
\bar p_T=\sum_j\lambda_j\pi_j+
       \frac1T\sum_jG_j(p_{j+1}-p_j),\qquad p_{m+1}=p_1.
 \tag{P8}
$$

The correction tends to zero uniformly over switch states because there are finitely many fixed matrices and all switch states lie in the simplex. In particular, every finite convex combination of stationary distributions of controls in one fixed box lies in the **closure** of the periodic-mean set for that box. The statement does not by itself imply exact finite-period realization of the convex combination; the strict separation in Theorem P4 avoids that unsupported inference by controlling the finite-period remainder.



# 5. Scope, attribution and remaining questions

The graph classification concerns an unrestricted positive static comparator at the same fixed edge ratios. It does not establish the exact static activity budget needed on a cycle. The arbitrary-small-range construction is proved for every proper cactus, and the complete non-cactus construction proves existence at some finite range. A universal small-range classification for non-cactus graphs is not claimed. The four-state resource result optimizes over all periods and waveforms, but determines an exponent and explicit enclosing constants rather than the exact optimal coefficient, waveform, or finite-$K$ value.

Standard positivity of Markov propagators, cooperative-cone invariance, Green operators, the Neumann expansion, and Poisson equations are used with their full hypotheses. Slow time sharing produces a closure statement for general convex combinations; it is never treated as exact finite-period realization of an arbitrary prescribed average. The triangle-plus-leaf separation is stronger: it leaves an affine hyperplane containing the entire closed static convex hull, with a finite-amplitude bound. The rate-prefactor sum restriction does not measure total physical dissipation.

Appendix A preserves the preceding stationary proofs and their limitations. In particular, static cactus convexity is background to the dynamic theorem and is not an independent new contribution of the present extension. The primary-source comparison is finite: the classical weighted-regression full text [5] was unavailable in the earlier audit, and the present work makes no global priority certification. The dynamic claims have complete proofs here, accompanied by exact finite algebraic checks and separately identified floating-point diagnostics; such checks are not substitutes for the universal arguments.

# Appendix A. Complete stationary-design theory and its earlier control bounds

The following definitions, statements and proofs reproduce the mathematical core of the earlier stationary-design manuscript, retaining its original local section and equation numbers. They are included to make all inherited mathematical dependencies explicit. References [1]--[13] belong to that stationary development. Shared static results are not counted a second time as dynamic novelty. In this appendix, the phrase "main classification" refers to the stationary problem; Theorem T above is the distinct dynamic classification.

The stationary classification referred to as (1) below is, for finite connected simple graphs,


$$
[\text{for every }r>0,\ \mathcal Z(G,r)\text{ is convex}]
 \quad\Longleftrightarrow\quad G\text{ is a cactus}.
 \tag{1}
$$


Here $\mathcal Z(G,r)$ is the set of stationary log-concentration ratios defined in (4). The quantifier is over all positive ratio vectors: a non-cactus graph admits bad driving, while detailed-balance driving still gives a singleton on every connected graph. Theorem 5.4 proves this equivalence.

## 2. A fixed thermodynamic model

Let $G=(V,E)$ be a finite connected undirected simple graph with $n\geq2$ vertices. Choose one orientation of every edge. An edge $e=(i,j)$ has fixed ratio $r_e>0$ and variable symmetric activity $\psi_e>0$. The rates and net flux are


$$
k_{ij}=\psi_e\sqrt{r_e},\qquad k_{ji}=\psi_e/\sqrt{r_e},\qquad
 J_e(p)=\psi_e d_e(p),\quad
 d_e(p)=\sqrt{r_e}p_i-p_j/\sqrt{r_e}.
 \tag{2}
$$


Let $B$ be the incidence matrix with column $-\mathbf e_i+\mathbf e_j$. The state equation is


$$
\dot p=BJ(p),\qquad p_i>0,\quad \sum_i p_i=1. \tag{3}
$$


Reversing an edge replaces $r_e$ by $r_e^{-1}$ and $d_e$ by $-d_e$ while leaving $\psi_e$ unchanged. Thus the activity range is independent of the bookkeeping orientation. Fix a reference vertex $o$ and write


$$
z_i=\log(p_i/p_o),\quad z_o=0.
$$


The normalized inverse map is $p_i=e^{z_i}/\sum_j e^{z_j}$. Define


$$
\mathcal P(G,r)=\{p>0:\mathbf1^Tp=1,\ \exists\psi>0,\ B(\psi\odot d(p))=0\},
 \quad
 \mathcal Z(G,r)=\{z(p):p\in\mathcal P(G,r)\}.
 \tag{4}
$$


For two positive normalized states, their normalized geometric interpolation is


$$
M_t(p,q)_i=\frac{p_i^{1-t}q_i^t}{\sum_jp_j^{1-t}q_j^t},\qquad0\leq t\leq1.
 \tag{5}
$$


Then $z(M_t(p,q))=(1-t)z(p)+tz(q)$. Convexity of $\mathcal Z$ is therefore closure under (5), not convexity of the full vector $\log p$ in $\mathbb R^n$.

### 2.1 Chemical realization and conservation

The model can be realized by the reactions


$$
X_i+F_e\rightleftharpoons X_j+W_e
$$


with a separately chemostatted fuel/waste pair for each edge. Choose unit chemostat concentrations, zero standard chemical potentials for the internal species, and a fuel/waste potential difference $RT\log r_e$. Local detailed balance permits exactly the ratio in (2). Changing $\psi_e$ changes both directions together and preserves these thermodynamic data. This is an ideal reaction-network model, not a claim of synthesis of a particular laboratory molecule or independent tunability in every biochemical system.

The total internal concentration is conserved. Every column of the full stoichiometric matrix, including the chemostats, has internal entries summing to zero. Hence every probe in its column space has an internal exponent vector $\nu$ with $\mathbf1^T\nu=0$. Because $G$ is connected, every zero-sum internal vector can be extended by suitable external entries to this reaction space; for integer probes, a rational solution along a spanning tree may be cleared of denominators. External chemostat contributions remain constants. This identifies the appropriate homogeneous monomial family without replacing the full conservation laws by weaker internal ones.

### 2.2 Stability is automatic for a realized state

**Lemma 2.1 (finite positive-rate stability and continuity).** For every $\psi>0$, (3) has a unique stationary probability vector, it is strictly positive, and it is globally exponentially attracting on the probability simplex. The stationary vector depends continuously on the rates, including at limits in which the remaining positive edges still form a connected graph.

**Proof.** Write the linear equation as $\dot p=Lp$, with nonnegative off-diagonal entries and zero column sums. Choose $\lambda$ strictly larger than every exit rate and let $P=I+L/\lambda$. Then $P$ is column stochastic, has a positive diagonal, and has positive entries in both directions along every graph edge. Every pair of vertices has a path of length at most $n-1$; diagonal steps pad shorter paths. Thus every entry of $P^{n-1}$ is positive. Let $\alpha$ be the smallest entry. If $n\alpha\lt 1$, write


$$
P^{n-1}=\alpha\mathbf1\mathbf1^T+(1-n\alpha)R
$$


with $R$ column stochastic. On zero-sum vectors this is an $\ell^1$ contraction by the factor $1-n\alpha\lt 1$. If $n\alpha=1$, it contracts them to zero. Existence of a stationary vector follows by taking a convergent subsequence of Cesaro means of $P^kp$ in the compact simplex. The contraction gives uniqueness and geometric convergence. The stationary vector has strictly positive coordinates because it equals $P^{n-1}$ times a probability vector. Uniformization,


$$
e^{tL}=e^{-\lambda t}\sum_{k\geq0}\frac{(\lambda t)^k}{k!}P^k,
$$


turns geometric discrete contraction into exponential continuous-time convergence. Finally replace one redundant row of $L\pi=0$ by $\mathbf1^T\pi=1$. The resulting square system is invertible by uniqueness and the one-dimensional nullspace. Its solution is continuous wherever the remaining graph is connected. $\square$

The lemma supplies no rate bound uniform over arbitrarily small activities. Multiplying all activities by a common constant changes the time scale, not the stationary set or activity range.

## 3. Exact feasibility: the circulation baseline

At a positive target $p$, remove edges with $d_e(p)=0$ and orient each remaining edge in the direction of its positive unit-activity current. Write $D_p$ for this active directed graph. For a vertex set $W$, let $O_W(p)$ and $I_W(p)$ be the sums of $|d_e(p)|$ on its outgoing and incoming active edges.

**Proposition 3.1 (equivalent feasibility tests).** The following statements are equivalent:

1. $p\in\mathcal P(G,r)$.
2. Every active directed edge lies on a directed cycle.
3. Every cut with a nonzero active boundary has at least one incoming and one outgoing active edge.

Edges with zero instantaneous flux may retain any strictly positive activity. A one-way active cut is a certificate of impossibility for every choice of positive activities.

**Proof.** A stationary realization gives a positive circulation $q_e=\psi_e|d_e|$ on all active edges. For an active edge $u\to v$, let $W$ be all vertices reachable from $v$ along active directed edges. If $u\notin W$, there is a positive incoming edge and no outgoing edge, contradicting conservation summed over $W$. Thus $u$ is reachable from $v$, and the edge lies on a directed cycle.

Conversely select one directed simple cycle containing each active edge and add their unit circulations. This gives a circulation $q$ positive on every active edge. Set $\psi_e=q_e/|d_e|$ there and choose an arbitrary positive activity on inactive edges. The resulting flux is stationary. Finally, a positive circulation cannot cross a cut only in one direction; if an active edge belongs to no directed cycle, the reachable-set construction gives exactly such a cut. $\square$

If there are $m_a$ active edges, the constructed currents can be chosen between 1 and $m_a$. Thus a feasible target with at least one active edge has a realization with activity range at most


$$
m_a\frac{\max_{e\text{ active}}|d_e|}{\min_{e\text{ active}}|d_e|}. \tag{6}
$$


Inactive activities can be placed between the extreme active activities. This bound is only a crude constructive estimate; Section 7 gives the exact optimum. If no edges are active, the target is detailed balanced and all activities may equal 1.

Proposition 3.1 is a standard circulation fact and a specialization of [4]. It also provides a linear-time feasibility algorithm via strongly connected components: every active edge must have both endpoints in the same component.

## 4. Convexity on cactus networks

A cactus is a connected graph in which each edge belongs to at most one simple cycle. Its cycle edges decompose into edge-disjoint simple cycles; the remaining edges are bridges. For an oriented cycle $C$, let $\sigma_e^C$ record agreement with the chosen edge orientation and define


$$
a_e=\log r_e,\qquad F_e(z)=a_e+z_i-z_j,\qquad
A_C=\sum_{e\in C}\sigma_e^Ca_e. \tag{7}
$$


The sign of $F_e$ is the sign of $d_e$. The cycle sum of $\sigma_e^CF_e$ is $A_C$.

**Theorem 4.1 (exact cactus region).** On a cactus, $z\in\mathcal Z(G,r)$ if and only if the following conditions hold:

- $F_e(z)=0$ on every bridge;
- if $A_C=0$, then $F_e(z)=0$ on every edge of $C$;
- if $A_C\neq0$, then $\operatorname{sgn}(A_C)\sigma_e^CF_e(z)>0$ for every edge of $C$.

Consequently $\mathcal Z(G,r)$ is a nonempty relatively open convex polyhedron. In affinity coordinates it is a product of open simplices


$$
\{(u_e)_{e\in C}:u_e>0,\ \sum_{e\in C}u_e=|A_C|\} \tag{8}
$$


over nonzero-driven cycles, with zero affinities on all other edges. Its dimension is $\sum_{C:A_C\ne0}(|C|-1)$. The ordinary concentration set $\mathcal P(G,r)$ is also convex.

**Proof.** Every circulation is zero on a bridge, by summing it over one component obtained by deleting that bridge. The usual cycle-space decomposition may be proved by subtracting signed cycle currents until no nonzero edges remain. Since cactus cycles are edge-disjoint, any circulation restricted to a given cycle is a single signed constant $q_C\sigma^C$. Thus all nonzero cycle affinities have the same sign in the cyclic orientation. If $q_C=0$, every edge affinity is zero and $A_C=0$. If $q_C\ne0$, the sum of these signed affinities has the sign of $q_C$, so $A_C$ has that sign. This proves necessity, including the zero-driving boundary.

For sufficiency choose, on each cycle with $A_C\ne0$, a unit current in the direction $\operatorname{sgn}(A_C)$, and zero current on bridges and zero-driven cycles. These currents form a circulation and have exactly the signs of the active edges. Proposition 3.1 supplies positive activities.

All listed conditions are strict affine inequalities or affine equalities in $z$, proving convexity. Nonemptiness also follows from Lemma 2.1 with all activities 1. To prove the product description, recall the elementary gradient criterion: an edge vector is a vertex gradient if and only if its signed sum around every cycle is zero. The forward direction telescopes; for the reverse direction integrate the vector from the reference vertex along a spanning tree and use each fundamental cycle to check the remaining edges. Therefore any affinities satisfying the specified cycle sums are represented by exactly one anchored $z$. The cactus cycle sums are independent, yielding (8) and its dimension.

In concentration coordinates each sign constraint is the corresponding strict linear inequality $r_ep_i-p_j>0$ or $\lt 0$; each zero constraint is a linear equality. Intersecting these constraints with $p>0$ and $\mathbf1^Tp=1$ proves ordinary convexity. $\square$

This theorem includes trees: their attainable log-ratio set is a single detailed-balance point. It also includes mixtures of driven and equilibrium cycles. There is exactly one attainable edge-sign pattern for each fixed ratio vector on a cactus, even when the attainable set has positive dimension.

## 5. Every non-cactus graph admits a strict blind spot

### 5.1 A theta subgraph with arbitrary path lengths

A theta graph is the union of three internally vertex-disjoint paths joining distinct vertices $U,V$. In a simple graph, at most one of the paths has length one.

**Lemma 5.1 (theta subgraph).** Every connected simple non-cactus graph contains a theta subgraph, possibly with subdivided edges.

**Proof.** Choose two distinct simple cycles sharing an edge. One cycle contains a path outside the other with distinct endpoints on the other cycle and all interior vertices off it: take a maximal consecutive excursion off that cycle. The excursion together with the two arcs of the other cycle is a theta. Distinctness of the endpoints follows from simplicity of the traversed cycle. $\square$

**Lemma 5.2 (positive stationary endpoints on any theta).** On any theta graph there exist fixed positive ratios and two positive stationary states whose normalized geometric midpoint has a strict one-way cut.

**Proof.** Orient the paths from $U$ to $V$. Designate a path of length $k\geq2$ as the middle path, and the others as the low and high paths. Work first with unnormalized positive concentrations. Set $x_U^A=x_U^B=1$, $x_V^A=1$, and $x_V^B=9$.

For a low or high path of length $m$, set its first edge ratio to $R$ and all later ratios to 1, with $R=1/16$ for the low path and $R=16$ for the high path. At its $j$th interior vertex put


$$
x_j^\tau=(1-j/m)R+(j/m)x_V^\tau,\qquad \tau\in\{A,B\}. \tag{9}
$$


For $m=1$ there are no interior vertices. The signed differences $r_ex_i-x_j$ along the low path are all negative for both endpoints; along the high path they are all positive.

On the middle path set the first ratio to 16, the last to $1/4$, and any intermediate ratios to 1. At interior vertex $j$, $1\leq j\leq k-1$, put


$$
x_j^A=2(4-j/k),\qquad x_j^B=2(8+j/k). \tag{10}
$$


Every middle-path difference is positive at $A$ and negative at $B$. In the order (low, middle, high), prescribe the constant path currents


$$
q^A=(-2,1,1),\qquad q^B=(-1,-1,2). \tag{11}
$$


They sum to zero at the endpoints and conserve flux at every interior vertex. Each has the sign of its corresponding unit-activity difference. Therefore assigning $\psi_e=q_e/d_e(x^\tau)$ on each edge gives finite strictly positive activities. Normalize $x^A$ and $x^B$ separately to obtain probability vectors; stationarity is unchanged because the equation is homogeneous.

The unnormalized geometric midpoint $m$ has $m_U=1$ and $m_V=3$. On the middle path, with $t=j/k\in(0,1)$,


$$
m_j^2=4(4-t)(8+t)=128-16t-4t^2\lt 128\lt 144. \tag{12}
$$


Thus every interior middle-path concentration is below 12. At the first edge, $16m_U-m_1>0$; at the last edge, $m_{k-1}/4-m_V\lt 0$. Both boundary edges point into the set of middle-path interior vertices. This is a strict one-way cut, so the midpoint is infeasible. Strictness and positivity persist on an open neighborhood in log-ratio coordinates. $\square$

### 5.2 Adding all remaining vertices and edges

It is not sufficient to set extra graph edges to zero in a final counterexample. The next lemma keeps every edge strictly positive in the final realizations.

**Lemma 5.3 (positive extension).** The strict nonconvexity witness in Lemma 5.2 extends to every connected graph containing that theta as a subgraph.

**Proof.** Choose a forest attaching all vertices outside the theta to theta vertices, with each tree attached at exactly one root. Such a forest is obtained from a spanning tree after contracting the theta to a single vertex. Let $H$ be the theta plus this forest. It is connected and spans all vertices.

Give every forest edge ratio 1 and activity 1. At either endpoint assign each new vertex the concentration of its theta root. The forest currents then vanish, while theta currents retain their previous values, so both extended vectors are stationary for their respective positive activities on $H$. Let $W$ consist of the middle-path interior vertices and all forest vertices rooted at them. In $H$, its only boundary edges are the two strictly incoming theta edges.

Let $m$ be the geometric midpoint of these extended unnormalized vectors. For each remaining edge crossing $W$, choose its ratio to make its unit current strictly enter $W$ at $m$. For an edge oriented from outside to inside take $r_e=2m_{\rm inside}/m_{\rm outside}$. For an edge oriented from inside to outside take $r_e=m_{\rm outside}/(2m_{\rm inside})$. Set all other new ratios to 1. These choices are fixed once and for all and are the same for the two realizations.

Give all edges outside $H$ activity $\varepsilon>0$, in both endpoint generators. At $\varepsilon=0$, the positive subgraph $H$ is connected. Lemma 2.1 therefore implies that the unique stationary vectors $p^A(\varepsilon),p^B(\varepsilon)$ converge to the prescribed normalized endpoints as $\varepsilon\downarrow0$. Their normalized geometric midpoint converges to the normalization of $m$. Every edge of the cut was made strictly incoming at this limit. There are finitely many such edges, so for all sufficiently small positive $\varepsilon$ all remain strictly incoming at the perturbed midpoint. Proposition 3.1 excludes it from the stationary set for any positive activity choice. Both endpoints, in contrast, use strictly positive finite activities on every edge of $G$. $\square$

The ratio construction on a reversed bookkeeping edge changes only the orientation convention; the symmetric activities are unchanged. The extension uses a small positive parameter only to prove existence of actual positive witnesses. The midpoint itself has a strict excluded neighborhood, so the failure is not confined to an absent-edge or zero-rate boundary.

**Theorem 5.4 (universal graph classification).** For a finite connected simple graph, (1) holds. More strongly, on each non-cactus graph there exist fixed ratios and two globally attracting positive-rate stationary states whose geometric midpoint lies outside the closure of the positive-rate stationary set.

**Proof.** The forward implication from cactus structure is Theorem 4.1. For a non-cactus graph apply Lemmas 5.1--5.3. The strict cut condition holds in a neighborhood, so that neighborhood contains no point of $\mathcal P(G,r)$ and the midpoint is outside its closure. Lemma 2.1 supplies global attraction of each endpoint under its own constant generator. $\square$

The word “simple” is essential. With two vertices and any number of parallel reaction channels, the possible log ratio is an interval, or a point when all ratios agree. Such multigraphs can fail a naive cactus definition without violating convexity. The theorem does not classify general reaction hypergraphs.

## 6. What no collection of monomial probes can see

**Proposition 6.1 (complete monomial obstruction).** Let $p,q$ be realizable stationary states for the same fixed thermodynamic data. Any inequality


$$
\nu\cdot\log p\leq b\quad\text{or}\quad\nu\cdot\log p\geq b,
\qquad\mathbf1^T\nu=0, \tag{13}
$$


which is valid for every realizable state, also holds at $M_t(p,q)$. The statement remains true for strict inequalities and for arbitrary intersections of such bounds.

**Proof.** Homogeneity cancels the normalization term in (5), giving


$$
\nu\cdot\log M_t(p,q)=(1-t)\nu\cdot\log p+t\nu\cdot\log q.
$$


Each claimed inequality follows by taking a convex combination. No finiteness assumption on the family of probes is used. $\square$

Theorem 5.4 and Proposition 6.1 imply that on every non-cactus graph some fixed thermodynamic data have a target outside the closure of the actual stationary set that nevertheless satisfies every valid homogeneous monomial bound. Section 2.1 shows why every legal chemical probe in the specified full chemical realization belongs to this homogeneous family. Additional fixed chemostat factors only shift $b$. The obstruction therefore does not depend on testing merely a finite list of reaction or pairwise concentration bounds.

This is an incompleteness result for such bounds as joint design certificates. It does not falsify the necessary inequalities in [1], their individual sharpness, or their one-sided topology exclusion use. It also does not say that general nonlinear constraints or the disjunctive cut test cannot decide realizability.

### 6.1 An entirely rational four-state witness

Use vertices $0,1,2,3$ and edges, in this order,


$$
01,\quad12,\quad20,\quad03,\quad32.
$$


Fix


$$
r=(1/16,1,1/16,16,1/4),\qquad\sqrt r=(1/4,1,1/4,4,1/2). \tag{14}
$$


The following unnormalized states and activities are exact:


$$
\begin{aligned}
x^A&=(1,1/2,1,5),&\psi^A&=(4/7,2,2/15,2/11,1),\\
x^B&=(1,1/2,9,20),&\psi^B&=(4/7,2/17,8/7,1,1/8).
\end{aligned} \tag{15}
$$


Their ordered current vectors are, respectively,


$$
(-1,-1,-1/2,1/2,1/2),\qquad(-1,-1,-2,-1,-1). \tag{16}
$$


Both have zero incidence divergence. Their normalized concentrations are


$$
p^A=(2/15,1/15,2/15,2/3),\qquad
p^B=(2/61,1/61,18/61,40/61). \tag{17}
$$


The activity ranges are exactly $15$ and $68/7$, both at most 15. The normalized geometric midpoint is


$$
p^M=(2/29,1/29,6/29,20/29), \tag{18}
$$


with unnormalized ratios $x^M=(1,1/2,3,10)$. At $x^M$, the drift of vertex 3 is


$$
\dot x_3=\tfrac32\psi_{03}+\psi_{32}>0. \tag{19}
$$


At $p^M$ it is $(3\psi_{03}+2\psi_{32})/29>0$. Therefore $p^M$ is impossible for every finite positive activity choice, although both endpoints are stable and realizable under a common finite range budget.

For a quantitative open gap, use anchored log coordinates $z_0=0$. At the midpoint the two inward force margins are $\log(8/5)$ and $\log(6/5)$. If


$$
\|z-z(p^M)\|_\infty\lt \rho,\qquad \rho=\tfrac12\log(6/5), \tag{20}
$$


both cut signs remain inward: the first force changes by at most $\rho$, while the second changes by at most $2\rho$. Thus the distance in this coordinate norm to the closure of the stationary set is at least $\rho>0$. This is a relative log-concentration gap, not a claim about a coordinate-free Euclidean metric.

The same example separates two free cells in the terminology of [4]. Their edge-sign patterns are $(-,-,-,+,+)$ and $(-,-,-,-,-)$, and both have strictly positive circulations by (16). Hence they satisfy that paper's positive-dependence definition of a free cell. In the final paragraph of Supplementary Note 5, printed p.28, [4] infers a unique free cell for reversible linear monomolecular models from uniqueness of the stationary state at fixed control. The example disproves that auxiliary inference: uniqueness for each control does not imply constancy of the sign cell as the control varies. The main global controllability theorem in [4] is not challenged here. Its published Fig. S3 also depicts distinct free cells in a driven example, reinforcing the need to distinguish these quantifiers rather than read the auxiliary sentence as a global theorem.

## 7. The exact symmetric activity budget

Define


$$
\mathcal K(\psi)=\frac{\max_e\psi_e}{\min_e\psi_e},\qquad
K_*(p)=\inf\{\mathcal K(\psi):\psi>0,\ B(\psi\odot d(p))=0\}, \tag{21}
$$


with infimum $+\infty$ when there is no realization. Common scaling leaves $\mathcal K$ and stationarity unchanged. It is therefore equivalent to seek activities in $[1,K]$. This normalization specifies a time unit; it is not a fixed entropy-production-power budget.

**Theorem 7.1 (exact cut formula; Hoffman specialization).** On any finite connected reaction graph,


$$
K_*(p)=\max\left\{1,\max_{\varnothing\ne W\subsetneq V}\frac{O_W(p)}{I_W(p)}\right\}. \tag{22}
$$


A cut with $I_W=0\lt O_W$ contributes $+\infty$; a cut with $I_W=O_W=0$ is ignored. Every finite optimum in (22) is attained by strictly positive activities. If all unit currents vanish, the value is 1.

**Proof.** Suppose $1\leq\psi_e\leq K$. For an active cut, its actual outward current is at least $O_W$, its actual inward current is at most $KI_W$, and stationarity makes the actual currents equal. Hence $O_W\leq KI_W$. This proves the lower bound, including the infinite case.

Conversely orient the active graph as in Section 3 and assign lower/upper current bounds $l_e=|d_e|$, $u_e=K|d_e|$. Hoffman's circulation condition is precisely $l(\delta^+(W))\leq u(\delta^-(W))$ for every cut. It holds when $K$ equals the finite right-hand side of (22), so there exists a circulation with $l_e\leq q_e\leq u_e$. Set $\psi_e=q_e/|d_e|$ on active edges and 1 on inactive edges. These activities are positive, lie in $[1,K]$, and realize $p$. A range strictly smaller than the stated value would contradict the already-proved lower bound. $\square$

For completeness, the finite circulation theorem used in this proof has an elementary separation proof. Let $Z=B\prod_e[l_e,u_e]$. It is compact and convex. A feasible circulation is exactly $0\in Z$. For a vertex potential $h$, maximize $h\cdot z$ over $z\in Z$. Choose $u_e$ when $h$ increases along an edge and $l_e$ when it decreases. After subtracting the minimum of $h$ and using its threshold sets $W_t=\{v:h_v>t\}$, the maximum equals


$$
\int_0^{\max h}\big[u(\delta^-(W_t))-l(\delta^+(W_t))\big]dt.
$$


The cut conditions make this nonnegative for every $h$. If $0\notin Z$, a point $z_0$ of minimum Euclidean norm in $Z$ satisfies $z_0\cdot z\geq\|z_0\|^2>0$ for every $z\in Z$. Taking $h=-z_0$ contradicts the nonnegative support value. This proves the needed sufficiency without assuming integrality of capacities.

**Corollary 7.2 (cactus cost).** At a feasible target on a cactus with at least one driven cycle,


$$
K_*(p)=\max_{C:A_C\ne0}\frac{\max_{e\in C}|d_e(p)|}{\min_{e\in C}|d_e(p)|}. \tag{23}
$$


If there is no driven cycle, $K_*=1$.

**Proof.** Each driven cycle carries a single constant current. The activities on it are $|q_C|/|d_e|$, forcing the displayed cycle range. Choose $|q_C|=\max_{e\in C}|d_e|$ independently for each driven cycle. All activities then lie between 1 and the largest displayed ratio; set all inactive activities to 1. This attains the lower bound. $\square$

Theorem 7.1 converts target feasibility with finite actuator range to a capacitated circulation problem. A failed cut is a directly verifiable certificate. It does not claim a new max-flow algorithm or an independence assumption for real catalysts that was absent from the model.

### 7.1 A sharp finite-driving divergence

Keep the four-state graph and fixed ratios (14). Let


$$
x^\varepsilon=(1,1/2,3,12+\varepsilon),\qquad0\lt \varepsilon\leq1/2, \tag{24}
$$


and normalize it by its total concentration.

**Proposition 7.3 (exact resource pole).** The minimum activity range for (24) is


$$
K_*(x^\varepsilon)=\frac2\varepsilon-\frac12. \tag{25}
$$


It is attained by


$$
\psi^\varepsilon=\left((17-\varepsilon)/7,\ (17-\varepsilon)/10,\ 1,\ 1,\ 2/\varepsilon-1/2\right). \tag{26}
$$


At $\varepsilon=0$ there is no positive realization.

**Proof.** The unit current entering vertex 3 from vertex 0 is $(4-\varepsilon)/4$, whereas its unit current leaving towards vertex 2 is $\varepsilon/2$. Conservation at this vertex requires


$$
\frac{\psi_{32}}{\psi_{03}}=\frac{(4-\varepsilon)/4}{\varepsilon/2}=\frac2\varepsilon-\frac12,
$$


which gives the lower bound. The activities (26) give the current vector


$$
\left(-(17-\varepsilon)/4,\ -(17-\varepsilon)/4,\ -13/4,\ (4-\varepsilon)/4,\ (4-\varepsilon)/4\right). \tag{27}
$$


It has zero divergence. The first two activities lie between 1 and $17/7$, while the last is at least $7/2$; the middle two equal 1. Thus the range is exactly (25). At zero the incoming current remains positive and the outgoing unit current is zero, so positivity makes conservation impossible. $\square$

All concentrations have a positive finite limit and all edge ratios are fixed. Therefore the divergence is a kinetic implementation cost at finite thermodynamic driving. Under the extra physical convention $\psi_e=\nu\exp(-\beta B_e)$ with a common attempt factor $\nu$, the required barrier spread is $\beta^{-1}\log K_*$. Without that extra convention, (25) is only an activity-range statement. It is not a theorem about energy consumption or dissipation power.

## 8. Time-dependent control: holding and fluctuation limits

The stationary classification leaves a different implementation question: can time-dependent catalytic control maintain a target that no constant positive activity can realize? We now impose an absolute activity floor, because a range alone allows the whole dynamics to be slowed arbitrarily. Let the activities be measurable and locally bounded functions of time. Feedback laws are included whenever their realized controls have these properties and the resulting trajectory is an absolutely continuous solution of (3). The following results concern holding or time averages, not transient arrival at a state. They do not contradict the reachability statements of [4], which permit a different control class and distinguish reachability from stabilizability.

### 8.1 A general strict-cut residence bound

Fix a positive target $p^*$ and a nonempty proper vertex set $W$. For each edge crossing its boundary define the inward unit current


$$
g_e(p)=({\bf1}_W^TB_e)d_e(p),\qquad
a_e=g_e(p^*),\qquad L_e=\sqrt{r_e}+1/\sqrt{r_e}. \tag{28}
$$


Thus $g_e$ is positive when the edge carries mass into $W$, independently of the bookkeeping orientation. Suppose that every boundary edge is strictly inward at the target, so $a_e>0$. This is the strict-cut property established in Lemma 5.3, rather than merely a cut with an inactive boundary edge.

**Theorem 8.1 (uniform residence limit).** Choose


$$
0\lt \eta\lt \min_{e\in\partial W}\frac{a_e}{L_e},\qquad
A_\eta=\sum_{e\in\partial W}(a_e-L_e\eta)>0. \tag{29}
$$


Let every boundary activity satisfy $\psi_e(t)\geq\gamma>0$ almost everywhere. If a trajectory stays within $\|p(t)-p^*\|_\infty\leq\eta$ throughout an interval of length $T$, then


$$
T\leq\frac{2|W|\eta}{\gamma A_\eta}. \tag{30}
$$


There is no upper activity bound in this statement. In particular, no such trajectory can converge to $p^*$ as $t\to\infty$ or remain in this ball forever.

**Proof.** Each $g_e$ is linear and satisfies


$$
|g_e(p)-g_e(p^*)|\leq L_e\|p-p^*\|_\infty.
$$


Consequently every boundary current remains inward in the stated ball. For the total mass $P_W(t)=\sum_{i\in W}p_i(t)$, cancellation of all internal edges gives, almost everywhere on the interval,


$$
\dot P_W(t)=\sum_{e\in\partial W}\psi_e(t)g_e(p(t))
\geq\gamma A_\eta.
$$


Absolute continuity permits integration. The ball also restricts $P_W$ to an interval of width at most $2|W|\eta$. Combining these facts yields (30). Convergence to $p^*$ would eventually keep the trajectory in this ball for arbitrarily long intervals, a contradiction. $\square$

**Corollary 8.2 (topological blind spots survive positive-floor feedback).** For every connected simple non-cactus graph there exist fixed edge ratios, two positive stationary states realized by constant positive activities, and their normalized geometric midpoint $p^*$ with the following properties. Every valid homogeneous monomial bound accepts $p^*$; nevertheless, for every fixed $\gamma>0$, a sufficiently small neighborhood of $p^*$ has a finite uniform residence bound for every time-dependent control with activities at least $\gamma$. Neither convergence to $p^*$ nor indefinite holding in that neighborhood is possible under such controls.

**Proof.** Lemmas 5.1--5.3 construct a midpoint with every edge of a cut strictly inward. Proposition 6.1 gives acceptance by all stated bounds. Theorem 8.1 supplies the claimed neighborhood and residence bound. Stability of the two constant-control endpoints is Lemma 2.1. All edges remain present with positive rates in the graph construction. $\square$

This extends the implementation consequence to time dependence on every non-cactus topology. The proof is an elementary cut-mass argument, not a new general feedback-control method. The activity floor is essential to the stated time bound; setting all activities arbitrarily close to zero removes a uniform residence-time limit. The corollary also makes no claim that a trajectory cannot pass through the target once.

For the rational target (18), choose $W=\{3\}$ and $\eta=1/58$. Its two inward currents are


$$
g_{03}(p)=4p_0-p_3/4,\qquad g_{32}(p)=2p_2-p_3/2.
$$


At $p^M$ their values are $3/29$ and $2/29$, and their infinity-norm Lipschitz constants are $17/4$ and $5/2$. Throughout this ball they are at least $7/232$ and $6/232$. Therefore


$$
\dot p_3\geq13\gamma/232,
\qquad T\leq\frac{8}{13\gamma}. \tag{31}
$$


The constants are exact sufficient bounds in the chosen coordinates; no claim of optimal residence time is made. The time unit is determined by the absolute floor $\gamma$.

### 8.2 A control-range cost for maintaining the target only on average

Time averaging can use correlations between activities and concentrations; it is not equivalent to a stationary calculation using separately averaged factors. The next bound quantifies a necessary fluctuation cost.

**Theorem 8.3 (closed-trajectory fluctuation bound).** Retain the strict-cut target and notation (28), and put


$$
A=\sum_{e\in\partial W}a_e,\qquad L_W=\sum_{e\in\partial W}L_e.
$$


Suppose a controlled trajectory on $[0,T]$, $T>0$, satisfies $p(0)=p(T)$, has mean $T^{-1}\int_0^T p(t)\,dt=p^*$, and its boundary activities lie in $[\gamma,\gamma K]$ almost everywhere for fixed $\gamma>0$ and $K\geq1$. If $K=1$, no such trajectory exists. If $K>1$, then


$$
\frac1T\int_0^T\|p(t)-p^*\|_\infty\,dt
\geq\frac{2A}{(K-1)L_W}. \tag{32}
$$


The root mean square of the same norm obeys the same lower bound. Periodically repeated controls and trajectories are included; periodicity of the controls is not needed for a single closed trajectory.

**Proof.** Denote time average by angle brackets. The closed-trajectory condition implies $\langle\dot P_W\rangle=0$. Linearity gives $\langle g_e(p)-a_e\rangle=0$. With $c=\gamma(K+1)/2$, expand each averaged boundary term as


$$
\langle\psi_e g_e(p)\rangle
=\langle\psi_e\rangle a_e+
\langle(\psi_e-c)(g_e(p)-a_e)\rangle.
$$


The first terms sum to at least $\gamma A>0$. The absolute value of the sum of second terms is at most


$$
\frac{\gamma(K-1)}2 L_W\langle\|p-p^*\|_\infty\rangle.
$$


This follows from the activity interval and the Lipschitz bound in Theorem 8.1. The two sums must cancel, which gives (32), while at $K=1$ cancellation is impossible. The root mean square bound follows from Cauchy--Schwarz. $\square$

For (18), $A=5/29$ and $L_W=27/4$, so any such closed trajectory must satisfy


$$
\langle\|p-p^M\|_\infty\rangle\geq\frac{40}{783(K-1)},\qquad K>1. \tag{33}
$$


This is a necessary lower bound, not an existence or optimality theorem for periodic controls. A smaller instantaneous oscillation amplitude, even with the correct desired mean, cannot be achieved under the stated activity range. General catalytic reachability [4] and scalar thermodynamic bounds [1,13] do not by themselves provide this particular range-versus-fluctuation certificate. The derivation uses standard linear averaging and a strict cut; it is not counted as a separate new control framework.



# References

Access notes for references [1]–[13] are retained from the earlier literature audit; they do not imply that every full text was read again for the present dynamic extension. Newly inspected dynamic-control sources are identified separately below.

1. S. Liang, P. De Los Rios, D. M. Busiello. *Thermodynamic Space of Chemical Reaction Networks*. Physical Review X **16**, 041026 (2026). DOI: [10.1103/g875-ldn5](https://doi.org/10.1103/g875-ldn5). Formal 27-page article and [arXiv:2407.11498v4](https://arxiv.org/html/2407.11498v4) inspected; see Sections II.B, IV.B--C, VII.
2. C. Maes, K. Netočný. *Heat Bounds and the Blowtorch Theorem*. Annales Henri Poincaré **14**, 1193--1202 (2013). DOI: [10.1007/s00023-012-0214-8](https://doi.org/10.1007/s00023-012-0214-8). Author PDF, Sections 1--3 inspected.
3. B. Lefebvre, C. Maes. *Frenetic Steering in a Nonequilibrium Graph*. Journal of Statistical Physics (2023). DOI: [10.1007/s10955-023-03110-w](https://doi.org/10.1007/s10955-023-03110-w). [arXiv:2212.06211](https://arxiv.org/abs/2212.06211), model and construction sections inspected.
4. Y. Himeoka, S. A. Horiguchi, N. Shiraishi, F. Xiao, T. J. Kobayashi. *Local stabilizability implies global controllability in catalytically-controlled reaction networks*. Communications Physics (2026). DOI: [10.1038/s42005-026-02727-z](https://doi.org/10.1038/s42005-026-02727-z). Formal Supplementary Information, Proposition S2, Definition S4, and Supplementary Note 5 inspected; [arXiv:2505.06834v3](https://arxiv.org/html/2505.06834v3) also inspected.
5. C. Z. Gilstein, E. E. Leamer. *The Set of Weighted Regression Estimates*. Journal of the American Statistical Association **78**(384), 942--948 (1983). DOI: [10.1080/01621459.1983.10477044](https://doi.org/10.1080/01621459.1983.10477044). Publisher abstract and metadata inspected; full text unavailable.
6. S. Pardo-Guerra, A. Thapa, J. Washburn. *The Cactus Criterion: When Nonlinear Hodge Theory Reduces to Linear on Graphs*. [arXiv:2604.17775v1](https://arxiv.org/html/2604.17775v1) (2026). Sections V--VI inspected. Preprint; not used as a proof of the classification in this manuscript.
7. L. Lovász. *Flows on measurable spaces*. Geometric and Functional Analysis **31**, 402--437 (2021). DOI: [10.1007/s00039-021-00561-9](https://doi.org/10.1007/s00039-021-00561-9). Section 2.1 states the classical finite Hoffman circulation theorem.
8. J. Berkhout, B. Heidergott, P. Van Dooren. *Perturbation and Inverse Problems of Stochastic Matrices*. SIAM Journal on Matrix Analysis and Applications **45**(1), 553--584 (2024). DOI: [10.1137/22M1489162](https://doi.org/10.1137/22M1489162). Abstract and problem definition inspected.
9. M. Ederer, E. D. Gilles. *Thermodynamically Feasible Kinetic Models of Reaction Networks*. Biophysical Journal **92**, 1846--1857 (2007). DOI: [10.1529/biophysj.106.094094](https://doi.org/10.1529/biophysj.106.094094). Metadata, abstract, and accessible model-description excerpts inspected.
10. D. De Martino. *Thermodynamics of biochemical networks and duality theorems*. Physical Review E **87**, 052108 (2013). DOI: [10.1103/PhysRevE.87.052108](https://doi.org/10.1103/PhysRevE.87.052108). Official abstract inspected; complete text not used.
11. E. Noor, A. Bar-Even, A. Flamholz, E. Reznik, W. Liebermeister, R. Milo. *Pathway Thermodynamics Highlights Kinetic Obstacles in Central Metabolism*. PLoS Computational Biology **10**, e1003483 (2014). DOI: [10.1371/journal.pcbi.1003483](https://doi.org/10.1371/journal.pcbi.1003483). Accessible methods on driving force and pathway feasibility inspected.
12. G. Hetyei. *Labeling regions in deformations of graphical arrangements*. [arXiv:2312.06513v4](https://arxiv.org/html/2312.06513v4). Introduction and Theorems 2.5 and 2.10 inspected. The retrieved HTML displays inconsistent version and document dates; the version identifier, rather than an inferred publication date, identifies the inspected source.
13. S. Liang, P. De Los Rios, D. M. Busiello. *Thermodynamic Bounds on Symmetry Breaking in Linear and Catalytic Biochemical Systems*. Physical Review Letters **132**, 228402 (2024). DOI: [10.1103/PhysRevLett.132.228402](https://doi.org/10.1103/PhysRevLett.132.228402). Formal six-page author-hosted PDF inspected.

14. O. Raz, Y. Subasi, C. Jarzynski. *Mimicking Nonequilibrium Steady States with Time-Periodic Driving*. Physical Review X **6**, 021022 (2016). DOI: [10.1103/PhysRevX.6.021022](https://doi.org/10.1103/PhysRevX.6.021022). Formal article, including the discussion of constrained driving, inspected.
15. S. Rahav, J. Horowitz, C. Jarzynski. *Directed Flow in Nonadiabatic Stochastic Pumps*. Physical Review Letters **101**, 140602 (2008). DOI: [10.1103/PhysRevLett.101.140602](https://doi.org/10.1103/PhysRevLett.101.140602). Author-hosted formal article inspected.
16. V. Y. Chernyak, N. A. Sinitsyn. *Pumping Restriction Theorem for Stochastic Networks*. Physical Review Letters **101**, 160601 (2008). DOI: [10.1103/PhysRevLett.101.160601](https://doi.org/10.1103/PhysRevLett.101.160601). The formal publisher abstract and the primary LANL manuscript dated 28 July 2008, titled *Generalized pump-restriction theorem*, were inspected for the model and current-restriction examples. The final publisher PDF was unavailable in this check.
17. Y.-J. Yang, K. A. Dill. *Nonequilibrium theory for molecular machine design*. Physical Review Research **8**, 043104 (2026). DOI: [10.1103/c8kc-rklj](https://doi.org/10.1103/c8kc-rklj). Formal article, especially static dead-end response and the distinction between ends and leaky loops, inspected.
18. C. Maes, K. Netočný, S. R. Thomas. *General no-go condition for stochastic pumping*. The Journal of Chemical Physics **132**, 234116 (2010). DOI: [10.1063/1.3446811](https://doi.org/10.1063/1.3446811). Formal author-hosted article inspected, including the fixed-branching control class and its nonequilibrium extension in Section VI.
