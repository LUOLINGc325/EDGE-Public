# Pairwise noise bounds for heterogeneous cyclic biochemical feedback

Research manuscript v2. 29 November 2026.

Prepared by a collaborative multi-model research system. This is an original research draft, not an externally peer-reviewed paper. All mathematical assertions concern the explicitly stated linear-noise model. No claim about the full nonlinear low-copy-number conjecture is made.

## Abstract

For a stable directed feedback ring with arbitrary positive degradation rates and independent additive noise sources, we prove the lifetime-weighted pairwise inverse-noise inequality proposed in the linear-noise setting by Yan, Hilfinger, Vinnicombe and Paulsson (2019). The result holds at every ring length, for every pair of distinct components and throughout the Hurwitz stability region. For a genuine negative-feedback ring of length at least three, we obtain a strictly stronger bound. The positive coefficient controlling this improvement is the negative loop gain multiplied by an entry of the resolvent of an explicitly constructed second additive compound; it supplies a lower bound on the actual noise deficit. The proof first reduces the noise sources to the selected pair, then uses an exact scalar identity and the positivity of the second compound of a cyclic negative-feedback matrix. Two-positivity and the elementary covariance machinery are established tools; the contribution claimed here is their connection to the previously unresolved all-length pairwise noise bound.

## 1. Problem and prior work

We study a molecular control ring whose linearized fluctuations satisfy

$$dX(t)=AX(t)\,dt+\sqrt{2D}\,dW(t),\qquad D=\operatorname{diag}(d_1,\ldots,d_n),\quad d_i>0.$$

The only off-diagonal entries of the real drift matrix are

$$A_{i,i-1}=b_i\ (2\le i\le n),\qquad A_{1n}=b_1,$$

and $A_{ii}=-a_i$ with $a_i>0$. Throughout, $n\ge2$ and $A$ is Hurwitz: every eigenvalue has strictly negative real part. The unique stationary covariance is

$$C=2\int_0^\infty e^{At}D e^{A^Tt}\,dt,$$

and it satisfies

$$AC+CA^T+2D=0. \tag{1}$$

The uncontrolled variance of component $i$ is $d_i/a_i$. Accordingly define the relative variance

$$F_i=\frac{a_i C_{ii}}{d_i}.$$

For a unit-birth biochemical linear-noise approximation with equilibrium mean $m_i$, $d_i=a_i m_i$, so $F_i=C_{ii}/m_i$ is the corresponding linear-noise Fano factor. This identification does not turn an Ornstein--Uhlenbeck theorem into an exact theorem about the stationary distribution of a nonlinear jump process.

Yan et al. [1, Eq. (7), pp. 3--4] conjectured the pairwise inequality

$$\frac{a_i}{F_i}+\frac{a_j}{F_j}\le a_i+a_j. \tag{2}$$

Their proof covers the three-component linear-noise ring; they explicitly explain that their auxiliary-matrix construction does not close the case $n\ge4$. Their general-network all-component inequality is a different, already established linear-noise result. Ripsman et al. [2] prove an exact nonlinear unit-birth global tradeoff, but identify the stronger ring restriction as future work. Anderson [3] supplies rigorous infinite-state hypotheses for that argument and proves individual non-suppression in signed-monotone, structurally balanced networks. Those results do not cover the negative-ring pairwise inequality considered here.

The related 2021 preprint and 2022 conference paper of Mahajan et al. [4] were identified, but only selected mirrored preprint text and bibliographic records were accessible; the completeness of that mirror and the final conference full text were not verified. This limits the novelty search. Ge and Arcak [6, 7] already treat precisely the Metzler second-compound structure of negative cyclic matrices and their additive stability; [7, Theorems 1 and 4] was checked in full. The broader two-positive framework is also established [5]. Neither those structural facts, additive stability, nor the OU covariance formula is claimed as new.

## 2. Main result

