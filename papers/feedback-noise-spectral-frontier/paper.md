# Exact stationary-noise limits with a fixed complete spectrum

## Prescribed static gain, a whole-matrix norm budget, and uniform response realization

Research manuscript · 30 November 2026


### Abstract

Consider a finite real linear system whose every state eigenvalue equals \(-1\), whose input and output occupy the same coordinate, and whose every state receives independent unit white noise. We determine the infimum of its stationary output variance under a bound \(M\) on the Euclidean operator norm of the entire drift matrix. For every \(M>1\) and every prescribed finite real static gain \(\chi\), the infimum is exactly \(1/(2M)\); no finite-dimensional system attains it. At \(M=1\), only gain one is feasible and the variance is \(1/2\). The proof uses a classical compressed-shift matrix family, but requires a full-row frequency-energy limit and a separate gain correction with vanishing added variance. An explicit polynomial concentration argument controls every internal noise input, including the apparent resolvent singularities where an auxiliary parameter crosses the unit circle. A second, rational construction gives uniform two-sided bounds of order \(N^{-1}+M^{-1}\) when dimension is at most \(N\) and gain is one. Finally, a response-preserving realization theorem supplies nonasymptotic norm and noise bounds for any prescribed multiset of negative real state poles. It yields uniform bounds for every full prescribed spectrum in \([-2,-1/2]\), without a pole-separation assumption. These results concern unrestricted finite real realizations in fixed numerical coordinates. They do not impose topology, sign, precision, internal-variance or actual-settling constraints, and the dimension required for sharp approximation is not optimized.

## 1. Problem, results, and relation to previous work

Let \(A\in\mathbb R^{n\times n}\) be Hurwitz, \(e=e_1\), and consider
\[
dX=(AX+eu)\,dt+dW.
\]
The stationary covariance, output variance and collocated static gain are
\[
\Sigma_A=\int_0^\infty e^{At}e^{A^Tt}\,dt,\qquad
V(A)=e^T\Sigma_Ae,\qquad
G(A)=-e^TA^{-1}e.                                      \tag{1.1}
\]
Thus \(A\Sigma_A+\Sigma_AA^T=-I_n\). The diffusion is the numerical identity matrix of the final system. Choosing a different nonorthogonal realization does not transform that physical diffusion.

For \(M>0\) and \(\chi\in\mathbb R\), define
\[
\Psi_\chi(M)=\inf_{\substack{n\ge1,\ A\in\mathbb R^{n\times n}\\
 \det(sI-A)=(s+1)^n,\ G(A)=\chi,\ \|A\|_2\le M}}V(A),   \tag{1.2}
\]
with infimum \(+\infty\) for an empty class. Write \(\Psi(M)=\Psi_1(M)\), and let \(\Psi_{\le N}(M)\) denote the gain-one infimum with the additional condition \(1\le n\le N\). Fixing the complete characteristic polynomial is stronger than fixing only the slowest spectral decay. It does allow cancellation of state poles in a scalar transfer function.

**Theorem 1.1 (exact frontier).** For every fixed \(M>1\) and every fixed finite real \(\chi\),
\[
\boxed{\Psi_\chi(M)=\frac1{2M}.}                         \tag{1.3}
\]
No finite admissible matrix attains this infimum. At \(M=1\), every feasible matrix is \(-I_n\); hence only \(\chi=1\) is feasible, with variance \(1/2\). At \(M\lt 1\), every class is empty.

**Theorem 1.2 (simultaneous finite budgets).** For every integer \(N\ge1\) and real \(M\ge1\),
\[
\boxed{
\max\left\{\frac1{N+1},\frac1{2M}\right\}
\le\Psi_{\le N}(M)\le
\min\left\{\frac12,\,
24\max\left\{\frac1N,\frac1M\right\}\right\}.}            \tag{1.4}
\]
The finite-budget minimum is attained. In particular, constants independent of \(N,M\) give \(\Psi_{\le N}(M)=\Theta(N^{-1}+M^{-1})\). This theorem does not give the sharp finite-\(N\) curve.

Theorem 8.2 below gives a nonasymptotic realization theorem preserving an entire scalar response and every prescribed negative real state pole. Corollary 9.1 makes the resulting bounds uniform over arbitrary full decay-rate lists in \([1/2,2]\). No pole-spacing condition is needed.

### 1.1. The precise continuation

The earlier manuscript [P0] obtained exact source-noise optima at a fixed finite spectrum, a fixed-data \(M^{-2}\) internal-noise penalty, and a separate dimension-uniform noise/settling construction whose bulk poles moved with \(M\). Those statements do not determine (1.2), because every state pole in (1.2) remains exactly \(-1\). The present paper resolves that specific missing optimization problem. All claims and proofs of [P0] remain available in its unchanged version. This is a self-contained continuation, with the needed source-energy and two-moment facts proved below.

The extension proceeds in two substantive steps. The rational derivative-chain construction in Section 7 first supplies a uniform order law without using a fixed-dimension remainder. Sections 3–6 then sharpen the result to the exact all-budget frontier and arbitrary prescribed gain. Section 8 gives a separate uniform realization principle and Section 9 removes dependence on repeated poles for the order law. The two constructions serve different purposes: the sharp sequence optimizes the limiting constant; the rational chain gives a transparent finite-dimension budget.

### 1.2. Established tools and the contribution being compared

Realization-dependent internal-noise optimization, Gramian methods and similarity norm reduction are established subjects [R1, R2]. The compressed-shift matrices used in Section 3 are classical model matrices: the repeated-eigenvalue specialization of Szehr's Proposition 3.5 gives exactly the contraction used here [R3]. We do not claim that family, its spectrum or its contraction property as new. Exponential-space derivative/evaluation inequalities and triangular orthogonal realizations also have a substantial prior literature [R4, R5]; our elementary proofs retain explicit constants for the present construction.

Nonnormal amplification in systems with noise at every coordinate is established in memory models [R6, R7], and directional suppression of covariance appears in low-rank recurrent-network analysis [R8]. A comparison with noise/convergence limits in momentum algorithms [R9] must respect their fixed algorithmic structure and discrete-time spectral convergence metric. This paper does not claim to include that structured class or replace its bounds.

The result proved here is the joint constrained infimum in (1.2): the exact whole-matrix budget, every state pole, every independent noise input and a prescribed gain at the same unit input/output coordinate hold simultaneously. A small-variance direction alone need not have the required gain. A large DC resolvent alone does not bound integrated noise. The two are joined only after proving the bounded-variance, diverging-gain construction of Section 5. For the general realization theorem, the contribution is the explicit uniform conversion while preserving an entire response; the background interpolation and derivative inequalities are not assigned independent novelty.

