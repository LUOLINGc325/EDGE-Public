# Mixed-sign Hall optimality: an exact counterexample and a contrast theorem

**Research draft — 29 November 2026**

Collaborative multi-model research system

This manuscript has not undergone external peer review.

## Abstract

For three-dimensional composites of isotropic conducting phases with Hall
coefficients of one sign, a recent optimality theorem shows that the largest
absolute diagonal effective Hall coefficient is attained by a pure phase or
a rank-one laminate of two phases. The accompanying discussion asks whether
the same-sign assumption is necessary. We give an exact counterexample to
its removal. The two constituent phases have dimensionless conductivities
1 and 1800 and Hall coefficients -1 and 1/375. Every pure phase and every
rank-one laminate, at every fraction and orientation, has absolute diagonal
Hall coefficient at most 1. A specified four-step sequential laminate has
an exactly evaluated diagonal coefficient -1.110293819321910... . All material
parameters, layer fractions, and unnormalised layer normals are rational.
The comparison survives an explicit interval of the positive constituent
Hall coefficient, with more than 7.5% enhancement throughout that interval,
and an open neighbourhood in the complete finite-laminate parameter space.
We derive the weak-field recurrence directly from the nonsymmetric
finite-field lamination formula and provide reproducible exact certificates.
The result establishes the necessity of a sign restriction for the general
simple-laminate optimality statement; it does not determine the optimal
mixed-sign bound or the minimum lamination rank.

We also optimize the signed constituent Hall data exactly at fixed
conductivity geometry and observation direction. The resulting support
function gives a scalar necessary and sufficient criterion for beating
the complete rank-one benchmark. Combining it with published two-phase
bounds proves global pure-phase/rank-one optimality for arbitrary Hall
signs whenever the conductivity ratio is at most $17+12\sqrt2$.
The threshold is a certified positive regime, not a claimed sharp physical
transition. Finally, one finite-scale periodic construction family beats
the benchmark uniformly on the stated material interval for every
sufficiently large integer scale-separation parameter.

## 1. Question and scope

Kern and Milton [1, §4.4] prove simple-laminate optimality for the absolute
diagonal Hall coefficient when the isotropic constituent Hall coefficients
have a common sign. The allowed optimizers are a pure phase or a rank-one
laminate of two selected pure phases, with the appropriate layer direction.
The closing remark in that section leaves open whether the common-sign
restriction can be removed. The statement tested here allows constituent
volume fractions to vary freely. We compare against **all** fractions and
**all** orientations of every rank-one laminate of the specified phases.

Hierarchical laminates can reverse Hall signs even when the nonzero
constituent Hall coefficients do not change sign [2]. That phenomenon alone
does not resolve the question above: an effective sign reversal need not
exceed the largest absolute value attainable by a simple laminate. Our
construction combines opposite-sign Hall phases so that the complete simple-
laminate benchmark remains exactly 1 while a hierarchical laminate exceeds
it. The logical target is the proposed extension of the same-sign theorem,
not the established theorem itself.

The later study [4] treats sharper two-phase isotropic bounds and
multiphase bounds at prescribed fractions. The author preprint and the
relevant sections of the publisher-provided final text were inspected;
neither supplies the all-direction, all-signed-data comparison with the
complete rank-one benchmark considered here. This is a comparison of
the accessed results, not an exhaustive certificate of priority.

We work in the quasistatic weak-magnetic-field conductivity model, with a
uniform imposed magnetic induction and ideal scale separation between
successive laminations. The phases have a common constant magnetic
permeability. The admissible class consists of periodic composites and
limits of their effective conductivity and first-order Hall tensors; it
includes sequential laminates. All universal claims below refer to this
class. The conductivity and Hall units are chosen so that
the first phase has conductivity 1 and Hall coefficient -1. All comparisons
are invariant under consistent changes of those units. No constituent is
assigned zero or infinite conductivity.

## 2. Constitutive conventions and the lamination operation

For a vector $w$, let $C(w)$ denote the skew-symmetric matrix satisfying
$C(w)e=w\times e$. A material is described near zero magnetic induction by


$$
j=K(B)e,\qquad K(B)=\sigma+C(SB)+O(|B|^2),
\tag{2.1}
$$


where the zero-field conductivity $\sigma$ is symmetric positive definite.
The resistivity convention is


$$
e=\sigma^{-1}j+C(AB)j+O(|B|^2).
\tag{2.2}
$$


Consequently


$$
S=-\operatorname{Cof}(\sigma)A,
\qquad A=-\frac{\sigma S}{\det\sigma}.
\tag{2.3}
$$


Indeed, differentiating the matrix inverse in (2.1) gives
$-\sigma^{-1}C(SB)\sigma^{-1}$. The identity
$M C(w)M^T=C(\operatorname{Cof}(M)w)$, with symmetric
$M=\sigma^{-1}$, gives (2.3). The effective Hall matrix need not be
symmetric. Its diagonal entry in a unit direction u is $u^TAu$, which is
well-defined regardless of that symmetry.

For an isotropic phase of scalar conductivity s>0 and scalar Hall coefficient
a, the pair $(\sigma,S)$ is


$$
(sI,-s^2aI).
\tag{2.4}
$$


### Lemma 2.1. General finite-field lamination formula

Let $K_1$,$K_2$ be constant, possibly nonsymmetric conductivity matrices. A planar
laminate with fraction f of material 1, fraction g=1-f of material 2, and a
nonzero normal n has conductivity


$$
\mathcal L(K_1,K_2;f,n)=fK_1+gK_2
-fg\frac{(K_1-K_2)n\,n^T(K_1-K_2)}
{n^T(gK_1+fK_2)n},
\tag{2.5}
$$


whenever the denominator is nonzero.

**Proof.** If the prescribed mean electric field is e, the local fields can
be written as $e_1=e+g\alpha n$ and $e_2=e-f\alpha n$. They have
the same tangential component and the correct average. Continuity of normal
current yields


$$
\alpha=-\frac{n^T(K_1-K_2)e}{n^T(gK_1+fK_2)n}.
$$


Substitution in $fK_1e_1+gK_2e_2$ gives (2.5). Multiplication of n by
any nonzero scalar leaves the formula unchanged. $\square$

### Lemma 2.2. Exact weak-field recurrence

Suppose the children have pairs $(a,S_a)$ and $(b,S_b)$, with a,b
symmetric positive definite. Set


$$
v=(a-b)n,\qquad d=n^T(ga+fb)n.
\tag{2.6}
$$


Their laminate has


$$
c=fa+gb-\frac{fg}{d}vv^T,
\tag{2.7}
$$



$$
S_c=fS_a+gS_b-\frac{fg}{d}
\bigl[(n^Tv)I-nv^T\bigr](S_a-S_b).
\tag{2.8}
$$


Here d>0, c is symmetric positive definite, and all expressions are invariant
under rescaling the nonzero normal n.

**Proof.** Formula (2.7) is (2.5) at B=0. Put
$P=C(S_aB)$, $Q=C(S_bB)$, and $h=(P-Q)n$. Since P,Q are
skew-symmetric, the first variation of the denominator in (2.5) is zero.
The first variation of its numerator is $hv^T-vh^T$. This matrix is
$C(v\times h)$, and, on writing $w=(S_a-S_b)B$,


$$
v\times h=v\times(w\times n)=(n^Tv)w-n(v^Tw).
$$


Thus the first-order skew matrix is exactly C of the right-hand side of
(2.8) applied to B. No interchange with an unproved numerical derivative is
used. Equivalently, if the field concentration matrices are
$E_a=I-gnv^T/d$ and $E_b=I+fnv^T/d$, (2.8) is
$f\operatorname{Cof}(E_a)^TS_a+g\operatorname{Cof}(E_b)^TS_b$,
consistent with [2, Eq. (11)].

For positive definiteness, the zero-field local fields obey


$$
e^Tce=f e_1^Tae_1+g e_2^Tbe_2.
$$