**Theorem 1 (all-length pairwise bound).** For every $n\ge2$, every real cyclic matrix $A$ described above that is Hurwitz, every $d_i>0$, and all distinct $i,j$,

$$\frac{d_i}{C_{ii}}+\frac{d_j}{C_{jj}}\le a_i+a_j. \tag{3}$$

Suppose, in addition, that $n\ge3$ and the product of the edge gains is negative. Put $K=-\prod_{k=1}^n b_k>0$. There is an explicit scalar $u_{ij}>0$, depending only on $K$, the two selected degradation rates and the multiset of the remaining degradation rates, such that

$$\frac{d_i}{C_{ii}}+\frac{d_j}{C_{jj}}\le\frac{a_i+a_j}{1+u_{ij}}\lt a_i+a_j. \tag{4}$$

An exact construction of $u_{ij}$ is given in Theorem 2. The bound (4) is valid but is not asserted to be the optimal value at a fixed matrix $A$; Section 7 gives that separate optimization. In particular, no two components can simultaneously have $F_i\le1$ in a negative ring of length at least three. If one component is sub-baseline, every other component is strictly super-baseline.

This conclusion has no equal-lifetime, small-loop-gain, diagonal-stability or adjacent-pair restriction. The noise sources must be independent and diagonal in the species coordinates; adding correlated noise changes the problem.

## 3. Removing the unselected noise sources

Fix distinct $i,j$, put $a=a_i$, $b=a_j$, and $S=a+b$. A single source at coordinate $k$ contributes

$$2d_k\int_0^\infty(e^{At})_{\ell k}^2\,dt\ge0$$

to $C_{\ell\ell}$. Setting $d_k=0$ for $k\notin\{i,j\}$ can therefore only increase the left side of (3). It suffices to prove the result for the resulting two-source covariance. Its selected diagonal entries remain strictly positive, since each selected coordinate has its own strictly positive noise source and $(e^{A0})_{ii}=1$.

Assume for now that the loop product is negative. Define

$$R(s)=\prod_{k\notin\{i,j\}}(s+a_k),\qquad P(s)=(s+a)(s+b)R(s)+K.$$

Expansion of the cyclic determinant gives $\det(sI-A)=P(s)$. Thus $P$ is Hurwitz. Let $I_{j\to i}$ denote the internal vertices of the directed path from $j$ to $i$, excluding both endpoints; let $I_{i\to j}$ denote the other arc's internal vertices. These disjoint sets partition all unselected vertices. Define $F(s)=\prod_{k\in I_{j\to i}}(s+a_k)$ and $G(s)=\prod_{k\in I_{i\to j}}(s+a_k)$, so $R=FG$. Let $c$ be the product of the edge gains along $j\to i$ and $e$ the product along $i\to j$; then $ce=-K$. Solving the recurrences $(s+a_k)Y_k=b_kY_{k-1}+\delta_{kj}$ once around the ring, or expanding the corresponding cofactors, gives

$$H_{ii}=\frac{(s+b)R}{P},\quad H_{jj}=\frac{(s+a)R}{P},\quad H_{ij}=\frac{cG}{P},\quad H_{ji}=\frac{eF}{P}. \tag{5}$$

Here $H=(sI-A)^{-1}$, the predecessor is cyclic, and an empty product is one. This defines the arcs even when the selected pair is not adjacent.

For an integrable numerator $f$ let

$$\langle f\rangle=\frac1\pi\int_{-\infty}^{\infty}\frac{f(\omega)}{|P(i\omega)|^2}\,d\omega.$$

All integrals used below converge because $P$ has no imaginary-axis zero and their rational integrands decay at least quadratically. Parseval's identity for causal stable real rational impulse responses, with Fourier transform $\int e^{-i\omega t}f(t)dt$, gives

$$U=\langle(\omega^2+b^2)|R|^2\rangle,\quad V=\langle(\omega^2+a^2)|R|^2\rangle,$$

