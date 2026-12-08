# Maximum Josephson current at fixed conductance: exact efficiency frontiers and transition laws

## Abstract

Increasing the number of phase-controlled Josephson branches can enlarge the
set of attainable current waveforms, but it also changes their microscopic
harmonics if the total normal conductance is held fixed. We determine this
competition for exactly $K$ unit-multiplicity short-junction channels of
common transmission $\tau_K=G/K$, with independently chosen branch phases.
At fixed positive temperature, for a fixed nonzero target diode efficiency $e\lt 1$, let
$N=\lceil(1+e)/(1-e)\rceil$. The largest critical current over every
allowed phase configuration satisfies

$$
 P_K^{\max}(e;G,u)
 \sim C_N(e)\,K b_N(G/K,u)
 \sim C_N(e)\,\beta_N(u)G^N K^{1-N}.
$$

Here $b_N$ is the exact thermal current harmonic, and $C_N(e)$ is
given explicitly by two algebraic branches. The result holds at the
closed efficiency thresholds $e=(N-1)/(N+1)$, with
$C_N=N(N+1)/2$, and through all sufficiently large integers $K$.
We also resolve the transition when the target approaches the preceding
threshold on the scale $b_N/b_{N-1}$. The normalized optimal current
is a universal square-root curve determined by positivity of the phase
moment matrix. At the first transition, it gives the sharp tradeoff
between a nonvanishing fraction of the available current and the diode
efficiency. All lower bounds use the same conductance and exactly the
same number of equal physical channels as the upper bounds. The fixed-target
maximum-output law is also uniform for temperature sequences in every fixed
bounded interval down to zero; the joint-threshold theorem below is stated
for fixed positive temperature.

The finite-harmonic efficiency bound, positive Fourier synthesis,
Fejér–Riesz factorization, positive moment representation and equal-weight
quadrature are established ingredients. The results here identify the
complete optimum and the transition constants under a coupled microscopic
resource constraint. They concern equilibrium current–phase relations
with controlled branch phases. They do not identify current asymmetry
with thermodynamic efficiency or delivered electrical power.

## 1. Physical question and resource contract

For a real, nonzero, continuous, mean-zero periodic current $J$, write

$$
 B=\max J,\qquad A=-\min J,\qquad
 P=\max(A,B),\qquad S=A+B,\qquad
 \eta(J)=\frac{|B-A|}{A+B}.
$$

The efficiency is dimensionless and does not, by itself, fix a current
scale. A highly asymmetric waveform may carry arbitrarily little
current. To ask a design question with a specified current resource,
we prescribe a dimensionless normal conductance $G>0$ and require
exactly $K$ identical physical channels of transmission $G/K$.
Their current is

$$
 J_K(\phi)=\sum_{r=0}^{K-1}j_{G/K,u}(\phi-\theta_r),
 \qquad K\in\mathbb N,\quad K\geq G.
$$

Every summand has unit multiplicity. The phase offsets are the only
design variables. They are branch-level controls; transmission
eigenchannels inside one ordinary junction share a phase and are not
independent controls of this model. We optimize over all branch-phase
arrays, including coincident phases. The larger of the two critical
currents is the forward current after a choice of polarity.

The dimensionless thermal parameter is $u=k_BT/\Delta$, and the
dimensionful current is $I_\Delta J_K$, where
$I_\Delta=e_{\mathrm{el}}\Delta/(2\hbar)$.
The normal conductance of the stipulated independent channels is
$(2e_{\mathrm{el}}^2/h)G$. The symbol $e$ without a subscript below
denotes the target asymmetry, not electric charge.

Define

$$
 P_K^{\max}(e;G,u)
 =\max_{\boldsymbol\theta:\,\eta(J_K)\geq e}\|J_K\|_\infty.
$$

Nonemptiness for all large $K$, and attainment at each such $K$,
are parts of the statements and proofs below. The finite-support
nonvanishing result in Part F makes the efficiency continuous on the
finite-dimensional phase torus.

### 1.1 Exact output bands

Let $\eta_n=(n-1)/(n+1)$, $n\geq1$. For every fixed
$\eta_{N-1}\lt e\leq\eta_N$, the optimum loses exactly $N-1$
powers of channel count at fixed $G$. In particular:

| Target efficiency | Optimal dimensionless peak current |
| --- | --- |
| $e=0$ | $G\beta_1(u)[1+o(1)]$ |
| $0\lt e\leq1/3$ | $C_2(e)\beta_2(u)G^2K^{-1}[1+o(1)]$ |
| $1/3\lt e\leq1/2$ | $C_3(e)\beta_3(u)G^3K^{-2}[1+o(1)]$ |
| $1/2\lt e\leq3/5$ | $C_4(e)\beta_4(u)G^4K^{-3}[1+o(1)]$ |

The factors $C_N(e)$ are exact optima, rather than constants from
one example array. Put $s=2/(1-e)$ and $s_c=2N^2/(2N-1)$. Then

$$
 C_N(e)=\frac{s-1}{d_N(s)},\qquad
 d_N(s)=
 \begin{cases}
 s/N-1,&N\lt s\leq s_c,\\[1mm]
 \displaystyle\left[
 \frac{\sqrt{2s}-\sqrt{(N-1)(N+1-s)}}{N+1}
 \right]^2,&s_c\leq s\leq N+1.
 \end{cases}
$$

For example, $C_2(1/5)=6$, $C_2(1/3)=3$, and
$C_3(1/2)=6$. The exact threshold belongs to the preceding current
band; an arbitrarily small but fixed increase beyond it changes the
power of $K$. This does not create a discontinuity in a finite
device. Part Z resolves the shrinking transition region.

### 1.2 Transition and nonvanishing-current tradeoff

Fix $N\geq2$, write $\epsilon_K=b_N/b_{N-1}$, and suppose
the target is $\eta_{N-1}+\delta_K$, where
$\delta_K\geq0$ and $\delta_K/\epsilon_K\to\lambda\lt \infty$.
The transition law is

$$
 \frac{P_K^{\max}(\eta_{N-1}+\delta_K;G,u)}{K b_{N-1}}
 \longrightarrow \frac{N(N-1)}2\,t_N(\lambda),
 \qquad
 t_N(\lambda)=
 \frac{\sqrt{(N^2\lambda/4)^2+4}-N^2\lambda/4}{2}.
$$

The zero value of $\lambda$, including the exact boundary
$\delta_K=0$, is included. The formula tends to the preceding
endpoint constant as $\lambda\downarrow0$, and its large-$\lambda$
asymptotic agrees with the lower-edge pole of $C_N$. These are two
limits of the displayed transition function; no uniform theorem for
unbounded $\lambda_K$ is implied without further estimates.

At $N=2$, let $r\in(0,1)$. Among designs retaining at least the
fraction $r$ of the leading available current $Kb_1$, the sharp
leading efficiency is

$$
 \sup_{\|J_K\|_\infty\geq r Kb_1}\eta(J_K)
 \sim \frac{b_2}{b_1}\left(r^{-1}-r\right).
$$

Since $b_2/b_1\sim(\beta_2/\beta_1)G/K$, this is a direct
restriction on useful, nondegenerate output. It applies to the best
allowed designs, rather than just to nearly cancelling low-current
examples. It does not apply to arrays allowed to concentrate transmission
in a smaller number of high-transparency channels.

### 1.3 Relation to known constructions

Supercurrent interferometers already realize Josephson diode effects
and tunable efficiencies [SLS22]. Fourier engineering already provides
positive-strength synthesis of prescribed current waveforms [DFE23],
and the finite-harmonic threshold $\eta_N$ and tapered Fourier
design have explicit antecedents [HC22]. None of these ingredients
is reintroduced here as a new physical mechanism.

The question changes when the same integer $K$ prescribes the
number of unit channels and fixes each transmission to $G/K$.
The harmonic kernel then changes along with the design space. The
optimal signal can be much smaller than an ordinary $1/K$
discretization error. Our construction controls the physical current
error at arbitrary algebraic order while using exactly $K$ equal
contributions. Such quadrature methods are classical [GP17, TW14];
the resulting all-design optimum, closed threshold feasibility and
moment-positivity transition are the conclusions being established.

Part X solves the finite-degree peak optimization explicitly. Part Y
transfers that sharp constant to the microscopic channel class and
proves feasibility at exact thresholds. Part Z0 supplies a positive
moment realization lemma used in Part Z's joint transition. The
retained Parts F, O, H, T, M, S and R state the earlier cancellation,
observation, recovery and harmonic results with their original scopes.

### 1.4 Assumptions and interpretation

The theorem prescribes ideal phase controls and the equilibrium
short-junction current. It does not optimize heterogeneous transmissions,
series-inductance screening, dynamical switching, external phase-noise
laws or fabrication tolerance. The numerator in $\eta$ is a critical
current asymmetry, not generated work. No experiment or external
peer review is asserted. The proofs are written mathematical arguments;
any finite numerical calculations are consistency checks rather than
proofs of the asymptotic statements.

### References added for the new parts

- [HC22] R. Haenel and O. Can, *Superconducting diode from flux biased Josephson junction arrays*, arXiv:2212.02657v1, 2022. https://arxiv.org/abs/2212.02657 .
- [GP17] S. Gilboa and R. Peled, *Chebyshev-type Quadratures for Doubling Weights*, Constructive Approximation 45 (2017), 193–216. https://doi.org/10.1007/s00365-016-9360-4 . Author version: https://arxiv.org/abs/1507.01505 .
- [TW14] L. N. Trefethen and J. A. C. Weideman, *The Exponentially Convergent Trapezoidal Rule*, SIAM Review 56 (2014), 385–458. https://doi.org/10.1137/130932132 .
- [R86] S. Ruscheweyh, *Non-Negative Trigonometric Polynomials with Constraints*, Zeitschrift für Analysis und ihre Anwendungen 5 (1986), 169–177. https://doi.org/10.4171/ZAA/191 . This is context for constrained classical extremal techniques; no claim of a previously unknown general factorization or optimization method is made.

The complete citations for [SLS22] and [DFE23], together with the
remaining sources of the retained results, appear with the relevant
parts below.

# Part X. An exact peak–efficiency frontier at fixed highest harmonic

Throughout this part, the highest-harmonic amplitude of a real
trigonometric polynomial is twice the modulus of its complex Fourier
coefficient at that frequency. In particular, a term
$a\cos(N\phi)+b\sin(N\phi)$ has amplitude $\sqrt{a^2+b^2}$.

## X.1. The exact frontier

For an integer $N\ge2$, let $\mathcal T_N^0$ be the real, zero-mean
trigonometric polynomials of degree at most $N$. For a nonzero member,
choose its polarity so that
$$
 B=\max P\ge A=-\min P>0,
 \qquad \eta(P)=\frac{B-A}{B+A}.
$$
Write $h_N(P)$ for its highest-harmonic amplitude and define
$$
 C_N(e)=\sup\{\max P:P\in\mathcal T_N^0\setminus\{0\},
                 h_N(P)\le1,\ \eta(P)\ge e\}.
$$
The relevant thresholds are
$$
 e_- =\frac{N-2}{N},\qquad
 e_+ =\frac{N-1}{N+1},\qquad
 e_c =\frac{(N-1)^2}{N^2}.
$$

**Theorem X1 (exact highest-harmonic peak frontier).**
For every $e_-\lt e\le e_+$, the supremum defining $C_N(e)$ is attained.
Set
$$
 s=\frac{2}{1-e},\qquad s_c=\frac{2N^2}{2N-1},
$$
and
$$
 d_N(s)=
 \begin{cases}
 \dfrac{s}{N}-1,&N\lt s\le s_c,\\[2mm]
 \left(\dfrac{\sqrt{2s}-\sqrt{(N-1)(N+1-s)}}{N+1}\right)^2,
       &s_c\le s\le N+1.
 \end{cases}
 \tag{X.1}
$$
Then
$$
 \boxed{C_N(e)=\frac{s-1}{d_N(s)}}.
 \tag{X.2}
$$
The function is continuous and strictly decreasing. On its first branch,
$$
 C_N(e)=\frac{1+e}{e-(N-2)/N},\qquad e_-\lt e\le e_c,
 \tag{X.3}
$$
and at its upper endpoint,
$$
 C_N(e_+)=\frac{N(N+1)}2.
 \tag{X.4}
$$
The maximum possible total range under the same constraints is
$$
 \sup(A+B)=\frac{s}{d_N(s)}=\frac{2C_N(e)}{1+e}.
 \tag{X.5}
$$
For $e\le e_-$, the peak supremum is infinite. For $e>e_+$, the
admissible nonzero class is empty. When $N=1$, only efficiency zero is
possible and a first-harmonic amplitude bound of one gives a peak bound
of one.

The proof uses the classical Fejér–Riesz factorization and an exact
finite-dimensional optimization of its coefficient vector. Neither the
factorization nor the classical harmonic-order efficiency threshold is
asserted as a new general principle.

## X.2. The coefficient-vector bound

**Lemma X2 (sharp nonnegative-polynomial bound).**
Let $q$ be a nonnegative trigonometric polynomial of degree at most
$N$, with mean one, and put $d=h_N(q)$, $M=\max q$. Then
$0\le d\le1$ and
$$
 M\le G_N(d):=
 \begin{cases}
 N(1+d),&0\le d\le(2N-1)^{-1},\\[1mm]
 \bigl(\sqrt{2d}+\sqrt{(N-1)(1-d)}\bigr)^2,
              &(2N-1)^{-1}\le d\le1.
 \end{cases}
 \tag{X.6}
$$
In particular, if $N\lt M\le N+1$, then $d\ge d_N(M)$.
For every $d\in[0,2/(N+1)]$, equality in (X.6) is attainable by a
nonnegative polynomial whose minimum is zero.

**Proof.** By Fejér–Riesz, write
$$
 q(\theta)=\left|\sum_{j=0}^N v_j e^{ij\theta}\right|^2,
 \qquad \sum_{j=0}^N|v_j|^2=1,
 \qquad d=2|v_0v_N|.
$$
Let $x=|v_0|$, $z=|v_N|$, $m=N-1$, and $a=x+z$.
The triangle inequality and Cauchy–Schwarz on the interior coefficients
give
$$
 \sqrt M\le a+\sqrt{m(1+d-a^2)},
 \qquad \sqrt{2d}\le a\le\sqrt{1+d}.
 \tag{X.7}
$$
The unconstrained maximum of the right side occurs at
$a^2=(1+d)/N$. This point lies in the displayed interval exactly when
$d\le(2N-1)^{-1}$. Otherwise the maximum occurs at
$a=\sqrt{2d}$. This proves (X.6). The second branch increases up to
$N+1$ at $d=2/(N+1)$, and then decreases. Inverting its increasing
part, together with the first branch, gives (X.1) and the implication
$d\ge d_N(M)$. The extremizers and their zero minima are verified in
§X.4. $\square$

For completeness, the factorization used here can be obtained by
factoring the Laurent polynomial of a strictly positive $q$.
Multiplication by a sufficient power of $z$ pairs its roots as
$\alpha$ and $1/\overline\alpha$; assigning one root from each pair
to an analytic polynomial gives $q=|p|^2$ on the circle. The scalar
is positive because $q>0$. A general nonnegative $q$ follows by
factoring $q+\varepsilon$, using the bounded coefficient norm given by
its mean, and taking a convergent subsequence as $\varepsilon\downarrow0$.
The limiting coefficient vector gives the required factor. Lower-degree
polynomials are padded with zero coefficients.

## X.3. The peak upper bound

For any admissible $P$, define $q=(P+A)/A$. It is nonnegative, has
mean one and minimum zero, and
$$
 M=\max q=\frac{A+B}{A}=\frac{2}{1-\eta(P)}\ge s.
$$
The classical Fejér bound gives $M\le N+1$. Since $M>N$, its
highest amplitude $d=h_N(P)/A$ is positive. Lemma X2 and
$h_N(P)\le1$ imply
$$
 B=A(M-1)\le\frac{M-1}{d}
       \le\frac{M-1}{d_N(M)}.
 \tag{X.8}
$$
The last expression decreases strictly for $N\lt M\le N+1$. On the first
branch it is $N(M-1)/(M-N)$. On the second, use the parameter
$1\le t\le2$:
$$
 d=\frac2{2+(N-1)t^2},\qquad
 M=\frac{(2+(N-1)t)^2}{2+(N-1)t^2},
 \tag{X.9}
$$
and
$$
 \frac{M-1}{d}
 =1+2(N-1)t+\frac{(N-1)(N-2)}2t^2.
 \tag{X.10}
$$
The last expression increases strictly with $t$, whereas
$$
 \frac{dM}{dt}
 =\frac{4(N-1)(2+(N-1)t)(1-t)}{(2+(N-1)t^2)^2}
$$
is negative for $t>1$. Thus (X.8) is at most
$(s-1)/d_N(s)$. The same argument gives (X.5), since
$M/d_N(M)$ decreases: on the second branch it equals
$(2+(N-1)t)^2/2$.

## X.4. Explicit attaining polynomials

Put $D_N(w)=1+w+\cdots+w^{N-1}$.

For $e_-\lt e\le e_c$, choose the unique $k\ge1$ satisfying
$$
 e=e_-+\frac2{N^2(k+1)}.
$$
Set
$$
 Q(\theta)=(k+\cos\theta)|D_N(e^{i\theta})|^2,
 \quad A=Nk+N-1,\quad P=Q-A.
 \tag{X.11}
$$
The polynomial $Q$ is nonnegative and vanishes at each nontrivial
$N$-th root of unity. Choose $x,z>0$ with
$xz=1/2$ and $x^2+z^2=k$. Then
$$
 Q=|(x+z e^{i\theta})D_N(e^{i\theta})|^2.
$$
All coefficients of this analytic factor are nonnegative. Consequently
$\max Q=N^2(k+1)$, attained at zero. Its highest-harmonic amplitude is
$2xz=1$, and its mean is the stated $A$. Therefore
$$
 B=N(N-1)(k+1)+1,
 \qquad \eta(P)=e_-+\frac2{N^2(k+1)}=e,
$$
which gives (X.3).

For $e_c\le e\le e_+$, choose the unique $t\in[1,2]$ satisfying
$$
 e=1-\frac{2(2+(N-1)t^2)}{(2+(N-1)t)^2}.
 \tag{X.12}
$$
In terms of $s=2/(1-e)$, it is
$$
 t=\frac{2(N-1)+\sqrt{2(N-1)s(N+1-s)}}{(N-1)(s-N+1)}.
$$
Define
$$
 p(w)=2^{-1/2}\left(1+w^N+t\sum_{j=1}^{N-1}w^j\right),
 \quad Q(\theta)=|p(e^{i\theta})|^2,
 \quad A=1+\frac{N-1}{2}t^2,
 \quad P=Q-A.
 \tag{X.13}
$$
The highest-harmonic amplitude is one. Again, nonnegative factor
coefficients imply that $\max Q=(2+(N-1)t)^2/2$ occurs at zero.
To establish that the stated $A$ is the actual negative peak of $P$,
one must check $\min Q=0$. The reciprocal coefficients make
$$
 g(\theta)=\sqrt2 e^{-iN\theta/2}p(e^{i\theta})
 =2\cos(N\theta/2)+t\sum_{j=1}^{N-1}e^{i(j-N/2)\theta}
$$
real and continuous. It is positive at zero. At $\theta=2\pi/N$, the
interior sum is one, so $g=-2+t\le0$. There is therefore a unit-circle
root. This proves $\min Q=0$, and yields
$$
 B=1+2(N-1)t+\frac{(N-1)(N-2)}2t^2,
 \qquad\eta(P)=e.
$$
These are the values in (X.2) and (X.5). At $t=2$, (X.13) agrees
with (X.11) for $k=1$. At $t=1$,
$$
 P=\frac{N+1}{2}(F_N-1),\qquad
 F_N(\theta)=\frac{|1+e^{i\theta}+\cdots+e^{iN\theta}|^2}{N+1},
$$
and its positive peak is $N(N+1)/2$. This completes the proof of
Theorem X1. $\square$

## X.5. Threshold asymptotics

The lower-threshold divergence is exact on the first branch:
$$
 C_N(e)=\frac{2(N-1)}{N(e-e_-)}+1.
 \tag{X.14}
$$
At the other endpoint,
$$
 C_N(e)=\frac{N(N+1)}2
 +\frac{N\sqrt{N-1}(N+1)^{3/2}}2\sqrt{e_+-e}
 +O(e_+-e),\qquad e\uparrow e_+.
 \tag{X.15}
$$
Indeed, writing $t=1+h$ in (X.9) gives
$$
 (N+1)-M(t)
 =\frac{2(N-1)h^2}{N+1+2(N-1)h+(N-1)h^2}.
$$
Thus $e_+-e=4(N-1)h^2/(N+1)^3+O(h^3)$, and (X.15) follows
by expanding (X.10). A highest-harmonic bound of $H>0$, instead of
one, multiplies all peak and range frontiers by $H$.

# Part Y. Maximum output with a fixed conductance and an exact channel count

## Y.1. Device class, thermal coefficients, and limiting optimization

Fix a total transmission $G>0$ and a dimensionless temperature $u>0$.
For every integer $K\geq G$, set
$$
 \tau_K=\frac GK,\qquad
 J_{\boldsymbol\theta,K}(\phi)
   =\sum_{r=0}^{K-1}j_{\tau_K,u}(\phi-\theta_r).
 \tag{Y.1}
$$
There are exactly $K$ unit-multiplicity channels, all with the same
transmission. Their total transmission is exactly $G$. The phases are
independent branch biases. As in Part F, this is not an assumption that
transmission eigenchannels inside a single ordinary junction have independent
phase controls.

For a nonzero real zero-mean current $J$, write
$$
 B(J)=\max J,\quad A(J)=-\min J,\quad
 P(J)=\max\{A(J),B(J)\},\quad S(J)=A(J)+B(J),
 \qquad
 \eta(J)=\frac{|B(J)-A(J)|}{S(J)}.
 \tag{Y.2}
$$
For a target $0\leq e\lt 1$, define the maximum usable peak
$$
 \mathcal P_K^{\max}(e;G,u)
 =\max_{\boldsymbol\theta:\,\eta(J_{\boldsymbol\theta,K})\geq e}
        P(J_{\boldsymbol\theta,K}).
 \tag{Y.3}
$$
The constructions below prove that the feasible set is nonempty for all
sufficiently large integers $K$. The finite-support nonvanishing result in
Lemma F5 implies continuity of efficiency on the finite-$K$ phase torus;
hence the maximum in (Y.3) is attained whenever its feasible set is nonempty.

The Fourier coefficients from Part T satisfy
$$
 j_{\tau,u}(\phi)
  =\sum_{n\geq1}(-1)^{n+1}b_n(\tau,u)\sin(n\phi),\qquad
 b_n=16u\sum_{m\geq0}\rho_m^n,
 \quad
 \rho_m=\frac{\tau}
 {(\sqrt{A_m}+\sqrt{A_m-\tau})^2},
 \quad
 A_m=1+(2m+1)^2\pi^2u^2 .
 \tag{Y.4}
$$
Here and below $b_n$ without arguments means $b_n(\tau_K,u)$, unless
otherwise specified. Put $\rho=\rho_0$. The positive series gives
$$
 \frac{b_j}{b_n}\leq\rho^{j-n}\quad(j\geq n\geq1),
 \qquad \rho=O_u(\tau).
 \tag{Y.5}
$$
For each fixed $n$,
$$
 b_n(\tau,u)=\beta_n(u)\tau^n[1+O_{n,u}(\tau)],
 \qquad
 \beta_n(u)=\frac{16u}{4^n}
              \sum_{m\geq0}A_m^{-n}>0 .
 \tag{Y.6}
$$
Indeed,
$\rho_m=\tau(4A_m)^{-1}[1+O(\tau/A_m)]$ uniformly in $m$ for small
$\tau$. Raising to the fixed power $n$ and summing against
$\sum_m A_m^{-n}\lt \infty$ proves (Y.6). In particular
$\beta_1(u)=\tanh(1/(2u))$, either by the partial-fraction identity in
Part T or by taking the limit of $j_{\tau,u}/\tau$ in its first harmonic.
For every fixed nonnegative integer $h$, (Y.5) also implies
$$
 \left\|\frac{d^h}{d\phi^h}j_{\tau,u}\right\|_\infty
 \leq\sum_{n\geq1}n^h b_n
 \leq b_1\sum_{n\geq1}n^h\rho^{n-1}
 \leq C_{h,u}\tau
 \tag{Y.7}
$$
for all sufficiently small $\tau>0$.

Let
$$
 \eta_n=\frac{n-1}{n+1},\qquad
 N(e)=\left\lceil\frac{1+e}{1-e}\right\rceil .
 \tag{Y.8}
$$
For $e>0$, $N=N(e)\geq2$ is characterized by
$\eta_{N-1}\lt e\leq\eta_N$. For $e=0$, $N=1$.
All parameters $G,u,e$ are fixed in the limits in this part.

For $N\geq2$ and $\eta_{N-1}\lt e\leq\eta_N$, define
$$
 \begin{split}
 C_N(e)=\max\biggl\{B(Q):\;& Q\in\mathcal T_N^0,\quad
                   2|\widehat Q_N|\leq1,\\
                &B(Q)\geq\frac{1+e}{1-e}A(Q)\biggr\}.
 \end{split}
 \tag{Y.9}
$$
The zero polynomial is allowed in this definition. Every nonzero feasible
polynomial is oriented with $B\geq A$. Set $C_1(0)=1$.
Equation (Y.9) is a finite-dimensional polynomial optimization; its explicit
solution can be substituted without changing the channel-transfer arguments
below.

The feasible set in (Y.9) is compact. To see boundedness, remove the top
harmonic, whose uniform norm is at most one. The residual inequality from
Part R3 gives
$$
 B\leq(N-1)A+N.
$$
With $r_e=(1+e)/(1-e)>N-1$ and $A\leq B/r_e$, this yields
$$
 B\leq\frac{Nr_e}{r_e-(N-1)}.
 \tag{Y.10}
$$
The negative peak and all coefficients are therefore bounded. Closedness
follows from continuity of extrema in the uniform norm. Fejér polynomials
give nonzero feasible elements, so $C_N(e)>0$.

At $e=\eta_N$, the equality classification in Part R2 forces every
nonzero feasible polynomial to be
$$
 Q(\phi)=c\bigl(F_N(\phi-\phi_0)-1\bigr),\qquad c>0.
$$
Its top real-harmonic amplitude is $2c/(N+1)$. Consequently
$$
 C_N(\eta_N)=\frac{N(N+1)}2 .
 \tag{Y.11}
$$

## Y.2. Main maximum-output law

**Theorem Y1 (fixed-conductance maximum-output staircase).**
For fixed $G>0$, $u>0$, and $0\leq e\lt 1$, let $N=N(e)$.
Then, through all sufficiently large integers $K$,
$$
 \frac{\mathcal P_K^{\max}(e;G,u)}
      {K b_N(G/K,u)}
 \longrightarrow C_N(e).
 \tag{Y.12}
$$
Equivalently,
$$
 \mathcal P_K^{\max}(e;G,u)
 =C_N(e)\beta_N(u)G^N K^{\,1-N}[1+o(1)].
 \tag{Y.13}
$$
At an exact threshold $e=\eta_N$,
$$
 \mathcal P_K^{\max}(\eta_N;G,u)
 \sim\frac{N(N+1)}2\,\beta_N(u)G^N K^{\,1-N}.
 \tag{Y.14}
$$

For example, every fixed $0\lt e\leq1/3$ has optimal peak of order $K^{-1}$;
every $1/3\lt e\leq1/2$ has order $K^{-2}$; and every
$1/2\lt e\leq3/5$ has order $K^{-3}$. Crossing a harmonic efficiency
threshold strictly costs an additional power of $K$, whereas the exact
threshold retains the preceding power. These are maximum-output statements
over the full device class (Y.1). They do not assign the small minimum-output
scale from Part F to every efficient design.

### Upper bound and finite-dimensional compactness

Let
$$
 m_n=\frac1K\sum_{r=0}^{K-1}e^{-in\theta_r}.
$$
Then $|m_n|\leq1$ and the normalization of the complex Fourier coefficient
is
$$
 \widehat J_n=\frac{K(-1)^{n+1}b_n m_n}{2i},\qquad n\geq1.
 \tag{Y.15}
$$
Suppose first that $e>0$. The tail after degree $N-1$ has uniform norm
at most
$$
 t_K=K\sum_{n\geq N}b_n\leq\frac{K b_N}{1-\rho}.
$$
By the degree-$(N-1)$ residual certificate,
$$
 \eta(J)\leq\eta_{N-1}+\frac{2t_K}{S(J)}.
$$
Thus every feasible current satisfies
$$
 \frac{S(J)}{K b_N}
 \leq\frac{2}{(e-\eta_{N-1})(1-\rho)}.
 \tag{Y.16}
$$
Let $Q_K$ be the degree-$N$ prefix of $J/(K b_N)$. Its remaining
tail obeys
$$
 \left\|\frac{J}{K b_N}-Q_K\right\|_\infty
 \leq\sum_{n>N}\frac{b_n}{b_N}
 \leq\frac{\rho}{1-\rho}=O(K^{-1}).
 \tag{Y.17}
$$
The coefficients of $Q_K$ are uniformly bounded by (Y.16), and
$2|\widehat Q_{K,N}|\leq1$.

Consider a sequence attaining the limsup of the normalized maxima. The
lower constructions below provide a positive lower bound for that sequence.
After passing to a subsequence, $Q_K$ converges uniformly to a nonzero
$Q\in\mathcal T_N^0$. Extrema are $1$-Lipschitz in the uniform norm,
and efficiency is continuous at currents of nonzero range. Therefore
$\eta(Q)\geq e$. After choosing polarity, $Q$ is feasible in (Y.9).
This proves
$$
 \limsup_{K\to\infty}
 \frac{\mathcal P_K^{\max}(e;G,u)}{K b_N}\leq C_N(e).
 \tag{Y.18}
$$
Reflection of all phases sends $J(\phi)$ to $-J(-\phi)$, so the
orientation used for the peak comparison is available within the device
class.

When $e=0$ and $N=1$, the direct bound
$$
 \|J\|_\infty\leq K\sum_{n\geq1}b_n
              =K b_1[1+O(\rho)]
$$
and the array with all phases equal imply
$\mathcal P_K^{\max}(0;G,u)/(K b_1)\to1$.
This proves the $N=1$ case of Theorem Y1.

## Y.3. Equal-channel quadrature with arbitrary fixed algebraic precision

