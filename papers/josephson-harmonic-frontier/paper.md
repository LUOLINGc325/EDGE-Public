# Sharp energy costs for nearly ideal Josephson diodes with arbitrary transparency mixtures

# Abstract

We study arbitrary finite positive sums of ideal short-junction current-phase kernels, with total positive Josephson arm energy as resource. We prove that the sharp near-perfect-diode resource constant exists and equals a compact stationary-background optimization, or equivalently an infimum over finite positive-curvature backgrounds. Convergent finite rational inner and outer certificates make this constant computable to any prescribed accuracy. A uniform finite-ratio inequality and a rigorously certified scalar bound show that unrestricted transparency heterogeneity reduces the leading energy cost over an optimized common transparency by less than 0.102 percent. An explicit positive heterogeneous background gives a strict improvement and recovers actual finite smooth devices. The sharp constant lies strictly between $100000000/(254907772\pi)$ and $0.124978$. We also give complete proofs of the harmonic amplitude frontier, the useful-current frontier for two weakly transparent arms, fixed-ceiling positive-energy costs, and the common-transparency coefficient $1/8$. An elementary closed form for the mixed constant, optimal-support classification, practical arbitrary-accuracy complexity, and a fixed-fabrication-budget optimum remain open.

# Overview and distinctions between the models

The efficiency used throughout is the asymmetry of two static critical-current magnitudes,


$$
\eta=\frac{M-m}{M+m},\qquad M\ge m>0,\qquad r=\frac mM=\frac{1-\eta}{1+\eta}.
$$


The central question is what an abstract near-optimal waveform costs in a specified positive circuit. A ratio can remain large when the useful current becomes small. A finite number of arms can also hide a very large total junction energy. These are distinct constraints.

Part I gives ten results for the harmonic problem, including all assumptions and proofs. Part II studies exactly two unweighted, equal-common-scale microscopic short-junction currents. Part III permits any finite number of positively weighted arms with a transparency ceiling and assigns a physical energy budget to those weights. Part IV removes the fixed ceiling and separates common from mixed transparency. Part V proves the sharp limit for the complete mixed class, its effective characterization, and a quantitative upper bound on the possible benefit of heterogeneity. None of these classes is identified with the others merely by counting harmonics or arms.

The microscopic current is


$$
j_\tau(\theta)=\frac{\tau\sin\theta}{\sqrt{1-\tau\sin^2(\theta/2)}}.
$$


The physical short-junction model and numerical high-transmission benchmarks are established in [3,8]. The weak-transparency Fourier expansion is established in [9]; the contribution of Part II is the uniform singular optimization over the exact two-arm family, its necessary tuning scales and its sharp usable-current frontier. The value $1/3$ and the two-harmonic extremal waveform themselves are not new [1,7,10]. Part II does not turn the numerical value near $0.374$ at high transmission into a proved global optimum.

Fourier inversion, equal phase grids, and adding a common baseline to make arm energies positive are explicit in the circuit architecture of [6]. Short-junction harmonic coefficients and transparency-uniform attenuation bounds also have established antecedents [9]. Unpublished companion analyses [11-13] already prove the general mechanism by which a decaying spectral multiplier produces an exponential source cost, using Fejer inverse design. Part III supplies the uniform physical positive-arm class, consistent energy budget, finite implementation error, and varying-ceiling criterion; it does not claim a new general spectral principle. Part IV uses a different positive-curvature representation to expose a strict failure of common-transparency optimality.

![Analytic frontiers proved in Parts II and III. Left: the exact tunnel-limit useful-current frontier. Right: the fixed-ceiling positive-energy rate. These are evaluations of theorem formulas, not numerical optimization evidence.](figures/analytic_frontiers.png)

All results concern equilibrium, single-valued, static current-phase relations with externally imposed phases. They exclude inductive multistability, finite-temperature activation, noise-driven switching and time-dependent rectification. The ideal series-junction realization in Part III excludes charging energy and parasitic loop inductance. We claim neither a fabricated device nor global priority.

# Part I. Harmonic frontier and robustness

## H1. Model, scope, and prior results

Let $D\ge1$ be an integer and write


$$
I(\theta)=\sum_{k=1}^{D}\bigl(u_k\cos k\theta+v_k\sin k\theta\bigr),
\qquad (u_k,v_k)\in\mathbb R^2. \tag{1}
$$


Assume $I$ is not identically zero. It is continuous and has zero mean, so


$$
M=\max_\theta I(\theta)>0,\qquad m=-\min_\theta I(\theta)>0.
$$


We choose the current direction so that $M\ge m$. The efficiency and harmonic amplitudes are


$$
\eta=\frac{M-m}{M+m},\qquad A_k=\sqrt{u_k^2+v_k^2},
\qquad a=\frac{A_D}{m}. \tag{2}
$$


The normalization in $a$ matters: it uses the **smaller** critical-current magnitude after orienting the current. Without that orientation, an absolute-efficiency claim in terms of the same $a$ can be false. We allow $A_D=0$: $D$ is an upper cutoff, not necessarily the actual degree. Multiplication by a positive current scale and translation of $\theta$ leave $a$ and $\eta$ unchanged.

For a smooth single-valued Josephson energy $U(\theta)$ of period $2\pi$, the static relation $I=(2e/\hbar)U'$ has zero mean. Conversely, integrating (1) produces a smooth periodic energy. This is an effective current-phase model, not a claim that every resulting energy is realizable by a prescribed material or a fixed number of circuit elements. Measured switching currents in a hysteretic, driven, or branch-constrained circuit need not be the global extrema in (2). A $4\pi$-periodic single-valued model can be rescaled to the same circle, with harmonic order counted relative to that period.

The mathematical foundation is classical spectral factorization [4,5]. The Fejér waveform and the efficiency $(D-1)/(D+1)$ were already constructed in the Josephson-array study [1]. The bounded search found numerical optimality there through five harmonics and a proposed all-order optimality interpretation. Hosur [2, Appendix B] supplies a Remez-based finite-harmonic obstruction depending additionally on the fraction of phases with positive current. It does not state the sharp cutoff-only ratio $m/M\ge1/D$. We do not dispute the validity of that Remez bound, or identify its asymptotic bound with an optimal efficiency. Interferometer design [3] and double-Fourier engineering [6] use circuit resources and potentially infinitely many harmonics; their junction or arm counts cannot be substituted for $D$.

Our candidate increment is Theorem 3, its full attainability and inverse diagnostic, and the explicitly sharp robustness package. The degree-only inequality, Fejér kernel, factorization, elementary norm inequalities, and existing circuit architectures are not claimed as inventions. Fixed-harmonic optimization also has earlier applications outside superconductivity: Juhas and Novak [7, Proposition 18 and Remark 20] optimize the fundamental amplitude when only the fundamental and one prescribed higher harmonic are present. Their two-harmonic problem overlaps the $D=2$ slice of the present setting, so that slice is not a standalone novelty claim. The all-$D$ peak objective, with every intermediate harmonic available, must be assessed separately; absence of an exact match in this bounded search is not a priority certificate.

## H2. Classical normalization and cutoff bound

Set $n=D+1$ and


$$
f(\theta)=1+I(\theta)/m.
$$


Then $f\ge0$, its normalized circle mean is 1, and $\min f=0$. The last condition must not be dropped when constructing a physically normalized extremizer.

**Lemma 1 (classical factorization).** There are $c_0,\ldots,c_D\in\mathbb C$ such that


$$
f(\theta)=|P(e^{i\theta})|^2,\qquad
P(z)=\sum_{j=0}^{D}c_jz^j,\qquad
\sum_{j=0}^{D}|c_j|^2=1. \tag{3}
$$


Moreover, $\widehat f(k)=\sum_{j=0}^{D-k}c_{j+k}\overline{c_j}$ for $0\le k\le D$, and consequently


$$
a=2|c_Dc_0|\le1. \tag{4}
$$


*Justification.* Fejér-Riesz factorization gives the square modulus with degree at most $D$ [4,5]; orthogonality of exponentials gives the norm and coefficient identities. For completeness, the scalar factorization follows by multiplying a nonzero Laurent polynomial by the smallest power making it an ordinary polynomial. Reality on the circle pairs off-circle roots as $z$ and $1/\bar z$; nonnegativity makes each circle root have even multiplicity. Selecting one root from each pair and half of each circle multiplicity produces a polynomial whose squared modulus differs by a positive constant, absorbed into the factor. Degree deficiency is handled by padding zeros. Equation (4) follows from $2|c_Dc_0|\le|c_D|^2+|c_0|^2\le1$.

Define


$$
F_D(\theta)=\frac1{D+1}\left|\sum_{j=0}^{D}e^{ij\theta}\right|^2
=1+2\sum_{k=1}^{D}\left(1-\frac{k}{D+1}\right)\cos k\theta. \tag{5}
$$


**Theorem 2 (classical cutoff bound and equality).** Every current (1) satisfies


$$
M\le Dm,\qquad \eta\le\frac{D-1}{D+1}. \tag{6}
$$


Equality holds precisely for


$$
I(\theta)=m\bigl(F_D(\theta-\theta_0)-1\bigr) \tag{7}
$$


in the chosen orientation, for some $\theta_0$. In particular, the maximizing harmonic amplitudes obey $A_k/m=2(1-k/(D+1))$.

*Proof.* One short proof of the inequality uses the exact root-of-unity quadrature


$$
\sum_{j=0}^{D}f\left(\theta+\frac{2\pi j}{D+1}\right)=D+1.
$$


All summands are nonnegative, so $f(\theta)\le D+1$. For equality classification, apply Cauchy-Schwarz to (3): $|P(e^{i\theta})|^2\le(D+1)\sum|c_j|^2=D+1$. Equality at $\theta_0$ forces every $c_je^{ij\theta_0}$ to be the same complex number of modulus $1/\sqrt{D+1}$, which gives (7). Conversely, (5) has maximum $D+1$ and zeros at $2\pi j/(D+1)$, $1\le j\le D$. Its shifted current therefore has the asserted extrema. For $D=1$ every nonzero current is a translated sinusoid and $\eta=0$. $\square$

This proof identifies the all-order optimum in the specified harmonic class using classical mathematics; it does not make the pre-existing extremal formula new.

## H3. Exact frontier at a prescribed highest-harmonic amplitude

**Theorem 3 (amplitude-conditioned frontier).** Fix $D\ge2$ and $a\in[0,1]$. Among currents (1) with $M\ge m$ and $A_D/m=a$, the maximum efficiency is


$$
\eta_D(a)=1-\frac{2}{G_D(a)}, \tag{8}
$$


where


$$
G_D(a)=
\begin{cases}
D(1+a),&0\le a\le\dfrac1{2D-1},\\[4pt]
\left(\sqrt{2a}+\sqrt{(D-1)(1-a)}\right)^2,
&\dfrac1{2D-1}\le a\le1.
\end{cases} \tag{9}
$$


The maximum is attained for every $a$. No limiting sequence is necessary.

*Upper bound.* Write $x=|c_0|$, $y=|c_D|$, and $r=x^2+y^2$. From (4), $2xy=a$ and $a\le r\le1$. The triangle and Cauchy-Schwarz inequalities give, for every $\theta$,


$$
|P(e^{i\theta})|
\le x+y+\sum_{j=1}^{D-1}|c_j|
\le\sqrt{r+a}+\sqrt{(D-1)(1-r)}. \tag{10}
$$


Call the last expression $B_a(r)$. It is strictly concave on the nondegenerate interval. Its unconstrained maximum occurs at


$$
r_* = \frac{1-(D-1)a}{D}. \tag{11}
$$


If $a\le1/(2D-1)$, then $r_*\in[a,1]$ and $B_a(r_*)^2=D(1+a)$. Otherwise its maximum over $[a,1]$ is at $r=a$ and equals the second expression in (9). The endpoint $a=1$ is immediate. Thus $1+M/m=\max f\le G_D(a)$, proving (8).

*Attainment in the first region.* Put


$$
t=\sqrt{\frac{1+a}{D}},\qquad
\alpha+\beta=t,\qquad \alpha\beta=a/2,\qquad \alpha,\beta\ge0. \tag{12}
$$


These numbers exist because $t^2-2a=[1-(2D-1)a]/D\ge0$. Define


$$
P(z)=(\alpha+\beta z)(1+z+\cdots+z^{D-1}). \tag{13}
$$


Its coefficient vector is $(\alpha,t,\ldots,t,\beta)$, with $D-1$ interior entries. Its squared norm is
$\alpha^2+\beta^2+(D-1)t^2=D t^2-a=1$, and $2c_0c_D=a$. All coefficients are nonnegative, so the maximum squared modulus is $P(1)^2=D^2t^2=D(1+a)$. Every nontrivial $D$th root of unity is a zero of (13). Therefore $\min|P|^2=0$, and $I=m(|P|^2-1)$ has the *actual* reverse critical current $m$. At $a=0$ the construction reduces, up to a harmless monomial factor, to $F_{D-1}$; it is not a zero current because $D\ge2$.

*Attainment in the second region.* Put


$$
\alpha=\sqrt{a/2},\qquad
\beta=\sqrt{\frac{1-a}{D-1}},\qquad
P(z)=\alpha(1+z^D)+\beta\sum_{j=1}^{D-1}z^j. \tag{14}
$$


Again the squared coefficient norm is 1, the highest amplitude is $a$, and the squared maximum at $z=1$ is $G_D(a)$. To check the zero condition, use palindromic real coefficients: $R(\theta)=e^{-iD\theta/2}P(e^{i\theta})$ is real and continuous. It is positive at 0. At $\theta=2\pi/D$,


$$
R(2\pi/D)=\beta-2\alpha\le0,
$$


where the inequality is exactly $a\ge1/(2D-1)$. The intermediate value theorem supplies a circle zero. This also covers $a=1$ and the transition. Finally, $G_D(a)\ge2$ throughout: the first branch is at least $D$, and the concave second branch has minimum at an endpoint, with values $2D^2/(2D-1)$ and 2. Thus all constructed currents satisfy $M\ge m$. $\square$

**Proposition 4 (maximizer classification).** Up to multiplication by a positive current scale, phase translation, and reversal of the coefficient order in (13), every maximizing current in Theorem 3 has one of the factors (13) or (14). At the transition the factors agree; at $a=0$ the two endpoint choices give the same squared modulus; at $a=1$ the current is a translated pure $D$th harmonic.

*Proof.* At a point attaining the bound, both inequalities in (10) and the scalar optimization must be equalities. After a phase translation and an irrelevant common factor phase, every nonzero coefficient is nonnegative. Cauchy-Schwarz makes the interior moduli equal. The first region fixes $x+y=t$ and $xy=a/2$, giving (13) with its two endpoint orders. The second fixes $r=a$, hence $x=y=\sqrt{a/2}$, giving (14). The degenerate endpoints follow directly from the norm and product identities. Reversal preserves the squared modulus for these real factors, so no extra physical current arises from it. $\square$

## H4. Cap, inverse diagnostic, and a worked example

The frontier increases up to $a_*=2/(D+1)$ and decreases thereafter, reaching zero efficiency at $a=1$. Indeed, the second branch is the squared inner product of the unit vector $(\sqrt a,\sqrt{1-a})$ with $(\sqrt2,\sqrt{D-1})$. Its maximum is $D+1$, at $a=a_*$. The first branch is strictly increasing and joins the second continuously.

**Corollary 5 (highest-amplitude cap).** Under $A_D/m\le b$, $0\le b\le1$, the exact maximum efficiency is $\eta_D(\min\{b,2/(D+1)\})$.

The word “cap” refers to this normalized Fourier amplitude, not a fabrication budget. The fact that excess normalized highest-harmonic content can reduce the best efficiency is distinct from monotonicity in the allowed cutoff.

