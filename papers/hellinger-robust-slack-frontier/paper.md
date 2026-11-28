# Exact Convexification and Critical Frontiers for Robust Hellinger Testing

## Finite-experiment equivalence and matching sample complexity

26 November 2026

## Abstract

For two known probability densities, consider testing which is closer to an unknown iid source under a relative squared-Hellinger promise. When the sum of the model laws is atomless, we identify the total-variation closed convex hull of each hypothesis at every finite product experiment: it equals that of an explicit ordinary Hellinger ball obtained from a positive-part square-root density. The reduction preserves the worst error of every individual test, including for strict promises. Three Gram integrals then give a necessary and sufficient testability criterion. Every such model pair has a unique critical slack, with an open feasible interval above it, minimax error one half at and below it, and matching pair-dependent sample order proportional to the inverse squared distance from its own critical slack. We also determine the exact universal feasible set, $\gamma\gt 2+\sqrt2$, and prove the joint worst-pair sample order $\Theta(\log(1/\delta)/(s\Delta_\gamma^2))$ near that boundary, where $s$ is model separation and $\Delta_\gamma=2(1-1/\gamma)^2-1$. The largest pairwise critical slack occurs precisely when the model densities agree on their positive overlap. Every fixed countable pair, by contrast, is testable for every $\gamma\gt 1$. All statements concern a fixed dominated experiment and permit target mass outside the joint model support.

**Keywords:** robust hypothesis testing; Hellinger distance; minimax sample complexity; finite-experiment convexification; critical threshold.

## 1 The exact boundary and its statistical cost

Robust binary testing asks which of two known models better approximates the distribution generating the observations. Relative fit in Hellinger distance is especially natural because square roots of densities embed the problem in a Hilbert space. The promise sets need not be convex, and separation of the models alone does not guarantee a uniformly reliable test. This paper computes a lossless convexification of the relative-fit classes, characterizes every nonatomic model pair, and identifies the exact universal slack threshold and the cost of approaching it.

### 1.1 Experiment, risk, and conventions

Fix a measure space $(\mathcal X,\mathcal F,\mu)$ and two distinct probability densities $p_0,p_1$. Every target law in this experiment has a density $q$ with respect to the same fixed $\mu$. Observations are iid from one fixed target; the target is not redrawn between observations. The test knows $p_0,p_1,\gamma$ but not $q$. The common measure is part of the experiment. We do not impose absolute continuity of $Q$ with respect to $P_0+P_1$ or positive lower bounds on any density.

Our normalization is 

$$
H^2(P,Q)=\frac12\int(\sqrt p-\sqrt q)^2\,d\mu
 =1-\int\sqrt{pq}\,d\mu,\qquad 0\le H^2(P,Q)\le1.
\tag{1.1}
$$

 The unsquared distance $H$ satisfies the triangle inequality because it is $2^{-1/2}$ times the $L^2$ distance of square roots. For $\gamma\gt 1$, the hypotheses are 

$$
\mathcal H_i(\gamma)=
 \{Q:\gamma H^2(Q,P_i)\le H^2(Q,P_{1-i})\},\qquad i=0,1.
\tag{1.2}
$$

 They are disjoint when $P_0\ne P_1$: membership in both would force both distances to vanish. They are nonempty because $P_i\in\mathcal H_i$. Smaller $\gamma$ enlarges the promised classes and asks for greater robustness. The coefficient in this paper multiplies *squared* distance; in a convention using $\eta H$ the corresponding coefficient is $\gamma=\eta^2$.

A randomized measurable test is a function $\varphi_n:\mathcal X^n\to[0,1]$, interpreted as the conditional probability of reporting hypothesis 1. Put 

$$
\mathcal R_n(P_0,P_1;\gamma)
 =\inf_{\varphi_n}\max\left\{
 \sup_{Q\in\mathcal H_0}\mathbb E_{Q^{\otimes n}}\varphi_n,
 \sup_{Q\in\mathcal H_1}\mathbb E_{Q^{\otimes n}}(1-\varphi_n)
 \right\}.
\tag{1.3}
$$

 All target suprema use the fixed dominating measure of the experiment. A fixed pair is uniformly testable at $\gamma$ if, for each $0\lt \delta\lt 1/2$, some finite $n$ and some test have maximum error at most $\delta$. The sample size may depend on the known pair, $\gamma$, and $\delta$, but must be uniform over the target laws in the promises. Universal feasibility means this property holds for every such dominated experiment and every distinct pair.

Write 

$$
\gamma_0=2+\sqrt2,\quad s=H^2(P_0,P_1),\quad
 \Delta_\gamma=2(1-1/\gamma)^2-1
 =\frac{\gamma^2-4\gamma+2}{\gamma^2}.
\tag{1.4}
$$

 For fixed $s\in(0,1]$ and $\delta\in(0,1/2)$, let $N_{\rm worst}(s,\gamma,\delta)$ be the least positive integer $n$ such that every dominated known model pair with separation $s$ admits an $n$-sample test with maximum error at most $\delta$; set it to $+\infty$ if no such integer exists. Tests may depend on their pair.

**Theorem 1.1 (Universal feasibility and critical sample complexity).**

The universal set of feasible squared-Hellinger slack factors is exactly $(2+\sqrt2,\infty)$. More precisely:

1.  For every distinct dominated pair and every $\gamma\gt \gamma_0$, an explicit bounded-score test has maximum error at most $\exp\{-ns\Delta_\gamma^2/256\}$.

2.  For every $s\in(0,1]$, one fixed pair of Lebesgue densities with separation $s$ satisfies $\mathcal R_n(P_0,P_1;\gamma)=1/2$ for every finite $n$ and every $1\lt \gamma\le\gamma_0$. This remains true with strict promises. At $s=1$ the pair consists of two uniform laws on disjoint unit intervals.

3.  For $\gamma_0\lt \gamma\le\gamma_0+1$ and $0\lt \delta\le1/8$, 

$$
\frac{\log(1/\delta)}{9s\Delta_\gamma^2}
     \le N_{\rm worst}(s,\gamma,\delta)
     \le\left\lceil\frac{256\log(1/\delta)}{s\Delta_\gamma^2}\right\rceil.
\tag{1.5}
$$

 The upper bound holds for every model pair; the lower bound is witnessed by one fixed model pair at each $s$.

**Proof.**

The explicit upper bound is Theorem 2.5. The fixed-pair impossibility, including the endpoint, is Theorem 6.3. Its quantitative part and Corollary 6.4 give the left inequality in (1.5); the upper theorem gives the right inequality. The lower construction fixes both models before $n$ or any approximation parameters are chosen. These conclusions give both directions of the universal feasibility assertion. $\square$

In particular, $\gamma_0$ is an infimum, not an attained universal minimum. On the stated neighborhood, $\Delta_\gamma$ is comparable, with fixed positive constants, to $\gamma-\gamma_0$. Indeed, $\Delta_\gamma'=4(\gamma-1)/\gamma^3$ is continuous and strictly positive on $[\gamma_0,\gamma_0+1]$. Thus the joint sample order can also be written 

$$
N_{\rm worst}(s,\gamma,\delta)
 =\Theta\!\left(\frac{\log(1/\delta)}{s(\gamma-\gamma_0)^2}\right)
$$

 on precisely that neighborhood. The constants 9 and 256 are explicit bounds, not optimal leading constants.

Two complementary statements distinguish a universal obstruction from the behavior of a specific pair. Positive-measure overlap on which both densities are positive and unequal is sufficient for testability at $\gamma_0$ (Theorem 7.1). Every fixed pair on a countable domain is testable at every $\gamma\gt 1$, with a potentially large model-dependent sample size (Theorem 7.2).

### 1.2 A lossless reduction and the critical point of every nonatomic pair

The universal constant is one consequence of a more detailed description. For $\gamma\gt 1$, define $c=\gamma-1$ and 

$$
a_i=(\gamma\sqrt{p_i}-\sqrt{p_{1-i}})_+,\qquad
 \mathcal K_i(\gamma)=
 \left\{R:\int a_i\sqrt r\,d\mu\ge c\right\}.
$$

 Let $\mathcal H_i^\gt (\gamma)$ use a strict inequality in the relative distance promise, and let $\mathcal H_i(\gamma)$ retain the weak one. For any class $\mathcal A$ of probability laws, write 

$$
\mathfrak C_n(\mathcal A)=
 \overline{\operatorname{conv}}^{\mathrm{TV}}
       \{R^{\otimes n}:R\in\mathcal A\}.
$$

 This denotes the total-variation closed convex hull of the indicated product laws. Each member of a finite mixture is still an iid law with one target distribution fixed for all observations.

**Theorem 1.2 (Finite-experiment reduction and pairwise critical behavior).**

Assume $P_0\ne P_1$ and the finite measure $P_0+P_1$ is atomless. The ambient measure and the targets may have atoms on the common model zero set. The following statements hold.

1.  For every finite $n$ and $i\in\{0,1\}$, 

$$
\mathfrak C_n(\mathcal H_i^\gt )=
     \mathfrak C_n(\mathcal H_i)=\mathfrak C_n(\mathcal K_i).
\tag{1.6}
$$

 Every bounded measurable test has the same worst error under the original and the transformed hypotheses. The transformed class is the explicit Hellinger ball 

$$
\mathcal K_i=
     \left\{R:H^2(R,P_i^+)\le1-\frac{c}{\|a_i\|_2}\right\},
     \qquad \frac{dP_i^+}{d\mu}=\frac{a_i^2}{\|a_i\|_2^2}.
$$

2.  Put 

$$
m_\gamma=\min_{0\le\theta\le1}
           \|\theta a_0+(1-\theta)a_1\|_2.
\tag{1.7}
$$

 The pair is uniformly testable if and only if $m_\gamma\lt \gamma-1$. When the inequality fails, its minimax maximum error is $1/2$ for every finite sample size, even under strict promises. The number $m_\gamma$ is determined by the three integrals $\|a_0\|_2^2$, $\|a_1\|_2^2$, and $\langle a_0,a_1\rangle$, using the clipped quadratic minimizer in Lemma 3.1.

3.  The equation $m_\gamma=\gamma-1$ has a unique root $\gamma_{\mathrm c}$, and the feasible interval for this pair is $(\gamma_{\mathrm c},\infty)$. It satisfies 

$$
1+(1+\sqrt2)s\le\gamma_{\mathrm c}\le2+\sqrt2.
$$

 Equality in the upper bound holds exactly when the model densities agree almost everywhere wherever both are positive.

4.  Let $N_{\rm pair}(\gamma,\delta)$ be the least sample size achieving maximum error $\delta$ for this fixed pair. For $0\lt \gamma-\gamma_{\mathrm c}\le s/4$ and $0\lt \delta\le1/8$, 

$$
N_{\rm pair}(\gamma,\delta)
     =\Theta_{P_0,P_1}\!\left(
           \frac{\log(1/\delta)}{(\gamma-\gamma_{\mathrm c})^2}\right).
\tag{1.8}
$$

 The implicit positive constants depend on the fixed model pair; explicit constants are given in Proposition 5.3 and Theorem 4.6.

**Proof.**

The exact finite-experiment reduction is Theorem 4.4. The ball representation follows by dividing its positive-part affinity constraint by $\|a_i\|_2$; this norm is greater than $c$. Theorems 3.3 and 4.5 give the testability criterion. Theorem 5.1 proves the unique root, bounds, and equality case. The two stated quantitative bounds prove (1.8). The sample-ceiling term is absorbed because the other parameters range as stated and the pair is fixed. $\square$

The reduction is specific to the original relative-fit classes. It preserves the error of each finite-sample test before any optimization over tests is performed. Its proof explicitly realizes positive-part affinity constraints by finite priors over admissible densities. Thus the subsequent Gram geometry concerns a lossless transformed experiment. The same geometry remains a sufficient certificate for arbitrary dominated pairs, but the necessity statement uses atomlessness. The countable-domain result below shows why this assumption cannot be dropped.

### 1.3 Relation to prior work

Modak, Balakrishnan, and Suresh \[1\], in their April 2026 version, explicitly leave the exact optimal slack open, with a lower bound $2+\sqrt2$ and an upper bound $3+2\sqrt2$ in the squared-distance convention. Their lower argument already establishes impossibility strictly below $2+\sqrt2$ and uses random fine-bin alternatives. We credit that lower threshold and construction mechanism. The new converse analysis treats the critical endpoint and derives a confidence- and separation-dependent lower bound for a fixed pair. Section 4-A of \[1\] describes the disjoint-support lower bound as tight and analyzes the endpoint coefficient. Its displayed calculation gives a nonnegative mean for the support-indicator statistic, without a positive gap uniform over the promised targets. Theorem 6.3 shows that the disjoint nonatomic uniform pair has minimax maximum error $1/2$ at every finite sample size even under strict promises. Tightness for that class therefore identifies an infimum; it does not give endpoint attainment. Suresh \[2\] previously obtained robust Hellinger tests with dimension-independent sample order at larger slack.

