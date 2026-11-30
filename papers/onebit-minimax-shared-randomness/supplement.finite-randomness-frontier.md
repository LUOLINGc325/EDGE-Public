# Exact finite-randomness minimax one-bit quantization

# Abstract

An encoder observes an arbitrary deterministic scalar in $[0,1]$ and sends exactly one bit. Shared randomness is independent of the input, private coins are conditionally independent given the public seed, and reconstruction may be biased. For every integer $M\ge1$, we determine the exact least worst-case mean squared error when the public seed has at most $M$ states of arbitrary probabilities:

$$
V_M=\frac{q_M^M}{4(1+q_M^2)},\qquad
q_M=\frac{M}{2+\sqrt{(M-1)^2+3}}.
$$

We give an explicit attaining protocol and prove uniqueness of its law of ordered decoder pairs after nearest-center reduction. The converse applies to all admissible original encoders and independent private coins. It combines a variable Bayes-source family with an exactly minimized threshold-gap deficit, yielding a nonlinear dual certificate that detects the finite support budget. The reduced optimum has a geometric array of decoder values and equal logarithmic threshold spacing. For $M\ge3$, its state probabilities have two distinct levels. Its endpoint probabilities are irrational for $M\ge3$. Equiprobable strings are strictly inferior to arbitrary-probability states at every common cardinality $N\ge3$.

We also give complete proofs of the unlimited-state value $1/(8e)$, uniqueness of both saddle marginals, and the impossibility of exact attainment by a countable seed. The sharp excess-risk constants are $1/(48e)$ for $M^2(V_M-1/(8e))$ and $1/(12e)$ for $4^R(V_R^{\mathrm{fair}}-1/(8e))$. The fair-bit upper bound keeps every seed-string probability exact through a boundary adjustment. A spacing theorem describes every asymptotically optimal arbitrary-weight sequence. Exact finite equiprobable-seed values beyond two strings are not determined. Uniqueness of reduced decoder-pair laws is distinguished throughout from uniqueness of unreduced encoders.

**Keywords:** randomized quantization; one-bit communication; minimax decision theory; common randomness; finite mixtures; exact resource tradeoff.

# 1. Problem and contribution

Ben Basat, Mitzenmacher, and Vargaftik [1] study the same bounded scalar, one-bit, worst-case squared-error problem with shared randomness. For biased reconstruction, they give a lower bound above $0.0459$ and a numerical eight-shared-bit upper bound approximately $0.04599$; the exact value remains unresolved in that paper. Their threshold reduction, distributional lower-bound method, and posterior-mean reconstruction are prior ingredients, not new methods claimed here.

Our main finite-budget result determines the entire arbitrary-probability public-state frontier, including each integer budget, exact attainment, and the unique reduced optimal law. The unrestricted value alone closes a small numerical gap. The finite theorem is stronger in a different direction: it makes no high-rate approximation and does not assume that a symmetric or equal-ripple trial family contains the minimizer. A variable Bayes certificate, supplemented by a global threshold-gap minimization, proves that those structures are necessary at equality. The same argument provides an exact nonlinear dual for the fixed model, rather than a minimax interchange that ignores the support constraint.

The complete development also contains the unlimited-state saddle point and its two uniqueness statements, an explicit midpoint construction with its own exact risk, sharp large-budget constants for two different randomness models, and a necessary unweighted threshold-spacing law. These results have distinct logical roles. In particular, the midpoint construction's risk and coefficient do not equal the finite-budget optimal value; the exact optimal formula is proved separately in Section 10. The sharp leading arbitrary-state coefficient also follows from that formula. A fair-seed boundary correction is still needed for the matching fair-bit upper constant.

Randomized quantizers as mixtures, their existence under output constraints, and finite-randomization approximation were developed more generally by Saldi, Linder, and Yüksel [2]. Their Section IV, Theorems 5 and 6, concerns a known source and a relaxed output-distribution constraint. The same authors [5] characterize an asymptotic achievable region with limited common randomness, a fixed independent and identically distributed source, block coding, and an output-distribution constraint. Common randomness as a coding resource and its rate tradeoffs are therefore established subjects. Here there is one deterministic input, one transmitted bit, no prescribed output law, and a hard finite support budget. Our exact extremizers and finite-cardinality minimax penalty do not generalize those papers' general existence or asymptotic rate-region theorems.

Two recent neighbors require particular care. Adaptive Unbiased Quantization [3] optimizes input-dependent vector quantization under unbiasedness and transmits an input-dependent quantizer table; its model differs from the fixed one-bit channel here. The accessible abstract and author repository of [4] concern pointwise-unbiased compression on the whole real line, source-averaged second moments, and a Gaussian location problem. That paper's full text was not obtained for this comparison. No proof below uses an unavailable result. Literature checks describe the retrieved record, not an exhaustive certification of priority.

## 1.1. Model and notation

A protocol has a public random variable $U$, an encoder-private random variable $E$, and a decoder-private random variable $H$. Their joint law is chosen independently of the input. Conditional on $U$, $E$ and $H$ are independent. All randomness that can be used in a correlated way by both terminals is included in $U$. Measurable encoder and decoder kernels are allowed, or equivalently measurable maps on standard Borel seed spaces with auxiliary independent uniform coins. The encoder sends


$$
B=\mathsf e(x,U,E)\in\{0,1\},
$$


and the decoder returns $\widehat x=\mathsf d(B,U,H)\in\mathbb R$. There are no timing, silence, variable-length, or auxiliary-message channels. We impose no continuity, monotonicity, threshold, symmetry, or unbiasedness restriction on the original protocol. Infinite risk is allowed but cannot improve an infimum.

For a protocol $\Pi$, define


$$
\mathcal R_\Pi(x)=\mathbb E(\widehat x-x)^2,
\qquad V_\infty=\inf_\Pi\sup_{x\in[0,1]}\mathcal R_\Pi(x).
$$


Let $V_M$ denote the same infimum when $U$ has at most $M$ states, with arbitrary state probabilities, for an integer $M\ge1$. Let $V_R^{\mathrm{fair}}$ denote the infimum when $U$ is exactly $R$ independent fair bits, for an integer $R\ge0$. The encoder and decoder may ignore seed bits or map several seed strings to the same action. Private randomness remains unrestricted in both definitions. A correlated private seed not counted in $U$ would violate this model and invalidate any public-state budget.

Work in centered coordinates $z=2x-1\in[-1,1]$, with $\widehat z=2\widehat x-1$. Every squared risk is then four times its original-coordinate value. Write


$$
C=e^{-1},\qquad r=\frac{1-C}{2},\qquad s=\frac{1+C}{2},
\qquad d(t)=\sqrt{C+t^2},\qquad D=\frac C2. \tag{1}
$$


**Lemma 1 (constant identities).** We have $0\lt C\lt 1$, $r+s=1$, $s-r=C$, $d(\pm r)=s$, and


$$
\frac r{\sqrt C}=\sinh(1/2),\qquad
\operatorname{arsinh}\frac r{\sqrt C}=\frac12. \tag{2}
$$


**Proof.** Since $\sqrt C=e^{-1/2}$, the first equality in (2) follows from the exponential definition of $\sinh$. All remaining identities follow by substitution. In particular $s^2-r^2=C$. $\square$

## 1.2. Main results

**Theorem 2 (exact value and unique saddle marginals).** In the model of Section 1.1,


$$
\boxed{V_\infty=\frac1{8e}.} \tag{3}
$$


In centered coordinates, an optimal protocol is specified by


$$
a(t)=t-d(t),\qquad b(t)=t+d(t), \tag{4}
$$


and the public threshold law


$$
Q_* =\frac14\delta_{-r}+
\frac{\mathbf1_{(-r,r)}(t)}{2d(t)}\,dt+
\frac14\delta_r. \tag{5}
$$


Send $B=\mathbf1_{\{z\ge t\}}$ and reconstruct as $a(t)$ or $b(t)$. The unique least-favorable Borel source law on $[-1,1]$ is


$$
P_* =\frac{C}{1+C}\delta_{-1}+
\frac{C\mathbf1_{(-r,r)}(z)}{2(C+z^2)^{3/2}}\,dz+
\frac{C}{1+C}\delta_1. \tag{6}
$$


Among laws of ordered decoder pairs used with nearest-center encoding, the optimal law is uniquely the pushforward of $Q_*$ by $t\mapsto(a(t),b(t))$. This does not assert uniqueness of all unreduced encoding kernels.

**Theorem 3 (finite shared randomness).** Put


$$
A=\frac{C(1-C)^3}{6(1+C)^3}>0,\qquad
K=\frac{(1+C)^2}{64}. \tag{7}
$$


For every integer $M\ge1$,


$$
V_M-\frac1{8e}\ge\frac{A}{(M+1)^2}. \tag{8}
$$


For every integer $M\ge3$,


$$
V_M-\frac1{8e}\le\frac{K}{(M-2)^2}. \tag{9}
$$


For every integer $R\ge2$,


$$
\frac{A}{(2^R+1)^2}
\le V_R^{\mathrm{fair}}-\frac1{8e}
\le\frac{(1+C)^2}{16\,4^R}. \tag{10}
$$


Consequently $V_M-V_\infty=\Theta(M^{-2})$ and $V_R^{\mathrm{fair}}-V_\infty=\Theta(4^{-R})$. These order bounds by themselves do not identify finite-budget optima or sharp coefficients. Theorem F8 in Section 10 supplies the exact arbitrary-probability value at every $M$, and Theorem S5 in Section 11 supplies both sharp asymptotic coefficients. Exact finite equiprobable-seed values for $N\ge3$ remain outside the conclusions.

The proof of Theorem 2 occupies Sections 2--5. Sections 6--8 prove Theorem 3 and the exact risk of the displayed midpoint construction. All those claims and proofs are included in full. Sections 9--10 add the exact finite-state theorem, and Section 11 proves the sharp fair-bit constant and spacing rigidity.

For orientation, the principal finite-budget conclusion, stated and proved as Theorem F8, is

$$
V_M=\frac{q_M^M}{4(1+q_M^2)},\qquad
q_M=\frac{M}{2+\sqrt{(M-1)^2+3}},\qquad M\ge1.
$$

Its reduced optimizer is unique, and $V_{M+1}\lt V_M$. At equal cardinality, equiprobable strings are strictly inferior for every $N\ge3$; this does not determine their exact finite optimum. The sharp large-budget resource constants, proved in Theorem S5, are

$$
\lim_{M\to\infty}M^2(V_M-V_\infty)=\frac1{48e},\qquad
\lim_{R\to\infty}4^R(V_R^{\mathrm{fair}}-V_\infty)=\frac1{12e}.
$$

Ordinary declaration numbers 1--25 refer to the unlimited-state and midpoint-construction development. Labels F1--F13 and S1--S7 distinguish the finite-state and sharp-resource developments; these label families do not change the definitions in Section 1.1.

## 1.3. Reader orientation

The main result concerns a randomness budget, while communication stays fixed at one bit. A public state selects a pair of reconstruction values; the transmitted bit chooses one member of that pair. An arbitrary-probability state budget and a uniform bit-string budget are different constraints. Section 10 gives exact values for the former, whereas Section 11 gives a sharp large-budget result for the latter.

For a first reading, start with the model in Section 1.1 and the explicit finite-state protocol in Theorem F8. Then read the gap certificate in Section 9 and the lower-bound argument in Sections 10.1--10.3. The equalities in that argument explain why the optimal geometry is forced. Elementary expectation, single-variable calculus, convexity and asymptotic notation cover most of this route. Sections 4--5 and the fair-bit converse additionally use distributional derivatives and weak convergence of probability measures on a compact space; the specialized identities are proved where they are needed.

# 2. Reduction to mixed two-center quantizers

