# A sharp residual-moment threshold for label-aware least-squares data selection

28 November 2026.

## Abstract

An informed selector observes a finite labelled population and chooses exactly $n$ original examples, with repetition, for an unweighted least-squares learner. We study the worst relative excess loss under a normalized leverage bound $\kappa$ and a bound $M$ on the $q$-th absolute moment of the standardized population residual, where $q\gt 2$. Write $K=d\kappa$. For $K\gt 1$, the critical budget is
$$
M_c(K,q)=\left(1-\frac1K\right)^{1-q/2}.
$$
For every fixed $1\lt M\le M_c$, the minimax loss has order $n^{-2}$; for every fixed $M\gt M_c$, it has order $n^{-2+2/q}$. The upper bound in the faster regime holds uniformly over the entire closed interval $1\le M\le M_c$, including its critical endpoint. The main proof constructs a distribution on bounded-residual original rows whose score is exactly balanced and whose full covariance remains uniformly positive definite. Above the threshold, a finite empirical construction with rational masses proves a matching lower bound against every legal selection, including singular designs with the original minimum-norm convention. When $K=1$, every finite moment budget has the faster upper bound; at $M=1$ the one-dimensional value is exactly zero for even budgets and $n^{-2}$ for odd budgets. The result determines a threshold and risk exponents, rather than leading minimax constants.

## 1. The experiment and its statistical context

### 1.1. Fixed learner, known labels, and integer selections

Let $D=((x_i,y_i))_{i=1}^N$ be a finite indexed population with $x_i\in\mathbb R^d$ and scalar $y_i\in\mathbb R$. Expectations without a subscript are with respect to its uniform empirical distribution. Assume
$$
\Sigma=\mathbb E xx^\top\succ0,
\qquad
L_D(w)=\mathbb E(y-x^\top w)^2,
\qquad
L_*=\min_w L_D(w)\gt 0.
$$
The population minimizer $w_*$ is unique. A legal selection is a count vector $k\in\mathbb Z_{\ge0}^N$ with $\sum_i k_i=n$. Its learner $\widehat w_k$ minimizes $\sum_i k_i(y_i-x_i^\top w)^2$, using the minimum Euclidean norm solution if the selected design is singular. Its performance is
$$
\rho_D(k)=\frac{L_D(\widehat w_k)-L_*}{L_*}.
$$
Thus all selected examples have equal training weight; repeated indices implement integer multiplicities. The selector may use the complete labelled population.

Define whitened features and standardized residuals by
$$
z_i=\Sigma^{-1/2}x_i,
\qquad
f_i=\frac{y_i-x_i^\top w_*}{\sqrt{L_*}}.
$$
The assumptions on the population are
$$
\mathbb E zz^\top=I_d,\qquad
\mathbb E zf=0,\qquad
\mathbb E f^2=1,\qquad
\|z_i\|^2\le K:=d\kappa,\qquad
\mathbb E|f|^q\le M.                                      \tag{1.1}
$$
Here $d\ge1$ is an integer, $\kappa\ge1$, $q\gt 2$, and $M\ge1$ are fixed. The last inequality is the additional moment restriction. It does not require independence of features and residuals, an underlying random-sampling model, pointwise bounded residuals, or an intercept.

We study
$$
A^{q,M}_{d,\kappa}(n)
=\sup_{D\text{ satisfying }(1.1)}\ \min_{\substack{k_i\in\mathbb Z_{\ge0}\\\sum_i k_i=n}}\rho_D(k).       \tag{1.2}
$$
The supremum permits arbitrary finite population sizes, and its optimizing population may depend on $n$. A finite distribution with positive rational masses is an exact empirical population after replication; response and feature coordinates may be real.