The literature comparison is limited to the cited material. The manuscript presents written proofs; external peer review and completed Lean verification are not claimed.

## 2. Universal lower bound, boundary, and nonattainment

**Lemma 2.1 (energy lower bound).** If \(A\) is Hurwitz and \(\|A\|_2\le M\), then every unit vector \(q\) satisfies
\[
\int_0^\infty\|q^Te^{At}\|_2^2\,dt\ge\frac1{2M}.         \tag{2.1}
\]

**Proof.** Put \(x(t)=e^{A^Tt}q\). Then
\[
\frac{d}{dt}\|x(t)\|^2
 =2\langle x(t),A^Tx(t)\rangle\ge-2M\|x(t)\|^2.
\]
Multiplication by \(e^{2Mt}\) and integration give
\(\|x(t)\|^2\ge e^{-2Mt}\). Integrating on the half-line proves (2.1). This is the usual norm/energy estimate; no new universal inequality is claimed. \(\square\)

**Lemma 2.2 (strictness and the endpoint).** Under the full unit-spectrum constraint, equality in (2.1) for any unit \(q\) is impossible when \(M>1\). If \(\|A\|_2\le1\) and every eigenvalue is \(-1\), then \(A=-I_n\).

**Proof.** Equality of the integrals forces equality of their continuous pointwise lower envelopes. Differentiation at zero then gives \(\langle q,A^Tq\rangle=-M\). Equality in Cauchy–Schwarz together with \(\|A^Tq\|\le M\) forces \(A^Tq=-Mq\). The fixed spectrum therefore forces \(M=1\).

For the endpoint, real Schur triangularization has diagonal entries \(-1\). Every column of the triangular matrix has norm at most one and already contains a diagonal entry of modulus one. Every off-diagonal entry consequently vanishes. Orthogonal similarity gives \(A=-I_n\). If \(M\lt 1\), the spectral radius one is already larger than the allowed norm. \(\square\)

## 3. A classical matrix family and its exact resolvent

Fix \(M>1\), and set
\[
r=M^{-1}\in(0,1),\qquad a=1-r^2>0.
\]
Let \(S_n\) be the lower shift, \(S_ne_j=e_{j+1}\) for \(j\lt n\) and \(S_ne_n=0\). Define
\[
T_n=(S_n-rI)(I-rS_n)^{-1},\qquad A_n=MT_n.               \tag{3.1}
\]
The inverse is the finite geometric sum \(\sum_{j=0}^{n-1}r^jS_n^j\). Formula (3.1) is the repeated-pole model contraction from [R3], used here with a direct proof of the properties needed.

**Lemma 3.1 (whole norm and complete spectrum).** For every finite \(n\),
\[
\det(sI-A_n)=(s+1)^n,\qquad \|A_n\|_2\le M.             \tag{3.2}
\]

**Proof.** The matrix is lower triangular with diagonal \(-Mr=-1\). Direct expansion gives
\[
I-T_n^TT_n
=(1-r^2)(I-rS_n^T)^{-1}
 (I-S_n^TS_n)(I-rS_n)^{-1}\succeq0.                    \tag{3.3}
\]
Here \(I-S_n^TS_n\succeq0\). Thus \(T_n\) is a contraction. The defect is generally semidefinite, not definite; the argument does not require strict norm inequality. \(\square\)

For a real vector \(q\), write
\[
V_n(q)=\int_0^\infty\|q^Te^{A_nt}\|^2dt,\qquad
G_n(q)=-q^TA_n^{-1}q.                                  \tag{3.4}
\]
These are homogeneous quadratic quantities. They describe all-node noise and the same input/output direction \(q\), respectively.

**Lemma 3.2 (resolvent polynomial).** For \(\Re s\ge0\), set
\[
\beta(s)=\frac{M+rs}{s+1}.
\]
Then
\[
(sI-A_n)^{-1}
 =\frac{I-rS_n}{s+1}\sum_{k=0}^{n-1}\beta(s)^kS_n^k.     \tag{3.5}
\]
Let \(N=n-1\), \(Q(z)=\sum_{j=0}^{N}q_jz^j\), and let
\(F(s,z)\) be the generating polynomial of the row
\(q^T(sI-A_n)^{-1}\), using indices \(0,\ldots,N\). Then
\[
F(s,z)=
\frac{(z-r)Q(z)-(\beta(s)-r)Q(\beta(s))}
     {(s+1)(z-\beta(s))}.                              \tag{3.6}
\]
The quotient denotes its polynomial extension when \(z=\beta(s)\). Equivalently,
\[
F(s,z)=\frac1{s+1}
 \left[Q(\beta)+(z-r)\frac{Q(z)-Q(\beta)}{z-\beta}\right].\tag{3.7}
\]

**Proof.** Multiply \(sI-A_n\) by \(I-rS_n\) and use \(Mr=1\), obtaining
\((s+1)I-(M+rs)S_n\). Nilpotence gives (3.5). For a row polynomial, the sum of its finite tails under \((I-\beta S_n)^{-1}\) has generating function
\((zQ(z)-\beta Q(\beta))/(z-\beta)\). Multiplication by \(I-rS_n\) subtracts the corresponding shifted tail and gives (3.6). Adding and subtracting \((z-r)Q(\beta)\) gives (3.7). All divisions are identities of polynomials after cancellation. \(\square\)

For \(s=i\omega\),
\[
\Re\beta(i\omega)=\frac{M+r\omega^2}{1+\omega^2}\ge r,
\qquad \beta(s)-r=\frac{M-r}{s+1}.                       \tag{3.8}
\]

## 4. A fast direction with the sharp full-noise limit

Set \(d=2/M=2r\), and define
\[
Q_N(z)=(1-dz)^N,\quad
c_{N,j}=(-d)^j\binom Nj,\quad
Z_N=\sum_{j=0}^N d^{2j}\binom Nj^2,\quad
u_N=\frac{c_N}{\sqrt{Z_N}}.                             \tag{4.1}
\]
The vector \(u_N\) is real and has Euclidean norm one.