When $0\lt f\lt 1$ and e≠0, their average is e, so they cannot both vanish. The
right-hand side is positive. At f=0 or f=1, c is respectively b or a. Finally
d>0 follows directly from positive definiteness of ga+fb. $\square$

## 3. The complete rank-one benchmark

For two isotropic phases $(s_1,a_1)$ and $(s_2,a_2)$, let f be the
fraction of phase 1 and let $\hat n$ be the unit layer normal.
Substitution in Lemma 2.2 and (2.3) gives


$$
A=A_\perp I+(A_\parallel-A_\perp)\hat n\hat n^T,
\tag{3.1}
$$



$$
A_\parallel=
\frac{fs_1^2a_1+(1-f)s_2^2a_2}{[fs_1+(1-f)s_2]^2},
\qquad
A_\perp=
\frac{fs_1a_1+(1-f)s_2a_2}{fs_1+(1-f)s_2}.
\tag{3.2}
$$


For every unit measurement direction u, the quantity $u^TAu$ is the
convex combination of the two values in (3.2) with weights
$(u^T\hat n)^2$ and $1-(u^T\hat n)^2$. The transverse value is
itself a positive-weight mean of a1,a2. Therefore the pure/rank-one absolute
benchmark is


$$
M_1=\max\left\{|a_1|,|a_2|,
\max_{0\le f\le1}|A_\parallel(f)|\right\}.
\tag{3.3}
$$


This proves that the comparison covers every orientation, not just a fixed
normal. For completeness, the inner maximum admits a finite exact optimizer.
Set $C=s_2^2a_2$, $D=s_1^2a_1-C$, $b=s_2$, and $d=s_1-s_2$. The axial curve is
$q(f)=(C+Df)/(b+df)^2$, and


$$
q'(f)=\frac{Db-2dC-dDf}{(b+df)^3}.
\tag{3.4}
$$


It suffices to evaluate f=0, f=1, and
$f_*=(Db-2dC)/(dD)$ whenever dD≠0 and $0\lt f_*\lt 1$. Zeros of q cannot be
positive maxima of |q|. If d=0, q is affine; if D=0, its constant numerator
divided by a positive affine square is monotone in absolute value unless
constant. These endpoint cases include equal conductivities, vanishing Hall
coefficients, and the identically zero response. For any finite list of
phases, taking the maximum of (3.3) over all unordered pairs and pure phases
gives the corresponding full simple-laminate benchmark.

## 4. Exact counterexample

### Theorem 4.1. Opposite-sign phases can beat all simple laminates

Let phase 0 have $(s_0,a_0)=(1,-1)$ and phase 1 have
$(s_1,a_1)=(1800,1/375)$. Their complete pure/rank-one benchmark is
$M_1=1$. There is a four-step sequential laminate of these phases with


$$
A_{33}^*=-\frac{5713761221733397300916677497}
{5146170430114582742049054580}
\lt -\frac{111}{100}.
\tag{4.1}
$$


**Construction.** Start with $C_0$=phase 0. At each row below laminate the
previous composite with the new pure phase, assigning fraction f to the
previous composite. Each step has its own, successively larger spatial scale.

| Composite | Previous-composite fraction f | New pure phase | Unnormalised normal n |
|---|---:|---:|---|
| $C_1$ | 9/25 | 1 | (0,0,1) |
| $C_2$ | 13/20 | 0 | (7,0,2) |
| $C_3$ | 97/100 | 1 | (2,3,6) |
| C4 | 1/150 | 0 | (2,-3,6) |

The final phase-1 volume fraction is 5419/1875000. That value is descriptive;
the competing simple laminates are allowed every fraction.

**Proof of the benchmark.** Let t∈[0,1] be the high-conductivity fraction in
any rank-one competitor. Its axial Hall value is


$$
q(t)=\frac{-1+8641t}{(1+1799t)^2}.
\tag{4.2}
$$


The inequality q(t)≥-1 follows from


$$
(1+1799t)^2+(-1+8641t)=12239t+3236401t^2\ge0.
\tag{4.3}
$$


The inequality $q(t)\lt 1$ follows from


$$
(1+1799t)^2-(-1+8641t)=2-5043t+3236401t^2>0.
\tag{4.4}
$$


The quadratic on the right has positive leading coefficient and negative
discriminant, $5043^2-8\cdot1799^2=-459359$. Equation (3.3) now gives
M1≤1, while pure phase 0 attains 1.

**Proof of the composite value.** The pure pairs are (I,I) and
(1800I,-8640I). Apply (2.7)–(2.8) in the four listed rows and finally use
(2.3). This is a finite calculation over the rational numbers. Appendix A
gives the resulting exact conductivity and S matrices, so that the final
matrix multiplication and determinant in (2.3) can be checked separately.
It gives (4.1), and the exact positive excess above 1 is


$$
|A_{33}^*|-1=
\frac{567590791618814558867622917}
{5146170430114582742049054580}>\frac{11}{100}.
\tag{4.5}
$$


All four denominators and all four zero-field conductivity matrices are
admissible by Lemma 2.2. The certificate also checks their leading principal
minors exactly. This proves the claim. $\square$

The component in (4.1) is already the third diagonal entry in the displayed
coordinate system. The proof does not require an optimized direction,
rounding an eigenvector, or identifying a possibly nonsymmetric Hall matrix
with a symmetric one.

## 5. An explicit stable material interval and an open family

### Theorem 5.1. Uniform enhancement on an interval

Keep both conductivities, the phase-0 Hall coefficient, and all four
lamination rows fixed. Replace the phase-1 Hall coefficient by h. For every


$$
\frac1{400}\le h\le\frac1{374},
\tag{5.1}
$$


the full pure/rank-one benchmark remains exactly 1, whereas the constructed
laminate satisfies $|A_{33}^*(h)|>1+3/40$.

**Proof.** For a rank-one laminate the axial numerator is
$N_h(t)=-1+(3240000h+1)t$. The sum of this numerator and its positive
denominator is nonnegative for t≥0 and h≥0. The difference is


$$
2+(3597-3240000h)t+3236401t^2.
\tag{5.2}
$$


For t≥0 it decreases with h, so it is enough to use h=1/374. At that
endpoint its linear coefficient is -947361/187 and its discriminant is


$$
-\frac{7896788231}{34969}\lt 0.
\tag{5.3}
$$


Hence every axial magnitude is at most 1. The transverse and pure values
are also at most 1 because $0\lt h\lt 1$ and $a_0$=-1. Pure phase 0 still attains 1.

For a fixed zero-field geometry, (2.8) is linear in the constituent S
matrices, while (2.7) is independent of h. Direct rational evaluation gives


$$
A_{33}^*(h)=
-\frac{9\left[\begin{gathered}
114521664223029906031598850000h\\
+329471253375631061795367233
\end{gathered}\right]}
{5146170430114582742049054580}.
\tag{5.4}
$$


It is negative and strictly decreasing on (5.1). At the lower endpoint,


$$
\begin{aligned}
-A_{33}^*(1/400)&=
\frac{2770989362699426220934639611}
{2573085215057291371024527290}\\
&=1.076913172748430\ldots>1+\frac3{40}.
\end{aligned}
\tag{5.5}
$$


This proves the uniform claim. $\square$

### Corollary 5.2. Stability in the full finite-dimensional parameters

There is an open neighbourhood of the parameter tuple in Theorem 4.1 in
which the four-step laminate still beats the entire pure/rank-one benchmark.
Here the parameters include both positive conductivities, both scalar Hall
coefficients, the four fractions in (0,1), and the four nonzero normals.

**Proof.** On this admissible domain, every recurrence denominator is positive
and every conductivity determinant is positive. The resulting $A_{33}$ is a
continuous rational function of the parameters. The benchmark is continuous
as well: by (3.1)–(3.3), it is the maximum of continuous functions over the
compact fraction interval and unit measurement directions. Positive
conductivities provide a common lower bound for the denominators in a
neighbourhood, so the required continuity is uniform. The difference
$|A_{33}^*|-M_1$ is therefore continuous. It is strictly positive at the
specified point by (4.5), and remains positive on an open neighbourhood. $\square$