For a full-rank selection put
$$
D_n=\frac1n\sum_i k_i z_i z_i^\top,
\qquad b_n=\frac1n\sum_i k_i z_i f_i.
$$
The original normal equations give
$$
\frac{\Sigma^{1/2}(\widehat w_k-w_*)}{\sqrt{L_*}}=D_n^{-1}b_n,
\qquad \rho_D(k)=\|D_n^{-1}b_n\|^2.                       \tag{1.3}
$$
We use this coordinate change only for full-rank upper-bound constructions. Minimum Euclidean norm is not invariant under a general whitening or residual shift on singular selections. Our lower bounds are therefore computed directly in already isotropic original populations, with their actual minimum-norm rule.

### 1.2. Related results and the contribution of the moment restriction

The fixed-learner data-selection viewpoint was developed by Hanneke, Moran, Shlimovich and Yehudayoff [R1]. The closest prior model is Borodow's bounded-leverage, label-aware, unweighted least-squares problem [R2]. Without a uniform higher-residual-moment restriction, that work places the leading scalar-label coefficient between $d\kappa/2$ and $d\kappa\Lambda_d$, and determines it in feature dimensions at most four. Its design-reshaping analysis explains why rounding the selected score alone does not determine the fitted error. The unrestricted five-dimensional scalar endpoint and a general finite-dimensional limiting game remain open there. Equation (1.2) retains the same experiment and adds an explicitly stated distributional restriction.

The mean-selection laws of Qin [R3] and Mishra [R4] supply important integer-selection context. A bound valid for every fixed positive semidefinite evaluation metric does not by itself control an inverse selected covariance chosen by the same count vector. Likewise, common-curvature or common-Hessian reductions do not settle heterogeneous unregularized least squares. Weighted support selection [R5] permits real training weights and concerns a different feasible set. Our auxiliary probability distributions are proof devices; every delivered training sample has exactly $n$ equally weighted original rows.

Mourtada [R6] gives an exact minimax analysis and covariance lower-tail methods for iid random-design least squares. This provides a relevant statistical comparison in the role of design geometry and regularity, although its information experiment differs from full-label finite-population selection; numerical risk constants across the two experiments are not directly comparable. Volume sampling [R7], minimax experimental design [R8], and active regression [R9] likewise use different label-access or weighting rules.

The new result is a complete fixed-parameter classification of the risk exponent for $M\gt 1$, including a uniform upper bound at the exact critical budget and matching lower bounds in the original experiment. The central additional tool is the critical bounded balanced-design lemma in Section 3. The general $q$-moment upper bound uses elementary moment support reduction and one-sided rounding. The references were checked for model and statement overlap through 28 November 2026; this bounded comparison is not a claim to establish the absence of all possible earlier work.

## 2. The sharp moment threshold

For $K\gt 1$, let
$$
\beta=1-\frac1K,
\qquad M_c(K,q)=\beta^{1-q/2}.
$$
For $K=1$, set $M_c=+\infty$. This latter case is possible only when $d=\kappa=1$.

**Theorem 2.1 (moment threshold).** The minimax value in (1.2) has the following properties.

1. If $K\gt 1$, there are finite constants $C,n_0$, depending only on $d,K,q$, such that
   $$
   A^{q,M}_{d,\kappa}(n)\le Cn^{-2}
   \quad\text{for all }1\le M\le M_c(K,q),\ n\ge n_0.
   \tag{2.1}
   $$
   The same constants work on the entire closed interval of moment budgets. If $K=1$, this upper bound holds for every finite $M$, with constants also allowed to depend on $M$.
2. For every fixed $d,\kappa,q$ and finite $M\gt 1$, there are $c\gt 0,n_1\lt \infty$ such that
   $$
   A^{q,M}_{d,\kappa}(n)\ge cn^{-2}\qquad(n\ge n_1).       \tag{2.2}
   $$
3. If $K\gt 1$ and $M\gt M_c(K,q)$, there are $c,C\gt 0,n_0\lt \infty$, depending only on the fixed parameters, such that
   $$
   cn^{-2+2/q}\le A^{q,M}_{d,\kappa}(n)\le Cn^{-2+2/q}
   \qquad(n\ge n_0).                                    \tag{2.3}
   $$

