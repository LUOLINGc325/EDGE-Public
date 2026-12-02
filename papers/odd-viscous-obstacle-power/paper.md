# Sharp finite-budget power rebound in passive nonreciprocal systems

Exact loading frontiers, response mismatch, and local odd-viscous realization

29 November 2026

## Abstract

Nonreciprocal passive systems can require more input power after a second positive-semidefinite load, even when every load improves on the unloaded system. We determine the exact worst rebound under a finite terminal trace budget. For a real port mobility $M=S+K$ with $S\succeq mI>0$, $K^T=-K$, $\|K\|\le k$, unit forward response, and antiparallel adjoint response $b=-\lambda a$, the optimum in every dimension at least two equals

$$
\lambda\max_{r+s=B,\ r\ge s\ge0}
\frac{k^2r^2s}{(1+mr)\{(1+mr)(1+ms)+k^2rs\}}.
$$

A two-port system and two orthogonal local friction directions attain this bound. The allocation is the unique root of an explicit cubic; the small-budget optimum is asymptotic to $4\lambda k^2B^3/27$, while the full formula resolves large-budget and strong-nonreciprocity limits. The proof eliminates every admissible preload exactly and uses the largest two eigenvalues of a positive matrix to retain the trace constraint.

For general forward and adjoint responses, we characterize the entire force set below a prescribed final load and the exact associated power interval, including singular loads. Response mismatch has a square-root stability estimate and all-budget matching bounds. With a uniform upper bound on $S$, we obtain a uniform sharp equivalent along every joint path of vanishing budget $B$ and mismatch $\delta$. Its explicit two-branch form has a transition at $\delta=4\lambda kB$: below that scale a nonzero preload is optimal to leading order; above it the leading optimum uses no preload.

The matched trace optimum is realized in the entire constant local PSD friction cone of a two-layer odd-viscous fluid, subject to positive even viscosities. A mixed-adjoint identity and bounded-variation flux control give a density-uniform linear error when a friction sheet is replaced by a thin volume layer. For an existing rational example the certified half-width improves from $10^{-8}$ to $1/40000$. These are statements about prescribed linear mechanical power, not net device energy. Rank-one PSD interpolation, ellipsoid support, sectorial inverse inequalities, and adjoint reciprocity are established tools; the new claims concern their all-load resource consequences and explicitly matched constructions. Earlier exact obstacle and loading results and their proofs are retained in full.

## Main question, physical interpretation, and reading route

A passive brake contributes nonnegative dissipation. In a nonreciprocal system it also redirects the underlying state, so the total boundary work can decrease or increase as the brake is strengthened. An existing all-load classification answers when every ordered loading step is monotone. That exact classification alone does not quantify the size of a failure when a finite resource budget and imperfect response matching are imposed. The present problem is that quantitative question.

The power throughout is the same total mechanical input as in Theorem P1 in the retained part. It includes the brake's own dissipation. The budget is $\operatorname{tr}R$ of the final load in specified Euclidean port coordinates. A preload $Q$ and increment $R-Q$ cost $\operatorname{tr}R$ together; the preload is not charged twice. Orthogonal coordinate changes preserve this resource, whereas arbitrary rescalings need not.

The mathematical results distinguish three optimizations. Corollary G2 gives an exact answer for a fixed system and a fixed terminal load. Theorem PB3 gives the exact worst case over all allowed systems and ordered load pairs; it is not asserted to be attained by every fixed system. Theorem J1 gives a uniform asymptotically exact joint mismatch/budget law, with nonasymptotic bounding factors; its leading formula is not represented as the exact finite-budget mismatched optimum.

Part I contains the arbitrary-response geometry and mismatch laws. Its matched value $\Phi_B$ is proved independently in Part II, which also gives exact optimal allocation and the local fluid realization. Part III records the scope of the new comparisons and sources. Part IV preserves all earlier mathematical results, including the energy-space construction behind the finite-port formula, the all-cone rigidity theorem, local sheet classification, selective-friction resource laws, and stationary-obstacle analysis. References prefixed N concern the present comparisons; labels P and R retain their meanings in Part IV.

## Relation to accessible prior work

Odd-viscosity adjoint reciprocity is due to Hosaka, Golestanian and Vilfan [P04/N1]; our finite-load identities use that established principle. Everts and Cichocki [P02/N2] demonstrate and quantify indirect dissipation changes in odd-viscous sphere flow. These works motivate the mechanical observable; neither of the sections inspected provides the ordered-pair trace-budget optimum stated here.

Accretive inverse and matrix-mean comparisons, including sector-dependent approximate monotonicity, are established in Bedrani, Kittaneh and Sababheh [N3]. The corresponding inverse identity is used explicitly rather than counted as a new result. Positive-semidefinite interpolation and rank-one data have classical treatments [N4,N5]. Nonreversible-network violations of Rayleigh monotonicity [N6], nonreciprocal multiport output-power optimization [N7], and odd-fluid friction-assisted transport [N8] also precede the present work. In particular, neither a nonmonotone example, a rank-one interpolant, nor completion of a dissipative quadratic form is by itself the claimed advance.

The distinctive mathematical target is the same-system ordered difference of total input power, optimized over every PSD preload and terminal load with a fixed total trace, together with response uncertainty. The exact all-dimensional upper bound, its two-port attainment, the cubic allocation, and the joint mismatch transition must be compared at those quantifiers. Our bounded comparison has not located those conclusions in the primary texts inspected. It does not certify global priority. Some older nonreciprocal sensitivity and circuit-classification texts remain available only at the abstract or first-page level; their precise relationship is unresolved and the original limitations are preserved in Part IV. New elementary statements are proved here without requiring those inaccessible texts.

## A directly interpretable response-error margin

For the matched two-port optimizer, write $d_t=t/(1+mt)$ and $c=k^2d_rd_s$. In coordinates $a=e_1$ and $M=mI+kJ$, its terminal-minus-preload force is

$$
w=-\frac{k d_rd_s}{1+c}(k d_r,1)^T.
$$

Its ideal rebound is $E_0=\lambda k^2d_r^2d_s/(1+c)$. If the forward response and mobility are held fixed and the adjoint response changes to $-\lambda a+e$, then the very same two loads give $E_0+e^Tw$. Therefore their smallest rebound over $\|e\|\le\delta$ is exactly $E_0-\delta\|w\|$. For $krs>0$, they guarantee a positive rebound exactly when

$$
\delta<\frac{\lambda k d_r}{\sqrt{1+k^2d_r^2}}. \tag{M1}
$$

This is the error margin of the specified matched design, not an assertion that it solves a worst-error robust redesign problem. The equality follows directly by choosing $e$ opposite to $w$. It explains why mismatch of order $kB$ matters in the weak-budget regime. For a physical two-layer model the responses are constrained by $b=\overline a$; arbitrary errors in a Euclidean ball form an enclosing algebraic class, not an assertion that every such error is produced by material perturbation.

For that physical class, after dividing both responses by $|a|\ne0$ the mismatch radius for $\lambda=1$ is exactly $\delta=|a+\overline a|/|a|=2|\operatorname{Re}a|/|a|$. The all-budget upper bound thus applies to every actual material with its actual $m,k$ and normalized mismatch. The general-port sharp joint lower construction is not silently identified with a restricted physical material family.

## Prerequisites and notation

The finite-dimensional arguments require real inner-product spaces, symmetric positive-semidefinite matrices, and elementary spectral theory. An ordered pair $0\preceq Q\preceq R$ means that both $Q$ and $R-Q$ are passive loads. The scalar $m$ is a lower bound for the symmetric part of the mobility, $k$ bounds its skew part, and $B$ bounds the final load trace. The response scale $\lambda$ is positive. Part II writes the skew bound as $n$; its frontier depends on $n^2$ and corresponds to $n=k\ge0$ in Part I. In its physical realization the signed scalar $n$ may be negative and the bound uses $|n|$.

For a singular terminal load, every inverse involving that load is taken on its range. The range and all compressed operators are specified before use. This avoids assigning an inverse to a zero resistance direction. Infinite-dimensional and fluid statements in Part IV use weak solutions and coercive bilinear forms; the new finite-port results can first be read independently of those constructions.

# Part I. General response geometry and mismatch laws

## 1. Model and conventions

All matrices and vectors are real and finite dimensional. Write

\[
M=S+K,\qquad S=S^T\succeq mI,\quad m>0,
\qquad K^T=-K.
\]

For a symmetric positive-semidefinite load \(R\), put

\[
Z_M(R)=R(I+MR)^{-1}=(I+RM)^{-1}R,
\qquad P(R)-P(0)=b^TZ_M(R)a.
\]

These are exactly the baseline paper's Theorem P1 conventions. In particular,
\(P\) includes the load's own dissipated power. No sign change is made.

The maximum rebound under a trace budget is

\[
\mathcal E_B(M,a,b)=
\sup_{0\preceq Q\preceq R,\ \operatorname{tr}R\le B}
\bigl[b^T\{Z_M(R)-Z_M(Q)\}a\bigr]_+ .                 \tag{G01}
\]

For the robust class, \(\|a\|=1\), \(b=-\lambda a+e\),
\(\lambda>0\), and \(\|e\|\le\delta\). The norm of the skew part is
\(\|K\|\le k\); thus a hypothesis written instead as
\(\|M-M^T\|\le\kappa\) corresponds to \(k=\kappa/2\).

For the dimension-uniform local theorem we additionally impose
\(S\preceq LI\), with \(L\ge m\). Thus \(\|M\|\le L+k\).
This extra upper bound is used and is not silently omitted.
Let \(\mathfrak E_B(\delta;m,L,k,\lambda)\) denote the supremum of (G01)
over this class in any fixed dimension \(d\ge2\). Every bound below is
independent of \(d\), and the lower bounds are already realized in two
dimensions. Equivalently one may take the supremum over all finite \(d\ge2\).

## 2. Force ellipsoids and rank-one preloads

### Lemma G1: exact force set under a fixed final load

Fix \(R\succeq0\), write \(W=\operatorname{ran}R\), and restrict all
inverses in this paragraph to \(W\). If \(R=0\), every force and every
rebound is zero. Otherwise let

\[
T=R_W^{-1}+S_W,\qquad D=T^{-1},\qquad a_W=\Pi_Wa,
\qquad b_W=\Pi_Wb.
\]

Then the set of forces obtainable by all \(0\preceq Q\preceq R\) is
exactly

\[
\{Z_M(Q)a:0\preceq Q\preceq R\}
=\{y\in W:y^TTy\le a_W^Ty\}.                         \tag{G02}
\]

Every nonzero point of this ellipsoid is produced by the rank-one preload

\[
c=a_W^Ty-y^TS_Wy>0,
\qquad Q_y=\frac{yy^T}{c}.                              \tag{G03}
\]

The zero force is produced by \(Q=0\). Formula (G02), as a set identity,
does not depend on \(K\). The same realizing matrix (G03) works for every
skew part \(K\): only the state \(a-My\) changes, and the rank-one
matrix annihilates its skew-induced change because \(y^TKy=0\).

**Proof.** If \(y=Z_M(Q)a\), then \(y=Q(a-My)\). For
\(x=a-My\), the inequality \(0\preceq Q\preceq R\) gives

\[
y^TR_W^{-1}y=x^TQR_W^{-1}Qx\le x^TQx=x^Ty.
\]

Here \(QR_W^{-1}Q\preceq Q\) follows by conjugating
\(0\preceq R_W^{-1/2}QR_W^{-1/2}\preceq I_W\).
Since \(y^TKy=0\), \(x^Ty=a^Ty-y^TSy\), proving necessity.

Conversely (G02) implies \(c\ge y^TR_W^{-1}y>0\) for nonzero \(y\).
The rank-one order criterion
\(yy^T\preceq cR\iff y^TR_W^{-1}y\le c\) proves
\(0\preceq Q_y\preceq R\). Moreover
\(Q_y(a-My)=y\), because \(y^T(a-My)=c\). Invertibility of
\(I+MQ_y\) therefore identifies the force with \(Z_M(Q_y)a\).
All statements remain valid when \(R\) is singular by this compression.
\(\square\)

### Corollary G2: exact fixed-final-load rebound for arbitrary responses

Put \(y_R=(T+K_W)^{-1}a_W\), and set
\(A=a_W^TDa_W\), \(C=b_W^TDb_W\). The largest rebound with this
fixed final load is

\[
\mathcal R_R(a,b)
=b_W^T(T+K_W)^{-1}a_W
 -\frac12 b_W^TDa_W+\frac12\sqrt{AC}.                    \tag{G04}
\]

It is nonnegative, and an optimal preload has rank at most one. If
\(a_W=0\), the force set is \(\{0\}\) and (G04) is zero. If
\(b_W=0\), all power differences are zero. For \(A,C>0\), one
minimizing preload force is

\[
y_*={Da_W\over2}-{1\over2}\sqrt{A/C}\,Db_W.              \tag{G05}
\]

If this vector vanishes, choose \(Q=0\); otherwise use (G03).

**Proof.** Completing the square in (G02) gives the ellipsoid with centre
\(Da_W/2\) and equation
\((y-Da_W/2)^TT(y-Da_W/2)\le A/4\). Its minimum under the
linear functional \(b_W^Ty\) is
\((b_W^TDa_W-\sqrt{AC})/2\), attained by (G05). Subtract this minimum
from the terminal value \(b_W^Ty_R\). The terminal force itself belongs
to (G02), so the difference is nonnegative. Lemma G1 gives the rank-one
implementation. \(\square\)

This rank-one reduction will be essential below: it is not an assumption
restricting the original optimization to a special pair of load directions.

## 3. A finite-step square bound

### Lemma R1: response-mismatch baseline bound

Let \(N\) be any strictly accretive real matrix and let \(H\succeq0\)
have trace \(h\). For arbitrary \(p,d\) and \(\lambda>0\),

\[
(-\lambda p+d)^TZ_N(H)p\le {h\|d\|^2\over4\lambda}.       \tag{G06}
\]

If in addition \(\operatorname{sym}N\succeq\mu I\) for some \(\mu>0\), the right side
can be replaced by
\(h\|d\|^2/[4\lambda(1+\mu h)]\).

**Proof.** For \(h=0\), the assertion is zero equals zero. Otherwise let
\(y=Z_N(H)p\). On \(\operatorname{ran}H\), the equation
\(y=H(p-Ny)\) implies

\[
p^Ty=y^TH^+y+y^T\operatorname{sym}(N)y
\ge\|y\|^2/h.
\]

The inequality uses \(H\preceq hI\) and is valid for singular \(H\).
Thus the left side is at most
\(-\lambda\|y\|^2/h+\|d\|\|y\|\), whose scalar maximum is
(G06). The stronger lower bound adds \(\mu\|y\|^2\) before completing
the square; \(1/h+\mu>0\) makes this maximization valid. \(\square\)

### Lemma R2: rank-one preload estimate

Suppose \(Q=\rho zz^T\), \(\|z\|=1\), \(\rho\ge0\).
Define

\[
U=(I+MQ)^{-1},\quad V=(I+M^TQ)^{-1},\quad
a_Q=Ua,\quad b_Q=Vb,\quad M_Q=(M^{-1}+Q)^{-1}.
\]

The loaded matrix \(M_Q\) is strictly accretive, and for any
\(H\succeq0\) one has the exact finite-increment identity

\[
P(Q+H)-P(Q)=b_Q^TZ_{M_Q}(H)a_Q.                          \tag{G07}
\]

If \(b=-\lambda a+e\), then

\[
d_Q:=b_Q+\lambda a_Q=V(e-2\lambda KQa_Q),                 \tag{G08}
\]

and, for \(\|a\|=1\), \(\|e\|\le\delta\),

\[
\|d_Q\|\le
\left(1+{\|M\|\rho\over1+m\rho}\right)
\left(\delta+{2\lambda k\rho\over1+m\rho}\right).       \tag{G09}
\]

**Proof.** Since
\(\operatorname{sym}(M^{-1})=M^{-T}SM^{-1}\succ0\), both
\(M^{-1}+Q\) and its inverse are strictly accretive. Formula (G07)
is the same finite-load resolvent identity as baseline Theorem P1,
applied after preload; alternatively it follows by two applications of
the matrix inverse identity.

The resolvent difference is
\(U-V=V[(I+M^TQ)-(I+MQ)]U=-2VKQU\), proving (G08).
The rank-one Sherman--Morrison formula gives

\[
Qa_Q={\rho(z^Ta)\over1+\rho z^TSz}\,z,
\qquad
V=I-{\rho M^Tzz^T\over1+\rho z^TSz}.
\]

Consequently \(\|Qa_Q\|\le\rho/(1+m\rho)\) and
\(\|V\|\le1+\|M\|\rho/(1+m\rho)\). Substitute these bounds into
(G08). The same identities also hold at \(\rho=0\). \(\square\)

## 4. The sharp joint small-budget/mismatch law

Define the explicit homogeneous function

\[
\mathcal F(B,\delta;k,\lambda)
=\max_{0\le\rho\le B}
{B-\rho\over4\lambda}(\delta+2\lambda k\rho)^2.           \tag{G10}
\]

For \(k>0\), elementary optimization yields

\[
\mathcal F(B,\delta;k,\lambda)=
\begin{cases}
\displaystyle{(\delta+2\lambda kB)^3\over54\lambda^2k},
 &0\le\delta\le4\lambda kB,\\[2mm]
\displaystyle{B\delta^2\over4\lambda},
 &\delta\ge4\lambda kB.
\end{cases}                                                   \tag{G11}
\]

The two expressions agree at the boundary. In the first region an
optimizer is
\(\rho_*=2B/3-\delta/(6\lambda k)\); in the second it is \(\rho_*=0\).
For \(k=0\), define \(\mathcal F=B\delta^2/(4\lambda)\), which is
also the direct maximum in (G10). In particular \(\mathcal F=0\) if
\(k=\delta=0\), or if \(B=0\).

### Theorem J1: nonasymptotic sandwich and joint sharp equivalent

For every \(B>0\), \(\delta\ge0\), \(L\ge m>0\), \(k\ge0\),
and \(\lambda>0\), in every dimension \(d\ge2\),

\[
{\mathcal F(B,\delta;k,\lambda)\over
 (1+mB)^2\left[1+\left\{\frac{\delta(1+mB)}{2\lambda}\right\}^2\right]
 (1+mB+k^2B^2)}
\ \le\ \mathfrak E_B(\delta;m,L,k,\lambda)
\ \le\ [1+(L+k)B]^2\mathcal F(B,\delta;k,\lambda).         \tag{G12}
\]

Hence, with \(m,L,k,\lambda\) fixed and along every joint path
\(B\downarrow0\), \(\delta\downarrow0\) on which \(\mathcal F>0\),

\[
{\mathfrak E_B(\delta;m,L,k,\lambda)
 \over\mathcal F(B,\delta;k,\lambda)}\longrightarrow1.    \tag{G13}
\]

The estimate is uniform in dimension and uniform over all admissible
matrices, responses and loading sequences. The multiplicative factors in
(G12) make its remainder explicit; in particular its relative error is
\(O(B+\delta^2)\) for fixed class parameters in a bounded neighborhood
of \((B,\delta)=(0,0)\). This is an asymptotically sharp joint law,
not a claim that (G11) is the exact finite-\(B\) minimax value.

**Upper-bound proof.** Fix a final \(R\) with \(\operatorname{tr}R\le B\).
By Corollary G2, its largest rebound can be achieved by a rank-at-most-one
preload \(Q\preceq R\). Write \(Q=\rho zz^T\), allowing \(\rho=0\),
and set \(H=R-Q\). Then \(\operatorname{tr}H\le B-\rho\).
Apply Lemma R1 to the loaded system in (G07), using
\(b_Q=-\lambda a_Q+d_Q\), and then use (G09). This proves the stronger
pointwise upper estimate

\[
\mathfrak E_B\le
\max_{0\le\rho\le B}{B-\rho\over4\lambda}
\left(1+{(L+k)\rho\over1+m\rho}\right)^2
\left(\delta+{2\lambda k\rho\over1+m\rho}\right)^2.       \tag{G14}
\]

Dropping the denominators in the two parentheses bounds the first by
\([1+(L+k)B]^2\) and the second by the square in (G10). This proves
the upper side of (G12). The argument is valid for arbitrary original
preloads because G2 performs their exact optimization first. It is not
an upper bound merely for a restricted rank-one protocol.

**Lower-bound proof.** Work in the first two coordinates and take