The corollary is an existence statement for an open parameter neighbourhood;
it does not assign a numerical manufacturing-tolerance radius. The explicit
interval (5.1) is a separate quantitative material tolerance with all
geometric parameters fixed.

## 6. Periodic realization, complete flux convergence, and the Hall derivative

This section constructs periodic two-phase media at finite scale ratios and
proves convergence of their complete effective Hall matrices to the
four-step sequential laminate. The proof uses the multiscale compactness
and strong–weak product results of Allaire and Briane [3, Theorems 2.5–2.6]
in a periodic imposed-mean-field cell problem. The identification is made
through the full averaged current, including its skew contribution. A
separate complex-parameter argument then justifies the weak-field limit.

### 6.1. Fixed coarse cell and explicit microscopic coefficients

Let $Y=\mathbb R^3/\mathbb Z^3$ be the unit three-torus, with volume one.
Use the four fractions and integer normals of Theorem 4.1:


$$
(f_1,f_2,f_3,f_4)=
\left(\frac9{25},\frac{13}{20},\frac{97}{100},\frac1{150}\right),
$$



$$
n_1=(0,0,1),\quad n_2=(7,0,2),\quad
n_3=(2,3,6),\quad n_4=(2,-3,6).
\tag{6.1}
$$


For j=1,...,4 define the periodic layer indicator


$$
\chi_j(y)=\boldsymbol 1_{[0,f_j)}(\{n_j\cdot y\}),
\tag{6.2}
$$


where braces denote fractional part. Each indicator has mean $f_j$; multiplying
a nonzero integer normal into the torus coordinate preserves the uniform
distribution of the resulting circle coordinate. The indicator selects the
previous-composite portion of the corresponding lamination row.

Keep the coarsest pattern $\chi_4(x)$ fixed on Y. For an integer N≥2,
place the three finer patterns at scales $N^{-1},N^{-2},N^{-3}$. Write


$$
\begin{aligned}
\theta(x,y_1,y_2,y_3)
={}&\chi_4(x)[1-\chi_3(y_1)]\\
&+\chi_4(x)\chi_3(y_1)\chi_2(y_2)[1-\chi_1(y_3)].
\end{aligned}
\tag{6.3}
$$


This function takes only the values zero and one, and selects phase 1.
Its nested structure reproduces the four construction rows: if the fourth
row selects its new phase, the material is phase 0; otherwise the third row
selects phase 1 or enters the second row, and so on.

Fix a real unit magnetic direction $b$ and let $C(w)e=w\times e$. To include the
material interval of Theorem 5.1, allow


$$
h\in I_h=\left[\frac1{400},\frac1{374}\right],\qquad
K_0(z)=I+zC(b),\qquad
K_1(z,h)=1800I-3240000h\,zC(b).
\tag{6.4}
$$


The physical magnetic scalar is real; its complex extension z will be used
only to prove convergence of the derivative at zero. Define


$$
\begin{aligned}
\mathbb K(x,y_1,y_2,y_3;z,h)
&=K_0(z)+\theta(x,y_1,y_2,y_3)[K_1(z,h)-K_0(z)],\\
K_N(x;z,h)
&=\mathbb K(x,Nx,N^2x,N^3x;z,h).
\end{aligned}
\tag{6.5}
$$


For every finite N this is a genuine two-phase coefficient, periodic on the
same fixed unit cell Y. All scale frequencies and normals are integral, so
no mismatch of periodic boundary values occurs. The ratios between adjacent
scales are 1/N. The coefficient entries are finite sums of products of a
bounded function of x and bounded periodic functions of the separate fast
variables. Thus the coefficient class is precisely one of the sufficient
classes in [3, Remark 2.13(1)(iii)]. No regularity of an indicator across its
plane interfaces is assumed.

### 6.2. The complete effective matrix of each periodic approximant

For a mean electric field e, let $u_{N,e}(z,h)$ be the mean-zero periodic
corrector satisfying


$$
\int_Y \nabla\overline v\cdot K_N(x;z,h)
\bigl(e+\nabla u_{N,e}(x;z,h)\bigr)\,dx=0
\quad\text{for every }v\in H^1_\#(Y).
\tag{6.6}
$$


The total potential is affine plus a periodic corrector; its electric field
$E_{N,e}=e+\nabla u_{N,e}$ is periodic and has mean e. Define the complete
effective matrix by its average current:


$$
F_N(z,h)e=\int_Y K_N(x;z,h)E_{N,e}(x;z,h)\,dx.
\tag{6.7}
$$


Equation (6.7), and not only the divergence of that current, is the quantity
whose limit is required for a Hall coefficient.

For real z, the symmetric part of each microscopic phase is I or 1800I.
The cell problem is therefore uniformly coercive and has a unique
mean-zero solution. The complex extension is also uniformly coercive on


$$
D=\{z\in\mathbb C:|z|\lt 1/20\}.
\tag{6.8}
$$


Indeed, since $\|C(b)\|=1$, for every complex vector ξ,


$$
\operatorname{Re}\bigl(\overline\xi^T K_i(z,h)\xi\bigr)
\ge\bigl(s_i-|z|\,|S_i|\bigr)|\xi|^2.
\tag{6.9}
$$


Uniformly in h∈$I_h$ and z∈D, one may use


$$
\alpha=\frac{19}{20},\qquad \beta=2234,
\qquad
\operatorname{Re}(\overline\xi^T K_N\xi)\ge\alpha|\xi|^2,
\quad \|K_N\|\le\beta.
\tag{6.10}
$$


For phase 1 the relevant estimates are
$1800-162000/374>\alpha$ and
$1800+162000/374\lt \beta$; for phase 0 they are 19/20 and 21/20.
The value 2234 covers the entire h interval, not only the primary point.

Taking v=$u_{N,e}$ in the cell equation gives the estimates


$$
\|\nabla u_{N,e}\|_{L^2(Y)}\le\frac\beta\alpha|e|,
\qquad
\|E_{N,e}\|_{L^2(Y)}\le L|e|,
\qquad L=1+\frac\beta\alpha,
\tag{6.11}
$$


and consequently $\|F_N(z,h)\|\le\beta L$, independently of N.
The same cell identity shows that the effective matrix itself retains
Hermitian coercivity:


$$
\begin{aligned}
\overline e^TF_N(z,h)e
&=\int_Y\overline{E_{N,e}}^TK_NE_{N,e},\\
\operatorname{Re}(\overline e^TF_N(z,h)e)
&\ge\alpha\int_Y|E_{N,e}|^2\ge\alpha|e|^2.
\end{aligned}
\tag{6.12}
$$


The first equality uses (6.6) to remove the corrector from the test factor;
the last inequality uses $\int_YE_{N,e}=e$. In particular $F_N$ is
invertible throughout D, with $\|F_N^{-1}\|\le1/\alpha$.

### 6.3. Real-parameter multiscale convergence identifies the full flux

Fix h∈$I_h$, real t∈D, and a real mean field e. The uniform corrector bound
allows the multiscale gradient compactness theorem [3, Theorem 2.6] to be
applied on the fundamental cube. Periodic $H^1$ is a closed subspace, so the
weak macroscopic limit remains periodic. Along a subsequence,


$$
E_{N,e}\xrightarrow{\text{four-scale}}
E=e+\nabla_x u_0+\nabla_{y_1}u_1+
\nabla_{y_2}u_2+\nabla_{y_3}u_3.
\tag{6.13}
$$


Here $u_0$ is mean-zero and periodic in x; for k=1,2,3, $u_k$ depends on
$(x,y_1,\ldots,y_k)$, is periodic in its fast variables, and is chosen
mean-zero in $y_k$. Each $\nabla_{y_k}u_k$ belongs to $L^2$ on the corresponding
product torus.