$$X=c^2\langle|G|^2\rangle,\quad Y=e^2\langle|F|^2\rangle,$$

and hence

$$C^{(ij)}_{ii}=d_iU+d_jX,\qquad C^{(ij)}_{jj}=d_jV+d_iY. \tag{6}$$

All four coefficients are positive. Define

$$\theta=K\langle\operatorname{Re}R(i\omega)\rangle,\qquad u=K\langle\omega\operatorname{Im}R(i\omega)\rangle,$$

$$J_0=\langle|R|^2\rangle,\qquad J_2=\langle\omega^2|R|^2\rangle.$$

**Lemma 1 (scalar identities).** These quantities satisfy

$$aU=1-b\theta+u,\qquad bV=1-a\theta+u, \tag{7}$$

$$\theta=J_2-abJ_0,\qquad 1+u=SJ_2,\qquad 1+u-S\theta=abS J_0>0, \tag{8}$$

$$\sqrt{XY}\ge K\langle|R|\rangle\ge|\theta|. \tag{9}$$

**Proof.** Let $g,h$ be the causal impulse responses of $1/P$ and $R/P$. They and all derivatives below decay exponentially. For $n\ge2$, $g(0)=0$; also $h(0)=0$ and $h'(0)=1$. The relation defining $P$ gives, for $t>0$,

$$h''+Sh'+ab h+Kg=0. \tag{10}$$

Parseval gives $\theta=2K\int gh$, $u=2K\int g'h$, $J_0=2\int h^2$ and $J_2=2\int(h')^2$, with all time integrals over $[0,\infty)$. The initial and terminal products vanish, so $\int gh'=-\int g'h$. Multiplying (10) first by $h$ and then by $h'$ and integrating proves (8), including the boundary term $\int h''h'=-1/2$.

The impulse response $v_i$ of $H_{ii}$ is $h'+bh$; its initial value is one and it obeys $v_i'=-av_i-Kg$. Integrating the derivative of $v_i^2$ gives $aU=1-2K\int gv_i=1-b\theta+u$. The other identity is the same argument with $a,b$ exchanged. Finally, Cauchy--Schwarz under the positive measure defining $\langle\cdot\rangle$ and $ce=-K$ give (9). This proves the lemma. $\square$

For $n=2$, $R=1$ and $u=0$; the same argument applies, or one may use the elementary two-dimensional calculation in Section 8.

## 4. The scalar sign from a second compound

The sign structure used in this section is the classical negative-cycle second-compound structure of Ge and Arcak [6, 7], also covered by [5]. We reproduce the needed finite-dimensional argument so that its application to the noise coefficient is self-contained.

**Theorem 2 (positive resolvent certificate).** For every negative ring of length $n\ge3$ and every selected pair, the scalar $u$ in Lemma 1 is strictly positive. More precisely, order the rates as $(a,b,c_3,\ldots,c_n)$ and form the real matrix $B$ with this negative diagonal, unit subdiagonal and $B_{1n}=-K$. Let $M=B^{[2]}$ be its second additive compound, indexed by ordered pairs $(p,q)$ with $p\lt q$. Then

$$u=K\left[\int_0^\infty e^{Mt}\,dt\right]_{(2,n),(1,2)}=K(-M)^{-1}_{(2,n),(1,2)}>0. \tag{11}$$

The value is independent of the ordering of $c_3,\ldots,c_n$.

**Proof.** The characteristic polynomial of $B$ is $P$. Reordering the degradation factors in this auxiliary matrix leaves $P$ unchanged, so $B$ is Hurwitz. This reordering is a proof device; it does not assert that the covariance of the original physical ring is invariant under a permutation of its rates. The unit subdiagonal is a mathematical realization after choosing time and state-coordinate units; its different coordinates need not carry the same physical concentration units. Restoring units, $K$ has dimensions of inverse time to the power $n$, and $u$ is dimensionless.