Consequently, for every $M\gt 1$, the threshold and the minimax risk exponent are exact:

| Fixed parameters | Asymptotic order |
| --- | --- |
| $K\gt 1,\ 1\lt M\le M_c(K,q)$ | $\Theta(n^{-2})$ |
| $K\gt 1,\ M\gt M_c(K,q)$ | $\Theta(n^{-2+2/q})$ |
| $K=1,\ 1\lt M\lt \infty$ | $\Theta(n^{-2})$ |

At $M=1$ we assert the upper bound, without asserting a positive lower bound for every sufficiently large budget. In fact,
$$
A^{q,1}_{1,1}(n)=
\begin{cases}
0,&n\text{ even},\\
n^{-2},&n\text{ odd}.
\end{cases}                                               \tag{2.4}
$$
The theorem does not assert optimal leading constants within the two rate regimes.

**Example 2.2.** For $d=5,\kappa=1,q=4$, the critical standardized fourth moment is $M_c=5/4$. Every fixed budget $1\lt M\le5/4$, including equality, gives order $n^{-2}$. Every fixed $M\gt 5/4$ gives order $n^{-3/2}$. These are moment-restricted conclusions; they do not determine the unrestricted coefficient $\lim nA_{5,1}(n)$.

## 3. A bounded balanced design at the critical budget

**Lemma 3.1 (critical balancing).** Suppose a finite probability distribution of $(z,f)$ satisfies
$$
\mathbb E zz^\top=I_d,\quad\mathbb E zf=0,\quad
\mathbb E f^2=1,\quad\|z\|^2\le K,\quad
\mathbb E|f|^q\le M_c(K,q),\quad K\gt 1.
$$
There is $B=B(K,q)\lt \infty$ and a probability distribution $Q$ on the same available rows, supported on $|f|\le B$, such that
$$
\mathbb E_Q zf=0,\qquad \mathbb E_Q zz^\top\succeq\frac35 I_d.       \tag{3.1}
$$
The bound $B$ is independent of the number of rows, their smallest mass, their geometry, and their largest response.

**Proof.** Put $p=q/2\gt 1$ and define
$$
a=p\beta^{1-p},\qquad c=(p-1)\beta^{-p},\qquad
\ell=\max_{t\ge0}(at-t^{q-1})
=\frac{a(q-2)}{q-1}\left(\frac{a}{q-1}\right)^{1/(q-2)}\gt 0.
$$
Choose $B\ge1$ such that
$$
B^q\ge4KM_c,\qquad
t^{q-1}-at\ge9\ell\quad\text{for every }t\gt B.              \tag{3.2}
$$
For example, in addition to the first bound it suffices that
$B^{q-2}\ge2a$ and $B^{q-1}\ge18\ell$.

For $|u|\le\sqrt K$, define
$$
\Psi(u,f)=|f|^q-af^2+c(1-u^2/K).
$$
We first prove the scalar supporting inequality
$$
\Psi(u,f)\ge-\frac{\ell}{\sqrt K}|uf|.                    \tag{3.3}
$$
For fixed $t=|f|$, the left side of (3.3), after moving its right side to the left, is a concave quadratic in $s=|u|$ on $[0,\sqrt K]$. Its minimum is at an endpoint. At $s=0$, the required inequality is
$$
t^q-p\beta^{1-p}t^2+(p-1)\beta^{-p}\ge0,
$$
which is the tangent inequality for $r^p$ at $r=1/\beta$, with $r=t^2$. At $s=\sqrt K$, it is
$$
t^q-at^2+\ell t=t(t^{q-1}-at+\ell)\ge0,
$$
by the definition of $\ell$. This proves (3.3). For $|f|\gt B$, (3.2) also gives
$$
\Psi(u,f)\ge |f|^q-af^2\ge9\ell|f|.                      \tag{3.4}
$$