By the separated-product property of (6.5) and [3, Remark 2.13(1)(iii)],
every entry of $K_N$ converges to the corresponding entry of $\mathbb K$
in the multiscale sense together with convergence of its $L^2$ norm. This is
the strong coefficient condition (2.4) of that reference. The strong–weak
product theorem [3, Theorem 2.5] therefore gives, component by component,


$$
\lim_{N\to\infty}\int_Y K_N(x;t,h)E_{N,e}(x;t,h)\,dx
=\int_{Y\times Y^3}\mathbb K(x,y;t,h)E(x,y)\,dx\,dy.
\tag{6.14}
$$


Each of the three vector components in (6.14) is tested against the constant
function one. Thus (6.14) identifies the full mean current, not merely a
distributional divergence. Varying e through the three coordinate vectors
will identify all nine effective-matrix entries.

For completeness, the limiting corrector equations follow directly from
(6.6). For smooth periodic vk, substitute


$$
\begin{aligned}
v_N(x)={}&v_0(x)+N^{-1}v_1(x,Nx)\\
&+N^{-2}v_2(x,Nx,N^2x)
+N^{-3}v_3(x,Nx,N^2x,N^3x).
\end{aligned}
\tag{6.15}
$$


After differentiation, the leading gradient is
$\nabla_xv_0+\sum_{k=1}^3\nabla_{y_k}v_k$ evaluated at the fast
variables; all other terms are uniformly O(1/N). Multiplying the smooth multiscale test gradient into the strongly
convergent coefficient first, and then applying the strong–weak
product result, yields


$$
\int_{Y\times Y^3}\mathbb K(t,h)
\left(e+\nabla_xu_0+\sum_{k=1}^3\nabla_{y_k}u_k\right)
\cdot\left(\nabla_xv_0+\sum_{k=1}^3\nabla_{y_k}v_k\right)=0.
\tag{6.16}
$$


Density extends (6.16) to the corresponding product of periodic Sobolev
spaces. Its solution is unique with the stated normalizations. Indeed, the
gradient components at distinct scales are orthogonal in $L^2$: integration
over the fastest variable in any cross term gives zero. Consequently, if
$DU=\nabla_xu_0+\sum_k\nabla_{y_k}u_k$, then


$$
\|DU\|_{L^2}^2=
\|\nabla_xu_0\|_{L^2}^2+
\sum_{k=1}^3\|\nabla_{y_k}u_k\|_{L^2}^2.
\tag{6.17}
$$


Coercivity applied to the difference of two solutions makes every term in
(6.17) vanish; their mean-zero normalizations then give equality of the
solutions. It follows that the limits (6.13)–(6.14) hold for the full
sequence, not just a subsequence. This argument is the explicit periodic
mean-field version of the variational construction in [3, Theorem 2.11];
it does not assume that a Dirichlet solution alone determines a skew tensor.

### 6.4. Elimination of the fast variables yields the stated laminate

Let $\mathcal L$ be the full, possibly nonsymmetric lamination operation
in (2.5). Define


$$
\begin{aligned}
C_1(z,h)&=\mathcal L(K_0(z),K_1(z,h);f_1,n_1),\\
C_2(z,h)&=\mathcal L(C_1(z,h),K_0(z);f_2,n_2),\\
C_3(z,h)&=\mathcal L(C_2(z,h),K_1(z,h);f_3,n_3),\\
F_{\mathrm{seq}}(z,h)&=
\mathcal L(C_3(z,h),K_0(z);f_4,n_4).
\end{aligned}
\tag{6.18}
$$


These are the four original construction rows, with the previous composite
always occupying the listed fraction. For real t, solving (6.16) first in
$y_3$ replaces its active phase-0/phase-1 laminate by $C_1$. Solving next in $y_2$
replaces the second row by $C_2$, and solving in $y_1$ gives $C_3$. The remaining
coarse coefficient on the fixed cell is


$$
K_{\mathrm{out}}(x;t,h)=
\chi_4(x)C_3(t,h)+[1-\chi_4(x)]K_0(t).
\tag{6.19}
$$


At every elimination step the defining object is the averaged flux for the
mean field inherited from the coarser variables. The operation is linear in
that field and is exactly the cell average computed in (2.5). This is the
flux form of the iterative elimination in [3, Corollary 2.12, equation
(2.8)]. In particular, averaging (6.14) successively gives


$$
\begin{aligned}
\int_{Y\times Y^3}\mathbb K(t,h)E
&=\int_YK_{\mathrm{out}}(x;t,h)
\bigl(e+\nabla_xu_0(x;t,h)\bigr)\,dx\\
&=F_{\mathrm{seq}}(t,h)e.
\end{aligned}
\tag{6.20}
$$


The coarse corrector $u_0$ generally does not vanish: it is the corrector for
the final fixed-period laminate (6.19). Its flux is evaluated exactly by the
last line of (6.18). Equations (6.14) and (6.20) establish


$$
F_N(t,h)\longrightarrow F_{\mathrm{seq}}(t,h)
\quad\text{as complete matrices, for every fixed real }t\in D.
\tag{6.21}
$$


For complex z∈D, each operation in (6.18) is also well-defined and
holomorphic. A periodic laminate inherits the Hermitian coercivity of its
children by the argument in (6.12). Its denominator
$n^T(gK_1+fK_2)n$ consequently has real part at least
$\alpha|n|^2>0$ for a real nonzero n. No pole of the rational lamination
formula occurs in D.

### 6.5. Locally uniform analytic convergence and Hall coefficients

For fixed h and b, the cell operator in (6.6) is a bounded holomorphic
operator family on the mean-zero periodic $H^1$ space. It is invertible at
every z∈D by (6.10). Its inverse, the correctors, and $F_N$(z,h) are
holomorphic there. Equation (6.11) bounds the effective matrices locally
uniformly independently of N.

Normal-family compactness gives a locally uniformly convergent subsequence
of any subsequence of $F_N$. By (6.21), every such holomorphic limit equals
$F_{\mathrm{seq}}$ on the real interval D∩R. The identity theorem therefore makes it
equal to $F_{\mathrm{seq}}$ throughout D. Uniqueness of all subsequential limits gives


$$
F_N(\cdot,h)\longrightarrow F_{\mathrm{seq}}(\cdot,h)
\quad\text{locally uniformly on }D.
\tag{6.22}
$$


The inverse matrices $R_N=F_N^{-1}$ and
$R_{\mathrm{seq}}=F_{\mathrm{seq}}^{-1}$ are holomorphic and bounded by
1/α. Their convergence is also locally uniform, since


$$
R_N-R_{\mathrm{seq}}
=R_N(F_{\mathrm{seq}}-F_N)R_{\mathrm{seq}}.
\tag{6.23}
$$


Cauchy's integral formula on any circle $|z|=\rho\lt 1/20$ now proves directly that


$$
R_N'(0,h)\longrightarrow R_{\mathrm{seq}}'(0,h).
\tag{6.24}
$$


This proves the interchange needed for the Hall response at the level of
the effective resistivity itself. It does not presume that differentiating
a merely pointwise real homogenization limit is valid.

To identify (6.24) with the Hall convention, note that for real t the local
coefficients satisfy $K_N(-t,h)=K_N(t,h)^T$. Periodic homogenization commutes
with transposition. One way to verify this is to pair the corrector for K
and mean e with the corrector for $K^T$ and mean d; adding each corrector
gradient to the opposite flux average shows
$d^TF(K)e=e^TF(K^T)d$. Hence


$$
F_N(-t,h)=F_N(t,h)^T,\qquad
R_N(-t,h)=R_N(t,h)^T,
\tag{6.25}
$$


and $R_N'(0,h)$ is skew-symmetric. If axl is the inverse of the map C on
skew matrices, the effective Hall column in direction b is


$$
A_N(h)b=\operatorname{axl}R_N'(0,h).
\tag{6.26}
$$


Repeating the argument for the three coordinate directions b gives


$$
A_N(h)\longrightarrow A_{\mathrm{seq}}(h)
\tag{6.27}
$$


