# Risk Budgets under Scenario Mixing: Exact Tail Profiles and Finite-Spectrum Complexity

## Abstract

Replacing an uncertain set of loss distributions by its mixture convex hull changes tail risk, even when every original scenario satisfies the same risk budgets. We solve this change exactly for bounded nonnegative losses subject to any finite collection of continuous concave distortion-risk budgets. The entire family of worst upper-tail expected shortfalls is encoded by the explicit function
$$
f(s)=s\min\{M,\min_\ell v_\ell/g_\ell(s)\},\qquad f(0)=0.
$$
At tail mass $r$, the original worst risk is $f(r)/r$, and the worst risk after scenario mixing is $\operatorname{cav}f(r)/r$. At most two feasible Bernoulli scenarios attain each mixed optimum. This gives an exact test for zero mixing loss at every tail level. For a single distortion, zero loss for every budget is equivalent to concavity of $s/g(s)$; power distortions satisfy this condition, whereas every nonidentity finite concave polygonal distortion fails it. We also derive the complete budget-dependent phase diagram for a mean–CVaR risk measure.

We connect these distributional results to finite randomized minimax decisions on the entire action simplex. For CVaR at tail mass $q$, the price of mixing adversarial rows has an exact bounded-loss formula and the sharp dimension-free factor $2-q$, attained in the limit by finite rational cyclic matrices. The original pure-row objective has a polynomial $(2-q+\epsilon)$-approximation. The mixed-row objective has a multiplicative FPTAS, extended to every fixed finite spectral dimension. Conversely, every fixed nonidentity rational polygonal distortion is strongly NP-complete on a fixed global alphabet of at most four costs, with only three costs in any row and an inverse-linear gap; binary rows admit exact polynomial optimization. The sharper three-cost CVaR construction, its full stability proof, and the upper-set approximation algorithms are included. No constant-error hardness or unrestricted PTAS classification is claimed.

## 1. Question, conventions, and contribution

### 1.1. What does scenario mixing cost?

A risk budget describes what each plausible loss distribution is permitted to do. A modeler may nevertheless choose to optimize over mixtures of those distributions, for example to obtain a common-threshold formulation. The resulting uncertainty set can have larger tail risk. The useful question is quantitative: which budgets preserve tail risk under mixing, how much can risk increase when they do not, and what computational benefit accompanies that increase?

Throughout, a mixture of laws means a random choice of a scenario followed by a draw from that scenario. It does not mean the distribution of an arithmetic weighted average of losses. Expected shortfall and conditional value-at-risk are used synonymously, including the usual fractional quantile atom. The parameter $r\in(0,1]$ denotes upper-tail mass; the corresponding confidence level is $1-r$. For bounded losses,
$$
\operatorname{ES}_r(X)=\operatorname{CVaR}_r(X)
=\min_{\eta\in\mathbb R}\{\eta+r^{-1}\mathbb E(X-\eta)_+\}.
$$

The distributional class allows arbitrary probability laws on $[0,M]$. Its mixture hull uses only finite mixtures; the extremizers proved below need at most two scenarios. Distortions in the analytic theorems are continuous, nondecreasing, concave functions normalized by $g(0)=0$ and $g(1)=1$. Complexity theorems impose separate finite rational representations. They do not assume that an arbitrary continuous real function is a finite computational input.

For the matrix results, $C\in\mathbb Q_{\ge0}^{m\times n}$ is explicitly listed. The player selects any $p\in\Delta_n$. The pure-row objective applies risk to $C_{iJ}$ and then maximizes over a deterministic row $i$. The mixed-row objective instead lets the adversary choose a distribution of $I$, independently of $J$, and applies risk to the joint loss $C_{IJ}$. Neither objective includes extra player constraints or exogenous state transitions. Their difference is part of the result.

### 1.2. Main structure and mathematical increments

The central result is the exact pair of original and mixture-hull tail profiles in Lemma G1 and Theorem G2. The same function also gives the stop-loss envelope and the least increasing-convex-order upper model in Corollary G3. For a single distortion, its budget class has unchanged worst ES at every target tail, for every positive budget, precisely when $s/g(s)$ is concave, as proved in Theorem J1. This criterion distinguishes risk families and yields the explicit mean–CVaR phase diagram in equations (I2)–(I6). The least common upper model is not asserted to be a feasible mixture, and the two attaining scenarios can depend on the target tail mass.

The finite optimization results then quantify both cost and benefit of the model change. Theorem B and Corollary C determine the exact CVaR multiplicative and additive prices, with a lower witness that works for every player distribution. Lemma D identifies the precise dimension-dependent benefit of action randomization. Theorems E, F, and H give actual rational algorithms: a constant approximation for the original objective and an FPTAS for the mixed objective with fixed spectral dimension. Optimizing a player distribution and a CVaR threshold jointly is not treated as a linear program; each LP fixes its threshold parameters first.

Theorem S proves the pure-row complexity dichotomy for every fixed finite rational spectrum. Its hardness uses a genuine kink of the distortion to make a Boolean tent while implementing all probability equalities by objective rows. A uniform stability analysis gives the quantitative gap. Appendix O includes the complete CVaR-specific three-cost proof, which is stronger in alphabet size and in its $2^t$ parameter dependence than the general theorem. Appendix U includes the complete bounded-incidence and laminar upper-set approximation proof. These earlier results remain valid with their original hypotheses.

### 1.3. Relation to the closest literature

The CVaR threshold representation is classical [RU02]. Zhu and Fukushima [ZF09] obtain common-threshold representations for mixture ambiguity; our use of minimax for fixed player distributions inherits that method. Delage, Kuhn, and Wiesemann [DKW19] provide general structural theory of when randomized decisions can reduce risk. The decision variable here changes probabilities on listed actions, while the scenario model determines whether the adversary mixes inside risk evaluation.

Mao, Wang, and Wu [MWW26, Proposition 1(b), Proposition 2, and Theorem 1(b)] identify common upper models through stop-loss envelopes, their invariance under mixture convexification, and the equality between robust ES and model aggregation on convex uncertainty sets. Those order-theoretic mechanisms are prior results. The budget-induced profile, its explicit solution, attainability, and risk-function classification are the specialized objects determined here.

Pesenti, Wang, and Wang [PWW25, Example 7(5)] already include uncertainty sets specified by multiple concave distortion budgets. Their concentration-based analysis and Example 9 connect robust VaR and ES, while their main concave-envelope operation acts on the target distortion. Our envelope acts on the budget-induced tail profile and quantifies changing the uncertainty set to its mixtures. Neither the definition of the risk-budget class nor the general original-set extremal route is claimed as a new framework.

Asimit and coauthors [ABCHK17, Section 2.2 and Example 2.1] also distinguish robust ES on an original scenario set and on its mixture hull. Finite quantile guessing and LP certificates are established in multidimensional CVaR work [KM18]; the appendix states precisely what is inherited. Small cost alphabets also occur in different risk-equilibrium models [MM20, GMM21]. The present dichotomy is confined to the single-distribution, pure-row minimax model defined above.

The inspected primary material includes the complete accepted DKW19 manuscript, the complete ZF09 author report, the complete MWW26 and PWW25 author manuscripts, and the published ABCHK17 text. The final full texts of MM20 and GMM21 were unavailable; comparisons to them are restricted to verified bibliographic records and abstracts. The contribution claims concern the explicit theorems proved here and the documented comparisons, not an exhaustive global priority certification.

### 1.4. A concrete calibration

Take losses in $[0,1]$ and require every original scenario to have $\operatorname{CVaR}_{1/2}\le1/2$. The Bernoulli loss equal to one with probability $1/4$, and the constant loss $1/2$, both obey that budget. Mixing them with respective weights $2/3$ and $1/3$ gives positive mass exactly $1/2$ and $\operatorname{CVaR}_{1/2}=2/3$. Theorem B proves that no mixture of any budget-feasible scenarios can exceed this value. Theorem G2 explains how the entire tail curve changes:

| Target tail mass $r$ | Original worst $\operatorname{ES}_r$ | Mixed worst $\operatorname{ES}_r$ |
|---|---|---|
| $1/4$ | $1$ | $1$ |
| $1/2$ | $1/2$ | $2/3$ |
| $3/4$ | $1/2$ | $5/9$ |
| $1$ | $1/2$ | $1/2$ |

The attaining mixture may vary with the row of this table. A four-column matrix with four cyclic indicator rows and one constant $1/2$ row realizes these calibration values after player optimization. Its pure-row optimum at tail $1/2$ is $1/2$, whereas its mixed-row optimum is $2/3$; the difference cannot be removed by choosing a different action distribution.

### 1.5. Organization and notation

Part I gives the general risk-budget theorem, curvature criterion, and explicit phase diagram. Part II studies finite matrix optimization and its algorithms. Part III supplies the uniform finite-spectrum hardness proof. Appendices O and U contain the full earlier special-case proofs; theorem labels inside Appendix O refer locally to that appendix. Appendix R describes exact finite diagnostics. The prefix letters G, J, I, A, H, and S keep theorem and equation references distinct across the new parts. The elementary CVaR facts used in the main text are also proved in Appendix O, Section 2.

| Symbol | Meaning |
|---|---|
| $M$ | Maximum loss in the general budget and matrix sections |
| $g_\ell,v_\ell$ | Distortion risk criterion and its budget |
| $r,q$ | Target and base upper-tail masses |
| $f,F=\operatorname{cav}f$ | Original and mixture-hull upper partial-expectation profiles |
| $V,W$ | Optimized pure-row and mixed-row risks |
| $B,d$ | Best pure-action maximum loss and $\min(m,n)$ |
| $k$ | Number of spectral components, fixed in the FPTAS theorem |
| $N,M_{\mathrm{cl}}$ | Variables and clauses in SAT reductions; their proofs use local $M$ for the clause count |

# Part I. Exact risk-budget profiles and no-loss classification

## G. Exact convexification of finitely many concave distortion budgets

Let M > 0. A distortion means a continuous nondecreasing concave function g:[0,1]→[0,1] with g(0)=0 and g(1)=1. For a nonnegative bounded loss X define

$$
\rho_g(X)=\int_0^M g(\mathbb P(X > x))\,dx.
$$

Fix finitely many such distortions g_1,...,g_h and budgets 0 < v_l≤M. Let A be the class of laws on [0,M] satisfying all rho_{g_l}(X)≤v_l. Its finite mixture hull consists of laws obtained by first choosing a scenario and then sampling from that scenario's law; it does not mean the law of a numerical convex combination of losses.

For s > 0 put

$$
z(s)=\min\left\{M,\min_l\frac{v_l}{g_l(s)}\right\},\qquad
f(s)=s z(s),\qquad f(0)=0,
\qquad F=\operatorname{cav}_{[0,1]} f.
\tag{G1}
$$

Here cav denotes the least concave majorant. Since g_l(s)≥s > 0, the definition is finite. The function f is continuous, including at zero because 0≤f(s)≤Ms; it is nondecreasing because every s/g_l(s) is nondecreasing. Its endpoint values are f(0)=0 and f(1)=v_min:=min_l v_l. Consequently F is continuous, nondecreasing, F(0)=0, F(1)=v_min, and F(s)≤Ms. To see monotonicity of F, note that the constant v_min is a concave majorant, hence F≤v_min=F(1); a concave function bounded above by its right endpoint cannot decrease. Concavity together with F(0)=0 and F(s)≤Ms then gives all its slopes between 0 and M, so F is M-Lipschitz.

**Lemma G1 (exact unconvexified tail budget).** For each s in (0,1],

$$
\sup_{X\in A}\operatorname{CVaR}_s(X)=\frac{f(s)}s=z(s).
\tag{G2}
$$

The supremum is attained by X_s=z(s) Ber(s), with X_0=0 used at s=0.

*Proof.* Let eta be an upper-s-tail quantile of X, chosen so that P(X > eta)≤s≤P(X≥eta). It can be chosen in [0,M]. For 0≤x < eta, P(X > x)≥s. For x > eta, P(X > x)≤s. Concavity and g(0)=0 give g(u)≥u g(s)/s for 0≤u≤s. Therefore

$$
\rho_g(X)\ge \eta g(s)+\frac{g(s)}s\mathbb E(X-\eta)_+
=g(s)\operatorname{CVaR}_s(X).
\tag{G3}
$$

This also holds when eta=0, s=1, or the quantile has an atom; the CVaR threshold formula accounts for splitting a quantile atom. Applying (G3) for every budget and using X≤M proves the upper bound. For X_s, rho_{g_l}(X_s)=z(s)g_l(s)≤v_l, and its upper s-tail equals its nonzero value z(s). QED.

**Theorem G2 (two-scenario sharp convexification).** For every target tail r in (0,1],

$$
\sup_{Z\in\operatorname{mix}(A)}\operatorname{CVaR}_r(Z)
=\frac{F(r)}r.
\tag{G4}
$$

The maximum is attained by a mixture of at most two members of A, each a two-point Bernoulli loss. In particular, the precise convexification gap in this tail is

$$
\frac{F(r)-f(r)}r.
\tag{G5}
$$

There is zero convexification loss at every target tail r if and only if f itself is concave.

*Upper-bound proof without a minimax interchange.* The upper r-tail expectation r CVaR_r(Z) is the maximum of E[Z xi] over selectors 0≤xi≤1 with E xi=r. A quantile selector, with a fractional choice on its threshold atom, attains it. For a mixture with scenario probabilities lambda_k, let s_k=E[xi|k]; then sum lambda_k s_k=r. The conditional selected expectation is at most the largest s_k-tail expectation of X_k. Lemma G1 bounds it by f(s_k), with the s_k=0 case interpreted as zero. Thus

$$
r\operatorname{CVaR}_r(Z)
\le\sum_k\lambda_k f(s_k)
\le\sum_k\lambda_k F(s_k)
\le F\left(\sum_k\lambda_k s_k\right)=F(r).
$$