Fix a unit vector $v$ and put $u=v^\top z$. Then $\mathbb E u^2=1$, and the constants give the exact identity
$$
\mathbb E\Psi(u,f)=\mathbb E|f|^q-a+c\beta
=\mathbb E|f|^q-M_c\le0.                                \tag{3.5}
$$
Let $G=\{|f|\le B\}$, $m=\mathbb P(G)$, and $T=\mathbb E[|f|\mathbf1_{G^c}]$. Markov's inequality and $zz^\top\preceq KI_d$ imply
$$
m\ge1-M_c/B^q\ge\frac34,
\qquad
\mathbb E[zz^\top\mathbf1_G]\succeq\frac34I_d.            \tag{3.6}
$$
If $T=0$, all positive-mass rows belong to $G$, and the original distribution suffices. Hence assume $T\gt 0$.

Write
$$
r_v=\max_{i\in G}(-v^\top z_i f_i),\qquad
r_v^+=\max(r_v,0),\qquad Z=uf.
$$
Since $\mathbb E Z=0$,
$$
\mathbb E[|Z|\mathbf1_G]
=-\mathbb E[Z\mathbf1_{G^c}]+2\mathbb E[Z_-\mathbf1_G]
\le\sqrt K\,T+2mr_v^+.
$$
Combining (3.3)--(3.5) therefore yields
$$
0\ge\mathbb E\Psi
\ge9\ell T-\frac{\ell}{\sqrt K}(\sqrt K\,T+2mr_v^+)
=8\ell T-\frac{2\ell m}{\sqrt K}r_v^+.
$$
It follows that $r_v^+\ge4\sqrt K\,T/m\gt 0$, so in fact $r_v=r_v^+$. This holds in every direction. By finite-dimensional separation, the convex hull of the good score vectors $\{z_i f_i:i\in G\}$ contains the closed Euclidean ball centred at zero of radius
$$
r=4\sqrt K\,T/m.                                        \tag{3.7}
$$

Let $Q_0$ be the original distribution conditioned on $G$, and let $w=\mathbb E_{Q_0}zf$. The zero population score gives
$$
\|w\|\le\sqrt K\,T/m=r/4.                               \tag{3.8}
$$
If $w=0$, take $Q=Q_0$. Otherwise, (3.7) supplies a probability distribution $Q_1$ on good original rows with score mean $-rw/\|w\|$. Set
$$
\theta=\frac{\|w\|}{r+\|w\|}\le\frac15,
\qquad Q=(1-\theta)Q_0+\theta Q_1.
$$
The score is exactly zero, and (3.6) gives
$$
\mathbb E_Qzz^\top\succeq(1-\theta)\mathbb E_{Q_0}zz^\top
\succeq\frac45\frac34I_d=\frac35I_d.
$$
This proves the lemma, including the critical equality $M=M_c$. Zero-mass rows, if present in the abstract finite-distribution formulation, may be discarded. $\square$

## 4. Finite support and an actual equal-weight selection

Put
$$
s_d=1+\frac{d(d+1)}2+d.
$$
We use the elementary finite-support fact that a feasible probability vector satisfying $r$ scalar linear equalities, including total mass, can be replaced by a feasible vector with at most $r$ positive coordinates. To see this, start with a feasible vector with more than $r$ positive coordinates. The corresponding constraint columns are linearly dependent. Perturb the positive weights along a nonzero dependence, keeping all equalities, until one weight first becomes zero. Iterating terminates with the asserted support bound. Total mass prevents the perturbation from having only one sign.