The passage from phase measures to exactly $K$ equal channels needs greater
accuracy than ordinary $O(K^{-1})$ rounding. The following lemma supplies
that accuracy with the moving microscopic kernel in (Y.1).

**Lemma Y2 (equal-channel quantile precision).**
Let $w_K$ be positive smooth $2\pi$-periodic Haar probability densities.
Suppose that, for fixed constants $c,a>0$ and for every fixed nonnegative
integer $h$, there are constants $C_h,d_h$, independent of $K$, such
that
$$
 \min w_K\geq c[\log(K+\mathrm e)]^{-a},
 \qquad
 \|w_K^{(h)}\|_\infty
      \leq C_h[\log(K+\mathrm e)]^{d_h}.
 \tag{Y.19}
$$
Define the inverse cumulative-distribution lift $\Theta_K$ by
$$
 F_K(\theta)=\frac1{2\pi}\int_0^\theta w_K(s)\,ds,\qquad
 \Theta_K=F_K^{-1},
 \qquad
 \theta_{r,K}=\Theta_K(r/K),\quad 0\leq r\lt K.
 \tag{Y.20}
$$
For every fixed integer $L\geq2$, the actual $K$-channel current satisfies
$$
 \begin{split}
 \sup_\phi\biggl|
 \sum_{r=0}^{K-1}j_{\tau_K,u}(\phi-\theta_{r,K})
  -K\int j_{\tau_K,u}(\phi-\theta)w_K(\theta)
                                    \frac{d\theta}{2\pi}
 \biggr|
 \leq C_LG K^{-L}[\log(K+\mathrm e)]^{p_L}
 \end{split}
 \tag{Y.21}
$$
for suitable constants $C_L,p_L$ independent of $K$.
There are exactly $K$ unit channels in this construction and their total
transmission is exactly $G=K\tau_K$.

**Proof.**
The lifts satisfy
$F_K(\theta+2\pi)=F_K(\theta)+1$ and
$\Theta_K(t+1)=\Theta_K(t)+2\pi$. The inverse derivative is
$$
 \Theta_K'(t)=\frac{2\pi}{w_K(\Theta_K(t))}.
$$
Repeated differentiation expresses every fixed-order derivative of
$\Theta_K$ as a finite sum of products of derivatives of $w_K$ and
lower derivatives of $\Theta_K$, divided by a power of
$w_K(\Theta_K)$. Induction using (Y.19) bounds each such derivative by a
fixed power of $\log(K+\mathrm e)$.

For any observation phase $\phi$, the function
$$
 g_{\phi,K}(t)=j_{\tau_K,u}(\phi-\Theta_K(t))
$$
is $1$-periodic and smooth. Equation (Y.7) and the repeated chain rule give
$$
 \|g_{\phi,K}^{(L)}\|_\infty
 \leq C_L\tau_K[\log(K+\mathrm e)]^{p_L},
 \tag{Y.22}
$$
uniformly in $\phi$.

For any $1$-periodic $C^L$ function $g$, $L\geq2$, integration by
parts $L$ times in its Fourier coefficients gives
$$
 |\widehat g_\ell|
 \leq\frac{\|g^{(L)}\|_{L^1(0,1)}}{(2\pi|\ell|)^L},
 \qquad \ell\ne0.
$$
The Fourier series is absolutely summable. Its discrete average at
$r/K$ retains exactly the frequencies divisible by $K$, hence
$$
 \left|\frac1K\sum_{r=0}^{K-1}g(r/K)-\int_0^1g(t)\,dt\right|
 \leq
 \frac{2\zeta(L)}{(2\pi K)^L}\,
 \|g^{(L)}\|_{L^1(0,1)}.
 \tag{Y.23}
$$
Apply this to $g_{\phi,K}$, multiply by $K$, and use
$K\tau_K=G$. The change of variables $t=F_K(\theta)$ transforms
the continuous integral into the one in (Y.21). This proves the lemma.
$\square$

The empirical phase moments in Lemma Y2 are approximate; the number,
weights, and total transmission of its channels are exact. Its current
error is smaller than every prescribed fixed algebraic order after choosing
$L$, which is the property needed below.

## Y.4. Lower limit at an interior efficiency target

Assume $\eta_{N-1}\lt e\lt \eta_N$. First, the supremum in (Y.9) is unchanged
if one requires $\eta(Q)>e$. To prove this, orient a feasible $Q$ and
let $\phi_0$ be a point where it reaches $B$. For $\delta>0$, put
$$
 Q_\delta
   =Q+\delta\bigl(F_N(\phi-\phi_0)-1\bigr).
$$
Both summands attain their maxima at $\phi_0$, so
$$
 B(Q_\delta)=B+N\delta,\qquad
 A(Q_\delta)\leq A+\delta.
$$
If $B/A\lt N$, then
$$
 \frac{B(Q_\delta)}{A(Q_\delta)}
 \geq\frac{B+N\delta}{A+\delta}>\frac BA.
$$
If $B/A=N$, the efficiency already strictly exceeds the interior target.
Dividing $Q_\delta$ by
$\max\{1,2|\widehat Q_{\delta,N}|\}$ enforces the top-harmonic bound
without changing efficiency and gives a polynomial tending to $Q$.
This proves the required density of strict feasible polynomials.

Fix such a polynomial $Q$ with $\eta(Q)>e$, and define
$$
 z_n(K)=2i(-1)^{n+1}\frac{b_N}{b_n}\widehat Q_n,
       \quad 1\leq n\leq N.
 \tag{Y.24}
$$
The number $z_N\ne0$ is independent of $K$, with $|z_N|\leq1$.
Moreover
$$
 \sum_{n\lt N}|z_n|=O_Q(\rho)=O_Q(K^{-1}).
 \tag{Y.25}
$$
Let
$$
 \varepsilon_K=\frac1{\log(K+\mathrm e)},\qquad
 r_K=1-\varepsilon_K,\qquad t=|z_N|,
$$
and choose $\alpha$ so that $e^{-iN\alpha}=z_N/t$.
The Poisson kernel
$$
 P_r(x)=\frac{1-r^2}{1-2r\cos x+r^2}
       =1+2\sum_{\ell\geq1}r^\ell\cos(\ell x)
 \tag{Y.26}
$$
has Haar mean one and minimum $(1-r)/(1+r)$.
Consider the density
$$
 w_K(\theta)
  =1-t+tP_{r_K}\bigl(N(\theta-\alpha)\bigr)
      +2\operatorname{Re}\sum_{n=1}^{N-1}
                    r_K z_n e^{in\theta}.
 \tag{Y.27}
$$
The first three terms have minimum at least
$\varepsilon_K/(2-\varepsilon_K)$. The finite correction has norm
$O(K^{-1})=o(\varepsilon_K)$, so $w_K$ is positive for all sufficiently
large $K$ and has Haar mean exactly one. Its moments through $N$ are
$$
 m_n(w_K)=r_Kz_n,\quad 1\leq n\leq N.
$$
Above $N$, only the multiples $\ell N$, $\ell\geq2$, can have
nonzero moments. The continuous-mixture current consequently satisfies
$$
 \frac{J_K^{\mathrm{cont}}}{K b_N}=r_KQ+R_K,\qquad
 \|R_K\|_\infty
 \leq\frac{\rho^N}{1-\rho^N}=O(K^{-N}).
 \tag{Y.28}
$$
This realizes the lower moments at the accuracy dictated by the moving
ratios $b_N/b_n$.

For each fixed $h$, the Fourier series for the Poisson kernel gives
$$
 \|P_{r_K}^{(h)}\|_\infty
 \leq C_h(1-r_K)^{-h-1}.
$$
Thus (Y.27) satisfies (Y.19). Apply Lemma Y2 with a fixed
$L>N+2$. Since $K b_N$ is of order $K^{1-N}$, its normalized
quadrature error is $o(1)$. Hence the actual $K$-channel current obeys
$$
 \frac{J_K^{\mathrm{disc}}}{K b_N}\longrightarrow Q
 \quad\hbox{uniformly}.
$$
The strict efficiency margin makes this array feasible for all sufficiently
large $K$. Therefore
$$
 \liminf_{K\to\infty}
 \frac{\mathcal P_K^{\max}(e;G,u)}{K b_N}\geq\|Q\|_\infty.
$$
Taking the supremum over the strict feasible polynomials gives $C_N(e)$.
Combined with (Y.18), this proves Theorem Y1 at every interior target.

## Y.5. The closed endpoint

Convergence of a sequence of efficiencies to $\eta_N$ alone would not
establish feasibility at the exact target. The following construction gives
a positive finite-$K$ margin.

**Theorem Y3 (attainment at the exact harmonic threshold).**
For every fixed integer $N\geq2$, $G>0$, and $u>0$, there are actual
arrays of exactly $K$ channels as in (Y.1), for every sufficiently large
integer $K$, such that
$$
 \eta(J_K)>\eta_N,\qquad
 \frac{P(J_K)}{K b_N}\longrightarrow\frac{N(N+1)}2 .
 \tag{Y.29}
$$

**Proof.**
Put
$$
 c=\frac{N+1}{2},\qquad Q_N=c(F_N-1),\qquad
 \widehat Q_{N,n}=\frac{N+1-n}{2},\quad 1\leq n\leq N.
$$
This polynomial has top real-harmonic amplitude one. Use the density
(Y.27) with $Q=Q_N$, $t=1$, and add
$$
 2\operatorname{Re}\bigl(v_Ke^{i(N+1)\theta}\bigr),
 \qquad
 v_K=i(-1)^{N+2}\frac{\varepsilon_K}{32}.
 \tag{Y.30}
$$
The added term has norm $\varepsilon_K/16$. Together with the
$O(K^{-1})$ lower-mode correction, it is smaller than the Poisson
density floor. Positivity and the bounds in (Y.19) are preserved.

By the complex Fourier normalization in (Y.15), the added moment produces
the positive cosine amplitude
$$
 t_K=\frac{\varepsilon_K}{32}\frac{b_{N+1}}{b_N}.
$$
Since $N+1$ is not a multiple of $N$ for $N\geq2$, it does not
overlap a higher harmonic of the Poisson base. The normalized continuous
current is
$$
 \frac{J_K^{\mathrm{cont}}}{K b_N}=W_K+R_K,\qquad
 W_K=r_Kc(F_N-1)+t_K\cos((N+1)\phi),
 \qquad
 \|R_K\|_\infty\leq\frac{\rho^N}{1-\rho^N}.
 \tag{Y.31}
$$
Equation (Y.6) gives
$$
 t_K\sim
 \frac{\varepsilon_K}{32}\,
 \frac{\beta_{N+1}(u)}{\beta_N(u)}\,\frac GK,
 \qquad
 \|R_K\|_\infty=o(t_K).
 \tag{Y.32}
$$

Apply the sharp residual identity in Part R3 with
$A=r_Kc-t_K$ and residual size $t_K$. Its condition
$t_K\leq A/(2N+1)$ holds for sufficiently large $K$. Thus
$$
 \begin{split}
 B(W_K)&=Nr_Kc+t_K,\\
 A(W_K)&=r_Kc-t_K,\\
 S(W_K)&=(N+1)r_Kc,\\
 \eta(W_K)&=\eta_N+\frac{2t_K}{(N+1)r_Kc}
            =\eta_N+\frac{4t_K}{r_K(N+1)^2}.
 \end{split}
 \tag{Y.33}
$$
The range is bounded away from zero. Extrema stability implies local
Lipschitz continuity of efficiency in the uniform norm there. Both the
thermal remainder in (Y.31) and the normalized equal-channel error from
Lemma Y2, with $L>N+2$, are $o(t_K)$. Therefore the actual discrete
array has efficiency strictly larger than $\eta_N$ for all sufficiently
large $K$, and its normalized peak tends to $Nc=N(N+1)/2$.
This proves (Y.29). $\square$

Equation (Y.11), the upper bound (Y.18), and Theorem Y3 establish Theorem Y1
at the closed endpoint. Finally (Y.6) converts (Y.12) to (Y.13).

## Y.6. Physical interpretation and scope

The total conductance in the stipulated microscopic model is
$(2e^2/h)G$. Multiplication by $I_\Delta=e\Delta/(2\hbar)$ converts the
dimensionless peaks in this part to physical current. At fixed $G$,
equal fragmentation into increasingly many channels makes each channel
weakly transmitting. The hierarchy $b_n\asymp\tau^n$, combined with a
fixed efficiency demand, then constrains even the best output to the
power in (Y.13). The matching equal-channel arrays show that this power
is achievable within the same resource class.

The theorem distinguishes maximum useful output from the
superexponentially small minimum signal in Part F. It neither asserts that
every efficient device operates at the cancellation scale nor contradicts
designs that increase conductance as they add channels.

The efficiency target and $G$ remain fixed. The theorem does not assert
uniform limits when efficiency approaches one or the target efficiency
varies with $K$ across a threshold. The adjacent-scale transition requires
a separate analysis. Although the preceding proof was stated for fixed
positive temperature, the uniform extension below includes cooling to zero.
Unequal transmissions, inductive
feedback, switching dynamics, and stochastic phase averaging are outside
the device class (Y.1). The realizing phases are ideal controls; a bound on
the precision or energy needed to set them is an additional design question.

## Y.7. Uniformity down to zero temperature

The weak-transmission limit in this part avoids the perfect-transmission
zero-temperature singularity: for all sufficiently large $K$,
$\tau_K\leq1/2$. At zero temperature define
$$
 j_{\tau,0}(\phi)=
 \frac{\tau\sin\phi}{\sqrt{1-\tau\sin^2(\phi/2)}}.
 \tag{Y.34}
$$
Let $b_n(\tau,0)$ be its positive sine amplitudes with the sign convention
in (Y.4).

**Corollary Y4 (bounded-temperature uniformity).**
Fix $G>0$, $0\leq e\lt 1$, and $0\lt U\lt \infty$. The limit (Y.12) is
uniform over $u\in[0,U]$. In particular, for any sequence
$u_K\in[0,U]$, including sequences that reach or tend to zero,
$$
 \frac{\mathcal P_K^{\max}(e;G,u_K)}
      {K b_N(G/K,u_K)}
 \longrightarrow C_N(e),
 \tag{Y.35}
$$
and
$$
 \mathcal P_K^{\max}(e;G,u_K)
 =C_N(e)\beta_N(u_K)G^N K^{1-N}[1+o(1)].
 \tag{Y.36}
$$
Here $\beta_N$ is continuous and strictly positive on $[0,U]$, with
$$
 \beta_n(0)=
 \frac{\binom{2n-2}{n-1}}{16^{n-1}}.
 \tag{Y.37}
$$
Thus cooling within a bounded temperature interval does not change the
fixed-efficiency output exponent under equal fragmentation at fixed $G$.

**Proof.**
For $0\leq\tau\leq1/2$, the Andreev-energy factor obeys
$$
 E_\tau(\phi)=\sqrt{1-\tau\sin^2(\phi/2)}
                 \geq1/\sqrt2.
$$
On this range define
$$
 H(E,u)=
 \begin{cases}
 \tanh(E/(2u))/E,&u>0,\\
 1/E,&u=0.
 \end{cases}
$$
Every fixed-order derivative in $E$ is continuous as $u\downarrow0$
and bounded uniformly on the compact energy and temperature ranges.
Indeed, the derivatives of $\tanh(E/(2u))-1$ are bounded by constants
times finite powers of $u^{-1}$ multiplied by
$\exp(-c/u)$, with a positive $c$ because $E\geq1/\sqrt2$.
These terms tend uniformly to zero. Consequently every fixed-order
$\tau$- and $\phi$-derivative of
$\tau\sin\phi\,H(E_\tau(\phi),u)$ is bounded uniformly for
$\tau\in[0,1/2]$, $u\in[0,U]$.

Taylor expansion at $\tau=0$ is therefore uniform in $u$. The
coefficient of $\tau^j$, $j\geq1$, is $\sin\phi$ times a polynomial
in $\cos\phi$ of degree at most $j-1$: before the factor
$\tau\sin\phi$, the expansion is in powers of
$\tau\sin^2(\phi/2)$. Thus its $n$-th harmonic vanishes when $j\lt n$.
It follows that
$$
 b_n(\tau,u)=\beta_n(u)\tau^n+O_{n,U}(\tau^{n+1})
 \tag{Y.38}
$$
uniformly on the temperature interval, and $\beta_n$ is continuous there.
For $u>0$ it equals the positive expression in (Y.6).

At $u=0$, the expansion
$$
 (1-x)^{-1/2}
  =\sum_{\ell\geq0}
       \frac{\binom{2\ell}{\ell}}{4^\ell}x^\ell
$$
shows that the first contribution to the $n$-th harmonic comes from
$\ell=n-1$. The highest sine harmonic of
$\sin\phi\,\sin^{2n-2}(\phi/2)$ has coefficient
$(-1)^{n-1}/4^{n-1}$. This yields (Y.37).
Strict positivity and continuity on a compact interval give a positive
lower bound for every fixed $\beta_n$. Hence (Y.38) is also a uniform
relative expansion.

At zero temperature, positivity of every sine amplitude also follows
directly from a positive resolvent integral. The identity
$$
 \frac1E=\frac2\pi\int_0^\infty\frac{d\omega}{E^2+\omega^2}
$$
and the geometric Fourier identity from Part T give
$$
 b_n(\tau,0)=\frac8\pi\int_0^\infty
 \left[
 \frac{\tau}
 {(\sqrt{1+\omega^2}+\sqrt{1+\omega^2-\tau})^2}
 \right]^n d\omega>0.
 \tag{Y.38a}
$$
The geometric series and the integral can be exchanged absolutely for
$\tau\leq1/2$, using the integrable bound
$\rho(\omega)\leq C\tau/(1+\omega^2)$ and a uniform ratio below one.
Thus the finite-support nonvanishing argument remains applicable at zero
temperature.

For positive $u$, the inherited coefficient-ratio bound satisfies
$$
 \frac{b_j(\tau,u)}{b_n(\tau,u)}
 \leq \rho_0(\tau,u)^{j-n}
 \leq q(\tau)^{j-n},\qquad
 q(\tau)=\frac{\tau}{(1+\sqrt{1-\tau})^2}.
 \tag{Y.39}
$$
The Fourier coefficients converge continuously as $u\downarrow0$.
Passing to that limit in (Y.39) proves the same inequality at zero
temperature. Since $q(\tau)=O(\tau)$, all geometric tail estimates in
the proof can use $q$ in place of $\rho$, uniformly in temperature.
The derivative estimate (Y.7) is uniform as well.

The upper compactness proof now applies to any sequence $u_K\in[0,U]$
with identical bounds. In the lower construction, all moment corrections
are uniformly $O(\tau_K)$, the positive density bounds and inverse-CDF
derivative estimates are uniform, and $K b_N$ is uniformly comparable
to $K^{1-N}$. At an exact threshold the ratio
$b_{N+1}/b_N$ is uniformly comparable to $\tau_K$, because
$\beta_{N+1}/\beta_N$ has positive lower and finite upper bounds on the
temperature interval. The positive endpoint margin therefore still
dominates the tail and quadrature errors uniformly.

These facts prove (Y.35) for every temperature sequence in the compact
interval. If the claimed uniform convergence failed, choosing at each
offending $K$ a temperature witnessing that failure would contradict
this sequence statement. This proves uniformity and (Y.36).
$\square$

# Part Z0. Positive moment prefixes and equal-channel realization

## A smooth density with an exact finite moment prefix

We use Haar measure $d\theta/(2\pi)$ on the circle, and moments
$$
 m_j(\mu)=\int e^{-ij\theta}\,d\mu(\theta).
$$
For a prescribed prefix $m_0=1$, $m_{-j}=\overline{m_j}$, define the
Hermitian Toeplitz matrix
$$
 T_D(m)=(m_{j-k})_{j,k=0}^{D}.
 \tag{Z.0.1}
$$
Transposing this convention conjugates the moments and does not change
positivity. The singular positive Toeplitz representation used below is
the standard representation proved in Lemma H1.

**Lemma Z0 (exact smooth realization of a strictly positive moment prefix).**
Fix an integer $D\geq1$. Suppose
$$
 T_D(m)\succeq\gamma I,\qquad 0\lt \gamma\leq1.
 \tag{Z.0.2}
$$
There is a positive smooth $2\pi$-periodic Haar probability density $w$
whose first $D$ moments are exactly $m_1,\ldots,m_D$, such that
$$
 \min w\geq\frac{7\gamma}{8},\qquad
 \|w^{(h)}\|_\infty\leq C_{D,h}\gamma^{-h-1}
       \quad(h=0,1,\ldots).
 \tag{Z.0.3}
$$
The constants depend only on the displayed fixed indices.

**Proof.**
Let $\ell=\lambda_{\min}(T_D)$. Since all diagonal entries of $T_D$
are one, $0\lt \gamma\leq\ell\leq1$. The matrix
$T_D-\ell I$ is singular positive semidefinite and Toeplitz.
By Lemma H1 it has a positive atomic representing measure $\nu$ with at
most $D$ atoms, total mass $1-\ell$, and nonconstant moments $m_j$
through order $D$. If $\ell=1$, all nonconstant moments vanish and
$\nu=0$. In either case $|m_j|\leq1$.

Set
$$
 \delta=\frac{\gamma}{8D(D+1)},\qquad r=1-\delta,
$$
and use the Haar-normalized Poisson kernel $P_r$ from (Y.26). Define
$$
 w(\theta)=\ell+(P_r*\nu)(\theta)
       +2\operatorname{Re}\sum_{j=1}^{D}
                       (1-r^j)m_je^{ij\theta},
 \qquad
 (P_r*\nu)(\theta)=\int P_r(\theta-x)\,d\nu(x).
 \tag{Z.0.4}
$$
The convolution has moment $r^jm_j$, and the finite correction restores
each $m_j$ exactly. Its zero Fourier coefficient is zero, so the mean of
$w$ is $\ell+(1-\ell)=1$. Since $1-r^j\leq j\delta$, the correction
has uniform norm at most
$$
 2\sum_{j=1}^{D}(1-r^j)|m_j|
 \leq2\delta\sum_{j=1}^{D}j
 =\delta D(D+1)=\frac{\gamma}{8}.
$$
The first two terms in (Z.0.4) are at least $\ell\geq\gamma$. This
proves the positive lower bound.

For a fixed derivative order $h$, the Fourier series of $P_r$ gives
$$
 \|P_r^{(h)}\|_\infty
 \leq \mathbf1_{\{h=0\}}+2\sum_{n\geq1}n^hr^n
 \leq C_h(1-r)^{-h-1}.
$$
The mass of $\nu$ is at most one. The finite correction polynomial has
derivatives bounded by constants depending on $D,h$; these also satisfy
the weaker bound in (Z.0.3). Substitution of $\delta$ proves the derivative
estimates. $\square$

The positivity in Lemma Z0 does not follow by writing the finite Fourier
polynomial $1+2\operatorname{Re}\sum_{j=1}^Dm_je^{ij\theta}$, which can
take negative values. The positive Haar component and Poisson convolution
in (Z.0.4) make the restoration of the prescribed prefix controlled.

### Equal-channel consequence

Let a moment prefix of fixed length $D$ depend on $K$, and suppose its
Toeplitz matrices satisfy
$$
 T_D(m^{(K)})\succeq
 c[\log(K+\mathrm e)]^{-a}I
$$
for fixed $c,a>0$. Lemma Z0 produces densities satisfying (Y.19).
Lemma Y2 then converts each density into exactly $K$ unit-multiplicity
channels with transmission $G/K$, total transmission exactly $G$, and
the current estimate (Y.21) for every fixed algebraic order $L$.

The density realizes its first $D$ moments exactly. The empirical
equal-channel moments are approximate; the associated current error has
arbitrary fixed algebraic accuracy. An asymptotic feasibility argument can
therefore retain an explicit efficiency margin and need not assume exact
equal-weight quadrature identities.

# Part Z. The joint efficiency-threshold and channel-fragmentation limit

## Z.1. Microscopic normalization

Fix a positive temperature parameter $u>0$ and a total transmission
$G>0$. There are exactly $K$ unit-multiplicity channels, each with
transmission $\tau_K=G/K$, for integers $K\ge G$. Their branch
phase offsets are independently adjustable. No variable arm weights or
additional channels are introduced. As before, independent offsets refer
to independently biased branches, not to eigenchannels sharing one
junction phase.

Write
$$
 j_{\tau,u}(\phi)=\sum_{k\ge1}\sigma_k b_k(\tau,u)\sin(k\phi),
 \qquad \sigma_k=(-1)^{k+1},
$$
where
$$
 b_k(\tau,u)=16u\sum_{m\ge0}\rho_m(\tau,u)^k,
 \qquad
 \rho_m=\frac{\tau}{(\sqrt{A_m}+\sqrt{A_m-\tau})^2},
 \qquad A_m=1+(2m+1)^2\pi^2u^2.
 \tag{Z.1}
$$
For a fixed positive integer $k$,
$$
 b_k(\tau,u)=c_k(u)\tau^k[1+O(\tau)],
 \qquad
 c_k(u)=16u\,4^{-k}\sum_{m\ge0}A_m^{-k}>0.
 \tag{Z.2}
$$
The expansion follows by expanding $\rho_m$ uniformly in $m$, since
$A_m\ge A_0>0$. Moreover,
$$
 \sum_{j\ge k}b_j\le\frac{b_k}{1-\rho_0}.
 \tag{Z.3}
$$
These bounds justify all tail estimates below at fixed $u,G$ and
fixed harmonic indices.

The empirical phase measure and its moments are
$$
 \mu_K=\frac1K\sum_{r=1}^K\delta_{\theta_r},
 \qquad m_k=\int e^{-ik\theta}\,d\mu_K(\theta).
$$
The current is therefore
$$
 J(\phi)=K\sum_{k\ge1}\sigma_k b_k
                    \operatorname{Im}(e^{ik\phi}m_k).
 \tag{Z.4}
$$
Let $P=\|J\|_\infty$ and use the absolute critical-current asymmetry
$\eta=|B-A|/(A+B)$. We may suppose $B=P\ge A$: reflecting every
offset realizes $\widetilde J(\phi)=-J(-\phi)$, which exchanges the
two peaks while preserving the physical class. A common shift of all
offsets can then place a positive maximizer at $\phi=0$.

## Z.2. The crossover law

For an integer $N\ge2$, set
$$
 n=N-1,\qquad e_n=\frac{N-2}{N},\qquad
 \varepsilon_K=\frac{b_N(G/K,u)}{b_{N-1}(G/K,u)}.
$$
In particular,
$$
 \varepsilon_K\sim\frac{c_N(u)}{c_{N-1}(u)}\frac{G}{K}.
$$
For $e\ge0$, let
$$
 \mathcal P_K^\uparrow(e)
 =\sup_{\boldsymbol\theta:\,\eta(J_{\boldsymbol\theta})\ge e}
                  \|J_{\boldsymbol\theta}\|_\infty.
$$
This is a maximum-output optimization; it is distinct from the
minimum-output frontiers of Part F.

**Theorem Z1 (joint threshold law with exactly K equal channels).**
Let $\delta_K\ge0$ satisfy
$$
 \frac{\delta_K}{\varepsilon_K}\longrightarrow\lambda\in[0,\infty).
$$
The efficiency constraint $\eta\ge e_n+\delta_K$ is feasible for all
sufficiently large $K$, and
$$
 \boxed{
 \frac{\mathcal P_K^\uparrow(e_n+\delta_K)}
      {K b_{N-1}(G/K,u)}
 \longrightarrow \frac{N(N-1)}2\,t_N(\lambda)
 },
 \tag{Z.5}
$$
where $t_N(\lambda)\in(0,1]$ is determined by
$$
 \frac{N^2\lambda}{4}\,t_N=1-t_N^2,
$$
or explicitly
$$
 t_N(\lambda)
 =\frac{\sqrt{(N^2\lambda/4)^2+4}-N^2\lambda/4}{2}.
 \tag{Z.6}
$$
The statement includes $\lambda=0$, sequences with
$\delta_K=o(\varepsilon_K)$, and the exact closed constraint
$\delta_K=0$. Temperature and $G$ are fixed; no simultaneous
zero-temperature assertion is made.

The nontrivial factor $1-t^2$ in (Z.6) comes from the positivity of
the microscopic phase distribution. It cannot be obtained merely by
placing independent bounds of one on all its Fourier moments.

## Z.3. Cyclic averaging and the limiting moment restriction

For a continuous periodic current, define
$$
 (\Pi_qJ)(\phi)=\frac1q\sum_{j=0}^{q-1}
                         J(\phi+2\pi j/q).
$$
If $J(0)=B$ and $A=-\min J$, then
$$
 B-(q-1)A\le q(\Pi_qJ)(0).
 \tag{Z.7}
$$
Only harmonics divisible by $q$ survive in $\Pi_qJ$.
For $q=N$, (Z.7) gives the exact inequality
$$
 \frac{\eta-e_n}{2}(A+B)\le(\Pi_NJ)(0).
 \tag{Z.8}
$$

**Lemma Z3 (critical positive-moment restriction).**
Suppose a probability measure on the circle has moments
$m_1=\cdots=m_{N-2}=0$ and $|m_{N-1}|=t$.
For $N\ge3$, positivity of its moments through order $N$ is
equivalent to
$$
 0\le t\le1,\qquad |m_N|\le1-t^2.
 \tag{Z.9}
$$
For $N=2$, the corresponding condition is instead
$$
 |m_1|\le1,\qquad |m_2-m_1^2|\le1-|m_1|^2.
 \tag{Z.10}
$$
Strict inequalities with $t\lt 1$ give a positive-definite truncated
Toeplitz matrix.

**Proof.** Let $T_N=(m_{j-i})_{0\le i,j\le N}$, with
$m_0=1$ and $m_{-k}=\overline{m_k}$. For $N\ge3$, the only
nonidentity part, after reordering indices, is
$$
 \begin{pmatrix} I_2&C\\ C^*&I_2\end{pmatrix},
 \qquad
 C=\begin{pmatrix}m_{N-1}&m_N\\0&m_{N-1}\end{pmatrix}.
$$
The remaining indices give identity blocks. The block matrix is
positive semidefinite precisely when $\|C\|\le1$. Its Schur
complement has determinant
$$
 \det(I_2-C^*C)=(1-t^2)^2-|m_N|^2,
$$
which proves (Z.9), including the strict form. For $N=2$, the
three-by-three determinant is
$$
 \det T_2=(1-|m_1|^2)^2-|m_2-m_1^2|^2.
$$
The principal minors give (Z.10). Conversely, these conditions imply
positive semidefiniteness; (Z.10) also implies $|m_2|\le1$.
The positive trigonometric-moment representation gives a probability
measure with precisely these finite moments. $\square$