Define the wedge coordinates by $(v\wedge w)_{pq}=v_pw_q-v_qw_p$ for $p\lt q$. The matrix $M$ is the unique linear map satisfying

$$M(v\wedge w)=(Bv)\wedge w+v\wedge(Bw). \tag{12}$$

Its diagonal entry at $(p,q)$ is $-(a_p+a_q)$. Each nonzero off-diagonal term moves one index forward into an unoccupied site. Ordinary forward moves have coefficient one. Moving an index from $n$ to $1$ has coefficient $K$, since the negative wrap edge and the sign needed to restore ascending wedge order cancel. A move into the other occupied site vanishes. Thus $M$ is Metzler.

For completeness, choose $\lambda$ at least the largest pairwise rate sum. Then $M+\lambda I$ is entrywise nonnegative and the exponential series shows $e^{Mt}=e^{-\lambda t}e^{(M+\lambda I)t}\ge0$ for $t\ge0$. Also $e^{Mt}$ is the second multiplicative compound of $e^{Bt}$, as follows by differentiating (12) and using uniqueness of a finite-dimensional linear ODE. Since $B$ is Hurwitz, its exponential decays exponentially; every two-by-two minor therefore decays exponentially. Consequently $\int_0^\infty e^{Mt}dt$ converges and equals $(-M)^{-1}$ by integration of its derivative. This argument does not require a separate eigenvalue formula for compound matrices.

Set $x(t)=e^{Bt}e_1$. Direct forward elimination in $(sI-B)^{-1}e_1$ gives $x_n=g$ and $x_2=h$. Moreover $Be_1=-ae_1+e_2$, so

$$x\wedge x'=e^{Mt}(e_1\wedge e_2). \tag{13}$$

The $(2,n)$ coordinate is $hg'-gh'$. Integrating it and using the vanishing endpoint product $gh$ gives

$$K\int_0^\infty(hg'-gh')dt=2K\int_0^\infty hg'dt=u,$$

which proves the equality in (11). Its sign is nonnegative by positivity of $e^{Mt}$. It is strictly positive because the configuration graph contains the positive path

$$(1,2)\longrightarrow(1,3)\longrightarrow\cdots\longrightarrow(1,n)\longrightarrow(2,n).$$

This path gives a strictly positive term in the exponential series at every $t>0$. Finally, the defining frequency integral for $u$ uses only the product $R$, proving the asserted permutation invariance. $\square$

## 5. Completing the pairwise bound

**Lemma 2 (two-source domination).** If the coefficients in (6)--(9) have $u\ge0$, then

$$\frac{d_i}{C^{(ij)}_{ii}}+\frac{d_j}{C^{(ij)}_{jj}}\le\frac{S}{1+u}. \tag{14}$$

**Proof.** Put $L=1+u$. If $\theta\lt 0$, (7) implies $U\ge L/a$ and $V\ge L/b$, and ignoring the positive cross-source contributions proves (14).

If $\theta\ge0$, set $r=\theta/L$, $h_0=1-Sr$, $x=X/L$, $y=Y/L$, $z=d_j/d_i$. Equation (8) gives $h_0>0$. Equations (7) and (9) give

$$U/L=r+h_0/a=:A_0,\quad V/L=r+h_0/b=:B_0,\quad xy\ge r^2.$$

Let $p=A_0+xz$, $q=B_0+y/z$. Direct expansion yields the exact identity

$$Spq-p-q=h_0\left(\sqrt{\frac{axz}{b}}-\sqrt{\frac{by}{az}}\right)^2+2h_0(\sqrt{xy}-r)+S(xy-r^2)\ge0. \tag{15}$$

Since $p,q>0$, division gives $1/p+1/q\le S$. The desired score is $(1/p+1/q)/L$. This proves (14). $\square$

Theorem 2 and Lemma 2 prove (4) for two sources. Reintroducing the omitted independent sources only increases the selected variances, so (4) holds for the original covariance. Since $a_i/F_i=d_i/C_{ii}$, it implies (2). If both $F_i\le1$ and $F_j\le1$, the score is at least $a_i+a_j$, contradicting strictness. This proves the negative-loop part of Theorem 1 for all $n\ge3$.