**Lemma 4 (pointwise reduction with preservation of the shared budget).** Every admissible protocol is pointwise dominated in squared risk by a public mixture of ordered pairs $-1\le a\le b\le1$ with nearest-center encoding. The reduction does not increase the number of public seed states and preserves an equiprobable seed space when one is prescribed.

**Proof.** First clip every decoder output to $[-1,1]$. Projection onto this interval decreases its distance to every possible $z$, and makes the outputs bounded. Conditional on a public seed $u$ and a message $b$, replace the clipped decoder output by its mean over the decoder-private coin. The conditional independence in Section 1.1 ensures that this output law depends on $u,b$, not on the input or on the encoder-private coin beyond $b$. Jensen's inequality therefore improves squared risk pointwise. Clipping first avoids integrability qualifications.

There are now two deterministic decoder values for each $u$. Order them, relabeling the bit when necessary. At every $z$ replace the possibly randomized encoder by a nearest-center choice. A convex combination of the two squared losses is at least their minimum. All steps are measurable; bounded kernel integration defines the decoder means, and the tie rule $B=1$ selects a measurable encoder. They change no public seed. $\square$

For an ordered pair define


$$
\ell_{a,b}(z)=\min\{(z-a)^2,(z-b)^2\}.
$$


If $a\lt b$, write $t=(a+b)/2$ and $d=(b-a)/2$. Then


$$
\ell_{a,b}(z)=(z-t)^2+d^2-2d|z-t|
=(|z-t|-d)^2. \tag{11}
$$


A nearest-center encoder has one threshold $t$. A constant pair $a=b$ has no switching threshold. Thus arbitrary nonmonotone encoders and independent private randomization cannot evade subsequent lower bounds. A law on the compact triangle of ordered pairs realizes a public mixture directly, so the reduction loses no possible optimal value.

**Lemma 5 (fixed-partition Bayes identity).** Let a source $P$ have mean zero and second moment $m_2$. For a threshold with left mass $F\in(0,1)$ and left first moment $M$, the minimum risk over the two reconstruction values for that fixed partition is


$$
m_2-\frac{M^2}{F(1-F)}. \tag{12}
$$


Equality requires the reconstruction values $M/F$ and $-M/(1-F)$. A one-cell partition has minimum risk $m_2$.

**Proof.** Expanding the risk and completing the square separately in both cells gives


$$
m_2-\frac{M^2}{F}-\frac{M^2}{1-F}
+F\left(a-\frac MF\right)^2
+(1-F)\left(b+\frac M{1-F}\right)^2.
$$


Both positive-weight square terms vanish exactly at the claimed centroids. For one cell the usual variance decomposition applies. $\square$

# 3. A dual certificate and the exact upper bound

## 3.1. The least-favorable candidate

**Lemma 6 (source normalization, moments, and threshold gain).** Formula (6) defines a probability measure with mean zero and second moment $3C/2$. For $-r\le t\le r$, its left mass and first moment are


$$
F_*(t)=\frac12+\frac{t}{2d(t)},\qquad
M_*(t)=-\frac{C}{2d(t)}. \tag{13}
$$


For every nontrivial threshold $-1\lt t\lt 1$,


$$
\frac{M_*(t)^2}{F_*(t)(1-F_*(t))}=C. \tag{14}
$$


**Proof.** The continuous mass is $r/s=(1-C)/(1+C)$, using the antiderivative $z/(2\sqrt{C+z^2})$. Adding the two atoms gives one. The law is symmetric. Integrating the density and $z$ times the density gives (13). In particular


$$
F_*(t)(1-F_*(t))=\frac C{4d(t)^2}.
$$


For $-1\lt t\lt -r$ the pair $(F_*,M_*)$ is $(C/(1+C),-C/(1+C))$; for $r\lt t\lt 1$ it is $(1/(1+C),-C/(1+C))$. These formulas give (14) in both gaps as well. Finally,


$$
\begin{aligned}
\mathbb E_{P_*}Z^2
&=\frac{2C}{1+C}
 +C\int_0^r\frac{z^2}{(C+z^2)^{3/2}}\,dz\\
&=\frac{2C}{1+C}
 +C\left(\operatorname{arsinh}\frac r{\sqrt C}-\frac rs\right)
=\frac{3C}{2}.
\end{aligned} \tag{15}
$$


This calculation uses (2). $\square$

**Proposition 7 (global converse and Bayes equality).** Every one-bit protocol has centered Bayes risk at least $D$ under $P_*$. An ordered pair with nearest-center encoding has Bayes risk $D$ if and only if it is $(a(t),b(t))$ for some $t\in[-r,r]$.

**Proof.** Apply Lemma 4. For distinct clipped centers the midpoint lies in $(-1,1)$, both cells have positive $P_*$ mass, and Lemmas 5 and 6 give risk at least $3C/2-C=D$. Constant pairs have risk at least $3C/2>D$. Average over the public seed; boundedness or Tonelli justifies this step.

Equality in Lemma 5 fixes both centroids. On an inner partition, (13) gives precisely $a(t),b(t)$, whose midpoint is $t$. On a gap partition the centroids are $(-1,C)$ or $(-C,1)$, whose midpoints are $-r$ or $r$. Hence equality for an actual nearest-center pair puts its midpoint in $[-r,r]$. Conversely each displayed pair attains $D$ by (12)--(14). The source has no atom at these midpoints, so tie allocation is immaterial. We do not require (14) for randomized partial splits of an endpoint atom. $\square$

## 3.2. The primal certificate

**Lemma 8 (feasibility and logarithmic parameter).** The measure $Q_*$ in (5) has total mass one. For $t\in[-r,r]$, the centers in (4) lie in $[-1,1]$, are distinct, and have midpoint $t$. With


$$
t=\sqrt C\sinh u,\qquad -\tfrac12\le u\le\tfrac12,
$$


we have


$$
d(t)=\sqrt C\cosh u,\qquad
a(t)=-\sqrt C e^{-u},\qquad b(t)=\sqrt C e^u. \tag{16}
$$


The public law of $u$ has atoms $1/4$ at each endpoint and density $1/2$ on $(-1/2,1/2)$.

**Proof.** The continuous mass in (5) is $\operatorname{arsinh}(r/\sqrt C)=1/2$. Both centers are strictly increasing functions of $t$, with endpoint pairs $(-1,C)$ and $(-C,1)$. Formula (16) follows from the exponential definitions, and $dt=d(t)\,du$ gives the law of $u$. $\square$

**Lemma 9 (risk curvature of a threshold mixture).** For any probability law $Q$ on $[-r,r]$, let


$$
R_Q(z)=\int (|z-t|-d(t))^2\,Q(dt).
$$


This function is continuous, and its distributional second derivative on $(-1,1)$ is


$$
R_Q''=2\,dz-4d(t)Q(dt). \tag{17}
$$


Here a distributional identity means equality after pairing with every smooth compactly supported test function. In particular, a threshold atom of mass $w$ creates a derivative jump $-4d(t)w$.

**Proof.** Joint continuity and compactness give continuity of the integral. For a fixed $t$, twice integrating by parts on the two sides of $t$ in (11) gives the usual quadratic curvature $2\,dz$ and the derivative jump $-4d(t)\delta_t$. Integrating this test-function identity against $Q$ is justified by boundedness on the compact support of the test function, and yields (17). $\square$

**Proposition 10 (exact pointwise primal risk).** The protocol (4)--(5) has risk


$$
R_*(z)=
\begin{cases}
D,& |z|\le r,\\
D+(|z|-r)(|z|-1),& r\le|z|\le1.
\end{cases} \tag{18}
$$


Its maximum is $D$, attained exactly on $S=[-r,r]\cup\{-1,1\}$.

**Proof.** Equation (17) and the density of $Q_*$ give $R_*''=0$ on $(-r,r)$. The function is even, hence constant there. At zero its atomic contribution is $C^2/2$, and its continuous contribution is


$$
\int_0^r\frac{(d(t)-t)^2}{d(t)}\,dt
=C\int_0^{1/2}e^{-2u}\,du=\frac{C(1-C)}2.
$$


Thus its constant value is $D$. At $r$, the atom creates a derivative jump $-s$ from the zero inner derivative. To the right, curvature is $2$. Consequently the risk is $D+(z-r)^2-s(z-r)$, equal to (18) since $r+s=1$. Reflection handles the left. The added term is negative exactly in the two outer open gaps. $\square$

Proposition 7 and Proposition 10 establish (3), with no interchange theorem needed: the explicit source and protocol certify opposite inequalities and attain equality. They also exhibit a saddle point for the bilinear expected-loss game between public mixtures and source distributions.

# 4. Rigidity of the reduced optimal strategy

**Theorem 11 (canonical uniqueness and continuous randomness necessity).** The minimizing law of ordered decoder pairs with nearest-center encoding is uniquely the law in Theorem 2. It has continuous threshold mass $1/2$. No purely countably supported public seed, in particular no finite public seed, can attain $V_\infty$ under the private-coin model.

**Proof.** Let a reduced mixture have worst centered risk $D$. Its Bayes risk under $P_*$ is both at least $D$ by Proposition 7 and at most $D$ pointwise. Thus its component Bayes risks, each at least $D$, equal $D$ almost surely. The equality part of Proposition 7 confines its pairs to the curve (4); let $Q$ be the induced threshold law.

The continuous risk $R_Q\le D$ integrates to $D$ under a measure with positive density everywhere in $(-r,r)$. Therefore $R_Q=D$ throughout $[-r,r]$. Equation (17), restricted to the interior, forces


$$
Q(dt)=\frac{dt}{2d(t)}\quad\text{on }(-r,r). \tag{19}
$$


The remaining endpoint masses $\alpha=Q\{-r\}$ and $\beta=Q\{r\}$ sum to $1/2$. The interior-density contribution is even and differentiable at zero. The endpoint risk derivative at zero is $2C(\beta-\alpha)$. Constancy forces $\alpha=\beta=1/4$.

A countably supported public seed remains countably supported after Lemma 4, whereas its optimal threshold pushforward would have to contain the nonzero absolutely continuous measure (19). This is impossible. $\square$

**Proposition 12 (unreduced encoders need not be unique).** The canonical uniqueness conclusion cannot be extended to uniqueness of every original encoder.

**Proof.** Keep $Q_*$ and its decoder values. For $z\in(r,1)$ define


$$
S(z)=D-R_*(z)=(z-r)(1-z)>0,
$$



$$
H(z)=\int 4d(t)(z-t)\,Q_*(dt)>0,
$$


and $\eta(z)=\min\{1/2,S(z)/(2H(z))\}$. On this open interval, all nearest-center messages choose the upper center. Independently flip that message with probability $\eta(z)$ using an encoder-private coin; do not flip elsewhere. The excess risk of a wrong choice at $(z,t)$ is exactly $4d(t)(z-t)$. Hence the modified risk is $R_*(z)+\eta(z)H(z)\le R_*(z)+S(z)/2\lt D$ on the gap and unchanged elsewhere. The modified protocol remains minimax, yet its encoder differs on an open set. All displayed functions are continuous on the gap, so the modified rule is measurable. $\square$

# 5. Uniqueness of the least-favorable source

For a Borel law $P$ on $[-1,1]$ write


$$
\mathfrak b(P)=\inf_{-1\le a\le b\le1}\int\ell_{a,b}(z)\,P(dz).
$$


This equals the Bayes infimum over all protocols: Lemma 4 reduces to mixtures, and averaging deterministic risks cannot beat their infimum. A law is least favorable if $\mathfrak b(P)=D$.

**Lemma 13 (support and equalizer implications).** Every least-favorable law $P$ is supported on $S=[-r,r]\cup\{-1,1\}$. Every canonical pair $(a(t),b(t))$ with $t\in[-r,r]$ is Bayes optimal for $P$.