\[
S=mI,\quad K=kJ,\quad
J=\begin{pmatrix}0&-1\\1&0\end{pmatrix},\quad
a=e_1,\quad e=-\delta e_2,\quad b=-\lambda e_1-\delta e_2.
\]

For any \(\rho\in[0,B]\), set \(s=B-\rho\),
\(d=1+m\rho\), \(x=-\delta d/(2\lambda)\), and define

\[
z={xe_1+e_2\over\sqrt{1+x^2}},\qquad
Q=\rho e_1e_1^T,\qquad H=szz^T,\qquad R=Q+H.             \tag{G15}
\]

These are two ordered rank-one steps with total trace exactly \(B\).
They remain admissible for \(\rho=0\) or \(s=0\). Directly,

\[
a_Q={1\over d}\binom{1}{-k\rho},\qquad
b_Q=\binom{-\lambda/d}{-\lambda k\rho/d-\delta},
\qquad
M_Q=\begin{pmatrix}
m/d&-k/d\\k/d&m+k^2\rho/d
\end{pmatrix}.
\]

Therefore

\[
(b_Q^Tz)(z^Ta_Q)
={\bigl(\delta+2\lambda k\rho/d\bigr)^2
 \over4\lambda(1+x^2)},
\qquad
z^TM_Qz={ (m/d)x^2+m+k^2\rho/d\over1+x^2}.
\]

The one-step rank-one response gives the exact positive increment

\[
P(R)-P(Q)
={s\bigl(\delta+2\lambda k\rho/d\bigr)^2\over
4\lambda\left[1+x^2+s\{(m/d)x^2+m+k^2\rho/d\}\right]}.
                                                               \tag{G16}
\]

When the numerator is zero, the increment is zero. Since

\[
\delta+2\lambda k\rho/d\ge
{\delta+2\lambda k\rho\over1+mB},\qquad
x^2\le\left\{\frac{\delta(1+mB)}{2\lambda}\right\}^2,
\]

and the bracket in the denominator of (G16) is at most

\[
(1+x^2)\{1+B(m+k^2B)\},
\]

choosing a maximizing \(\rho\) from (G10) proves the lower side of (G12).
Embedding this two-dimensional construction and putting zero loads and
responses on additional coordinates handles every \(d\ge2\).
Taking limits in the explicit factors proves (G13). \(\square\)

### Corollary J2: the crossover at comparable mismatch

If \(\delta=\eta B\), \(\eta\ge0\) fixed, then

\[
\mathfrak E_B(\eta B;m,L,k,\lambda)
=B^3\mathcal C(\eta;k,\lambda)+O(B^4),                   \tag{G17}
\]

uniformly for \(\eta\) in compact subsets of \([0,\infty)\), where,
for \(k>0\),

\[
\mathcal C(\eta;k,\lambda)=
\begin{cases}
\displaystyle{(\eta+2\lambda k)^3\over54\lambda^2k},
 &0\le\eta\le4\lambda k,\\[2mm]
\displaystyle{\eta^2\over4\lambda},
 &\eta\ge4\lambda k.
\end{cases}                                                   \tag{G18}
\]

For \(k=0\), \(\mathcal C=\eta^2/(4\lambda)\). At \(\eta=0\),
the coefficient is \(4\lambda k^2/27\). At the threshold the two
branches and their first derivatives agree. The optimal leading preload
fraction is \((4\lambda k-\eta)/(6\lambda k)\) in the first branch
and zero in the second. This describes an optimum to leading order;
it does not assert that every finite-budget optimizer has these loads.

The exact zero case \(k=\eta=0\) has \(\mathfrak E_B=0\) for every
budget, by reciprocity and perfectly antiparallel responses.

## 5. An all-budget robustness statement without an upper bound on S

This paragraph does not use \(S\preceq LI\). For a fixed final load,
keep the support notation of Section 2 and write
\(y_R=(T+K_W)^{-1}a_W\). The perfectly matched rebound is

\[
E_R^0=\lambda\{a_W^TDa_W-a_W^T(T+K_W)^{-1}a_W\}
      =\lambda y_R^TK_W^TDK_Wy_R.                         \tag{G19}
\]

The second identity follows from \(a_W=(T+K_W)y_R\):
\(a_W^TDa_W=y_R^TTy_R+y_R^TK_W^TDK_Wy_R\), whereas
\(a_W^Ty_R=y_R^TTy_R\). Cross terms cancel by skew-symmetry.

For any feasible preload force \(y\), put \(z=y_R-y\). Its
ellipsoid feasibility gives exactly

\[
a_W^Tz\ge z^TTz+2(K_Wy_R)^Tz.                            \tag{G20}
\]

Thus, with \(b=-\lambda a+e\),

\[
b_W^Tz\le -\lambda z^TTz+(e_W-2\lambda K_Wy_R)^Tz
\le { (e_W-2\lambda K_Wy_R)^TD(e_W-2\lambda K_Wy_R)
      \over4\lambda}.
\]

Taking the square-root triangle inequality in the \(D\) norm proves

\[
\mathcal R_R(a,-\lambda a+e)
\le\left(\sqrt{E_R^0}
       +{\sqrt{e_W^TDe_W}\over2\sqrt\lambda}\right)^2.
                                                               \tag{G21}
\]

At \(e=0\) the bound is an equality, attained by the preload force
\(y=Da_W\). For nonzero mismatch the unconstrained square-completion
point need not lie in the force ellipsoid; (G21) is an upper bound, not a
general equality claim.

Since \(R\preceq BI\) and \(S\succeq mI\),

\[
\|D\|\le h_B:={B\over1+mB}.
\]

If \(\Phi_B(m,k,\lambda)\) denotes the exact worst-case matched
rebound for \(S\succeq mI,\|K\|\le k,\|a\|=1\), the independent
matched-budget derivation gives

\[
\Phi_B=\lambda\max_{r+s=B\atop r\ge s\ge0}
{k^2d_r^2d_s\over1+k^2d_rd_s},\qquad d_t={t\over1+mt}.    \tag{G22}
\]

Section 5 uses (G22) as a separately proved result; it is not reproved here.
The formula also gives zero for \(k=0\) or \(B=0\).
Then uniformly over the larger class without an upper bound on \(S\),

\[
\mathfrak E_B^{\rm wide}(\delta)
\le\left(\sqrt{\Phi_B}
        +\delta\sqrt{h_B}/(2\sqrt\lambda)\right)^2.       \tag{G23}
\]

For \(0\le\delta\le2\lambda\),

\[
\max\left\{\Phi_B,{\delta^2h_B\over4\lambda}\right\}
\le\mathfrak E_B^{\rm wide}(\delta)
\le\left(\sqrt{\Phi_B}
        +\delta\sqrt{h_B}/(2\sqrt\lambda)\right)^2
\le4\max\left\{\Phi_B,{\delta^2h_B\over4\lambda}\right\}.
                                                               \tag{G24}
\]

The same upper and lower bounds apply to the narrower class with
\(mI\preceq S\preceq LI\), because all lower constructions use
\(S=mI\). This is a uniform all-budget rate statement, whereas
Theorem J1 supplies the exact joint local coefficient and crossover.

## 6. Exact mismatch-only endpoint, including large mismatch

If \(k=0\), the exact robust rebound under \(S\succeq mI\) is

\[
\mathfrak E_B^{\rm sym}(\delta)=h_B\,g_\lambda(\delta),
\qquad
g_\lambda(\delta)=
\begin{cases}
\delta^2/(4\lambda),&0\le\delta\le2\lambda,\\
\delta-\lambda,&\delta\ge2\lambda.
\end{cases}                                                   \tag{G25}
\]

**Proof.** For symmetric \(M=S\), the matrix
\(A=Z_S(R)-Z_S(Q)\) is positive-semidefinite and
\(0\preceq A\preceq h_B I\), because \(Z_S\) is Loewner-monotone
and \(Z_S(R)\preceq(R_W^{-1}+mI)^{-1}\preceq h_BI\).
For \(y=Aa\), \(\|a\|=1\), put \(t=\|y\|/h_B\in[0,1]\).
The operator inequality \(A^2\preceq h_BA\) gives
\(a^Ty\ge h_Bt^2\). Hence

\[
(-\lambda a+e)^TAa\le h_B(\delta t-\lambda t^2)
\le h_Bg_\lambda(\delta).
\]

For the first branch choose a unit \(z\) with
\(a^Tz=t=\delta/(2\lambda)\), let \(e=\delta z\),
\(S=mI\), \(Q=0\), and \(R=Bzz^T\). Then
\(A=h_Bzz^T\), and equality holds. The required unit vector exists
in dimension at least two; the endpoints \(t=0,1\) are included.
For \(\delta\ge2\lambda\), choose \(z=a\), \(e=\delta a\),
and the same load. The result is \((\delta-\lambda)h_B\).
At \(B=0\) the value is zero. \(\square\)

For \(k>0\) and large \(\delta\), (G25) is still a lower bound via
the allowed symmetric subclass. Formula (G23) remains a valid upper
bound, but no claim of a sharp large-mismatch joint law is made.

## 7. Scope and contribution boundaries

1. Sections 2--6 are algebraic passive-port theorems. An arbitrary matrix
   and response pair is not automatically a local odd-fluid realization.
   The lower construction (G15) is a precise port example; a separate
   physical-model argument is needed before asserting the same minimax
   over a restricted material family.
2. All budgets are measured in the stated Euclidean port coordinates.
   Changing coordinates changes trace and the response-error norm unless
   the transformation is orthogonal.
3. The crossover concerns the supremum over admissible errors and
   systems. It is not a lower bound for every fixed system: symmetric
   perfectly matched systems have identically zero rebound.
4. The finite final-load formula is exact. The local minimax law is sharp
   asymptotically, with explicit uniform finite-parameter bounds. The two
   assertions must not be conflated.
5. Exact geometry uses classical rank-one order, ellipsoid support,
   and inverse identities. The comparisons in Part III distinguish these
   established tools from the all-load resource conclusions. The bounded
   source review does not establish global priority.

# Part II. Exact matched budget frontier and local realization

## 1. Conventions

Let \(M=S+K\in\mathbb R^{d\times d}\), where \(S=S^T\succeq mI\),
\(m>0\), and \(K^T=-K\), \(\|K\|\le n\). Write

\[
 Z_M(R)=R(I+MR)^{-1},\qquad
 F_M(R)=a^TZ_M(R)a,\qquad R\succeq0 .
\]

The matched-response power is
\(P(R)=P(0)-\lambda F_M(R)\), with \(\lambda>0\) and \(\|a\|=1\).
For a prescribed trace budget \(B\ge0\), the order rebound is

\[
 {\cal E}_B(M,a,\lambda)=
 \sup_{0\preceq R_1\preceq R_2,\ \operatorname{tr}R_2\le B}
 \bigl[P(R_2)-P(R_1)\bigr]_+ .
\]

The normalization is in the given physical port coordinates. A
nonorthogonal reparametrization changes the trace budget.

## 2. Exact elimination of the preload

**Theorem PB1.** For every positive definite terminal load \(R\), put

\[
 D=(R^{-1}+S)^{-1},\qquad v=Da.
\]

Then

\[
 \max_{0\preceq Q\preceq R}F_M(Q)=a^TDa. \tag{PB1}
\]

If \(a\ne0\), a maximizing preload is the rank-one matrix

\[
 Q_*=\frac{vv^T}{v^TR^{-1}v}. \tag{PB2}
\]

Consequently the exact rebound for this prescribed terminal load is

\[
 \max_{0\preceq Q\preceq R}\bigl(P(R)-P(Q)\bigr)
 =\lambda a^T\{D-\operatorname{sym}((R^{-1}+M)^{-1})\}a. \tag{PB3}
\]

The quantity is nonnegative, so a positive-part operation is unnecessary.

**Proof.** For a positive definite \(Q\), set \(A=Q^{-1}+S\).
With \(C=A^{-1/2}KA^{-1/2}\), one has \(C^T=-C\), and

\[
 \operatorname{sym}((A+K)^{-1})
 =A^{-1/2}(I-C^2)^{-1}A^{-1/2}\preceq A^{-1}.
\]

Thus \(F_M(Q)\le a^T(Q^{-1}+S)^{-1}a\). The latter expression
is monotone in \(Q\) by inverse order reversal. The assertion extends
to singular \(Q\) by continuity. Therefore the right side of (PB1)
is an upper bound.

The rank-one inequality \(vv^T\preceq (v^TR^{-1}v)R\) follows by
Cauchy--Schwarz after multiplication by \(R^{-1/2}\), so (PB2)
is admissible. The rank-one inverse formula gives

\[
 F_M(Q_*)=
 \frac{(a^Tv)^2}{v^TR^{-1}v+v^TMv}
 =\frac{(a^Tv)^2}{v^T(R^{-1}+S)v}
 =a^TDa.
\]

Here \(v^TKv=0\), and \(v^T(R^{-1}+S)v=a^Tv>0\). This proves
attainment. Inserting the matched power law proves (PB3). \(\square\)

**Singular terminal loads.** Restrict everything to
\(U=\operatorname{ran}R\). Every \(Q\preceq R\) is supported on \(U\).
The scalar response equals the response of the compressed data
\(R|_U\), \(P_US|_U\), \(P_UK|_U\), and \(P_Ua\). The restricted
terminal load is positive definite, so the same theorem applies.
For \(R=0\), all quantities vanish. This argument avoids assigning
an ordinary inverse to a singular matrix.

## 3. A skew compression inequality

**Lemma PB2.** If \(D\succ0\) has eigenvalues
\(d_1\ge d_2\ge\cdots>0\) and \(K^T=-K\), then, in dimension at
least two,

\[
 \|D^{1/2}KD^{1/2}\|\le \|K\|\sqrt{d_1d_2}. \tag{PB4}
\]

**Proof.** For arbitrary vectors \(p,q\), skew symmetry and projection
of \(q\) perpendicular to \(p\) give

\[
 |p^TKq|
 \le \|K\|\sqrt{\|p\|^2\|q\|^2-(p^Tq)^2}. \tag{PB5}
\]

For orthonormal \(x,y\), apply (PB5) to
\(p=D^{1/2}x\), \(q=D^{1/2}y\). Their squared area is the determinant
of the compression of \(D\) to \(\operatorname{span}(x,y)\).
The larger compression eigenvalue is at most \(d_1\), and the smaller
is at most \(d_2\), by the two elementary min--max inequalities.
Thus the area is at most \(\sqrt{d_1d_2}\).

For the skew matrix \(C=D^{1/2}KD^{1/2}\), its operator norm is the
maximum of \(|x^TCy|\) over orthonormal \(x,y\): choose a maximizing
unit \(y\), and, if \(Cy\ne0\), take \(x=Cy/\|Cy\|\).
Skew symmetry makes \(x\perp y\). This proves (PB4). \(\square\)

The use of the largest *two* eigenvalues is essential. Replacing
their product by \(d_1^2\) loses the trace allocation law.

## 4. The all-dimensional sharp frontier

Define, for \(r,s\ge0\),

\[
 H_{m,n}(r,s)=
 \frac{n^2r^2s}
 {(1+mr)\{(1+mr)(1+ms)+n^2rs\}}. \tag{PB6}
\]

**Theorem PB3.** In every dimension \(d\ge2\),

\[
 {\cal E}_B(M,a,\lambda)
 \le \lambda\max_{\substack{r+s=B\\r\ge s\ge0}}H_{m,n}(r,s).
 \tag{PB7}
\]

The bound is the exact supremum over all data satisfying
\(S\succeq mI\), \(\|K\|\le n\), \(\|a\|=1\). It is attained in
dimension two and therefore in every larger dimension by direct sum.
For \(nB>0\), the maximizing pair has \(r>s>0\).

**Proof.** Fix a terminal load \(R\) and first restrict to its range.
Put \(D=(R^{-1}+S)^{-1}\) and \(C=D^{1/2}KD^{1/2}\). Formula (PB3)
becomes

\[
 \lambda a^TD^{1/2}
 \frac{-C^2}{I-C^2}
 D^{1/2}a.
\]

Since \(-C^2=C^TC\succeq0\), spectral calculus bounds this by

\[
 \lambda \|a\|^2 d_1
 \frac{\|C\|^2}{1+\|C\|^2}
 \le \lambda\|a\|^2
 \frac{n^2d_1^2d_2}{1+n^2d_1d_2}. \tag{PB8}
\]

For range dimension one the compressed skew part vanishes, and
the rebound is zero.

Let \(r_1\ge r_2\) be the largest two terminal-load eigenvalues.
Inverse order reversal gives

\[
 D\preceq(R^{-1}+mI)^{-1},\qquad
 d_i\le\frac{r_i}{1+mr_i},\quad i=1,2.
\]

The scalar expression on the right of (PB8) increases in both
\(d_1,d_2\). Substitution gives \(\lambda H_{m,n}(r_1,r_2)\).
Since \(r_1+r_2\le\operatorname{tr}R\le B\), and (PB6) increases
in both variables, the largest possible bound is obtained with
\(r+s=B\). The orientation of the larger eigenvalue fixes \(r\ge s\).
This proves (PB7).

For attainment take

\[
 M=\begin{pmatrix}m&-n\\n&m\end{pmatrix},\qquad a=e_1,\qquad
 Q=\operatorname{diag}(r,0),\qquad
 R=\operatorname{diag}(r,s).
\]

Here \(D=\operatorname{diag}(r/(1+mr),s/(1+ms))\), and
\(C=n\sqrt{d_1d_2}J\). Hence \(-C^2=n^2d_1d_2I\), so every
inequality in (PB8) is an equality. Formula (PB6) is the exact
power rebound. The additional dimensions can have \(S=mI\),
\(K=0\), no load, and zero response. \(\square\)

**Dimension one and degenerate parameters.** For \(d=1\), \(n=0\),
\(B=0\), or \(a=0\), the matched rebound is identically zero.
For a response of arbitrary norm, multiply the frontier by
\(\|a\|^2\). The theorem is a sharp *worst-case* law over the
specified system class; a fixed arbitrary \(M,a\) need not attain it.

## 5. Exact scalar optimization

Put

\[
 b=mB,\quad q=(n/m)^2,\quad k=1+q,\quad c=1+b,\quad
 x=mr,\quad y=ms.
\]

For \(nB>0\), the frontier is

\[
 {\cal E}^{\rm sharp}
 =\frac{\lambda}{m}
 \frac{q\,x_*^2y_*}{(1+x_*)\{c+kx_*y_*\}},\qquad x_*+y_*=b.
 \tag{PB9}
\]

The unique \(y_*\in(0,b/2)\) is the root of

\[
 -ky^3+(kb-2c)y^2+3c^2y-bc^2=0. \tag{PB10}
\]

Equivalently \(x_*=b-y_*\) is the unique maximizer on \((0,b)\) of

\[
 f(x)=\frac{q\,x^2(b-x)}
 {(1+x)\{c+kx(b-x)\}}. \tag{PB11}
\]

**Proof of uniqueness.** Apart from a positive constant, write

\[
 f(x)=\frac{q}{k}\,
 \frac{x}{1+x}\,
 \frac{kx(b-x)}{c+kx(b-x)}.
\]

The function \(\log(x/(1+x))\) is strictly concave. The function
\(\log(z/(c+z))\) is increasing and strictly concave for \(z>0\),
and \(z=kx(b-x)\) is strictly concave. Hence \(\log f\) is strictly
concave on \((0,b)\). Both endpoint values are zero, so there is one
interior maximizer. Its derivative at \(x=b/2\) is positive because
the derivative of \(x(b-x)\) vanishes there while \(x/(1+x)\)
increases. Thus \(x_*>b/2\).

Differentiating the two factors and cancelling positive terms yields

\[
 c(2b+bx-3x-2x^2)+kx(b-x)^2=0 .
\]

Substitute \(y=b-x\) to obtain (PB10). The uniqueness just proved
also specifies which cubic root is intended. \(\square\)

No numerical optimization is needed to define the exact optimum:
(PB10) with its isolating interval is an exact algebraic description.

## 6. Asymptotic regimes and a uniform joint-scale comparison

All displayed asymptotics in this subsection state which parameters
are fixed; (PB9)--(PB10) remain exact in every joint regime.

### Small budget at fixed \(m,n>0\)

As \(B\downarrow0\),

\[
 \frac{r_*}{B}=\frac23-\frac{2mB}{27}+O(B^2),\qquad
 \frac{s_*}{B}=\frac13+\frac{2mB}{27}+O(B^2),
\]

and