## 6. Explicit positive path certificates

**Theorem 3 (quantitative strict margin).** In Theorem 2, write $a_1=a$, $a_2=b$, and $a_3,\ldots,a_n$ for the remaining rates in the auxiliary ring. Define

$$\alpha=\sum_{r=3}^{n}\frac{1}{\left[\prod_{k=2}^{r}(a+a_k)\right]\left[\prod_{k=r}^{n}(b+a_k)\right]},\qquad
\Lambda=\max_{p\lt q}(a_p+a_q). \tag{16}$$

Then

$$u\ge K\alpha\ge\frac{(n-2)K}{\Lambda^n}>0,\qquad
S-\frac{d_i}{C_{ii}}-\frac{d_j}{C_{jj}}\ge\frac{SK\alpha}{1+K\alpha}. \tag{17}$$

**Proof.** Write $M=-D_0+N$, where $(D_0)_{(p,q),(p,q)}=a_p+a_q>0$ and $N\ge0$ has zero diagonal. Let $Z=\int_0^\infty e^{Mt}dt=(-M)^{-1}\ge0$. From $(D_0-N)Z=I$,

$$Z=D_0^{-1}+D_0^{-1}NZ.$$

Iterating this equality finitely many times and dropping its entrywise nonnegative remainder shows

$$Z\ge\sum_{\ell=0}^{L}(D_0^{-1}N)^\ell D_0^{-1}\quad(L\ge0). \tag{18}$$

This proof needs neither convergence of an additional Neumann series nor a new spectral-radius theorem. In the term with $\ell=n-1$, retain the following $n-2$ distinct paths, one for each $r=3,\ldots,n$:

$$(1,2)\to(1,3)\to\cdots\to(1,r)\to(2,r)\to(2,r+1)\to\cdots\to(2,n).$$

Every edge has weight one. Each visited state contributes the reciprocal of its diagonal decay rate. Thus their sum of weights is exactly $\alpha$. There are $n$ states on each path, and every decay rate is at most $\Lambda$, so $\alpha\ge(n-2)/\Lambda^n$. Multiplication by $K$ proves the first inequality. Equation (4) gives a deficit of at least $Su/(1+u)$; the increasing function $v\mapsto Sv/(1+v)$ gives the second claim. $\square$

For evaluation without an arbitrary ordering, put $R(s)=\prod_{k=3}^n(s+a_k)$. The same coefficient satisfies

$$\alpha=\frac{1/R(a)-1/R(b)}{b^2-a^2}\quad(a\ne b),\qquad
\alpha=\frac{\sum_{k=3}^n(a+a_k)^{-1}}{2aR(a)}\quad(a=b). \tag{19}$$

To check the first formula, telescope the difference between $\prod_{k=3}^n(a+a_k)^{-1}$ and $\prod_{k=3}^n(b+a_k)^{-1}$, replacing one factor at a time. The term replacing index $r$ is $(b-a)$ divided by $\prod_{k=3}^{r}(a+a_k)\prod_{k=r}^{n}(b+a_k)$. Dividing by $(b-a)(a+b)$ gives (16). When $a=b$, the finite sum (16) directly simplifies to the second expression, so no division by zero or limiting assumption is needed.

Neither (17) nor the stronger resolvent bound (4) is labelled a sharp optimum. They are explicit valid certificates depending only on the selected rates, the other rates and the loop product. The finite positive sum (16) is preferable to subtracting nearly equal numbers in (19).

## 7. Exact optimization over independent noise intensities