**Proof.** Every deterministic pair has $P$-risk at least $D$, so averaging canonical pairs under $Q_*$ gives $\int R_*\,dP\ge D$. Equation (18) gives the reverse inequality. Its strict slack outside $S$ forces $P(S)=1$. The function


$$
L_P(t)=\int\ell_{a(t),b(t)}(z)\,P(dz)
$$


is continuous by bounded convergence, is everywhere at least $D$, and has $Q_*$ average $D$. Since $Q_*$ has positive density throughout the interior and positive endpoint atoms, $L_P(t)=D$ for every $t\in[-r,r]$. $\square$

**Lemma 14 (centroid identities without a symmetry assumption).** Let $P$ be least favorable, let $m=\int z\,P(dz)$, and let $F(t)=P(({-\infty},t])$, $M(t)=\int_{z\le t}z\,P(dz)$. Then $P$ has no atoms in $(-r,r)$, and throughout that interval


$$
F(t)=\frac{t+d(t)-m}{2d(t)},\qquad M(t)=a(t)F(t). \tag{20}
$$


**Proof.** First both cells have positive mass for every interior threshold. If $F(t_0)=0$ at an interior $t_0$, every smaller interior threshold $t$ puts all source mass in the right cell. Bayes optimality of its pair forces $b(t)=m$, by the strict one-cell square completion. This contradicts strict monotonicity of $b$ on an interval. If $F(t_0)=1$, larger interior thresholds similarly force the strictly increasing $a(t)$ to equal $m$ on an interval. Thus $0\lt F(t)\lt 1$.

At every nonatom threshold, hold its two cells fixed while varying their reconstruction values. Lemma 13 and strict square completion force the two centroids to be $a(t)$ and $b(t)$; changing to the centroids is an admissible protocol, even before nearest-center reduction. Hence


$$
M(t)=a(t)F(t),\qquad m-M(t)=b(t)(1-F(t)).
$$


Solving gives (20) at nonatom points. A probability measure has at most countably many atoms, so nonatom points are dense. Right-continuity of $F,M$ extends these identities to every interior $t$. The right-hand sides are continuous, so taking nonatom sequences from the left as well shows that $F$ has no jumps there. This proves the no-atom assertion and (20). $\square$

**Proposition 15 (the mean and the entire source law are forced).** Every least-favorable law is $P_*$.

**Proof.** Formula (20) is smooth, so its CDF determines an absolutely continuous interior restriction with


$$
F'(t)=\frac{C+mt}{2d(t)^3}. \tag{21}
$$


The measure identity $dM=t\,dF$ becomes $M'=tF'$ on the interior. On the other hand, $M=aF$, $a'=1-t/d$, and (20)--(21) give


$$
M'(t)-tF'(t)=-\frac{m}{2d(t)}.
$$


Therefore $m=0$. Formula (20) reduces to (13), and the interior density is $C/(2d^3)$.

Taking $t\downarrow-r$ from within the interior yields


$$
P([-1,-r])=\frac{C}{1+C},\qquad
\int_{[-1,-r]}z\,P(dz)=-\frac{C}{1+C}.
$$


By Lemma 13 this part is supported on $\{-1,-r\}$. Its first moment equals the negative of its total mass, and $-r>-1$, so all of it is at $-1$. In particular $P\{-r\}=0$. Taking $t\uparrow r$ from within the interior and subtracting from total mass one and mean zero gives the analogous total mass and first moment on $[r,1]$; all that mass must be at $1$, with no atom at $r$. This is exactly (6). $\square$

This completes all uniqueness assertions in Theorem 2. No symmetry or initial density assumption on a competing least-favorable source was used.

**Corollary 16 (worst two-center source distortion on an interval).** For every closed interval $I$ of length $L>0$,


$$
\sup_{P:\,P(I)=1}\ \inf_{a,b\in\mathbb R}
\mathbb E_P\min\{(X-a)^2,(X-b)^2\}
=\frac{L^2}{8e}. \tag{22}
$$


The maximizing source is uniquely the affine image of (6) from $[-1,1]$ to $I$. For $L=0$ the value is zero and the only source is the point mass.

**Proof.** For any $P$ on $[-1,1]$, averaging the canonical deterministic quantizers gives Bayes risk at most $D$ by (18), so at least their infimum is at most $D$. Proposition 7 gives equality for $P_*$ and Proposition 15 gives uniqueness. Projection permits centers to be restricted to the interval. An affine map with slope $L/2$ multiplies all losses by $L^2/4$. The degenerate interval statement is immediate. This is an equivalent extremal-source formulation, not an additional independent minimax problem solved by a new method. $\square$

# 6. A converse for every finite public seed

**Lemma 17 (quadratic deficit between thresholds).** For any finite public mixture of reduced quantizers, let $R$ be its centered risk and $V=\sup_{[-1,1]}R$. On a closed interval $[l,u]$ with no threshold in its interior,


$$
V-R(z)\ge(z-l)(u-z),\qquad l\le z\le u. \tag{23}
$$


**Proof.** Each selected squared loss is a quadratic with second derivative $2$ on the open interval, so the mixture also has that curvature because its weights sum to one. Continuity extends the quadratic to both endpoints. The function $V-R(z)-(z-l)(u-z)$ is affine and has nonnegative endpoint values, so it is nonnegative throughout. $\square$

**Proposition 18 (all-protocol cardinality bound).** Inequality (8) holds for every integer $M\ge1$.

**Proof.** By Lemma 4 it suffices to consider a reduced mixture with at most $M$ thresholds. Partition $[-r,r]$ at its distinct interior thresholds into $k\le M+1$ intervals of positive lengths $\lambda_1,\ldots,\lambda_k$; thresholds at the endpoints create no additional interval. Write $g=V-R\ge0$. Proposition 7 gives


$$
V-D\ge V-\mathbb E_{P_*}R=\mathbb E_{P_*}g.
$$


On the inner interval the density of $P_*$ is at least


$$
f_{\min}=\frac{C}{2s^3}=\frac{4C}{(1+C)^3}.
$$


Dropping all other nonnegative contributions and using (23),


$$
\begin{aligned}
V-D
&\ge\frac{f_{\min}}6\sum_{i=1}^k\lambda_i^3\\
&\ge\frac{f_{\min}(2r)^3}{6k^2}
\ge\frac{2C(1-C)^3}{3(1+C)^3(M+1)^2}.
\end{aligned} \tag{24}
$$


The middle inequality is convexity of $u^3$ on nonnegative numbers and $\sum_i\lambda_i=2r$. Dividing by four and taking the infimum proves (8). The reduction can only decrease worst risk, so the same inequality holds for the original protocols with any independent private coins. $\square$

# 7. Explicit finite seeds and their exact risk

For an integer $n\ge1$, put $\delta=1/n$ and take log-parameter midpoints


$$
u_j=-\frac12+(j-\tfrac12)\delta,\qquad
t_j=\sqrt C\sinh u_j,\qquad j=1,\ldots,n. \tag{25}
$$


Keep endpoint states $u=\pm1/2$ with weight $1/4$ each, and give each midpoint weight $1/(2n)$. Decode using (16), with nearest-center encoding. Let $R_n$ be its centered risk and $W_n=\sup R_n$.

**Lemma 19 (finite-seed feasibility and fair-bit realization).** This construction has $n+2$ distinct public states. For $M\ge3$, choosing $n=M-2$ respects the arbitrary-probability state budget. For $R\ge2$, choosing $n=2^{R-1}$ is realizable by exactly $R$ fair bits: assign $2^{R-2}$ seed strings to each endpoint and one string to each of the $n$ midpoints.

**Proof.** The midpoints are distinct and strictly inside the endpoint interval, the probabilities are nonnegative and sum to one, and (16) supplies feasible centers. The fair-bit assignment uses $2\cdot2^{R-2}+2^{R-1}=2^R$ equiprobable strings, with precisely the stated probabilities. $\square$

**Lemma 20 (risk at each inner threshold).** For all $n\ge1$ and $1\le j\le n$,


$$
R_n(t_j)=A_\delta t_j^2+B_\delta, \tag{26}
$$


where


$$
A_\delta=1-\frac{\delta}{\sinh\delta},\qquad
B_\delta=\frac{C^2}{2}+\frac\delta2
\left(C\coth\delta-C^2\operatorname{csch}\delta\right). \tag{27}
$$


**Proof.** Write $y_i=e^{(i-1/2)\delta}$ and $d_j=d(t_j)$. The upper center is $Cy_i$, and the lower is $-y_i^{-1}$. At $z=t_j$, choose the upper center for $i\le j$ and the lower for $i>j$; the tie choice does not change squared loss. Finite geometric sums give


$$
\begin{aligned}
S_1&=-C\sum_{i\le j}y_i+\sum_{i>j}y_i^{-1}
=-t_j\coth(\delta/2)-d_j,\\
S_2&=C^2\sum_{i\le j}y_i^2+\sum_{i>j}y_i^{-2}\\
&=(C+2t_j^2)\coth\delta+2t_jd_j
-C^2\operatorname{csch}\delta.
\end{aligned} \tag{28}
$$


For example the first partial sum is $e^{\delta/2}(e^{j\delta}-1)/(e^\delta-1)$; substituting $e^{j\delta}=e^{1/2+\delta/2+u_j}$ gives the first equality after combining with its reciprocal tail. Applying the same identity with $2\delta$ gives the second. The endpoint states contribute $(t_j^2+C^2)/2$. Expanding the midpoint losses therefore gives


$$
R_n(t_j)=t_j^2+C^2/2+\delta t_j S_1+(\delta/2)S_2.
$$


The mixed terms cancel. Using $\coth(\delta/2)-\coth\delta=\operatorname{csch}\delta$ gives (26). All denominators are positive since $\delta>0$; empty tail sums when $j=n$ are zero. $\square$

**Lemma 21 (no exterior maximum above the ideal risk).** For $r\le|z|\le1$, we have $R_n(z)\le R_*(z)\le D$.

**Proof.** For $r\le z\le1$, every threshold uses its upper center, so the continuous-part loss as a function of $u$ is $g_z(u)=(z-\sqrt C e^u)^2$. Its even part is


$$
\bar g_z(u)=z^2-2z\sqrt C\cosh u+C\cosh(2u).
$$


It has second derivative


$$
\bar g_z''(u)=-2z\sqrt C\cosh u+4C\cosh(2u)\ge0.
$$


Indeed $z\le1\lt 2\sqrt C$ and $\cosh(2u)\ge\cosh u$. The elementary inequality $e\lt 4$ proves $2\sqrt C>1$. Symmetry makes both the midpoint sum and the integral of $g_z$ equal those of its even part. On each cell a convex function has midpoint value at most its cell average. The endpoint atoms are unchanged, so $R_n(z)\le R_*(z)$. Reflect for negative $z$. $\square$

**Theorem 22 (exact risk of the displayed finite construction).** For every integer $n\ge1$,


$$
\boxed{\begin{aligned}
W_n={}&\left(1-\frac\delta{\sinh\delta}\right)
C\sinh^2\frac{1-\delta}{2}
+\frac{C^2}{2}\\
&+\frac\delta2\left(C\coth\delta
-C^2\operatorname{csch}\delta\right),\qquad\delta=1/n.
\end{aligned}} \tag{29}
$$


The original-coordinate worst risk is $W_n/4$.

**Proof.** The risk is convex quadratic between consecutive thresholds, so its maximum on each such interval occurs at an endpoint. It suffices to inspect all thresholds and $\pm1$. Lemma 21 puts all exterior candidates, including $\pm r$, at most $D$. Proposition 18 applied to this finite mixture gives $W_n>D$, so some inner threshold is a maximizer. Since $\sinh\delta>\delta$, $A_\delta>0$ in (27), and (26) is largest at the outermost inner nodes $j=1,n$. Their squares equal $C\sinh^2((1-\delta)/2)$, including $n=1$, when the sole node is zero. This gives (29). $\square$