**Corollary 6 (exact inverse interval).** For a target $0\le\eta_0\le(D-1)/(D+1)$ set


$$
h=\frac2{1-\eta_0},\quad h_0=\frac{2D^2}{2D-1},\qquad
a_+(h)=\left(\frac{\sqrt{2h}+\sqrt{(D-1)(D+1-h)}}{D+1}\right)^2.
$$


There exists a current of efficiency at least $\eta_0$ with highest amplitude ratio $a$ if and only if $a\in[a_-(h),a_+(h)]$, where


$$
a_-(h)=\begin{cases}
0,&2\le h\le D,\\
h/D-1,&D< h\le h_0,\\
\left(\dfrac{\sqrt{2h}-\sqrt{(D-1)(D+1-h)}}{D+1}\right)^2,
&h_0< h\le D+1.
\end{cases} \tag{15}
$$


*Proof.* Theorem 3 reduces the condition to $G_D(a)\ge h$. Monotonicity gives a single closed interval. Solve its left endpoint on the first branch when appropriate. On the second branch, resolving the unit-vector inner product into components gives the displayed plus and minus solutions. The endpoints at $h=2,D,h_0,D+1$ agree with their adjacent expressions; attainment in Theorem 3 proves sufficiency. $\square$

For example, let $D=3$. With $a=0.1$ the low branch gives $G_3=3.3$ and $\eta_3=13/33\simeq0.39394$. At $a=0.5$, $G_3=4$ and $\eta_3=1/2$, the degree-only optimum. At $a=0.9$, $G_3=3.2$ and $\eta_3=3/8$. At $a=1$ only zero best efficiency remains. These are dimensionless mathematical examples, not experimental measurements.

## H5. Quantitative stability of the cutoff extremizer

Use normalized circle measure $d\mu=d\theta/(2\pi)$. For the oriented current define


$$
\delta=D-M/m,\qquad n=D+1.
$$


**Theorem 7 (waveform rigidity).** Let $\theta_0$ maximize $f$. Then


$$
\|f-F_D(\cdot-\theta_0)\|_\infty\le\sqrt{n\delta},\qquad
\|f-F_D(\cdot-\theta_0)\|_{L^1(\mu)}\le2\sqrt{\delta/n}. \tag{16}
$$


Every complex Fourier coefficient differs from that of the translated kernel by at most the second bound. If $\Delta=(D-1)/(D+1)-\eta$, then


$$
\Delta=\frac{2\delta}{n(n-\delta)},\qquad
\delta=\frac{\Delta n^2}{2+\Delta n}. \tag{17}
$$


*Proof.* Rotate the factor coefficients to the maximizing phase and multiply by a common phase so that their sum is $\sqrt{n-\delta}$. Let $b$ be this unit coefficient vector and $e=(1,\ldots,1)/\sqrt n$. Then


$$
\langle b,e\rangle=c=\sqrt{1-\delta/n},\qquad
b=ce+v,\quad v\perp e,\quad\|v\|=s=\sqrt{\delta/n}.
$$


The Hermitian matrix $bb^*-ee^*$ has operator norm $s$: on the span of $e,v$, its trace is zero and determinant is $-s^2$, and it vanishes on the orthogonal complement. The phase-evaluation vector has squared norm $n$, which gives the uniform estimate. For $L^1$, let $Q_b,Q_e$ denote the factors on the circle. Pointwise,
$||Q_b|^2-|Q_e|^2|\le|Q_b-Q_e||Q_b+Q_e|$. Parseval gives squared $L^2$ norms $2(1-c)$ and $2(1+c)$; integral Cauchy-Schwarz yields $2s$. Integrating against a unit-modulus exponential gives the coefficient estimate. Substitution into the definition of efficiency proves (17). $\square$

The constants in (16) are not claimed optimal. The exponent is, even after optimizing the phase translation.

**Proposition 8 (sharp exponent and the one-harmonic exception).** For every fixed $D\ge2$, there exist physically normalized currents with $\delta\downarrow0$ whose distance from every translated $F_D-1$ is bounded below by a positive constant times $\sqrt\delta$ in both normalized $L^1$ and $L^\infty$. For $D=1$, $\delta$ is identically zero.

*Proof.* Put $n=D+1\ge3$ and take the real vector $v$ with endpoint entries
$A=\sqrt{(n-2)/(2n)}$ and interior entries $B=-\sqrt{2/[n(n-2)]}$. It has zero sum and unit norm. For $0< s<\sqrt{(n-2)/n}$ let $c=\sqrt{1-s^2}$ and $b=ce+sv$. Every coefficient is positive, hence the factor maximum is at zero and $\delta=ns^2$. The coefficients are palindromic. The centered real factor is positive at zero and, at $2\pi/n$, equals $-2s(A-B)\cos(\pi/n)<0$. It has a circle zero, ensuring $\min f=0$. Set $I=f-1$, so its actual $m$ is 1; for sufficiently small $s$, its $M=n(1-s^2)-1$ is at least 1, as required by the orientation convention.

Its highest complex Fourier coefficient is $b_0^2$, and


$$
b_0^2-\frac1n
=\frac{\sqrt{2(n-2)}}n cs+\frac{n-4}{2n}s^2=\Theta(s). \tag{18}
$$


Every translated Fejér kernel has highest coefficient of modulus $1/n$. The reverse triangle inequality therefore bounds the modulus of the coefficient difference below by (18), for sufficiently small positive $s$. A Fourier coefficient is bounded by the normalized $L^1$ norm, itself bounded by the uniform norm. This proves the claim uniformly over translations. The case $D=1$ was established in Theorem 2. $\square$

## H6. Imperfect cutoff and an exact tail adversary

**Theorem 9 (sharp small-tail obstruction).** Let $I=L+R$ be a continuous, nonzero, zero-mean periodic current, where $L$ has zero mean and degree at most $N\ge1$, and $\|R\|_\infty\le\varepsilon$. Orient $I$ so that its actual extrema satisfy $M\ge m>0$. Then


$$
M\le Nm+(N+1)\varepsilon,\qquad
\eta\le1-\frac{2m}{(N+1)(m+\varepsilon)}. \tag{19}
$$


The coefficient $N+1$ is best possible even when $R$ consists solely of the first omitted harmonic. More precisely, for every $0\le\rho\le1/(2N+1)$ there is an equality example with $\varepsilon/m=\rho$.

*Proof.* Since $L\ge-m-\varepsilon$, the polynomial $L+m+\varepsilon$ is nonnegative and has mean $m+\varepsilon$. Theorem 2's nonnegative-polynomial inequality gives $L\le N(m+\varepsilon)$, and adding $R\le\varepsilon$ proves (19).

For sharpness put $n=N+1$, choose $A>0$, and let


$$
I(\theta)=A(F_N(\theta)-1)+\varepsilon\cos(n\theta),
\qquad 0\le\varepsilon\le A/(2n). \tag{20}
$$


The identity for the geometric sum gives, by continuity at its removable points,


$$
F_N(\theta)\ge\frac{1-\cos(n\theta)}{2n}.
$$


Thus $I+A-\varepsilon=A F_N-\varepsilon(1-\cos n\theta)\ge0$, with equality at the nontrivial $n$th roots. Also $I\le NA+\varepsilon$, with equality at zero. Consequently $m=A-\varepsilon$ and $M=NA+\varepsilon$, proving equality in (19). The parameter condition is precisely $\varepsilon/m\le1/(2N+1)$. $\square$

**Corollary 10 (measurement and truncation certificate).** Under the continuous zero-mean and orientation assumptions of Theorem 9, every zero-mean degree-$N$ approximation $L$ to a measured current satisfies


$$
\|I-L\|_\infty\ge\frac{(M-Nm)_+}{N+1}. \tag{21}
$$


If certified extrema obey $M\ge M_{\rm lo}$ and $m\le m_{\rm hi}$, the computable lower bound $(M_{\rm lo}-Nm_{\rm hi})_+/(N+1)$ remains valid. Under a known relative tail bound $\varepsilon/m\le\rho$,


$$
N+1\ge\frac{2}{(1-\eta)(1+\rho)}. \tag{22}
$$


These certificates require genuine uncertainty bounds on the extrema or tail. A finite phase grid alone does not certify global maxima and minima. With an independent Lipschitz bound $K$ and maximum distance $h$ to the nearest measured phase, the true extrema are within $Kh$ of the corresponding grid extrema; this follows directly from the Lipschitz inequality. Noise bounds can be added to those deterministic error intervals. No inference of a material's microscopic pairing mechanism follows from (21).


# Part II. Two microscopic arms and useful current

## T1. Exact model and quantities

For `0 < tau < 1`, define the full, untruncated, zero-temperature current


$$
j_\tau(\theta)=\frac{\tau\sin\theta}
 {\sqrt{1-\tau\sin^2(\theta/2)}}.
$$


For two independent single-channel arms with equal common current scale, no
loop inductance and imposed phase difference `phi`, use


$$
I(\theta)=j_{\tau_1}(\theta)+j_{\tau_2}(\theta-\phi),
\qquad 0<\tau_1,\tau_2\le T<1.
$$


The sole arm amplitudes are the ones already determined by the transmissions;
there are no additional independently adjustable weights. Put


$$
C_+(I)=\max I,\quad C_-(I)=-\min I,\quad
M(I)=\max(C_+,C_-),\quad m(I)=\min(C_+,C_-),
\quad \eta(I)=\frac{M-m}{M+m}.
$$


All currents are zero mean, nonzero, continuous, and periodic, so both
`C_+` and `C_-` are positive. To check nonvanishing for the whole stated class,
the first sine Fourier coefficient of `j_tau` is strictly increasing in `tau`:
its defining integral has integrand proportional to
`tau sin(theta)^2 / sqrt(1-tau sin(theta/2)^2)`, strictly increasing except on a
null set. Cancellation of the first harmonic of `I` would therefore force
`phi=pi (mod 2 pi)` and `tau_1=tau_2`. But in that case, for example at
`theta=pi/3`, the two denominators differ and their oppositely signed numerators
do not cancel. Thus the full current cannot vanish identically. Define


$$
\mathcal E(T)=\sup_{0<\tau_i\le T,\,\phi}\eta(I),
$$


and, for a fixed dimensionless `kappa > 0`, define the usable-current constrained
optimum


$$
\mathcal E_\kappa(T)=
\sup\{\eta(I):0<\tau_i\le T,\ \phi\in\mathbb R,
                       \ M(I)\ge\kappa T^2\}.
$$


This is a supremum of a stated mathematical class; `M` is a static critical
current and is not a thermodynamic conversion efficiency or a measured
noise-activated switching current. The constrained set is nonempty for all
sufficiently small `T`, for instance by using aligned arms. For any finite `T`
where that constrained set is empty, define `E_kappa(T)=0`; this convention
has no effect on the small-`T` limit.

## T2. Main theorem

Define, for `P >= 1`,


$$
Q(P)=
\begin{cases}
1+(P-1)^2/8,&1\le P\le5,\\
P-2,&P\ge5,
\end{cases}
\qquad H(P)=\frac{P-Q(P)}{P+Q(P)}.
$$


**Theorem T1 (microscopic tunnel frontier).** In the exact two-arm model above,


$$
\lim_{T\downarrow0}\mathcal E(T)=\frac13.
$$


For every fixed `kappa > 0`,


$$
\boxed{\quad
\lim_{T\downarrow0}\mathcal E_\kappa(T)=F(\kappa):=
\begin{cases}
1/3,&0<\kappa\le3/4,\\
H(4\kappa),&\kappa>3/4.
\end{cases}\quad}
$$


In particular, the second branch has the explicit form


$$
F(\kappa)=
\begin{cases}
\displaystyle\frac{4\kappa-1-(4\kappa-1)^2/8}
 {4\kappa+1+(4\kappa-1)^2/8},&3/4<\kappa\le5/4,\\[2mm]
\displaystyle\frac1{4\kappa-1},&\kappa\ge5/4.
\end{cases}
$$


Both transition values are included by continuity. These formulas are limits
of optima over the full microscopic CPRs, not optima obtained by declaring an
uncontrolled two-harmonic truncation exact.

**Theorem T2 (sharp absolute asymmetry scale).** For the same microscopic class,


$$
\lim_{T\downarrow0}\frac1{T^2}
\sup_{0<\tau_i\le T,\,\phi}|C_+(I)-C_-(I)|=\frac12.
$$


**Theorem T3 (necessary interference matching).** Fix `delta > 0`. Along any
sequence with `t=max(tau_1,tau_2) -> 0` and `eta(I) >= delta`,


$$
M(I)=\Theta_\delta(t^2),\qquad
|\tau_1-\tau_2|=O_\delta(t^2),\qquad
\operatorname{dist}(\phi,\pi+2\pi\mathbb Z)=O_\delta(t).
$$


The two arm transmissions are therefore asymptotically equal. In particular,
positive limiting efficiency forces a quadratic usable-current scale even
though the sum of the uncancelled single-arm current scales is linear in `t`.
These are necessary conditions; they alone do not assert a positive efficiency.
If a design instead requires `M(I) >= gamma T` for a fixed `gamma > 0`, then


$$
\eta(I)\le\frac{T}{2\gamma}+O_\gamma(T^2).
$$


The last bound is a uniform necessary estimate, not a claim that its leading
coefficient is optimal under the linear-current constraint.

## T3. Uniform microscopic expansion

For `0 < tau <= t <= 1/2`, Taylor's theorem for
`f(z)=(1-z)^(-1/2)` gives


$$
j_\tau(\theta)
 =\left(\tau+\frac{\tau^2}{4}\right)\sin\theta
  -\frac{\tau^2}{8}\sin2\theta+R_\tau(\theta),
\qquad
\|R_\tau\|_\infty\le C_0\tau^3,
$$


where one may take `C_0=3 sqrt(2)/2`. Indeed,
`f''(z)=3(1-z)^(-5/2)/4`; its second-order Taylor remainder after the linear
term is at most `3(1-t)^(-5/2) z^2/8`, and
`sin(theta) sin^2(theta/2)=(sin(theta))/2-(sin(2theta))/4`.

Write


$$
r_i=\tau_i+\tau_i^2/4,\qquad S_2=\tau_1^2+\tau_2^2,
$$


and


$$
I=I_2+R,\quad
 I_2=\operatorname{Im}(z e^{i\theta}+w e^{2i\theta}),
\quad z=r_1+r_2e^{-i\phi},\quad
 w=-\frac{\tau_1^2+\tau_2^2e^{-2i\phi}}8.
$$


Then


$$
\|R\|_\infty\le C_0 t S_2\le2C_0t^3,
 \qquad |w|\le S_2/8.
$$


Every estimate is uniform in both transmissions and the phase, including the
nearly cancelling regime. The expansion does not divide by a first-harmonic
amplitude, which could vanish.

### T3.1 Nonvanishing quadratic scale

Let `range(h)=max h-min h`. Any nonzero Fourier-harmonic amplitude of a real
periodic function is at most its range: subtract its midrange constant and
bound the modulus of the corresponding normalized Fourier integral.

If `cos(phi) <= -1/2`, rotating the numerator of `w` by `e^(i phi)` shows


$$
|w|\ge S_2|\cos\phi|/8\ge t^2/16.
$$


Otherwise `|cos(phi/2)|>1/2`, and rotating `z` by `e^(i phi/2)` gives


$$
|z|\ge(r_1+r_2)|\cos(\phi/2)|>t/2\ge t^2/2.
$$


Consequently,


$$
\operatorname{range}(I_2)\ge t^2/16,
 \qquad
 \operatorname{range}(I)\ge t^2/16-4C_0t^3.
