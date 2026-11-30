# Sharp coupling-budget boundary and rigidity in fully stable Josephson arrays

## Abstract

We consider finite parallel arrays of positive sinusoidal Josephson junctions, with arbitrary series-arm lengths and strengths, fixed phase offsets, free internal islands, and no geometric inductance. Directional thresholds are suprema over every equilibrium whose complete current-biased node Hessian is positive definite. Let $A\ge B>0$ be those thresholds, $\eta=(A-B)/(A+B)$, $S$ the sum of arm bottleneck strengths, $E$ the sum of all junction strengths, and $n_*$ the shortest arm length. We prove a uniform positive-mean penalty for every internally multibranch arm and obtain

$$
\frac ES\ge1+(n_*-1)^2\max\{0,1-\sqrt{8\pi B/S}\}.
$$

Together with the retained complete-envelope output bound, this identifies the exact near-ideal budget: among arrays with every arm of length at least a fixed $n\ge2$ and $E/S\le Q$, efficiency can approach one if and only if $Q\ge1+(n-1)^2$. The equality budget is attained by a sequence of finite arrays at each fixed length. For $n\ge3$, the actual critical finite-arm kernel has strictly alternating Fourier coefficients of uniform order $j^{-4/3}$. Positive finite synthesis gives $1-\eta=\Theta(N^{-1})$, $A/S=\Theta(N^{-4/3})$, and $O(N^{7/4})$ arms, uniformly in length, at exactly $E/S=1+(n-1)^2$.

An exact budget-defect identity further shows that near-ideal, near-minimum-budget arrays concentrate in bottleneck weight on the critical weak-junction/equal-chain structure. The critical single-arm ratio itself is known from SNAIL theory; the contribution is its unavoidable role across the unrestricted heterogeneous multibranch array class, finite attainment at the boundary, and quantitative rigidity. The optimal output exponent at the critical budget remains open for $n\ge3$. All conclusions are static existence results, without claims about stochastic switching or robustness.

## 1. Model, precise frontier and attribution

### 1.1 Full model and the efficiency domain

There are finitely many arms $k=1,\ldots,K$, with $K\ge1$. Arm $k$ has $n_k\ge2$ positive sinusoidal junction strengths $A_{kj}>0$, fixed offset $\Phi_k$, and phase drops constrained by

$$
\sum_j\theta_{kj}\equiv\Theta-\Phi_k\pmod{2\pi}.
$$

The unbiased energy is $U=-\sum_{k,j}A_{kj}\cos\theta_{kj}$. At equilibrium the current along arm $k$ is $i_k=A_{kj}\sin\theta_{kj}$, independent of $j$, and the applied current is $I=\sum_k i_k$. Remove one global gauge coordinate. **Strict stability** means positive definiteness of the full node Hessian of $U-I\Theta$; every internal island is a free coordinate.

Define the resource variables

$$
a_k=\min_j A_{kj},\quad S=\sum_k a_k,\quad
E=\sum_{k,j}A_{kj},\quad n_*=\min_k n_k,\quad
R_k=\sum_j A_{kj}^{-1}.
$$

The ratio $E/S$ is a normalized Josephson coupling-strength budget. It is neither dissipated energy nor fabrication cost. The elementary bound is $E/S\ge n_*$.

The forward and reverse all-state thresholds are the suprema of $I$ and $-I$ over **all** strictly stable equilibria, including different windings. We restrict the efficiency domain to arrays for which both thresholds are positive, and reverse orientation when needed:

$$
A=I_+^{\mathrm{ex}}\ge B=I_-^{\mathrm{ex}}>0,\quad
\eta=\frac{A-B}{A+B},\quad
\delta=1-\eta=\frac{2B}{A+B},\quad P=\frac AS.
$$

All theorems about efficiency retain this domain condition. No assertion that every heterogeneous array has a nondegenerate zero-current equilibrium is needed. The constructed families explicitly have $A\ge B>0$.

These thresholds differ from the endpoints of one stable component selected by an initial state. The latter may have a much smaller coupling budget and do not contradict the theorems below. The retained complete manuscript in the appendix proves that distinction and the corresponding initialization-dependent laws.

### 1.2 The exact near-ideal budget boundary

For an integer $n\ge2$ and real $Q\ge n$, let $\mathcal A(n,Q)$ be the class of the finite arrays just defined with all $n_k\ge n$, $E/S\le Q$, and both all-state thresholds positive. This class is nonempty: a single arm of $n$ identical junctions has reciprocal positive thresholds and $E/S=n$. Put

$$
\mathcal E(n,Q)=\sup\{\eta:\text{array}\in\mathcal A(n,Q)\},\qquad
Q_{\mathrm{crit}}(n)=1+(n-1)^2.
$$


**Theorem A (sharp near-ideal coupling budget).** For every integer $n\ge2$ and $Q\ge n$,

$$
\boxed{\mathcal E(n,Q)=1\quad\Longleftrightarrow\quad
Q\ge Q_{\mathrm{crit}}(n).} \tag{A1}
$$

If $n\le Q< Q_{\mathrm{crit}}(n)$, every array in the class satisfies

$$
\eta\le\max\left\{\frac12,\,
1-\frac{1-(Q-1)/(n-1)^2}{4\pi}\right\}<1. \tag{A2}
$$

More precisely, any individual array obeys

$$
\frac ES\ge1+(n_*-1)^2\max\{0,1-\sqrt{8\pi B/S}\}, \tag{A3}
$$

and, when $\eta\ge1/2$, the square-root term can be replaced by $4\pi(1-\eta)$.

Equality in (A1) is a statement about a supremum over a sequence of finite arrays. It does not assert $\eta=1$ for a finite array with $B>0$, nor does it give the exact minimum budget at each prescribed nonideal efficiency.

**Theorem B (fixed-length exact-budget attainment).** There are absolute positive constants $c_-,c_+,C_K$ such that, for each $m=n-1\ge2$ and integer $N\ge3$, a finite array with exactly $m+1$ junctions per arm satisfies

$$
\frac ES=1+m^2,\qquad K\le C_KN^{7/4},\qquad
\frac1N\le\delta\le\frac3N,\qquad
c_-N^{-4/3}\le P\le c_+N^{-4/3}. \tag{A4}
$$

Each arm has strengths $(a_k,ma_k,\ldots,ma_k)$. The constants are independent of $m,N$. Hence $m$ may stay fixed or vary arbitrarily with $N$. The companion $n=2$ construction gives $E/S=2$, $\delta=\Theta(N^{-1})$, and $P=\Theta(N^{-1})$; that two-junction mechanism is inherited rather than a new contribution.

Necessity in Theorem A follows from Theorem N1 and the inherited full-envelope bound $P\le2\pi(1-\eta^2)$ for $\eta\ge1/2$. Sufficiency follows from Theorem B and the two-junction boundary proof. Thus the same model, resource normalization, and full-Hessian observable occur on both sides of the boundary.

For growing shortest length, these results also give the exact leading coefficient

$$
\eta\longrightarrow1,\quad n_*\longrightarrow\infty
\quad\Longrightarrow\quad
\liminf\frac{E}{Sn_*^2}\ge1, \tag{A5}
$$

and a jointly varying finite construction achieves equality. The predecessor had a universal leading lower coefficient $1/\pi$; the present statement closes that constant without a length-versus-efficiency restriction.

### 1.3 A quantitative structure theorem

The budget boundary also constrains how efficient arrays are assembled. Choose one bottleneck $h(k)$ in every arm. In the definitions of $r_{kj},q_{kj},V_k$ and their sums below, $j$ ranges only over the $m_k=n_k-1$ junctions other than $h(k)$. Write

$$
m=n_*-1,\quad m_k=n_k-1,\quad w_k=a_k/S,\quad
r_{kj}=a_k/A_{kj},\quad \rho_k=\sum_{j\ne h(k)}r_{kj},
$$


$$
x_k=m_k/m,\quad q_{kj}=m_kr_{kj}/\rho_k,\quad
V_k=\frac1{m_k}\sum_j\frac{(q_{kj}-1)^2}{q_{kj}}.
$$

Ties for the bottleneck are allowed. The mean of the $q_{kj}$ in each arm is one. Define

$$
D_\pm=\sum_kw_k(\pm(1-\rho_k^{-1}))_+,
\quad D_{\mathrm{len}}=\sum_kw_k(x_k^2-1)/\rho_k,
\quad D_{\mathrm{shape}}=\sum_kw_kx_k^2V_k/\rho_k.
$$

Here $D_+$ uses $1-\rho^{-1}$, and $D_-$ uses $\rho^{-1}-1$.

**Theorem C (budget rigidity).** The exact identity and bounds are

$$
\frac{E/S-1}{m^2}
=1+D_--D_++D_{\mathrm{len}}+D_{\mathrm{shape}}, \tag{A6}
$$

and, if $E/S\le1+m^2(1+\varepsilon)$, $\varepsilon\ge0$, then

$$
D_+\le t,\qquad
D_-+D_{\mathrm{len}}+D_{\mathrm{shape}}\le\varepsilon+t,
\qquad t=\sqrt{8\pi B/S}. \tag{A7}
$$

For $\eta\ge1/2$, $t\le4\pi\delta$. The explicit exceptional-weight bounds (BR5)–(BR8) show that, as $\delta,\varepsilon\to0$, bottleneck weight concentrates on $\rho=1$, relative arm length $x=1$, and vanishing reciprocal-strength dispersion. At fixed $n_*$, length concentration is on the actual integer length $n_*$. At growing $n_*$, only relative-length concentration is asserted.

The zero-defect arm has strengths $a,ma,\ldots,ma$. This does not imply a unique whole circuit: offsets, weights, arm count, and arms of vanishing bottleneck weight remain uncontrolled. It is not concentration by raw arm count or a uniform stability-margin claim.

### 1.4 The new ingredient and the known critical arm

The main converse ingredient is an arm-level mean inequality. If $u,\ell$ are the upper and lower internally stable envelopes, their means are opposite. With $\mu$ the mean of $u$,

$$
\frac{\mu}{a}\ge
\frac{\min\{(\rho-1)_+,1\}^2}{8\pi}. \tag{A8}
$$

Positive and negative stable branches coexist over an explicitly controlled phase interval when $\rho>1$. Summing the resulting positive means prevents multibranch arms from hiding substantial reverse current in an efficient full array. The square of $\rho-1$ has the correct local order: for fixed $m\ge2$ and equal strong junctions with $\rho=1+\epsilon$,

$$
\frac{\mu_\epsilon}{a}
=\frac{9}{4\pi(1-m^{-2})}\epsilon^2+o(\epsilon^2).
$$

This last statement concerns the one-arm penalty, not optimality of the full-array efficiency gap.

The critical single-arm ratio is already present in SNAIL physics. Frattini et al. [FRATTINI17] study a weak junction and a chain of $m$ stronger junctions through a potential of the form

$$
-\alpha E_J\cos\phi-mE_J\cos((\phi_{\mathrm{ext}}-\phi)/m).
$$

Frattini's thesis [FRATTINI21, §§2.1 and 3.3] discusses the $\alpha=1/m$ critical boundary. Substituting $a=\alpha E_J$ yields exactly the strengths $a,ma,\ldots,ma$ and the number $1+m^2$. Neither this local profile nor its critical curvature is claimed as newly discovered here.

The problem solved here is a network-wide one: arbitrary unequal arm lengths and couplings, every internally stable branch, the full free-island Hessian, and arbitrary offsets are allowed. The local critical profile becomes the sharp unavoidable normalized budget, is finitely synthesizable at each fixed length, and is selected in bottleneck weight near the boundary. The positive mean obstruction and the uniform Fourier convexity argument are the additional mechanisms that establish these statements.

### 1.5 Related synthesis and scientific boundaries

Flux-biased conventional-junction synthesis [HC22], microscopic two-junction Fourier engineering [BBFA23], and Josephson interferometer rectification [SLS22] provide the design motivation. The use of positive shifted copies, a sufficiently large constant density, Fejer targets, and finite quadrature is inherited. Published thermodynamic constraints [HOS26] address a different equilibrium observable; our full stable-state union and the preserved prepared-component analysis do not contradict those constraints.

The present work removes the predecessor's $n_*=\Omega(\delta^{-3/2})$ approximation requirement and reaches the exact normalized budget at every fixed $n$. At the exact critical budget $E/S=1+(n-1)^2$, it leaves open the optimal useful-output exponent between the universal $P=O(\delta)$ bound and the $P=\Theta(\delta^{4/3})$ construction for fixed $n\ge3$; the joint growing-length problem with an efficiency-uniform quadratic budget is also not resolved. The conservative constants below establish finite existence, not a practical circuit size. No finite-temperature, finite-inductance, sweep-rate, escape-lifetime, manufacturing-cost, or device-robustness result is asserted.

The following proof sections establish the converse, fixed-length construction, rigidity, sharp local mean onset, and the two-junction endpoint. The appendix reproduces the complete predecessor manuscript, including all earlier correct statements and proofs. Its local numbering and historical descriptions of what was then new remain local to that appendix; the originality claim of this article is the one stated above. Numerical checks are separate reproducibility evidence. They are not universal proofs, Lean verification, external peer review, or a global priority certificate.



# Part I. The complete-array budget converse

## 1. Notation and the new quantitative bound

For arm k choose any one bottleneck junction h(k), and put


$$
a_k=\min_j A_{kj},\qquad
r_{kj}=a_k/A_{kj}\quad(j\ne h(k)),\qquad
\rho_k=\sum_{j\ne h(k)}r_{kj}.
$$


Thus 0< r_{kj}<=1. Ties for the bottleneck are permitted. Define S, E,
n_*, A, B and eta as in the preserved manuscript. In particular A>=B>0,
eta=(A-B)/(A+B), and A,B are suprema over **all** fully strictly stable
equilibria, not over only one winding component. Write sigma=B/S.

**Theorem N1 (finite quantitative budget obstruction).** For every finite
array in this model,


$$
\boxed{\frac ES\ge
1+(n_*-1)^2\max\{0,1-\sqrt{8\pi B/S}\}.}                 \tag{N1}
$$


When eta>=1/2, the previously proved complete-envelope estimate gives the
particularly simple consequence


$$
\boxed{\frac ES\ge
1+(n_*-1)^2\max\{0,1-4\pi(1-\eta)\}.}                \tag{N2}
$$


The new ingredient is a uniform positive-mean penalty for every
supercritical internally multibranch arm. It prevents a sequence from
using a substantial fraction of subcritical-cost arms while suppressing
the reverse full-envelope threshold.

## 2. Uniform multibranch mean penalty

For one arm write a, r_j, rho and n in place of indexed quantities. Let
u(phi) be its upper internally strictly stable current envelope, and let
ell(phi) be its lower envelope. Values at finitely many exceptional phases
can be assigned arbitrarily for integration. Put


$$
\mu=\frac1{2\pi}\int_0^{2\pi}u(\phi)\,d\phi.
$$


Sign reversal gives ell(phi)=-u(-phi) when the fixed offset is removed.
Consequently mu>=0 and


$$
\mu=\frac1{4\pi}\int_0^{2\pi}(u-\ell)(\phi)\,d\phi. \tag{N3}
$$


**Lemma N2 (uniform positive-mean penalty).** With
epsilon=min{max(rho-1,0),1},


$$
\boxed{\mu/a\ge\epsilon^2/(8\pi).}                   \tag{N4}
$$


### Proof for 1< rho<=4

Set


$$
t=\sqrt{\epsilon}/2,\qquad
w=\epsilon t/2,\qquad
\alpha=\arcsin t.
$$


Then 0< t<=1/2 and 0< w<=1/4. Consider the continuous phase map


$$
h(\theta)=\theta+\sum_j\arcsin(r_j\sin\theta),
\qquad 0\le\theta\le\pi.                            \tag{N5}
$$


The distinguished bottleneck has phase theta, and all other junctions
use their principal arcsines. Their common current is a sin(theta).
Convexity of arcsin on [0,1), with its continuous endpoint extension,
gives arcsin(r t)<=r arcsin(t) for 0<=r<=1. Therefore


$$
h(\alpha)\le(1+\rho)\alpha\le5\pi/6<\pi-w.           \tag{N6}
$$


For 0<=t<=1/2 one has arcsin(t)<=t+(2/3)t^3. Indeed,


$$
\frac1{\sqrt{1-x^2}}-1
=\frac{x^2}{\sqrt{1-x^2}(1+\sqrt{1-x^2})}\le2x^2
\quad(0\le x\le1/2),
$$


and integration proves the estimate. Since arcsin(r_j t)>=r_j t,


$$
\begin{aligned}
h(\pi-\alpha)
&\ge\pi-\arcsin t+\rho t\\
&\ge\pi+(\rho-1)t-(2/3)t^3\\
&\ge\pi+(5/6)\epsilon t>\pi+w.                      \tag{N7}
\end{aligned}
$$


Every phase phi in [pi-w,pi+w] is thus attained by an internally strictly
stable branch at an angle theta in (alpha,pi-alpha). Here is the stability
justification, including tied weakest junctions.

If every r_j<1, h is strictly increasing up to a unique maximum theta_*
in (pi/2,pi), and then strictly decreasing. To see this, h'>0 on
[0,pi/2]. On (pi/2,pi), write v=-cos(theta). Each term


$$
\frac{r_jv}{\sqrt{1-r_j^2+r_j^2v^2}}
$$


is strictly increasing in v from zero to r_j. Hence h'=1 minus their
sum has exactly one zero, because rho>1. The first crossing of the
given phi lies before that maximum: (N6)-(N7) show that the maximum is
strictly above phi. It lies between alpha and pi-alpha, and h'>0 at
the crossing. On its all-positive-cosine part internal stability is
immediate. On its mixed-cosine part the restricted quadratic form is
positive precisely when


$$
1+(a\cos\theta)\sum_j(A_j\cos\theta_j)^{-1}>0,
$$


which equals h'>0. At theta=pi/2, the one zero cosine is also internally
strict, because all remaining cosine weights are positive and variations
have zero sum.

If one or more r_j=1, h is strictly increasing on [0,pi/2] and is
nonincreasing on [pi/2,pi]. In fact each tied term contributes -1 to
h' on the latter open interval; the remaining terms are nonpositive.
As rho>1, the first crossing in (N6)-(N7) lies strictly before pi/2,
and all cosine weights are positive. It is therefore internally strict.
This argument includes several tied bottlenecks without assuming a
single weak junction.

In every case the positive branch has current at least a t. For the
same phi, apply the positive-branch construction to 2pi-phi, which
remains in [pi-w,pi+w], and negate all phases. Modulo 2pi this gives an
internally strictly stable branch at phi of current at most -a t.
Thus


$$
u(\phi)-\ell(\phi)\ge2at
\quad\hbox{for }\phi\in[\pi-w,\pi+w].                 \tag{N8}
$$


Using (N3), the interval has length 2w, so


$$
\mu\ge\frac{(2w)(2at)}{4\pi}
=\frac{atw}{\pi}=\frac{a\epsilon^2}{8\pi}.
$$


### The remaining rho ranges

For rho<=1 the claimed right side is zero and (N3) suffices. For rho>=4,
the retained phase-average estimate from Part I of the predecessor is


$$
\mu\ge a-\pi/R
=a\left(1-\frac{\pi}{1+\rho}\right).
$$


This is at least a(1-pi/5)>a/(8pi), proving (N4), since epsilon=1.
This completes the lemma. No distinctness of the junction strengths,
isolated equilibrium assumption, or selected winding state was used.

## 3. From arm means to the energy budget

At each common terminal phase the array lower internal envelope is the
sum of its arm lower envelopes. The preserved complete-Hessian
threshold identity gives L(phi)>=-B. The phase average of the upper
array envelope is the negative of that of the lower envelope, so


$$
\sum_k\mu_k\le B.                                    \tag{N9}
$$


Set p_k=a_k/S and epsilon_k=min{max(rho_k-1,0),1}. Lemma N2 yields


$$
\sum_k p_k\epsilon_k^2\le8\pi B/S.                    \tag{N10}
$$


The elementary pointwise inequality


$$
\rho^{-1}\ge1-\min\{\max(\rho-1,0),1\}
\quad(\rho>0)
$$


and weighted Cauchy--Schwarz now imply


$$
\sum_k\frac{p_k}{\rho_k}
\ge1-\sum_kp_k\epsilon_k
\ge1-\sqrt{8\pi B/S}.                               \tag{N11}
$$


The left side is positive, so it also exceeds the positive part of the
last expression. In each arm, Cauchy--Schwarz on the n_k-1 nonselected
junctions gives


$$
\frac{E_k}{a_k}
=1+\sum_{j\ne h(k)}r_{kj}^{-1}
\ge1+\frac{(n_k-1)^2}{\rho_k}
\ge1+\frac{(n_*-1)^2}{\rho_k}.                       \tag{N12}
$$


Weighting (N12) by p_k and using (N11) proves (N1).

For eta>=1/2 the retained R1 theorem gives


$$
\frac BS=\frac AS\frac{1-\eta}{1+\eta}
\le2\pi(1-\eta^2)\frac{1-\eta}{1+\eta}
=2\pi(1-\eta)^2.                                    \tag{N13}
$$


Substitution in (N1) proves (N2).

## 4. Sharp critical constants and explicit forbidden regimes

The sufficiency statements in this section follow from Part II and
Part V. The necessity claims follow entirely from the preceding proof.

**Fixed minimum length.** Fix n>=2. For any sequence of arrays with
n_*>=n and eta_ex tending to one,


$$
\liminf\frac ES\ge1+(n-1)^2.                         \tag{N14}
$$


In particular, under a budget Q<1+(n-1)^2, every array with eta>=1/2
satisfies the quantitative gap


$$
1-\eta\ge\frac{1-(Q-1)/(n-1)^2}{4\pi}.              \tag{N15}
$$


If Q< n there are no arrays at all, by E/S>=n. If Q>=n the displayed
positive gap is meaningful. For the full efficiency range a single
valid combined statement is


$$
\eta\le\max\left\{\frac12,
1-\frac{1-(Q-1)/(n-1)^2}{4\pi}\right\}.
$$


**Growing minimum length.** Along every sequence with n_* tending to
infinity and eta_ex tending to one,


$$
\boxed{\liminf\frac{E}{S n_*^2}\ge1.}               \tag{N16}
$$


The preserved quantitative long-arm construction has
E/S=1+m^2/nu_N, n_*=m+1, nu_N tending to one, and eta tending to
one. Taking m large enough for its already proved construction gives
E/(S n_*^2) tending to one. Therefore the constant 1 in (N16) is sharp;
the former lower constant 1/pi is replaced by the exact asymptotic
constant. This conclusion uses that construction only as a retained
attainment theorem, not as a new contribution of this note.

Part II proves attainment at the exact fixed-n budget 1+(n-1)^2
for n>=3, and Part V covers n=2. In particular, the all-mode
nonvanishing required by finite positive synthesis is proved analytically
in (CF16a)-(CF16d).

## 5. Scope and what this does not resolve

The result is a full-model threshold, not a restriction to one weak
junction, unique-response arms, or bounded disorder. Its proof permits
every mixed-cosine internally stable state allowed by the model. The
length and strength budgets are measured using the original n_*, S and
E definitions.

It determines the optimal leading near-ideal coupling-budget constant.
It does **not** establish the optimal useful-output exponent P at or
above that budget. In particular, the gap between P=O(delta) and the
current delta^(4/3) construction is not closed by (N1). It also supplies
no finite-temperature, finite-inductance, stochastic switching, escape
barrier or dynamical preparation result.


# Part II. Exact-budget finite-length construction

## 1. New target and precise conclusion

The preceding complete manuscript obtained
`P = Theta(delta^(4/3))` with an efficiency-uniform quadratic budget, but its
finite-junction approximation required the arm length to grow at least as
`delta^(-3/2)`. It also used a strictly subcritical response, so its budget was
strictly above `1 + m^2`. The finite-arm critical kernel removes both losses.

**Theorem CF.** There are absolute constants `c_-, c_+, C_K > 0` such that for
every pair of integers `m >= 2` and `N >= 3` there is a finite array with the
following properties.

* Every arm has exactly `m+1` junctions. Its strengths are one positive number
  `a_l` and `m` copies of `m a_l`.
* All internal island variables remain free; all stability statements use the
  complete current-biased Hessian of the original sinusoidal, zero-inductance
  model.
* The number of arms is at most `C_K N^(7/4)`, uniformly in `m`.
* If `A` and `B` are the complete all-state strict-stability directional
  threshold suprema, `S = sum_l a_l`, `P = A/S`, and
  `delta = 2B/(A+B) = 1-eta_ex`, then


$$
\frac1N\le\delta\le\frac3N,
  \qquad c_-N^{-4/3}\le P\le c_+N^{-4/3}.
  \tag{CF1}
$$


* The budget is **exactly**


$$
\frac ES=1+m^2=1+(n_*-1)^2.
  \tag{CF2}
$$


Thus every fixed arm length `n_* >= 3` admits `eta_ex -> 1` at the exact
candidate critical budget, with the same `4/3` useful-output exponent and
uniform polynomial arm count. No lower bound relating the arm length to
`delta` is needed. The construction also works for arbitrary sequences
`m=m(N)>=2`, with constants independent of that sequence.

This theorem does **not** prove the `4/3` exponent optimal. Its new content is
the exact finite-length critical budget and the removal of the prior
length-versus-efficiency restriction. Together with the all-design budget converse in Part I, it closes
the budget threshold.

## 2. The critical response and strict internal stability

For `m>=2`, define the real lift


$$
h_m(\theta)=\theta+m\arcsin(\sin\theta/m),
\qquad f_m(\phi)=\sin(h_m^{-1}(\phi)).
\tag{CF3}
$$


The arcsine is its principal real branch. Direct differentiation gives


$$
h_m'(\theta)=1+\frac{\cos\theta}
 {\sqrt{1-m^{-2}\sin^2\theta}}\ge0.
$$


Equality holds exactly at `theta = pi mod 2pi`. Indeed, for negative cosine
and nonzero sine, the square root in the denominator is strictly larger than
`|cos theta|`, because `m>1`. Consequently `h_m` is strictly increasing,
`h_m(theta+2pi)=h_m(theta)+2pi`, and has a continuous inverse. The response
`f_m` is continuous, odd and `2pi`-periodic; in particular its mean is zero.
It is real analytic outside `phi=pi mod 2pi`.

For a physical arm with strengths `(a, ma, ..., ma)`, the unique weakest
junction has phase `theta`, all other junctions have principal phase
`arcsin(sin theta/m)`, and its current is `a sin theta`. The inherited exact
internal-Hessian criterion is `h_m'(theta)>0`; no alternative internally
strict branch is omitted by this parametrization. Therefore there is a
unique internally strict response at every terminal phase except
`phi=pi mod 2pi`. At the exceptional phase the internal Hessian is
semidefinite and the arm is excluded from a strictly stable full array.
No assertion of strictness at that exceptional state is made.

Put


$$
\kappa_m=1-m^{-2}\in[3/4,1).
$$


Expansion at the exceptional point yields


$$
h_m(\pi+x)=\pi+\frac{\kappa_m}{6}x^3+O(x^5),
$$



$$
f_m(\pi+y)=-\Bigl(\frac6{\kappa_m}\Bigr)^{1/3}
            \operatorname{sgn}(y)|y|^{1/3}+O(|y|),
\tag{CF4}
$$


and, on each punctured side,


$$
f_m'(\pi+y)=-\frac13\Bigl(\frac6{\kappa_m}\Bigr)^{1/3}
                    |y|^{-2/3}+O(1).
\tag{CF5}
$$


For a fixed finite array these expansions prove that every cusp is strictly
decreasing on both sides. The expansions are also uniform in `m>=2`; the
Fourier proof below supplies all uniform estimates needed for the construction.

## 3. All Fourier coefficients are nonzero, with uniform decay order

Let


$$
s_j(m)=\frac1\pi\int_{-\pi}^{\pi}f_m(\phi)\sin(j\phi)\,d\phi,
\qquad j\ge1.
$$


Change variables `phi=h_m(theta)` on `[0,pi]` and integrate by parts. The
boundary term is zero because `sin theta` is zero at both ends. Setting
`x=pi-theta` gives the exact formula


$$
s_j(m)=\frac{2(-1)^{j+1}}{\pi j} I_{j,m},
\quad
I_{j,m}=\int_0^\pi \cos x\cos(jg_m(x))\,dx,
\tag{CF6}
$$



$$
g_m(x)=x-m\arcsin(\sin x/m).
$$


The identities


$$
g_m''(x)=\frac{\kappa_m\sin x}
 {(1-m^{-2}\sin^2x)^{3/2}},\qquad
g_m'(0)=0,
\tag{CF7}
$$


imply, for `0<=x<=pi`,


$$
g_m'(x)\ge\frac34(1-\cos x)
           \ge\frac{3x^2}{2\pi^2}.
\tag{CF8}
$$


### 3.1 Uniform global upper bound