Apply this fact to the distribution $Q$ of Lemma 3.1, preserving mass, the symmetric second moment, and the zero score. There are at most $s_d$ original rows with positive weights $q_i$, and
$$
\Sigma_Q=\sum_iq_i z_i z_i^\top\succeq\frac35I_d,
\qquad\sum_iq_i z_i f_i=0,
\qquad |f_i|\le B.
$$
Take $k_i=\lfloor nq_i\rfloor$ and give all remaining counts to any one retained row. The counts are nonnegative integers, sum to exactly $n$, and satisfy
$$
\sum_i|k_i-nq_i|\le2s_d.
$$
Consequently,
$$
\|D_n-\Sigma_Q\|_{\mathrm{op}}\le\frac{2s_dK}{n},
\qquad \|b_n\|\le\frac{2s_d\sqrt K B}{n}.
$$
For $n\ge8s_dK$, we have $D_n\succeq I_d/4$, and (1.3) yields
$$
\rho_D(k)\le\frac{64s_d^2KB^2}{n^2}.                    \tag{4.1}
$$
This is a legal unweighted original-row selection. The auxiliary weights change neither the population used for evaluation nor its loss denominator. Singular competitors are still permitted in the minimum in (1.2); the existence of a full-rank comparison selection suffices for the upper bound. Equation (4.1) proves Theorem 2.1(1) for $K\gt 1$, with constants uniform over $1\le M\le M_c$.

## 5. The case $K=1$

We give a strict-margin argument that also applies below the threshold when $K\gt 1$. Suppose
$$
\delta=1-M^{2/q}(1-1/K)^{1-2/q}\gt 0,                       \tag{5.1}
$$
interpreting the second term as zero when $K=1$. For a unit vector $v$, put $u=v^\top z$. Since $0\le1-u^2/K\le1$, Hölder's inequality implies
$$
\mathbb E[f^2(1-u^2/K)]
\le M^{2/q}(1-1/K)^{1-2/q}.
$$
Together with $\mathbb Ef^2=1$, this gives $\mathbb Eu^2f^2\ge K\delta$. For $Z=uf$, we have $\mathbb EZ=0$ and $\mathbb E|Z|^q\le K^{q/2}M$. Moment interpolation gives
$$
\mathbb E|Z|\ge
\frac{(\mathbb EZ^2)^{(q-1)/(q-2)}}{(\mathbb E|Z|^q)^{1/(q-2)}}
\ge L:=\sqrt K\,\delta^{(q-1)/(q-2)}M^{-1/(q-2)}.        \tag{5.2}
$$
For completeness, the first inequality follows by applying Hölder to
$|Z|^2=|Z|^{(q-2)/(q-1)}|Z|^{q/(q-1)}$ and rearranging.

Thus $\mathbb EZ_-\ge L/2$. Choose $B\ge1$ so that
$$
B^q\ge4KM,
\qquad \sqrt K\,M/B^{q-1}\le L/16.
$$
The omitted tail of $\mathbb E|Z|$ is at most $L/16$. Hence the maximum negative score on good rows is at least $L/4$ in every direction, and the good-score convex hull contains a ball of radius $r=L/4$. The good mass is at least $3/4$. Its conditional score mean has norm at most $(4/3)(L/16)=L/12=r/3$, while its conditional second moment is at least $3I_d/4$. Mixing a corrective good-row distribution with weight at most $1/4$ gives exact score zero and covariance at least $9I_d/16$.

The support reduction and integer rounding of Section 4 now apply. At $n\ge8s_dK$, the selected covariance is at least $(9/16-1/4)I_d\succeq I_d/4$, yielding an $O(n^{-2})$ bound. In particular, when $K=1$, we have $d=\kappa=1$ and $\delta=1$ for every finite $M$. This proves the remaining case of Theorem 2.1(1). This argument is not used to claim uniformity as a positive margin tends to zero; Lemma 3.1 supplies the critical endpoint separately.

## 6. A general $q$-moment upper bound

Now allow any finite $M$, without comparing it with $M_c$. Apply the finite-support argument from Section 4 to preserve the original mass, covariance $I_d$, zero score, and $q$-th moment. There are at most
$$
s=s_d+1
$$
retained rows with positive weights $p_i$, and $\sum_i p_i|f_i|^q\le M$. Preserving $\mathbb Ef^2$ is unnecessary: this distribution only constructs a selection, and the original population remains the evaluation population.