# 8. Uniform rates and the construction coefficient

**Lemma 23 (midpoint error for a single downward derivative jump).** For a cell $[a,b]$ of length $\delta$ and midpoint $m$, the error functional


$$
\int_a^b g(u)\,du-\delta g(m)
$$


has the Peano kernel


$$
K_{a,b}(v)=
\begin{cases}(v-a)^2/2,&a\le v\le m,\\
(b-v)^2/2,&m\le v\le b.
\end{cases} \tag{30}
$$


For an absolutely continuous function whose almost-everywhere first derivative has a bounded-variation representative, the error is $\int K_{a,b}\,d g'$. In particular $0\le K_{a,b}\le\delta^2/8$. If $g$ has nonnegative smooth curvature and one downward derivative jump $-J$, the midpoint sum on a partition into such cells exceeds the integral by at most $J\delta^2/8$.

**Proof.** The functional vanishes on affine functions. Applying it to the hinge $(u-v)_+$ gives (30), by integrating separately for $v\le m$ and $v\ge m$. Representing a function with derivative of bounded variation as an affine function plus the integral of these hinges against $dg'$ proves the identity by Fubini. Smooth nonnegative curvature contributes nonnegative error. A negative atom of size $J$ contributes no less than $-J\delta^2/8$. If the jump is at a cell boundary, that kernel is zero from both sides, so there is no omitted boundary case. $\square$

**Proposition 24 (uniform construction bound).** For every $n\ge1$,


$$
0\lt \frac{W_n}{4}-\frac1{8e}
\le\frac{(1+C)^2}{64n^2}. \tag{31}
$$


**Proof.** Positivity follows from Proposition 18. In the interior $|z|\le r$, view the loss as


$$
g_z(u)=\min\{(z+\sqrt C e^{-u})^2,(z-\sqrt C e^u)^2\}.
$$


Its switch is $u_0=\operatorname{arsinh}(z/\sqrt C)$. On a lower-center branch, setting $A_u=\sqrt C e^{-u}$ gives $g_z''=2A_u(z+2A_u)\ge0$, since $A_u\ge C$ and $z\ge-r$, so $z+2A_u\ge2C-r=(5C-1)/2>0$. Here $e\lt 4\lt 5$ suffices. The upper-center branch is symmetric. At the switch the derivative jumps downward by $4(C+z^2)$; differentiating the two branches and using $z=(a+b)/2$ and (16) gives this value directly.

Lemma 23 and the continuous-component weight $1/2$ imply


$$
R_n(z)-R_*(z)
\le\frac12\frac{\delta^2}{8}\,4(C+z^2)
\le\frac{(1+C)^2}{16n^2}.
$$


Use $C+r^2=s^2$ for the last step. Lemma 21 already handles the exterior. Dividing by four proves (31). $\square$

Taking $n=M-2$ proves (9). For fair bits use $n=2^{R-1}$ in (31); the lower bound follows from (8) because an $R$-bit public seed has $2^R$ states. This proves (10) and Theorem 3. To interpret the rate, define $R_{\min}(\varepsilon)$ as the least integer fair-bit budget for which some protocol has worst risk at most $V_\infty+\varepsilon$. The explicit construction and the all-protocol lower bound imply


$$
R_{\min}(\varepsilon)=\frac12\log_2(1/\varepsilon)+O(1)
\quad\text{as }\varepsilon\downarrow0. \tag{32}
$$


Rounding the upper budget to an integer changes only the bounded term. This concerns public randomness, while the communicated message remains one bit.

**Proposition 25 (asymptotic coefficient of the explicit construction).** As $n\to\infty$,


$$
W_n=D+\frac{1+2C+3C^2}{24n^2}+O(n^{-3}). \tag{33}
$$


Consequently, for the fair-bit construction,


$$
\lim_{R\to\infty}4^R
\left(\frac{W_{2^{R-1}}}{4}-\frac1{8e}\right)
=\frac{1+2C+3C^2}{24}. \tag{34}
$$


**Proof.** The needed Taylor expansions, with bounded remainders near zero, are


$$
\begin{aligned}
1-\delta/\sinh\delta&=\delta^2/6+O(\delta^4),\\
\delta\coth\delta&=1+\delta^2/3+O(\delta^4),\\
\delta\operatorname{csch}\delta&=1-\delta^2/6+O(\delta^4),\\
C\sinh^2((1-\delta)/2)&=r^2+O(\delta).
\end{aligned}
$$


Substitute into (29). The constant term is $C/2$. The coefficient of $\delta^2$ is


$$
\frac{r^2}{6}+\frac C6+\frac{C^2}{12}
=\frac{1+2C+3C^2}{24}.
$$


This gives (33). Substituting $n=2^{R-1}$ and accounting for the factor four in the coordinate change proves (34). $\square$

# 9. A finite-budget Bayes-gap certificate

The usual Bayes lower bound does not see how many public states a protocol uses: an average of deterministic quantizers cannot improve their minimum Bayes loss. We add a nonnegative term determined by the gaps between the finitely many switching thresholds. This gives a cardinality-sensitive certificate without exchanging a nonconvex optimization over supports with a linear maximization over sources.

For a Borel probability law $P$ on $[-1,1]$, retain the notation

$$
\mathfrak b(P)=\inf_{-1\le a\le b\le1}\int\ell_{a,b}(z)\,P(dz).
$$

For an ordered list $T=(t_1,\ldots,t_M)$ with
$-1\le t_1\le\cdots\le t_M\le1$, append $t_0=-1,t_{M+1}=1$.
Define the continuous gap function by

$$
\phi_T(z)=(z-t_i)(t_{i+1}-z)\quad
\text{if }t_i\le z\le t_{i+1},
\qquad
I_M(P)=\inf_T\int\phi_T\,dP. \tag{F1}
$$

At a repeated node or an endpoint the function is zero, so the definition is unambiguous. Each factor in a nondegenerate gap is nonnegative.

**Lemma F1 (finite-budget certificate for every source).** Every admissible protocol with at most $M$ public states has centered worst risk at least

$$
\mathfrak b(P)+I_M(P) \tag{F2}
$$

for every Borel probability law $P$ on $[-1,1]$.

**Proof.** Apply Lemma 4. For the resulting mixture, let $R$ be the centered risk and $W=\max R$. Its risk is a quadratic of curvature $2$ between its distinct nonconstant thresholds. Include all these thresholds in a list of length $M$, padding by repetitions or arbitrary additional nodes if necessary. Lemma 17, which also holds on any further subdivision, gives $W-R\ge\phi_T$ pointwise. Every component has $P$-risk at least $\mathfrak b(P)$, and averaging preserves that inequality. Hence

$$
W=\int R\,dP+\int(W-R)\,dP
\ge\mathfrak b(P)+\int\phi_T\,dP
\ge\mathfrak b(P)+I_M(P).
$$

The original protocol has no smaller worst risk than its reduction. $\square$

**Theorem F2 (exact nonlinear dual for this one-bit problem).** For every $M\ge1$,

$$
\boxed{4V_M=\sup_{P\in\mathcal P([-1,1])}
          \{\mathfrak b(P)+I_M(P)\}.} \tag{F3}
$$

An explicit maximizing source is supplied in Section 10. It depends on $M$ and generally differs from the unique least-favorable source $P_*$ of the unlimited-state game. No uniqueness of the maximizing source in (F3) is asserted.

**Proof.** Lemma F1 proves that the right side is at most $4V_M$. Lemmas F3--F7 and Theorem F8 below construct a source $P_{\gamma_M}$ for which the certificate equals the risk of an admissible $M$-state protocol. Thus both sides equal that common value. $\square$

The functions $\mathfrak b(P)$ and $I_M(P)$ are infima of linear functionals of $P$, so both are concave in $P$. Their sum is not the Bayes risk in the ordinary unrestricted mixed-strategy game. In particular, (F3) is not obtained by assuming that the support constraint is convex. The exact equality is proved here for the bounded scalar squared-loss problem; it is not a claim about arbitrary communication models.

# 10. Exact finite-state values and all equality cases

## 10.1. A variable family of Bayes certificate sources

The constants $C,r,s,d,D$ in Sections 1--8 remain fixed as in (1). We now use a different symbol $\gamma\in(0,1)$ for a variable certificate parameter. Put

$$
c_\gamma=\sqrt\gamma,\quad
r_\gamma=\frac{1-\gamma}{2},\quad
s_\gamma=\frac{1+\gamma}{2},\quad
a_\gamma=-\frac12\log\gamma,\quad
d_\gamma(t)=\sqrt{\gamma+t^2}.
$$

Let

$$
P_\gamma=
\frac{\gamma}{1+\gamma}\delta_{-1}
+\frac{\gamma\,\mathbf1_{(-r_\gamma,r_\gamma)}(z)}
       {2(\gamma+z^2)^{3/2}}\,dz
+\frac{\gamma}{1+\gamma}\delta_1. \tag{F4}
$$

Write $f_\gamma$ for its continuous density, including its zero extension outside the central interval.

**Lemma F3 (variable source and complete Bayes equality).** The measure $P_\gamma$ is a probability law of mean zero, with second moment $\gamma(1+a_\gamma)$. Its least two-center Bayes risk is

$$
\mathfrak b(P_\gamma)=D_\gamma
=\gamma a_\gamma=-\frac{\gamma}{2}\log\gamma. \tag{F5}
$$

An ordered pair with nearest-center encoding has this Bayes risk if and only if it is

$$
(t-d_\gamma(t),t+d_\gamma(t))
\quad\text{for some }t\in[-r_\gamma,r_\gamma]. \tag{F6}
$$


**Proof.** The identities
$d_\gamma(\pm r_\gamma)=s_\gamma$ and
$\operatorname{arsinh}(r_\gamma/c_\gamma)=a_\gamma$
follow from
$r_\gamma/c_\gamma=\sinh a_\gamma$.
The antiderivatives

$$
\int\frac{\gamma\,dz}{2d_\gamma(z)^3}
 =\frac{z}{2d_\gamma(z)},\qquad
\int\frac{\gamma z\,dz}{2d_\gamma(z)^3}
 =-\frac{\gamma}{2d_\gamma(z)},
$$


$$
\int\frac{\gamma z^2\,dz}{2d_\gamma(z)^3}
 =\frac{\gamma}{2}
   \left(\operatorname{arsinh}(z/c_\gamma)
                  -\frac{z}{d_\gamma(z)}\right) \tag{F7}
$$

show that the continuous mass is $r_\gamma/s_\gamma$. Adding the atoms gives total mass one. Symmetry gives mean zero, and

$$
\mathbb E_{P_\gamma}Z^2
=\frac{2\gamma}{1+\gamma}
+\gamma\left(a_\gamma-\frac{r_\gamma}{s_\gamma}\right)
=\gamma(1+a_\gamma).
$$


For an interior threshold $t\in[-r_\gamma,r_\gamma]$, its left mass and first moment are

$$
F_\gamma(t)=\frac12+\frac{t}{2d_\gamma(t)},\qquad
M_\gamma(t)=-\frac{\gamma}{2d_\gamma(t)}.
$$