*Attainment and the two-scenario assertion.* The concave-envelope formula is

$$
F(r)=\max_{0\le a\le r\le b\le1}
\left\{\frac{b-r}{b-a}f(a)+\frac{r-a}{b-a}f(b)\right\},
\tag{G6}
$$

where a=b=r is interpreted as f(r). For completeness, take the convex hull in R^2 of the compact graph {(s,f(s))}. Its maximal height at coordinate r is a concave majorant and is below every concave majorant by Jensen's inequality, hence equals F(r). A point on this upper boundary is representable by at most three graph points by elementary planar convex-hull theory. If three distinct coordinates occur, adjust their weights along a nonzero vector that preserves total weight and mean coordinate; choose the sign that does not decrease height, and continue until a weight vanishes. Maximality forces the height to remain F(r), leaving at most two points. This also proves attainment in (G6).

Choose the resulting weights lambda=(b-r)/(b-a) and 1-lambda, and mix X_a and X_b. Because budgets are positive, X_s has positive mass exactly s whenever s>0. The mixture's positive mass is lambda a+(1-lambda)b=r and its expectation is lambda f(a)+(1-lambda)f(b)=F(r). Its upper r-tail comprises precisely all positive outcomes, proving CVaR_r=F(r)/r. At a=b=r use X_r alone. QED.

If a budget is zero, the corresponding distortion dominates expectation, forcing X=0 almost surely; all statements reduce to zero. The case M=0 is also trivial. Continuity and g(0)=0 are part of the theorem's hypotheses; no assertion about discontinuous endpoint distortions is being inferred here.

**Corollary G3 (exact stop-loss envelope and least increasing-convex-order upper bound).** For eta≥0,

$$
H(\eta):=\sup_{X\in A}\mathbb E(X-\eta)_+
=\max_{s\in[0,1]}\{f(s)-\eta s\}
=\max_{s\in[0,1]}\{F(s)-\eta s\}.
\tag{G7}
$$

The maximum is nonnegative because s=0 is available, so a positive-part sign is optional. Each maximizing arm is achieved by X_s. For eta < 0, H(eta)=v_min-eta.

*Proof.* For any X let s=P(X > eta). If s=0 the stop-loss value is zero. Otherwise the upper s-tail consists of exactly the outcomes above eta, so

$$
\mathbb E(X-\eta)_+=s\operatorname{CVaR}_s(X)-\eta s
\le f(s)-\eta s.
$$

Conversely E(X_s-eta)_+=[f(s)-eta s]_+. The conjugates of f and its least concave majorant agree: any point of the latter is a convex combination of graph points, whose linear functional cannot exceed the largest such functional at a graph point. For eta < 0, the objective is EX-eta and sup EX=v_min, attained by the constant v_min loss. QED.

Let U be uniform on (0,1) and Y=F'_+(U), defining the derivative arbitrarily at its null set of exceptions. Then 0≤Y≤M, EY=F(1)=v_min, and

$$
\mathbb E(Y-\eta)_+=\max_{s\in[0,1]}\{F(s)-\eta s\}=H(\eta).
\tag{G8}
$$

Indeed F is an absolutely continuous concave function, whose nonincreasing derivative is Y's upper quantile and integrates to F(s). The positive portion of F'(s)-eta is an initial interval, yielding (G8). The stop-loss characterization of increasing convex order now makes Y the least common increasing-convex-order upper bound of A and also of its finite mixture hull. For every r, CVaR_r(Y)=F(r)/r and some two-scenario mixture attains that one target value. These statements do **not** imply that Y belongs to the mixture hull, nor that every other risk functional at Y is attainable by mixtures.

**Finite explicit-matrix sharpness for one distortion.** Fix rational M,v > 0 and a rational PWL distortion g. For any rational success probability s=k/n and rational z(s)=min(M,v/g(s)), include n cyclic rows on n columns, each equal to z(s) on k consecutive columns and zero elsewhere. Under uniform columns their rho_g risk is at most v. Under an arbitrary column distribution, the uniform mixture of these rows has exactly the Bernoulli law X_s, independently of that distribution.

For two rational success probabilities a,b, use a common denominator n and the two cyclic row families, plus a constant-v row. The pure-row optimum is exactly v: the constant row forces the lower bound and uniform columns achieve it. A mixture of the cyclic blocks with mean success probability r yields the lower certificate [lambda f(a)+(1-lambda)f(b)]/r for the mixed-scenario target CVaR_r, uniformly in the column distribution. Rational a,b approximating the envelope contact points make this approach F(r)/r by continuity. Thus the all-matrix optimized calibration bound is sharp as a supremum over finite rational matrices, with at most four cost values {0,v,z(a),z(b)}. Exact realization is available whenever suitable maximizing contact points are rational; it is not claimed for all rational PWL data, whose tangencies may be irrational. This is an existential sharpness construction, not a claim of polynomial dimension in the bit lengths of the rational contact points.

**Corollary G4 (many power budgets have no tail convexification loss).** Suppose every g_l(s)=s^{beta_l} with 0 < beta_l≤1. Then

$$
f(s)=\min\{Ms,\min_l v_l s^{1-beta_l}\}
\tag{G9}
$$

is concave, since each arm is concave and the hypograph of their minimum is the intersection of their convex hypographs. For beta_l=1, regard the arm v_l s^0 as the constant v_l, including at zero; the Ms arm makes f(0)=0. Therefore, for all r,

$$
\sup_{Z\in\operatorname{mix}(A)}\operatorname{CVaR}_r(Z)
=\sup_{X\in A}\operatorname{CVaR}_r(X)
=\min\{M,\min_l v_l/r^{beta_l}\}.
\tag{G10}
$$

This conclusion concerns all upper-tail ES objectives. It neither asserts convexity of A nor identifies its entire mixture hull.

## J. Universal no-loss criterion for a single distortion

Fix a continuous normalized nondecreasing concave distortion g. Define

$$
h(s)=\frac{s}{g(s)}\quad(0 < s\le1),\qquad
h(0):=\lim_{s\downarrow0}\frac{s}{g(s)}.
\tag{J1}
$$

This limit exists in [0,1]: concavity of g makes g(s)/s nonincreasing in s, so h is nondecreasing, and g(s)≥s implies h(s)≤1. Equivalently,

$$
h(0)=1/g'_+(0),
\tag{J2}
$$

with 1/infinity=0 and with the right derivative at zero understood as an extended limit of secant slopes. This definition makes h continuous on [0,1]. In particular, for the identity distortion g(s)=s, one has h(s)=1 everywhere, including h(0)=1. The value h(0) must not be replaced by zero unless the limit is zero.

**Theorem J1 (universal no-loss criterion).** The following statements are equivalent:

1. For every M > 0, every budget 0 < v≤M, and every target tail r in (0,1], the class {X in [0,M]:rho_g(X)≤v} and its finite mixture hull have the same maximum CVaR_r.
2. For one fixed M > 0, the same equality holds for every 0 < v≤M and every r in (0,1].
3. h(s)=s/g(s) is concave on (0,1].
4. The continuous extension (J1) of h is concave on [0,1].

*Proof.* Statements 3 and 4 are equivalent by taking limits in the concavity inequality at an endpoint; the limit in (J1) exists and is finite. Statement 1 implies 2 immediately.

Suppose 4 holds. For any M,v, the single-budget function in (G1), including its value at zero, is

$$
f_{M,v}(s)=\min\{Ms,vh(s)\}\quad(0\le s\le1).
\tag{J3}
$$

At zero the right hand side is min(0,vh(0))=0, regardless of whether h(0) vanishes. Both arms are concave, and the intersection of their convex hypographs is the hypograph of their minimum. Hence f_{M,v} is concave. Theorem G2 gives equality of the original and mixed maxima at every target tail, proving 1.

Conversely suppose 2 holds and put R=v/M. Theorem G2 implies concavity on [0,1] of

$$
f_{M,v}(s)/v=\min\{s/R,h(s)\}\quad(s > 0).
\tag{J4}
$$

As R decreases to zero, this function converges pointwise to h(s) for every s > 0. Indeed, g(s) > 0 and for all R≤g(s) the second arm is already the minimum. Passing to the limit in the concavity inequality for any two points x,y > 0 and any convex weight proves that h is concave on (0,1], which is 3. No assertion about the value of this pointwise limit at zero is needed: (J4) is zero there for every R, whereas the continuous extension h(0) may be positive. Concavity of the continuous extension follows separately from the endpoint-limit argument. QED.

The same proof shows that an arbitrarily small sequence of positive budgets v/M decreasing to zero is sufficient for the necessity direction, provided every target tail has no loss along that sequence. The normalized size M otherwise plays no role in the criterion.

**Corollary J2 (finite PWL distortions).** Among continuous normalized nondecreasing concave distortions with finitely many linear pieces, the identity is the only one having zero convexification loss at every budget and every target tail. This conclusion holds without a rationality assumption and therefore includes every fixed rational finite spectral distortion.

*Proof.* The identity has h=1, which is concave, so Theorem J1 applies. If g is not the identity, it has a first genuine interior slope decrease at some r_0 in (0,1). Let a > 0 be its initial slope and b < a its slope immediately to the right of r_0, with b≥0. Before r_0, g(s)=as and h(s)=1/a. On a nonempty interval immediately after r_0,

$$
g(s)=bs+(a-b)r_0,\qquad
h'(s)=\frac{(a-b)r_0}{[bs+(a-b)r_0]^2} > 0.
\tag{J5}
$$

Thus the left derivative of h at r_0 is zero and its right derivative is

$$
h'_+(r_0)=\frac{a-b}{a^2r_0} > 0.
\tag{J6}
$$

The derivative of a concave function cannot increase at an interior point. Hence h is not concave, and Theorem J1 rules out the all-budget no-loss property. QED.

There is a stronger concrete failure statement. For every budget ratio 0 < R=v/M < g(r_0)=ar_0, the convexification loss is strictly positive at the target tail r_0 itself. To see this, set s_0=R/a < r_0 and choose y > r_0 sufficiently close that it remains in the next affine piece. The normalized function f/M equals s_0 at s_0 and at r_0, but at y it equals Rh(y) > R/a=s_0; the cost cap is inactive there because g(y)≥g(r_0) > R. Its chord between s_0 and y therefore has at r_0 the value

$$
s_0+\frac{r_0-s_0}{y-s_0}\bigl(Rh(y)-s_0\bigr) > s_0=f(r_0)/M.
\tag{J7}
$$

The concave envelope dominates this chord, giving a strictly positive gap in (G5). Equivalently, the two Bernoulli losses indexed by s_0 and y, mixed to mean success probability r_0, give an explicit strict-loss witness. This does not assert positive loss for every budget; some nonidentity PWL distortions have no loss at sufficiently large budgets, as Section I illustrates.

## I. Explicit envelope for a mean--CVaR budget

Assume 0 < q < 1, 0 < lambda≤1, b=1-lambda, and

$$
g(s)=b s+\lambda\min(s/q,1),\quad
R=v/M\in(0,1],\quad D=bq+\lambda,\quad a=D/q.
\tag{I1}
$$

Write u(s)=R s/(bs+lambda). All formulas below give f/M and F/M. The identity cases lambda=0 or q=1 have f(s)/M=F(s)/M=min(s,R) and are handled separately.

If R≥D and b > 0, let s_0=(R-lambda)/b. Then q≤s_0≤1 and

$$
f(s)/M=F(s)/M=
\begin{cases}
s,&0\le s\le s_0,\\
u(s),&s_0\le s\le1.
\end{cases}
\tag{I2}
$$

The second arm is concave, since u'(s)=R lambda/(bs+lambda)^2 and u''(s)=-2Rb lambda/(bs+lambda)^3≤0. At s_0 its slope is lambda/R≤1, so the splice is concave. When lambda=1, the regime R≥D is just R=1 and f(s)=F(s)=Ms.

If 0 < R < D, put

$$
s_0=qR/D\in(0,q),\qquad
T=\begin{cases}
\min\{1,q+\sqrt{q(D-R)/b}\},&b > 0,\\
1,&b=0.
\end{cases}
\tag{I3}
$$

Then

$$
f(s)/M=
\begin{cases}
s,&0\le s\le s_0,\\
s_0,&s_0\le s\le q,\\
u(s),&q\le s\le1,
\end{cases}
\tag{I4}
$$

and its least concave majorant is

$$
F(s)/M=
\begin{cases}
s,&0\le s\le s_0,\\
s_0+\dfrac{u(T)-s_0}{T-s_0}(s-s_0),&s_0\le s\le T,\\
u(s),&T\le s\le1.
\end{cases}
\tag{I5}
$$

*Proof of the concave envelope.* For b > 0, a tangency point t > q between u and the line through (s_0,s_0) solves

$$
\frac{u(t)-s_0}{t-s_0}=u'(t)
\quad\Longleftrightarrow\quad b(t-q)^2=q(D-R).
\tag{I6}
$$

If its solution T lies below one, concavity of u makes this tangent line dominate u to its left. It also dominates the constant segment, and its slope is between zero and one because 0≤u(T)-s_0≤T-s_0. The resulting splice (I5) is therefore a concave majorant. If the tangency lies beyond one, use the line ending at (1,u(1)). For q≤t < T_* the secant slope [u(t)-s_0]/(t-s_0) is less than u'(t), as follows from the same quadratic equation and its sign. At t=1 the line slope is therefore at most u'(1). Since u' is decreasing, the difference between u and that line increases throughout [q,1], ending at zero; the line dominates u there. Again the splice is concave. When b=0, u(s)=Rs is linear and the same endpoint line dominates it before one. Finally any concave majorant must dominate the chord between its contact points (s_0,s_0) and (T,u(T)); outside this chord (I5) equals f. Hence this majorant is the least one. QED.

For 0 < R < D the convexification gap is strictly positive exactly for target tails r in (s_0,T), and is zero outside that open interval. For R≥D every target tail has zero loss. Consequently, for a nonidentity mean--CVaR distortion, the condition v/M≥g(q) is exactly the regime of zero loss at all target tails. The lambda=1 specialization recovers the CVaR envelope in Section A3.