Take the counts $\lfloor np_i\rfloor$, and assign the remaining, fewer than $s$, counts to an index $j$ with $p_j\ge1/s$. For every $i$,
$$
|\lfloor np_i\rfloor-np_i|\,|f_i|
\le\min(np_i,1)|f_i|
\le n^{1/q}(p_i|f_i|^q)^{1/q}.                           \tag{6.1}
$$
The last inequality follows from $\min(t,1)\le t^{1/q}$. Hölder's inequality on the retained indices, and $|f_j|\le(sM)^{1/q}$, show that
$$
\left\|\sum_i(k_i-np_i)z_i f_i\right\|
\le\sqrt K M^{1/q}\left[n^{1/q}s^{1-1/q}+s^{1+1/q}\right].       \tag{6.2}
$$
The normalized Gram differs from $I_d$ by at most $2sK/n$. For $n\ge\max(4sK,s^2)$, its inverse norm is at most two, and the second term in the brackets in (6.2) is at most the first. Equation (1.3) therefore yields
$$
A^{q,M}_{d,\kappa}(n)
\le16KM^{2/q}s^{2-2/q}n^{-2+2/q}.                        \tag{6.3}
$$
Rounding every small positive mass upward would fail to control an arbitrarily large rare response. The downward rounding and the large-mass destination for the deficit are what make (6.2) uniform.

## 7. A matching original-model obstruction above the threshold

Assume $K\gt 1$ and $M\gt M_c(K,q)$. Choose a rational $\alpha\in(0,1)$ such that
$$
1/\alpha\le K,\qquad
\frac{d-1}{1-\alpha}\le K\quad(d\ge2),\qquad
(1-\alpha)^{1-q/2}\lt M.                                  \tag{7.1}
$$
If $\kappa=1$, then $d\ge2$ and $\alpha=1/d$ works. If $\kappa\gt 1$, the first two inequalities leave a nonempty interval above $1/K$; choose a rational number sufficiently close to that endpoint. When $d=1$, the second inequality is absent. Continuity and $M\gt M_c$ ensure the last inequality in all cases.

Put $\beta_\alpha=1-\alpha$, and choose $\eta\gt 0$ such that
$$
\beta_\alpha^{1-q/2}+\eta\lt M.
$$
For each sufficiently large integer $n$, define
$$
p_n=\frac{\alpha}{2n},\quad
t_n=\frac{p_n}{\alpha}=\frac1{2n},\quad
R_n=(\eta/p_n)^{1/q},\quad
V_n=p_n(1-t_n)R_n^2,\quad
\sigma_n=\sqrt{\frac{1-V_n}{\beta_\alpha}}.               \tag{7.2}
$$
Since $q\gt 2$, we have $V_n\to0$, so $\sigma_n$ is real for all large $n$. The original population is as follows.

| Row type | Feature | Response | Probability |
| --- | --- | --- | --- |
| Rare | $\alpha^{-1/2}e_1$ | $R_n$ | $p_n$ |
| Clean | $\alpha^{-1/2}e_1$ | $0$ | $\alpha-p_n$ |
| For each $j=2,\ldots,d$, each sign, when $d\ge2$ | $\sqrt{(d-1)/\beta_\alpha}\,e_j$ | $\pm\sigma_n$ | $\beta_\alpha/[2(d-1)]$ |
| Each sign, when $d=1$ | $0$ | $\pm\sigma_n$ | $\beta_\alpha/2$ |

All masses are positive rational numbers, so replication makes this an exact finite indexed dataset. Its covariance is $I_d$, and (7.1) gives the exact leverage ceiling $K$. Direct least-squares calculation gives
$$
w_*=p_nR_n\alpha^{-1/2}e_1,
\qquad L_*=V_n+\beta_\alpha\sigma_n^2=1.
$$
The standardized residuals are $R_n(1-t_n)$, $-t_nR_n$, and $\pm\sigma_n$. Their $q$-th moment is exactly
$$
\eta\big[(1-t_n)^q+(1-t_n)t_n^{q-1}\big]
 +\beta_\alpha^{1-q/2}(1-V_n)^{q/2}.                      \tag{7.3}