## Z.4. Upper bound in Theorem Z1

First, the normalized peak is uniformly bounded. Apply (Z.7) with
$q=n=N-1$. The constraint $\eta\ge e_n$ gives $A\le B/n$, so
$$
 \frac{B}{n}\le B-(n-1)A
       \le nK\sum_{\ell\ge1}b_{\ell n}.
$$
Consequently
$$
 B\le n^2 Kb_n[1+o(1)].
 \tag{Z.11}
$$
This also covers $n=1$, for which the cyclic average is the current
itself and the last estimate is the direct Fourier-amplitude bound.

Consider any sequence of feasible arrays. Subsequence limits with
$B/(Kb_n)\to0$ already satisfy the desired upper bound, so suppose
the limit is positive. Orient and translate each array as in §Z.1.
The Fourier coefficients of its degree-$n$ truncation, divided by
$Kb_n$, are bounded by (Z.11); the remaining tail is $O(\varepsilon_K)$
in uniform norm. Pass to a subsequence on which these finitely many
coefficients converge. The normalized current then converges uniformly
to a nonzero $P_0\in\mathcal T_n^0$ satisfying
$\eta(P_0)\ge e_n$. The sharp Fejér efficiency bound forces equality,
and its equality classification gives
$$
 P_0(\phi)=\frac{tN}{2}(F_{N-1}(\phi)-1)
          =t\sum_{k=1}^{N-1}(N-k)\cos(k\phi)
 \tag{Z.12}
$$
for some $0\lt t\le1$. Here the center is zero because a positive
maximizer of every current was placed there. Thus
$$
 \frac B{Kb_n}\to\frac{tN(N-1)}2,
 \qquad
 \frac{A+B}{Kb_n}\to\frac{tN^2}{2}.
 \tag{Z.13}
$$

The lower moments tend to zero:
$$
 m_k=O(b_n/b_k)\longrightarrow0\quad(1\le k\lt n),
 \qquad m_n\longrightarrow i\sigma_n t.
$$
Pass to a further subsequence so that $m_N\to z$. Positive
semidefiniteness of each empirical Toeplitz matrix survives the limit.
For $N\ge3$, Lemma Z3 yields $|z|\le1-t^2$. Moreover,
$$
 \frac{(\Pi_NJ)(0)}{Kb_N}
   =\sigma_N\operatorname{Im}(m_N)+o(1)
   \longrightarrow\sigma_N\operatorname{Im}z\le1-t^2,
 \tag{Z.14}
$$
because the terms at frequencies $2N,3N,\ldots$ are negligible by
(Z.3).

The special case $N=2$ requires the center in (Z.10), rather than an
incorrect bound $|m_2|\le1-t^2$. In the normalization (Z.12),
$m_1\to it$, so $z$ lies in the disk centered at $-t^2$ with
radius $1-t^2$. The center is real. Since $\sigma_2=-1$,
$-\operatorname{Im}z\le1-t^2$, and (Z.14) remains valid. The real
part of this disk center corresponds to a sine second harmonic; it does
not contribute to the cyclic average at the limiting positive maximum.

Finally, (Z.8), the required $\delta_K$, and (Z.13)–(Z.14) imply
$$
 \frac{N^2\lambda t}{4}\le1-t^2.
 \tag{Z.15}
$$
Hence $t\le t_N(\lambda)$, proving the upper bound in (Z.5).
Every subsequence with a positive peak limit satisfies it, so the bound
holds for the global supremum as well.

## Z.5. Matching construction with equal integer channels

Fix any $0\lt t\lt t_N(\lambda)$. Choose a number $w$ such that
$$
 \frac{N^2\lambda t}{4}\lt w\lt 1-t^2.
 \tag{Z.16}
$$
There is such a number also when $\lambda=0$. For $N\ge3$, prescribe
the first $N$ moments by
$$
 m_k^{(K)}=i\sigma_k\,t(N-k)\frac{b_{N-1}}{b_k},
       \quad1\le k\le N-1,
 \qquad m_N^{(K)}=i\sigma_N w.
 \tag{Z.17}
$$
Their limiting Toeplitz matrix is positive definite by the strict form
of Lemma Z3. Thus the finite-$K$ matrices have a common positive
lower eigenvalue bound for all sufficiently large $K$.

For $N=2$, prescribe instead
$$
 m_1^{(K)}=it,\qquad m_2^{(K)}=-t^2-iw.
 \tag{Z.18}
$$
These matrices are positive definite because $w\lt 1-t^2$. The displaced
disk center is retained exactly.

Lemma Z0 supplies positive smooth densities with these exact truncated
moments and a uniform positive lower bound. Lemma Y2 then replaces each
density by exactly $K$ equally weighted phase nodes, while retaining
the microscopic transmission $G/K$ and total transmission $G$.
For clarity, the accuracy required here is stronger than first-order
Riemann-sum accuracy. For any fixed integer $s$, equally spaced
quantiles of a smooth positive density approximate each of its first
$N$ moments with error $O(K^{-s})$. The density and inverse-CDF
derivatives are uniformly bounded because the Toeplitz eigenvalue gap
is fixed. Taking $s>N$, the resulting low-harmonic current error,
divided by $Kb_{N-1}$, is
$$
 O\!\left(\frac{b_1}{b_{N-1}}K^{-s}\right)
   =O(K^{N-2-s})=o(\varepsilon_K).
 \tag{Z.19}
$$
The unprescribed harmonics beyond $N$ contribute
$O(b_{N+1}/b_{N-1})=O(K^{-2})=o(\varepsilon_K)$ by (Z.2)–(Z.3).
This proves the required microscopic, equal-channel realization; no
continuous arm weights are substituted for it.

For $N\ge3$, the resulting actual current has the uniform expansion
$$
 \frac{J_K(\phi)}{Kb_{N-1}}
 =P_0(\phi)+\varepsilon_K w\cos(N\phi)
      +o(\varepsilon_K),
 \tag{Z.20}
$$
where $P_0$ is (Z.12). For $N=2$, it is instead
$$
 \frac{J_K(\phi)}{Kb_1}
 =t\cos\phi+\varepsilon_K
       \bigl(w\cos(2\phi)+t^2\sin(2\phi)\bigr)
      +o(\varepsilon_K).
 \tag{Z.21}
$$

The positive maximum of $P_0$ is uniquely at zero, and its negative
minima are at $2\pi j/N$, $1\le j\le N-1$. The perturbation in
(Z.20) takes the same value $w$ at all these extrema. The additional
sine term in (Z.21) vanishes at both extrema. The elementary extrema
variation formula therefore gives
$$
 \begin{aligned}
 \frac{B_K}{Kb_{N-1}}
   &=\frac{tN(N-1)}2+\varepsilon_K w+o(\varepsilon_K),\\
 \frac{A_K}{Kb_{N-1}}
   &=\frac{tN}{2}-\varepsilon_K w+o(\varepsilon_K),\\
 \eta(J_K)
   &=e_n+\frac{4w}{tN^2}\varepsilon_K+o(\varepsilon_K).
 \end{aligned}
 \tag{Z.22}
$$
The formula used here follows directly from uniform convergence: for
$f+\varepsilon g+o(\varepsilon)$ on a compact set, any maximizing
sequence approaches the maximizer set of $f$; comparison with each
point of that set then gives
$\max f+\varepsilon\max_{\operatorname{argmax}f}g+o(\varepsilon)$.
The corresponding statement for minima is identical with signs
reversed. Thus no unproved smooth selection of an extremum is needed.

By (Z.16), the coefficient in the last line of (Z.22) is strictly
larger than $\lambda$. The actual arrays consequently satisfy the
closed constraint $\eta\ge e_n+\delta_K$ for all sufficiently large
$K$. They also give
$$
 \liminf_{K\to\infty}
 \frac{\mathcal P_K^\uparrow(e_n+\delta_K)}{Kb_{N-1}}
 \ge\frac{tN(N-1)}2.
$$
Letting $t\uparrow t_N(\lambda)$ proves the matching lower bound.
For $\lambda=0$, this argument uses $t\lt 1$ and $w>0$, then lets
$t\uparrow1$. It therefore covers exact threshold equality without
assuming that a finite-$K$ approximation approaches the efficiency
threshold from the correct side. This completes the proof of
Theorem Z1. $\square$

## Z.6. Nonvanishing output forces vanishing rectification

**Corollary Z2 (sharp nondegenerate-output rectification bound).**
Fix $0\lt r\lt 1$. Among the same exactly $K$ channels, let
$$
 \mathcal E_K(r)=\sup\left\{\eta(J):
                         \|J\|_\infty\ge rK b_1(G/K,u)\right\}.
$$
Then
$$
 \boxed{
 \frac{\mathcal E_K(r)}{b_2(G/K,u)/b_1(G/K,u)}
       \longrightarrow\frac1r-r
 }.
 \tag{Z.23}
$$
Equivalently, uniformly over all such designs,
$$
 \eta(J)\le\frac{b_2}{b_1}\left(\frac1r-r\right)
                 +o(b_2/b_1),
$$
and the leading constant is attainable asymptotically with the same
integer count and total transmission. At fixed $G,u$,
$$
 \mathcal E_K(r)
 \sim\frac{G}{4K}
      \frac{\sum_{m\ge0}A_m^{-2}}{\sum_{m\ge0}A_m^{-1}}
      \left(\frac1r-r\right).
 \tag{Z.24}
$$

**Proof.** Orient each current so that $B=\|J\|_\infty\ge A$, and
place a positive maximizer at zero. With $q=2$, (Z.8) is
$\eta(A+B)/2\le(\Pi_2J)(0)$. Since $A+B\ge B\ge rKb_1$,
the Fourier tail gives $\eta=O(b_2/b_1)$. Every convergent
subsequence of normalized peaks has limit $t\in[r,1]$, and the
leading waveform is $t\cos\phi$. The moment-disk argument in
§Z.4 therefore yields
$$
 \limsup\frac{\eta}{b_2/b_1}\le\frac{1-t^2}{t}
                  \le\frac1r-r.
$$
This compactness argument applies uniformly over the constrained
design class. For the lower bound, choose $r\lt t\lt 1$ and
$0\lt w\lt 1-t^2$, and use the actual equal-channel construction (Z.18)–
(Z.22). Its peak divided by $Kb_1$ tends to $t>r$, while
$\eta/(b_2/b_1)\to w/t$. Let $w\uparrow1-t^2$, then
$t\downarrow r$. Formula (Z.24) follows from (Z.2).
$\square$

The output restriction is physically nondegenerate: $Kb_1(G/K,u)$
tends to the positive constant $Gc_1(u)$. Thus fixed total
transmission split over increasingly many identical weak channels
cannot retain a nonzero rectification efficiency while retaining a fixed
fraction of that current scale. This is a statement about the extrema
of the equilibrium current–phase relation. It is not a thermodynamic
efficiency, output-power, or switching-current claim. The microscopic
temperature, common-transmission, and independent-branch assumptions
remain essential.

# Finite-channel minima, observation, and harmonic recovery

The overview and scope statements in this section refer to Parts F, O and H.
They study minimum signals and inference, while Parts X, Y and Z optimize
the largest useful output. Their different optimization directions and
device classes should be kept distinct.

## Technical overview

A finite number of identical short-junction channels supplies information
that an unrestricted positive phase mixture does not. For fixed positive
temperature $u$, common transmission $0\lt \tau\leq1$, total strength $M$,
and $K$ equal channels with freely chosen phase offsets, let $b_K$
be the absolute $K$-th sine coefficient of the exact thermal current
kernel. If $S$ is the current range and $\eta$ is the diode efficiency,
we prove, for every fixed $0\leq\eta_0\lt 1$,
$$
 \inf_{\eta\geq\eta_0}S\sim\frac{2Mb_K}{1-\eta_0},\qquad
 \inf_{\eta\geq\eta_0}\|J\|_\infty
       \sim Mb_K\frac{1+\eta_0}{1-\eta_0}.
$$
The lower bounds hold over all phase configurations. Actual phase
perturbations of equal-strength arrays attain the matching constants.
Convergence is uniform in positive transmission at fixed $u,\eta_0$.
For $K$ unit-multiplicity channels at fixed total transmission $G$,
the common transmission is $G/K$, and
$$
 Kb_K(G/K,u)\sim16uK\exp\!\left(\frac{G}{2(1+\pi^2u^2)}\right)
 \left(\frac{G}{4(1+\pi^2u^2)K}\right)^K.
$$
This is a superexponentially small current scale at fixed conductance.

It is also an operational precision scale. With bounded absolute error in
the complete current trace, worst-case efficiency error tends to zero
when noise is small compared with $Mb_K$, and tends to $1/2$ when it
is large compared with that scale. For near-cancellation arrays, the
corresponding worst-case phase-calibration scale is $b_K/b_1$: below it
all bounded phase errors preserve efficiency asymptotically, whereas
above it a specified correlated phase error produces an almost sinusoidal
current and destroys a nonzero original efficiency.

For a different supplied prior, at most $K$ positive phase atoms with
arbitrary weights and the same known thermal kernel, the first $K$
complex current harmonics determine both the total strength and the entire
current. A classical singular positive Toeplitz completion supplies an
explicit estimator. We prove a full-current Lipschitz error bound with
no minimum phase separation or minimum individual weight. Its constants
are explicit and are not claimed optimal as $K$ grows.

These results delimit the previous unrestricted-mixture information
obstruction; they do not contradict it. They concern minimum signals
and worst-case certification, not a universal penalty on the maximum
useful output of every efficient device. That separate maximum-output
question is treated in Parts X, Y and Z. Unknown heterogeneous
transmissions, screening and inductive feedback, stochastic measurement
models, and a joint zero-temperature or ideal-efficiency limit remain
outside the new theorems.

## Information classes for Parts F, O and H

For a nonzero mean-zero current, write $B=\max J$, $A=-\min J$,
$S=A+B$, and $\eta=|B-A|/(A+B)$. The inherited manuscript proved that
positive phase mixtures of a physical short-junction kernel can have
arbitrarily small nonzero range. Without a current-scale prior,
finite point observations then have an exact $1/2$ worst-case
efficiency error, even at zero noise. Its hard instances allow
unbounded atom counts and positive real arm weights. The question in Parts F, O and H is what a known finite count
of actual identical channels changes.

Parts F, O and H distinguish three classes. Part F uses exactly $K$
equal contributions, all with the same known transmission and temperature,
and optimizes only their phases. A real unit-multiplicity channel model
uses $M=K$; a fixed $M$ with weights $M/K$ is an effective normalized
arm model. Part O studies the deterministic trace and calibration
experiments on that class. Part H permits arbitrary nonnegative weights
on at most $K$ phase atoms, still with the same known kernel, and
observes a prefix of complex Fourier coefficients. The retained
Parts T, M, S, and R cover the larger historical classes and their
distinct observation models.

| Supplied information | New or retained consequence | Essential limitation |
|---|---|---|
| Equal $K$, known common kernel | Sharp all-phase minimum-range/efficiency frontier | Does not optimize heterogeneous transmissions |
| Actual $K$ channels, $\tau=G/K$ | Fixed-conductance superexponential scale | Independently controllable phases are assumed |
| Complete trace with adversarial absolute error | Two efficiency minimax precision regimes | No stochastic averaging conclusion |
| Bounded per-arm phase errors | Uniform sufficient tolerance and adverse direction near cancellation | Destructive conclusion requires small original current |
| At most $K$ positive atoms, first $K$ complex harmonics | Mass self-calibration and collision-independent current stability | Count cap and kernel must be trusted externally |
| Arbitrary positive mixtures and finite point data | Retained unrestricted efficiency obstruction | Does not have the new finite-count prior |

The main increment is the all-phase constrained frontier and its
operational consequences. Exact root recovery from consecutive power
sums is classical. So are positive Toeplitz decomposition, finite
recurrences, cyclic harmonic cancellation, Fejér kernels, and extrema
stability. None is counted as a separate original discovery.

### Antecedents of the finite-channel and recovery results

Seoane Souto, Leijnse and Schrade [SLS22] study the same thermal
short-junction setting and explicitly use equally spaced phases to
cancel low harmonics in their supplementary Eq.15. This supplies the
physical harmonic-filtering antecedent. Their construction is not
the all-phase minimum-current theorem proved here.

Bozkurt et al. [DFE23] develop Fourier waveform engineering with
adjustable arm strengths and analyze specified random strength disorder.
Our equal-strength construction changes only phase offsets, and Part O's
adverse perturbation is a deterministic correlated phase error. These
different statements are compatible; no refutation of their robustness
analysis is intended.

Faulhuber and Steinerberger [FS24] give a particularly close mathematical
comparison: small low-frequency sums, near-uniform configurations, and
Fourier perturbation enter their periodic Gaussian polarization problem.
We therefore do not claim a new general rigidity method. The odd thermal
current kernel, two separate critical-current extrema, a prescribed
efficiency, and the moving transmission $G/K$ are the specific objects
needed for the results here.

The one-dimensional singular positive Toeplitz representation described
in Yang, Xie and Stoica [CFP16] is classical. Part H proves the needed
version for completeness and attributes it. The new application-specific
estimate is a separation-independent bound for the smooth current
observable under $K$ complex harmonic errors, rather than stable
recovery of each microscopic phase.

The literature search identifies a public physical motivation and
close formal publications. It does not establish that the exact
finite-channel optimization question had previously been posed as
a named public open problem, or that no unexamined source contains
an equivalent result. Search scope, versions, and access restrictions
are recorded separately.

The thermal Fourier representation, resource-calibrated tails, slope
certificate, unrestricted finite-point laws, fixed-scale coefficient
minimax theorem, and harmonic/regularity theory appear in Parts T, M, S,
and R. Parts F, O, and H address finite-count cancellation and recovery.

# Part F. Finite identical channels: cancellation and efficiency at fixed resources

## F.1. Model, scope, and the sharp frontiers

The preceding information limits allow positive mixing measures with no
uniform bound on their support size. Here we impose a different, explicit
device constraint: there are exactly $K$ equal-strength channels, with
a common known transmission and temperature, and only their phase offsets
are varied. Coincident offsets are allowed. This restriction yields a
strictly positive current floor at each finite $K$, and permits a sharp
description of that floor when a nonzero diode efficiency is also required.

Independent phase control is a branch-level assumption. Transmission
eigenchannels within one ordinary short junction share that junction's
phase difference; their phases are not independent controls. A microscopic
realization of the model with $M=K$ therefore places the $K$ unit
channels in branches whose offsets can be biased independently, as in
the stipulated interferometer model [SLS22, DFE23]. We do not infer
independent phase control of $K$ eigenchannels inside a single junction.

Fix $u>0$ and $0\lt \tau\leq1$. We use the equilibrium short-junction kernel
and its Fourier normalization from Part T:
$$
 f(\phi)=j_{\tau,u}(\phi)
 =\sum_{k\geq1}a_k\sin(k\phi),\qquad
 a_k=(-1)^{k+1}b_k,\qquad
 b_k=16u\sum_{m\geq0}\rho_m^k>0,
$$
where
$$
 A_m=1+(2m+1)^2\pi^2u^2,\qquad
 \rho_m=\frac{\tau}
 {(\sqrt{A_m}+\sqrt{A_m-\tau})^2},\qquad \rho=\rho_0.
$$
Thus a real sine amplitude $b_k$ corresponds to a complex Fourier
coefficient of modulus $b_k/2$. For $M>0$, define
$$
 J_{\boldsymbol\theta}(\phi)
 =\frac{M}{K}\sum_{r=0}^{K-1}f(\phi-\theta_r).
$$
The physical sum of $K$ microscopic channels of multiplicity one has
$M=K$. Keeping $M$ fixed as $K$ varies instead describes equal-strength
effective arms; that normalization alone is not an integer-channel
realization. The results below state both interpretations separately.

Write
$$
 B=\max_\phi J(\phi),\quad A=-\min_\phi J(\phi),\quad
 S=A+B,\quad P=\|J\|_\infty=\max(A,B),\quad
 \eta=\frac{|B-A|}{A+B}.
$$
Every finite mixture considered here is nonzero, as proved in F.3. Since
its mean is zero, $A,B>0$ and $\eta\lt 1$. For a fixed
$\eta_0\in[0,1)$, let $\mathcal S_K(\eta_0;\tau,u,M)$ and
$\mathcal P_K(\eta_0;\tau,u,M)$ be the infima of $S$ and $P$,
respectively, over all phase configurations satisfying
$\eta\geq\eta_0$.

**Theorem F1 (minimum current range at prescribed efficiency).** For every
fixed $u>0$ and $0\leq\eta_0\lt 1$, the constraint is feasible for all
sufficiently large $K$, and
$$
 \mathcal S_K(\eta_0;\tau,u,M)
 \sim \frac{2Mb_K(\tau,u)}{1-\eta_0}.
 \tag{F1}
$$
The ratio tends to one uniformly over $0\lt \tau\leq1$. It is independent
of the positive scaling factor $M$.

**Theorem F2 (minimum peak current at prescribed efficiency).** Under the
same assumptions,
$$
 \mathcal P_K(\eta_0;\tau,u,M)
 \sim Mb_K(\tau,u)\frac{1+\eta_0}{1-\eta_0},
 \tag{F2}
$$
again uniformly over $0\lt \tau\leq1$.

These are necessary bounds over every phase array, together with matching
arrays of actual equal-strength channels. They do not assert that a
regular polygon is an exact finite-$K$ optimizer. For
$\eta_0>0$, the achieving asymptotic arrays are small, explicitly
specified perturbations of a regular polygon. The convergence is not
claimed to be uniform as $u\downarrow0$ or $\eta_0\uparrow1$.

The regular-polygon harmonic filter has existing Josephson-interferometer
antecedents [SLS22], and Fourier division and phase-array engineering are
established tools [DFE23]. Finite moment rank and Fourier rigidity likewise
have mathematical antecedents [CFP16, FS24]. We use these structures
explicitly. The result proved here is the all-phase lower bound with its
leading constant and its matching efficiency-constrained realization.

A consequence with a different dependence on channel count follows by
keeping the microscopic conductance budget fixed.

**Proposition F3 (moving transmission at fixed conductance).** Fix
$G>0$ and $u>0$, set $\tau_K=G/K$ for integers $K\geq G$, and write
$A_0=1+\pi^2u^2$. Then
$$
 b_K(G/K,u)
 \sim16u\,\exp\!\left(\frac{G}{2A_0}\right)
       \left(\frac{G}{4A_0K}\right)^K.
 \tag{F3}
$$

**Corollary F4 (integer-channel resource law).** For $K$ microscopic
channels of multiplicity one, all with transmission $G/K$, the total
transmission resource is exactly $G$. Optimizing over all their phases
gives
$$
 \begin{aligned}
 \mathcal S_K(\eta_0;G/K,u,K)
 &\sim\frac{32uK}{1-\eta_0}
       \exp\!\left(\frac{G}{2A_0}\right)
       \left(\frac{G}{4A_0K}\right)^K,\\
 \mathcal P_K(\eta_0;G/K,u,K)
 &\sim16uK\frac{1+\eta_0}{1-\eta_0}
       \exp\!\left(\frac{G}{2A_0}\right)
       \left(\frac{G}{4A_0K}\right)^K.
 \end{aligned}
 \tag{F4}
$$
The dimensional current is obtained by multiplying by
$I_\Delta=e\Delta/(2\hbar)$. The common transmission $G/K$ is part of
this statement: no optimization over arbitrary heterogeneous transmissions
with sum $G$ is asserted.

## F.2. Kernel estimates uniform in the common transmission

The uniformity in Theorems F1–F2 is needed to justify substitution of the
moving transmission in Corollary F4. We establish it before optimizing.

Set
$$
 r=\rho_0(1,u)\lt 1,\qquad q=A_0/A_1\lt 1,\qquad
 C=\sum_{m\geq0}A_0/A_m\lt \infty.
$$
These quantities depend only on the fixed positive temperature. Since
$1+\sqrt{1-\tau/A}$ increases with $A$,
$$
 \frac{\rho_m}{\rho_0}
 =\frac{A_0}{A_m}
 \left(
 \frac{1+\sqrt{1-\tau/A_0}}
      {1+\sqrt{1-\tau/A_m}}
 \right)^2
 \leq\frac{A_0}{A_m}.
$$
Consequently $0\lt \rho\leq r$, and
$$
 c_K:=\frac{b_K}{16u\rho^K}
 =\sum_{m\geq0}(\rho_m/\rho)^K,\qquad
 1\leq c_K\leq1+(C-1)q^{K-1}.
 \tag{F5}
$$
For the upper bound, the $m=0$ term equals one; every $m\geq1$
term is at most $q^{K-1}A_0/A_m$. In particular $c_K\to1$
uniformly for $0\lt \tau\leq1$.

Termwise comparison of the positive Matsubara sums gives, whenever
$j\geq l\geq1$,
$$
 \frac{b_j}{b_l}\leq\rho^{j-l},\qquad
 \sum_{\ell\geq2}\frac{b_{\ell K}}{b_K}
 \leq\frac{\rho^K}{1-\rho^K}.
 \tag{F6}
$$
The absolute convergence needed to differentiate the kernel twice follows
from the same estimates. In particular,
$$
 \begin{aligned}
 D_2:=\|f''\|_\infty
 &\leq\sum_{k\geq1}k^2b_k\\
 &=16u\sum_{m\geq0}
       \frac{\rho_m(1+\rho_m)}{(1-\rho_m)^3}\\
 &\leq16uC\rho\,\frac{1+r}{(1-r)^3}.
 \end{aligned}
 \tag{F7}
$$
All estimates retain the displayed $\rho$; their remaining constants
depend only on $u$. Thus they remain valid when $\tau$ tends to zero.

## F.3. A finite-support nonvanishing certificate

We first record a lower bound that does not require equal weights.

**Lemma F5 (bounded-support current floor).** Let $\mu$ be a probability
measure on the phase circle, supported on at most $K$ points, and let
$J=Mf*\mu$. Then
$$
 S\geq
 \frac{\pi M}{4\sum_{j=1}^K b_j^{-1}}
 \geq
 4\pi uM\,\frac{(1-\rho)\rho^K}{1-\rho^K}>0.
 \tag{F8}
$$
The result allows repeated support points, arbitrarily small positive
weights, and fewer than $K$ distinct points.

**Proof.** Write $m_j=\int e^{-ij\theta}\,d\mu(\theta)$. The Hermitian
Toeplitz matrix
$$
 T=(m_{r-s})_{0\leq r,s\leq K}
$$
is a positive sum of at most $K$ rank-one matrices, and hence is
singular. Its diagonal entries equal one. If
$2\sum_{j=1}^K|m_j|\lt 1$, every row of $T-I$ has absolute row sum less
than one. The geometric series would then invert $T=I+(T-I)$, a
contradiction. Therefore
$$
 \sum_{j=1}^K|m_j|\geq\frac12.
$$

For a real periodic function with range $S=A+B$, every nonzero complex
Fourier coefficient has modulus at most $S/\pi$. Indeed, rotate the
coefficient to the real axis and integrate against the resulting cosine.
On its positive part use the upper bound $B$, and on its negative part
use the lower bound $-A$. The two cosine integrals are $2$ and
$-2$, respectively, and the Fourier normalization is $1/(2\pi)$.
Here
$$
 |\widehat J_j|=\frac{Mb_j|m_j|}{2},
$$
so $|m_j|\leq2S/(\pi Mb_j)$. Summing proves the first inequality
in (F8). Finally $b_j\geq16u\rho^j$ and
$$
 \sum_{j=1}^K\rho^{-j}
 =\rho^{-K}\frac{1-\rho^K}{1-\rho}
$$
give its second inequality. $\square$

This finite moment-rank argument is classical in character. The stronger
leading constant below uses an additional equal-weight identity that is
not available for an arbitrary positive weighted measure.

## F.4. Newton rigidity at the cancellation scale

For equal weights, let
$$
 z_r=e^{-i\theta_r},\qquad p_j=\sum_{r=0}^{K-1}z_r^j,\qquad
 m_j=p_j/K,
$$
and introduce the elementary-symmetric generating polynomial
$$
 P_0(t)=\prod_{r=0}^{K-1}(1+z_rt)
       =\sum_{l=0}^K e_lt^l.
$$
Because every $z_r$ lies on the unit circle, $|e_K|=1$.
Newton's generating identity is
$$
 P_0(t)=
 \exp\!\left(\sum_{j\geq1}(-1)^{j+1}\frac{p_j}{j}t^j\right).
 \tag{F9}
$$

**Lemma F6 (dominance of the $K$th moment).** Set
$$
 s=\frac{S}{Mb_K},\qquad
 H_{K-1}=\sum_{h=1}^{K-1}\frac1h,\qquad H_0=0,
$$
and
$$
 E_K(s)=s c_K
   \left[\exp\!\left(Ks c_K\rho^KH_{K-1}\right)-1\right].
$$
Then
$$
 |m_K|\geq1-E_K(s).
 \tag{F10}
$$
For every fixed $s_*>0$, uniformly in $0\lt \tau\leq1$ and
$0\lt s\leq s_*$,
$$
 E_K(s)=O_{u,s_*}\!\left(K\rho^K\log(K+1)\right).
 \tag{F11}
$$

**Proof.** Centering $J$ at the midpoint of its range gives the convenient
bound $|\widehat J_j|\leq S/2$. The exact Fourier coefficient formula
therefore implies, for $1\leq j\leq K$,
$$
 |p_j|\leq\frac{KS}{Mb_j}
 \leq Ks c_K\rho^{K-j}.
$$
Put $x=Ks c_K\rho^K$. The single-factor contribution to the coefficient
of $t^K$ in (F9) is $(-1)^{K+1}p_K/K$. Every other contribution
contains at least two power sums. Taking absolute values coefficientwise
and using $|p_j|\leq x\rho^{-j}$ gives
$$
 \left|e_K-(-1)^{K+1}\frac{p_K}{K}\right|
 \leq\rho^{-K}
      \left[\frac{(x)_K}{K!}-\frac{x}{K}\right],
 \tag{F12}
$$
where $(x)_K=x(x+1)\cdots(x+K-1)$. To verify the majorant exactly,
use
$$
 \exp\!\left(x\sum_{j\geq1}\frac{t^j}{j}\right)
 =(1-t)^{-x}.
$$
Its $t^K$ coefficient is $(x)_K/K!$; subtracting $x/K$ removes
precisely its single-factor contribution. Terms with index greater than
$K$ do not affect this coefficient.

Since
$$
 \frac{(x)_K}{K!}
 =\frac{x}{K}\prod_{h=1}^{K-1}(1+x/h),