# Part II. Sharp prices and algorithms on finite matrices

## A1. Finite pure-row and mixed-row objectives

Let C be an explicitly listed nonnegative rational m-by-n matrix, m,n≥1, and q in (0,1]. For a column distribution p, write

$$
R_i(p)=\operatorname{CVaR}_q(C_{iJ}),\qquad
F(p)=\max_i R_i(p),\qquad V=\min_{p\in\Delta_n}F(p).
$$

Define a distinct mixed-scenario objective. An adversary chooses alpha in Delta_m, I and J are independent with laws alpha and p, and risk is assessed on the **joint** loss C_IJ:

$$
\Psi(p)=\max_{\alpha\in\Delta_m}\operatorname{CVaR}_q(C_{IJ}),
\qquad W=\min_{p\in\Delta_n}\Psi(p).
$$

Pure scenarios are allowed, so V≤W. The two models must not be identified.

For fixed p, the standard mixture-ambiguity minimax identity gives

$$
\Psi(p)=\min_{0\le\eta\le M}\left\{\eta+q^{-1}
\max_i\sum_j p_j(C_{ij}-\eta)_+\right\},\quad M=\max_{ij}C_{ij}.
\tag{A1}
$$

The objective before maximization over alpha is affine in alpha and convex in eta, and both variables range over compact convex sets, so the finite minimax theorem gives (A1). Joint optimization over p and eta is generally nonlinear because of their products within the threshold intervals. For each fixed eta, (A1) is optimized over p by a rational LP.

## A2. A sharp stop-loss envelope

**Lemma A.** Let 0≤X≤M, 0 < q < 1, and CVaR_q(X)≤v≤M. For 0≤eta≤v,

$$
\mathbb E(X-\eta)_+\le
\max\{v-\eta,\;qv(1-\eta/M)\}.
\tag{A2}
$$

When M=0 the assertion is interpreted as the trivial zero bound. If M > 0, each arm is attained by an admissible law: X=v almost surely for the first arm, and X=M with probability qv/M (zero otherwise) for the second arm. Therefore (A2) is the exact pointwise supremum over all laws in [0,M] whose CVaR is at most v.

*Proof.* A minimizing CVaR threshold t can be chosen in [0,M]. Since t+q^{-1} E(X-t)_+≤v, necessarily t≤v and

$$
\mathbb E(X-t)_+\le q(v-t).
$$

If t≥eta, the pointwise inequality (X-eta)_+ ≤ (X-t)_+ + t-eta yields

$$
\mathbb E(X-\eta)_+\le q(v-t)+t-\eta
=qv+(1-q)t-\eta\le v-\eta.
$$

If t≤eta and t < M, the pointwise chord comparison on [0,M] gives

$$
(x-\eta)_+\le\frac{M-\eta}{M-t}(x-t)_+.
$$

Since (v-t)/(M-t)≤v/M for 0≤t≤v≤M,

$$
\mathbb E(X-\eta)_+
\le q\frac{(v-t)(M-\eta)}{M-t}
\le qv(1-\eta/M).
$$

If t=M, then v=M and eta≤t, so the first case applies. This proves the envelope and the two displayed extremal laws prove pointwise sharpness. The proof does not use atomlessness or equal atom probabilities. QED.

**Theorem B (sharp price of taking the convex hull of scenarios).** For arbitrary finite nonnegative matrices and 0 < q < 1,

$$
V\le W\le S_{q,M}(V)
:=V\left[1+\frac{(1-q)(1-V/M)}{1-qV/M}\right]
\le(2-q)V.
\tag{A3}
$$

For q=1, W=V. For M=0, V=W=0. For every fixed rational q in (0,1), every rational M > 0, and every rational v in (0,M), there is a finite rational matrix with V=v and W=S_{q,M}(v). Its entries use just the three values {0,v,M}. Consequently the dimension-free constant 2-q is sharp as a supremum. This is an approximation-model gap, **not** hardness of improving the approximation factor of every possible algorithm.

*Upper-bound proof.* Choose an optimal p for V=v. Lemma A applies to every row law. It is retained under every mixture alpha. The two arms in (A2) agree at

$$
\eta_* = \frac{v(1-q)}{1-qv/M}\in[0,v].
\tag{A4}
$$

Evaluating the CVaR threshold objective there yields

$$
\eta_*+q^{-1}qv(1-\eta_*/M)
=v+\eta_*(1-v/M)=S_{q,M}(v).
$$

Thus Psi(p)≤S(v) and W≤Psi(p). Finally (1-v/M)/(1-qv/M)≤1 gives the last inequality. This argument also gives Psi(p)≤S(F(p)) for every p. At v=0 all rows vanish p-almost surely, so Psi(p)=0; at v=M the formula gives M. QED.

*Finite rational sharpness construction.* Put s=qv/M=k/n in lowest terms, with integers 0 < k < n. Take n columns indexed cyclically. For each a in Z/nZ include a row with cost M on {a,a+1,...,a+k-1} and zero elsewhere. Include one further row whose entries are all v. Under the uniform column distribution every cyclic row has CVaR M(k/n)/q=v, and the constant row has risk v. Since the constant row forces V≥v for every p, V=v.

For every p, the uniform mixture over the n cyclic rows produces the same Bernoulli loss: M with probability s, zero otherwise. Mix this law with the constant-v row using weight

$$
\lambda=\frac{q-s}{1-s}\in(0,1)
$$

on the constant row. The positive mass is lambda+(1-lambda)s=q. Therefore the upper q-tail is exactly all positive outcomes, and its risk is

$$
\frac{\lambda v+(1-\lambda)sM}{q}
=v\left[1+\frac{(1-q)(1-v/M)}{1-qv/M}\right].
$$

This lower bound on Psi(p) holds for **every** p, proving the lower bound on W. The upper bound gives equality. Taking k=1, n→infinity, M fixed and v=M/(nq) gives W/V→2-q. The dimension of this sharpness example need not be polynomial in the bit length of v; it is an existential finite realization, not part of a hardness reduction or approximation algorithm.

**Corollary C (sharp additive loss under bounded costs).** For 0≤Cij≤M,

$$
0\le W-V\le M\left(\frac{\sqrt{1-q}}{1+\sqrt{1-q}}\right)^2.
\tag{A5}
$$

The right hand side is the sharp supremum for each fixed rational q. Indeed, maximize S(v)-v=M(1-q) beta(1-beta)/(1-q beta) over beta=v/M in [0,1]. The derivative vanishes at beta=1/(1+sqrt(1-q)), giving (A5); rational beta approach that value and the cyclic construction applies. For q=1 the bound is zero.

## A3. The least increasing-convex-order upper bound and all target-tail levels

Fix q in (0,1], 0 < v < M, put s=qv/M, and define

$$
a=\frac{v(1-q)}{1-s},\qquad
\mathbb P(Y=M)=s,\qquad \mathbb P(Y=a)=1-s.
\tag{A11}
$$

Then Y is the **least common upper bound in increasing convex order** of the family of laws of X supported on [0,M] with CVaR_q(X)≤v. In particular, EY=v. Its stop-loss curve is

$$
\mathbb E(Y-\eta)_+=
\begin{cases}
v-\eta,&\eta\le a,\\
s(M-\eta),&a\le\eta\le M,\\
0,&\eta\ge M.
\end{cases}
\tag{A12}
$$

For eta < 0 the first formula remains valid. For eta in [v,M], the second branch of the envelope proof is the relevant upper bound (a minimizing t is at most v≤eta); thus (A12) is the pointwise supremum of stop-loss curves over the entire original class for every real eta, not merely eta in [0,v]. At each eta this supremum is attained by either delta_v or the Bernoulli law M Ber(s). Both have CVaR_q=v. The standard stop-loss characterization of increasing convex order now proves both common domination and minimality among all integrable common upper bounds. The constants v=0 and v=M are handled separately by Y=0 and Y=M.

**Theorem B2 (all target tail levels).** For each target r in (0,1], the exact largest CVaR_r over finite mixtures of laws in the original CVaR_q-ball is

$$
T_{q,r,M}(v)=\operatorname{CVaR}_r(Y)=
\begin{cases}
M,&r\le s,\\
a+(M-a)s/r,&r > s.
\end{cases}
\tag{A13}
$$

*Proof.* Mixtures preserve every linear stop-loss inequality, so they remain below Y in increasing convex order, and CVaR_r is monotone for that order by its threshold formula. If r≤s, the Bernoulli law M Ber(s) itself attains M. If r > s, mix delta_v with M Ber(s), using weight lambda=(r-s)/(1-s) on delta_v. The total positive mass is exactly r, and its CVaR_r equals

$$
\frac{\lambda v+(1-\lambda)sM}{r}
=\frac{v-sM}{1-s}+\frac{s(M-v)}{r(1-s)}
=a+(M-a)s/r.
$$

Thus two members of the original class suffice to attain the supremum. This proof does not say that Y itself is such a mixture. QED.

For an arbitrary finite matrix, let V_q denote its pure-scenario optimum at q and W_r its mixed-scenario optimum at r. Then

$$
W_r\le T_{q,r,M}(V_q)
\le(1-q+q/r)V_q.
\tag{A14}
$$

Every rational interior pair (q,v/M) is realized exactly in the first bound by the cyclic matrix from Theorem B, with the mixture weight changed to (r-s)/(1-s) when r > s. If r≤s use the uniform mixture of cyclic rows. The lower witness is independent of p, and the uniform p supplies the matching upper bound, proving **optimized** equality. Hence the size-free constant 1-q+q/r is sharp as v/M→0. For r > s, subtracting the candidate size-free ratio gives

$$
\frac{T_{q,r,M}(v)}{v}-(1-q+q/r)
=\frac{q(v/M)(1-q)(1-1/r)}{1-qv/M}\le0.
$$

For r≤s, T/v=M/v≤q/r≤1-q+q/r. The limits q=r and r=1 give the same-tail factor 2-q and the expectation bound 1 respectively. At q=1 the formula also holds with a=0; v=M is handled separately. These are sharp calibration theorems for changing the scenario model and risk level, not approximation-hardness assertions.

## A4. Sharp finite-size purification and a useful lower bound

Let

$$
B=\min_j\max_i C_{ij},\qquad d=\min(m,n),
\qquad L=B/\max\{1,qd\}.
\tag{A6}
$$

**Lemma D.** L≤V≤W≤B. Both endpoints of the factor comparison B/V≤max{1,qd} are sharp for every positive dimension pair and q. In particular, q≤1/d implies V=W=B, with a pure optimal action.

*Proof.* The best pure column gives all three upper bounds by B. If B=0 all values are zero. Otherwise, for every column j choose one row i(j) with C_i(j),j≥B. These choices partition the columns into at most m and at most n nonempty cells, hence at most d cells. Some chosen row receives p-mass at least 1/d. Its loss stochastically dominates B times a Bernoulli of success probability 1/d, whose CVaR is B min{1,1/(qd)}. This proves V≥L. A d-by-d identity matrix with entries 0 and B has pure value B and V=B min{1,1/(qd)}; duplicating rows or columns yields arbitrary m,n with min(m,n)=d without changing values. At q≤1/d, combine the bounds to get V=W=B. QED.

The same simple argument works for any normalized, monotone, positively homogeneous law-invariant risk functional rho, with Bernoulli profile g(s)=rho(Ber(s)): B g(1/d)≤V_rho≤B, sharp on the identity matrix.

## A5. A polynomial (2-q+epsilon)-approximation on unrestricted matrices

**Theorem E.** Given any nonnegative rational matrix C, rational q in (0,1], and rational epsilon in (0,1], a feasible rational column distribution p can be found in time polynomial in the input bit length and log(1/epsilon) such that

$$
F(p)\le(2-q+\epsilon)V.
\tag{A7}
$$

The number of rational LP feasibility calls is O(1+log(d/epsilon)). There is no structural restriction on the row superlevel sets, cost alphabet, or number of ternary rows. The factor is a sharp guarantee for the scenario-convexification bound, but no universal approximation-hardness threshold is asserted.

*Algorithm and proof.* If B=0, return an all-zero column. If q=1, solve the ordinary minimax expectation LP exactly. Otherwise define, for a rational trial t≥0, eta(t)=(1-q)t and the LP

$$
p\in\Delta_n,\qquad
\sum_j p_j(C_{ij}-(1-q)t)_+\le qt\quad(i\in[m]).
\tag{A8}
$$

For fixed t this is a rational LP. Feasibility is monotone nondecreasing in t: its left hand coefficients decrease and its right side increases. At t=0 it is infeasible when B > 0, since any feasible support would consist entirely of zero columns. At t=B it is feasible using the best pure column. At t=V it is feasible by the unbounded-M version of Lemma A at eta=(1-q)V: both envelope arms are at most qV. Let t_* be the least feasible t. Existence follows from continuity and compactness; t_*≤V. Every LP solution at a feasible t obeys, row by row,

$$
R_i(p)\le(1-q)t+q^{-1}\sum_jp_j(C_{ij}-(1-q)t)_+
\le(2-q)t.
\tag{A9}
$$

Bisect [0,B] with exact rational LP feasibility, retaining a feasible endpoint U and its witness p, until its length is at most epsilon L/(2-q). Then U≤t_*+epsilon L/(2-q)≤V+epsilon V/(2-q), and (A9) proves (A7). The number of bisections is at most ceil(log2((2-q)max{1,qd}/epsilon))+1. Each rational coefficient and witness has polynomial bit length; bisection adds only O(1+log(d/epsilon)) bits to trial points. No search over all quantile choices occurs. Taking the better of the best pure action and this p also gives factor min{max(1,qd),2-q+epsilon}.

The guarantee holds for unrestricted matrices. It does not establish a PTAS for V or an approximation-hardness threshold at 2-q.