For `0< b< pi`, integrate `cos x exp(ijg_m(x))` by parts on `[b,pi]`.
The endpoint terms, the total variation of `cos x`, and the monotonicity of
`g_m'` give


$$
\left|\int_b^\pi \cos x e^{ijg_m(x)}\,dx\right|
\le \frac4{j g_m'(b)}
\le\frac{8\pi^2}{3j b^2}.
\tag{CF9}
$$


For clarity, the derivative term containing `g_m''/(g_m')^2` integrates
exactly to `1/g_m'(b)-1/g_m'(pi)`, and the term containing the derivative
of the amplitude is at most `2/g_m'(b)`. These bounds account for both
endpoint signs.

Choosing `b=j^(-1/3)` and bounding the initial interval by its length gives


$$
|I_{j,m}|\le\left(1+\frac{8\pi^2}3\right)j^{-1/3}.
$$


In particular, using `3< pi` and `pi^2<10`,


$$
|s_j(m)|\le20j^{-4/3},\qquad m\ge2, j\ge1.
\tag{CF10}
$$


The Fourier series is therefore absolutely and uniformly convergent. It
equals `f_m`, for example by uniqueness of Fourier coefficients for
continuous periodic functions followed by Fejer convergence. This use of
classical Fourier uniqueness is explicit; no pointwise differentiability
at the cusp is required.

### 3.2 Uniform cusp asymptotic

For `0<=x<=1`, the elementary estimates for sine and the derivative of
`(1-u)^(-3/2)` on `[0,1/4]` imply


$$
|g_m''(x)-\kappa_m x|\le2x^3,
\qquad
\left|g_m(x)-\frac{\kappa_m x^3}{6}\right|\le\frac{x^5}{10}.
\tag{CF11}
$$


One direct verification of the first estimate uses
`(1-u)^(-3/2)<2` and
`d(1-u)^(-3/2)/du<4` for `0<=u<=1/4`, together with
`|sin x-x|<=x^3/6` and `m^(-2)<=1/4`. Double integration gives the second.

For fixed `R>0` and `j>=R^3`, rescale `x=j^(-1/3)y` on the initial
interval. Since `|cos x-1|<=x^2/2` and cosine is 1-Lipschitz,


$$
\left|j^{1/3}\int_0^{Rj^{-1/3}}
   \cos x\cos(jg_m(x))\,dx
 -\int_0^R\cos(\kappa_m y^3/6)\,dy\right|
\le j^{-2/3}\left(\frac{R^3}6+\frac{R^6}{60}\right).
\tag{CF12}
$$


The finite integral tail is at most `8pi^2/(3R^2)` by (CF9).
An integration by parts for the limiting cubic phase gives


$$
\left|\int_R^\infty\cos(\kappa_m y^3/6)\,dy\right|
\le\frac4{\kappa_m R^2}\le\frac{16}{3R^2}.
\tag{CF13}
$$


The limiting integral is


$$
L_m:=\int_0^\infty\cos(\kappa_m y^3/6)\,dy
=\left(\frac6{\kappa_m}\right)^{1/3}
 \frac{\Gamma(1/3)\cos(\pi/6)}3.
\tag{CF14}
$$


This follows by the substitution `t=kappa_m y^3/6` and the standard
exponentially damped Gamma integral; the tail estimate (CF13) justifies
removing the damping. In particular `L_m>1/2`: indeed
`Gamma(1/3)>=3/e`, `6^(1/3)>sqrt(3)` and `e<3` give that lower bound even
at `kappa_m=1`.

Equations (CF12)-(CF13) show uniformly in `m>=2` that


$$
j^{1/3}I_{j,m}-L_m\longrightarrow0,
$$


and hence


$$
(-1)^{j+1}j^{4/3}s_j(m)
\longrightarrow
\frac2\pi\left(\frac6{\kappa_m}\right)^{1/3}
 \frac{\Gamma(1/3)\cos(\pi/6)}3>0
\tag{CF15}
$$


uniformly in `m`. No assertion concerning the sign or nonvanishing of every
small Fourier coefficient has been used.

The uniform asymptotic already permits a fixed high-frequency sublattice
construction without any claim about low modes. The following independent
convexity argument is stronger: it proves all coefficients nonzero and gives
an explicit lower bound for every mode, so no sublattice or cutoff is needed.

### 3.3 A convex transformed amplitude proves every sign

Write $\lambda=m^{-2}\in(0,1/4]$, $\kappa=1-\lambda$, and, for
$0< x<\pi$, define


$$
d=\sqrt{1-\lambda\sin^2x},\quad z=\frac{\cos x}{d},
\quad u=g_m(x),\quad a(u)=\frac{\cos x}{g_m'(x)}.
$$


Then $-1< z<1$, $g_m'=1-z$, and


$$
\frac{dz}{du}=-\frac{\kappa\sin x}{d^3(1-z)}<0.
$$


Direct differentiation gives, with primes on $a$ denoting $u$ derivatives,


$$
a'(u)=-\frac{\sin x(1-\lambda z^3)}{(1-z)^3}=-M_\lambda(z),
$$



$$
M_\lambda(z)=
\frac{(1-\lambda z^3)\sqrt{1+z}}
 {(1-z)^{5/2}\sqrt{1-\lambda z^2}}>0.
\tag{CF16a}
$$


Its logarithmic derivative is


$$
D_\lambda(z):=\frac{M_\lambda'(z)}{M_\lambda(z)}
=\frac{3+2z}{1-z^2}
 +\frac{\lambda z}{1-\lambda z^2}
 -\frac{3\lambda z^2}{1-\lambda z^3}.
\tag{CF16b}
$$


The first term is at least 2, because
$3+2z-2(1-z^2)=2(z+1/2)^2+1/2>0$. The second term is at least $-1/3$,
and the third at least $-1$, using $\lambda\le1/4$. Thus
$D_\lambda\ge2/3>0$. Since $dz/du<0$, it follows that


$$
a''(u)>0\quad(0< u<\pi),\qquad a(\pi)=-1/2,\qquad a'(\pi)=0.
$$


The endpoint values are one-sided limits. Therefore


$$
a(u)=-\frac12+\int_u^\pi(t-u)a''(t)\,dt.
$$


This representation is integrable: change of variables gives
$\int_0^\pi |a(u)|\,du=\int_0^\pi|\cos x|\,dx=2$.
Tonelli applied to the nonnegative integral part shows that
$\int_0^\pi t^2a''(t)\,dt$ is finite, justifying Fubini with the bounded
cosine. In fact that last integral equals $\pi$, because
$\int_0^\pi a(u)\,du=\int_0^\pi\cos x\,dx=0$. Consequently


$$
I_{j,m}=\int_0^\pi a(u)\cos(ju)\,du
=\frac1{j^2}\int_0^\pi(1-\cos(jt))a''(t)\,dt>0.
\tag{CF16c}
$$


Every integer mode therefore has exactly the alternating sign in (CF6),
for every finite $m\ge2$. No numerical zero check is involved.

### 3.4 An explicit all-mode lower bound

For $0< x\le1$, elementary estimates give


$$
\sin x\ge x/2,\qquad d\le1,\qquad
g_m'(x)\le x^2,\qquad g_m(x)\ge x^3/16.
$$


For the upper derivative bound use $g_m''\le2\sin x\le2x$; for the lower
function bound use $g_m''\ge(3/4)\sin x\ge3x/8$ and integrate twice.
Here $z\ge0$, and the same logarithmic derivative has the stronger bound


$$
D_\lambda(z)\ge\frac5{2(1-z)}-1
               \ge\frac3{2(1-z)}.
$$


Using (CF16a)-(CF16b), $\kappa\ge3/4$, and
$1-\lambda z^3\ge3/4$, we obtain


$$
a''(u)=\frac{\kappa\sin^2x(1-\lambda z^3)D_\lambda(z)}
 {d^3(g_m'(x))^4}
\ge\frac{27}{128}x^{-8}
\ge\frac{27}{128}\,16^{-8/3}u^{-8/3}
\tag{CF16d}
$$


for $0< u\le1/16$. The inverse lies in $0< x\le1$ there because
$g_m(1)\ge1/16$.

In (CF16c), integrate only over $0< t\le1/(16j)$ and use
$1-\cos(jt)\ge(jt)^2/4$. This gives


$$
I_{j,m}\ge\frac{81}{2^{21}}j^{-1/3},\qquad
(-1)^{j+1}s_j(m)
\ge\frac{81}{\pi2^{20}}j^{-4/3}
\ge2^{-16}j^{-4/3}.
\tag{CF16}
$$


The last weakening uses $\pi<4$. These conservative constants hold for
every $j\ge1$ and $m\ge2$. Together (CF10) and (CF16) give the uniform
two-sided coefficient order required below.

## 4. Positive synthesis using the actual finite-arm kernel

All modes are available, so use the ordinary Fejer target without a
frequency sublattice. Let


$$
A_j=2\left(1-\frac j{N+1}\right),
\quad T_N(\phi)=\sum_{j=1}^N A_j\cos(j\phi).
\tag{CF17}
$$


The ordinary Fejer identity gives exactly


$$
\max T_N=N,\qquad\min T_N=-1,\qquad\int_0^{2\pi}T_N=0.
$$


Define


$$
C_N=2^{19}N^{7/3},
\qquad
w_{N,m}(t)=C_N-\sum_{j=1}^N
          \frac{2A_j}{s_{j}(m)}\sin(jt).
\tag{CF18}
$$


By (CF16), `A_j<=2`, and `sum_{j=1}^N j^(4/3)<=N^(7/3)`,
the sum of absolute sine amplitudes is at most `4*2^16 N^(7/3)=C_N/2`.


$$
\|w_{N,m}-C_N\|_\infty\le C_N/2,
\qquad w_{N,m}\ge C_N/2>0.
\tag{CF19}
$$


Fourier orthogonality now gives the exact continuous identity


$$
\frac1{2\pi}\int_0^{2\pi}
 w_{N,m}(t)f_m(\phi-t)\,dt=T_N(\phi).
\tag{CF20}
$$


This is inherited positive-copy synthesis, used after the new uniform
finite-arm all-mode sign and coefficient lemma. The actual finite kernel
is used directly, so no infinite-chain approximation or efficiency-dependent
minimum arm length enters.

## 5. Finite positive circuit and uniform approximation

Set


$$
K_N=\left\lceil
\max\{2N+1,(1680C_N)^{3/4}\}\right\rceil,
\quad t_l=2\pi l/K_N,
\quad a_l=w_{N,m}(t_l)/K_N.
\tag{CF21}
$$


All `a_l` are strictly positive. Since `K_N>N`, exact discrete
orthogonality gives


$$
S=\sum_{l=0}^{K_N-1}a_l=C_N.
\tag{CF22}
$$


Make the physical arm at offset `t_l` have one strength `a_l` and `m`
strengths `m a_l`. Its exact response is `a_l f_m(phi-t_l)` off its one
excluded internal-degeneracy phase. The total continuous response is


$$
I_{N,m}(\phi)=\sum_l a_l f_m(\phi-t_l).
\tag{CF23}
$$


The Fourier bound (CF10) gives
`|fhat_r|<=10 |r|^(-4/3)` for `r!=0`, while
`sum_p |what_p|<=3C_N/2` and `what_p=0` when `|p|>N`.
Absolute Fourier convergence permits the exact alias expansion. For
`K_N>=2N+1`, its nonzero aliases obey


$$
\begin{aligned}
\|I_{N,m}-T_N\|_\infty
&\le\sum_{|p|\le N}|\widehat w_p|
       \sum_{v\ne0}|\widehat f_{p+vK_N}|\\
&\le210 C_N K_N^{-4/3}\le1/8.
\end{aligned}
\tag{CF24}
$$


For the explicit middle constant, use
`|p+vK_N| >= (|v|-1/2)K_N` and
`sum_{v>=1}(v-1/2)^(-4/3)<7`; the latter follows by bounding the first
term and the decreasing tail integral. Thus no limiting infinite-arm
array is used in the theorem.

Since `C_N` is proportional to `N^(7/3)`,
`K_N <= C_K N^(7/4)` for an absolute constant. The weights depend on `m`
through exact finite-arm Fourier coefficients, but `K_N`, `C_N`, and all
displayed approximation constants can be the same for every `m>=2`.

## 6. Thresholds are attained as strict-stability suprema

This step is required because the critical one-arm state itself is not
internally strict at its cusp. It is not legitimate simply to call the
entire critical response strictly stable.

There are finitely many exceptional phases `t_l+pi mod 2pi`. At all other
phases every arm is internally strictly stable. Completion of squares in
the full Hessian gives its terminal Schur complement `I_{N,m}'(phi)`.
Thus, at every regular phase,


$$
\text{full strict stability}\quad\Longleftrightarrow\quad
 I_{N,m}'(\phi)>0.
\tag{CF25}
$$


At an exceptional phase at least one positive-weight term has the downward
cusp (CF5). Every other term is either analytic there or has a cusp with the
same negative sign. Consequently the total response is strictly decreasing
on a sufficiently small punctured neighborhood on both sides. An exceptional
phase is therefore neither a local maximum nor a local minimum.

On every open interval between successive exceptional phases the total
response is analytic and cannot be constant: a constant analytic response
would have zero derivative throughout the interval, contradicting its
derivative tending to minus infinity at either adjacent cusp. Hence each
regular maximum is approached from its left by points with strictly positive
derivative, and each regular minimum is approached from its right by such
points. This is the ordinary finite-order Taylor expansion at an extremum of
a nonconstant real-analytic function.

The response is continuous on the circle, so it has a global maximum and
minimum. The preceding argument proves exactly


$$
A=\max_\phi I_{N,m}(\phi),
\qquad B=-\min_\phi I_{N,m}(\phi)
\tag{CF26}
$$


as suprema over **strictly stable full-network** states. The extrema
themselves need not have positive-definite Hessians. There are no additional
internally strict branches that could enlarge these thresholds, by the
unique-response classification in Section 2.

## 7. Finish of the construction and scope of the gain

Equation (CF24) and the exact Fejer extrema imply


$$
N-1/8\le A\le N+1/8,
\qquad7/8\le B\le9/8.
\tag{CF27}
$$


In particular `A>=B>0` for `N>=3`, and


$$
\frac1N\le\frac{2B}{A+B}\le\frac3N.
$$


Together with `S=C_N`, this gives (CF1), with constants independent of both
`m` and `N`. Each arm has exact coupling sum `a_l(1+m^2)`. Summation proves
(CF2), completing the proof.

For fixed `m>=2`, the entire near-ideal sequence has one and the same exact
budget ratio `1+m^2`; its arm length remains fixed. For any sequence
`m(N)->infinity`,


$$
\frac E{S n_*^2}
=\frac{1+(n_*-1)^2}{n_*^2}\longrightarrow1.
$$


This is a controlled construction within the original physical graph
architecture and full-stability definition. It does not use pinned internal
phases, negative couplings, inductive idealizations, or a change from the
all-state envelope to a selected component. It does use freely chosen
positive couplings and offsets and has no claimed uniform stability margin
against perturbations, temperature, or sweep rate.

### 7.1 Rational strengths preserve the exact critical budget

The same conclusions hold with every junction strength a positive rational
number. This is a realization refinement, not a new primary originality claim.

For fixed $m,N$, choose positive rationals $\widetilde a_l$ with
$\sum_l|\widetilde a_l-a_l|\le1/16$, and make each arm's strong junctions
exactly $m\widetilde a_l$. Such approximations exist because the set of
arms is finite and all original weights are positive. Since $|f_m|\le1$,
the total response changes uniformly by at most $1/16$. It remains within
$3/16$ of the same Fejer target, with


$$
N-3/16\le\widetilde A\le N+3/16,\qquad
13/16\le\widetilde B\le19/16,\qquad
C_N-1/16\le\widetilde S\le C_N+1/16.
$$


For $N\ge3$, these inequalities retain
$1/N\le2\widetilde B/(\widetilde A+\widetilde B)\le3/N$ and
$\widetilde A/\widetilde S=\Theta(N^{-4/3})$.
The strict-stability argument is unchanged because every weight stays positive.
Most significantly,


$$
\widetilde E/\widetilde S=1+m^2
$$


still holds exactly. The offsets remain the specified rational multiples
$2\pi l/K_N$; no robustness against arbitrary ratio perturbations is inferred.


# Part III. Quantitative near-optimal architecture rigidity

## 1. Model and dimensionless variables

Use the inherited full sinusoidal series-parallel model. Every arm has at least n >= 2 junctions; n is the minimum actual arm length. Let m=n-1, and let arm k have m_k+1 junctions. Choose one junction of minimum strength a_k, and index all other strengths by j=1,...,m_k. Ties are allowed. Put


$$
w_k=a_k/S,\qquad S=\sum_k a_k,\qquad
 r_{kj}=a_k/A_{kj}\in(0,1],\qquad
 \rho_k=\sum_{j=1}^{m_k}r_{kj}>0,\qquad
 x_k=m_k/m\ge1.
$$


Define the normalized within-arm reciprocal strengths and their dispersion by


$$
q_{kj}=\frac{m_k r_{kj}}{\rho_k},\quad
 \frac1{m_k}\sum_j q_{kj}=1,\qquad
 V_k=\frac1{m_k}\sum_j\frac{(q_{kj}-1)^2}{q_{kj}}\ge0.
$$


Let A >= B > 0 be the complete stable-existence directional thresholds, eta=(A-B)/(A+B), delta=1-eta, and sigma=B/S. These variables refer to the union of all strictly stable states. They do not describe a selected metastable component or measured stochastic switching currents.

The new single-arm mean lemma implies


$$
\sum_k w_k\min\{(\rho_k-1)_+,1\}^2\le8\pi\sigma. \tag{BR0}
$$


Indeed the weighted sum of the normalized positive internal-envelope means is at most B/S. Write t=sqrt(8 pi sigma). The inherited full-envelope estimate also gives, for eta >= 1/2,


$$
\sigma\le2\pi\delta^2,\qquad t\le4\pi\delta. \tag{BR1}
$$


The exact cancellation in this conversion is useful: B/S=(A/S)delta/(2-delta), while A/S <= 2 pi delta(2-delta).

## 2. Exact nonnegative defect decomposition

Define four dimensionless defects:


$$
D_+=\sum_k w_k(1-\rho_k^{-1})_+,\qquad
 D_-=\sum_k w_k(\rho_k^{-1}-1)_+,
$$


$$
D_{\rm len}=\sum_k w_k\frac{x_k^2-1}{\rho_k},\qquad
 D_{\rm shape}=\sum_k w_k\frac{x_k^2V_k}{\rho_k}.
$$


All four are nonnegative. The complete coupling budget obeys the exact identity


$$
\boxed{\frac{E/S-1}{m^2}=1+D_- -D_+ +D_{\rm len}+D_{\rm shape}.} \tag{BR2}
$$


**Proof.** Since the average q is one, the elementary identity


$$
\frac1q-1=\frac{(q-1)^2}{q}-(q-1)
$$


gives (1/m_k) sum_j 1/q_kj = 1+V_k. Consequently


$$
\frac{E_k}{a_k}
 =1+\sum_j\frac1{r_{kj}}
 =1+\frac{m_k^2}{\rho_k}(1+V_k).
$$


Multiply by w_k, sum, divide the nonconstant term by m^2, and split rho^{-1}-1 into its positive and negative parts. This proves (BR2), including repeated minima and unequal arm lengths.

Furthermore (1-rho^{-1})_+ <= min((rho-1)_+,1). Weighted Cauchy-Schwarz and (BR0), with sum w_k=1, give


$$
\boxed{D_+\le t.} \tag{BR3}
$$


## 3. Quantitative rigidity theorem

Suppose epsilon >= 0 and


$$
E/S\le 1+m^2(1+\varepsilon).
$$


Then


$$
\boxed{D_-+D_{\rm len}+D_{\rm shape}\le\varepsilon+t,\qquad D_+\le t.} \tag{BR4}
$$


In particular, for eta >= 1/2 one may replace t by 4 pi delta. Thus every sequence whose efficiency tends to one and whose budget approaches the minimum from above must have all three nonnegative structural defects tending to zero. This conclusion is weighted by bottleneck strength, not by the number of arms.

**Proof.** Substitute the budget bound in (BR2), rearrange, and apply (BR3). No compactness or unproved convergence of an optimizing array is needed.

### Explicit exceptional-weight bounds

For 0< h<1 the total bottleneck weight of arms with rho_k <= 1-h is at most


$$
\frac{1-h}{h}(\varepsilon+t), \tag{BR5}
$$


because rho^{-1}-1 >= h/(1-h) on that set. The weight of arms with rho_k >= 1+h is at most either of the valid bounds


$$
\frac{1+h}{h}\,t,
 \qquad \frac{8\pi\sigma}{\min(h,1)^2}. \tag{BR6}
$$


The first follows from D_+; the second follows directly from (BR0). For h>0, the weight of arms having x_k >= 1+h and rho_k <= 2 is at most


$$
\frac{2(\varepsilon+t)}{(1+h)^2-1}. \tag{BR7}
$$


For v>0, the weight of arms having V_k >= v and rho_k <= 2 is at most


$$
\frac{2(\varepsilon+t)}v. \tag{BR8}
$$


These are just lower bounds on the summands in D_len and D_shape. The omitted set rho_k>2 has weight at most 8 pi sigma by (BR0). Together these bounds imply concentration of rho at one, relative arm lengths at the minimum, and normalized within-arm reciprocal strengths at equality in Cauchy-Schwarz. For fixed n, relative-length concentration implies concentration on actual length n, since lengths are integers. When n grows, only relative-length concentration is asserted.

## 4. The architecture selected by the limiting equality

For an arm with m_k=m, rho=1 and V=0, every q_j equals one. Therefore r_j=1/m and the physical strengths are exactly


$$
a,\underbrace{ma,\ldots,ma}_{m\text{ strong junctions}},
\qquad E_k/a=1+m^2.
$$


For m>=2 this is the critical weak-junction/strong-chain profile used by the construction module. It is unique up to choosing the weakest junction and permuting the others among exact zero-defect profiles. For m=1 it is the equal two-junction profile. No uniqueness of an entire optimizing array, its offsets, its arm count or its synthesis weights is claimed. Finite arrays with eta<1 can have nonzero defects.

This stability statement excludes an apparent resource loophole: a mixture cannot approach the sharp near-ideal budget by hiding a positive bottleneck fraction in very long arms, strongly unequal reciprocal strengths, or subcritical rho bounded away from one. Arms of vanishing bottleneck weight are allowed and are not controlled in raw count.

## 5. What remains open

These inequalities do not identify the optimal useful-output exponent, optimal arm count, minimum noise-robust stiffness, or a stochastic lifetime. They provide the sharp-budget stability theorem from the mean lemma and exact-budget attainable family. All statements retain the original all-state threshold observable and static, no-inductance model.


# Part IV. Sharp quadratic onset of the arm mean

Fix an integer m>=2. Take one junction of strength a and m junctions of
strength a m/(1+epsilon), where epsilon>0 tends to zero. Then
rho=1+epsilon, the arm has a unique weakest junction for all sufficiently
small epsilon, and


$$
E_k/a=1+\frac{m^2}{1+\epsilon}.
$$


Let mu_epsilon be the mean upper internally stable current envelope.
Then


$$
\boxed{\frac{\mu_\epsilon}{a}
=\frac{9}{4\pi(1-m^{-2})}\epsilon^2+o(\epsilon^2).} \tag{MS1}
$$


In particular, the square in the uniform estimate
mu/a >= c min{(rho-1)_+,1}^2 cannot be replaced by any smaller positive
power with a parameter-independent positive coefficient near rho=1.

## Proof

Write c_m=1-m^{-2}>0. Near the phase theta=pi, set x=pi-theta. The
phase map and its expansion are


$$
h_\epsilon(\theta)=\theta+
m\arcsin\left(\frac{1+\epsilon}{m}\sin\theta\right),
$$


$$
h_\epsilon(\pi-x)-\pi
=\epsilon x-\frac{c_m}{6}x^3
 +O_m(\epsilon x^3+x^5).                              \tag{MS2}
$$


The differentiated expansion has an error O_m(epsilon x^2+x^4).
The sole positive-arm fold occurs at


$$
x_*=(2\epsilon/c_m)^{1/2}(1+o(1)),
\quad
\ell_\epsilon:=h_\epsilon(\pi-x_*)-\pi
=\frac{2\sqrt2}{3\sqrt{c_m}}\epsilon^{3/2}(1+o(1)).   \tag{MS3}
$$


For sufficiently small epsilon the half-range is pi+ell_epsilon<2pi.
At epsilon=0, h_0(pi/2)=pi/2+m arcsin(1/m)< pi, so the branches involved
in the overlap near pi have theta>pi/2. There are exactly two internal
stable branches in the overlap, one positive and one negative; outside
the overlap there is one. This follows from the already established
strict increase of h up to its sole fold and the winding spacing 2pi.

Let x_epsilon(y)>x_* be the stable solution to


$$
h_\epsilon(\pi-x_\epsilon(y))-\pi=y,
\quad -\ell_\epsilon\le y\le\ell_\epsilon.
$$


At the right endpoint the limiting fold value is used. It changes no
integral. Reflection of the two overlap branches and the opposite-mean
identity imply exactly


$$
\frac{\mu_\epsilon}{a}
=\frac1{2\pi}\int_0^{\ell_\epsilon}
 \{\sin x_\epsilon(y)+\sin x_\epsilon(-y)\}\,dy.       \tag{MS4}
$$


For clarity, on phi in [pi-ell_epsilon,pi], the upper branch current is
a sin x_epsilon(phi-pi), and the lower current is
-a sin x_epsilon(pi-phi). Integrating their gap over this interval and
its reflected copy, and dividing by 4pi, gives (MS4). No unstable
middle root is used.

Rescale


$$
x=\sqrt{\epsilon/c_m}\,z,
\qquad y=\epsilon^{3/2}c_m^{-1/2}v.
$$


Equation (MS2), uniformly with its derivative on bounded z sets, becomes


$$
v=g(z)+o(1),\qquad g(z)=z-z^3/6.
$$


The stable branch is z>=sqrt(2). Its fold value is
v_*=2sqrt(2)/3. On 0<=v<=v_*, the two limiting roots appearing in
(MS4) are the stable roots z(v) and z(-v). They lie in the compact
interval [sqrt(2),2sqrt(2)]. Their convergence follows uniformly from
monotonicity of the stable branch and uniform convergence to g; at the
fold this uses continuity of the inverse on its closed range, not a
false bound on its derivative. The roots remain uniformly bounded and
the integration endpoint converges to v_*, so dominated convergence
applies. Consequently


$$
\frac{\mu_\epsilon}{a}
=\frac{\epsilon^2}{2\pi c_m}
\int_0^{v_*}\{z(v)+z(-v)\}\,dv+o(\epsilon^2).         \tag{MS5}
$$


The limiting integral is elementary. Since g(sqrt(6))=0,
g(sqrt(2))=v_* and g(2sqrt(2))=-v_*,


$$
\int_0^{v_*}z(v)\,dv
=\int_{\sqrt6}^{\sqrt2}z(1-z^2/2)\,dz=2,
$$


$$
\int_0^{v_*}z(-v)\,dv
=\int_{\sqrt6}^{2\sqrt2}z(z^2/2-1)\,dz=5/2.
$$


Their sum is 9/2. Substitution in (MS5) proves (MS1).

## Interpretation and scope

The coupling deficit below the critical single-arm profile is linear:


$$
[1+m^2]-E_k/a=m^2\epsilon+O_m(\epsilon^2).
$$


The associated unavoidable positive envelope mean is quadratic. This
explains the square-root reverse-current term in the new resource
obstruction at the arm level. It does not by itself prove optimality of
the complete-array efficiency gap, because the array's positive and
negative thresholds impose further common-phase constraints. The
statement is for fixed m; no uniform error in m is asserted here.


# Part V. The inherited two-junction endpoint

This supplies the n=2 endpoint of the complete fixed-length budget statement. Two-junction Fourier engineering and near-ideal attainability are inherited prior mechanisms, not claimed as new here. The new critical-budget converse and structural rigidity concern arbitrary heterogeneous arrays.

For a series arm of two equal sinusoidal junctions of strength a, its unique internally strictly stable response on regular phases is a f_1(phi), where


$$
f_1(\phi)=\sin(\phi/2),\qquad -\pi<\phi<\pi,
$$


extended periodically with a downward jump at pi. At the cut phase there is no internally strictly stable state, and one-sided limiting values define the threshold suprema. At every regular phase both cosines are positive and f_1'=(1/2)cos(phi/2)>0. Each arm has E_k/a=2.

Direct integration gives its sine coefficients


$$
s_j=\frac{2}{\pi}\int_0^\pi\sin(\phi/2)\sin(j\phi)\,d\phi
 =\frac{(-1)^{j+1}2j}{\pi(j^2-1/4)}\ne0. \tag{T2.1}
$$


Fix N>=3 and let alpha_j=2(1-j/(N+1)). The Fejer polynomial


$$
P_N(\phi)=\sum_{j=1}^N\alpha_j\cos(j\phi)
$$


has maximum N, minimum -1 and zero average. Define


$$
C_N=2\sum_{j=1}^N\left|\frac{2\alpha_j}{s_j}\right|,
 \qquad w_N(t)=C_N-\sum_{j=1}^N\frac{2\alpha_j}{s_j}\sin(jt).
$$


Then w_N>=C_N/2>0, its average is C_N, and Fourier orthogonality gives


$$
\frac1{2\pi}\int_0^{2\pi}w_N(t)f_1(\phi-t)\,dt=P_N(\phi).
 \tag{T2.2}
$$


The explicit coefficients imply C_N=Theta(N^2). The variation in t of the integrand is uniformly O(N^3): the product-variation bound uses Var(f_1)=4, ||f_1||_infinity<=1, ||w_N||_infinity<=3C_N/2, and Var(w_N)<=2 pi sum_j j|2alpha_j/s_j|=O(N^3). A uniform K-point Riemann rule has error at most its variation divided by K. This follows on each mesh interval by bounding the difference between the sampled value and its interval average by that interval's variation, and then summing. The argument works for either one-sided representative at each jump.

Choose K>N with K=O(N^3) and a sufficiently large absolute prefactor so that the error is at most 1/4 for every phi. The finite positive physical array uses offsets t_l=2 pi l/K and bottleneck strengths a_l=w_N(t_l)/K. It has exactly


$$
S=C_N,\qquad E=2S.
$$


The discrete terminal response differs uniformly from P_N by at most 1/4, in both one-sided senses. On every regular interval every arm has positive internal and terminal curvature, so every point is fully strictly stable. The threshold suprema therefore satisfy


$$
N-\tfrac14\le A\le N+\tfrac14,\qquad
 \tfrac34\le B\le\tfrac54.
$$


Thus delta=2B/(A+B) satisfies 1/N<=delta<=3/N, and A/S=Theta(N^{-1})=Theta(delta). All strengths are strictly positive and the array is finite for each N. The ideal value eta=1 is never asserted for a finite array. Since every two-or-more-junction array has E/S>=2, this recovers the exact n=2 critical budget Qcrit(2)=2. The construction is consistent with the known two-junction microscopic-arm mechanism.


# Sources for the new results and complete-proof dependency map

The references below supplement the predecessor's complete bibliography. Source-access limitations and the newest unpublished comparisons are recorded in the accompanying source audit.

- **FRATTINI17.** N. E. Frattini, U. Vool, S. Shankar, A. Narla, K. M. Sliwa and M. H. Devoret, “3-wave mixing Josephson dipole element,” *Applied Physics Letters* **110**, 222603 (2017). DOI: [10.1063/1.4984142](https://doi.org/10.1063/1.4984142). The SNAIL potential and single-arm mechanism are prior work.
- **FRATTINI21.** N. E. Frattini, Yale doctoral thesis (2021), §§2.1 and 3.3, [author-institution PDF](https://bpb-us-w2.wpmucdn.com/campuspress.yale.edu/dist/2/3627/files/2023/07/Frattini_thesis.pdf). The critical $\alpha=1/m$ discussion is used for attribution, not as a substitute for the full-network proof.
- **HC22.** R. Haenel and O. Can, “Superconducting diode from flux biased Josephson junction arrays,” [arXiv:2212.02657](https://arxiv.org/abs/2212.02657) (2022).
- **BBFA23.** A. M. Bozkurt, J. Brookman, V. Fatemi and A. R. Akhmerov, “Double-Fourier engineering of Josephson energy-phase relationships applied to diodes,” *SciPost Physics* **15**, 204 (2023). DOI: [10.21468/SciPostPhys.15.5.204](https://doi.org/10.21468/SciPostPhys.15.5.204).
- **SLS22.** R. Seoane Souto, M. Leijnse and C. Schrade, “Josephson Diode Effect in Supercurrent Interferometers,” *Physical Review Letters* **129**, 267702 (2022). DOI: [10.1103/PhysRevLett.129.267702](https://doi.org/10.1103/PhysRevLett.129.267702).
- **HOS26.** P. Hosur, “Thermodynamic constraints on perfect equilibrium superconducting diodes,” *Physical Review B* **114**, L020505 (2026). DOI: [10.1103/p9rp-wc9d](https://doi.org/10.1103/p9rp-wc9d).

The concurrent microscopic-arm companion study, CM2 in the predecessor bibliography, has an additional unpublished Part V concerning a sharp mixed-transparency useful-current resource constant in its two-junction/short-junction class. That newer result is distinct from a fixed minimum length $n\ge3$, the coupling ratio $E/S$, and the multibranch bottleneck-weight rigidity proved here. Its current claim and access scope are included in the novelty audit. No unresolved mixed-transparency constant in that companion model is claimed as a contribution of the present paper. The older appendix is preserved as a historical proof dependency, not as a current status report for those other projects.

| New theorem or ingredient | Proof section | Inherited dependency in the complete appendix |
|---|---|---|
| A3, finite budget obstruction | N1–N13 | Full internal-arm classification; opposite means; recovery of all-state thresholds; R1/R2 envelope bound |
| A1/A2, exact critical budget | N14–N16 plus CF1–CF27 and T2.1–T2.2 | Model, full-Hessian Schur criterion, elementary Fourier uniqueness |
| A4, fixed finite length construction | CF3–CF27; CF16a–d supplies every Fourier sign and explicit lower bound | Positive-copy synthesis mechanism; no limiting-kernel approximation used |
| A5, growing-length sharp coefficient | A3 and A4 | No additional asymptotic model assumption |
| A6/A7, quantitative rigidity | BR0–BR8 | N4/N9 and the inherited all-state output bound |
| Quadratic mean-penalty onset | MS1–MS5 | Exact one-arm branches, fold uniqueness, opposite means |
| n=2 endpoint | T2.1–T2.2 and variation estimate | Established two-junction synthesis mechanism |
| All previous identical-arm, disorder, ground-preparation and component results | Complete appendix below | Reproduced in full, with their original scopes and local labels |

# Appendix. Complete preserved predecessor manuscript

The following complete mathematical text is preserved from the preceding manuscript, source SHA-256
$\texttt{302b8341fb04ffb2e3d102516535c95dc8a16e8d84d2113ba0723ff1a09400ea}$.
Comparison spacing has been normalized for Markdown rendering. All earlier scientific results, assumptions, proofs, source limitations, and bounded novelty statements are preserved. Its references to “new” results and open issues belong to that earlier version. The present article's updated assertions are Theorems A–C and the explicit attribution above. Local theorem numbering restarts within each preserved part.

---

# Initialization and useful-current limits in fully stable Josephson arrays

## Abstract

Consider a finite parallel network of series arms made exclusively of conventional sinusoidal Josephson junctions with positive coupling strengths. Every internal island is free, stability means positive definiteness of the complete current-biased node Hessian, and geometric inductance is absent. Two performance questions have different answers: the extrema over all stable states, and the two endpoints of one stable component reached from a specified zero-current state. We establish quantitative limits for both questions in the same model.

For the all-state envelope, let $A\ge B>0$ be the forward and reverse thresholds, $\eta=(A-B)/(A+B)$, $S$ the sum of arm bottleneck strengths, $E$ the total junction strength, and $n_*$ the shortest arm length. When $\eta\ge1/2$, we prove


$$
\frac AS\le2\pi(1-\eta^2),\qquad
\frac EA\ge\frac{n_*^2}{2\pi(1-\eta^2)}.
$$


The argument includes multiple internally stable responses and mixed-cosine states. For unique-response arms it recovers an existing sharper one-sided area bound. An explicit positive-weight construction attains $1-\eta=\Theta(N^{-1})$ and $A/S=\Theta(N^{-4/3})$, while keeping the coefficient in $E/S=\Theta(n_*^2)$ bounded independently of efficiency. It uses $O(N^{7/4})$ arms and requires $n_*=\Omega(N^{3/2})$. This long-arm construction leaves an exponent gap relative to the universal converse; companion results already attain the linear output scale when two-junction arms are allowed.

For components of arrays whose junctions are identical within each arm, we prove the sharp phase-spread bound $\eta_{\mathcal C}\le\min\{1,2W/(\pi n_*)\}$. Initialization at a zero-bias global energy minimum therefore gives $O(n_*^{-1})$ efficiency, with a positive-output, linear-budget matching construction when arm lengths differ. If all lengths equal $n$, the exact supremum is instead $\tan^2(\pi/(2n))$. Prepared nonprincipal winding components can attain any efficiency below one at the absolute minimum coupling cost $E/S=n_*$, with nonvanishing useful output. Zero-flux examples remain reciprocal when all components are included. Exact preparation energy, coercivity and a phase-slip path quantify the deterioration of the prepared state near ideal efficiency. The results concern quasistatic equilibria; they do not identify noisy switching currents or escape lifetimes.

## 1. Model, observables and contribution

There are finitely many arms $k=1,\ldots,K$. Arm $k$ contains $n_k\ge2$ junctions, with strengths $A_{kj}>0$, phase drops $\theta_{kj}$, and fixed offset $\Phi_k$. Their constraints and energy are


$$
\sum_j\theta_{kj}\equiv\Theta-\Phi_k\pmod{2\pi},\qquad
U=-\sum_{k,j}A_{kj}\cos\theta_{kj}.
$$


At equilibrium the arm currents are $i_k=A_{kj}\sin\theta_{kj}$, and the applied current is $I=\sum_k i_k$. One reference node removes the gauge freedom. Strict stability requires positive definiteness of the Hessian of $U-I\Theta$ in all remaining node coordinates. No internal phase is externally pinned. The quantities used to measure resources are


$$
a_k=\min_j A_{kj},\quad S=\sum_k a_k,\quad
E=\sum_{k,j}A_{kj},\quad n_*=\min_k n_k,
$$



$$
R_k=\sum_j A_{kj}^{-1},\qquad H=\sum_k R_k^{-1}.
$$


Here $E$ is a coupling-strength budget, proportional to the sum of Josephson coupling energies in the chosen units. It is not dissipated energy, fabrication cost, or a noise-temperature budget. The elementary inequalities $H\le S$, $H\le E/n_*^2$, and $E\ge n_*S$ will keep these normalizations explicit.

**All-state thresholds.** $I_+^{\rm ex}$ is the supremum of $I$ over every strictly stable equilibrium; $I_-^{\rm ex}$ is the supremum of $-I$ over the same set. These definitions allow different winding components in the two directions. Reversing orientation if necessary, set $A=I_+^{\rm ex}\ge B=I_-^{\rm ex}>0$, $\eta_{\rm ex}=(A-B)/(A+B)$, and $P=A/S$.

**Prepared-component thresholds.** Fix one strictly stable zero-current state. Let $\mathcal C$ be its maximal connected component in the complete stable equilibrium set, including the current coordinate. Its directional thresholds $I_\pm^{\mathcal C}$ are the two current suprema within that component, and $\eta_{\mathcal C}=|I_+^{\mathcal C}-I_-^{\mathcal C}|/(I_+^{\mathcal C}+I_-^{\mathcal C})$. Both polarities begin at the same specified state. Lemma C0 proves that such a component is a graph over an open current interval. These are no-jump quasistatic continuation thresholds. They need not be the experimental currents at which sustained voltage first appears.

**Ground preparation.** This additional restriction selects the initial zero-current state by globally minimizing the unbiased energy once. Subsequent bias follows its stable component. Re-minimizing all internal winding sectors at every phase is a different protocol.

The earlier cumulative analysis, reproduced in Part VI, established the internal and full-Hessian criteria, exact identical-arm envelopes, fixed-efficiency heterogeneous quadratic resource bounds, bounded-contrast limits, and feasibility for every fixed efficiency below one. Those results remain part of the present work. The new contribution resolves two remaining issues: how useful output and resources behave as the full-envelope efficiency tends to one, and how changing the allowed initialization changes the resource law.

### 1.1 Quantitative map

| Observable and assumptions | New conclusion | Attainability and scope |
|---|---|---|
| Full stable-existence envelope; arbitrary heterogeneous arms; $\eta_{\rm ex}\ge1/2$ | $P\le2\pi(1-\eta_{\rm ex}^2)$, $E/A\ge n_*^2/[2\pi(1-\eta_{\rm ex}^2)]$ | Universal converse; the physical constant is not claimed optimal. |
| Full envelope; unique internally stable response per arm | The same inequalities with $\pi$ in place of $2\pi$, for every $0\le\eta_{\rm ex}<1$ | An existing scalar bound, recovered here; the positive construction lies in this subclass. |
| Full envelope; explicit finite positive construction | $P=\Theta((1-\eta_{\rm ex})^{4/3})$, $E/S=\Theta(n_*^2)$ with a uniform coefficient | $K=O((1-\eta_{\rm ex})^{-7/4})$, $n_*=\Omega((1-\eta_{\rm ex})^{-3/2})$; this long-arm construction does not match the converse. |
| One component; identical junctions within each arm; lift-center spread $W$ | $\eta_{\mathcal C}\le\min\{1,2W/(\pi n_*)\}$ | Coefficient $2/\pi$ is sharp in the nontrivial range. |
| Ground preparation; identical junctions within each arm; arbitrary lengths | $\eta_{\mathcal C}\le\min\{1,4/n_*\}$ | A two-arm $n,2n$ family has $\eta_{\mathcal C}=\Theta(n^{-1})$, positive limiting output and $E/S=\Theta(n)$. |
| Ground preparation; identical junctions within each arm; common length $n$ | $\sup\eta_{\mathcal C}=\tan^2(\pi/(2n))$ | Explicit ground-state family approaches the exact supremum. |
| Specified metastable winding; two identical-within-arm series arms | Any $0<\eta_{\mathcal C}<1$ at $E/S=n$, with $P_{\mathcal C}>0$ | Exact zero-flux family; the complete circuit remains reciprocal. |

Thus $n^{-2}$, $n^{-1}$, and order-one efficiencies arise under different initialization requirements in one fixed architecture. The equal-length restriction is substantive. The component resource law is linear and reaches the absolute lower bound; it cannot be inferred from an all-state quadratic obstruction. Conversely, favorable component performance does not evade the all-state useful-output collapse theorem.

### 1.2 Relation to published work

Full network stability is an established starting point [BS98], and series-array phase states and energy barriers have a substantial history [LEW91, LEW92, LEWA91, AL02]. Their existence is not claimed as an original contribution here. The closest modern comparisons concern exactly which current is being optimized. Steiner et al. distinguish supported supercurrent, switching and retrapping [STM23]. Sickinger et al. directly investigate different escape thresholds from a specified zero-current $\varphi$ state [SICK12]. Goldobin et al. give two-harmonic local-well formulas whose near-critical parameter limit already permits one threshold to approach zero while another remains finite [GKKB07]. The mere distinction between a local component and global response, and the mere possibility of nearly ideal local asymmetry, are therefore prior concepts.

Hosur's equilibrium constraints minimize internal variables at each phase and take current extrema over the full relevant phase domain; the paper explicitly discusses metastable and phase-constrained exceptions [HOS26]. Our component results neither contradict those constraints nor establish a new exemption principle. They give an exact initialization-dependent length, output and budget classification for a network of positive sinusoidal elements with all internal modes retained. The full-envelope converse addresses a separate object: all internally stable branches, including locally metastable ones. Its upper and lower internal envelopes need not individually have zero mean. Proving their downward-jump structure and recovering the true full-Hessian current extrema are essential to the bound.

Positive shifted-copy synthesis, Josephson waveform engineering and the use of Fejer-type targets are also inherited mechanisms [HC22, BBFA23; Part VI]. The construction in Part II contributes quantitative control near the singular response limit: a uniform quadratic-budget coefficient, polynomial useful output, and polynomial counts of arms and junctions. It does not claim an optimal synthesis or matching universal exponent. The component construction uses winding memory, a broader phenomenon with existing experimental precedents [GK22, CHEN24]. Its novelty claim is confined to the displayed formulas and joint resource classification.

Published physics comparators include *Physical Review Letters* **129**, 267702 [SLS22], **130**, 177002 [STM23], **109**, 107002 [SICK12], and *Physical Review X* **15**, 011021 [BAN25]. They set concrete comparison questions: control of the same prepared state, an unambiguous observable, realizable positive elements, useful output, complete internal stability, and connection to measurable dynamics. This manuscript resolves the stated static mathematical questions; it leaves stochastic switching and finite-inductance experiments open. Detailed source access and theorem-level distinctions are recorded in the accompanying novelty audit. In particular, original full text for LEW91, LEW92 and AL02 was not obtained; no exhaustive exclusion of all historical formulas is asserted.

### 1.3 Companion results and revised attribution

Three unpublished companion studies already contain the single-response one-sided area inequality [CM1, CM2, CM3]. For a continuous zero-mean response with $I'\le H$, a backward triangle below $I+B$ gives $2\pi B\ge(A+B)^2/(2H)$, exactly the bound R3 below. Their equivalent phase-range and inductive formulations do not become different mathematical results after renormalization. We therefore retain a self-contained proof of R3 as a dependency, without claiming it as a new scalar theorem or a new short-arm obstruction.

The positive microscopic-arm study [CM2, R0 and B2.3/B7] also includes the known two-sinusoidal-junction realization. Its energy is


$$
-\sqrt{A_1^2+A_2^2+2A_1A_2\cos\phi}
=-(A_1+A_2)\sqrt{1-\tau\sin^2(\phi/2)},\quad
\tau=\frac{4A_1A_2}{(A_1+A_2)^2}.
$$


Consequently the same derivative budget is $A_1A_2/(A_1+A_2)=1/R$. The single-response two-junction case of our useful-output estimate is already implied there. Moreover, its common-transparency finite-arm construction [CM2, B3.1/B6], after converting its kernel coefficient to the physical energy budget, has $E/A\sim1/(2r)$ and $S/E\to1/2$, with $r=B/A\downarrow0$. Thus $P\sim4r$: the linear useful-output exponent is already attainable within the full model if all arms may have length two. The overall existence of such a linear-output physical construction is not an open question here.

The remaining distinction in Part I is the extension to all internally stable branches of arbitrary heterogeneous series arms, where upper and lower envelopes differ and have opposite, generally nonzero means. Part II concerns a different joint regime: arbitrarily long arms, a quadratic energy-budget coefficient bounded independently of efficiency, and explicit polynomial length and arm counts. Its $4/3$ rate does not establish the best rate in that long-arm regime. The phase-spread, minimum-energy initialization and prepared-component theorems in Parts III and IV concern state selection and maximal stable components, not the single-valued microscopic response optimized by those companion studies. Shared Fejer synthesis, alias estimates and positive resource normalization are excluded from the originality claim. Their being unpublished does not permit counting equivalent results as new contributions.

## 2. Reading guide and provenance of proofs

Part I proves the full multibranch near-ideal converse, including its one-sided envelope area inequality. Part II supplies the quantitative positive construction. Part III proves the phase-spread and ground-preparation frontiers. Part IV gives the exact prepared-component family, resource separation and fragility calculations. Part V states the remaining scientific boundaries and sources. Part VI preserves the complete previous manuscript and its proofs, including the original identical-arm study. References inside Part VI retain their original local numbering. New results use R labels for the converse, Q labels for the construction, G labels for ground preparation, and C labels for prepared components.

All universal claims are justified analytically. The accompanying code independently evaluates finite examples, assembles node Hessians, checks extrema and records approximation errors. Numerical checks are reproducibility evidence for those finite instances; they do not replace a proof over arbitrary arrays or all asymptotic parameters. No Lean theorem has been compiled as part of this manuscript.

# Part I. The complete all-state near-ideal converse

## R1. Theorem and scope

Consider any finite array in the predecessor's full heterogeneous model:
finite parallel arms, each containing at least two conventional sinusoidal
junctions of positive strength; all internal islands free; arbitrary fixed
offsets; no geometric inductance; strict stability of the complete
current-biased Hessian. Assume both all-state directional thresholds are
positive. Reverse the orientation if necessary and put


$$
A=I_+^{\rm ex}\ge B=I_-^{\rm ex}>0,\quad
 \eta=\frac{A-B}{A+B},\quad P=\frac A S,\quad
 H=\sum_k\left(\sum_j A_{kj}^{-1}\right)^{-1}.
$$


Then the following universal estimate holds:


$$
H\ge
 \begin{cases}
 \displaystyle\frac{2A\eta}{\pi(1+\eta)},&0\le\eta\le\tfrac12,\\[5pt]
 \displaystyle\frac{A}{2\pi(1-\eta^2)},&\tfrac12\le\eta<1.
 \end{cases} \tag{R1}
$$


In particular, in the near-ideal regime $\eta\ge1/2$,


$$
\boxed{P\le2\pi(1-\eta^2)},\qquad
 \boxed{\frac E A\ge\frac{n_*^2}{2\pi(1-\eta^2)}},\qquad
 \boxed{\frac E S\ge\frac{n_*^2P}{2\pi(1-\eta^2)}}. \tag{R2}
$$


The first bound also has the elementary bound $P\le1$. The constant
$2\pi$ is not claimed optimal for physical arrays. The consequence
$P=O(1-\eta)$ is universal: a sequence whose **complete all-state**
efficiency tends to one cannot retain a fixed positive fraction of total
bottleneck current. Increasing the coupling budget cannot evade this
particular obstruction. The second inequality quantifies coupling cost per
useful forward current, unlike the predecessor's fixed-efficiency
$E/S=\Omega(n_*^2)$ statement.

If every arm has a globally unique internally strictly stable response at
every terminal phase, the sharper estimate


$$
H\ge\frac{A}{\pi(1-\eta^2)},\quad
 P\le\pi(1-\eta^2),\quad
 \frac E A\ge\frac{n_*^2}{\pi(1-\eta^2)} \tag{R3}
$$


holds for the entire range $0\le\eta<1$. This subclass includes every
array constructed in the predecessor's Theorem 8.

These are existence-envelope theorems. They do not apply to the two
thresholds of one prescribed stable component. They make no assertion
about switching, noise, retrapping, phase-slip dynamics or optimal physical
construction constants. No matching near-ideal circuit construction is
claimed here.

## 2. Complete one-arm internal branches

Suppress the arm index and its offset. Let $a=\min_j A_j$,
$R=\sum_j A_j^{-1}$. The predecessor's Lemma 1 is used with its full
mixed-cosine allowance, rather than replacing it by an all-positive
condition.

### 2.1 Several weakest junctions

If the minimum strength occurs at least twice, every internally strictly
stable state has all cosines positive. The phase-current map


$$
T(i)=\sum_j\arcsin(i/A_j),\quad -a< i< a
$$


is strictly increasing from $-L$ to $L$, where
$L=\sum_j\arcsin(a/A_j)\ge\pi$. All internally strict states are
the translates of this single increasing branch by multiples of $2\pi$.
At a branch birth its limiting current is $-a$, and at a branch death
its limiting current is $+a$. If $L=\pi$, the exceptional terminal
phase has no internally strict state; one-sided values suffice below.

### 2.2 A unique weakest junction

Put $r_j=a/A_j<1$ for the other junctions and
$\rho=\sum_{j\ne h}r_j$. Every internally strict state is described by


$$
h(\theta)=\theta+\sum_{j\ne h}\arcsin(r_j\sin\theta),\quad
 i=a\sin\theta,\quad h'(\theta)>0.
$$


If $\rho<1$, $h'>0$ everywhere and there is one smooth periodic
response. If $\rho=1$, the same increasing map has the sole excluded
internal degeneracy $\theta=\pi\pmod{2\pi}$; its response extends
continuously across that phase. These assertions follow from


$$
\sum_j\frac{r_j|\cos\theta|}
 {\sqrt{1-r_j^2\sin^2\theta}}\le\rho,
$$


with strict inequality away from $\sin\theta=0$ when $\rho=1$.

If $\rho>1$, the predecessor's decreasing function (2.4) gives a
unique $\theta_*\in(\pi/2,\pi)$ such that the internally stable
lift is $-\theta_*<\theta<\theta_*$. Its phase image is
$-L,L$, where $L=h(\theta_*)>\pi$. Indeed $h(\pi)=\pi$,
and $h'<0$ on $(\theta_*,\pi)$. The limiting birth and death
currents are respectively $-i_*$ and $+i_*$, with
$i_*=a\sin\theta_*>0$. All other stable branches are translates.

Thus at every phase outside a finite exceptional set the arm has finitely
many internally stable currents. Define their maximum $u(\phi)$ and
minimum $\ell(\phi)$, using their right-continuous periodic
representatives at exceptional phases. All envelope suprema below include
one-sided limiting values through regular phases; the choice of a point
value at an exceptional phase changes neither these suprema nor any
integral. Actual internally strict states at an exceptional phase extend
locally by the implicit-function theorem and cannot create isolated
extra current values.

## 3. Three envelope facts

### Lemma R-A: common one-sided slope bound

For every smooth internal branch its terminal curvature is at most
$1/R$. If all cosine weights are positive, this is


$$
c=\left(\sum_j(A_j\cos\theta_j)^{-1}\right)^{-1}
 \le\left(\sum_jA_j^{-1}\right)^{-1}.
$$


At the one allowed zero weight the curvature is zero. On a mixed branch
the weak cosine is negative and $h'>0$, so the curvature is negative.
This proves the assertion in every internally strict case.

Both $u$ and $\ell$ have only **downward** jumps in the direction
of increasing $\phi$. For repeated weakest junctions this is immediate
from the birth/death currents $-a,+a$. For a unique weakest junction
with $\rho>1$, a newly appearing branch has current $-i_*$.
At the same phase $-L\pmod{2\pi}$, an existing branch has a
representative $t\in[0,L)$, hence nonnegative current: choose the
smallest nonnegative representative of $-L$, which is less than
$L$ because $L>\pi$. Therefore a birth cannot raise the upper
envelope. Similarly, at a death phase $L\pmod{2\pi}$, there is an
existing nonpositive-current branch, so losing the $+i_*$ branch
cannot raise the lower envelope. The remaining birth/death effects are
downward jumps or no jump. Branch crossings are continuous.

Consequently, on real periodic lifts and for $x< y$,


$$
u(y)-u(x)\le\frac{y-x}{R},\qquad
 \ell(y)-\ell(x)\le\frac{y-x}{R}. \tag{R4}
$$


Piecewise analyticity with finitely many pieces follows from the finite
branch descriptions and the algebraicity described in Lemma R-C below.
In local real unit-circle coordinate charts the equilibrium equations,
unit-circle constraints and strict internal Hessian inequalities are
real polynomial conditions. The internal response and its envelope
therefore have finite semialgebraic cell decompositions. Equivalently,
two algebraic branches are identical or have only finitely many
crossings apart from finitely many algebraic branch points; duplicate
branches can be identified. Downward jumps cause no positive contribution in the
integrated one-sided derivative inequality. If $\rho=1$, integrate
on either side of the single cusp and use its continuity.

### Lemma R-B: opposite means

Sign reversal of all phases and currents gives
$\ell(\phi)=-u(-\phi)$ for an arm with zero offset. A fixed offset
does not change either integral. Hence


$$
\int_0^{2\pi}(u+\ell)\,d\phi=0,
 \qquad\int_0^{2\pi}u\,d\phi\ge0. \tag{R5}
$$


The latter follows from $u\ge\ell$. Upper and lower envelope means
need not separately vanish; assuming they do is invalid for long
multibranch arms.

### Lemma R-C: nonzero constant current intervals are impossible

For any fixed choice of internal branches, the total current cannot equal
a nonzero constant on a nonempty open phase interval.

Here is a self-contained algebraic argument. Write $z=e^{\mathrm i\phi}$
and $z_j=e^{\mathrm i\theta_j}$. A junction of strength $A_j$
carrying arm current $i$ satisfies


$$
z_j^2-\frac{2\mathrm i i}{A_j}z_j-1=0,
 \qquad\prod_j z_j=e^{-\mathrm i\Phi}z.
$$


Each $z_j$, the product, and the arm energy are algebraic over
$\mathbb C(i)$. The phase product is nonconstant on a regular
branch. Eliminating the finitely many quadratic radicals gives a
nonzero polynomial relation between $i$ and $z$, with positive
degree in $i$; thus $i$, all $z_j$, and the arm energy are
algebraic over $\mathbb C(z)$. The total branch energy $W$ is
algebraic over the same field. This also proves the finite algebraic
piece structure used above. Strengths and flux factors are treated as
fixed complex coefficients; no rationality hypothesis is needed.

Stationarity gives $W'(\phi)=I(\phi)$. If $I=c\ne0$ on an
interval, then $W=c\phi+d$ there, and some nonzero polynomial
$Q$ would satisfy


$$
Q(e^{\mathrm i\phi},c\phi+d)=0.
$$


This is impossible. Expand $Q(z,w)=\sum_{r=0}^M q_r(w)z^r$.
The identity is an entire identity in complex $\phi$. Set
$\phi=\mathrm i t$, divide by the smallest nonzero exponential
factor, and let $t\to+\infty$. The first nonzero polynomial
$q_r(c\mathrm i t+d)$ cannot be exponentially small, whereas all
remaining terms are. This contradiction proves the lemma. The zero
constant case is allowed and is not declared strictly stable.

## 4. Internal envelopes recover the all-state thresholds

Define the array envelopes at a common terminal phase by


$$
U(\phi)=\sum_k u_k(\phi-\Phi_k),\qquad
 L(\phi)=\sum_k \ell_k(\phi-\Phi_k).
$$


Internal states of different arms can be chosen independently once the
terminal phase is fixed. At every regular phase where $U'>0$, choosing
each maximal-current branch gives a full positive-definite Hessian by
the predecessor's Schur-complement criterion. The same is true for
$L'>0$. Both envelopes have only downward jumps, obey the common
one-sided slope bound $H$, and satisfy


$$
L\le U,\qquad\int_0^{2\pi}(U+L)=0. \tag{R6}
$$


We claim


$$
A=\sup U,\qquad -B=\inf L. \tag{R7}
$$


The inequalities from actual stable currents toward these envelope
extrema are immediate. For the converse, let $M=\sup U>0$.
The envelope cannot be constant at $M$, since on each regular cell
one fixed branch combination realizes it, contradicting Lemma R-C.
For every sufficiently small $\epsilon>0$, periodicity and the
absence of upward jumps imply that an upward crossing into the band
$(M-\epsilon,M)$ occurs on a regular increasing piece (or arbitrarily
close to a regular crossing). On such a piece $U'>0$ somewhere while
the current is within $\epsilon$ of $M$. This gives full strictly
stable states approaching $M$. A plateau at the maximum causes no
problem: the increasing approach already has currents arbitrarily close
to it. The minimum of $L$, if negative, is approached analogously by
following the phase forward from its near-minimum band until an upward
exit. A wholly constant negative lower envelope is again excluded by
Lemma R-C. Thus (R7) holds with strict-stability suprema, not with an
assertion that the extremizers themselves have positive Hessian.

An alternative elementary formulation of the crossing step is to
partition the circle into its finitely many analytic cells, note that
positive current increase cannot occur at the downward jumps, and use
the intermediate value theorem inside a nonconstant analytic cell.

## 5. A periodic envelope area inequality

Let the period be $T$, and suppose envelopes satisfy (R6), (R7),
and the one-sided slope bound $H$. Since $L\ge-B$,


$$
U\ge-B,\qquad \int_0^T U=-\int_0^T L\le TB.
$$


Approach a maximum phase of $U$. The backward slope inequality gives
$U(\phi-s)\ge A-Hs$ for $0\le s\le T$; the supremal endpoint
case follows by taking a sequence of regular phases. Therefore


$$
TB\ge\int_0^T\max\{-B,A-Hs\}\,ds. \tag{R8}
$$


If $HT\le A+B$, the right side is $TA-HT^2/2$, implying
$HT\ge2(A-B)$. If $HT\ge A+B$, it is
$-TB+(A+B)^2/(2H)$, implying
$HT\ge(A+B)^2/(4B)$.

Minimizing over the two cases yields


$$
HT\ge
 \begin{cases}
 2(A-B),&A\le3B,\\
 (A+B)^2/(4B),&A\ge3B.
 \end{cases} \tag{R9}
$$


For $A>3B$, the first case is impossible, since
$2(A-B)>A+B$. For $A\le3B$, the second case gives a bound at
least $2(A-B)$, because
$(A+B)^2-8B(A-B)=(A-3B)^2\ge0$.
At $A=3B$ the two pieces agree.

Take $T=2\pi$ and substitute
$B=A(1-\eta)/(1+\eta)$. This gives (R1). Finally,


$$
H\le S,\qquad H\le E/n_*^2
$$


follow from $R_k\ge1/a_k$ and Cauchy--Schwarz, respectively;
(R2) follows. The near-ideal expression in (R1) MUST NOT be extrapolated
to all efficiencies. An equal-junction long arm has $A=B=S$ and
$H=S/n_*$, contradicting such an extrapolation for large $n_*$.

## 6. Unique-response strengthening: an existing scalar bound

The scalar inequality in this section and its two-junction physical specialization are already present in companion studies [CM1, CM2, CM3]; see Section 1.3. This proof is retained as a self-contained dependency. Here $U=L=I$, so $I$ has zero mean and obeys
$I(y)-I(x)\le H(y-x)$. Traveling from a minimum to a maximum
within one period proves $A+B\le HT$. The analogue of (R8), now
with zero integral instead of the upper bound $TB$, is


$$
0\ge-TB+\frac{(A+B)^2}{2H}.
$$


Hence $H\ge(A+B)^2/(2TB)$, yielding (R3) for $T=2\pi$.
This inequality is sharp in the relaxed class of continuous periodic
zero-mean responses with only an upper derivative bound: approximate a
profile consisting of a baseline $-B$, an increasing linear segment
of slope $H$, and an arbitrarily steep return from $A$ to $-B$.
Its positive lift above the baseline has triangular area
$(A+B)^2/(2H)$. Smoothing and a small adjustment of the baseline
approach equality. This observation does not establish sharpness in
the sinusoidal series-array realization class.

## 7. Scope of the conclusion

The nontrivial ingredients are the downward
jump classification, the algebraic no-nonzero-flat-branch lemma, and
the passage from internal extrema to strict full-Hessian thresholds.
No physical sharpness or matched near-ideal circuit synthesis follows
solely from this argument. A useful finite scalar waveform inequality
is distinct from the full multibranch result, and the distinction is
maintained throughout.

The complete-model conclusion is compatible with a strongly asymmetric
single prepared stable component at $E/S=O(n_*)$: its omitted winding
components can restore a large reverse all-state threshold.


## R2. Phase-average strengthening of the effective-strength budget

## Proposition

Let $A=I_+^{\rm ex}\ge B=I_-^{\rm ex}>0$, with all model
assumptions as in the resource theorem. Then


$$
\boxed{H\ge\frac{S-B}{\pi}},\qquad
 \boxed{H\ge\frac{2\eta}{\pi(1+\eta)}S},\qquad
 \boxed{\frac ES\ge\frac{2\eta}{\pi(1+\eta)}n_*^2}. \tag{M1}
$$


The second and third inequalities improve the predecessor Theorem 3's
coefficient by a factor of two; no optimality of this new coefficient
is asserted. The first, more informative version retains the actual
reverse useful current $B$.

## Proof

For one arm let $a=\min_jA_j$, $R=\sum_jA_j^{-1}$, and


$$
T(i)=\sum_j\arcsin(i/A_j),\quad D=T(a),\quad D\ge aR.
$$


At a regular terminal phase let $r\in(0,2\pi]$ be its backward
phase remainder from the positive saturation phase $\Phi+D$.
If $0< r<2D$, the all-positive-cosine branch solving
$T(i)=D-r$ is internally strictly stable and is an available
choice in the upper envelope. Since $T'(i)\ge R$,


$$
a-i\le r/R,\quad\text{and hence}\quad u(\phi)\ge a-r/R.
$$


If $r>2D$, then $r>2aR$, so $a-r/R<-a\le u(\phi)$.
The case $r=2D$ is the trivial limit $a-r/R\le-a$, and the
finitely many exceptional phases may be omitted from the integral.
Thus the bound holds almost everywhere. Choosing $(0,2\pi]$
rather than assigning zero at saturation also avoids confusing a
left limiting positive saturation with a downward-jumped right-continuous
envelope value. It is the almost-everywhere inequality that is used.

The remainder is uniform under uniform phase averaging, giving


$$
\overline u\ge a-\frac\pi R.
$$


The lower envelope has opposite mean. Summing over all arms and using
$L(\phi)\ge-B$, which follows from the complete threshold identity,


$$
B\ge-\overline L=\overline U
   =\sum_k\overline u_k\ge S-\pi H.
$$


This is the first claim. Since $A\le S$ and
$B=A(1-\eta)/(1+\eta)$,


$$
S-B\ge S\left(1-\frac{1-\eta}{1+\eta}\right)
       =\frac{2\eta}{1+\eta}S.
$$


Finally $E\ge n_*^2H$ is the inherited Cauchy--Schwarz budget
inequality. This proves (M1).

## Combined necessary region

With $P=A/S$, $r=(1-\eta)/(1+\eta)$, and $h=H/S$,
the near-ideal part of the combined region is


$$
\eta\ge\tfrac12:\qquad
 \max\left\{\frac{1-Pr}{\pi},\,
             \frac{P}{2\pi(1-\eta^2)}\right\}
 \le h\le1,\qquad \frac ES\ge n_*^2h.
$$


In particular every near-ideal sequence satisfies
$\liminf E/(Sn_*^2)\ge1/\pi$, as well as the useful-output
collapse $P=O(1-\eta)$. These constants are conservative bounds,
not a matched physical optimum. All conclusions concern the complete
stable-existence set and do not transfer to an initialized component.


# Part II. Quantitative positive construction

## 1. Statement

There are absolute positive constants $c_1,c_2,c_3,c_4$ with the
following property. For every integer $N\ge3$, one can choose


$$
\nu_N=1-aN^{-2/3}\in[1/2,1),\quad
 K_N\le c_1 N^{7/4},\quad
 m_0(N)\le c_2 N^{3/2},
$$


where $a>0$ is an absolute constant, and positive amplitudes and fixed
offsets for $K_N$ arms. For every integer $m\ge m_0(N)$, let each
arm consist of one weak junction of amplitude $a_\ell$ and $m$
strong junctions of amplitude $a_\ell m/\nu_N$. Then:

1. Every arm has a unique internally strictly stable response at every
   terminal phase; complete full-Hessian stable-existence thresholds are
   the extrema of the exact analytic terminal response.
2. With $\delta_N=1-\eta_{\rm ex}$,

$$
\frac1N\le\delta_N\le\frac3N,
   \qquad c_3N^{-4/3}\le\frac{I_+^{\rm ex}}S\le c_4N^{-4/3}.
   \tag{Q1}
$$

3. Exactly,

$$
\frac ES=1+\frac{m^2}{\nu_N},\qquad
   1+m^2\le\frac ES\le1+2m^2. \tag{Q2}
$$


Thus $P=\Theta(\delta_N^{4/3})$ is attained at
$E/S=\Theta(n_*^2)$, uniformly as $\delta_N\downarrow0$, provided
$n_*=m+1$ is at least a constant times $\delta_N^{-3/2}$.
The useful-current-normalized coupling cost of this family is
$E/I_+^{\rm ex}=\Theta(n_*^2\delta_N^{-4/3})$.

The universal converse in `envelope_resource_bound.md` gives
$P=O(\delta)$ and $E/I_+^{\rm ex}=\Omega(n_*^2/\delta)$.
The exponents 1 and 4/3 do not match; this document does not claim the
optimal physical near-ideal frontier. The construction is static and its
internal stability margin deteriorates with $N$. It supplies no
uniform noise tolerance, ramp-rate or switching guarantee.

## 2. Fourier coefficients at the critical response

For $0<\nu<1$, use the predecessor's response


$$
f_\nu(\phi)=\sin(h_\nu^{-1}(\phi)),\qquad
 h_\nu(\theta)=\theta+\nu\sin\theta.
$$


Its sine coefficient, already derived in the predecessor, is


$$
s_j(\nu)=\frac{2(-1)^{j+1}}{j\nu}J_j(j\nu),\qquad
 J_j(x)=\sum_{p\ge0}\frac{(-1)^p(x/2)^{j+2p}}{p!(j+p)!}.
 \tag{Q3}
$$


We prove all estimates needed here, rather than assuming an unread
special-function zero theorem.

### 2.1 Positivity below the diagonal

The absolutely convergent power series satisfies


$$
(xJ_j'(x))'=(j^2/x-x)J_j(x),\qquad x>0. \tag{Q4}
$$


This follows by termwise differentiation and coefficient comparison.
Near zero, both $J_j(x)$ and $xJ_j'(x)$ are positive. If the
first positive zero of $J_j$ were at or below $j$, the right
side of (Q4) would be nonnegative up to that zero. Thus $xJ_j'$
would remain positive and $J_j$ strictly increasing, a contradiction.
Therefore


$$
J_j(x)>0\quad(0< x\le j). \tag{Q5}
$$


The same elementary exponential expansion used in the predecessor gives


$$
J_j(x)=\frac1\pi\int_0^\pi
             \cos(j\theta-x\sin\theta)\,d\theta. \tag{Q6}
$$


### 2.2 Uniform upper bound

For $0\le\nu\le1$, let $g_\nu(\theta)=\theta-\nu\sin\theta$.
Then $g_\nu'$ is increasing on $[0,\pi]$, and


$$
g_\nu'(\theta)\ge\tfrac12(1-\cos\theta)
 \ge\theta^2/\pi^2.
$$


Split (Q6) at $b=j^{-1/3}$. The initial integral has absolute
value at most $b$. On $[b,\pi]$, integration by parts, using
the monotonicity of $g_\nu'$, bounds the integral by
$2/[jg_\nu'(b)]$. Hence, with an absolute constant $C$,


$$
|J_j(j\nu)|\le Cj^{-1/3},\qquad
 |s_j(\nu)|\le C'j^{-4/3}\quad(1/2\le\nu\le1).
 \tag{Q7}
$$


At $\nu=1$, formula (Q3) is interpreted by its continuous limit.
Only the strictly subcritical values will be physically used.

### 2.3 A uniform near-diagonal lower bound

There are absolute $a,c>0$, with $a\le1/2$, such that


$$
J_j(j\nu)\ge c j^{-1/3}
 \quad\text{whenever}\quad
 1-aj^{-2/3}\le\nu\le1,\quad j\ge1. \tag{Q8}
$$


To prove this, put $\sigma=j^{2/3}(1-\nu)$. Under
$\theta=xj^{-1/3}$, the phase obeys, on every fixed bounded
$x$-interval and uniformly for bounded nonnegative $\sigma$,


$$
j(\theta-\nu\sin\theta)
   =\sigma x+x^3/6+o(1).
$$


The preceding integration-by-parts estimate, now splitting at
$Rj^{-1/3}$, bounds the rescaled tail uniformly by
$2\pi^2/R^2$. Thus, uniformly for $\sigma$ in any fixed compact
nonnegative interval,


$$
j^{1/3}J_j\bigl(j(1-\sigma j^{-2/3})\bigr)
 \longrightarrow
 F(\sigma):=\frac1\pi\int_0^\infty
                 \cos(\sigma x+x^3/6)\,dx. \tag{Q9}
$$


The same tail bound makes $F$ continuous. At zero, substitution
$u=x^3/6$ and the standard damped Gamma integral give


$$
F(0)=\frac{6^{1/3}}{3\pi}\Gamma(1/3)\cos(\pi/6)>0.
$$


The Gamma evaluation can equivalently be obtained by inserting
$e^{-\varepsilon u}$, evaluating
$\int_0^\infty e^{-(\varepsilon-\mathrm i)u}u^{-2/3}\,du$,
and letting $\varepsilon\downarrow0$; the tail integration by
parts justifies this limit. Therefore $F$ stays positive on a
sufficiently short interval $[0,a]$. Uniform convergence proves
(Q8) for all sufficiently large $j$. For the remaining finitely
many $j$, positivity (Q5) and compactness on
$[1-aj^{-2/3},1]\subset[1/2,1]$ give a positive common lower
constant. Taking the smaller constant proves (Q8) for all $j$.

This is an existence proof of absolute constants. No concrete certified
rational values of $a,c$, or of the finite asymptotic cutoff, have been
computed here. A numerically certified implementation would additionally
have to quantify the Taylor/cutoff estimates and verify its finite
initial range; the floating-point diagnostic is not that certification.

Now set $\nu_N=1-aN^{-2/3}$. For every $1\le j\le N$,
$\nu_N\ge1-aj^{-2/3}$; hence (Q3), (Q8) imply, after renaming
the absolute constant,


$$
|s_j(\nu_N)|\ge c_0j^{-4/3},\quad 1\le j\le N. \tag{Q10}
$$


This improves on choosing $\nu=1/(N+1)$, which makes the high
coefficients extremely small. The positive synthesis itself remains
the inherited construction.

## 3. Positive weights and their resource normalization

Let the inherited Fejer target be


$$
P_N(\phi)=2\sum_{j=1}^N
     (1-j/(N+1))\cos(j\phi),
$$


with maximum $N$, minimum $-1$, and zero mean. Write
$A_j=2(1-j/(N+1))$, and define


$$
C_N=\frac8{c_0}N^{7/3},\qquad
 w_N(t)=C_N-\sum_{j=1}^N\frac{2A_j}{s_j(\nu_N)}\sin(jt).
 \tag{Q11}
$$


Since $\sum_{j=1}^Nj^{4/3}\le N^{7/3}$, (Q10) gives


$$
\|w_N-C_N\|_\infty\le C_N/2,\qquad
 w_N\ge C_N/2>0. \tag{Q12}
$$


Fourier orthogonality yields exactly


$$
(2\pi)^{-1}\int_0^{2\pi}w_N(t)f_{\nu_N}(\phi-t)\,dt
   =P_N(\phi). \tag{Q13}
$$


All weights are physical positive amplitudes; no negative-junction
strength is introduced. Their normalization is kept explicitly, so
efficiency does not conceal useful-output loss.

## 4. Quantitative finite-arm discretization

Use $K$ equally spaced offsets $t_\ell=2\pi\ell/K$ and
$a_\ell=w_N(t_\ell)/K$. If $K>N$,


$$
S=\sum_{\ell=0}^{K-1}a_\ell=C_N. \tag{Q14}
$$


Let $\widehat f_r$ and $\widehat w_p$ be complex Fourier
coefficients. By (Q7),
$|\widehat f_r|\le C|r|^{-4/3}$ for $r\ne0$, uniformly
in $N$, while
$\sum_p|\widehat w_p|\le3C_N/2$ and
$\widehat w_p=0$ for $|p|>N$.

Absolute Fourier convergence justifies the exact sampling alias formula.
The difference between
$J_K(\phi)=K^{-1}\sum_\ell w_N(t_\ell)f_{\nu_N}(\phi-t_\ell)$
and (Q13) consists only of pairs $r=p+qK$, with
$|p|\le N$ and nonzero integer $q$. If $K\ge2N+1$,


$$
\|J_K-P_N\|_\infty
 \le\sum_{|p|\le N}|\widehat w_p|
          \sum_{q\ne0}|\widehat f_{p+qK}|
 \le C''C_NK^{-4/3}. \tag{Q15}
$$


Here $|p+qK|\ge(|q|-1/2)K$, and
$\sum_{q\ge1}(q-1/2)^{-4/3}<\infty$. Therefore a sufficiently
large absolute multiple of $N^{7/4}$ for $K_N$ makes (Q15)
at most $1/8$. Integer rounding and the requirement $K_N>2N$
are absorbed in the absolute constant, uniformly for $N\ge3$.

## 5. Quantitative finite-junction approximation

The exact normalized response of an arm with $m$ strong junctions is


$$
F_{m,\nu}(\phi)=\sin(h_{m,\nu}^{-1}(\phi)),\qquad
 h_{m,\nu}(\theta)=\theta+m\arcsin((\nu/m)\sin\theta).
$$


For $m\ge2$, the elementary bound
$|\arcsin x-x|\le|x|^3/3$ for $|x|\le1/2$ gives


$$
\|h_{m,\nu}-h_\nu\|_\infty\le\frac1{3m^2}.
$$


Since $h_\nu'\ge1-\nu$ and sine is 1-Lipschitz,


$$
\|F_{m,\nu}-f_\nu\|_\infty
 \le\frac1{3m^2(1-\nu)}. \tag{Q16}
$$


Multiplying by the total positive weight and using
$1-\nu_N=aN^{-2/3}$,


$$
\left\|\sum_\ell a_\ell
              F_{m,\nu_N}(\phi-t_\ell)-J_{K_N}(\phi)\right\|_\infty
 \le\frac{C_N}{3am^2}N^{2/3}
 =\frac{8}{3ac_0}\frac{N^3}{m^2}. \tag{Q17}
$$


A sufficiently large absolute multiple of $N^{3/2}$ for $m_0(N)$
makes this at most $1/8$. Consequently the exact finite physical
response $I_m$ satisfies


$$
\|I_m-P_N\|_\infty\le1/4. \tag{Q18}
$$


No claim of a uniform derivative approximation is needed for this
all-state result. Every individual arm still has a strictly positive
internal Hessian, because $\nu_N<1$. Thus the full Hessian is
positive exactly where $I_m'>0$. The exact response is analytic,
periodic, zero-mean and nonconstant. The predecessor's extremum-approach
argument gives its all-state thresholds as its maximum and negative
minimum.

## 6. Thresholds and budgets

From (Q18),


$$
N-1/4\le A\le N+1/4,\qquad
 3/4\le B\le5/4. \tag{Q19}
$$


For $N\ge3$, these imply


$$
\frac1N\le\frac{2B}{A+B}=1-\eta_{\rm ex}\le\frac3N.
$$


Because $S=C_N=(8/c_0)N^{7/3}$, (Q19) gives
$A/S=\Theta(N^{-4/3})$ with absolute positive constants.
Each arm has total strength $a_\ell(1+m^2/\nu_N)$; summation
proves (Q2). This completes the quantitative construction.

## 7. What this adds, and what it leaves open

The inherited synthesis already proves feasibility for every fixed
target below one. The new statements keep the quadratic budget
coefficient uniform while efficiency tends to one; expose the useful
output explicitly; bound the number of arms and minimum arm length by
polynomial functions of the efficiency loss; and connect those outputs
to the all-state resource converse. Companion study [CM2] already attains the linear useful-output scale with two-junction arms. What remains open here is a matching rate within the arbitrarily long-arm, efficiency-uniform quadratic-budget regime; this construction does not determine that frontier.

The coefficient asymptotics, positivity, discretization and inverse-map
error are mathematical claims in this document, not numerical
measurements. In particular, no finite simulation proves the all-N
theorem, and no material/experimental performance follows from it.


# Part III. Ground preparation and phase-spread limits

## G1. Stable-component geometry and a winding-spread bound

Let arm k have n_k junctions of amplitude A_k, put n=min_k n_k, and select a nonempty stable lift with centers c_k. Define


$$
a=\max_k(c_k-n_k\pi/2),\qquad b=\min_k(c_k+n_k\pi/2),\qquad I(t)=\sum_k A_k\sin((t-c_k)/n_k).
$$


The full-Hessian classification in the preserved manuscript says that the maximal strictly stable component is precisely a< t< b, with I strictly increasing. Assume I(a)<0< I(b), let A=I(b), B=-I(a), and define eta_C=|A-B|/(A+B). Let W=max c_k-min c_k. Then


$$
\boxed{\eta_C\le\min\{1,\;2W/(\pi n)\}.}\tag{G1}
$$


The constant 2/pi in the nontrivial range is the best universal coefficient over all positive amplitudes and integer arm lengths with minimum n. The first term 1 is a supremal bound: every individual component satisfying both strict sign inequalities has eta_C<1.

**Proof.** Put u=a+n pi/2 and v=b-n pi/2. A shortest arm j gives u>=c_j>=v. The definitions and n_k>=n imply c_min<=v<=u<=c_max. Consequently, for d=(u-v)/2>=0 and m=(a+b)/2=(u+v)/2,


$$
0\le d\le W/2,\quad m\in[c_{\min}+d,c_{\max}-d],\quad h=(b-a)/2=n\pi/2-d>0.
$$


For each arm write x_k=(m-c_k)/n_k and y_k=h/n_k. Since [a,b] is contained in its closed positive-cosine interval, |x_k|+y_k<=pi/2 and y_k>0. Endpoint addition and subtraction yield


$$
A+B=2\sum_k A_k\cos x_k\sin y_k,\qquad A-B=2\sum_k A_k\sin x_k\cos y_k.
$$


If W<=n pi/2, then


$$
\frac{|x_k|}{y_k}\le\frac{W-d}{n\pi/2-d}\le\frac{2W}{n\pi}\le1.
$$


The middle inequality follows after multiplication by positive denominators from d(W-n pi/2)<=0. Convexity of tan on [0,pi/2) gives tan|x|/tan y<=|x|/y when 0<=|x|<=y< pi/2. At y=pi/2, x=0 and the corresponding endpoint difference is zero. Taking the absolute value term by term in A-B and comparing with the positive terms in A+B proves (G1). If W>n pi/2, the asserted bound is just eta_C<1.

For sharpness fix 0< W< n pi/2. Take two arms with centers W and 0, lengths n and N, amplitudes N^(-2) and 1, and let integer N tend to infinity. For sufficiently large N, the short arm determines both endpoints W+-n pi/2 and both directional currents are positive. Multiplying A and B by N gives respectively W+n pi/2+o(1) and n pi/2-W+o(1). Hence eta_C tends to 2W/(n pi). W=0 is attained exactly by every common-center odd response. These examples concern the coefficient, and do not claim a nonvanishing output fraction as N tends to infinity. Every center can be realized by an offset modulo 2pi and an integer phase lift. QED.

This gives the necessary geometric preparation condition W>=pi n eta_C/2. It is a condition on a selected lifted component, not on a gauge-dependent individual center: a common shift of all centers leaves W unchanged. Large W cannot by itself be converted into a universal stored-energy lower bound without controlling arm amplitudes and lengths.

## G2. Uniform vanishing for minimum-energy zero-current preparation

At any global minimum of the zero-current circuit energy, all arms use a principal constrained-energy state. Relative to the terminal phase of that minimum, its centers satisfy


$$
-\pi< c_k<\pi,\qquad\sum_k A_k\sin(-c_k/n_k)=0.
$$


That state is fully strictly stable and belongs to a unique maximal stable component. Thus every such minimum-energy prepared component obeys


$$
\boxed{\eta_C\le\min\{1,4/n\}.}\tag{G2}
$$


**Proof of the preparation premise.** For a fixed terminal phase, arm k minimizes its energy at equal phase drops d_k/n_k, where d_k is the signed principal representative of its imposed terminal drop, with |d_k|<=pi. Its constrained minimum is -n_k A_k cos(d_k/n_k). One proof minimizes the smooth arm potential on its compact constrained torus. Every minimizer is stationary. For n_k>=3 any negative cosine produces a negative internal direction unless all cosines vanish; the all-zero state has larger energy than the principal equal-phase candidate. For n_k=2 the identity cos u+cos v=2cos((u+v)/2)cos((u-v)/2) gives the same minimum directly. Among the all-positive equal-phase candidates, the one of smallest absolute total representative minimizes the energy.

The total constrained ground energy G(t) is continuous and periodic. On every smooth segment its second derivative is sum_k (A_k/n_k) cos(d_k/n_k)>0. At a cut point of one or more d_k, G' has a strictly downward jump of sum_k 2 A_k sin(pi/n_k) over those arms. A local minimum would require its left derivative<=0 and right derivative>=0, which is incompatible with a strictly downward jump. A global minimum therefore lies in a smooth segment, has G'=0, and every |d_k|< pi. All cosines are positive and the complete node Hessian is positive definite. Taking c_k=-d_k gives the premise. Apply G1 with W<2pi to get G2. QED.

The vanishing order 1/n is optimal when arbitrary unequal integer arm lengths are allowed, even when their ratio is only two and useful output remains bounded away from zero; see G4. Ground preparation is an initialization condition. During the subsequent monotone bias sweep, the protocol follows the same local minimum, and does not re-minimize the energy over all winding sectors at every bias.

## G3. Exact equal-length ground-prepared frontier

If all n_k=n>=2 and initialization is at any zero-bias global energy minimum, then


$$
\boxed{\eta_C\le\tan^2(\pi/(2n)).}\tag{G3}
$$


For every fixed n, this bound is the supremum over such arrays. In particular, equal-length ground-prepared components have sharp order n^(-2), unlike the unrestricted unequal-length order n^(-1) in G2/G4.

**Proof.** Write alpha_k=-c_k/n at the initial state. The zero-current equation makes the whole component response


$$
I(t)=C\sin(t/n),\qquad C=\sum_k A_k\cos\alpha_k>0.
$$


Let c_min<=0<=c_max; this follows from the zero-current equation since sin is strictly increasing on the positive-cosine interval. The endpoints are a=c_max-n pi/2 and b=c_min+n pi/2. Therefore


$$
A=C\cos(c_{\min}/n),\qquad B=C\cos(c_{\max}/n).
$$


Since |c_min|,|c_max|< pi, both cosines belong to (cos(pi/n),1], with the lower endpoint interpreted as zero when n=2. Their relative difference is at most (1-cos(pi/n))/(1+cos(pi/n))=tan^2(pi/(2n)).

For sharpness, choose 0< epsilon< pi/2. Use two equal-length arms, with amplitudes a_epsilon=sin(epsilon/n)/sin((pi-epsilon)/n) and 1 and centers pi-epsilon and -epsilon. Put x=t+epsilon. The exact constrained ground energy on 0<=x<=pi is


$$
G(x)=-n\cos(x/n)-n a_\epsilon\cos((\pi-x)/n).
$$


It is strictly convex in the open interval. Its derivative is sin(x/n)-a_epsilon sin((pi-x)/n), vanishes exactly at x=epsilon, and is negative at x=0 and positive at x=pi. The periodic ground energy is even in x, so its two global minima occur at x=+-epsilon. Thus t=0 is a genuine ground-prepared state. Its component satisfies


$$
\eta_C=\frac{\cos(\epsilon/n)-\cos((\pi-\epsilon)/n)}{\cos(\epsilon/n)+\cos((\pi-\epsilon)/n)}=\tan\frac{\pi}{2n}\tan\frac{\pi-2\epsilon}{2n},
$$


which tends to the bound as epsilon decreases to zero. The weak amplitude remains positive for each epsilon. The limiting zero-amplitude or degenerate state is not included. QED.

## G4. Unequal lengths give a matching ground-prepared 1/n law

Fix delta=pi/4. For every integer n>=2 take two arms of lengths n and 2n, amplitudes


$$
A_1=1,\qquad A_2=2\cos(\delta/(2n)),
$$


and centers c_1=delta, c_2=-delta. The state at terminal phase zero is the unique zero-bias global energy minimum modulo 2pi. The maximal stable component has endpoints delta+-n pi/2, and, putting t=delta/n, its directional currents are


$$
A=1+2\cos(t/2)\sin(\pi/4+t),\qquad B=1+2\cos(t/2)\sin(\pi/4-t).
$$


Consequently


$$
\eta_C=\frac{\sqrt2\cos(t/2)\sin t}{1+\sqrt2\cos(t/2)\cos t},\qquad \lim_{n\to\infty}n\eta_C=(2-\sqrt2)\delta>0,\tag{G4}
$$


and


$$
\lim_{n\to\infty}\frac A{A_1+A_2}=\frac{1+\sqrt2}{3},\qquad\lim_{n\to\infty}\frac{E}{nS}=\frac53.
$$


**Proof.** At phase zero the arm currents cancel because sin t=2sin(t/2)cos(t/2). On the central interval [-pi+delta,pi-delta], both signed principal representatives are unwrapped and the constrained ground energy has strictly positive second derivative. Its stationary point zero is therefore its unique minimum there. On either complementary end interval, both geodesic distances from the offsets +-delta are at least pi-2delta=pi/2>delta. Each arm's constrained energy is then strictly greater than its value at zero. Thus zero is the unique global minimum modulo 2pi.

The longer arm's stable interval contains the shorter arm's closed interval since 2delta< n pi/2 for n>=2. The shorter arm fixes both component endpoints. Substitution proves A and B, which are both positive, and trigonometric addition and subtraction give G4. Taylor's elementary limits sin t/t->1 and cos t->1 give all three limits. No numerical optimization is used. QED.

## Consequence and scope

For identical junctions within each arm, three distinct performance questions have different answers. The complete stable-existence envelope has the preserved O(n^(-2)) asymmetry bound at arbitrary offsets. A ground-prepared component has at most O(n^(-1)) asymmetry, with G4 showing this order is attainable at positive output and linear total strength. If lengths are all equal, G3 restores an exact sharp n^(-2) frontier. An arbitrary metastable prepared component has no universal vanishing-efficiency bound, as the independent two-arm construction in the component module shows. These statements do not predict a stochastic escape time, a thermal switching distribution, or how the chosen metastable component is prepared experimentally.


# Part IV. Prepared components, exact resources and fragility

## 1. Scope and inherited ingredients

The earlier complete manuscript proves that, when junctions are identical within each arm and every arm has at least two junctions, a strictly stable equilibrium has a common principal phase in each arm, all in `(-pi/2,pi/2)`. Its integer-branch atlas and full Hessian decomposition are used below with explicit attribution. The new point is an exact operational-component family showing that the already proved quadratic resource obstruction for the **union of all strictly stable states** cannot be transferred to a prescribed zero-current component. The family retains a nonvanishing useful current. Its preparation, stiffness, and a concrete phase-slip path are quantified separately.

Throughout, a component threshold means the supremum of current along the maximal connected set of strictly stable equilibria containing a specified strictly stable zero-current state. No jumps between components are permitted. This is a deterministic quasistatic equilibrium protocol, not a noisy switching statistic.

## 2. A component really is a one-parameter quasistatic protocol

### Lemma C0 (single-valued continuation on a stable component)

Let `U` be a smooth periodic potential on the finite node-phase torus, with the reference node fixed, and let `b` be the terminal current-injection vector. At equilibrium


$$
\nabla U(x)=I b.
$$


Every connected component of the set


$$
\mathcal M=\{(x,I):\nabla U(x)=I b,\quad H(x)=\nabla^2U(x)>0\}
$$


is the graph of a single smooth function `x(I)` over an open real interval. Its derivative in lifted local coordinates is


$$
\frac{dx}{dI}=H(x)^{-1}b. \tag{C0.1}
$$


If the component contains a zero-current state, its current interval contains an open neighborhood of zero. In particular both directional thresholds are strictly positive and its absolute efficiency is strictly less than one whenever the current is bounded.

**Proof.** The implicit-function theorem makes `M` a one-dimensional smooth manifold and makes the projection onto `I` a local diffeomorphism. The smooth tangent field `(H^{-1}b,1)` is everywhere nonzero. Each maximal integral curve is an open subset of this one-dimensional manifold; distinct maximal curves are disjoint by local uniqueness. A connected component cannot be partitioned into two nonempty open unions of such curves, so it is one integral curve. Along the curve, `dI/dt=1`; hence the current coordinate is injective and its range is an open interval. Equation (C0.1) follows by differentiating the equilibrium equation. The implicit-function theorem at zero gives the two-sided current neighborhood. For a Josephson array, `|I| <= S`, so the directional suprema are finite. Their strict positivity implies efficiency strictly below one. This argument does not require all individual cosines to be positive; full positive definiteness is the hypothesis. The implicit-function and continuation mechanism is standard background, not a new general theorem of bifurcation theory. QED.

At any finite-current accumulation point of an endpoint of such a maximal component, the limiting Hessian is positive semidefinite and singular. Otherwise the same local theorem extends the component. The statement does not assert that a noisy or finite-speed trajectory reaches that endpoint.

## 3. Exact two-arm family

Fix an integer `n >= 2`, an angle


$$
\frac\pi2\le q<\pi,\qquad
r=-\cos q\in[0,1),\qquad s=\sin q=\sqrt{1-r^2}>0,
$$


and a number `0 < epsilon < 1-r`. There are two arms, both of length `n`. All junction strengths in the first arm are one; all strengths in the second are


$$
a=r+\epsilon\in(0,1).
$$


Take offsets `Phi_1=0` and `Phi_2 = nq modulo 2pi`. Select the winding sector whose principal arm phases satisfy `alpha_1-alpha_2=q`. Equivalently, choose lifts of the two branch centers equal to `0` and `nq`.

### Theorem C1 (maximal component, exact thresholds, and resource law)

The selected sector is one maximal connected component of the full strictly stable equilibrium set. With


$$
L=\pi-q=\arccos r,\qquad
\alpha_1=q-\frac\pi2+x,\qquad
\alpha_2=-\frac\pi2+x,
$$


it is exactly `0 < x < L`. Its terminal phase is `Theta=n(q-pi/2+x)` modulo `2pi`, and its current is


$$
\boxed{I(x)=s\sin x-\epsilon\cos x.} \tag{C1.1}
$$


It has the unique strictly stable zero-current state


$$
x_0=\arctan(\epsilon/s)\in(0,L/2), \tag{C1.2}
$$


and the complete directional component thresholds are


$$
\boxed{I_-^{\mathcal C}=\epsilon,\qquad
I_+^{\mathcal C}=1-r^2-r\epsilon.} \tag{C1.3}
$$


They are suprema at excluded internal-stability endpoints, not attained strictly stable equilibria. The positive direction is the larger one. Writing `S=1+r+epsilon` and `E=nS`, the component efficiency and normalized output obey


$$
\eta_{\mathcal C}
=\frac{1-r^2-(1+r)\epsilon}
       {1-r^2+(1-r)\epsilon}\in(0,1), \tag{C1.4}
$$



$$
\boxed{
\frac{I_+^{\mathcal C}}S=(1-r)\frac{1+\eta_{\mathcal C}}2,
\quad
\frac{I_-^{\mathcal C}}S=(1-r)\frac{1-\eta_{\mathcal C}}2,
\quad \frac ES=n.} \tag{C1.5}
$$


For every prescribed `eta in (0,1)`, set


$$
\rho=\frac{1-\eta}{1+\eta},\qquad
\epsilon=\frac{\rho(1-r^2)}{1+r\rho}. \tag{C1.6}
$$


Then `0< epsilon<1-r` and the efficiency in (C1.4) is exactly `eta`.

**Proof.** By the inherited complete identical-arm classification, every strictly stable configuration has a unique principal phase `alpha_k in (-pi/2,pi/2)` in each arm. The flux congruence gives


$$
n(\alpha_1-\alpha_2)\equiv nq\pmod{2\pi}.
$$


The phase difference is continuous on the strictly stable set and takes values in a discrete finite subset of `(-pi,pi)`; it is constant on each connected component. In the selected sector the difference is exactly `q`. The two strict principal-phase inequalities reduce to `0< x< pi-q=L`. That set is connected and contains every stable configuration with this phase difference, so it is a **maximal component**, not merely a chosen subarc. The internal-node phases are determined by the common arm phases modulo `2pi`; changes of terminal lift do not join distinct principal-phase differences.

Every point has positive cosine on both arms, so the full Hessian is positive definite by the inherited decomposition. Direct trigonometry yields


$$
\sin(q-\pi/2+x)+(r+\epsilon)\sin(-\pi/2+x)
=r\cos x+s\sin x-(r+\epsilon)\cos x,
$$


which proves (C1.1). Since `0< x< L<=pi/2`, its derivative with respect to `x` is `s cos x+epsilon sin x>0`. Its zero is (C1.2). The identity


$$
\tan(L/2)=\frac{1-r}{s}
$$


and `epsilon<1-r` give `x_0< L/2`. Thus both sides of zero occur in the same component. Evaluating the limiting endpoint values gives `I(0)=-epsilon` and `I(L)=s^2-r epsilon`. Their difference in magnitude is `s^2-(1+r)epsilon=(1+r)(1-r-epsilon)>0`. This proves (C1.3)-(C1.4). At either endpoint one entire identical arm has zero curvature and a nonzero internal null vector, since `n>=2`; those endpoints are not strictly stable and cannot be used to extend the component through another branch.

Finally


$$
I_+^{\mathcal C}+I_-^{\mathcal C}
=(1-r)(1+r+\epsilon)=(1-r)S.
$$


Combining this with the definition of efficiency gives (C1.5). Counting the `n` identical junctions in each arm gives `E=nS`. Substituting (C1.6), or solving `epsilon/(s^2-r epsilon)=rho`, proves the last statement. QED.

### Corollary C2 (failure of every quadratic component obstruction)

There is no universal constant `c>0` for which all zero-current stable components in this model satisfy


$$
E\ge c\,\eta_{\mathcal C}S n_*^2.
$$


This remains false on zero-external-flux circuits, with two arms, with exactly identical junctions within each arm, at any fixed efficiency in `(0,1)`, and with useful forward output a fixed positive fraction of `S`.

**Proof.** Take `q=2pi/3`, `r=1/2`, and `n=3m`. Then `nq=2pi m`, so both physical offsets are zero. Choose the fixed `epsilon` in (C1.6) for a fixed positive target efficiency. Equation (C1.5) gives `I_+/S=(1+eta)/4 >= 1/4`, while `E/(S n^2)=1/n` tends to zero. The proposed inequality would require `1>=c eta n`, a contradiction for large `n`. QED.

The linear resource scale is minimal even in the full heterogeneous model: `E=sum_k sum_j A_kj >= sum_k n_k a_k >= n_*S`, where `a_k=min_j A_kj`. The construction attains this absolute resource lower bound exactly. This is **not** a contradiction to the earlier all-state quadratic inequality: the quantification over stable states has changed.

### Corollary C3 (near-ideal output on a zero-flux metastable component)

Take `q=pi/2`, `r=0`, `n=4m`, and any `0< epsilon<1`. Then the offsets are both zero and


$$
I_+^{\mathcal C}=1,\quad I_-^{\mathcal C}=\epsilon,\quad
\eta_{\mathcal C}=\frac{1-\epsilon}{1+\epsilon},\quad
\frac{I_+^{\mathcal C}}S=\frac{1+\eta_{\mathcal C}}2,
\quad E/S=n.
$$


Consequently `eta_C -> 1` and `I_+/S -> 1` can hold together at linear coupling cost. The second arm becomes weak across arms; no fabrication-disorder claim is made.

## 4. Time reversal and the distinction from a global diode

For every zero-flux example above, the configuration with both principal phases equal to `alpha in (-pi/2,pi/2)` is stable and carries `S sin alpha`. Hence


$$
I_+^{\rm ex}=I_-^{\rm ex}=S,\qquad\eta_{\rm ex}=0. \tag{C4.1}
$$


Time reversal sends every phase to its negative and maps the prepared component with phase difference `q` to the distinct component with difference `-q`. Its directional thresholds are interchanged. Both zero-current states exist in the same passive circuit. The component asymmetry is stored in the chosen metastable winding state; the circuit and its union of stable states remain reciprocal. A protocol must specify how that winding state is prepared and reset. Nothing here says it is selected by zero-bias equilibration.

## 5. Exact preparation energy and full stiffness

Put


$$
R=\sqrt{s^2+\epsilon^2}.
$$


At the zero-current state in (C1.2), the two arm edge curvatures are


$$
w_1=\frac{s^2-r\epsilon}{R},\qquad
w_2=\frac{(r+\epsilon)\epsilon}{R},\qquad
w_1+w_2=R. \tag{C5.1}
$$


They obey `0< w_2< w_1`. Indeed `R(w_1-w_2)=1-(r+epsilon)^2>0`. The terminal Schur curvature is `R/n`, not zero.

### Proposition C4 (relative and node-coordinate coercivity)

For the exact full second variation `Q` and the unit-edge second variation `Q_0=sum_e (delta theta_e)^2`,


$$
\inf_{\delta x\ne0}\frac{Q(\delta x)}{Q_0(\delta x)}
=\mu=w_2. \tag{C5.2}
$$


If `lambda_min` denotes the smallest eigenvalue in standard Euclidean node-phase coordinates with one reference node removed, then


$$
4\mu\sin^2\frac\pi{4n}
\le\lambda_{\min}
\le4\mu\sin^2\frac\pi{2n}. \tag{C5.3}
$$


**Proof.** Every edge coefficient is at least `mu`, so `Q>=mu Q_0`. A nonzero zero-sum internal perturbation supported in the second arm attains equality because `n>=2`. With the reference node cut, the two-arm cycle is a Dirichlet path of length `2n`. The least unit-weight Dirichlet eigenvalue is `4 sin^2(pi/(4n))`, by the discrete sine eigenvectors. This gives the lower bound. A Dirichlet sine vector supported only in the second arm, with its two terminals fixed, has Rayleigh quotient `4mu sin^2(pi/(2n))`, proving the upper bound. QED.

For fixed `r` and fixed target efficiency, `mu/S>0` is independent of `n`. Thus the linear-cost counterexample is not based on adding an extra vanishing stiffness parameter as `n` grows: its usual node-coordinate gap has the natural long-path order `n^-2`. Near ideal efficiency, however, its stiffness necessarily deteriorates within this family.

The elementary sine bounds in (C5.3) give the convenient uniform estimate `mu <= n^2 lambda_min <= pi^2 mu` for every `n>=2`.

For `r=0`, the deterioration is exactly


$$
\boxed{\frac\mu S
=\frac{(1-\eta_{\mathcal C})^2}
       {2\sqrt{2(1+\eta_{\mathcal C}^2)}}.} \tag{C5.4}
$$


For each fixed `0< r<1`,


$$
\frac\mu S
\sim\frac r2\sqrt{\frac{1-r}{1+r}}
         (1-\eta_{\mathcal C})\qquad(\eta_{\mathcal C}\uparrow1). \tag{C5.5}
$$


These formulas follow from (C1.6), (C5.1), and `rho=(1-eta)/(1+eta)`; they are exact or asymptotic statements for this specified family, not universal optimal tradeoffs.

### Proposition C5 (preparation energy at zero flux)

For `nq in 2pi Z`, the zero-current ground energy is `-nS`. The prepared zero state's energy is `-nR`, so


$$
\boxed{\Delta U_{\rm prep}=n(S-R),\qquad
\frac{\Delta U_{\rm prep}}E=1-\frac RS.} \tag{C5.6}
$$


**Proof.** Each junction contributes at least minus its strength, and the all-zero phase configuration attains the total lower bound `-E=-nS` at zero flux. At the prepared state, each arm's contribution is `-n w_k`; (C5.1) gives `-nR`. QED.

When `r=1/2` and efficiency tends to one, the preparation-energy fraction tends to `1-1/sqrt(3)`. In the `r=0` family it instead tends to zero like `epsilon`, while the coercivity fraction tends to zero like `epsilon^2`. Therefore small **total** preparation energy divided by `E` alone does not exclude near-ideal component asymmetry if an arbitrarily weak auxiliary arm is allowed.

## 6. An exact finite phase-slip path and its shrinking barrier

This is an explicit energy-path upper bound. It is not a claim of the exact mountain-pass barrier, Kramers switching rate, or finite-temperature lifetime.

### Proposition C6 (phase-slip path height)

Assume `n>=3` and


$$
0< x_0<\frac{(n-2)\pi}{2n}. \tag{C6.1}
$$


Keep the terminal phase and the entire first arm fixed at the prepared zero state. In the second arm change one phase drop by `-(n-1)z` and each of the other `n-1` drops by `z`, for `0<=z<=2pi/n`. This is a legitimate internal-node path because the total phase drop remains fixed. The potential difference along it is


$$
D(z)=a\{n\sin x_0-(n-1)\sin(x_0+z)
                    -\sin(x_0-(n-1)z)\}. \tag{C6.2}
$$


It starts at zero, ends at a strictly lower energy, and has a unique maximum at


$$
z_*=\frac{2x_0}{n-2}.
$$


The exact maximum is


$$
\boxed{B_{\rm path}
=a\left[n\sin x_0-(n-2)
             \sin\left(\frac n{n-2}x_0\right)\right].} \tag{C6.3}
$$


It satisfies the explicit bounds


$$
\frac{4n(n-1)}{3\pi(n-2)^2}\,a x_0^3
\le B_{\rm path}
\le\frac{2n(n-1)}{3(n-2)^2}\,a x_0^3
\le4a x_0^3. \tag{C6.4}
$$


For fixed `n`, its leading term as `x_0->0` is the middle upper coefficient times `a x_0^3`. Along any `n>=3` sequence the exact displayed bounds remain uniform. Condition (C6.1) holds for the zero-flux `q=pi/2,n=4m` and `q=2pi/3,n=3m` families for every efficiency in `(0,1)`.

**Proof.** The original second-arm phase is `-pi/2+x_0`. Substitution into `-a sum cos(theta_j)` gives (C6.2). Differentiating and using the cosine difference identity gives


$$
D'(z)=2a(n-1)
  \sin\left(x_0-\frac{n-2}{2}z\right)
  \sin\left(\frac n2z\right).
$$


On `(0,2pi/n)`, the second sine is positive. Under (C6.1), the first sine changes sign exactly once, at `z_*`, and remains in `(-pi,pi/2)`. The maximum is therefore unique. At `z_*`, the distinguished phase deviation is the negative of each other deviation, yielding (C6.3). At the endpoint, periodicity makes all physical second-arm phases equal to `-pi/2+x_0+2pi/n`, and


$$
D(2\pi/n)=na[\sin x_0-\sin(x_0+2\pi/n)]<0
$$


by (C6.1). Thus this path leads to an energy below the starting local minimum after crossing its maximum.

For the bounds put `c=n/(n-2)>1`. Then


$$
B_{\rm path}/a=(n-2)[c\sin x_0-\sin(cx_0)]
=n\int_0^{x_0}[\cos t-\cos(ct)]\,dt.
$$


Condition (C6.1) gives `0<=ct< pi/2`. Since `2u/pi<=sin u<=u` on this interval,


$$
\frac{c^2-1}{\pi}t^2
\le\cos t-\cos(ct)
\le\frac{c^2-1}{2}t^2.
$$


Integrating proves (C6.4), because `n(c^2-1)/6=2n(n-1)/(3(n-2)^2)`, whose maximum for integer `n>=3` is four. Taylor expansion gives the fixed-`n` leading term. In the two advertised zero-flux families, `x_0< L/2` from (C1.2); for `q=2pi/3,n>=3`, `L/2=pi/6 <= (n-2)pi/(2n)`, and for `q=pi/2,n>=4`, `L/2=pi/4 <= (n-2)pi/(2n)`. QED.

For fixed `r>0`, (C6.4) gives `B_path/S=Theta_r((1-eta_C)^3)` uniformly in the allowed lengths. For `r=0`, it gives `B_path/S=Theta((1-eta_C)^4)`. These are matching orders for this **explicit path height** only. They imply upper bounds of the same orders on the true minimum energy escape barrier, but no matching lower bound for that true barrier has been proved here. The endpoint need not be another equilibrium; its lower energy suffices for the path-height statement.

## 7. A valid full-model robustness inequality

This elementary quantitative implicit-function estimate applies even when some individual junction cosines are negative. It gives a general replacement involving preparation robustness rather than transferring the all-state resource inequality.

### Proposition C7 (initial Hessian margin controls both component thresholds)

Suppose the initial zero-current state is `x=0`, `H(0)>=lambda Id` for `lambda>0`, and


$$
\|H(x)-H(y)\|_{\rm op}\le L\|x-y\|_2
$$


on the Euclidean lift, for `L>0`. Then its component contains an equilibrium for every


$$
|I|< B:=\frac{\lambda^2}{2L\|b\|_2}. \tag{C7.1}
$$


Consequently, for a Josephson array with current bound `S`,


$$
I_\pm^{\mathcal C}\ge B,
\qquad
\eta_{\mathcal C}\le\frac{S-B}{S+B}. \tag{C7.2}
$$


In standard grounded node coordinates `||b||_2=1`; if `E` is the sum of all junction strengths one can take `L=2sqrt(2)E`. Hence the fully explicit, though generally nonsharp, inequality is


$$
\boxed{\frac{1-\eta_{\mathcal C}}{1+\eta_{\mathcal C}}
\ge\frac{\lambda^2}{4\sqrt2\,ES}.} \tag{C7.3}
$$


**Proof.** In the closed ball of radius `r=lambda/L`, one has `H(x)>=0`, with positive definiteness in the open ball. On the boundary,


$$
x\cdot\nabla U(x)
=\int_0^1 x^T H(tx)x\,dt
\ge\lambda r^2-\frac L2r^3
=\frac\lambda2r^2.
$$


For `|I|< B`, the gradient of `U(x)-I b dot x` has strictly positive radial component on that boundary. Its minimum on the compact ball therefore occurs in the interior. Interior positive definiteness makes the minimum unique and strictly stable. As `I` varies it depends continuously on `I` by compactness and uniqueness, then smoothly by the implicit-function theorem; at zero it equals the starting state. These equilibria belong to its same component, proving (C7.1). The ratio bound follows because the smaller component threshold is at least `B` and the larger is at most `S`.

For the Josephson network write `U=-sum_e A_e cos(b_e dot x-phi_e)` with each grounded incidence vector satisfying `||b_e||<=sqrt(2)`. The rank-one Hessian summands give


$$
\|H(x)-H(y)\|\le\sum_e A_e\|b_e\|^3\|x-y\|
\le2\sqrt2 E\|x-y\|.
$$


This yields (C7.3). The convex-ball continuation argument and Hessian-Lipschitz estimate are standard analytic tools; no optimality for this network bound is claimed. QED.

## 8. Boundaries and unresolved issues

1. The operational component is a maximal stable component, and both polarities start at the same explicitly specified zero state. The result is not obtained by stopping an admissible path arbitrarily early.
2. The zero-flux examples are reciprocal as complete circuits. The prescribed winding state carries the directional memory. Its preparation/reset cost and robustness are material, and the exact preparation energy and coercivity above must accompany the output claims.
3. There is no assertion of deterministic finite-ramp tracking, noisy current switching, retrapping, thermal lifetime, or finite-inductance performance.
4. The exact phase-slip construction supplies an escape-path upper bound, not a lower bound on the actual mountain-pass barrier and not a stochastic escape law.
5. No universal efficiency-output-stiffness optimum across all heterogeneous arrays is claimed. Equations (C1.5), (C5.4)-(C5.6), and (C6.3) are exact within the displayed family; (C7.3) is the stated general bound.
6. Full-Hessian stability, winding-branch parametrization, the implicit-function theorem, and ordinary phase-slip mechanisms are inherited.


# Part V. Boundaries and source comparisons

## Scientific boundaries

The universal all-state converse and the particular long-arm construction do not close the near-ideal exponent gap in the efficiency-uniform quadratic-budget, growing-length regime: the necessary upper scale is proportional to the efficiency loss, whereas this construction has exponent $4/3$. The unrestricted full model already has a linear-output two-junction-arm construction in companion study [CM2]; that fact is credited and is not left as an open existence question. Our construction is a family indexed by $N$, with uniformly controlled losses in a two-sided $\Theta(N^{-1})$ range; it is not an assertion that every exact efficiency value is reached with the same constants at a fixed short length. Every $N$ fixes the weights and offsets before all $m\ge m_0(N)$ are considered.

The ground-preparation classification is proved for identical junctions within each arm. It is not a theorem for arbitrary fabrication disorder. Its equal-length frontier is an exact supremum, and its unequal-length result matches the asymptotic order without claiming the optimal coefficient in the universal $4/n_*$ bound. The sharp phase-spread example has vanishing useful output and must not be confused with the separate positive-output unequal-length construction.

The prepared-component examples use metastable winding memory. At zero flux their complete all-state envelope is reciprocal. Their energy and coercivity are explicitly quantified, and their calculated phase-slip path supplies an upper bound on the actual escape barrier. Matching asymptotic orders for that chosen path are not matching lower bounds for the true minimum escape barrier. No thermal lifetime, damping-dependent retrapping, finite-ramp tracking or finite-inductance extension is established.

All prior correct results are retained below. The appended paper is an earlier complete version, with its own abstract, local section numbers and references. New results above supersede its lists of unresolved questions only where an explicit theorem here provides an answer; its remaining limitations continue to apply.

## Sources used for the new analysis


**[LEW91]** S. J. Lewandowski. *dc properties of series-parallel arrays of Josephson junctions in an external magnetic field*. Physical Review B 43, 7776–7786 (1991). [DOI 10.1103/PhysRevB.43.7776](https://doi.org/10.1103/PhysRevB.43.7776). [Inspected primary source](https://journals.aps.org/prb/abstract/10.1103/PhysRevB.43.7776).

**[LEW92]** S. J. Lewandowski. *Stationary states of superconducting interferometers with series junctions*. Physical Review B 45, 2319–2326 (1992). [DOI 10.1103/PhysRevB.45.2319](https://doi.org/10.1103/PhysRevB.45.2319). [Inspected primary source](https://journals.aps.org/prb/abstract/10.1103/PhysRevB.45.2319).

**[AL02]** I. S. Abal’osheva, S. J. Lewandowski. *Dynamics of Josephson multi-junction systems: Stable and metastable states*. Superconductor Science and Technology 15, 1220–1225 (2002). [DOI 10.1088/0953-2048/15/8/309](https://doi.org/10.1088/0953-2048/15/8/309). [Inspected primary source](https://doi.org/10.1088/0953-2048/15/8/309).

**[LEWA91]** S. J. Lewandowski. *Stationary Properties of Superconducting Interferometers*. Acta Physica Polonica A 80, 841–856 (1991). [DOI 10.12693/APhysPolA.80.841](https://doi.org/10.12693/APhysPolA.80.841). [Inspected primary source](https://przyrbwn.icm.edu.pl/APP/PDF/80/a080z6p09.pdf).

**[AL04]** I. S. Abal’osheva, S. J. Lewandowski. *Dynamics of the Josephson Multi-Junction Systems with Junctions Characterized by Non-Sinusoidal Current–Phase Relationship*. Acta Physica Polonica A 106, 687–691 (2004). [DOI 10.12693/APhysPolA.106.687](https://doi.org/10.12693/APhysPolA.106.687). [Inspected primary source](https://przyrbwn.icm.edu.pl/APP/PDF/106/a106z517.pdf).

**[BS98]** Mauricio Barahona, Steven H. Strogatz. *Pinned states in Josephson arrays: A general stability theorem*. Physical Review B 58, 5215 (1998). [DOI 10.1103/PhysRevB.58.5215](https://doi.org/10.1103/PhysRevB.58.5215). [Inspected primary source](https://arxiv.org/pdf/cond-mat/9805405).

**[ZBSH96]** I. Zapata, R. Bartussek, F. Sols, P. Hänggi. *Voltage Rectification by a SQUID Ratchet*. Physical Review Letters 77, 2292-2295 (1996). [DOI 10.1103/PhysRevLett.77.2292](https://doi.org/10.1103/PhysRevLett.77.2292). [Inspected primary source](https://www.physik.uni-augsburg.de/theo1/hanggi/Papers/187.pdf).

**[HC22]** Rafael Haenel, Oguzhan Can. *Superconducting diode from flux biased Josephson junction arrays*. arXiv:2212.02657v1 (2022). [DOI 10.48550/arXiv.2212.02657](https://doi.org/10.48550/arXiv.2212.02657). [Inspected primary source](https://arxiv.org/pdf/2212.02657).

**[SLS22]** Rubén Seoane Souto, Martin Leijnse, Constantin Schrade. *Josephson Diode Effect in Supercurrent Interferometers*. Physical Review Letters 129, 267702 (2022). [DOI 10.1103/PhysRevLett.129.267702](https://doi.org/10.1103/PhysRevLett.129.267702). [Inspected primary source](https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.129.267702).

**[BBFA23]** A. Mert Bozkurt, Jasper Brookman, Valla Fatemi, Anton R. Akhmerov. *Double-Fourier engineering of Josephson energy-phase relationships applied to diodes*. SciPost Physics 15, 204 (2023). [DOI 10.21468/SciPostPhys.15.5.204](https://doi.org/10.21468/SciPostPhys.15.5.204). [Inspected primary source](https://pure.tudelft.nl/ws/portalfiles/portal/169408159/SciPostPhys_15_5_204.pdf).

**[STM23]** Jacob F. Steiner, Larissa Melischek, Martina Trahms, Katharina J. Franke, Felix von Oppen. *Diode Effects in Current-Biased Josephson Junctions*. Physical Review Letters 130, 177002 (2023). [DOI 10.1103/PhysRevLett.130.177002](https://doi.org/10.1103/PhysRevLett.130.177002). [Inspected primary source](https://www.physik.fu-berlin.de/en/einrichtungen/ag/ag-von-oppen/papers/PhysRevLett_130_177002-1.pdf).

**[BAN25]** L. Banszerus, C. W. Andersson, W. Marshall, T. Lindemann, M. J. Manfra, C. M. Marcus, S. Vaitiekėnas. *Hybrid Josephson Rhombus: A Superconducting Element with Tailored Current-Phase Relation*. Physical Review X 15, 011021 (2025). [DOI 10.1103/PhysRevX.15.011021](https://doi.org/10.1103/PhysRevX.15.011021). [Inspected primary source](https://manfragroup.org/wp-content/uploads/2025/11/2025.02.04_PhysRevX.15.011021.pdf).

**[HOS26]** Pavan Hosur. *Thermodynamic constraints on perfect equilibrium superconducting diodes*. Physical Review B 114, L020505 (2026). [DOI 10.1103/p9rp-wc9d](https://doi.org/10.1103/p9rp-wc9d). [Inspected primary source](https://journals.aps.org/prb/abstract/10.1103/p9rp-wc9d).

**[GK22]** Taras Golod, Vladimir M. Krasnov. *Demonstration of a superconducting diode-with-memory, operational at zero magnetic field with switchable nonreciprocity*. Nature Communications 13, 3658 (2022). [DOI 10.1038/s41467-022-31256-w](https://doi.org/10.1038/s41467-022-31256-w). [Inspected primary source](https://www.nature.com/articles/s41467-022-31256-w).

**[CHEN24]** Shaowen Chen, Seunghyun Park, Uri Vool, Nikola Maksimovic, David A. Broadway, Mykhailo Flaks, Tony X. Zhou, Patrick Maletinsky, Ady Stern, Bertrand I. Halperin, Amir Yacoby. *Current induced hidden states in Josephson junctions*. Nature Communications 15, 8059 (2024). [DOI 10.1038/s41467-024-52271-z](https://doi.org/10.1038/s41467-024-52271-z). [Inspected primary source](https://ciqm.harvard.edu/uploads/2/3/3/4/23349210/chen_2024.pdf).

**[FM25]** Yuri Fukaya, Maria Teresa Mercaldo, Daniel Margineda, Alessandro Crippa, Elia Strambini, Francesco Giazotto, Carmine Ortix, Mario Cuoco. *Supercurrent diode with high winding vortex*. Communications Physics 8, 518 (2025). [DOI 10.1038/s42005-025-02431-4](https://doi.org/10.1038/s42005-025-02431-4). [Inspected primary source](https://www.nature.com/articles/s42005-025-02431-4).

**[HGLK26]** Razmik A. Hovhannisyan, Taras Golod, Amirreza Lotfian, Vladimir M. Krasnov. *In situ tunable superconducting diode enabling field free operation with infinite nonreciprocity*. Communications Physics 9, 311 (2026). [DOI 10.1038/s42005-026-02904-0](https://doi.org/10.1038/s42005-026-02904-0). [Inspected primary source](https://www.nature.com/articles/s42005-026-02904-0).

**[ZGPH22]** Yi Zhang, Yuhao Gu, Pengfei Li, Jiangping Hu, Kun Jiang. *General Theory of Josephson Diodes*. Physical Review X 12, 041013 (2022). [DOI 10.1103/PhysRevX.12.041013](https://doi.org/10.1103/PhysRevX.12.041013). [Inspected primary source](https://journals.aps.org/prx/pdf/10.1103/PhysRevX.12.041013).

**[SICK12]** H. Sickinger, A. Lipman, M. Weides, R. G. Mints, H. Kohlstedt, D. Koelle, R. Kleiner, E. Goldobin. *Experimental Evidence of a phi Josephson Junction*. Physical Review Letters 109, 107002 (2012). [DOI 10.1103/PhysRevLett.109.107002](https://doi.org/10.1103/PhysRevLett.109.107002). [Inspected primary source](https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.109.107002).

**[GKKB07]** E. Goldobin, D. Koelle, R. Kleiner, A. Buzdin. *Josephson junctions with second harmonic in the current-phase relation: Properties of phi junctions*. Physical Review B 76, 224523 (2007). [DOI 10.1103/PhysRevB.76.224523](https://doi.org/10.1103/PhysRevB.76.224523). [Inspected primary source](https://journals.aps.org/prb/abstract/10.1103/PhysRevB.76.224523).

**[CM1]** Collaborative research. *Sharp spectral and static-inductive resource frontiers for Josephson diodes*. Unpublished companion manuscript, 29 November 2026, Part III, Theorem I1. Used for the equivalent single-response one-sided slope feasibility bound; not a public or peer-reviewed publication.

**[CM2]** Collaborative research. *Josephson diode frontiers: useful current, positive resources, and heterogeneous transparency*. Unpublished companion manuscript, 29 November 2026, Parts III-IV, R0-R7 and B1-B7. Used for two-sinusoidal-junction normalization, derivative bounds, scalar area inequality and the finite common-transparency near-ballistic construction; not a public or peer-reviewed publication.

**[CM3]** Collaborative research. *Finite measurements and current-scale limits for Josephson diode certification*. Unpublished companion manuscript, 29 November 2026, Part T, Proposition T6. Used for the sharp one-sided Lipschitz phase-range inequality; not a public or peer-reviewed publication.

# Part VI. Preserved complete predecessor manuscript

The complete mathematical content of the following earlier source is retained, with comparison spacing normalized for Markdown. Its original source-file SHA-256 is `6e5c138acd49c4dda0de0f050fef8665c9e331b249b7c3bf4615fbfa24a01262`.


# Quadratic coupling budgets and a sharp disorder crossover in long Josephson arrays

## Abstract

We consider finite parallel arrays of series-connected conventional sinusoidal Josephson junctions, with arbitrary positive junction strengths and arbitrary fixed magnetic offsets. All internal islands remain free. Stability means positive definiteness of the full current-biased static Hessian. If every arm has at least n junctions, S is the sum of its weakest-junction currents, E is the sum of all junction critical currents, and η is the absolute asymmetry of the two complete stable-existence thresholds, we prove


$$
E\ge\frac{\eta}{\pi(1+\eta)}Sn^2.
$$


The result permits arbitrary arm counts, mismatch, offsets, and stable mixed-cosine branches. It follows from a stronger effective-series-strength estimate and a local-minimum lemma that allows arbitrary residual arms to be grounded at zero current. A finite two-arm construction has E=3m²+2, S=2, shortest length m+1, and η between 1/15 and 1/7, proving that the quadratic exponent is optimal. For every fixed target below one, a finite positive-weight synthesis also attains it at quadratic budget along a stable component through zero. A separate all-design estimate and matching two-arm family establish the uniform worst-case rate Θ(n⁻²+b/n) when the within-arm strength ratio is at most √(1+b²); hence the crossover in relative strength mismatch is of order n⁻². The matching construction contains a stable branch through zero current. These are static circuit statements. They do not identify noisy switching, retrapping, dissipated energy, or finite-inductance performance. Prior phase-state theory, full-Hessian stability, effective inductance scaling, and arbitrary current-phase synthesis are attributed to earlier work.

## 1. Question, model, and relation to prior work

### 1.1 What the results add

The earlier manuscript preserved in Part II treats arms with identical junctions and gives exact winding-resolved formulas, a sharp 1/5 bound for positive-saturation-aligned arrays, and a stability obstruction for a selected Fourier family. The new question is different: can *arbitrary* mismatch and flux offsets preserve finite rectification when every arm becomes long, and what coupling budget is unavoidable? Theorem 3 answers this with a uniform necessary inequality; Theorem 7 supplies an explicit matching resource exponent. Theorem 4 and Theorem 5 quantify the separate singular transition between identical and slightly unequal junctions. The statements do not assume positive-saturation alignment, except in the explicitly specified matching examples.

The model has K≥1 arms, n_k≥2 junctions in arm k, critical currents A_kj>0, terminal phase Θ, and fixed offsets Φ_k. In local phase coordinates,


$$
U(\theta)=-\sum_{k=1}^K\sum_{j=1}^{n_k}A_{kj}\cos\theta_{kj},\qquad
\sum_j\theta_{kj}\equiv\Theta-\Phi_k\pmod{2\pi}.\tag{1.1}
$$


The physical Josephson energy is (ℏ/2e)U. The circuit has no geometric or additional series inductance, no extra coupling between internal islands, and no nonsinusoidal junction elements. A bias I adds −IΘ locally. The compact zero-current configuration space is the torus of the terminal and all internal node phases. We fix one superconducting terminal as phase reference, so no global gauge zero mode is included in the Hessian.

At equilibrium each junction of arm k carries the same current i_k=A_kj sin θ_kj, and I=Σ_k i_k. A configuration is strictly stable when the Hessian with respect to Θ and all free internal node phases is positive definite. Let ℰ be the set of currents at all such configurations, including all lifts and winding states. Write


$$
I_+^{\rm ex}=\sup\mathcal E,\qquad I_-^{\rm ex}=\sup(-\mathcal E),\qquad
\eta=\frac{|I_+^{\rm ex}-I_-^{\rm ex}|}{I_+^{\rm ex}+I_-^{\rm ex}}.\tag{1.2}
$$


We use η only when both directional thresholds are positive. The small-budget hypotheses below prove this positivity automatically; every matching construction also has it. We do not require ℰ to be one interval or assume a general heterogeneous array has a nondegenerate zero-bias minimum. Suprema may be approached at excluded semidefinite configurations.

Define the independently measurable circuit parameters


$$
a_k=\min_j A_{kj},\quad R_k=\sum_j A_{kj}^{-1},\quad
q_k=a_kR_k,\quad S=\sum_k a_k,\quad
H=\sum_k R_k^{-1},\quad E=\sum_{k,j}A_{kj},\quad n_*=\min_k n_k.\tag{1.3}
$$


E is a total *Josephson strength* budget; (ℏ/2e)E is a total coupling-energy scale, not consumed or dissipated energy. Under a separately assumed common critical-current density, E is proportional to junction area, but that fabrication assumption is not needed here. S normalizes total bottleneck current. Both η and E/S are invariant under a common rescaling of all junction strengths. An inefficient use of S is not excluded, and arbitrary-efficiency existence statements below do not supply a lower bound on output current divided by S.

### 1.2 Prior mechanisms and bounded novelty

Unequal series junctions, weakest-junction phase parametrizations, multivalued phase states, current envelopes, and the difference between a static envelope and a dynamically reached critical current occur in the early work of Lewandowski and coauthors [LEW91, LEWA91, LEW92, AL02, AL04]. Barahona and Strogatz [BS98] establish the general full-stiffness criterion for pinned arrays with disorder, magnetic frustration, and passive RCSJ dynamics. All-positive cosine is a sufficient condition, not a necessary one for heterogeneous arrays. Signed quadratic forms and their Schur complements are established tools [ZB14]. Cycle-flow and winding-count arguments for oscillatory networks already use arcsine intervals and reciprocal coupling sums [MTW17, Theorem 12 and Corollary 3]. The present integer phase-covering estimate inherits that mechanism; its use alone is not a new method. We use and reprove the needed reductions; we do not claim them as new.

Haenel and Can [HC22] use selected synchronous branches to synthesize Fourier responses. Bozkurt et al. [BBFA23] already critique large element counts and exact matching in that construction and synthesize arbitrary energy-phase responses using unequal two-junction arms. Their parallel-arm scaling keeps each series arm short and is not forbidden by the long-arm theorem. Ground-state sawtooth responses of long chains [POP08] take a different envelope from (1.2). Wei et al. [WQ26] already report decreasing diode efficiency with intrinsic-junction stack length in a different self-consistent physical model. Series inductance can generate effective harmonics [KIM26]. The familiar array relation between effective inductance and per-junction coupling already explains why retaining finite inductive response with a long strong-junction chain costs a quadratic total coupling budget [FLUX09]. Neither this scaling intuition nor arbitrary waveform synthesis is claimed as the new mechanism.

The candidate increment is the *uniform necessity* of a quadratic budget for the entire heterogeneous, arbitrary-offset, all-stable-state model; the finite matching construction; and the uniform, matched mismatch crossover. A local-minimum lemma closes the residual-arm issue in that necessity proof. Our literature search has not located equivalent quantitative statements in the accessed sources, but complete texts of [LEW91], [LEW92], and [AL02] remain unavailable. This is a bounded originality assessment, not a certification of global priority. Current-biased switching and retrapping may differ from static support [STM23]; no measured-switching conclusion is inferred here.

## 2. Full stability and a grounding lemma

### Lemma 1. Exact internal criterion and terminal curvature

For one arm put w_j=A_j cos θ_j. The internal quadratic form is Q_int(d)=Σ_j w_j d_j² on Σ_j d_j=0. For n≥2 it is positive definite exactly when either all w_j>0, exactly one w_j=0 and the rest are positive, or exactly one w_h<0, the rest are positive, and


$$
|w_h|\sum_{j\ne h}\frac1{w_j}<1.\tag{2.1}
$$


At a sinusoidal equilibrium any negative entry allowed by (2.1) is at the unique weakest junction. If the weakest strength is attained at least twice, every internally strictly stable state has all cosines positive.

**Proof.** Two nonpositive entries admit a zero-sum vector supported on those entries with nonpositive quadratic form. With exactly one possibly nonpositive entry h, eliminating d_h gives D+w_h11ᵀ, where D=diag(w_j:j≠h)>0. Congruence by D^−1/2 gives I+w_h vvᵀ, whose only nontrivial eigenvalue is 1+w_hΣ_j≠h 1/w_j. This proves the criterion including a single zero. At equilibrium |w_j|=√(A_j²−i²); (2.1) implies |w_h|< w_j for each j≠h, hence A_h< A_j. Multiple weakest zero entries cannot give internal positive definiteness. ∎

When the weakest junction a is unique, parameterize its lifted phase by θ and take all other junctions on their principal branches:


$$
i=a\sin\theta,\qquad h(\theta)=\theta+\sum_{j\ne h}\arcsin\left(\frac a{A_j}\sin\theta\right),\qquad
h'(\theta)=1+a\cos\theta\sum_{j\ne h}(A_j^2-i^2)^{-1/2}.\tag{2.2}
$$


The complete internal criterion is h′>0; this includes a single weak-junction saturation, where h′=1. Every internally stable state is covered modulo 2π. Minimizing the arm quadratic form over its internal variables at a fixed terminal variation gives effective curvature


$$
c=\frac{di}{dh}=\frac{a\cos\theta}{h'(\theta)}.\tag{2.3}
$$


For nonzero weights it also equals (Σ_j1/w_j)^−1. With a single zero weight c=0. For an array, the full Hessian is positive definite precisely when every internal arm block is positive definite and Σ_k c_k>0. Indeed, completion of squares separates all positive internal blocks from the terminal Schur complement Σ_k c_k. These reductions are inherited background.

For completeness, the mixed branch is fully specified by


$$
F(x)=\sum_{j\ne h}\sqrt{\frac{a^2-x^2}{A_j^2-x^2}},\qquad 0\le x< a.\tag{2.4}
$$


It is internally stable iff F(|i|)<1. Every summand is strictly decreasing for x>0, since the derivative of its square is −2x(A_j²−a²)/(A_j²−x²)². F(a−)=0. If F(0)<1 all currents qualify; if F(0)=1 only i=0 is excluded; if F(0)>1 a unique root F(i_*)=1 separates the allowed |i|>i_* region. This explicit criterion must not be replaced by an all-positive-cosine necessity in the heterogeneous model.

### Lemma 2. Internal strictness at a local minimum

At any local minimum of the full current-tilted potential, every arm's internal Hessian is positive definite. The full terminal Hessian may still have a zero mode.

**Proof.** The full Hessian is positive semidefinite. If an internal restriction had a nonzero null vector d with Σ_jd_j=0, its bilinear pairing with every full variation would vanish: for a positive-semidefinite quadratic form Q, Q(d)=0 implies its associated bilinear form pairs d to zero. Pairing first against all internal vectors implies diag(w)d=λ1. Pairing against a terminal variation whose drop sum in this arm is 1 gives λ=0. Thus d is supported on zero-curvature junctions and at least two such entries exist.

Stationarity forces these two junctions to have the same positive amplitude a and phases sπ/2 modulo 2π, with s∈{−1,1}. Perturb their drops by t/2+z and t/2−z, leave the other drops of this arm unchanged, and distribute the same terminal change t linearly through each other arm. These are legitimate local node variations. Along them the tilted potential V obeys the exact identity


$$
V(t,z)-V(t,0)=2sa\sin(t/2)(\cos z-1).\tag{2.5}
$$


Full stationarity and smoothness give V(t,0)−V(0,0)≤Ct² for small t and some C>0. Set t=scz² for a fixed sufficiently small c>0. Taylor expansion in (2.5) gives


$$
V(t,z)-V(0,0)\le\left(Cc^2-\frac{ac}{2}\right)z^4+o(z^4)<0,\tag{2.6}
$$


contrary to local minimality. Hence the internally semidefinite restrictions are positive definite. ∎

A zero-current global minimum exists for every nonempty subarray on its compact node-phase torus. At such a state, the net terminal current is zero, the full Hessian is semidefinite, and Lemma 2 makes every internal block definite. Adjoining any nonempty collection of all-positive-cosine arms at its terminal phase makes the full Hessian definite: when the terminal variation is nonzero those added arms contribute strictly positively; when it is zero, any nonzero internal variation is positive in its respective definite block. The empty subarray is treated by choosing any terminal phase. This grounding operation does not assert that the subarray alone has a strictly stable zero-current state.

## 3. A universal effective-strength and quadratic-budget obstruction

### Theorem 3. All-state resource inequality

Let Δ=2πH/S. If Δ<1, the array has strictly stable states of both current signs and


$$
S-2\pi H\le I_+^{\rm ex}\le S,\qquad
S-2\pi H\le I_-^{\rm ex}\le S,\qquad
\eta\le\frac{\Delta}{2-\Delta}.\tag{3.1}
$$


For every array with positive directional thresholds, regardless of Δ,


$$
\boxed{\quad H\ge\frac{\eta}{\pi(1+\eta)}S,\qquad
E\ge\frac{\eta}{\pi(1+\eta)}S n_*^2.\quad}\tag{3.2}
$$


The constants are explicit and are not claimed optimal. The resource exponent will be shown optimal.

**Proof.** Every equilibrium has |i_k|≤a_k, so both directional thresholds are at most S. Set G={k:q_k≥2π}, B its complement. If Δ<1, G cannot be empty, because otherwise a_k<2π/R_k for every k and S<2πH. Ground the B subarray as after Lemma 2, at terminal phase Θ_* and total current zero.

For a good arm define its positive-cosine phase map


$$
T_k(i)=\sum_j\arcsin(i/A_{kj}),\qquad -a_k< i< a_k.\tag{3.3}
$$


It is strictly increasing and odd, T_k′(i)≥R_k, and T_k(a_k)>q_k≥2π. Choose the representative r_k∈(0,2π] of Φ_k+T_k(a_k)−Θ_* modulo 2π, deliberately assigning 2π rather than 0 at exact alignment. There is a unique i_k∈(0,a_k) satisfying T_k(i_k)=T_k(a_k)−r_k. It obeys the required terminal congruence, all its cosines are strictly positive, and


$$
a_k-i_k\le\frac{r_k}{R_k}\le\frac{2\pi}{R_k}.\tag{3.4}
$$


Combine these good-arm states with the grounded B state. The full Hessian is positive definite by Lemma 2. Its current is at least Σ_G a_k−2πΣ_G R_k^−1≥S−2πH, since Σ_B a_k≤2πΣ_B R_k^−1. The negative construction is identical: take the representative in (0,2π] of Θ_*−[Φ_k−T_k(a_k)] and solve T_k(i_k)=−T_k(a_k)+r_k. It yields i_k∈(−a_k,0) and the same lower bound on the negative magnitude. This proves the threshold bounds. Notice that mixed-cosine states have not been excluded from the stable set; we constructed a subset to bound its suprema from below.

For x,y∈[(1−Δ)S,S], |x−y|/(x+y)≤Δ/(2−Δ), proving the last inequality in (3.1). Rearrangement gives H/S≥η/[π(1+η)]. If Δ≥1 this necessary inequality still holds, because η<1 for positive thresholds, η/[π(1+η)]≤1/(2π), and H/S≥1/(2π).

Finally Cauchy–Schwarz gives


$$
R_k E_k\ge n_k^2,\qquad
H\le\sum_k\frac{E_k}{n_k^2}\le\frac E{n_*^2},\quad E_k=\sum_j A_{kj}.\tag{3.5}
$$


Combining (3.5) with the first inequality in (3.2) proves the second. ∎

The proof tolerates an arbitrary residual collection of short-effective arms because it grounds them jointly, not one by one at inconsistent terminal phases. No averaging over offsets is used. Parallel replication changes E and S proportionally and cannot bypass (3.2). A design with a deliberately short arm falls outside the large-n_* premise. Additional inductance, nonsinusoidal microscopic elements, and forced internal synchronization also change the premise.

## 4. Uniform finite mismatch bounds

### Theorem 4. A bound for all arrays with bounded within-arm contrast

Assume n_k≥n≥2 and A_kj/a_k≤κ=√(1+b²) for all k,j. Put α=arcsin(1/κ). Suppose nα>2π and define


$$
u_n(b)=1-\cos(2\pi/n)+b\sin(2\pi/n)<1.\tag{4.1}
$$


Then


$$
I_\pm^{\rm ex}\ge(1-u_n(b))S,\qquad
\eta\le\frac{u_n(b)}{2-u_n(b)},\qquad
u_n(b)\le\frac{2\pi^2}{n^2}+\frac{2\pi b}{n}.\tag{4.2}
$$


The strict phase-length condition is convenient for endpoint handling. At nα=2π the same nonnegative limit can be obtained by continuity, but no nontrivial positive-threshold conclusion at u=1 is claimed.

**Proof.** Set u=u_n(b)=1−κ sin(α−2π/n), so 0≤u<1. For r∈[1/κ,1], the function f_r(u)=arcsin r−arcsin((1−u)r) increases with r. For r<1 its derivative in r is


$$
\frac1{\sqrt{1-r^2}}-\frac{1-u}{\sqrt{1-(1-u)^2r^2}}\ge0;\tag{4.3}
$$


squaring the two nonnegative terms reduces the inequality to 1≥(1−u)², and continuity handles r=1. Therefore


$$
T_k(a_k)-T_k(a_k(1-u))
\ge n_k\{\alpha-\arcsin((1-u)/\kappa)\}
\ge n(2\pi/n)=2\pi.\tag{4.4}
$$


At any terminal phase choose the remainder r∈(0,2π] as in Theorem 3 and solve T_k(i_k)=T_k(a_k)−r. Equation (4.4) gives a_k(1−u)≤i_k< a_k, with every cosine positive. Assemble all arms and use odd symmetry for the negative direction. The threshold ratio bound follows as before. The elementary inequalities 1−cos x≤x²/2 and sin x≤x, for x=2π/n∈(0,π], give the last claim. ∎

For fixed b_0, (4.2) holds for every b∈[0,b_0] once n is sufficiently large, and yields the uniform upper rate O(n⁻²+b/n). For relative critical-current mismatch ε=κ−1, b=√(2ε+ε²). It is thus a worst-case crossover at ε of order n⁻², not an assertion that any fabrication disorder produces rectification or that a random-disorder expectation has this rate.

## 5. Matching crossover, complete stable set, and a common zero branch

The proof in this section treats every internally admissible sign pattern, including the mixed-cosine continuations. Normalize both weak junctions to strength 1. For m≥1 and b≥0 put κ=√(1+b²), α=arcsin(1/κ), and B_r=π/2+rα. Arm 1 has one weak junction and m strong junctions κ; arm 2 has one weak junction and m+1 strong junctions κ. Set Φ_1=−B_m, Φ_2=−B_{m+1}. Both positive saturation phases then equal zero.

### Theorem 5. Uniform matching lower bound

For this two-arm array, $I_+^{\rm ex}=2$ and $D_m(b)=2-I_-^{\rm ex}$ lies in (0,1). Moreover


$$
D_m(b)\le1-\cos\frac{2\alpha}{m+2}+b\sin\frac{2\alpha}{m+2}
\le\frac{\pi^2}{2(m+2)^2}+\frac{\pi b}{m+2}.\tag{5.1}
$$


For every finite b_0≥0 there are c,C>0 and M, depending only on b_0, such that for m≥M and 0≤b≤b_0,


$$
c(m^{-2}+b/m)\le D_m(b)\le C(m^{-2}+b/m).\tag{5.2}
$$


Thus η_m(b)=D_m(b)/(4−D_m(b)) has the same uniform order. A single connected component of strictly stable equilibria through zero current attains the same order, as made precise below.

**Proof.** On the simultaneous principal branches, Θ approaches 0 from below with both currents tending to 1. They are strictly stable, while neither current can exceed 1, so I_+=2. Consider any full stable state with total negative magnitude R>1. Then i_r=−(1−e_r), e_r∈[0,1), and D=2−R=e_1+e_2<1. Put


$$
g(e)=\arccos(1-e),\quad h_\kappa(e)=\alpha-\arcsin((1-e)/\kappa),\quad d=2\alpha\in(0,\pi].\tag{5.3}
$$


Lemma 1 shows that modulo 2π the two deviations from negative saturation have the form


$$
v_1=\sigma_1g(e_1)+m h_\kappa(e_1),\quad
v_2=\sigma_2g(e_2)+(m+1)h_\kappa(e_2),\quad\sigma_r\in\{-1,1\}.\tag{5.4}
$$


For b=0 all cosines must be positive and only σ_r=1 occurs. For b>0, allowing both signs without imposing their extra internal-stability restrictions enlarges the comparison set and is valid for a lower bound on the deficit. The negative saturation phases are separated on the circle by exactly d. The common terminal phase and the triangle inequality for circle distance give


$$
d\le|v_1|+|v_2|\le g(e_1)+g(e_2)+m h_\kappa(e_1)+(m+1)h_\kappa(e_2).\tag{5.5}
$$


The integral expressions imply, for 0≤e≤1,


$$
g(e)\le2\sqrt e,\qquad h_\kappa(e)\le g(e),\qquad
h_\kappa(e)\le e/b\quad(b>0).\tag{5.6}
$$


For example h_κ(e)=∫_{1−e}^1(κ²−t²)^−1/2 dt, which proves the last two inequalities, while (1−t²)^−1/2≤(1−t)^−1/2 proves the first. Consequently


$$
d\le2\sqrt{2D}+\frac{m+1}{b}D\quad(b>0),\qquad
d\le2\sqrt2(m+2)\sqrt D.\tag{5.7}
$$


Let d_0=2arcsin(1/√(1+b_0²))>0. Equation (5.7) gives D≥d_0²/[8(m+2)²]. If 2√(2D)≥d_0/2 then D≥d_0²/32; otherwise (5.7) gives D≥d_0b/[2(m+1)]. Provided m+1≥16b_0/d_0, the former case implies the latter bound too. States with R≤1 have D≥1 and satisfy these bounds once m is sufficiently large. Taking the infimum over the full stable set therefore gives


$$
D_m(b)\ge\max\left\{\frac{d_0^2}{72m^2},\frac{d_0b}{4m}\right\}
\ge\min\left\{\frac{d_0^2}{144},\frac{d_0}{8}\right\}(m^{-2}+b/m).\tag{5.8}
$$


For the constructive upper bound, the simultaneous positive-cosine branches coexist on −2B_m<Θ<0 and have strictly increasing total current. As Θ decreases to −2B_m, arm 1 tends to −1 and arm 2 to −(1−e), where e∈(0,1) uniquely solves


$$
g(e)+(m+1)h_\kappa(e)=d.\tag{5.9}
$$


The left side is continuous and strictly increasing, equals zero at e=0, and equals π/2+(m+1)α>d at e=1. Thus I_-≥2−e>1. With r=d/(m+2)<α set u=1−cos r+b sin r∈(0,1). We have h_κ(u)=r and g(u)≥r; therefore (5.9) has e≤u. This proves (5.1). Equations (5.7) and positivity of d show D_m>0 for each fixed m,b; the already proved e<1 shows D_m<1. Together with (5.8), this proves (5.2). ∎

The displayed increasing branch crosses zero exactly once. Let C be its connected component in the set of strictly stable equilibria, allowing current to vary. Its positive supremum is 2, and its negative supremum J_- satisfies 2−e≤J_-≤I_-^{ex}. Hence D_m≤2−J_-≤e. The same upper and lower orders hold for its asymmetry. This statement concerns a continuous path of static equilibria and its maximal stable component. The endpoint −2B_m can remain strictly stable for b>0; it is not declared a switching point. Neither inertial following at a finite current-ramp speed nor selection after a loss of stability is proved.

### Theorem 6. Exact leading coefficient at fixed mismatch

For every fixed b>0,


$$
\lim_{m\to\infty}mD_m(b)=2b\arcsin\frac1{\sqrt{1+b^2}},\qquad
\lim_{m\to\infty}m\eta_m(b)=\frac b2\arcsin\frac1{\sqrt{1+b^2}}.\tag{5.10}
$$


The same coefficients hold for the component C just defined.

**Proof.** The solution e_m of (5.9) is O_b(m⁻¹) by (5.1). At e=0,
h_κ(e)=e/b+O_b(e²) and g(e)=O(√e). In (5.9) this gives me_m→bd. By D_m≤e_m, limsup mD_m≤bd. From (5.7), passing first to infima of the continuous inequalities in D gives
mD_m≥[mb/(m+1)](d−2√(2D_m)), whose liminf is bd. Thus mD_m→bd. Divide by 4−D_m→4 to obtain the efficiency limit. The component deficit is squeezed between D_m and e_m and has the same limit. No remainder uniform at b=0 is inferred from this expansion. ∎

## 6. A finite matching quadratic-budget family

### Theorem 7. Fixed nonzero efficiency with optimal budget exponent

For every integer m≥4 take two arms with one weak junction of strength 1 each; put m strong junctions of strength m in arm 1 and 2m such junctions in arm 2. Let α=arcsin(1/m), B_r=π/2+rα, and align positive saturations by Φ_1=−B_m, Φ_2=−B_{2m}. Then


$$
S=2,\quad E=3m^2+2,\quad n_*=m+1,\qquad
I_+^{\rm ex}=2,\quad \frac32< I_-^{\rm ex}\le\frac74,\qquad
\frac1{15}\le\eta<\frac17.\tag{6.1}
$$


The connected stable component containing the simultaneous principal branch has the same efficiency bounds. In conjunction with Theorem 3, a fixed nonzero efficiency has a necessary and sufficient *quadratic exponent* in E/S as all arm lengths grow. Neither the coefficient 3/2 in E/S nor the constants in Theorem 3 are optimized.

**Proof.** Positive saturation is approached from the common principal branch, giving I_+=2. The negative saturation circle distance is d=2mα. The bounds x≤arcsin x≤x/√(1−x²) give


$$
2\le d\le\frac{2m}{\sqrt{m^2-1}}\le\frac8{\sqrt{15}}<\pi.\tag{6.2}
$$


For any strictly stable negative-current state of magnitude R>1 let D=2−R<1. The same exhaustive phase-distance argument as (5.4)–(5.6), now with strong-junction counts m and 2m and b=√(m²−1), yields


$$
d\le2\sqrt{2D}+\frac{2m}{\sqrt{m^2-1}}D
\le2\sqrt{2D}+\frac8{\sqrt{15}}D.\tag{6.3}
$$


If D<1/4, the right side is less than √2+2/√15<2, contradicting (6.2). States with R≤1 already have D≥1. Thus I_-≤7/4.

At Θ=−2B_m the first arm has i_1=−1. Its unique zero weight is the weak junction, so its internal Hessian is positive definite and its effective terminal curvature is zero. The second arm has all positive cosines and solves


$$
T_{2m}(i_2)=\arcsin i_2+2m\arcsin(i_2/m)=-\pi/2.\tag{6.4}
$$


The root lies in (−1,−1/2). Indeed T_{2m}(−1)<−π/2, whereas
T_{2m}(−1/2)=−π/6−2m arcsin(1/(2m))>−π/2. The last strict inequality follows from convexity of arcsin on [0,1/2], which places its graph strictly below the chord arcsin x≤(π/3)x for 0< x<1/2. The second arm has positive terminal curvature, so the full Hessian at (6.4) is positive definite by Lemma 1. Its negative current magnitude exceeds 3/2. This configuration joins the common branch −2B_m<Θ<0, which crosses zero and tends to +2. Its full stable component therefore has positive supremum 2 and negative supremum in (3/2,7/4]. Formula (1.2) gives (6.1). The exact budgets follow by counting junction strengths. ∎

The strong chains here have per-junction strength proportional to their length, so their effective series inductance remains finite. That physical scaling is familiar. The theorem supplies finite inequalities on the *full* stable set, a common zero-current component, and a matching family for the arbitrary-design necessity theorem. It is not a proposal that adding long strong chains is more economical than using a short-arm diode.

## 7. Every fixed efficiency below one at quadratic cost


This section proves a quantified mathematical sufficiency statement.
It does not claim that arbitrary current-phase-response synthesis or
the quadratic energy cost of a fixed series-array inductance is a new
physical idea. The contribution relevant to the continuation is the
combination of long arms, complete internal stability, the full
current-biased Hessian, and a matching resource exponent when paired
with the universal necessary bound established in the main research.

### Theorem 8 (every fixed target efficiency at quadratic cost)

Fix $0<\eta_0<1$. There exist a positive integer $K$, positive
weak amplitudes $a_1,\ldots,a_K$, offsets
$\Phi_1,\ldots,\Phi_K$, a number $\nu\in(0,1)$, and an integer
$m_0$, all independent of $m$, with the following property.
For every $m\ge m_0$, arm $k$ has one weak junction of amplitude
$a_k$ and $m$ strong junctions of amplitude $a_km/\nu$.
The resulting array satisfies

$$
\eta_{\rm ex}>\eta_0,
 \qquad n_{\min}=m+1,
 \qquad
 \boxed{\frac ES=1+\frac{m^2}{\nu}},\quad S=\sum_{k=1}^K a_k.
 \tag{R}
$$

Every arm has exactly one internally strictly stable response at every
terminal phase. There is also a connected component of fully strictly
stable equilibria through a zero-current equilibrium for which the
directional threshold efficiency exceeds $\eta_0$.

The constants $K$, $\nu$, and the amplitudes can deteriorate as
$\eta_0\uparrow1$. In particular, this theorem makes no uniform
lower bound on useful directional current divided by $S$ as the
target approaches one. For each fixed target, the constructed useful
current fraction remains a positive constant independent of $m$.

### 7.1. The long-arm response and its limit

For an arm normalized to weak amplitude one, define

$$
h_{m,\nu}(\theta)=\theta+
    m\arcsin\!\left(\frac\nu m\sin\theta\right),
 \qquad F_{m,\nu}(\phi)=\sin(h_{m,\nu}^{-1}(\phi)).
$$

For $0<\nu<1$,

$$
h'_{m,\nu}(\theta)
 =1+\frac{\nu\cos\theta}
        {\sqrt{1-(\nu/m)^2\sin^2\theta}}
 \ge1-\nu>0.
 \tag{S}
$$

The inequality uses
$|\cos\theta|\le\sqrt{1-(\nu/m)^2\sin^2\theta}$.
Equivalently, the parameter in (2.4) satisfies $F(0)=\nu<1$.
Thus $h_{m,\nu}$ is an increasing analytic lift of a circle
diffeomorphism, and $F_{m,\nu}$ is the unique internally strictly
stable response. This includes the portions where the weak cosine is
negative; all strong cosines remain positive.

Let

$$
h_\nu(\theta)=\theta+\nu\sin\theta,
 \qquad f_\nu(\phi)=\sin(h_\nu^{-1}(\phi)).
$$

For fixed $\nu<1$, Taylor's theorem for $\arcsin$, including
its derivatives on the compact interval $[-\nu,\nu]$, yields

$$
h_{m,\nu}-h_\nu=O_\nu(m^{-2})
 \quad\text{in every fixed }C^r\text{ norm of the periodic part}.
$$

The inverse-derivative formula and the lower bound $1-\nu$ imply

$$
F_{m,\nu}\longrightarrow f_\nu
 \quad\text{in }C^r(\mathbb R/2\pi\mathbb Z)
 \quad\text{for every fixed finite }r.
 \tag{T}
$$

Both responses are real analytic, odd, $2\pi$-periodic, and have
zero mean.

### 7.2. Elementary nonvanishing of finitely many Fourier coefficients

Write the sine coefficients of $f_\nu$ as

$$
s_n(\nu)=\frac1\pi\int_{-\pi}^{\pi}
                 f_\nu(\phi)\sin(n\phi)\,d\phi,
 \qquad n\ge1.
$$

The change of variables $\phi=\theta+\nu\sin\theta$ and one
integration by parts give

$$
s_n(\nu)=\frac1{\pi n}\int_{-\pi}^{\pi}
       \cos\theta\cos(n\theta+n\nu\sin\theta)\,d\theta.
$$

The integral of the derivative of
$\sin(n\theta+n\nu\sin\theta)$ over this period is zero, so

$$
s_n(\nu)=-\frac1{\pi n\nu}\int_{-\pi}^{\pi}
                 \cos(n\theta+n\nu\sin\theta)\,d\theta.
 \tag{U}
$$

To evaluate the constant Fourier mode, put $z=n\nu/2$ and expand
the absolutely uniformly convergent product

$$
e^{in\theta}e^{z e^{i\theta}}e^{-z e^{-i\theta}}
 =\sum_{p,q\ge0}\frac{z^p(-z)^q}{p!q!}
                         e^{i(n+p-q)\theta}.
$$

Only $q=n+p$ survives integration. Therefore (U) gives the
elementary series identity

$$
\boxed{
 s_n(\nu)=\frac{2(-1)^{n+1}}{n\nu}
       \sum_{p=0}^{\infty}
       \frac{(-1)^p(n\nu/2)^{n+2p}}{p!(n+p)!}}
 \tag{V}
$$

and, in particular,

$$
s_n(\nu)=(-1)^{n+1}
    \frac{n^{n-1}}{2^{n-1}n!}\nu^{n-1}
    +O_n(\nu^{n+1}).
$$

No special-function nonvanishing theorem is needed. Given an integer
$N\ge2$, choose explicitly

$$
\nu=\frac1{N+1}.
$$

For $1\le n\le N$, the ratio of successive absolute terms in
the series in (V) is

$$
\frac{(n\nu/2)^2}{(p+1)(p+n+1)}\le\frac18.
$$

The alternating-series estimate proves that all first $N$ sine
coefficients are nonzero, with the useful explicit bound

$$
|s_n(\nu)|\ge\frac78
     \frac{n^{n-1}}{2^{n-1}n!}\nu^{n-1}.
 \tag{W}
$$

Formula (V) is the familiar Fourier expansion of the corresponding
Kepler-type inverse response, here derived directly for the required
finite coefficient statement. It is a proof tool, not a priority claim.

### 7.3. Positive shifted copies synthesize any finite target

Let

$$
P(\phi)=\sum_{n=1}^N
       \bigl(A_n\cos(n\phi)+B_n\sin(n\phi)\bigr)
$$

be any real trigonometric polynomial of zero mean. Fix the above
$\nu$, and choose

$$
w(t)=C+\sum_{n=1}^N
       \left(\frac{2B_n}{s_n}\cos(nt)
                  -\frac{2A_n}{s_n}\sin(nt)\right),
 \quad
 C>\sum_{n=1}^N\frac{2(|A_n|+|B_n|)}{|s_n|}.
$$

Then $w(t)>0$, and Fourier orthogonality gives exactly

$$
\frac1{2\pi}\int_0^{2\pi}w(t)f_\nu(\phi-t)\,dt=P(\phi).
 \tag{X}
$$

The added positive constant contributes zero because $f_\nu$ has
zero mean. It permits positive physical arm amplitudes without changing
the desired integral response.

Take equally spaced $t_\ell=2\pi\ell/K$,
$a_\ell=w(t_\ell)/K>0$, and $\Phi_\ell=t_\ell$, for
$0\le\ell< K$. For sufficiently large fixed $K>N$, the Riemann
sum

$$
J_K(\phi)=\sum_{\ell=0}^{K-1}a_\ell f_\nu(\phi-t_\ell)
$$

approximates $P$ arbitrarily well in $C^1$. This follows from
uniform continuity on the compact $(\phi,t)$ torus of the
integrand in (X) and of its $\phi$ derivative. The amplitude sum
is exactly $S=\sum_\ell a_\ell=C$, since the discrete average of
every nonconstant mode in $w$ is zero when $K>N$.

For these fixed amplitudes and offsets, the exact finite-arm response is

$$
I_m(\phi)=\sum_{\ell=0}^{K-1}a_\ell
                              F_{m,\nu}(\phi-t_\ell).
$$

By (T), $I_m\to J_K$ in $C^1$, so, by first choosing $K$
and then $m_0$, the exact response $I_m$ approximates $P$
in $C^1$ to any specified tolerance for every $m\ge m_0$.
All parameters except arm length are now fixed.

Each arm has internal Hessian positive definite at every phase, so the
full current-biased Hessian is positive definite precisely when
$I_m'(\phi)>0$. The function $I_m$ is analytic and nonconstant
for a sufficiently accurate approximation to a nonconstant $P$.
At a maximum of a nonconstant analytic periodic function, the leading
nonzero local Taylor term has even order and negative coefficient;
the derivative is positive immediately on its left. At a minimum the
derivative is positive immediately on its right. It follows that

$$
I_+^{\rm ex}=\max I_m,\qquad I_-^{\rm ex}=-\min I_m.
 \tag{Y}
$$

These are strict-stability suprema; the extremizing state itself may
have a zero terminal Schur curvature.

### 7.4. A target with arbitrarily large efficiency

Use the Fejér polynomial

$$
P_N(\phi)=\frac1{N+1}
       \left(\frac{\sin((N+1)\phi/2)}{\sin(\phi/2)}\right)^2-1,
$$

with the continuous value at multiples of $2\pi$. Its expansion is

$$
P_N(\phi)=2\sum_{n=1}^N
        \left(1-\frac n{N+1}\right)\cos(n\phi).
$$

It has zero mean, maximum $N$, and minimum $-1$. The associated
directional efficiency is $(N-1)/(N+1)$. Choose $N\ge2$ so
this is larger than $\eta_0$, and then choose $\epsilon>0$
small enough that

$$
\frac{N-1-2\epsilon}{N+1}>\eta_0.
 \tag{Z}
$$

Arrange $\|I_m-P_N\|_\infty<\epsilon$. Then (Y) yields
$I_+^{\rm ex}>N-\epsilon$ and
$I_-^{\rm ex}<1+\epsilon$. Since
$(A-B)/(A+B)$ increases with $A>0$ and decreases with $B>0$,

$$
\eta_{\rm ex}>
       \frac{N-1-2\epsilon}{N+1}>\eta_0.
$$

Finally, each arm has total junction amplitude
$a_\ell(1+m^2/\nu)$. Summing proves (R) exactly.

### 7.5. The same conclusion from a common zero-current stable state

The target polynomial $P_N$ is strictly increasing on
$(-2\pi/(N+1),0)$, from $-1$ to $N$. For a direct proof,
put $x=-\phi/2\in(0,\pi/(N+1))$. The logarithmic derivative of
the positive Fejér kernel with respect to $x$ is

$$
2\bigl((N+1)\cot((N+1)x)-\cot x\bigr)
 =\frac2x\bigl(H((N+1)x)-H(x)\bigr),
 \qquad H(y)=y\cot y.
$$

On $(0,\pi)$,

$$
H'(y)=\frac{\sin y\cos y-y}{\sin^2y}<0,
$$

because $y-\sin y\cos y$ starts at zero and has derivative
$2\sin^2y>0$. Thus the kernel decreases with $x$, which means
$P_N$ increases with $\phi$.

Choose a compact interval $[u,v]$ inside this open interval such
that $P_N(u)<-1+\epsilon/3$ and
$P_N(v)>N-\epsilon/3$. Its derivative has a strictly positive
minimum $\delta$. In addition to the global uniform tolerance,
make the construction satisfy

$$
\|I_m-P_N\|_\infty<\epsilon/3,
 \qquad
 \|I_m'-P_N'\|_\infty<\delta/2.
$$

Taking $\epsilon<1$, we obtain $I_m(u)<0< I_m(v)$,
$I_m'>0$ throughout $[u,v]$, and a unique zero-current state
inside this interval. Let $\mathcal C_m$ be the connected
component of $\{\phi:I_m'(\phi)>0\}$ containing the interval.
It is a connected family of fully strictly stable equilibria. Its
positive current supremum exceeds $N-\epsilon$; its negative
current magnitude supremum is at most the global value
$1+\epsilon$. Both directions are accessible inside this same
component from the zero-current state. Hence its threshold efficiency
also exceeds the right-hand side of (Z).

This is an equilibrium continuation and stability statement. It does
not identify the component endpoints with a thermal switching current,
a finite-ramp measurement, or a stochastic escape statistic.


## 8. Interpretation and preserved scope

Theorems 3–7 make two different sharpness statements. The universal resource exponent n_*² is sharp at a fixed nonzero efficiency. The bounded-contrast worst-case envelope is uniformly of order n⁻²+√(2ε+ε²)/n for ε=κ−1 in a bounded interval. The second statement does not follow with its n⁻² term from the coarse resource inequality, and its uniformity at vanishing mismatch is essential. Neither theorem asserts sharp universal prefactors.

Full-Hessian stability is a static criterion. For passive RCSJ equations Cẍ+Gẋ+Hx=0 with C>0 and G≥0, a negative direction of H produces a positive real growth rate: the minimum eigenvalue of λ²C+λG+H is negative at zero and positive for sufficiently large positive λ, so it vanishes at some positive λ. For an identical isolated arm with scalar phase-coordinate inertia C_k>0 and damping G_k≥0, a transverse negative curvature w_k<0 has root (−G_k+√(G_k²+4C_k|w_k|))/(2C_k). These inherited observations preserve the auxiliary statement in the first manuscript and do not convert the present equilibrium results into a finite-ramp switching theory. Positive damping does not remove a negative static mode; its actual effects on noisy switching or retrapping need separate dynamics [BS98, STM23].

The original identical-arm theorems and their proofs are retained in Part II, with unchanged mathematical content and the original provenance recorded outside the manuscript. Their 1/5 bound still requires aligned positive saturations; it is not contradicted by heterogeneous examples. The current candidate contribution is restricted to the new quantified claims above and Theorem 8.

## References for Part I

Bibliographic metadata and actual access scope are recorded in SOURCES.json and NOVELTY_AUDIT.md. These references identify prior results; access to an abstract is not represented as access to a complete paper.

- [LEW91] S. J. Lewandowski, Physical Review B 43, 7776–7786 (1991). DOI: 10.1103/PhysRevB.43.7776. Complete text unavailable in this review.
- [LEWA91] S. J. Lewandowski, Acta Physica Polonica A 80, 841–856 (1991). DOI: 10.12693/APhysPolA.80.841. Open full text reviewed.
- [LEW92] S. J. Lewandowski, Physical Review B 45, 2319–2326 (1992). DOI: 10.1103/PhysRevB.45.2319. Complete text unavailable in this review.
- [AL02] I. S. Abal'osheva and S. J. Lewandowski, Superconductor Science and Technology 15, 1220–1225 (2002). DOI: 10.1088/0953-2048/15/8/309. Complete text unavailable in this review.
- [AL04] I. S. Abal'osheva and S. J. Lewandowski, Acta Physica Polonica A 106, 687–691 (2004). DOI: 10.12693/APhysPolA.106.687. Open full text reviewed.
- [BS98] M. Barahona and S. H. Strogatz, Pinned states in Josephson arrays: A general stability theorem, Physical Review B 58, 5215 (1998). DOI: 10.1103/PhysRevB.58.5215; arXiv:cond-mat/9805405.
- [MTW17] D. Manik, M. Timme and D. Witthaut, Cycle flows and multistability in oscillatory networks, Chaos 27, 083123 (2017). DOI: 10.1063/1.4994177; arXiv:1611.09825v2. Author full text reviewed.
- [FLUX09] V. E. Manucharyan, J. Koch, L. I. Glazman and M. H. Devoret, Fluxonium: Single Cooper-Pair Circuit Free of Charge Offsets, Science 326, 113–116 (2009). DOI: 10.1126/science.1175552; arXiv:0906.0831v2. Author version reviewed; no bytewise comparison to the final journal version is asserted.
- [ZB14] D. Zelazo and M. Bürger, On the definiteness of the weighted Laplacian and its connection to effective resistance, IEEE CDC (2014). DOI: 10.1109/CDC.2014.7039834.
- [HC22] R. Haenel and O. Can, Superconducting diode from flux-biased Josephson junction arrays, arXiv:2212.02657v1 (2022). DOI: 10.48550/arXiv.2212.02657. Author preprint; no journal publication is asserted here.
- [BBFA23] A. M. Bozkurt, J. Brookman, V. Fatemi and A. R. Akhmerov, Double-Fourier engineering of Josephson energy-phase relationships applied to diodes, SciPost Physics 15, 204 (2023). DOI: 10.21468/SciPostPhys.15.5.204.
- [SLS22] R. Seoane Souto, M. Leijnse and C. Schrade, Josephson Diode Effect in Supercurrent Interferometers, Physical Review Letters 129, 267702 (2022). DOI: 10.1103/PhysRevLett.129.267702.
- [BAN25] L. Banszerus et al., Hybrid Josephson Rhombus: A Superconducting Element with Tailored Current-Phase Relation, Physical Review X 15, 011021 (2025). DOI: 10.1103/PhysRevX.15.011021.
- [POP08] I. M. Pop et al., Measurement of the Current-Phase Relation in Josephson Junctions Rhombi Chains, Physical Review B 78, 104504 (2008). DOI: 10.1103/PhysRevB.78.104504; arXiv:0803.3310.
- [WQ26] Z. Wei, Y. Qiao, Y.-Y. Lyu et al., Scalable high-temperature superconducting diodes enabled by intrinsic Josephson junctions, National Science Review 13(14), nwag285 (2026). DOI: 10.1093/nsr/nwag285. Author version arXiv:2508.06083 was also inspected.
- [KIM26] J. Kim, M. Hays et al., Higher-order harmonics in Josephson tunnel junctions due to series inductance, Nature Physics 22, 897–902 (2026). DOI: 10.1038/s41567-026-03285-5. Author version arXiv:2507.08171v1.
- [STM23] J. F. Steiner, L. Melischek, M. Trahms, K. J. Franke and F. von Oppen, Diode Effects in Current-Biased Josephson Junctions, Physical Review Letters 130, 177002 (2023). DOI: 10.1103/PhysRevLett.130.177002.


\newpage

# Part II. Preserved identical-arm results

The following mathematical text is retained from the earlier manuscript. Its section and equation numbering is local to Part II. The new Part I supersedes neither its restricted hypotheses nor its bounded novelty statement.

# Winding-resolved stability limits of parallel Josephson arrays

## Abstract

We study a finite parallel array whose kth arm consists of $n_k\ge2$ identical conventional sinusoidal Josephson junctions of critical current $A_k>0$. All internal island phases remain dynamical. For arbitrary fixed magnetic offsets, we classify every equilibrium with positive-definite current-biased Hessian and obtain both directional static-existence thresholds from at most $K$ candidate phases per direction, without enumerating the integer winding sectors. If the positive saturation phases of all arms coincide, the reverse threshold depends only on two parity-weighted deficits. This yields a sharp efficiency bound of 1/5 for that aligned subclass, attained by a two-arm, five-junction design that has one stable branch connecting both critical limits through zero current. Applied to a previously proposed Fejer Fourier family, the complete stable-existence efficiency tends to zero, whereas its selected synchronous Fourier curve has an efficiency tending to one. We also give an exact four-arm zero-bias saddle that appears stable after reduction to the terminal coordinate. These results concern static stable equilibria and their supremal currents. Except for the explicit common-branch construction, they do not identify switching currents from a prescribed initial state, retrapping currents, or finite-temperature performance.

## 1. Motivation, model, and inherited facts

Haenel and Can [HC22] propose synthesizing Josephson diode responses from parallel series arrays of conventional junctions. Their chosen synchronous zero-vortex family has amplitudes $(N+1-k)/N$, arm lengths proportional to $1/k$, and a reduced Fourier efficiency $(N-1)/(N+1)$. We retain that mathematical curve and ask which points are stable when the internal islands are allowed to move. The Fejer identity and this Fourier construction are inherited results.

The signed-Hessian and Schur-complement principles used below are standard, including their connection to weighted Laplacians and effective resistance [ZB14]. Earlier Josephson-array work already studies serial phase states, their stability, and multivalued critical-current curves [LEW91, LEWA91, LEW92, AL02, AL04]. The accessible contemporary account [LEWA91] also defines a critical-current envelope over phase states and distinguishes it from an energy envelope and dynamically selected critical currents. None of those concepts is claimed as new. The specific statements established in this draft are the complete winding-resolved extremal formulas, the sharp aligned-subclass optimization, the common-branch extremizer, and their application to the Fourier family. Whether those exact formulas constitute new literature results remains unresolved, particularly because the complete texts of [LEW91], [LEW92], and [AL02] have not been obtained.

Let $K\ge1$, $n_k$ be integers at least 2, and $A_k>0$. Use phase units in which the positive factor $\hbar/(2e)$ is suppressed from the energy. The kth arm has junction phase drops $\theta_{k,j}$, $j=1,\ldots,n_k$, and energy


$$
U_k=-A_k\sum_{j=1}^{n_k}\cos\theta_{k,j}. \tag{1}
$$


Let $\Theta$ be the two-terminal phase, $\Phi_k$ the fixed magnetic offset for arm k, and impose


$$
\sum_{j=1}^{n_k}\theta_{k,j}\equiv\Theta-\Phi_k\pmod{2\pi}. \tag{2}
$$


The internal islands of distinct arms have no additional cross couplings. Junction capacitances and resistive shunts, if present, are passive and do not change the static potential. A dc current $I$ adds the usual linear terminal tilt $-I\Theta$ to the potential; this term has zero Hessian. Junctions are identical within each arm, but different arms may have different $n_k$ and $A_k$.

**Stability definition.** A current-biased equilibrium is called strictly stable here when the Hessian in the terminal phase and all internal island phases is positive definite. This is a local, nondegenerate static criterion. It is sufficient for linear asymptotic stability with positive-definite damping and positive inertia. Neutral or semidefinite endpoints are excluded from the stable set and may occur as limits.

Let $\mathcal E$ be the set of currents of all such equilibria, allowing arbitrary terminal phase and all integer winding sectors. Define


$$
I_+^{\mathrm{ex}}=\sup\mathcal E,\qquad I_-^{\mathrm{ex}}=\sup\{-I:I\in\mathcal E\}. \tag{3}
$$


These are **static-existence thresholds**, not a definition of measured switching current. We prove below that $\mathcal E$ contains an interval about zero, so both thresholds are positive. We do not assume $\mathcal E$ is a single interval.

## 2. Full equilibrium and stability classification

### Theorem 1. All strictly stable arms have positive cosine

At every strictly stable equilibrium of (1)-(2), all junctions in arm k have one common phase $\alpha_k$ modulo $2\pi$, with


$$
-\frac{\pi}{2}<\alpha_k<\frac{\pi}{2}. \tag{4}
$$


Conversely, every stationary configuration satisfying (4) in every arm has a positive-definite full current-biased Hessian. Thus there are no unaccounted strictly stable nonuniform internal configurations in this model.

**Proof.** Stationarity in an arm implies equal junction currents, so all $\sin\theta_{k,j}$ are equal. This alone does not imply equal phases. If their common sine has magnitude less than one, the cosines have a common nonzero absolute value $c$ and can have either sign. An internal phase-drop perturbation $d$ with $\sum_jd_j=0$ has quadratic form $A_k\sum_j\cos(\theta_{k,j})d_j^2$.

Two negative cosines give a negative direction supported on those two entries. If there is exactly one negative cosine and $n_k\ge3$, take its $d$ entry equal to 1 and all other entries equal to $-1/(n_k-1)$. The quadratic form is $A_kc[-1+1/(n_k-1)]<0$. For $n_k=2$, mixed signs instead give an identically zero quadratic form on the one-dimensional internal subspace, which excludes positive definiteness. If the common sine has magnitude one, all cosines vanish and there are internal null directions. Therefore strict stability requires every cosine to be positive. Equality of sine with positive cosine then gives a common $\alpha_k$ in (4), modulo $2\pi$.

At a configuration of this kind, put $w_k=A_k\cos\alpha_k>0$. For an arbitrary terminal variation $t$ and internal variations $d_{k,j}$ of zero sum, write


$$
\delta\theta_{k,j}=\frac{t}{n_k}+d_{k,j},\qquad \sum_jd_{k,j}=0.
$$


The second variation is exactly


$$
Q=\sum_k w_k\sum_jd_{k,j}^{\,2}+t^2\sum_k\frac{w_k}{n_k}. \tag{5}
$$


Every coefficient is positive, proving the converse. The current tilt has no second derivative. QED.

For a synchronous stationary point without the sign restriction, (5) remains an exact congruence decomposition. Its negative index is


$$
\nu_-(Q)=\sum_k(n_k-1)\mathbf 1_{\{w_k<0\}}+\mathbf 1_{\{\sum_k w_k/n_k<0\}}. \tag{6}
$$


and the nullity is obtained by replacing $<0$ with $=0$. This is an inertia statement; arbitrary node-coordinate Euclidean eigenvalues need not equal these coefficients. A reduced terminal CPR tests only the last scalar coefficient. Under imposed phase bias $t=0$, only the internal terms remain. In particular, externally clamping the terminal phase does not clamp the internal islands.

### Corollary 1. Exact integer-branch atlas

For any integer vector $m=(m_1,\ldots,m_K)$, define


$$
\begin{aligned}a_m&=\max_k\left(\Phi_k-2\pi m_k-\frac{n_k\pi}{2}\right),\\b_m&=\min_k\left(\Phi_k-2\pi m_k+\frac{n_k\pi}{2}\right),\\\alpha_{k,m}(\Theta)&=\frac{\Theta-\Phi_k+2\pi m_k}{n_k},\\I_m(\Theta)&=\sum_k A_k\sin\alpha_{k,m}(\Theta).\end{aligned}\tag{7}
$$


The nonempty interval $a_m<\Theta< b_m$ is exactly the strictly stable branch with these lifts. Its current is strictly increasing, since


$$
I_m'(\Theta)=\sum_k\frac{A_k}{n_k}\cos\alpha_{k,m}(\Theta)>0. \tag{8}
$$


Every strictly stable equilibrium occurs on one of these branches. A prescribed current $I$ occurs exactly once on branch $m$ if and only if


$$
I_m(a_m)< I< I_m(b_m). \tag{9}
$$


where endpoint values are continuous limits. Integer vectors related by the common phase gauge may describe the same physical branch; this redundancy does not change the union or its extrema. Fixing $\Theta$ modulo $2\pi$ makes each arm's admissible $m$ values finite.

### Proposition 1. The complete device always has a strictly stable zero-current state

For any offsets $\Phi_k$ and any $n_k\ge2$, the model admits a strictly stable zero-current equilibrium. Thus failure of one selected winding sector is not failure of the whole device.

**Proof.** At fixed terminal phase, the minimum energy of one identical-junction arm is


$$
g_k(\Theta)=-n_k A_k\cos\left(\frac{d(\Theta-\Phi_k)}{n_k}\right). \tag{10}
$$


where $d$ is a signed representative in $[-\pi,\pi]$; the two choices at the endpoint give the same energy. To justify (10), minimize the smooth arm potential on its compact constrained torus. A minimizer is stationary. For $n_k\ge3$, a configuration with any negative cosine has a negative internal Hessian direction by the proof of Theorem 1; an all-zero-cosine configuration has energy zero and is worse than the equal-phase candidate with absolute phase $\le\pi/n_k$. The remaining equal-positive-cosine stationary candidates are ordered by absolute common phase, so the principal representative is optimal. For $n_k=2$ the same conclusion follows from $\cos u+\cos v=2\cos((u+v)/2)\cos((u-v)/2)$; at the boundary $d=\pi$ the minimum is zero and may be degenerate.

Now $G(\Theta)=\sum_k g_k(\Theta)$ is continuous and $2\pi$-periodic. On each smooth interval its second derivative is $\sum_k(A_k/n_k)\cos(d/n_k)>0$. At a nonsmooth point, one or more arms have $d$ jumping from $\pi$ to -$\pi$, and the derivative has a strictly downward jump of $2A_k\sin(\pi/n_k)$ per such arm. A minimum cannot occur at such a point: a local minimum would require the left derivative $\le0$ and the right derivative $\ge0$, impossible after a strictly downward jump. Thus a global minimum occurs in a smooth interval, has $G'=0$, and all internal cosines positive. Theorem 1 proves strict full stability. By continuity and (8), its branch contains currents of both signs. QED.

## 3. Exact threshold formulas for arbitrary flux offsets

Write $[x]_{2\pi}$ for the representative in $[0,2\pi)$. Define the arm's positive and negative saturation phases


$$
p_k\equiv\Phi_k+\frac{n_k\pi}{2},\qquad q_k\equiv\Phi_k-\frac{n_k\pi}{2}\pmod{2\pi}. \tag{11}
$$


### Theorem 2. At most $K$ candidates per direction

The full winding-resolved stable-existence thresholds are


$$
\boxed{\begin{aligned} I_+^{\mathrm{ex}}&=\max_{1\le j\le K}\sum_k A_k\cos\left(\frac{[p_k-p_j]_{2\pi}}{n_k}\right),\\I_-^{\mathrm{ex}}&=\max_{1\le j\le K}\sum_k A_k\cos\left(\frac{[q_j-q_k]_{2\pi}}{n_k}\right).\end{aligned}}\tag{12}
$$


The values in (12) are suprema of strictly stable states. Coincident breakpoints and junctions with $n_k=2$ cause no exception, because all formula values are approached from the specified stable side. In general the endpoint state itself is not strictly stable.

**Proof.** For a fixed terminal phase $\Theta$ away from the finitely many saturation phases, Theorem 1 reduces arm k to the finite lattice


$$
\alpha=\frac{\Theta-\Phi_k+2\pi m}{n_k}\in\left(-\frac{\pi}{2},\frac{\pi}{2}\right),\qquad m\in\mathbb Z. \tag{13}
$$


Sine is strictly increasing on this interval. Therefore its largest and smallest admissible arm currents occur at


$$
\begin{aligned}\alpha_k^{\max}&=\frac{\pi}{2}-\frac{[p_k-\Theta]_{2\pi}}{n_k},\\\alpha_k^{\min}&=-\frac{\pi}{2}+\frac{[\Theta-q_k]_{2\pi}}{n_k}.\end{aligned}\tag{14}
$$


Because $n_k\ge2$, the remainders in $(0,2\pi)$ put both values strictly inside the interval. The integers can be chosen independently in distinct arms at fixed $\Theta$. Hence these extrema are simultaneously realized in a full configuration with positive-definite Hessian.

The upper current envelope is


$$
U(\Theta)=\sum_k A_k\cos\left(\frac{[p_k-\Theta]_{2\pi}}{n_k}\right).
$$


Between successive p breakpoints, each remainder decreases at unit speed, and $U$ is strictly increasing. Its supremum on such an interval is the left limit at its endpoint $p_j$, which is the first expression in (12). At coincident p values, approaching from below makes every corresponding remainder positive and tending to zero, so all limiting terms are correctly 1.

The lower current envelope is


$$
L(\Theta)=-\sum_k A_k\cos\left(\frac{[\Theta-q_k]_{2\pi}}{n_k}\right).
$$


Between successive q breakpoints, each remainder increases at unit speed, and $L$ is strictly increasing. Its infimum is therefore the right limit at the preceding $q_j$, giving the second expression in (12) after changing sign. Approaching from above simultaneously realizes all zero-remainder terms by strictly stable phases. The lattice characterization excludes any other stable configuration from improving either envelope. QED.

Equation (12) requires $O(K^2)$ evaluations of explicit cosine terms after forming the saturation phases; coincident phases can be merged. The mathematical result is exact, independently of whether the particular phase constants admit exact symbolic cosine values. Numerical evaluation still needs certified arithmetic if a numerical guarantee is desired.

## 4. Positive-saturation alignment and the parity law

Assume there exists $\Theta_*$ such that


$$
\exists\Theta_* \quad\forall k,\quad p_k\equiv\Theta_*\pmod{2\pi}. \tag{15}
$$


This is a substantive restriction on the flux biases. It does not encompass arbitrary phase offsets or arbitrary nonsinusoidal Josephson elements. Set


$$
\begin{aligned}S&=\sum_k A_k,\\D_E&=\sum_{\substack{k\\n_k\ \mathrm{even}}}A_k\left(1-\cos\frac{\pi}{n_k}\right),\\D_O&=\sum_{\substack{k\\n_k\ \mathrm{odd}}}A_k\left(1-\cos\frac{\pi}{n_k}\right),\\\delta&=\min(D_E,D_O).\end{aligned}\tag{16}
$$


### Theorem 3. Exact aligned-array threshold and parity criterion

Under (15),


$$
\boxed{\begin{aligned}
I_+^{\mathrm{ex}}&=S,\qquad I_-^{\mathrm{ex}}=S-\delta,\\
\eta_{\mathrm{ex}}&=\frac{I_+^{\mathrm{ex}}-I_-^{\mathrm{ex}}}{I_+^{\mathrm{ex}}+I_-^{\mathrm{ex}}}=\frac{\delta}{2S-\delta}.
\end{aligned}}\tag{17}
$$


In particular $\eta_{\mathrm{ex}}$ is strictly positive exactly when both even and odd arm lengths occur.

**Proof.** All positive candidates in (12) equal $S$. Since $q_k=p_k-n_k\pi$, the negative saturation phases have only two possible values: $\Theta_*$ for even $n_k$ and $\Theta_*-\pi$ for odd $n_k$. At an even reset the negative-current magnitude is $S$-$D_O$; at an odd reset it is $S$-$D_E$. Their maximum is $S$-$\delta$. If one parity group is absent, its deficit is zero and the relevant single reset gives $S$. If both are present, all deficit terms are positive. QED.

An equivalent explicit proof takes $t=[\Theta-\Theta_*]_{2\pi}$. The minimal stable phase in each even arm is $-\pi/2+t/n_k$. In an odd arm its remainder is $[t+\pi]_{2\pi}$. On each of the two open half-periods the negative-current magnitude decreases strictly; its suprema are the right limits at $t=0$ and $t=\pi$. This makes the role of winding sectors visible.

### Theorem 4. Sharp 1/5 bound and equality classification

For every aligned array of the present model,


$$
0\le\eta_{\mathrm{ex}}\le\frac15. \tag{18}
$$


Equality holds exactly when every positive-amplitude even arm has length 2, every positive-amplitude odd arm has length 3, and the total odd-arm amplitude is twice the total even-arm amplitude.

**Proof.** Write $S_E$ and $S_O$ for the two amplitude totals. For even $n_k\ge2$, $1-\cos(\pi/n_k)\le1$, with equality exactly at $n_k=2$. For odd $n_k\ge3$, the same deficit is $\le1/2$, with equality exactly at $n_k=3$. Therefore


$$
\delta\le\min(S_E,S_O/2)\le\frac{S_E+S_O}{3}=\frac S3. \tag{19}
$$


Equation (17) is strictly increasing in $\delta/S$, yielding (18). Equality throughout requires $S_O=2S_E$ and equality in every positive-amplitude deficit term, giving the stated classification; these conditions also suffice. QED.

More generally, if the allowed shortest even and odd lengths are $n_E$ and $n_O$, put $e=1-\cos(\pi/n_E)$, $o=1-\cos(\pi/n_O)$. Optimizing over nonnegative amplitudes with fixed total $S$ gives


$$
\max\eta_{\mathrm{ex}}=\frac{eo}{2(e+o)-eo}. \tag{20}
$$


Indeed $\delta\le\min(eS_E,oS_O)\le eoS/(e+o)$, and equality is obtained by using only the shortest allowed length in each parity group, with $S_E:S_O=o:e$. A zero-amplitude arm in this design optimization means that the arm is omitted; retaining its free internal islands at zero Josephson energy would introduce null modes and fall outside the strictly stable model. If additional prescribed arms must all carry strictly positive amplitude, (20) may be a supremum rather than an attained optimum.

### Proposition 2. A common stable branch attains the sharp design

Use two arms with $n=(2,3)$, amplitudes $(A,2A)$, and offsets satisfying (15). On the branch parametrized by $0< r<2\pi$,


$$
\alpha_2=\frac{\pi}{2}-\frac r2,\qquad \alpha_3=\frac{\pi}{2}-\frac r3,\qquad I(r)=A\cos\frac r2+2A\cos\frac r3. \tag{21}
$$


Both $\cos\alpha$ are positive. Moreover $I'(r)<0$ throughout the interval, and


$$
\lim_{r\to0^+}I(r)=3A,\qquad \lim_{r\to2\pi^-}I(r)=-2A. \tag{22}
$$


Consequently this same strictly stable branch contains one zero-current state and all currents in $(-2A,3A)$. Its two limits coincide with the global thresholds from (17), giving $\eta_{\mathrm{ex}}=1/5$. Unlike the general existence-envelope statement, this construction does not combine opposite extrema from different disconnected branches. Quasistatic ideal continuation on this branch reaches both limits; thermal escape, finite-rate driving, and retrapping remain outside the theorem.

## 5. Fourier family: exact obstruction and corrected static envelope

Take the dimensionless amplitudes and lengths inherited from [HC22],


$$
N\ge3,\quad L_N=\operatorname{lcm}(1,\ldots,N),\quad n_k=\frac{L_N}{k},\quad a_k=\frac{N+1-k}{N},\quad \Phi_k=\frac{n_k(k-1)\pi}{2}. \tag{23}
$$


The positive saturation phases are all $L_N\pi/2$, so Theorem 3 applies. All $n_k\ge2$: $L_N$ is a multiple of the coprime integers $N$ and $N-1$, hence $L_N\ge N(N-1)$. Let $S_N=(N+1)/2$ and compute $D_E$,$D_O$ using $a_k$ in (16). Then


$$
\eta_N^{\mathrm{ex}}=\frac{\min(D_E,D_O)}{N+1-\min(D_E,D_O)}. \tag{24}
$$


For $N=3$, $n=(6,3,2)$, $D_O=1/3$, $D_E=4/3-\sqrt3/2>1/3$. Thus $I_+^{\mathrm{ex}}=2$, $I_-^{\mathrm{ex}}=5/3$ and $\eta_3^{\mathrm{ex}}=1/11$.

For $N=4$, $n=(12,6,4,3)$, $D_O=1/8$. The length-4 arm alone contributes $(1/2)(1-\sqrt2/2)>1/8$ to $D_E$. Hence $I_+^{\mathrm{ex}}=5/2$, $I_-^{\mathrm{ex}}=19/8$ and $\eta_4^{\mathrm{ex}}=1/39$.

### Theorem 5. The full stable-existence asymmetry vanishes with $N$

Define


$$
u_N=\frac{\pi^2(N+1)(N+2)}{24L_N^2}.
$$


Then $0< u_N<2$ and


$$
0< u_N<2,\qquad \eta_N^{\mathrm{ex}}\le\frac{u_N}{2-u_N}=O(N^{-2}). \tag{25}
$$


**Proof.** The elementary inequality $1-\cos x\le x^2/2$ gives


$$
\delta\le\frac{D_E+D_O}{2}\le\frac{\pi^2}{4L_N^2}\sum_{k=1}^N a_k k^2.
$$


The finite sum is exactly $(N+1)^2(N+2)/12$. Dividing by $S_N$ gives $\delta/S_N\le u_N$ and (25) follows from (17). Since $L_N\ge N(N-1)$,


$$
u_N\le\frac{\pi^2(N+1)(N+2)}{24N^2(N-1)^2}.
$$


For $N\ge3$, $(N+1)(N+2)/N^2\le20/9$ and $(N-1)^2\ge4$, while $\pi^2<16$, giving $u_N\le10/27<2$. The same bound is $O(N^{-2})$. No prime-number asymptotic for the least common multiple is required. QED.

The reduced Fourier efficiency $(N-1)/(N+1)$ and (24) are different mathematical objects. The former maximizes the selected synchronous curve over phase without imposing all internal stability conditions. The latter optimizes over **all** strictly stable winding sectors. Neither, without an initialization and dynamical protocol, is a universal prediction for measured switching currents.

### Theorem 6. The selected synchronous zero-winding branch loses stable zero bias

Write $x=\varphi_1-\pi/2$ on the selected branch. Then $\alpha_k=kx+\pi/2$ and the inherited Fourier curve is


$$
J_N(x)=\sum_{k=1}^N a_k\cos(kx)=\frac{\left(\frac{\sin((N+1)x/2)}{\sin(x/2)}\right)^2-(N+1)}{2N}. \tag{26}
$$


Its strictly stable phase interval, modulo $2\pi$, is exactly $-\pi/N< x<0$. On this interval J_N is strictly increasing, and its lower limit is


$$
b_N=\frac{\cot^2(\pi/(2N))-(N+1)}{2N}. \tag{27}
$$


For $N=3$ this is -1/6. For $N=4$ it is $(\sqrt2-1)/4>0$, and it is positive for all $N\ge5$. Thus for $N\ge4$ this selected branch contains no strictly stable zero-current state, even though Proposition 1 guarantees one in the full circuit.

**Proof.** By Theorem 1 stability is equivalent to $\sin(kx)<0$ for every $1\le k\le N$. Taking x in $(-\pi,0)$, induction on k gives precisely $(-\pi/N,0)$. Each term of $J_N'(x)=-\sum_k k a_k\sin(kx)$ is positive there. Substitution gives (27). For $N\ge5$, convexity of tan on $[0,\pi/4]$ implies $\tan(\pi/(2N))<2/N$, hence $\cot^2(\pi/(2N))>N^2/4>N+1$. $N=3$ and 4 use exact elementary angles. QED.

### Proposition 3. An exact four-arm false-positive zero-bias equilibrium

For $N=4$ let


$$
y_0=\frac{\sqrt{5+4\sqrt5}-1}{4},\qquad x_0=-\arccos y_0. \tag{28}
$$


The reduced model has $J_4(x_0)=0$ and $J_4'(x_0)>0$, but the full current-biased Hessian has exactly two negative directions.

**Proof.** With $y=\cos x$,


$$
2J_4(x)=P(y)=4y^4+4y^3-y^2-y-1.
$$


Putting $z=2y^2+y$ gives $P=z^2-z-1$, so (28) is a zero. Exact rational evaluations $P(2/3)=-11/81$ and $P(11/16)=545/16384$, and monotonicity of $P$ for $y\ge1/2$, show $y_0$ in $(2/3,11/16)$. Since $11/16<\sqrt2/2$ and $y_0>1/2$, one has $-\pi/3< x_0<-\pi/4$. $P'(y)>0$ on this interval implies $J_4'(x_0)>0$. The first three arm cosines are positive, whereas $\cos\alpha_4=-\sin(4x_0)<0$. The fourth arm has $n_4=3$ and contributes exactly two negative internal dimensions in (6); the terminal coefficient is positive. QED.

At every $N\ge3$, the reduced reverse extremum $x=-2\pi/(N+1)$ is also a transverse saddle. Indeed $\cos\alpha_k=\sin(2\pi k/(N+1))$, so the negative index is at least $\sum_{k>(N+1)/2}(n_k-1)$, even though the terminal derivative vanishes at the reduced extremum.

## 6. What terminal-only additions can and cannot change

At a synchronous equilibrium with $n_k\ge2$ and $w_k<0$, take $t=0$ and a nonzero zero-sum internal $d$ in that arm. Equation (5) gives $Q<0$. Any additional potential depending only on terminal phase and/or the total phase of each arm has zero second variation on this perturbation. It therefore cannot remove the negative direction. An imposed terminal phase likewise does not remove it. This argument covers terminal inductive potentials and similar static additions, but not added internal-node couplings, individual phase clamps, or active constraints changing the admissible configuration space.

With passive linearized RCSJ dynamics $Cz''+Gz'+Hz=0$, where $C$ is positive definite and $G$ is positive semidefinite, a negative eigenvalue of $H$ implies an exponentially growing mode. The least eigenvalue of $\lambda^2C+\lambda G+H$ is negative at $\lambda=0$ and positive for sufficiently large positive $\lambda$, so continuity gives a positive real root of its determinant. This is a standard stability argument; no claim is made that arbitrary active or nonconservative feedback is impossible.

## 7. Relation to other Josephson synthesis constructions

Earlier series-parallel-array work by Lewandowski [LEW91, LEW92] already treats phase states, energy stability, and multivalued flux-dependent critical currents. The official abstracts were inspected, but the complete papers were not obtained, so the present formulas cannot yet be claimed distinct from their full analytical results. The accessible paper [AL04] reports the instability of higher-phase configurations for sinusoidal junctions and cites [AL02]. Its term “higher phase state” concerns an individual junction's cosine sign and must not be identified with every nonzero integer winding sector in (7).

An accessible contemporary account [LEWA91] defines a critical-current envelope over stationary phase-state curves (Eq. (18), p. 854) and explicitly distinguishes it from the energy envelope and dynamically selected critical currents (p. 855). Its general model has two parallel arms with possibly unequal junctions and lumped inductances; the stationary phase locus is determined numerically (Eq. (9), p. 846). Those statements do not by themselves supply the present positive-definite full-Hessian classification or the arbitrary-K finite-candidate formula. Nevertheless, neither the envelope concept nor its distinction from switching is a new contribution of this note.

The SQUID ratchet of Zapata et al. [ZBSH96] predates modern diode terminology and already uses a series-pair phase construction. Its full text states an initial phase equality for identical overdamped junctions and reports checks with independent junction phases. Consequently symmetric phase reduction and its applicability checks are established methodological territory; the present work is not the first use or first general criticism of such reductions.

Bozkurt et al. [BBFA23] synthesize arbitrary energy-phase relationships using parallel two-junction arms and a correctly minimized internal energy. Their construction allows independently chosen phase offsets and unequal junctions within an arm. It is not constrained by (15) or by the identical-within-arm assumption, and is not contradicted by the 1/5 bound. Its near-ideal diode designs remain an essential nearest-work comparison.

Banszerus et al. [BAN25] experimentally implement a hybrid Josephson rhombus with tunable couplings and an internal-phase energy model. That experimental paper addresses a wider hardware realization and experimental functionality. The present results supply an exact finite-array classification under a more restricted classical model, not an experimental improvement or a universal efficiency bound.

The inspected full text of [HC22] imposes a zero-vortex choice and reduces equal junctions to equal phases, including in its RCSJ reduction. It does not supply an individual internal-phase clamp or a transverse-stability calculation. The distinction established here is precisely between that reduced invariant subspace and the full circuit with free internal islands. A reduced trajectory can be a valid exact symmetric solution while being unstable to perturbations outside its symmetry subspace.

## 8. Limits and verification status

The statements assume conventional sinusoidal junctions, exact equality within each arm, no additional internal-node couplings, and all $n_k\ge2$. A single-junction arm can have negative cosine without an internal unstable subspace, so Theorem 1 and the ensuing threshold formulas cannot simply be extended to $n_k=1$. Nonidentical series junctions can also support stable mixed-curvature configurations, invalidating the simple phase lattice.

The proof classifies positive-definite static equilibria and treats critical limits as suprema. It does not conflate negative curvature with every possible notion of marginal or nonlinear stability. It does not predict thermal switching statistics, finite-rate hysteresis, phase-slip transition probabilities, retrapping, or a global attracting basin. The common-branch example in Proposition 2 provides a controlled quasistatic construction; the general formulas do not guarantee that opposite extrema are reachable from the same prescribed initial state.

All results above are written mathematical derivations awaiting independent review. Exact arithmetic identities and direct small-array branch enumeration can check implementation, but do not replace the all-parameter proofs. The inspected materials did not establish whether (12), (17), or (18) appear in the older phase-state literature. The missing full texts of [LEW91], [LEW92], and [AL02] are a substantive novelty gap; search absence is not evidence that it is closed.

## References and access scope

[HC22] R. Haenel and O. Can, *Superconducting diode from flux biased Josephson junction arrays*, arXiv:2212.02657v1 (2022), https://arxiv.org/abs/2212.02657; full text https://arxiv.org/pdf/2212.02657. Full six-page PDF inspected. The available arXiv metadata listed v1 only and no journal reference. Relevant original locations: Section II A, Eqs. (1)-(5); Section II B, Eqs. (8)-(15); Section III A before Eq. (17).

[ZB14] D. Zelazo and M. Burger, *On the Definiteness of the Weighted Laplacian and its Connection to Effective Resistance*, 53rd IEEE Conference on Decision and Control (2014). Full text https://connect-lab-technion.github.io/Publications/Zelazo_CDC14.pdf inspected. General signed-Laplacian definiteness is prior art; the present note does not claim that general principle.

[BBFA23] A. M. Bozkurt, J. Brookman, V. Fatemi and A. R. Akhmerov, *Double-Fourier engineering of Josephson energy-phase relationships applied to diodes*, SciPost Physics 15(5), 204 (2023), DOI https://doi.org/10.21468/SciPostPhys.15.5.204. Full text https://pure.tudelft.nl/ws/portalfiles/portal/169408159/SciPostPhys_15_5_204.pdf inspected.

[BAN25] L. Banszerus et al., *Hybrid Josephson Rhombus: A Superconducting Element with Tailored Current-Phase Relation*, Physical Review X 15, 011021 (2025), DOI https://doi.org/10.1103/PhysRevX.15.011021. Publisher https://journals.aps.org/prx/abstract/10.1103/PhysRevX.15.011021; full text https://manfragroup.org/wp-content/uploads/2025/11/2025.02.04_PhysRevX.15.011021.pdf inspected.


[LEW91] S. J. Lewandowski, *dc properties of series-parallel arrays of Josephson junctions in an external magnetic field*, Physical Review B 43, 7776 (1991), DOI https://doi.org/10.1103/PhysRevB.43.7776. Official metadata and abstract inspected at https://journals.aps.org/prb/abstract/10.1103/PhysRevB.43.7776; complete text not obtained.

[LEWA91] S. J. Lewandowski, *Stationary Properties of Superconducting Interferometers*, Acta Physica Polonica A 80, 841–856 (1991), DOI https://doi.org/10.12693/APhysPolA.80.841. Full sixteen-page text inspected at https://przyrbwn.icm.edu.pl/APP/PDF/80/a080z6p09.pdf. Relevant locations: two-arm model, p. 842; phase-locus equation (9), p. 846; current envelope, Eq. (18), p. 854; energy-envelope and dynamical distinction, p. 855.

[LEW92] S. J. Lewandowski, *Stationary states of superconducting interferometers with series junctions*, Physical Review B 45, 2319 (1992), DOI https://doi.org/10.1103/PhysRevB.45.2319. Official metadata and abstract inspected at https://journals.aps.org/prb/abstract/10.1103/PhysRevB.45.2319; complete text not obtained.

[AL02] I. S. Abal'osheva and S. J. Lewandowski, *Dynamics of Josephson multi-junction systems: Stable and metastable states*, Superconductor Science and Technology 15, 1220 (2002), DOI https://doi.org/10.1088/0953-2048/15/8/309. Metadata and its discussion in [AL04] available; complete text not obtained. Its detailed theorems have not been independently inspected.

[AL04] I. S. Abal'osheva and S. J. Lewandowski, *Dynamics of the Josephson Multi-Junction Systems with Junctions Characterized by Non-Sinusoidal Current—Phase Relationship*, Acta Physica Polonica A 106, 687 (2004), DOI https://doi.org/10.12693/APhysPolA.106.687. Full text inspected at https://przyrbwn.icm.edu.pl/APP/PDF/106/a106z517.pdf; its Section 1 and reference [3] identify the related 2002 stability work.

[ZBSH96] I. Zapata, R. Bartussek, F. Sols and P. Hänggi, *Voltage Rectification by a SQUID Ratchet*, Physical Review Letters 77, 2292–2295 (1996), DOI https://doi.org/10.1103/PhysRevLett.77.2292. Full text inspected at https://www.physik.uni-augsburg.de/theo1/hanggi/Papers/187.pdf; preprint https://arxiv.org/abs/cond-mat/9605171.

Search date: 2026-11-28 Asia/Shanghai. The references are primary papers; the access scope above distinguishes retrieved full texts from abstract-only or bibliographic checks. Further novelty review should include current-phase synthesis, arbitrary-winding Josephson arrays, and static versus switching thresholds, not only the exact terminology used in this manuscript.