$$
It tends to $\eta+\beta_\alpha^{1-q/2}\lt M$. Thus the original population satisfies every required constraint for all sufficiently large $n$.

Consider any legal selection. If it contains no rare row, its first fitted coefficient is zero. This includes a selection with no first-coordinate row at all: the original minimum Euclidean norm rule sets that absent coordinate to zero. If the selection contains $h\ge1$ rare rows and $l\ge h$ total first-coordinate rows, its first fitted coefficient is
$$
\widehat w_1=\frac{hR_n\sqrt\alpha}{l}
\ge\frac{R_n\sqrt\alpha}{n}.
$$
The population coefficient is exactly $w_{*,1}=R_n\sqrt\alpha/(2n)$. Hence every full-rank or singular selection has
$$
\rho_D(k)\ge\frac{\alpha R_n^2}{4n^2}
=\frac\alpha4\left(\frac{2\eta}{\alpha}\right)^{2/q}
n^{-2+2/q}.                                             \tag{7.4}
$$
The original design separates by coordinate, so choices in the noisy coordinates cannot reduce this first-coordinate error. This proves the lower bound in Theorem 2.1(3), and (6.3) supplies its matching upper bound.

## 8. The faster lower bound and the exact parity boundary

For $d=1$, take the single feature $z=1$. For $d\ge2$, take the $2(d-1)$ features
$$
z=e_1\pm\sqrt{d-1}\,e_j,\qquad j=2,\ldots,d,
$$
with equal masses. Their second moment is $I_d$, first coordinate is one, and squared norm is $d\le K$. Independently assign each feature the two responses
$$
f_+=\sqrt{\frac{1-p}{p}},\qquad
f_-=-\sqrt{\frac p{1-p}},\qquad
p=\frac{\lfloor n/2\rfloor+1/2}{n},                     \tag{8.1}
$$
with respective probabilities $p$ and $1-p$, for $n\ge2$. The masses are rational, the population score is zero, and $L_*=1$. Their $q$-th moment tends to one; every fixed $M\gt 1$ is therefore allowed for all sufficiently large integers $n$.

For any selection, let $k$ be the number of positive responses. The first component of its total score is
$$
\frac{k-np}{\sqrt{p(1-p)}}.
$$
Since $np$ is a half-integer, its absolute value is at least
$1/[2\sqrt{p(1-p)}]\ge1$. The selected Gram $S$ satisfies $\|S\|_{\mathrm{op}}\le nd$. Every least-squares solution, including the actual minimum-norm solution of a singular selection, satisfies
$S\widehat w=\text{score}$. Therefore
$$
\|\widehat w\|\ge\frac1{nd},\qquad
\rho_D(k)\ge\frac1{d^2n^2}.                              \tag{8.2}
$$
The population optimum here is zero, so no residual shift of a singular learner was used. This proves Theorem 2.1(2).

For $d=\kappa=1$ and $M=1$, equality in Jensen's inequality forces $|f|=1$ at every row, while $\mathbb Ez^2=1$ and $|z|\le1$ force $|z|=1$. The scores $zf$ are $\pm1$, and their zero population mean ensures that both signs occur. Every nonempty selection is full rank and has normalized Gram one. Choosing equal numbers of the two score signs for even $n$, or numbers differing by one for odd $n$, attains zero or $n^{-2}$, respectively. The integer parity constraint supplies the corresponding lower bound. This proves (2.4) for every admissible dataset and hence for its supremum.

## 9. Mechanism, scope, and remaining questions

The threshold is the moment cost of putting unit residual variance on the fraction $1-1/K$ of a population orthogonal to one active feature direction. The lower construction makes this interpretation exact. Its rare direction contributes a fixed amount of the $q$-moment while its contribution to residual variance vanishes. At and below the threshold, Lemma 3.1 applies without any such orthogonal decomposition: its supporting inequality quantitatively relates the removed tail to the good-score convex hull, permitting exact balance while retaining the full design covariance.