\[
 {\cal E}^{\rm sharp}
 =\frac{4\lambda n^2B^3}{27}
 \left(1-\frac53mB+O(B^2)\right). \tag{PB12}
\]

The remainder constants may depend on the fixed \(m,n\).
These statements follow by setting \(x=b\theta\) in the stationarity
equation, applying its nonzero derivative at \(\theta=2/3,b=0\),
and expanding (PB11). The leading maximum
\(\max_{0\le\theta\le1}\theta^2(1-\theta)=4/27\) is attained
only at \(\theta=2/3\).

### Large budget at fixed \(m,n>0\)

Let \(w=\sqrt{q+2}\). Then

\[
 \frac{r_*}{B}\longrightarrow\frac{w}{1+w},\qquad
 \frac{s_*}{B}\longrightarrow\frac1{1+w}, \tag{PB13}
\]

and

\[
 {\cal E}^{\rm sharp}
 =\frac{\lambda}{m}\frac{q}{1+q}
 \left[
 1-\frac{(1+\sqrt{q+2})^2}{(1+q)mB}
 +O((mB)^{-2})
 \right]. \tag{PB14}
\]

To verify the optimizer limit, set \(y=tb\) in (PB10) and divide
by \(b^3\). The limiting polynomial factors as

\[
 (1-t)(kt^2+2t-1).
\]

The unique root in \((0,1/2)\) is
\(t=1/(1+\sqrt{k+1})\), and it is simple. The implicit-function
expansion is therefore \(t=t_0+O(1/b)\). For the value, expansion
at \(x=(1-t)b\) gives the first correction

\[
 \frac1{1-t}+\frac1{k\,t(1-t)},
\]

whose minimum at \(t_0\) equals
\((1+\sqrt{k+1})^2/k\). The shift of the optimizer affects only
the next order.

### Strong skew at fixed \(m,B>0\)

As \(n\to\infty\),

\[
 ms_*=\frac{1+mB}{\sqrt{1+(n/m)^2}}+O(n^{-2}), \tag{PB15}
\]

and

\[
 {\cal E}^{\rm sharp}
 =\frac{\lambda B}{1+mB}
 -\frac{2\lambda}{n(1+mB)}
 +O(n^{-2}). \tag{PB16}
\]

The constants may depend on fixed \(m,B\). For (PB15), use
\(y=c/\sqrt{k}+O(k^{-1})\) in (PB10); the next coefficient is
\(-c^2/(bk)\). Substitute in (PB9) for (PB16).
Thus the second load can have size of order \(n^{-1}\) while its
rebound approaches the entire optimal reciprocal preload benefit.
This is an asymptotic statement in a changing system class, not a
claim about a fixed material at bounded odd coefficient.

### Weak skew at fixed \(m,B>0\)

Let \(b=mB\), and define

\[
 y_0=\frac{\sqrt{9+16b+8b^2}-3-2b}{2},\qquad x_0=b-y_0.
\]

Then, as \(n\to0\),

\[
 {\cal E}^{\rm sharp}
 =\frac{\lambda n^2}{m^3}
 \frac{x_0^2y_0}{(1+x_0)^2(1+y_0)}
 +O(n^4). \tag{PB17}
\]

At \(q=0\) the scaled objective \(f/q\) is
\(x^2y/[(1+x)^2(1+y)]\); its unique optimum satisfies
\(2y(1+y)=x(1+x)\). This gives \(y_0\).
Smooth dependence of the unique simple optimizer gives the stated
remainder. The formula concerns the limit after division by \(n^2\);
when \(n=0\) the unscaled optimization is identically zero.

### Uniform weak-dissipation/strong-skew crossover

Write \(b=mB\), \(z=nB\), and

\[
 \Phi(z)=\max_{0\le\theta\le1}
 \frac{z^2\theta^2(1-\theta)}
 {1+z^2\theta(1-\theta)} .
\]

For every \(b,z\ge0\),

\[
 \frac{\Phi(z)}
 {(1+b)(1+b+b^2/4)}
 \le \frac{{\cal E}^{\rm sharp}}{\lambda B}
 \le \Phi(z), \qquad B>0. \tag{PB18}
\]

Indeed the exact normalized objective is

\[
 \frac{z^2\theta^2(1-\theta)}
 {(1+b\theta)\{1+b+(b^2+z^2)\theta(1-\theta)\}}.
\]

Its denominator lies between
\(1+z^2\theta(1-\theta)\) and that quantity multiplied by
\((1+b)(1+b+b^2/4)\). Taking maxima proves (PB18).
This is uniform in the possibly unbounded \(z\).

For \(z>0\), the unique maximizing \(\theta\in(2/3,1)\) is the
root of

\[
 2-3\theta+z^2\theta(1-\theta)^2=0.
\]

The same strict log-concavity argument proves uniqueness.
Consequently

\[
 \Phi(z)\sim\frac{4z^2}{27}\quad(z\downarrow0),\qquad
 \Phi(z)=1-\frac2z+O(z^{-2})\quad(z\to\infty).
\]

Thus the exact frontier resolves the joint transition between
a cubic small-budget rebound and a rebound of order the entire
load budget; it is not merely a fixed-parameter perturbation estimate.

## 7. Exact realization in the two-layer local fluid

Retain the baseline fluid with opposite wall velocities, complex
half-layer stiffnesses \(k_1,k_2\), and a central PSD friction sheet.
Assume

\[
 |k_1|=|k_2|,\qquad k_1\ne k_2,\qquad
 (k_1+k_2)^{-1}=m+in,\quad m>0.
\]

Then the forward and adjoint responses are \(a=i\alpha\),
\(b=-i\alpha\), with real \(\alpha\ne0\). For every terminal
sheet trace budget \(B\), optimization over the *entire* local
\(2\times2\) PSD cone gives exactly

\[
 \sup_{\substack{0\preceq R_1\preceq R_2\\\operatorname{tr}R_2\le B}}
 [P(R_2)-P(R_1)]_+
 =\alpha^2\max_{r+s=B,\ r\ge s\ge0}H_{m,|n|}(r,s). \tag{PB19}
\]

The maximizing sheets are

\[
 R_1=\operatorname{diag}(0,r_*),\qquad
 R_2=\operatorname{diag}(s_*,r_*). \tag{PB20}
\]

**Reason.** Apply Theorem PB3 after rotating \(a/|\alpha|\) to
\(e_1\); planar rotations preserve \(mI+nJ\), the PSD order and
the trace. The displayed diagonal sheets attain all inequalities.
Thus restricting the *optimizer* to two independent directional
frictions loses nothing, although the optimization was over all
coupled PSD sheets.

For constructive material realization of any \(m>0,n\in\mathbb R\),
choose a nonzero real \(\alpha\) with \(|\alpha n|< m\), and put

\[
 k_1=\frac{1+i\alpha}{2(m+in)},\qquad
 k_2=\frac{1-i\alpha}{2(m+in)}. \tag{PB21}
\]

Their real parts are
\((m+\alpha n)/(2(m^2+n^2))\) and
\((m-\alpha n)/(2(m^2+n^2))\), both positive, and their moduli
are equal. They therefore define positive even viscosities and
real odd ratios in the baseline constitutive class.
The wall velocities remain \(\pm e_x\), and the actual response
norm is \(|\alpha|\). One must retain the factor \(\alpha^2\);
setting \(\alpha=1\) at arbitrary \(n/m\) can violate positive
even viscosity.

The equality statement concerns ideal sheets. Finite-width
realizations below are controlled approximations, not exact attainment
of (PB19) by every bounded-density profile.

## 8. Density-uniform linear thickness error

The earlier energy-only argument gave a square-root thickness
bound. In this one-dimensional shear setting, the flux has bounded
variation, giving a stronger estimate.

Consider measurable real matrix coefficients \(A(z)\) with
\(\operatorname{sym}A(z)\succeq\eta_0I\),
\(\|A(z)\|\le\eta_1\), where \(\eta_0>0\).
Prescribe \(u(0)=e_x,u(1)=-e_x\).
Let \(R\succeq0\), \(\operatorname{tr}R\le B\), and let \(V\)
be either the sheet \(R\delta_{1/2}\) or a volume density
\(h(z)R\,dz\), with \(h\ge0\), \(\int h=1\), and support in
\(|z-1/2|\le\epsilon\le\epsilon_0\le1/2\).
The adjoint problem replaces \(A\) by \(A^T\).

Set

\[
 L^2=\frac{4\eta_1^2}{\eta_0^2}
       +\frac{4\epsilon_0^2B}{\eta_0},\quad
 U=2\epsilon_0+\frac12\sqrt{L^2-4},\quad
 T=\frac{\eta_1L+BU}{\eta_0}. \tag{PB22}
\]

Then both sheet and volume solutions, and their adjoints, satisfy

\[
 \|u'\|_2\le L,\qquad
 \sup_{|z-1/2|\le\epsilon_0}|u(z)|\le U,\qquad
 \|u'\|_\infty\le T. \tag{PB23}
\]

Furthermore,

\[
 |P_h(R)-P_\delta(R)|\le2\|R\|UT\,\epsilon. \tag{PB24}
\]

No density-peak bound is required for this estimate; integrability
and unit mass suffice. The a priori bounds (PB22)--(PB23) also hold
for a positive matrix-valued measure \(dV\) supported in the same
central band with total trace mass at most \(B\). If its total
matrix mass is \(R=\int dV\), comparison with the sheet
\(R\delta_{1/2}\) gives the power-error bound
\(2\operatorname{tr}(R)UT\epsilon\). The sharper norm constant
in (PB24) is asserted for the fixed-direction density \(dV=hR\,dz\).

**Proof of the energy and trace bounds.** Use
\(g(z)=(1-2z)e_x\) as a common boundary lift. If
\(P=H_V(u,u)\), stationarity gives \(P=H_V(u,g)\).
The field and load Cauchy--Schwarz inequalities give

\[
 P\le \sqrt{P}\,
 \sqrt{\frac{4\eta_1^2}{\eta_0}+\int g^TVg}
 \le\sqrt{P}\,
 \sqrt{\frac{4\eta_1^2}{\eta_0}+4\epsilon_0^2B}.
\]