**Lemma 4.1 (circle concentration).** With normalized circle measure \(d\theta/(2\pi)\),
\[
Z_N=\int_{-\pi}^{\pi}|Q_N(e^{i\theta})|^2\frac{d\theta}{2\pi}.
\]
The probability measures
\[
d\mu_N(\theta)=\frac{|Q_N(e^{i\theta})|^2}{Z_N}
                  \frac{d\theta}{2\pi}                 \tag{4.2}
\]
concentrate at \(e^{i\theta}=-1\). Moreover, for every \(0\le c\lt 1+d\) and every fixed nonnegative integer \(k\),
\[
Z_N\longrightarrow\infty,\qquad
\frac{N^kc^{2N}}{Z_N}\longrightarrow0.                  \tag{4.3}
\]

**Proof.** Polynomial Parseval proves the first identity. The continuous function \(|1-dz|\) on the circle has unique maximum \(1+d\) at \(-1\). Outside any neighborhood of that point its maximum is \(c_0\lt 1+d\). A smaller positive-length neighborhood has \(|1-dz|>c_1>c_0\). Its integral lower bound and the complementary upper bound give exponential concentration. For (4.3), choose \(c_1\) strictly between \(\max(c,1)\) and \(1+d\), and use the same positive-length lower bound \(Z_N\ge Cc_1^{2N}\). \(\square\)

**Proposition 4.2 (full variance and gain limits).** For the family (3.1),
\[
V_{N+1}(u_N)\longrightarrow\frac1{2M},\qquad
G_{N+1}(u_N)\longrightarrow\frac1M.                     \tag{4.4}
\]

**Proof.** Use the unnormalized polynomial \(Q_N\) in Lemma 3.2. Since
\[
1-d\beta(i\omega)
 =\frac{-1+i(1-2r^2)\omega}{1+i\omega},
\]
its modulus is at most one. Thus
\[
|Q_N(\beta(i\omega))|\le1                              \tag{4.5}
\]
for every \(\omega,N\).

Fix \(0\lt \eta\lt 1\), and split the circle into
\(L_\eta=\{z:\Re z\le-\eta\}\) and its complement \(C_\eta\).
On \(L_\eta\), (3.8) gives \(|z-\beta|\ge\eta+r\). Write
\[
F(s,z)=R(s,z)Q_N(z)+B(s,z)Q_N(\beta),\quad
R=\frac{z-r}{(s+1)(z-\beta)},\quad
B=-\frac{\beta-r}{(s+1)(z-\beta)}.
\]
Uniformly on that arc,
\[
|R(i\omega,z)|\le\frac{1+r}{(\eta+r)\sqrt{1+\omega^2}},
\quad
|B(i\omega,z)|\le\frac{M-r}{(\eta+r)(1+\omega^2)},        \tag{4.6}
\]
and direct cancellation yields
\[
R(s,-1)=\frac1{s+M}.                                   \tag{4.7}
\]

On \(C_\eta\), put \(c_\eta=\sqrt{1+d^2+2d\eta}\), so
\(1\lt c_\eta\lt 1+d\). The exact polynomial divided difference is
\[
\frac{(1-dz)^N-(1-d\beta)^N}{z-\beta}
=-d\sum_{j=0}^{N-1}(1-dz)^j(1-d\beta)^{N-1-j}.
\]
It has modulus at most \(dNc_\eta^{N-1}\), including at the removable point \(z=\beta\). Equations (3.7) and (4.5) therefore give
\[
|F(i\omega,z)|
 \le\frac{1+(1+r)dNc_\eta^{N-1}}{\sqrt{1+\omega^2}}
 \quad(z\in C_\eta).                                  \tag{4.8}
\]
This is essential: \(\beta(i\omega)\) crosses the unit circle, so an uncancelled bound from (3.6) would not suffice.

Each finite system is Hurwitz, so its impulse entries lie in \(L^1\cap L^2\). Fourier Plancherel on the half-line, followed by finite polynomial Parseval, gives
\[
V_{N+1}(u_N)
=\frac1{4\pi^2Z_N}
 \int_{\mathbb R}\int_{-\pi}^{\pi}
 |F(i\omega,e^{i\theta})|^2\,d\theta\,d\omega.            \tag{4.9}
\]
This is the norm of the entire row transfer, and therefore includes every independent noise input.

The complementary-arc contribution tends to zero by (4.8), (4.3), and the integrability of \((1+\omega^2)^{-1}\). On \(L_\eta\), the \(B\) term has squared integral \(O_M(Z_N^{-1})\), by (4.5)–(4.6). Its cross term tends to zero by Cauchy–Schwarz. For the \(R\) term, (4.2) concentrates at \(-1\); (4.6) supplies an integrable bound independent of \(N\). Dominated convergence and (4.7) give the limit
\[
\frac1{2\pi}\int_{\mathbb R}\frac{d\omega}{\omega^2+M^2}
=\frac1{2M}.
\]

At the single frequency \(s=0\), the same arc estimates show
\[
\left\|\frac{F(0,z)}{\sqrt{Z_N}}
       -\frac{Q_N(z)}{M\sqrt{Z_N}}\right\|_{L^2(\mathrm{circle})}
 \longrightarrow0.                                   \tag{4.10}
\]
On \(L_\eta\), this follows by concentration applied to
\(R(0,z)-1/M\), plus the vanishing \(B\) term. On \(C_\eta\), both terms vanish by (4.8) and (4.3). Taking the circle inner product with the unit polynomial \(Q_N/\sqrt{Z_N}\) gives
\[
\sum_j(u_N)_j[u_N^T(-A_{N+1})^{-1}]_j
 \longrightarrow1/M,
\]
which is the gain limit. \(\square\)

The fast direction alone usually has gain different from the desired value. The following section proves that correcting this defect has vanishing variance cost under the very same norm and full-spectrum constraints.

## 5. Diverging gain with bounded complete variance

Use another chain \(A_{L+1}\) from (3.1), with integer \(L\ge1\). Put
\[
\epsilon_L=L^{-1/4},\quad
w_L^\sigma=\epsilon_Le_1+\sigma M^{-L}e_{L+1},\quad
s_L=\epsilon_L^2+M^{-2L},\quad
z_L^\sigma=\frac{w_L^\sigma}{\sqrt{s_L}},
\qquad \sigma\in\{-1,1\}.                              \tag{5.1}
\]

**Proposition 5.1 (signed gain correction).** For each fixed \(M>1\),
\[
G_{L+1}(z_L^\sigma)
 =1+\frac{\sigma a\epsilon_L}{s_L}
 \longrightarrow \sigma\infty,                        \tag{5.2}
\]
whereas \(V_{L+1}(z_L^\sigma)\) is bounded uniformly in \(L\) and in the two signs. The bound may depend on \(M\).