## A6. A multiplicative FPTAS for the distinct mixed-scenario objective

**Theorem F.** For rational epsilon in (0,1], the value W and a feasible p whose mixed-scenario risk is at most (1+epsilon)W can be computed up to that multiplicative guarantee using

$$
O\bigl(\epsilon^{-1}[1+\log(d/\epsilon)]\bigr)
$$

fixed-threshold rational LPs. Thus the mixed-scenario problem admits an FPTAS for rational q supplied in binary; this is separate from the original pure-scenario problem V.

*Proof and implementation.* Handle B=0 as above. Set L from (A6). An optimal pair (p_*,eta_*) in (A1) exists and satisfies eta_*≤W≤B because the stop-loss term is nonnegative and a pure action achieves B. Put delta=epsilon, take a grid starting at delta L and multiplying by 1+delta, and stop at the first grid point ≥B. Replace every grid point eta by min(eta,M), remove duplicates, and include eta=0 if desired. Thus every grid threshold lies in the domain [0,M] of (A1). For each grid eta solve the LP

$$
\min_{p\in\Delta_n,z} z,
\qquad z\ge\eta+q^{-1}\sum_jp_j(C_{ij}-\eta)_+\quad(i\in[m]).
\tag{A10}
$$

If eta_*≤delta L, the grid point delta L satisfies eta-eta_*≤delta L≤delta W. Otherwise take the first untruncated grid point above eta_* and clip it at M, giving eta-eta_*≤delta eta_*≤delta W. Since eta_*≤M, clipping preserves upward rounding and cannot enlarge its increment. A threshold above M has zero stop-loss term, so clipping it at M also cannot increase its certificate. Increasing eta from eta_* decreases every stop-loss term, so for the same p_*,

$$
\eta+q^{-1}\max_i E(C_{iJ}-\eta)_+
\le W+(\eta-\eta_*)\le(1+delta)W.
$$

The optimum of (A10) is no larger, and the minimum over all grid solutions comes with the explicit common-threshold certificate. Its actual Psi(p) is no larger than that certificate by (A1). The grid size is O(delta^{-1}[1+log(B/(delta L))])=O(epsilon^{-1}[1+log(d/epsilon)]); multiplying rational grid terms this many times preserves a bit length polynomial in input length and epsilon^{-1}. QED.

The ternary hardness reduction rules out an FPTAS for the pure-scenario value V unless P=NP; the mixed-scenario value W admits the scheme above. This is a computational separation between the two risk timings, in addition to the exact factor loss (A3). It does **not** claim a polynomial exact algorithm for W, and does **not** incorrectly treat the bilinear pair (p,eta) as one LP.

## H. FPTAS for mixed scenarios under every fixed finite spectral family

Let

$$
\rho(X)=\sum_{l=1}^k w_l\operatorname{CVaR}_{q_l}(X),\quad
w_l > 0,\quad\sum_l w_l=1,\quad 0 < q_l≤1.
\tag{H1}
$$

The matrix C, the weights w_l, the tails q_l, and epsilon are rational binary inputs. The number k is fixed; the theorem does not assert a uniform FPTAS when k varies with input size. Let W_rho be the optimum where the adversary may mix row distributions before rho is evaluated.

For each fixed p, the finite mixture minimax theorem, applied to the vector eta in [0,M]^k, gives the common-threshold formula

$$
\Psi_\rho(p)=\min_{\eta\in[0,M]^k}
\left\{\sum_l w_l\eta_l+
\max_i\sum_j p_j\sum_l\frac{w_l}{q_l}(C_{ij}-\eta_l)_+\right\}.
\tag{H2}
$$

The objective before maximizing over scenario probabilities is convex in eta and affine in those probabilities; both domains are compact and convex. The representation of each spectral term is separable, so minimizing over the vector equals the sum of its individual CVaR minima. Joint optimization over p and eta is not an LP.

**Theorem H (fixed spectral dimension FPTAS).** For fixed k, a rational p and common-threshold certificate can be computed with value at most (1+epsilon)W_rho, using

$$
O\left(\epsilon^{-k}\prod_{l=1}^k
\left[1+\log\frac{d}{\epsilon w_l}\right]\right)
\tag{H3}
$$

rational LPs of polynomial bit complexity. This is an FPTAS in the usual binary-input model, including small q_l and small positive weights supplied in binary.

*Proof.* Put B=min_j max_i Cij and d=min(m,n). If B=0, a zero column is optimal. Assume B > 0. The same partition argument as Lemma D and rho≥expectation give

$$
L:=B/d\le W_\rho\le B.
\tag{H4}
$$

An optimal pair (p_*,eta_*) exists in the compact domain of (H2). Its nonnegative stop-loss terms imply sum_l w_l eta_{*,l}≤W_rho≤B; consequently eta_{*,l}≤B/w_l.

Set delta=epsilon/2, with 0 < epsilon≤1. For each coordinate l use a geometric grid starting at delta L and multiplied by 1+delta until the first point at least B/w_l. Replace every coordinate value eta_l by min(eta_l,M) and remove duplicates; eta_l=0 may also be included. Round eta_{*,l} upward to a grid point eta'_l. This remains possible after clipping because eta_{*,l}≤M. If eta_{*,l}≤delta L, its increase is at most delta L. Otherwise its increase is at most delta eta_{*,l}; clipping can only reduce that increase. All grid vectors now belong to [0,M]^k, as required in (H2). Thus