Bounded square-root likelihood scores, their variance control, and exponential testing bounds are established tools. Baraud's estimator selection theory \[3\], the $\rho$-estimation framework of Baraud and Birgé \[4\], and Baraud's loss-based testing framework \[5\] are direct methodological predecessors. Our score is a clipped rescaling of an existing $\rho$ score; neither the square-root likelihood idea nor clipping itself is claimed as new. Hellinger-ball minimax tests also have a clipped square-root likelihood shape \[7\]. Section 4, equations (35)--(36) of that work already determine the radius boundary at which two ordinary Hellinger balls intersect. Accordingly, the ball geometry and the resulting Gram optimization are not claimed as separately new. Our finite-experiment reduction supplies explicit transformed centers and radii for the original relative-fit classes and proves equality of worst errors for every test and every finite sample size.

Convexification is a classical principle in dominated hypothesis testing. The general separation criterion is reviewed and extended beyond the dominated setting by Larsson, Ramdas, and Ruf \[8\]. Ermakov \[9\] studies distinguishability and topological separation, including impossibility and exponential testing regimes. Goldenshluger, Juditsky, and Nemirovski \[10\] construct tests by convex optimization in structured convex experiments. The effective-hypothesis and reverse-information-projection theory of Larsson, Ramdas, and Ruf \[11\] provides another general closure framework. We do not claim a new general convexification principle, a general testing dichotomy, or a new optimization theory. The step specific to the present problem is to compute the closed convex hulls of all finite product experiments for these nonconvex relative-fit classes, using an explicit finite-prior realization on atomless regions. Equality of the one-observation convex hull alone would not establish that finite-product assertion.

There is a relevant update after the April 2026 open-problem source. For probability measures, Proposition 7 of Baraud and Romon \[6\] implies the mean bound 