Thus $M_\gamma(t)^2/[F_\gamma(t)(1-F_\gamma(t))]=\gamma$.
For a threshold in $(-1,-r_\gamma)$, the same ratio is obtained from
$F_\gamma=\gamma/(1+\gamma)$ and
$M_\gamma=-\gamma/(1+\gamma)$; reflection treats the other gap.
For every nontrivial threshold, Lemma 5 therefore gives minimum fixed-partition loss
$\gamma(1+a_\gamma)-\gamma=D_\gamma$.
The two interior conditional centroids are $t-d_\gamma(t)$ and $t+d_\gamma(t)$ and have midpoint $t$. In a gap the centroids are $(-1,\gamma)$ or $(-\gamma,1)$, with midpoints $-r_\gamma$ or $r_\gamma$. Equality for an actual nearest-center pair therefore forces (F6), and each such pair attains equality. Constant pairs have risk at least $\gamma(1+a_\gamma)>D_\gamma$. A distinct pair clipped to $[-1,1]$ cannot have midpoint $\pm1$. This covers all ordered pairs and all boundary cases. $\square$

## 10.2. Global minimization of the gap term

For an ordered list $T$ of $M$ nodes, define

$$
G_\gamma(T)=\int\phi_T(z)f_\gamma(z)\,dz.
$$

The atoms of $P_\gamma$ lie at the two fixed external endpoints, where $\phi_T$ vanishes. Consequently $I_M(P_\gamma)=\inf_T G_\gamma(T)$.

**Lemma F4 (projection and exact hyperbolic gap integrals).** Project every node of $T$ onto $[-r_\gamma,r_\gamma]$, preserving its order and retaining repetitions, and leave the external endpoints $-1,1$ fixed. If $T'$ is the resulting list, then

