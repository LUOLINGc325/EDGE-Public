# Sharp tail-budget costs of near-maximal electrostatic Vlasov growth

Fixed low moments, arbitrary skewness, and all unstable complex roots

# Abstract

We study the largest linear electrostatic growth rate compatible with a finite amount of velocity-tail information. The model is the one-dimensional homogeneous, collisionless, repulsive Vlasov--Poisson system with an immobile neutralizing background. In units of total-density plasma frequency and velocity standard deviation, fix mean zero, second moment one, and fourth moment $\beta>1$. For $q>4$, let $\Gamma_{\beta,q}(M)$ be the supremum of the imaginary parts of all unstable dispersion roots, over all positive wave numbers and all probability laws satisfying $\mathbb E|V|^q\le M$. We prove


$$
\lim_{M\to\infty}M^{4/(q-4)}
 \bigl(1-8\Gamma_{\beta,q}(M)^2\bigr)
 = (\beta-1)^{q/(q-4)}.
$$


The upper estimate allows asymmetric distributions, arbitrary third moment, and roots with nonzero real part. The same sharp limit holds within even, strictly positive, real-analytic four-Gaussian mixtures with exact low moments. An explicit finite-budget inequality quantifies a strictly positive distance from the classical cold two-stream ceiling. For every fixed stretched-exponential observable $\exp(\lambda|v|^p)$, with $\lambda>0$ and $0\lt p\le2$, we further prove the sharp law $(\log M)^{4/p}\Delta\to(\beta-1)\lambda^{4/p}$ under the corresponding budget. A common power-envelope certificate supplies the all-root converses. The proof combines a rational spectral-deficit identity, localization using the imaginary part of the dispersion relation, and a sharp moment interpolation estimate. A direct choice of wave number constructs actual unstable roots and avoids a root-persistence argument. The polynomial and stretched-exponential results distinguish two exact information costs of allowing nearly maximal growth. These are statements about linear spectral growth in the stated model; they do not imply nonlinear stability, magnetic confinement, or a fusion-device performance result.

# 1. Model, extremal classes, and the information question

Consider


$$
\partial_t f+v\partial_x f-E\partial_v f=0,
 \qquad \partial_xE=1-\int_{\mathbb R}f\,dv.
 \tag{1.1}
$$


The equilibrium has unit total density. Frequency is measured in units of the plasma frequency computed from that total density, rather than from one beam of a multi-beam distribution. Velocity is measured in units of its standard deviation, and wave number in the associated inverse length. Every spatially homogeneous probability density is an equilibrium of (1.1).

For a smooth rapidly decreasing equilibrium $f_0$, substitute a mode proportional to $e^{i(kx-\omega t)}$, with $k>0$ and $\operatorname{Im}\omega>0$. Eliminating the perturbed density gives