$$


For all sufficiently small `t`, this yields `M(I) >= t^2/64`. The constant
is deliberately nonsharp and only prevents loss of relative control.

### T3.2 Universal asymmetry estimate

The first harmonic `Im(z exp(i theta))` has equal positive and negative
critical magnitudes. Extrema change by at most the uniform norm of a
perturbation. Therefore


$$
|C_+-C_-|
 \le2\left(\frac{S_2}{8}+C_0tS_2\right)
 =\frac{S_2}{4}+2C_0tS_2
 \le\frac{t^2}{2}+4C_0t^3.                    \tag{A}
$$


This proves the upper half of Theorem T2, uniformly even outside the
interference boundary layer. It also proves the last estimate in T3 by dividing
(A), with `t<=T`, by `M+m >= M >= gamma T`.

## T4. Necessary tuning and classification of all nonzero-efficiency limits

Suppose `eta >= delta > 0`. From (A),


$$
M+m\le\frac{S_2/4+2C_0tS_2}{\delta}=O_\delta(t^2).
$$


Together with Section T3.1 this proves `M=Theta_delta(t^2)`.

The difference between `I` and its first harmonic is `O(t^2)`, so the first
harmonic amplitude satisfies `|z|=O_delta(t^2)`. Since


$$
|\tau_1-\tau_2|\le|r_1-r_2|\le|z|,
$$


we get `|tau_1-tau_2|=O_delta(t^2)`. Also


$$
|z|\ge(r_1+r_2)|\cos(\phi/2)|\ge t|\cos(\phi/2)|.
$$


Reduce `phi` modulo `2 pi` to `[0,2 pi]`. If `d=|phi-pi|`, then
`|cos(phi/2)|=sin(d/2)>=d/pi`; thus `d=O_delta(t)`.
This proves T3.

Now pass to an arbitrary subsequence on which


$$
a=\lim\frac{\tau_1-\tau_2}{t^2},\qquad
 b=\lim\frac{\phi-\pi}{t}
$$


exist. Boundedness just proved permits such further subsequences. Both
`tau_i/t -> 1`. Expanding the first harmonic after `phi=pi+O(t)` and using the
uniform remainder gives uniform convergence on the entire phase circle:


$$
\frac{I(\theta)}{t^2}\longrightarrow
 J_{a,b}(\theta):=a\sin\theta+b\cos\theta-\frac14\sin2\theta.       \tag{B}
$$


For completeness, the first-harmonic sine coefficient is
`r_1-r_2 cos(phi-pi)=(tau_1-tau_2)+O_delta(t^3)`, its cosine coefficient is
`r_2 sin(phi-pi)=bt^2+o(t^2)`, and the second-harmonic coefficient converges to
`-sin(2 theta)/4`. All discarded terms are uniform because `a,b` stay bounded.

Conversely, every `J_{a,b}` in (B) is realized as a uniform limit with the
largest transmission equal to `T`: for fixed finite real `a,b`, take


$$
\tau_1=T-\max(0,-a)T^2,\qquad
 \tau_2=T-\max(0,a)T^2,\qquad
 \phi=\pi+bT.                                                   \tag{C}
$$


For sufficiently small `T`, these transmissions are positive and at most `T`.
Their difference is exactly `a T^2`; the uniform expansion proves (B) with
`t=T`. Thus every positive-efficiency boundary-layer limit has the form (B),
and every member of (B) is realizable. The positive-efficiency limit shapes
are exactly those members with `eta(J_{a,b})>0`; the family also contains
zero-efficiency members, such as `a=b=0`.

## T5. The inherited degree-two envelope and explicit extremizers

The following is the degree-two specialization of the case's already proved
harmonic-amplitude theorem. It is not a new abstract Fourier extremal result.
Let `J` be any real, zero-mean degree-two current whose second-harmonic amplitude
is `A>0`. Write `M=max(max J,-min J)`, `m=min(max J,-min J)`.
Then `P=M/A >= 1` and


$$
m\ge A Q(P).                           \tag{D}
$$


Here is the explicit inversion of the old theorem. Its coefficient constraint
is `A<=m`. For `A<=m<=3A`, that theorem gives


$$
M\le A+2\sqrt{2A(m-A)};
$$


for `m>=3A`, it gives `M<=m+2A`. Both right sides are increasing in `m`, agree
at `m=3A, M=5A`, and their inverses are exactly (D).

Attainment is elementary and can be independently verified without relying on
the old equality classification:

* For `1<=P<=5`, use `J(u)=A cos(2u)+A(P-1) cos(u)`. Writing `v=cos(u)` makes
  this `A(2v^2-1+(P-1)v)`. Its largest positive value is `AP`, and its minimum
  is `-A[1+(P-1)^2/8]`, attained at `v=-(P-1)/4`. The positive side has larger
  magnitude throughout `1<=P<=5`.
* For `P>=5`, use `J(u)=A cos(2u)+A(P-1) sin(u)`. Writing `v=sin(u)` gives
  `A(1-2v^2+(P-1)v)`, increasing on `[-1,1]` when `P>=5`. Its extrema are
  `A(P-2)` and `-AP`. This achieves `m=A(P-2)`.

By a phase rotation, the second harmonic in either construction can be made
`-A sin(2 theta)`; the resulting first-harmonic coefficients are unrestricted
real numbers. Therefore with `A=1/4`, all these extremizers belong to the
attainable limit class (B).

It follows from (D) that the maximum efficiency at fixed `P` is exactly
`H(P)`. On the first branch its derivative has the sign of


$$
Q(P)-Pq'(P)=(9-P^2)/8;
$$


on the second branch `H(P)=1/(P-1)`. Hence `H` increases up to `P=3`, decreases
afterwards, and has unique maximum `H(3)=1/3`.

## T6. Proof of the complete constrained frontier

### Upper bound

Choose any sequence `T_k -> 0` and feasible currents with
`M(I_k)>=kappa T_k^2`. If a subsequential limiting efficiency is zero, the desired
upper bound is automatic because `F(kappa)>0`. Otherwise restrict to a
subsequence with `eta(I_k)>=delta>0`.

Let `t_k=max(tau_1,tau_2)`. Section T4 gives `M=O_delta(t_k^2)`, so feasibility
implies `t_k/T_k` is bounded away from zero. Passing to a further subsequence,
let `t_k/T_k -> s in (0,1]` and use (B). Extrema converge under uniform
convergence. Define `P=4 M(J_{a,b})`; by (D), `P>=1`, and feasibility gives


$$
\kappa\le \lim M(I_k)/T_k^2=s^2P/4\le P/4.
$$


Consequently `P>=4 kappa`. By (D),


$$
\lim\eta(I_k)=\eta(J_{a,b})\le H(P)
 \le\sup_{P\ge\max(1,4\kappa)}H(P)=F(\kappa).
$$


This sequential argument applies to arbitrary near-maximizing sequences and
proves the required uniform limsup bound for the original optima.

### Lower bound and boundary cases

Choose any `P>max(3,4 kappa)`. Section T5 supplies a limit waveform with
`M=P/4` and efficiency `H(P)`; (C) realizes it with transmissions at most `T`.
Uniform convergence gives `M(I)/T^2 -> P/4 > kappa`, so it is feasible for all
sufficiently small `T`. Thus `liminf E_kappa(T)>=H(P)`. Let
`P` decrease to `max(3,4 kappa)`. Continuity of `H` proves the matching lower
bound, including `kappa=3/4` and `kappa=5/4`. The strict margin before taking
this limit avoids an unsupported assertion that a finite-`T` construction
satisfies a current constraint exactly at the limiting boundary.

For the unconstrained optimum, the same upper argument with any positive
limiting efficiency bounds it by `1/3`; a `P=3` construction reaches that
limit. This proves Theorem T1.

For Theorem T2, choose any fixed `P>=5` in the second construction of Section T5
and realize it through (C). Then


$$
|C_+-C_-|/T^2\longrightarrow (P-Q(P))/4=1/2.
$$


Combined with (A), this proves the sharp limit.

## T7. Explicit maximum-efficiency family

For a convenient family, take


$$
\tau_1=T,\qquad \tau_2=T-\frac{T^2}{2\sqrt2},\qquad
 \phi=\pi+\frac{T}{2\sqrt2}.
$$


Then


$$
I/T^2\to\frac{\sin\theta+\cos\theta}{2\sqrt2}
               -\frac14\sin2\theta.
$$


With `u=theta-pi/4`, this equals `cos(u)/2-cos(2u)/4`. Its maximum is `3/8`
and its minimum `-3/4`. Thus `M/T^2 -> 3/4`, `m/T^2 -> 3/8`, and `eta -> 1/3`.
The arbitrary phase orientation is irrelevant to absolute efficiency.

## T8. Explicit finite-transmission certificates

The limiting frontier admits uniform finite-parameter enclosures, although
these enclosures are not asserted to be exact finite-`T` optima.

**Proposition T4 (finite upper certificate).** Put `delta_T=2 C_0 T`. Whenever
`0< T<=1/2` and `delta_T< kappa/3`,


$$
\mathcal E_\kappa(T)\le
\min\left\{1,F(\kappa-\delta_T)
          +\frac{2\delta_T}{\kappa-\delta_T}\right\}.             \tag{E}
$$


**Proof.** Let `I_2` be the second-order polynomial in Section T3, with sorted
critical magnitudes `M_2,m_2`. The remainder is at most
`epsilon=delta_T T^2`. Hence `M_2>=M-epsilon>=(kappa-delta_T)T^2`.
The second-harmonic amplitude `A=|w|` is at most `T^2/4`. If `A=0`, its efficiency
is zero. Otherwise (D) yields `eta(I_2)<=H(M_2/A)<=F(kappa-delta_T)`.
The classical degree-two ratio bound gives `m_2>=M_2/2>epsilon` under the stated
condition. Since both sorted critical magnitudes change by at most `epsilon`,
and `(M-m)/(M+m)` increases with `M` and decreases with `m`,


$$
\eta(I)\le\eta(I_2)+\frac{2\epsilon}{M_2+m_2}
 \le F(\kappa-\delta_T)+\frac{2\delta_T}{\kappa-\delta_T}.
$$


This is uniform over the full microscopic feasible set. The final clipping
uses `eta<1`. The same proof permits any larger valid constant in place of
`C_0`; for fully rational certificates one may take `C_0=9/4`.

**Proposition T5 (finite constructive certificate).** In construction (C),
write `alpha_2=max(0,a)` and suppose `0< T<=1/2` and
`T max(0,a,-a)<1`. Then


$$
\left\|I/T^2-J_{a,b}\right\|_\infty\le C(a,b,T)T,
$$


where


$$
C(a,b,T)=\frac{3|a|}{4}
 +\frac{b^2}{2}(1+T/4)
 +|b|(\alpha_2+1/2)
 +(1+T/4)\frac{|b|^3T}{6}+2C_0.                                 \tag{F}
$$


**Proof.** The normalized difference is bounded by the sum of the coefficient
errors and the microscopic Taylor remainder. The first-harmonic sine
coefficient error, before dividing by `T^2`, is at most


$$
\frac{|a|}{2}T^3+
 \frac{b^2}{2}(1+T/4)T^3;
$$


use `|tau_1^2-tau_2^2|<=2|a|T^3` and `1-cos(bT)<=b^2T^2/2`.
The cosine coefficient error is at most


$$
|b|(\alpha_2+1/4)T^3
 +(1+T/4)|b|^3T^4/6;
$$


use `|r_2-T|<=(alpha_2+1/4)T^2` and
`|sin(bT)-bT|<=|b|^3T^3/6`. The second-harmonic error is at most
`(|a|/4+|b|/4)T^3`, by `|tau_i^2-T^2|<=2 alpha_i T^3`,
`alpha_1+alpha_2=|a|`, and the Lipschitz bound for sine under a shift `2bT`.
The two microscopic remainders contribute at most `2C_0T^3`. Adding these
bounds proves (F).

For an extremizer of Section T5, put `e=C(a,b,T)T`. If


$$
P/4-e\ge\kappa,\qquad Q(P)/4>e,
$$


then this exact microscopic device meets the usable-current constraint and


$$
\eta(I)\ge\max\{0,H(P)-8e/(P+Q(P))\}.                          \tag{G}
$$


Indeed, the sorted critical magnitudes of `I/T^2` are within `e` of `P/4,Q(P)/4`.
The monotonicity argument used above gives (G). These conditions are explicit
sufficient certificates, not a claim that the conservative remainder constants
are sharp.

For rational, reproducible certificates take `B=(P-1)/4`. The two constructions
in Section T5 use `|a|=|b|=B/sqrt(2)<=B`. Replacing both absolute values and
`alpha_2` in (F) by `B`, and replacing `C_0` by `9/4`, supplies the rational upper
bound


$$
C_B(T)=3B/4+B^2(1+T/4)/2+B(B+1/2)
              +(1+T/4)B^3T/6+9/2.
$$


Thus all endpoints in (E) and (G) can be calculated with exact rational
arithmetic when `P,kappa,T` are rational, while the actual device parameters
contain only the stated square root and phase offset.

## T9. Attribution and source positioning

The physical short-junction model is the one already identified in the case's
source comparison with Seoane Souto, Leijnse and Schrade, Physical Review Letters
129,267702 (2022), DOI `10.1103/PhysRevLett.129.267702`, author version
<https://arxiv.org/abs/2205.04469>. The numerical high-transmission benchmark is
also discussed by Ciaccia et al., Physical Review Research 5,033131 (2023), DOI
`10.1103/PhysRevResearch.5.033131`.

The small-transmission Fourier expansion is established background, for example
Willsch et al., author supplementary material Eq. (S16),
<https://arxiv.org/html/2302.09192v3>. Its coefficients are rederived with an
explicit uniform remainder here. Two-harmonic SQUID combinations are also
established; see Fominov and Mikhailov, Physical Review B 106,134514 (2022), author
version <https://arxiv.org/abs/2208.10856>. The abstract degree-two efficiency
ceiling and its old conditional-amplitude envelope are not new results.

The candidate increment is the optimization over the actual two-arm microscopic
parameter class through a singular interference limit: the uniform optimum,
the complete usable-current frontier, the necessary tuning, the matching
absolute-asymmetry scale and the explicit finite-parameter certificates. A
bounded literature search has not established global priority; that assessment
must remain separate from the mathematical derivation.

## T10. Scope of what remains unproved

No formula for `E(T)` at an arbitrary fixed positive `T` has been proved here.
The high-transmission limit `T -> 1`, finite-temperature robustness, noisy
control, inductance, channel multiplicity, nonidentical gaps and independent
arm-weight optimization remain outside these theorems. The optimized quantity
is a static critical current, not a key rate, dissipated power or dynamic
rectification efficiency.

The file `numerical_scout.py` and its JSON output are explicitly uncertified
numerical scouting. They suggest a high-transmission optimum near 0.374, but
neither global optimizer location nor high-transmission asymptotics is a
conclusion of this note. The proof above does not rely on those computations.

# Part III. Positive resource costs and transparency ceilings

## R0. Model and resource

For 0 < tau < 1 let


$$
j_\tau(\theta)=\frac{\tau\sin\theta}{\sqrt{1-\tau\sin^2(\theta/2)}}.
$$


An implementation consists of finitely many arms,


$$
I(\theta)=\sum_{i=1}^N w_i j_{\tau_i}(\theta-\phi_i),\quad
 w_i\ge0,\quad 0<\tau_i\le T<1,\quad B=\sum_iw_i>0.
$$


Zero weights may be omitted. Exclude I identically zero. Orient the current so that M=max I >= m=-min I>0; reversal is implementable by replacing every phi_i by -phi_i and using the oddness of j_tau. Set r(I)=m/M and eta(I)=(1-r)/(1+r).