$$
the right side of (F12) is at most
$$
 \frac{x}{K\rho^K}\left(e^{xH_{K-1}}-1\right)=E_K(s).
$$
Together with $|e_K|=1$, this proves (F10). For bounded $s$,
(F5), $\rho\leq r\lt 1$, and $H_{K-1}\leq1+\log K$ show that
$xH_{K-1}\to0$ uniformly. Applying $e^y-1=O(y)$ proves
(F11). The case $K=1$ has an empty product and $E_1=0$.
$\square$

The lemma does not assume approximately uniform phases or distinct roots.
It says that any equal-channel array already operating at range
$O(Mb_K)$ must retain nearly the full normalized $K$th moment.

## F.5. Separate lower bounds on the two critical currents

**Lemma F7 (two-sided critical-current floor).** Every equal-channel
configuration satisfies
$$
 \frac{\min(A,B)}{Mb_K}
 \geq1-E_K(s)-\frac{\rho^K}{1-\rho^K},
 \qquad s=\frac{S}{Mb_K}.
 \tag{F13}
$$
Equivalently,
$$
 s(1-\eta)\geq
 2\left[1-E_K(s)-\frac{\rho^K}{1-\rho^K}\right].
 \tag{F14}
$$
If the displayed right side is negative, the inequality is simply
uninformative; it may be replaced by its positive part.

**Proof.** Choose $\phi_+$ so that the $K$th harmonic of $J$ has
value $Mb_K|m_K|$. If that coefficient vanishes, any phase can be
used. Averaging $J$ over
$\phi_++2\pi r/K$, $0\leq r\lt K$, removes every harmonic not divisible
by $K$. Because $|m_j|\leq1$,
$$
 B\geq\frac1K\sum_{r=0}^{K-1}J(\phi_++2\pi r/K)
 \geq Mb_K|m_K|-M\sum_{\ell\geq2}b_{\ell K}.
$$
At $\phi_++\pi/K$, the principal $K$th harmonic changes sign.
Applying the same averaging argument to $-J$ gives the identical
lower bound for $A$. Equations (F6) and (F10) prove (F13).
Finally $\min(A,B)=S(1-\eta)/2$ proves (F14). $\square$

Thus both critical currents, rather than only the total range or one
Fourier coefficient, have the leading floor $Mb_K$ whenever
$S/(Mb_K)$ stays bounded. For any fixed bound on that ratio,
$$
 \frac{\min(A,B)}{Mb_K}\geq1-o(1)
$$
uniformly in the common transmission.

When $\eta_0=0$, the upper comparison is already supplied by a regular
$K$-gon. Take
$$
 t_r=\theta_*+2\pi r/K,\qquad
 \theta_*=
 \begin{cases}
 0,&K\ \text{odd},\\
 \pi/K,&K\ \text{even}.
 \end{cases}
$$
The principal surviving term of $J/M$ is $b_K\sin(K\phi)$;
the remaining multiples of $K$ have total amplitude at most
$b_K\rho^K/(1-\rho^K)$. The current is odd about a suitable phase,
so its efficiency is exactly zero. Consequently
$$
 P\leq\frac{Mb_K}{1-\rho^K},\qquad
 S\leq\frac{2Mb_K}{1-\rho^K}.
 \tag{F15}
$$
Together with Lemma F7, this proves (F1)–(F2) for $\eta_0=0$.
The next construction handles positive efficiency.

## F.6. A real phase perturbation that produces a shifted Fejér spike

We now construct currents, rather than postulating a desired waveform.
Fix integers $1\leq N\lt K/2$, a parameter $c>0$, and
$\phi_*=\pi/(2K)$. Let
$$
 F_N(x)=\frac1{N+1}\left|\sum_{j=0}^Ne^{ijx}\right|^2,
 \qquad
 h(\phi)=\frac{c}{N+1}\,[F_N(\phi-\phi_*)-1].
$$
The classical Fejér expansion gives
$$
 h(\phi)=\operatorname{Re}\sum_{j=1}^NH_je^{ij\phi},
 \qquad
 H_j=d_je^{-ij\phi_*},\qquad
 d_j=\frac{2c}{N+1}\left(1-\frac{j}{N+1}\right).
$$
All $d_j$ are nonnegative, and
$$
 \min h=-\frac{c}{N+1},\quad
 h(\phi_*)=\max h=\frac{cN}{N+1},\quad
 \sum_{j=1}^Nd_j=\frac{cN}{N+1}\leq c.
 \tag{F16}
$$

Starting from the regular phases $t_r$ in F.5, define
$$
 D_j=-\frac{b_KH_j}{ja_j},\qquad
 \epsilon_r=2\operatorname{Re}\sum_{j=1}^ND_je^{ijt_r},
 \qquad \theta_r=t_r+\epsilon_r.
 \tag{F17}
$$
The perturbations are real. No weight, transmission, or channel
multiplicity is changed. Discrete orthogonality and $2N\lt K$ imply
$$
 \frac1K\sum_r\epsilon_re^{-ijt_r}=D_j,\qquad 1\leq j\leq N.
$$
Moreover, by (F6) and (F16),
$$
 \max_r|\epsilon_r|
 \leq2b_K\sum_{j=1}^N\frac{d_j}{jb_j}
 \leq2c\rho^{K-N}.
 \tag{F18}
$$

Taylor's theorem, applied separately to each channel, yields
$$
 \frac{J(\phi)}M
 =\frac1K\sum_rf(\phi-t_r)
  -\frac1K\sum_r\epsilon_rf'(\phi-t_r)+R_2(\phi),
 \qquad
 \|R_2\|_\infty\leq\frac{D_2}{2}\max_r\epsilon_r^2.
$$
The harmonics $1,\ldots,N$ of the linear term are exactly $b_Kh$,
because its $j$th real Fourier amplitude is
$-ja_jD_j=b_KH_j$.

The remaining linear harmonics occur at indices $qK+j$ and $qK-j$,
where $q\geq1$ and $1\leq j\leq N$. The associated discrete
Fourier coefficients have moduli $|D_j|$; the phase twist from
$\theta_*$ has modulus one. These two classes do not overlap because
$2N\lt K$. Their total amplitude, divided by $b_K$, is at most
$$
 \begin{aligned}
 &\sum_{j=1}^N\frac{d_j}{jb_j}
   \sum_{q\geq1}
    \bigl[(qK+j)b_{qK+j}+(qK-j)b_{qK-j}\bigr]\\
 &\hspace{1cm}\leq
 \frac{4cK\rho^{K-2N}}{(1-\rho^K)^2}.
 \end{aligned}
 \tag{F19}
$$
Indeed, (F6) bounds the two coefficient ratios by
$\rho^{qK}$ and $\rho^{qK-2j}$. Each index is at most $2qK$,
$\sum_jd_j/j\leq c$, and
$\sum_{q\geq1}q\rho^{qK}=\rho^K/(1-\rho^K)^2$.

By (F7), (F18), and $b_K\geq16u\rho^K$, the normalized quadratic
remainder is at most
$$
 \frac{\|R_2\|_\infty}{b_K}
 \leq2c^2C\rho\,\frac{1+r}{(1-r)^3}\rho^{K-2N}.
 \tag{F20}
$$
Combining the original regular-array tail with (F19)–(F20) gives an
actual phase configuration satisfying
$$
 \left\|
 \frac{J}{Mb_K}-\bigl[\sin(K\phi)+h(\phi)\bigr]
 \right\|_\infty
 \leq R_K(c,N),
 \tag{F21}
$$
where the explicit error is
$$
 R_K(c,N)=
 \frac{\rho^K}{1-\rho^K}
 +\frac{4cK\rho^{K-2N}}{(1-\rho^K)^2}
 +2c^2C\rho\,\frac{1+r}{(1-r)^3}\rho^{K-2N}.
 \tag{F22}
$$
For bounded $c$ and $N=\lfloor K/3\rfloor$, this tends to zero
uniformly in $0\lt \tau\leq1$, at rate
$O_{u,c}(K r^{K/3})$. Thus the proof controls errors relative to the
small current scale $b_K$; it does not divide an unspecified
absolute approximation error by an exponentially vanishing signal.

## F.7. Enforcing the efficiency inequality and completing the optimization

At the spike center, $\sin(K\phi_*)=1$. Globally,
$\sin(K\phi)\geq-1$ and $h(\phi)\geq-c/(N+1)$.
Therefore (F16) and (F21) imply
$$
 \begin{aligned}
 1+\frac{cN}{N+1}-R_K
 &\leq \frac B{Mb_K}
 \leq1+\frac{cN}{N+1}+R_K,\\
 \frac A{Mb_K}
 &\leq1+\frac c{N+1}+R_K,\\
 \frac S{Mb_K}&\leq2+c+2R_K.
 \end{aligned}
 \tag{F23}
$$
No location estimate for the negative extremum is needed. When the
resulting lower bound on $B-A$ is positive, these inequalities give
$$
 \eta\geq
 \frac{c(1-2/(N+1))-2R_K(c,N)}
      {2+c+2R_K(c,N)}.
 \tag{F24}
$$

For $0\lt \eta_0\lt 1$, set
$$
 c_0=\frac{2\eta_0}{1-\eta_0},\quad C_*=2c_0+1,\quad
 N=\lfloor K/3\rfloor,\quad m=N+1,\quad
 d_K=1-\eta_0-\frac2m.
$$
Take $K$ large enough that
$$
 d_K\geq\frac{1-\eta_0}{2},\qquad
 R_K(C_*,N)\leq\frac{1-\eta_0}{4(1+\eta_0)}.
 \tag{F25}
$$
These are explicit finite-$K$ sufficient conditions. They hold for
all sufficiently large $K$, uniformly in $\tau$, because
$K-2N\geq K/3$. Define
$$
 \gamma_K=\frac{2\eta_0}{d_K}
       +\frac{4(1+\eta_0)}{1-\eta_0}\,R_K(C_*,N).
 \tag{F26}
$$
The first term is at most $2c_0$, and the second is at most one, so
$\gamma_K\leq C_*$. This construction amplitude is distinct from the
kernel ratio $c_K$ in (F5). The error $R_K(c,N)$ is increasing in $c$.
Consequently
$$
 \gamma_Kd_K-2\eta_0
 \geq2(1+\eta_0)R_K(C_*,N)
 \geq2(1+\eta_0)R_K(\gamma_K,N).
$$
This is exactly the inequality needed in (F24) to obtain
$\eta\geq\eta_0$. Its lower numerator is positive. Thus the
construction meets the actual closed efficiency constraint, not merely
a limiting value whose direction of approach is unspecified.

Since
$$
 \gamma_K=c_0+O_{\eta_0}(K^{-1})
       +O_{u,\eta_0}(K r^{K/3}),
$$
equation (F23) proves
$$
 \begin{aligned}
 \mathcal S_K/(Mb_K)
 &\leq\frac2{1-\eta_0}+O_{u,\eta_0}(K^{-1}),\\
 \mathcal P_K/(Mb_K)
 &\leq\frac{1+\eta_0}{1-\eta_0}
       +O_{u,\eta_0}(K^{-1}).
 \end{aligned}
 \tag{F27}
$$
For the second inequality, use the upper bounds on both $A$ and
$B$ in (F23); $N\geq1$.

It remains to show that an arbitrary competing configuration cannot do
better to leading order. Any configuration with range above a fixed
constant multiple of the candidate range cannot lower
$\mathcal S_K$. For the remaining configurations,
$s=S/(Mb_K)$ is uniformly bounded, so Lemma F7 gives
$\min(A,B)\geq Mb_K[1-o(1)]$. The identities
$$
 S=\frac{2\min(A,B)}{1-\eta},\qquad
 P=\min(A,B)\frac{1+\eta}{1-\eta}
$$
then give the lower bounds in (F1)–(F2), since both factors increase
with $\eta$. In minimizing $P$, it suffices analogously to consider
$P/(Mb_K)$ bounded by the explicit candidate; then
$S\leq2P$ supplies the same bounded-range condition.

For completeness, at each positive $\tau$, the phase torus is compact,
the current and its extrema vary continuously, and (F8) excludes a
vanishing denominator. The nonempty constraint set
$\{\eta\geq\eta_0\}$ is therefore compact, so the relevant infima are
attained whenever the construction establishes feasibility. All estimates
used above are uniform in $\tau$. This completes Theorems F1 and F2.
The proof gives an $O(1/K)$ upper correction and an exponentially
small lower correction; it does not identify the optimal next-order
term.

## F.8. Fixed conductance and the integer interpretation

We now prove Proposition F3. For fixed $u>0$, Taylor expansion of
the explicit expression for $\rho_0$ at $\tau=0$ gives
$$
 \rho_0(\tau,u)
 =\frac{\tau}{4A_0}
    \left[1+\frac{\tau}{2A_0}+O_u(\tau^2)\right].
$$
Substituting $\tau=G/K$ and taking logarithms yields
$$
 K\log\rho_0(G/K,u)
 =K\log\!\left(\frac{G}{4A_0K}\right)
   +\frac{G}{2A_0}+O_{u,G}(K^{-1}).
$$
The uniform bound (F5) gives $c_K\to1$ along this moving
transmission sequence. Since $b_K=16u c_K\rho_0^K$,
exponentiation proves (F3). Applying the uniformly valid Theorems
F1–F2 with $M=K$ proves (F4).

Each constructed device in this corollary has exactly $K$ microscopic
channels of multiplicity one, distributed among independently phase-biased
single-channel branches. All have transmission $G/K$; only the branch
offsets are perturbed. There is no substitution of infinitesimal positive
real channel multiplicities, and the total transmission remains exactly
$K(G/K)=G$. At fixed $\tau$, by contrast, the physical resource
is $G=K\tau$, and the current floor has the exponential factor
$\rho_0(\tau,u)^K$, multiplied by $K$. At fixed $G$ the
transmission itself decreases, producing the superexponential factor
$K^{-K}$ in (F4).

These statements assume that the stipulated equal transmissions and
independent phase offsets are available within the device model. They
do not establish fabrication feasibility, tolerance to uncontrolled
phase errors, or a theory of raw switching-current or resonator
measurements. In particular, a positive mathematical floor may be far
below a given experimental noise level.

## F.9. What changes relative to the unrestricted mixing results

The unrestricted finite-observation impossibility in the retained earlier
manuscript permits unbounded atom counts and positive real strengths.
It remains valid in that class. Lemma F5 shows why its absence of any
current-scale floor cannot simply be transferred to a class with known
bounded support and a fixed common kernel. Theorems F1–F2 sharpen this
observation for equal channels and quantify the additional range
needed to maintain a prescribed nonzero efficiency.

Conversely, Corollary F4 shows that using integer microscopic channels
does not provide a count-independent signal floor at fixed total
transmission. The floor collapses superexponentially along a particular
fully specified equal-transmission sequence. The comparison separates
bounded channel count, fixed individual transmission, and fixed total
conductance; none of these constraints is silently substituted for
another.

No noisy reconstruction theorem or point-sample complexity conclusion
follows merely from the optimization above. Those require an observation
model and separate stability bounds. The regular-polygon filter,
positive-kernel Fourier engineering, moment-rank obstruction, Newton
identities, and Fejér kernel are inherited tools [SLS22, DFE23, CFP16,
FS24]. The present claims concern their stated all-phase extremal
consequence, including the leading constants, the same-resource
efficiency construction, and the uniform moving-transmission limit.

# Part O. Observation and phase-calibration precision

## O1. Model, scale, and a uniform floor

Fix $u>0$, let $0\lt \tau_K\leq1$ and $M_K>0$, and consider
$$
 {\cal E}_K=\left\{J(\phi)=\frac{M_K}{K}
       \sum_{j=1}^K f_{\tau_K,u}(\phi-\theta_j):
       \theta_j\in{\mathbb R}/2\pi{\mathbb Z}\right\}.
$$
All phases are allowed, including collisions. The common kernel and the number
of channels are known. The total strength is $M_K$; actual unit-multiplicity
channels correspond to $M_K=K$. Write
$$
 f_{\tau,u}(\phi)=\sum_{n\geq1}(-1)^{n+1}b_n(\tau,u)\sin(n\phi),\qquad
 b_n=16u\sum_{m\geq0}\rho_m^n,
$$
$$
 \rho_m=\frac{\tau}{(\sqrt{A_m}+\sqrt{A_m-\tau})^2},\qquad
 A_m=1+(2m+1)^2\pi^2u^2.
$$
Let $r=\rho_0(1,u)\lt 1$, $C=\sum_{m\geq0}A_0/A_m\lt \infty$, and use
$$
 L_K=M_Kb_K(\tau_K,u),\qquad
 e_K=\frac{b_K(\tau_K,u)}{b_1(\tau_K,u)}.
$$
The finite-support floor already proved in the Part F implies
$$
 S(J):=\max J-\min J
 \geq \frac{\pi M_K}{4\sum_{n=1}^K b_n^{-1}}
 \geq \frac{\pi(1-r)}{4C}L_K=:c_uL_K.                 \tag{O1}
$$
Indeed the second lower bound there is
$4\pi uM_K(1-\rho_0)\rho_0^K/(1-\rho_0^K)$, whereas
$b_K\leq16uC\rho_0^K$. The constant in (O1) is independent of $K,\tau_K,M_K$.
All currents have zero mean and are nonzero, so both positive and negative
critical currents are strictly positive. Their efficiency
$$
 \eta(J)=\frac{|\max J+\min J|}{\max J-\min J}
$$
therefore lies in $[0,1)$.