$$
k^2=\int_{\mathbb R}\frac{f_0'(v)}{v-\omega/k}\,dv
     =\int_{\mathbb R}\frac{f_0(v)}{(v-\omega/k)^2}\,dv.
 \tag{1.2}
$$


The second equality follows by integration by parts; the boundary term vanishes. There is no real-axis pole. In particular, an upper-half-plane zero of (1.2) defines a genuine linear normal mode, with velocity profile proportional to $f_0'(v)/(v-\omega/k)$.

It is useful to relax the equilibrium to a Borel probability law $\mu$. Write $V$ for a random variable with this law and use the dispersion equation


$$
1=\mathbb E(kV-\omega)^{-2},\qquad
 \omega=a+i\gamma,\quad k>0,\quad \gamma>0.
 \tag{1.3}
$$


The integrand is bounded in modulus by $\gamma^{-2}$, so (1.3) is defined for every probability law. Atomic laws will supply intermediate constructions; our final sharpness statement uses smooth positive densities and hence the actual linearized system (1.1).

Fix once and for all $\beta>1$ and $q>4$. Define


$$
\begin{split}
\mathcal A_{\beta,q}(M)=\{\mu:\;&\mathbb EV=0,\quad
\mathbb EV^2=1,\quad\mathbb EV^4=\beta,\\
&\mathbb E|V|^q\le M\},\qquad M\ge0.
\end{split}\tag{1.4}
$$


No condition on $\mathbb EV^3$ or on symmetry is imposed. Let $\mathcal A^0_{\beta,q}(M)$ be the subclass with zero third moment, and let $\mathcal G_{\beta,q}(M)$ be its subclass of even four-Gaussian mixtures with positive component variances, positive weights, and the same exact constraints. Such densities are strictly positive, real analytic, and Schwartz. Repeated component means are allowed in the definition but are not needed in the asymptotic construction.

For $\mathcal C=\mathcal A,\mathcal A^0,\mathcal G$, put


$$
\begin{split}
\Gamma^{\mathcal C}_{\beta,q}(M)
 &=\sup\bigl(\{0\}\cup\{\gamma>0:
       \mu\in\mathcal C_{\beta,q}(M),\ k>0,\ a\in\mathbb R,
       \text{(1.3) holds}\}\bigr),\\
\Delta^{\mathcal C}_{\beta,q}(M)
 &=1-8\bigl(\Gamma^{\mathcal C}_{\beta,q}(M)\bigr)^2.
\end{split}\tag{1.5}
$$


We omit the superscript for $\mathcal A$. Inclusion of zero makes the definition meaningful even when the distribution class or its unstable-root set is empty. Supremum attainment is never assumed. All subsequent limits fix $\beta,q$; no assertion uniform as $q\downarrow4$ or $\beta\downarrow1$ is made.

The spatial Fourier wave number is freely varied; no fixed torus spectrum is imposed. The question is how a *tail budget of fixed order* limits the fastest possible growth compatible with exact low moments. It is different from increasing the number of exactly prescribed Gaussian moments. A closure selecting one representative density also asks a different question from a guarantee valid throughout an entire moment class.

# 2. Main results

Write $d=\beta-1>0$. For $0\lt \vartheta\lt 1$, define


$$
B_{\beta,q}(M;\vartheta)=
 \min\left\{\frac1{504},\
 \frac{\vartheta^2d^2}{800\beta},\
 \frac{[(1-\vartheta)d]^{q/(q-4)}}
 {(M^{1/q}+\sqrt{24})^{4q/(q-4)}}\right\}.
 \tag{2.1}
$$


**Theorem 2.1 (all-root finite-budget certificate).** For every finite $M\ge0$, every $0\lt \vartheta\lt 1$, and every law and unstable root permitted by (1.4),


$$
1-8\gamma^2\ge B_{\beta,q}(M;\vartheta)>0.
 \tag{2.2}
$$


Consequently $\Delta_{\beta,q}(M)\ge B_{\beta,q}(M;\vartheta)$. In the zero-third-moment subclass the stronger bound holds:


$$
\Delta^0_{\beta,q}(M)\ge
 \min\left\{\frac1{504},
 \frac{d^{q/(q-4)}}{(M^{1/q}+\sqrt{24})^{4q/(q-4)}}\right\}.
 \tag{2.3}
$$


**Theorem 2.2 (sharp tail-budget law).** For each of the three classes in (1.5),


$$
\boxed{\displaystyle
 \lim_{M\to\infty}M^{4/(q-4)}\Delta^{\mathcal C}_{\beta,q}(M)
 =d^{q/(q-4)}.}
 \tag{2.4}
$$


The matching roots can be chosen purely growing, in even, strictly positive, real-analytic four-Gaussian equilibria. This construction proves asymptotic equality of the three extremal deficits, not equality at finite $M$. It does not identify a finite-budget maximizer.

**Corollary 2.3 (four moments alone).** Under the exact constraints $\mathbb EV=0$, $\mathbb EV^2=1$, $\mathbb EV^4=\beta>1$, the supremum growth rate over all wave numbers is $1/\sqrt8$. The same supremum holds if zero third moment and membership in the positive analytic four-Gaussian class are required. No admissible distribution and dispersion-root pair with these moments attains this ceiling.

For Gaussian low moments, $\beta=3$, the Maxwellian is spectrally stable in the sense of having no roots with $\gamma>0$, whereas positive analytic laws with exactly the same moments through degree four can approach the ceiling. The finite-moment ambiguity and the classical ceiling are background mechanisms, not separate novelty claims. The quantitative contribution of (2.4) is the exact exponent and leading constant for additional tail information, including all asymmetric and oscillatory-root possibilities. Sections 11--12 give a tail-observable certificate and the corresponding sharp stretched-exponential law, with full proofs and the same positive-density realization class.

# 3. The spectral deficit and its equality case

Set


$$
c=a/k,\qquad s=\gamma/k>0,\qquad T=(V-c)/s,
$$


and define three real functions


$$
g(t)=\frac{t^2-1}{(1+t^2)^2},\qquad
 h(t)=\frac{2t}{(1+t^2)^2},\qquad
 S(t)=\frac{t^2-3}{1+t^2}.
 \tag{3.1}
$$


Taking real and imaginary parts of (1.3) yields


$$
\gamma^2=\mathbb Eg(T),\qquad \mathbb Eh(T)=0.
 \tag{3.2}
$$


Indeed $kV-\omega=\gamma(T-i)$, and the real and imaginary parts of $(T-i)^{-2}$ are $g(T)$ and $h(T)$. The identity


$$
1-8g(t)=S(t)^2
 \tag{3.3}
$$


gives the exact deficit formula


$$
\delta:=1-8\gamma^2=\mathbb ES(T)^2\ge0.
 \tag{3.4}
$$


In particular $0\lt \gamma\le1/\sqrt8$, and $0\le\delta\lt 1$. Equality $\delta=0$ requires $T=\pm\sqrt3$ almost surely. Since $h(\sqrt3)=-h(-\sqrt3)\ne0$, (3.2) forces equal masses. Mean zero then forces $c=0$, and variance one forces $3s^2=1$. Thus $V=\pm1$ with equal masses and $\beta=1$. Conversely that law attains the ceiling when $\gamma=1/\sqrt8$ and $k=\sqrt{3/8}$. This is the classical cold symmetric two-stream value in total-density units. We do not assert priority for the ceiling or for its elementary distribution-free derivation.

# 4. Uniform localization without symmetry

Near the ceiling, both the real part of the phase velocity and its imaginary part are controlled uniformly over all roots.

**Lemma 4.1 (two signs carry mass).** If $\delta\le1/504$, then


$$
|c|+s\le\sqrt8.
 \tag{4.1}
$$


*Proof.* Let $G=\{1\le|T|\le\sqrt5\}$, write $G_+,G_-$ for its positive and negative parts, and let $b=\mathbb P(G^c)$. Outside $G$, $S(T)^2\ge1/9$, so $b\le9\delta$. Also $|h|\le2/3$ on the real line and $|h|\ge1/9$ on $G$; the sign of $h$ is the sign of its argument. To verify the latter bounds, the positive maximum of $h$ is $3\sqrt3/8\lt 2/3$, and on $[1,\sqrt5]$ it decreases to $\sqrt5/18>1/9$.

For $p_\pm=\mathbb P(G_\pm)$, the balance $\mathbb Eh(T)=0$ implies


$$
p_-/9\le2(p_++b)/3,\qquad
 p_+/9\le2(p_-+b)/3.
$$


As $p_++p_-=1-b$, both probabilities are at least $1/7-b$, hence at least $1/8$ if $\delta\le1/504$. For $c\ge0$, every point of $G_+$ has $|V|\ge c+s$. For $c\le0$, use $G_-$ instead. Thus
$1=\mathbb EV^2\ge(|c|+s)^2/8$, proving (4.1). $\square$

**Lemma 4.2 (centering of near-maximal roots).** If $25\delta\lt 1$, then


$$
c^2\le\frac{25\delta}{1-25\delta}.
 \tag{4.2}
$$


In particular, if $\delta\le1/504$, then $|c|\le\sqrt{50\delta}$.

*Proof.* Direct algebra gives


$$
t-8h(t)=S(t)t\frac{t^2+5}{t^2+1}.
 \tag{4.3}
$$


The last rational factor is bounded by five. Since $\mathbb Eh(T)=0$, Cauchy--Schwarz and (3.4) imply


$$
|\mathbb ET|\le5\sqrt\delta\sqrt{\mathbb ET^2}.
$$


All terms are integrable by the finite second moment. Now $\mathbb ET=-c/s$ and $\mathbb ET^2=(1+c^2)/s^2$, giving $c^2\le25\delta(1+c^2)$. This proves (4.2). Since $1-25/504>1/2$, the last assertion follows. No third-moment condition has been used. $\square$

# 5. Interpolation and the explicit converse

Define random variables


$$
Q=(V-c)^2-3s^2,\qquad R=(V-c)^2+s^2>0.
 \tag{5.1}
$$


Then $\delta=\mathbb E(Q^2/R^2)$. For $q>4$, put $\alpha=(q-4)/q$ and $\eta=4/q$. Their sum is one, and pointwise


$$
Q^2=(Q^2/R^2)^\alpha
       (Q^2R^{(q-4)/2})^\eta.
$$


Hölder's inequality with exponents $1/\alpha,1/\eta$ gives


$$
\mathbb EQ^2\le
 \delta^{(q-4)/q}
 \bigl[\mathbb E(Q^2R^{(q-4)/2})\bigr]^{4/q}.
 \tag{5.2}
$$


The integrals are finite: the second integrand grows at most like a constant multiple of $1+|V|^q$. The identity remains valid when $Q=0$, because both exponents are positive.

Write $m_3=\mathbb EV^3$. Expanding and using the three exact moments gives


$$
\mathbb EQ^2=d+4c^2+(1+c^2-3s^2)^2-4cm_3.
 \tag{5.3}
$$


Cauchy--Schwarz gives $|m_3|\le\sqrt\beta$. Consequently, when $\delta\le1/504$, Lemma 4.2 implies


$$
\mathbb EQ^2\ge d-4\sqrt{50\beta\delta}.
 \tag{5.4}
$$


In the subclass $m_3=0$, (5.3) instead yields $\mathbb EQ^2\ge d$ without an error term.

Under the same near-ceiling condition, (4.1) gives


$$
|Q|\le(|V|+\sqrt{24})^2,\qquad
 R\le(|V|+\sqrt8)^2.
$$


For example, $c^2+3s^2\le24$ and $2|c|\le2\sqrt{24}$ prove the first inequality by expansion. As $q-4>0$, it follows from Minkowski's inequality that


$$
\begin{split}
 \mathbb E(Q^2R^{(q-4)/2})
 &\le\mathbb E(|V|+\sqrt{24})^q\\
 &\le(M^{1/q}+\sqrt{24})^q.
\end{split}\tag{5.5}
$$


*Proof of Theorem 2.1.* Fix $0\lt \vartheta\lt 1$. If either
$\delta>1/504$ or $\delta>\vartheta^2d^2/(800\beta)$, the corresponding entry of (2.1) already gives (2.2). Otherwise (5.4) gives $\mathbb EQ^2\ge(1-\vartheta)d$. Insert this and (5.5) in (5.2), then raise to the positive power $q/(q-4)$. The result is the third entry of (2.1). With $m_3=0$, the same argument uses $d$ directly and does not require the middle threshold, proving the root-level form of (2.3).

Every permitted root thus satisfies $\gamma^2\le(1-B)/8$, where $0\lt B\le1/504$. Zero satisfies the same inequality. Taking the supremum proves the extremal assertion without assuming a maximizing root or law. $\square$

For fixed $\vartheta$, multiply (2.1) by $M^{4/(q-4)}$. The first two entries tend to infinity; the third tends to $[(1-\vartheta)d]^{q/(q-4)}$. Taking the lower limit and then $\vartheta\downarrow0$ proves


$$
\liminf_{M\to\infty}
 M^{4/(q-4)}\Delta_{\beta,q}(M)
 \ge d^{q/(q-4)}.
 \tag{5.6}
$$


Class inclusion gives the same lower bound for $\Delta^0$ and $\Delta^{\mathcal G}$. This is the portion of the theorem that must cover all oscillatory roots; symmetric examples alone would not establish it.

# 6. Two-shell laws and direct construction of growing modes

Let $r>\beta$, put $t=r-1>d$, and set


$$
x=1-\frac d t\in(0,1),\qquad
 \varepsilon=\frac d{t^2+d}\in(0,1).
 \tag{6.1}
$$


Let $Y_r$ have mass $(1-\varepsilon)/2$ at each of $\pm\sqrt x$, and mass $\varepsilon/2$ at each of $\pm\sqrt r$. Its odd moments vanish. Direct substitution proves


$$
\mathbb EY_r^2=1,\qquad \mathbb EY_r^4=\beta.
 \tag{6.2}
$$


For every fixed $q>4$,


$$
\begin{split}
 M_q(r)&=(1-\varepsilon)x^{q/2}+\varepsilon r^{q/2},\\
 M_q(r)&\sim d\,r^{(q-4)/2},\qquad
 \varepsilon\sim d\,r^{-2}.
\end{split}\tag{6.3}
$$


Here and below $A\sim B$ means $A/B\to1$. The tail carries asymptotically all the excess fourth moment $d$, although its probability tends to zero.

For any even probability law $\mu$ and any $s>0$, define


$$
H_\mu(s)=\mathbb E\,g(V/s)
 =\mathbb E\frac{s^2(V^2-s^2)}{(V^2+s^2)^2}.
 \tag{6.4}
$$


**Lemma 6.1 (direct root construction).** If $H_\mu(s)>0$, set
$\gamma=\sqrt{H_\mu(s)}$, $k=\gamma/s$, and $\omega=i\gamma$. Then (1.3) holds.

*Proof.* Oddness of $h$ and evenness of the law give $\mathbb Eh(V/s)=0$. The real part of the right side of (1.3) equals $H_\mu(s)/\gamma^2=1$. Both $\gamma$ and $k$ are strictly positive. $\square$

Apply the lemma with $s^2=x/3$. The two inner atoms have $V/s=\pm\sqrt3$, so


$$
H_{Y_r}(s)=\frac{1-\varepsilon}{8}
       +\varepsilon g\left(\sqrt{3r/x}\right)>0.
 \tag{6.5}
$$


The strict positivity follows because $3r/x>3>1$. The associated deficit is exactly


$$
\delta_r=\varepsilon
   \left(\frac{3r/x-3}{1+3r/x}\right)^2\sim\varepsilon.
 \tag{6.6}
$$


Consequently


$$
M_q(r)^{4/(q-4)}\delta_r\longrightarrow d^{q/(q-4)}.
 \tag{6.7}
$$


This proves sharpness along an atomic family. The next section proves the stronger positive-density conclusion and also closes the quantifier over every sufficiently large budget, rather than a selected subsequence.

# 7. Exact moments in strictly positive analytic equilibria

For $r$ sufficiently large, let


$$
\sigma=r^{-3},\quad u=1-\sigma^2,\quad
 \widetilde\beta=
 \frac{\beta-6\sigma^2+3\sigma^4}{u^2}.
 \tag{7.1}
$$


These functions are continuous for $r>1$, $u\to1$, and $\widetilde\beta\to\beta>1$. Therefore there exists one finite $r_0>1$ such that, for all $r\ge r_0$, $u>0$ and $r>\widetilde\beta>1$. Increase $r_0$ whenever an additional eventual inequality below is needed; only finitely many such enlargements are made. No choice of $r_0$ depends on the budget $M$.

Define $Y_r$ by (6.1) using $\widetilde d=\widetilde\beta-1$ in place of $d$. To avoid ambiguity, write the resulting inner squared radius and outer weight as $x_r,\varepsilon_r$. Let $Z$ be an independent standard Gaussian and set


$$
V_r=\sqrt u\,Y_r+\sigma Z.
 \tag{7.2}
$$


Its density is the sum of four Gaussian components of common variance $\sigma^2>0$, centered at $\pm\sqrt{u x_r}$ and $\pm\sqrt{u r}$, with positive symmetric weights. It is even, strictly positive, real analytic, and Schwartz. Independence, Gaussian moments, and (6.2) give exactly


$$
\begin{split}
 \mathbb EV_r&=\mathbb EV_r^3=0,\\
 \mathbb EV_r^2&=u+\sigma^2=1,\\
 \mathbb EV_r^4&=u^2\widetilde\beta+6u\sigma^2+3\sigma^4
 =\beta.
\end{split}\tag{7.3}
$$


These are exact equalities, not limiting or fitted moment constraints.

Choose $s_r^2=u x_r/3$. Then $s_r^2\to1/3$. Without the Gaussian term, scaling cancels from the ratio $\sqrt u Y_r/s_r$, and (6.6) gives an atomic deficit asymptotic to $d r^{-2}$.

To control smoothing uniformly over the far-away component means, differentiate (3.1):


$$
g''(t)=\frac{6(t^4-6t^2+1)}{(1+t^2)^4}.
 \tag{7.4}
$$


The polynomial identity


$$
(1+t^2)^4-(t^4-6t^2+1)^2
 =16t^2(t^2-1)^2\ge0
$$


implies $|g''(t)|\le6$ for all real $t$. Thus $\psi_s(v)=g(v/s)$ satisfies $\|\psi_s''\|_\infty\le6/s^2$. Taylor's theorem with its global second-derivative remainder, followed by $\mathbb EZ=0$ and $\mathbb EZ^2=1$, yields for every real component mean $m$


$$
\left|\mathbb E\psi_s(m+\sigma Z)-\psi_s(m)\right|
 \le\frac{3\sigma^2}{s^2}.
 \tag{7.5}
$$


The bound is independent of $m$. Averaging it over the four means proves


$$
|H_{V_r}(s_r)-H_{\sqrt u Y_r}(s_r)|
 \le3\sigma^2/s_r^2=O(r^{-6})=o(r^{-2}).
 \tag{7.6}
$$


In particular $H_{V_r}(s_r)\to1/8>0$. Lemma 6.1 therefore supplies an actual growing mode for every $r\ge r_0$, after one final enlargement of $r_0$, and


$$
\delta_r^{\mathcal G}:=1-8H_{V_r}(s_r)
 \sim d r^{-2}.
 \tag{7.7}
$$


Let $F_q(r)=\mathbb E|V_r|^q$. By the reverse and forward triangle inequalities in $L^q$,


$$
\left|F_q(r)^{1/q}-\sqrt u\,
        (\mathbb E|Y_r|^q)^{1/q}\right|
 \le\sigma(\mathbb E|Z|^q)^{1/q}.
 \tag{7.8}
$$


The right side tends to zero, while $\mathbb E|Y_r|^q\sim d r^{(q-4)/2}\to\infty$. Hence


$$
F_q(r)\sim d r^{(q-4)/2},\qquad
 F_q(r)^{4/(q-4)}\delta_r^{\mathcal G}
 \longrightarrow d^{q/(q-4)}.
 \tag{7.9}
$$


It remains to pass from this family to every large $M$. The function $F_q$ is continuous on $[r_0,\infty)$. On any compact $r$-interval the four means, variances, and weights are continuous and bounded; their Gaussian expectations are dominated by a fixed multiple of $1+|Z|^q$. Dominated convergence therefore proves the assertion. It is also unbounded by (7.9). For every $M\ge F_q(r_0)$, choose $R\ge r_0$ with $F_q(R)\ge M$; the intermediate value theorem on $[r_0,R]$ gives some $r_M$ with $F_q(r_M)=M$. Moreover any such choice satisfies $r_M\to\infty$ as $M\to\infty$, since a continuous function is bounded on every compact interval. No monotonicity of $F_q$ is needed.

The constructed law is admissible at budget $M$, so


$$
\Delta^{\mathcal G}_{\beta,q}(M)
 \le\delta_{r_M}^{\mathcal G}.
$$


Together with (7.9), this proves the upper limit in (2.4). The lower limit (5.6) and
$\Delta\le\Delta^0\le\Delta^{\mathcal G}$ prove Theorem 2.2. Corollary 2.3 follows from the same sequence, the universal ceiling, and its equality case. $\square$

# 8. A sixth-moment example and a stable reference distribution

The case $q=6$ gives


$$
\Delta_{\beta,6}(M)\sim\frac{(\beta-1)^3}{M^2}.
 \tag{8.1}
$$


For the two-shell family, elementary substitution gives an explicit sixth moment,


$$
M_6(r)=3\beta-2+d t-\frac{d^2}{t},\qquad t=r-1>d.
 \tag{8.2}
$$


It increases from $\beta^2$ to infinity. For $M>\beta^2$,


$$
t=\frac{M-(3\beta-2)+
 \sqrt{[M-(3\beta-2)]^2+4d^3}}{2d}.
 \tag{8.3}
$$


At $\beta=3$, formula (8.1) reads $M^2\Delta\to8$. The explicit atomic construction gives growth rates about $0.3410648764$, $0.3514069020$, and $0.3533988760$ at budgets $15,30,100$, respectively. These are attained rates in a specific construction; they are not asserted to equal the finite-budget supremum.

The standard Gaussian $\phi(v)=(2\pi)^{-1/2}e^{-v^2/2}$ satisfies $\mathbb EV=\mathbb EV^3=0$, $\mathbb EV^2=1$, $\mathbb EV^4=3$, and has no upper-half-plane roots. A short verification is included for completeness. If $z=c+is$, $s>0$, the imaginary part of the first expression in (1.2) requires


$$
\int_{\mathbb R}\frac{\phi'(v)}{(v-c)^2+s^2}\,dv=0.
$$


Pairing $v$ and $-v$ for $v>0$, the integrand becomes
$\phi'(v)[((v-c)^2+s^2)^{-1}-((v+c)^2+s^2)^{-1}]$.
For $c>0$ the bracket is strictly positive and $\phi'(v)\lt 0$, so the integral is strictly negative; for $c\lt 0$ it is strictly positive. Thus $c=0$. But then the real part in (1.2) is
$\int v\phi'(v)/(v^2+s^2)\,dv\lt 0$, contradicting $k^2>0$.

The familiar four-point Gauss--Hermite law has squared nodes $3\pm\sqrt6$ and outer mass $(1-\sqrt{2/3})/2$. Its moments through degree seven equal those of the standard Gaussian. Gaussian smoothing $\sqrt{1-\sigma^2}Y+\sigma Z$ preserves those moments by the binomial formula and independence. This classical example is included only as a reproducible illustration, not as a new Gaussian moment-count theorem. Its limiting rate from (6.5) is $\sqrt{(39\sqrt6-49)/400}$. The accompanying exact rational certificate and bound (7.5) prove that $\sigma=10^{-3}$ gives a positive analytic equilibrium with $\gamma>0.34$ and the same moments through degree seven as the stable Gaussian.

# 9. Relation to prior work and interpretation

The distributional dependence of electrostatic instability is classical [P60,D60]. Moment closure is not a theorem that every density with the same moments has the same spectrum. Hammett--Perkins [HP90] constructed fluid closures reproducing kinetic response within their stated regime. Boccelli et al. [B25] analyze a fourth-order maximum-entropy model and its reconstructed velocity distributions, including closure-dependent stability behavior. We do not challenge those papers' results within their stated models. Here the admissible set contains *every* probability law satisfying (1.4), and the quantity is the worst root over that entire set.

Hagstrom--Morrison [HM10] establish structural-instability phenomena for Vlasov--Poisson in specified weak function-space settings. Our construction makes no claim of closeness to a Maxwellian in those norms: sharing finitely many moments is weaker than controlling the velocity profile or its derivatives. Junk [J00] analyzes reduced moment problems, including loss of highest-moment information through mass moving to large velocities. That mechanism is inherited. The present contribution is its exact coupling to the fastest admissible dispersion growth, with the uniform converse (2.2) and the matching constant (2.4).

Helander--Plunk [HPl21] provide rigorous gyrokinetic growth bounds using free-energy structure, for a substantially different and physically broader magnetized setting. Their work is a technically relevant comparison for universal plasma-growth inequalities, not a theorem extended or improved here. Our result instead quantifies the additional information needed to certify a distance from a particular electrostatic spectral ceiling. Recent moment-based control and assimilation papers [LWC25,LYSS26] further motivate the importance of knowing what moment data do and do not determine; neither numerical control success nor moment agreement is used as a proof of (2.4).

The precise question was formulated here from these sources. It is not attributed to an author-stated open conjecture. Targeted literature searches did not locate the full fixed-$\beta,q$ tail-budget law with its all-root sharp constant; this is limited novelty evidence, not certification of global priority. Classical inequalities, Gaussian quadrature, the two-stream ceiling, and simple moment nonuniqueness are not counted as independent new results.

The source-access scope is limited: for [P60] and [D60] we verified publisher metadata and the available original abstract; for [B25] we read official indexed body passages and institutional metadata but did not acquire the publisher PDF. Author or publisher full-text versions were available for [HP90,J00,HM10,HPl21,LWC25,LYSS26], with the specific sections inspected recorded in the source audit. No proof here depends on an unverified theorem from an unavailable full text.

There are several material limitations. The wave number is optimized, rather than fixed in advance. The extremizing family has increasingly narrow peaks and escaping weak tails, so there is no uniform derivative or thermal-width constraint. A strict growth-rate bound below $1/\sqrt8$ does not establish spectral stability, which would require exclusion of *all* positive growth. There are no collisions, magnetic geometry, nonlinear evolution estimates, laboratory measurements, or reactor predictions in this model.

# 10. Reproducibility and status of the evidence

The analytic proofs above establish the claims. The accompanying Python program independently checks 37 symbolic or rational identities and certificates, reports 63 asymptotic parameter samples and a 13-row sixth-moment table, evaluates three positive four-Gaussian examples by 65-digit quadrature, and examines 24 asymmetric finite-atom/wave-number scenarios. Those latter computations refine 66 upper-half-plane roots and report no unresolved candidate in that finite diagnostic set. They neither enumerate all admissible laws nor replace the all-root proof in Sections 3--5.

For Gaussian component widths $0.001,0.01,0.03$, the seven-moment illustration has computed rates approximately $0.3410641979,0.3409969203,0.3404455639$; reported dispersion residuals are at most $2.4\times10^{-66}$. The separate certificate $\gamma>0.34$ at width $0.001$ is exact and does not rely on floating-point residuals. The code, parameter definitions, CSV values, figures, and execution record are supplied with the research package.

The additional stretched-exponential reproduction checks five symbolic identities and 189 rational parameter rows, and evaluates six representative cases by 75-digit quadrature. Those finite diagnostics support the construction but do not establish its universal quantifiers.

This work has not undergone external peer review. The proofs are ordinary mathematical arguments; no Lean implementation or machine-checked theorem is claimed.

# 11. A common certificate for other tail observables

The preceding argument can be used with a tail observable that is not a power. Let $W:\mathbb R\to[1,\infty)$ be a finite-valued measurable function, and define its power envelope


$$
C_W(q)=\sup_{v\in\mathbb R}\frac{|v|^q}{W(v)},\qquad
 \mathcal Q_W=\{q>4:C_W(q)\lt \infty\}.
 \tag{11.1}
$$


Use the same mean, variance, fourth moment and dispersion equation as before, but replace the absolute-moment constraint by $\mathbb EW(V)\le M$. Define $\Gamma_{\beta,W}(M)$ and $\Delta_{\beta,W}(M)$ by (1.5) with this class. If $\mathcal Q_W$ is empty, the certificate below is interpreted as zero.

**Proposition 11.1 (tail-observable certificate).** If $q\in\mathcal Q_W$ and $0\lt \vartheta\lt 1$, then


$$
\Delta_{\beta,W}(M)
 \ge B_{\beta,q}\bigl(MC_W(q);\vartheta\bigr).
 \tag{11.2}
$$


One may take the supremum of the right side over all such $q,\vartheta$. For the zero-third-moment class, the corresponding right side is (2.3) with budget $MC_W(q)$.

*Proof.* The pointwise inequality $|v|^q\le C_W(q)W(v)$ gives $\mathbb E|V|^q\le MC_W(q)$. Apply Theorem 2.1 to every permitted root and then take the supremum as in Section 5. Each certificate is bounded above by $1/504$, so the supremum of the certificates is finite and remains a lower bound for $\Delta$. No probability law or root is selected in optimizing this scalar certificate. $\square$

The envelope step is a direct consequence of the proved moment inequality and a pointwise bound. We do not claim a new general theory of Orlicz spaces or sharpness for arbitrary $W$. Its purpose is to make explicit which parts of the all-root argument are independent of the form of the tail information. In the next section, optimizing the moment order gives a second sharp asymptotic regime that cannot be obtained by holding $q$ fixed in (2.4).

# 12. Sharp stretched-exponential tail costs

Fix $\beta>1$, $\lambda>0$, and $0\lt p\le2$, independently of $M$. Set


$$
W_{\lambda,p}(v)=\exp(\lambda|v|^p),
 \qquad \mathbb E\exp(\lambda|V|^p)\le M.
 \tag{12.1}
$$


Let $\Gamma^{\exp,\mathcal C}_{\beta,\lambda,p}(M)$ and $\Delta^{\exp,\mathcal C}_{\beta,\lambda,p}(M)$ denote the analogues of (1.5), again for the full class, its zero-third-moment subclass, and the even positive four-Gaussian subclass. These sets may be empty for small budgets; zero remains included in every growth supremum.

**Theorem 12.1 (sharp stretched-exponential law).** For each of these three classes,


$$
\boxed{\displaystyle
 \lim_{M\to\infty}(\log M)^{4/p}
 \Delta^{\exp,\mathcal C}_{\beta,\lambda,p}(M)
 = (\beta-1)\lambda^{4/p}.}
 \tag{12.2}
$$


The converse holds for arbitrary skewness and all unstable complex roots. The matching equilibria have exact low moments and strictly positive real-analytic four-Gaussian densities. In particular, a quadratic exponential budget gives


$$
(\log M)^2\Delta^{\exp}_{\beta,\lambda,2}(M)
 \longrightarrow (\beta-1)\lambda^2.
 \tag{12.3}
$$


The interval $0\lt p\le2$ is material to the four-Gaussian attainability assertion. A nondegenerate Gaussian component has infinite expectation of $\exp(\lambda|V|^p)$ when $p>2$, so this density class cannot establish a corresponding statement beyond the stated interval.

## 12.1 All-root converse from an increasing moment order

For any $q>0$, elementary maximization of $x^q e^{-\lambda x^p}$ on $x\ge0$ gives


$$
C_{W_{\lambda,p}}(q)
 =\left(\frac{q}{e\lambda p}\right)^{q/p}.
 \tag{12.4}
$$


Indeed the maximum is at $x^p=q/(\lambda p)$; the value at zero is zero and the function tends to zero at infinity. Thus a law satisfying (12.1) has


$$
(\mathbb E|V|^q)^{1/q}
 \le M^{1/q}\left(\frac{q}{e\lambda p}\right)^{1/p}.
$$


Let $L=\log M$ and take $q=pL$, for $M>e^{4/p}$. The right side then equals $(L/\lambda)^{1/p}$. Although Theorem 2.2 concerned fixed $q$, the finite inequality Theorem 2.1 is valid separately for every real $q>4$, with the same localization constants. It is that finite inequality, not an interchange with its fixed-order asymptotic limit, that is used here. For every fixed $0\lt \vartheta\lt 1$, it gives the explicit estimate


$$
\Delta^{\exp}_{\beta,\lambda,p}(M)\ge
 \min\left\{\frac1{504},\frac{\vartheta^2d^2}{800\beta},
 \frac{[(1-\vartheta)d]^{pL/(pL-4)}}
 {((L/\lambda)^{1/p}+\sqrt{24})^{4pL/(pL-4)}}\right\}.
 \tag{12.5}
$$


The first two entries, multiplied by $L^{4/p}$, tend to infinity. The logarithm of the scaled third entry equals


$$
\begin{split}
 &\frac{pL}{pL-4}\log[(1-\vartheta)d]
 +\frac4p\log L\\
 &\quad-\frac{4pL}{pL-4}
 \left[\frac1p(\log L-\log\lambda)
 +\log\{1+\sqrt{24}(\lambda/L)^{1/p}\}\right].
\end{split}
$$


Since $\log L/L\to0$, this converges to
$\log[(1-\vartheta)d]+(4/p)\log\lambda$.
Taking the lower limit in (12.5), and then $\vartheta\downarrow0$, proves


$$
\liminf_{M\to\infty}L^{4/p}
 \Delta^{\exp}_{\beta,\lambda,p}(M)
 \ge d\lambda^{4/p}.
 \tag{12.6}
$$


The same converse also holds for any $p>2$ in the full measure class, but no matching four-Gaussian assertion is made there.

## 12.2 Positive analytic matching equilibria

Use exactly the family $V_r$ from Section 7. Its exact low moments and root deficit (7.7) hold independently of a tail budget. For each sufficiently large $M$, choose


$$
r=(L/\lambda)^{2/p},\qquad \sigma=r^{-3},\qquad u=1-\sigma^2.
 \tag{12.7}
$$


This choice is continuous in $M$, tends to infinity, and eventually exceeds every lower threshold used in Section 7. We verify (12.1) directly for every such $M$; an intermediate-value selection is unnecessary here.

Let $m\ne0$ be one of the four component means. Concavity of $x\mapsto x^{p/2}$ on $[0,\infty)$, applied at the positive point $m^2$, yields for every real $z$


$$
|m+\sigma z|^p\le
 |m|^p+p|m|^{p-2}m\sigma z
 +\frac p2|m|^{p-2}\sigma^2z^2.
 \tag{12.8}
$$


This argument is valid even for $0\lt p\lt 1$: the tangent is taken at $m^2>0$, not at zero, and all component means are eventually bounded away from zero. Define


$$
A_m=\lambda p|m|^{p-2}m\sigma,\qquad
 B_m=\frac{\lambda p}{2}|m|^{p-2}\sigma^2.
$$


For a standard Gaussian $Z$, completing the square gives, whenever $2B\lt 1$,


$$
\mathbb E e^{AZ+BZ^2}
 =\frac1{\sqrt{1-2B}}
   \exp\left(\frac{A^2}{2(1-2B)}\right).
 \tag{12.9}
$$


The Gaussian density times the exponential has negative quadratic coefficient $-(1-2B)/2$, so the integral is finite and the normalization in (12.9) follows by translation and rescaling of the Gaussian integral. Combining (12.8) and (12.9) gives


$$
\mathbb E e^{\lambda|m+\sigma Z|^p}
 \le e^{\lambda|m|^p}
 \frac{\exp\{A_m^2/[2(1-2B_m)]\}}{\sqrt{1-2B_m}}.
 \tag{12.10}
$$


For the inner means, $|m|=\sqrt{u x_r}\to1$, so $A_m^2=O(r^{-6})$ and $B_m=O(r^{-6})$. For the outer means, $|m|=\sqrt{ur}$, hence


$$
A_m^2=O(r^{p-7}),\qquad B_m=O(r^{p/2-7}).
$$


For every fixed $0\lt p\le2$, both quantities tend to zero. The condition $2B_m\lt 1$ therefore holds for all four components and all sufficiently large $r$, and the last factor of (12.10) is $1+o(1)$. The inner contribution stays bounded. For the outer component,


$$
\lambda|m|^p=\lambda u^{p/2}r^{p/2}
 \le\lambda r^{p/2}=L.
$$


Using its total weight $\varepsilon_r\sim d r^{-2}$, we obtain


$$
\mathbb E e^{\lambda|V_r|^p}
 \le O(1)+\varepsilon_r M(1+o(1)),
 \qquad
 \frac{\mathbb E e^{\lambda|V_r|^p}}M\longrightarrow0.
 \tag{12.11}
$$


Thus these laws satisfy the budget for every sufficiently large $M$. They need not exhaust it. Their constructed normal modes satisfy


$$
L^{4/p}\delta_r^{\mathcal G}
 \sim L^{4/p}d r^{-2}=d\lambda^{4/p}.
$$


Admissibility gives the corresponding upper limit for $\Delta^{\exp,\mathcal G}$. Combining with (12.6) and class inclusion proves Theorem 12.1. $\square$

## 12.3 Information costs and the boundary of the conclusion

Polynomial and stretched-exponential budgets quantify two different costs of allowing almost maximal growth. A tail with probability of order $d/r^2$ at squared speed of order $r$ carries the fixed excess fourth moment. A power observable charges order $d r^{(q-4)/2}$, while the logarithm of a stretched-exponential observable charges order $\lambda r^{p/2}$. The all-root converses prove that asymmetric or oscillatory configurations cannot improve the leading constants achieved by the positive analytic symmetric construction.

Equivalently, at the level of the proved asymptotic scales, a target deficit $\delta\downarrow0$ has polynomial budget scale
$d^{q/4}\delta^{-(q-4)/4}$, whereas its stretched-exponential budget has logarithmic scale
$\lambda d^{p/4}\delta^{-p/4}$. These are algebraic restatements of (2.4) and (12.2), not finite-deficit equalities or exact budget optimizers. In particular, an exponential tail assumption changes the sharp approach to the ceiling from a power of the budget to a power of its logarithm.

The result gives a necessary information cost and a matching existence construction in this model. It is not a control algorithm, a criterion for eliminating instability, a uniform bound under fixed peak width, or a proof that a measured plasma can realize the extreme family. All parameters $\beta,\lambda,p$ are fixed in the limits; no joint parameter limit is asserted.


# References

[P60] O. Penrose. *Electrostatic Instabilities of a Uniform Non-Maxwellian Plasma*. Physics of Fluids **3**, 258--265 (1960). DOI: [10.1063/1.1706024](https://doi.org/10.1063/1.1706024).

[D60] J. M. Dawson. *Plasma Oscillations of a Large Number of Electron Beams*. Physical Review **118**, 381 (1960). DOI: [10.1103/PhysRev.118.381](https://doi.org/10.1103/PhysRev.118.381).

[HP90] G. W. Hammett and F. W. Perkins. *Fluid moment models for Landau damping with application to the ion-temperature-gradient instability*. Physical Review Letters **64**, 3019--3022 (1990). DOI: [10.1103/PhysRevLett.64.3019](https://doi.org/10.1103/PhysRevLett.64.3019).

[J00] M. Junk. *Maximum Entropy for Reduced Moment Problems*. Mathematical Models and Methods in Applied Sciences **10**, 1001--1025 (2000). DOI: [10.1142/S0218202500000513](https://doi.org/10.1142/S0218202500000513).

[HM10] G. I. Hagstrom and P. J. Morrison. *On Krein-Like Theorems for Noncanonical Hamiltonian Systems with Continuous Spectra: Application to Vlasov-Poisson*. Transport Theory and Statistical Physics **39**, 466--501 (volume year 2010; published online 2011). DOI: [10.1080/00411450.2011.566484](https://doi.org/10.1080/00411450.2011.566484).

[HPl21] P. Helander and G. G. Plunk. *Upper Bounds on Gyrokinetic Instabilities in Magnetized Plasmas*. Physical Review Letters **127**, 155001 (2021). DOI: [10.1103/PhysRevLett.127.155001](https://doi.org/10.1103/PhysRevLett.127.155001).

[B25] S. Boccelli, R.-P. Wilhelm, J. G. McDonald, and M. Torrilhon. *Electrostatic waves in the maximum-entropy fluid model: Longitudinal electron modes*. Physics of Plasmas **32**, 112102 (2025). DOI: [10.1063/5.0250501](https://doi.org/10.1063/5.0250501).

[LWC25] J. Lu, L. Wang, and J. Calder. *Controlling instability in the Vlasov-Poisson system through moment-based optimization*. arXiv:[2508.18412v1](https://arxiv.org/abs/2508.18412v1) (2025), preprint.

[LYSS26] L. Lyu, X. Yu, D. Schneidinger, and H. Schaeffer. *Wasserstein Moment Nudging for Vlasov-Poisson Data Assimilation*. arXiv:[2608.21725v1](https://arxiv.org/abs/2608.21725v1) (2026), preprint.