as complete Hall matrices. The derivative of the recursive expression
(6.18) is exactly the weak-field recurrence in Lemma 2.2, so the limiting
entry in (6.27) is the exact rational $A_{33}$ of Theorem 4.1, or its affine
h-dependent expression (5.4). At z=0 the effective conductivities are SPD
and independent of h; the inverse passage is therefore consistent with
$A=-\sigma S/\det\sigma$.

### 6.6. Persistence for finite scale ratios

For the primary point h=1/375, (6.27) and the strict gap (4.5) already imply
that every sufficiently large integer N gives a finite-scale periodic
two-phase composite with $|(A_N)_{33}|>1$. More generally, any enhancement
strictly below the ideal value 0.110293819321910... is attained for all
sufficiently large N. This is an existence statement; it supplies no
numerical threshold for N.

The conclusion can also be made uniform over the explicit interval $I_h$.
Here is an elementary uniformity argument, so that compactness of the
material interval is not used without a bound. Let h,h'∈$I_h$ and set
$\delta=3240000|z||h-h'|$. The local coefficient difference has norm at
most δ. Subtracting the two cell equations and testing with the difference
of their correctors gives


$$
\|\nabla u_{N,e}(z,h)-\nabla u_{N,e}(z,h')\|_{L^2}
\le\frac\delta\alpha L|e|.
\tag{6.28}
$$


Using (6.7) to compare the fluxes consequently yields


$$
\|F_N(z,h)-F_N(z,h')\|\le\delta L^2,
\qquad
\|R_N(z,h)-R_N(z,h')\|
\le\alpha^{-2}\delta L^2.
\tag{6.29}
$$


Cauchy's formula on |z|=ρ gives the scale-independent Lipschitz estimate


$$
\|R_N'(0,h)-R_N'(0,h')\|
\le3240000\alpha^{-2}L^2|h-h'|.
\tag{6.30}
$$


The same estimate holds for the limit, by (6.24). A finite-net argument on
the compact interval $I_h$ upgrades the pointwise convergence of each Hall
entry to uniform convergence in h. Therefore there exists a finite integer
$N_0$ such that, for every N≥$N_0$ and every h∈$I_h$,


$$
|(A_N(h))_{33}|>1+\frac3{80}.
\tag{6.31}
$$


Indeed, the ideal interval has a strict gap greater than 3/40 by Theorem
5.1, and the uniform error can be made smaller than 3/80. The pure/rank-one
benchmark depends only on the two phases and remains exactly 1 throughout
that interval, independently of N. A possible change of the exact phase
fraction in a finite periodic approximant is irrelevant to this comparison,
which allows all competing rank-one fractions.

The argument establishes finite periodic realizability within the local
weak-field conduction model. It does not give a useful manufacturing scale
ratio, a convergence rate, an interface-resistance model, or a strong-field
performance claim. The external input from [3] is the real multiscale
compactness, product convergence, and admissible coefficient class. The
periodic complete-flux identification and the holomorphic resistivity
derivative argument above are supplied explicitly here.

## 7. Optimal signed Hall data at fixed geometry

The counterexample above leaves a complementary question: how large must the
conductivity contrast be before a two-phase geometry can outperform its
complete rank-one benchmark? We give an exact criterion that separates the
geometry from the constituent Hall data, and then prove that no such
improvement is possible when the contrast is at most
$17+12\sqrt2$. The criterion is an equivalence for each actual geometry.
The contrast theorem is a sufficient universal regime; its endpoint is not
claimed to be the sharp physical threshold.

Throughout this section, $0\lt a\lt b$ are the two scalar conductivities and
$S_a,S_b\in\mathbb R$ are their weak-field conductivity coefficients.
Their Hall coefficients are $\alpha_a=-S_a/a^2$ and
$\alpha_b=-S_b/b^2$. All microstructures belong to the uniformly elliptic
weak-field homogenization class used above, with constant magnetic
permeability and with the two phase fractions allowed to vary. The
effective tensors may be fully anisotropic, and the Hall tensor need not
be symmetric. Equal conductivities are treated separately below.

### 7.1. The exact support function of the complete rank-one benchmark

Put $d=b-a$ and introduce the affine interpolant


$$
\ell_S(z)=\frac{(b-z)S_a+(z-a)S_b}{b-a}=mz+c.
\tag{7.1}
$$


By the rank-one formulas in Section 3, the pure-phase and all-orientation
rank-one absolute benchmark is exactly


$$
R_{a,b}(S_a,S_b)=\max_{a\le z\le b}\frac{|\ell_S(z)|}{z^2}.
\tag{7.2}
$$


The transverse Hall value of a simple laminate is a positive-weight mean
of $\alpha_a,\alpha_b$, and these two pure values are already included
at the endpoints of (7.2). Consequently no additional orientation
optimization is missing. For $a\lt b$, $R_{a,b}$ is a norm on
$\mathbb R^2$. In particular, it vanishes only for $S_a=S_b=0$.
Its unit ball is compact, since its endpoint constraints give
$|S_a|\le a^2$ and $|S_b|\le b^2$.

For any real $t$, define


$$
H_{a,b}(t)=\max_{R_{a,b}(S_a,S_b)\le1}\ell_S(t).
\tag{7.3}
$$


Central symmetry of the unit ball implies that the same maximum results
if $\ell_S(t)$ is replaced by $|\ell_S(t)|$.

**Proposition 7.1 (exact support function).** Define


$$
m_*=
\begin{cases}
\displaystyle\frac{a^2+b^2}{b-a},&b/a\le1+\sqrt2,\\[6pt]
2a(1+\sqrt2),&b/a\ge1+\sqrt2.
\end{cases}
\tag{7.4}
$$


If $b/a\le1+\sqrt2$, then


$$
H_{a,b}(t)=
\begin{cases}
a^2+m_*(a-t),&t\le a,\\
t^2,&a\le t\le b,\\
b^2+m_*(t-b),&t\ge b.
\end{cases}
\tag{7.5}
$$


If $b/a\ge1+\sqrt2$, put $z_*=a(1+\sqrt2)=m_*/2$. Then


$$
H_{a,b}(t)=
\begin{cases}
a^2+m_*(a-t),&t\le a,\\
t^2,&a\le t\le z_*,\\
m_*t-m_*^2/4,&t\ge z_*.
\end{cases}
\tag{7.6}
$$


The formulas agree at every branch boundary. In particular, $H_{a,b}$
is increasing on $[a,\infty)$ and
$H_{a,b}(t)\le t^2$ for $a\le t\le b$.

**Proof.** The unit-ball condition is
$-z^2\le mz+c\le z^2$ for all $z\in[a,b]$. Define


$$
\phi(m)=\min_{a\le z\le b}(z^2-mz)
=
\begin{cases}
a^2-am,&m\le2a,\\
-m^2/4,&2a\le m\le2b,\\
b^2-bm,&m\ge2b.
\end{cases}
\tag{7.7}
$$


For a fixed slope $m$, the allowable intercepts are precisely
$-\phi(-m)\le c\le\phi(m)$. Their interval is nonempty if and only if
$\phi(m)+\phi(-m)\ge0$. This condition is even in $m$. For $m\ge0$,
$\phi(-m)=a^2+am$. The constraint is automatic up to $m=2a$;
in the middle branch it is
$m^2-4am-4a^2\le0$. If its positive root
$2a(1+\sqrt2)$ occurs before $2b$, it is the terminal slope.
Otherwise the final linear branch gives the terminal slope
$(a^2+b^2)/(b-a)$. Thus the feasible slopes form exactly
$[-m_*,m_*]$.

For the support problem, the best intercept is $c=\phi(m)$, so


$$
H_{a,b}(t)=\max_{-m_*\le m\le m_*}\{mt+\phi(m)\}.
\tag{7.8}
$$


When $t\le a$, the maximum occurs at $m=-m_*$.
On the quadratic branch the maximizing slope is $m=2t$, as long as
that slope is feasible. Once $2t$ reaches the terminal positive slope,
the maximum occurs there. In the low-contrast case there is additionally
the final linear branch of $\phi$, beginning at $2b$. These observations
give (7.5) and (7.6), including all equalities at their endpoints.
The inequality on $[a,b]$ also follows immediately from the defining
unit-ball constraint. $\square$

For later use, a support maximizer for every $t\lt a$ is the same pair


$$
S_a^{\rm opt}=a^2,\qquad
S_b^{\rm opt}=a^2-m_*(b-a).
\tag{7.9}
$$


Its rank-one norm is exactly one. When $b/a\ge1+\sqrt2$, this follows
also from the two opposite contacts
$\ell_S(a)=a^2$ and $\ell_S(z_*)=-z_*^2$.

### 7.2. An exact criterion for each geometry and measurement direction

Fix a two-phase geometry $\mathcal G$, including its phase fraction, and
a unit vector $e\in\mathbb R^3$. Denote its zero-field conductivity by
$\sigma_{\mathcal G}^*$, and show the dependence of its Hall tensor on
the constituent data as $A_{\mathcal G}^*(S_a,S_b)$. Define


$$
x_e^2=\frac{\det\sigma_{\mathcal G}^*}
                 {e^T\sigma_{\mathcal G}^*e},
\qquad
w_e=-x_e^2\,e^TA_{\mathcal G}^*(0,1)e.
\tag{7.10}
$$


These quantities depend only on the conductivity geometry and the
direction. The coefficient $w_e$ is a normalized response, not a phase
fraction, and can be negative.

**Proposition 7.2 (optimal material data at fixed geometry).** For
$t_e=a+(b-a)w_e$,


$$
\sup_{(S_a,S_b)\ne(0,0)}
\frac{|e^TA_{\mathcal G}^*(S_a,S_b)e|}
     {R_{a,b}(S_a,S_b)}
=\frac{H_{a,b}(t_e)}{x_e^2}.
\tag{7.11}
$$


In particular, the geometry obeys the rank-one absolute benchmark for
every pair of real Hall coefficients in direction $e$ if and only if
$H_{a,b}(t_e)\le x_e^2$.

**Proof.** At fixed zero-field conductivity, the weak-field effective
response is linear in $S_a,S_b$. This follows, for example, from the
zero-field corrector formula
$S^*=\langle\operatorname{Cof}(E)^T S\rangle$.
A common constituent value $S_a=S_b=s$ yields $S^*=sI$.
Indeed, adding the constant skew matrix $C(sB)$ to the microscopic
conductivity leaves the potential equation unchanged, because
$\nabla\cdot(C(sB)\nabla u)=0$; its mean flux changes by
$C(sB)\langle E\rangle$. This is the translation identity [1,
Eq. (22)].

Using $A^*=-\sigma^*S^*/\det\sigma^*$ and (7.10), linearity therefore
gives the exact identity


$$
-x_e^2 e^TA_{\mathcal G}^*(S_a,S_b)e
=S_a+(S_b-S_a)w_e=\ell_S(t_e).
\tag{7.12}
$$


No division by $S_b-S_a$ is used, so equal data and every ordering or
sign pattern are included. For nonzero data, divide by their positive
norm $R_{a,b}$ and apply (7.3); conversely a maximizing point exists
by compactness and gives equality. The linear functional is nonzero,
since its two phase weights sum to one, so a support maximizer lies on
the unit sphere. The omitted zero-norm data produce zero effective
Hall response. $\square$

### 7.3. The anisotropic reduction and the required published bound

We record the precise input from [1, Eqs. (17), (45)–(47)] and derive
the form needed here. This also specifies why the input applies to
nonsymmetric effective Hall tensors and to arbitrary signed phase data.

**Lemma 7.3.** For every geometry and direction in Proposition 7.2,
$a\le x_e\le b$ and


$$
L(x_e)\le w_e\le U(x_e),\qquad
U(x)=\frac{x-a}{b-a},
\tag{7.13}
$$


where


$$
L(x)=
\frac{(x-a)(2x+a-b+2\sqrt{ab})}
     {(b-a)(a+b+2\sqrt{ab})}.
\tag{7.14}
$$


**Proof of the reduction.** Choose coordinates with $e=e_3$, suppress
the star and geometry labels, and write


$$
\sigma=\begin{pmatrix}Q&u\\u^T&c\end{pmatrix},
\qquad P=Q-\frac{uu^T}{c}.
\tag{7.15}
$$


Here $c>0$ and $P$ is positive definite. The Hall-preserving
construction in [1, Eq. (17)] is detailed in [5, SI.A,
Eqs. (S57)–(S61)]. Its relevant invariants can also be checked directly
using Lemma 2.2. First reflect the material in the transverse plane and
laminate it with its reflected copy in equal fractions, normal to $e_3$.
The resulting conductivity is $\operatorname{diag}(P,c)$, its
axial couplings in $S$ vanish, and its axial $S$-value is


$$
s=S_{33}+\frac{\sigma_{13}S_{13}+\sigma_{23}S_{23}}{c}.
\tag{7.16}
$$


Since $\det P=\det\sigma/c$, its axial Hall component is


$$
-\frac{s}{\det P}
=-\frac{\sigma_{13}S_{13}+\sigma_{23}S_{23}+cS_{33}}
        {\det\sigma}
=A_{33}.
\tag{7.17}
$$


This calculation uses the third column of $S$, with no symmetry
assumption on $S$.

Write $P=\bigl(\begin{smallmatrix}p&r\\r&q\end{smallmatrix}\bigr)$.
A second equal-fraction lamination with a copy reflected in the
$e_1,e_3$ plane, with layer normal $e_1$, gives transverse conductivity
$\operatorname{diag}(p,q-r^2/p)$. It leaves its determinant and the
axial value $s$ unchanged, and makes $S$ diagonal. Finally make a
columnar square checkerboard from this material and its 90-degree
rotation about $e_3$. Its transverse zero-field conductivity is
$\sqrt{\det P}\,I_2$.

For completeness, this last equality follows from planar duality rather
than an arithmetic averaging assumption. Both checkerboard conductivities
have determinant $\Delta=\det P$. With
$J=\bigl(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\bigr)$, the dual
conductivity of a symmetric planar matrix $K$ is
$J^TK^{-1}J=K/\Delta$. Rotating a divergence-free flux into a
curl-free field, and vice versa, shows that the effective dual matrix is
$J^T(K^*)^{-1}J$. Homogenization commutes with positive scalar
rescaling, hence
$J^T(K^*)^{-1}J=K^*/\Delta$, which gives
$\det K^*=\Delta$. The square checkerboard is invariant under a
90-degree spatial rotation combined with the corresponding interchange
of its two material orientations; therefore $K^*$ is scalar and equals
$\sqrt\Delta I_2$. Its two constituents have the same axial
skew coefficient $s$, so the translation identity preserves $s$
exactly.

Only the response to axial induction is required. If a diagonal
uniaxial $S$-tensor for all induction directions is desired as well,
an additional equal-fraction lamination with a vertical-plane reflected
copy supplies it: the zero-field tensors of the two copies are identical,
so their $S$-tensors simply average, removing any transverse
antisymmetric part while retaining $s$.

The constructed uniaxial material thus has
$x=\sqrt{\det\sigma/\sigma_{33}}$ and axial Hall coefficient $A_{33}$.
It uses the same original isotropic phases and preserves their
fractions. The reflection, lamination and checkerboard operations do
not depend on the phase Hall signs, or on a choice of Hall data.
These are homogenization constructions; their separated-scale
interpretation is the one used in Section 6 and in the published
reduction. In particular, the reduced axial $S$-value is
$-x^2 A_{33}$, not generally the original $S_{33}$.

Uniform ellipticity gives $aI\le\sigma\le bI$.
The matrix $P$ is the inverse of the transverse principal block of
$\sigma^{-1}$, so $aI_2\le P\le bI_2$.
Consequently $a\le x=\sqrt{\det P}\le b$.

**Proof of the normalized bound.** Apply the reduction to the constituent
data $(S_a,S_b)=(0,1)$, so that the reduced axial value is $w=w_e$.
Let $f$ be the high-conductivity phase fraction, $g=1-f$,
$d=b-a$, and $\delta=a+fd-x\ge0$. For $0\lt f\lt 1$ and
$\delta>0$, the final published Y-transform [1, Eqs. (45)–(46)] is


$$
Y=-gb-fa+\frac{fgd^2}{\delta},
\qquad
Z=\frac{fgd^2w-g(a-x)^2}{\delta^2}.
\tag{7.18}
$$


The first wedge in [1, Eq. (47)] implies
$Z\ge-(Y-a)/d$, and hence


$$
w\ge F(f,x):=
\frac{g(a-x)^2-\delta^2(Y-a)/d}{fgd^2}.
\tag{7.19}
$$


Put $p_0=\sqrt a$, $q_0=\sqrt b$. Clearing positive denominators
gives the exact identity


$$
F(f,x)-L(x)=
\frac{2\big[q_0(x-a)-f(q_0-p_0)(x+p_0q_0)\big]^2}
     {f(1-f)(b-a)^3}\ge0.
\tag{7.20}
$$


This proves the required lower bound directly from the published wedge.
It also verifies the parabola described by [1, Eq. (54)]: (7.14)
has endpoints $(a,0),(b,1)$ and vertex
$(a+b-2\sqrt{ab})/4$. No claim of general attainment of this
parabola is used.

The upper bound has an elementary energy proof. If $E_1,E_2$ are the
zero-field electric correctors for the transverse unit vectors and
$\chi$ is the high-phase indicator, then

$$
x=a\langle|E_i|^2\rangle+d\langle\chi|E_i|^2\rangle,
\qquad \langle E_i\rangle=e_i,\quad i=1,2.
$$

Jensen's inequality gives
$\langle\chi|E_i|^2\rangle\le(x-a)/d$.
The axial cofactor formula then yields

$$
|w|=\big|\langle\chi\, e_3\cdot(E_1\times E_2)\rangle\big|
\le\frac12\langle\chi(|E_1|^2+|E_2|^2)\rangle
\le U(x).
\tag{7.21}
$$

This recovers the normalized straight-line bound without an additional
sign assumption.

For $f=0,1$, the composite is pure and the endpoint claims follow
directly. At the Y-transform pole $\delta=0$, both transverse
conductivities attain the arithmetic energy bound. Strict convexity of
the energy then forces $E_1=e_1$ and $E_2=e_2$, so their axial
cofactor is one and $w=f=U(x)$. Since

$$
U(x)-L(x)=\frac{2(x-a)(b-x)}
{(b-a)(a+b+2\sqrt{ab})}\ge0,
\tag{7.22}
$$

the lower bound also holds there. For homogenization limits the same
conclusion follows by the energy-deficit estimate and continuity of the
averaged cofactor products. All expressions in (7.13)–(7.14) are
continuous at the remaining endpoints. $\square$

The first wedge used above is a published theorem. The derivation of
(7.20) and the optimization in Proposition 7.1 are additional algebraic
arguments; they do not replace that input by a presumed realizability
description.

**Corollary 7.4 (one scalar criterion for all Hall signs).** For a fixed
physical geometry and unit direction, the following are equivalent:


$$
|e^T A_{\mathcal G}^*(S_a,S_b)e|
\le R_{a,b}(S_a,S_b)
\quad\hbox{for every }(S_a,S_b)\in\mathbb R^2;
\tag{7.23}
$$



$$
\boxed{\quad
w_e\ge-\frac{x_e^2-a^2}{m_*(b-a)}.
\quad}
\tag{7.24}
$$


If (7.24) fails, the explicit data (7.9) yield a strict violation, with
rank-one benchmark one.

**Proof.** By Lemma 7.3, $t_e\le x_e\le b$.
If $w_e\ge0$, then $a\le t_e\le x_e$, and Proposition 7.1 gives
$H(t_e)\le H(x_e)\le x_e^2$.
If $w_e\lt 0$, then $t_e\lt a$, so (7.5) or (7.6) gives

$$
H(t_e)=a^2-m_*(b-a)w_e.
$$

Proposition 7.2 now gives exactly (7.24), with (7.9) providing the
attaining data when it fails. A point merely allowed by (7.13), without
a realized geometry, is not a counterexample. $\square$

For the exact geometry in Section 4 and $e=e_3$, the invariant data are

$$
\begin{aligned}
x_e^2&=\frac{61754045161374992904588654960}
{35579077975760720343698607869},\\
w_e&=-\frac{3817388807434330201053295}
{35579077975760720343698607869}.
\end{aligned}
\tag{7.25}
$$

Equations (7.9) and (7.11) give the exact optimum over all Hall data at
this fixed geometry and direction. One attaining pair is
$\alpha_a=-1$,
$\alpha_b=(3597+3598\sqrt2)/3240000$; its ratio to the complete
rank-one benchmark is $1.113096581880659\ldots$.
This material optimization illustrates the criterion. The rational
counterexample of Section 4 retains its original constituent data.

## 8. Universal rank-one optimality up to a finite conductivity contrast

For equal conductivities, define the benchmark explicitly by

$$
R_{a,a}(S_a,S_b)=\frac{\max\{|S_a|,|S_b|\}}{a^2}.
\tag{8.0}
$$

This is also the maximum of the absolute simple-laminate response when
both scalar conductivities equal $a$.

**Theorem 8.1 (two phases, arbitrary Hall signs).** Let $0\lt a\le b$ and

$$
\frac ba\le 17+12\sqrt2=(3+2\sqrt2)^2.
\tag{8.1}
$$

For every three-dimensional two-phase microstructure in the stated
homogenization class, every pair of real constituent Hall coefficients,
and every unit observation direction $e$,

$$
|e^T A^*e|\le R_{a,b}(S_a,S_b),
\tag{8.2}
$$

where the right-hand side is the complete pure-phase/rank-one
benchmark. Since that benchmark is attained by a pure phase or a
rank-one laminate with a suitable fraction and orientation, these
simple microstructures are globally optimal for the absolute
directional Hall coefficient in this contrast regime.

**Proof.** First take $a\lt b$. Work with $x=x_e$, $w=w_e$.
For $w\ge0$, Corollary 7.4 already proves the result.
If $w\lt 0$, Lemma 7.3 implies $b>9a$: otherwise

$$
2x+a-b+2\sqrt{ab}\ge3a-b+2\sqrt{ab}
=a(3-\sqrt{b/a})(1+\sqrt{b/a})\ge0,
$$

so $L(x)\ge0$, a contradiction. Thus the high-contrast branch of
(7.4) applies and $m_*=2a(1+\sqrt2)$.

\begingroup
\small

At $x=a$, (7.13) forces $w=0$, so the negative case has $x>a$.
Write $u=\sqrt{b/a}$ and $D=a+b+2\sqrt{ab}$. Direct factorization
gives

$$
\begin{split}
L(x)+\frac{x^2-a^2}{m_*(b-a)}
={}&\frac{x-a}{b-a}
\left[
\left(\frac2D+\frac1{m_*}\right)(x-a)
+\frac{(2-\sqrt2)(3+2\sqrt2-u)}{u+1}
\right].
\end{split}
\tag{8.3}
$$

Every factor on the right is nonnegative under (8.1).
Consequently $w\ge L(x)$ implies (7.24), completing the proof for
$a\lt b$. This argument includes the equality in (8.1).

\endgroup

If $a=b$, the zero-field conductivity is spatially constant and its
electric corrector is $I$. Hence

$$
A^*=-\frac{(1-f)S_a+fS_b}{a^2}\,I,
$$

and its absolute directional value is at most
$\max(|S_a|,|S_b|)/a^2$, the pure-phase/rank-one benchmark.
The case $R_{a,b}=0$ is the identically zero Hall response.
At no stage was a common sign, a nonzero Hall difference, or an
eigendirection assumption imposed. $\square$

**Proposition 8.2 (the exact limit of this outer-bound certificate).**
For $b/a>17+12\sqrt2$, the strip
$L(x)\le w\le U(x)$, $a\le x\le b$, contains points violating
(7.24). This statement concerns the strip, not the set of physical
effective tensors.

**Proof.** In (8.3), the bracket at $x=a$ is strictly negative.
It remains negative for all sufficiently small positive $x-a$.
Taking $w=L(x)$ then violates (7.24), while (7.22) ensures that
$w\le U(x)$. Such an outer point has not been asserted realizable.
$\square$

Every actual two-phase counterexample must therefore have contrast
strictly greater than $17+12\sqrt2$, while Section 4 supplies one at
contrast $1800$. The location of the sharp physical threshold between
these regimes remains open. Proposition 7.2 provides a direct way to
study it: one normalized Hall calculation per geometry and direction
determines the optimal gain over all constituent Hall data, and (7.9)
supplies the optimizing signed data whenever a violation is possible.
The result concerns directional diagonal components; it makes no
corresponding claim about off-diagonal entries or the matrix operator
norm.

The closest bounds in [1] establish unrestricted-contrast rank-one
optimality under a common-sign assumption and provide the normalized
two-phase outer bound used here. The further bounds of Kern and Milton,
*Proceedings of the Royal Society A* 482 (2026), 20251062,
[DOI: 10.1098/rspa.2025.1062](https://doi.org/10.1098/rspa.2025.1062),
incorporate isotropy for two phases or prescribed fractions for several
phases. The additional result here is the exact comparison against the
complete rank-one benchmark for all Hall data at a fixed geometry,
together with its universal consequence (8.1). It is obtained from the
published outer bound; it is not a claim to have derived a new
field-equation recursion bound.

## 9. Interpretation and limitations

The sign restriction in the general simple-laminate optimality statement
cannot be removed without further assumptions. Two finite, isotropic phases
are enough to violate the proposed mixed-sign extension, and the violation
occurs on a robust family. The comparison is stronger than exceeding the
constituent Hall magnitudes: it excludes every possible improvement from
one simple lamination, in every orientation and at every fraction.

The result leaves several distinct questions open. It does not prove that
four successive laminations are necessary, that contrast 1800 is necessary,
or that the reported enhancement is maximal. It does not characterize the
mixed-sign Hall G-closure. The rational construction was selected for a
transparent certificate after numerical search, rather than as an asserted
global optimizer. Numerical failures to find a smaller-rank example are not
used as mathematical evidence of impossibility.


![Left: the axial and transverse rank-one responses at the exact
constituent data, over all fractions, together with the fixed four-step
response. The horizontal scale is the rank-one mean conductivity.
Right: the four-step absolute response over the explicit interval of
the positive constituent Hall coefficient. The complete rank-one
benchmark remains 1, and the four-step gain exceeds 7.5% throughout.](figures/hall_comparison.png)

## 10. Reproducibility and evidence status

Two exact implementations in the `code/` directory accompany this
manuscript. The first, `symbolic_certificate.py`, uses SymPy rational
arithmetic to evaluate
every lamination node, determinant, principal minor, and strict comparison.
It writes the complete intermediate tensors and material-interval
certificate to `results/`. A separate standard-library implementation,
`exact_certificate.py`, uses rational first-order jets to differentiate
the full nonsymmetric formula (2.5) and then the inverse effective matrix.
It recovers all three Hall columns without invoking the recurrence (2.8)
and reproduces (4.1) exactly. These implementations provide reproducible
arithmetic checks of the finite construction.

`verify_secondary_algebra.py` checks thirteen symbolic identities
used in Sections 7–8 and the fixed-geometry example. The supporting
finite-field check takes central differences at magnetic step
$10^{-6}$; its maximum absolute difference from the exact first-order
conductivity entries is below $4.54\times10^{-11}$. This floating-point
check is supplementary evidence, not the strict-gap certificate.

The numerical search that identified the rational construction is not
part of the proof and is not required for reproduction. The exact
arithmetic programs do not verify the multiscale compactness theorem,
the analytic convergence argument, or the published outer bound;
those inputs and arguments are identified in the text. The accompanying
reproduction instructions distinguish these scopes. No proof-assistant
verification is claimed for this manuscript.

## Appendix A. Final exact tensors

Write $\sigma^*=M/D_\sigma$ and $S^*=N/D_S$, where


$$
\begin{aligned}
D_\sigma&=32480510488652689389680982000,\\
D_S&=6496102097730537877936196400.
\end{aligned}
$$


The entries are listed individually to make their exact integer values
legible.

### Entries of $M$

| Entry | Exact integer |
|:---:|---:|
| (1, 1) | 43626151522177647966115659306 |
| (1, 2) | 1389811100629917142247145180 |
| (1, 3) | -3012715156324159083086395512 |
| (2, 1) | 1389811100629917142247145180 |
| (2, 2) | 42772189499300327854001259580 |
| (2, 3) | 4143278449951437668367911730 |
| (3, 1) | -3012715156324159083086395512 |
| (3, 2) | 4143278449951437668367911730 |
| (3, 3) | 35579077975760720343698607869 |

### Entries of $N$

| Entry | Exact integer |
|:---:|---:|
| (1, 1) | 7223380212118205836226518204 |
| (1, 2) | 1196241106213617494333736762 |
| (1, 3) | 2202275250406159904130398796 |
| (2, 1) | -1118461704880829085083432706 |
| (2, 2) | 4681276264109986215288830757 |
| (2, 3) | -3355021612239072438615223194 |
| (3, 1) | 2202517585341769781887115412 |
| (3, 2) | 3588723318640852483001210286 |
| (3, 3) | 13095947348299714408780342788 |

Substitution in $A^*=-\sigma^*S^*/\det\sigma^*$ yields (4.1).
The certificate contains each preceding pair as well, so this appendix need
not be trusted as a standalone numerical assertion.

## References

1. C. Kern and G. W. Milton, “Limits to the Hall Effect and Other Nonreciprocal
   Effects in Three-Dimensional Metamaterials,” *Advanced Materials* **38**,
   e17068 (2026), DOI: [10.1002/adma.202517068](https://doi.org/10.1002/adma.202517068).
   Relevant statement and open remark: §4.4.
   [Open full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC13726711/).
2. C. Kern, “Sign reversal of the effective Hall coefficient in laminates,”
   *Physical Review B* **108**, 235303 (2023), DOI:
   [10.1103/PhysRevB.108.235303](https://doi.org/10.1103/PhysRevB.108.235303).
   [Author preprint](https://arxiv.org/html/2310.08404v2).
3. G. Allaire and M. Briane, “Multiscale convergence and reiterated
   homogenisation,” *Proceedings of the Royal Society of Edinburgh A* **126**,
   297–342 (1996), DOI:
   [10.1017/S0308210500022757](https://doi.org/10.1017/S0308210500022757).
   [Author manuscript](https://www.cmap.polytechnique.fr/~allaire/allaire-briane.pdf).

4. C. Kern and G. W. Milton, “Further fundamental bounds on the Hall effect in
   three-dimensional metamaterials,” *Proceedings of the Royal Society A*
   **482**, 20251062 (2026), DOI:
   [10.1098/rspa.2025.1062](https://doi.org/10.1098/rspa.2025.1062).
   Comparison used the [author preprint v1](https://arxiv.org/html/2509.19513v1)
   and the [publisher-provided final-text mirror](https://www.researchgate.net/publication/404492307_Further_fundamental_bounds_on_the_Hall_effect_in_three-dimensional_metamaterials),
   particularly §§1, 3(c), 4(a), and 5. This access record does not claim
   an independent audit of the entire final article.
5. C. Kern and G. W. Milton, author preprint accompanying reference [1],
   [arXiv:2509.01593v1](https://arxiv.org/pdf/2509.01593v1),
   supporting information SI.A, Eqs. (S57)–(S61). The publisher final
   supporting PDF was inaccessible; the actually read version is identified here.