Define


$$
C_T(r)=\inf\{B/M: I\text{ is such a finite positive-arm implementation},\ r(I)\le r\},\qquad0< r<1.
$$


The weight is a positive arm energy/current scale, not a signed Fourier amplitude or a junction count. In the classical two-tunnel-junction series arm of Bozkurt et al., E=E_1+E_2 and tau=4E_1E_2/E^2; the physical arm energy is -E sqrt(1-tau sin^2(theta/2)). Its physical current is E j_tau/(4 varphi_0), with varphi_0=hbar/(2e). Thus w=E and B is exactly the sum of the two positive junction energies over all arms, while the rescaled current is 4 varphi_0 times physical current. Every E>0 and 0< tau<1 is realizable within that ideal model by E_{1,2}=E(1 +/- sqrt(1-tau))/2. Loop inductance, charging energy and switching dynamics are excluded. In the equal-gap microscopic-channel model arbitrary real w is an effective-strength relaxation; no equality with an integer channel count or normal conductance is asserted.

Write


$$
q=q(T)=\frac{1-\sqrt{1-T}}{1+\sqrt{1-T}},\qquad
 a=a(T)=-\log q=2\operatorname{artanh}\sqrt{1-T}.
$$


## R1. A uniform nonzero harmonic certificate

Write j_tau(theta)=sum_{k>=1} b_k(tau) sin(k theta). Then for k>=1 and q_tau=q(tau),


$$
\frac{16k}{\pi(4k^2-1)}q_\tau^k
 \le |b_k(\tau)|\le4q_\tau^k,\qquad
 \operatorname{sign}b_k=(-1)^{k-1}.                         \tag{R1}
$$


Consequently all harmonics are nonzero and, uniformly over arbitrary mixed transparencies tau_i<=T,


$$
\|I-I_{\le D}\|_\infty\le\frac{4Bq^{D+1}}{1-q}.          \tag{R2}
$$


Proof. The change of parameter tau=4q/(1+q)^2 gives


$$
\sqrt{1-\tau\sin^2(\theta/2)}
 =\frac{\sqrt{1+2q\cos\theta+q^2}}{1+q}.
$$


Put d_k=binom(2k,k)/(4^k(2k-1)) for k>=1. The binomial series is
(1-z)^{1/2}=1-sum_{k>=1}d_k z^k, with d_k>0,
d_{k+1}/d_k=(2k-1)/(2k+2)<1 and sum d_k=1. For
H_q(theta)=sqrt(1-2q cos(theta)+q^2), its kth complex Fourier coefficient is


$$
g_k(q)=q^k\left[-d_k+\sum_{l\ge1}d_{k+l}d_lq^{2l}\right].
$$


The bracket is negative: the positive sum is at most d_k(1-sqrt(1-q^2))< d_k. Its negative magnitude decreases as q increases, so


$$
-g_k(q)\ge q^k[-g_k(1)].
$$


Absolute summability of the binomial coefficients permits q upward to 1. Direct integration of H_1(theta)=2|sin(theta/2)| gives
-g_k(1)=4/[pi(4k^2-1)]. On the other side, -g_k(q)<=d_kq^k. Differentiating the absolutely convergent Fourier series for q<1 and using j_tau=4 d[-sqrt(1-tau sin^2(theta/2))]/dtheta yields


$$
|b_k(\tau)|=\frac{8k[-g_k(q)]}{1+q}.
$$


The lower estimate in R1 follows from 1+q<=2. Since k d_k<=1/2 (by the displayed recurrence), the upper bound is at most 4q^k. All signs follow from the phase shift by pi. Summing the positive harmonic-amplitude bounds and using q(tau_i)<=q(T) gives R2. This is a self-contained proof of the certificate; the harmonic expansion and attenuation as a physical phenomenon are established antecedents, not claimed new.

## R2. Global resource lower bound

For every 0< r<=1/2,


$$
\boxed{\quad C_T(r)\ge\frac{(1-q)r^2}{4}\,q^{-\lfloor1/r\rfloor}.\quad}       \tag{R3}
$$


This lower bound permits any finite number of arms, arbitrary nonnegative strengths, arbitrary phases and different transparencies up to T.

Proof. Let D=floor(1/r)-1>=1. Apply the small-tail Fejer certificate (Theorem 9 in Part I) to I=I_{<=D}+R:


$$
M\le Dm+(D+1)\|R\|_\infty.
$$


Since m<=rM, 1-Dr>=r and D+1<=1/r, it follows that ||R||_infty>=r^2 M. Combine this with R2, whose exponent is D+1=floor(1/r), to obtain R3. No assumption about a Fourier cutoff of the actual device is introduced.

## R3. Positive finite-arm construction

For each 0< r<=1/2 choose


$$
D=\lceil1/r\rceil+1,\quad \epsilon=r^2/16,\quad
 \bar B=\frac{\pi(D+2)}6 q^{-D}.                           \tag{R4}
$$


There is an implementation with all tau_i=T, B<=bar B, M>=1-epsilon and r(I)<=r. Its number of arms can be any integer satisfying


$$
N\ge2D+1,\qquad
 N\ge D+\left\lceil\frac{\log[4\bar B/((1-q)\epsilon)]}{a}\right\rceil.        \tag{R5}
$$


In particular,


$$
\boxed{\quad C_T(r)\le\frac{\pi(D+2)}{6(1-r^2/16)}q^{-D}.\quad}             \tag{R6}
$$


For fixed T the construction uses N=2/r+O_T(log(1/r)) arms, even though their total energy can be exponential in 1/r.

Proof. Use the classical target P_D=(F_D-1)/D. Its positive peak is 1 and negative peak magnitude 1/D, and its kth complex Fourier coefficient is
c_k=(1-k/(D+1))/D for 1<=k<=D. Let h_k=b_k(T)/(2i) be the kth coefficient of j_T. The real density


$$
p(\phi)=B+2\operatorname{Re}\sum_{k=1}^D(c_k/h_k)e^{ik\phi},\qquad
 B=2\sum_{k=1}^D|c_k/h_k|,
$$


is nonnegative. With normalized circle measure its convolution with j_T is exactly P_D. By R1,


$$
B=\frac4D\sum_{k=1}^D\frac{1-k/(D+1)}{|b_k(T)|}
 \le\frac\pi D\sum_{k=1}^D k(1-k/(D+1))q^{-k}
 \le\frac{\pi(D+2)}6q^{-D}.
$$


The last equality uses sum_{k=1}^D k(1-k/(D+1))=D(D+2)/6. This proves the claimed budget for a density, but the final implementation must be finite. Put phi_j=2pi j/N and w_j=p(phi_j)/N. These weights are nonnegative and sum exactly to B. Root-of-unity quadrature shows that all Fourier modes $|k|< N-D$ agree with the target when $N>2D$. Every remaining output mode has amplitude at most B|b_k(T)| because the finite positive measure has total mass B. Therefore


$$
\|I_N-P_D\|_\infty\le\frac{4Bq^{N-D}}{1-q}\le\epsilon.
$$


This is a continuous-domain error estimate, not a phase-grid observation. It gives M>=1-epsilon and m<=1/D+epsilon. Since 1/D<=r/(1+r) and epsilon=r^2/16<=(r-1/D)/(1+r), the ratio is at most r. The positive orientation holds for r<=1/2. Equations R5 follow. Taking logarithms of R4-R5 yields the stated arm count for fixed T. Fourier inversion and positive-baseline synthesis are explicitly inherited methods; positivity, continuous-domain finite alias control, and the exact resource interpretation are essential implementation obligations.

## R4. Sharp fixed-ceiling rate

For every fixed 0< T<1,


$$
\lim_{r\downarrow0}r\log C_T(r)=a(T).
                                                               \tag{R7}
$$


Equivalently, if K_T(eta)=C_T((1-eta)/(1+eta)), then


$$
\lim_{\eta\uparrow1}(1-\eta)\log K_T(\eta)
 =2\log\frac{1+\sqrt{1-T}}{1-\sqrt{1-T}}.                       \tag{R8}
$$


Proof. Take logarithms in R3 and R6, and use floor(1/r)=1/r+O(1), D=1/r+O(1), and r log r->0. These are infima over actual finite positive-arm devices, so the lower and upper statements refer to the same class. The coefficient 2 in R8 is only the conversion from critical-current ratio to efficiency. The underlying exponential mechanism is inherited, not a new general spectral theorem.

The budget statement is about positive static circuit energies at fixed useful critical current. It does not assert that this energy is dissipated in each switching event or that a low number of arms means low total energy. It also does not compare to driven or multi-terminal devices outside the model.

## R5. Uniform polynomial-resource boundary as the ceiling changes

Let T=T(r) be any function with values in (0,1), and a(r)=-log q(T(r)). Then the following are equivalent:

1. There exist constants C,p and r_0>0 such that C_{T(r)}(r)<=C r^{-p} for 0< r< r_0.
2. a(r)=O(r log(1/r)).
3. 1-T(r)=O(r^2 log^2(1/r)).

When these hold there are implementations with polynomially bounded total positive energy and a polynomially bounded number of arms. Thus changing the ceiling is not the same limiting operation as fixing it first.

Proof of necessity. If a<=r the required bound holds immediately. Otherwise a>r. For 0< a<=1, 1-e^{-a}>=a/2>=r/2; for a>=1 it is at least 1-e^{-1}. Hence log(1-q)>=log r-O(1) in the nontrivial case. R3 and floor(1/r)>=1/(2r) give


$$
\log C_{T(r)}(r)\ge\frac{a(r)}{2r}-3\log(1/r)-O(1).
$$


A polynomial upper bound therefore implies a(r)=O(r log(1/r)).

Proof of sufficiency and finite arm count. Select an effective common transparency no greater than the ceiling by using
a_eff=max(a(r),r^2), q_eff=exp(-a_eff), T_eff=4q_eff/(1+q_eff)^2<=T(r).
Under condition 2, a_eff=O(r log(1/r)), while a_eff>=r^2. Apply R4-R6 with q_eff. Since D<=1/r+2, bar B is polynomial in 1/r. Also 1-q_eff>=a_eff/2 for all sufficiently small r, the logarithm in R5 is O(log(1/r)), and 1/a_eff<=r^{-2}. Hence N=O(r^{-2}log(1/r)) with constants depending on the polynomial-resource envelope. This is finite positive-arm synthesis in the original ceiling class. Finally sqrt(1-T)=tanh(a/2), which is comparable to a for small a. Conditions 2 and 3 are equivalent.

This is a uniform iff statement for sequences of ideal device classes. It is not a fabrication tolerance law or an assertion that the ballistic endpoint itself is a smooth current. The exact resource behavior when a/r remains bounded is not determined by R7 alone.


## R6. A distinct conductance-weighted budget

For the same mathematical finite-arm sums define


$$
A=\sum_i w_i\tau_i,\qquad
 C^G_T(r)=\inf\{A/M:r(I)\le r,\ 0<\tau_i\le T\}.
$$


This budget is different from B=sum w_i. In this subsection the microscopic interpretation of w_i is channel multiplicity or continuous channel strength, rather than the energy of a two-junction series arm. With equal gap Delta, integer channel multiplicities, spin degeneracy already included, and the short-junction normalization used here,


$$
I_{\mathrm{crit}}=\frac{e\Delta}{2\hbar}M,\qquad
 G_N=\frac{e^2}{\pi\hbar}A,\qquad
 \frac{A}{M}=\frac{\pi\Delta}{2e}\frac{G_N}{I_{\mathrm{crit}}}.
 \tag{R9}
$$


These conventions agree with Willsch et al., author supplementary Eqs. S1-S5. They do not identify the positive energy budget of a classical series arm with its normal conductance. The ratio is a static microscopic resource ratio, not dissipated switching energy.

**Proposition R6 (conductance cost).** For 0< r<=1/2, write q=q(T) and D=ceil(1/r)+1. Then


$$
\frac{(1-q)r^2}{4}\,q^{1-\lfloor1/r\rfloor}
 \le C^G_T(r)
 \le \frac{T\pi(D+2)}{6(1-r^2/16)}q^{-D}.
 \tag{R10}
$$


Consequently, for each fixed 0< T<1,


$$
\lim_{r\downarrow0}r\log C^G_T(r)=a(T).
 \tag{R11}
$$


For an arbitrary ceiling T=T(r), polynomial boundedness of C^G_{T(r)}(r) is equivalent to the three conditions in R5. It can be achieved with polynomially many positive arms when those conditions hold.

*Proof.* The coefficient identity tau=4q_tau/(1+q_tau)^2 and R1 give


$$
\frac{|b_k(\tau)|}{\tau}
 \le (1+q_\tau)^2 q_\tau^{k-1}
 \le 4q(T)^{k-1}.
$$


Thus the tail of any mixed-transparency output satisfies


$$
\|I-I_{\le n}\|_\infty
 \le \frac{4Aq^n}{1-q}.
$$


Use n=floor(1/r)-1 in the same small-tail argument as R2. This proves the lower estimate in R10. In the positive construction of R3 all transparencies equal T, so A=TB and its upper estimate follows. Taking fixed-T logarithms proves R11. For necessity in the varying-ceiling statement, if a>r, then log(1-q)>=log r-O(1). For r<=1/4, floor(1/r)-1>=1/(2r); the logarithmic lower bound therefore gives a=O(r log(1/r)). If a<=r this condition is immediate. Sufficiency uses the same effective transparency a_eff=max(a,r^2), with A=T_eff B<=B and the same polynomial finite-arm bound. This proves all assertions without assuming a positive lower bound on individual transparencies.

## R7. Integer channels preserve the rates, with a scaling qualification

Let C^{G,int}_T(r) impose the further requirement w_i in the positive integers, with zero-weight arms discarded. The fixed-T logarithmic rate in R11 and the polynomial-budget equivalence in R5 hold for this class as well. In the polynomial regime an explicit sequence has a polynomially bounded total number of channels. This statement concerns the ratio of conductance to useful current. It does not assert that arbitrarily many integer channels can be realized at a prescribed unit absolute current without changing the common physical scale.

*Proof.* The lower bounds hold because the integer class is a subclass. To obtain matching upper bounds, start from R3 with the stricter target


$$
r'=r-r^2,\qquad 0< r\le1/2,
$$