$$
\sum_l w_l(\eta'_l-\eta_{*,l})
\le\delta L+\delta\sum_lw_l\eta_{*,l}
\le2\delta W_\rho=\epsilon W_\rho.
\tag{H5}
$$

Increasing every coordinate weakly decreases every stop-loss term. Therefore the expression in (H2), at p_* and eta', is at most (1+epsilon)W_rho. For each grid vector solve the LP

$$
\min_{p\in\Delta_n,z}z,\qquad
z\ge\sum_lw_l\eta_l+
\sum_j p_j\sum_l\frac{w_l}{q_l}(C_{ij}-\eta_l)_+
\quad(i\in[m]).
\tag{H6}
$$

Return the p with smallest certificate z. Its actual mixed-scenario risk is bounded above by that certificate by (H2). The lth grid has O(delta^{-1}[1+log(d/(delta w_l))]) points, which gives (H3). Each coordinate is a polynomial number of products of rational grid factors, so its bit length is polynomial in the input size and 1/epsilon for fixed k. Coefficients contain 1/q_l but their binary bit lengths, rather than numerical magnitudes, control rational LP complexity. QED.

Every continuous rational PWL concave distortion is a finite spectrum of this form: at each interior knot q, a downward slope jump Delta contributes weight q Delta to CVaR_q, and the terminal slope contributes that weight to CVaR_1. These nonnegative rational weights sum to g(1)=1. Thus the mixed-scenario problem has an FPTAS for every fixed rational PWL concave distortion. Together with pure-row hardness for nonidentity fixed finite spectral distortions, this gives a complexity separation between the two scenario timings. The FPTAS applies to the mixed-scenario objective; fixing the same risk criterion does not identify the two models.

# Part III. A uniform complexity dichotomy for finite spectral risk

All constants below are fixed once the distortion is fixed. No numerical experiment is used in the proof.

## S1. Model and statement

A rational polygonal distortion is a continuous, nondecreasing, concave piecewise-affine function g:[0,1]→[0,1] with g(0)=0, g(1)=1, rational breakpoints and rational coefficients. For a finite nonnegative loss row c with distinct levels z₁ < ⋯ < z_h, define

$$
\rho_g(c;p)=z_1+\sum_{a=2}^{h}(z_a-z_{a-1})g(p\{c\ge z_a\}). \tag{S1}
$$

Put V_g(C)=min_{p∈Δ_n} max_i ρ_g(C_i;p). All distributions on the listed columns are allowed. The adversary is a pure row, and distortion is applied to the row's action lottery. This is not a risk-equilibrium problem or a distortion of the vector of row expectations.

**Theorem S.** For each fixed rational polygonal distortion g:

1. If g(s)=s, V_g and an optimal rational distribution are computable by one rational minimax LP on arbitrary rational matrices.
2. For every such g, exact optimization is polynomial-time solvable when each row has at most two distinct values; the two values may differ across rows.
3. If g≠id, there exist four fixed nonnegative rational costs, a fixed rational threshold v > 0, and a fixed rational γ > 0 such that deciding V_g(C)≤v is strongly NP-complete on matrices using only those costs, with at most three values in any row. A normalized N-variable, M-clause 3-SAT instance maps in polynomial time to O_g(N) columns and O_g(N+M) rows. Satisfiable instances have V_g=v; unsatisfiable ones have V_g > v+γ/N. Exactly N designated rows can be ternary; every other row is binary. Consequently this model has neither an additive nor a multiplicative FPTAS returning feasible rational distributions unless P=NP.
4. If g has R affine pieces and at most t rows are ternary, with all other rows binary, exact optimization takes O((mR+1)R^{2t}) rational LPs of polynomial size. The earlier 2^t CVaR-specific bound is sharper and remains valid.

The four costs depend on g, not on N or M. Scaling by their largest value puts every hard instance in [0,1] without changing the inverse-linear order of the gap. Part 3 does not claim a fixed-positive-error hardness threshold or rule out a PTAS.

## S2. Finite spectra and NP membership

Write g as the minimum of the affine continuations of its R segments. Concavity makes each such continuation an upper bound on the whole graph, so this representation is valid on [0,1]. Formula (S1) is consequently a minimum of affine functions of p: choose one segment for each cumulative mass. A polynomial witness supplies those segment indices and a feasible rational LP vertex. No segment-membership constraint is needed, because every chosen affine continuation majorizes g and an active choice exists at every mass. Coefficients have polynomial bit length, and standard rational LP vertex bounds give a polynomial-size witness. Threshold feasibility is in NP.

The class is precisely finite rational mixtures of CVaR, including expectation as CVaR₁. To see this directly, let an interior breakpoint r have downward slope jump Δ_r≥0 and let k_last≥0 be the final slope. Then

$$
g(s)=k_{last}s+\sum_r (r\Delta_r)\min\{s/r,1\},\qquad
k_{last}+\sum_r r\Delta_r=1. \tag{S2}
$$

The derivative on every open segment and the value at zero coincide, proving the identity; evaluation at one proves normalization. Linearity of (S1) in g gives the claimed finite spectral mixture. This elementary representation is background, not claimed as a new risk representation.

## S3. Binary rows and a parameterized exact algorithm

For a row with lower cost ℓ, upper cost h > ℓ, and upper mass x, its risk is ℓ+(h−ℓ)g(x). At a threshold v < ℓ the row is infeasible; at v≥h it is unrestricted. For ℓ≤v < h, the constraint is x≤b_i(v), where b_i(v) is the largest x satisfying g(x)≤(v−ℓ)/(h−ℓ). The inverse on values below one is single-valued on the increasing part of g and is rational piecewise affine. Its breakpoints in v occur at ℓ+(h−ℓ)g(r) for segment endpoints r. A final flat segment of g only changes the saturation boundary v=h; it does not impose a false mass cap at that endpoint.

Collect all such breakpoints for the binary rows and include global lower and upper bounds on the objective. On every open interval between consecutive breakpoints, each binary constraint has a fixed affine expression in (p,v). For a ternary row the two cumulative masses in (S1) have at most R² combinations of affine majorants. Enumerate those combinations in the t exceptional rows and solve the resulting LP in (p,v). Test the breakpoints separately, respecting v≥h saturation.

For an interval use its closed endpoints in the LP. Any residual binary constraint at the upper endpoint may be stronger than the true saturated constraint but is never weaker, hence never yields false feasibility. Every optimum in an open interval has a matching active branch; every endpoint optimum is recovered by the separate point test. Constant rows are either infeasible or already satisfied. Taking the least candidate yields the exact optimum and a rational optimizer. There are O(mR+1) intervals/points and at most R^{2t} branches, proving parts 2 and 4.

## S4. A fixed tent inside every nonidentity polygonal distortion

Assume g≠id. There is a rational interior breakpoint r∈(0,1) with left slope a and right slope b satisfying a > b≥0. Let k₀ > 0 be the first slope. Choose a rational s∈(0,r) in the interior of the first linear segment, so g has slope k=k₀ near s. Define the fixed rational constants

$$
\mu=\frac{a+b}{2k} > 0,\quad h=1+\mu,\quad
v=g(r)+\mu g(s) > 0. \tag{S3}
$$

Choose an even positive integer L for which

$$
\alpha=\frac{Lb}{a+b}\in\mathbb Z_{\ge0},\qquad \delta=L/2\in\mathbb Z_{ > 0}. \tag{S4}
$$

Such an L exists because all slopes are rational. Here α < δ. Choose a sufficiently large integer K, divisible by the denominators of r and s, and put c=1/K. Require:

- 2c lies in the first linear segment;
- s−αc and s+(L−α)c lie strictly inside that segment;
- r−δc and r+δc lie in the adjacent left and right segments at r;
- sK≥α, (r−s)K−L≥δ, and (1−r)K≥L;
- B:=v/g(c) > h.

All these conditions are possible by increasing K through multiples of the fixed denominators. All constants remain independent of the SAT instance. If a listed segment endpoint equals zero or one, only the indicated interior side is needed. The strict first-segment conditions ensure that no negative mass or extra kink enters any formula below.

For every N≥3, put w=c/N. On t∈[0,w] define

$$
A(t)=s-\alpha w+Lt,\qquad T(t)=r+\delta w-Lt.
$$

The construction in the next section realizes A as a high-cost mass and T as the total positive-cost mass, with A≤T. Direct substitution into the two segments adjacent to r and the first segment at s gives

$$
g(T(t))+\mu g(A(t))
=v+\kappa\min\{t,w-t\},\qquad
\kappa=\frac{L(a-b)}2 > 0. \tag{S5}
$$

Indeed T crosses r at t=w/2. The derivative of the left-hand side is L(a−b)/2 before the crossing and its negative after it. At t=0 the w-term is bδw−μkαw=0 by (S4), so both endpoints equal v. This proves (S5), including the case b=0.

## S5. Realizing the tent with genuine matrix rows

Partition the columns into K nonempty groups. A cap row for a subset E has cost B on E and zero elsewhere. Since g(c)=v/B and g is strictly increasing around c,

$$
\rho_g(\operatorname{cap}(E);p)\le v
\iff p(E)\le c. \tag{S6}
$$

Place a cap on each group. Their masses sum to one, so each is c. For subsets X⊂G and Y⊂G′ of distinct groups, caps on (G\X)∪Y and (G′\Y)∪X enforce p(X)=p(Y). These are objective rows, not external constraints on Δ_n.

Use the following disjoint groups:

1. A high reservoir H₀ consisting of sK whole groups, of which α are anchor groups with columns u_i, i=1,…,N.
2. L literal groups S₁,…,S_L, each containing t_i,f_i for every variable.
3. A tail reservoir T₀ consisting of (r−s)K−L whole groups, of which δ are anchor groups. Choose one of these as the master anchor group U.
4. L further literal groups R₁,…,R_L.
5. All remaining groups are single-column fillers. Reservoir groups not required as anchors are also single-column fillers.

The inequalities imposed on K ensure all counts are nonnegative and the total number of groups is at most K before filling. Equate each true/false coordinate in every literal clone to the corresponding coordinate of S₁. Equate each coordinate in every other anchor group to the corresponding coordinate in U. Use the equality caps to equate the pair {t_i,f_i} in S₁ with {u_i} in U and, for i≥2, with {u₁} in U. The star and group masses force

$$
t_i+f_i=u_i=w=c/N
$$

and the same literal/anchor coordinates in every clone. The only combinatorial freedom left is t_i∈[0,w], f_i=w−t_i.

For variable i define a high set and a total-positive set as follows:

- The high set contains all columns in H₀ except the i-th column from each of its α anchor groups, and the i-th true column from each S-group.
- The total-positive set contains all H₀, all S-groups, all T₀ except the i-th column from each of its δ anchor groups, and the i-th false column from each R-group.

The high set is a subset of the total-positive set by construction. Assign cost h to the high set, cost one to its complement in the total-positive set, and zero elsewhere. The two masses are exactly A(t_i) and T(t_i):

$$
p(H_i)=s-\alpha w+Lt_i,\quad
p(P_i)=r-\delta w+Lf_i=r+\delta w-Lt_i.
$$

Thus (S5) shows that this row satisfies the target iff t_i=0 or f_i=0. Every variable gets one such row. For a normalized three-literal clause, let z₁,z₂,z₃ be its false-indicator columns in S₁. Add a cap on {z₁,z₂,z₃}∪(U\{u₁,u₂}). Its feasibility becomes p(z₁)+p(z₂)+p(z₃)≤2w, exactly the condition that the clause is true under the endpoint assignment.

A satisfying assignment gives a feasible distribution by putting w on its selected literal in every clone, w on every anchor column, and c on each filler. Conversely any feasible distribution first lies on the equality face, then is Boolean by (S5), then satisfies all clauses. One group always has mass at least c, so some group cap has risk at least v. Therefore a YES instance has value exactly v and feasibility at v is equivalent to satisfiability.

The column count is O_g(N), and the row count is O_g(N+M). Only variable rows are ternary. Every cost is in the fixed set {0,1,h,B}. All these values, and the threshold, are rational constants. Multiplying them by a common denominator gives constant integer costs and threshold if desired. The usual normalized three-distinct-variable 3-SAT reduction, reproduced in Appendix O, proves strong NP-hardness. Section S2 proves NP membership.

## S6. Uniform inverse-linear robustness

We make the gap explicit to avoid relying on exact equality alone. Suppose all risks are at most v+ε, where 0 < ε≤v. Since 2c is inside the first segment, every cap support has mass at most

$$
c+e,\qquad e=\frac{\varepsilon}{Bk_0}=\frac{\varepsilon}{Kv}.
$$

For a group G, its deviation from c lies in [−(K−1)e,e]. The sum of deviations over any collection of full groups has absolute value at most Ke. Put τ=Ke=ε/v. Every designated equality is accurate to τ, by the two swapped cap supports.

Let t_i,f_i denote the two coordinates of S₁ and x_i=t_i+f_i. The star gives |x_i−u_i|≤τ and |x_i−u₁|≤τ. Hence |u_i−u₁|≤2τ, each u_i is within 4τ of their group average, and

$$
|u_i-w|\le5\tau,\qquad |x_i-w|\le6\tau. \tag{S7}
$$

An anchor clone differs from w by at most 6τ; a literal clone differs from its S₁ coordinate by at most τ. Set \bar t_i=min(t_i,w), which is nonnegative. Then |t_i−\bar t_i|≤6τ.

The actual high mass differs from A(\bar t_i) by at most C_Aτ, and the actual total-positive mass differs from T(\bar t_i) by at most C_Tτ, with

$$
C_A=1+6\alpha+7L,\qquad C_T=1+6\delta+13L. \tag{S8}
$$

For the first bound the whole high reservoir contributes at most τ, each removed anchor at most 6τ, and each true clone at most 7τ. For the second bound all full reservoir/S groups together contribute at most τ, each removed anchor at most 6τ, and each false clone differs from w−\bar t_i by at most τ+6τ+6τ=13τ. These estimates use actual subset probabilities, so no continuation of g beyond [0,1] is involved.

The global Lipschitz constant of g is k₀. Define

$$
D=k_0(C_T+\mu C_A),\quad
A_0=\frac{1+D/v}{\kappa},\quad A_1=A_0+12/v,\quad
C_*=3A_1+11/v. \tag{S9}
$$

By (S5), (S8), and risk≤v+ε,

$$
\min\{\bar t_i,w-\bar t_i\}\le A_0\varepsilon.
$$

Round false when \bar t_i≤w/2 and true otherwise. The selected literal has mass at least w−A₁ε: in the true case t_i≥\bar t_i≥w−A₀ε; in the false case f_i=x_i−t_i≥w−6τ−(\bar t_i+6τ)≥w−A₀ε−12τ.

If a clause were false, its three false-indicator masses would sum to at least 3w−3A₁ε. Its cap, the lower bound on the U group mass, and (S7) give an upper bound 2w+11τ. Therefore w≤C_*ε. Choose

$$
\varepsilon_N=\frac{w}{2(C_*+1/v)}=\frac{\gamma}{N},\qquad
\gamma=\frac{1}{2K(C_*+1/v)} > 0. \tag{S10}
$$

This choice obeys ε_N < v, and C_*ε_N < w/2, a contradiction. Every distribution with objective≤v+ε_N therefore yields a satisfying assignment. Compactness and continuity imply that an unsatisfiable instance has V_g > v+ε_N.

Evaluating the risk of a rational returned distribution is exact polynomial time for fixed rational polygonal g. An additive FPTAS at accuracy ε_N/2, or a multiplicative FPTAS at accuracy ε_N/(2v), would distinguish YES and NO instances. Both inverse accuracies grow only linearly with N. This proves the claimed exclusions.

## S7. Implications and exact limits

Any finite rational spectral mixture with at least one positive-weight CVaR component at a tail mass below one has a genuine interior slope drop, so it belongs to the hard side. The sole affine normalized member is expectation. In particular, for fixed rational 0 < λ≤1 and 0 < q < 1, (1−λ)E+λ CVaR_q is strongly NP-complete in the stated finite static model. If λ=0 or q=1 the risk is expectation and the problem is an LP. The hard-instance constants depend on λ and q; this does not assert parameter-uniform fixed-error hardness as λ tends to zero.

The proof covers finite rational spectra. It makes no assertion for irrational coefficients, arbitrary infinite spectra, smooth nonlinear distortions, nonlinear risk equilibria, or scenario mixtures inside the risk functional. The source SAT gadgets and Boolean cap methodology from Appendix O are reused and explicitly credited; the new content is the fixed tent construction for every nonidentity polygonal distortion, its compatible probability realization, and the uniform quantitative error analysis.

# Appendix O. Complete CVaR-specific complexity proof

The following self-contained appendix retains the complete three-cost classification and stability proof. Its section, theorem, equation, and reference labels are local to this appendix. Statements about scope and future questions in this appendix describe its CVaR-specific results; the additional results in Parts I–III and Appendix U have their own stated scopes.

## Abstract

We study a finite decision problem in which a player selects a probability distribution on explicitly listed actions, an adversary selects one deterministic cost row without observing the sampled action, and performance is the largest upper-tail conditional value-at-risk (CVaR) across rows. All action distributions are admissible; there are no external random transitions or additional feasibility constraints. We prove a sharp distinction in the number of cost values. With at most two values in each row, exact optimization is polynomial-time solvable, even when the tail mass is part of the rational input. For every fixed rational tail mass strictly between zero and one, threshold feasibility is strongly NP-complete on matrices with a fixed global alphabet of three nonnegative integers. At tail mass one half the alphabet is exactly $\{0,1,2\}$, and a formula with $N$ variables and $M$ clauses produces $7N$ actions and $13N+M+2$ rows, of which exactly $N$ are ternary. A robust version of the construction gives an inverse-linear separation between satisfiable and unsatisfiable formulas and excludes both additive and multiplicative fully polynomial approximation schemes unless $\mathrm P=\mathrm{NP}$. Conversely, when only $t$ rows are ternary and all others are binary, exact optimization uses $O((m+1)2^t)$ rational linear programs. The hardness construction and its stability bound are the central contributions; the finite-quantile representation and general NP membership are established methods. The results concern pure worst-instance evaluation and do not cover a model that randomizes the adversary inside CVaR. Finite exact-arithmetic and numerical checks accompany the proof. They do not constitute external peer review or a global priority certificate.

## 1. Problem and contribution

### 1.1. The decision model

Let $C\in\mathbb Q_{\ge0}^{m\times n}$, with $m,n\ge1$, be an explicitly listed cost matrix. A column is an action and a row is an instance. The player chooses

$$
\Delta_n=\{p\in\mathbb R_{\ge0}^n:\ \textstyle\sum_{j=1}^n p_j=1\},
$$

and samples $J$ according to $p$. The adversary knows $p$, but selects a single row without observing $J$. For a tail mass $q\in(0,1]$, define

$$
\rho_q(c;p)=\min_{\eta\in\mathbb R}
\left\{\eta+\frac1q\sum_{j=1}^n p_j(c_j-\eta)_+\right\},
\qquad (x)_+=\max\{x,0\}. \tag{1}
$$

Thus $q$ is the mass of the upper tail, rather than the confidence level $1-q$. The convention in (1) includes a fractional atom at the quantile. Our objective is

$$
F_q(C,p)=\max_{i\in[m]}\rho_q(C_i;p),
\qquad V_q(C)=\min_{p\in\Delta_n}F_q(C,p). \tag{2}
$$

The input lists the whole matrix. No implicit family of combinatorial actions, restriction on support size, additional affine constraint on $p$, or exogenous source of randomness is present. These restrictions are part of the hardness statement, not auxiliary assumptions introduced during the reduction. The row constraints in our construction must themselves implement every required relation between probabilities.

The threshold problem asks whether $V_q(C)\le v$, where the threshold $v$ is rational. Polynomial running times below refer to the total binary input length, denoted by $\mathcal L$. When $q$ is fixed in advance, constants depending only on $q$ are allowed. We distinguish this from treating the numerator and denominator of $q$ as part of the input.

### 1.2. Main results

**Theorem A (cost-value classification).** The following statements hold for the model (2).

1. If every row has at most two distinct cost values, an optimal rational distribution and the exact value can be computed in polynomial time. This remains true for an input rational $q\in(0,1]$.
2. For every fixed rational $q=a/b\in(0,1)$ in lowest terms, put $H=2a$ and $K=2b$. Deciding $V_q(C)\le1$ is strongly NP-complete even if all entries belong to the fixed global alphabet $\{0,1,H\}$.
3. The reduction in part 2 maps a normalized formula with $N\ge3$ variables and $M$ clauses, each containing three literals on distinct variables, to a matrix with
   $$
   n=(2H+3)N+K-H-2,\qquad
   m=(4H+5)N+M+K-2. \tag{3}
   $$
   Exactly $N$ rows use three cost values; every other row is binary. Satisfiable formulas have $V_q(C)=1$. Unsatisfiable formulas satisfy
   $$
   V_q(C) > 1+\frac{1}{2K(3H+38)N}. \tag{4}
   $$
4. Consequently, for any such fixed $q$, neither an additive nor a multiplicative fully polynomial approximation scheme returning feasible distributions exists unless $\mathrm P=\mathrm{NP}$.

At $q=1/2$, (3) gives $n=7N$ and $m=13N+M+2$, the global alphabet is $\{0,1,2\}$, and (4) gives the explicit gap $1/(352N)$.

**Theorem B (few ternary rows).** Suppose at most $t$ rows have three distinct values and every other row has at most two. Exact optimization, including a rational optimal distribution, can be performed using $O((m+1)2^t)$ rational linear programs, each of polynomial size. The total bit running time is $O((m+1)2^t\operatorname{poly}(\mathcal L))$. The three values may differ across rows, and $q$ may be a rational input.

The distinction is between *two values per row* and *three fixed values in the whole matrix*. It is not merely a comparison between low-precision and high-precision input. The strong-hardness construction uses only three integers fixed before the SAT instance is supplied. It also identifies the source of combinatorial choice: a ternary row has two relevant lower-quantile branches, and a controlled probability identity turns their disjunction into a Boolean choice.

The two risk endpoints are easy. At $q=1$, CVaR is expectation and (2) is a linear program. If a separate endpoint functional is defined by essential supremum, its optimum is achieved by a pure action. These facts are proved in Section 2. They do not assert an interchange of limits and optimization.

### 1.3. Relation to earlier work and limits of the claim

The representation (1) and its treatment of atoms are standard in CVaR theory [RU02]. Křetínský and Meggendorfer [KM18, Theorems 6.2 and 6.4] establish hardness and NP membership for multidimensional CVaR constraints in Markov decision processes. In particular, guessing finitely many quantiles and using linear feasibility is prior methodology. We include that argument for completeness, without claiming it as a new algorithmic principle. Their hardness construction uses stochastic dynamics and risk parameters or objective structure outside the simultaneous restrictions imposed here. The present contribution is a static fixed-risk, fixed-global-alphabet construction with a row-count parameter and a quantitative stability bound.

Randomization under risk and ambiguity is studied in substantial generality by Delage, Kuhn and Wiesemann [DKW19]. Randomized distributionally robust network interdiction is studied by Sadana and Delage [SD23]. Those theories motivate careful treatment of what is randomized and when risk is evaluated. They do not license replacing the pure row maximum in (2) by CVaR of a jointly randomized scenario and action. For example, fix $p=(3/4,1/4)$, $q=1/2$, and rows $(1,1)$ and $(0,2)$. Each row has CVaR exactly one. If the two rows are mixed equally *inside* the loss distribution, the masses at costs $0,1,2$ become $3/8,1/2,1/8$, and CVaR becomes $5/4$. This explicit discrepancy prevents a change of model by convexifying the adversary without proof.

Complexity of CVaR Nash equilibria [MM20] and small cost alphabets for other risk-valued equilibria [GMM21] are additional relevant precedents. The latter includes a two-value versus three-value phenomenon for a different risk rule. Therefore this manuscript does not claim the first such phenomenon in all risk games. Full text of these two journal articles was not available in the present audit; the distinction is based on their published metadata and abstracts, and remains a limitation of the novelty assessment. Risk-sensitive online algorithms [CSLW24] provide further motivation, but their published COLT item is a two-page extended abstract; we do not treat it as a full technical benchmark.

We did not locate an earlier explicitly stated conjecture with exactly all the restrictions of Theorem A. The question was formulated by isolating an unresolved boundary in the materials actually inspected. Absence of a located duplicate is not a worldwide priority proof. The accompanying source ledger identifies versions and access limits. No fixed-positive-error hardness result, optimal exponential running-time claim, or result for an independently specified natural online model is asserted.

## 2. Finite-tail identities and elementary complexity

### 2.1. Quantiles, atoms, and attainment

**Lemma 1 (finite CVaR representation).** For a finite cost vector $c$ and $p\in\Delta_n$,

$$
\rho_q(c;p)=
\frac1q\max\left\{\sum_j c_jz_j:
0\le z_j\le p_j,\ \sum_jz_j=q\right\}. \tag{5}
$$

The minimum in (1) is attained at one of the distinct values of $c$. Consequently $\rho_q(c;p)$ is a continuous, piecewise-affine, concave function of $p$.

*Proof.* For every feasible $z$ in (5) and every real $\eta$,

$$
\sum_j c_jz_j
=q\eta+\sum_j(c_j-\eta)z_j
\le q\eta+\sum_jp_j(c_j-\eta)_+.
$$

Sort the cost values from largest to smallest, fill their available probability masses until total selected mass reaches $q$, and use only the necessary fraction at the last value. Choose that last cost as $\eta$. Values strictly above it are fully selected, values below it are unselected, and contributions at equality vanish in the displayed inequality. Equality follows. This also covers zero-probability actions, equal cost values, and an exact cumulative-mass boundary. When $q=1$, the smallest cost can be used. Thus (1) is the minimum of finitely many affine functions of $p$, proving the final assertions. $\square$

**Corollary 2 (attainment and endpoints).** For $q > 0$, the minimum in (2) is attained. At $q=1$, it is the value of

$$
\min_{p\in\Delta_n,v}\ v
\quad\text{subject to}\quad \sum_j C_{ij}p_j\le v
\quad(i\in[m]). \tag{6}
$$

Define separately $\rho_0(c;p)=\max_{j:p_j > 0}c_j$. Then

$$
V_0(C)=\min_j\max_i C_{ij}. \tag{7}
$$

*Proof.* The maximum of finitely many continuous functions is continuous, and $\Delta_n$ is compact. For $q=1$, the only feasible selected-mass vector in (5) is $z=p$, proving (6). For (7), put $d_j=\max_iC_{ij}$. Any nonempty support has worst cost $\max_{j:p_j > 0}d_j\ge\min_jd_j$, and a minimizing pure column attains equality. $\square$

**Proposition 3 (NP membership).** Rational threshold feasibility for (2) belongs to NP, including when $q\in(0,1]$ is part of the input.

*Proof.* By Lemma 1, feasibility is equivalent to the existence of one cost value $\eta_i$ for each row and $p\in\Delta_n$ such that

$$
\eta_i+q^{-1}\sum_jp_j(C_{ij}-\eta_i)_+\le v
\quad(i\in[m]). \tag{8}
$$

After the quantiles are specified, (8) is a rational linear feasibility system with polynomially many variables and constraints and polynomial coefficient bit lengths. If it is feasible, its bounded feasible set has a vertex of polynomial rational bit length, by the usual determinant bounds for rational linear systems. A certificate consists of the quantile indices and such a rational $p$. All inequalities can be checked by exact rational arithmetic in polynomial time. This is the finite-quantile method already used in multidimensional CVaR analysis [KM18]. $\square$

### 2.2. Binary and ternary rows

**Lemma 4 (binary row).** If a row has costs $\ell < h$ and the total probability on cost $h$ is $s$, then

$$
\rho_q=\ell+(h-\ell)\min\{s/q,1\}. \tag{9}
$$

Thus, for a target $v$, its sublevel constraint is

$$
\begin{cases}
\text{infeasible},&v < \ell,\\
(h-\ell)s\le q(v-\ell),&\ell\le v < h,\\
\text{unrestricted},&v\ge h.
\end{cases} \tag{10}
$$

*Proof.* If $s\ge q$, the selected tail contains only cost $h$. Otherwise it contains mass $s$ at $h$ and $q-s$ at $\ell$. Substitution in (5) gives (9) and then (10). $\square$

At $v=h$, the last line of (10) is essential. Extending the middle line to equality would impose the false extra condition $s\le q$. The algorithm in Section 5 treats this boundary explicitly.

**Lemma 5 (ternary row at target one).** For a row with values $0,1,H$, where $H > 1$, let $a$ be its mass at $H$ and $b$ its mass at one. Then

$$
\rho_q=\min\left\{\frac{Ha+b}{q},\quad
1+\frac{(H-1)a}{q},\quad H\right\}, \tag{11}
$$

and

$$
\rho_q\le1\quad\Longleftrightarrow\quad
a=0\ \text{or}\ Ha+b\le q. \tag{12}
$$

If $a\le q$, then also

$$
\rho_q-1=q^{-1}\min\{(H-1)a,Ha+b-q\}. \tag{13}
$$

*Proof.* Substitute the three possible quantiles into (1). If $a=0$, the middle branch in (11) equals one. If $a > 0$, both the middle and last branches exceed one, giving (12). For $a\le q$, the middle branch is at most $H$, so the last branch can be removed before subtracting one. $\square$

## 3. A fixed-alphabet SAT construction

Fix a rational $q=a/b\in(0,1)$ in lowest terms for the remainder of this section, and define

$$
H=2a,\qquad K=2b,\qquad c=1/K.
\tag{14}
$$

Then $H\ge2$, $H+2\le K$, and $Hc=q$. All matrix entries constructed below lie in $\{0,1,H\}$. For a set $S$ of columns, write $p(S)=\sum_{j\in S}p_j$.

### 3.1. Probability caps and equality constraints

A *cap row* supported on $S$ has cost $H$ on $S$ and zero elsewhere. Lemma 4 gives

$$
\rho_q(\text{cap}(S);p)\le1
\quad\Longleftrightarrow\quad p(S)\le q/H=c. \tag{15}
$$

Partition the columns into $K$ nonempty groups and place a cap on each group. Their probabilities sum to one, so feasibility forces each group to have mass exactly $c$.

For distinct groups $A,B$, and subsets $X\subseteq A$, $Y\subseteq B$, add cap rows on

$$
(A\setminus X)\cup Y,
\qquad (B\setminus Y)\cup X. \tag{16}
$$

On the equal-group-mass face, the two inequalities are respectively $p(Y)\le p(X)$ and $p(X)\le p(Y)$. They enforce equality using only binary cost rows. These are actual objective rows; no constraint is added to the player simplex outside the model (2).

### 3.2. Actions and a star of equality relations

Let the source formula have Boolean variables $X_1,\ldots,X_N$, $N\ge3$, and $M$ clauses, each with three literals from distinct variables. NP-completeness of this restricted source follows from ordinary three-literal satisfiability [Karp72] and the explicit normalization in Appendix A.

Create the following groups:

- Literal-copy groups $L_1,\ldots,L_{H+1}$. Group $L_s$ contains the $2N$ actions $t_i^{(s)},f_i^{(s)}$, $i\in[N]$.
- An anchor group $U=\{u_1,\ldots,u_N\}$.
- $K-H-2$ filler groups, each containing one action. There are no filler groups when this number is zero.

Give every group its cap row. For each variable, use (16) to equate the mass on each true literal copy with the first true copy, and similarly for false copies. There are $2HN$ designated equalities and $4HN$ rows. On the resulting face, denote the common masses by $t_i$ and $f_i$.

Equate $\{t_i^{(1)},f_i^{(1)}\}$ with $\{u_i\}$ for every $i$, using two rows per equality. Also equate that pair with $\{u_1\}$ for $i=2,\ldots,N$; omit the duplicate equality at $i=1$. It follows that

$$
t_i+f_i=p(u_i)=w:=c/N=1/(KN)\quad(i\in[N]). \tag{17}
$$

This stage uses $(4H+4)N-2$ equality rows in total. The star centered at $u_1$ is intentional: under small violations, equality errors will remain bounded independently of the number of variables. A long chain of pairwise comparisons would not provide that property.

### 3.3. The row that forces a Boolean choice

For each variable $i$, introduce one ternary row. Its cost is $H$ only on $t_i^{(1)}$. Its cost is one on the disjoint union

$$
\begin{split}
&\{f_i^{(1)},\ldots,f_i^{(H+1)}\}\ \cup\ (U\setminus\{u_i\})\\
&\hspace{13mm}\cup\ \bigcup_{s=2}^{H}
\left(L_s\setminus\{t_i^{(s)},f_i^{(s)}\}\right).
\end{split} \tag{18}
$$

All other costs are zero. The sets in (18) are disjoint: each of the later literal groups has had its own two designated actions removed before its false-copy action is separately included.

On the equality face (17), the high-cost mass is $t_i$ and the middle-cost mass is

$$
b_i=H(c-w)+(H+1)f_i=q-Hw+(H+1)f_i. \tag{19}
$$

Therefore

$$
Ht_i+b_i=q+f_i. \tag{20}
$$

By Lemma 5, feasibility is equivalent to $t_i=0$ or $f_i=0$. Together with (17), this forces

$$
(t_i,f_i)\in\{(w,0),(0,w)\}. \tag{21}
$$

Since $t_i\le w < q$, its exact risk on the equality face is

$$
\rho_q=1+q^{-1}\min\{(H-1)t_i,f_i\}. \tag{22}
$$

Both ends of the interval $0\le t_i\le w$ have risk one, whereas every interior point has greater risk. At $q=1/2$, the excess is $2\min\{t_i,w-t_i\}$. Equation (22) shows precisely why the third cost value permits a discrete choice even though all admissible decisions are probability vectors.

### 3.4. Clause rows and exact correctness

For a positive literal $X_i$, let its false-indicator action be $f_i^{(1)}$; for a negative literal $\neg X_i$, use $t_i^{(1)}$. Given a clause with false-indicator actions $z_1,z_2,z_3$, add a cap row supported on

$$
\{z_1,z_2,z_3\}\ \cup\ (U\setminus\{u_1,u_2\}). \tag{23}
$$

The three actions are distinct by the source restriction. On (17), (15) becomes

$$
p(z_1)+p(z_2)+p(z_3)+c-2w\le c,
$$

or equivalently their total mass is at most $2w$. Under (21), this says that not all three literals are false.

**Proposition 6 (reduction correctness).** The constructed matrix satisfies $V_q(C)\le1$ if and only if the source formula is satisfiable. Every satisfiable instance has value exactly one. The dimensions are given by (3), and exactly $N$ rows are ternary.

*Proof.* A feasible distribution first satisfies all group caps and equalities, hence (17). The variable rows give (21). Declare $X_i$ true exactly when $t_i=w$. Every clause row then certifies that its clause is satisfied.

Conversely, start with a satisfying assignment. Give every $u_i$ mass $w$. In each literal-copy group, give mass $w$ to the action selected by the assignment and zero to the other action in each pair. Give the sole action in each filler group mass $c$. All $K$ group masses equal $c$, so these masses sum to one. Every equality row is feasible, each variable row has risk one by (22), and each clause row has support mass at most $c$. This is a feasible distribution for threshold one.

For any distribution, at least one of the $K$ groups has mass at least $c$. Its cap row has risk at least $H\min\{c/q,1\}=1$. Therefore the optimum is never less than one.

The column count is $2N(H+1)+N+(K-H-2)$. The row count is the sum of $K$ group caps, $(4H+4)N-2$ equality rows, $N$ variable rows, and $M$ clause rows. This gives (3). The variable rows have all three values; all other rows have only zero and $H$. $\square$

For a fixed $q$, both $H$ and $K$ are constants. The whole explicit matrix can be written in polynomial time. Together with Proposition 3, this proves Theorem A.2. All its numerical values, including $q$ and the decision threshold, are fixed independently of the SAT input; the NP-completeness is therefore strong in the usual bounded-numerical-data sense. This argument does **not** expand $K=2b$ in polynomial time in the bit length of an arbitrarily supplied denominator $b$.

## 4. Stability and approximation consequences

The preceding exact reduction is not by itself an approximation lower bound. We now prove that slightly violating the rows still permits a satisfying assignment to be recovered.

### 4.1. Cap and equality errors

Set

$$
\delta=\frac{1}{2K(3H+38)N}
=\frac{w}{2(3H+38)}. \tag{24}
$$

Suppose a distribution satisfies $F_q(C,p)\le1+\delta$. Since $\delta < 1$ and $H\ge2$, we have $1+\delta < H$. Lemma 4 shows that every cap support now has mass at most $c(1+\delta)$.

Write the mass of group $g$ as $P_g=c+e_g$. From the group caps and $\sum_g e_g=0$,

$$
-(1-c)\delta\le e_g\le c\delta. \tag{25}
$$

For any collection of $H$ groups, the sum of its deviations lies between $-(1-q)\delta$ and $q\delta$: the upper bound follows by summing its caps, and the lower bound by summing the caps of its complement. Its absolute value is therefore at most $\delta$.

In an equality gadget (16), the first row gives

$$
p(Y)-p(X)\le c\delta-e_A\le\delta,
$$

and the second gives the reverse bound. Every designated equality thus holds to absolute error at most $\delta$.

### 4.2. Anchor control and the ternary cancellation

Use $t_i=p(t_i^{(1)})$, $f_i=p(f_i^{(1)})$, $x_i=t_i+f_i$, and abbreviate $p(u_i)$ by $u_i$. The star equalities give

$$
|x_i-u_i|\le\delta,\qquad |x_i-u_1|\le\delta.
\tag{26}
$$

The second relation at $i=1$ is already the first one. Therefore $|u_i-u_1|\le2\delta$. The average anchor mass $P_U/N$ is within $2\delta$ of $u_1$, so each $u_i$ is within $4\delta$ of that average. Combining this with (25) gives

$$
|u_i-w|\le5\delta,
\qquad |x_i-w|\le6\delta. \tag{27}
$$

Each copied literal also differs from its first-copy mass by at most $\delta$.

Let $\mathcal B=\{U,L_2,\ldots,L_H\}$, a collection of $H$ groups. Canceling the false-copy terms in (18), without assuming exact equalities, gives

$$
Ht_i+b_i-q=f_i+E_i, \tag{28}
$$

where

$$
\begin{split}
E_i={}&\left(\sum_{g\in\mathcal B}P_g-q\right)
 +(t_i+f_i-u_i)\\
&+\sum_{s=2}^{H}\bigl(t_i-p(t_i^{(s)})\bigr)
 +\bigl(p(f_i^{(H+1)})-f_i\bigr).
\end{split} \tag{29}
$$

The first term has absolute value at most $\delta$, the second at most $\delta$, the sum at most $(H-1)\delta$, and the last at most $\delta$. Hence

$$
|E_i|\le(H+2)\delta. \tag{30}
$$

Also $t_i\le P_{L_1}\le c(1+\delta) < 2c\le q$. Lemma 5 therefore gives the exact identity

$$
\rho_q(\text{variable row }i;p)-1
=q^{-1}\min\{(H-1)t_i,f_i+E_i\}. \tag{31}
$$

The hypothesis that this risk is at most $1+\delta$ implies

$$
t_i\le\frac{q\delta}{H-1}\le\delta
\quad\text{or}\quad f_i\le(H+3)\delta. \tag{32}
$$

### 4.3. Rounding and the gap

Set $X_i$ false if the first inequality in (32) holds, and true otherwise. In the false case its selected action has mass
$f_i=x_i-t_i\ge w-7\delta$. In the true case the second inequality must hold, so its selected action has mass $t_i\ge w-(H+9)\delta$. In both cases the selected action has mass at least

$$
w-(H+9)\delta. \tag{33}
$$

Suppose some clause were false under this assignment. Each of its three false-indicator actions would be selected. Their total mass would consequently be at least $3w-3(H+9)\delta$. On the other hand, the corresponding cap row (23) gives

$$
\begin{split}
p(z_1)+p(z_2)+p(z_3)
&\le c+c\delta-P_U+u_1+u_2\\
&\le 2w+11\delta,
\end{split} \tag{34}
$$

because $c\delta-e_U\le\delta$ by (25), and each of the two anchors is at most $w+5\delta$. Combining (33) and (34) yields

$$
w\le(3H+38)\delta=w/2,
$$

a contradiction. Thus any distribution satisfying $F_q(C,p)\le1+\delta$ yields a satisfying assignment. On an unsatisfiable input no such distribution exists. Attainment from Corollary 2 proves the strict inequality (4).

### 4.4. What the gap excludes

An additive fully polynomial approximation scheme here means an algorithm which, for rational $\varepsilon > 0$, returns an explicitly represented feasible rational distribution $p$ satisfying

$$
F_q(C,p)\le V_q(C)+\varepsilon
$$

in time polynomial in $\mathcal L$ and $1/\varepsilon$. A multiplicative scheme has the guarantee $F_q(C,p)\le(1+\varepsilon)V_q(C)$ and the same time requirement.

Run either proposed scheme on the reduction with $\varepsilon=\delta/2$. A satisfiable formula has value one and hence produces a distribution of risk at most $1+\delta/2$. An unsatisfiable formula has every feasible distribution of risk greater than $1+\delta$. The risk of the returned rational distribution can be evaluated exactly in polynomial time by sorting the finite row costs and applying (5). For fixed $q$, $1/\varepsilon=4K(3H+38)N$ is polynomial in the source size. The scheme would decide SAT in polynomial time, proving Theorem A.4.

The gap shrinks with $N$. This argument does not exclude a polynomial-time approximation scheme for each *fixed* positive error, nor does it establish APX-hardness or a constant-factor gap. The numerical constant in (24) is a convenient conservative bound, not an optimal stability constant.

## 5. Exact optimization with few ternary rows

This section proves Theorem B and Theorem A.1. It uses only the finite-quantile formula, rational linear programming, and careful treatment of row saturation.

For row $i$, let $\ell_i=\min_jC_{ij}$, $h_i=\max_jC_{ij}$, and let $D_i$ be its set of distinct costs. Define

$$
L=\max_i\ell_i,\qquad U=\max_i h_i. \tag{35}
$$

Every objective value is at least $L$, and every distribution has objective at most $U$. These bounds cover constant rows. If $L=U$, every distribution is optimal.

### 5.1. Feasibility at a fixed threshold

At a target $v\in[L,U]$, discard any row with $h_i\le v$; it is automatically satisfied. For every remaining row, its highest quantile $\eta=h_i$ gives the constant value $h_i > v$ and cannot certify feasibility. The remaining choices are

$$
Q_i=D_i\setminus\{h_i\}. \tag{36}
$$

A binary row has one such choice; a ternary row has two. No constant row remains, because a constant value equals its row minimum and is at most $L$. Enumerate the at most $2^t$ choices of $\eta_i\in Q_i$, and check the rational linear system (8). Lemma 1 proves equivalence in both directions. Choices $\eta_i > v$, if any, simply yield an infeasible branch, since their affine expressions are at least $\eta_i$; no additional case rule is needed.

### 5.2. Exact optimization across saturation boundaries

Form the sorted distinct set of breakpoints

$$
\{L,U\}\ \cup\ \{h_i:L < h_i < U\}. \tag{37}
$$

There are at most $m+2$. First test every breakpoint with the exact feasibility procedure of Section 5.1, retaining a feasible distribution and that objective threshold when one exists.

For each consecutive pair $a < b$ of breakpoints, all thresholds in the open interval $(a,b)$ have the same automatically satisfied rows. Discard rows with $h_i\le a$. For each choice of lower quantiles (36) in the remaining rows, solve

$$
\begin{split}
\text{minimize }&v\\
\text{subject to }&p\in\Delta_n,\quad a\le v\le b,\\
&\eta_i+q^{-1}\sum_jp_j(C_{ij}-\eta_i)_+\le v
\quad(h_i > a).
\end{split} \tag{38}
$$

The interval in (38) is deliberately closed so that an LP optimum is attained. At its upper endpoint the lower-quantile constraints can be stricter than the true risk constraints. They never admit a false feasible point: each retained affine expression is an upper bound on its row risk, and every discarded row has risk at most $h_i\le a\le v$. Every feasible LP solution is therefore a sound candidate for the original problem.

For completeness, let $(p^*,v^*)$ be an original optimum. If $v^*$ is a breakpoint, its feasibility test finds a candidate at that value. Otherwise it lies in one open interval $(a,b)$. For each remaining row $h_i > a$, no row maximum lies strictly between $a$ and $b$, so $h_i\ge b > v^*$. A highest-quantile branch cannot attain risk at most $v^*$. Lemma 1 supplies a choice in $Q_i$ that does, and that combined branch makes $(p^*,v^*)$ feasible in (38). Taking the least objective among all candidates gives exactly $V_q(C)$. This argument explicitly repairs the endpoint pitfall following Lemma 4.

There are $O(m+1)$ point or interval problems, each with at most $2^t$ quantile choices. Every LP uses $n+1$ or fewer variables, polynomially many rational constraints, and polynomial coefficient bit lengths. Rational linear programming is polynomial-time solvable [Kha79]; the resulting optimal value and distribution have polynomial bit lengths by standard basic-solution bounds. This proves Theorem B. Setting $t=0$ gives exact polynomial solvability for binary rows, proving Theorem A.1. No optimality claim for the dependence on $t$ is made.

## 6. Reproducible finite verification

The proof above is symbolic and does not rely on the outcome of computational checks. The accompanying Python program constructs the full matrix, including filler actions, swapped-support equality rows, the anchor star, variable rows, and clause rows. Its optimization routine receives only the raw matrix and $q$, identifies row cost values from that matrix, and enumerates quantile LPs. It does not receive SAT labels or gadget equalities. Satisfiability is evaluated separately by exhaustive assignments for the small formulas used in the checks.

Two arithmetic levels are explicitly separated:

- Exact rational arithmetic checks sorted-tail CVaR against the finite-threshold formula, verifies satisfying witnesses row by row, and checks the cap and ternary identities. These are finite exact checks, not a proof for all inputs.
- Floating-point HiGHS linear programming searches all relevant quantile branches for the selected matrices. Reported numerical optima and residuals are diagnostics, not exact infeasibility or optimality certificates. A reconstructed rational strategy is evaluated exactly only as a feasible upper bound.

The deterministic main suite covers all 256 subsets of the eight signed clauses on three distinct variables at $q=1/2$, further three-variable cases at four other rational tail masses, and seeded four- and five-variable formulas. There are 295 matrices in total. The result files give exact counts, library versions, tolerances, input hashes, and the fixed seed. For the unsatisfiable three-variable formula containing all eight clauses, the matrix has 49 rows and 21 columns. Its observed LP value is approximately $1.0169491525423735$; a reconstructed rational distribution has exact objective $60/59$. We do not claim that $60/59$ is an exactly certified optimum. The rigorous lower separation for this instance supplied by (24) is $1+1/1056$.

Separate boundary regression cases exercise the difference between $v < h_i$ and $v=h_i$. The raw execution record and reproduction instructions, rather than this text, are authoritative for check counts and environment details. No Lean implementation or machine-checked mathematical proof is included.

## 7. Scope and further questions

The results establish a precise boundary for explicit finite matrices: binary rows remain tractable, whereas one additional globally fixed cost level suffices for strong NP-completeness at every fixed rational interior tail mass. The equality and anchor rows isolate all combinatorial freedom inside exactly one ternary row per source variable. The robust cancellation calculation shows that the construction is not solely an equality-at-infinite-precision phenomenon.

Three limitations matter for interpretation. First, the adversary is a pure worst-instance selector. Section 1.3 shows that mixing scenarios inside CVaR changes the objective. Second, the dependence of the constructed alphabet and group count on the fixed risk parameter is explicit. The hardness theorem does not make an efficient uniform expansion claim for arbitrarily large binary denominators. Third, the inverse-linear gap answers a fully polynomial accuracy question, leaving fixed-positive-error complexity open.

Further work could establish a fixed-error approximation classification or find natural structured matrix families in which this analysis yields a new optimal decision rule. Neither result has been proved here. Such advances would change the scope of the work more substantially than additional small-instance checks or a sharper numerical constant in (24).

## Appendix A. The source SAT restriction

Begin with a three-CNF formula whose clauses have at most three literals. Delete tautological clauses and delete repeated literals within a clause. A non-tautological clause then uses distinct variables. Replace a two-literal clause $(a\lor b)$ by

$$
(a\lor b\lor z)\ \land\ (a\lor b\lor\neg z)
$$

with a fresh variable $z$. If the original clause is true, both new clauses are true for any $z$; if it is false, they require both $z$ and $\neg z$. Replace a unit clause $a$ with the four clauses $(a\lor s\lor t)$, $(a\lor s\lor\neg t)$, $(a\lor\neg s\lor t)$, and $(a\lor\neg s\lor\neg t)$, using two fresh variables. If $a$ is false, for each assignment of $s,t$ one of these clauses is false; if $a$ is true, all four are true. Both transformations preserve satisfiability and increase size polynomially.

An empty conjunction can be replaced by a fixed satisfiable three-variable formula with one clause. A formula containing an empty clause can be replaced by the fixed unsatisfiable three-variable formula containing all eight signed three-literal clauses. These normalized formulas then use the same construction in Section 3 as every other source instance. Add unused variables if necessary to ensure $N\ge3$. This establishes NP-hardness of the exact three-distinct-variable source used in Section 3. The dimension formulas (3) refer to the resulting restricted source formula. We do not assert that this normalization preserves the original variable count.

## References

**[RU02]** R. Tyrrell Rockafellar and Stanislav Uryasev. Conditional value-at-risk for general loss distributions. *Journal of Banking & Finance* 26(7):1443-1471, 2002. DOI: [10.1016/S0378-4266(02)00271-6](https://doi.org/10.1016/S0378-4266(02)00271-6). [Author-hosted full text](https://sites.math.washington.edu/~rtr/papers/rtr187-CVaR2.pdf). The finite-tail convention and threshold representation are background, especially Theorem 10.

**[KM18]** Jan Křetínský and Tobias Meggendorfer. Conditional Value-at-Risk for Reachability and Mean Payoff in Markov Decision Processes. *LICS*, 2018. DOI: [10.1145/3209108.3209176](https://doi.org/10.1145/3209108.3209176). [arXiv:1805.02946v1](https://arxiv.org/pdf/1805.02946v1). Sections 6.1-6.2 and Theorems 6.2, 6.4 supply the closest inspected complexity background.

**[DKW19]** Erick Delage, Daniel Kuhn and Wolfram Wiesemann. “Dice”-sion-Making Under Uncertainty: When Can a Random Decision Reduce Risk? *Management Science* 65(7):3282-3301, 2019. DOI: [10.1287/mnsc.2018.3108](https://doi.org/10.1287/mnsc.2018.3108). [Institutional record and accepted manuscript](https://spiral.imperial.ac.uk/entities/publication/ceeac959-df02-4dee-9596-25d4803e555a). The 43-page accepted manuscript is distinguished from the earlier 2016 preprint in the source ledger.

**[SD23]** Utsav Sadana and Erick Delage. The Value of Randomized Strategies in Distributionally Robust Risk-Averse Network Interdiction Problems. *INFORMS Journal on Computing* 35(1):216-232, 2023. DOI: [10.1287/ijoc.2022.1257](https://doi.org/10.1287/ijoc.2022.1257). [arXiv:2003.07915](https://arxiv.org/abs/2003.07915). The inspected preprint concerns joint randomized-strategy and scenario evaluation.

**[MM20]** Marios Mavronicolas and Burkhard Monien. Conditional value-at-risk: Structure and complexity of equilibria. *Theoretical Computer Science* 807:266-283, 2020. DOI: [10.1016/j.tcs.2019.09.015](https://doi.org/10.1016/j.tcs.2019.09.015). Journal metadata and abstract inspected; journal full text not audited.

**[GMM21]** Chryssis Georgiou, Marios Mavronicolas and Burkhard Monien. The complexity of (E+Var)-equilibria, ESR-equilibria, and SuperE-equilibria for 2-players games with few cost values. *Theoretical Computer Science* 860:84-97, 2021. DOI: [10.1016/j.tcs.2021.01.031](https://doi.org/10.1016/j.tcs.2021.01.031). Published metadata and abstract inspected; the risk rules and equilibrium problem differ from (2).

**[CSLW24]** Nicolas Christianson, Bo Sun, Steven Low and Adam Wierman. Risk-Sensitive Online Algorithms (Extended Abstract). *Proceedings of Machine Learning Research* 247:1140-1141, COLT 2024. [Official proceedings](https://proceedings.mlr.press/v247/christianson24a.html). [Full preprint arXiv:2405.09859v2](https://arxiv.org/html/2405.09859v2). The two-page proceedings item and the full preprint are separate materials.

**[Karp72]** Richard M. Karp. Reducibility among Combinatorial Problems. In *Complexity of Computer Computations*, pp. 85-103, 1972. DOI: [10.1007/978-1-4684-2001-2_9](https://doi.org/10.1007/978-1-4684-2001-2_9). Standard satisfiability background; the restricted-clause normalization is supplied in Appendix A.

**[Kha79]** Leonid G. Khachiyan. A polynomial algorithm in linear programming. *Doklady Akademii Nauk SSSR* 244(5):1093-1096, 1979. [Primary bibliographic record](https://www.mathnet.ru/eng/dan42319). Polynomial solvability of rational LP is used as an established complexity theorem, not reproved here.

# Appendix U. Approximation from upper loss sets

Let the entries of a rational loss matrix lie in $\{0,\ell,1\}$, $0 < \ell < 1$, and let $q\in(0,1]$ be the rational upper-tail probability. A player chooses a column distribution $p$ and an adversary chooses a pure row. Write $H_i=\{j:C_{ij}=1\}$ and $M_i=\{j:C_{ij}=\ell\}$. Only the family $\mathcal H$ of distinct $H_i$ is constrained below. The sets $M_i$ may be arbitrary.

**Theorem.** An additive $\epsilon$-optimal strategy can be computed by at most $O(1/\epsilon)$ families of linear programs, each indexed by subsets of $\mathcal H$ of size at most $\lceil4D/(q\epsilon)\rceil$, if every column belongs to at most $D$ distinct sets of $\mathcal H$. If $\mathcal H$ is laminar, one may take $D=1$ in this bound, regardless of laminar depth. For fixed $q,D,\epsilon$ these are polynomial-time algorithms. Both classes permit unbounded VC dimension of the full family of row superlevel sets.

**Proof.** The row value is the minimum of the threshold expressions at $0,\ell,1$. For a target $v < \ell$, the question is the linear feasibility of $p(H_i)+\ell p(M_i)\le qv$ for every row. For $\ell < v < 1$, the necessary and sufficient condition on each row is
$$
p(H_i)\le u:=\frac{q(v-\ell)}{1-\ell}
\quad\text{or}\quad
p(H_i)+\ell p(M_i)\le qv.
\tag{1}
$$
For a distribution satisfying the target, call $H\in\mathcal H$ heavy if $p(H) > u$. In the bounded-incidence case $\sum_{H\in\mathcal H}p(H)\le D$, so there are at most $D/u$ heavy sets. Enumerate these as a subset $T$. For $H\notin T$ impose $p(H)\le u$. For every row with $H_i\in T$, impose the second inequality of (1). Any solution meets the target and any feasible strategy satisfies the system corresponding to its own heavy sets.

In a laminar family, the family of heavy sets is upward closed in the inclusion order. Its minimal members are disjoint, so their number is at most $1/u$. Enumerate their possible collection, set $T$ to its upward closure in $\mathcal H$, and use the same programs. The system need not require that every $H\in T$ actually be heavy. Its use of the second arm of (1) already guarantees the target, even if some such set has mass at most $u$.

To handle targets near $\ell$, use an additive grid of step $\epsilon/4$ and also allow $v=1$. Test $v < \ell$ by the linear program and $v\ge\ell+\epsilon/4$ by enumeration. The latter has $u\ge q\epsilon/4$. For every optimum $v_* < 1$ a tested $v\ge v_*$ with $v-v_*\le3\epsilon/4$ exists. If the first grid point above $v_*$ is skipped, it lies within $\epsilon/4$ of $\ell$ and the first grid point at least $\ell+\epsilon/4$ is within $\epsilon/2$ of $\ell$. The endpoint $1$ is always safe. Taking the smallest feasible tested target proves the approximation claim. Empty and repeated high sets can be deduplicated. Rational linear programming has size polynomial in the input length for each program. $\square$

For a separation from the bounded-VC assumption, take one distinguished column $j_0$ in all $H_i$, and on the other columns take the medium sets to be every subset. Then $\mathcal H$ has one member but the superlevel sets below $\ell$ shatter all the other columns. These examples also show why the algorithm counts distinct high sets, rather than rows. It does not require small support for its LP solution.

The threshold representation is classical. The prior uniform-column sampling approximation only guarantees quasipolynomial time for unrestricted matrices and polynomial time under bounded VC dimension of all row superlevel sets. Here the upper level alone determines which disjunctions require enumeration. Unrestricted three-value matrices still fall outside the theorem. [Rockafellar–Uryasev, Journal of Banking & Finance, DOI 10.1016/S0378-4266(02)00271-6](https://doi.org/10.1016/S0378-4266(02)00271-6) [Lipton–Young, STOC, DOI 10.1145/195058.195447](https://doi.org/10.1145/195058.195447) [Har-Peled–Sharir, arXiv:0909.0717](https://arxiv.org/abs/0909.0717)

# Appendix R. Exact finite diagnostics

The symbolic proofs do not depend on computational experiments. Three accompanying Python programs use only the standard library and exact `fractions.Fraction` arithmetic. They can be run from the `reproduce` directory as follows:

```bash
python cvar_convexification_checks.py
python distortion_calibration_checks.py
python pwl_distortion_sat_checks.py
```

Each writes a JSON file with the same stem. The scripts compare independently evaluated survival integrals, sorted upper-tail sums, and actual supports of the SAT construction; they do not call a numerical LP solver. Their fixed data and deterministic loops are contained in the source.

| Program | Finite coverage |
|---|---|
| `cvar_convexification_checks.py` | 43,200 stop-loss comparisons; 4,297 cyclic pure-row checks; 984 player-independent mixture witnesses; 77,370 purification lower bounds |
| `distortion_calibration_checks.py` | 10,080 risk/tail inequalities; 6,192 multi-budget bounds; 6,450 stop-loss bounds; 144 Bernoulli attainments; 921 two-scenario hull attainments; 2,112 cross-tail CVaR calibrations; 2,653 phase points and 2,631 slope checks |
| `pwl_distortion_sat_checks.py` | 107,730 cap checks; 2,092 tent identities; 4,184 realized-mass identities; 2,304 clause equivalences; 352 Boolean variable-row checks |

The SAT diagnostics cover four rational distortions: CVaR at tails one half and one third, the equal-weight mixture of expectation and half-tail CVaR, and a two-kink spectrum with graph points $(0,0),(1/4,1/2),(1/2,3/4),(1,1)$. For each, they construct actual groups and row supports at $N=3,4$, rather than checking only symbolic mass formulas. The calibration diagnostics include interior tangency, endpoint truncation, the no-loss boundary, positive-loss budgets, and pure CVaR.

For the generic construction in Part III, direct counting gives
$$
n=(4L+\alpha+\delta)N+K-2L-\alpha-\delta,
$$
and
$$
m=K+(8L+2\alpha+2\delta-1)N+M_{\mathrm{cl}}-2.
$$
There are $2L$ literal groups with $2N$ columns each, $\alpha+\delta$ anchor groups with $N$ columns each, and singleton fillers. Clone equalities require $4(2L-1)N$ cap rows, anchor equalities require $2(\alpha+\delta-1)N$, and the star requires $4N-2$. Adding the $K$ group caps, $N$ variable rows, and $M_{\mathrm{cl}}$ clause rows yields the formula for $m$. These counts are consistent with the linear-size reduction but are not used to infer hardness from the finite checks.

All listed diagnostics pass. They establish only their stated finite assertions and implementation consistency. They do not prove universal results, certify global novelty, or constitute machine-checked proofs of the paper. The older CVaR matrix tests described in Appendix O are a separate recorded computation; they are not relabeled as new diagnostics.

# References for the new results

The bibliography inside Appendix O supplies the original complexity references and their access qualifications. The following entries identify the additional technical comparisons used in the main text.

- **[RU02]** R. Tyrrell Rockafellar and Stanislav Uryasev. Conditional value-at-risk for general loss distributions. *Journal of Banking & Finance* 26(7):1443–1471, 2002. [DOI 10.1016/S0378-4266(02)00271-6](https://doi.org/10.1016/S0378-4266(02)00271-6).
- **[ZF09]** Shushang Zhu and Masao Fukushima. Worst-Case Conditional Value-at-Risk with Application to Robust Portfolio Management. *Operations Research* 57(5):1155–1168, 2009. [DOI 10.1287/opre.1080.0684](https://doi.org/10.1287/opre.1080.0684). [Complete author technical report, 5 July 2005](https://www.amp.i.kyoto-u.ac.jp/tecrep/ps_file/2005/2005-006.pdf).
- **[DKW19]** Erick Delage, Daniel Kuhn, and Wolfram Wiesemann. “Dice”-sion–Making Under Uncertainty: When Can a Random Decision Reduce Risk? *Management Science* 65(7):3282–3301, 2019. [DOI 10.1287/mnsc.2018.3108](https://doi.org/10.1287/mnsc.2018.3108). [Accepted author manuscript, 4 May 2018](https://spiral.imperial.ac.uk/server/api/core/bitstreams/c576dcac-7c8d-4c20-a51a-8bfa1fbe4494/content).
- **[MWW26]** Tiantian Mao, Ruodu Wang, and Qinyu Wu. Model Aggregation for Risk Evaluation and Robust Optimization. *Management Science* 72(7):6350–6367, 2026; first published online 7 November 2025. [DOI 10.1287/mnsc.2023.03523](https://doi.org/10.1287/mnsc.2023.03523). [Complete author manuscript including appendices](https://sas.uwaterloo.ca/~wang/papers/2025Mao-Wang-Wu-MS.pdf).
- **[PWW25]** Silvana M. Pesenti, Qiuqi Wang, and Ruodu Wang. Optimizing distortion riskmetrics with distributional uncertainty. *Mathematical Programming*, Series A, 213:51–106, 2025; first published online 29 July 2024. [DOI 10.1007/s10107-024-02128-6](https://doi.org/10.1007/s10107-024-02128-6). [Complete author manuscript, 5 July 2024](https://sas.uwaterloo.ca/~wang/papers/2024Pesenti-Wang-Wang-MP.pdf).
- **[ABCHK17]** Alexandru V. Asimit, Valeria Bignozzi, Ka Chun Cheung, Junlei Hu, and Eun-Seok Kim. Robust and Pareto optimality of insurance contracts. *European Journal of Operational Research* 262(2):720–732, 2017. [DOI 10.1016/j.ejor.2017.04.029](https://doi.org/10.1016/j.ejor.2017.04.029). [Published article text](https://hub.hku.hk/bitstream/10722/248567/1/content.pdf).
- **[KM18]** Jan Křetínský and Tobias Meggendorfer. Conditional Value-at-Risk for Reachability and Mean Payoff in Markov Decision Processes. *Proceedings of LICS*, 2018. [DOI 10.1145/3209108.3209176](https://doi.org/10.1145/3209108.3209176). [Author manuscript](https://arxiv.org/abs/1805.02946).