**Proposition 4 (fixed-matrix pair frontier).** Fix a stable ring matrix $A$ with every edge gain $b_k$ nonzero, and a distinct pair. Let $U,V,X,Y$ be the single-source variance coefficients $2\int_0^\infty E_{ii}(t)^2dt$, $2\int_0^\infty E_{jj}(t)^2dt$, $2\int_0^\infty E_{ij}(t)^2dt$, $2\int_0^\infty E_{ji}(t)^2dt$, respectively, where $E(t)=e^{At}$. They are positive and give (6) for either loop sign. Put $c_0=\sqrt{XY}$. The supremum of $d_i/C_{ii}+d_j/C_{jj}$ over all strictly positive diagonal intensities is

$$\mathcal S_{ij}(A)=
\begin{cases}
\dfrac{U+V-2c_0}{UV-c_0^2},&c_0\lt \min(U,V),\\[5pt]
\max\{1/U,1/V\},&c_0\ge\min(U,V).
\end{cases} \tag{20}$$

In the first case the two-source maximizer has

$$\frac{d_j}{d_i}=\frac{c_0(U-c_0)}{X(V-c_0)}. \tag{21}$$

**Proof.** Source deletion gives an upper bound by the two-source problem. Conversely, keep the selected intensities fixed and let every other positive intensity tend to zero; the covariance entries converge to the two-source entries. It therefore suffices to optimize that problem. With $z=d_j/d_i>0$ and $w=Xz$ its score is

$$f(w)=\frac1{U+w}+\frac{w}{c_0^2+Vw},\qquad
f'(w)=-\frac1{(U+w)^2}+\frac{c_0^2}{(c_0^2+Vw)^2}.$$

The sign of $f'$ is the sign of the affine function $c_0(U-c_0)+(c_0-V)w$, because the other factor in the difference of the two positive squares is positive. If $c_0\lt \min(U,V)$, that affine function starts positive and has negative slope; its unique zero is $w_*=c_0(U-c_0)/(V-c_0)$, yielding (20) and (21). If $c_0>\max(U,V)$, any interior zero is a minimum. If $c_0$ lies between $U,V$, the function is monotone. The equality boundaries give the same endpoint supremum. If $U=V=c_0$, $f$ is constant, equal to $1/U$. The endpoint limits are $1/U$ as $w\downarrow0$ and $1/V$ as $w\to\infty$. These observations exhaust all cases. $\square$

For $n\ge3$ every omitted source has a nonzero transfer response to each selected node, so strictly positive omitted sources make their variances strictly larger. Accordingly the two-source value in (20) is generally only a supremum for fully positive $D$. It is approached by positive source sequences; endpoint optima require a further source-ratio limit. This elementary optimization quantifies the attainable pair score for a fixed $A$ and is not a separate claim of a new general optimization principle. It distinguishes an exact frontier from the valid uniform certificates in Sections 4 and 6.

## 8. Boundary cases and assumption tests

For $n=2$, writing $C_{11}=v_1,C_{22}=v_2,C_{12}=c$ and using the three entries of (1) gives

$$(a_1+a_2)v_1v_2-d_1v_2-d_2v_1=(a_1+a_2)c^2\ge0.$$

Division by $v_1v_2>0$ proves (3) without a sign condition on the loop.

If the loop product is positive, a diagonal sign change makes every off-diagonal ring entry nonnegative. For the resulting Metzler matrix the diagonal impulse response is at least $e^{-a_i t}$: variation of constants, with the nonnegative other components of $e^{At}e_i$, leaves a nonnegative correction to the free diagonal solution. The sign change leaves a diagonal response unchanged. Its own noise source alone thus contributes at least $d_i/a_i$, while every additional source contributes a nonnegative square. Hence $F_i\ge1$ for every $i$. This baseline argument is consistent with the stronger nonlinear structurally balanced result of [3] and is not counted as original.

If any edge gain is zero, the directed graph has no cycle. Its diagonal impulse responses equal $e^{-a_i t}$, because no off-diagonal directed walk can return to its starting node. The same own-noise argument applies. These cases complete Theorem 1.