and with either the fixed T or the effective common transparency used in R5. Let its finite weights be w_1,...,w_N. Its extrema obey M>=1-(r')^2/16 and m<=r'M. Set


$$
L=\left\lceil\frac{8N}{r^2}\right\rceil,\qquad
 n_i=\lfloor Lw_i\rfloor.
$$


For every 0< tau<1, the uniform bound ||j_tau||_infty<=2 follows, for example, from


$$
\frac{|j_\tau(\theta)|^2}{4}
 =\frac{\tau^2 x(1-x)}{1-\tau x}\le1,
 \qquad x=\sin^2(\theta/2),
$$


because 1-tau x-tau^2 x(1-x)=(1-tau x)^2+tau x(1-tau)>=0. Hence


$$
\left\|\frac1L\sum_i n_i j_\tau(\cdot-\phi_i)-I\right\|_\infty
 \le\frac{2N}{L}\le\frac{r^2}{4}=:e.
$$


The normalized new peak is at least M-e>0. Its opposite peak is at most r'M+e, and


$$
(r-r')M=r^2M\ge(1+r)e
$$


since M>=1-(r')^2/16>3/4 and 1+r<=3/2. Thus the new actual ratio is at most r. The normalized new conductance satisfies A_int/L<=A, so


$$
\frac{A_{\rm int}}{M_{\rm int}}\le\frac{A}{M-e}.
$$


As r'/r->1, the construction retains the fixed-T logarithmic rate. In the polynomial regime N, B and L are all polynomially bounded, so the integer channel count sum n_i<=LB is polynomial too. Necessity follows from R6. The integer construction scales the absolute useful current by approximately L, which explains the qualification in the statement.

The same rounding argument also preserves the positive-strength B/M logarithmic rate if integer strengths themselves are the chosen mathematical budget; no equality between integer channels and classical series-junction energies is needed.

# Part IV. Common and heterogeneous transparency at the ballistic boundary

## B1. Model, resources, and what is disproved

Let


$$
j_\tau(\theta)=
 \frac{\tau\sin\theta}{\sqrt{1-\tau\sin^2(\theta/2)}},
 \qquad 0<\tau<1,
$$


$$
I(\theta)=\sum_{i=1}^N w_i j_{\tau_i}(\theta-\phi_i),
 \quad w_i>0,\quad N<\infty,\quad
 B=\sum_iw_i.
$$


The phase period is $L=2\pi$. For a nonzero output orient the phase/current sign so that


$$
M=\max I\ge m=-\min I>0,\qquad r=m/M.
$$


The resource is the total coefficient $B$ in exactly this kernel normalization. It is not replaced by RMS, $\sum w_i\tau_i$, dissipated power, or a count of physical junctions.

For an at-most-ratio target define


$$
C_{\rm mix}(r)=
 \inf\left\{\frac{B}{M}: I\text{ is a finite positive-arm sum as above},
                         \ 0< m/M\le r\right\}.
$$


The infimum is homogeneous, so requiring an arbitrary fixed $M>0$ gives the same normalized cost.

We prove a concrete upper estimate


$$
\limsup_{r\downarrow0} r C_{\rm mix}(r)
 \le C_* <\frac18,
 \tag{B1.1}
$$


with


$$
s=\frac1{16},\quad
 b=b(s):=\int_0^{\pi/2}
       \sqrt{\cos^2u+s^2\sin^2u}\,du,\quad
 k=5,\quad q=20-\frac{101}{25600},
$$


$$
B_*=10\pi+1-b,\qquad
 C_*=\frac{B_*}{4\pi q}.
 \tag{B1.2}
$$


An entirely rational upper bound is


$$
C_*<
 \frac{17297949575}{138384728064}
 =0.1249989779724831\ldots<0.125.
 \tag{B1.3}
$$


Optional 80-digit elliptic evaluation gives
$C_*=0.12499618830850387136\ldots$. This numerical value is not used to establish the strict sign.

In particular, the proposed full mixed-class asymptotic $C_{\rm mix}(r)\sim1/(8r)$ is false. In efficiency variables $\eta=(1-r)/(1+r)$, the construction has
$(1-\eta)B/M\to2C_*<1/4$, rather than $1/4$.

Equation (B1.1) is an upper bound for the mixed class. Part V proves existence of its limiting constant and gives an exact, computable variational characterization.

## B2. A useful exact differential identity

Put $s=\sqrt{1-\tau}$ and


$$
h_s(\theta)=\sqrt{\cos^2(\theta/2)+s^2\sin^2(\theta/2)},\qquad
 E_s=-h_s.
$$


Then $j_\tau=4E_s'$. Direct differentiation gives, for $s>0$,


$$
\left(\frac{d^2}{d\theta^2}+\frac14\right)E_s
 =-\nu_s,\qquad
 \nu_s(\theta)=\frac{s^2}{4h_s(\theta)^3}.
 \tag{B2.1}
$$


Here $\nu_s$ is a density with respect to ordinary $d\theta$, not normalized Haar measure. Its mass and pointwise extrema are


$$
\int_{-\pi}^{\pi}\nu_s(\theta)\,d\theta=b(s),\qquad
 \min\nu_s=\frac{s^2}{4},\qquad
 \max\nu_s=\frac1{4s}.
 \tag{B2.2}
$$


The mass identity follows by integrating (B2.1):
$\int\nu_s=\frac14\int h_s=b(s)$. The minimum is at $\theta=0$, the maximum at $\theta=\pi$.

A second useful consequence is


$$
j_\tau'(\theta)=h_s(\theta)-\frac{s^2}{h_s(\theta)^3}
 \le 1-s^2=\tau\le1.
 \tag{B2.3}
$$


Indeed, $h\mapsto h-s^2h^{-3}$ is strictly increasing on $(0,\infty)$, while $h_s\le1$. This checks the sign and normalization without a singular-limit argument.

At $s=0$ define the ballistic kernel in the a.e. sense,


$$
E_0(\theta)=-|\cos(\theta/2)|,\qquad
 j_1(\theta)=2\sin(\theta/2)\operatorname{sign}\cos(\theta/2).
$$


It has a downward jump of size four at $\theta=\pi$, and


$$
LE_0=-\delta_\pi,\qquad
 Dj_1=|\cos(\theta/2)|\,d\theta-4\delta_\pi,
 \qquad L=D^2+\frac14.
 \tag{B2.4}
$$


The signs are essential: upward jumps are not available in a positive ballistic sum.

All convolutions below use ordinary phase measure:
$(f*\mu)(\theta)=\int f(\theta-\phi)\,\mu(d\phi)$.
Let $R_\pi\mu$ denote rotation of a measure by $\pi$. Since $L$ has no zero Fourier eigenvalue on $2\pi$-periodic distributions,


$$
E_s=E_0*(R_\pi\nu_s),\qquad
 j_\tau=j_1*(R_\pi\nu_s).
 \tag{B2.5}
$$


Thus one subballistic arm can be represented by a positive ballistic phase measure of mass $b(s)>1$. That effective mass is not its physical coefficient cost, which remains one. This mismatch is the source of the counterexample.

## B3. Why the pure ballistic closure does have constant $1/8$

For clarity, this subsection treats the auxiliary class $I=j_1*\mu$, where $\mu$ is any finite positive measure of mass $B$. Peaks are essential extrema when a jump is present.

Normalize $B=1$, and consider a sequence with $r=m/M\to0$. Since $|j_1|\le2$, $M\le2$ and $m\to0$. Mean zero gives


$$
\|I\|_{L^1(d\theta)}=2\int I_+
 \le 4\pi m\longrightarrow0.
 \tag{B3.1}
$$


Every nonzero Fourier coefficient of $j_1$ is nonzero: this follows immediately from (B2.4), whose potential coefficients are proportional to
$(-1)^n/(n^2-1/4)$. Therefore every nonzero Fourier coefficient of $\mu$ tends to zero. Compactness of probability measures on the circle and uniqueness of Fourier coefficients imply
$\mu\rightharpoonup d\theta/(2\pi)$.

Write $g(\theta)=|\cos(\theta/2)|$. It is continuous, so weak convergence plus equicontinuity of its translates yields


$$
\|g*\mu-2/\pi\|_\infty\longrightarrow0.
 \tag{B3.2}
$$


Equation (B2.4) gives the distributional one-sided derivative bound
$DI\le a\,d\theta$, with $a=2/\pi+o(1)$.

For any periodic mean-zero function with that one-sided derivative bound, let $A=M+m$. Looking backward from an essential maximum, $I+m$ lies above the triangle $(A-at)_+$. The triangle fits within one period because a preceding minimum and the derivative bound imply $A\le2\pi a$. Hence


$$
2\pi m=\int (I+m)\,d\theta
 \ge \frac{(M+m)^2}{2a},
$$


$$
\frac{rB}{M}\ge \frac{(1+r)^2}{4\pi a}
 \longrightarrow\frac18.
 \tag{B3.3}
$$


The matching upper bound follows by the triangular profile and positive inversion in Section B5, omitting the fixed subballistic arm, taking $B=1$ and a slope tending to $2/\pi$ from below. Its primitive term is $O(r^2)$, so it fits inside any $o(1)$ positive slope margin that dominates $r^2$.

This proves the pure ballistic positive-measure closure constant. It does not permit replacing a variable-transparency mixture of budget $B$ by a ballistic measure of the same mass: (B2.5) gives effective mass $\sum_i w_i b(s_i)$, which need not equal $B$.

### B3.1 The common-transparency finite-arm class also has exact constant $1/8$

There is a useful stronger statement. Let $C_{\rm common}(r)$ be the same optimization as $C_{\rm mix}(r)$, except that all arms in any one design must share one transparency $\tau\in(0,1)$. The common value may depend on the target and is not bounded away from one. Then


$$
\boxed{\lim_{r\downarrow0}rC_{\rm common}(r)=\frac18.}
 \tag{B3.4}
$$


Here the resource remains $B=\sum w_i$, and the infimum uses actual finite positive-arm designs with $\tau<1$. Thus (B3.4) is not just a statement about the discontinuous closure kernel.

For the lower bound normalize $B=1$, write
$I_n=j_{\tau_n}*\mu_n$, $\mu_n(\mathbb T)=1$, and pass to subsequences of $\tau_n$. The kernels obey $|j_\tau|\le2$, so (B3.1) still gives $\|I_n\|_1\to0$.

1. If $\tau_n\to0$, (B2.3) gives $I_n'\le\tau_n$. The area argument gives
   $r_n/M_n\ge(1+r_n)^2/(4\pi\tau_n)\to\infty$.

2. If $\tau_n\to\tau_*\in(0,1)$, then $j_{\tau_n}\to j_{\tau_*}$ in $C^1$. Every nonzero Fourier coefficient of $j_{\tau_*}$ is nonzero, as verified below. A weak limit of $\mu_n$ must therefore be uniform, because its convolution with $j_{\tau_*}$ is zero. Uniform continuity of the derivative kernel yields
   $\|I_n'\|_\infty\to0$. With $a_n=\max I_n'>0$, the area bound gives
   $r_n/M_n\ge(1+r_n)^2/(4\pi a_n)\to\infty$.

3. If $\tau_n\to1$, use (B2.5) to write
   $I_n=j_1*\sigma_n$, with
   $\sigma_n=(R_\pi\nu_{s_n})*\mu_n$ positive of mass $b(s_n)\to1$.
   The same nonzero-Fourier argument shows
   $\sigma_n/b(s_n)\rightharpoonup d\theta/(2\pi)$.
   Thus $\|g*\sigma_n-2/\pi\|_\infty\to0$, and
   $DI_n\le(g*\sigma_n)d\theta$ yields
   $\liminf r_n/M_n\ge1/8$.

These cases exhaust every subsequence. The upper bound is the pure-ballistic triangular construction from Section B3, transferred to common $\tau<1$ finite positive arms by Section B6 with the fixed subballistic arm omitted. A strictly smaller starting ratio preserves the at-most target. This proves (B3.4).

For completeness, nonvanishing of the fixed-subballistic Fourier coefficients does not require a numerical observation. Write
$h_s(\theta)=\sqrt{a+c\cos\theta}$, where
$a=1-\tau/2>c=\tau/2>0$. The positive square-root integral gives, for $n\ge1$,


$$
\widehat E_s(n)
 =\frac{(-1)^n}{2\sqrt\pi}
   \int_0^\infty e^{-at} H_n(ct)t^{-3/2}\,dt,\qquad
 H_n(z)=\sum_{\ell=0}^\infty
 \frac{(z/2)^{n+2\ell}}{\ell!(n+\ell)!}>0.
 \tag{B3.5}
$$


The series is the $n$-th Fourier coefficient of $e^{z\cos\theta}$, obtained by expanding its two exponential factors. Near zero the integrand is $O(t^{n-3/2})$; at infinity $a>c$ gives integrability. Consequently $\widehat E_s(n)\ne0$, and
$\widehat j_\tau(n)=4in\,\widehat E_s(n)\ne0$.
The square-root identity follows by integrating
$(1-e^{-tx})t^{-3/2}$ by parts; there is no assumption of a positive input density in this Fourier step.

The contrast between (B3.4) and (B1.1) is a genuine mathematical distinction between homogeneous and heterogeneous transparencies. It must not be erased by describing all transparencies merely as “allowed to approach one.”


## B4. A strict, fully analytic elliptic inequality

We require $b(s)-1>\pi s^2/2$ for one explicit $s$. The following elementary bound suffices:


$$
\frac{b(s)-1}{s^2}
 \ge \frac12\log\frac1s+
       \frac{77}{240}(1-s^2)
       +\frac{s^2}{8}\log\frac1s,
 \qquad 0< s<1.
 \tag{B4.1}
$$


To prove it, rationalize the integrand and set $x=\cos u$:


$$
\frac{b(s)-1}{s^2}
 =\int_0^1
 \frac{\sqrt{1-x^2}}
      {\sqrt{x^2+s^2(1-x^2)}+x}\,dx.
 \tag{B4.2}
$$


On $0\le x\le s$, replace the numerator by $1-s^2$ and the denominator by the larger $\sqrt{x^2+s^2}+x$. With $x=sy$, the resulting integral is


$$
(1-s^2)\int_0^1(\sqrt{1+y^2}-y)\,dy
 \ge \frac{19}{30}(1-s^2).
$$


Here
$\sqrt{1+y^2}-1=y^2/(\sqrt{1+y^2}+1)\ge(2/5)y^2$, since $\sqrt2+1<5/2$.

On $s\le x\le1$,


$$
\sqrt{1-x^2}\ge1-x^2,\qquad
 \sqrt{x^2+s^2(1-x^2)}+x\le2x+\frac{s^2}{2x},
$$


$$
\frac1{2x+s^2/(2x)}
 \ge\frac1{2x}-\frac{s^2}{8x^3}.
$$


The last expression is positive on this interval. Integration gives


$$
\frac12\log\frac1s-\frac5{16}
 +\frac{5s^2}{16}+\frac{s^2}{8}\log\frac1s.
$$


Adding the two bounds proves (B4.1).

For $s=1/16$, $\log2>2/3$ gives the strict bound


$$
b(s)-1>\beta s^2,\qquad
 \beta=\frac43+\frac{77}{240}\frac{255}{256}
      =\frac{20311}{12288}.
 \tag{B4.3}
$$


Using $\pi<22/7$,


$$
\beta-\frac{22}{7}\frac{101}{200}
 =\frac{141433}{2150400}>0.
 \tag{B4.4}
$$


Consequently, for $q=4k-(101/100)s^2$ and $B_*=2\pi k+1-b(s)$,


$$
\pi q-2B_*=2(b(s)-1)-\frac{101}{100}\pi s^2>0.
 \tag{B4.5}
$$


Thus $q/B_*>2/\pi$, proving the strict sign in (B1.1)-(B1.3). A short proof of the elementary logarithm estimate is
\(\log2=\log((1+x)/(1-x))|_{x=1/3}
=2\int_0^{1/3}(1-t^2)^{-1}dt>2/3\).

## B5. Exact positive-measure synthesis of the improved triangular profile

Fix $s=1/16$, $k=5$, $q$ as above. For a small target $r>0$, set


$$
M_r=\frac{4\pi q\,r}{(1+r)^2},\qquad
 m_r=rM_r,\qquad
 A_r=M_r+m_r,\qquad
 \ell_r=\frac{A_r}{q}=\frac{4\pi r}{1+r}.
 \tag{B5.1}
$$


Define the periodic BV profile $I_r$ as follows. On
$[-\ell_r/2,\ell_r/2]$, it rises linearly at slope $q$ from $-m_r$ to $M_r$. At $\ell_r/2$ it jumps downward to $-m_r$, and equals $-m_r$ on the rest of the circle.

The mean is zero because
$2\pi m_r=A_r\ell_r/2=A_r^2/(2q)$.
Its derivative measure is


$$
DI_r=q\,1_{[-\ell_r/2,\ell_r/2]}\,d\theta
       -A_r\delta_{\ell_r/2}.
 \tag{B5.2}
$$


Let $V_r$ be the unique zero-mean periodic primitive, $V_r'=I_r$. There is one positive interval of $I_r$, so


$$
\|V_r\|_\infty\le\operatorname{osc}V_r
 =\int (I_r)_+\,d\theta=\frac{M_r^2}{2q}.
 \tag{B5.3}
$$


Define a measure in the shifted ballistic phase coordinate by


$$
\rho_r=
 \left(k-\nu_s-\frac{V_r}{16}\right)d\theta-\frac14 DI_r.
 \tag{B5.4}
$$


It consists of a density and the positive atom
$(A_r/4)\delta_{\ell_r/2}$. Its mass is


$$
\rho_r(\mathbb T)=2\pi k-b(s),
 \tag{B5.5}
$$


since $DI_r$ and $V_r\,d\theta$ both have zero total mass.

For all sufficiently small $r$, the density in (B5.4) is positive:

- Off the rising interval,
  $k-\nu_s\ge k-1/(4s)=1$, and the $V_r/16$ correction is $O(r^2)$.
- On that interval, $\nu_s(\theta)=s^2/4+O(\ell_r^2)$, while

$$
k-\frac{s^2}{4}-\frac q4=\frac{s^2}{400}>0.
$$

  Equation (B5.3) makes the remaining primitive correction $O(r^2)$.

For an explicit range, the accompanying rational certificate proves positivity for every $0< r\le10^{-4}$. It uses
$\sin^2(\theta/2)\le\theta^2/4$ and
$(1-x)^{-3/2}\le1+9x$ on $0\le x\le1/2$. The resulting uniform density bounds are positive rational numbers; no sampling of the density is used.

Take the physical ballistic phase measure
$\mu_r=R_\pi\rho_r$. Then


$$
j_1*\mu_r+j_{255/256}=I_r.
 \tag{B5.6}
$$


To check this identity, form the zero-mean primitive $V_{\rm out}$ of its left side. By (B2.1)-(B2.4),


$$
LV_{\rm out}
 =-4\rho_r-4\nu_s
   +\frac{2(\rho_r(\mathbb T)+b(s))}{\pi}
 =DI_r+\frac14V_r=LV_r.
$$


The $2\pi$-periodic operator $L=D^2+1/4$ is invertible, so
$V_{\rm out}=V_r$ and (B5.6) follows. This also fixes the $\pi$-rotation and all factors of four.

The total coefficient cost of (B5.6), charging the one subballistic arm cost one, is exactly $B_*$. Therefore


$$
\frac{rB_*}{M_r}
 =\frac{B_*}{4\pi q}(1+r)^2
 \longrightarrow C_*<\frac18.
 \tag{B5.7}
$$


The physical mechanism is not the bare creation of a negative jump. A zero-output mixture can cancel one subballistic arm with a positive ballistic background. Its cost is lower than the mass of its effective ballistic representation. A narrow positive excursion is then inserted where the remaining curvature density is smallest. That heterogeneous cancellation is absent from the pure-ballistic mass-one argument.

## B6. Recovery inside the actual finite-arm class, with all transparencies below one

The previous construction contains a ballistic kernel and a continuous positive measure. Both are auxiliary closure objects, so they must be removed.

Fix any one sufficiently small $r$ and its positive measure $\mu_r$. Let $\psi_\epsilon$ be a nonnegative smooth periodic approximate identity of integral one, and put
$\mu_{r,\epsilon}=\psi_\epsilon*\mu_r$. This is a smooth positive density with exactly the same mass.

Keep the one $\tau_0=255/256$ arm unchanged. Its output is


$$
j_1*\mu_{r,\epsilon}+j_{\tau_0}
 =I_r*\psi_\epsilon+
       j_{\tau_0}-j_{\tau_0}*\psi_\epsilon.
 \tag{B6.1}
$$


The last two terms converge uniformly to zero. The extrema of
$I_r*\psi_\epsilon$ converge to the essential extrema $M_r$ and $-m_r$: the flat negative region supplies the minimum, and values arbitrarily close to the upper end of the rising segment supply the maximum. Hence the extrema in (B6.1) converge to those of $I_r$. There is no claim of uniform approximation to the discontinuous $I_r$ itself.

For each fixed $\epsilon>0$, replace $j_1$ by $j_{\tau'}$ with $\tau'<1$ sufficiently close to one. Dominated convergence gives
$\|j_{\tau'}-j_1\|_{L^1(d\theta)}\to0$, and


$$
\|(j_{\tau'}-j_1)*\mu_{r,\epsilon}\|_\infty
 \le
 \|j_{\tau'}-j_1\|_{L^1}
 \|\mu_{r,\epsilon}\|_\infty\longrightarrow0.
 \tag{B6.2}
$$


Finally, for fixed $\tau'<1$, replace the positive smooth phase measure
$\mu_{r,\epsilon}$ by a finite positive atomic measure having the same mass. Divide the circle into sufficiently short cells, use their exact positive masses as weights, and put each mass at a point in its cell. Uniform continuity of
$j_{\tau'}(\theta-\phi)$ on the compact two-phase torus gives uniform convergence of the resulting outputs.

Thus (B5.6) is approximated in both extrema, with cost exactly $B_*$, by finitely many positive arms of transparency $\tau'<1$, plus the single positive arm of fixed transparency $\tau_0$. No negative weights, signed residual arms, zero-mean replacements for positive measures, or hidden change of resource is used.

For an at-most target $r$, start with a slightly stricter ratio
$r_0=(1-\sqrt r)r$, then choose the three approximation errors small enough that


$$
\frac{m_{\rm actual}}{M_{\rm actual}}\le r,\qquad
 M_{\rm actual}/M_{r_0}\to1.
$$


This is possible because the gap is strictly positive for each fixed $r$, and each approximation has an arbitrarily small error. Since $r/r_0\to1$, equation (B1.1) follows. Rescaling all weights fixes any desired actual positive peak without changing ratio or $B/M$.

If one instead parameterizes by the actual achieved ratio, choose errors
$o(m_{r_0})$. Then
$r_{\rm actual}/r_0\to1$ and
$r_{\rm actual}B/M_{\rm actual}\to C_*$, which also disproves a universal $1/8$ asymptotic along actual ratios.

This is an existence construction with a finite number of arms for every fixed target. It provides no uniform arm-count, minimum distance from $\tau=1$, phase-resolution, or fabrication-tolerance bound.

## B7. A valid universal bound for the full mixed class

For every allowed finite mixed-transparency sum, (B2.3) gives


$$
I'(\theta)\le\sum_iw_i\tau_i\le B.
$$


Apply the same one-sided triangle argument to the continuous nonnegative function $I+m$:


$$
2\pi m\ge\frac{(M+m)^2}{2B}.
$$


Hence, for every actual ratio,


$$
\boxed{\frac{rB}{M}\ge\frac{(1+r)^2}{4\pi}.}
 \tag{B7.1}
$$


For an at-most target $r\le1$, the function
$(1+u)^2/u$ decreases on $0< u\le1$, so every feasible design also satisfies


$$
C_{\rm mix}(r)\ge\frac{(1+r)^2}{4\pi r}.
$$


Combining this with the counterexample yields the honest current interval


$$
\frac1{4\pi}
 \le \liminf_{r\downarrow0}rC_{\rm mix}(r)
 \le \limsup_{r\downarrow0}rC_{\rm mix}(r)
 \le C_*<\frac18.
 \tag{B7.2}
$$


The two-transparency construction alone does not determine the mixed optimum. Part V resolves existence and effective characterization of that optimum and gives a stronger finite-background certificate.


# Part V. The sharp mixed-transparency limit and a near-universality theorem

This part concerns exactly the finite positive-arm class and physical coefficient
budget of R0 and B1. It does not add noise, inductance, negative weights, or a
change from energy to conductance. The endpoint kernels used in the proofs are
auxiliary compactification objects. Every upper bound is recovered by actual
finite positive-arm designs with all transparencies strictly between zero and
one. The earlier statement that existence of the mixed limit was open is
superseded by Theorem M5 below; the earlier results and their proofs remain
valid. No closed elementary evaluation of the optimal constant is asserted.

## M1. A universal finite-ratio inequality

Keep the notation


$$
h_s(x)=\sqrt{\cos^2(x/2)+s^2\sin^2(x/2)},\qquad
 b(s)=\int_0^{\pi/2}\sqrt{\cos^2 u+s^2\sin^2 u}\,du,
 \quad 0\le s\le1.
$$


Thus transparency is $\tau=1-s^2$, and an actual arm has $0< s<1$.
Define the following scalar, whose definition includes both endpoint limits:


$$
\beta=\max_{0\le s\le1}
       \left\{\frac2\pi b(s)-s^2\right\}.
 \tag{M1.1}
$$


**Theorem M1 (all-design resource lower bound).** For every finite positive-arm
design, let $M\ge m>0$, $u=m/M$, and $B=\sum_iw_i$. Then


$$
\boxed{\quad
 \frac{uB}{M}\ge
 \frac{(1+u)^2-2\pi^2u^2}{4\pi\beta}.
 \quad}
 \tag{M1.2}
$$


Consequently, for the at-most-ratio problem and $0< r<1$,


$$
C_{\rm mix}(r)\ge
 \frac{r^{-1}+2+(1-2\pi^2)r}{4\pi\beta}.
 \tag{M1.3}
$$


The bounds remain valid when their right sides are negative, in which case the
positive bound B7.1 is more informative. The estimate is uniform in arm number,
phases, strengths, and the distances of the transparencies from either endpoint.

*Proof.* Put $H(x)=\sum_iw_i h_{s_i}(x-\phi_i)$. The exact kernel identities
give


$$
I=-4H',\qquad
 I'=H-\sum_i\frac{w_i s_i^2}{h_{s_i}(x-\phi_i)^3}.
 \tag{M1.4}
$$


Since $0< h_s\le1$, the last sum is at least $\sum_iw_i s_i^2$.
Periodicity and zero mean imply


$$
\int_0^{2\pi} I_+=\int_0^{2\pi}I_-\le2\pi m,
 \qquad \operatorname{osc}H\le\tfrac14\int I_+\le\frac{\pi m}{2}.
$$


The oscillation inequality holds without any assumption about the number of
positive intervals: each increment of a periodic primitive is bounded by its
total positive variation. The mean of $H$ is
$(2/\pi)\sum_iw_i b(s_i)$. Therefore


$$
I'(x)\le
 \sum_iw_i\{2b(s_i)/\pi-s_i^2\}+\pi m/2
 \le a:=\beta B+\pi m/2.
 \tag{M1.5}
$$


For completeness, a differentiable periodic function with mean zero, extrema
$M,-m$, and derivative at most $a>0$ satisfies


$$
2\pi m=\int(I+m)\ge\frac{(M+m)^2}{2a}.
 \tag{M1.6}
$$


Indeed, going backwards from a maximum gives
$I(x_0-t)+m\ge M+m-at$ for the length $(M+m)/a$.
That length is no more than one period: take a preceding minimum in one period
and integrate the same derivative bound between it and the maximum. Integrating
the nonnegative triangle proves M1.6. Substitution of M1.5 and division by
$M^2$ proves M1.2. Finally the function
$u^{-1}+2+(1-2\pi^2)u$ is strictly decreasing on $(0,1]$.
Every design with actual ratio $u\le r$ therefore has the lower bound M1.3.
$\square$

**Lemma M2 (certified scalar constant).** The scalar in M1.1 obeys


$$
\frac2\pi<\beta<\frac{63726943}{100000000}.
 \tag{M1.7}
$$


The upper bound is certified by integer arithmetic in
`code/math_beta_certificate.py`; floating-point optimization is not used in
this certificate. A numerical value, provided only for interpretation, is
$\beta\approx0.637269425972573$.

*Proof of the analytic reduction and certificate.* Write $t=1-s^2$. The
binomial series, integrated termwise on $[0,\pi/2]$, gives


$$
\frac2\pi b(s)-s^2
 =t-\sum_{n\ge1}c_nt^n,
 \qquad
 c_n=\frac{\binom{2n}{n}^2}{16^n(2n-1)}>0.
 \tag{M1.8}
$$


The series is absolutely convergent through $t=1$: the coefficients are
positive with sum $1-2/\pi$, by monotone convergence applied to the square-root
binomial expansion. Termwise integration is first justified for $t<1$, and
then by monotone convergence of the nonnegative subtracted terms. For
$N\ge2$, the polynomial
$P_N(t)=t-\sum_{n=1}^N c_nt^n$ is an upper bound on $[0,1]$ and is strictly
concave there. The coefficient recurrence is


$$
c_1=\tfrac14,\qquad
 \frac{c_{n+1}}{c_n}=\frac{4n^2-1}{4(n+1)^2}.
$$


At $N=2048$, directed fixed-point rational intervals certify
$P_N'(995885/10^6)>0>P_N'(995886/10^6)$. Its unique maximizer lies between
these rational endpoints. Concavity bounds its maximum by the tangent at the
left endpoint, evaluated at the right endpoint. The certified upper endpoint is
$0.637269427613220301\ldots<63726943/10^8$. Each arithmetic operation in the
script rounds outward with denominator $10^{60}$; positivity of all discarded
terms makes this a global upper certificate, not a numerical maximizer search.
Strictness above $2/\pi$ follows, for example, from B4.1 for sufficiently small
positive $s$, since the logarithmic term makes
$(2/\pi)(b(s)-1)>s^2$. $\square$

## M2. A compact stationary-background problem

Here and below ordinary Lebesgue phase measure, of mass $2\pi$, is used for
convolution and curvature. Normalized phase measure is used only in explicitly
normalized Fourier coefficients.

Let $X=[0,1]\times\mathbb T$, with $s$ as its first coordinate. Let
$\mathcal Z$ be the set of probability measures $P$ on $X$ for which


$$
H_P(x):=\int_X h_s(x-\phi)\,P(ds,d\phi)
 \quad\hbox{is constant in }x.
 \tag{M2.1}
$$


These are zero-output backgrounds of unit physical coefficient mass, including
endpoint closure objects. Since $h_s$ is jointly continuous, $\mathcal Z$ is
weakly compact. It is nonempty: uniform phase at $s=0$ is one member. Write


$$
k(P)=\frac1{2\pi}\int_X b(s)\,dP,
 \qquad H_P\equiv4k(P),
$$


$$
v_P(x)=\int_{s>0}\nu_s(x-\phi)\,P(ds,d\phi),
 \qquad \nu_s(x)=\frac{s^2}{4h_s(x)^3}.
 \tag{M2.2}
$$


Define


$$
A(P)=4\{k(P)-v_P(0)\},
 \qquad a_*:=\max_{P\in\mathcal Z} A(P).
 \tag{M2.3}
$$


The first coordinate $s=0$ is excluded from the integral defining $v_P$.
Its curvature is a measure, not the pointwise limit of the densities at every
phase. This exclusion is essential and does not remove its physical mass from
$P$ or from $k(P)$.

**Lemma M3 (well-definedness and existence of a background optimizer).** For
every $P\in\mathcal Z$, $v_P$ is finite everywhere, lower semicontinuous,
and $0\le v_P\le k(P)$ pointwise. The maximum in M2.3 exists and


$$
\frac2\pi\le a_*\le\beta.
 \tag{M2.4}
$$


*Proof.* With $L=D^2+1/4$, the kernel identities in B2 give
$Lh_s=\nu_s\,dx$ for $s>0$ and $Lh_0=\delta_\pi$.
These identities can be integrated against $P$ as distributions; the
curvature masses $b(s)$ are bounded by $\pi/2$. If $P_0$ is the phase
measure carried by $s=0$, the result is


$$
R_\pi P_0+v_P(x)\,dx=k(P)\,dx.
 \tag{M2.5}
$$


Thus $v_P\le k(P)$ almost everywhere. Fatou's lemma makes $v_P$ lower
semicontinuous, because each integrand at $s>0$ is continuous and nonnegative.
Any value strictly greater than $k(P)$, including infinity, would force that
inequality on a nonempty open interval, a contradiction. This proves the
pointwise assertion.

On $X$, the function equal to $\nu_s(-\phi)$ for $s>0$ and zero for
$s=0$ is nonnegative and lower semicontinuous. Consequently its integral is
lower semicontinuous under weak convergence of probability measures. The
function $k(P)$ is continuous, so $A$ is upper semicontinuous on compact
$\mathcal Z$, and a maximum exists. Uniform ballistic phase has
$A=2/\pi$. Finally, $h_s\le1$ implies
$4v_P(0)\ge\int s^2\,dP$, where the endpoint $s=0$ contributes zero.
Hence
$A(P)\le\int\{2b(s)/\pi-s^2\}\,dP\le\beta$. $\square$

Attainment in this compactified problem is not a claim that a finite circuit
attains the sharp asymptotic constant at a positive ratio. Nor is it a claim
that an optimizing probability measure has finitely many transparencies.

## M3. An exact finite-background variational expression

A finite background consists of $J\ge0$,
$s_j\in(0,1)$, $w_j>0$, phases $\phi_j$, and a number $k>0$ with


$$
v(x)=\sum_{j=1}^Jw_j\nu_{s_j}(x-\phi_j),\qquad k\ge\max_xv(x).
$$


Put


$$
B_0=2\pi k-\sum_{j=1}^Jw_j\{b(s_j)-1\},\qquad
 q_0=4\{k-v(0)\}.
 \tag{M3.1}
$$


Require $q_0>0$. The empty choice $J=0$ is allowed. The coefficient mass
$B_0$ is strictly positive: it is the mass of the positive ballistic phase
measure $R_\pi[(k-v)dx]$ plus $\sum_jw_j$.

**Lemma M4 (finite and compact background problems agree).**


$$
\boxed{\quad
 a_*=\sup_{\text{finite backgrounds}}\frac{q_0}{B_0}.
 \quad}
 \tag{M3.2}
$$


The same supremum is obtained by requiring $k>\max v$ and rational
$s_j,w_j,\phi_j,k$, with phases expressed in radians in a fixed bounded
interval and interpreted periodically.

*Proof.* Adjoin the ballistic phase measure $R_\pi[(k-v)dx]$ to the listed
positive arms. Its total curvature is $k\,dx$. Invertibility of $L$ on
$2\pi$-periodic distributions gives a constant total potential. Normalizing
by its physical coefficient mass $B_0$ yields a member of $\mathcal Z$ with
$A=q_0/B_0$. This proves one inequality.

Conversely, fix $P\in\mathcal Z$ and its $k=k(P)$. Retain only the
submeasure with $s\ge\epsilon>0$, and write its curvature density as
$v_\epsilon$. It is continuous and $v_\epsilon\le v_P\le k$. Replace the
discarded contribution by ballistic compensation $R_\pi[(k-v_\epsilon)dx]$.
Its physical mass and available slope are


$$
B_\epsilon=2\pi k-\int_{s\ge\epsilon}(b(s)-1)dP
 =1+\int_{0< s<\epsilon}(b(s)-1)dP\longrightarrow1,
$$


$$
q_\epsilon=4(k-v_\epsilon(0))\longrightarrow A(P).
 \tag{M3.3}
$$


The mass identity uses $b(0)=1$. For fixed $\epsilon$, the kernel
$\nu_s(x-\phi)$ is jointly continuous on the compact parameter set and phase
circle. Partition the parameter set into cells and put each cell's exact mass
at a representative. The resulting finite positive measure approximates
$v_\epsilon$ uniformly and its $b$-integral accurately. Increase $k$ by
the uniform approximation error and then by an arbitrarily small positive
margin. This produces admissible finite backgrounds whose ratios approach
$q_\epsilon/B_\epsilon$.

An atom at $s=1$ contributes the constant density $w/4$, potential $w$,
and zero current. Removing it and decreasing $k$ by $w/4$ preserves
$k-v$ and $q_0$, while decreasing $B_0$ by $w$. Therefore such an atom
does not obstruct the required lower approximation of a positive ratio and
need not be included in the supremum. The added strict margin and uniform
continuity then allow rational perturbations of every finite parameter and
weight. Taking $\epsilon\downarrow0$, and then taking a maximizing $P$,
proves M3.2 and the density claim. $\square$

## M4. Existence and exact characterization of the physical limit

**Theorem M5 (sharp mixed-transparency resource limit).** The original
finite-positive-arm optimization has the limit


$$
\boxed{\quad
 c_{\rm mix}:=\lim_{r\downarrow0}rC_{\rm mix}(r)
 =\frac1{4\pi a_*}
 =\inf_{\text{finite backgrounds}}\frac{B_0}{4\pi q_0}.
 \quad}
 \tag{M4.1}
$$


This gives an exact stationary variational characterization. The constant is
computable to arbitrary prescribed accuracy by the finite certificate procedure
in M6. Its elementary closed form and the detailed support of a maximizing
background are not determined here.

### Full-class lower bound, including endpoint concentration

Normalize each physical design to $B=1$, rotate a positive maximum to zero,
and associate its probability measure $P_n$ on $X$. Let actual ratios
$u_n=m_n/M_n$ tend to zero. We first prove


$$
\liminf_n \frac{u_n}{M_n}\ge\frac1{4\pi a_*}.
 \tag{M4.2}
$$


The one-sided derivative bound $I_n'\le1$, already proved in B2.3, and the
triangle argument give
$M_n(1+u_n)^2\le4\pi u_n$. In particular $M_n\to0$ and $m_n\to0$.
Also $\|I_n\|_1\le4\pi m_n\to0$. Pass to a weakly convergent subsequence
$P_n\rightharpoonup P$ that realizes any finite putative lower limit.
Joint continuity of $h_s(x-\phi)$, uniformly over its compact domains, implies
uniform convergence of $H_{P_n}$ to $H_P$. The oscillation bound in M1
implies that this limit is constant, so $P\in\mathcal Z$.

Choose continuous cutoffs
$\chi_N(s)=\min(1,\max(0,Ns-1))$, $N\ge2$. They increase to
$1_{s>0}$. The functions


$$
v_{n,N}(x)=\int\chi_N(s)\nu_s(x-\phi)dP_n,
 \quad v_{P,N}(x)=\int\chi_N(s)\nu_s(x-\phi)dP
$$


converge uniformly in $x$ for each fixed $N$; the cutoffs remove the
singularity at $s=0$. The exact derivative identity and positivity give


$$
I_n'(x)\le H_{P_n}(x)-4v_{n,N}(x).
 \tag{M4.3}
$$


Fix $\delta>0$ and $N$. By uniform convergence and continuity there is a
fixed neighborhood of zero on which, for all large $n$,


$$
I_n'(x)\le q:=4k(P)-4v_{P,N}(0)+\delta.
$$


Here $q>0$, because $v_{P,N}\le k(P)$. Since $M_n+m_n\to0$, the
backward triangle of height $M_n+m_n$ and slope $q$ fits inside that
neighborhood for all sufficiently large $n$. Its area is bounded by the
global area $2\pi m_n$, yielding
$u_n/M_n\ge(1+u_n)^2/(4\pi q)$. First let $n\to\infty$, then
$\delta\downarrow0$, and finally $N\to\infty$. Monotone convergence
gives the lower bound $1/(4\pi A(P))$, interpreted as infinity if
$A(P)=0$. Lemma M3 then proves M4.2.

For an at-most target $r_n$, choose designs within an additive one of
$C_{\rm mix}(r_n)$ and normalize $B=1$. Their actual ratios satisfy
$u_n\le r_n$; hence $r_n/M_n\ge u_n/M_n$. The additive approximation
contributes at most $r_n$, which tends to zero. The finite upper construction
below ensures the infima are finite. This proves the liminf half of M4.1.

The cutoff order is indispensable. No uniform convergence of $\nu_s$ as
$s\to0$ is asserted, and no singular curvature mass is subtracted by an
unjustified pointwise weak-limit argument.

### Matching finite-positive-arm upper bound

Take a finite background with a strict margin $k>\max v$, and fix
$0< q< q_0$. For small $r$, use the triangular periodic profile of B5,
now with this slope $q$:


$$
M_r=\frac{4\pi q r}{(1+r)^2},\quad m_r=rM_r,\quad
 \ell_r=\frac{4\pi r}{1+r}.
$$


It rises from $-m_r$ to $M_r$ on the interval of length $\ell_r$
centered at zero, drops down at the right endpoint, and equals $-m_r$
elsewhere. If $V_r$ is its zero-mean periodic primitive, then
$\|V_r\|_\infty\le M_r^2/(2q)$. Define


$$
\rho_r=(k-v-V_r/16)dx-\tfrac14 DI_r.
 \tag{M4.4}
$$


Off the rising interval, positivity follows from the fixed strict background
margin and $\|V_r\|_\infty=O(r^2)$. On the rising interval, it follows from
$q<4(k-v(0))$, continuity of $v$, and the same primitive estimate.
The downward jump contributes a positive atom. The mass of $\rho_r$ is
$2\pi k-\sum_jw_jb(s_j)$, because $DI_r$ and $V_rdx$ have zero
total mass. Exactly as in B5, applying $L$ to the zero-mean primitive proves


$$
j_1*(R_\pi\rho_r)+\sum_jw_j j_{1-s_j^2}(\cdot-\phi_j)=I_r.
 \tag{M4.5}
$$


The constant term in that primitive identity is $4k$: explicitly
$-4\rho_r-4v\,dx+4k\,dx=DI_r+(V_r/4)dx$. Invertibility of $L$ on
periodic distributions proves equality, including the rotation and factors of
four. The physical coefficient mass in M4.5 is exactly $B_0$.

Recover actual smooth finite designs as follows. First smooth the positive
ballistic phase measure by a positive approximate identity. Its output equals
the smoothed triangle plus the difference between each fixed smooth arm and
its smoothing. Those finitely many differences tend uniformly to zero, and
the triangle's extrema converge to its essential extrema. Next replace the
ballistic kernel by a common $s'>0$, using its $L^1$ convergence against
the fixed smooth phase density. Finally approximate that positive density by
a finite positive atomic measure of exactly the same mass; uniform continuity
of the fixed smooth kernel makes the output error uniform. The fixed arms are
unchanged. All weights remain positive and the total cost remains $B_0$.

For an at-most target use the stricter initial ratio
$r_0=(1-\sqrt r)r$, and choose the successive errors to be
$o(r_0M_{r_0}\sqrt r)$. Each error may be chosen arbitrarily small at fixed
$r$, so this is possible. Then the final ratio is at most $r$, its positive
peak is $M_{r_0}(1+o(1))$, and
$\limsup rC_{\rm mix}(r)\le B_0/(4\pi q)$. Let $q\uparrow q_0$, and
apply Lemma M4. This proves the matching upper bound and Theorem M5.
$\square$

## M5. Explicit mixed construction and the size of possible gains

**Theorem M6 (certified numerical enclosure and near-universality).**


$$
\boxed{\quad
 \frac{100000000}{254907772\pi}
 < c_{\rm mix}<\frac{62489}{500000}=0.124978<\frac18.
 \quad}
 \tag{M5.1}
$$


The left endpoint is approximately $0.12487257006$. The actual rational
interval computation for the explicit upper construction is stronger than
the displayed convenient rational upper endpoint: it proves an upper endpoint
below $0.124977703320$. The certificate proves strict inequalities; the
decimal displays alone are not used as evidence.

Let the common-transparency optimal cost be as in B3.1. Then


$$
\lim_{r\downarrow0}\frac{C_{\rm mix}(r)}{C_{\rm common}(r)}
 =8c_{\rm mix},\qquad
 0<1-8c_{\rm mix}<0.00102.
 \tag{M5.2}
$$


In particular, arbitrary transparency heterogeneity can reduce the leading
resource cost by **less than 0.102 percent** compared with an optimized common
transparency, while a strictly positive improvement is attainable. This is an
asymptotic resource statement for the stated ideal class, not an efficiency
claim at a fixed small number of fabricated arms.

*Proof.* The lower bound follows from Theorem M1 and Lemma M2, or from
$a_*\le\beta$. For the upper bound, the reproducible input
`code/math_mixed_certificate_input.json` lists 38 symmetric pairs of fixed
positive subballistic arms. Their parameters have rational $s$, phase in
radians, and positive weights. The background constant is
$k=1253/5000$. An integer-only interval certificate establishes


$$
\sup_{x\in\mathbb T}v(x)
 <0.250596385361< k=0.2506,
$$


$$
B_0<1.572328050419,\qquad q_0>1.001153704775,
 \qquad \frac{B_0}{4\pi q_0}<0.124977703320<0.124978.
 \tag{M5.3}
$$


The displayed first upper bound is certified on the entire phase circle, not
only at sampling points. Here are the analytic ingredients used by the
certificate. Differentiating the exact kernel gives


$$
\nu_s''(x)=\frac{3s^2(1-s^2)\cos x}{16h_s(x)^5}
 +\frac{15s^2(1-s^2)^2\sin^2x}{64h_s(x)^7},
 \quad \|\nu_s''\|_\infty\le\frac9{8s^3}.
 \tag{M5.4}
$$


The bound follows from $h_s\ge s$ and
$(1-s^2)\sin^2x\le4h_s(x)^2$. Thus
$\|v''\|_\infty\le K:=\sum_j9w_j/(8s_j^3)$. For a grid spacing $h$,
the linear interpolation remainder is at most $Kh^2/8$. Symmetry reduces the
domain to $[0,\pi]$, contained in $[0,22/7]$; the script covers this
larger interval using 16384 subintervals. Every grid value is bounded by
outward integer interval arithmetic using rational Taylor bounds for sine and
cosine and directed integer square roots. The interpolation correction covers
every point between consecutive grid nodes.

For the cost, M1.8 and decreasing positive coefficients bound the omitted
series tail after degree $N$ by
$c_{N+1}t^{N+1}/(1-t)$, which provides a lower bound on each $b(s_j)$.
The implementation uses $N=65536$. Rational alternating bounds in Machin's
identity $\pi=16\arctan(1/5)-4\arctan(1/239)$ certify $\pi$. Combining
these intervals yields M5.3. The background has a positive uniform margin,
so Theorem M5 supplies actual finite strictly subballistic designs. The 76
fixed arms are not the total number of arms after recovery: the positive
compensating background is also discretized, with a number that may grow with
the target.

The ratio limit in M5.2 follows from M4.1 and B3.4. Its strict positive gap
follows from the upper bound in M5.1. Its upper gap follows from the lower
bound in M5.1 and the rational inequality $\pi<355/113$; direct integer
comparison gives $1-800000000/(254907772\pi)<102/100000$.
$\square$

For the ideal two-junction series-arm interpretation, $B$ is total Josephson
energy and $M=4\varphi_0 I_{c+}$, with
$\varphi_0=\hbar/(2e)$. At fixed useful critical current, the sharp limit is


$$
\lim_{\eta\uparrow1}
  (1-\eta)\inf\frac{B}{\varphi_0 I_{c+}}
 =8c_{\rm mix}\in(0.99898,0.999824).
 \tag{M5.5}
$$


The infimum has the same at-least-efficiency interpretation as the at-most
ratio. The formula uses $r=(1-\eta)/(1+\eta)$. This static positive energy
budget is not energy dissipated in a switching event. The integer-channel and
conductance variants of R6--R7 remain distinct models; M5.5 does not silently
transfer the new sharp coefficient to those other budgets.

## M6. A convergent finite certification procedure

An exact variational characterization should not conceal a new noncomputable
oracle. We give a finite outer procedure and a finite inner procedure that
converge to $a_*$. They are existence and certification algorithms; no useful
polynomial complexity or convergence rate is claimed.

Let


$$
\Phi_n(s,\phi)=\frac1{2\pi}\int_0^{2\pi}
      h_s(x-\phi)e^{-inx}\,dx,\qquad n\ge1,
$$


$$
f_N(s,\phi)=\frac2\pi b(s)-4\chi_N(s)\nu_s(-\phi),
 \qquad \chi_N(s)=\min(1,\max(0,Ns-1)).
 \tag{M6.1}
$$


At $s=0$ the cutoff product is defined to be zero. All of these functions
are continuous and computable on the compact parameter space. Real and
imaginary parts of all $\int\Phi_n\,dP$ vanish exactly when $P\in\mathcal Z$,
by uniqueness of Fourier coefficients for continuous periodic functions.
Also $f_N\downarrow f$, where
$\int f\,dP=A(P)$ for $P\in\mathcal Z$.

**Theorem M7 (arbitrary-accuracy finite certification).** There are explicitly
enumerable finite rational certificates giving bounds
$\ell_N\le a_*\le U_N$, with
$\ell_N\uparrow a_*$ and $U_N\downarrow a_*$. Therefore the exact constant
in M4.1 is a computable real. The algorithm stops at any prescribed positive
rational accuracy. This assertion does not say that the output at a
preassigned small $N$ has a known small error.

*Proof.* First consider the compact finite-moment relaxations


$$
a_N=\max\left\{\int f_NdP:
     P\in\mathcal P(X),\ \int\Phi_ndP=0\ (1\le n\le N)\right\}.
 \tag{M6.2}
$$


These maxima exist, decrease with $N$, and majorize $a_*$. If $P_N$
are maximizers, any weak subsequential limit satisfies every moment condition,
hence belongs to $\mathcal Z$. For each fixed $m$ and $N\ge m$,
$f_N\le f_m$, so
$\limsup a_N\le\int f_m\,dP$. Let $m\to\infty$; monotone convergence
of the nonnegative curvature term proves
$\limsup a_N\le A(P)\le a_*$. Thus $a_N\downarrow a_*$.

To make the outer problems genuinely finite, partition $X$ into parameter
cells of diameter at most $d_N=N^{-4}$ in the sum of the $s$-distance and
geodesic phase distance, and choose one representative per cell. The Lipschitz
constants of $\Phi_n$ can be bounded by $n+1$. Indeed
$|\partial_s h_s|\le1$, and phase translation multiplies the $n$-th
coefficient by $e^{-in\phi}$, whose derivative has modulus at most $n$.
For the real function $f_N$, a bound
$L_N=1+8N^2$ suffices: on the support of $\chi_N$, $s\ge1/N$, and
direct differentiation gives
$|\partial_s\nu_s|\le5/(4s^2)$ and
$|\partial_\phi\nu_s|\le3/(8s^2)$; the cutoff contributes at most
$N/(4s)$. The derivatives of $(2/\pi)b$ are bounded by one. The same
Lipschitz bounds hold across the piecewise-linear cutoff corners.

For masses $p_j\ge0$, $\sum_jp_j=1$, impose


$$
\left|\sum_jp_j\Re\Phi_n(x_j)\right|\le(n+1)d_N,
 \qquad
 \left|\sum_jp_j\Im\Phi_n(x_j)\right|\le(n+1)d_N
 \quad(1\le n\le N),
$$


and maximize $\sum_jp_j f_N(x_j)+L_Nd_N$. Every stationary probability
measure supplies feasible cell masses, so this is an upper bound on $a_*$.
Replace each coefficient by a certified rational approximation within
$d_N$, widen each moment tolerance by $d_N$, and add $d_N$ to the
objective. This is a finite rational linear program with the same upper-bound
property. The widened moment errors vanish, and
$L_Nd_N+d_N\to0$. Its maximizing grid measures have weakly convergent
subsequences; the same fixed-$m$ comparison used above proves convergence
of these outer bounds to $a_*$. Taking successive minima makes them
monotone without altering their limit.

All coefficient approximations just used can be computed with rigorous
finite bounds. The functions $h_s$ are uniformly Lipschitz in phase;
Riemann integration with that explicit bound computes $b$ and $\Phi_n$,
while the cutoff excludes the singular point in evaluating $\nu_s$.
Square roots, sine, cosine, and $\pi$ have rational interval algorithms.
Rational linear programs can be solved by finite exact enumeration or any
certified exact LP method. This is a computability assertion, not an efficiency
claim.

For the inner procedure, enumerate all rational finite backgrounds from
Lemma M4. Strict feasibility $k>\max v$ is eventually certified whenever
true by a sufficiently fine phase grid and the explicit derivative or
second-derivative bound. Compute rational lower bounds on $q_0/B_0$ by
outward integration and arithmetic. Dovetail the finite parameter enumeration
and the refinement of each certificate; keep the largest certified lower
bound so far, also including the pure ballistic value $2/\pi$ through
rational lower approximations. Lemma M4 gives convergence of these lower
bounds to $a_*$. Combining the monotonized outer sequence with this inner
sequence, and advancing both in a dovetailed schedule, terminates with a
gap below any positive rational tolerance. Since $a_*\ge2/\pi>0$, interval
inversion computes $c_{\rm mix}=1/(4\pi a_*)$ to arbitrary accuracy.
$\square$

## M7. What the exact result does and does not settle

The new theorem closes existence of the original physical mixed limit and
gives its exact, effectively approximable stationary optimization. The new
uniform lower bound shows that the asymptotic energy advantage of unlimited
heterogeneity over a properly optimized common transparency is below 0.102
percent. A fully certified heterogeneous background gives a nonzero lower
bound on that possible advantage. Together these statements replace the old
wide interval from $1/(4\pi)$ to approximately $1/8$.

The scalar's elementary closed form, uniqueness or complete support structure
of a maximizing background, a practical runtime for arbitrary-accuracy
certification, sharp second-order terms, and a fixed-fabrication-budget optimum
remain open. The recovery proof gives finite arms for every target, not a
uniform manufacturing guarantee. Finite temperature, inductance, charging
effects, dynamic critical currents, random fabrication error, and switching
dissipation remain outside the model. None of these unproved extensions is
counted as a completed contribution.



## M8. Current source comparison

The device family itself is established. Bozkurt et al. [6] not only give
positive-energy series arms and Fourier synthesis: their Section 4 and Figure 5
also allow different effective transparencies, phases, and arm strengths in
finite-device numerical optimization. We therefore do not count the permission
to use heterogeneous transparencies, the existence of such circuits, or positive
Fourier synthesis as new contributions. The results proved here instead concern
a converse over every finite number of positive arms, the exact asymptotic
resource optimization of that entire class, and a certified bound on the
possible leading advantage over an optimized homogeneous transparency.

The interferometer analysis of Seoane Souto, Leijnse, and Schrade [3] is a
technically comparable physics-flagship antecedent. Banszerus et al. [14]
experimentally implement voltage control of the effective transparency and
higher harmonics of two junctions in series. Gibbons et al. [15] independently
control strengths and harmonic content in three such branches and report a
diode efficiency exceeding 50 percent. Those experimental and finite-device
results support the relevance of the ideal kernel family; they do not establish
the all-design positive-energy asymptotic proved in Part V. Our proof does not
claim to predict switching currents for arbitrary nonideal devices.

Hosur [2] treats thermodynamic constraints on perfect equilibrium
superconducting diodes, including singularity and finite-harmonic limitations.
Accordingly, a generic obstruction to ideal rectification is not the novelty
claim here. The stated energy resource, the positive short-junction atom class,
the common-versus-mixed comparison and the precise order of limits distinguish
the present theorem. Earlier unpublished spectral-cost results remain explicitly
attributed in [11]-[13]; the new stationary curvature argument is not a new
claim to those fixed-spectral-ceiling mechanisms.

This is a limited primary-source search, not a proof of global priority. For
[3], [15] and [2], the accessible author versions and publisher metadata were
checked separately; the final publisher full text was not universally
accessible, and no byte-for-byte equivalence with those author versions is
asserted. For [14], the author-hosted final publication was available, with the
model and device interpretation checked. The separate source ledger records
the exact versions and sections actually consulted. No external peer review
or experimental validation of the new resource constant is claimed.


# Discussion, verification, and remaining questions

The two-arm and many-arm limits have different physical content. The first proves that maintaining a finite asymmetry ratio at small transparency requires cancellation of the leading current, and exactly quantifies the best efficiency after a useful-current threshold is imposed. The second shows that unrestricted waveform synthesis with positive components has an unavoidable budget cost for every fixed subballistic ceiling. The polynomial-resource criterion is uniform in a varying ceiling; it is not obtained by interchanging the two limits in a fixed-ceiling asymptotic formula.

The common-transparency law and the mixed counterexample concern an unrestricted approach to transparency one. The counterexample includes one arm at $255/256$ and a finite collection at a second transparency approaching one. Its improvement over $1/8$ is strictly positive but small. Part V proves that the exact mixed-class limit exists, identifies it with a computable stationary optimization, and confines the leading heterogeneous resource advantage to a strictly positive interval below 0.102 percent. An elementary closed form, complete optimal-support classification, and quantitative finite-arm manufacturing requirements remain undetermined. Nor does the mixed construction automatically fit a prescribed rate $T(r)\uparrow1$.

Other open objectives include the full finite-$T$ two-arm optimum, the high-transmission two-arm endpoint, finite-temperature and phase-noise constraints, and inductive or switching dynamics. These are not counted among the proved contributions. The present cost is not dissipated energy, and the effective circuit energy weights are not junction counts. The conductance-weighted corollary, when used, has its own stated microscopic interpretation.

The proof statements are supplemented by exact rational calculations for the two-arm envelopes, finite-parameter margins and the strict mixed-transparency constant. Independent high-precision quadrature and finite positive-arm evaluations test different representations of the kernel and synthesis. Numerical grids diagnose implementation errors; they do not replace the written continuum proofs. The rational mixed-density certificate verifies an explicit small-ratio range. The limiting approximation of that construction by smooth finite arms is supplied by Part IV's analysis, not by a numerical profile.

All quotations and source comparisons are limited to the accessible versions identified below. In particular, the PRL final PDF was not retrievable in this research session, and its equations are compared using the complete author v1 manuscript. The Nature Physics supplementary comparisons use the complete author v3 text. The public-source search is bounded and does not certify worldwide novelty. No external peer review or Lean kernel verification is claimed.

# References

1. R. Haenel and O. Can, *Superconducting diode from flux biased Josephson junction arrays*, arXiv:2212.02657v1 (2022), §II.B, Eqs. (11)-(15). DOI: [10.48550/arXiv.2212.02657](https://doi.org/10.48550/arXiv.2212.02657).
2. P. Hosur, *Thermodynamic constraints on perfect equilibrium superconducting diodes*, Physical Review B **114**, L020505 (2026). DOI: [10.1103/p9rp-wc9d](https://doi.org/10.1103/p9rp-wc9d). Mathematical comparison uses the complete author manuscript [arXiv:2512.21384v3](https://arxiv.org/abs/2512.21384v3), Appendix B; the publisher full text was not accessible in this session.
3. R. Seoane Souto, M. Leijnse, and C. Schrade, *Josephson Diode Effect in Supercurrent Interferometers*, Physical Review Letters **129**, 267702 (2022). DOI: [10.1103/PhysRevLett.129.267702](https://doi.org/10.1103/PhysRevLett.129.267702). Author manuscript: [arXiv:2205.04469v1](https://arxiv.org/abs/2205.04469v1); final metadata independently checked.
4. M. A. Dritschel and J. Rovnyak, *The Operator Fejér-Riesz Theorem*, [arXiv:0903.3639v1](https://arxiv.org/abs/0903.3639v1) (2009), §1. Classical factorization is cited, not claimed as new.
5. D. K. Dimitrov, *Extremal positive trigonometric polynomials* (2002), §§3-4, [author-hosted full text](https://www.dcce.ibilce.unesp.br/~dimitrov/papers/main.pdf). The coefficient-sum extremizer and its uniqueness are classical.
6. A. M. Bozkurt, J. Brookman, V. Fatemi, and A. R. Akhmerov, *Double-Fourier engineering of Josephson energy-phase relationships applied to diodes*, SciPost Physics **15**, 204 (2023). DOI: [10.21468/SciPostPhys.15.5.204](https://doi.org/10.21468/SciPostPhys.15.5.204). Complete published version checked through the TU Delft institutional repository.
7. A. Juhas and L. A. Novak, *Conflict Set and Waveform Modelling for Power Amplifier Design*, Mathematical Problems in Engineering **2015**, 585962 (2015). DOI: [10.1155/2015/585962](https://doi.org/10.1155/2015/585962), Proposition 18 and Remark 20; full publisher HTML checked.

8. C. Ciaccia et al., *Gate-tunable Josephson diode in proximitized InAs supercurrent interferometers*, Physical Review Research **5**, 033131 (2023). DOI: [10.1103/PhysRevResearch.5.033131](https://doi.org/10.1103/PhysRevResearch.5.033131). Complete published paper checked at the author group's repository; the two-arm optimum is described there as a numerical search.
9. D. Willsch et al., *Observation of Josephson harmonics in tunnel junctions*, Nature Physics **20**, 815-821 (2024). DOI: [10.1038/s41567-024-02400-8](https://doi.org/10.1038/s41567-024-02400-8). Publisher metadata and [author v3 with supplementary material](https://arxiv.org/html/2302.09192v3), Eqs. S1-S5, S11-S12, S16, S23, supply the scope of the comparisons.
10. Ya. V. Fominov and D. S. Mikhailov, *Asymmetric higher-harmonic SQUID as a Josephson diode*, Physical Review B **106**, 134514 (2022). DOI: [10.1103/PhysRevB.106.134514](https://doi.org/10.1103/PhysRevB.106.134514). Comparison uses [author v3](https://arxiv.org/pdf/2208.10856), Sections II-III and VIII.
11. Collaborative research, *Sharp current-amplitude costs for Josephson rectification under prescribed phase averaging*, unpublished companion manuscript, Theorem 5.1 and Proposition 6.1. General decaying-kernel spectral-resource mechanism; no claim of public publication.
12. Collaborative research, *Sharp current-capacity costs for phase-averaged Josephson rectification*, unpublished companion manuscript, Sections 8.2-8.3. Peak-current and total-branch-capacity interfaces.
13. Collaborative research, *Useful-current limits for Josephson diodes under external phase averaging*, unpublished companion manuscript, Theorem 3.4. General positive Fourier multipliers and optimal-current spectral rate.


14. L. Banszerus et al., *Voltage-Controlled Synthesis of Higher Harmonics in Hybrid Josephson Junction Circuits*, Physical Review Letters **133**, 186303 (2024). DOI: [10.1103/PhysRevLett.133.186303](https://doi.org/10.1103/PhysRevLett.133.186303). Author-hosted final publication, model and effective-transparency discussion.
15. W. Gibbons, T. Zhang, K. Barrow, T. Lindemann, J. I. Väyrynen, and M. J. Manfra, *High-efficiency superconducting diode effect in a gate-tunable double-loop SQUID*, Physical Review B **113**, 174505 (2026). DOI: [10.1103/2rtn-qkg9](https://doi.org/10.1103/2rtn-qkg9). Publisher metadata/abstract and [author preprint v1](https://arxiv.org/abs/2512.14909v1); the final publisher full text was not read.