Here the sheet term is zero and the volume estimate follows from
\(|g|\le2\epsilon_0\) on the support. Thus
\(\|u'\|_2\le L\). Since \(u-g\) has zero endpoints and
\(g'\) is constant,

\[
 \|(u-g)'\|_2^2=\|u'\|_2^2-4.
\]

The one-dimensional inequality
\(\|w\|_\infty\le\|w'\|_2/2\) for \(w\in H^1_0(0,1)\)
therefore gives the band bound \(U\).

**Proof of the Lipschitz bound.** The weak equation says that
the flux \(p=A u'\) has distributional derivative \(dp=Vu\).
Consequently its total variation is at most \(BU\).
There is a point where \(|p|\le\int_0^1|p|\le\eta_1L\).
It follows that \(\|p\|_\infty\le\eta_1L+BU\).
Accretivity gives \(\|A^{-1}\|\le1/\eta_0\), proving
\(\|u'\|_\infty\le T\). Jumps of the coefficient or of the sheet
flux do not invalidate this argument; \(u\) remains globally
Lipschitz. The adjoint has the same constants.

**Proof of the power error.** Let \(u_h\) be the volume solution
and \(u_\delta^\dagger\) the sheet adjoint solution. The exact
mixed identity is

\[
 P_h(R)-P_\delta(R)=
 \int h(z)\bigl[
 u_\delta^\dagger(z)^TRu_h(z)
 -u_\delta^\dagger(1/2)^TRu_h(1/2)
 \bigr]\,dz. \tag{PB25}
\]

To derive it, evaluate the volume boundary work against the sheet
adjoint lift, subtract the sheet boundary work, and use adjoint
stationarity for the zero-boundary difference of the two forward
solutions. Each remaining term is exactly the load-form difference.

The product inside the integral has Lipschitz constant at most
\(2\|R\|UT\) on the band by (PB23). The support and unit-mass
assumptions now prove (PB24). For the stated matrix-valued extension,
write \(dV=H\,d\mu\), where \(\mu=\operatorname{tr}V\),
\(H\succeq0\), and \(\operatorname{tr}H=1\) almost everywhere.
Use the same mixed identity with the total matrix mass \(R\);
\(\|H\|\le1\) bounds its integrand by \(2UT\epsilon\), and
integration gives \(2\operatorname{tr}(R)UT\epsilon\). \(\square\)

## 9. Explicit improvement of the existing physical certificate

For the preserved rational material pair

\[
 \eta_1^{\rm material}=3/2,\quad q_1=4/3,\qquad
 \eta_2^{\rm material}=5/2,\quad q_2=0,
\]

the matrix coefficient in the shear equation has lower accretivity
\(\eta_0=3/2\) and norm bound \(\eta_1=5/2\). Take the same
two loads \(R_1=\operatorname{diag}(0,10)\),
\(R_2=\operatorname{diag}(10,10)\).
Use \(B=20\), \(\epsilon_0=1/100\).
Then the quantities in (PB22) obey

\[
 L<17/5,\qquad U<71/50,\qquad T<123/5.
\]

Since \(\|R_j\|=10\), (PB24) implies

\[
 |P_h(R_j)-P_\delta(R_j)|<700\epsilon,\qquad j=1,2. \tag{PB26}
\]

The sheet powers are \(35/4\) and \(150/17\). Therefore every
nonnegative unit-mass density supported in the half-width

\[
 0<\epsilon\le1/40000
\]

satisfies

\[
 P_h(R_2)-P_h(R_1)
 \ge\frac5{68}-1400\epsilon
 \ge\frac5{136}+\frac3{1700}
 >\frac5{136}. \tag{PB27}
\]

Both powers remain below \(10\), because their sheet values plus
\(700/40000\) are below \(10\).
The certified half-width is 2500 times the earlier
\(10^{-8}\) sufficient half-width. For a uniform band at this
new endpoint, the largest local friction eigenvalue is \(200000\),
2500 times smaller than the old endpoint's \(500000000\).
These are exact comparisons within the stated nondimensional model,
not engineering tolerances or assertions of experimental feasibility.

The theorem also allows smooth unit-mass bumps. Their actual peak
depends on their chosen shape; only the uniform-band numerical peak
is claimed. The material jump has not been smoothed.

## 10. Boundaries of the new claims

- The universal sharp trace frontier concerns matched responses
  \(b=-\lambda a\). General response mismatch requires separate
  estimates; it must not be silently absorbed into \(n\).
- The all-dimensional frontier is a worst-case system-class result.
  Exact fixed-system preload elimination holds generally, but a
  generic fixed system may have a strictly smaller frontier.
- Physical sharpness of the full PSD budget is exact for the
  equal-modulus two-layer sheet model. Finite-width loads approximate
  that model with explicit error.
- The norm of the skew part is \(n=\|(M-M^T)/2\|\). If a statement
  instead bounds \(\|M-M^T\|\), its parameter is \(2n\).
- The trace budget is for the terminal load, not the sum of preload
  and terminal load counted twice.
- No claim is made about material-maintenance energy, device
  fabrication, turbulent flow, variable geometry, or nonlinear
  constitutive response.
- The abstract elimination and norm tools are established techniques.
  The comparison with accessible prior sources concerns the resulting
  all-load budget law and its local physical consequences.

# Part III. Additional primary references and comparison limits

**[N1]** Y. Hosaka, R. Golestanian and A. Vilfan, *Lorentz Reciprocal Theorem in Fluids with Odd Viscosity*, Physical Review Letters **131**, 178303 (2023). DOI: [10.1103/PhysRevLett.131.178303](https://doi.org/10.1103/PhysRevLett.131.178303). Author version [https://arxiv.org/html/2305.15379v2](https://arxiv.org/html/2305.15379v2), equations (1)--(4) and surrounding discussion inspected.

**[N2]** J. C. Everts and B. Cichocki, *Dissipative Effects in Odd Viscous Stokes Flow around a Single Sphere*, Physical Review Letters **132**, 218303 (2024). DOI: [10.1103/PhysRevLett.132.218303](https://doi.org/10.1103/PhysRevLett.132.218303); erratum DOI: [10.1103/PhysRevLett.133.039902](https://doi.org/10.1103/PhysRevLett.133.039902). Author version [https://arxiv.org/html/2308.09574v3](https://arxiv.org/html/2308.09574v3), introduction and constitutive/flow setting inspected; the erratum publication metadata, not its separate body, was checked. A full independent audit of the corrected formulas is not asserted.

**[N3]** Y. Bedrani, F. Kittaneh and M. Sababheh, *From positive to accretive matrices*, author v3, [https://arxiv.org/pdf/2002.11090](https://arxiv.org/pdf/2002.11090). Inverse inequalities in Section 2 and approximate matrix-mean monotonicity in Section 5, especially Theorem 5.3, inspected. These supply prior sectorial comparison tools, not a priority claim for our finite-trace objective.

**[N4]** C. G. Khatri and S. K. Mitra, *Hermitian and Nonnegative Definite Solutions of Linear Matrix Equations*, SIAM Journal on Applied Mathematics **31**(4), 579--585 (1976). DOI: [10.1137/0131050](https://doi.org/10.1137/0131050). Publisher abstract inspected; original full text was not obtained. Used to credit the prior PSD interpolation problem, not as an unverified theorem invoked in our proof.

**[N5]** N. Gillis and P. Sharma, *A semi-analytical approach for the positive semidefinite Procrustes problem*, author manuscript [https://optimization-online.org/wp-content/uploads/2017/03/5885.pdf](https://optimization-online.org/wp-content/uploads/2017/03/5885.pdf). Section 3.2, Theorem 3.6 on rank-one data, inspected. Rank-one PSD interpolation itself is not claimed as new.

**[N6]** M. Balázs and Á. Folly, *An electric network for non-reversible Markov chains*, American Mathematical Monthly **123**(7), 657--682 (2016). DOI: [10.4169/amer.math.monthly.123.7.657](https://doi.org/10.4169/amer.math.monthly.123.7.657). Author version [https://arxiv.org/pdf/1405.7660](https://arxiv.org/pdf/1405.7660), Section 3.6 on Rayleigh monotonicity inspected. Its voltage-amplifier counterexample establishes prior nonmonotonic behavior; equality with our passive skew model is not assumed.

**[N7]** B. Minnaert, G. Monti, A. Costanzo and M. Mongiardo, *Power Maximization for a Multiport Network Described by the Admittance Matrix*, URSI Radio Science Letters **2** (2020). DOI: [10.46620/20-0029](https://doi.org/10.46620/20-0029). Published author-hosted text [https://minnaert.eu/files/Minnaert-Power-maximization-for-a-multiport-network-described-by-the-admittance-matrix.pdf](https://minnaert.eu/files/Minnaert-Power-maximization-for-a-multiport-network-described-by-the-admittance-matrix.pdf), Sections 1--3, equations (1)--(12), inspected. The optimized output-load-power objective differs from the ordered total-input-power difference used here.

**[N8]** R. Maire and I. Pagonabarraga, *Odd Darcy Law: Odd Viscosity and Edge Currents in Porous Media*, arXiv:2611.11138v1 (2026), [https://arxiv.org/pdf/2611.11138](https://arxiv.org/pdf/2611.11138). Main text and supplementary equations S1--S9 inspected. The dissipative projection/circle and friction-assisted transport mechanism are prior work. No exact all-PSD trace-budget ordered-pair frontier was located in those inspected sections.

Access scope matters to these comparisons. W. Smith's *An extension of Vratsanos' theorem to nonreciprocal networks* (DOI: [10.1109/TCT.1971.1083261](https://doi.org/10.1109/TCT.1971.1083261)) and *Element sensitivity and energy storage of a passive impedance* (DOI: [10.1109/TCT.1971.1083288](https://doi.org/10.1109/TCT.1971.1083288)) were verified through publisher-deposited metadata only. For J. Cel's *Identifications of Hasler's classes of linear resistive circuit structures* (DOI: [10.1142/S0218126604001866](https://doi.org/10.1142/S0218126604001866)), only the publisher's original first-page preview was obtained. Their uninspected technical content remains unresolved. No inaccessible source is used as a mathematical premise. The comparison is bounded by the primary sections read and does not certify worldwide priority.

# Part IV. Complete earlier results and proofs

## Abstract

For a coercive linear system with an energy-skew constitutive part, passive loading can lower the required input power. We distinguish improvement relative to the unloaded state from monotonic improvement along every increasing positive-semidefinite loading sequence. A finite-port reduction gives a complete classification: except for zero response, baseline improvement requires antiparallel forward and adjoint port responses, whereas order monotonicity additionally requires a symmetric port compliance. The necessity already holds for a single fixed drive and does not assume full-rank boundary control. When compliance is nonsymmetric, two arbitrarily weak rank-one loading steps expose the failure; an exact two-port realization gives powers $3$, $2$, and $11/5$ along one increasing sequence.

For a two-layer fluid with oppositely moving walls, we realize the entire constant two-component PSD cone by a local central friction sheet and obtain an exact classification in the two complex layer stiffnesses. Two diagonal local brakes give total powers $10$, $35/4$, and $150/17$. An explicit coercive estimate preserves a positive rebound when the sheet is replaced by a finite-width, even smoothly distributed, volume brake. We then identify an energy-parity structure that makes total power a positive resolvent. It has a local realization as transverse volume friction in an extruded odd-viscous domain with arbitrary planar cross-section. In a normalized slab we prove the joint material-and-brake budget frontier

$$\sup\left(1-\frac{P_q(\nu)}{P_q(0)}\right)
=\frac{A^2}{1+A^2}\frac{B}{4+B},$$

where $|q|\le A$, the nonnegative braking measure has mass $B$, and each ratio compares the same material before and after loading. For a fixed half-cell material and an additional density cap, we give the unique central saturated interval, its exact power, and an explicit finite-cap penalty. Adjoint reciprocity, sector comparison, spectral calculus, gyrator inversion, and optimal-potential design are established tools and are attributed accordingly. The finite-port theorem permits all coupled positive-semidefinite loads; the local continuum theorem and the capped slab design have narrower, explicitly stated physical scopes. The earlier exact stationary-obstacle results and proofs are retained in full at the end.

## Problem, contribution, and relation to prior work

An odd constitutive coefficient performs no local work, but it changes the velocity that the dissipative part must support. This invalidates a direct transfer of the usual minimum-dissipation argument from a reciprocal fluid to a general nonreciprocal one. It does not mean that every stationary obstacle, or every passive damper, lowers power. A useful classification must specify the driving protocol, the load class, the material held fixed, and whether the new element's own dissipation has been included.

The retained results concern stationary no-slip obstacles in velocity-driven, layered three-dimensional Stokes flow. They give the sharp sector ceiling, smooth finite-thickness examples, the full interval criterion for one moving wall, and the fixed-position optimum. The present extensions address two different remaining questions. First, which measurable port data characterize monotonicity under **every** positive-semidefinite loading sequence? Second, when a selective load really is local in a continuum fluid, what power reduction can finite total friction and a finite density cap purchase? A selective load is not automatically a no-slip obstacle.

The finite-port classification is the main abstract statement. Its hypotheses are an energy Hilbert space, a bounded skew form, and a surjective variation-to-port map. No boundary-response rank hypothesis is imposed. Relative-to-baseline improvement and every-step monotonicity are separate logical properties. The two-step witness and its quadratic small-load coefficient quantify that distinction. The local two-layer classification turns these quantifiers into a physically specified load cone: equal complex stiffness magnitudes guarantee baseline decrease, while order decrease additionally requires conjugate stiffnesses, apart from the identical-layer zero-response case. Its positive-thickness estimate establishes robustness without claiming that the conservative thickness and peak-friction bound are practically optimized. The resource result optimizes both admissible material profiles and brake measures, rather than optimizing brake location only for one preselected material. Its fixed-material capped realization supplies an explicit design and a checkable concentration cost, using an established optimal-potential argument.

The following comparisons delimit these statements. They do not establish global priority.

| Prior result | Structure already available | Scope retained for the present comparison |
|---|---|---|
| Hosaka, Golestanian and Vilfan [P04] | Lorentz reciprocity with reversed odd viscosity | Forward/adjoint formulas are tools; the candidate extension is an all-load order classification. |
| Meissner-Oszer, Cichocki and Everts [P03] | Uniqueness and a same-geometry dissipation comparison for chiral Stokes flow | Loading and changing the admissible velocity space require a separate statement. |
| Tellegen [P09] | Gyrator load inversion | A single decreasing rational load curve is not a new network mechanism. |
| Milton [P10] | Non-self-adjoint variational methods and matrix spectral representations | The parity reduction identifies a physical total-power observable; the spectral calculus is standard. |
| Buttazzo, Gerolin, Ruffini and Velichkov [P14] | Central Dirac optimum for an interval point-source potential problem | The fixed-material point-brake optimum is a corresponding specialization, not a new optimization principle. |
| Henrot and Maillot [P15] | Bounded potential, resource constraint, and squared-state threshold design | The central capped interval uses this established structure after an explicit fluid reduction. |
| Maire and Pagonabarraga [P19] | Odd Darcy response, friction-enhanced transport, and dissipation including wall friction | Their pressure-driven porous geometry differs from our imposed-velocity selective brake and all-PSD port theorem. |

The 2026 odd-Darcy preprint [P19] is especially close physically. Its equation (11) already exhibits enhanced longitudinal permeability when friction is increased in an appropriate odd-viscosity regime; its supplemental power balance includes both bulk and wall friction. Accordingly, neither friction-enhanced odd transport nor inclusion of frictional dissipation is claimed here as a first observation. The new statements must instead stand on their exact quantifiers and the joint resource frontier.

For the fixed half-cell material, let $G_\rho$ be the center diagonal Green value of $-c\,d^2/dz^2+\rho$ with zero endpoint conditions, where $c=1+A^2$. The transverse elimination below yields

$$P_\rho=1+\frac{4A^2G_\rho}{1-4A^2G_\rho}.$$

The denominator is positive. Thus ordering the fluid power is equivalent to ordering the classical center-source compliance. This explicit map prevents the finite-cap optimizer from being mistaken for a new general variational principle. In contrast, the joint material-and-mass theorem must also bound all admissible $q$ with their own unloaded denominators.

Two precise literature questions remain open in this comparison. Smith's original nonreciprocal sensitivity paper [P20] was not obtained. For Cel [P21], the publisher-provided first-page preview confirms work on input-power derivatives and a nonmonotone nonreciprocal resistance example. The equivalence conditions announced in that abstract concern classes of circuit well-posedness; the abstract alone does not identify them with our all-PSD loading-order criterion. The remaining original text was not obtained, so an equivalent theorem has not been excluded. Likewise, the strong-field Hall-composite works [P06,P07] have not been excluded as equivalents of the retained layered optimization. These are concrete unresolved comparisons, not evidence of novelty. The cited primary texts that were obtained were read at the sections recorded in the source inventory; access to a text is not a claim that every theorem in it was audited.

## Conventions and scope

All vector spaces are real unless a retained layered formula explicitly uses complex notation. Matrix order is the Loewner order on symmetric matrices. The finite-port load class includes coupled loads, not only independent diagonal resistances; conclusions about this entire cone cannot be inferred from diagonal tests alone. An adjoint response reverses the skew part while preserving the drive. Total input power always contains the energy dissipated by a soft load. A hard stationary constraint has zero velocity at its port and therefore performs no work there.

The continuum claims assume incompressible zero-Reynolds-number flow, the stated uniformly coercive even viscosity, fixed constitutive state, and prescribed velocity driving. They do not quantify the energy used to maintain an active odd-viscous state. Local realization is proved for translation-invariant extrusions, and is not asserted for arbitrary three-dimensional local obstacles. The material optimization is joint only in the measure-budget theorem; under a finite density cap the material is the fixed half-cell profile. No experimental or formal proof-assistant validation is asserted.

# Passive port loads in a skew viscous system

## Energy space, boundary drive, and port mobility

Let $\mathcal H$ be a real Hilbert space with inner product
$\langle\cdot,\cdot\rangle$. The norm represents the dissipative energy.
Let $V\subset\mathcal H$ be a closed subspace of zero-boundary variations,
and let $K:\mathcal H\to\mathcal H$ be bounded and skew-adjoint. Define
$$
 \mathcal A(x,y)=\langle x,y\rangle+\langle Kx,y\rangle,
 \qquad D(x)=\|x\|^2.                                             \tag{P1}
$$
Fix a nonzero boundary drive and use its minimum-energy lift
$g\in V^\perp$. The unconstrained velocity $u\in g+V$ and its
adjoint velocity $u^\dagger\in g+V$ satisfy
$$
 \mathcal A(u,v)=0,\qquad \mathcal A(v,u^\dagger)=0
 \quad(v\in V).                                                  \tag{P2}
$$
The adjoint problem reverses $K$ and retains the same boundary data. Put
$$
 K_V=P_VK|_V,\qquad B=I_V+K_V.                                    \tag{P3}
$$
Both $B$ and $B^*$ are invertible. One elementary proof uses
$\langle Bv,v\rangle=\|v\|^2$, which gives $\|Bv\|\ge\|v\|$.
Thus $B$ is injective with closed range. The orthogonal complement of its
range is $\ker B^*=\{0\}$, because $B^*$ satisfies the same estimate.
Its range is therefore all of $V$. This also gives the usual bounded
inverse estimate. The same argument applies after adding any bounded
self-adjoint nonnegative operator.

There are $k\ge1$ linear ports, described by a bounded map
$C:\mathcal H\to\mathbb R^k$. Assume its restriction
$C_V=C|_V$ is onto. This assumption ensures that every original boundary
drive has a lift $z\in g+V$ with $Cz=0$. Define the unloaded port
responses and port mobility by
$$
 a=Cu,\qquad b=Cu^\dagger,\qquad M=C_VB^{-1}C_V^*.                \tag{P4}
$$
The matrix $M$ need not be symmetric. It is strictly accretive: its
symmetric part is positive definite. Indeed, for $h\in V$, writing
$y=B^{-1}h$ gives
$$
 \langle h,B^{-1}h\rangle=\|B^{-1}h\|^2
 \ge\frac{\|h\|^2}{1+\|K_V\|^2}.                               \tag{P5}
$$
The last inequality follows from
$\|By\|^2=\|y\|^2+\|K_Vy\|^2$.
Since $C_V$ is onto, $C_V^*$ is injective on the finite-dimensional
space $\mathbb R^k$ and is bounded below. Applying (P5) to $C_V^*q$
proves $q^TMq\ge m\|q\|^2$ for some $m>0$. In particular $M$
is invertible.

These hypotheses describe the energy and linear constraint structure.
A chosen map $C$ may represent a distributed or selectively coupled
port. An arbitrary such map is not automatically the trace of velocity on
a local solid no-slip obstacle. That geometric realization is a separate
requirement when interpreting the theorems as fluid devices.

## Exact soft-load and hard-constraint identities

A passive port load is a real symmetric matrix $R\succeq0$. The loaded
velocity $u_R\in g+V$ is the unique solution of
$$
 \mathcal A(u_R,v)+(Cu_R)^TRCv=0\quad(v\in V).                    \tag{P6}
$$
Existence and uniqueness follow from the invertibility of
$B+C_V^*RC_V$, whose symmetric part is bounded below by the identity.
The total boundary input is
$$
 P(R)=\|u_R\|^2+(Cu_R)^TRCu_R.                                   \tag{P7}
$$
The second term is the new load's own dissipation. Omitting it would change
the optimization problem. The power is independent of which lift is used
to evaluate boundary work: for every $z\in g+V$, equation (P6), tested
against $u_R-z$, gives
$$
 P(R)=\mathcal A(u_R,z)+(Cu_R)^TRCz.                              \tag{P8}
$$
**Theorem P1 (exact passive-load response).** For every symmetric
$R\succeq0$,
$$
 \begin{aligned}
 a_R:=Cu_R&=(I+MR)^{-1}a,\\
 b_R:=Cu_R^\dagger&=(I+M^TR)^{-1}b,\\
 P(R)-P(0)&=b^TR(I+MR)^{-1}a. 
 \end{aligned}                                                   \tag{P9}
$$
Here $u_R^\dagger$ is the loaded adjoint velocity with $-K$ and the
same $R$. For a symmetric load direction $H$, wherever the perturbed
load is admissible,
$$
 \frac{d}{ds}P(R+sH)\bigg|_{s=0}=b_R^THa_R.                     \tag{P10}
$$
At a boundary point of the positive-semidefinite cone, (P10) is understood
as a right derivative for $H\succeq0$.

*Proof.* If $(I+MR)v=0$, multiply by $v^TR$. Then
$v^TRv=-(Rv)^TM(Rv)$. The left side is nonnegative, while accretivity
forces the right side to be strictly negative unless $Rv=0$. Hence
$Rv=0$ and then $v=0$, proving invertibility.

Let $d=u_R-u\in V$. Subtracting the unloaded and loaded equations gives
$$
 Bd=-C_V^*R a_R.
$$
Apply $C_VB^{-1}$:
$a_R-a=-MRa_R$, which proves the first identity in (P9). Reversing
$K$ replaces $B^{-1}$ by $B^{-*}$, so the corresponding mobility
is $M^T$. This proves the second identity.

Choose a common feasible lift $z\in g+V$ with $Cz=0$. Equation
(P8) gives $P(R)-P(0)=\mathcal A(d,z)$. Adjoint stationarity yields
$\mathcal A(d,u^\dagger)=0$. Since $z-u^\dagger\in V$, the
equation for $d$ gives
$$
 \begin{aligned}
 P(R)-P(0)
 &=\mathcal A(d,z-u^\dagger)\\
 &=-(Ra_R)^TC(z-u^\dagger)
   =b^TRa_R.
 \end{aligned}
$$
This proves the power identity with the load's dissipation included.

Finally set $Z(R)=R(I+MR)^{-1}=(I+RM)^{-1}R$. Differentiating the
inverse and using the product rule gives
$$
 dZ[R](H)=(I+RM)^{-1}H(I+MR)^{-1}.
$$
Inserting $a,b$ proves (P10). The inverse is differentiable in an open
matrix neighborhood of every admissible $R$, because its determinant is
nonzero there. $\square$

The corresponding stationary hard constraint is $Cw=0$. It permits
variations only in $W=\ker C_V$, and it does no constraint work.

**Theorem P2 (exact hard-constraint response).** The unique constrained
velocity satisfies
$$
 \begin{aligned}
 w&=u-B^{-1}C_V^*M^{-1}a,\\
 D(w)-D(u)&=b^TM^{-1}a.
 \end{aligned}                                                   \tag{P11}
$$
Moreover, $u_{tI}\to w$ in the energy norm and $P(tI)\to D(w)$
as $t\to\infty$.

*Proof.* Put $\lambda=M^{-1}a$ and
$d=-B^{-1}C_V^*\lambda$. Then $C(u+d)=a-M\lambda=0$.
For every $v\in W$,
$\mathcal A(d,v)=-\lambda^TC_Vv=0$; hence $u+d$ solves the
constrained weak equation. The energy estimate proves uniqueness.

Choose $z\in g+V$ with $Cz=0$. Since $w-z\in W$ and
$u-z\in V$,
$D(w)-D(u)=\mathcal A(d,z)$. Subtracting the adjoint stationary
identity and testing the correction equation against $z-u^\dagger$
gives $\mathcal A(d,z)=\lambda^Tb$, as claimed.

For the soft limit,
$t(I+tM)^{-1}=(t^{-1}I+M)^{-1}\to M^{-1}$.
The explicit correction in the proof of Theorem P1 therefore converges to
the one in (P11). Also $a_{tI}=O(t^{-1})$, so
$t\|a_{tI}\|^2\to0$. Equation (P7) gives the power limit.
$\square$

The update formulas use standard elimination and adjoint energy identities.
Their consequences below concern when these updates preserve monotonicity
for every passive load and every loading order.

## Complete classification of passive loading monotonicity

For a fixed boundary drive, distinguish two properties:
$$
 \begin{array}{ll}
 \text{baseline decrease:}&P(R)\le P(0)\quad\text{for every }R\succeq0,\\[1mm]
 \text{order decrease:}&P(R_2)\le P(R_1)
                \quad\text{whenever }0\preceq R_1\preceq R_2.
 \end{array}                                                       \tag{P12}
$$
The second is stronger: it asks whether further damping can undo part of
the gain obtained from an earlier passive load.

**Theorem P3 (one-drive classification, without a rank assumption).**
For the fixed drive, baseline decrease holds if and only if
$a=0$, $b=0$, or
$$
 b=-\lambda a\quad\text{for some }\lambda>0.                     \tag{P13}
$$
Order decrease holds if and only if $a=0$, $b=0$, or (P13) holds
and
$$
 M=M^T.                                                          \tag{P14}
$$
In the zero-response cases, $P(R)=P(0)$ for every load, whether or not
$M$ is symmetric. When (P13) holds, the baseline decrease for a specified
load is strict exactly when $Ra\ne0$.

*Proof of baseline necessity.* For every $z\in\mathbb R^k$, the
right derivative at zero along $R=tzz^T$ is
$(z^Ta)(z^Tb)$. It must be nonpositive. If $a,b$ are independent,
there is a $z$ with $z^Ta=z^Tb=1$, a contradiction. If both are
nonzero and proportional, the proportionality coefficient must be
negative. This gives precisely (P13).

*Proof of baseline sufficiency and strictness.* The zero cases follow from
(P9). Suppose $b=-\lambda a$, $\lambda>0$, and put
$x=(I+MR)^{-1}a$. Since $a=x+MRx$,
$$
 a^TRx=x^TRx+(Rx)^TM(Rx)\ge0.                                    \tag{P15}
$$
Thus $P(R)-P(0)=-\lambda a^TRx\le0$. Equality in (P15) forces
$Rx=0$, whence $x=a$ and $Ra=0$. The converse is immediate.

*Proof of order sufficiency.* If $M$ is symmetric, (P13) implies
$b_R=-\lambda a_R$ at every load. Therefore (P10) is
$-\lambda a_R^THa_R\le0$ for every $H\succeq0$.
Integrate along the line segment from $R_1$ to $R_2$.

*Proof of order necessity.* Baseline necessity already gives (P13) unless
one response is zero. Fix $z$ with $z^Ta\ne0$, and preload the
system with $R=tzz^T$, $t\ge0$. Define
$$
 c(t)=\frac{t z^Ta}{1+t z^TMz}.
$$
Accretivity makes the denominator positive. Sherman--Morrison applied to
(P9) gives
$$
 a_t=a-c(t)Mz,\qquad
 b_t=-\lambda\{a-c(t)M^Tz\}.                                    \tag{P16}
$$
For vectors $p,q\in\mathbb R^k$, write
$p\wedge q=pq^T-qp^T$; this antisymmetric matrix vanishes precisely
when the two vectors are linearly dependent. At this preload, order
decrease requires a nonpositive derivative for
every further rank-one positive-semidefinite increment. The same elementary
argument as at zero implies that the two vectors
$a-cMz$ and $a-cM^Tz$ are positively collinear or one is zero.
In either event their exterior product vanishes:
$$
 0=(a-cMz)\wedge(a-cM^Tz)
   =c\,a\wedge(M-M^T)z+c^2(Mz)\wedge(M^Tz).                     \tag{P17}
$$
Because $z^Ta\ne0$, the function $c(t)$ traverses a nontrivial
interval. Every coefficient of the polynomial in (P17) is therefore zero.
In particular $a\wedge(M-M^T)z=0$. The set of such $z$ is dense,
so continuity extends this identity to every $z$.

Let $D=M-M^T$. Its image lies in $\operatorname{span}\{a\}$.
Since $D$ is real skew-symmetric, $Da$ is both proportional and
orthogonal to $a$, so $Da=0$. If $Dz=\alpha a$, then
$$
 \alpha\|a\|^2=\langle Dz,a\rangle=-\langle z,Da\rangle=0.
$$
Thus $D=0$, proving (P14). For $k=1$, (P14) is automatic.
$\square$

The theorem quantifies over the entire cone of symmetric
positive-semidefinite port loads. Restricting the allowable loads to a
single prescribed direction, diagonal matrices, or particular local stresses
changes the necessity question and is not covered by substituting those
classes silently.

The sign-reversed statement also holds: baseline *increase* for every
load is equivalent to a zero response or $b=\lambda a$,
$\lambda>0$; increase for every ordered pair of loads additionally
requires $M=M^T$, except in the zero cases. The proof is the same with
the inequalities reversed.

### A family of boundary protocols

Let $\mathcal G$ be a real vector space of boundary protocols, with
linear lifts and fixed ports. The unloaded responses are linear maps
$T_+,T_-:\mathcal G\to\mathbb R^k$, so that
$a=T_+g$, $b=T_-g$.

**Theorem P4 (all-drive classification).** Baseline decrease for every
drive and every load holds if and only if one of $T_+,T_-$ is zero, or
$$
 T_-=-\lambda T_+\quad\text{for one common }\lambda>0.            \tag{P18}
$$
Order decrease for every drive and every ordered pair of loads holds if
and only if one response map is zero, or (P18) holds and $M=M^T$.
There is no full-row-rank hypothesis on either response map.

*Proof.* Suppose $T_+\ne0$. If $h\in\ker T_+$, choose $v$
with $T_+v\ne0$. Theorem P3 applied to $v+th$, for every real
$t$, requires
$T_-v+tT_-h$ to remain in the single closed ray opposite to
$T_+v$. This forces $T_-h=0$. Thus $T_-$ factors through
$T_+$, defining a linear map $L$ on $\operatorname{ran}T_+$.

The map $L$ sends every vector in its domain to a nonpositive multiple
of itself. If that domain is one-dimensional the multiplier is already
constant. Otherwise, applying linearity to two independent vectors and
their sum shows that their multipliers agree. Comparing any other vector
to one independent of it proves $L=-\lambda I$ on the whole range,
with $\lambda\ge0$. The case $\lambda=0$ is $T_-=0$; otherwise
(P18) holds. Conversely, (P18) gives baseline decrease by Theorem P3.

For order decrease, if both maps are nonzero then (P18) supplies a drive
with both responses nonzero. The one-drive necessity forces $M=M^T$.
Sufficiency again follows drive by drive. $\square$

## A two-step witness when port reciprocity fails

The necessity proof gives a constructive way to reveal the distinction
between baseline and order decrease.

**Theorem P5 (two rank-one loads expose nonreciprocal order failure).**
Suppose $b=-\lambda a$, with $a\ne0$, $\lambda>0$, and
$D=M-M^T\ne0$. Then a rank-one preload followed by a sufficiently
small rank-one increment increases total power on the second step. More
precisely, there is a $z$ with
$$
 z^Ta\ne0,\qquad w=P_{a^\perp}Dz\ne0,                            \tag{P19}
$$
such that, after $R_t=tzz^T$,
$$
 \max_{H\succeq0,\ \operatorname{tr}H=1}
 \frac{d}{ds}P(R_t+sH)\bigg|_{s=0}
 =\frac\lambda4(z^Ta)^2\|w\|^2t^2+O(t^3)>0                     \tag{P20}
$$
for every sufficiently small positive $t$. The maximizing $H$ can
be rank one. The trace normalization uses the stated Euclidean port
coordinates.

*Proof.* If no $z$ satisfied (P19), continuity would force
$\operatorname{ran}D\subset\operatorname{span}\{a\}$, and the
skew-symmetry argument in Theorem P3 would give $D=0$. Choose such a
$z$, and put
$$
 p_t=a-c(t)Mz,\qquad q_t=a-c(t)M^Tz.
$$
By (P16), the derivative in direction $H$ is
$-\lambda q_t^THp_t$. A positive-semidefinite unit-trace matrix
maximizes this expression by concentrating on a top eigenvector of
$-\lambda\operatorname{sym}(p_tq_t^T)$. The two possibly nonzero
eigenvalues of $\operatorname{sym}(pq^T)$ are
$(p\cdot q\pm\|p\|\|q\|)/2$. Hence the maximum is exactly
$$
 \frac\lambda2\bigl(\|p_t\|\|q_t\|-p_t\cdot q_t\bigr).         \tag{P21}
$$
For small $t$, both vectors are nonzero. Since
$p_t-q_t=-c(t)Dz$, their Gram determinant has expansion
$$
 \|p_t\|^2\|q_t\|^2-(p_t\cdot q_t)^2
 =c(t)^2\|a\|^2\|w\|^2+O(c(t)^3).
$$
Divide this identity by
$\|p_t\|\|q_t\|+p_t\cdot q_t=2\|a\|^2+O(c(t))$, and use
$c(t)=t z^Ta+O(t^2)$. This yields (P20).

A corresponding maximizing unit vector is proportional to
$p_t/\|p_t\|-q_t/\|q_t\|$. Its outer product is a rank-one load
direction with strictly positive derivative. Continuity of the derivative
then supplies a positive finite increment with increased power.
$\square$

### An exact minimal two-port example

Take $\mathcal H=\mathbb R^3$, with the Euclidean energy,
$V=\operatorname{span}\{e_1,e_2\}$, $g=e_0$, and
$$
 K=\begin{pmatrix}
 0&2&0\\-2&0&1\\0&-1&0
 \end{pmatrix},
 \qquad C(x_0,x_1,x_2)=(x_1,x_2-x_0).                            \tag{P22}
$$
Direct solution of (P2) gives
$$
 u=(1,1,1),\quad u^\dagger=(1,-1,1),\quad
 a=(1,0),\quad b=(-1,0),\quad
 M=\tfrac12\begin{pmatrix}1&-1\\1&1\end{pmatrix}.                \tag{P23}
$$
The mobility is accretive and nonsymmetric, and it is obtained from the
specified energy/skew system. For
$R_1=\operatorname{diag}(2,0)$ and
$R_2=\operatorname{diag}(2,2)$, equation (P9) gives
$$
 P(0)=3,\qquad P(R_1)=2,\qquad P(R_2)=\frac{11}{5}.              \tag{P24}
$$
Both passive loads improve on the unloaded system. Nevertheless, adding
the second brake raises the total input by exactly $1/5$. Since a
one-port mobility is a scalar and is therefore symmetric, two ports are
minimal for order failure when every load has baseline decrease. This is
a linear passive-port realization; it does not assert a local fluid
implementation of the matrices in (P22).

The mechanism persists in a parametric port family. For
$$
 M=\begin{pmatrix}m&-n\\n&m\end{pmatrix},\quad m>0,
 \quad a=e_1,\quad b=-e_1,\quad R=\operatorname{diag}(r,s),
$$
one has
$$
 P(R)-P(0)=
 -\frac{r(1+ms)}{(1+mr)(1+ms)+n^2rs}.                            \tag{P25}
$$
For $n\ne0$, $r,s>0$, the second-brake increment is
$$
 P(\operatorname{diag}(r,s))-P(\operatorname{diag}(r,0))
 =\frac{n^2r^2s}
 {(1+mr)\{(1+mr)(1+ms)+n^2rs\}}>0.                              \tag{P26}
$$
The explicit realization (P22) is the case $m=n=1/2$, $r=s=2$.
No realization claim is needed for other parameters in the port-level
identity (P25).

## Drive-space diagnosis for hard constraints

The hard-constraint identity also gives finite response tests for a chosen
geometry and set of boundary protocols. Let $\mathcal G$ now be a
finite-dimensional real Hilbert space and write the unloaded responses as
$T_+g$, $T_-g$. The symmetric power-change matrix is
$$
 H_C=\operatorname{sym}(T_-^*M^{-1}T_+),\qquad
 D(w(g))-D(u(g))=\langle g,H_Cg\rangle.                           \tag{P27}
$$
Thus a selected hard constraint is nondecreasing for every drive exactly
when $H_C\succeq0$.

**Theorem P6 (one-port spectral test).** For $k=1$, write
$T_+g=\langle a_0,g\rangle$,
$T_-g=\langle b_0,g\rangle$, and $M=\mu>0$. Then
$$
 H_C=\frac{a_0b_0^*+b_0a_0^*}{2\mu}.                            \tag{P28}
$$
All drives have nonnegative change exactly when either response is zero,
or $b_0=\gamma a_0$ for $\gamma\ge0$. Otherwise the strictly
decreasing drives form a nonempty open cone. The two candidate nonzero
eigenvalues are
$$
 \lambda_\pm=
 \frac{a_0\cdot b_0\pm\|a_0\|\|b_0\|}{2\mu}.                 \tag{P29}
$$
When the vectors are independent, both eigenvalues occur, with opposite
signs. When they are dependent, a displayed zero value need not represent
an additional dimension. If $\lambda_-<0$, a most decreasing unit
drive is proportional to
$a_0/\|a_0\|-b_0/\|b_0\|$.

*Proof.* The quadratic form is
$\langle a_0,g\rangle\langle b_0,g\rangle/\mu$.
Independent response functionals can take the pair of values $(1,-1)$,
giving strict negativity and, by continuity, an open cone. The dependent
and zero cases give the stated sign classification directly.

The range of $H_C$ lies in $\operatorname{span}\{a_0,b_0\}$.
For nonzero vectors, their normalized sum and difference are orthogonal
eigenvectors with eigenvalues (P29), whenever those sum and difference
vectors are nonzero. The remaining cases follow by substitution.
$\square$

If the original power is $\langle g,Qg\rangle$ with $Q$ positive
definite, replace $a_0,b_0$ in (P29) by
$Q^{-1/2}a_0,Q^{-1/2}b_0$ to obtain the exact generalized Rayleigh
quotient. In particular the largest available fractional saving, allowing
no intervention as a zero-saving option, is
$$
 \frac{\|Q^{-1/2}a_0\|\|Q^{-1/2}b_0\|
                -a_0^TQ^{-1}b_0}{2\mu}.                         \tag{P30}
$$
The zero option matters in a one-dimensional drive space when the only
actual power-change eigenvalue is positive.

**Theorem P7 (sharp inertia restriction).** With $k$ scalar ports,
$H_C$ has at most $k$ strictly positive and at most $k$ strictly
negative eigenvalues. Both numbers can be $k$ simultaneously.

*Proof.* A strictly negative subspace cannot contain a nonzero vector in
$\ker T_+$, because its quadratic form in (P27) would vanish. Thus
$T_+$ is injective on such a subspace, whose dimension is consequently
at most $k$. The same argument applies to a strictly positive subspace.

For sharpness, let
$\mathcal G=\mathbb R^k\oplus\mathbb R^k$, with drive $(s,t)$,
and let $V=\mathbb R^k$ with internal coordinate $x$. Use the
Euclidean energy on $\mathcal H=\mathcal G\oplus V$. Let
$$
 K(s,t,x)=(0,-\kappa x,\kappa t),\qquad
 C(s,t,x)=s+x,\quad \kappa\ne0.                                  \tag{P31}
$$
This $K$ is skew-adjoint and has norm $|\kappa|$. The unloaded,
adjoint, and hard-constrained velocities are
$$
 u=(s,t,-\kappa t),\qquad
 u^\dagger=(s,t,\kappa t),\qquad w=(s,t,-s),\qquad M=I_k.
$$
Therefore
$$
 D(w)-D(u)=\|s\|^2-\kappa^2\|t\|^2.                            \tag{P32}
$$
There are exactly $k$ positive and $k$ negative directions. When
$s=0$, $t\ne0$, the fractional saving is
$\kappa^2/(1+\kappa^2)$, attaining the general sector bound.
$\square$

The response matrices in these tests are quantities of the fixed original
and adjoint systems. Their use presumes access to the adjoint response,
either through a solve or through an appropriately reversed constitutive
experiment; it is not an inference guarantee from uncalibrated noisy
measurements. The sharp constructions specify passive linear systems,
whereas local continuum realizations require the additional geometric and
constitutive arguments supplied for the fluid classes under consideration.

# A local fluid realization of loading-order failure

The finite-port theorem concerns a large abstract load cone. We next realize its distinction in the same local continuum model as the retained obstacle results. Both stages act at the same stationary interface; the added loads are ordinary nonnegative directional friction, and their own dissipation is included.

Take $\Omega=\mathbb T^2\times(0,1)$ with unit horizontal area. Prescribe lower-wall velocity $e_x$ and upper-wall velocity $-e_x$. The two half-layers have constant positive even viscosities $\eta_1,\eta_2$ and real odd ratios $q_1,q_2$, with the retained constitutive tensor. Put

$$k_j=2\eta_j(1+iq_j),\qquad j=1,2. \tag{L1}$$

Thus $\operatorname{Re}k_j>0$. At $z=1/2$ impose a continuous in-plane velocity $w$ and a local stationary friction sheet with traction $-Rw$, where the constant real symmetric matrix $R\succeq0$ acts on $(u_x,u_y)$. It has no normal traction work and does not impose an axial no-slip condition. Uniqueness and horizontal translation invariance reduce the full weak problem to this shear solution. We identify real planar vectors with complex numbers; multiplication by $m+in$ means the real matrix $mI+nJ$, $J(x,y)=(-y,x)$.

**Theorem L1 (complete local two-layer classification).** For the entire class of constant local sheet matrices $R\succeq0$, define baseline and order decrease as in (P12). The unloaded port responses and mobility are

$$a=\frac{k_1-k_2}{k_1+k_2},\qquad b=\overline a,
\qquad M\ \longleftrightarrow\ \frac1{k_1+k_2}. \tag{L2}$$

If $k_1=k_2$, every sheet leaves the power unchanged. Otherwise, baseline decrease holds exactly when $|k_1|=|k_2|$, and order decrease holds exactly when

$$|k_1|=|k_2|\quad\hbox{and}\quad\operatorname{Im}(k_1+k_2)=0. \tag{L3}$$

In particular, let $|k_1|=|k_2|$, $k_1\ne k_2$, and $\operatorname{Im}(k_1+k_2)\ne0$. Write $a=i\alpha$ with real $\alpha\ne0$ and $(k_1+k_2)^{-1}=m+in$, so $m>0$, $n\ne0$. For every $r,s>0$, take

$$R_1=\operatorname{diag}(0,r),\qquad R_2=\operatorname{diag}(s,r).$$

Then both powers are below the unloaded power, but the second load raises the power by the exact amount

$$P(R_2)-P(R_1)
=\frac{\alpha^2 n^2 r^2s}{(1+mr)\{(1+mr)(1+ms)+n^2rs\}}>0. \tag{L4}$$

Thus independent transverse and axial local brakes already witness failure; a nonlocal coupled device is unnecessary. The increment remains positive when both $r$ and $s$ are arbitrarily small, although it then tends to zero.

**Proof.** The half-layer tractions give

$$(K_1+K_2+R)w=(K_1-K_2)e_x,$$

where $K_j$ is multiplication by $k_j$. Their positive symmetric parts give a unique interface solution and a coercive weak solution. The corresponding exact power is

$$P(R)=(\operatorname{Re}k_1)|w-e_x|^2
+(\operatorname{Re}k_2)|w+e_x|^2+w^TRw. \tag{L5}$$

It equals the work of both moving outer walls. Taking $R=0$ gives $a$ in (L2), and reversing the odd coefficients conjugates the equation, giving $b$. A force at the interface changes its velocity by $(K_1+K_2)^{-1}$ times that force, giving $M$. The interface trace of a zero-wall planar shear can be any vector, so the onto-port hypothesis of Theorem P3 holds.

If $a\ne0$, the relation $\overline a=-\lambda a$ with $\lambda>0$ forces $\lambda=1$ and $\operatorname{Re}a=0$. Direct multiplication by the conjugate denominator gives

$$\operatorname{Re}a=\frac{|k_1|^2-|k_2|^2}{|k_1+k_2|^2}.$$

Also $M=M^T$ exactly when $n=0$, equivalently when $\operatorname{Im}(k_1+k_2)=0$. Theorem P3 proves the classification, including the zero-response branch. In the nontrivial equal-modulus case, matrix inversion gives

$$P(\operatorname{diag}(s,r))-P(0)
=-\frac{\alpha^2r(1+ms)}{(1+mr)(1+ms)+n^2rs}. \tag{L6}$$

Subtract its value at $s=0$ to obtain (L4). The signs and all denominators are explicit. This proves the claimed effect in the stated local loading class. $\square$

The classification is a consequence of the abstract rigidity theorem and classical layered traction algebra. Its role is to establish a local physical consequence of the all-load quantifiers, rather than to claim a new mixing law or the first nonmonotone nonreciprocal network.

## Rational parameters and a finite-thickness lower bound

Choose

$$\eta_1=\frac32,\quad q_1=\frac43,\qquad
\eta_2=\frac52,\quad q_2=0. \tag{L7}$$

Then $k_1=3+4i$, $k_2=5$, $a=i/2$, and $M$ is multiplication by $1/10-i/20$. For $R_1=\operatorname{diag}(0,10)$ and $R_2=\operatorname{diag}(10,10)$, the interface velocities are

$$w_0=(0,1/2),\qquad w_1=(-1/8,1/4),\qquad
w_2=(-1/17,4/17). \tag{L8}$$

Using (L5) gives

$$P(0)=10,\qquad P(R_1)=\frac{35}{4},\qquad
P(R_2)=\frac{150}{17},\qquad
P(R_2)-P(R_1)=\frac5{68}. \tag{L9}$$

The last increase does not violate selective transverse monotonicity: the second brake also acts in the driven planar sector.

The sheet is an admissible singular interface. To show that its effect is not confined to zero thickness, let $h_\epsilon\ge0$ have integral one and support in $|z-1/2|\le\epsilon$. Replace sheet $R_j$ by the local volume force $-h_\epsilon(z)R_j(u_x,u_y)$, for $j=1,2$. A uniform band $h_\epsilon=(2\epsilon)^{-1}\mathbf1_{|z-1/2|<\epsilon}$ is one choice; a smooth compactly supported unit-mass bump is another. The material (L7) and both wall velocities stay the same at both stages.

**Theorem L2 (robust order failure with positive thickness).** For every $0<\epsilon\le10^{-8}$ and every such density, both volume-loaded total powers remain below 10, and

$$P_\epsilon(R_2)-P_\epsilon(R_1)\ge\frac5{136}>0. \tag{L10}$$

The peak friction of the uniform-band construction is finite, but very large for this conservative explicit thickness bound. This theorem establishes a mathematical positive-thickness realization, not a practical low-resource design.

**Proof.** Write $u_j$ for the sheet solution and $u_{\epsilon,j}$ for the volume solution, identifying each with its planar function on $(0,1)$. The complex coefficient $\eta(1+iq)$ has modulus $5/2$ on both halves and real part at least $3/2$. Formula (L9) therefore gives

$$\|u_j'\|_2<3,\qquad |u_j(1/2)|\le1/2,\qquad j=1,2.$$

Every zero-wall variation $v\in H^1_0(0,1;\mathbb R^2)$ satisfies $\|v\|_\infty\le\|v'\|_2/2$, and every $H^1$ function satisfies $|u(z)-u(1/2)|\le\sqrt\epsilon\,\|u'\|_2$ on the band. Since $\|R_j\|=10$ and $h_\epsilon$ has mass one, the difference between volume and sheet bilinear forms, evaluated on $(u_j,v)$, is at most

$$10\sqrt\epsilon\left(\frac12\|u_j'\|_2+|u_j(1/2)|\right)\|v'\|_2
\le20\sqrt\epsilon\,\|v'\|_2.$$

Subtract the two weak equations and test with $d_j=u_{\epsilon,j}-u_j$. Uniform coercivity yields

$$\|d_j'\|_2\le\frac{40}{3}\sqrt\epsilon. \tag{L11}$$

Use the common boundary lift $g(z)=(1-2z)e_x$. It vanishes at the sheet, $\|g'\|_2=2$, and $|g(z)|\le2\epsilon$ on the band. Testing boundary work against this lift, while retaining volume friction, gives

$$|P_\epsilon(R_j)-P(R_j)|
\le5\|d_j'\|_2
+20\epsilon\left(\frac12+3\sqrt\epsilon+\frac12\|d_j'\|_2\right).$$

By (L11) this is at most

$$\frac{200}{3}\sqrt\epsilon+10\epsilon+200\epsilon^{3/2}
\le100\sqrt\epsilon\quad(\epsilon\le1/16). \tag{L12}$$

For $\epsilon\le10^{-8}$ each error is at most $1/100$. Both powers are thus still below 10, and the difference is at least $5/68-1/50>5/136$, proving (L10). Existence, uniqueness, and horizontal translation invariance again justify the reduction from the full three-dimensional problem. The density may be smooth because the estimates use only its support and total mass. The material jump itself has not been smoothed in this assertion. $\square$

# Selective damping and its local continuum meaning

The finite-port results distinguish an improvement relative to the unloaded system from monotonic improvement along every loading sequence. We now identify a class in which the stronger property follows from the constitutive structure, and then solve a spatial resource-allocation problem. Dissipation in the added brake is included throughout.

## A chiral energy decomposition

Let the real energy Hilbert space split orthogonally as $H=X\oplus Y$, and let the closed zero-boundary variation space be $V=X_v\oplus Y$, with $X_v\subset X$ closed. The prescribed drive has its even-energy-minimizing lift $e\in X\cap X_v^\perp$. Let $b$ be bounded and skew, with $b(X,X)=b(Y,Y)=0$. Equivalently, the skew operator anticommutes with the isometric involution that is $+I$ on $X$ and $-I$ on $Y$. Assume the full-space sector bound

$$|b(h,k)|\le A\|h\|\|k\|. \tag{S1}$$

For a bounded self-adjoint $R\succeq0$ on $Y$ and a strength $t\ge0$, define $u_t\in e+V$ by

$$\langle u_t,v\rangle+b(u_t,v)+t\langle RP_Yu_t,P_Yv\rangle=0
\quad(v\in V). \tag{S2}$$

Its total input power is $P(t)=\|u_t\|^2+t\langle RP_Yu_t,P_Yu_t\rangle$. Bounded coercivity gives existence and uniqueness. Define $C:X_v\to Y$ and $f\in Y$ by $b(x,y)=\langle Cx,y\rangle$ and $b(e,y)=\langle f,y\rangle$.

**Theorem S1 (positive resolvent representation).** With $T=I+CC^*\succeq I$, the solution and its power are

$$y_t=-(T+tR)^{-1}f,\qquad x_t=C^*y_t,\qquad u_t=e+x_t+y_t,$$
$$P(t)=P_{\rm even}+\langle f,(T+tR)^{-1}f\rangle,
\qquad P_{\rm even}=\|e\|^2. \tag{S3}$$

For arbitrary bounded nonnegative operators $R_1\preceq R_2$ on $Y$, the corresponding powers satisfy $P(R_2)\le P(R_1)$; no commutation assumption is required.

**Proof.** Test (S2) with $\xi\in X_v$. Orthogonality and $b(y_t,\xi)=-\langle C\xi,y_t\rangle$ give $x_t=C^*y_t$. Testing with $\zeta\in Y$ gives $(I+CC^*+tR)y_t=-f$. The total energy is

$$\|e\|^2+\|C^*y_t\|^2+\|y_t\|^2+t\langle Ry_t,y_t\rangle
=\|e\|^2+\langle y_t,(T+tR)y_t\rangle,$$

which is (S3). For the ordering assertion, conjugate $R_2-R_1\succeq0$ by $(T+R_1)^{-1/2}$ and use $(I+S)^{-1}\preceq I$ for a positive operator $S$. This proves inverse ordering and the result. $\square$

**Theorem S2 (complete monotonicity, strictness, and residual power).** Put $z=T^{-1/2}f$ and $S=T^{-1/2}RT^{-1/2}$. There is a finite positive spectral measure $\mu_z$ on $[0,\|S\|]$ such that

$$P(t)-P_{\rm even}=\int\frac{d\mu_z(\lambda)}{1+t\lambda}. \tag{S4}$$

For every integer $n\ge0$,

$$(-1)^n\frac{d^n}{dt^n}(P(t)-P_{\rm even})
=n!\int\frac{\lambda^n\,d\mu_z(\lambda)}{(1+t\lambda)^{n+1}}\ge0. \tag{S5}$$

In particular $P'(t)=-\langle Ry_t,y_t\rangle$. It is strictly negative for every finite $t$ exactly when $RT^{-1}f\ne0$; otherwise the power is constant. Moreover,

$$\lim_{t\to\infty}P(t)=P_{\rm even}+\|P_{\ker S}z\|^2. \tag{S6}$$

If $R$ is injective the limit is $P_{\rm even}$. Injectivity alone supplies no uniform rate. If $R\succeq\rho I$ with $\rho>0$, then

$$0\le P(t)-P_{\rm even}
\le\frac{P(0)-P_{\rm even}}{1+t\rho/(1+A^2)}. \tag{S7}$$

**Proof.** Apply the spectral theorem to $S\succeq0$ and the identity $(T+tR)^{-1}=T^{-1/2}(I+tS)^{-1}T^{-1/2}$. Bounded spectral support justifies all displayed derivatives on compact nonnegative $t$ intervals. Strict decrease is equivalent to a nonzero spectral mass away from zero, which is equivalent to $Sz\ne0$, hence to $RT^{-1}f\ne0$. Differentiating the inverse directly gives the stated derivative. Dominated convergence proves (S6). If $R$ is injective then $S$ has zero kernel. Finally $\|C\|\le A$ gives $T\preceq(1+A^2)I$ and thus $S\succeq\rho(1+A^2)^{-1}I$, proving (S7). $\square$

The spectral theorem and positive-resolvent calculus are established tools. The role of (S3) is to identify when the **total physical input power**, including new friction, has that structure. A general nonreciprocal system need not have this parity split, as the two-port counterexample shows.

**Theorem S3 (sharp finite normalized brake strength).** If also $0\preceq R\preceq I$ and $P(0)>0$, then

$$0\le1-\frac{P(t)}{P(0)}
\le\frac{A^2}{1+A^2}\frac{t}{1+t}. \tag{S8}$$

The bound is attained for every $A\ge0,t\ge0$ within this class.

**Proof.** Since $T+tR\preceq(1+t)T$, (S3) gives $P(t)\ge P_{\rm even}+(P(0)-P_{\rm even})/(1+t)$. The sector estimate in the retained results gives $P(0)\le(1+A^2)P_{\rm even}$; substitution proves (S8). To attain it, use $X=\operatorname{span}\{e\}$, $X_v=\{0\}$, $Y=\mathbb R$, $\|e\|=1$, $b(e,y)=Ay$, and $R=I$. Then $P(t)=1+A^2/(1+t)$. Zero amplitude or zero strength gives zero saving. $\square$

## Local transverse friction in an arbitrary extruded cross-section

The abstract odd-sector brake is not automatically local in a general three-dimensional geometry. A spatial reflection pairs different points, and an ordinary pointwise friction law can act on both parity sectors. The following construction states a geometry in which locality is valid.

Let $D\subset\mathbb R^2_{x,z}$ be a bounded connected Lipschitz domain, possibly with holes, and let $\Omega=D\times\mathbb T_y$ have unit periodic length in $y$. Prescribe $y$-independent planar boundary velocity $(g_x,0,g_z)$ on the lateral boundary, with an $H^1$ divergence-free lift and enough no-slip boundary to give Korn coercivity. Coefficients are independent of $y$. There is no body force or pressure-drop driver. Begin with the original constitutive tensor (retained equation (2)), with measurable $\eta$ satisfying $0<\eta_-\le\eta(x,z)\le\eta_+<\infty$ almost everywhere and bounded $q(x,z)$, and add the local passive force $-t\rho(x,z)u_y e_y$, where $\rho$ is bounded and nonnegative.

**Theorem S4 (local damping theorem).** The full three-dimensional weak solution is $y$ independent. Its total boundary work, equal to fluid dissipation plus $t\int_\Omega\rho u_y^2$, satisfies (S3)--(S6). It decreases strictly with $t$ exactly when the unbraked transverse component has nonzero $\rho$-weighted energy. If $\rho>0$ almost everywhere, its limiting power is the power of the even fluid under the same boundary data. No odd-viscosity amplitude threshold is needed for this conclusion.

**Proof.** Translation in $y$ maps a solution to another solution with identical data. Uniqueness, obtained by testing the difference and using coercivity, makes the solution invariant under all translations. In the invariant subspace, write $u=(u_x,0,u_z)+(0,u_y,0)$. The planar part satisfies $\partial_xu_x+\partial_zu_z=0$; the transverse part is automatically divergence-free. The two strains are orthogonal under the isotropic even form. The specified odd tensor exchanges the $xz$ and $yz$ strain components and therefore couples only these two sectors. The transverse trace on $\partial D$ is zero. Poincare's inequality makes $\int\rho u_yv_y$ bounded on the transverse energy space. This is exactly the decomposition of Theorem S1. Testing the weak equation and applying the boundary-work identity includes the frictional term in the input power. Strictness and the limit follow from Theorem S2; $\rho>0$ almost everywhere makes the multiplication form injective. $\square$

The conclusion also holds for a uniformly positive bounded even viscosity tensor and a bounded odd tensor satisfying the following explicit parity conditions. On symmetric strain matrices let $\mathcal Q E=QEQ$ with $Q=\operatorname{diag}(1,-1,1)$. Require the even tensor to commute with $\mathcal Q$ and the odd tensor to anticommute with it, pointwise. The same strain decomposition and proof then apply. This formulation does not require independently tunable scalar viscosities; it identifies the needed tensor symmetries. It is not a statement about arbitrary three-dimensional local obstacles, finite Reynolds number, or the resources maintaining the odd constitutive state.

# Sharp spatial resource laws in the unit slab

Throughout this section the horizontal area, gap length, even viscosity, and moving-wall speed are one. The lower wall moves in the $x$ direction and the upper wall is stationary. The transverse wall velocity is zero. A nonnegative braking measure $\nu$ represents the local transverse weak form $\int_0^1u_yv_y\,d\nu$. Its total mass is the physical resource used in the statements below. This fixes the normalization before optimizing either the material or the brake.

## An exactly solvable selective sheet

Take $q=A$ on $(0,1/2)$ and $q=-A$ on $(1/2,1)$. At the midpoint put a stationary sheet that transmits velocity continuously and exerts only transverse traction $-\tau U_y e_y$, with $\tau\ge0$. It allows axial tangential motion; it is a passive selective interface, not a full no-slip solid.

**Proposition S5 (single-wall finite-strength equality).** Its midpoint velocity and powers are

$$X=\frac12,\qquad Y=\frac{2A}{4+\tau},$$
$$P_{\rm fluid}=1+\frac{16A^2}{(4+\tau)^2},\quad
P_{\rm sheet}=\frac{4\tau A^2}{(4+\tau)^2},\quad
P(\tau)=1+\frac{4A^2}{4+\tau}. \tag{S9}$$

For every $A>0$ and $\tau>0$, total power is lower than the unbraked value $1+A^2$. It tends to the even-fluid power $1$. With normalized strength $t=\tau/4$, equality holds in (S8).

**Proof.** The two half-layer resistance matrices are $2(I+AJ)$ and $2(I-AJ)$, where $J(x,y)=(-y,x)$. Their sum is $4I$. The sheet balance is $(4I+\tau e_ye_y^\top)(X,Y)^\top=2(I+AJ)e_x$, giving the displayed velocity. Integrate the even energy of the two linear profiles: its axial part is one and its transverse part is $4Y^2$. The sheet dissipates $\tau Y^2$. Their sum is (S9). Pressure is constant; the axial traction is continuous, and the transverse traction jump is balanced by the sheet. The internal trace form is bounded, so uniqueness and horizontal translation invariance make this the full three-dimensional solution. The sharp inequality $|y(1/2)|^2\le\frac14\int|y'|^2$ gives the normalization. $\square$

A full stationary no-slip midpoint plate instead enforces both $X=Y=0$ and has power two. Its reduction requires $A>1$. The zero threshold for the selective brake and the positive threshold for the full plate concern different physical constraints under the **same one-moving-wall protocol**. Gyrator load inversion already explains why passive loading can reduce an input impedance; this scalar response is not claimed as a new network mechanism.

## Joint optimization over material and brake location

**Theorem S6 (sharp material-and-mass frontier).** Permit all bounded measurable $q$ with $|q|\le A$ and all finite nonnegative Borel measures $\nu$ on $[0,1]$ of mass $B\ge0$. Let $P_q(\nu)$ include the brake's dissipation, and compare it with $P_q(0)$ for the **same** material. Then

$$\sup_{q,\nu}\left(1-\frac{P_q(\nu)}{P_q(0)}\right)
=\frac{A^2}{1+A^2}\frac{B}{4+B}. \tag{S10}$$

The half-cell material and $\nu=B\delta_{1/2}$ attain the supremum. If a smooth nonnegative density is required instead of a measure, the same value is a supremum; smooth attainment is not asserted.

**Proof.** For $y\in H^1_0(0,1)$ and $0< z<1$, Cauchy--Schwarz separately on $(0,z)$ and $(z,1)$ gives

$$\int_0^1|y'|^2\ge |y(z)|^2\left(\frac1z+\frac1{1-z}\right).
\quad |y(z)|^2\le z(1-z)\int_0^1|y'|^2. \tag{S11}$$

The endpoint values vanish. Hence $\int y^2\,d\nu\le(B/4)\int|y'|^2$. The parity split applies to every such layered $q$, and its full-space sector constant is at most $A$. Apply (S8) with $t=B/4$; $B=0$ is immediate. Proposition S5 supplies equality with the same resource $B$.

For density approximation, use a smooth unit-mass bump supported within $\epsilon$ of the midpoint. The estimates $|y(z)-y(1/2)|\le |z-1/2|^{1/2}\|y'\|_2$ and $\|y\|_\infty\le\|y'\|_2/2$ imply convergence of the associated quadratic forms in energy-operator norm. Uniform coercivity and the resolvent identity then imply convergence of the powers. This proves the stated supremum without replacing a singular measure by an exactly identical finite density. $\square$

The theorem optimizes both the spatial odd-viscosity profile and the braking measure. It does not hold by merely keeping the denominator from one material while changing its numerator to another. Atomic brakes are admissible interfaces, and are distinguished from finite-volume material below.

## Exact peak-limited design with fixed material

Fix $A>0$ and the half-cell material $q=\pm A$. Let $0< B<\Lambda<\infty$ and permit every measurable density $0\le\rho\le\Lambda$ with $\int_0^1\rho=B$. Here the material is fixed; the next theorem does not optimize $q$ under the density cap.

**Theorem S7 (unique finite-volume optimum).** The unique power-minimizing density, up to null sets, is

$$\rho_*(z)=\Lambda\,\mathbf1_{\{|z-1/2|< B/(2\Lambda)\}}. \tag{S12}$$

Set $c=1+A^2$, $d=B/(2\Lambda)$, $a=1/2-d$, and $k=\sqrt{\Lambda/c}$. The exact optimum is

$$H_*=2c\frac{1+ak\tanh(kd)}{a+\tanh(kd)/k},\qquad
P_* =\frac{H_*}{H_*-4A^2}. \tag{S13}$$

For $B=0$ the only density is zero and $P=1+A^2$. For $B=\Lambda>0$ the only density is $\Lambda$ almost everywhere and (S13) holds with $a=0$. If $A=0$, all feasible densities have power one; no uniqueness claim is made then.

**Proof of reduction.** The axial traction $\tau$ is constant and $U_x'=\tau+qU_y'$. If $Y=U_y(1/2)$, integration gives $-1=\tau+2AY$. On each half the transverse equation is $-cU_y''+\rho U_y=0$. Define

$$H_\rho=\min_{\substack{v\in H^1_0(0,1)\\v(1/2)=1}}
\int_0^1(c|v'|^2+\rho v^2). \tag{S14}$$

Coercivity gives its unique minimizer $v_\rho$, and $U_y=Yv_\rho$. Bounded $\rho$ yields the ordinary weak one-dimensional equation and one-sided derivative traces at the midpoint. The transverse traction is $q\tau+cU_y'$. Its continuity yields $H_\rho Y=-2A\tau$. Therefore

$$P_\rho=-\tau=\frac{H_\rho}{H_\rho-4A^2}. \tag{S15}$$

The denominator is positive because (S11) gives $H_\rho\ge4c$. The expression in (S15) is strictly decreasing in $H$ when $A>0$, so minimizing total power is equivalent to maximizing $H_\rho$.

**Proof of global optimality.** The minimizer $v_*$ for (S12) is symmetric about $1/2$, positive inside the interval, strictly increasing to the midpoint, and strictly decreasing afterwards. On the left half it is

$$v_*(z)=\begin{cases}
s z,&0\le z\le a,\\
s\{a\cosh(k(z-a))+\sinh(k(z-a))/k\},&a\le z\le1/2,
\end{cases} \tag{S16}$$

where the positive $s$ normalizes the midpoint to one. This explicit solution verifies all stated monotonicities and the weak matching conditions. For any feasible, possibly asymmetric, $\rho$, mass conservation and the cap imply

$$\int_0^1(\rho-\rho_*)v_*^2\le0, \tag{S17}$$

with equality only if $\rho=\rho_*$ almost everywhere. To prove this directly, subtract $v_*(a)^2$ from the weight: its integral against $\rho-\rho_*$ is unchanged. Inside the selected band the weight is strictly positive and $\rho-\Lambda\le0$; outside it the weight is strictly negative and $\rho\ge0$. The boundary points have zero Lebesgue measure. This is the usual bathtub principle, used here as a proof tool.

Use $v_*$ as a trial function in (S14). Then

$$H_\rho\le\int(c|v_*'|^2+\rho v_*^2)
=H_*+\int(\rho-\rho_*)v_*^2\le H_*.$$

Strictness gives uniqueness. From (S16),

$$v_*'(1/2-)=\frac{ak\sinh(kd)+\cosh(kd)}{a\cosh(kd)+\sinh(kd)/k}.$$

The energy is $2c v_*'(1/2-)$, which is (S13). This proves the full measurable-density optimization. $\square$

**Corollary S8 (concentration and the price of a finite cap).** For fixed $A,B>0$, as $\Lambda\to\infty$, $H_*\to4(1+A^2)+B$ and

$$P_*\longrightarrow1+\frac{4A^2}{4+B}. \tag{S18}$$

For every finite cap $\Lambda\ge B>0$, the optimum is strictly greater than this measure optimum. An explicit lower bound is obtained by putting

$$J_{B,\Lambda}=\frac B4-\frac{B^2}{4\Lambda}+\frac{B^3}{12\Lambda^2}:\qquad
P_*\ge1+\frac{A^2}{1+J_{B,\Lambda}}
>1+\frac{A^2}{1+B/4}. \tag{S19}$$

**Proof.** The limit follows from $kd\to0$ and $\tanh(kd)/(kd)\to1$ in (S13). For the lower bound, eliminate the axial variation in the fixed half-cell. The transverse energy operator has quadratic form

$$\langle T_qy,y\rangle=c\int|y'|^2-4A^2y(1/2)^2,$$

and the forcing functional is, up to sign, $2Ay(1/2)$. This can also be obtained by completing the square in the axial derivative, using its zero-integral constraint. Its inverse energy has the variational representation

$$P_\rho-1=\sup_y\{4Ay(1/2)-\langle T_qy,y\rangle-\int\rho y^2\}.$$

Take $y=tA\phi$, $\phi(z)=\min(z,1-z)$. Since $\int|\phi'|^2=1$ and $\phi(1/2)=1/2$, optimization over $t$ gives $P_\rho\ge1+A^2/(1+\int\rho\phi^2)$. The same mass-and-cap argument as (S17) maximizes $\int\rho\phi^2$ on the central band, where its value is exactly $J_{B,\Lambda}$. Finally $J_{B,\Lambda}< B/4$ for $0< B\le\Lambda$. This proves (S19). $\square$

For the saturated uniform profile $\rho=\Lambda$, (S13) becomes $H=2c k\coth(k/2)$. Thus

$$P(\Lambda)=\frac{c k\coth(k/2)}{c k\coth(k/2)-2A^2},
\quad k=\sqrt{\Lambda/c}. \tag{S20}$$

At fixed $A>0$, its excess is asymptotic to $2A^2/\sqrt{c\Lambda}$. This follows directly from $\coth(k/2)\to1$ and shows why a positive local volume friction, though injective, need not have the inverse-linear rate of an energy-coercive abstract brake. Uniform volume friction and a concentrated sheet use different spatial allocations of the explicitly specified resource; their material and force dimensions have not been silently interchanged.

# Verification, limitations, and retained statements

The proofs above are analytic. Computation checks their reductions and exposes mistakes; a finite test collection cannot certify a universally quantified theorem. The finite-port reproduction uses exact rational and symbolic calculations for 185 checks, including primal and adjoint solutions, hard and soft updates, the minimal two-port counterexample, and finite-dimensional realizations. The capped-brake continuum reproduction uses two separate implementations: transfer matrices for the original four-state first-order system and a nonsymmetric two-component finite-element discretization before eliminating the axial field. It checks 48 parameter triples, 36 asymmetric feasible competitors, zero odd viscosity, the uniform saturated limit, and concentration toward a point brake. Its 402 assertions include independent wall-work, fluid-energy, and brake-energy balances and checks of the explicit finite-cap lower bound. A further 57 checks address the local two-layer order-failure example: exact sheet tractions and energy partitions, followed by the original four-state volume system at five positive band widths. These computations do not replace the proofs of global optimality, uniqueness, or the uniform positive-thickness error bound.

The local continuum monotonicity theorem is substantially broader in cross-sectional geometry than the slab examples, but still uses an extruded geometry and an explicit constitutive parity. General three-dimensional pointwise friction need not have that parity. Conversely, the finite-port rigidity theorem is geometry-independent at the operator level but permits every positive-semidefinite coupled port load; not every abstract port map is a local fluid device. Theorems L1--L2 establish a precise local two-component sheet class and a finite-width realization of order failure. They do not classify every pointwise volume-friction profile, every obstacle shape, or every boundary driving protocol. The small explicit thickness in L2 is a sufficient mathematical bound; no practical optimality of that thickness is asserted.

For the capped slab, the exact optimizer is unique only for nonzero odd viscosity and a nontrivial feasible budget. At zero amplitude every feasible density produces the same power. Strictly positive volume friction can approach the even power with an inverse-square-root scale; injectivity does not imply energy coercivity or an inverse-linear rate. These distinctions are part of the statements, rather than numerical exceptions.

\newpage

The following retained sections reproduce the mathematical body of the earlier stationary-obstacle manuscript. Their theorem numbering and reference labels [R1]--[R10] are preserved. The present additions use labels P, L, and S and have not replaced an original exact problem by a weaker surrogate. Historical computational descriptions in the retained section refer to that manuscript's reproduction package. The combined manuscript is a research draft, not an externally peer-reviewed article.

# Retained stationary-obstacle results

# 1. Question and relation to previous work

For an ordinary viscous Stokes fluid, a stationary no-slip obstacle restricts
the admissible velocities. The minimum-dissipation principle then prevents
the required mechanical power from decreasing. With an odd stress, the local
odd power remains zero, but the stationary velocity need not minimize the even
energy. The question addressed here is the size and realizability of a power
reduction when a stationary constraint is added while the outer wall velocities
and the material outside the obstacle remain fixed.

The review [R6] describes the general odd-viscosity framework.
Odd-viscous changes to dissipation are already established. Everts and Cichocki
derive a three-dimensional single-sphere response [R1], with a subsequent
correction to the rotational response [R1e]. The fixed-geometry comparison
with zero odd viscosity is explicit in Meissner-Oszer, Cichocki and Everts [R2].
Lier discusses inclusion monotonicity and anomalous transverse lift for
spheroids [R3]. The observable and geometry here are total wall power and a
stationary insert in a heterogeneous slab; they differ from that homogeneous
exterior-body problem.

Variational bounds for anisotropic and spatially varying non-symmetric viscosity
predate these works [R5]. Symmetric/skew sector comparisons are also classical
in nonreversible potential theory [R7]. Our general estimate uses this existing
structure. The concrete content is its sharp realization by an admissible
three-dimensional constitutive tensor, the smooth positive-thickness examples,
the complete material-interval criterion for a restricted wall protocol,
and the exact fixed-position optimization over arbitrary layered coefficients.
The active-solid percolation question in [R4] concerns a different mechanism;
we do not claim to solve its proposed fluidic analogue. Comparison with
weak-field Hall bounds [R8] likewise supplies context, not an equivalence proof.
Classical complex-conductivity laminate formulas also already contain the
two-homogeneous-layer response [R9]. In particular, substituting
$\sigma_1=1+iA$ and $\sigma_0=1-iA$ into the harmonic-mixture formula
$\Sigma=[p/\sigma_1+(1-p)/\sigma_0]^{-1}$ gives
$p\operatorname{Re}\Sigma=p(1+A^2)/[1+(2p-1)^2A^2]$.
That algebraic branch alone is not a new mixing law. Section 7 supplies the
global joint before/after optimization over the allowed coefficient interval;
whether an equivalent complete optimization exists elsewhere remains a
specific literature gap, not a presumed novelty claim. Nakayasu's study of
complex harmonic means [R10] gives the $A=1$ two-point example explicitly
and uses disk inversion and convexity. Those geometric tools are therefore
also attributed to prior work; they are not an independent method contribution.

# 2. A three-dimensional continuum model

## 2.1 Constitutive tensor

Let $E(u)=(\nabla u+\nabla u^T)/2$. On the space of real symmetric $3\times3$
matrices with Frobenius inner product, set

$$
F_1=\frac{e_1e_3^T+e_3e_1^T}{\sqrt2},\qquad
F_2=\frac{e_2e_3^T+e_3e_2^T}{\sqrt2},
$$

$$
RS=\langle F_1,S\rangle F_2-\langle F_2,S\rangle F_1.                 \tag{1}
$$

Thus $R^*=-R$, $\|R\|=1$, and $S:RS=0$. We prescribe

$$
\sigma=-pI+2\eta(z)\{E(u)+q(z)RE(u)\},                            \tag{2}
$$

where $0<\eta_-\le\eta(z)\le\eta_+<\infty$ and $q$ is bounded and measurable.
The odd viscosity is $\omega=\eta q$. The output stress is symmetric; the
odd fourth-order tensor has the two minor symmetries and major antisymmetry.
In components, its only nonzero outputs are

$$
(2\eta q RS)_{13}=(2\eta q RS)_{31}=-2\eta q S_{23},\qquad
(2\eta q RS)_{23}=(2\eta q RS)_{32}=2\eta q S_{13}.                 \tag{3}
$$

In particular, the local viscous power is exactly $2\eta|E(u)|^2\ge0$.
This is a constitutively admissible continuum model. It is not a derivation of
independently tunable $\eta$ and $q$ from a specified experimental material.

## 2.2 Spaces, weak problem, and mechanical work

For the explicit cells take $\Omega=\mathbb T^2\times(0,L)$, with horizontal
period one and horizontal area one. Velocities are in the periodic $H^1$
space, are divergence-free, and have prescribed constant tangential traces at
the two plates. The variation space $V$ has zero trace on both plates. Pressure
is periodic in the horizontal directions: there is no imposed horizontal
pressure drop or body force. A divergence-free lift $g$ determines the affine
space $g+V$.

Define

$$
\begin{aligned}
a(u,v)&=\int_\Omega 2\eta E(u):E(v),\\
b(u,v)&=\int_\Omega 2\eta q\,RE(u):E(v),\qquad D(u)=a(u,u).
\end{aligned}                                                     \tag{4}
$$

The weak stationary equation is

$$
a(u,v)+b(u,v)=0\quad(v\in V).                                    \tag{5}
$$

The form $b$ is skew. If $|q|\le A$, pointwise Cauchy--Schwarz followed by
weighted integral Cauchy--Schwarz gives

$$
|b(u,v)|\le A\sqrt{a(u,u)a(v,v)}.                                \tag{6}
$$

This bound holds on the full energy space, including nonzero-boundary lifts;
a bound only on $V\times V$ would be insufficient below. Korn's inequality on
the zero-trace periodic space gives coercivity. Consequently the usual
bounded coercive-form argument gives a unique velocity. More directly, the
difference of any two weak solutions satisfies $a(v,v)=0$, hence $v=0$.
No assertion of coercivity on arbitrary unconstrained rigid motions is needed.

With no body force and no pressure-drop driving, integration by parts identifies
the total boundary work with $D(u)$. A stationary no-slip insert has zero
velocity and contributes zero work, although it can exert nonzero traction.
All moving outer boundaries must be included in that total. The statements
below compare prescribed-velocity experiments, not prescribed-force experiments.

## 2.3 Exact layered solution

Write $u=(U_1(z),U_2(z),0)$ and identify the horizontal plane with the complex
numbers. Let $J(x,y)=(-y,x)$ and let $\Delta U=U(L)-U(0)$. Equation (2) gives
the tangential traction

$$
\tau=\eta(I+qJ)U',\qquad
c(z)=\frac1{\eta(z)(1+iq(z))},\qquad C(L)=\int_0^L c(z)\,dz.       \tag{7}
$$

Since $\operatorname{Re}c>0$, $C(L)\ne0$. The solution and its power are

$$
\tau=\frac{\Delta U}{C(L)},\quad
U(z)=U(0)+\tau\int_0^z c(s)\,ds,\quad
D(L)=|\Delta U|^2\operatorname{Re}\frac1{C(L)}.                   \tag{8}
$$

Indeed, the traction is constant, so the stress has zero divergence with
constant pressure. The velocity has the required traces, is divergence-free,
and belongs to $H^1$. Across a material jump, both velocity and traction are
continuous. For the last identity use $\eta|c|^2=\operatorname{Re}c$:

$$
\int_0^L\eta|U'|^2
=|\tau|^2\operatorname{Re}C
=\tau\mathbin{\cdot}\Delta U
=|\Delta U|^2\operatorname{Re}(1/C).                              \tag{9}
$$

Uniqueness in Section 2.2 makes this an exact three-dimensional weak solution,
not only a solution in a presumed one-dimensional trial class.

# 3. The general power-reduction bound

**Theorem 1 (sector comparison for an added stationary constraint).**
Let $a$ be a symmetric nonnegative bilinear form and $b$ a skew bilinear form
on a real vector space, satisfying (6) for all vectors used below. Let
$g+W\subset g+V$ be nonempty affine spaces, with $W\subset V$. Suppose
$u,u_0\in g+V$ satisfy

$$
a(u,v)+b(u,v)=0,\qquad a(u_0,v)=0\quad(v\in V).
$$

For every $w\in g+W$,

$$
D(u_0)\le D(u)\le(1+A^2)D(u_0)\le(1+A^2)D(w).                  \tag{10}
$$

In particular, if $w$ is the constrained odd-fluid solution and $D(u)>0$,
the relative mechanical saving satisfies

$$
1-\frac{D(w)}{D(u)}\le\frac{A^2}{1+A^2}.                        \tag{11}
$$

**Proof.** Put $v=u-u_0\in V$. Orthogonality gives
$D(u)=D(u_0)+D(v)$. Testing the odd equation by $v$, and using $b(v,v)=0$,
gives $D(v)=-b(u_0,v)$. By (6),
$D(v)\le A\sqrt{D(u_0)D(v)}$. If $D(v)=0$ the upper estimate is immediate;
otherwise division by $\sqrt{D(v)}$ gives $D(v)\le A^2D(u_0)$.
Finally $w-u_0\in V$, so $D(w)=D(u_0)+D(w-u_0)\ge D(u_0)$.
These facts prove (10); rearrangement proves (11). $\square$

For a stationary solid obstacle with a sufficiently regular boundary, zero
extension of an admissible no-slip velocity into the solid lies in the original
$H^1$ divergence-free admissible space. The even and odd forms outside the
obstacle are unchanged and the extended strain is zero inside. Thus Theorem 1
applies to the obstacle problem whenever the specified traces and domains give
well-posed weak problems. A zero-thickness stationary plate is instead a
closed zero-trace constraint. The same affine inclusion applies.

This is an application of established sector-comparison reasoning [R5,R7].
It does not require the constrained odd solution to minimize the energy.
It does require zero body force, the full-space relative bound, unchanged
external velocity data, and a stationary inserted constraint. The theorem
does not automatically extend to an added moving body or a constitutive
change in the remaining fluid.

# 4. Exact sharpness in a continuum fluid

**Theorem 2 (attainment).** The factor $1+A^2$ in (10) cannot be reduced for
the continuum class of Section 2 with arbitrary prescribed wall velocities.

**Proof.** Use $\mathbb T^2\times(-1,1)$, $\eta=1$, and
$q(z)=A\operatorname{sign}z$. Prescribe $U(-1)=-e_1$ and $U(1)=e_1$.
The explicit solution is

$$
U(z)=(z,\ A(1-|z|)),\qquad \tau=(1+A^2)e_1.                    \tag{12}
$$

The traction is the same on both sides of zero; for instance, on $z>0$,
$(I+AJ)(1,-A)=(1+A^2,0)$. Equation (9) gives
$D_{\rm before}=2(1+A^2)$. Insert a stationary plate at zero. On each half,
$U(z)=(z,0)$ satisfies the unchanged outer velocity and the new zero trace.
Its power is one on each half, so

$$
D_{\rm before}=2(1+A^2),\quad D_{\rm after}=2,\quad
\frac{D_{\rm before}}{D_{\rm after}}=1+A^2.                    \tag{13}
$$

All fields satisfy the same constitutive bound $|q|\le A$. $\square$

For $A>0$ the reduction is strict. The lower and upper outer walls both supply
positive work; their contributions add. The plate removes the nonzero
transverse velocity at the center and itself does no work. This example shows
that there is no positive universal safe threshold for *all* velocity-driven
geometries and spatially varying odd tensors. Section 6 has a positive threshold
because it imposes a different, single-moving-wall protocol. A change of inertial
frame that makes one outer wall stationary also makes the inserted plate move;
it does not identify the two protocols.

![Exact velocity profiles and the sharp power-saving bound. Both panels are evaluations of the proved formulas, not experimental data.](figures/sharp_bound.png){width=95%}

**Corollary 2.1 (positive thickness).** Replace the plate by the stationary
solid $|z|\le\delta$, $0<\delta<1$. Each remaining fluid component has
thickness $1-\delta$ and constant $q$. Consequently

$$
D_{\rm after}=\frac2{1-\delta},\qquad
\frac{D_{\rm before}}{D_{\rm after}}=(1-\delta)(1+A^2).            \tag{14}
$$

The power decreases exactly when $\delta< A^2/(1+A^2)$. Positive-thickness
obstacles therefore approach the sharp factor as $\delta\downarrow0$.

# 5. Smooth coefficients and a finite-thickness certificate

## 5.1 A smooth example for every nonzero bound

Let $\eta=1$ and let $q$ be odd on $[-1,1]$, nonnegative and not almost
everywhere zero on $(0,1)$. Define

$$
I=\int_0^1\frac{dz}{1+q^2},\qquad
J_* =\int_0^1\frac{q\,dz}{1+q^2}>0.                              \tag{15}
$$

With the two exterior velocities of Theorem 2, the full-cell compliance is
$2I$. After a stationary center plate is inserted, the two half-cell
compliances are $I\pm iJ_*$. Thus

$$
D_{\rm before}=\frac2I,\quad
D_{\rm after}=\frac{2I}{I^2+J_*^2},\quad
\frac{D_{\rm before}}{D_{\rm after}}=1+\left(\frac{J_*}{I}\right)^2>1. \tag{16}
$$

For the globally smooth profile $q(z)=Az$, $A>0$,

$$
I=\frac{\arctan A}{A},\qquad J_* =\frac{\log(1+A^2)}{2A},\qquad
\frac{D_{\rm before}}{D_{\rm after}}
=1+\left[\frac{\log(1+A^2)}{2\arctan A}\right]^2.                 \tag{17}
$$

This gives a smooth strict counterexample for every $A>0$. For
$q_\varepsilon(z)=A\tanh(z/\varepsilon)$, dominated convergence in (15)
shows that the ratio tends to $1+A^2$. No convergence rate is asserted.
For any fixed strict example, replacing the plate by a sufficiently thin
solid preserves the strict reduction: the truncated integrals converge to
the half-cell integrals, whose real parts are positive.

## 5.2 An explicit smooth positive-thickness result

Set $A=1$, $\varepsilon=1/8$, and insert the solid $|z|\le1/4$.
Let $h(t)=e^{-1/t}$ for $t>0$ and $h(t)=0$ for $t\le0$, and put

$$
q_\infty(z)=
\frac{h(z+\varepsilon)-h(\varepsilon-z)}
     {h(z+\varepsilon)+h(\varepsilon-z)}.                         \tag{18}
$$

At every $z$, at least one argument of $h$ is positive, so the denominator
does not vanish. Hence $q_\infty$ is $C^\infty$, odd, bounded by one, and
equals $\operatorname{sign}z$ for $|z|\ge1/8$. More generally, every smooth
plateau profile with these properties satisfies

$$
I\le\frac18+\frac78\frac12=\frac9{16},\qquad
D_{\rm before}\ge\frac{32}{9},\qquad D_{\rm after}=\frac83.       \tag{19}
$$

The last identity holds because the solid removes the entire transition,
leaving two constant-coefficient intervals of length $3/4$. Therefore

$$
1-\frac{D_{\rm after}}{D_{\rm before}}\ge\frac14.                 \tag{20}
$$

This bound is analytic and rational; it does not rely on a floating-point
quadrature. For (18) the inequality is strict because $q_\infty>0$ on
$(0,1/8)$. The numerical program reports approximately $0.32536$ for that
particular profile, solely as a reproducibility check.

![A genuinely smooth constitutive transition lies entirely within the subsequently inserted stationary solid. The exterior wall velocities remain fixed.](figures/smooth_obstacle.png){width=85%}

For a separate, simpler closed-form example, take
$q(z)=\operatorname{clip}(8z,-1,1)$. This profile is Lipschitz, not $C^1$.
The same obstacle yields

$$
I=\frac{14+\pi}{32},\quad D_{\rm before}=\frac{64}{14+\pi},\quad
D_{\rm after}=\frac83,\quad
1-\frac{D_{\rm after}}{D_{\rm before}}=\frac{10-\pi}{24}>\frac27.  \tag{21}
$$

The last inequality follows, without a decimal estimate, from the elementary
positive-integral identity

$$
\int_0^1\frac{x^4(1-x)^4}{1+x^2}\,dx=\frac{22}{7}-\pi>0.
$$

# 6. The exact interval criterion for one moving wall

Fix the moving wall at $z=0$ with velocity $V\ne0$, and impose zero velocity
at $z=L$. When $L$ increases, material is appended away from the fixed moving
wall according to one fixed profile. Placing a stationary plate at $h< L$
retains the interval $(0,h)$; the fluid in $(h,L)$ has zero velocity on both
boundaries and is at rest. Thus its power is zero. This is the precise nested
experiment used in this section.

**Theorem 3 (all-profile classification).** Fix finite real $a\le b$. For
every bounded measurable $q\in[a,b]$, every even viscosity bounded above and
away from zero on the interval under consideration, and every fixed $V$, the
power in (8) is nonincreasing with $L>0$ if and only if

$$
1+2ab\ge\max\{a^2,b^2\}.                                       \tag{22}
$$

Here the universal assertion is over all such profiles. The necessity does
not say that every individual profile violates monotonicity if (22) fails.

**Proof of sufficiency.** Write

$$
P=\int_0^L\frac{dz}{\eta(1+q^2)}>0,\quad
Q=\int_0^L\frac{q\,dz}{\eta(1+q^2)},\quad r=\frac QP\in[a,b].     \tag{23}
$$

Then $C=P-iQ$ and $D=|V|^2P/(P^2+Q^2)$. At almost every $L$, setting
$x=1/[\eta(L)(1+q(L)^2)]>0$ gives

$$
D'(L)=-|V|^2\frac{x}{P^2(1+r^2)^2}\{1-r^2+2q(L)r\}.            \tag{24}
$$

For $N(r,s)=1-r^2+2sr$, fixing $r$ makes $N$ affine in $s$, and fixing
$s$ makes it concave in $r$. Its minimum on $[a,b]^2$ therefore occurs at a
corner. The four values are

$$
1+a^2,\quad1+b^2,\quad1-a^2+2ab,\quad1-b^2+2ab.                 \tag{25}
$$

They are all nonnegative exactly when (22) holds. Thus $D'\le0$ almost
everywhere. On any closed length interval bounded away from zero, $P$ is
bounded away from zero and $D$ is absolutely continuous. This proves the
claimed monotonicity, including equality cases in (22).

**Proof of necessity.** If (22) fails, one crossed-corner value in (25) is
negative. Choose a positive-length homogeneous first layer with $q$ equal
to its $r$ endpoint, then append a layer with $q$ equal to the other endpoint;
take $\eta=1$. The right derivative at zero appended thickness, computed
from (24), is strictly positive. Continuity of the two-layer rational formula
therefore gives a positive appended thickness with increased power. Removing
that layer from the driven region with a stationary plate decreases power.
This proves failure of the universal assertion. $\square$

**Corollary 3.1.** For $|q|\le A$, the exact safe threshold is
$A\le1/\sqrt3$. For $0\le q\le A$, it is $A\le1$. A fixed ratio $a=b$
always satisfies (22), however large $|a|$ is. In that case
$D=|V|^2/(\int_0^L\eta^{-1})$, reducing to $\eta|V|^2/L$ for constant
$\eta$. Spatial variation, not merely a large constant odd coefficient,
is essential to this slab mechanism.

## 6.1 A finite rational example

For $\eta=1$, let $q=A$ on $(0,1)$ and $q=-A$ on $(1,1+h)$, with unit
moving-wall speed. Insert a stationary plate at $z=1$. Directly from (8),

$$
D_{\rm before}=
\frac{(1+A^2)(1+h)}{(1+h)^2+A^2(1-h)^2},\qquad D_{\rm after}=1.   \tag{26}
$$

After subtraction, the sign of $D_{\rm before}-1$ is the sign of
$h\{(3A^2-1)-(1+A^2)h\}$. Thus a strict reduction occurs exactly when

$$
A>1/\sqrt3,\qquad0< h<\frac{3A^2-1}{1+A^2}.                     \tag{27}
$$

At $A=1$, $h=1/4$, the values are $20/17$ and $1$; the relative saving is
$3/20=15\%$. Strict inequalities remain valid under sufficiently small
$L^1$ perturbations of the compliance profile: the integrals converge,
their real parts stay positive, and $C\mapsto\operatorname{Re}(1/C)$ is
continuous there. Smoothing a two-layer transition therefore preserves
strict reduction when there is a nonzero margin. This statement does not
claim strictness at the threshold.

# 7. Exact optimization at a fixed single-wall plate position

Keep the single-moving-wall experiment of Section 6, normalize the total
thickness and speed to one, and now set $\eta=1$. Let the retained, driven
interval occupy a fraction $p\in(0,1)$ of the gap, and put $r=1-p$.
The remaining interval is at rest after insertion. Its material is present
before insertion and unchanged outside the plate. Optimize over all bounded
measurable profiles $|q|\le A$ on the original gap. Write
$G=D_{\rm before}/D_{\rm after}$, so $G>1$ means a reduction.

**Theorem 4 (fixed-position maximum).** The exact maximum is

$$
G_{\max}(p,A)=
\begin{cases}
p(1+A^2),&0< p\le1/2,\\[1mm]
\displaystyle\frac{p(1+A^2)}{1+(2p-1)^2A^2},
 &1/2< p<1,\ (2p-1)A^2\le1,\\[3mm]
1+(1-p)A^2,&1/2< p<1,\ (2p-1)A^2\ge1.
\end{cases}                                                       \tag{28}
$$

The formulas agree on their common boundaries. The maximum is attained by
finite-layer profiles. It is also the supremum over smooth profiles, by
bounded smoothing of those layers and continuity of (8); smooth attainment
at every parameter is not asserted. At $A=0$ every profile gives $G=p$.

## 7.1 Exact reduction to a pair of circular caps

Assume $A>0$, and write $s=(1+A^2)^{-1}$ and $a=As$ in this section only.
The curve $c(q)=(1+iq)^{-1}$, $-A\le q\le A$, is the circular arc through
$1$ with endpoints $s\pm ia$. Its convex hull is

$$
S_A=\{x+iy:x\ge s,\ x^2+y^2\le x\}.                             \tag{29}
$$

Let $z_1$ and $z_0$ be the mean admittances in the retained and deleted
intervals. They belong to $S_A$. Conversely, every point of this convex hull
is a finite convex combination of arc points and is realized by constant
layers with those thickness weights. Thus every pair in $S_A^2$ is realizable.
With $F(z)=\operatorname{Re}(1/z)$,

$$
D_{\rm before}=F(pz_1+rz_0),\quad
D_{\rm after}=p^{-1}F(z_1),\quad
G=p\frac{F(pz_1+rz_0)}{F(z_1)}.                                  \tag{30}
$$

The cap is compact and separated from zero, so this continuous ratio has a
maximum. When $p\le1/2$, the real-part bound gives
$D_{\rm before}\le1/s$, and $|z_1|^2\le\operatorname{Re}z_1$ gives
$D_{\rm after}\ge1/p$. The upper bound $p(1+A^2)$ is attained by
$z_1=s-ia$ and $z_0=s+i(p/r)a$. The latter is feasible since $p/r\le1$:
use $q_1=A$ throughout the retained interval, and use $-A$ for fraction
$(1+p/r)/2$ of the deleted interval and $+A$ for its remaining fraction.
The combined compliance is $s$. This proves the first branch of (28).

## 7.2 A disk bound and its high-amplitude extremizer

For any fixed $z_1=x+iy\in S_A$, enlarge the deleted cap to the full disk
$|z_0-1/2|\le1/2$. Then $pz_1+rz_0$ ranges over a disk with center
$m=pz_1+r/2$ and radius $r/2$. It excludes zero, because
$|m|^2-r^2/4=p^2|z_1|^2+prx>0$. Complex inversion maps it to a disk whose
rightmost real coordinate is

$$
\max F(pz_1+rz_0)=\frac{px+r}{p^2|z_1|^2+prx}.                 \tag{31}
$$

Set $t_0=|z_1|^2/x\le1$. Equations (30)--(31) imply

$$
G\le\frac{t_0(p+r/x)}{pt_0+r}
\le p+\frac r x\le p+\frac r s=1+rA^2.                           \tag{32}
$$

For $p>1/2$ and $(2p-1)A^2\ge1$, equality is achieved by the two
homogeneous segments

$$
q_1=A,\qquad q_0=-\frac{1+rA^2}{pA}.                            \tag{33}
$$

The field condition is precisely $|q_0|\le A$. Substitution in (30)
gives equality, proving the third branch globally. The disk relaxation has
not assumed homogeneity of an arbitrary competitor.

## 7.3 Reduction to two boundary cases

It remains to prove the low-amplitude branch when $p>1/2$. There exists a
maximizing pair with both coordinates on the cap boundary. For fixed $z_1$,
the numerator of (30) is harmonic in $z_0$ and attains its maximum on the
boundary. For fixed $z_0$, both the numerator and denominator are positive
harmonic functions of $z_1$. If $M$ is their ratio's boundary maximum, the
harmonic function $pF(pz_1+rz_0)-MF(z_1)$ is nonpositive on the boundary
and hence throughout the cap. The ratio therefore also has a boundary
maximizer. Applying these two facts successively to a global maximizer
preserves its value.

The boundary consists of a circular arc and a vertical chord. A pair of
interior arc and interior chord points cannot maximize (30):

* If the deleted point is in the open chord, write $z_0=s+iv$. Varying $v$
  shows that an interior maximum requires
  $\operatorname{Im}(pz_1+rz_0)=0$. If the retained point is $z_1=c(q_1)$
  with $|q_1|< A$, then $F(z_1)=1$ and
  $G=p/[p/(1+q_1^2)+rs]$. Increasing $|q_1|$ slightly improves this value,
  and the cancellation can be maintained by a small change of the open-chord
  coordinate. The improvement is quadratic when $q_1=0$.
* If the deleted point is in the open arc and the retained point is
  $z_1=s(1+it)$ with $|t|< A$, an arc-interior local maximum in the deleted
  coordinate must be the unique maximum on the full circle. Indeed, inversion
  sends that translated circle to a circle, which has one maximum and one
  minimum of its real coordinate. Its gain is therefore (31) divided as in
  (30), namely

$$
H(t)=\frac{(p+r/s)(1+t^2)}{p(1+t^2)+r/s}.                         \tag{34}
$$

  This is strictly increasing in $t^2$. The unique full-circle maximizer
  depends continuously on $t$ and remains on the admissible open arc for a
  sufficiently small change. Increasing $|t|$ improves the gain while staying
  in the open chord, again a contradiction.

Endpoints belong to both pieces. Thus only arc--arc and chord--chord pairs
remain. This argument is essential: a mixed retained segment can outperform
a particular two-layer guess, so assuming homogeneous competitors initially
would not prove the global optimum.

## 7.4 Arc--arc and chord--chord maxima

For $z_j=c(q_j)$, $|q_j|\le A$, direct algebra gives

$$
G=p\left[1+pr\frac{(q_0-q_1)^2}{1+(pq_0+rq_1)^2}\right].         \tag{35}
$$

Put $m=pq_0+rq_1$. An interior stationary point with $q_0\ne q_1$ would
require both $1+q_1m=0$ and $1+q_0m=0$, which is impossible. Points with
$q_0=q_1$ have zero fraction in (35) and cannot maximize it for $A>0$.
Hence the maximum is on an edge of the square. Simultaneous sign reversal
reduces the edges to $q_0=A$ or $q_1=A$. On $q_0=A$ we have
$m\ge(2p-1)A>0$, and differentiation shows the fraction decreases with
$q_1$, so its maximum is at $q_1=-A$. On $q_1=A$, its derivative with
respect to $q_0$ has the sign of $(q_0-A)(1+Am)$. The maximum is therefore
at $q_0=-A$ if $(2p-1)A^2\le1$, and at (33) otherwise. The low-amplitude
arc--arc value is the middle branch of (28).

For chord--chord pairs write $z_1=s(1+it)$ and $z_0=s(1+iv)$, with
$t,v\in[-A,A]$. By conjugation take $0\le t\le A$. Optimizing $v$ gives
$G=p(1+t^2)$ for $t\le rA/p$, and for $t\ge rA/p$ gives

$$
g(t)=p\frac{1+t^2}{1+(pt-rA)^2}.                                 \tag{36}
$$

Let $d=2p-1>0$ and assume $dA^2\le1$. The derivative of (36) has the sign
of the concave quadratic

$$
Q(t)=-prA\,t^2+(1-p^2+r^2A^2)t+prA.
$$

Its endpoint values are $Q(0)=prA>0$ and
$Q(A)=A(1-pd-rdA^2)\ge2prA>0$. Concavity gives $Q>0$ throughout
$[0,A]$. Both optimized branches increase to $t=A$, $v=-A$, whose value
is $p(1+A^2)/(1+d^2A^2)$. It equals the arc--arc maximum. This completes
the proof of (28). $\square$

**Corollary 4.1 (fixed-position phase boundary).** Strict power reduction
is achievable if and only if

$$
A^2>
\begin{cases}
(1-p)/p,&0< p\le1/2,\\
1/(4p-1),&1/2\le p<1.
\end{cases}                                                       \tag{37}
$$

For the middle branch, use
$p-(2p-1)^2=(1-p)(4p-1)$. Its crossing lies within that branch, while
the high-amplitude branch is already strictly greater than one. The infimum
of the critical amplitudes over positions is $1/\sqrt3$ as $p\uparrow1$,
in agreement with Theorem 3. Equality in (37) permits no strict reduction.
For example, $p=4/5$, $A=2$ has $G_{\max}=9/5$, attained with
$q_1=2$, $q_0=-9/8$. Opposite equal magnitudes at that same position yield
only $100/61$, so they are not the high-amplitude optimizer.

![Exact fixed-position gain and the boundary of achievable power reduction. The dashed curve marks the optimizer change for retained fractions greater than one half.](figures/fixed_position.png){width=95%}

# 8. Verification and interpretive limits

The script `code/verify_exact.py` solves the real traction matrices
$\eta\left(\begin{smallmatrix}1&-q\\q&1\end{smallmatrix}\right)$ with
exact rational arithmetic. It checks reconstruction of the prescribed wall
velocity difference, continuity of traction, equality of integrated viscous
power and wall work, tensor skewness, relative-norm examples, the sharp
two-wall family, finite-thickness ratios, and the $20/17$ example. A finite
enumeration of safe profiles checks the direction of the interval theorem.
It also reconstructs 56 finite-layer equality witnesses for Theorem 4 and
compares 1,296 specified four-layer competitors with its global bound.
Those enumerations corroborate the proof; they do not prove its universal
quantifiers.

The script `code/verify_numeric.py` compares adaptive quadrature with (17),
checks smooth positive-thickness examples, and generates the figures from
analytic formulas. Its error estimates are numerical, not interval-arithmetic
certificates. Equations (19)--(21) supply the rigorous finite-thickness bounds.
Neither script performs a discretized three-dimensional flow calculation or
a Lean kernel check.

Several boundaries are material to the conclusion. The theory is steady,
linear, incompressible, and inertia-free. It prescribes the constitutive state
and wall velocities; the even viscosity is unchanged outside the new solid.
It excludes an additional body force or pressure-drop driver. The two-wall
examples sum the work of both moving boundaries. A lower wall-power demand
does not account for fuel, motors, magnetic fields, or other resources that
might maintain an active material. No laboratory realization or finite-inertia
stability is inferred from the continuum construction.

The source comparison is bounded. It has not exhausted equivalent Hall,
complex-conductivity, nonreciprocal-network, or shape-optimization formulations.
The absence of an exact duplicate in the checked sources is not a proof of
global novelty. The general sector argument is explicitly attributed to its
classical context. Successful finite algebra checks do not establish
global novelty.

# References

**[R1]** J. C. Everts and B. Cichocki, *Dissipative Effects in Odd Viscous
Stokes Flow around a Single Sphere*, Physical Review Letters **132**, 218303
(2024). [https://doi.org/10.1103/PhysRevLett.132.218303](https://doi.org/10.1103/PhysRevLett.132.218303).
Corrected author text: [https://arxiv.org/html/2308.09574v3](https://arxiv.org/html/2308.09574v3).

**[R1e]** J. C. Everts and B. Cichocki, Erratum to [R1], Physical Review Letters
**133**, 039902 (2024). [https://doi.org/10.1103/PhysRevLett.133.039902](https://doi.org/10.1103/PhysRevLett.133.039902).

**[R2]** L. Meissner-Oszer, B. Cichocki and J. C. Everts, *Exact results for
dissipation and steady creeping flow in three-dimensional chiral active fluids*,
Journal of Fluid Mechanics **1037**, A29 (2026).
[https://doi.org/10.1017/jfm.2026.11690](https://doi.org/10.1017/jfm.2026.11690).

**[R3]** R. Lier, *Sorting prolate and oblate spheroids with a diatomic gas in
a magnetic field*, New Journal of Physics (2026).
[https://doi.org/10.1088/1367-2630/ae8469](https://doi.org/10.1088/1367-2630/ae8469).
Author manuscript: [https://arxiv.org/abs/2602.21475](https://arxiv.org/abs/2602.21475).

**[R4]** J. Binysh et al., *More is Less in Unpercolated Active Solids*,
Physical Review X **16**, 021012 (2026). [https://doi.org/10.1103/flhb-kjyd](https://doi.org/10.1103/flhb-kjyd).

**[R5]** S. Hess, *Variational Principle for Slow Viscous Flow of Fluids with
Anisotropic and Spatially Inhomogeneous Viscosity, Upper and Lower Bounds on
the Frictional Force and Torque*, Zeitschrift fuer Naturforschung A **34**,
121--125 (1979). [https://doi.org/10.1515/zna-1979-0201](https://doi.org/10.1515/zna-1979-0201).

**[R6]** M. Fruchart, C. Scheibner and V. Vitelli, *Odd Viscosity and Odd
Elasticity*, Annual Review of Condensed Matter Physics **14**, 471--510
(2023). [https://doi.org/10.1146/annurev-conmatphys-040821-125506](https://doi.org/10.1146/annurev-conmatphys-040821-125506).

**[R7]** A. Gaudilliere and C. Landim, *A Dirichlet principle for non reversible
Markov chains and some recurrence theorems*, Probability Theory and Related
Fields **158**, 55--89 (2014; online 2013).
[https://doi.org/10.1007/s00440-012-0477-5](https://doi.org/10.1007/s00440-012-0477-5).
Author manuscript: [https://arxiv.org/abs/1111.2445](https://arxiv.org/abs/1111.2445), Lemmas 2.5--2.6 and the
proof of Lemma 2.6. Its scalar Markov capacities retain terminal-set
monotonicity; the vector-fluid result here does not contradict that statement.

**[R8]** C. Kern and G. W. Milton, *Limits to the Hall Effect and Other
Nonreciprocal Effects in Three-Dimensional Metamaterials*, Advanced Materials
**38**, e17068 (2026). [https://doi.org/10.1002/adma.202517068](https://doi.org/10.1002/adma.202517068).

**[R9]** A. C. Tripp, E. Cherkaeva and J. Hulen, *Bounds on the complex
conductivity of geophysical mixtures*, Geophysical Prospecting **46**,
589--601 (1998). [https://doi.org/10.1046/j.1365-2478.1998.00108.x](https://doi.org/10.1046/j.1365-2478.1998.00108.x).
Author-hosted original: [https://www.math.utah.edu/~elena/publ/bcc_geoprosp.pdf](https://www.math.utah.edu/~elena/publ/bcc_geoprosp.pdf),
especially equations (3)--(6), pages 591--593.

**[R10]** A. Nakayasu, *Complex harmonic mean*, arXiv:2602.08292v1 (2026).
[https://arxiv.org/html/2602.08292v1](https://arxiv.org/html/2602.08292v1). Example 2.1 and Sections 5--6.
This is an author preprint, not evidence of a formally published flagship result.

The cited literature supplies background. Sections 2--7 give the calculations and proofs in full.


# Additional references

These additional references provide context for the models and comparisons.

**[P03]** L. Meissner-Oszer, B. Cichocki and J. C. Everts, *Exact results for dissipation and steady creeping flow in three-dimensional chiral active fluids*, Journal of Fluid Mechanics **1037**, A29 (2026). [https://doi.org/10.1017/jfm.2026.11690](https://doi.org/10.1017/jfm.2026.11690).

**[P04]** Y. Hosaka, R. Golestanian and A. Vilfan, *Lorentz Reciprocal Theorem in Fluids with Odd Viscosity*, Physical Review Letters **131**, 178303 (2023). [https://doi.org/10.1103/PhysRevLett.131.178303](https://doi.org/10.1103/PhysRevLett.131.178303). Author manuscript: [https://arxiv.org/html/2305.15379v2](https://arxiv.org/html/2305.15379v2).

**[P06]** G. W. Milton, *Classical Hall effect in two-dimensional composites: A characterization of the set of realizable effective conductivity tensors*, Physical Review B **38**, 11296 (1988). [https://doi.org/10.1103/PhysRevB.38.11296](https://doi.org/10.1103/PhysRevB.38.11296). Original full text not obtained in this comparison.

**[P07]** M. Briane and G. W. Milton, *New Bounds on Strong Field Magneto-Transport in Multiphase Columnar Composites*, SIAM Journal on Applied Mathematics (2010). [https://doi.org/10.1137/100798090](https://doi.org/10.1137/100798090). Original full text not obtained in this comparison.

**[P09]** B. D. H. Tellegen, *The gyrator, a new electric network element*, Philips Research Reports **3**, 81--101 (1948). Original paper scan: [https://buizenradioclub.nl/media/kunena/attachments/878/article-tellegen-gyrator.pdf](https://buizenradioclub.nl/media/kunena/attachments/878/article-tellegen-gyrator.pdf).

**[P10]** G. W. Milton, *The Theory of Composites*, Cambridge University Press (2002), especially sections 13.4 and 18.3. Author-hosted text: [https://gwmilton.com/TheoryCompositesNOPRINT.pdf](https://gwmilton.com/TheoryCompositesNOPRINT.pdf).

**[P14]** G. Buttazzo, A. Gerolin, B. Ruffini and B. Velichkov, *Optimal potentials for Schrödinger operators*, Journal de l'École polytechnique -- Mathématiques **1**, 71--100 (2014), especially Example 3.5. [https://doi.org/10.5802/jep.4](https://doi.org/10.5802/jep.4).

**[P15]** A. Henrot and H. Maillot, *Optimization of the shape and the location of the actuators in an internal control problem*, MTNS (2000), author conference manuscript. [https://mathweb.ucsd.edu/~helton/MTNSHISTORY/CONTENTS/2000PERPIGNAN/CDROM/articles/SI24_3.pdf](https://mathweb.ucsd.edu/~helton/MTNSHISTORY/CONTENTS/2000PERPIGNAN/CDROM/articles/SI24_3.pdf). The text used for comparison is this conference version; the later journal version was not substituted for it.

**[P19]** R. Maire and I. Pagonabarraga, *Odd Darcy Law: Odd Viscosity and Edge Currents in Porous Media*, arXiv:2611.11138v1 (2026), preprint. [https://arxiv.org/abs/2611.11138](https://arxiv.org/abs/2611.11138). The original PDF, rather than an HTML rendering, was used for the cited sections.

**[P20]** W. E. Smith, *An extension of Vratsanos' theorem to nonreciprocal networks*, IEEE Transactions on Circuit Theory **18**(2), 276--277 (1971). [https://doi.org/10.1109/TCT.1971.1083261](https://doi.org/10.1109/TCT.1971.1083261). Bibliographic record located; original full text not obtained. Listed as an unresolved comparison, not as verified theorem coverage.

**[P21]** J. Cel, *Identifications of Hasler's classes of linear resistive circuit structures*, Journal of Circuits, Systems and Computers **13**(5), 957--980 (2004). [https://doi.org/10.1142/S0218126604001866](https://doi.org/10.1142/S0218126604001866). The World Scientific-provided first-page preview (printed page 957) was read; the remaining original text was not obtained. Exact theorem equivalence remains unresolved.