The theorem is uniform over all finite empirical populations in each stated class. It does not depend on a bound on population size, a minimum row mass, or a fixed pattern of rare rows. The constants in the faster upper bound are uniform over the whole closed interval $1\le M\le M_c$, but they are not optimized. Parameters $d,\kappa,q,M$ are fixed as $n\to\infty$. This paper does not analyze a moving moment budget $M_n\to M_c$, simultaneous growing dimension, sharp leading constants, or the general $M=1$ lower envelope beyond the one-dimensional parity result.

The original unrestricted problem remains a separate retained objective: determine whether $nA_{d,\kappa}(n)$ has a limit and characterize it by a finite-variable game for arbitrary moving populations. In particular, the unrestricted scalar case $d=5,\kappa=1$, with the proposed half coefficient $5/2$, is not solved here. Earlier correct results on restricted tail-score classes, design reshaping, and lower-dimensional or conditional reductions are compatible with this theorem and are not withdrawn or promoted into a general solution. None is used as an unproved premise in Sections 3--8.

All claims proved here are analytic. Finite arithmetic diagnostics may check signs and small selections, but do not substitute for the universal arguments. A machine-checked formalization is not supplied by this manuscript.

## References

[R1] Steve Hanneke, Shay Moran, Alexander Shlimovich and Amir Yehudayoff. *Data Selection for ERMs*. Proceedings of the 38th Conference on Learning Theory, PMLR 291:2634--2665, 2025. [Official proceedings](https://proceedings.mlr.press/v291/hanneke25a.html). The companion open-problem article is [Open Problem: Data Selection for Regression Tasks](https://proceedings.mlr.press/v291/hanneke25e.html).

[R2] Evan Borodow. *The Value of Labels in Data Selection for Least Squares*. arXiv:2611.28169v1, 20 November 2026. [Primary manuscript](https://arxiv.org/html/2611.28169v1).

[R3] Xi Qin. *Data Selection for Regression Tasks: Exact Finite Values and Uniform Budget Asymptotics for Question 1 of the COLT 2025 Open Problem*. Preprint, 23 October 2026; official PDF labelled version 2.0. [DOI:10.5281/zenodo.23590264](https://doi.org/10.5281/zenodo.23590264).

[R4] Shardul Mishra. *Sharp Low-Rank Mean Selection and Integer-Cone Approximation*. Preprint, 1 November 2026. [DOI:10.5281/zenodo.23855155](https://doi.org/10.5281/zenodo.23855155).

[R5] Zhongxuan Liu and Hongzhi Wang. *Weighted Data Selection: Sharp Upper-Half and Five-Dimensional Laws*. arXiv:2610.00101v1, 2026. [Primary manuscript](https://arxiv.org/html/2610.00101v1).

[R6] Jaouad Mourtada. *Exact minimax risk for linear least squares, and the lower tail of sample covariance matrices*. The Annals of Statistics 50(4):2157--2178, 2022. [DOI:10.1214/22-AOS2181](https://doi.org/10.1214/22-AOS2181). The author manuscript was inspected; the published metadata were independently checked.

[R7] Michał Dereziński and Manfred K. Warmuth. *Unbiased estimates for linear regression via volume sampling*. Advances in Neural Information Processing Systems 30, 2017. [Official proceedings](https://proceedings.neurips.cc/paper_files/paper/2017/hash/54e36c5ff5f6a1802925ca009f3ebb68-Abstract.html).

[R8] Michał Dereziński, Kenneth L. Clarkson, Michael W. Mahoney and Manfred K. Warmuth. *Minimax experimental design: Bridging the gap between statistical and worst-case approaches to least squares regression*. Proceedings of the 32nd Conference on Learning Theory, PMLR 99:1050--1069, 2019. [Official proceedings](https://proceedings.mlr.press/v99/derezinski19b.html).

[R9] Xue Chen and Eric Price. *Active Regression via Linear-Sample Sparsification*. Proceedings of the 32nd Conference on Learning Theory, PMLR 99:663--695, 2019. [Official proceedings](https://proceedings.mlr.press/v99/chen19a.html).