The analytic coefficient comparison also gives, uniformly in $\tau$,
$$
 \frac{\|f'\|_\infty}{b_1}
 \leq\sum_{n\geq1}n r^{n-1}=\frac1{(1-r)^2},\qquad
 \frac{\|f''\|_\infty}{b_1}
 \leq\sum_{n\geq1}n^2 r^{n-1}
 =\frac{1+r}{(1-r)^3}.                               \tag{O2}
$$
The arguments below require fixed positive $u$, not a limit uniform at zero
temperature.

## O2. Efficiency from a complete current trace with bounded absolute error

An observation is an arbitrary bounded real $2\pi$-periodic function $Y$
satisfying $\|Y-J\|_\infty\leq\delta$. There is no sampling or stochastic
averaging assumption. Define the deterministic minimax absolute error
$$
 {\cal R}_K(\delta)=
 \inf_{\widehat\eta}\ \sup_{J\in{\cal E}_K}\
 \sup_{\|Y-J\|_\infty\leq\delta}
       |\widehat\eta(Y)-\eta(J)|,                    \tag{O3}
$$
where estimators take values in $[0,1]$. They may know $K,M_K,\tau_K,u$.

### Theorem O2 (two sharp precision regimes)

For any sequences $\tau_K\in(0,1]$, $M_K>0$, and $\delta_K\geq0$,
$$
 \frac{\delta_K}{L_K}\longrightarrow0
       \quad\Longrightarrow\quad {\cal R}_K(\delta_K)\longrightarrow0,
                                                                  \tag{O4}
$$
$$
 \frac{\delta_K}{L_K}\longrightarrow\infty
       \quad\Longrightarrow\quad {\cal R}_K(\delta_K)\longrightarrow\frac12.
                                                                  \tag{O5}
$$
Thus $L_K$ is the dividing order for these two regimes. No exact crossover
function at a fixed nonzero ratio $\delta_K/L_K$ is claimed.

**Proof of (O4).** Put $B=\sup J$, $A=-\inf J$, $S=A+B$, and
$T=B-A$. For $Y$, define $S_Y=\sup Y-\inf Y$ and
$T_Y=\sup Y+\inf Y$. Both suprema and infima are 1-Lipschitz in uniform
norm, so $|S_Y-S|\leq2\delta$ and $|T_Y-T|\leq2\delta$.
If $S_Y>0$, use the estimator obtained by clipping $|T_Y|/S_Y$ to
$[0,1]$; if $S_Y=0$, set it to $1/2$. Since $|T|\leq S$, when
$2\delta\lt S$,
$$
 |\widehat\eta(Y)-\eta(J)|
 \leq\frac{4\delta}{S-2\delta}.
$$
Projection onto $[0,1]$ cannot increase the error to a point in that interval.
Equation (O1) gives
$$
 {\cal R}_K(\delta)\leq
 \min\left\{\frac12,\frac{4\delta}{c_uL_K-2\delta}\right\}
 \quad\hbox{if }2\delta\lt c_uL_K.                       \tag{O6}
$$
The constant estimator $1/2$ gives the first alternative. Equation (O4) follows.

**Proof of (O5).** Fix any $\eta_*\in(0,1)$. The shifted Fejér construction
in the finite-channel frontier supplies, for all sufficiently large $K$,
a current $J_{1,K}\in{\cal E}_K$ with
$\eta(J_{1,K})\geq\eta_*$ and $\|J_{1,K}\|_\infty\leq C_{\eta_*,u}L_K$.
The constants and feasibility threshold are uniform in $\tau_K$.
The regular polygon current $J_{0,K}$ has efficiency zero and norm
at most $L_K/(1-r^K)$. Hence
$$
 \frac12\|J_{1,K}-J_{0,K}\|_\infty\leq C'_{\eta_*,u}L_K.
$$
If $\delta_K/L_K\to\infty$, the single midpoint trace
$Y_K=(J_{1,K}+J_{0,K})/2$ is an allowed observation for both currents
eventually. Every estimator must make error at least $\eta_*/2$ on
one of them. Therefore $\liminf_K{\cal R}_K(\delta_K)\geq\eta_*/2$.
First take this limit for fixed $\eta_*$, then let $\eta_*\uparrow1$.
The constant estimator gives ${\cal R}_K\leq1/2$, completing the proof.
There is no interchange of a nonuniform joint $K,\eta_*$ limit. $\square$

This is an obstruction even when the complete static current trace is supplied.
It consequently also obstructs any finite set of measurements whose error
model admits restrictions of the same bounded-error traces. It does not
exclude improvement through independent stochastic noise, repeated averaging,
additional physical observations, or stronger priors.

## O3. A worst-case phase-calibration threshold near cancellation

For a phase array $(\theta_j)$, a perturbed array has phases
$\theta_j+\Delta_j$ with $|\Delta_j|\leq\varepsilon$. These are
deterministic, possibly correlated errors. Neither transmissions nor weights
change.

### Theorem O3 (sufficient precision and a matching destructive scale)

1. For every sequence of arrays $J_K\in{\cal E}_K$, if
   $\varepsilon_K/e_K\to0$, then
   $$
    \sup_{|\Delta_j|\leq\varepsilon_K}
       |\eta(\widetilde J_K)-\eta(J_K)|\longrightarrow0.       \tag{O7}
   $$

2. Suppose in addition the unperturbed sequence is in the cancellation
   regime $\|J_K\|_\infty\leq C_*L_K$, with $C_*$ independent of $K$.
   If $\varepsilon_K\to0$ and $\varepsilon_K/e_K\to\infty$, then,
   for any fixed $\psi$, the admissible correlated errors
   $$
     \Delta_j=\varepsilon_K\cos(\theta_j-\psi)                \tag{O8}
   $$
   satisfy
   $$
     \left\|
       \frac{\widetilde J_K}{M_Kb_1\varepsilon_K}
          +\frac12\cos(\,\cdot-\psi)
     \right\|_\infty\longrightarrow0,\qquad
     \eta(\widetilde J_K)\longrightarrow0.                    \tag{O9}
   $$
   If the unperturbed efficiencies stay bounded away from zero, these
   errors therefore destroy their efficiency by a nonvanishing amount.

The second assertion is specifically about small-signal arrays. It is not
a claim that every efficient array is fragile at this scale.

**Proof of the sufficient part.** The mean value theorem gives
$$
 \|\widetilde J_K-J_K\|_\infty
       \leq M_K\|f'\|_\infty\varepsilon_K
       \leq\frac{M_Kb_1\varepsilon_K}{(1-r)^2}.              \tag{O10}
$$
Divide by the uniform range floor $c_uM_Kb_K$, use the extrema
perturbation estimate from Theorem O2, and apply
$b_1\varepsilon_K/b_K=\varepsilon_K/e_K\to0$. This proves (O7)
uniformly over all allowed errors and all arrays.

**Proof of the destructive part.** Let
$\mu_K=K^{-1}\sum_j\delta_{\theta_j}$ and
$m_{\ell,K}=\int e^{-i\ell\theta}\,d\mu_K$. For each fixed positive
integer $\ell$, the Fourier coefficient bound gives, once $K\geq\ell$,
$$
 |m_{\ell,K}|
 \leq\frac{2\|J_K\|_\infty}{M_Kb_\ell}
 \leq2C_*\frac{b_K}{b_\ell}
 \leq2C_*r^{K-\ell}\longrightarrow0.                       \tag{O11}
$$
Negative moments are conjugates and $m_{0,K}=1$. This is the limited
equidistribution statement required here; it does not assert a stable
estimate of the individual nodes.

Taylor expansion with (O8) yields
$$
 \widetilde J_K(\phi)
 =J_K(\phi)-M_K\varepsilon_K
    \int\cos(\theta-\psi)f'(\phi-\theta)\,d\mu_K(\theta)
       +R_K(\phi),\qquad
 \|R_K\|_\infty\leq\frac{M_K\varepsilon_K^2}{2}\|f''\|_\infty. \tag{O12}
$$
After division by $b_1$, the Fourier series of $f'$ has coefficient
absolute values bounded by $n r^{n-1}$, a summable sequence independent
of $K$ and $\tau_K$. For every fixed finite set of frequencies,
(O11) replaces integration against $\mu_K$ by Haar integration
with an error tending to zero uniformly in $\phi$. The uniformly
summable tail then shows
$$
 \left\|
 \frac1{b_1}\int\cos(\theta-\psi)f'(\,\cdot-\theta)\,d\mu_K(\theta)
       -\frac12\cos(\,\cdot-\psi)
 \right\|_\infty\longrightarrow0.                         \tag{O13}
$$
Only the first harmonic survives the Haar integral, and its signed
coefficient is $a_1=b_1>0$.

The original term in (O12), divided by $M_Kb_1\varepsilon_K$,
has norm at most $C_*e_K/\varepsilon_K\to0$. The normalized
remainder is at most
$\varepsilon_K(1+r)/(2(1-r)^3)\to0$ by (O2).
Together with (O13), this proves the uniform waveform limit in (O9).
The limiting cosine has positive range and zero efficiency. Continuity
of extrema and of the efficiency ratio at a nonzero-range function
proves the second limit. $\square$

The constructive error (O8) demonstrates existence of an adverse direction.
It does not say that independent random phase errors typically have that
direction, nor that a particular device has uncontrollable phase noise.
It changes the current at order $M_Kb_1\varepsilon_K$; in the destructive
regime this can be much larger than the original cancellation-scale current.

## O4. Fixed conductance and actual microscopic channels

For fixed $G>0$, choose $M_K=K$ and $\tau_K=G/K$, with
integer $K\geq G$. These are $K$ channels of multiplicity one,
with total transmission exactly $G$, not continuously rescaled
effective channel counts. The finite-channel theorem gives
$$
 L_K=Kb_K(G/K,u)
 \sim16uK\exp\!\left(\frac{G}{2A_0}\right)
          \left(\frac{G}{4A_0K}\right)^K,\qquad A_0=1+\pi^2u^2. \tag{O14}
$$
For completeness, uniform expansion of the real kernel at $\tau=0$
gives
$$
 f_{\tau,u}(\phi)
   =\tau\tanh(1/(2u))\sin\phi+O_u(\tau^2),
\quad
 b_1(\tau,u)=\tau\tanh(1/(2u))+O_u(\tau^2).                  \tag{O15}
$$
Indeed $1-\tau\sin^2(\phi/2)$ stays uniformly near 1, and the
smooth function $\tanh(\sqrt{x}/(2u))/\sqrt{x}$ has value
$\tanh(1/(2u))$ at $x=1$. Integration against the first sine
harmonic gives (O15). Consequently
$$
 e_K\sim
 \frac{16uK}{G\tanh(1/(2u))}
  \exp\!\left(\frac{G}{2A_0}\right)
          \left(\frac{G}{4A_0K}\right)^K.                  \tag{O16}
$$
Equation (O14) is the absolute-current noise scale in Theorem O2;
(O16) is the phase-calibration scale in Theorem O3. Dimensional current
noise must be compared to $I_\Delta L_K$, where
$I_\Delta=e\Delta/(2\hbar)$; the phase scale is already dimensionless.

These theorems quantify a worst-case certification problem and the
robustness of near-cancellation arrays. A minimum attainable current
among efficient designs does not bound the maximum useful current
of efficient designs. No universal efficiency-versus-output penalty
for all physical Josephson devices follows from this minimum.

## O5. Related work and scope

The regular-polygon harmonic cancellation has a direct Josephson
antecedent in Seoane Souto, Leijnse and Schrade, PRL 129, 267702 (2022),
supplement III, Eq.15. Fourier waveform synthesis and robustness under
specified random strength perturbations are treated by Bozkurt et al.,
SciPost Physics 15, 204 (2023). The latter perturbation model differs
from the adversarial phase model in Theorem O3, and the theorem does
not refute their robustness results. The moment midpoint lower bound,
supremum-norm extrema stability, and linear-response expansion are
classical arguments. In the present model their sharp scale follows
from the all-phase finite-channel frontier and its fixed-conductance
asymptotic.

# Part H. Finite-harmonic recovery with a finite support prior

## H.1. Model and inherited physical input

Fix $u>0$, $0\lt \tau\leq 1$, and an integer $K\geq 1$. All arms have the same known equilibrium short-junction kernel $j=j_{\tau,u}$. Part T proves

$$
j(\theta)=\sum_{n\ge1}(-1)^{n+1}b_n\sin(n\theta),\qquad
b_n=16u\sum_{m\ge0}\rho_m^n>0,
$$

where $1>\rho=\rho_0>\rho_1>\ldots>0$, $\sum_m \rho_m\lt \infty$, and

$$
b_{n+q}\le \rho^q b_n\quad(n\ge1,q\ge0).
$$

Let $\mu$ be a finite nonnegative measure on the phase circle with at most $K$ distinct atoms. Positive weights need not be equal. Its total mass is $M$, and the current is

$$
J_\mu(\theta)=\int j(\theta-\phi)\,d\mu(\phi).
$$

Write $z=\exp(-i \phi)$ and $m_n(\mu)=\int z^n \,d\mu$. Thus $m_0=M$, $m_{-n}=\overline{m_n}$, and

$$
\widehat J_n=\frac{(-1)^{n+1}b_n}{2i}m_n,\qquad n\ge1. \tag{H.1}
$$

The condition is an upper bound on distinct phase atoms, not on microscopic channels unless the common transparency and equal-strength assumptions really hold. A device of $K$ identical microscopic channels is a subclass, and coincident phases reduce the number of distinct atoms. Unknown or varying transparencies are excluded from the statements below. No phase-separation or minimum atom-weight assumption is imposed.

The count cap is an externally supplied model constraint. The method below cannot certify the true count cap from the same finite data. Statements about diode efficiency require a true nonzero mass $M>0$. The zero measure is admitted only as a possible estimator output or a degenerate moment case; its efficiency ratio is not defined, and any point estimate there must be assigned by a stated convention.

## H.2. Classical moment decomposition and the missing total mass

For any complex vector $a_1,\ldots,a_K$, set $a_{-n}=\overline{a_n}$ and build the Hermitian Toeplitz matrix

$$
H(a)_{ij}=\begin{cases}a_{i-j},&i\ne j,\\0,&i=j,\end{cases}
\quad 0\le i,j\le K.
$$

Define

$$
\mathcal M(a)=-\lambda_{\min}(H(a)),\qquad
T(a)=\mathcal M(a)I+H(a). \tag{H.2}
$$

Because $\operatorname{tr}H=0$, $\mathcal M(a)\geq0$. The matrix $T(a)$ is positive semidefinite and singular. If all $a_n=0$, it is zero.

### Lemma H1 (standard positive Toeplitz decomposition, proved here for completeness)

Every nonzero singular positive semidefinite Toeplitz matrix of size $K+1$ is the moment matrix of a unique positive measure with at most $K$ phase atoms. If its rank is $r$, the measure has exactly $r$ distinct atoms.

**Proof.** Factor $T$ as a Gram matrix of vectors $v_0,\ldots,v_K$ in a complex Hilbert space of dimension $r=\operatorname{rank}T$. Toeplitz structure gives

$$
\langle v_{i+1},v_{j+1}\rangle=\langle v_i,v_j\rangle
\quad(0\le i,j\lt K).
$$

Hence the map $v_i\mapsto v_{i+1}$ extends linearly to a well-defined isometry from $\operatorname{span}(v_0,\ldots,v_{K-1})$ onto $\operatorname{span}(v_1,\ldots,v_K)$. These subspaces have the same dimension, so extend this isometry to a unitary operator $U$ on the whole $r$-dimensional Gram space. Then $v_i=U^i v_0$ for $0\leq i\leq K$. The finite-dimensional spectral theorem for $U$ gives a representation of the Toeplitz entries as moments of at most $r$ points on the unit circle, with weights equal to squared spectral-projection norms of $v_0$. Remove zero weights and combine identical eigenvalues.

For uniqueness, take a nonzero coefficient vector in $\ker T$; its polynomial $p$ has degree at most $K$. Every positive representing measure satisfies $\int |p(z)|^2 \,d\mu=0$, so its support is contained in the finite set of unit-circle zeros of $p$. There are at most $K$ such zeros. The first moments on this fixed finite set determine the weights by the invertible Vandermonde matrix. The rank of the resulting moment matrix is the number of its distinct positive-weight atoms. This also proves that no alternative measure with more atoms can represent this same singular Toeplitz matrix. QED.

This is the classical Caratheodory-Fejer-Pisarenko theorem. It is not a new general moment theorem. A directly inspected primary source is Yang, Xie and Stoica, *IEEE Transactions on Information Theory* 62(6), 3685-3701 (2016), DOI 10.1109/TIT.2016.2553041, author version arXiv:1505.02510v3, introduction and Section II.B. Their main contribution is multidimensional; the one-dimensional result used here is explicitly described there as classical.

### Theorem H2 (exact self-calibration from K complex current harmonics)

Given the first $K$ complex coefficients of a current in the stated at-most-$K$-atom class, define

$$
a_n=2i(-1)^{n+1}\widehat J_n/b_n.
$$

Then

$$
M=\mathcal M(a), \tag{H.3}
$$

and the unique measure from Lemma H1 applied to $T(a)$ is the original phase measure. In particular these data determine the full current, all its extrema, its diode efficiency, and the total transmission resource $G=\tau M$, even though the zero Fourier coefficient of the current itself is always zero.

**Proof.** The true Toeplitz moment matrix is $MI+H(a)$. It is positive semidefinite and has rank at most $K$, since it is a sum of at most $K$ positive rank-one outer products. Therefore its smallest eigenvalue is zero, which proves (H.3). Lemma H1 proves uniqueness. Formula (H.1) and the known kernel then recover every current coefficient and the whole current. QED.

More generally, for arbitrary $a$, $\mathcal M(a)$ is the minimum total mass over all positive phase measures having these $K$ nonconstant moments. Positivity requires $M I+H(a)\geq 0$, so $M\geq\mathcal M(a)$; Lemma H1 gives an attaining measure. Thus the procedure is a classical minimum-mass Toeplitz completion. The at-most-$K$ physical prior is what makes that minimum equal to the true mass. A general continuous phase distribution can carry an invisible uniform component and need not have the recovered minimum mass.

### Proposition H3 (sharp harmonic count for full waveform and mass recovery)

The consecutive harmonic prefix must have length at least $K$, and length $K$ is sufficient, for exact uniform waveform recovery in this model. Necessity persists with known total mass and $K$ equal weights. This statement does not optimize over arbitrary nonconsecutive frequency designs.

**Proof of necessity.** The regular $K$-gon phase measure of total mass $M>0$, with arbitrary rotation $\alpha$, has $m_n=0$ for $1\leq n\lt K$ and $m_K=M \exp(-iK \alpha)$. Two rotations separated by $\pi/K$ have identical first $K-1$ harmonics, but their $K$th current coefficients differ by magnitude $M b_K$. Their currents differ in uniform norm by at least $M b_K$, because every Fourier coefficient is bounded by the uniform norm. Any estimator from the first $K-1$ harmonics therefore has worst-case current error at least $M b_K/2$. With unknown mass, every positive $M$ on the same regular polygon also gives the same zero data through harmonic $K-1$, so total mass cannot be recovered or uniformly upper-bounded from those data. Sufficiency is Theorem H2. QED.

This is a waveform/mass lower bound. All regular-polygon currents are odd about a translated origin and have efficiency zero, so this witness does not prove that $K$ harmonics are necessary for the efficiency alone.

## H.3. A stable current even when individual phases are not stable

The next estimate is the development result needed beyond exact moment identifiability. It avoids all division by node separations, atom weights, or Vandermonde condition numbers. Its constant is explicit and not claimed optimal in $K$ or temperature.

For $D\geq 1$ and $0\leq r\lt 1$, define the positive polynomial/rational functions

$$
P_D(r)=\sum_{a=0}^{D-1}r^a\sum_{j=a+1}^D {D\choose j}
=\frac{2^D-(1+r)^D}{1-r},
\qquad U_D(r)=\frac{P_D(r)}{(1-r)^D}. \tag{H.4}
$$

They are nondecreasing in $r$. Put $D=2K$ and

$$
A_K=16u\sum_{m\ge0}\rho_m^{K+1}U_{2K}(\rho_m). \tag{H.5}
$$

This is a finite computable constant and satisfies

$$
A_K\le b_{K+1}U_{2K}(\rho). \tag{H.6}
$$

The series in (H.5) has a rigorous tail bound using $\rho_m\leq\tau/[4\pi^2u^2(2m+1)^2]$ and monotonicity of $U$; an implementation must include that tail rather than silently truncating the Matsubara sum.

### Lemma H4 (bilateral finite-support tail bound)

Let $\sigma$ be any real signed phase measure supported on at most $2K$ points. Write $d_n=\int z^n \,d\sigma$ for all integers $n$. Suppose

$$
|d_n|\le E\quad(-K+1\le n\le K).
$$

Then for every complex $t$ with $|t|=r\lt 1$,

$$
\left|\sum_{n\ge K+1}d_n t^n\right|
\le E r^{K+1}U_{2K}(r). \tag{H.7}
$$

**Proof.** Pad the distinct support roots by arbitrary repeated unit roots to obtain a list $z_1,\ldots,z_D$ of length $D=2K$, and set

$$
Q(t)=\prod_{l=1}^D(1-z_l t)=\sum_{j=0}^Dq_jt^j.
$$

For every integer $n$,

$$
\sum_{j=0}^Dq_jd_{n-j}=0,\qquad
|q_j|\le {D\choose j},\qquad |Q(t)|\ge(1-r)^D. \tag{H.8}
$$

Define $s_l=d_{l-K+1}$ for $l\geq 0$. The generating function $F(t)=\sum_{l\geq 0}s_l t^l$ is a rational function whose denominator is $Q$; this follows directly by summing each support root's geometric series, so no extension of a finite sequence is assumed. The recurrence gives

$$
\sum_{l\ge D}s_l t^l=t^D\frac{B(t)}{Q(t)},\qquad
B(t)=-\sum_{a=0}^{D-1}t^a\sum_{j=a+1}^Dq_j s_{D+a-j}. \tag{H.9}
$$

Every index on the right lies between $0$ and $D-1$. Thus $|B(t)|\leq E P_D(r)$. Shifting the left side of (H.9) back by $K-1$ gives $\sum_{n\geq K+1}d_n t^n=t^{K+1}B(t)/Q(t)$. Equations (H.8)-(H.9) prove (H.7). The displayed polynomial identity for $P_D$ follows by interchanging the two finite sums and summing a geometric progression. QED.

Repeated or coincident phases do not cause a problem: the annihilator may have repeated roots, and no inverse separation appears anywhere.

### Theorem H5 (uniform Lipschitz waveform estimate from K harmonics)

Let $\mu$ and $\nu$ be two positive measures with at most $K$ phase atoms each, masses $M_\mu,M_\nu$, and

$$
\max_{1\le n\le K}|\widehat J_{\mu,n}-\widehat J_{\nu,n}|\le\delta.
$$

Set

$$
E=\max\{|M_\mu-M_\nu|,2\delta/b_K\}.
$$

Then

$$
\|J_\mu-J_\nu\|_\infty\le 2K\delta+E A_K. \tag{H.10}
$$

If the masses are equal, this gives the simpler uniform Lipschitz constant

$$
C_K^{\rm eq}=2K+2A_K/b_K
\le 2K+2\rho U_{2K}(\rho). \tag{H.11}
$$

Without assuming equal or known masses, the at-most-$K$ positivity constraint gives

$$
|M_\mu-M_\nu|\le4\delta\sum_{n=1}^K b_n^{-1}, \tag{H.12}
$$

and therefore

$$
\|J_\mu-J_\nu\|_\infty\le C_K\delta,
\qquad C_K=2K+4A_K\sum_{n=1}^K b_n^{-1}. \tag{H.13}
$$

One kernel-only upper bound is

$$
C_K\le2K+4\frac{\rho(1-\rho^K)}{1-\rho}U_{2K}(\rho). \tag{H.14}
$$

**Proof.** For $\sigma=\mu-\nu$, the measured moment differences satisfy $|d_n|\leq 2\delta/b_n$ for $1\leq n\leq K$. Conjugate symmetry supplies the negative indices. Since $b_n$ decreases, the initial block in Lemma H4 is bounded by $E$. The low-frequency current difference has uniform norm at most $\sum_{n=1}^K b_n|d_n|\leq 2K\delta$.

The high-frequency part of the thermal current is

$$
-16u\,\operatorname{Im}\sum_{m\ge0}\sum_{n\ge K+1}d_n(-\rho_m e^{i\theta})^n.
$$

Absolute convergence follows from finite total variation and $\sum_m \rho_m\lt \infty$. Apply (H.7) termwise and sum to obtain (H.10). For equal masses use $E=2\delta/b_K$ and (H.6), together with $b_{K+1}/b_K\leq \rho$, giving (H.11).

For arbitrary masses, Theorem H2 gives $M=-\lambda_{\min}H$. The minimum eigenvalue is 1-Lipschitz in the operator norm (by the Rayleigh variational formula), and the maximum absolute row sum of the Hermitian difference is at most $2\sum_{n=1}^K|d_n|$. This gives (H.12). Its right side also bounds $2\delta/b_K$, so (H.10) yields (H.13). Finally $b_{K+1}/b_n\leq \rho^{K+1-n}$ and the geometric sum prove (H.14). QED.

**Limits of the estimate.** $C_K$ is finite for every fixed positive temperature and positive common transparency. It can grow rapidly with $K$ and as $\rho$ tends to one. No sharp large-$K$, low-temperature, unknown-kernel, stochastic-noise, or computational-bit-complexity claim is made. The theorem concerns waveform error, not accurate recovery of every microscopic phase.

## H.4. An explicit data-to-current estimator

Suppose arbitrary observed complex coefficients satisfy

$$
|y_n-\widehat J_{\mu,n}|\le\delta,\qquad 1\le n\le K.
$$

Define $a_n=2i(-1)^{n+1} y_n/b_n$, construct $(\widehat M,T)$ by (H.2), and use Lemma H1 to obtain the unique positive measure $\widehat\mu$ with at most $K$ atoms (zero if $T=0$). Evaluate the entire known thermal kernel against $\widehat\mu$.

Then the reconstructed current has **exactly** the observed first $K$ complex coefficients, whether or not the data were generated by a positive measure. If the true model has at most $K$ atoms,

$$
|\widehat M-M|\le4\delta\sum_{n=1}^K b_n^{-1},\qquad
\|J_{\widehat\mu}-J_\mu\|_\infty\le C_K\delta. \tag{H.15}
$$

Thus there is no unresolved-tail term at zero noise after $K$ complex harmonics are available. The synthesis uses the full kernel, not a truncated current polynomial. The estimator can leave the equal-weight subclass in noisy data; this is permitted for estimation and does not assert that the reconstructed arms are the actual fabricated microscopic channels.

The decomposition is an exact mathematical procedure involving a Hermitian eigenproblem and a finite Vandermonde representation. Finite-precision implementations need their own certified eigenvalue/root/weight error treatment; the research script provides diagnostics, not a validated numerical solver.

### Efficiency certificate

Let $f=J_\mu$, $g=J_{\widehat\mu}$, and $\epsilon=C_K \delta$. Let $S_g=\max g-\min g$ and $T_g=\max g+\min g$. If $S_g>2\epsilon$, the prior paper's general extrema perturbation lemma yields the valid interval

$$
\left[
\max\left\{0,\frac{(|T_g|-2\epsilon)_+}{S_g+2\epsilon}\right\},
\min\left\{1,\frac{|T_g|+2\epsilon}{S_g-2\epsilon}\right\}
\right]. \tag{H.16}
$$

If a true-class range floor $S_f\geq S_0>0$ has been independently proved, then for $2\epsilon\lt S_0$, the clipped ratio estimator has error at most

$$
\frac{4\epsilon}{S_0-2\epsilon}. \tag{H.17}
$$

Lemma F5's finite-support amplitude theorem can supply this floor from $M$ and $K$. Alternatively it can be supplied by measured range. These formulas use the genuine same-kernel data error in (H.15); they do not presume stable phase reconstruction. No sharp minimax efficiency lower bound is claimed here.

### Corollary H6 (sharp small-noise exponent for current recovery)

For fixed $u,\tau,K,M>0$, deterministic-box-noise minimax current error from the first $K$ complex harmonics is of order $\delta$ as $\delta$ tends to zero. This includes the fixed-total-mass class with at most $K$ atoms.

**Proof.** The upper bound is (H.15). For the lower bound consider the single-atom measures $M \delta_0$ and $M \delta_h$, which are allowed. Put $B_K=\max_{1\leq n\leq K} n b_n$. Their $n$th coefficient difference is at most $M b_n n|h|/2$. Take $h=4\delta/(M B_K)$ for sufficiently small positive $\delta$; their coefficient boxes of radius $\delta$ overlap at the midpoint. Since $j'(0)=\tau \tanh(1/(2u))>0$, continuity gives $|j(h)|\geq j'(0)|h|/2$ for sufficiently small $h$. At phase zero the two currents therefore differ by at least $M j'(0)|h|/2=2j'(0)\delta/B_K$. Any estimator has error at least half this separation on one of the two models. Hence the minimax error is at least $j'(0)\delta/B_K$. QED.

This lower bound does not depend on a node collision and does not assert optimal dependence on $K$, $u$, or $\tau$.

## H.5. Phase instability and simple no-diode subfamilies

The two-atom probability measures $(\delta_{-h}+\delta_h)/2$ and $\delta_0$ have moment differences $\cos(nh)-1=O(h^2)$ at every fixed measured index, whereas a node moves by order $h$. Their currents satisfy

$$
\frac{j(\theta+h)+j(\theta-h)}2-j(\theta)
=\frac{h^2}2j''(\theta)+O(h^4)
$$

uniformly in $\theta$ at fixed positive temperature. Thus the phase-location inverse can have a square-root singularity while the current itself remains Lipschitz in the same data. This example illustrates what (H.13) does and does not control.

For one equal-strength arm the current is a translate of an odd function and has efficiency zero. For two equal-strength arms with phases $\alpha,\beta$, write $c=(\alpha+\beta)/2$, $d=(\alpha-\beta)/2$. The current in coordinate $x=\theta-c$ is a positive constant times $j(x-d)+j(x+d)$, which is odd in $x$; its efficiency is again zero. More general phase measures invariant under reflection about some center, including their weights, likewise give currents that are odd after translation. Therefore neither a nonzero amplitude floor nor exact waveform identifiability alone implies a nontrivial diode effect.

## H.6. Attribution and relationship to the previous paper

The positive Toeplitz decomposition, minimum-eigenvalue completion, and annihilating-filter recurrence are established moment/spectral tools. The thermal-current bounds (H.10)-(H.15) use only $K$ positive harmonics, allow arbitrary collisions and arbitrarily small individual weights, and produce a full-kernel waveform and an efficiency certificate without stable microscopic phase inversion. These bounds concern recovery under an externally supplied finite-count prior.

The arbitrary positive-mixture class has a fixed finite-resolution ambiguity and an unconditioned efficiency obstruction. The finite-count recovery results do not contradict those conclusions: a supplied finite phase-count cap and a common known transmission kernel are additional information. The conclusions for the unrestricted class remain unchanged and are stated separately in Parts M and S.

# References for Parts F, O, and H

- **[SLS22]** R. Seoane Souto, M. Leijnse and C. Schrade,
  *Josephson Diode Effect in Supercurrent Interferometers*,
  Physical Review Letters **129**, 267702 (2022).
  DOI [10.1103/PhysRevLett.129.267702](https://doi.org/10.1103/PhysRevLett.129.267702).
  Publisher metadata and author version
  [arXiv:2205.04469v1](https://arxiv.org/html/2205.04469v1), including
  supplementary III, Eq.15, were inspected.
- **[DFE23]** A. M. Bozkurt, J. Brookman, V. Fatemi and A. R. Akhmerov,
  *Double-Fourier engineering of Josephson energy-phase relationships
  applied to diodes*, SciPost Physics **15**, 204 (2023).
  DOI [10.21468/SciPostPhys.15.5.204](https://doi.org/10.21468/SciPostPhys.15.5.204).
  Author version [arXiv:2307.04830v4](https://arxiv.org/html/2307.04830v4),
  particularly the synthesis method and disorder analysis, was inspected.
- **[FS24]** M. Faulhuber and S. Steinerberger, *Maximal Polarization
  for Periodic Configurations on the Real Line*, International Mathematics
  Research Notices **2024**(9), 7914–7943.
  DOI [10.1093/imrn/rnae003](https://doi.org/10.1093/imrn/rnae003).
  Author version [arXiv:2305.01532v2](https://arxiv.org/html/2305.01532v2),
  especially Sections 5.3–5.5, was inspected.
- **[CFP16]** Z. Yang, L. Xie and P. Stoica,
  *Vandermonde Decomposition of Multilevel Toeplitz Matrices With
  Application to Multidimensional Super-Resolution*, IEEE Transactions
  on Information Theory **62**(6), 3685–3701 (2016).
  DOI [10.1109/TIT.2016.2553041](https://doi.org/10.1109/TIT.2016.2553041).
  The introduction and the classical one-dimensional decomposition
  discussion in the [author version](https://arxiv.org/pdf/1505.02510)
  were inspected. The notation CFP refers to the classical
  Carathéodory–Fejér–Pisarenko result described there, not a claim that
  the 2016 authors originated that result.
- **[C20]** P. Chunaev, *Interpolation by generalized exponential sums
  with equal weights*, Journal of Approximation Theory **254**, 105397
  (2020). DOI [10.1016/j.jat.2020.105397](https://doi.org/10.1016/j.jat.2020.105397).
  Publisher abstract and relevant Newton–Girard sections of the
  [author version](https://arxiv.org/pdf/1906.01332) were inspected.
- **[H26]** P. Hosur, *Thermodynamic constraints on perfect equilibrium
  superconducting diodes*, Physical Review B **114**, L020505 (2026).
  DOI [10.1103/p9rp-wc9d](https://doi.org/10.1103/p9rp-wc9d).
  Publisher metadata and [arXiv:2512.21384v3](https://arxiv.org/html/2512.21384v3)
  were inspected for the public physical motivation and equilibrium
  scope, not used as a premise for the new proofs.

Source versions and the technical portions consulted are identified in
the references. A source attribution does not assert that an unavailable
publisher full text was consulted.


# Physical harmonic and measurement results

## Technical overview

Finite harmonic information does not by itself specify how well the
efficiency of a Josephson diode can be certified. We study equilibrium
short-junction currents with a common superconducting gap, fixed positive
temperature, a transmission cap, and a nonnegative channel-resource budget.
The standard microscopic current formula yields an explicit positive
Matsubara representation of every harmonic, a conductance-calibrated
tail bound with a sharp fixed-temperature asymptotic, and an exact one-sided
slope bound. The latter gives direct phase-sample extrema certificates
uniform in the low-temperature limit.

For the effective class allowing arbitrary positive real arm weights,
deterministic adaptive point observations reconstruct the full current
with the exact exponential rate $\exp(-\sigma n/2)$ at zero noise.
Nevertheless, without a positive lower bound on usable current range,
the worst-case absolute error of estimating the diode efficiency is exactly
$1/2$ for every finite observation count, even at zero noise. The hard
instances can have finite total resource and vanishing current amplitude;
they do not require diverging physical peaks.

With current range at least $G b_1/(4\tau_*)$, and observations of the first
$N$ real Fourier modes with coefficientwise deterministic error $\delta$,
the minimax efficiency error is, up to constants at fixed temperature and
transmission cap,
$\rho^N+e\min\{N,\log(1/e)\}$, where
$e=\delta\tau_*/G$, $\rho=e^{-\sigma}$, and
$\sigma=\operatorname{arcosh}(2(1+\pi^2u^2)/\tau_*-1)$.
The lower bounds preserve the same positive resource budget and a fixed
nonzero range. They also hold for finite positive weighted mixtures with
no fixed atom-count limit. They do not establish the same result for
integer microscopic multiplicities or an independently fixed channel count.

The mathematical tools are classical. The specific contribution is a
conditional certification and information theory for the stated physical
kernel and the nonlinear efficiency functional, with the observation model
and current scale explicit. Complete earlier harmonic-order, filtered-tail,
critical-regularity, and local-frontier proofs are retained in Part R.

# 1. Scope, central claims, and antecedents

Write $B=\max J$, $A=-\min J$, $S=A+B$, and
$\eta=|B-A|/(A+B)$ for a nonzero mean-zero current. Efficiency is invariant
under positive rescaling, whereas every absolute-error experiment is not.
This mismatch makes the current scale a mathematical assumption with
observable consequences. A total positive transmission budget alone does
not bound $S$ away from zero: phase mixtures may cancel.

There are three separate experiments in this paper. Part T uses trusted
model parameters and direct noisy phase samples. Part M studies adaptive
point queries of the complete, nonbandlimited current. Part S assumes
separately certified real Fourier coefficients with a coordinatewise
deterministic error bound. An inverse fit to transition energies or
resonator frequency shifts is not automatically any of these experiments.
Converting such raw observations to the required inputs needs its own
model and error analysis.

## 1.1 Main logical conclusions

1. **Physical prior.** The equilibrium short-junction formula and a
   transmission resource bound imply explicit coefficient and tail
   envelopes (Propositions T1--T3), replacing an independently postulated
   Sobolev tail budget. These upper bounds include actual finite
   integer-channel sums.
2. **Direct observation certificate.** The sharp one-sided bound
   $J'\le G\tanh(1/(2u))$ controls both global extrema from the preceding
   and following sampled phases (Proposition T5). It stays bounded at
   low temperature, although the absolute derivative need not.
3. **A scale-free limitation.** At fixed positive model parameters, any
   finite deterministic adaptive phase experiment has worst-case
   efficiency error $1/2$ without a current-range floor (Theorem M5).
4. **A nondegenerate information law.** With a fixed positive range and
   bounded errors in measured Fourier coefficients, Theorem S1 gives
   matching resolution and noise rates for the actual efficiency, not
   merely for waveform distance.

The proofs of the last two conclusions use positive real weights. Finite
atomic witnesses are proved explicitly, but a finite number of real-weighted
arms is not the same assumption as a fixed number of integer microscopic
transport channels. No argument below substitutes one class for the other.

## 1.2 Closest physical and mathematical antecedents

The microscopic formula is standard: Beenakker's review gives the
transmission representation of the equilibrium current and the normal
conductance [B04, Eqs. 34--36]. Seoane Souto, Leijnse, and Schrade use the
same finite-temperature current in supercurrent interferometers [S22,
Eq. 4]. Their work already treats high-harmonic designs approaching ideal
efficiency and physical junction-count constraints. Harmonic order is not
interchangeable with junction count.

Bozkurt et al. develop convolution, Fourier division, positive biasing, and
discrete Josephson-array engineering [DFE23]. These are direct antecedents
of the positive lifting used here. Generic exponential convergence,
aliasing, and periodic interpolation are also established [TW14, AT17].
Osipenko studies optimal recovery from Fourier coefficients with bounded
errors in analytic periodic function classes [O96]. Thus exponential
recovery and noise-dependent truncation are not new general methods.
Part S specializes the information problem to positive microscopic-kernel
mixtures and proves separation of the nonlinear efficiency at the same
fixed nonzero range.

Two related articles provide background. [*Josephson diode resource frontier*](https://github.com/LUOLINGc325/EDGE-Public/blob/main/papers/josephson-diode-resource-frontier/paper.md) proves the spectral-exponent amplitude law for
positive analytic convolution kernels, positive Fourier inversion, finite
array realization, and an endpoint one-sided slope/triangle-area argument.
[*Josephson inductance identifiability*](https://github.com/LUOLINGc325/EDGE-Public/blob/main/papers/josephson-inductance-identifiability/paper.md) gives noisy finite-phase mechanism
certificates and finite-data ambiguity under a different target and model.
The present work does not claim priority for those general structures.
The conductance-calibrated finite-temperature slope and its sample
certificate, and the precisely stated efficiency minimax problems, are the
distinct objects examined here. 

Recent harmonic measurements [W24, SR25] and work on series inductance
[K26] motivate careful separation of observation and device models. None
provides experimental validation of the error model assumed in Part S.

# Part T. A physical-model interface for tail and sample certificates

## T1. Model, units, and exact scope

Let the common superconducting gap be $\Delta>0$, let $u=k_BT/\Delta>0$, and write the current unit as $I_\Delta=e\Delta/(2\hbar)$. The dimensionless equilibrium short-junction CPR of one spin-degenerate transmission channel is

$$
j_{\tau,u}(\theta)=\tau\sin\theta\,\frac{\tanh(E_\tau(\theta)/(2u))}{E_\tau(\theta)},
\qquad E_\tau(\theta)=\sqrt{1-\tau\sin^2(\theta/2)},\quad 0\lt \tau\le1.
\tag{T.1}
$$

At $\tau=1,\theta=\pi$, the quotient is interpreted by its continuous value $1/(2u)$. Its zero-temperature limit is different and is treated separately below.

The physical input is Beenakker's short-junction transmission formula, Eq. (35), with the Andreev energies in Eq. (34), and the conductance relation in Eq. (36): C. W. J. Beenakker, *Three "universal" mesoscopic Josephson effects*, 1992 book chapter, archived version [cond-mat/0406127v2](https://arxiv.org/pdf/cond-mat/0406127). Formula (T.1) is not claimed as new. It assumes the equilibrium short-junction setting and a common gap; it is not an assertion about nonequilibrium occupations, self-consistent inductive phase shifts, switching-current distributions, or arbitrary interacting networks.

For a finite nonnegative measure $\nu$ on $(0,\tau_*]\times\mathbb T$, define

$$
J(\theta)=\int j_{\tau,u}(\theta-\phi)\,d\nu(\tau,\phi),
\qquad G=\int\tau\,d\nu(\tau,\phi)\lt \infty,
\quad 0\lt \tau_*\le1.
\tag{T.2}
$$

Here $J$ is dimensionless and the physical current is $I_\Delta J$. For actual independent spin-degenerate channels the normal conductance is $(2e^2/h)G$. In the broader effective-arm model, positive real arm strengths are permitted in $\nu$. Such strengths are explicitly part of the model; a continuously weighted phase measure is not automatically an exact finite integer-channel device at fixed $G$. Every upper bound below applies in particular to finite integer-channel sums. Sharp lower realizations using arbitrary positive strengths refer to the effective-arm class. They should not be promoted to fabrication claims.

All Fourier coefficients below use $\widehat J_k=(2\pi)^{-1}\int_0^{2\pi}J(\theta)e^{-ik\theta}\,d\theta$. A real sine amplitude $b$ has complex coefficients of modulus $b/2$, not $b$.

## T2. Exact positive Matsubara--Fourier representation

For integers $m\ge0$, set

$$
\omega_m=(2m+1)\pi u,\quad
a_m=1-\tau/2+\omega_m^2,\quad
d_m=\sqrt{(1+\omega_m^2)(1-\tau+\omega_m^2)},
$$
$$
\rho_m(\tau,u)=\frac{\tau}{2(a_m+d_m)}\in(0,1),\qquad
\sigma_m=-\log\rho_m
=\operatorname{arcosh}\left(\frac{2(1+\omega_m^2)}{\tau}-1\right).
\tag{T.3}
$$

The sequence $\rho_m$ is strictly decreasing in $m$. Define the positive sine amplitudes

$$
b_k(\tau,u)=16u\sum_{m=0}^{\infty}\rho_m(\tau,u)^k>0,
\qquad k\ge1.
\tag{T.4}
$$

**Proposition T1.** The Fourier expansion is absolutely and uniformly convergent and is exactly

$$
j_{\tau,u}(\theta)=\sum_{k=1}^{\infty}(-1)^{k+1}b_k(\tau,u)\sin(k\theta).
\tag{T.5}
$$

**Proof.** The standard product for $\cosh z$, [NIST DLMF 4.36.2](https://dlmf.nist.gov/4.36.E2), is
$\cosh z=\prod_{m\ge0}(1+4z^2/((2m+1)^2\pi^2))$. Log differentiation on compact sets avoiding its zeros gives

$$
\frac{\tanh(E/(2u))}{E}
=4u\sum_{m\ge0}\frac1{E^2+\omega_m^2}.
\tag{T.6}
$$

The same identity at $E=0$ follows by continuity; the right side is then $1/(2u)$. Substituting $E^2=a_m+(\tau/2)\cos\theta-\omega_m^2$ into (T.1) yields
$j=4u\tau\sin\theta\sum_m(a_m+(\tau/2)\cos\theta)^{-1}$.

For $a>b>0$, put $\rho=b/(a+\sqrt{a^2-b^2})$. Then
$a+b\cos\theta=b(1+2\rho\cos\theta+\rho^2)/(2\rho)$. The logarithmic series for $1+\rho e^{i\theta}$, or the geometric series itself, gives

$$
\frac{\sin\theta}{a+b\cos\theta}
=\frac2b\sum_{k\ge1}(-1)^{k+1}\rho^k\sin(k\theta).
\tag{T.7}
$$

Taking $b=\tau/2$ produces the factor $16u$ in (T.4). To justify summation exchange, note

$$
0\lt \rho_m\le\rho_0\lt 1,
\qquad
\rho_m\le\frac{\tau}{4\omega_m^2}.
\tag{T.8}
$$

For the latter inequality, $a_m\ge\omega_m^2$ and $d_m\ge\omega_m^2$. Thus $\sum_m\rho_m\lt \infty$, and
$\sum_{m,k\ge1}\rho_m^k\le(1-\rho_0)^{-1}\sum_m\rho_m\lt \infty$. Tonelli and the Weierstrass test justify (T.5). $\square$

### Pole interpretation

The function $\tanh(\sqrt y/(2u))/\sqrt y$ is meromorphic in $y$, with removable behavior at $y=0$ and simple poles at $y=-\omega_m^2$. Therefore the nearest nonreal $\theta$-poles of (T.1) are $\pi\pm i\sigma_0$, modulo $2\pi$, and their residues are $-8u$. Indeed, the $m$th term is $4u\tau\sin\theta/(E_\tau^2+\omega_m^2)$, and the derivative of its denominator is $-\tau\sin\theta/2$. No other Matsubara denominator vanishes at the same pole. In particular no square-root branch singularity survives at nonzero temperature.

For maximal transmission,

$$
\sigma_0(1,u)=2\operatorname{arsinh}(\pi u).
\tag{T.9}
$$

The scale in (T.9) is an exact property of the stipulated microscopic formula, not an independently new physical mechanism.

## T3. Conductance-normalized monotonicity

**Proposition T2.** For each $u>0$, $k\ge1$, the ratio $b_k(\tau,u)/\tau$ is strictly increasing in $0\lt \tau\le1$.

**Proof.** Both $a_m$ and $d_m$ strictly decrease in $\tau$. Thus $\rho_m/\tau=1/[2(a_m+d_m)]$ increases. The factor $\rho_m$ also increases because it is $\tau$ times a positive increasing factor. Therefore $\rho_m^k/\tau=(\rho_m/\tau)\rho_m^{k-1}$ increases, and summation in (T.4) proves the claim. $\square$

Consequently, (T.2) implies the exact coefficient envelope

$$
|\widehat J_k|\le\frac{G}{2\tau_*}b_{|k|}(\tau_*,u),\qquad k\ne0.
\tag{T.10}
$$

Every individual coefficient bound is attained in the effective-arm class by $\nu=(G/\tau_*)\delta_{(\tau_*,\phi)}$. It is also attained by actual identical channels whenever $G/\tau_*$ is an integer. Every current has phase mean zero.

For convenience, put $r=\rho_0(\tau_*,u)$. Equations (T.4) and (T.8) give

$$
16u\,r^k\le b_k(\tau_*,u)
\le b_1(\tau_*,u)r^{k-1}
\le\frac{16\tau_*}{3\pi}r^{k-1}.
\tag{T.11}
$$

To verify the last inequality without assuming that every Fourier coefficient decreases with temperature, only use the first harmonic: on $(0,\pi)$, $j_{\tau,u}\sin\theta$ is positive and increases as $u\downarrow0$. Proposition T2 reduces the bound to $\tau=1$. At zero temperature the pointwise almost-everywhere current on $(-\pi,\pi)$ is $2\sin(\theta/2)$, whose first sine amplitude is $16/(3\pi)$. Dominated convergence applies, for instance because $|j_{\tau,u}|\le2$. No monotonicity in $u$ for higher $b_k$ is asserted.

If only $u\ge u_{\min}>0$ is known, let $r_{\min}=\rho_0(\tau_*,u_{\min})$. Since $\rho_0$ decreases with $u$, (T.10)--(T.11) give the rigorous uniform envelope

$$
|\widehat J_k|\le\frac{8G}{3\pi}r_{\min}^{|k|-1}.
\tag{T.12}
$$

This temperature-uncertainty statement does not require unproved coefficientwise thermal monotonicity. Uncertainty in $\Delta$ must also be propagated through $u$ and $I_\Delta$ if physical units are used.

## T4. Uniform Fourier-tail certificate and its sharp asymptotic

Let $P_NJ=\sum_{0\lt |k|\le N}\widehat J_ke^{ik\theta}$, $R_N=J-P_NJ$, where $N\ge0$. Define the positive, convergent, computable series

$$
\mathcal E_N(G,\tau_*,u)
=\frac{16uG}{\tau_*}\sum_{m\ge0}
\frac{\rho_m(\tau_*,u)^{N+1}}{1-\rho_m(\tau_*,u)}.
\tag{T.13}
$$

**Proposition T3.** Every mixture (T.2) satisfies

$$
\|R_N\|_\infty\le\mathcal E_N
\le\frac{G b_1(\tau_*,u)}{\tau_*}\frac{r^N}{1-r}
\le\frac{16G}{3\pi}\frac{r^N}{1-r}.
\tag{T.14}
$$

For fixed $u>0,\tau_*>0,G>0$, the supremum of $\|R_N\|_\infty$ over the effective-arm class has the sharp first asymptotic

$$
\sup\|R_N\|_\infty
\sim\mathcal E_N
\sim\frac{16uG}{\tau_*(1-r)}r^{N+1}
\qquad(N\to\infty).
\tag{T.15}
$$

**Proof.** Sum the coefficient bound (T.10) over both signs and use Tonelli to obtain (T.13), then (T.11) for (T.14).

For the second asymptotic of (T.15), divide the $m$th term of (T.13) by $r^{N+1}$. The $m=0$ term is $(1-r)^{-1}$, whereas every fixed $m\ge1$ tends to zero. The series is dominated, for $N\ge0$, by $r^{-1}\sum_m\rho_m/(1-\rho_m)\lt \infty$, so dominated convergence applies.

To attain the first asymptotic choose the single effective arm $J=(G/\tau_*)j_{\tau_*,u}$. Evaluate its tail at $\theta_N=\pi+\pi/[2(N+1)]$. The sign relation in (T.5) yields

$$
R_N(\theta_N)
=-\frac{16uG}{\tau_*}\sum_{m\ge0}\sum_{\ell\ge0}
\rho_m^{N+1+\ell}
\cos\left(\frac{\ell\pi}{2(N+1)}\right).
$$

For $m=0$, division by $r^{N+1}$ and dominated convergence in $\ell$ give $(1-r)^{-1}$. The sum of all $m\ge1$ contributions, in absolute value, is bounded by the already negligible remainder of (T.13). Thus $|R_N(\theta_N)|/\mathcal E_N\to1$. This proves (T.15). It does not say the triangle-sum bound is exactly attained at finite $N$. $\square$

The limsup exponential rate is therefore exactly $\sigma_0$. The fixed-positive-temperature limit in (T.15) must not be interchanged with $u\downarrow0$ without analysis.

### A certified finite Matsubara cutoff

An evaluation of (T.13) need not silently truncate the infinite sum. If the terms $m=0,\ldots,M-1$ have been evaluated, $M\ge1$, write $C=\tau_*/(4\pi^2u^2)$, $p=N+1$. The remainder is at most

$$
\frac{16uG}{\tau_*}\frac{C^p}{1-\rho_M}
\left[(2M+1)^{-2p}+
\frac{(2M+1)^{1-2p}}{2(2p-1)}\right].
\tag{T.16}
$$

This follows from (T.8), $1-\rho_m\ge1-\rho_M$ for $m\ge M$, and the integral test. The same bracket, multiplied by $16u C^k$, bounds the omitted part of $b_k$. Directed-rounding arithmetic can turn (T.16) into an interval certificate; an ordinary floating-point implementation is only a diagnostic.

## T5. Filtered certificates and regularity budgets derived from the model

For an integer $q\ge2$, let $\Pi_q$ be the cyclic projection in the Part R. Its coefficient envelope directly gives

$$
\|\Pi_qJ\|_\infty
\le\frac{16uG}{\tau_*}\sum_{m\ge0}
\frac{\rho_m^q}{1-\rho_m^q}.
\tag{T.17}
$$

A useful stronger bound follows by summing each geometric sine series before taking the supremum:

$$
\boxed{\quad
\|\Pi_qJ\|_\infty
\le\mathcal C_q:=\frac{16uG}{\tau_*}\sum_{m\ge0}
\frac{\rho_m^q}{1-\rho_m^{2q}}.\quad}
\tag{T.18}
$$

**Proof.** The elementary function $\sum_{\ell\ge1}s^\ell\sin(\ell x)=s\sin x/(1-2s\cos x+s^2)$ has uniform norm $s/(1-s^2)$ for $0\lt s\lt 1$. Its derivative in $x$, or completion of a square, gives the maximum at $\cos x=2s/(1+s^2)$. Signs for odd $q$ are absorbed by a shift of $x$; they do not affect the norm. For one transmission $\tau$, apply this to each $\rho_m(\tau,u)^q$ and sum over $m$. The ratio
$\rho_m(\tau,u)^q/[\tau(1-\rho_m(\tau,u)^{2q})]$ increases with $\tau$: both $\rho_m^q/\tau$ and $(1-\rho_m^{2q})^{-1}$ do. Integrating gives (T.18). $\square$

For fixed positive $u,\tau_*$, this upper envelope is asymptotically sharp as $q\to\infty$: its leading term is $(16uG/\tau_*)r^q$, and the first retained sine harmonic of the single $\tau_*$ arm attains this up to a relative term tending to zero. The omitted harmonics of that arm and the higher Matsubara poles are exponentially smaller.

Combining (T.18) with the cyclic inequality of the Part R gives, for a nonzero mixture with $S=\max J-\min J$,

$$
\eta(J)\le1-\frac2q+\frac{2\mathcal C_q}{S}.
\tag{T.19}
$$

Equation (T.19) supplies a physical-model-derived prior, in contrast to simply assuming an unmeasured Sobolev budget. It is not a finite-data certificate until $G,\tau_*,u,S$ have their appropriate trusted or measured bounds. There is no positive lower bound on $S$ from $G>0$ alone: phase mixtures can cancel. Division by $S$ therefore requires explicit conditioning.

Every Sobolev tail budget in the Part R can likewise be obtained from (T.10): for every real $s$,

$$
\|R_N\|_{\dot H^s}^2
\le\frac{G^2}{2\tau_*^2}\sum_{k>N}k^{2s}b_k(\tau_*,u)^2
\le\frac{128G^2}{9\pi^2}\sum_{k>N}k^{2s}r^{2k-2}.
\tag{T.20}
$$

All such sums converge at positive temperature. The microscopic class therefore excludes the abstract critical-Sobolev construction with unbounded hidden peaks at fixed model resources. This is a conditional model comparison, not a contradiction of that correctly scoped theorem.

## T6. Perfect-transmission low-temperature crossover: proved statements

At $\tau=1$, (T.3) simplifies to

$$
b_k(1,u)=16u\sum_{m\ge0}
\exp\{-2k\operatorname{arsinh}((2m+1)\pi u)\}.
\tag{T.21}
$$

Put $f_k(x)=e^{-2k\operatorname{arsinh}x}$. This function is positive, decreasing, integrable, and convex on $[0,\infty)$, since
$$
f_k''(x)=f_k(x)\left(\frac{4k^2}{1+x^2}+\frac{2kx}{(1+x^2)^{3/2}}\right)>0.
$$
Its integral is
$$
\int_0^\infty f_k(x)\,dx=\frac{2k}{4k^2-1},
\tag{T.22}
$$
by $x=\sinh t$. Comparing the midpoint sum with its integral, and the same sum with the left-endpoint integral starting at $\pi u$, gives the rigorous bounds

$$
\frac8\pi\int_{\pi u}^\infty f_k(x)\,dx
\le b_k(1,u)
\le\frac{16k}{\pi(4k^2-1)}.
\tag{T.23}
$$

The lower bound can be replaced by zero if desired; in particular

$$
0\le \frac{16k}{\pi(4k^2-1)}-b_k(1,u)\le8u.
\tag{T.24}
$$

For fixed $k$, $b_k(1,u)\to16k/[\pi(4k^2-1)]$. If $k\to\infty$ and $ku\to0$, (T.24) proves $k b_k(1,u)\to4/\pi$.

**Proposition T4 (fixed thermal-resolution window).** Suppose $k\to\infty$, $u_k>0$, and $ku_k\to z\in[0,\infty)$. Then

$$
\boxed{\quad k b_k(1,u_k)\longrightarrow
\frac{8z}{\sinh(2\pi z)},\quad}
\tag{T.25}
$$
with the continuous value $4/\pi$ at $z=0$.

**Proof.** The case $z=0$ follows from (T.24). Suppose $z>0$, write $z_k=ku_k$, and first take $u_k=z/k$. The summand in
$k b_k=16z\sum_m\exp[-2k\operatorname{arsinh}((2m+1)\pi z/k)]$
converges, for each $m$, to $e^{-2(2m+1)\pi z}$. For every $a\ge0$, the function $k\mapsto k\operatorname{arsinh}(a/k)$ is increasing: its derivative is $\operatorname{arsinh}x-x/\sqrt{1+x^2}>0$, $x=a/k>0$. Hence, for all integer $k\ge2$, the summand is at most
$e^{-4\operatorname{arsinh}((2m+1)\pi z/2)}$, a summable $O((m+1)^{-4})$ sequence. Dominated convergence applies. For general $z_k\to z>0$, eventually $z_k\ge z/2$, so the same domination with $z/2$ applies and the pointwise limit is unchanged. The geometric sum is $1/[2\sinh(2\pi z)]$, proving (T.25). $\square$

There is also a direct explicit first-pole error for (T.21). Write $t_0=\operatorname{arsinh}(\pi u)$, $t_1=\operatorname{arsinh}(3\pi u)$. Since the mesh is $2\pi u$, the integral test for the terms $m\ge1$ yields

$$
0\le\frac{b_k(1,u)}{16u e^{-2kt_0}}-1
\le e^{-2k(t_1-t_0)}
\left[1+\frac{2k\sqrt{1+9\pi^2u^2}+3\pi u}
{2\pi u(4k^2-1)}\right].
\tag{T.26}
$$

To check the integral constant, substitute $x=\sinh t$ to obtain
$$
\int_{3\pi u}^\infty f_k(x)\,dx
=e^{-2kt_1}\frac{2k\cosh t_1+\sinh t_1}{4k^2-1}.
$$
Thus the first pole is asymptotically sufficient not only at fixed $u>0$, but also for $u\downarrow0$ with $ku\to\infty$. No approximation of $\operatorname{arsinh}(\pi u)$ by $\pi u$ is needed in that statement. Replacing it inside an exponentially small expression would require an additional control on $ku^3$.

## T7. Subunit transmission at zero temperature: proved coefficient limit

For fixed $0\lt \tau\lt 1$ and fixed $k$, the midpoint Riemann-sum limit in (T.4) gives

$$
b_k(\tau,0):=\lim_{u\downarrow0}b_k(\tau,u)
=\frac8\pi\int_0^\infty e^{-k\sigma(\omega;\tau)}\,d\omega,
\quad
\sigma(\omega;\tau)=\operatorname{arcosh}\left(\frac{2(1+\omega^2)}\tau-1\right).
\tag{T.27}
$$

The Riemann limit is justified by continuity and monotone integrable decay. This is also the coefficient limit obtained by dominated convergence from (T.1). Let $\sigma_g=2\operatorname{arcosh}(\tau^{-1/2})>0$. The expansion at the unique endpoint minimum is

$$
\sigma(\omega;\tau)=\sigma_g+\frac{\omega^2}{\sqrt{1-\tau}}+O(\omega^4).
\tag{T.28}
$$

Consequently,

$$
b_k(\tau,0)\sim\frac4{\sqrt\pi}(1-\tau)^{1/4}
k^{-1/2}e^{-k\sigma_g}.
\tag{T.29}
$$

For completeness, this endpoint Laplace limit follows by splitting (T.27) at a fixed small $\delta>0$. On $[0,\delta]$, (T.28) gives positive quadratic upper and lower bounds and, after $\omega=y/\sqrt k$, Gaussian domination; on $[\delta,\infty)$, monotonicity and an integrable reference power bound give an exponentially smaller contribution. The Gaussian integral is $\sqrt\pi(1-\tau)^{1/4}/2$. Multiplication by $8/\pi$ yields (T.29).

This subunit-transmission endpoint and the perfect-transmission $1/k$ law are different. No uniform joint transmission-temperature crossover is asserted.

## T8. A temperature-uniform one-sided slope law

The one-sided derivative gives a direct finite-sample interface without a Fourier cutoff.

**Proposition T5 (exact one-sided microscopic slope budget).** For every $0\lt \tau\le1,u>0$ and every real $\theta$,

$$
j'_{\tau,u}(\theta)\le\tau\tanh\!\left(\frac1{2u}\right).
\tag{T.30}
$$

Equality holds at $\theta=0$. Consequently the mixture (T.2) satisfies

$$
J'(\theta)\le L:=G\tanh\!\left(\frac1{2u}\right)\le G.
\tag{T.31}
$$

The coefficient in (T.31) is exact for this class: a same-phase mixture has equality at that phase. This is a one-sided slope bound, not an absolute derivative bound. Near a transparent channel's $\pi$ phase the negative derivative can grow without bound as $u\downarrow0$.

**Proof.** Write $j_{\tau,u}=j_{\tau,0}\,h$, where $j_{\tau,0}=\tau\sin\theta/E_\tau$ and $h=\tanh(E_\tau/(2u))$. First consider $E_\tau>0$. With $x=\sin^2(\theta/2)$,

$$
\frac{j'_{\tau,0}}\tau
=F_\tau(x):=\frac{1-2x+\tau x^2}{(1-\tau x)^{3/2}}.
$$

Its derivative has the sign of
$$
-2+\frac32\tau+\tau x-\frac12\tau^2x^2.
$$
This polynomial increases in $x\in[0,1]$ because its derivative is $\tau(1-\tau x)\ge0$. Its maximum at $x=1$ equals $-\tfrac12(\tau-1)(\tau-4)\le0$. Thus $F_\tau(x)\le F_\tau(0)=1$, and $j'_{\tau,0}\le\tau$.

Direct differentiation gives
$$
j'_{\tau,u}=j'_{\tau,0}\tanh(E_\tau/(2u))
-\frac{\tau^2\sin^2\theta}{8u E_\tau^2}
\operatorname{sech}^2(E_\tau/(2u)).
\tag{T.32}
$$
The second term is nonpositive. If $j'_{\tau,0}\lt 0$, the first term is also negative. If it is nonnegative, use $j'_{\tau,0}\le\tau$, $E_\tau\le1$, and monotonicity of $\tanh$. This proves (T.30) away from the removable point. At $\tau=1,\theta=\pi$, the original finite-temperature formula is smooth, with derivative $-1/(2u)$, so the inequality extends there. At zero phase (T.32) has $E_\tau=1$, $\sin\theta=0$, and $j'_{\tau,0}=\tau$, giving equality. Integration proves (T.31). Differentiation under the measure is justified for each fixed positive $u$ by a uniform $O_u(\tau)$ bound on the derivative, obtainable directly from (T.6); finite $G$ suffices. $\square$

### Finite observations without a cutoff assumption

Let $0\le t_1\lt \cdots\lt t_m\lt 2\pi$ be sample phases, with largest circular gap $h$, and suppose $|y_i-J(t_i)|\le\delta$. Set $y_+=\max_i y_i$, $y_-=\min_i y_i$. The one-sided integrated slope condition gives

$$
\max\{0,y_+-\delta\}\le B:=\max J\le y_++\delta+Lh,
$$
$$
\max\{0,-y_--\delta\}\le A:=-\min J\le -y_-+\delta+Lh.
\tag{T.33}
$$

Indeed, on an interval from one sample to its next sample, the value is bounded above by the preceding sample plus $Lh$, and below by the following sample minus $Lh$. The direction of these two comparisons is essential; no bound on the magnitude of a negative slope is assumed. For the nonzero mean-zero class, $A,B>0$. Taking a nonzero lower bound on $A+B$, the rectangle in (T.33) gives a rigorous interval for the efficiency. At fixed $G$, the discretization error in (T.33) is uniform down to zero temperature. Exact data and sample access are model assumptions, not existing experimental evidence.

### A finite-current exclusion of ideal efficiency

**Proposition T6.** Every nonzero continuous mean-zero periodic function whose periodic lift satisfies $J(t)-J(s)\le L(t-s)$ for all real $s\lt t$, where $L>0$, satisfies

$$
S:=A+B\le2\pi L\,[1-\eta(J)],\qquad
\eta(J)=\frac{|B-A|}{A+B}.
\tag{T.34}
$$

This implies for the model (T.2)
$$
\eta(J)\le1-\frac{S}{2\pi G\tanh(1/(2u))}.
\tag{T.35}
$$

**Proof.** First suppose $B\ge A$, and choose a maximizing phase as zero. Going backward through one period, the one-sided slope condition gives
$J(-s)\ge\max\{-A,B-Ls\}$, $0\le s\le2\pi$. Also $S\le2\pi L$: go from a minimum to the subsequent maximum in at most one period. The mean-zero condition now implies

$$
0=\int_0^{2\pi}J(-s)\,ds
\ge-2\pi A+\frac{S^2}{2L},
\quad\text{hence }S^2\le4\pi LA.
$$
Since $A=S(1-\eta)/2$, (T.34) follows. If $A>B$, apply the same argument to $K(\theta)=-J(-\theta)$. This transform swaps the extrema and retains the same one-sided upper derivative because $K'(\theta)=J'(-\theta)$. Moreover, for the physical mixture class it corresponds exactly to replacing each phase offset $\phi$ by $-\phi$, so it preserves nonnegative weights and $G$. Simply negating $J$, without reflecting the phase, would not preserve the same upper derivative bound and must not be used for this step. $\square$

The constant $2\pi$ is sharp in the **general one-sided Lipschitz class**, not asserted sharp in the physical kernel-mixture subclass. To see the general sharpness at prescribed $0\le\eta\lt 1$, choose an up-ramp with slope $L$, a down-ramp with slope $-K$, and a constant trough segment. Set
$$
S_K=\frac{2\pi L(1-\eta)}{1+L/K},\quad
A_K=S_K(1-\eta)/2,\quad B_K=S_K(1+\eta)/2.
$$
Use ramp lengths $S_K/L$ and $S_K/K$, and trough length $2\pi\eta$. These lengths add to $2\pi$, and direct triangular-area integration gives zero mean. The resulting continuous piecewise linear function satisfies the slope condition and has the required efficiency. As $K\to\infty$, its range tends to the right side of (T.34). The limiting downward jump is not a finite-temperature physical-arm construction.


# Part M. Finite point observations and the role of current scale

## M1. Model and supplied harmonic identity

Fix a dimensionless temperature $u>0$, a transmission cap $0\lt \tau _*\le 1$,
and a positive resource bound $G$. The dimensionless single-element CPR is

$$
j_{\tau,u}(\theta)=
\frac{\tau\sin\theta}{\sqrt{1-\tau\sin^2(\theta/2)}}
\tanh\!\left(\frac{\sqrt{1-\tau\sin^2(\theta/2)}}{2u}\right).
$$

The apparent zero-over-zero value at $\tau =1$, $\theta =\pi$ is defined by
continuity. To restore physical units, multiply current and observation-error quantities by $I_\Delta=e\Delta/(2\hbar)$. The transmission resource $G$ remains dimensionless; $I_\Delta G$ is the corresponding current-unit budget expression.

Let $\mathcal C(G,u,\tau_*)$ consist of

$$
 f(\theta)=\int j_{\tau,u}(\theta-\phi)\,\nu(d\tau\,d\phi),
 \qquad \nu\ge0,
 \quad 0\lt \tau\le\tau_*,
 \quad \int\tau\,d\nu\le G.
$$

The measure is finite, and arbitrary nonnegative real weights and arbitrary
fixed phase offsets are explicitly part of this idealized mathematical
class. No inference to a fixed number of integer microscopic transport
channels is made. The class includes all finite positive weighted mixtures;
the results below also distinguish what survives in that finite subclass.
Every current is real, continuous, and has phase mean zero. The zero current
is allowed for current reconstruction but excluded when defining diode
efficiency.

Part T derives the absolutely convergent
sine expansion

$$
j_{\tau,u}(\theta)=\sum_{k\ge1}(-1)^{k+1}b_k(\tau,u)\sin(k\theta),
\qquad
b_k(\tau,u)=16u\sum_{\ell\ge0}\rho_\ell(\tau,u)^k>0,
\tag{M.1}
$$

where

$$
\omega_\ell=(2\ell+1)\pi u,
\qquad
\rho_\ell=\frac{\tau}
 {2\left(1-\tau/2+\omega_\ell^2+
 \sqrt{(1+\omega_\ell^2)(1-\tau+\omega_\ell^2)}\right)}.
$$

Write throughout

$$
b_k=b_k(\tau_*,u),\quad M=G/\tau_*,\quad
\rho=\rho_0(\tau_*,u)\in(0,1),\quad
\sigma=-\log\rho
=\operatorname{arcosh}\!\left(\frac{2(1+\pi^2u^2)}{\tau_*}-1\right).
\tag{M.2}
$$

Two consequences of (M.1) used below are

$$
16u\rho^k\le b_k\le b_1\rho^{k-1}\qquad(k\ge1).
\tag{M.3}
$$

The upper bound follows termwise from $\rho _l\le \rho _0$; the lower bound keeps
the first summand. Part T also proves that $b_k(\tau ,u)/\tau$
is nondecreasing in $\tau$. Consequently every $f$ in the full class obeys

$$
2|\widehat f_k|\le M b_k\qquad(k\ge1),
\quad
\widehat f_k=\frac1{2\pi}\int_0^{2\pi}f(\theta)e^{-ik\theta}\,d\theta.
\tag{M.4}
$$

The lower constructions use only the fixed-transmission subclass $\tau =\tau _*$.
Thus the upper and lower information bounds are under the same resource
convention. When $\tau _*=1$, $\sigma=2\operatorname{arsinh}(\pi u)$.

## M2. A precise positive-mixture lifting lemma

For a real mean-zero trigonometric polynomial

$$
P(\theta)=\sum_{k=1}^m(A_k\cos k\theta+B_k\sin k\theta),
\qquad R_k=\sqrt{A_k^2+B_k^2},
$$

define the sufficient positive-mixture resource cost

$$
\Gamma(P)=2\sum_{k=1}^m\frac{R_k}{b_k}.
\tag{M.5}
$$

**Lemma M1.** If $\Gamma (P)\le M$, then $P$ belongs to the fixed-transmission
subclass with a nonnegative phase density of total mass exactly $M$.
In particular every such nonzero polynomial has a positive scalar multiple
in $\mathcal C(G,u,\tau_*)$.

**Proof.** Put $j=j_{\tau _*,u}$. Since all its nonconstant Fourier coefficients
are nonzero, define a real trigonometric density $h$ by

$$
\widehat h_0=1,\qquad
\widehat h_k=\frac{\widehat P_k}{M\widehat j_k}\quad
(0\lt |k|\le m),\qquad \widehat h_k=0\quad(|k|>m).
$$

Conjugate symmetry holds because both $P$ and $j$ are real. With normalized
phase measure $d\phi/(2\pi)$,

$$
|h(\phi)-1|
\le2\sum_{k=1}^m|\widehat h_k|
=\frac2M\sum_{k=1}^m\frac{R_k}{b_k}
=\Gamma(P)/M\le1.
$$

Thus $h\ge 0$, its mean is one, and the measure $M h(\phi)\,d\phi/(2\pi)$ has
mass $M$. Convolution multiplies Fourier coefficients, giving exactly $P$.
Its transmission resource is $\tau _* M=G$. The scaling assertion follows
because the finite sum (M.5) is finite and positively homogeneous. $\square$

The sufficient cost (M.5) is not claimed to be the exact minimal physical
resource cost. The density construction uses a uniform component whose
convolution is zero; this is a standard positive-lifting device, not a new
general theorem about realization.

## M3. Optimal exponential current-reconstruction law

Consider a deterministic observation algorithm making at most $n$ point
queries. Its $i$th phase can be any function of its previous numerical
observations. It observes

$$
y_i=f(\theta_i)+e_i,\qquad |e_i|\le\delta.
$$

After the observations it returns an arbitrary continuous function. Define
the minimax uniform error $E_n(\delta )$ as the infimum over all these
algorithms of the supremum of $\|f-f_{\rm est}\|_\infty$ over the current class and
all admissible deterministic errors. The algorithms have no computational
restriction. Randomized average-risk protocols are not covered by the
following adversary argument.

For $n\ge 1$, let

$$
m=\lfloor n/2\rfloor+1,
\qquad q=2r+1\le n
$$

where $q$ is the largest odd integer no greater than $n$. Thus
$r=\lfloor(n-1)/2\rfloor$.

**Theorem M2.** For all $n\ge 1$ and $\delta \ge 0$,

$$
\boxed{
E_n(\delta)\ge
\max\left\{
\frac{M}{2\sqrt{2\sum_{k=1}^m b_k^{-2}}},
\min\{\delta,Mb_1/2\}\right\}.
}
\tag{M.6}
$$

In particular,

$$
E_n(\delta)\ge
4\sqrt2\,uM\sqrt{1-\rho^2}\,\rho^m.
\tag{M.7}
$$

Conversely, equidistant nonadaptive observations and ordinary trigonometric
interpolation give

$$
\boxed{
E_n(\delta)\le
2M\sum_{k>r}b_k+\Lambda_q\delta
\le\frac{2Mb_1\rho^r}{1-\rho}+(3+\log q)\delta,
}
\tag{M.8}
$$

where $\Lambda _1=1$; the second inequality also holds for $q=1$.
Therefore, for fixed $G,u,\tau _*$,

$$
E_n(0)=\Theta(\rho^{n/2})
=\Theta(e^{-\sigma n/2}).
\tag{M.9}
$$

The two-sided constants may depend on the fixed physical parameters, and
the displayed bounds specify such dependence. No uniform low-temperature
constant is asserted by (M.9).

### Proof of the adaptive lower bound

Run the algorithm on the hypothetical all-zero transcript. This determines
at most $n$ phases $\theta _1,\ldots,\theta _n$. The real vector space of mean-zero
trigonometric polynomials of degree at most $m$ has dimension $2m>n$.
Evaluation at the selected phases gives at most $n$ homogeneous linear
constraints, so there is a nonzero polynomial $P$ that vanishes at every
selected phase. Rescale it so that $\|P\|_\infty=1$.

Parseval, with normalized phase measure, gives

$$
\frac12\sum_{k=1}^mR_k^2=\|P\|_2^2\le1.
$$

Cauchy--Schwarz therefore yields

$$
\sum_{k=1}^m\frac{R_k}{b_k}
\le\sqrt{2\sum_{k=1}^m b_k^{-2}}.
$$

Set

$$
\lambda=\frac{M}{2\sqrt{2\sum_{k=1}^m b_k^{-2}}}.
$$

Lemma M1 places both $\lambda  P$ and $-\lambda  P$ in the current class.
They return zero at every phase on the zero-transcript path, so by induction
they cause precisely that same path and output. Their uniform distance is
$2\lambda$, and the triangle inequality forces error at least $\lambda$ on
one of them. This proves the first part of (M.6).

By (M.3),

$$
\sum_{k=1}^m b_k^{-2}
\le\frac1{(16u)^2}\sum_{k=1}^m\rho^{-2k}
\le\frac{\rho^{-2m}}{(16u)^2(1-\rho^2)}.
$$

Substitution proves (M.7). In particular no hidden factor growing with $n$
is needed in this lower bound.

### Proof of the noise lower bound

Take the two currents $f_\pm (\theta )=\pm a \sin  \theta$, where
$a=\min (\delta ,Mb_1/2)$. Lemma M1 applies since $\Gamma (f_\pm )=2a/b_1\le M$.
At any queried phase, adversarial errors $e_i=-f_\pm (\theta _i)$ are allowed
and produce the same zero observations. The two functions are distance
$2a$ apart, forcing minimax error at least $a$. This proves the other
part of (M.6). It does not assume independent or stochastic measurement noise.

### Proof of the interpolation upper bound

Use the grid $\theta _j=2\pi  j/q$, $j=0,\ldots,q-1$, and interpolate into the
space spanned by frequencies $-r,\ldots,r$. Absolute summability from (M.4)
justifies the discrete Fourier aliasing identity

$$
\widetilde f_\ell
=\sum_{p\in\mathbb Z}\widehat f_{\ell+pq},\qquad |\ell|\le r.
$$

Every high-frequency exponential $e^{ik\theta}$ is interpolated by
$e^{i a_q(k)\theta }$, where $a_q(k)$ is the unique congruent integer in
$[-r,r]$. Hence

$$
\|T_q f-f\|_\infty
\le2\sum_{|k|>r}|\widehat f_k|
\le2M\sum_{k>r}b_k.
$$

This estimate is for interpolation of the complete nonbandlimited signal;
it does not pretend that the high-frequency coefficients are absent.

The cardinal functions are $D_r(\theta -\theta _j)/q$, with

$$
D_r(x)=\frac{\sin(qx/2)}{\sin(x/2)}.
$$

Their absolute sum is the Lebesgue function. The nearest grid point
contributes at most one. For each $k=1,\ldots,r$, at most two other points
can have circular distance in the corresponding ordered distance pair,
and each such pair is bounded below by $(2k-1)\pi /q$. Since
$\sin (d/2)\ge d/\pi$ for $0\le d\le \pi$,

$$
\Lambda_q\le1+2\sum_{k=1}^r\frac1{2k-1}
\le3+\log q.
$$

Thus bounded sample errors contribute at most $\Lambda _q \delta$ in uniform
norm. Summing the geometric upper bound (M.3) proves (M.8). Since $m$ and
$r$ differ from $n/2$ by bounded amounts, (M.6)--(M.8) prove (M.9). $\square$

**Corollary M3 (joint exponential resolution and noise law).** Suppose
$\delta _n$ tends to zero and

$$
\lim_{n\to\infty}\frac{-\log\delta_n}{n}=a\in[0,\infty],
$$

where $\delta _n=0$ is interpreted as infinite logarithmic precision. Then

$$
\lim_{n\to\infty}\frac{-\log E_n(\delta_n)}n
=\min\{\sigma/2,a\}.
\tag{M.10}
$$

**Proof.** Apply the maximum lower bound (M.6) and the sum upper bound (M.8).
The factors $3+\log  q$ have vanishing logarithm divided by $n$, and positive
fixed physical prefactors do not affect the exponent. $\square$

This corollary is an exponential-scale statement. It does not claim an
exact minimax prefactor or that the logarithmic noise amplification in (M.8)
is optimal at all finite $n,\delta$.

## M4. The current lower bound already has finite-mixture witnesses

**Lemma M4.** The lower bound (M.6) remains valid if the class is restricted
to finite positive weighted mixtures. For each $n$, each member of a
hard pair can be chosen with at most $n+2$ phase atoms at $\tau =\tau _*$.

**Proof.** Start with one of the positive phase measures realizing a
lower-bound function. Choose a witness phase $\theta _*$ where the two
polynomial currents differ by their full uniform distance. Apply
Carathéodory's theorem in $\mathbb R^{n+1}$ to the continuous map

$$
\phi\longmapsto
\bigl(j(\theta_1-\phi),\ldots,j(\theta_n-\phi),
j(\theta_*-\phi)\bigr).
$$

Its measure average is a convex combination of at most $n+2$ points of
this compact curve. Multiply the weights by $M$. The resulting positive
atomic measure has the same total mass, exactly the same queried values,
and exactly the same value at the witness phase. Perform this separately
for the two currents. The common transcript and the witness separation
are unchanged, so the same minimax lower bound follows. The noise lower
bound is treated identically: the replicated queried values remain inside
the allowed noise interval around zero. $\square$

The resulting finite-mixture CPRs need not equal the original polynomial
at every phase; the proof only needs exact equality of the observations
and one separating evaluation. Claiming exact global polynomial realization
by these atoms would be incorrect. The bound permits the number of weighted
elements to grow with the observation count. It does not describe an
inverse problem with a separately fixed finite number of unknown elements,
nor does it turn arbitrary positive weights into integer channel counts.

## M5. No uniform diode-efficiency estimation without a current scale

For a nonzero mean-zero current let

$$
B(f)=\max f>0,\qquad A(f)=-\min f>0,\qquad
\eta(f)=\frac{|B(f)-A(f)|}{B(f)+A(f)}\in[0,1).
$$

Let $R_n^\eta(\delta)$ be the analogous minimax absolute error for estimating
$\eta$, over the nonzero currents in the class, from at most $n$
deterministic adaptive point observations.

**Theorem M5 (scale-free obstruction).** For every finite $n$ and every
$\delta \ge 0$,

$$
\boxed{R_n^\eta(\delta)=\tfrac12.}
\tag{M.11}
$$

This holds even at zero observation noise, fixed positive temperature,
fixed transmission cap, and finite total resource. It also holds in the
subclass of finite positive weighted mixtures, without a uniform bound
on their number of phase atoms.

### Proof for the measure class

Follow the hypothetical zero transcript of a proposed algorithm and denote
its chosen phases by $\theta _1,\ldots,\theta _n$. Repeated phases cause no
difficulty. The odd trigonometric polynomial

$$
P_0(\theta)=\sin\theta\prod_{j=1}^n
\bigl(\cos\theta-\cos\theta_j\bigr)
$$

is nonzero, has phase mean zero, and vanishes at all those phases. Oddness
implies equal positive and negative peak amplitudes, so $\eta (P_0)=0$.
Lemma M1 puts a positive multiple in the current class.

For an arbitrarily high-efficiency indistinguishable current, set

$$
Q(\theta)=\prod_{j=1}^n\bigl(1-\cos(\theta-\theta_j)\bigr)\ge0,
\quad q_0=\langle Q\rangle>0.
$$

For $n=0$ use $Q=1$. Choose $\theta _*$ outside the finite node set, so
$Q(\theta _*)>0$. Let $F_L$ be the standard nonnegative mean-one Fejér kernel
of degree $L$, and put

$$
c_L=\frac{\langle Q(\cdot)F_L(\cdot-\theta_*)\rangle}{q_0},
\qquad
P_L(\theta)=Q(\theta)\bigl(F_L(\theta-\theta_*)-c_L\bigr).
\tag{M.12}
$$

Every $P_L$ is a real mean-zero trigonometric polynomial and vanishes at
all queried phases. Since $F_L$ is nonnegative with mean one,

$$
0\lt c_L\le C_Q:=\|Q\|_\infty/q_0.
$$

Its negative peak is bounded by

$$
A(P_L)\le C_Q\|Q\|_\infty,
$$

whereas

$$
B(P_L)\ge P_L(\theta_*)
\ge Q(\theta_*)\bigl(L+1-C_Q\bigr)\longrightarrow\infty.
$$

Thus $\eta (P_L)\to 1$. For each finite $L$, choose a positive scaling factor
small enough to meet Lemma M1's resource constraint. Efficiency is unchanged
by positive scaling. The factor can also be chosen so that the scaled
uniform current tends to zero; hence this construction does not require
the physical current peak to diverge. It uses vanishing usable signal
instead. The original unscaled polynomial is only an intermediate
construction.

All these currents return exactly the same zero observations, even for
the adaptive algorithm. If its answer on that transcript is $a$, its
worst error is at least

$$
\max\{|a|,\lim_{L\to\infty}|a-\eta(P_L)|\}
=\max\{|a|,|a-1|\}\ge\tfrac12.
$$

Conversely, the constant estimate $1/2$ has absolute error at most $1/2$
for every $\eta$ in $[0,1)$. This proves (M.11) for the measure class and
for $\delta =0$; noisier observation classes cannot reduce the lower bound.

### Finite weighted mixtures

For the $\eta =0$ object, the positive density obtained from the odd polynomial
can be chosen even: the sine coefficients of $P_0$ and $j$ give real
Fourier ratios, hence an even deconvolution density. Write that even phase
measure as a measure of symmetric pairs $\pm \phi$. Its current is odd.
Carathéodory applied to the queried values and a nonzero witness value
gives a finite convex combination of at most $n+2$ symmetric phase pairs.
The resulting current is still odd, is nonzero, and is zero at all queried
phases. It therefore has efficiency exactly zero and uses at most
$2(n+2)$ atoms.

For the high-efficiency object, fix a scaled polynomial $f_L$ from (M.12).
Add an arbitrarily fine finite phase grid to the queried phases. Apply
Carathéodory to all those evaluation functionals. The resulting finite
positive atomic measure preserves every queried value exactly and agrees
with $f_L$ on the added grid. All currents from measures of mass $M$ have
Lipschitz constant at most $M\|j'\|_\infty$. If the added grid has covering
radius $h$, the atomic current and $f_L$ therefore differ in uniform norm
by at most $2M\|j'\|_\infty h$. Choose $h$ as small as needed relative to
the positive amplitude of $f_L$. Continuity of maxima and minima then
makes its efficiency arbitrarily close to that of $f_L$ while the
observations remain exactly zero. This supplies finite weighted currents
of efficiency tending to one. The number of atoms is finite for every
object but is not uniformly bounded. $\square$

**Consequences and limits.** On the zero transcript, any uniformly valid
closed confidence interval for efficiency must contain all of $[0,1]$.
This is a worst-case statement without a lower bound on useful current.
It does not prevent certification from informative nonzero measurements.
It also does not assert that fixed-amplitude, fixed-element-count devices
have this obstruction.

**Corollary M5a (finite Fourier information).** The same $1/2$ minimax
efficiency obstruction holds if the information is any prescribed finite
set of exact Fourier coefficients and no current-amplitude floor is imposed.
Indeed, choose an integer $q$ larger than every measured frequency modulus.
The polynomials $\sin (q \theta )$ and $F_L(q \theta )-1$ have identical zero
coefficients at all the measured nonzero frequencies and zero mean. Their
efficiencies are respectively zero and $(L-1)/(L+1)$. Lemma M1 places
positive scalar multiples in the same resource-bounded measure class.
This simple corollary is about prescribed finite Fourier information;
it does not assert a theorem for an unrestricted data-dependent sequence
of arbitrary linear functionals. Finite-atomic versions follow by matching
the finitely many Fourier functionals, the pointwise approximation grid,
and, for the zero-efficiency member, an even source measure as in the
preceding proof. Thus the amplitude hypothesis in a noisy-Fourier
efficiency theorem has a genuine information role.

## M6. A nonzero measured scale restores computable certificates

The preceding impossibility is specific to the scale-invariant ratio.
Let $p$ be any continuous reconstruction with a proved uniform error
$\|f-p\|_\infty\le\varepsilon$. Put

$$
S_p=\max p-\min p,\qquad T_p=\max p+\min p.
$$

If $S_p>2\varepsilon$, then the efficiency of the nonzero mean-zero true current
belongs to the rigorously valid interval

$$
\boxed{
\left[
\max\!\left\{0,\frac{(|T_p|-2\varepsilon)_+}{S_p+2\varepsilon}\right\},
\min\!\left\{1,\frac{|T_p|+2\varepsilon}{S_p-2\varepsilon}\right\}
\right].
}
\tag{M.13}
$$

The outer maximum with zero in the lower endpoint is redundant after
the positive part, but emphasizes the efficiency range. The condition and
formula do not require $p$ itself to have zero mean; this matters because
ordinary interpolation has a small aliased constant coefficient.

**Proof.** Maxima and minima are each 1-Lipschitz in the uniform norm, so
$|S_f-S_p|\le 2\varepsilon$ and $|T_f-T_p|\le 2\varepsilon$. Apply these inequalities to
$\eta (f)=|T_f|/S_f$ and use $0\le \eta (f)\lt 1$. $\square$

An amplitude lower bound can be obtained from the data themselves. If
$S_y=\max_i y_i-\min_i y_i$, then

$$
S_f\ge (S_y-2\delta)_+.
\tag{M.14}
$$

Thus an independently assumed amplitude floor is sufficient but not always
necessary: informative observations can supply one. Combining (M.8) with
(M.13) gives a finite-observation certificate whose tail uncertainty comes
from $u,\tau _*,G$, not from an unverified spectral truncation. Any numerical
implementation of the extrema of $p$ must itself use certified root or
interval calculations before treating (M.13) as a rigorous machine output.

For an a priori class with $S_f\ge S_0>0$, current reconstruction error
$\varepsilon$ implies, after clipping the ratio estimator to $[0,1]$,

$$
|\widehat\eta-\eta(f)|\le\frac{4\varepsilon}{S_0-2\varepsilon}
\qquad(2\varepsilon\lt S_0).
\tag{M.15}
$$

Indeed, with $S_p>0$, using $|T_f|\le S_f$ yields
$\bigl||T_p|/S_p-|T_f|/S_f\bigr|\le4\varepsilon/S_p$, and $S_p\ge S_0-2\varepsilon$.
Clipping cannot worsen absolute error to a value in $[0,1]$.

Equation (M.15) is an achievable efficiency upper bound. **The adaptive
current-reconstruction lower bound in Theorem M2 does not prove a matching
adaptive efficiency lower bound with a fixed amplitude floor.** An
algorithm can choose to observe extrema of a baseline, annihilating the
first variation of this nonlinear objective. Spectral-observation and
fixed-grid lower bounds are different statements. Part S treats the former,
while Section M7 gives a fixed-grid efficiency witness.

## M7. A fixed-grid efficiency witness with exact extrema

Part S proves a separate noisy-Fourier observation theorem.
For reference, the following simple point-grid result does not claim
adaptive optimality.

Let $q=2r+1\ge 3$ equidistant samples be taken. Put $a=M b_1/8$ and

$$
h(\theta)=\varepsilon\bigl(\cos(r\theta)-\cos((r+1)\theta)\bigr),
\quad f_0=a\cos\theta,\quad f_1=f_0+h.
$$

At every grid point, $\cos (r\theta)=\cos ((r+1)\theta )$, so both sampled
transcripts are identical. If $r=1$, merge like frequencies in the
coefficient-cost calculation; the inequalities below remain sufficient.
Choose

$$
0\lt \varepsilon\le
\min\left\{\frac{M}{8(b_r^{-1}+b_{r+1}^{-1})},
\frac{a}{2(r^2+(r+1)^2)}\right\}.
\tag{M.16}
$$

Then the sufficient positive-mixture resource cost of $f_1$ is at most
$M/2$, and that of $f_0$ is at most $M/4$. Both are in the physical-kernel
mixture class. The strict derivative comparison

$$
|h'(\theta)|\le
\varepsilon(r^2+(r+1)^2)|\sin\theta|
\le(a/2)|\sin\theta|
$$

uses $|\sin (k \theta )|\le k|\sin  \theta |$ and proves that their only extreme
values are at zero and pi. They satisfy

$$
\eta(f_0)=0,
\quad
\eta(f_1)=\frac{\varepsilon}
 {a-(-1)^r\varepsilon}.
\tag{M.17}
$$

For the asymptotic separation, choose $\varepsilon$ equal to the minimum in (M.16). For sufficiently large $r$, the first term in (M.16) is the smaller one,
because $b_{r+1}$ decays geometrically. Its value is comparable to
$M \rho ^{r+1}$ by (M.3), with fixed parameter constants. Consequently the
efficiency separation is $\Theta(\rho^{q/2})$, while the peak-to-peak
amplitudes remain comparable to the positive constant $2a$. This gives
a matching exponential efficiency obstruction for this fixed grid only.
It is not a proof that no arbitrary adaptive phase design can improve the
efficiency exponent.


# Part S. Fixed-scale efficiency from noisy Fourier data

## S1. Experiment and parameter class

Fix $u>0$, $0\lt \tau_*\le1$, $G>0$. Use the current class $\mathcal C(G,u,\tau_*)$ defined in Parts T and M. Put $M=G/\tau_*$, $b_k=b_k(\tau_*,u)>0$, $\rho=e^{-\sigma}=\rho_0(\tau_*,u)\in(0,1)$. We use real Fourier coefficients

$$
f(\theta)=\sum_{k\ge1}(A_k\cos k\theta+B_k\sin k\theta),
\qquad R_k=(A_k^2+B_k^2)^{1/2}=2|\widehat f_k|.
$$

The experiment reports $Y_k^c=A_k+e_k^c$ and $Y_k^s=B_k+e_k^s$ for $1\le k\le N$, with each error bounded in absolute value by $\delta$. The error model is deterministic coefficientwise absolute error. It is not an assertion that a finite number of direct phase samples provides these coefficients without aliasing or calibration error. Exact direct-demodulation or an independently certified Fourier-data procedure is an explicit observation assumption.

Set

$$a=Mb_1/8,\qquad S_*=2a=Mb_1/4.$$

Restrict to $\mathcal C_* =\{f\in\mathcal C:\max f-\min f\ge S_*\}$. This class is nonempty because $f_0=a\cos\theta$ has positive-lifting cost $2a/b_1=M/4$. Define the minimax absolute efficiency error $\mathcal R_N(\delta)$ as the infimum over all deterministic functions of the reported $2N$ real numbers of the worst error in

$$\eta(f)=\frac{|\max f+\min f|}{\max f-\min f}.$$

There is no computational restriction. Define $e=\delta/M$ and interpret $e\min\{N,\log(1/e)\}=0$ at $e=0$.

## S2. Joint resolution-noise law

**Theorem S1.** There are positive constants $c,C,e_0$, depending only on the fixed $u,\tau_*$, such that for every integer $N\ge2$ and $0\le e\le e_0$,

$$
c\left[\rho^N+e\min\{N,\log(1/e)\}\right]
\le \mathcal R_N(Me)
\le C\left[\rho^N+e\min\{N,\log(1/e)\}\right].
\tag{S1}
$$

The constants are independent of $N,G,e$. The bounds are minimax over a positive-weight effective-arm class at a fixed positive signal-to-resource scale. The same rate holds when this class is restricted to finite positive weighted mixtures with no separately fixed atom count. No uniform limit as $u\downarrow0$ is asserted. No matching adaptive point-sampling efficiency theorem is inferred from (S1).

### Upper bound

For $1\le K\le N$ construct the real mean-zero polynomial

$$p_K(\theta)=\sum_{k=1}^K(Y_k^c\cos k\theta+Y_k^s\sin k\theta).$$

The coefficient envelope $R_k\le Mb_k$ and $b_k\le b_1\rho^{k-1}$ imply

$$
\|f-p_K\|_\infty\le 2K\delta+M b_1\frac{\rho^K}{1-\rho}=:\varepsilon_K.
\tag{S2}
$$

If $p_K\not\equiv0$, estimate by $\eta(p_K)$. Both $f$ and $p_K$ have zero mean, so their positive and negative extrema have nonnegative magnitudes. Write $S_f=B_f+A_f$ and $T_f=B_f-A_f$. Maxima and minima are each 1-Lipschitz, whence $|S_f-S_p|,|T_f-T_p|\le2\varepsilon_K$. Since $|T_p|\le S_p$,

$$
\left|\frac{|T_f|}{S_f}-\frac{|T_p|}{S_p}\right|
\le\frac{||T_f|-|T_p||}{S_f}
+\frac{|T_p|\,|S_p-S_f|}{S_fS_p}
\le\frac{4\varepsilon_K}{S_f}\le\frac{4\varepsilon_K}{S_*}.
\tag{S3}
$$

If $p_K=0$, use zero as the estimate. In that case $S_f\le2\varepsilon_K$, so the same upper bound is trivially at least two. Thus the error is bounded by $\min\{1,4\varepsilon_K/S_*\}$ for all data.

For $e=0$, choose $K=N$. For $0\lt e\le e_0\lt \exp(-2\sigma)$, choose $K=\min\{N,\lceil\sigma^{-1}\log(1/e)\rceil\}$. If the minimum is $N$, (S2) yields a constant times $eN+\rho^N$. Otherwise $\rho^K\le e$ and $eK$ is a constant times $e\log(1/e)$. For fixed $\sigma>0$, replacing $\min\{N,\sigma^{-1}\log(1/e)\}$ by $\min\{N,\log(1/e)\}$ changes only constants. This proves the upper half of (S1).

### Exact extrema for the lower constructions

For each positive integer $k$,

$$|\sin(k\theta)|\le k|\sin\theta|.$$

This follows, for example, by the finite geometric identity for $\sin(k\theta)/\sin\theta$, with endpoint values interpreted by continuity. If a real cosine polynomial $h$ uses only even frequencies and

$$\sum_k k^2|h_k|\le a/2,$$

then $f=a\cos\theta+h(\theta)$ is strictly decreasing on $(0,\pi)$ and increasing on $(\pi,2\pi)$. Its extrema are exactly at $0,\pi$. If every $h_k\ge0$ and $H=\sum_kh_k\lt a$, then

$$B_f=a+H,\quad A_f=a-H,\quad S_f=2a=S_*,\quad\eta(f)=H/a.\tag{S4}$$

These exact extrema prevent a small-tail norm argument from silently substituting a different nonlinear objective.

### The unresolved-frequency lower bound

Choose the smallest even integer $k>N$, so $N\lt k\le N+2$, and put

$$
\lambda=\min\left\{\frac18,\frac{(1-\rho)^3}{16(1+\rho)}\right\},
\qquad t=\lambda M b_k,
\qquad f_1=a\cos\theta+t\cos(k\theta).
$$

The lifting cost is at most $M/4+2\lambda M\le M/2$. Moreover,

$$
t k^2\le\lambda Mb_1k^2\rho^{k-1}
\le\lambda Mb_1\frac{1+\rho}{(1-\rho)^3}
\le Mb_1/16=a/2.
$$

The series identity used here is $\sum_{k\ge1}k^2\rho^{k-1}=(1+\rho)/(1-\rho)^3$. Thus (S4) gives $\eta(f_0)=0$ and $\eta(f_1)=t/a$. Their first $N$ Fourier coefficients coincide exactly, and both have range $S_*$. Every estimator therefore has error at least

$$
\frac{t}{2a}=\frac{4\lambda b_k}{b_1}
\ge\frac{64\lambda u\rho^{N+2}}{b_1}.
\tag{S5}
$$

This is a fixed nonzero-scale efficiency lower bound, not a consequence of waveform-reconstruction loss.

### The noise lower bound and its logarithmic accumulation

Let $D=u(1-\rho^2)>0$. For $e>0$ choose

$$
L=\min\left\{\lfloor N/2\rfloor,
\left\lfloor\frac{\log(D/e)}{2\sigma}\right\rfloor\right\},
\qquad h(\theta)=\delta\sum_{j=1}^L\cos(2j\theta).
\tag{S6}
$$

Take $e_0$ so small that $\log(D/e)\ge4\sigma$, is comparable to $\log(1/e)$, and

$$
4e\sum_{j=1}^{\lfloor\log(D/e)/(2\sigma)\rfloor}j^2\le b_1/16
\quad(0\lt e\le e_0).
\tag{S7}
$$

Such an $e_0$ exists because $e(1+\log(1/e))^3\to0$. Shrink it if necessary to meet the upper-bound condition. Since $N\ge2$, $L\ge1$ and $L\ge c_0\min\{N,\log(1/e)\}$ for a positive fixed $c_0$.

The lower coefficient estimate gives

$$
\delta\sum_{j=1}^Lb_{2j}^{-1}
\le\frac{Me}{16u}\frac{\rho^{-2L}}{1-\rho^2}
\le M/16.
$$

Hence the lifting cost of $f_1=f_0+h$ is at most $M/4+M/8=3M/8$. Condition (S7) gives the derivative bound required for (S4), so both functions have exactly the same nonzero range and $\eta(f_1)-\eta(f_0)=\delta L/a$.

Use the common data equal to the arithmetic midpoint of their Fourier vectors. At each affected cosine coefficient each error is only $\delta/2$; all other errors are zero. Both are allowed under the stipulated coefficientwise noise bound $\delta$. Thus

$$
\mathcal R_N(\delta)\ge\frac{\delta L}{2a}
=\frac{4eL}{b_1}
\ge c_1e\min\{N,\log(1/e)\}.
\tag{S8}
$$

Taking the maximum of (S5) and (S8), and using $\max(x,y)\ge(x+y)/2$, completes (S1).

### Why finite positive weighted arms suffice

For each member of either hard pair, start from its positive phase measure of total mass $M$. Preserve its first $N$ real cosine and sine moments, its two values at $0,\pi$, and its values on an arbitrarily fine finite grid. The vector of these continuous functions of phase has a finite-dimensional convex hull; Carathéodory gives a positive atomic measure of the same mass with all of those averages exactly preserved. Its Fourier data are therefore exactly the required data, and its range is at least the prescribed endpoint difference $S_*$. At fixed $u>0$ all such currents have a uniform finite absolute derivative bound. As the grid is refined, the atomic current is uniformly close to the polynomial, so its efficiency is arbitrarily close to the desired value. Applying this to both members and passing to the supremum preserves the lower bounds. This construction has no uniform bound on atom count and does not convert real weights into integer microscopic multiplicities.

## S3. What the theorem does and does not imply

At zero coefficient noise, resolving efficiency to small tolerance $\epsilon$ in the prescribed nonzero-scale class requires and suffices to use $N$ of order $\sigma^{-1}\log(1/\epsilon)$, with fixed physical parameters. Under coefficientwise noise, the accumulated obstruction is of order $e\log(1/e)$ once enough modes are measured. More noisy modes do not eliminate it; an estimator can choose an earlier truncation.

This is distinct from direct point sampling, from random independent Fourier errors, from finite transmon-energy data, and from a fixed known number of microscopic transport channels. The upper tail prior applies to actual integer-channel short junctions. The matching information-theoretic lower bound here is for the explicitly defined effective-arm relaxation.

Optimal recovery from noisy Fourier data has a direct antecedent in Osipenko (1996), *Optimal Recovery of Periodic Functions from Fourier Coefficients Given with an Error*, Journal of Complexity 12(1), 35--46, DOI 10.1006/jcom.1996.0005. Positive Fourier inversion also has the direct Josephson Fourier-engineering antecedent of Bozkurt et al. (2023), SciPost Physics 15, 204. The claimed mathematical specialization is the same-budget positive-mixture efficiency lower bound with exact nondegenerate extrema, not a new general analytic-recovery method.


# References for Parts T, M, and S

[B04] C. W. J. Beenakker. *Three "universal" mesoscopic Josephson effects*.
1992 book chapter; author archive cond-mat/0406127v2 (2006).
<https://arxiv.org/pdf/cond-mat/0406127>. Equations 34--36 supply the model
and conductance convention. The archived author text was consulted.

[S22] R. Seoane Souto, M. Leijnse, and C. Schrade. *Josephson Diode Effect
in Supercurrent Interferometers*. Physical Review Letters 129, 267702
(2022). DOI: <https://doi.org/10.1103/PhysRevLett.129.267702>.
Author text and supplement: <https://arxiv.org/html/2205.04469v1>.
Publisher metadata were verified separately from this author version.

[DFE23] A. M. Bozkurt, J. Brookman, V. Fatemi, and A. R. Akhmerov.
*Double-Fourier engineering of Josephson energy-phase relationships applied
to diodes*. SciPost Physics 15, 204 (2023).
DOI: <https://doi.org/10.21468/SciPostPhys.15.5.204>.
Author version: <https://arxiv.org/html/2307.04830v4>.

[O96] K. Yu. Osipenko. *Optimal Recovery of Periodic Functions from Fourier
Coefficients Given with an Error*. Journal of Complexity 12, 35--46 (1996).
DOI: <https://doi.org/10.1006/jcom.1996.0005>.
Author-hosted full text: <https://osipenko.rstu.ru/Trudy/optim.pdf>.

[TW14] L. N. Trefethen and J. A. C. Weideman. *The Exponentially Convergent
Trapezoidal Rule*. SIAM Review 56, 385--458 (2014).
DOI: <https://doi.org/10.1137/130932132>.
<https://people.maths.ox.ac.uk/trefethen/publication/PDF/2014_149.pdf>.

[AT17] A. P. Austin and L. N. Trefethen. *Trigonometric Interpolation and
Quadrature in Perturbed Points*. SIAM Journal on Numerical Analysis 55,
2113--2122 (2017). DOI: <https://doi.org/10.1137/16M1107760>.
<https://faculty.nps.edu/aaustin/pubs/AT2017.pdf>.

[W24] D. Willsch et al. *Observation of Josephson harmonics in tunnel
junctions*. Nature Physics 20, 815--821 (2024).
DOI: <https://doi.org/10.1038/s41567-024-02400-8>.
Open formal text: <https://pmc.ncbi.nlm.nih.gov/articles/PMC11116114/>.

[SR25] Z. Scheruebl et al. *Determination of the current-phase relation of
an InAs 2DEG Josephson junction with a microwave resonator*. Physical
Review Research 7, 023173 (2025).
DOI: <https://doi.org/10.1103/PhysRevResearch.7.023173>.

[K26] J. Kim et al. *Higher-order harmonics in Josephson tunnel junctions
due to series inductance*. Nature Physics 22, 897--902 (2026).
DOI: <https://doi.org/10.1038/s41567-026-03285-5>.
The publisher abstract and metadata and the related author v1 text,
<https://arxiv.org/html/2507.08171v1>, were read; version identity is not
asserted.

[DLMF] NIST Digital Library of Mathematical Functions, Sec. 4.36,
particularly the product for $\cosh$ in 4.36.2.
<https://dlmf.nist.gov/4.36>.


# Part R. Retained harmonic, residual, and local-frontier theory

This part retains the earlier mathematical statements, proofs, and
attribution. Its numbered Theorems 1--8, Lemma 1, and numbered references
use their original local numbering. Parts T, M, and S have distinct labels.
The text's remaining physical limitations describe the
function-space results of Part R; the additional conditional model and measurement
links are proved in the preceding parts. 

## R1. Problem, scope and attribution

We study the critical-current asymmetry of a prescribed current-phase relation (CPR). The mathematical object is a nonzero, real, continuous, mean-zero, $2\pi$-periodic function $I$. Write
$$
B=\max_\theta I(\theta),\qquad A=-\min_\theta I(\theta),\qquad
\eta(I)=\frac{|B-A|}{B+A}.
$$
Continuity, nonzero amplitude and zero mean imply $A,B>0$. Reversing $I$ if necessary, we use $B\geq A$ in inequalities that distinguish the two directions. These are extrema of a given CPR. We do not identify them with switching currents of every driven, hysteretic or metastable device.

The order $N$ below is the largest Fourier harmonic. It is not a count of physical junctions or interferometer arms. A single nonlinear circuit element can have infinitely many harmonics. No claim of microscopic fabrication feasibility follows from the existence of a trigonometric polynomial.

Haenel and Can [1, Sec. II.2] give a triangular-coefficient harmonic design with efficiency $(N-1)/(N+1)$ and report numerical optimality for $N\leq5$. Hosur [2, App. B] derives a finite-harmonic Remez bound and a schematic correction for Fourier tails. Our first purpose is to identify the exact global harmonic-order bound, including equality, and a residual bound with a demonstrated sharp regime.

The extremal harmonic inequality is a classical consequence of positivity and equally spaced sampling. The Fejer kernel, roots-of-unity cancellation and double-root argument used here are not new mathematics. The application closes the optimization over the ideal CPR class corresponding to [1]; the efficiency formula and the optimizing design are attributed to [1]. A limited literature search is not a certificate of worldwide priority.

## R2. The exact finite-harmonic bound

Let $\mathcal T_N^0$ be the real trigonometric polynomials
$$
P(\theta)=\sum_{k=1}^N\bigl(a_k\cos(k\theta)+b_k\sin(k\theta)\bigr).
$$
We assume $N\geq1$ and $P\not\equiv0$. Define the normalized Fejer kernel
$$
F_N(\theta)=\frac1{N+1}\left|\sum_{k=0}^N e^{ik\theta}\right|^2
=1+2\sum_{k=1}^N\left(1-\frac{k}{N+1}\right)\cos(k\theta).
$$
It is nonnegative, has mean one, maximum $N+1$ at $\theta=0\pmod{2\pi}$, and zeros $2\pi j/(N+1)$ for $j=1,\ldots,N$. At nonzero denominator it also satisfies
$$
F_N(\theta)=\frac{1-\cos((N+1)\theta)}{(N+1)(1-\cos\theta)}.
$$

**Theorem 1 (sharp harmonic-order law).** For $P\in\mathcal T_N^0\setminus\{0\}$, after choosing its polarity so that $B\geq A$,
$$
B\leq NA,\qquad \eta(P)\leq\frac{N-1}{N+1}.
$$
Equality holds if and only if, for a phase $\theta_0$ and a scale $A>0$,
$$
P(\theta)=A\bigl(F_N(\theta-\theta_0)-1\bigr).
$$
Without fixing polarity, either sign of this expression is allowed.

*Proof of the bound.* Put $q=N+1$. For each integer $k$ with $1\leq|k|\leq N$,
$$
\sum_{j=0}^{q-1} e^{ik(\theta+2\pi j/q)}=0.
$$
Thus $\sum_{j=0}^{q-1}P(\theta+2\pi j/q)=0$. At a maximum point $\theta_0$, the other $N$ samples are each at least $-A$, so $B-NA\leq0$. Since
$$
\eta=\frac{B-A}{B+A}=1-\frac{2A}{B+A},
$$
the efficiency bound follows. The Fejer example attains it.

*Proof of uniqueness.* Suppose $B=NA$. All $N$ other samples in the preceding sum equal $-A$. The nonnegative trigonometric polynomial $Q=P/A+1$ therefore vanishes at all $N$ points $\theta_0+2\pi j/q$, $j=1,\ldots,N$. Its derivative vanishes there because these are minima.

Writing $z=e^{i(\theta-\theta_0)}$, multiplication of $Q$ by $z^N$ gives a complex polynomial of degree at most $2N$. Each of the $N$ nontrivial $q$th roots of unity is a double root: both the polynomial and its derivative vanish, as follows by differentiating $z^NQ(\theta)$ along the unit circle. The polynomial is nonzero, so these $2N$ roots exhaust its degree. The polynomial obtained from $z^NF_N(\theta-\theta_0)$ has the same roots and degree, and is therefore proportional to it. Both trigonometric polynomials have mean one, fixing the proportionality factor to one. This proves the assertion, including $N=1$. $\square$

**Corollary 1 (inverse harmonic certificate).** A measured CPR that genuinely has degree at most $N$ and efficiency $\eta$ must satisfy
$$
N\geq\frac{1+\eta}{1-\eta}.
$$
An integer lower bound is obtained by taking the ceiling. For example, efficiency $0.9$ requires $N\geq19$ in the strictly truncated model. This is not a lower bound of nineteen physical junctions.

## R3. A residual-spectrum inequality with a sharp regime

An exact spectral truncation is stronger than saying that unmeasured harmonics are small. Suppose
$$
I=P+R,\qquad P\in\mathcal T_N^0,\qquad
\langle R\rangle=0,\qquad \|R\|_\infty\leq t.
$$
Here $R$ is real and continuous and $t\geq0$. The theorem holds even without a support restriction on $R$; its extremizer below has a genuine high-frequency tail. The full current $I$ is assumed nonzero, and its polarity is chosen with $B\geq A$.

**Theorem 2 (uniform residual certificate).**
$$
B\leq NA+(N+1)t,
\qquad
\eta(I)\leq\frac{N-1}{N+1}+\frac{2t}{A+B}.
$$
In particular, an observed excess above the finite-harmonic limit requires
$$
t\geq\left[\frac{B-NA}{N+1}\right]_+
=\frac{A+B}{2}\left[\eta(I)-\frac{N-1}{N+1}\right]_+.
$$

*Proof.* Since $I\geq-A$ and $R\leq t$, the low-frequency polynomial satisfies $P\geq-A-t$. Applying the sampling identity of Theorem 1 at any point gives $P\leq N(A+t)$. Hence $I\leq N(A+t)+t$. Rearranging $B+A\leq(N+1)(A+t)$ gives the efficiency bound. $\square$

**Theorem 3 (sharpness for small residuals).** For every $N\geq1$, $A>0$ and
$$
0\leq t\leq\frac{A}{2N+1},
$$
the bound in Theorem 2 is attained by
$$
I(\theta)=(A+t)(F_N(\theta)-1)+t\cos((N+1)\theta).
$$
Thus neither the coefficient $N+1$ in the current bound nor the coefficient $2$ in the efficiency certificate can be decreased uniformly over the stated class.

*Proof.* Put $q=N+1$. At $\theta=0$, the displayed current equals $NA+qt$, and the upper bound $F_N\leq q$, $\cos(q\theta)\leq1$ proves that this is its maximum. At every nontrivial $q$th root, $F_N=0$ and $\cos(q\theta)=1$, so the current equals $-A$.

For all other points,
$$
I(\theta)+A=(1-\cos(q\theta))
\left[\frac{A+t}{q(1-\cos\theta)}-t\right].
$$
The first factor is nonnegative. As $1-\cos\theta\leq2$, the bracket is nonnegative whenever $A+t\geq2qt$, exactly the stated condition. The expression extends continuously through $\theta=0$. Thus no point falls below $-A$. The residual is a single $(N+1)$st harmonic of uniform norm $t$. $\square$

The small-residual condition is a proved sufficient regime of attainment. We do not assert that it is the largest possible regime for all parity choices, or that the same envelope is attained for every $t/A$.

## R4. Cyclic certificates: which omitted frequencies matter

For an integer $q\geq2$, define a cyclic average on continuous periodic functions by
$$
(\Pi_q I)(\theta)=\frac1q\sum_{j=0}^{q-1}I(\theta+2\pi j/q).
$$
This definition requires no pointwise convergence of a Fourier series. It is a contraction for the uniform norm. Its Fourier coefficients are those of $I$ at indices divisible by $q$, and zero otherwise; this follows directly by changing variables in the coefficient integral.

**Theorem 4 (cyclic residual identity and certificate).** For an oriented current with $B\geq A$ and a maximizing phase $\theta_+$,
$$
(q-1)A-B+q(\Pi_q I)(\theta_+)
=\sum_{j=1}^{q-1}\bigl[I(\theta_++2\pi j/q)+A\bigr]\geq0.
$$
Consequently, without imposing a choice of polarity,
$$
\boxed{\eta(I)\leq1-\frac2q+
\frac{2\|\Pi_q I\|_\infty}{A+B}.}
$$
If $\Pi_q I=0$, the bound is $\eta(I)\leq1-2/q$ and is sharp, attained by $F_{q-1}-1$. This applies to continuous functions with infinitely many harmonics as well.

*Proof.* The displayed identity follows by separating the maximum term from the $q$-term sum. Its other terms are nonnegative. Thus $A+B\leq q(A+(\Pi_q I)(\theta_+))$, and the efficiency formula proves the bound. Reversing $I$ leaves the projection norm unchanged. The stated Fejer polynomial has zero cyclic average and attains the bound. $\square$

If all the Fourier coefficients of $I$ at indices divisible by $q$ vanish, then $\Pi_qI=0$. One justification, valid for continuous functions, is Fourier uniqueness: convolving a continuous function with the Fejer kernels converges uniformly to the function; if all coefficients vanish, every such convolution is zero. To see the convergence directly, use positivity and unit mass of $F_M$ and split the convolution integral into a small neighborhood of zero, where uniform continuity controls the error, and its complement, where $F_M$ has mass tending to zero by its explicit denominator formula.

For example, a CPR supported on modes not divisible by three has efficiency at most $1/3$, regardless of the number or order of its nonzero modes. The familiar odd-harmonic obstruction is the case $q=2$.

For $I=P+R$, $P\in\mathcal T_N^0$ and $q=N+1$, one has $\Pi_qP=0$. Theorem 2 therefore improves to
$$
\eta(I)\leq\frac{N-1}{N+1}+
\frac{2\|\Pi_{N+1}R\|_\infty}{A+B}.
$$
Only the indicated congruence class enters this certificate. In particular an efficiency excess $d>0$ over the $N$-harmonic limit forces $\|\Pi_{N+1}R\|_\infty\geq(A+B)d/2$. This is a conditional inverse certificate, not a method for estimating an unknown norm from unmeasured data.

## R5. Sobolev budgets and a sharp certification threshold

Use Fourier coefficients normalized by
$$
\widehat R_k=\frac1{2\pi}\int_0^{2\pi}R(\theta)e^{-ik\theta}\,d\theta,
\qquad
\|R\|_{\dot H^s}^2=\sum_{k\ne0}|k|^{2s}|\widehat R_k|^2.
$$
The tail space $\mathcal H_{N,s}$ consists of conjugate-symmetric Fourier sequences with $\widehat R_k=0$ for $|k|\leq N$ and finite displayed norm. For $s>1/2$, Cauchy-Schwarz gives absolute and uniform convergence and thus a canonical continuous representative. In particular,
$$
\|R\|_\infty\leq K_{N,s}\|R\|_{\dot H^s},\qquad
K_{N,s}=\left(2\sum_{k>N}k^{-2s}\right)^{1/2}.
$$
No point evaluation is assigned to an arbitrary $L^2$ equivalence class.

**Theorem 5 (filtered Sobolev certificate).** For $s>1/2$, $q=N+1$ and $R\in\mathcal H_{N,s}$,
$$
\|\Pi_qR\|_\infty\leq C_{q,s}\|R\|_{\dot H^s},\qquad
C_{q,s}=\sqrt2\,q^{-s}\sqrt{\zeta(2s)}.
$$
The constant is the exact operator norm. Thus for $I=P+R\ne0$, $P\in\mathcal T_N^0$,
$$
\boxed{\eta(I)\leq\frac{N-1}{N+1}+
\frac{2C_{N+1,s}\|R\|_{\dot H^s}}{A+B}.}
$$

*Proof.* The cyclic projection retains only modes $k=qm\ne0$. Applying Cauchy-Schwarz to their absolutely convergent sum gives the coefficient
$$
\left(\sum_{m\ne0}|qm|^{-2s}\right)^{1/2}=C_{q,s}.
$$
The real function
$$
r_*(\theta)=\frac1{C_{q,s}}\sum_{m\ne0}|qm|^{-2s}e^{iqm\theta}
$$
has tail norm one and $r_*(0)=C_{q,s}$. It belongs to the tail space because $q>N$. This proves exactness of the operator norm. Theorem 4 then gives the efficiency statement. Exactness of an operator norm alone does not assert finite-budget attainment of the nonlinear efficiency bound. $\square$

At $s=1$, $C_{q,1}=\pi/(\sqrt3 q)$. The unfiltered constant $K_{N,1}$ decreases as $N^{-1/2}$, whereas the filtered constant decreases as $N^{-1}$. This difference follows from selecting the relevant frequencies, without any additional smoothness hypothesis.

**Theorem 6 (failure at and below the critical index).** Fix any $N\geq1$, any nonzero $P\in\mathcal T_N^0$, and any real $s\leq1/2$. There are real trigonometric polynomial tails $R_M$ with $\widehat R_{M,k}=0$ for $|k|\leq N$ such that
$$
\|R_M\|_{\dot H^s}\longrightarrow0,
\qquad
\eta(P+R_M)\longrightarrow1.
$$
Hence no strictly subunit efficiency upper bound can follow from these fixed low harmonics and an arbitrarily small positive tail budget in this norm alone. The norms are imposed on polynomials, so no discontinuous representatives are involved.

*Construction and proof.* Let $q=N+1$, $H_M=\sum_{j=1}^M1/j$, and
$$
G_M(\theta)=\sum_{j=1}^M\frac{F_j(q\theta)-1}{j(j+1)}.
$$
Every frequency is a nonzero multiple of $q$. Since $F_j\geq0$,
$$
G_M(\theta)\geq-\sum_{j=1}^M\frac1{j(j+1)}>-1,
\qquad
G_M(0)=\sum_{j=1}^M\frac1{j+1}=H_{M+1}-1.
$$
Its cosine coefficient at frequency $qk$, for $1\leq k\leq M$, is
$$
a_{k,M}=2\sum_{j=k}^M\frac{1-k/(j+1)}{j(j+1)}.
$$
It lies between zero and $2/k$, by discarding the factor at most one and telescoping $\sum_{j=k}^M1/[j(j+1)]$. Remembering that a cosine coefficient $a$ gives two complex coefficients $a/2$, we obtain
$$
\|G_M\|_{\dot H^{1/2}}^2
=\frac12\sum_{k=1}^M qk\,a_{k,M}^2
\leq2qH_M.
$$
Now choose
$$
R_M=\frac{G_M}{\sqrt{2q}\,H_M^{3/4}}.
$$
Then $\|R_M\|_{\dot H^{1/2}}\leq H_M^{-1/4}\to0$. For $s\leq1/2$, all frequencies are integers of modulus at least one, so the $\dot H^s$ norm is no larger. Writing $A_P=-\min P$,
$$
-\min(P+R_M)\leq A_P+\frac1{\sqrt{2q}H_M^{3/4}},
$$
while
$$
\max(P+R_M)\geq P(0)+
\frac{H_{M+1}-1}{\sqrt{2q}H_M^{3/4}}\longrightarrow+\infty.
$$
The full current remains nonzero because its fixed low block is nonzero, and it remains mean zero. The forward amplitude eventually dominates, proving the limit of its efficiency. $\square$

The forward peak diverges in this construction. A bounded peak, derivative budget, microscopic bandwidth, circuit energy constraint or minimum pulse width is extra information and may prevent the sequence. The theorem does not construct a finite-resource device of efficiency one. It states exactly why a small RMS-like tail budget alone cannot exclude extreme narrow peaks. The threshold is an application of the classical one-dimensional Sobolev point-evaluation boundary [6], with a one-sided construction adapted to the diode ratio.

## R6. The exact local optimum above the threshold

Fix $P_N=F_N-1$, with $A=1$, $B=N$, and put $q=N+1$, $\eta_N=(N-1)/(N+1)$. We now hold all these low-frequency coefficients fixed and vary only the tail. Define
$$
\mathcal E_{N,s}(\varepsilon)=
\sup\{\eta(P_N+R):R\in\mathcal H_{N,s},\ 
\|R\|_{\dot H^s}\leq\varepsilon\}.
$$

**Theorem 7 (sharp first-order efficiency gain).** For every fixed $N\geq1$ and $s>1/2$,
$$
\boxed{
\mathcal E_{N,s}(\varepsilon)
=\eta_N+2\sqrt2\,(N+1)^{-s-1}\sqrt{\zeta(2s)}\,
\varepsilon+o(\varepsilon)
}
\qquad(\varepsilon\downarrow0).
$$
The same asymptotic holds if the supremum is restricted to finite trigonometric tails. For $2K_{N,s}\varepsilon\lt q$ there is also the uniform nonasymptotic bound
$$
\mathcal E_{N,s}(\varepsilon)
\leq\eta_N+\frac{2C_{q,s}\varepsilon}
{q-2K_{N,s}\varepsilon}.
$$

*Upper bound.* Maxima and minima are 1-Lipschitz in the uniform norm. Hence for every admissible tail,
$$
|A(P_N+R)+B(P_N+R)-q|\leq2K_{N,s}\varepsilon.
$$
Theorem 5 gives the uniform displayed bound. Its expansion is
$\eta_N+(2C_{q,s}/q)\varepsilon+O(\varepsilon^2)$,
with constants allowed to depend on the fixed $N,s$. In particular this is a bound on the supremum, not just on a fixed perturbation.

*Matching lower bound.* Use $R=\varepsilon r_*$ from Theorem 5. All cosine coefficients of $r_*$ are positive, so its maximum $C_{q,s}$ is attained at every $2\pi j/q$. The maximum of $P_N+\varepsilon r_*$ is exactly $N+\varepsilon C_{q,s}$, attained at zero. The minimum set of $P_N$ is
$$
Z_N=\{2\pi j/q:1\leq j\leq N\},
$$
and $r_*=C_{q,s}$ at every point of this set. Let $\theta_\varepsilon$ minimize the perturbed current. Uniform convergence to $P_N$ implies that the distance from $\theta_\varepsilon$ to $Z_N$ tends to zero: otherwise a compact subset disjoint from $Z_N$ would have a strictly positive Fejer value, contradicting the value available at $Z_N$. Continuity of $r_*$ gives
$$
\min(P_N+\varepsilon r_*)=-1+\varepsilon C_{q,s}+o(\varepsilon).
$$
Thus $A=1-\varepsilon C_{q,s}+o(\varepsilon)$ and $B=N+\varepsilon C_{q,s}$, yielding the matching coefficient $2C_{q,s}/q$. When $N=1$, $B-A=2\varepsilon C_{q,s}+o(\varepsilon)>0$ for sufficiently small positive $\varepsilon$.

For finite tails, truncate $r_*$ to $1\leq|m|\leq M$ and normalize by
$$
C_{q,s,M}=\left(2\sum_{m=1}^M(qm)^{-2s}\right)^{1/2}.
$$
For each fixed $M$ the preceding argument gives lower coefficient $2C_{q,s,M}/q$. First taking the lower limit as $\varepsilon\downarrow0$ and then $M\to\infty$ proves the same supremal asymptotic. No finite cutoff is claimed to attain the infinite-series coefficient exactly. $\square$

For the single-harmonic baseline $P_1=\cos\theta$, the coefficient is
$$
2^{1/2-s}\sqrt{\zeta(2s)},
$$
and at $s=1$ it is $\pi/\sqrt{12}$. The maximizing tail uses only even harmonics. For the $N$th Fejer baseline it uses only multiples of $N+1$. A peak norm bound that ignores this spectral selection misses the exact local constant.

## R7. Uniform first variations and stability of the optimal direction

The previous theorem needs no formal differentiation of an extremum. The following further result identifies the optimal infinitesimal direction and quantifies near equality. It is a statement about the first variation, not about uniqueness of the optimizer at every finite budget.

For a unit-ball element $r\in\mathcal H_{N,s}$, define
$$
a(r)=\min_{z\in Z_N}r(z),\qquad b(r)=r(0).
$$

**Lemma 1 (uniform extrema expansion).** For fixed $N\geq1$ and $s>1/2$, as $\varepsilon\downarrow0$,
$$
\begin{aligned}
B(P_N+\varepsilon r)&=N+\varepsilon b(r)+o(\varepsilon),\\
\min(P_N+\varepsilon r)&=-1+\varepsilon a(r)+o(\varepsilon),
\end{aligned}
$$
where both remainders are uniform over $\|r\|_{\dot H^s}\leq1$.

*Proof.* Cauchy-Schwarz in Fourier space gives a common modulus of continuity
$$
|r(x+h)-r(x)|\leq\omega_{N,s}(|h|),\qquad
\omega_{N,s}(t)=\left(2\sum_{k>N}k^{-2s}\min\{4,k^2t^2\}\right)^{1/2}.
$$
This tends to zero as $t\downarrow0$ by dominated convergence. The Fejer maximum and its finitely many zeros are quadratic and nondegenerate. Explicitly,
$$
F_N''(0)=-\frac{N(N+1)(N+2)}6,
\qquad
F_N(z_j+h)=\frac{q}{4\sin^2(\pi j/q)}h^2+O(h^3).
$$
Using compactness away from these points gives positive constants $c_N^+,c_N^-$ such that, on the circle,
$$
N-P_N(\theta)\geq c_N^+d(\theta,0)^2,
\qquad P_N(\theta)+1\geq c_N^-d(\theta,Z_N)^2.
$$
Comparison with zero shows that a maximum of $P_N+\varepsilon r$ lies within
$t_+=\sqrt{2\varepsilon K_{N,s}/c_N^+}$ of zero. Its excess over $N+\varepsilon r(0)$ lies between zero and $\varepsilon\omega_{N,s}(t_+)$. Similarly a minimizing point lies within
$t_-=\sqrt{2\varepsilon K_{N,s}/c_N^-}$ of $Z_N$. Its difference from $-1+\varepsilon a(r)$ lies between $-\varepsilon\omega_{N,s}(t_-)$ and zero. These bounds prove the uniform statement. $\square$

**Theorem 8 (unique first-order direction and its stability).** For $N>1$ the efficiency has the uniform expansion
$$
\eta(P_N+\varepsilon r)=\eta_N+\varepsilon J_N(r)+o(\varepsilon),
\qquad J_N(r)=\frac2{q^2}\bigl[b(r)+Na(r)\bigr].
$$
On the real unit ball of $\mathcal H_{N,s}$,
$$
J_N(r)\leq\frac{2C_{q,s}}q,
$$
with equality if and only if $r=r_*$. If $\gamma\geq0$ and
$J_N(r)\geq 2C_{q,s}/q-\gamma$, then
$$
\|r-r_*\|_{\dot H^s}^2\leq\frac{q\gamma}{C_{q,s}}.
$$
For $N=1$ the first variation of unsigned efficiency is $L_1(r)=|r(0)+r(\pi)|/2$, and the only maximizing unit-ball directions are $r_*$ and $-r_*$. If $L_1(r)\geq C_{2,s}-\gamma$, then
$$
\min_{\sigma\in\{-1,1\}}\|r-\sigma r_*\|_{\dot H^s}^2
\leq\frac{2\gamma}{C_{2,s}}.
$$

*Proof.* For $N>1$, the baseline polarity remains fixed uniformly for all sufficiently small $\varepsilon$, by the uniform norm bound. Substitution of Lemma 1 into the quotient for efficiency proves the expansion. Because $Na(r)\leq\sum_{z\in Z_N}r(z)$,
$$
J_N(r)\leq\frac2q(\Pi_qr)(0)
=\frac{2C_{q,s}}q\langle r,r_*\rangle_{\dot H^s}
\leq\frac{2C_{q,s}}q.
$$
The equality condition in the real Hilbert-space Cauchy-Schwarz inequality forces $r=r_*$. That function has the same value at every grid point and attains the first inequality as well. If the objective is within $\gamma$, the inner product is at least $1-q\gamma/(2C_{q,s})$. Since $\|r\|\leq1$ and $\|r_*\|=1$,
$$
\|r-r_*\|^2=\|r\|^2+1-2\langle r,r_*\rangle
\leq\frac{q\gamma}{C_{q,s}}.
$$
For $N=1$ the uniform expansion is
$\eta(P_1+\varepsilon r)=\varepsilon|r(0)+r(\pi)|/2+o(\varepsilon)$.
This is $\varepsilon|(\Pi_2r)(0)|+o(\varepsilon)$, so the same argument applies after choosing one of the two signs. $\square$

## R8. Relation to physics and limits of the result

For the ideal harmonic class in Theorem 1, the required harmonic order grows at least as $(1-\eta)^{-1}$ as $\eta\uparrow1$. A weaker lower bound on the reverse-to-forward current ratio is not an attainable design scaling. This distinction matters when comparing the $1/N$ sharp ratio with the Remez expression of [2]. Neither statement by itself is a theorem on minimum junction count.

The published work [3] concerns physical supercurrent interferometers with nonsinusoidal constituent CPRs. Its author-preprint supplement II.3 gives a separate junction-count bound $(N_J-1)/N_J$, and II.1 already discusses harmonic superpositions approaching ideal efficiency. Neither conclusion is claimed as new here. The $N_J$ in that device setting cannot be substituted for our harmonic order $N$, and the bounds cannot be ranked by merely setting these symbols equal. The circuit synthesis in [4] likewise shows why a small number of nonlinear elements need not produce a finite harmonic expansion.

Our theorems do not optimize Josephson energies subject to fabrication constraints, self-inductance, internal-phase stability, thermal escape or stochastic switching. They do not give a new superconducting material, an experimentally validated device, or a nonequilibrium rectification law. The theorems in this part provide a mathematical constraint and residual diagnostic for the explicitly stated CPR model.

The exact finite-degree inequality is classical in harmonic analysis; positivity and spectral support have a substantial extremal literature [5]. The Sobolev index is likewise classical [6]. The results established in this part include the explicitly attained residual correction, the filtered inverse certificate, the low-spectrum-preserving one-sided critical construction, and the exact local efficiency frontier with a stable maximizing direction. No priority claim is made about unexamined sources.

Theorems 1-8 and Lemma 1 give the exact projection constant, identify the boundary where norm-only certification fails, and solve the local constrained optimization. These function-space results alone do not establish a stable finite-circuit implementation or an experimentally certified tail budget. The separate microscopic constructions in Parts Y and Z concern ideal controlled branches under their stated resource assumptions.

## References retained with Part R

[1] R. Haenel and O. Can. *Superconducting diode from flux biased Josephson junction arrays*. arXiv:2212.02657v1 (2022), Sec. II.2. <https://arxiv.org/abs/2212.02657v1>.

[2] P. Hosur. *Thermodynamic constraints on perfect equilibrium superconducting diodes*. Physical Review B **114**, L020505 (2026). DOI: [10.1103/p9rp-wc9d](https://doi.org/10.1103/p9rp-wc9d). The author preprint arXiv:2512.21384v3, Appendix B, was read; the publisher abstract and metadata were checked separately.

[3] R. Seoane Souto, M. Leijnse and C. Schrade. *Josephson Diode Effect in Supercurrent Interferometers*. Physical Review Letters **129**, 267702 (2022). DOI: [10.1103/PhysRevLett.129.267702](https://doi.org/10.1103/PhysRevLett.129.267702). Author preprint: arXiv:2205.04469v1. Publisher version and preprint are not asserted to be byte-identical.

[4] A. M. Bozkurt, J. Brookman, V. Fatemi and A. R. Akhmerov. *Double-Fourier engineering of Josephson energy-phase relationships applied to diodes*. SciPost Physics **15**, 204 (2023). DOI: [10.21468/SciPostPhys.15.5.204](https://doi.org/10.21468/SciPostPhys.15.5.204). Author preprint: arXiv:2307.04830v4.

[5] M. N. Kolountzakis and S. Gy. Revesz. *Turan's extremal problem for positive definite functions on groups*. Journal of the London Mathematical Society **74**, 475-496 (2006). DOI: [10.1112/S0024610706023234](https://doi.org/10.1112/S0024610706023234). The author-hosted preprint was checked for the classical positive-definite support framework; our elementary proofs above are self-contained.

[6] E. Di Nezza, G. Palatucci and E. Valdinoci. *Hitchhiker's guide to the fractional Sobolev spaces*. Bulletin des Sciences Mathematiques **136**, 521-573 (2012). DOI: [10.1016/j.bulsci.2011.12.004](https://doi.org/10.1016/j.bulsci.2011.12.004). This is background attribution for classical embedding theory; the periodic estimates and endpoint construction used here are proved explicitly.