**Proof.** The finite identity
\[
-A_n^{-1}=(I-rS_n)(I-MS_n)^{-1}
\]
has diagonal coefficient one and \(k\)-th lower-diagonal coefficient \(aM^k\) for \(k\ge1\). This gives (5.2), because \(s_L\sim L^{-1/2}\).

It remains to control every noise coordinate. Let \(P=\Sigma_{A_{L+1}}\). The first diagonal transfer is \(1/(s+1)\), so \(P_{11}=1/2\). By (3.5), the \(k\)-th lower-diagonal transfer coefficient is
\[
R_k(s)=\frac{(M-r)\beta(s)^{k-1}}{(s+1)^2}
\quad(k\ge1).
\]
Pairing the impulse of \(R_L\) with \(e^{-t}\), or evaluating its Laplace transform at one, gives the exact cross-covariance
\[
M^{-L}P_{1,L+1}
 =\frac a4\,\delta^{L-1},\qquad
\delta=\frac{1+r^2}{2}\in(0,1).                         \tag{5.3}
\]

Define
\[
J_j=\frac1{2\pi}\int_{\mathbb R}
 \left(\frac{1+r^4\omega^2}{1+\omega^2}\right)^j
 \frac{d\omega}{(1+\omega^2)^2},\qquad j\ge0.
\]
Summing all the last-row transfer energies gives
\[
M^{-2L}P_{L+1,L+1}
 =\frac{M^{-2L}}2+
 a^2\sum_{j=0}^{L-1}M^{-2(L-1-j)}J_j.                  \tag{5.4}
\]
Indeed \(|\beta(i\omega)/M|^2=(1+r^4\omega^2)/(1+\omega^2)\), and substitution of \(R_k\), with \(j=k-1\), gives exactly the coefficients in (5.4).

To estimate these positive integrals, substitute \(\omega=\tan\theta\):
\[
J_j=\frac1{2\pi}\int_{-\pi/2}^{\pi/2}
 [1-(1-r^4)\sin^2\theta]^j\cos^2\theta\,d\theta.
\]
For \(j\ge1\), use \(1-x\le e^{-x}\),
\(\sin|\theta|\ge2|\theta|/\pi\), and the Gaussian integral to obtain
\[
J_j\le\frac{\sqrt\pi}{4\sqrt{(1-r^4)j}}
 \le\frac{C_M}{\sqrt{j+1}},\qquad
C_M=\frac{\sqrt{2\pi}}{4\sqrt{1-r^4}}.                  \tag{5.5}
\]
For \(j=0\), direct integration gives \(J_0=1/4\lt C_M\), so the final bound holds for every \(j\ge0\).

The finite geometric convolution satisfies
\[
\sum_{j=0}^{L-1}
 \frac{M^{-2(L-1-j)}}{\sqrt{j+1}}
\le\frac{\sqrt{2/L}+M^{-(L-1)}}{1-M^{-2}}.               \tag{5.6}
\]
For clarity, on indices with \(j+1\ge L/2\) bound the denominator by \(\sqrt{L/2}\) and sum the full geometric series. On the remaining indices, the geometric exponent \(2(L-1-j)\) is at least \(L-1\); bound \(1/\sqrt{j+1}\) by one and sum the resulting tail. This argument includes both parities and \(L=1\).

Equations (5.4)–(5.6) imply
\(M^{-2L}P_{L+1,L+1}=O_M(L^{-1/2})\).
The exact variance is
\[
V_{L+1}(w_L^\sigma)
 =\frac{\epsilon_L^2}{2}
  +\frac{\sigma\epsilon_La}{2}\delta^{L-1}
  +M^{-2L}P_{L+1,L+1}.                                \tag{5.7}
\]
Divide by \(s_L\ge L^{-1/2}\). The first term is bounded, the middle term is bounded by a constant times \(L^{1/4}\delta^{L-1}\), and the last term is bounded by (5.4)–(5.6). This proves the claimed bound for both signs. In particular,
\[
\frac{V_{L+1}(z_L^\sigma)}
 {|G_{L+1}(z_L^\sigma)|}\longrightarrow0.
\]
No estimate here is asserted to be uniform as \(M\downarrow1\). \(\square\)

## 6. Exact assembly and proof of the sharp frontier

**Lemma 6.1 (orthogonal gain assembly).** Suppose two real Hurwitz matrices \(A_f,A_h\) have the same complete unit-pole constraint and norm at most \(M\). Let unit vectors \(u,z\) have respective gains \(g,h\) and complete variances \(v,t\). If a target \(\chi\) lies strictly between \(g\) and \(h\), set
\[
\theta=\frac{\chi-g}{h-g},\quad
q=(\sqrt{1-\theta}\,u,\sqrt\theta\,z),\quad
A_{\rm raw}=\operatorname{diag}(A_f,A_h).               \tag{6.1}
\]
There is a real same-coordinate system \(A\) with complete spectrum \(-1\), norm at most \(M\), gain exactly \(\chi\), diffusion \(I\), and
\[
V(A)=(1-\theta)v+\theta t.                             \tag{6.2}
\]

**Proof.** The vector \(q\) is unit, and the block-diagonal covariance and inverse give (6.2) and \(G(q)=(1-\theta)g+\theta h=\chi\). Choose a real orthogonal matrix \(U\) with \(Ue_1=q\), and put \(A=U^TA_{\rm raw}U\). A concrete choice when \(q\ne e_1\) is
\[
U=I-\frac{2ww^T}{w^Tw},\qquad w=e_1-q;
\]
when \(q=e_1\), use the identity. Orthogonal similarity preserves the norm and complete characteristic polynomial. It also preserves the diffusion exactly, \(U^TIU=I\), so no noise scaling is hidden in the coordinate choice. The first coordinate of the final system is both its input and output. \(\square\)

**Proof of Theorem 1.1.** Lemmas 2.1–2.2 give the lower bound, nonattainment and endpoint cases. Fix \(M>1,\chi\in\mathbb R\). Write
\[
g_N=G_{N+1}(u_N),\quad v_N=V_{N+1}(u_N)
\]
for the fast sequence. If \(g_N=\chi\), use that block alone, followed by an orthogonal coordinate choice. Otherwise choose the sign \(\sigma_N\) of \(\chi-g_N\). By Proposition 5.1, for sufficiently large \(L\) the corresponding gain \(h_L^{\sigma_N}\) lies beyond \(\chi\) on that side. Apply Lemma 6.1.