The two key assumptions cannot simply be dropped. For correlated driving, let $T$ be the three-dimensional cyclic permutation matrix and set

$$A=-I-\tfrac32T,\qquad C=\tfrac16 I+\tfrac13\mathbf1\mathbf1^T,\qquad
Q=\tfrac1{12}I+\tfrac{23}{12}\mathbf1\mathbf1^T.$$

Direct multiplication gives $AC+CA^T+Q=0$. The eigenvalues of $A$ are $-5/2$ and $-1/4\pm3\sqrt3\,i/4$, and $Q$ has positive eigenvalues $35/6,1/12,1/12$. Thus the ring is stable and the driving is a legitimate correlated Gaussian noise. With the diagonal-based normalization $d_i=Q_{ii}/2=1$, every $C_{ii}=1/2$, giving pair score $4>2$. This does not satisfy the independence hypothesis.

For an independent-noise non-ring example, take

$$A=\begin{pmatrix}-1&0&-1\\0&-1&-1\\4&4&-1\end{pmatrix},\quad Q=2I,\quad
C=\begin{pmatrix}5/6&-1/6&1/6\\-1/6&5/6&1/6\\1/6&1/6&7/3\end{pmatrix}.$$

Again $AC+CA^T+Q=0$. The eigenvalues of $A$ are $-1,-1\pm2\sqrt2\,i$, so it is Hurwitz. The first two variances give pair score $12/5>2$. There are two feedback loops sharing a controller, rather than one directed cycle. Both examples are exact rational covariance certificates, not exceptions to Theorem 1.

## 9. Verification, interpretation and contribution boundary

The core novelty claim is the all-length, arbitrary-lifetime, every-pair extension of [1, Eq. (7)] in the full stable linear-noise regime, together with the strict compound-resolvent coefficient (11). The new connection is the Wronskian representation of that coefficient after a spectrum-preserving auxiliary rearrangement. Covariance source decomposition, Parseval, Cauchy--Schwarz, positive matrix exponentials and the negative-ring second-compound sign structure are established methods [5--7].

A positive coefficient $u$ does not equal the actual noise deficit. It certifies the lower bound $Su/(1+u)$; source imbalance, Cauchy--Schwarz slack and omitted noise sources can make the deficit larger. The path certificates quantify this improvement using the rates and loop product alone. No claim that the compound calculation is computationally cheaper than solving a Lyapunov equation is made; the compound has dimension $\binom n2$.

For a concrete nonadjacent example, take $a=(1,2,3,4)$, unit subdiagonal, wrap gain $-6$, $d=(1,3,2,4)$ and pair $(1,3)$. Exact rational calculation gives $C_{11}=1559/200$, $C_{33}=357/400$ and $u=3/100$. The pair score is $1318600/556563$, the original bound is $4$, and the strengthened bound is $400/103$. Here $\alpha=1/210$, giving $K\alpha=1/35\lt 3/100$. These values illustrate strictness; they are not used in the all-length proof.

The accompanying reproducibility package contains two independently written diagnostic programs. One checks 500 seeded stable rings of sizes 3 through 12 and all 14,250 unordered pairs against (3). The largest score divided by $a_i+a_j$ is 0.9982137306584997. Its maximum scaled Lyapunov residual is $5.19\times10^{-16}$; the unscaled maximum is $9.94\times10^{-8}$ because near-boundary covariances can be large. The scaling denominator is $2\|A\|_\infty\|C\|_\infty+2\max_i d_i$.

Four rational examples separately verify zero Lyapunov residuals, positivity of covariance and the exact compound/energy identity. Three 90-digit calculations independently compare that identity, with maximum absolute discrepancy below $4.1\times10^{-87}$. A second program checks 28 specified cases by constructing the exterior compound independently and comparing its inverse with frequency quadrature, Lyapunov derivative moments, time-point Wronskians and the path formulas. The largest inverse-versus-quadrature discrepancy is below $4.5\times10^{-16}$ and the moment discrepancy below $1.4\times10^{-14}$. These are finite diagnostics, not proofs for untested matrices; the random all-pair loop checks (3), not every strengthened formula.