$$
G_\gamma(T)\ge G_\gamma(T'). \tag{F8}
$$

Index the projected nodes by $i=0,\ldots,n$, where $n=M-1$, and write
$t_i=c_\gamma\sinh u_i$ with
$-a_\gamma\le u_0\le\cdots\le u_n\le a_\gamma$.
Then

$$
D_\gamma+G_\gamma(T')
=\frac{c_\gamma}{2}(e^{u_0}+e^{-u_n})
 +\frac{\gamma}{2}\sum_{i=1}^n\sinh(u_i-u_{i-1})-\gamma. \tag{F9}
$$


**Proof.** Fix a point $z$ of the central interval away from the finite node set. Projection of a node outside the central interval preserves its side relative to $z$ and moves it toward $z$. Nodes within the interval do not change. The new nodes bracketing $z$ are therefore at least as close to $z$ as the old bracketing nodes; an external endpoint remains fixed when there is no interior node on that side. Both nonnegative factors in $\phi_T(z)$ can only decrease. Integrating gives (F8). The finite node set has zero continuous-density measure; alternatively continuity handles it directly. This argument permits every original node to lie outside the central interval and permits repeated projected nodes.

For two central endpoints $a=c_\gamma\sinh u$ and $b=c_\gamma\sinh v$,
direct integration using (F7) gives

$$
\int_a^b f_\gamma(z)(z-a)(b-z)\,dz
=\frac{\gamma}{2}\{\sinh(v-u)-(v-u)\}. \tag{F10}
$$

One way to check the identity is to integrate
$-z^2+(a+b)z-ab$ term by term. The endpoint algebra reduces its nonlogarithmic part to
$(b\,d_\gamma(a)-a\,d_\gamma(b))/2
=(\gamma/2)\sinh(v-u)$.
The formula includes $a=b$, when both sides are zero.

For the left exterior gap from $-1$ to $t_0$, only its portion from $-r_\gamma$ to $t_0$ meets the continuous support. The same antiderivatives give

$$
G_L=\frac12\{c_\gamma e^{u_0}
                   -\gamma(1+a_\gamma+u_0)\}.
$$

Reflection gives the right exterior contribution

$$
G_R=\frac12\{c_\gamma e^{-u_n}
                   -\gamma(1+a_\gamma-u_n)\}. \tag{F11}
$$

These formulas remain valid when $t_0=-r_\gamma$ or $t_n=r_\gamma$.
Adding (F10) over the central gaps and then (F11), the terms linear in
$u_n-u_0$ cancel. Finally add $D_\gamma=\gamma a_\gamma$ to obtain (F9). $\square$

**Lemma F5 (the global partition inequality and its equality conditions).** Suppose $M\ge2$, put $n=M-1$, and let $L=u_n-u_0\in[0,2a_\gamma]$. Then

$$
D_\gamma+G_\gamma(T')
\ge F_\gamma(L):=
c_\gamma e^{-L/2}
 +\frac{\gamma n}{2}\sinh(L/n)-\gamma. \tag{F12}
$$

When $L>0$, equality requires and is implied by

$$
u_0=-u_n,\qquad
u_i-u_{i-1}=L/n\quad(1\le i\le n). \tag{F13}
$$


**Proof.** The product of $e^{u_0}$ and $e^{-u_n}$ is $e^{-L}$, so AM--GM bounds their sum from below by $2e^{-L/2}$, with equality precisely when $u_0=-u_n$. The $n$ nonnegative gaps sum to $L$. Jensen's inequality for the strictly convex function $\sinh$ on $[0,\infty)$ gives their summed hyperbolic sines at least $n\sinh(L/n)$; equality requires equal gaps. The strict convexity includes a comparison involving zero, since the derivative $\cosh$ is strictly increasing on $[0,\infty)$. Substitution in (F9) proves the claim. $\square$

## 10.3. An explicit parameter matching the bound

For every integer $M\ge1$ set

$$
n=M-1,\quad
y_M=\frac{2+\sqrt{n^2+3}}{n+1},\quad
q_M=y_M^{-1},\quad \delta_M=\log y_M. \tag{F14}
$$


**Lemma F6 (parameter identities and feasibility).** The number $\delta_M$ is positive and is the unique positive solution of

$$
\cosh\delta_M+n\sinh\delta_M=2. \tag{F15}
$$

For $M\ge2$, define

$$
\gamma_M=\frac{e^{-n\delta_M}}{\cosh^2\delta_M},
\qquad c_M=\sqrt{\gamma_M}.
\tag{F16}
$$

Then $0\lt \gamma_M\lt 1$ and

$$
2a_{\gamma_M}=n\delta_M+2\log\cosh\delta_M>n\delta_M.
\tag{F17}
$$

The nodes $t_i=c_M\sinh((i-n/2)\delta_M)$, $0\le i\le n$, are distinct and strictly inside $(-r_{\gamma_M},r_{\gamma_M})$, and their canonical decoder values lie strictly inside $[-1,1]$.

**Proof.** We have $\sqrt{n^2+3}>n-1$, hence $y_M>1$. Multiplying (F15) by $2e^{\delta_M}$ converts it to
$(n+1)y_M^2-4y_M+1-n=0$, which follows from (F14). The left side of (F15), considered as a function of $\delta\ge0$, is strictly increasing above its initial value one, and tends to infinity, proving uniqueness. Equations (F16)--(F17) are immediate. The extreme center magnitude is

$$
c_M e^{n\delta_M/2}=\frac1{\cosh\delta_M}\lt 1.
$$

For $|t|\ge0$, the inequality
$|t|+\sqrt{\gamma_M+t^2}\lt 1$ is equivalent, by squaring its positive sides, to $|t|\lt (1-\gamma_M)/2$. It applies to all displayed nodes. Distinctness follows from $\delta_M>0$ and strict monotonicity of $\sinh$. $\square$

For $M=1$, the optimal certificate parameter will be $\gamma_1=1/4$; this agrees with (F16), since $n=0$ and (F15) gives $\cosh\delta_1=2$. The one-state construction is handled separately below.

**Lemma F7 (matching all-protocol lower bound).** Every protocol with at most $M$ public states has centered worst risk at least

$$
W_M^*=\frac{e^{-(M-1)\delta_M}}{2\cosh\delta_M}
=\frac{q_M^M}{1+q_M^2}. \tag{F18}
$$


**Proof.** First let $M\ge2$ and choose $\gamma=\gamma_M$. By Lemmas F1 and F3--F5, it is enough to minimize $F_\gamma$ on $[0,2a_\gamma]$. Its derivatives are

$$
F_\gamma'(L)
=-\frac{c_\gamma}{2}e^{-L/2}
+\frac{\gamma}{2}\cosh(L/n),\qquad
F_\gamma''(L)
=\frac{c_\gamma}{4}e^{-L/2}
+\frac{\gamma}{2n}\sinh(L/n)>0.
$$

Equation (F16) makes $F_\gamma'(n\delta_M)=0$, and (F17) places this point in the interval's interior. It is the unique global minimizer. At this point,

$$
F_\gamma(n\delta_M)
=\gamma\{\cosh\delta_M+(n/2)\sinh\delta_M-1\}
=\frac{\gamma\cosh\delta_M}{2}
=\frac{e^{-n\delta_M}}{2\cosh\delta_M},
$$

where the middle equality is (F15). Thus the lower bound holds without any assumption on the original threshold locations, weights or symmetry.

For $M=1$, choose $\gamma=1/4$. Formula (F9) has no sum and becomes
$c_\gamma\cosh u_0-\gamma\ge c_\gamma-\gamma=1/4$.
This agrees with (F18), because $\cosh\delta_1=2$.
Lastly,
$e^{-n\delta}/(2\cosh\delta)=q^{n+1}/(1+q^2)$, proving the second form. $\square$

## 10.4. Attainment at every finite budget

**Theorem F8 (exact finite public-state minimax values).** For every integer $M\ge1$,

$$
\boxed{V_M=\frac{q_M^M}{4(1+q_M^2)}
       =\frac{e^{-(M-1)\delta_M}}{8\cosh\delta_M}.} \tag{F19}
$$

For $M=1$, the unique reduced optimum has centered pair $(-1/2,1/2)$.
For $M\ge2$, the following protocol attains (F19). With $n=M-1$ and
$c_M$ from (F16), take

$$
u_i=(i-n/2)\delta_M,\quad
t_i=c_M\sinh u_i,\quad h_i=c_M\cosh u_i,\qquad 0\le i\le n,
$$


$$
p_0=p_n=\frac{e^{\delta_M}}4,\qquad
p_i=\frac{\sinh\delta_M}{2}\quad(1\le i\le n-1), \tag{F20}
$$

and use the centered decoder values

$$
a_i=t_i-h_i=-\frac{q_M^i}{\cosh\delta_M},\qquad
b_i=t_i+h_i=\frac{q_M^{n-i}}{\cosh\delta_M}. \tag{F21}
$$

There is no inner-state formula to apply when $M=2$. In original coordinates the decoder values are $(1+a_i)/2$ and $(1+b_i)/2$.

**Proof.** All probabilities in (F20) are positive, and

$$
\sum_{i=0}^n p_i
=\frac{e^{\delta_M}+(n-1)\sinh\delta_M}{2}
=\frac{\cosh\delta_M+n\sinh\delta_M}{2}=1.
$$

Lemma F6 proves decoder feasibility. The construction is symmetric under $i\mapsto n-i$.

Append $t_{-1}=-1$ and $t_{n+1}=1$. For every $i=0,\ldots,n$,

$$
4p_i h_i=t_{i+1}-t_{i-1}. \tag{F22}
$$

For an interior node this is the hyperbolic addition formula.
At $i=0$, set $H=n\delta_M/2$ and use
$c_M\cosh\delta_M=e^{-H}$ to compute

$$
\frac{1+t_1}{h_0}
=\frac{1/c_M+\sinh(-H+\delta_M)}{\cosh H}
=\cosh\delta_M+\sinh\delta_M=e^{\delta_M}.
$$

The expression for $t_1$ here also applies when $n=1$, where $t_1=t_n$.
Reflection proves the endpoint identity at $i=n$.

Let $\ell_i=t_i-t_{i-1}$ for $i=0,\ldots,n+1$. Symmetry gives
$\sum p_i t_i=0$. Summing (F22) telescopes to

$$
\sum p_i h_i=(1+t_n)/2.
$$

At $z=-1$, the risk derivative is therefore
$-2+2\sum p_i h_i=-(1-t_n)=-\ell_0$.
A quadratic of curvature $2$ over the first gap has equal endpoint values exactly when its initial derivative is minus the gap length. Thus the first two nodes have equal risk. At node $t_i$, the derivative jump from (F22) is
$-(\ell_i+\ell_{i+1})$.
If the preceding gap has equal endpoint risk, the left derivative at $t_i$ is $\ell_i$ and the right derivative becomes $-\ell_{i+1}$. Induction proves equal risk at every threshold and at both external endpoints. On each gap the risk is that common value minus $(z-a)(b-z)$, so the common value is its all-input maximum, call it $W$.

Every pair in the construction is a Bayes-equality pair for $P_{\gamma_M}$. Thus its Bayes risk is $D_{\gamma_M}$. Since the endpoint deficits vanish and every gap deficit equals its parabola exactly,

$$
W=D_{\gamma_M}+G_{\gamma_M}(T).
$$

The symmetry and equal hyperbolic spacing make Lemmas F4 and F5 tight at $L=n\delta_M$. The calculation in Lemma F7 yields $W=W_M^*$. Dividing by four proves (F19).

For $M=1$, the nearest-center pair $(-1/2,1/2)$ has maximum squared loss $1/4$ on $[-1,1]$, attained at $-1,0,1$. It matches the lower bound. The endpoint probability assignment (F20) is not used in this degeneracy. $\square$

The following values illustrate the complete finite-budget formula. They are evaluations of (F19), not numerical optimization results.

| Public states $M$ | Worst risk in the original interval $[0,1]$ |
|---:|---:|
| 1 | $1/16=0.0625$ |
| 2 | $1/20=0.05$ |
| 3 | $0.04750809929537919\ldots$ |
| 4 | $0.04674578112205663\ldots$ |

Every finite value belongs to the quadratic field generated by
$\sqrt{(M-1)^2+3}$, because (F19) uses only integer powers and rational operations on $q_M$. This means algebraic degree at most two, and does not exclude rational values at some budgets.

## 10.5. Uniqueness and the precise resource distinction

**Theorem F9 (unique finite reduced law).** For every $M\ge1$, the minimizing law of ordered decoder pairs with nearest-center encoding and at most $M$ states is unique and is the law in Theorem F8. For $M\ge2$ it has exactly $M$ distinct positive-weight pairs. Every original optimal protocol reduces, by Lemma 4, to this law.

**Proof.** Suppose a reduced mixture attains (F18). Pad its list of nonconstant distinct thresholds by repetitions to length $M$; if it has none, use repeated zero nodes. Every step of the lower-bound chain at the chosen $\gamma_M$ must be an equality.

For $M\ge2$, strict convexity of $F_{\gamma_M}$ forces
$L=n\delta_M>0$. Equality in AM--GM and Jensen forces exactly the symmetric, equally spaced $u_i$ in (F20). These projected nodes are distinct and strictly central by Lemma F6. A node originally outside the central support would project to a support boundary, and a repeated or padded node would remain repeated. Neither is possible. Hence the original mixture has precisely those $M$ distinct nonconstant thresholds.

The Bayes-risk part of the chain is tight, so every positive-weight pair must be canonical as in (F6), with halfwidth $h_i=d_{\gamma_M}(t_i)$. On every gap, the difference between $W-R(z)$ and its gap parabola is affine and nonnegative. Each gap contains a nonempty open portion of the continuous support, because all thresholds are strictly central. Its integral against the strictly positive density is zero only if the affine difference vanishes identically. Therefore the risk is equal to $W$ at every node, including the two external endpoints. The resulting derivative jump at each threshold must be exactly (F22). Dividing by $4h_i$ gives precisely (F20), proving uniqueness.

For $M=1$, equality in $\cosh u_0\ge1$ forces threshold zero; Bayes equality at $\gamma=1/4$ forces halfwidth $1/2$. Finally an original optimal protocol cannot reduce to a strictly better worst risk, since (F19) is already the infimum. Its reduction is therefore optimal and has the unique reduced law. This last assertion does not identify all unreduced encoders; the phenomenon in Proposition 12 remains possible. $\square$

**Proposition F10 (strict monotonicity and the unlimited-state limit).** The sequence $V_M$ is strictly decreasing, and

$$
\lim_{M\to\infty}V_M=\frac1{8e}.
$$


**Proof.** Extend $n=M-1$ to real $n\ge0$ and let $\delta(n)>0$ be the unique solution of
$\cosh\delta+n\sinh\delta=2$. It is continuously differentiable, with

$$
\delta'(n)=-\frac{\sinh\delta}{\sinh\delta+n\cosh\delta}.
$$

For $W(n)=e^{-n\delta(n)}/[2\cosh\delta(n)]$,

$$
\frac{d}{dn}\log W(n)=-\delta+\tanh\delta\lt 0,
$$

because $\delta-\tanh\delta$ vanishes at zero and has strictly positive derivative for $\delta>0$. Thus (F19) decreases strictly with the integer budget. Moreover $n\sinh\delta\le2$ implies $\delta\to0$, and (F15) then gives $n\sinh\delta\to1$, hence $n\delta\to1$. Taking the limit in (F19) proves the claim. $\square$

**Proposition F11 (sharp finite-state expansion).** With $n=M-1\to\infty$,

$$
\delta_M=n^{-1}-\frac23n^{-3}+\frac{19}{20}n^{-5}+O(n^{-7}),
$$


$$
V_M=\frac1{8e}
 +\frac1{48e\,n^2}
 -\frac{67}{2880e\,n^4}
 +O(n^{-6}). \tag{F23}
$$

In particular $\lim_{M\to\infty}M^2(V_M-1/(8e))=1/(48e)$.

**Proof.** Put $z=1/n$ and consider the positive trial value
$\widetilde\delta=z+\alpha z^3+\beta z^5$ for sufficiently small $z>0$.
Taylor's theorem on a fixed neighborhood of zero gives

$$
\cosh\widetilde\delta+\sinh\widetilde\delta/z-2
=z^2(\alpha+2/3)
 +z^4(3\alpha/2+\beta+1/20)+O(z^6).
$$

Choose $\alpha=-2/3$ and $\beta=19/20$, making this residual $O(z^6)$.
On the nonnegative axis, the derivative of
$\delta\mapsto\cosh\delta+n\sinh\delta-2$ is
$\sinh\delta+n\cosh\delta\ge n=1/z$.
The mean value theorem between its true positive root and
$\widetilde\delta$ therefore gives
$|\delta_M-\widetilde\delta|=O(z^7)$, proving the first expansion
without an analytic inversion assumption.
It follows that

$$
-n\delta-\log\cosh\delta
=-1+\frac1{6n^2}-\frac1{5n^4}+O(n^{-6}).
$$

Exponentiating gives the factor
$1+1/(6n^2)-67/(360n^4)+O(n^{-6})$ multiplying $1/(8e)$ in (F19). Since $M/n\to1$, the asserted limit follows. $\square$

For comparison with fair strings, let $U_N$ denote the minimax risk when the public seed is exactly uniform on $N$ strings, with repeated actions permitted. In particular $U_{2^R}=V_R^{\mathrm{fair}}$.

**Proposition F12 (strict finite equiprobability penalty).** We have

$$
U_1=V_1,\qquad U_2=V_2,\qquad U_N>V_N\quad(N\ge3). \tag{F24}
$$


**Proof.** By Lemma 4, the uniform-seed problem is an optimization over $N$ ordered clipped pairs in a finite product of compact triangles. Its risk is jointly continuous in these pairs and the input; maximizing over the compact input interval leaves a continuous objective. Thus a uniform-seed minimizer exists. If $U_N=V_N$, Theorem F9 forces its induced reduced law to be the unique $N$-state law. That law has exactly $N$ distinct pairs, so none of the $N$ strings can repeat an action; all its weights would be $1/N$. For $N\ge3$ this contradicts

$$
\frac{e^{\delta_N}}4-\frac{\sinh\delta_N}{2}
=\frac{e^{-\delta_N}}4>0.
$$

At $N=1$ and $N=2$ the constructions in Theorem F8 are uniform and prove equality. $\square$

**Proposition F13 (irrational weights and their scope).** For every $M\ge3$, the endpoint weights in (F20) are irrational. No finite uniform-bit seed can realize the exact optimal $M$-state reduced law while using at most $M$ distinct reduced pairs.

**Proof.** For $n=M-1\ge2$,
$n^2\lt n^2+3\lt (n+1)^2$. Thus $\sqrt{n^2+3}$ is irrational, and so is $e^{\delta_M}/4=(2+\sqrt{n^2+3})/[4(n+1)]$. A finite uniform seed assigns rational probabilities to every deterministic reduced action after grouping its strings. By Theorem F9 an exact optimum using at most $M$ reduced pairs must have the displayed irrational weights, which is impossible. This does not prevent a larger-support fair-seed protocol from attaining the same numerical risk or a smaller risk; the support restriction is part of the statement. $\square$

The exact finite uniform-seed values for $N\ge3$ are not determined by (F24). The next section instead determines their sharp large-budget constant for $N=2^R$.

# 11. Sharp fair-bit asymptotics and threshold-spacing rigidity

This section returns to the fixed unlimited-state quantities
$C=e^{-1}$, $r=(1-C)/2$, $s=(1+C)/2$, $d(t)=\sqrt{C+t^2}$,
$D=C/2$, and to the source $P_*$ and threshold law $Q_*$ from
Theorem 2. Here the varying certificate parameter of Section 10 is no longer in use.
Write

$$
u(t)=\operatorname{arsinh}(t/\sqrt C),\qquad
f(t)=\frac{C}{2d(t)^3},\quad -r\le t\le r.
$$

Thus $u(r)-u(-r)=1$.

## 11.1. Exact deficit and centroid accounting

**Lemma S1 (gap and centroid identities).** For any finite reduced mixture,
with centered risk

$$
L(z)=\sum_i p_i(|z-t_i|-h_i)^2,\qquad W=\max L,
$$

we have $W-D\ge\int(W-L)\,dP_*$.
If all positive-weight nonconstant thresholds lie in $[-r,r]$ and all pairs have the form $t_i\pm h_i$ with $h_i>0$ and feasible centers, then the stronger identity holds:

$$
W-D=\int(W-L)\,dP_*
       +\sum_i p_i(h_i-d(t_i))^2. \tag{S1}
$$

On any closed interval $[a,b]$ without a nonconstant threshold in its interior,
$W-L(z)\ge(z-a)(b-z)$.

**Proof.** Proposition 7 gives the first inequality by integration.
For the identity, fix a threshold in $[-r,r]$. Its two conditional centroids under $P_*$ are $t-d(t)$ and $t+d(t)$. Completing squares on the two cells as in Lemma 5 gives excess Bayes loss

$$
F_*(t)(h-d(t))^2+(1-F_*(t))(h-d(t))^2=(h-d(t))^2.
$$

The source has no atom at any such threshold, including $\pm r$.
Average over the seed and add the integrated deficit to obtain (S1).
The final assertion is Lemma 17 and also follows directly from curvature $2$ between thresholds. $\square$

**Lemma S2 (exact log-gap bound and its uniform local form).** Partition a fixed nondegenerate interval $J=[a,b]\subset[-r,r]$ at distinct nonconstant thresholds into $k$ intervals $[a_j,b_j]$. Put

$$
H_j=\int_{a_j}^{b_j}\frac{dt}{d(t)}
=u(b_j)-u(a_j),\qquad
H=\sum_{j=1}^kH_j=u(b)-u(a)>0.
$$

Then

$$
W-D\ge
\frac C2\sum_{j=1}^k(\sinh H_j-H_j)
\ge\frac C{12}\sum_{j=1}^kH_j^3
\ge\frac C{12}\frac{H^3}{k^2}. \tag{S2}
$$

If $W-D=O(B^{-2})$ along a sequence with $B\to\infty$, the maximal ordinary gap length is $O(B^{-2/3})$, and uniformly over its positive gaps,

$$
\int_{a_j}^{b_j} f(z)(z-a_j)(b_j-z)\,dz
=(1+o(1))\,\frac C{12}H_j^3. \tag{S3}
$$


**Proof.** Restrict the nonnegative deficit integral in Lemma S1 to $J$
and use its gap inequality. Formula (F10), now with $\gamma=C$, computes each integral exactly. The elementary inequality
$\sinh h-h\ge h^3/6$ for $h\ge0$ follows by three integrations from $\cosh h\ge1$, or from the nonnegative Taylor series. Jensen's inequality for the cube gives the final bound in (S2).

For the mesh statement, $f$ has a positive minimum on $[-r,r]$. Therefore

$$
W-D\ge\frac{\min f}{6}\sum_j(b_j-a_j)^3.
$$

Each ordinary gap is thus $O(B^{-2/3})$. Since $1/d$ is bounded on the fixed compact interval, $\max H_j\to0$. Taylor's theorem applied to $\sinh h-h=h^3/6+O(h^5)$, with a uniform remainder on the shrinking range of gaps, gives (S3). These local estimates are retained for comparing explicit constructions; the lower bound (S2) itself needs no small-mesh approximation. $\square$

For example, taking $J=[-r,r]$ and $k\le M+1$ in the first inequality of
(S2) and applying Jensen directly to $\sinh$ gives the finite lower bound

$$
W-D\ge\frac C2\left\{(M+1)
             \sinh\frac1{M+1}-1\right\}. \tag{S4}
$$

To justify replacing $k$ by $M+1$, the function
$x\mapsto x\sinh(1/x)$ decreases for $x>0$:
its derivative is $\sinh y-y\cosh y\lt 0$ with $y=1/x$.
This bound is not as sharp as the exact formula of Section 10.

## 11.2. Converse for equiprobable strings

**Theorem S3 (all-protocol fair-bit lower constant).** For $N=2^R$,

$$
\liminf_{R\to\infty}
N^2\left(4V_R^{\mathrm{fair}}-D\right)\ge\frac C3. \tag{S5}
$$


**Proof.** Choose original protocols within $o(N^{-2})$ of their infima and apply Lemma 4 without changing the uniform public seed. Denote their reduced worst risks by $W_N$. Proposition 24 gives the needed upper rate, so
$0\le W_N-D=O(N^{-2})$.

Each reduced protocol induces a probability law on the compact triangle of ordered clipped decoder pairs. Every subsequence has a weakly convergent further subsequence. The loss at each fixed input is a bounded continuous function of the pair. Consequently every weak limit has risk at each input at most $D$. Proposition 7 supplies the reverse lower bound for its worst risk, and Theorem 11 says its pair law must be the unique unlimited-state optimum. Therefore the full sequence of pair laws converges to that law: otherwise a subsequence outside a neighborhood would have a further subsequence with the same forced limit.

Push forward under the continuous midpoint map $(a,b)\mapsto(a+b)/2$.
The midpoint laws $Q_N$, including those of any constant pairs, converge weakly to $Q_*$. Fix $0\lt \varepsilon\lt r$ and let
$J=[-r+\varepsilon,r-\varepsilon]$ and
$H=\int_Jdt/d(t)$. The boundary points of $J$ are not atoms of $Q_*$,
so

$$
Q_N(J)\longrightarrow Q_*(J)=H/2.
$$

If $k_N$ is the number of gaps in $J$ made by distinct nonconstant thresholds, then

$$
k_N\le1+NQ_N(J).
$$

Indeed each distinct useful threshold in the interior of $J$ needs at least one of the $N$ equiprobable strings whose midpoint belongs to $J$.
Repeated states and constant pairs can only reduce the useful count.
Apply (S2) to obtain

$$
N^2(W_N-D)
\ge\frac C{12}H^3\,\frac{N^2}{k_N^2}.
$$

Taking the lower limit and using the upper bound on $k_N/N$ gives
$CH^3/[12(H/2)^2]=CH/3$.
Finally let $\varepsilon\downarrow0$, so $H\uparrow1$, and remove the
$o(N^{-2})$ approximation to the infimum.

The endpoint atoms of $Q_*$ cannot be counted as distinct interior thresholds. This is exactly why equiprobable strings incur a different coefficient from arbitrary-probability states. The proof imposes no restrictions on original encoders beyond the model in Section 1.1. $\square$

## 11.3. A feasible equal-ripple fair-bit construction

**Theorem S4 (matching fair-bit upper construction).** There exist explicit protocols using exactly $R$ fair shared bits, for all sufficiently large $R$, whose centered worst risks $W_R$ satisfy

$$
\lim_{R\to\infty}4^R(W_R-D)=\frac C3. \tag{S6}
$$

The probabilities remain exactly those of fair seed strings.

**Proof.** Let $N=2^R$, $n=N/2$, $\delta=1/n$; for $R\ge2$, $n$ is even.
Take the $n$ inner thresholds

$$
u_j=-\frac12+(j-\tfrac12)\delta,\qquad
t_j=\sqrt C\sinh u_j,\qquad j=1,\ldots,n,
$$

each of probability $1/N$, and two additional threshold actions at
$\pm r$, each of probability $1/4$.
Use one string for each inner action and $N/4$ strings for each endpoint action, so exactly $N$ strings realize the stated probabilities.

Put $\beta=\sinh\delta/\delta$. Initially use inner halfwidths
$h_j=\beta d(t_j)$ and endpoint halfwidths $s$.
For sufficiently large $n$ all centers are feasible. The unscaled inner pairs have margin

$$
1-|t_j|-d(t_j)=1-\sqrt C e^{|u_j|}
\ge1-e^{-\delta/2},
$$

which is of order $\delta$, while the increase of halfwidth is
$(\beta-1)d(t_j)=O(\delta^2)$ uniformly.
The initial endpoint pairs are feasible by $r+s=1$.

For identities only, extend the formula for $t_j$ to $j=0,n+1$; these two hypothetical points are not public actions. At every actual inner threshold,

$$
4(1/N)h_j
=2\delta\beta d(t_j)
=t_{j+1}-t_{j-1}. \tag{S7}
$$

The risk is symmetric. On the central interval between $t_{n/2}$
and $t_{n/2+1}$ it is an even quadratic, so the endpoints have equal risk.
The derivative jumps in (S7) propagate equal heights outward, proving
that all $n$ inner thresholds have a common risk $H$ and all gaps between them have the exact parabolic deficit from $H$.

Let $E$ be the initial risk at $z=1$.
We first show $H>E$ and $H-E=O(\delta^2)$ for all sufficiently large $n$.
Compare the initial scheme with the log-midpoint scheme of Section 7, before scaling its inner halfwidths. At the central threshold $z=t_{n/2}$, Lemma 20 gives risk
$A_\delta t_{n/2}^2+B_\delta>D$:
$A_\delta\ge0$, and

$$
B_\delta-D=\frac C2\left[
  \delta\coth\delta-1+C(1-\delta\operatorname{csch}\delta)
\right]>0.
$$

Here $\delta\coth\delta>1$ and $\delta/\sinh\delta\lt 1$ follow from
$\sinh\delta\lt \delta\cosh\delta$ and $\delta\lt \sinh\delta$.
At $z=1$, Lemma 21 puts the old risk at most $D$.

At the central threshold, for large $n$,
$|z-t_j|\le r+|z|\lt \sqrt C\le d(t_j)$.
Increasing an inner halfwidth therefore increases its squared loss there.
At $z=1$, it moves every upper center toward $1$ while keeping it at most $1$, and therefore decreases its squared loss.
Thus the modified inner height exceeds its endpoint risk strictly.
The old central risk is $D+O(\delta^2)$ by Lemma 20 or the midpoint bound.
The old endpoint risk is also $D+O(\delta^2)$: at $z=1$ the loss on the logarithmic interval is smooth with bounded second derivative, so composite midpoint quadrature has error $O(\delta^2)$.
Changing the halfwidths by $O(\delta^2)$ changes bounded squared losses uniformly by that order. Therefore $H-E=O(\delta^2)$.

It remains to adjust the two endpoint halfwidths without changing any seed probability. For a common endpoint halfwidth $h_e$, the two endpoint actions contribute

$$
\frac12\{z^2+(h_e-r)^2\}\quad (|z|\le r)
$$

to the risk. Hence changing $h_e$ shifts every inner peak by the same amount and does not alter the inner derivative jumps.
For any inner threshold $t_j$, the endpoint-action contribution to the difference between the risk at $1$ and at $t_j$ is

$$
\frac12\{(1-h_e)^2+r^2-t_j^2-(h_e-r)^2\}
=\frac{1-t_j^2}{2}-s h_e.
$$

Define

$$
\eta=(H-E)/s,\qquad h_e=s-\eta. \tag{S8}
$$

Then $\eta>0$ and $\eta=O(\delta^2)$.
Thus $h_e>0$ and $r+h_e\le1$ eventually, so these adjusted pairs remain feasible.
The new risk at $\pm1$ equals the common new inner height, call it $W_R$.

We verify this is the global maximum. On the inner gaps, the risk is exactly
$W_R$ minus the corresponding gap parabola.
On $[t_n,r]$, its derivative immediately to the right of $t_n$ is
$-(t_{n+1}-t_n)$ by (S7) and the preceding equal-peak interval.
Therefore

$$
L(r)=W_R+(r-t_n)(r-t_{n+1})\lt W_R,
$$

since $t_n\lt r\lt t_{n+1}$. Reflection handles $-r$.
On the last intervals $[r,1]$ and $[-1,-r]$ the risk is convex quadratic; their endpoint values are at most $W_R$.
There are no other switching points, proving the assertion.

Finally apply (S1). Each inner and endpoint halfwidth differs from its
$P_*$-centroid halfwidth by $O(\delta^2)$, so the summed Bayes penalty is
$O(\delta^4)$.
The atoms of $P_*$ at $\pm1$ contribute zero deficit.
The $n-1$ full inner gaps have log length $\delta$ and exact parabolic deficit, so by (F10) their total integral is

$$
\frac C2(n-1)(\sinh\delta-\delta)
=\frac C{12}\delta^2+O(\delta^3).
$$

The two remaining half-gaps, from $\pm r$ to the outermost inner thresholds,
have ordinary lengths $O(\delta)$ and deficits $O(\delta^2)$ by the derivative calculation above. As $f$ is bounded, their total integral is $O(\delta^3)$.
Thus

$$
W_R-D=\frac C{12}\delta^2+O(\delta^3).
$$

Since $N=2n=2/\delta$, this gives (S6). $\square$

**Theorem S5 (the sharp resource constants).** The two public-randomness models satisfy

$$
\boxed{\lim_{M\to\infty}M^2\left(V_M-\frac1{8e}\right)=\frac1{48e},
\qquad
\lim_{R\to\infty}4^R\left(V_R^{\mathrm{fair}}-\frac1{8e}\right)=\frac1{12e}.}
\tag{S9}
$$

Consequently the ratio of the two excess risks for the same large number
$N=2^R$ of available states tends to four.

**Proof.** The first limit is Proposition F11. Theorems S3 and S4 give matching centered bounds for the second. Dividing their common constant $C/3$ by the coordinate factor four gives $C/12=1/(12e)$. The first constant is positive, so taking the ratio along $M=N=2^R$ gives four. $\square$

## 11.4. Necessary spacing of every asymptotically optimal arbitrary-weight scheme

**Theorem S6 (unweighted threshold-spacing rigidity).** Consider any sequence of reduced protocols using at most $M$ states with centered worst risks $W_M$ such that

$$
M^2(W_M-D)\longrightarrow C/12.
$$

Partition $[-r,r]$ at the distinct nonconstant interior thresholds into $k_M$ gaps, and let $H_{M,j}$ be their log lengths.
Then

$$
\frac{k_M}{M}\longrightarrow1,\qquad
\frac1{k_M}\sum_{j=1}^{k_M}
                  (k_M H_{M,j}-1)^2\longrightarrow0. \tag{S10}
$$

The empirical law of the distinct useful interior thresholds in the coordinate $u(t)$ converges weakly to the uniform law on $[-1/2,1/2]$.
This is an assertion about unweighted distinct thresholds, not the probability-weighted seed law.

**Proof.** In (S2), take $J=[-r,r]$, so $\sum H_{M,j}=1$ and $k_M\le M+1$.
Then

$$
M^2\sum_j H_{M,j}^3\le1+o(1),
\qquad
\sum_jH_{M,j}^3\ge1/k_M^2.
$$

It follows that $k_M/M\to1$ and $k_M^2\sum_jH_{M,j}^3\to1$.
Put $y_j=k_MH_{M,j}$. Their mean is one, and

$$
y^3-3y+2=(y-1)^2(y+2)\ge2(y-1)^2
\quad(y\ge0).
$$

Averaging proves the second limit in (S10).

For every initial segment of the gaps, Cauchy--Schwarz gives

$$
\left|\sum_{j=1}^{m}(H_{M,j}-1/k_M)\right|
\le
\left\{\frac1{k_M}\sum_{j=1}^{k_M}
                     (k_MH_{M,j}-1)^2\right\}^{1/2},
\qquad 0\le m\le k_M.
$$

Thus all cumulative partition points in the $u$ coordinate are uniformly close to the equally spaced $k_M$-grid on $[-1/2,1/2]$.
The average of a continuous function on this equally spaced grid converges
to its uniform integral, and uniform continuity transfers this convergence
to the actual points. Removing the two fixed outer endpoints changes such averages by a quantity tending to zero; the remaining points are exactly the distinct useful interior thresholds. This proves the stated weak convergence. $\square$

The probability-weighted pair and midpoint laws converge instead to the
unlimited-state optimal laws of Theorem 11, with midpoint atoms of mass
$1/4$ at each endpoint. The two limiting statements concern different
weightings and are consistent.

# 12. Reproduction, provenance of the results, and limits

The proofs use explicit identities, convexity, elementary measure arguments,
compactness of probability laws on a compact metric space, and Taylor estimates.
Numerical programs supplied with the research materials check normalization,
moments, source integrals, every possible risk maximizer of the finite
constructions, boundary feasibility, and asymptotic coefficients.
Such diagnostics can reveal formula or transcription errors; they do not
replace the continuous-domain arguments or constitute proof-assistant certificates.

The results in Sections 2--8 provide the unlimited-state saddle point, both uniqueness statements, the impossibility of exact attainment by a countable public seed, the order bounds, and the explicit midpoint construction with its own exact risk. All remain valid. The exact formula in Theorem 22 and the coefficient in Proposition 25 describe that particular construction and are not its finite-budget minimax value. Section 10 solves the arbitrary-probability finite-budget problem separately. Section 11 gives the sharp fair-bit constant and the necessary threshold-spacing condition. Appendix A preserves a different explicit construction attaining the arbitrary-weight sharp asymptotic constant.

The following distinctions delimit the scientific statements.

* The input is one deterministic bounded scalar. It is not a sample mean,
  a vector, or an unknown distribution parameter inferred from repeated samples.
* Exactly one binary symbol is communicated. There is no timing, silence,
  auxiliary-message, or input-dependent public-seed channel.
* All jointly usable correlated randomness is included in the public resource.
  Conditional independence of private coins given that resource is essential.
* Reconstruction may be biased. Clipping and nearest-center reduction do not
  prove results for pointwise-unbiased compression.
* The exact finite-state values in Theorem F8 allow arbitrary state probabilities.
  The sharp fair-bit asymptotic in Theorem S5 uses exactly equiprobable bit strings.
  The exact finite uniform-seed values for $N\ge3$ remain open here.
* Uniqueness always refers to the law of ordered decoder pairs after the
  specified reduction. It does not exclude bit relabeling, redundant seed labels,
  or the unreduced encoder changes exhibited in Proposition 12.
* The certificate source $P_{\gamma_M}$ is a maximizer of the nonlinear dual
  in (F3). It is not the least-favorable source for the ordinary unlimited-state
  Bayes game; that unique source is $P_*$.
* The corollary about extreme two-center source distortion is an equivalent
  formulation of the unlimited-state saddle point, not a separate original
  problem solved by an unrelated method.
* Classical conditional-mean reduction, mixture representations, interpolation
  error, Jensen's inequality, and high-resolution cube-root spacing arguments
  are not claimed as new tools. The contribution is their exact finite-budget
  certificate and attainment for the stated minimax problem, together with
  the precisely delimited structure and resource results.
* This is a research draft without external peer review or Lean kernel
  verification. Literature comparisons are limited to retrieved material,
  and no exhaustive priority claim is made. The full-text limitation for
  reference [4] is recorded with that source.

# Appendix A. A separate arbitrary-weight equal-ripple construction

The exact minimizers of Section 10 are not the only way to attain the optimal
large-budget coefficient. The following construction retains the fixed
unlimited-state source parameter $C=e^{-1}$ and makes a small common
halfwidth adjustment. It is included to preserve the constructive method
and its exact identity.

**Proposition S7 (normalized trapezoidal construction).** For every $M\ge2$,
put $n=M-1$, $\delta=1/n$, and

$$
t_i=\sqrt C\sinh(-1/2+i\delta),\quad i=0,\ldots,n,
\qquad t_{-1}=-1,\quad t_{n+1}=1.
$$

Define

$$
b_i=\frac{t_{i+1}-t_{i-1}}{4d(t_i)},\qquad
A_n=\sum_{i=0}^n b_i,\qquad
p_i=b_i/A_n,\qquad h_i=A_n d(t_i). \tag{S11}
$$

These are feasible positive-weight reduced quantizers with exactly $M$
distinct thresholds. Their centered risk has equal values at every threshold
and at $\pm1$, with a parabolic deficit between consecutive nodes.
If $W_M^{\mathrm{trap}}$ denotes that common maximum, then

$$
W_M^{\mathrm{trap}}-D
=\frac{Cn}{2}(\sinh\delta-\delta)
 +(1-A_n)^2\sum_{i=0}^n p_i d(t_i)^2, \tag{S12}
$$


$$
1-A_n=O(\delta^2),\qquad
\lim_{M\to\infty}M^2(W_M^{\mathrm{trap}}-D)=C/12. \tag{S13}
$$

No equality with the exact finite-$M$ minimizer is asserted.

**Proof.** All $b_i$ are positive and the nodes are symmetric.
Split the numerator defining $b_i$ into its adjacent gaps. The two outer
contributions are each $s/(4s)=1/4$, so $A_n$ is $1/2$ plus the
composite trapezoidal sum for $g(t)=1/(2d(t))$ on $[-r,r]$.
Its integral is $1/2$. Moreover

$$
g''(t)=\frac{2t^2-C}{2d(t)^5}\lt 0\quad(|t|\le r).
$$

For example $e\lt 3$ gives $C>1/3$ and $r\lt 1/3$, hence
$2r^2\lt C$. The concave graph lies above each of its chords,
so the trapezoidal sum is at most its integral. Thus $0\lt A_n\le1$,
and $h_i\le d(t_i)$ makes every center feasible.

The second derivative of $g$ is bounded on the compact interval, and the
largest ordinary node gap is $O(\delta)$. On a cell of length $\ell$,
the difference between a twice differentiable function and its linear
interpolant is bounded in absolute value by
$(\sup|g''|)\ell^2/8$; this follows by comparison with the two quadratics
of second derivatives $\pm\sup|g''|$ and the same zero endpoint errors.
Integrating and summing over cells, then using
$\sum\ell^3\le(\max\ell)^2\sum\ell$, gives
$1-A_n=O(\delta^2)$.

The normalization cancels in the jump product:
$4p_i h_i=t_{i+1}-t_{i-1}$.
Also $\sum p_i t_i=0$ by symmetry and
$\sum p_i h_i=(1+r)/2$ by telescoping.
The left endpoint derivative is therefore $-s=-(t_0+1)$.
The same derivative propagation used in Theorem F8 proves equal risk
at every node and the exact gap parabolas between them.

All thresholds lie in $[-r,r]$, so Lemma S1 applies.
Its Bayes penalty is the second term on the right of (S12).
The endpoint atoms of $P_*$ have zero deficit.
Every central gap has log length exactly $\delta$, and the continuous
source has no mass in the exterior open gaps.
Summing (F10) gives the first term in (S12), proving the exact identity.
The penalty is $O(\delta^4)$, since $d$ is bounded and $\sum p_i=1$.
Finally $n(\sinh\delta-\delta)=\delta^2/6+O(\delta^4)$
and $M/n\to1$, which yields (S13). $\square$

# References

[1] R. Ben Basat, M. Mitzenmacher, and S. Vargaftik. *How to Send a Real Number Using a Single Bit (And Some Shared Randomness).* 48th International Colloquium on Automata, Languages, and Programming (ICALP 2021), LIPIcs 198, article 25, pp. 25:1--25:20. DOI: [10.4230/LIPIcs.ICALP.2021.25](https://doi.org/10.4230/LIPIcs.ICALP.2021.25). Full author version: [arXiv:2010.02331v4](https://arxiv.org/html/2010.02331v4). Relevant locations: Sections 4.1.2, 6.2.3--6.2.4, and 8.

[2] N. Saldi, T. Linder, and S. Yüksel. *Randomized Quantization and Source Coding With Constrained Output Distribution.* IEEE Transactions on Information Theory 61(1), 91--106, January 2015. DOI: [10.1109/TIT.2014.2373382](https://doi.org/10.1109/TIT.2014.2373382). Full author version: [arXiv:1309.2915v2](https://arxiv.org/html/1309.2915v2). Relevant locations: Sections II and IV, Theorems 5 and 6. Publication metadata cross-checked against the author's publication list.

[3] R. Ben Basat, Y. Ben-Itzhak, M. Mitzenmacher, and S. Vargaftik. *Better than Optimal: Improving Adaptive Stochastic Quantization Using Shared Randomness.* Proceedings of the ACM on Measurement and Analysis of Computing Systems 9(3), article 49, 1--44, December 2025. DOI: [10.1145/3771564](https://doi.org/10.1145/3771564). [Author manuscript](https://www.bbasat.com/wp-content/uploads/2025/08/Simba.pdf). Relevant locations: Sections 2--3. The journal issue date and the later SIGMETRICS presentation year describe different events.

[4] T. Jiang, M. Gao, and S. Cai. *Exact Minimax One-Bit Unbiased Compression: Heavy-Tail Necessity and Finite-Randomness Approximation.* [arXiv:2609.27860](https://arxiv.org/abs/2609.27860), 2026. Evidence available at the audit date: indexed arXiv abstract and [author code repository](https://github.com/jiangxioabai/onebit_unbiased_compression). Full text was not obtained; no unverified theorem from this source is used.

[5] N. Saldi, T. Linder, and S. Yüksel. *Output Constrained Lossy Source Coding With Limited Common Randomness.* IEEE Transactions on Information Theory 61(9), 4984--4998, September 2015. DOI: [10.1109/TIT.2015.2450721](https://doi.org/10.1109/TIT.2015.2450721). Full author version: [arXiv:1411.5767v2](https://arxiv.org/pdf/1411.5767v2). The source and output constraints, block-coding asymptotics, and communication/common-randomness rate region differ from the one-shot worst-input finite-cardinality model studied here.