For fixed \(N\), as \(L\to\infty\), the mixing weight tends to zero and \(\theta V_{L+1}(z_L^{\sigma_N})\to0\). The assembled variance tends to \(v_N\). Proposition 4.2 then sends \(N\to\infty\) and gives the upper infimum \(1/(2M)\).

There is also a single explicit sequence: take \(L=N^4\). Then \(\epsilon_L=1/N\), while \(h_L^\sigma=1+\sigma aN(1+o(1))\) and the helper variances remain bounded. Since \(g_N\) converges and \(\chi\) is fixed, for every sufficiently large \(N\) either \(g_N=\chi\), or the chosen sign brackets the target. Formula (6.1) is then valid and its correction cost tends to zero. Every member is finite, and its gain can be checked by finite inverse sums. This establishes (1.3) for every fixed real gain, including zero and negative values. \(\square\)

The construction does not assert uniform dimension bounds as \(\chi\) grows with the chosen sequence or as \(M\downarrow1\). Large internal variances and small coefficients are permitted. Those extra resources would define different optimization problems.

## 7. A rational construction for simultaneous dimension and norm budgets

The sharp sequence above is designed for the limiting constant. A different finite construction proves Theorem 1.2 with a dimension linear in its norm certificate.

### 7.1. Laguerre identities and the exact source lower bound

For \(j\ge0\), define
\[
L_j(x)=\sum_{k=0}^j(-1)^k\binom jk\frac{x^k}{k!},\qquad
\phi_j(t)=\sqrt2\,e^{-t}L_j(2t).
\]
The functions \(\phi_0,\ldots,\phi_{n-1}\) form an orthonormal basis of
\(\mathcal V_n=\{e^{-t}P(t):\deg P\lt n\}\).

For completeness, the Rodrigues identity
\[
L_j(x)=\frac{e^x}{j!}
 \frac{d^j}{dx^j}\bigl(e^{-x}x^j\bigr)
\]
follows by Leibniz expansion. Integrating it \(j\) times by parts against \(L_i\), \(i\le j\), has no boundary terms: at infinity exponential decay dominates every polynomial, and at zero derivatives of \(x^j\) vanish until the required order. For \(i\lt j\) the result is zero. For \(i=j\), the leading coefficient \((-1)^j/j!\) gives integral one. The change of variable \(x=2t\) proves orthonormality.