The theorem is exact for the stationary covariance of the stated linear diffusion. In a unit-birth chemical LNA, $d_i=a_i m_i$ makes $F_i=C_{ii}/m_i$, so noise suppression in one component forces every other component above its own Poisson baseline in a genuine negative ring of at least three nodes. A local chemical realization and a justified system-size limit are separate requirements. This paper proves neither a low-copy-number nonlinear Markov-chain theorem nor a thermodynamic dissipation bound. Correlated driving and additional network edges are excluded as demonstrated above. The work has not undergone external peer review, and no complete Lean kernel verification is claimed.

## References

[1] J. Yan, A. Hilfinger, G. Vinnicombe and J. Paulsson. *Kinetic Uncertainty Relations for the Control of Stochastic Reaction Networks*. Physical Review Letters **123**, 108101 (2019). DOI: [10.1103/PhysRevLett.123.108101](https://doi.org/10.1103/PhysRevLett.123.108101). Published full text checked, particularly pp. 3--4, Eqs. (6)--(13).

[2] R. Ripsman, B. Kell and A. Hilfinger. *Using stationary information flows to prove kinetic uncertainty relations in biochemical control systems*. [arXiv:2512.20887v1](https://arxiv.org/html/2512.20887v1), 24 December 2025. Full HTML checked, particularly Eq. (11) and the feedback-ring paragraph in Discussion.

[3] D. F. Anderson. *Noise Tradeoffs, Stationary Information Flow, and Structural Balance in Unit-Birth Networks*. [arXiv:2605.15401v1](https://arxiv.org/html/2605.15401v1). Version identifier dated 14 May 2026; displayed manuscript date 24 August 2026. Full HTML checked. A preprint is not represented here as a published journal paper.

[4] T. Mahajan, A. Singh and R. D. Dar. *Topological Constraints on Noise Propagation in Gene Regulatory Networks*. [bioRxiv:2021.10.11.463999](https://doi.org/10.1101/2021.10.11.463999), 2021. Related published work: *Kinetic Constraints on Noise Reduction in Feedback Gene Regulatory Networks*, American Control Conference (2022), pp. 1386--1391, DOI: [10.23919/ACC53348.2022.9867374](https://doi.org/10.23919/ACC53348.2022.9867374). The author laboratory bibliography and official conference programme were checked. Only selected mirrored preprint text was accessible; mirror completeness and final conference full text were not verified.

[5] E. Weiss and M. Margaliot. *A generalization of linear positive systems with applications to nonlinear systems: Invariant sets and the Poincare--Bendixson property*. Automatica **123**, 109358 (2021). DOI: [10.1016/j.automatica.2020.109358](https://doi.org/10.1016/j.automatica.2020.109358). [arXiv:1902.01630v4](https://arxiv.org/pdf/1902.01630), particularly Sections 2.3 and 4. The full preprint was checked; the final publisher version was checked at metadata/abstract level.

[6] X. Ge and M. Arcak. *A sufficient condition for additive D-stability and application to reaction--diffusion models*. Systems & Control Letters **58**, 736--741 (2009). DOI: [10.1016/j.sysconle.2009.08.002](https://doi.org/10.1016/j.sysconle.2009.08.002). Publisher metadata, abstract and preview checked; final PDF not obtained.

[7] X. Ge and M. Arcak. *A New Sufficient Condition for Additive D-Stability and Application to Cyclic Reaction-Diffusion Models*. American Control Conference (2009), pp. 2904--2909. DOI: [10.1109/ACC.2009.5160022](https://doi.org/10.1109/ACC.2009.5160022). [Full conference paper](https://folk.ntnu.no/skoge/prost/proceedings/acc09/data/papers/0363.pdf) checked, especially Theorems 1 and 4.