$$
\mathbb E_R\psi\!\left(\sqrt{q'/q}\right)
 \le\tfrac52 H^2(R,Q)-\tfrac12 H^2(R,Q'),
 \qquad \psi(z)=\frac{z-1}{z+1}.
$$

 Antisymmetry supplies the opposite bound under the reversed promise. For example, if $a_i=H(R,Q_i)$ and $a_1^2\ge\gamma a_0^2$, then 

$$
a_1^2-5a_0^2\ge
 \left(1-\frac5\gamma\right)
 \frac{\gamma s}{(1+\sqrt\gamma)^2}\gt 0\quad(\gamma\gt 5).
$$

 This follows from $\sqrt s\le a_0+a_1$ and $a_0\le a_1/\sqrt\gamma$. Thus bounded concentration gives a universal test whenever the squared slack exceeds 5. This is an implication of their displayed bounds, not a claim that their paper frames 5 as an optimal testing threshold. Consequently, $3+2\sqrt2$ is the upper value recorded by the specific open-problem source, rather than the strongest sufficient factor obtainable from all later literature checked here.

For atomless $P_0+P_1$, the contribution is an explicit reduction of the original relative-fit hypotheses to two ordinary Hellinger balls that preserves the worst error of every finite-sample test. This yields a three-integral necessary and sufficient criterion, a unique critical slack for each fixed pair, a complete classification of pairs attaining the largest critical slack, and a matching inverse-square sample law near every pair's own boundary. The universal frontier and the joint separation-dependent worst-pair rate follow alongside this structural description. The positive-part finite-prior realization is the step that connects the relative-fit problem to the existing geometry of Hellinger balls. Its atomlessness assumption is essential: the fixed countable-pair theorem has feasible interval $(1,\infty)$ instead.

The universal upper bound additionally uses sharp pointwise geometry and a variance bound of order $s$. General many-model estimation, regression, and confidence-set guarantees from the preceding literature are not asserted. The computations of Gram integrals are exact mathematical specifications, without a numerical integration or polynomial-time guarantee for arbitrary measurable densities.

## 2 A clipped square-root test

Throughout this section, $(\mathcal X,\mathcal F,\mu)$ is a fixed measure space. The reference distributions $P_0,P_1$ and the target distribution $Q$ have measurable probability densities $p_0,p_1,q$ with respect to $\mu$. We fix finite-valued versions of the reference densities, which is possible after changing them on a $\mu$-null set. The target is not required to be absolutely continuous with respect to $P_0+P_1$. In particular, it may assign positive probability to $\{p_0=p_1=0\}$. We use 

$$
H^2(P,Q)=\frac12\int_{\mathcal X}(\sqrt p-\sqrt q)^2\,d\mu
          =1-\int_{\mathcal X}\sqrt{pq}\,d\mu.
$$

 For a fixed reference pair and $\gamma\gt 1$, write 

$$
\begin{aligned}
 \mathcal H_0(\gamma)
   &=\{Q:\gamma H^2(Q,P_0)\le H^2(Q,P_1)\}, \\
 \mathcal H_1(\gamma)
   &=\{Q:\gamma H^2(Q,P_1)\le H^2(Q,P_0)\}.
 
\end{aligned}
\tag{2.1}
$$

 All suprema over targets below are over probability densities with respect to the fixed measure $\mu$. A test has values in $\{0,1\}$, and its maximum error is 

$$
\max\left\{
  \sup_{Q\in\mathcal H_0(\gamma)}Q^{\otimes n}\{\phi_n=1\},
  \sup_{Q\in\mathcal H_1(\gamma)}Q^{\otimes n}\{\phi_n=0\}
 \right\}.
$$

For later use, set 

$$
\gamma_0=2+\sqrt2,\qquad
 s=H^2(P_0,P_1),\qquad
 d=(\gamma-1)^2,\qquad
 k=\gamma^2-4\gamma+2,\qquad
 \Delta_\gamma=\frac{k}{\gamma^2}.
\tag{2.2}
$$

 The parameter $\Delta_\gamma$ is positive when $\gamma\gt \gamma_0$. It is distinct from the model-dependent expectation gap defined below.

### 2.1 Definition and deterministic properties

Let $u=\sqrt{p_0}$ and $v=\sqrt{p_1}$. Define measurable functions 

$$
a=(\gamma u-v)_+,\qquad
 b=(\gamma v-u)_+,\qquad
 f=a+b,
\tag{2.3}
$$

 and the score 

$$
t_\gamma(x)=
 \begin{cases}
   a(x)/f(x),&f(x)\gt 0,\\[2pt]
   1/2,&f(x)=0.
 \end{cases}
\tag{2.4}
$$

 Because $\gamma\gt 1$, one has $f\gt 0$ exactly when $u+v\gt 0$. The score is measurable and takes values in $[0,1]$. Equivalently, 

$$
t_\gamma
 =\operatorname{clip}_{[0,1]}
 \left\{\frac12+
       \frac{\gamma+1}{2(\gamma-1)}\,\frac{u-v}{u+v}\right\},
\tag{2.5}
$$

 where the ratio is set to zero on $\{u=v=0\}$ and $\operatorname{clip}_{[0,1]}(z)=\max\{0,\min\{1,z\}\}$. The constants 

$$
A=\int_{\mathcal X}af\,d\mu,\qquad
 B=\int_{\mathcal X}bf\,d\mu
\tag{2.6}
$$

 depend only on the reference pair and $\gamma$.

**Lemma 2.1 (Expectation intervals).**

For every $\gamma\gt 1$, the constants in (2.6) satisfy 

$$
d\le A\lt \infty,\qquad d\le B\lt \infty.
$$

 For every target in the corresponding hypothesis, 

$$
\mathbb E_Qt_\gamma\ge\frac dA
       \quad(Q\in\mathcal H_0(\gamma)),\qquad
 \mathbb E_Qt_\gamma\le1-\frac dB
       \quad(Q\in\mathcal H_1(\gamma)).
\tag{2.7}
$$

 These statements allow $Q\{p_0=p_1=0\}\gt 0$.

**Proof.**

Since $a,b\le\gamma(u+v)$ and $af,bf\le f^2$, the two integrals are finite. Neither is zero. Indeed, $A=0$ would imply $a=0$ $\mu$-almost everywhere, hence $\gamma u\le v$ almost everywhere and $\gamma^2\int u^2\,d\mu\le\int v^2\,d\mu$, contrary to $\gamma\gt 1$. The argument for $B$ is symmetric.

If $Q\in\mathcal H_0(\gamma)$, then the affinity representation of Hellinger distance gives 

$$
\int_{\mathcal X}(\gamma u-v)\sqrt q\,d\mu\ge\gamma-1.
$$

 Consequently $\int a\sqrt q\,d\mu\ge\gamma-1$. The identity $a=\sqrt{t_\gamma}\sqrt{af}$ holds pointwise, including on $\{f=0\}$. Cauchy--Schwarz therefore yields 

$$
d\le\left(\int a\sqrt q\,d\mu\right)^2
   \le\left(\int q t_\gamma\,d\mu\right)
        \left(\int af\,d\mu\right)
   =A\,\mathbb E_Qt_\gamma.
$$

 The analogous identity $b=\sqrt{1-t_\gamma}\sqrt{bf}$ proves the second assertion in (2.7). The identities, rather than an assumption that $q$ vanishes on $\{f=0\}$, justify the calculation on the common zero set. Finally, apply the first bound with $Q=P_0$ and the second with $Q=P_1$. Since $0\le t_\gamma\le1$, they give $A\ge d$ and $B\ge d$. $\square$

**Lemma 2.2 (Pointwise inequality and separation).**

For $\gamma\ge\gamma_0$ and all nonnegative real numbers $u,v$, the functions in (2.3) satisfy 

$$
f^2\le2d(u^2+v^2)-k(u-v)^2.
\tag{2.8}
$$

 In the measure-space setting above, this implies 

$$
A+B\le4d-2ks.
\tag{2.9}
$$

 If $\gamma\gt \gamma_0$ and $s\gt 0$, the quantity 

$$
G=\frac dA+\frac dB-1
\tag{2.10}
$$

 is positive and satisfies 

$$
G\ge\frac{2ks}{4d-2ks}\ge\frac{ks}{2d}.
\tag{2.11}
$$

 For the threshold 

$$
\tau=\frac12\left(\frac dA+1-\frac dB\right),
\tag{2.12}
$$

 one has $0\le\tau\le1$ and 

$$
\begin{aligned}
 \mathbb E_Qt_\gamma-\tau
      &\ge\frac G2\ge\frac{\Delta_\gamma s}{4}
            &&(Q\in\mathcal H_0(\gamma)), \\
 \tau-\mathbb E_Qt_\gamma
      &\ge\frac G2\ge\frac{\Delta_\gamma s}{4}
            &&(Q\in\mathcal H_1(\gamma)).
 
\end{aligned}
\tag{2.13}
$$

**Proof.**

In the region $u\le\gamma v$ and $v\le\gamma u$, one has $f=(\gamma-1)(u+v)$, and the right side of (2.8) minus its left side is $(2\gamma-1)(u-v)^2$. In the region $u\ge\gamma v$, the same difference equals 

$$
(\gamma-1)v\{(\gamma+1)v+2(\gamma-2)u\},
$$

 which is nonnegative. The remaining region is symmetric. Integration uses $\int(u^2+v^2)\,d\mu=2$ and $\int(u-v)^2\,d\mu=2s$.

For positive $A,B$, $1/A+1/B\ge4/(A+B)$. Thus 

$$
G\ge\frac{4d}{A+B}-1
   \ge\frac{4d}{4d-2ks}-1
   =\frac{2ks}{4d-2ks}.
$$

 The denominator is positive: for example, $0\le s\le1$ and $d-k=2\gamma-1\gt 0$ imply $4d-2ks\gt 0$. Its upper bound $4d$ yields the second bound in (2.11). Both $d/A$ and $1-d/B$ are in $[0,1]$ by Lemma 2.1; hence their midpoint lies in that interval. The expectation bounds give a margin of at least $G/2$. Finally, 

$$
\frac{ks}{4d}\ge\frac{ks}{4\gamma^2}
               =\frac{\Delta_\gamma s}{4},
$$

 because $d\le\gamma^2$. $\square$

### 2.2 Variance and finite-sample error

**Lemma 2.3 (Variance under the robustness promise).**

If $\gamma\ge\gamma_0$ and $Q\in\mathcal H_0(\gamma)\cup\mathcal H_1(\gamma)$, then 

$$
\operatorname{Var}_Q(t_\gamma)
 \le\mathbb E_Q(t_\gamma-1/2)^2
 \le(3+2\sqrt2)s\le6s.
\tag{2.14}
$$

**Proof.**

Put $K_\gamma=(\gamma+1)/(2(\gamma-1))$ and $z=t_\gamma-1/2$. Equation (2.5) gives 

$$
|z|\le
 K_\gamma\frac{|u-v|}{u+v},\qquad |z|\le\frac12,
\tag{2.15}
$$

 where the ratio is zero on $\{u=v=0\}$. For either $i\in\{0,1\}$, Minkowski's inequality implies 

$$
\begin{aligned}
 \|\sqrt q\,z\|_{L^2(\mu)}
 &\le\|\sqrt{p_i}\,z\|_{L^2(\mu)}
      +\|(\sqrt q-\sqrt{p_i})z\|_{L^2(\mu)}\\
 &\le K_\gamma\|u-v\|_{L^2(\mu)}
      +\frac12\|\sqrt q-\sqrt{p_i}\|_{L^2(\mu)}\\
 &=\sqrt2K_\gamma\sqrt s+\frac1{\sqrt2}H(Q,P_i).
\end{aligned}
$$

 Choose $i$ according to the hypothesis containing $Q$. The promise and the triangle inequality give 

$$
\sqrt\gamma H(Q,P_i)
 \le H(Q,P_{1-i})
 \le H(Q,P_i)+\sqrt s,
$$

 so that 

$$
H(Q,P_i)\le\frac{\sqrt s}{\sqrt\gamma-1}.
$$

 For $\gamma\ge\gamma_0$, one has $K_\gamma\le1$ and $(\sqrt\gamma-1)^{-1}\le\sqrt2$; the latter follows from $\gamma_0\gt (1+1/\sqrt2)^2$. It follows that $\|\sqrt q\,z\|_2\le(\sqrt2+1)\sqrt s$. Squaring proves the second inequality in (2.14). The first holds because variance is no greater than the second moment about any deterministic center. On the common zero set the score is $1/2$, so target mass there contributes zero to $\mathbb E_Qz^2$. $\square$

We record the elementary concentration facts used below, including their proofs to make the numerical sample bound self-contained.

**Lemma 2.4 (Concentration for bounded observations).**

Let $Z_1,\ldots,Z_n$ be independent identically distributed random variables in $[0,1]$, with mean $m$ and variance at most $\sigma^2$. For $r\gt 0$, either one-sided deviation of their average from $m$ has probability at most 

$$
\exp\left\{-\frac{nr^2}{2(\sigma^2+r/3)}\right\}.
\tag{2.16}
$$

 The following bound also holds for either one-sided deviation: 

$$
\exp(-2nr^2).
\tag{2.17}
$$

**Proof.**

Let $W=Z_1-m$. Then $|W|\le1$, $\mathbb EW=0$, and $\mathbb EW^2\le\sigma^2$. For $0\lt \lambda\lt 3$, expansion of the exponential, $|W|^j\le W^2$ for $j\ge2$, and $j!\ge2\cdot3^{j-2}$ give 

$$
\log\mathbb Ee^{\lambda W}
 \le\frac{\lambda^2\sigma^2}{2(1-\lambda/3)}.
$$

 The same bound holds with $W$ replaced by $-W$. Exponential Markov inequality and independence, with $\lambda=r/(\sigma^2+r/3)$ when $\sigma^2\gt 0$, prove (2.16). The case of zero variance is immediate.

For (2.17), let $K(\lambda)=\log\mathbb E e^{\lambda(Z_1-m)}$. The second derivative of $K$ is the variance of $Z_1$ under exponential tilting, and is at most $1/4$ because the tilted variable still belongs to $[0,1]$. Since $K(0)=K'(0)=0$, integration gives $K(\lambda)\le\lambda^2/8$ for all real $\lambda$. Applying exponential Markov inequality to the independent sum and optimizing at $\lambda=4r$ or $-4r$ proves the assertion. $\square$

**Theorem 2.5 (Uniform upper bound above the critical slack).**

Assume the dominated setting specified at the start of this section, $P_0\ne P_1$, and $\gamma\gt \gamma_0$. For iid observations $X_1,\ldots,X_n$ from an arbitrary target $Q$, define the measurable test 

$$
\phi_n=
 \begin{cases}
  0,&n^{-1}\sum_{j=1}^n t_\gamma(X_j)\ge\tau,\\
  1,&n^{-1}\sum_{j=1}^n t_\gamma(X_j)\lt \tau,
 \end{cases}
\tag{2.18}
$$

 where $\tau$ is given by (2.12). Its maximum error over (2.1) is at most 

$$
\exp\left\{-\frac{n s\Delta_\gamma^2}{256}\right\}.
\tag{2.19}
$$

 Consequently, for every $\delta\in(0,1/2)$, the sample bound 

$$
n\ge
 \left\lceil
   \frac{256}{s\Delta_\gamma^2}\log\frac1\delta
 \right\rceil
\tag{2.20}
$$

 suffices uniformly over all promised target densities, including those with positive mass on the common zero set of the reference densities.

**Proof.**

Set $r=\Delta_\gamma s/4$. Since $\gamma\gt \gamma_0$, $0\lt \Delta_\gamma\lt 1$. Under either hypothesis, Lemma 2.2 shows that a wrong decision requires a one-sided deviation of the sample average from its expectation by at least $r$. Lemma 2.3 and (2.16) bound each error by 

$$
\exp\left\{-\frac{nr^2}{2(6s+r/3)}\right\}.
$$

 Because $r\le s/4$, the denominator is at most $16s$. The exponent is therefore at least $n\Delta_\gamma^2s/256$, proving (2.19). There is no factor of two: the claimed risk is the maximum of the two error probabilities, and the same bound applies separately to each. $\square$

## 3 An exact pairwise certificate from three integrals

Fix distinct probability densities $p_0,p_1$ with respect to a fixed dominating measure $\mu$, and let $u=\sqrt{p_0}$, $v=\sqrt{p_1}$, and $s=H^2(P_0,P_1)=1-\langle u,v\rangle\gt 0$. Choose finite nonnegative measurable versions of the densities, modifying them on a $\mu$-null set if necessary. Inner products and norms in this section are in $L^2(\mu)$. Every target $Q$ has a density $q$ with respect to the same $\mu$. No support containment or positive lower bound on the densities is assumed. The promise sets are 

$$
\mathcal H_i(\gamma)=
 \{Q:\gamma H^2(Q,P_i)\le H^2(Q,P_{1-i})\},\qquad i=0,1.
$$

 The certificate and upper bounds below do not require atomlessness.

For $\gamma\ge1$, put $c=\gamma-1$ and define 

$$
a=(\gamma u-v)_+,\qquad b=(\gamma v-u)_+,\qquad
 \alpha=\|a\|^2,\quad\beta=\|b\|^2,\quad\chi=\langle a,b\rangle.
\tag{3.1}
$$

 These quantities, and subsequent ones constructed from them, may be given a subscript $\gamma$ when their parameter dependence matters. Set 

$$
D=\alpha+\beta-2\chi,\qquad
 \theta_*=\operatorname{clip}_{[0,1]}
               \frac{\beta-\chi}{D},\qquad
 f=\theta_*a+(1-\theta_*)b,\qquad m=\|f\|.
\tag{3.2}
$$

 Here $\operatorname{clip}_{[0,1]}(x)=\max\{0,\min\{1,x\}\}$.

**Lemma 3.1 (Gram minimization and projection).**

For every $\gamma\ge1$, the quantities in (3.1) are finite, and 

$$
\alpha,\beta\ge(c+s)^2\gt c^2,\qquad D\gt 0,\qquad m\gt 0.
\tag{3.3}
$$

 The number $\theta_*$ is the unique minimizer of $\|\theta a+(1-\theta)b\|^2$ over $\theta\in[0,1]$. In all cases, 

$$
\langle a,f\rangle\ge m^2,\qquad
 \langle b,f\rangle\ge m^2.
\tag{3.4}
$$

 If $m\le c$, then $0\lt \theta_*\lt 1$ and 

$$
\langle a,f\rangle=\langle b,f\rangle=m^2,\qquad
 m^2=\frac{\alpha\beta-\chi^2}{D}.
\tag{3.5}
$$

**Proof.**

Finiteness follows from $a\le\gamma u$ and $b\le\gamma v$. Moreover, 

$$
\langle a,u\rangle
 \ge\gamma\langle u,u\rangle-\langle v,u\rangle
 =c+s.
$$

 Cauchy--Schwarz and $\|u\|=1$ give $\alpha\ge(c+s)^2$; the argument for $\beta$ is symmetric. At every point where $u\ne v$, the difference $a-b$ has the same strict sign as $u-v$. Since the reference densities are distinct, $D=\|a-b\|^2\gt 0$.

For $\theta\in[0,1]$, direct expansion gives 

$$
\|\theta a+(1-\theta)b\|^2
   =\beta+2(\chi-\beta)\theta+D\theta^2.
\tag{3.6}
$$

 Strict convexity proves the formula and uniqueness in (3.2). Each convex combination is nonzero, since $a,b$ are nonnegative nonzero functions. Continuity on the compact interval implies $m\gt 0$. Minimality also implies $\|f+\varepsilon(a-f)\|^2\ge\|f\|^2$ for $0\le\varepsilon\le1$. Taking the right derivative at zero proves $\langle a-f,f\rangle\ge0$; the same argument with $b$ proves (3.4).

If $m\le c$, neither endpoint can minimize the norm, since their squared norms are strictly greater than $c^2$. The derivative of (3.6) then vanishes. Thus $\langle a-b,f\rangle=0$. Together with $\theta_*\langle a,f\rangle+(1-\theta_*)\langle b,f\rangle=m^2$, this gives the two equalities of inner products. Substituting the interior minimizer into (3.6) yields the displayed formula for $m^2$. $\square$

The quadratic expression (3.6), evaluated at the clipped minimizer, applies without an interior assumption. The determinant expression in (3.5) should only be used when the minimizer is interior. This distinction matters for the converse construction as well as for numerical evaluation.

**Lemma 3.2 (A common positive-part affinity).**

Let $r$ range over probability densities with respect to $\mu$. Then 

$$
m=\max_r\min\{\langle a,\sqrt r\rangle,
                    \langle b,\sqrt r\rangle\}.
\tag{3.7}
$$

 The maximum is attained by the density 

$$
r_\star=(f/m)^2,
\tag{3.8}
$$

 for which both positive-part affinities are at least $m$.

**Proof.**

For every density $r$, 

$$
\min\{\langle a,\sqrt r\rangle,\langle b,\sqrt r\rangle\}
 \le\theta_*\langle a,\sqrt r\rangle
       +(1-\theta_*)\langle b,\sqrt r\rangle
 =\langle f,\sqrt r\rangle\le m.
$$

 The function in (3.8) integrates to one, and its nonnegative square root is $f/m$. Equation (3.4) makes both affinities at least $m$, proving equality and attainment. $\square$

The density $r_\star$ is a comparison density for the positive-part constraints. It is not asserted to satisfy both original signed robustness promises.

**Theorem 3.3 (Pairwise bounded-score certificate).**

Fix $\gamma\gt 1$ and suppose $m\lt c$. Define the measurable score 

$$
T_\gamma(x)=
 \begin{cases}
  \theta_*a(x)/f(x),&f(x)\gt 0,\\
  1/2,&f(x)=0,
 \end{cases}
\tag{3.9}
$$

 and the constants 

$$
L=\frac{c^2\theta_*}{m^2},\qquad
 U=1-\frac{c^2(1-\theta_*)}{m^2},\qquad
 G=L-U=\frac{c^2}{m^2}-1,\qquad \tau=\frac{L+U}{2}.
\tag{3.10}
$$

 Then $0\le U\lt L\le1$, and 

$$
\mathbb E_QT_\gamma\ge L\quad(Q\in\mathcal H_0(\gamma)),
 \qquad
 \mathbb E_QT_\gamma\le U\quad(Q\in\mathcal H_1(\gamma)).
$$

 The test reporting $0$ when $n^{-1}\sum_{j=1}^n T_\gamma(X_j)\ge\tau$ and $1$ otherwise has maximum error at most 

$$
\exp(-nG^2/2).
\tag{3.11}
$$

 In particular, $n\ge\lceil2G^{-2}\log(1/\delta)\rceil$ suffices for maximum error at most $\delta$.

**Proof.**

By Lemma 3.1, the minimizer is interior. Hence $T_\gamma\in[0,1]$ and $f=0$ exactly on the common zero set $\{u=v=0\}$. Under $\mathcal H_0(\gamma)$, the affinity form of the promise gives 

$$
\langle a,\sqrt q\rangle
 \ge\langle\gamma u-v,\sqrt q\rangle\ge c.
$$

 The pointwise identity $a=\sqrt{T_\gamma}\sqrt{af/\theta_*}$ holds also where $f=0$. Cauchy--Schwarz and (3.5) imply 

$$
c^2
 \le\left(\int a\sqrt q\,d\mu\right)^2
 \le\frac{\langle a,f\rangle}{\theta_*}\mathbb E_QT_\gamma
 =\frac{m^2}{\theta_*}\mathbb E_QT_\gamma.
$$

 The corresponding identity for $b$ and $1-T_\gamma$ proves the alternative bound. Applying these bounds to $Q=P_0$ and $Q=P_1$ shows $L\le1$ and $U\ge0$; the other endpoint inequalities follow directly from their definitions. Since $m\lt c$, their difference $G$ is strictly positive.

Under either promise, an incorrect decision requires a one-sided deviation of the empirical mean from its expectation by at least $G/2$. Hoeffding's inequality for variables in $[0,1]$ gives $\exp\{-2n(G/2)^2\}$ for each error separately. This proves (3.11) without a union factor. The identities used above allow arbitrary target mass on the common zero set, where the score is $1/2$. $\square$

## 4 Microstructure and the fixed-pair obstruction

Fix a measurable space $(\mathcal X,\mathcal F)$, a measure $\mu$, and two distinct probability densities $p_0,p_1$ with respect to $\mu$. All target densities use this same dominating measure. Write 

$$
u=\sqrt{p_0},\qquad v=\sqrt{p_1},\qquad
 s=1-\int uv\,d\mu\gt 0,
 \qquad c=\gamma-1\gt 0,
$$

 where $\gamma\gt 1$ is fixed, and set 

$$
a=(\gamma u-v)_+,
 \qquad b=(\gamma v-u)_+,
 \qquad
 m=\min_{0\le\theta\le1}\|\theta a+(1-\theta)b\|_2.
\tag{4.1}
$$

 Assume throughout this section that the finite measure $\nu=P_0+P_1$ is atomless. The ambient measure $\mu$ need not be atomless. Our normalization of squared Hellinger distance is 

$$
H^2(Q,P)=1-\int\sqrt{qp}\,d\mu.
$$

 Thus the strict null promise has the equivalent form 

$$
\gamma H^2(Q,P_0)\lt H^2(Q,P_1)
 \quad\Longleftrightarrow\quad
 \int(\gamma u-v)\sqrt q\,d\mu\gt c.
\tag{4.2}
$$

 The strict alternative is obtained by interchanging the model indices.

### 4.1 Divisibility of atomless finite measures

We call a finite measure atomless when every measurable set of positive measure has a measurable subset of strictly intermediate measure.

**Lemma 4.1 (Exact subdivision).**

Let $\lambda$ be a finite atomless measure, and let $E$ be measurable. For every $t\in[0,\lambda(E)]$, there exists a measurable $F\subset E$ with $\lambda(F)=t$. In particular, if $\lambda(E)\gt 0$, then for each positive integer $N$ the set $E$ can be partitioned into $N$ measurable cells of equal $\lambda$-measure.

**Proof.**

First, any positive-measure set contains a subset of positive measure at most any prescribed $d\gt 0$. To see this, repeatedly split the current set into two positive-measure pieces and retain the smaller one. The retained measure is at most half its previous value, so finitely many such steps suffice.

The target masses $t=0$ and $t=\lambda(E)$ are immediate. For an intermediate target, choose disjoint pieces greedily as follows. At stage $j$, let $R_j$ denote the remainder and $d_j\gt 0$ the remaining target mass. Set 

$$
\alpha_j=\sup\{\lambda(B):B\subset R_j\text{ measurable},
                                  \ \lambda(B)\le d_j\}.
$$

 Since $\lambda(R_j)\ge d_j$, the small-subset observation gives $\alpha_j\gt 0$. Choose a piece $B_j\subset R_j$ with $\alpha_j/2\lt \lambda(B_j)\le d_j$. Stop if the target is attained; otherwise continue. In the infinite case, $d_j$ decreases to some $d_\infty\ge0$. If $d_\infty\gt 0$, the final remainder contains a measurable set $C$ with $0\lt \lambda(C)\le d_\infty$. It is admissible in every supremum defining $\alpha_j$. Consequently every chosen piece has measure greater than $\lambda(C)/2$, contradicting finiteness of $\lambda(E)$. Hence $d_\infty=0$, and countable additivity shows that the union of the chosen pieces has measure $t$. The equal-cell assertion follows by choosing $N-1$ pieces of measure $\lambda(E)/N$ successively and using the remainder as the last cell. $\square$

**Lemma 4.2 (Transfer of atomlessness).**

If a finite measure $R=r\,d\mu$ satisfies $R\ll\nu$, then $R$ is atomless.

**Proof.**

Put $g=r/(p_0+p_1)$ on $\{p_0+p_1\gt 0\}$ and $g=0$ elsewhere. Absolute continuity gives $R=g\,d\nu$. If $R(E)\gt 0$, some 

$$
E_j=E\cap\{1/j\le g\le j\}
$$

 has positive $R$-measure and thus positive $\nu$-measure. By the small-subset step in Lemma 4.1, choose $B\subset E_j$ with $0\lt \nu(B)\le R(E)/(2j)$. Then 

$$
0\lt \frac{\nu(B)}j\le R(B)\le j\nu(B)
 \le\frac{R(E)}2\lt R(E).
$$

 This rules out an $R$-atom. $\square$

### 4.2 Realizing a positive-part affinity by a finite prior

**Lemma 4.3 (Signed-affinity realizability).**

Let $r$ be a probability density, let $h\in L^2(\mu)$, and assume only that the finite restriction $R|_{\{h\lt 0\}}$ is atomless. Suppose 

$$
A:=\int h_+\sqrt r\,d\mu\gt c.
$$

 For every finite sample size $n$ and every $\tau\gt 0$, there is a finite prior $\Pi$ on probability densities $q$ such that 

$$
\int h\sqrt q\,d\mu\gt c
\tag{4.3}
$$

 for every prior member, and the mixture $M_n=\mathbb E_\Pi Q^{\otimes n}$ satisfies 

$$
\operatorname{TV}(M_n,R^{\otimes n})\lt \tau.
$$

 Every constructed target also satisfies $Q\ll R$.

**Proof.**

It suffices to consider $0\lt \tau\lt 1$. Define 

$$
E_- =\{h\lt 0\},\quad E_+=\{h\ge0\},\quad
 \beta=R(E_-),\quad D=\int h_-\sqrt r\,d\mu,
 \quad\eta=A-c\gt 0.
$$

 The quantity $D$ is finite by Cauchy--Schwarz. If $\beta=0$, then the one-point prior $q=r$ works. Assume $\beta\gt 0$ and choose a positive integer $L$ so large that 

$$
\frac{D}{\eta\sqrt L}\lt \frac\tau2.
\tag{4.4}
$$

 For an integer $K\ge1$ to be selected below, put $N=KL$. Lemma 4.1 partitions $E_-$ into $N$ cells $C_1,\ldots,C_N$ of equal $R$-mass $\beta/N$. Choose a uniform $K$-element subset $J$ of $[N]$, let $S_J=\bigcup_{j\in J}C_j$, and define 

$$
q_J=r\mathbf1_{E_+}+Lr\mathbf1_{S_J}.
\tag{4.5}
$$

 Each $q_J$ is nonnegative and integrates to $(1-\beta)+LK\beta/N=1$. It is absolutely continuous with respect to $R$, and its signed affinity is 

$$
\int h\sqrt{q_J}\,d\mu=A-Z_J,
 \qquad Z_J=\sqrt L\int_{S_J}h_-\sqrt r\,d\mu.
$$

 Every cell is selected with probability $K/N=1/L$, so 

$$
\mathbb E Z_J=\frac D{\sqrt L},
 \qquad
 \Pr(Z_J\ge\eta)
 \le\frac{D}{\eta\sqrt L}\lt \frac\tau2.
$$

 Call $J$ good when $Z_J\lt \eta$. Every good member satisfies the strict inequality (4.3).

Let $\widetilde M_n$ be the mixture before conditioning on goodness. Under both $\widetilde M_n$ and $R^{\otimes n}$, the binary region labels $E_+,E_-$ are iid with probabilities $1-\beta,\beta$. These region probabilities do not depend on $J$. Conditional on the labels, all positive-region observations have their common conditional $R$-law. If there are $k$ negative-region observations, their cell indices under the mixture are obtained by choosing a uniform $K$-subset of $[N]$ and then drawing $k$ independent uniform indices from that subset. Under $R^{\otimes n}$, the indices are iid uniform on $[N]$.

Conditional on all indices being distinct, both laws are uniform over ordered distinct $k$-tuples. Conditional on their indices, the within-cell observations have the same independent conditional $R$-laws in both experiments. A specified index pair coincides with probability $1/K$ under the mixture and $1/N$ under the comparison law. By a union bound, their collision probabilities are at most $\binom k2/K$ and $\binom k2/N$, respectively. Comparing each law to their common law conditioned on distinctness and averaging over the labels gives 

$$
\operatorname{TV}(\widetilde M_n,R^{\otimes n})
 \le\binom n2\left(\frac1K+\frac1N\right).
\tag{4.6}
$$

 If the distinctness event has zero probability, then $k\gt K$ or $k\gt N$, in which case the bound is at least one. The cases $k=0,1$ have distance zero, so this reasoning covers all cases.

Choose $K$ large enough that the right side of (4.6) is less than $\tau/2$. Condition the finite uniform prior on the good subsets, which have positive probability. Write $M_n$ for its resulting sample mixture. If $p_{\mathrm{bad}}$ is the discarded prior probability, then 

$$
\widetilde M_n
  =(1-p_{\mathrm{bad}})M_n+p_{\mathrm{bad}}M_n^{\mathrm{bad}},
 \qquad
 \operatorname{TV}(M_n,\widetilde M_n)
  \le p_{\mathrm{bad}}\lt \frac\tau2.
$$

 When $p_{\mathrm{bad}}=0$, the same inequality is immediate. The triangle inequality completes the proof. $\square$

### 4.3 Exact convexification of every finite experiment

For $i=0,1$, write 

$$
h_i=\gamma\sqrt{p_i}-\sqrt{p_{1-i}},\qquad a_i=(h_i)_+,
$$

 and define classes of probability densities by 

$$
\begin{aligned}
 \mathcal H_i^\gt 
   &=\left\{Q:\int h_i\sqrt q\,d\mu\gt c\right\},\\
 \mathcal H_i^\ge
   &=\left\{Q:\int h_i\sqrt q\,d\mu\ge c\right\},\\
 \mathcal K_i
   &=\left\{R:\int a_i\sqrt r\,d\mu\ge c\right\}.
\end{aligned}
$$

 These classes permit target mass on the common zero set of the models, including mass on any ambient $\mu$-atoms there.

**Theorem 4.4 (Explicit finite-experiment convexification).**

For every finite $n$ and each $i=0,1$, 

$$
\begin{aligned}
 \overline{\operatorname{conv}}^{\mathrm{TV}}
       \{Q^{\otimes n}:Q\in\mathcal H_i^\gt \}
 &=\overline{\operatorname{conv}}^{\mathrm{TV}}
       \{Q^{\otimes n}:Q\in\mathcal H_i^\ge\}\\
 &=\overline{\operatorname{conv}}^{\mathrm{TV}}
       \{R^{\otimes n}:R\in\mathcal K_i\}.
\end{aligned}
$$

 Consequently every bounded measurable test statistic has the same supremum of its expectation over the three corresponding product classes. In particular, each individual test has the same maximum error for the original strict classes, the original weak classes, and the positive-part classes $\mathcal K_0,\mathcal K_1$. For one observation, 

$$
\overline{\operatorname{conv}}^{\mathrm{TV}}\mathcal H_i^\gt 
 =\overline{\operatorname{conv}}^{\mathrm{TV}}\mathcal H_i^\ge
 =\mathcal K_i.
$$

**Proof.**

Since $h_i\le a_i$ pointwise, the inclusions from left to right are immediate. For the converse, first suppose $\int a_i\sqrt r\,d\mu\gt c$. The negative region satisfies 

$$
\{h_i\lt 0\}\subset\{p_{1-i}\gt 0\}.
$$

 For any $\mu$-density $r$, its restricted finite measure $R|_{\{h_i\lt 0\}}$ is therefore absolutely continuous with respect to $\nu$ and is atomless by Lemma 4.2. Lemma 4.3 applies to this $R$. The construction leaves its mass on the common model zero set unchanged.

For an arbitrary $R\in\mathcal K_i$, including its boundary, put 

$$
r_\eta=(1-\eta)r+\eta\frac{a_i^2}{\|a_i\|_2^2},
 \qquad 0\lt \eta\lt 1.
$$

 Cauchy--Schwarz against $\sqrt{p_i}$ and $a_i\ge h_i$ give $\|a_i\|_2\ge c+s\gt c$. Concavity of the square root consequently yields 

$$
\int a_i\sqrt{r_\eta}\,d\mu
 \ge(1-\eta)c+\eta\|a_i\|_2\gt c.
$$

 Moreover, $\operatorname{TV}(R_\eta,R)\le\eta$ and hence $\operatorname{TV}(R_\eta^{\otimes n},R^{\otimes n})\le n\eta$. Thus every $R^{\otimes n}$ with $R\in\mathcal K_i$ lies in the first closed convex hull. Taking closed convex hulls proves the reverse inclusion.

Expectation of a bounded measurable statistic is affine under finite mixing and continuous in total variation. It therefore has the same supremum over a class and its total-variation closed convex hull. Apply this observation separately to a test and its complementary error statistic to obtain the assertion about each individual test.

Finally, $\mathcal K_i$ is convex by concavity of the square-root affinity. It is also closed in total variation, since 

$$
\left|\int a_i(\sqrt r-\sqrt q)\,d\mu\right|
 \le\|a_i\|_2\|\sqrt r-\sqrt q\|_2
 \le\|a_i\|_2\sqrt{\|r-q\|_1}.
$$

 The case $n=1$ now follows. $\square$

**Equivalent ordinary Hellinger balls.**

Let $P_i^+$ have density $a_i^2/\|a_i\|_2^2$, and set $\varrho_i^2=1-c/\|a_i\|_2\in(0,1)$. Direct substitution gives 

$$
\mathcal K_i=\{R:H^2(R,P_i^+)\le\varrho_i^2\}.
$$

 The finite-experiment reduction therefore replaces the relative classes by two ordinary Hellinger balls with explicit new centers and radii, while preserving the worst error of every individual test. Robust testing over ordinary Hellinger balls and their admissible-radius boundaries were already studied by Gül and Zoubir \[7\], especially their Section 4. The Gram geometry and ball-boundary optimization are not separately claimed as original here. The explicit reduction from relative classes is the finite-experiment assertion proved above.

### 4.4 The fixed-pair impossibility theorem

**Theorem 4.5 (Nonatomic fixed-pair obstruction, including equality).**

Under the setting of this section, suppose $m\ge c$. For every finite $n$, the minimax maximum error equals $1/2$, even when the two target classes are restricted to strict promises and to targets $Q\ll\nu$. The same equality holds for the unrestricted dominated target classes under weak promises.

**Proof.**

The continuous function in (4.1) attains its minimum at some $\theta_*\in[0,1]$. Set 

$$
f_*=\theta_*a+(1-\theta_*)b,
 \qquad w_*=f_*/m,
 \qquad r_*=w_*^2.
$$

 These definitions are legitimate because $m\ge c\gt 0$. For either endpoint $z\in\{a,b\}$, minimality implies that the right derivative at zero of $\|f_*+t(z-f_*)\|_2^2$ is nonnegative. Therefore 

$$
\langle a,f_*\rangle\ge m^2,
 \qquad \langle b,f_*\rangle\ge m^2,
\tag{4.7}
$$

 and hence $\int aw_*\,d\mu\ge m$ and $\int bw_*\,d\mu\ge m$. Moreover, 

$$
\|a\|_2\ge\langle a,u\rangle
 \ge\gamma-\langle u,v\rangle=c+s\gt c,
 \qquad \|b\|_2\ge c+s\gt c.
\tag{4.8}
$$

For $0\lt \varepsilon\lt 1$, define the probability densities 

$$
r_{0,\varepsilon}=(1-\varepsilon)r_*
       +\varepsilon\frac{a^2}{\|a\|_2^2},
 \qquad
 r_{1,\varepsilon}=(1-\varepsilon)r_*
       +\varepsilon\frac{b^2}{\|b\|_2^2}.
$$

 Concavity of the square root, followed by (4.7) and (4.8), gives 

$$
\int a\sqrt{r_{0,\varepsilon}}\,d\mu
 \ge(1-\varepsilon)\int aw_*\,d\mu
       +\varepsilon\|a\|_2\gt c,
 \qquad
 \int b\sqrt{r_{1,\varepsilon}}\,d\mu\gt c.
$$

 This remains strict in the boundary case $m=c$. All these visible laws are absolutely continuous with respect to $\nu$, since $a,b$, and $f_*$ vanish outside the joint model support. Lemma 4.2 makes them atomless.

The common component in the two visible laws cancels, yielding 

$$
\operatorname{TV}(R_{0,\varepsilon},R_{1,\varepsilon})
 =\varepsilon\operatorname{TV}\left(
       \frac{a^2}{\|a\|_2^2}\,d\mu,
       \frac{b^2}{\|b\|_2^2}\,d\mu\right)
 \le\varepsilon.
$$

 Replacing one product coordinate at a time gives 

$$
\operatorname{TV}(R_{0,\varepsilon}^{\otimes n},
                   R_{1,\varepsilon}^{\otimes n})
 \le n\varepsilon.
\tag{4.9}
$$

Apply Lemma 4.3 to $h_0=\gamma u-v$ and $r_{0,\varepsilon}$, and then to $h_1=\gamma v-u$ and $r_{1,\varepsilon}$, at accuracy $\tau\gt 0$. This gives finite priors on strict null and strict alternative targets, respectively, all satisfying $Q\ll\nu$. Write $M_{0,n},M_{1,n}$ for their sample mixtures.

Let $\varphi:\mathcal X^n\to[0,1]$ be any randomized test, interpreted as the probability of reporting hypothesis 1. Its maximum error over the strict target classes is at least 

$$
\begin{aligned}
 \mathcal R(\varphi)
 &\ge\frac12\left(
       \mathbb E_{M_{0,n}}\varphi+
       \mathbb E_{M_{1,n}}(1-\varphi)\right)\\
 &\ge\frac12\left(
       \mathbb E_{R_{0,\varepsilon}^{\otimes n}}\varphi+
       \mathbb E_{R_{1,\varepsilon}^{\otimes n}}(1-\varphi)
       \right)-\tau\\
 &\ge\frac{1-\operatorname{TV}(
          R_{0,\varepsilon}^{\otimes n},
          R_{1,\varepsilon}^{\otimes n})}{2}-\tau\\
 &\ge\frac{1-n\varepsilon}{2}-\tau.
\end{aligned}
$$

 The testing inequality follows by integrating $p\varphi+q(1-\varphi)\ge\min(p,q)$ and using $\int\min(p,q)=1-\operatorname{TV}(P,Q)$. For this fixed finite $n$, let $\tau\downarrow0$ and then $\varepsilon\downarrow0$. The models and the test do not change. Every test consequently has maximum error at least $1/2$. A test that reports an independent fair coin has maximum error $1/2$, so equality follows. Enlarging the target classes to weak promises preserves the lower bound, while the same coin supplies the upper bound. $\square$

### 4.5 The lower rate at an individual pair's critical slack

In this subsection, expose the slack dependence by writing $a_\gamma=(\gamma u-v)_+$ and $b_\gamma=(\gamma v-u)_+$. The following result applies at any critical equality $m_{\gamma_c}=\gamma_c-1$. The uniqueness and testing interpretation of this equality are proved in Theorem 5.1 and Corollary 5.2; Proposition 5.3 gives the matching upper rate.

**Theorem 4.6 (Pair-dependent critical sample lower bound).**

Let $\gamma_c\gt 1$ satisfy $m_{\gamma_c}=c_*:=\gamma_c-1$, and let $\theta_*$ minimize the critical segment norm. Then $\theta_*\in(0,1)$. Define 

$$
\tau_*:=\min(\theta_*,1-\theta_*),
 \qquad
 M:=\frac{(\gamma_c/c_*)^2}{\tau_*^2}.
$$

 For $h=\gamma-\gamma_c\in(0,s/4]$ and every finite $n$, the minimax maximum error for this same fixed model pair satisfies 

$$
\mathcal R_n(P_0,P_1;\gamma)
 \ge\frac14\exp\left(-\frac{16Mnh^2}{s^2}\right).
\tag{4.10}
$$

 The bound already holds when the targets are restricted to strict promises and $Q\ll\nu$. In particular, maximum error at most $0\lt \delta\le1/8$ requires 

$$
n\ge\frac{s^2\log(1/\delta)}{48Mh^2}.
\tag{4.11}
$$

**Proof.**

At the critical slack, both endpoint norms are at least $c_*+s\gt c_*$. Thus a minimizer with norm $c_*$ cannot be an endpoint and $\tau_*\gt 0$. Set 

$$
f_*:=\theta_*a_{\gamma_c}+(1-\theta_*)b_{\gamma_c},
 \qquad w_*:=f_*/c_*,\qquad r_*:=w_*^2.
$$

 For $\varepsilon=2h/s\le1/2$, use the visible densities 

$$
r_{0,\varepsilon}=(1-\varepsilon)r_*
      +\varepsilon\frac{a_\gamma^2}{\|a_\gamma\|_2^2},
 \qquad
 r_{1,\varepsilon}=(1-\varepsilon)r_*
      +\varepsilon\frac{b_\gamma^2}{\|b_\gamma\|_2^2}.
$$

 The positive parts increase pointwise with $\gamma$. The critical projection inequalities, square-root concavity, and $\|a_\gamma\|_2\ge\gamma-1+s=c_*+h+s$ therefore imply 

$$
\begin{aligned}
 \int a_\gamma\sqrt{r_{0,\varepsilon}}\,d\mu
 &\ge(1-\varepsilon)c_*+\varepsilon(c_*+h+s)\\
 &=c_*+\varepsilon(h+s)\gt c_*+h=\gamma-1.
\end{aligned}
$$

 The corresponding inequality for $b_\gamma,r_{1,\varepsilon}$ is identical. Both visible laws are absolutely continuous with respect to $\nu$. Lemma 4.3 can consequently approximate their product laws by finite mixtures of strict targets $Q\ll\nu$.

We next control relative entropy without a support assumption beyond those already stated. Pointwise, 

$$
f_*\ge\tau_*(a_{\gamma_c}+b_{\gamma_c})
      \ge\tau_*c_*(u+v),
 \qquad r_*\ge\tau_*^2(u+v)^2.
$$

 Define, on $\{r_*\gt 0\}$, 

$$
k_0=\frac{a_\gamma^2}{\|a_\gamma\|_2^2r_*},
 \qquad
 k_1=\frac{b_\gamma^2}{\|b_\gamma\|_2^2r_*},
$$

 and set both to zero elsewhere. The numerators vanish where $r_*=0$. Thus these are valid densities relative to $R_*$ and $\int k_j\,dR_*=1$. The bounds $a_\gamma\le\gamma u$, $b_\gamma\le\gamma v$, and the endpoint norm bounds give 

$$
0\le k_j\le
 \frac{\gamma^2}{(\gamma-1+s)^2\tau_*^2}
 \le\frac{(\gamma_c/c_*)^2}{\tau_*^2}=M.
$$

 For the second inequality, $x/(x-1+s)$ is nonincreasing because $0\lt s\le1$, and $\gamma_c-1+s\ge c_*$. Hence 

$$
\int(k_0-k_1)^2\,dR_*
 \le\int(k_0^2+k_1^2)\,dR_*\le2M.
$$

 The visible laws have densities $1-\varepsilon+\varepsilon k_j$ relative to $R_*$, each at least $1-\varepsilon\ge1/2$. Using $\log x\le x-1$ gives $D\le\chi^2$, and therefore 

$$
\begin{aligned}
 D(R_{0,\varepsilon}\Vert R_{1,\varepsilon})
 &\le\chi^2(R_{0,\varepsilon}\Vert R_{1,\varepsilon})\\
 &\le\frac{\varepsilon^2}{1-\varepsilon}
           \int(k_0-k_1)^2\,dR_*\\
 &\le4M\varepsilon^2=\frac{16Mh^2}{s^2}.
\end{aligned}
$$

For completeness, every test between two laws $P,Q$ has average error at least $\frac14e^{-D(P\Vert Q)}$. Indeed, if $\rho=\int\sqrt{pq}$ and $O=\int\min(p,q)$, then Jensen's inequality gives $\rho\ge e^{-D(P\Vert Q)/2}$ and Cauchy--Schwarz gives $\rho^2\le O(2-O)\le2O$. The average error is at least $O/2$. Relative entropy is additive under products. Apply this bound to the visible product laws and let the two microstructure approximation errors tend to zero. This proves (4.10). Finally, error at most $\delta$ implies 

$$
n\ge\frac{s^2\log(1/(4\delta))}{16Mh^2}.
$$

 For $\delta\le1/8$, one has $\log(1/(4\delta))\ge\frac13\log(1/\delta)$, which proves (4.11). $\square$

**Quantifiers and scope.**

Each finite prior is a device for the minimax lower bound: its latent subset is chosen once for the entire experiment, and observations are iid from that one selected target. The fine partition and prior may depend on the fixed finite sample size and on the approximation accuracy. No approximation uniform over all $n$ is claimed. The models, the dominating measure, and the slack factor remain fixed in all limits. The strict-promise statement requires distinct models; when $p_0=p_1$, one has $m=c$ but both strict classes are empty. Combined with Theorem 3.3 for $m\lt c$, Theorem 4.5 gives the exact fixed-pair testability criterion $m\lt c$ for distinct model pairs with atomless $P_0+P_1$. The critical sample lower bound has constants depending on this same individual pair and its own critical slack. Proposition 5.3 supplies the matching upper rate.

## 5 The critical point of each reference pair

**Theorem 5.1 (A unique scalar critical point).**

For every distinct dominated reference pair there is a unique number $\gamma_{\mathrm c}\in(1,2+\sqrt2]$ satisfying 

$$
m_{\gamma_{\mathrm c}}=\gamma_{\mathrm c}-1.
\tag{5.1}
$$

 For all $\gamma\gt 1$, 

$$
m_\gamma\lt \gamma-1\quad\Longleftrightarrow\quad
 \gamma\gt \gamma_{\mathrm c}.
\tag{5.2}
$$

 It also satisfies 

$$
1+(1+\sqrt2)s\le\gamma_{\mathrm c}\le2+\sqrt2.
\tag{5.3}
$$

 Moreover, 

$$
\gamma_{\mathrm c}=2+\sqrt2
 \quad\Longleftrightarrow\quad
 p_0=p_1\ \ \mu\text{-almost everywhere on }\{p_0p_1\gt 0\}.
\tag{5.4}
$$

 These are statements about the scalar certificate and do not require atomlessness.

**Proof.**

At $\gamma=1$, the functions $(u-v)_+$ and $(v-u)_+$ have disjoint supports and positive squared norms $\alpha_1,\beta_1$. The latter are positive by (3.3). Thus 

$$
m_1^2=\frac{\alpha_1\beta_1}{\alpha_1+\beta_1}\gt 0.
$$

 For $\gamma'\ge\gamma\ge1$ and $h=\gamma'-\gamma$, the positive-part map gives pointwise 

$$
0\le a_{\gamma'}-a_\gamma\le hu,\qquad
 0\le b_{\gamma'}-b_\gamma\le hv.
\tag{5.5}
$$

 The norm of each fixed convex combination is therefore nondecreasing. Its change is at most $h\|\theta u+(1-\theta)v\|\le h$. Taking minima gives 

$$
0\le m_{\gamma'}-m_\gamma\le\gamma'-\gamma.
\tag{5.6}
$$

 Consequently $F(\gamma)=m_\gamma-(\gamma-1)$ is continuous and nonincreasing, with $F(1)\gt 0$.

Let $\gamma_0=2+\sqrt2$. For $\gamma\ge\gamma_0$, pointwise expansion gives 

$$
(a_\gamma+b_\gamma)^2
 \le2(\gamma-1)^2(u^2+v^2)
    -(\gamma^2-4\gamma+2)(u-v)^2.
\tag{5.7}
$$

 In the region where both positive parts are positive, the residual is $(2\gamma-1)(u-v)^2$. In the region $u\ge\gamma v$, it is $(\gamma-1)v\{(\gamma+1)v+2(\gamma-2)u\}$; the other region is symmetric. These expressions are nonnegative. Using the convex combination with $\theta=1/2$ and integrating gives 

$$
m_\gamma^2\le(\gamma-1)^2
 -\frac{s}{2}(\gamma^2-4\gamma+2).
\tag{5.8}
$$

 Thus $F(\gamma_0)\le0$ and $F(\gamma)\lt 0$ for every $\gamma\gt \gamma_0$. Continuity gives at least one zero in $(1,\gamma_0]$.

Suppose $F(\gamma_{\mathrm c})=0$, and write $c_*=\gamma_{\mathrm c}-1$ and $\theta_{\mathrm c}$ for its minimizer. It is interior by Lemma 3.1. Since $s\gt 0$, 

$$
r_0=\|\theta_{\mathrm c}u+(1-\theta_{\mathrm c})v\|
     =\sqrt{1-2\theta_{\mathrm c}(1-\theta_{\mathrm c})s}\lt 1.
\tag{5.9}
$$

 For every $h\gt 0$, evaluate the new minimum at the old minimizer and use (5.5). Nonnegativity and the triangle inequality give 

$$
m_{\gamma_{\mathrm c}+h}
 \le\|\theta_{\mathrm c}a_{\gamma_{\mathrm c}+h}
             +(1-\theta_{\mathrm c})b_{\gamma_{\mathrm c}+h}\|
 \le c_*+hr_0.
\tag{5.10}
$$

 It follows that $F(\gamma_{\mathrm c}+h)\le-h(1-r_0)\lt 0$. There can therefore be only one zero. Monotonicity proves (5.2).

For the lower bound in (5.3), nonnegativity and (3.3) give, for every $\theta\in[0,1]$, 

$$
\|\theta a+(1-\theta)b\|^2
 \ge(c+s)^2\{\theta^2+(1-\theta)^2\}
 \ge(c+s)^2/2.
$$

 At the zero, $m=c$, so $c\ge(1+\sqrt2)s$.

At $\gamma_0$, equality in (5.7) holds exactly when $u=v$ or $uv=0$, as is seen from its residuals. If both densities are positive and unequal on a set of positive measure, integration is strict already at $\gamma_0$. Hence $m_{\gamma_0}\lt \gamma_0-1$ and $\gamma_{\mathrm c}\lt \gamma_0$. In the complementary case the densities agree on their positive overlap. Their common mass is then $1-s$, and each exclusive region has mass $s$. Direct integration yields 

$$
\alpha=\beta=c^2(1-s)+\gamma^2s,\qquad
 \chi=c^2(1-s),\qquad \theta_*=1/2,
$$

 and therefore 

$$
m_\gamma^2=c^2(1-s)+\frac{\gamma^2s}{2},\qquad
 m_\gamma^2-c^2=-\frac{s}{2}(\gamma^2-4\gamma+2).
$$

 Its unique zero for $\gamma\gt 1$ is $\gamma_0$, completing the proof. $\square$

**Corollary 5.2 (Interpretation on an atomless model space).**

Assume that $P_0+P_1$ is atomless. Then the fixed pair is uniformly robustly testable exactly for $\gamma\in(\gamma_{\mathrm c},\infty)$. For every $1\lt \gamma\le\gamma_{\mathrm c}$, its minimax maximum error is $1/2$ at every finite sample size, including for strict promises.

**Proof.**

The positive assertion follows from Theorems 3.3 and 5.1. For the reverse assertion, use the atomless converse in Theorem 4.5 when $m_\gamma\ge\gamma-1$. $\square$

The atomless converse is necessary for this interpretation: the certificate remains sufficient in atomic or mixed spaces, but its failure is not asserted to characterize testability there. The three-integral description is a finite-dimensional criterion once the model integrals are available; it does not assume that arbitrary density integrals admit efficient numerical computation.

**Proposition 5.3 (Upper bound near the pair's own critical point).**

For a fixed distinct pair, let $c_*=\gamma_{\mathrm c}-1$, let $\theta_{\mathrm c}$ be its critical minimizer, and define 

$$
r_0=\sqrt{1-2\theta_{\mathrm c}(1-\theta_{\mathrm c})s},\qquad
 \beta_0=1-r_0\gt 0,\qquad C_*=c_*+s/4.
\tag{5.11}
$$

 For $\gamma=\gamma_{\mathrm c}+h$ with $0\lt h\le s/4$, the certificate test recalibrated at this $\gamma$ has gap 

$$
G_\gamma=\frac{(\gamma-1)^2}{m_\gamma^2}-1
       \ge\frac{\beta_0h}{C_*}.
\tag{5.12}
$$

 Consequently, 

$$
n\ge\left\lceil
       \frac{2C_*^2}{\beta_0^2h^2}\log\frac1\delta
      \right\rceil
\tag{5.13}
$$

 suffices for maximum error at most $\delta$. The constants depend on the fixed pair. For an atomless $P_0+P_1$, $\gamma_{\mathrm c}$ is its exact testing critical point by Corollary 5.2.

**Proof.**

Equation (5.10) gives $m_\gamma\le c_*+hr_0$. Thus $c_\gamma-m_\gamma\ge\beta_0h$ and $m_\gamma\le C_*$. Since $c_\gamma/m_\gamma\gt 1$, 

$$
G_\gamma
 =\left(\frac{c_\gamma}{m_\gamma}\right)^2-1
 \ge\frac{c_\gamma-m_\gamma}{m_\gamma}
 \ge\frac{\beta_0h}{C_*}.
$$

 Substitute into (3.11). The critical minimizer is used to bound the new minimum; the actual score in this proposition uses the minimizer at the new value of $\gamma$. $\square$

### 5.1 An explicit nonatomic family with two density levels

**Proposition 5.4 (Two interval models).**

Let $A,B$ be disjoint unit intervals with Lebesgue measure, and let $\omega\in(1/2,1]$. For 

$$
p_0=\omega\mathbf1_A+(1-\omega)\mathbf1_B,\qquad
 p_1=(1-\omega)\mathbf1_A+\omega\mathbf1_B,
$$

 write $U=\sqrt\omega$ and $V=\sqrt{1-\omega}$. Their critical point is 

$$
\gamma_{\mathrm c}=\frac{\sqrt2-V}{\sqrt2-U}.
\tag{5.14}
$$

 It is strictly increasing in $\omega$, tends to one as $\omega\downarrow1/2$, and equals $2+\sqrt2$ at $\omega=1$. For $V\gt 0$, 

$$
m_\gamma=
 \begin{cases}
  (\gamma U-V)/\sqrt2,&1\lt \gamma\lt U/V,\\
  (\gamma-1)(U+V)/\sqrt2,&\gamma\ge U/V.
 \end{cases}
\tag{5.15}
$$

 For $V=0$, the first formula applies for every finite $\gamma\gt 1$. Under the atomless converse, the pair is testable exactly when $\gamma\gt \gamma_{\mathrm c}$.

**Proof.**

Put $x=\gamma U-V\gt 0$ and $y=(\gamma V-U)_+$. The values of $a,b$ on the two intervals are $(x,y)$ and $(y,x)$. Thus $\alpha=\beta=x^2+y^2$, $\chi=2xy$, $\theta_*=1/2$, and $m_\gamma=(x+y)/\sqrt2$. This gives (5.15), with agreement of the two expressions at $U/V$.

For $V\gt 0$, $U+V\lt \sqrt2$ because $\omega\gt 1/2$. Solving the first branch equation $m_\gamma=\gamma-1$ gives (5.14). It lies below $U/V$: cross-multiplication reduces this assertion to $U+V\lt \sqrt2$. The second branch is strictly below $\gamma-1$, so there is no additional zero. If $V=0$, solving the first branch gives $\sqrt2/(\sqrt2-1)=2+\sqrt2$. As $\omega$ increases, the numerator in (5.14) increases and its positive denominator decreases, proving strict monotonicity. The limit at $\omega=1/2$ follows directly. Finally $P_0+P_1$ is atomless, so Corollary 5.2 gives the testing interpretation. $\square$

If these same two probability vectors are instead defined on two actual atoms, the countable-pair theorem makes every $\gamma\gt 1$ feasible. The interval experiment permits unknown target variation inside each block, whereas the two-atom experiment does not. The two density levels of the known models therefore do not determine the answer without the underlying sample space and the target class.

## 6 A fixed model pair gives the matching obstruction

This section uses squared Hellinger distance with the normalization $H^2(P,Q)=1-\int\sqrt{pq}$. Put 

$$
\gamma_0=2+\sqrt2,
  \qquad
  \Delta_\gamma
    =2\left(1-\frac1\gamma\right)^2-1
    =\frac{\gamma^2-4\gamma+2}{\gamma^2}.
$$

 We prove lower bounds on a single explicit pair of model distributions for each prescribed model separation. The target distributions used below are ordinary piecewise constant Lebesgue densities. In particular, the argument does not require singular target measures.

### 6.1 A testing inequality with a self-contained proof

For probability distributions $P,Q$, write 

$$
\operatorname{TV}(P,Q)=\frac12\int|p-q|,
  \qquad
  \rho(P,Q)=\int\sqrt{pq},
  \qquad
  D(P\Vert Q)=\int p\log\frac pq.
$$

 The convention is $D(P\Vert Q)=+\infty$ when $P\not\ll Q$. A randomized test is represented by a measurable function $\varphi\colon\mathcal X^n\to[0,1]$, its probability of reporting hypothesis 1.

**Lemma 6.1 (Affinity, overlap, and testing).**

For any probability distributions $P,Q$, every test satisfies 

$$
\frac12\bigl(\mathbb E_P\varphi+
                    \mathbb E_Q(1-\varphi)\bigr)
  \ge \frac{1-\operatorname{TV}(P,Q)}2
  \ge \frac14 e^{-D(P\Vert Q)}.
$$

 Consequently, for product observations, 

$$
\frac12\bigl(\mathbb E_{P^{\otimes n}}\varphi+
                    \mathbb E_{Q^{\otimes n}}(1-\varphi)\bigr)
  \ge \frac14 e^{-nD(P\Vert Q)}.
$$

**Proof.**

At each point, $p\varphi+q(1-\varphi)\ge\min(p,q)$. Hence the first bound follows by integration, since $\int\min(p,q)=1-\operatorname{TV}(P,Q)$. When $D(P\Vert Q)\lt \infty$, Jensen's inequality gives 

$$
\log\rho(P,Q)
  =\log\mathbb E_P\sqrt{q/p}
  \ge\mathbb E_P\log\sqrt{q/p}
  =-\frac12D(P\Vert Q).
$$

 This argument may equivalently be obtained by truncation if a logarithm is unbounded. If $D(P\Vert Q)=+\infty$, the desired last bound is trivial. Set $O=\int\min(p,q)$. Since $\int\max(p,q)=2-O$, Cauchy--Schwarz yields 

$$
\rho(P,Q)^2
   =\left(\int\sqrt{\min(p,q)\max(p,q)}\right)^2
   \le O(2-O)\le2O.
$$

 Thus $O\ge\tfrac12e^{-D(P\Vert Q)}$, which proves the second bound. Finally, relative entropy is additive for independent products, as follows directly by expanding the logarithm of the product density and integrating each summand. This proves the product assertion. $\square$

### 6.2 The models and the admissible target family

Fix any $s\in(0,1]$. Let 

$$
C=[0,1),\qquad A=[1,2),\qquad B=[2,3),
$$

 and fix the two densities 

$$
p_0=(1-s)\mathbf 1_C+s\mathbf 1_A,
  \qquad
  p_1=(1-s)\mathbf 1_C+s\mathbf 1_B.
\tag{6.1}
$$

 Their Hellinger affinity is $1-s$, so $H^2(P_0,P_1)=s$. These models will remain fixed throughout all limits below; in particular, they depend on neither the sample size nor the fine-cell construction.

Let $0\lt t\lt 1$, let $L\ge1$ be an integer, and let $S\subset B$ be a measurable set of Lebesgue measure $1/L$. Define 

$$
q_{0,S}=(1-s)\mathbf 1_C
         +s t\mathbf 1_A
         +s(1-t)L\mathbf 1_S.
\tag{6.2}
$$

 It is a probability density. By direct integration, 

$$
\begin{aligned}

  H^2(Q_{0,S},P_0)&=s(1-\sqrt t),\\
  H^2(Q_{0,S},P_1)&=s\left(1-\sqrt{\frac{1-t}{L}}\right).
\end{aligned}
\tag{6.3}
$$

 Thus it satisfies the strict null promise $\gamma H^2(Q_{0,S},P_0)\lt H^2(Q_{0,S},P_1)$ whenever 

$$
\gamma\sqrt t-\sqrt{\frac{1-t}{L}}\gt \gamma-1.
\tag{6.4}
$$

 The mirror construction, with the dense component on $B$ and the fine-cell component on $A$, defines $q_{1,S}$ satisfying the strict alternative under the same condition. This strictness ensures that no conclusion depends on how a test handles the boundary of a promise set.

For any 

$$
t\gt t_\gamma:=\left(1-\frac1\gamma\right)^2,
$$

 there exists a finite integer $L$ satisfying (6.4). Indeed, the positive number $\gamma\sqrt t-(\gamma-1)$ is fixed, while $\sqrt{(1-t)/L}$ tends to zero as $L\to\infty$.

### 6.3 Why a random fine-cell component is hard to distinguish

Choose an integer $K\ge1$, put $N=KL$, and partition $B$ into $N$ half-open intervals of equal length $1/N$. Let $S$ be the union of a uniformly chosen $K$-element subset of these cells. The resulting finite prior is supported entirely on densities (6.2); every member has the same Hellinger distances in (6.3). Write $M_{0,n}$ for the mixture of $Q_{0,S}^{\otimes n}$ under this prior. Define $M_{1,n}$ by the mirror prior on the fine cells of $A$.

For comparison, introduce the two ordinary densities 

$$
r_0=(1-s)\mathbf 1_C+st\mathbf 1_A+s(1-t)\mathbf 1_B,
  \qquad
  r_1=(1-s)\mathbf 1_C+s(1-t)\mathbf 1_A+st\mathbf 1_B.
\tag{6.5}
$$

 The laws $R_0,R_1$ are comparison experiments; we do not assert that they satisfy the original robustness promises.

**Lemma 6.2 (Collision comparison).**

For $j=0,1$, 

$$
\operatorname{TV}(M_{j,n},R_j^{\otimes n})
  \le \binom n2\left(\frac1K+\frac1N\right).
$$

**Proof.**

We give the proof for $j=0$. Under both experiments, the sequence of interval labels $C,A,B$ is independent with probabilities $(1-s,st,s(1-t))$. Indeed, these probabilities are independent of the random choice of $S$. Conditional on those labels, observations in $C$ and $A$ have the same independent uniform laws under both experiments. Only observations with label $B$ need to be compared.

Suppose there are $k$ such observations. Under $M_{0,n}$, their cell indices are obtained by choosing a uniform $K$-subset of $[N]$, then sampling $k$ indices independently and uniformly from that subset. Under $R_0^{\otimes n}$, the indices are independent uniform elements of $[N]$. Conditional on all indices being distinct, both distributions are uniform on ordered distinct $k$-tuples: for the mixture, every such tuple is contained in the same number of $K$-subsets. The within-cell positions are also independent and uniform under both laws.

Under the mixture, a specified pair of cell indices agrees with probability $1/K$; under the comparison experiment the probability is $1/N$. The union bound therefore bounds their collision probabilities by $\binom k2/K$ and $\binom k2/N$, respectively. Whenever the distinct-tuple event has positive probability, compare both laws to their common law conditioned on that event. The triangle inequality for total variation bounds the distance by the sum of the two collision probabilities. If the event has zero probability, then $k\gt K$ or $k\gt N$, and the claimed upper bound is at least one, so the assertion remains true. The cases $k=0,1$ have distance zero. Finally average over the common label sequence and use $\binom k2\le\binom n2$. The mirror case is identical. $\square$

For any test $\varphi$, let its worst error over the two promised target classes be $\mathcal R(\varphi)$. Since an average over admissible targets cannot exceed the corresponding supremum, 

$$
\mathcal R(\varphi)
  \ge\frac12\left[
      \mathbb E_{M_{0,n}}\varphi+
      \mathbb E_{M_{1,n}}(1-\varphi)\right].
$$

 The collision comparison and $0\le\varphi\le1$ imply 

$$
\mathcal R(\varphi)
  \ge\frac12\left[
      \mathbb E_{R_0^{\otimes n}}\varphi+
      \mathbb E_{R_1^{\otimes n}}(1-\varphi)\right]
     -\binom n2\left(\frac1K+\frac1{KL}\right).
\tag{6.6}
$$

 For fixed $n,t,L$, we may send $K\to\infty$. This only changes the finite prior over target distributions. It does not change the fixed models (6.1), the test, or the promise satisfied by every target in the prior.

### 6.4 The endpoint and the exact nonasymptotic lower bound

Let $\mathcal R_n(\gamma;s)$ denote the minimax maximum of the two errors for the fixed pair (6.1), with arbitrary randomized tests and arbitrary target distributions satisfying the respective promises. The lower bounds below already hold if the suprema are restricted to the strict promises and piecewise constant densities used above.

**Theorem 6.3 (Fixed-pair impossibility and quantitative lower bound).**

For every $s\in(0,1]$ and every finite sample size $n$:

1.  If $1\lt \gamma\le\gamma_0$, then 

$$
\mathcal R_n(\gamma;s)=\frac12.
$$

2.  If $\gamma\gt \gamma_0$, then 

$$
\mathcal R_n(\gamma;s)
          \ge\frac14\exp\left\{
            -ns\Delta_\gamma
                 \log\frac{1+\Delta_\gamma}{1-\Delta_\gamma}
          \right\}.
$$

**Proof.**

First suppose $1\lt \gamma\lt \gamma_0$. Choose $t=1/2$. The identity $\gamma_0(1-1/\sqrt2)=1$ shows that $\gamma\sqrt t\gt \gamma-1$, so a sufficiently large finite $L$ gives the strict promise. In this case $R_0=R_1$. The average of the two errors in the comparison experiment is exactly $1/2$, for every test. Send $K\to\infty$ in (6.6) to obtain $\mathcal R(\varphi)\ge1/2$.

At $\gamma=\gamma_0$, choose any $t\gt 1/2=t_{\gamma_0}$ and then a sufficiently large finite $L$. After sending $K\to\infty$, send $t\downarrow1/2$. For clarity, the comparison experiments satisfy 

$$
\operatorname{TV}(R_0,R_1)=s|2t-1|,
  \qquad
  \operatorname{TV}(R_0^{\otimes n},R_1^{\otimes n})
     \le ns|2t-1|\longrightarrow0.
$$

 The product bound follows by replacing one factor at a time, or by coupling coordinates independently. Their optimal average error thus tends to $1/2$, proving the same lower bound at the endpoint. The test that ignores the observations and reports a fair independent coin has maximum error $1/2$. This proves the equality in part 1.

Now let $\gamma\gt \gamma_0$. Choose $t\in(t_\gamma,1)$ and then an integer $L$ for which (6.4) holds. Writing $\Delta_t=2t-1$, direct calculation from (6.5) gives 

$$
D(R_0\Vert R_1)
   =s(2t-1)\log\frac{t}{1-t}
   =s\Delta_t\log\frac{1+\Delta_t}{1-\Delta_t}.
$$

 The common component contributes zero to this relative entropy. By Lemma 6.1 and (6.6), followed by $K\to\infty$, every test has worst error at least 

$$
\frac14\exp\left\{
     -ns\Delta_t\log\frac{1+\Delta_t}{1-\Delta_t}
  \right\}.
$$

 This holds for every $t\gt t_\gamma$. Letting $t\downarrow t_\gamma$ and using continuity yields the stated bound, since $2t_\gamma-1=\Delta_\gamma$. Taking the infimum over tests completes the proof. $\square$

### 6.5 A matching rate in the critical neighborhood

**Corollary 6.4 (Critical-neighborhood sample lower bound).**

Suppose $\gamma_0\lt \gamma\le\gamma_0+1$, $0\lt \delta\le1/8$, and a test has maximum error at most $\delta$ for every promised target for the fixed models (6.1). Then 

$$
n\ge\frac{\log(1/\delta)}{9s\Delta_\gamma^2}.
$$

**Proof.**

The function $\Delta_\gamma=1-4/\gamma+2/\gamma^2$ has derivative $4(\gamma-1)/\gamma^3\gt 0$. At $\gamma=\gamma_0+1=3+\sqrt2$, 

$$
\Delta_\gamma=\frac{1+2\sqrt2}{11+6\sqrt2}\lt \frac14.
$$

 Thus $0\lt \Delta_\gamma\lt 1/4$ in the stated range. For $0\lt x\le1/4$, 

$$
\log\frac{1+x}{1-x}
    =\int_0^x\frac{2}{1-y^2}\,dy
    \le\frac{32}{15}x\le3x.
$$

 Theorem 6.3 consequently gives $\delta\ge\tfrac14 e^{-3ns\Delta_\gamma^2}$, and hence 

$$
n\ge\frac{\log(1/(4\delta))}{3s\Delta_\gamma^2}.
$$

 Because $\delta\le1/8$, $\log(1/(4\delta))\ge\tfrac13\log(1/\delta)$. Substitution gives the assertion. $\square$

**Scope of the lower bound.**

The model pair is fixed before any target prior or sample size is chosen. The random subsets serve only to prove a lower bound against tests that must work uniformly over targets; no sampling algorithm is instructed to randomize its true distribution. The result is a worst-case lower bound over model pairs at each prescribed separation $s$, not a lower bound for every individual pair. The matching rate asserted here is restricted to $\gamma\in(\gamma_0,\gamma_0+1]$. Although the preceding exponential lower bound holds for all $\gamma\gt \gamma_0$, it does not by itself establish the same matching simplified rate uniformly over all large slack factors and all separations.

## 7 Two fixed-pair distinctions

### 7.1 A sufficient condition for testability at the endpoint

The universal endpoint obstruction does not apply to every fixed reference pair. The next theorem gives a sufficient condition in the same dominated setting as Section 2.

**Theorem 7.1 (Endpoint testability with unequal positive overlap).**

Assume 

$$
\mu\{x:p_0(x)\gt 0,\ p_1(x)\gt 0,\ p_0(x)\ne p_1(x)\}\gt 0.
\tag{7.1}
$$

 At $\gamma=\gamma_0$, define $A,B,d,t_{\gamma_0},\tau$ as in (2.3)--(2.12). Then $G=d/A+d/B-1\gt 0$, and the test (2.18) has maximum error at most 

$$
\exp(-nG^2/2)
\tag{7.2}
$$

 uniformly over $\mathcal H_0(\gamma_0)\cup\mathcal H_1(\gamma_0)$. In particular, this fixed reference pair is robustly testable at the critical slack.

**Proof.**

At $\gamma=\gamma_0$, one has $k=0$ and $\gamma_0^2=2d$. The pointwise inequality 

$$
f^2\le2d(u^2+v^2)
$$

 has equality if and only if $u=v$ or $uv=0$. Indeed, in the central region its residual is $d(u-v)^2$, and in the region $u\ge\gamma_0v$ its residual is 

$$
(2d-1)v^2+2\gamma_0uv,
$$

 which vanishes exactly when $v=0$. The other outer region is symmetric. Assumption (7.1) therefore makes the integrated inequality strict: $A+B\lt 4d$. It follows that $G\ge4d/(A+B)-1\gt 0$. Lemma 2.1 separates the two expectation intervals by $G$, and their midpoint has margin $G/2$. Apply (2.17) with $r=G/2$. $\square$

Theorem 7.1 is a sufficient fixed-pair criterion. It is not asserted to classify all mixtures of atomic and nonatomic reference measures. The pointwise equality class consists of pairs whose densities are equal wherever both are positive, with any remaining mass on disjoint regions.

### 7.2 Every fixed countable pair is testable above one

Here the sample space is a countable set $\mathcal X$ equipped with all its subsets. All distributions are probability mass functions, and there is no restriction on the unknown target beyond the robustness promise. The sample bound below is allowed to depend on the fixed reference pair. This is the same fixed-pair quantifier used in the definition of robust testability.

**Theorem 7.2 (Countable reference pairs).**

Let $P_0\ne P_1$ be probability distributions on a countable sample space. For every $\gamma\gt 1$ and $\delta\in(0,1/2)$, there is a finite-sample test whose maximum error over $\mathcal H_0(\gamma)$ and $\mathcal H_1(\gamma)$ is at most $\delta$.

More explicitly, write 

$$
s=H^2(P_0,P_1)\gt 0,\qquad
 \kappa_\gamma=\frac{\sqrt\gamma-1}{\sqrt\gamma+1},\qquad
 w_x=\sqrt{p_0(x)}-\sqrt{p_1(x)}.
$$

 Choose any finite nonempty $F\subset\mathcal X$ satisfying 

$$
\left(\sum_{x\notin F}w_x^2\right)^{1/2}
       \le\frac{\kappa_\gamma s}{4},
\tag{7.3}
$$

 and put $M=|F|$. A block size 

$$
n_0=
 \left\lceil\frac{32M}{\kappa_\gamma^2s}\right\rceil
$$

 and an odd number $B$ of independent blocks with $B\ge8\log(1/\delta)$ suffice. Thus $Bn_0$ observations give the stated error guarantee.

**Proof.**

First, the robustness promise implies a fixed separation of the affinity difference. Under $\mathcal H_0(\gamma)$, let $a_0=H(Q,P_0)$ and $a_1=H(Q,P_1)$. The promise gives $a_1\ge\sqrt\gamma\,a_0$, while the triangle inequality gives $\sqrt s\le a_0+a_1$. Consequently, 

$$
a_1\ge\frac{\sqrt\gamma}{1+\sqrt\gamma}\sqrt s,\qquad
 a_1^2-a_0^2
 \ge(1-\gamma^{-1})a_1^2
 \ge\kappa_\gamma s.
$$

 By symmetry, the reverse difference is at least $\kappa_\gamma s$ under $\mathcal H_1(\gamma)$. The functional 

$$
J(Q)=\sum_{x\in\mathcal X}w_x\sqrt{q(x)}
     =H^2(Q,P_1)-H^2(Q,P_0)
$$

 therefore satisfies $J(Q)\ge\kappa_\gamma s$ under the first hypothesis and $J(Q)\le-\kappa_\gamma s$ under the second.

Since $\sum_xw_x^2=2s\lt \infty$, a finite nonempty set satisfying (7.3) exists. For $J_F(Q)=\sum_{x\in F}w_x\sqrt{q(x)}$, Cauchy--Schwarz gives the uniform truncation bound 

$$
|J(Q)-J_F(Q)|
 \le\left(\sum_{x\notin F}w_x^2\right)^{1/2}
      \left(\sum_{x\notin F}q(x)\right)^{1/2}
 \le\frac{\kappa_\gamma s}{4}.
\tag{7.4}
$$

For a block of $n_0$ observations, let $\widehat q(x)=N_x/n_0$, where $N_x$ is the number of occurrences of $x$ in the entire block; in particular, observations outside $F$ remain included in the denominator. Define the measurable statistic $\widehat J_F=\sum_{x\in F}w_x\sqrt{\widehat q(x)}$. If $q(x)\gt 0$, then 

$$
\mathbb E_Q\bigl(\sqrt{\widehat q(x)}-\sqrt{q(x)}\bigr)^2
 \le
 \frac{\mathbb E_Q(\widehat q(x)-q(x))^2}{q(x)}
 =\frac{1-q(x)}{n_0}\le\frac1{n_0}.
$$

 If $q(x)=0$, the left side is zero. Another application of Cauchy--Schwarz gives 

$$
\mathbb E_Q|\widehat J_F-J_F(Q)|^2
 \le\left(\sum_{x\in F}w_x^2\right)
       \mathbb E_Q\sum_{x\in F}
       \bigl(\sqrt{\widehat q(x)}-\sqrt{q(x)}\bigr)^2
 \le\frac{2sM}{n_0}.
$$

 The choice of $n_0$ and Markov's inequality imply 

$$
Q^{\otimes n_0}
 \left\{|\widehat J_F-J_F(Q)|
           \ge\frac{\kappa_\gamma s}{2}\right\}
 \le\frac14.
$$

 On the complementary event, (7.4) shows that $\widehat J_F$ has the correct strict sign. Declare $0$ for a nonnegative sign and $1$ for a negative sign. This block test has error at most $1/4$ uniformly over both hypotheses.

Apply the block test independently on $B$ disjoint blocks and take the majority decision. Under either hypothesis, the block-error indicators are iid Bernoulli variables with mean at most $1/4$. A wrong majority requires their average to exceed its mean by at least $1/4$. Equation (2.17) bounds this probability by $\exp(-B/8)\le\delta$. $\square$

The finite set $F$ in Theorem 7.2 may become large as the pair changes; no bound uniform over all countable reference pairs is claimed for $\gamma$ close to one. The conclusion also extends to reference distributions supported on a common countable set of measurable singletons inside a larger space: record each reference atom and one additional category for its complement. Its coefficient in $J$ is zero, and the same proof allows arbitrary target mass in that category.

## 8 Scope, reproducibility, and remaining questions

All upper bounds concern iid observations in a fixed dominated experiment. The model densities and the integrals defining the threshold are known. No polynomial-time or numerical integration guarantee is asserted for arbitrary measurable models. Samples outside the joint model support are explicitly permitted within the fixed dominating measure. We do not enlarge the target class to arbitrary measures singular to that fixed measure.

The exact finite-experiment equivalence and the necessary direction of the pairwise criterion require the model sum $P_0+P_1$ to be atomless. The ambient measure may have atoms on the common model zero set. The positive certificate and its upper bounds apply on arbitrary dominated spaces. The countable theorem demonstrates that a failed certificate does not imply impossibility on every atomic space. A complete classification for arbitrary mixed atomic and nonatomic model spaces is not supplied.

There are two different matching rate statements. The universal worst-pair rate is uniform for $\gamma\in(2+\sqrt2,3+\sqrt2]$, $s\in(0,1]$, and $\delta\in(0,1/8]$. Its lower bound is witnessed by a fixed model pair at each separation, and is not a universal lower bound for all pairs near $2+\sqrt2$. The individual-pair rate holds at that pair's own critical slack, for $0\lt \gamma-\gamma_{\mathrm c}\le s/4$ and $\delta\in(0,1/8]$; its constants depend on that fixed pair. The explicit nonasymptotic bounds remain available as stated, but no matching rate over all large slack factors is claimed. The fixed-countable-pair theorem allows an arbitrarily large finite truncation set depending on the pair.

The proofs are self-contained, including the concentration, atomless subdivision, and affinity inequalities used for constants. Supplemental exact-arithmetic calculations check piecewise polynomial identities, finite examples of the mean and variance bounds, and finite-cell mixture probabilities. Such finite checks are diagnostics and do not replace the quantified proofs. Remaining mathematical questions include mixed-space classification, sharp leading sample constants, and the minimax rate over all large slack factors.

## References

1.  E. Modak, S. Balakrishnan, and A. T. Suresh. *On Robust Hypothesis Testing with respect to the Hellinger Distance*. arXiv:2510.16750v3, 20 April 2026. [https://arxiv.org/abs/2510.16750v3](https://arxiv.org/abs/2510.16750v3).

2.  A. T. Suresh. Robust hypothesis testing and distribution estimation in Hellinger distance. *Proceedings of AISTATS*, PMLR 130:2962--2970, 2021. [https://proceedings.mlr.press/v130/theertha-suresh21a.html](https://proceedings.mlr.press/v130/theertha-suresh21a.html).

3.  Y. Baraud. Estimator selection with respect to Hellinger-type risks. *Probability Theory and Related Fields*, 151:353--401, 2011. [https://doi.org/10.1007/s00440-010-0302-y](https://doi.org/10.1007/s00440-010-0302-y).

4.  Y. Baraud and L. Birgé. Rho-estimators revisited: general theory and applications. *Annals of Statistics*, 46(6B):3767--3804, 2018. [https://doi.org/10.1214/17-AOS1675](https://doi.org/10.1214/17-AOS1675).

5.  Y. Baraud. Tests and estimation strategies associated to some loss functions. *Probability Theory and Related Fields*, 180:799--846, 2021. [https://doi.org/10.1007/s00440-021-01065-1](https://doi.org/10.1007/s00440-021-01065-1). Author manuscript: arXiv:2003.12544v4.

6.  Y. Baraud and G. Romon. *Statistical Inference via T-Posterior Randomised Estimators*. arXiv:2605.03674v2, 21 August 2026. [https://arxiv.org/abs/2605.03674v2](https://arxiv.org/abs/2605.03674v2).

7.  G. Gül and A. M. Zoubir. Robust hypothesis testing with squared Hellinger distance. *Proceedings of the 22nd EUSIPCO*, pp. 1083--1087, 2014. [https://www.eurasip.org/Proceedings/Eusipco/Eusipco2014/HTML/papers/1569926589.pdf](https://www.eurasip.org/Proceedings/Eusipco/Eusipco2014/HTML/papers/1569926589.pdf).

8.  M. Larsson, A. Ramdas, and J. Ruf. *A complete characterization of testable hypotheses*. arXiv:2601.05217v3, 23 July 2026. [https://arxiv.org/abs/2601.05217v3](https://arxiv.org/abs/2601.05217v3).

9.  M. S. Ermakov. *On distinguishability of hypotheses*. arXiv:1308.4295v3, 23 October 2013. [https://arxiv.org/abs/1308.4295v3](https://arxiv.org/abs/1308.4295v3).

10. A. Goldenshluger, A. Juditsky, and A. Nemirovski. Hypothesis testing by convex optimization. *Electronic Journal of Statistics*, 9:1645--1712, 2015. [https://doi.org/10.1214/15-EJS1054](https://doi.org/10.1214/15-EJS1054).

11. M. Larsson, A. Ramdas, and J. Ruf. The numeraire e-variable and reverse information projection. *Annals of Statistics*, 53(3):1015--1043, 2025. [https://doi.org/10.1214/24-AOS2487](https://doi.org/10.1214/24-AOS2487).