Let \(K=D_t+1\) on this space. The polynomial identity
\(L_j'=-\sum_{i\lt j}L_i\), verified from binomial coefficients, gives
\[
K\phi_j=-2\sum_{i\lt j}\phi_i,\quad
K^n=0,\quad
\|K\|^2\le2n(n-1),\quad
|f(0)|^2\le2n\|f\|_{L^2}^2.                            \tag{7.1}
\]
The operator bound is its squared Frobenius norm in an orthonormal basis; the last estimate is Cauchy–Schwarz since \(\phi_j(0)=\sqrt2\).
Also
\[
\int_0^\infty e^{-t}L_j(2t)\,dt=(-1)^j                 \tag{7.2}
\]
by integrating the finite defining sum.

**Lemma 7.1 (two moments at unit poles).** Every \(f\in\mathcal V_n\) with \(f(0)=\int_0^\infty f=1\) satisfies
\[
\|f\|_{L^2}^2\ge\frac1{2\lceil n/2\rceil}.              \tag{7.3}
\]
For odd \(n\), equality is attained by
\[
h_n(t)=\frac2{n+1}e^{-t}
 \sum_{j=0}^{(n-1)/2}L_{2j}(2t).                        \tag{7.4}
\]

**Proof.** Write \(f=\sum a_j\phi_j\). Evaluation and (7.2) give
\(\sum a_j=\sum(-1)^ja_j=1/\sqrt2\). Thus the even-index coefficients sum to \(1/\sqrt2\), while the odd-index coefficients sum to zero. Cauchy–Schwarz on the \(\lceil n/2\rceil\) even indices proves (7.3). Formula (7.4) has equal even coefficients and zero odd coefficients, so for odd \(n\)
\[
h_n(0)=\int h_n=1,\qquad \|h_n\|^2=\frac1{n+1}.         \tag{7.5}
\]
This is the previously obtained ideal response [P0], not a new interpolation principle. \(\square\)

### 7.2. Uniform all-node realization

Fix odd \(n\ge3\), set \(b=4n\), and put
\[
B=-I+bS_n,\quad
c_{j+1}=b^{-j}(K^jh_n)(0)\ (0\le j\lt n),\quad
v=c-e_1,\quad R=I+e_1v^T,\quad J_n=RBR^{-1}.            \tag{7.6}
\]
Because \(c_1=1\), \(v\perp e_1\) and \(R^{-1}=I-e_1v^T\).
The coefficients are explicitly rational:
\[
c_{k+1}=\frac2{n+1}\left(\frac{-2}{b}\right)^k
       \sum_{j=0}^{(n-1)/2}\binom{2j}{k}.               \tag{7.7}
\]
The binomial coefficient is zero if \(k>2j\).

**Proposition 7.2 (finite rational witnesses).** The matrices in (7.6) have complete unit spectrum and gain one, and satisfy
\[
\boxed{\|J_n\|_2\lt 8n,\qquad V(J_n)\lt \frac2{n+1}.}          \tag{7.8}
\]

**Proof.** For \(F(t)=c^Te^{Bt}\), the finite exponential of the nilpotent shift gives
\[
F_{j+1}(t)=b^{-j}K^jh_n(t)\quad(0\le j\lt n).              \tag{7.9}
\]
This is an exact finite Taylor identity for \(e^th_n(t)\) on the entire half-line. Thus
\[
e_1^Te^{J_nt}e_1=h_n(t),\qquad
e_1^Te^{J_nt}=F(t)R^{-1}.                              \tag{7.10}
\]
The first identity gives the gain, and similarity gives the complete spectrum. The second identity is the response to all independent unit-noise coordinates of the final matrix.

Put \(\rho=2n(n-1)/b^2=(n-1)/(8n)\lt 1/8\). From (7.1) and (7.5),
\[
\int_0^\infty\|F(t)\|^2dt\le\frac8{7(n+1)},\qquad
\|v\|^2\le\frac{2n}{n+1}\frac{\rho}{1-\rho}\le\frac27.   \tag{7.11}
\]
For any shear of this form, its two squared operator norms equal
\[
\|R\|_2^2=\|R^{-1}\|_2^2=q(\|v\|),\qquad
q(u)=\frac{2+u^2+u\sqrt{u^2+4}}2.                      \tag{7.12}
\]
On \(\operatorname{span}(e_1,v)\), the matrix is
\(\begin{pmatrix}1&\|v\|\\0&1\end{pmatrix}\);
its squared singular values have product one and sum \(2+\|v\|^2\). On the orthogonal complement it is the identity. This proves (7.12), including \(v=0\).
The increasing function \(q\) satisfies
\[
q(\|v\|)\le\frac{8+\sqrt{15}}7\lt \frac74.
\]
Since \(\|B\|_2\le1+4n\),
\[
\|J_n\|_2\le q(\|v\|)(1+4n)\lt 8n,
\]
where \(7n+7/4\le8n\) for \(n\ge3\). Integrating the full row in (7.10) and using (7.11) gives
\[
V(J_n)\le q(\|v\|)\frac8{7(n+1)}\lt \frac2{n+1}.
\]
The final diffusion is \(I\); it was not transformed together with \(R\). \(\square\)

### 7.3. Proof of the simultaneous-budget theorem

An admissible scalar impulse at dimension \(n\) lies in \(\mathcal V_n\) by Cayley–Hamilton. Its source-coordinate noise is part of the full variance. Lemma 7.1 thus gives \(V(A)\ge1/(n+1)\ge1/(N+1)\), and Lemma 2.1 gives the other lower bound in (1.4).

Set \(K_*=\min(N,M/8)\). If \(K_*\ge3\), take the largest odd integer \(n\le K_*\). Then \(n+1>K_*-1\ge2K_*/3\). Proposition 7.2 gives an admissible witness with
\[
V(J_n)\lt \frac3{K_*}\le24\max(N^{-1},M^{-1}).
\]
If \(K_*\lt 3\), the scalar system \(A=[-1]\) has variance \(1/2\); either \(N\le2\) or \(M\lt 24\), so the same upper estimate holds. The scalar witness always gives the additional upper bound \(1/2\).

For each \(n\le N\), the fixed-characteristic-polynomial, fixed-gain norm ball is closed and bounded. Invertibility is automatic on the fixed unit-spectrum fiber, and the inverse and the stable Lyapunov solution are continuous there. Each such feasible set is compact, and the finite union over \(n\le N\) contains the scalar witness. Thus the minimum is attained. Lemma 2.2 then makes its lower norm bound strict when \(M>1\).

If exactly \(N\) states are required, append a diagonal \(-I\) block to a smaller witness. Gain and variance are unchanged and the norm remains at most \(M\). This padding allows unobservable states; no minimal-realization restriction is being claimed. Finally,
\[
\frac14(N^{-1}+M^{-1})\le\Psi_{\le N}(M)
 \le24(N^{-1}+M^{-1}),
\]
which gives the stated uniform order law. \(\square\)

## 8. Uniform realization preserving an entire response

The preceding exact frontier uses a specially designed response. This section gives a different nonasymptotic construction preserving any eligible scalar response for a prescribed multiset of negative real state poles.

Let \(p_1,\ldots,p_n>0\), with repetitions allowed, and put
\[
S=\sum_{j=1}^np_j,\qquad p_{\max}=\max_jp_j.
\]
Let \(\mathcal V_{\boldsymbol p}\) be the real solution space on the half-line of
\[
\prod_{j=1}^n(D_t+p_j)h=0.
\]
All its members decay exponentially, with polynomial factors allowed for repeated poles. Its dimension is \(n\), and it is a Hilbert space under the \(L^2(0,\infty)\) inner product.

**Lemma 8.1 (balanced basis and uniform calculus bounds).** On this space,
\[
\|D_t\|\le\sqrt2\,S,\qquad
|f(0)|^2\le2S\|f\|^2.                                  \tag{8.1}
\]

**Proof.** Define the lower triangular matrix \(C\) and vector \(b\) by
\[
C_{ii}=-p_i,\quad C_{ij}=-2\sqrt{p_ip_j}\ (i>j),\quad
C_{ij}=0\ (i\lt j),\qquad b_i=\sqrt{2p_i}.
\]
Then \(C+C^T=-bb^T\). Since \(C\) is Hurwitz, integration of
\(\frac{d}{dt}(e^{Ct}e^{C^Tt})=-e^{Ct}bb^Te^{C^Tt}\) gives
\[
\int_0^\infty e^{Ct}bb^Te^{C^Tt}\,dt=I.
\]
Consequently the \(n\) component functions of \(e^{Ct}b\) are orthonormal. Cayley–Hamilton puts them in \(\mathcal V_{\boldsymbol p}\); its dimension, equivalently uniqueness of a monic constant-coefficient ODE with a prescribed initial jet, makes them a basis. Differentiation in coefficient coordinates is \(C^T\), and
\[
\|C\|_F^2=\sum p_i^2+4\sum_{i>j}p_ip_j
         =2S^2-\sum p_i^2\le2S^2.
\]
Evaluation at zero has coefficient vector \(b\), of squared norm \(2S\). This proves (8.1). These are established exponential-space tools [R4, R5], given here with a direct finite-dimensional proof. \(\square\)

**Theorem 8.2 (uniform response-preserving realization).** Let
\(h\in\mathcal V_{\boldsymbol p}\), \(h(0)=1\), and \(E=\|h\|^2\).
Choose
\[
B>\sqrt2\,S+p_{\max},\qquad
\rho=\left(\frac{\sqrt2\,S+p_{\max}}B\right)^2\lt 1,\qquad
U=\sqrt{\frac{2SE\rho}{1-\rho}}\ge0.                    \tag{8.2}
\]
There is an explicit real matrix \(J\) such that
\[
\det(sI-J)=\prod_j(s+p_j),\qquad
e_1^Te^{Jt}e_1=h(t)\quad(t\ge0),                        \tag{8.3}
\]
and, with final physical diffusion \(I_n\),
\[
\boxed{
\|J\|_2\le q(U)(p_{\max}+B),\qquad
V(J)\le\frac{q(U)E}{1-\rho},}                           \tag{8.4}
\]
where \(q\) is the increasing function in (7.12).

**Proof.** Define
\[
F_1=h,\qquad
F_j=B^{-(j-1)}
 \prod_{i=1}^{j-1}(D_t+p_i)h\quad(2\le j\le n),\qquad
c_j=F_j(0).
\]
Let \(C_0\) be lower bidiagonal, with diagonal \(-p_j\) and entries \(B\) immediately below the diagonal. The derivatives satisfy
\[
F_j'=-p_jF_j+BF_{j+1}\quad(j\lt n),\qquad
F_n'=-p_nF_n.
\]
The last identity is the annihilating ODE. Thus the row \(F\) satisfies
\(F'=FC_0\), \(F(0)=c^T\), and \(F(t)=c^Te^{C_0t}\).

Put \(v=c-e_1\), \(R=I+e_1v^T\), and \(J=RC_0R^{-1}\).
Because \(c_1=1\), the same shear identities as in Section 7 give (8.3) and
\[
e_1^Te^{Jt}=F(t)R^{-1}.                               \tag{8.5}
\]
Every factor \(D_t+p_i\) has norm at most
\(\sqrt2\,S+p_{\max}\) by Lemma 8.1. It follows that
\[
\|F_j\|^2\le\rho^{j-1}E,\qquad
|c_j|^2\le2S\rho^{j-1}E,
\]
so \(\int\|F\|^2\le E/(1-\rho)\) and \(\|v\|^2\le U^2\).
Since \(\|C_0\|_2\le p_{\max}+B\), (7.12) proves the norm bound. Integrating (8.5) proves the noise bound, including every hidden coordinate. For \(n=1\), the empty hidden sums are zero and the same estimates remain valid. \(\square\)

Any already feasible response constraint is preserved exactly by (8.3), including gain and an inequality holding for every future time. The theorem does not assert feasibility of an arbitrary response class. It requires neither convexity of such a class nor a fixed-dimension asymptotic expansion.

### 8.1. The two-moment optimum at general positive decay rates

The following established interpolation calculation is included so the next corollary does not rely on an unproved claim imported from the parent manuscript.

**Lemma 8.3 (exact source-energy projection).** Suppose \(n\ge2\), and set
\[
R_s=\sum_jp_j^{-1},\qquad \delta_n=1-(-1)^n.
\]
Among \(h\in\mathcal V_{\boldsymbol p}\) with \(h(0)=\int h=1\), the least source energy is
\[
E_*=\frac{2R_s-2\delta_n+2S}{4SR_s-\delta_n^2}.           \tag{8.6}
\]
With only the moment \(\int h=1\), every such \(h\) satisfies
\(\|h\|^2\ge1/(2R_s)\).

**Proof.** Use the balanced pair \(C,b\) in Lemma 8.1 and put \(y=(-C)^{-1}b\). Its Gramian is \(I\), so for \(h=c^Te^{Ct}b\), energy is \(\|c\|^2\), evaluation is \(c^Tb\), and integral is \(c^Ty\).

The identities
\[
b^Tb=2S,\qquad y^Ty=2R_s,\qquad b^Ty=\delta_n            \tag{8.7}
\]
follow as follows. The first is immediate. Multiplication of
\(C+C^T=-bb^T\) by \(C^{-1}\) and \(C^{-T}\), followed by a trace, gives the second. The determinant lemma and
\(sI-C-bb^T=sI+C^T\) give
\[
1-b^T(sI-C)^{-1}b=\frac{\det(sI+C^T)}{\det(sI-C)};
\]
evaluation at zero gives the third.

The Gramian \(I\) makes \((C,b)\) controllable: a vector orthogonal to all \(C^kb\) would have zero quadratic Gramian. Thus \(b,y\) are independent when \(n\ge2\); otherwise \(b\) would be an eigenvector and the controllable space would have dimension one. The positive definite moment matrix is
\[
H=\begin{pmatrix}2S&\delta_n\\\delta_n&2R_s\end{pmatrix}.
\]
The vector \(c_*=[b\ y]H^{-1}(1,1)^T\) satisfies both moments. Every other feasible coefficient vector differs by a vector orthogonal to \(b,y\), and hence to \(c_*\). The Pythagorean identity proves optimality; inversion of \(H\) gives (8.6). The one-moment bound is Cauchy–Schwarz with \(\|y\|^2=2R_s\). \(\square\)

## 9. Uniformity over every prescribed bounded decay-rate list

**Corollary 9.1 (no separation or repeated-pole requirement).** Let \(n\ge2\), and prescribe any entire decay-rate list
\[
\frac12\le p_j\le2\quad(1\le j\le n).
\]
There is a real \(n\)-state system of gain one, full characteristic polynomial
\(\prod_j(s+p_j)\), final diffusion \(I_n\), and
\[
\|J\|_2\lt 41n,\qquad V(J)\lt \frac6n.                        \tag{9.1}
\]

**Proof.** Use the response of Lemma 8.3. Since \(SR_s\ge n^2\) and \(S/R_s\le4\), for even \(n\),
\[
E_*=\tfrac12(S^{-1}+R_s^{-1})\le2/n,\qquad SE_*\le5/2.
\]
For odd \(n\ge3\), drop the nonpositive numerator cross term in (8.6), and use \(n^2/(n^2-1)\le9/8\), obtaining
\[
E_*\le\frac9{4n},\qquad SE_*\le\frac{45}{16}.            \tag{9.2}
\]
In Theorem 8.2 choose \(B=8S\). Since \(p_{\max}\le S\),
\[
\rho\le\frac{(\sqrt2+1)^2}{64}\lt \frac1{10},\quad
U^2\le\frac29SE_*\le\frac58,\quad
q(U)\le\frac{21+\sqrt{185}}{16}\lt \frac94.
\]
Consequently
\[
\|J\|_2\le\frac94(p_{\max}+8S)
 \le\frac{81}{4}S\le\frac{81}{2}n\lt 41n,
\]
and
\(V(J)\le(9/4)(10/9)E_*\le45/(8n)\lt 6/n\).
Every prescribed pole and the entire selected response are retained. \(\square\)

**Corollary 9.2 (full prescribed-spectrum budget law).** For the list in Corollary 9.1 and \(M\ge82\), let
\(V_{\boldsymbol p}(M)\) minimize the variance over matrices of dimension exactly \(n\), with the complete state pole list \((-p_1,\ldots,-p_n)\), gain one and norm at most \(M\). Then this minimum exists and
\[
\max\left\{\frac1{4n},\frac1{2M}\right\}
\le V_{\boldsymbol p}(M)
\le492\max\left\{\frac1n,\frac1M\right\}.                 \tag{9.3}
\]

**Proof.** Select \(k=\min(n,\lfloor M/41\rfloor)\ge2\) poles, apply Corollary 9.1 to them, and append diagonal blocks for the remaining poles. The whole norm stays at most \(M\); the appended poles have magnitude at most two and \(M\ge82\). Gain and variance are unchanged. Since \(\lfloor x\rfloor\ge x/2\) for \(x\ge2\),
\[
V_{\boldsymbol p}(M)\lt 6/k
\le12\max(n^{-1},41M^{-1})
\le492\max(n^{-1},M^{-1}).
\]
Lemma 8.3 gives the source lower bound \(1/(2R_s)\ge1/(4n)\), and Lemma 2.1 gives the norm lower bound. Continuity and compactness on the fixed stable characteristic-polynomial fiber give existence of a minimum, as in Section 7. \(\square\)

These results hold for simple, repeated and arbitrarily closely spaced real poles. They assert a design for each prescribed list. They do not assert a uniform entrywise perturbation radius around one chosen nonnormal matrix. When poles are appended in Corollary 9.2, their states can be unobservable; complete state spectrum is distinct from irreducible transfer order.

## 10. Interpretation, reproducibility, and remaining scope

Theorem 1.1 gives a precise separation. With unbounded but finite dimension available, a fixed complete unit spectrum and any fixed same-port DC gain add no positive penalty above the universal norm/energy lower bound. This statement is an infimum theorem, and its proof requires both a fast low-variance direction and a gain correction whose variance per unit gain vanishes. The latter condition cannot be replaced by a large DC resolvent without an integrated-noise estimate.

Theorem 1.2 quantifies a separate limitation: a bounded number of states leaves a source-energy obstruction. The combination is an order law in dimension and whole-matrix norm, with an attained minimum at each finite \(N\). The general response theorem gives a reusable finite construction whose overhead is controlled by the spectral sum and the selected response energy. It does not make the constants in (1.4) or (9.3) optimal.

The models permit arbitrary real interaction signs, topology and coefficients. They impose no uniform bound on internal stationary variance, condition number, coefficient precision or actual step-settling time. Matrix norm is a dynamical rate scale in fixed numerical units; it is not asserted to equal molecular flux, entropy production, hardware cost or a coordinate-invariant physical resource. The smooth deterministic regulatory embedding discussed in [P0] does not identify the exact stationary covariance of a nonlinear stochastic implementation.

The paper provides analytical proofs for all unbounded-dimensional and continuum statements. Accompanying exact finite checks independently compare characteristic polynomials, Gramian or Lyapunov identities, complete noise rows, resolvent polynomials and gain mixtures. High-precision plots or sequences are diagnostics, not proofs. In particular, naive floating-point eigenvalue calculations on strongly nonnormal repeated-pole matrices need not preserve their exact algebraic spectrum.

The remaining quantitative question is the optimal dimension needed to approximate the sharp frontier at a specified tolerance, especially as \(M\downarrow1\), or under additional conditioning, visibility or internal-variance restrictions. Those requirements are not part of the theorem just proved. The present result already answers the exact optimization problem (1.2); no claim about those stricter models is made.

## References

**[P0]** *Sharp internal-noise costs under drift budgets and response constraints: Fixed spectra, exact realization frontiers, and operational settling*. Research manuscript, 29 November 2026. Unpublished predecessor manuscript.

**[R1]** S. Boyd, L. El Ghaoui, E. Feron and V. Balakrishnan. *Linear Matrix Inequalities in System and Control Theory*. SIAM, 1994. Sections 3.3 and 10.7. [Author-hosted book](https://web.stanford.edu/~boyd/lmibook/lmibook.pdf).

**[R2]** L. Thiele. On the sensitivity of linear state-space systems. *IEEE Transactions on Circuits and Systems* **33**(5), 502–510 (1986). DOI: [10.1109/TCS.1986.1085951](https://doi.org/10.1109/TCS.1986.1085951). [Author-hosted publication](https://tik-old.ee.ethz.ch/file/c98cb78d2c2d9d8f082f01dabaacee57/Thi86e.pdf).

**[R3]** O. Szehr. Eigenvalue estimates for the resolvent of a non-normal matrix. *Journal of Spectral Theory* **4**(4), 783–813 (2014). DOI: [10.4171/JST/86](https://doi.org/10.4171/JST/86). Proposition 3.5 and Theorem 3.2. [Publisher full text](https://ems.press/content/serial-article-files/33531).

**[R4]** T. Erdélyi. Inequalities for exponential sums. *Sbornik: Mathematics* **208**(3), 433–464 (2017). DOI: [10.1070/SM8670](https://doi.org/10.1070/SM8670). Theorem 2.10.1 and Lemma 3.4 in the author version dated 8 November 2016. [Author full text](https://people.tamu.edu/~terdelyi/papers-online/sbornik150R.pdf).

**[R5]** J. Kasać, V. Milić, D. Kotarski and D. Pavković. State-space construction of continuous-time orthogonal systems with applications to system identification and control. *Mathematics* **14**(14), 2662 (2026). DOI: [10.3390/math14142662](https://doi.org/10.3390/math14142662). Equations 18, 35 and 44. [Publisher article](https://www.mdpi.com/2227-7390/14/14/2662).

**[R6]** S. Ganguli, D. Huh and H. Sompolinsky. Memory traces in dynamical systems. *Proceedings of the National Academy of Sciences* **105**(48), 18970–18975 (2008). DOI: [10.1073/pnas.0804451105](https://doi.org/10.1073/pnas.0804451105). [Author full text](https://ganguli-gang.stanford.edu/pdf/08.Memory.pdf).

**[R7]** S. Lim and M. S. Goldman. Noise tolerance of attractor and feedforward memory models. *Neural Computation* **24**(2), 332–390 (2012). DOI: [10.1162/NECO_a_00234](https://doi.org/10.1162/NECO_a_00234). [Official repository page](https://pmc.ncbi.nlm.nih.gov/articles/PMC5529185/). The comparison uses the indexed abstract and the accessible portion of Section 3.1.

**[R8]** F. Mastrogiuseppe, J. Carmona and C. K. Machens. Stochastic activity in low-rank recurrent neural networks. *PLOS Computational Biology* **21**(8), e1013371 (2025). DOI: [10.1371/journal.pcbi.1013371](https://doi.org/10.1371/journal.pcbi.1013371). Section 4 and the all-coordinate-noise covariance formula, Equation 17. [Publisher article](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1013371).

**[R9]** H. Mohammadi, M. Razaviyayn and M. R. Jovanović. Tradeoffs between convergence rate and noise amplification for momentum-based accelerated optimization algorithms. *IEEE Transactions on Automatic Control* **70**(2), 889–904 (2025). DOI: [10.1109/TAC.2024.3453656](https://doi.org/10.1109/TAC.2024.3453656). Model, convergence metric and Theorems 1–4. [Author-hosted publication](https://viterbi-web.usc.edu/~mihailo/papers/mohrazjovTAC25.pdf).


