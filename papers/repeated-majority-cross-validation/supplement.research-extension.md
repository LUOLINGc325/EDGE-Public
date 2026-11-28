# Adaptive cross-validation through finite loss geometry

## Distribution-free finite-class guarantees and sharp majority frontiers

Collaborative multi-model research system  
27 November 2026

**Research manuscript.** The mathematical arguments are written proofs. Finite exact computations and numerical diagnostics are distinguished from those proofs. External peer review and complete Lean verification have not been obtained.

## Abstract

We study the conditional population risk of the empirical risk minimizer trained on the observed sample, when cross-validation folds may be selected from the observed losses. Our main result applies to every fixed finite family of binary-valued loss functions on an arbitrary observation space. It constructs one actual, nearly equal-size partition whose observation-weighted cross-validation score differs from the full-sample empirical risk by at most a class-dependent constant divided by the sample size. The construction uses bounded zero-sum blocks of relative-loss vectors and separates witnesses for coordinates that could change the training choice. It yields a distribution-uniform mean squared error of order \(n^{-1}\) even with linearly many folds in the stated range. For three loss functions the constants are small: every \(2\le k\le\lfloor n/3\rfloor\) admits folds with size range at most six and score excess at most \(2/n\), under arbitrary empirical-minimizer tie choices.

We then determine the exact limits of this flexibility for majority classification. For every prescribed fold-size profile we characterize the minimum score penalty, prove one selected partition simultaneously optimal under every symmetric prior, and obtain a uniform minimax law and a fold-count transition. For balanced folds we establish the global unknown-mean minimax risk over all adaptive convex score mixtures and identify the complete constrained Gaussian local experiment. This gives a strict separation between returning one partition score and averaging two computed scores over a nontrivial interval of unknown means. The normal-mean shrinkage boundary used in this interpretation is classical and is explicitly attributed.

A separate two-classifier extension keeps random agreement observations and the random common-loss component. It gives an exact finite-sample risk identity and a profile-uniform expansion with an absolute \(O(n^{-3/2})\) remainder; a sharp obstruction for every adaptive convex mixture persists when the odd-fold excess dominates. The original label-independent repeated-CV theorem, its moving-margin law, and its complete proofs are retained in a separate part. The estimator classes, fold-size constraints, and parameter restrictions are stated separately throughout.

## 1. Questions, estimands, and contribution boundary

The question is how much of a cross-validation error floor is caused by the sample and how much is imposed by the permitted fold construction. The answer depends on what a procedure is allowed to inspect. A partition chosen independently of labels, a partition chosen from observed losses, and an average of two such partition scores are different statistical procedures. We compare their capabilities without identifying their assumptions.

In every statistical result the target is the population risk of the actual model selected using the full observed sample. The general construction uses fixed candidate loss functions; it does not allow the candidates themselves to be fitted on the same sample before they are treated as fixed. All unequal-fold scores give every observation weight \(1/n\). A random selection of one score incurs squared loss after that selection; a convex mixture averages scores before squared loss. This distinction is essential.

### 1.1 A result beyond the majority experiment

For a fixed family \(\ell_1,\ldots,\ell_M\) of binary-valued losses, write \(P_n\ell_*\) for the empirical loss of an actual full-sample empirical minimizer. Part I constructs a partition satisfying

\[
0\le C_\pi-P_n\ell_*\le K_M/n
\]

on every sample and under arbitrary training-set tie choices. The constants are explicit, and the theorem permits a linear number of folds. The finite-class deviation inequality then gives

\[
\sup_P\mathbb E_P(C_\pi-P\ell_*)^2
\le\left\{\sqrt{\frac{\log(2M)+1}{2n}}+\frac{K_M}{n}\right\}^2.
\]

For \(M=3\), one can take \(K_M=2\), every \(2\le k\le\lfloor n/3\rfloor\), and a fold-size range of at most six. The construction is not a relabeling of a one-dimensional Bernoulli experiment: it controls several simultaneous loss-margin coordinates and arbitrary distributions of their joint observations. The zero-sum and concentration tools are standard; the candidate new claim is the actual CV construction and its deterministic score guarantee.

The mechanism intentionally brings the CV score close to training error. Its risk guarantee is for a fixed finite family and the specified conditional-risk target. It does not establish unbiased independent validation, valid uncertainty intervals, or a practical method for a large growing hypothesis class. For the general finite-family theorem the constants can be very large. Its folds are nearly equal in size, with a stated additive range, rather than constrained to exactly equal sizes.

### 1.2 Sharp frontiers within the binary majority model

Let \(n=km\), let the labels be independent signs with unknown mean \(\mu\), and use the canonical majority tie \(-1\). The new global balanced-fold minimax result allows every label-dependent convex mixture, not just a prescribed stratification rule:

\[
\inf_C\sup_{-1<\mu<1}\mathbb E_\mu(C-L_\mu)^2
\sim\begin{cases}
1/(4n),&m\text{ even},\\
1/(4n)+1/(2\sqrt{2\pi}\,m^2\sqrt n),&m\text{ odd}.
\end{cases}
\]

This holds uniformly over every factorization with \(k\ge3\). The attaining minimum-penalty partition and its equal-fold parity formula were established in the earlier stratification calculation and are not counted as new here.

On the unknown local interval \(|\mu|\le H/\sqrt n\), with \(m/\sqrt n\to c>0\), Part III gives a constrained Gaussian minimax characterization and an implementation using at most two actual scores. It proves that strict improvement over the single-score local constant occurs exactly when \(H\tanh(Hc)< c\). The function and root equation arise in the classical bounded-normal-mean work of Moors and Dou--van Eeden; the new assertion is the CV action geometry, its full risk transfer, and its feasible score realization. In particular, \(H=1/2,c=1\) admits a parameter-independent rule whose limiting \(4n\)-scaled worst risk is at most \(1-3\phi(3/2)/8<0.95144\), whereas every single selected balanced partition has scaled risk at least one at \(\mu=0\).

### 1.3 Agreement observations produce a different obstruction

For two fixed classifiers, let \(q\) be their disagreement probability, \(u\) their common-error probability, and assume their population risks agree at \(a=u+q/2\). For a prescribed profile with \(r\) odd-size folds, define \(\rho=r/n\), not \(r/k\). Part IV proves

\[
\mathbb E(C_*-a)^2
=\frac{a(1-a)}n+
\frac{(q+\rho-1)_+^2}{2\sqrt{2\pi qn}}+O_\varepsilon(n^{-3/2}),
\]

uniformly over all profiles, \(q\in[\varepsilon,1-\varepsilon]\), and \(0\le u\le1-q\). The exact formula accounts for the covariance of the common loss with the absolute empirical loss margin. When the second term dominates, the same leading error is unavoidable for every adaptive convex score mixture sharing that profile. This result does not claim a complete minimax curve for unequal population risks.

### 1.4 Closest work and what is inherited

Nachum, Urbanke and Weinberger, *Minimax Limits of k-Fold Cross-Validation via Majority* (COLT 2026), give the sharp fair-majority behavior and a minimax lower-bound framework for fixed equal folds. Our Part V preserves the earlier extension to all label-independent nonnegative partition mixtures, including complete averaging, on a moving-margin band. Parts I--IV change the estimator class explicitly. In particular the general finite-family theorem changes both the dependence of fold choice on losses and the constraint on fold sizes; it does not refute a theorem for independent, exactly equal folds.

Bates, Hastie and Tibshirani (JASA, DOI [10.1080/01621459.2023.2197686](https://doi.org/10.1080/01621459.2023.2197686)) distinguish the realized fitted-model risk from risk averaged over hypothetical training sets and give structural results for ordinary least squares. That distinction determines our estimand. Their OLS theorem does not imply the finite-class fold construction, and our result does not claim their practical scope or their uncertainty-quantification results.

Label stratification, balanced train/test proportions, and deterministic distribution-aware splitting are established ideas. Relevant precedents include Kohavi (1995); Parker, Gunter and Bedo (2007), DOI [10.1186/1471-2105-8-326](https://doi.org/10.1186/1471-2105-8-326); Austin, Pe'er and Korem (2025), DOI [10.1126/sciadv.adx6976](https://doi.org/10.1126/sciadv.adx6976); SPlit, DOI [10.1080/00401706.2021.1921037](https://doi.org/10.1080/00401706.2021.1921037); and Data Twinning, DOI [10.1002/sam.11574](https://doi.org/10.1002/sam.11574). Their inclusion prevents the general concept of adaptive or balanced folds from being counted as a new contribution. The specific comparison is the deterministic \(K_M/n\) score bound for a single genuine CV partition over arbitrary fixed finite binary-loss families.

Moors (JASA 1981, DOI [10.1080/01621459.1981.10477740](https://doi.org/10.1080/01621459.1981.10477740)) and the original [Dou--van Eeden report](https://www.stat.ubc.ca/sites/default/files/technical_repports/223.pdf), Section 2.3 and Theorem 2.1, supply the classical normal shrinkage mechanism. Exact root formulas are checked in the accessible original report; the Moors publisher abstract and bibliographic record, rather than its inaccessible full text, were inspected. Bounded zero-sum decompositions have classical Steinitz and integer-programming antecedents; Part I includes an elementary positive-kernel/circuit argument for its stated constant and claims no new general zero-sum theorem.

### 1.5 Reading map

| Part | Procedure and scope | Main result |
|---|---|---|
| I | One loss-dependent partition; fixed finite binary-loss family; size slack explicit | Distribution-free \(O(n^{-1})\) risk with linearly many folds; three-function excess at most \(2/n\) |
| II | One majority-CV score; arbitrary prescribed or selected positive sizes | Exact profile geometry, symmetric-prior Bayes optimality, fold-count minimax frontier |
| III | Balanced majority folds; arbitrary adaptive convex score mixtures | Global all-scale minimax and constrained local minimax experiment |
| IV | Two fixed classifiers; prescribed profile; equal population risks | Exact zero-vote geometry, uniform risk expansion, dominant-regime obstruction |
| V | Label-independent balanced mixtures; both fold count and size grow | Preserved averaging floor, moving-margin transition, and weak-limit/moment distinction |
| VI | Earlier adaptive benchmark calculations | Preserved stratification and known-balanced-law interpolation results |

Equations and numbered sections are local to each part. Explicit theorem prefixes distinguish the new finite-family, profile, and zero-vote results. The prior written results in Parts V--VI are retained for complete scope and are excluded from the new contribution assessment.

---

## Part I. A genuine partition for every fixed finite loss family

### 1. Main deterministic theorem

Let \(\ell_1,\ldots,\ell_M\) be fixed functions taking values in \(\{0,1\}\), where \(M\ge2\), and let \(x_1,\ldots,x_n\) be any observed sample. Let \(*\) be any empirical-risk minimizer on the full sample. Write

\[
d=M-1,\qquad
T_d=2(2^d-1),\qquad
B_d=T_d(d+1)d!,\qquad H_d=\lfloor B_d/2\rfloor.
\tag{1}
\]

For a partition \(\pi=(F_1,\ldots,F_k)\) into nonempty folds, let \(j(q)\) be any empirical-risk minimizer trained on the complement of \(F_q\). The tie decisions in different fits may be arbitrary. The observation-weighted CV score and full-sample empirical risk are

\[
C_\pi=\frac1n\sum_{q=1}^k\sum_{i\in F_q}\ell_{j(q)}(x_i),
\qquad
C_{\rm emp}=\frac1n\sum_{i=1}^n\ell_*(x_i).
\tag{2}
\]

For each competitor \(j\ne *\), define its full-sample loss margin

\[
S_j=\sum_{i=1}^n\bigl(\ell_j(x_i)-\ell_*(x_i)\bigr)\ge0.
\tag{3}
\]

**Theorem F1.** If

\[
2d\le k\le\lfloor n/B_d\rfloor,
\tag{4}
\]

there is a data-dependent actual partition into \(k\) folds satisfying

\[
\max_q|F_q|-\min_q|F_q|\le B_d
\tag{5}
\]

and, simultaneously for every choice of training-set ERM tie decisions,

\[
\boxed{
0\le C_\pi-C_{\rm emp}
\le\frac1n\sum_{j\ne *}S_j\mathbf1\{0< S_j\le H_d\}
\le\frac{dH_d}{n}.
}
\tag{6}
\]

In particular, if every positive full-sample loss margin exceeds \(H_d\), then \(C_\pi=C_{\rm emp}\) exactly. Zero margins do not obstruct equality.

The construction is an algorithm whose running time is linear in \(n\) for fixed \(M\), with a potentially very large constant depending on \(M\). It computes an actual partition; it does not average scores of different partitions. A smaller constant for an integer zero-sum lemma may replace \(B_d\) everywhere. The elementary constant in (1) avoids relying on such an external lemma.

### 2. Elementary bounded zero-sum blocks

For \(d\ge1\), define the vector alphabet

\[
\mathcal V_d=
\bigl(\{0,1\}^d\cup\{0,-1\}^d\bigr)\setminus\{0\}.
\tag{7}
\]

It has \(T_d=2(2^d-1)\) members. A nonempty finite multiset of integer vectors is *irreducible zero-sum* if its sum is zero and no proper nonempty submultiset sums to zero.

**Lemma F2 (elementary block bound).** Every irreducible zero-sum multiset whose elements belong to \(\mathcal V_d\cup\{0\}\) has cardinality at most \(B_d\).

*Proof.* A multiset containing a zero vector is irreducible only if it consists of that vector alone. Otherwise, index the \(T_d\) nonzero types as the columns of an integer matrix \(A\). All matrix entries have absolute value at most one. The multiplicity vector of an irreducible multiset is a nonzero vector \(c\in\mathbb Z_{\ge0}^{T_d}\) with \(Ac=0\), and it has the property

\[
0\ne u\in\mathbb Z_{\ge0}^{T_d},\quad Au=0,\quad u\le c
\quad\Longrightarrow\quad u=c.
\tag{8}
\]

We first show that any nonzero nonnegative real kernel vector contains in its support a nonzero nonnegative integer kernel vector \(g\) satisfying

\[
|\operatorname{supp}g|\le d+1,
\qquad 1\le g_i\le d!\quad(i\in\operatorname{supp}g),
\qquad \|g\|_1\le(d+1)d!.
\tag{9}
\]

Among nonnegative real kernel vectors supported within the given support, choose one, \(y\), with inclusion-minimal nonempty support \(I\). It is strictly positive on \(I\). The nullspace of \(A_I\) has dimension one. Indeed, otherwise choose a kernel direction \(h\) not proportional to \(y\). Reverse its sign if needed so that it has a negative coordinate. Move from \(y\) in direction \(h\) until the first coordinate reaches zero. The resulting vector is nonnegative, remains a kernel vector, is nonzero because \(h\) was not proportional to \(y\), and has strictly smaller support, a contradiction.

Consequently \(A_I\) has rank \(|I|-1\le d\). Select \(|I|-1\) independent rows. The signed maximal minors of this \((|I|-1)\)-by-\(|I|\) matrix form an integer kernel vector. Every minor has absolute value at most \((|I|-1)!\le d!\), by the determinant expansion. The vector spans the same one-dimensional kernel as the positive vector \(y\); after a common sign change its coordinates are all positive. Dividing by their greatest common divisor gives \(g\) and proves (9).

Now start from the real vector \(c\), choose such a \(g_1\), and subtract

\[
\lambda_1g_1,\qquad
\lambda_1=\min_{i:g_{1,i}>0}\frac{c_i}{g_{1,i}}.
\]

The remainder is a nonnegative kernel vector with strictly smaller support. Repeat until zero. At most \(T_d\) iterations are required, giving

\[
c=\sum_{a=1}^{p}\lambda_ag_a,
\qquad p\le T_d,\quad \lambda_a>0,
\quad\|g_a\|_1\le(d+1)d!.
\tag{10}
\]

If some \(\lambda_a\ge1\), then \(0\ne g_a\le c\) is an integer kernel vector. Irreducibility (8) forces \(g_a=c\), so \(\|c\|_1\le(d+1)d!\). Otherwise every \(\lambda_a<1\), and

\[
\|c\|_1< p(d+1)d!\le T_d(d+1)d!=B_d.
\]

Both cases prove the lemma. \(\square\)

**Corollary F3.** Any finite zero-sum multiset over \(\mathcal V_d\cup\{0\}\) can be decomposed into disjoint zero-sum blocks of length at most \(B_d\).

*Proof.* Extract a nonempty zero-sum submultiset with minimum cardinality, which is irreducible and hence has length at most \(B_d\). Remove it and repeat; the remaining total stays zero. \(\square\)

For fixed \(d\), this is algorithmic without a real linear-programming oracle: precompute every nonempty integer type-multiplicity vector of total size at most \(B_d\) whose vector sum is zero. At each step, choose one whose multiplicities are available and remove it. Corollary F3 guarantees that one is available until nothing remains. There are finitely many candidates depending only on \(d\), and at most as many steps as input vectors. Original observations and auxiliary vectors retain their identities even when they have the same vector type.

### 3. From zero-sum blocks to folds

#### 3.1. Nonnegative-margin observation blocks

For each observation, form the relative-loss vector

\[
v_i=\bigl(\ell_j(x_i)-\ell_*(x_i)\bigr)_{j\ne *}.
\tag{11}
\]

If \(\ell_*(x_i)=0\), all its coordinates lie in \(\{0,1\}\); if \(\ell_*(x_i)=1\), all lie in \(\{0,-1\}\). Thus \(v_i\in\mathcal V_d\cup\{0\}\), and \(\sum_i v_i=S\ge0\) coordinatewise.

For every coordinate \(j\), add \(S_j\) auxiliary vectors equal to \(-e_j\). The augmented collection has total zero. It contains at most \((d+1)n\) vectors and still uses the same alphabet. Decompose it as in Corollary F3.

Each augmented zero-sum block contains at least one original observation: a nonempty collection consisting only of negative unit vectors cannot sum to zero. Discard the auxiliary vectors after the decomposition. The remaining original-observation blocks \(Q_1,\ldots,Q_J\) partition the actual sample and satisfy

\[
1\le|Q_a|\le B_d,\qquad
w_a:=\sum_{i\in Q_a}v_i\ge0,
\qquad J\ge\lceil n/B_d\rceil.
\tag{12}
\]

The coordinate \(w_{a,j}\) is exactly the number of \(-e_j\) auxiliary vectors in the corresponding augmented block. Each such unit requires both one auxiliary vector and at least one original vector having a positive \(j\)th coordinate. Therefore

\[
0\le w_{a,j}\le\left\lfloor\frac{B_d}{2}\right\rfloor=H_d.
\tag{13}
\]

#### 3.2. Protect every coordinate with two supporting blocks

For every coordinate \(j\) that is positive in at least two distinct block vectors \(w_a\), choose two such blocks as witnesses. Let \(U\) be the union of the chosen witness blocks. Then \(|U|\le2d\le k\).

Give each witness block its own distinct initial fold. Since \(J\ge k\), choose further blocks to seed any remaining empty folds. There are now \(k\) nonempty folds, each initially containing one block of size at most \(B_d\). Assign every remaining block to a currently smallest fold.

This preserves the property that the two witnesses of each protected coordinate lie in different folds. It also establishes (5): initially the size range is at most \(B_d-1\); adding a block of size at most \(B_d\) to a smallest fold can never increase the range above \(B_d\).

#### 3.3. Training ERM decisions and score difference

Let \(W_q=\sum_{Q_a\subseteq F_q}w_a\). Every coordinate of every \(W_q\) is nonnegative, and \(\sum_qW_q=S\). The unnormalized training loss margin of competitor \(j\) over \(*\) outside fold \(q\) is

\[
S_j-W_{q,j}\ge0.
\tag{14}
\]

Thus \(*\) is a training ERM on every fold complement. If a training fit selects a different ERM \(j(q)\), its training margin must be zero:

\[
S_{j(q)}-W_{q,j(q)}=0.
\tag{15}
\]

Its contribution to the unnormalized CV excess over the full-sample empirical score is consequently

\[
\sum_{i\in F_q}\bigl(\ell_{j(q)}(x_i)-\ell_*(x_i)\bigr)
=W_{q,j(q)}=S_{j(q)}\ge0.
\tag{16}
\]

If this contribution is positive, the selected coordinate cannot have two supporting blocks: its two witnesses would be in different folds, leaving a strictly positive training margin outside every fold. Therefore that coordinate has exactly one supporting block. By (13),

\[
0< S_{j(q)}\le H_d.
\tag{17}
\]

Furthermore each such competitor coordinate can produce a positive contribution for at most one fold, namely the fold containing its unique supporting block. Summing (16) over folds proves the first upper bound in (6), and bounding each of the at most \(d\) contributing margins by \(H_d\) proves the second. This completes the proof of Theorem F1. \(\square\)

The proof requires no fixed priority for tie breaking. A training switch to a competitor with full-sample margin zero contributes exactly zero to the validation score, which is why arbitrary ties are harmless.

### 4. A practical three-function theorem

For \(M=3\), dimension \(d=2\), the nonzero relative-loss alphabet consists of

\[
\pm a,\ \pm b,\ \pm c,
\qquad a=(1,0),\ b=(0,1),\ c=(1,1)=a+b.
\tag{18}
\]

**Lemma F4 (three-function blocks).** Every zero-sum multiset over this alphabet and zero decomposes into zero singletons, opposite pairs, and the two kinds of triangles

\[
\{c,-a,-b\},\qquad\{-c,a,b\}.
\tag{19}
\]

*Proof.* Remove all zero vectors and as many opposite pairs of each type as possible. The residual multiset remains zero-sum and contains at most one sign of each of \(a,b,c\). If no \(c\) or \(-c\) remains, linear independence of \(a,b\) forces the residual multiset to be empty. If \(c\) remains, the two coordinate equations force exactly as many copies of \(-a\) and \(-b\), and no positive \(a\) or \(b\); split them into triangles. The case of \(-c\) is the sign reflection. \(\square\)

After adding the auxiliary negative units as before, this gives augmented block length \(B=3\), original block size at most three, and block coordinates \(w_{a,j}\le1\).

**Theorem F5 (three binary-loss functions).** For any three fixed \(\{0,1\}\)-valued loss functions, any sample, and

\[
2\le k\le\lfloor n/3\rfloor,
\tag{20}
\]

there is an actual partition, constructible in \(O(n)\) time, with

\[
\boxed{
\max_q|F_q|-\min_q|F_q|\le6,
\qquad
0\le C_\pi-C_{\rm emp}
\le\frac1n\sum_{j\ne *}\mathbf1\{S_j=1\}
\le\frac2n.
}
\tag{21}
\]

The bound holds for arbitrary ERM tie breaking. In particular, if neither competitor has full-sample loss margin one, the CV score equals the full-sample empirical score exactly.

*Proof.* The only change to Theorem F1 is grouping the witness blocks when \(k<4\). Make a graph whose vertices are witness blocks and whose edges are the two selected witnesses for each protected coordinate. There are at most two edges, no loops, and at most four vertices. Repeated edges may be collapsed. The graph is bipartite, and it admits a two-coloring in which each color class has at most two vertices: its possibilities are one edge, two disjoint edges, or a two-edge path.

If there are no witness blocks, seed the folds with any \(k\) blocks. Otherwise, start with the nonempty color classes and split classes as necessary until there are \(\min(k,|U|)\) nonempty groups. Splitting keeps every group independent and keeps its size at most two. Seed distinct folds with these groups. If \(k>|U|\), use individual nonwitness blocks to seed the remaining folds; enough exist because \(J\ge\lceil n/3\rceil\ge k\). If \(k\le|U|\), the grouping already seeded all \(k\) folds. This step is necessary: merging four witnesses into two folds without subsequently splitting can otherwise leave too few blocks to seed a third fold.

Every seeded fold has size at most six. Assign remaining blocks of size at most three to a smallest fold. The final size range is at most six. The two supporting witnesses of every protected coordinate remain separated. The proof of (14)--(17) therefore applies with \(H=1\), proving (21). The block decomposition is explicit, and for fixed block sizes the greedy load assignment can be implemented with load buckets in \(O(n)\) time. \(\square\)

### 5. All fold counts for a fixed finite family

**Corollary F6 (two witness groups).** For any \(M\ge2\), with \(d,B_d,H_d\) as in (1), the lower restriction \(k\ge2d\) can be removed at the cost of larger constants. For every

\[
2\le k\le\lfloor n/B_d\rfloor,
\]

there is an actual partition such that

\[
\boxed{
\max_q|F_q|-\min_q|F_q|\le dB_d,
\qquad
0\le C_\pi-C_{\rm emp}
\le\frac1n\sum_{j\ne *}S_j\mathbf1\{0< S_j\le dH_d\}
\le\frac{d^2H_d}{n}.
}
\tag{24}
\]

*Proof.* Use the blocks in (12). Call a coordinate strong if it has at least \(d+1\) supporting blocks. Choose one witness for each strong coordinate, and let \(A\) be their union, so \(|A|\le d\). Every strong coordinate has a supporting block outside \(A\); choose one such second witness for each, and let \(B\) be their union. Then \(|B|\le d\) and \(A\cap B=\varnothing\).

If there are strong coordinates, initially group the witnesses into \(A\) and \(B\). Split groups until there are \(\min(k,|A\cup B|)\) nonempty groups, and seed distinct folds with them. Every group contains at most \(d\) blocks. If further folds need seeds, use individual nonwitness blocks; the condition \(J\ge k\) ensures enough exist. If there are no strong coordinates, seed all folds with individual blocks. Assign remaining blocks to a smallest fold. The initial fold sizes are at most \(dB_d\), and each subsequent block has size at most \(B_d\), giving the stated size range.

Each strong coordinate has its two chosen witnesses in different folds, because group splitting never joins members of \(A\) and \(B\). It therefore cannot cause a positive CV excess. Every remaining coordinate has at most \(d\) supporting blocks, hence total margin at most \(dH_d\). As in (14)--(17), each coordinate with positive margin can contribute to at most one fold. Summing its possible contribution proves (24). \(\square\)

### 6. Statistical consequence and its scope

This section records the direct implication of the deterministic result; it is not needed for the construction. Suppose the sample is independent and identically distributed from any law \(P\). Let

\[
R_P(*)=P\ell_*
\]

be the population risk of the actual full-sample ERM, which is random through its chosen index. Hoeffding's inequality and a union bound give

\[
\mathbb P\left\{\max_{1\le j\le M}|P_n\ell_j-P\ell_j|^2>t\right\}
\le\min\{1,2M e^{-2nt}\}.
\]

Integrating this bound yields

\[
\mathbb E(C_{\rm emp}-R_P(*))^2
\le\frac{\log(2M)+1}{2n}.
\tag{22}
\]

The \(L^2\) triangle inequality and (6) therefore imply, uniformly over all laws \(P\),

\[
\boxed{
\mathbb E(C_\pi-R_P(*))^2
\le\left(
\sqrt{\frac{\log(2M)+1}{2n}}+\frac{dH_d}{n}
\right)^2.
}
\tag{23}
\]

For three loss functions, the same conclusion holds for every \(2\le k\le\lfloor n/3\rfloor\), replacing \(dH_d/n\) by \(2/n\).

For an arbitrary fixed family and every \(2\le k\le\lfloor n/B_d\rfloor\), Corollary F6 gives (23) with \(dH_d/n\) replaced by \(d^2H_d/n\).

Thus any fixed finite family admits a single data-dependent CV partition with risk of order \(1/n\), uniformly over the data distribution, even when the number of folds grows linearly with the sample size within the stated range. The numerical constants deteriorate with \(M\); no claim for a growing family is made.

The deterministic conclusion covers arbitrary binary-valued losses. A uniform \(\Omega(1/n)\) lower bound requires a sufficiently rich statistical model and does not follow merely from having a finite family of abstract loss functions: for example, all losses might be constant. For any nonempty class of binary classifiers on a nonempty feature space, however, restricting to a fixed feature and varying the Bernoulli label distribution supplies the requisite submodel. If the class predicts only one label there, the target is an ordinary Bernoulli mean (or its complement). If both labels occur, the observed full-sample ERM prediction supplies an invertible sign change transforming estimation of its conditional population risk into Bernoulli mean estimation with exactly the same squared error. A single fair-label distribution alone would not establish that minimax lower bound.

The score in this theorem uses a partition chosen from the observed losses. Its guarantee is a bound for estimating the population risk of the full-sample ERM; it does not assert that validation observations were held out from the fold-selection procedure, nor that the score is unbiased.

---

## Part II. Exact single-score majority geometry

### 1. Model and decision classes

Let `2 <= k <= n`. A positive fold-size profile is a vector
\(a=(a_1,\ldots,a_k)\) of positive integers summing to \(n\). All observations
are evaluated with equal weight: for a partition of these sizes the CV score is

\[
C_\pi=\frac12-\frac1{2n}\sum_{j=1}^kV_j\sigma(S-V_j),\qquad
S=\sum_iY_i,\qquad V_j=\sum_{i\in I_j}Y_i,
\]

where \(\sigma(x)=1\) for \(x>0\) and \(-1\) otherwise. Thus unequal folds
are weighted by their numbers of held-out observations, not by equal weights on
their within-fold error rates. The labels are iid signs of mean \(\mu\), and
the random target is the risk of the actual full-sample majority classifier,

\[
L_\mu(S)=\frac12-\frac{\mu\sigma(S)}2.
\]

A **single-score procedure** chooses one partition using all observed labels and
an optional independent random seed, then returns that partition's score. The
squared loss is incurred on the returned score. It does not average different
partition scores before evaluating loss. We consider both a prescribed profile
and the larger class in which the procedure can choose positive sizes, with
\(n\) and \(k\) still fixed.

The previously established decomposition, valid also for unequal sizes, is

\[
C_\pi-L_\mu=B+D_\pi,\qquad
B=-\frac{\sigma(S)}2(S/n-\mu),\qquad
C_{\rm emp}=\frac12-\frac{|S|}{2n},\qquad C_\pi=C_{\rm emp}+D_\pi,
\tag{P1}
\]

\[
nD_\pi=
\begin{cases}
\sum_jV_j1_{\{V_j\ge S\}},&S>0,\\
\sum_j(-V_j)1_{\{V_j< S\}},&S\le0.
\end{cases}
\tag{P2}
\]

The feasible fold sums are exactly
\(V_j\equiv a_j\pmod2\), \(|V_j|\le a_j\), \(\sum_jV_j=S\).
Any such vector is realized by assigning \((a_j+V_j)/2\) of the observed positive
labels to fold \(j\), and filling its other positions with negative labels.

### 2. Exact geometry for every prescribed profile

#### Theorem P1. Profile universality of the minimum penalty

Let \(r=\#\{j:a_j\text{ is odd}\}\). For every feasible total \(s\),

\[
nD_{\min,a}(s)=
\begin{cases}
r/2,&s=0,\\
(r+1)/2,&s=1,\\
2,&s=2\text{ and }r=0,\\
0,&\text{otherwise}.
\end{cases}
\tag{P3}
\]

Only feasible cases are used: \(r\equiv n\equiv s\pmod2\). The minimum is
attained by a deterministic algorithm taking \(O(n+k)\) operations on the labels.
No upper bound on the largest fold and no near-equality assumption are required.

**Proof.** At \(s=0\), the positive and negative fold masses agree. Every odd
fold has absolute sum at least one, so each mass is at least \(r/2\). Assign
half of the odd folds sum \(+1\), half sum \(-1\), and all even folds zero.
This attains the bound. At \(s=1\), all positive fold sums are penalized. If
their total is \(w\), total absolute fold mass is \(2w-1\ge r\), so
\(w\ge(r+1)/2\). Assign \((r+1)/2\) odd folds \(+1\), the other odd folds
\(-1\), and the even folds zero.

At \(s=2\), if \(r\ge2\), assign \((r+2)/2\) odd folds \(+1\), the others
\(-1\), and the even folds zero; no fold sum reaches two. If \(r=0\), every
positive fold sum is at least two and is penalized. Their sum is at least two,
which is attained by one fold sum two and all other fold sums zero. At
\(s=-1\), odd sums \(\pm1\) can have total \(-1\); all are at least \(-1\).
At \(s=-2\), use odd sums \(\pm1\) when \(r\ge2\), or one even fold sum
\(-2\) otherwise. The strict inequality in the second branch of (P2) creates
no penalty in either case.

For \(s\ge3\), let \(b_j\) be the greatest integer of the parity of \(a_j\)
which is at most \(\min(a_j,s-1)\). Then

\[
b_j\ge\min(a_j,s-2).
\]

If no capacity is truncated at \(s-2\), the sum of the right sides is \(n\ge s\).
Otherwise one term is \(s-2\) and the other \(k-1\) positive capacities
contribute at least one each. Therefore \(\sum_jb_j\ge s-1\) for \(k\ge2\).
Since \(\sum_jb_j\equiv n\equiv s\pmod2\), in fact \(\sum_jb_j\ge s\).
The sum of the lattice intervals

\[
\{-a_j,-a_j+2,\ldots,b_j\}
\]

contains every number of the correct parity between \(-n\) and
\(\sum_jb_j\). Hence it contains \(s\). Such fold sums all lie strictly below
\(s\), and their penalty is zero. For \(s\le-3\), reflect a zero-penalty
construction for \(-s\); the reflected sums exceed \(s\), which is more than
the needed non-strict lower bound.

The lattice-interval construction is constructive: initialize each fold at its
lower endpoint and distribute the required increments of two greedily up to
the upper endpoints. The explicit small-total constructions also take
\(O(k)\) operations. Separating the positive and negative observation indices
and filling the folds takes \(O(n)\). This proves the claim. \(\square\)

#### Theorem P2. A hard gap for an actual single score

For every profile and every partition,

\[
s>0\implies D_\pi=0\ \text{or}\ nD_\pi\ge s,\qquad
s<0\implies D_\pi=0\ \text{or}\ nD_\pi>|s|.
\tag{P4}
\]

Consequently at \(\mu=0\), every single-score procedure satisfies the
samplewise bound

\[
(C_\pi-1/2)^2\ge S^2/(4n^2).
\tag{P5}
\]

**Proof.** Every nonzero summand in the first branch of (P2) is at least \(s\).
Every nonzero summand in the second branch is strictly greater than \(|s|\).
For \(s\ne0\), (P4) places the score either at
\(1/2-|s|/(2n)\) or at or beyond its reflection across \(1/2\). The case
\(s=0\) is immediate. Randomly selecting a partition does not weaken this
pointwise inequality. \(\square\)

This gap is destroyed when two scores are averaged before squaring. It explains
why the earlier balanced-law interpolation result cannot be implemented by
randomly returning one of its two endpoint scores.

### 3. Simultaneous optimality for every symmetric prior

#### Theorem P3. A universal Bayes rule within the single-score class

For a prescribed profile, the minimum-penalty rule (P3) minimizes the Bayes MSE
for every prior on \(\mu\) invariant under \(\mu\mapsto-\mu\). In particular,
for every \(u\in[0,1]\), it minimizes

\[
\frac12\{R(u)+R(-u)\}
\tag{P6}
\]

over all data-dependent, possibly randomized single-score procedures with that
profile. The same conclusion holds for the all-profile minimum-penalty rule in
Theorem P4 below. If a symmetric prior gives positive mass to nonzero means in
\((-1,1)\), the Bayes-optimal returned score is unique at each observation with
positive prior-predictive probability.

**Proof.** Conditional on the entire label vector, the posterior of \(\mu\)
depends only on \(S=s\). Write its mean as \(\eta(s)\). Symmetry of the prior
and the likelihood identity

\[
\Pr_\mu(Y=y)=2^{-n}(1-\mu^2)^{n/2}
                  e^{s\operatorname{arctanh}\mu}
\]

show \(s\eta(s)\ge0\) and \(\eta(0)=0\). Pairing \(\mu\) and \(-\mu\)
in the posterior numerator proves this directly. Under the stated
nondegeneracy condition the signs are strict for \(s\ne0\).

Map a CV score to the mean estimate

\[
\delta=\sigma(S)(1-2C_\pi)=S/n-2\sigma(S)D_\pi.
\tag{P7}
\]

Its squared error is exactly four times the CV squared error. By (P4), for
\(s>0\), \(\delta\) is either \(s/n\) or at most \(-s/n\). For \(s<0\),
it is either \(s/n\) or strictly greater than \(-s/n\). If zero penalty is
available, \(s/n\) is at least as close as any other allowed action to a
posterior mean with the sign of \(s\). If zero penalty is unavailable, all
allowed actions are on the opposite half-line, and the least penalty gives the
closest one. At \(s=0\), the actions are \(\delta=2D_\pi\ge0\), so the least
penalty is again closest to \(\eta(0)=0\). Posterior variance is independent
of the action. This proves conditional, hence integrated, optimality. Strict
signs imply the asserted uniqueness. \(\square\)

In particular the minimum-penalty rule is admissible **within this single-score
class**: a strictly positive symmetric prior on the whole interval prevents
another single-score rule from weakly improving its risk everywhere and
strictly improving it somewhere. This is not an optimality claim among all risk
estimators or among convex averages of CV scores. Nor does (P6) alone imply
exact ordinary minimax optimality: canonical ties can make \(R(u)\ne R(-u)\).

### 4. The exact resource law when fold sizes can be chosen

#### Theorem P4. Optimal profiles and an exact empirical-score realization

Put

\[
\epsilon=n\bmod2,\qquad r_0=\max(2k-n,\epsilon).
\tag{P8}
\]

Over all positive \(k\)-fold profiles and all partitions of the observed
labels, the exact smallest penalty is

\[
D_{\rm opt}(s)=\frac{r_0+\epsilon}{2n}\,1_{\{s=\epsilon\}}.
\tag{P9}
\]

It is attained by a deterministic \(O(n+k)\) algorithm whose fold sizes differ
by at most two. In particular, if \(n\) is even and \(k\le n/2\), one actual
CV partition realizes

\[
C_\pi=C_{\rm emp}\quad\text{for every label vector},\qquad
R(\mu)=\frac{1-\mu^2}{4n}\quad\text{for every }\mu.
\tag{P10}
\]

There exists a positive \(k\)-fold partition procedure making every training
complement majority agree with the full-sample majority for every label vector
if and only if \(n\) is even and \(n\ge2k\).

**Proof.** A profile with \(r\) odd folds must satisfy

\[
n\ge 2(k-r)+r=2k-r,
\]

and \(r\equiv n\pmod2\). Thus \(r\ge r_0\). If \(n<2k\), the profile
with \(r_0=2k-n\) folds of size one and the other folds of size two attains the
bound. If \(n\ge2k\) and \(n\) is even, distribute \(n/2\) units as evenly
as possible among \(k\) folds and double their sizes; all folds are even. If
\(n\ge2k\) and \(n\) is odd, apply this construction to \(n-1\) observations
and add one observation to a smallest fold. This leaves one odd fold, and the
size range is still at most two.

Theorem P1 supplies the lower bound and its attainment at \(s=\epsilon\) and
at all other totals except potentially \(s=2\) when \(r_0=0\). In that
exceptional situation \(n\ge2k\). From the balanced-even profile, create two
odd folds: if both adjacent even sizes occur, add one to a smaller and subtract
one from a larger fold; if all sizes agree, subtract one from one fold and add
one to another. Sizes remain positive and their range is at most two. Now
\(r=2\), so Theorem P1 gives zero penalty at \(s=2\). This establishes (P9).

When \(n\) is even and \(n\ge2k\), (P9) vanishes identically, proving the
first part of (P10). The risk identity follows from
\((C_{\rm emp}-L_\mu)^2=(S/n-\mu)^2/4\). A zero penalty also means that all
complement predictions equal the full-sample prediction. Conversely, at
\(S=0\), agreement forces every fold sum to be zero, hence every fold must
have even positive size, requiring \(n\ge2k\). For odd \(n\), the feasible
total \(S=1\) would require \(V_j<1\) for all complements to predict \(+1\).
Then all \(V_j\le0\), contradicting \(\sum_jV_j=1\). This proves the iff.
\(\square\)

#### Corollary P5. A one-observation size repair for originally equal folds

Suppose \(n=km\) and \(m\ge2\). Every fold can have size in
\(\{m-1,m,m+1\}\). If \(n\) is even, a data-dependent single partition
attains (P10) exactly. If \(n\) is odd, one attains

\[
C_\pi=C_{\rm emp}+\frac1n1_{\{S=1\}},\qquad
R(\mu)=\frac{1-\mu^2}{4n}+\frac{\mu}{n}\Pr_\mu(S=1).
\tag{P11}
\]

**Construction.** With even \(m\), use the equal-size minimum-penalty rule
except at \(S=2\), where two folds have sizes \(m-1,m+1\). With odd \(m\)
and even \(k\), change the sizes only at \(S=0\): use \(k/2\) copies each of
\(m-1\) and \(m+1\). With odd \(m,k\), change the sizes only at \(S=1\):
retain one fold of size \(m\) and use \((k-1)/2\) copies each of \(m-1,m+1\).
Apply Theorem P1 to allocate the labels. Odd \(m\ge2\) means \(m\ge3\), so
all sizes are positive. The formulas follow from (P1). These are actual
observation-weighted partition scores, not interpolated scores. \(\square\)

### 5. Exact risk curves and a uniform global minimax theorem

Let

\[
q_n(s)=2^{-n}\binom n{(n+s)/2},\qquad \epsilon=n\bmod2.
\]

#### Proposition P6. Risk at every mean

For a prescribed profile with \(r\ge1\), the minimum-penalty rule has exact
risk

\[
R_r(\mu)=\frac{1-\mu^2}{4n}
+\Pr_\mu(S=\epsilon)
\left\{\frac{r^2-\epsilon}{4n^2}
+(2\epsilon-1)\frac{r+\epsilon}{2n}\mu\right\}.
\tag{P12}
\]

For a prescribed all-even profile,

\[
R_0(\mu)=\frac{1-\mu^2}{4n}
+\frac{2\mu}{n}\Pr_\mu(S=2).
\tag{P13}
\]

For the all-profile optimizer (P9), use (P12) with \(r=r_0\) if \(r_0>0\).
If \(r_0=0\), the exact risk is simply the first term.

**Proof.** Outside the unique exceptional total the score equals empirical
risk. At \(S=0\), the extra penalty is \(r/(2n)\); at \(S=1\), it is
\((r+1)/(2n)\); and for the all-even prescribed profile at \(S=2\), it is
\(2/n\). Expanding \((B+D)^2-B^2\) gives (P12) and (P13). \(\square\)

#### Theorem P7. Minimax risk uniformly over every fold scale

Let \(\mathcal R_{n,a}\) be the infimum over prescribed-profile single-score
procedures of their worst MSE over \(-1<\mu<1\). Define

\[
M_{n,r}=\frac1{4n}+q_n(\epsilon)\frac{r^2-\epsilon}{4n^2}.
\tag{P14}
\]

Then the finite-sample bounds

\[
M_{n,r}\le\mathcal R_{n,a}
\le M_{n,r}+\frac{4q_n(\epsilon)}n
\le M_{n,r}+4n^{-3/2}
\tag{P15}
\]

hold for every positive profile with \(k\ge2\). For the larger class in
which sizes may also depend on the data, the same bounds hold with \(r=r_0\).
They continue to hold when the parameter set is any subset of \((-1,1)\)
containing zero. In particular, uniformly over every profile,

\[
\mathcal R_{n,a}=\frac1{4n}
+\frac{r^2}{2\sqrt{2\pi}\,n^{5/2}}+O(n^{-3/2}),
\tag{P16}
\]

and uniformly over \(2\le k\le n\),

\[
\mathcal R_{n,k}^{\rm sizes\ allowed}
=\frac1{4n}+\frac{\max(2k-n,0)^2}{2\sqrt{2\pi}\,n^{5/2}}
+O(n^{-3/2}).
\tag{P17}
\]

**Lower bound.** At \(\mu=0\), (P5) applies on every sample. At the exceptional
total \(S=\epsilon\), Theorem P1 strengthens it to squared error at least
\(r^2/(4n^2)\). Since \(\mathbb E_0S^2=n\), this gives exactly
\(M_{n,r}\). The minimum-penalty rule attains that lower bound at zero. When
profiles may vary, the inequality \(r\ge r_0\) yields the same argument with
\(r_0\). No information-theoretic inequality, asymptotic contiguity, or
restriction on the unknown mean beyond inclusion of zero is needed.

**Uniform upper bound for even \(n\) and \(r>0\).** Put
\(A=r^2/(4n^2)\), so the absolute coefficient of \(\mu\) in (P12) is
\(\sqrt A\). The central atom is
\(\Pr_\mu(S=0)=q_n(0)(1-\mu^2)^{n/2}\). Positive \(\mu\) cannot exceed
the value at zero except for the already nonpositive baseline change. For
negative \(\mu\), set \(t=|\mu|\) and \(E=e^{-nt^2/2}\). Then

\[
R_r(\mu)-M_{n,r}
\le q_n(0)\{A(E-1)+\sqrt A\,tE\}.
\]

Completing the square in \(\sqrt A\), and using
\(1-E\ge(nt^2/2)E\), gives, for \(t>0\),

\[
A(E-1)+\sqrt A\,tE
\le\frac{t^2E^2}{4(1-E)}\le\frac1{2n}.
\tag{P18}
\]

The zero case is immediate. Thus the stronger additive error
\(q_n(0)/(2n)\) holds on this branch.

**Odd \(n\).** Set \(A=(r^2-1)/(4n^2)\), \(B=(r+1)/(2n)\), and
\(N=n-1\). The atom is

\[
\Pr_\mu(S=1)=q_n(1)(1+\mu)(1-\mu^2)^{N/2}.
\]

For \(\mu\le0\), if \(A+B\mu\ge0\), both factors are at most their
zero-mean values; if that coefficient is negative, its contribution is already
at most zero. Hence \(R_r(\mu)\le M_{n,r}\). For \(\mu\ge0\), set
\(E=e^{-N\mu^2/2}\). After dropping the nonpositive baseline change,

\[
R_r(\mu)-M_{n,r}
\le q_n(1)\{A(E-1)+(A+B)\mu E+B\mu^2E\}.
\tag{P19}
\]

If \(r=1\), then \(A=0\), \(B=1/n\), and the braces are at most \(2/n\).
If \(r\ge3\), then

\[
\frac{(A+B)^2}{A}=A+2B+\frac{B^2}{A}<4,
\]

because \(A<1/4\), \(B\le2/3\), and
\(B^2/A=(r+1)/(r-1)\le2\). The same square completion as (P18), now with
\((A+B)/\sqrt A\) in place of one, bounds the first two terms of (P19) by
\(2/N\). Also \(\mu^2E\le2/(eN)\), and \(B\le2/3\), so the remaining
term is less than \(1/(2N)\). Since \(n\ge3\), their sum is less than
\(4/n\).

**All-even prescribed profile.** Here \(n\ge4\). For \(\mu\le0\), (P13)
does not exceed \(1/(4n)\). For \(\mu\ge0\),

\[
\Pr_\mu(S=2)=q_n(2)(1+\mu)^2(1-\mu^2)^{(n-2)/2},
\]

so its positive correction is at most

\[
\frac{8q_n(2)}n\sup_{0\le t\le1}te^{-(n-2)t^2/2}
\le\frac{8q_n(0)}{n\sqrt{e(n-2)}}<\frac{4q_n(0)}n.
\]

The flexible-profile all-even case has zero correction. This completes the
first two inequalities of (P15).

For the last, a short central-binomial induction gives
\(q_{2\ell}(0)\le1/\sqrt{2\ell+1}\); multiplying by
\((2\ell+1)/(2\ell+2)\) gives
\(q_{2\ell+1}(1)\le1/\sqrt{2\ell+1}\). Finally Stirling's formula gives
\(q_n(\epsilon)=\sqrt{2/(\pi n)}(1+O(n^{-1}))\). Since \(r\le n\), all
replacement errors in (P14) are uniformly \(O(n^{-3/2})\). The difference
between \(r_0^2\) and \(\max(2k-n,0)^2\) is at most one. This proves
(P16) and (P17). \(\square\)

#### Corollary P8. The optimal fold-count transition

If

\[
\frac{\max(2k_n-n,0)}{n^{3/4}}\longrightarrow c\in[0,\infty),
\]

then the best worst-case MSE attainable by one data-dependent, observation-
weighted CV partition with \(k_n\) positive folds satisfies

\[
n\mathcal R_{n,k_n}^{\rm sizes\ allowed}
\longrightarrow \frac14+\frac{c^2}{2\sqrt{2\pi}}.
\tag{P20}
\]

For \(k_n/n\to\rho>1/2\),

\[
\mathcal R_{n,k_n}^{\rm sizes\ allowed}
\sim\frac{(2\rho-1)^2}{2\sqrt{2\pi n}}.
\tag{P21}
\]

Thus the universal positive-fold constraint, rather than the physical parity of
one common fold size, determines the frontier after size design is allowed.

---

## Part III. Global and local unknown-mean minimax theory

### 1. Definitions and inherited finite identities

Let \(n=km\), \(k\ge3\), and \(Y_i\in\{-1,1\}\) be iid with mean \(\mu\in(-1,1)\). Write \(S=\sum_iY_i\) and \(\sigma(s)=1\) for \(s>0\), \(-1\) otherwise. The estimand is
\[
L_\mu(S)=\frac{1-\mu\sigma(S)}2.
\]
A balanced partition has \(k\) blocks of size \(m\). Its CV score is
\[
C_\pi=\frac12-\frac1{2n}\sum_j V_j\sigma(S-V_j).
\]
The class \(\mathcal C_{n,m}\) consists of all data-dependent convex combinations of these scores, with averaging before squared loss. Additional external randomization is allowed. A rule may use the labels and \(n,m\), but not the unknown \(\mu\).

The prior project proves
\[
C_\pi-L_\mu=B+D_\pi,\qquad
B=-\frac{\sigma(S)}2(S/n-\mu),\qquad D_\pi\ge0,
\]
where
\[
nD_\pi=
\begin{cases}
\sum_j V_j1_{\{V_j\ge S\}},&S>0,\\
\sum_j(-V_j)1_{\{V_j< S\}},&S\le0.
\end{cases}                                                   \tag{1.1}
\]
For every partition, \(D_\pi=0\) when \(S>m\) or \(S\le-m\).

Distribute the number of positive labels as evenly as possible among blocks, and then fill the remaining places with negative labels. This gives a deterministic, linear-time stratified partition \(C_{\mathrm{str}}\). Its \(D\) is the minimum over all balanced partitions:
\[
D_{\min}(s)=
\begin{cases}
(k+1)/(2n),&m,k\text{ odd},\ s=1,\\
k/(2n),&m\text{ odd},\ k\text{ even},\ s=0,\\
2/n,&m\text{ even},\ s=2,\\
0,&\text{otherwise}.
\end{cases}                                                   \tag{1.2}
\]
All displayed special totals are feasible. In the odd-\(m\) case put \(a=k\bmod2\in\{0,1\}\). Then
\[
C_{\mathrm{str}}(s)=\frac12-\frac{|s|}{2n}\quad(s\ne a),\qquad
C_{\mathrm{str}}(a)=\frac12+\frac1{2m}.                         \tag{1.3}
\]
For even \(m\), the exceptional score is \(C_{\mathrm{str}}(2)=1/2+1/n\).

For later implementation, when \(0< s\le m\), a partition containing an all-positive block has \(D_\pi\ge m/n\). When \(-m< s<0\), an all-negative block gives the same bound. Such a block exists since the corresponding sign has at least half the sample and \(k\ge3\). Therefore, away from the exceptional totals in (1.2), every \(D\in[0,|s|/(2n)]\) is realizable by a convex combination of the stratified score and one such pure-block score. The weights are explicitly \(D/D_{\mathrm{pure}}\) and \(1-D/D_{\mathrm{pure}}\).

#### Risk isometry

For every estimator \(C\), define
\[
\widehat\mu=\sigma(S)(1-2C).
\]
Then, including \(S=0\),
\[
4(C-L_\mu(S))^2=(\widehat\mu-\mu)^2.                           \tag{1.4}
\]
At \(s>0\), (1.1) implies \(\widehat\mu\le s/n\). At \(s<0\), it implies \(\widehat\mu\ge s/n\). Outside the fold-switch window all rules in \(\mathcal C_{n,m}\) are forced to use \(\widehat\mu=s/n\). These are substantive restrictions: the conversion (1.4) alone does not say that an arbitrary mean estimator can be realized by CV.

Given \(S\), the label vector is uniform over its placements, independently of \(\mu\). Conditional averaging over placements and external randomness reduces every squared risk and preserves the feasible convex score interval. Thus deterministic functions of \(S\) suffice for the convexified minimax problem.

### 2. Global minimax over every unknown mean and every adaptive mixture

Define
\[
M_{n,m}=\inf_{C\in\mathcal C_{n,m}}\ \sup_{-1<\mu<1}
\mathbb E_\mu(C-L_\mu)^2,
\qquad
q_n(a)=2^{-n}\binom n{(n+a)/2}.
\]

#### Theorem G: all-scale minimax law

As \(n\to\infty\), uniformly over all integer factorizations \(n=km\) with \(k\ge3\),
\[
M_{n,m}=
\begin{cases}
\displaystyle\frac{1+o(1)}{4n},&m\ \text{even},\\[2mm]
\displaystyle\left(\frac1{4n}+
 \frac1{2\sqrt{2\pi}\,m^2\sqrt n}\right)(1+o(1)),&m\ \text{odd}.
\end{cases}                                                   \tag{2.1}
\]
The single deterministic stratified partition attains these global first-order minimax values. In particular, the infimum already allows arbitrary label-dependent score interpolation and external randomization; these cannot improve the worst-case first-order constant.

The odd-\(m\) relative \(o(1)\) can be bounded by a universal \(O(n^{-1/4})\). The even-\(m\) relative error is \(O(n^{-1/2})\). No assumption that \(k\) or \(m\) separately diverges is needed.

The \(n^{1/4}\) parity scale itself was already present in the earlier stratification research. The new assertion is its optimality against the full unknown-mean adaptive convex-mixture class, uniformly over all fold sizes.

#### 2.1 Exact risk of the attaining rule

The baseline satisfies \(\mathbb E_\mu B^2=(1-\mu^2)/(4n)\). Direct substitution in the exceptional atom gives, for even \(m\),
\[
R_{\mathrm{str}}(\mu)
=\frac{1-\mu^2}{4n}+\frac{2\mu}{n}\Pr_\mu(S=2).                \tag{2.2}
\]
For odd \(m\), writing \(e=\sigma(a)\),
\[
R_{\mathrm{str}}(\mu)=\frac{1-\mu^2}{4n}
+\Pr_\mu(S=a)\left\{
\frac1{4m^2}+\frac{e\mu}{2m}+\frac{a\mu}{2n}
-\frac{a}{4n^2}\right\}.                                      \tag{2.3}
\]
These formulas hold for every \(-1<\mu<1\), not merely for local means.

For each fixed \(a\in\{0,1,2\}\) of the appropriate parity, elementary binomial estimates imply universal constants \(K\) such that
\[
\sup_\mu\Pr_\mu(S=a)\le q_n(a)e^{K/n},\qquad
\sup_\mu |\mu|\Pr_\mu(S=a)\le K/n.                            \tag{2.4}
\]
For the first bound, the atom is maximized at \(\mu=a/n\), and the logarithm of its ratio to \(q_n(a)\) is \(nI(a/n)=O(1/n)\). For the second, on \(|\mu|\le1/2\) use
\[
\Pr_\mu(S=a)=q_n(a)(1-\mu^2)^{n/2}
\exp\{a\operatorname{arctanh}\mu\}
\]
and \(q_n(a)\le K/\sqrt n\); maximize
\(|\mu|e^{-n\mu^2/2+4|\mu|}\). On \(|\mu|>1/2\), Hoeffding bounds the atom by \(Ke^{-cn}\). Small \(n\) are absorbed into \(K\).

It follows that even-\(m\) worst-case risk is at most \(1/(4n)+K/n^2\). For odd \(m\),
\[
\sup_\mu R_{\mathrm{str}}(\mu)
\le\frac1{4n}+\frac{e^{K/n}q_n(a)}{4m^2}+\frac K{mn}.          \tag{2.5}
\]

#### 2.2 Two independent lower bounds

First, the unrestricted Bernoulli mean problem has exact minimax risk
\[
\inf_{\widehat\mu}\sup_\mu \mathbb E_\mu(\widehat\mu-\mu)^2
=\frac1{(\sqrt n+1)^2}.                                      \tag{2.6}
\]
This classical fact has a short self-contained proof. Give \(p=(1+\mu)/2\) a \(\mathrm{Beta}(\sqrt n/2,\sqrt n/2)\) prior. Its posterior mean for \(\mu\) is \(S/(n+\sqrt n)\). Its frequentist squared risk is the constant
\[
\frac{n(1-\mu^2)+n\mu^2}{(n+\sqrt n)^2}
=\frac1{(\sqrt n+1)^2}.
\]
Because it is Bayes and constant-risk, it is minimax. By (1.4), every CV subclass satisfies
\[
M_{n,m}\ge\frac1{4(\sqrt n+1)^2}.                              \tag{2.7}
\]
The classical Bernoulli result is a tool, not a novelty claim.

Second, when \(m\) is odd, evaluate any rule at \(\mu=0\). On
\(E=\{S>m\text{ or }S\le-m\}\), all partition scores agree with empirical risk, giving error squared \(S^2/(4n^2)\). On the disjoint atom \(S=a\), every convex score is at least \(1/2+1/(2m)\), giving error squared at least \(1/(4m^2)\). Since \(E^c\subseteq\{|S|\le m\}\) and \(\mathbb E_0S^2=n\),
\[
M_{n,m}\ge\frac1{4n}-\frac{m^2}{4n^2}
+\frac{q_n(a)}{4m^2}.                                        \tag{2.8}
\]

#### 2.3 Uniform completion

Put \(T_{n,m}=1/(4n)+q_n(a)/(4m^2)\). In (2.5), the relative error from \(1/(mn)\) is at most
\[
K\frac{1/m}{1+\sqrt n/m^2}
=K\frac m{m^2+\sqrt n}\le K n^{-1/4}.
\]
For the lower bound, if \(m\le n^{3/8}\), (2.8) loses at most \(O(n^{-5/4})=O(n^{-1/4}T_{n,m})\). If \(m>n^{3/8}\), then \(q_n(a)/(4m^2)=O(n^{-5/4})\), and (2.7) has the same required relative accuracy. Finally Stirling gives \(q_n(a)=\sqrt{2/(\pi n)}\{1+O(1/n)\}\), uniformly over \(a=0,1\). This proves Theorem G.

### 3. The exact local experiment when folds have root-\(n\) width

Fix \(0\le H<\infty\), and consider \(\mu=h/\sqrt n\), \(|h|\le H\). Suppose
\[
\frac m{\sqrt n}\longrightarrow c\in(0,\infty].
\]
Define the local minimax value in mean-risk units
\[
V_{n,m}(H)=\inf_{C\in\mathcal C_{n,m}}\sup_{|h|\le H}
4n\,\mathbb E_{h/\sqrt n}(C-L_{h/\sqrt n})^2.
\]

Let \(X\sim N(h,1)\). Define \(\mathcal D_c\) to be the class of odd measurable functions \(\delta\) satisfying
\[
\delta(x)=x\quad (|x|>c),\qquad
0\le\delta(x)\le x\quad(0< x< c).                               \tag{3.1}
\]
For \(c=\infty\) there is no outside constraint. Boundary values at \(0,\pm c\) do not affect normal risks. Put
\[
v(c,H)=\inf_{\delta\in\mathcal D_c}\sup_{|h|\le H}
\mathbb E_h(\delta(X)-h)^2.                                   \tag{3.2}
\]

#### Theorem L: constrained local minimax equivalence

\[
\lim_{n\to\infty}V_{n,m}(H)=v(c,H).                            \tag{3.3}
\]
Every risk value arbitrarily close to the right side is attained asymptotically by an implementable deterministic mixture of at most two balanced partition scores. The procedure uses \(H,n,m\), and the observed labels, but not \(h\).

The nonnegativity in (3.1) is not an initial CV constraint. CV only gives a one-sided half-line constraint. The reduction to nonnegative shrinkage is justified below by symmetry and paired-risk projection.

#### 3.1 Symmetry and the correct decision class

The limiting half-line action set is \(A_c(x)=(-\infty,x]\) for \(0< x< c\), \(A_c(x)=[x,\infty)\) for \(-c< x<0\), and \(A_c(x)=\{x\}\) outside. Reflecting a rule and averaging with it cannot increase the supremum over the symmetric parameter set \([-H,H]\), by convexity of squared loss. Hence an odd rule suffices.

For a fixed pair of parameters \(\pm h\), the conditional mean of the parameter under the equally weighted two-point prior is
\[
b_h(x)=h\tanh(hx).
\]
It is nonnegative for \(x>0\). If an odd rule uses a negative value at positive \(x\), replacing it by zero there and at the reflected point reduces the average risk at \(\pm h\). Since an odd rule has equal risks at \(h\) and \(-h\), this modification reduces each of them. It works for every \(h\in[0,H]\). The upper half-line constraint already gives \(\delta(x)\le x\). Thus (3.1) loses no minimax performance.

Values exceeding \(H\) on the adjustable region can also be clipped to \(H\), with the reflected modification on negative \(x\). This only improves risk for all parameters. This boundedness will justify compactness in the minimax argument.

#### 3.2 Exact Bayes dual for the local curve

Let \(\pi\) be a probability measure on \([0,H]\), interpreted as the symmetric mixture of point pairs \(\pm h\). Define
\[
m_\pi(x)=\int_0^H\frac{\phi(x-h)+\phi(x+h)}2\,\pi(dh),\qquad
t_\pi(x)=\int_0^H\frac{h\{\phi(x-h)-\phi(x+h)\}}2\,\pi(dh),
\]
and \(b_\pi=t_\pi/m_\pi\). Then \(b_\pi\) is odd, is nonnegative at \(x>0\), and has absolute value at most \(H\).

The unique Bayes-optimal constrained decision, up to null sets, is
\[
\delta_{\pi,c}(x)=
\begin{cases}
\min\{x,b_\pi(x)\},&0< x< c,\\
x,&x>c,
\end{cases}
\quad\text{with odd extension}.                              \tag{3.4}
\]
Its Bayes risk is
\[
\begin{split}
B_c(\pi)
={}&\int h^2\,\pi(dh)-\int_{\mathbb R} b_\pi(x)^2m_\pi(x)\,dx\\
&+\int_{|x|\le c}\bigl(|b_\pi(x)|-|x|\bigr)_+^2m_\pi(x)\,dx\\
&+\int_{|x|>c}(x-b_\pi(x))^2m_\pi(x)\,dx.
\end{split}                                                   \tag{3.5}
\]
The last integral is zero when \(c=\infty\). The exact variational curve is
\[
v(c,H)=\max_{\pi\in\mathcal P([0,H])}B_c(\pi).                 \tag{3.6}
\]
This is a one-dimensional compact-prior characterization; it is not a claim that the maximizing prior always has two atoms.

For completeness, a compact-convex minimax argument applies as follows. On the adjustable region restrict to \(0\le\delta(x)\le\min(x,H)\), as justified above, and fix the tails to \(x\). Take a Hilbert space with finite measure having density proportional to \(\sup_{|h|\le H}\phi(x-h)\). The resulting decision class is closed, convex, and bounded, hence weakly compact. Each risk is convex and weakly lower semicontinuous in the decision and continuous in \(h\). Priors on the compact parameter interval form a weakly compact convex set. The compact-convex minimax theorem gives equality; alternatively discretizing the interval and the adjustable region, applying finite-dimensional convex minimax, and then taking finer grids gives the same result. Pointwise square-loss projection proves (3.4)-(3.5). The Gaussian tail envelope makes \(B_c(\pi)\) continuous in weak convergence of priors, so its maximum is attained. A saddle point uses (3.4) for a maximizing prior.

#### 3.3 Lower bound in (3.3)

Put \(X_n=S/\sqrt n\) and \(h=\sqrt n\mu\). The risk isometry is
\[
4n(C-L_{h/\sqrt n})^2=(\delta_n-h)^2,\qquad
\delta_n=\sqrt n\,\sigma(S)(1-2C).
\]
At \(X_n>0\), every admissible decision is at most \(X_n\), and at negative \(X_n\) it is at least \(X_n\). For \(|S|>m\) it is exactly \(X_n\). Enlarge the finite feasible interval to these half-lines inside the symmetric window, and at \(X_n=0\) enlarge it to \([0,\infty)\); this can only lower a Bayes risk. The possible extra feasible actions at \(S=-m\) in this enlarged experiment also only lower its Bayes risk.

For any symmetric prior \(\pi\) on \([-H,H]\), the exact likelihood ratio relative to mean zero is
\[
\Lambda_n(h,x)=
(1-h^2/n)^{n/2}
\exp\{\sqrt n\,x\,\operatorname{arctanh}(h/\sqrt n)\}.
\]
Uniformly for bounded \(x,h\),
\[
\Lambda_n(h,x)\to e^{-h^2/2+hx}.
\]
The posterior mean is odd and has the sign of \(x\), by the paired \(\sinh\) formula. Projection onto the enlarged action half-lines therefore tends pointwise to (3.4), except at \(0,\pm c\). The mixture distributions of \(X_n\) converge weakly to the corresponding normal mixture. Their fourth moments are uniformly bounded, and the projected loss is bounded by a constant times \(H^2+X_n^2\). Thus the enlarged Bayes risks converge to \(B_c(\pi)\), by compact-window convergence and uniformly negligible tails. Consequently
\[
\liminf_n V_{n,m}(H)\ge B_c(\pi).
\]
Maximizing over priors and using (3.6) proves the lower bound.

#### 3.4 Upper bound and two-score implementation

It suffices first to consider an odd decision
\[
\delta(x)=x\{1-w(|x|)\},
\]
where \(0\le w\le1\) is piecewise continuous, has finitely many discontinuities, and is supported in a compact subinterval \([a,b]\subset(0,c)\). For \(c=\infty\), take any finite \(b\). Such rules approximate every admissible rule arbitrarily well in risk uniformly for \(|h|\le H\): truncate Gaussian tails, omit sufficiently small neighborhoods of \(0,c\), then approximate the bounded weight in weighted \(L^2\) by interval step functions. The integrable envelope \(\sup_{|h|\le H}\phi(x-h)\) makes the approximation uniform.

Given labels, compute \(x=S/\sqrt n\). Outside the weight support use the stratified partition. Inside it, for sufficiently large \(n\), \(|S|< m\) and \(S\) is not an exceptional atom. The desired penalty is
\[
D_{\mathrm{target}}=\frac{|S|w(|S|/\sqrt n)}{2n}.
\]
The stratified partition has \(D=0\). Construct a second partition containing a block of \(m\) labels of the sign of \(S\), obtaining an actual penalty \(D_{\mathrm{pure}}\ge m/n\). Since \(D_{\mathrm{target}}\le |S|/(2n)\le m/(2n)\), the weight
\[
\alpha=D_{\mathrm{target}}/D_{\mathrm{pure}}\in[0,1]
\]
realizes the required score \((1-\alpha)C_{\mathrm{str}}+\alpha C_{\mathrm{pure}}\). This is computable from the labels and actual scores. It does not require enumerating partitions or knowing \(\mu\).

On the finitely many exceptional atoms use \(C_{\mathrm{str}}\). When \(m/\sqrt n\to c>0\), their total scaled-risk contribution vanishes: each has probability \(O(n^{-1/2})\), while the scaled estimate there is bounded (it equals \(-\sigma(a)\sqrt n/m\) in the odd case). The even case is smaller.

For every \(h_n\to h\in[-H,H]\), the local Bernoulli CLT gives \(X_n\Rightarrow N(h,1)\). The finite discontinuity set has zero limiting mass, and uniform fourth moments give convergence of the quadratic risks. A compactness/subsequence argument makes this convergence uniform in \(|h|\le H\). Approximate an optimal normal rule and let the approximation error tend to zero. This proves the upper bound in (3.3) and the implementation assertion.

### 4. Transfer of the classical shrinkage boundary to CV

#### Theorem P: a sharp local phase transition

For \(c\in(0,\infty)\), \(H\ge0\),
\[
\boxed{\quad v(c,H)<1
\quad\Longleftrightarrow\quad H\tanh(Hc)< c.\quad}              \tag{4.1}
\]
If \(H\tanh(Hc)\ge c\), then \(v(c,H)=1\). For \(c=\infty\), \(v(\infty,H)<1\) for every finite \(H\).

For \(0\le H\le1\), every positive \(c\) lies in the strict-improvement region. For \(H>1\), there is a unique positive critical width \(c_*(H)\in(0,H)\) satisfying
\[
c_*(H)=H\tanh\{Hc_*(H)\}.
\]
Improvement is possible exactly for \(c>c_*(H)\). At or below this width, the full adaptive convex-mixture class retains the \(1/(4n)\) local minimax constant.

This is a statement about an unknown-mean interval, not a pointwise estimator tuned to the true mean. The equation and normal-location shrinkage mechanism are prior art as identified in the attribution correction above. The CV interpretation depends on Theorem L and the two-score feasibility proof; no novelty is claimed for the root equation alone.

#### 4.1 Necessity, including the equality boundary

Take the two-point prior \(\pm H\). Its posterior mean is \(b_H(x)=H\tanh(Hx)\). The function \(\tanh z/z\) is strictly decreasing for \(z>0\): its derivative has numerator \(z\operatorname{sech}^2z-\tanh z<0\), since the derivative of \(\tanh z-z\operatorname{sech}^2z\) is \(2z\operatorname{sech}^2z\tanh z>0\).

If \(H\tanh(Hc)\ge c\), this monotonicity yields \(b_H(x)\ge x\) for every \(0< x< c\). The constrained Bayes projection is then \(\delta(x)=x\) throughout the central region, and it is forced to equal \(x\) outside. Its Bayes risk is exactly one. Therefore \(v(c,H)\ge1\); the same rule provides \(v(c,H)\le1\). This proof includes equality. The constrained Bayes decision is unique almost everywhere, although this does not assert uniqueness of every finite-sample CV implementation.

#### 4.2 Sufficiency with a concrete risk improvement

Suppose \(H\tanh(Hc)< c\). Choose \(0< a< b< c\) and \(\eta>0\) so that
\[
x-H\tanh(Hx)\ge\eta\qquad(a\le x\le b).
\]
For \(c=\infty\), any interval with \(a>H\) works. Define
\[
g(x)=x\,1_{\{a\le|x|\le b\}},\qquad
\delta_\varepsilon(x)=x-\varepsilon g(x),\quad0<\varepsilon\le1.
\]
Its risk is
\[
r_h(\delta_\varepsilon)
=1-2\varepsilon A_h+\varepsilon^2 B_h,
\]
where
\[
A_h=\mathbb E_h[(X-h)g(X)],\qquad
B_h=\mathbb E_h[g(X)^2].
\]
Pairing \(x\) and \(-x\),
\[
A_h=\int_a^b x\{\phi(x-h)+\phi(x+h)\}
\{x-h\tanh(hx)\}\,dx.
\]
For \(h\ge0\), \(h\tanh(hx)\) increases with \(h\). Hence, simultaneously for \(|h|\le H\),
\[
A_h\ge A_*:=2\eta a(b-a)\phi(b+H)>0,\qquad B_h\le b^2.
\]
Take \(\varepsilon=\min\{1,A_*/b^2\}\). Then
\[
\sup_{|h|\le H} r_h(\delta_\varepsilon)
\le1-\varepsilon A_*<1.                                     \tag{4.2}
\]
Theorem L implements this improvement with two score values from the observed labels.

For \(H\le1\), \(\tanh(Hc)< Hc\) gives the strict inequality in (4.1) (with \(H=0\) immediate). For \(H>1\), the function \(H\tanh(Hc)-c\) has positive derivative at zero, is strictly concave on \(c>0\), and tends to \(-\infty\). This proves the unique positive-root characterization. In particular \(c_*(H)\sim\sqrt{6(H-1)}\) as \(H\downarrow1\), by the Taylor expansion of \(\tanh\).

#### 4.3 An explicit uniform numerical constant requiring no numerical optimization

Set \(H=1/2,c=1\), and use
\[
\delta(x)=
\begin{cases}
x/4,&|x|\le1,\\
x,&|x|>1.
\end{cases}
\]
Here \(g(x)=x1_{\{|x|\le1\}}\), \(\varepsilon=3/4\). Since
\(h\tanh(hx)\le h^2x\le x/4\) for \(x\ge0\),
\[
A_h\ge\frac34 B_h.
\]
Also
\[
B_h=\int_0^1x^2\{\phi(x-h)+\phi(x+h)\}\,dx
\ge\frac23\phi(3/2).
\]
Therefore
\[
\sup_{|h|\le1/2}r_h(\delta)
\le1-\frac38\phi(3/2)<0.95144.                               \tag{4.3}
\]
Consequently, if \(m/\sqrt n\to1\), the two-score procedure has
\[
\limsup_n\sup_{|\mu|\le1/(2\sqrt n)}
4n\,\mathbb E_\mu(C-L_\mu)^2
\le 1-\frac38\phi(3/2).
\]
Away from exceptional atoms its target penalty is \(3|S|/(8n)\) when \(|S|< m\); outside use stratification. In particular, the negative endpoint \(S=-m\) is not adjustable, because every partition has zero penalty there. The omitted endpoints and the tiny mismatch between \(m/\sqrt n\) and one affect a vanishing-probability boundary band. Exceptional atoms are assigned the stratified score. This remains a fully \(\mu\)-independent algorithm.

### 5. Relation to one-score strategies

For a single selected partition (even if selection depends on every label), when \(s>0\) the penalty is either zero or at least \(s/n\). When \(s<0\), it is either zero or strictly larger than \(|s|/n\). Thus at \(\mu=0\),
\[
(C_\pi-1/2)^2\ge S^2/(4n^2)
\]
for every sample. This also holds after random selection of one partition, because the squared loss is evaluated after selection. Its risk is at least \(1/(4n)\). Stratification has local risk \(1/(4n)+o(1/n)\) uniformly over every fixed \(|h|\le H\) when \(m/\sqrt n\to c>0\). Hence every such one-score class has local minimax limit one in mean-risk units.

Combining this inherited hard-gap observation with Theorem P gives a genuine convexification separation:

- a single adaptively chosen balanced partition, including random selection of one partition, has local minimax constant \(1/(4n)\);
- a convex combination of two computed CV scores has a strictly smaller constant precisely when \(H\tanh(Hc)< c\);
- if \(H\tanh(Hc)\ge c\), even arbitrary convex mixtures cannot improve that constant.

The distinction concerns averaging scores before loss, not averaging repeated randomized losses. The fixed-\(\mu=0\) interpolation theorem alone does not establish the unknown-mean separation.

### 6. Small physical folds: a simultaneous pointwise lower curve

Suppose \(m=o(\sqrt n)\). For odd \(m\), put \(\lambda_n=\sqrt n/m^2\to\lambda\in[0,\infty)\). For every fixed \(H<\infty\), every admissible strategy obeys, uniformly over \(|h|\le H\),
\[
\liminf \left[
4n\,R_C(h/\sqrt n)-\{1+2\lambda\phi(h)\}\right]\ge0,           \tag{6.1}
\]
where the uniform interpretation is that the negative part of the infimum tends to zero. Stratification attains the limiting curve uniformly. For even \(m\), replace the curve by one. If \(\lambda_n\to\infty\), the corresponding leading statement is
\[
\frac{4n\,R_C(h/\sqrt n)}{\lambda_n}
\ge2\phi(h)-o(1),
\]
uniformly on compact \(h\)-sets, and stratification attains it.

Indeed, outside \(|S|\le m\) the estimator is forced to equal empirical risk. Its scaled baseline contribution tends uniformly to one, because \(m/\sqrt n\to0\), the missing interval has probability tending to zero, and the local fourth moments are uniformly bounded. At the special atom \(a=0\) or \(1\), every convex score is at least \(1/2+1/(2m)\). Since \(m/\sqrt n\to0\), this lies above every target in the compact local family for large \(n\), giving squared error at least
\[
\left(\frac1{2m}+\frac{\sigma(a)h}{2\sqrt n}\right)^2.
\]
The local binomial mass is \(2\phi(h)/\sqrt n\{1+o(1)\}\), uniformly on compact \(h\)-sets. The tail and special atom are disjoint. This proves the lower curve; (2.2)-(2.3) prove attainment.

The earlier project already derived a stratification parity law. The additional content here is that this entire local curve is forced for every adaptive convex mixture when folds are sub-root-\(n\), not merely attained by one proposed method.

---

## Part IV-A. Exact two-classifier geometry with agreement observations

### 1. Setup and statement

Let \(Z_1,\ldots,Z_n\in\{-1,0,1\}\), and write

\[
N=\sum_i\mathbf1\{Z_i\ne0\},\qquad z=n-N,
\qquad S=\sum_iZ_i,\qquad \epsilon=N\bmod2.
\]

Fix positive fold sizes \(a_1,\ldots,a_k\), where \(k\ge2\) and \(\sum_j a_j=n\). Let

\[
r=\#\{j:a_j\text{ is odd}\},\qquad
r_N=\max\{r-z,\epsilon\}.
\]

For a partition with these sizes, let \(V_j\) be the sum of the votes in fold \(j\). The tie rule is \(\sigma(s)=1\) when \(s>0\), and \(\sigma(s)=-1\) when \(s\le0\). Define the nonnegative disagreement penalty by

\[
nD_\pi(s)=
\begin{cases}
\displaystyle\sum_j V_j\mathbf1\{V_j\ge s\},&s>0,\\[3pt]
\displaystyle\sum_j(-V_j)\mathbf1\{V_j< s\},&s\le0.
\end{cases}
\tag{1}
\]

This is the penalty in observation-weighted validation of empirical risk minimization between two fixed binary classifiers. In that model, if \(A_i\) is the average of the two individual losses and the signed loss difference is \(Z_i\), then

\[
C_\pi=\overline A-\frac1{2n}\sum_jV_j\sigma(S-V_j)
=\overline A-\frac{|S|}{2n}+D_\pi.
\tag{2}
\]

The values of the individual \(A_i\)'s do not affect the minimum of \(D_\pi\).

**Theorem Z1 (exact minimum with zero votes).** For every feasible signed total \(s\in\{-N,-N+2,\ldots,N\}\),

\[
\boxed{
D_{\min,a,N}(s)
=\frac{r_N+\epsilon}{2n}\mathbf1\{s=\epsilon\}
+\frac2n\mathbf1\{s=2,\ r=z=0\}.
}
\tag{3}
\]

A minimizing actual partition can be constructed in \(O(n+k)\) time. In particular, there is no restriction on the largest fold. When \(N=0\), (3) equals zero. When \(N=1\), its only nonzero value is \(D_{\min}(1)=1/n\). The exceptional \(s=2\) term can occur only when there are no zero votes and every prescribed fold size is even.

### 2. Exact active-parity spectrum

Write \(b_j\) for the number of nonzero votes in fold \(j\). Thus \(0\le b_j\le a_j\) and \(\sum_jb_j=N\). Empty active folds, \(b_j=0\), are allowed; the actual folds remain positive in size.

**Lemma Z2 (all attainable numbers of odd active folds).** The number
\(t=\#\{j:b_j\text{ is odd}\}\) is attainable if and only if

\[
\boxed{
t\equiv N\pmod2,\qquad
0\le t\le\min(k,N),\qquad
|t-r|\le z.
}
\tag{4}
\]

Consequently the smallest attainable value is exactly \(r_N\).

*Necessity.* The first two restrictions follow by summing the active counts. Removing \(z\) zeros from the capacities \(a_j\) changes at most \(z\) fold parities. More precisely, if \(q_j=a_j-b_j\), then the number of parity mismatches is \(\#\{j:q_j\text{ is odd}\}\le\sum_jq_j=z\), and changing \(r\) odd folds into \(t\) odd folds requires at least \(|t-r|\) mismatches.

*Sufficiency and explicit construction.* Choose a set \(T\) of \(t\) folds that will have odd active counts, maximizing its overlap with the \(r\) folds of odd capacity. Thus the overlap has size \(\min(r,t)\), and exactly \(|r-t|\) capacity parities disagree with the desired active parities. Set

\[
\ell_j=\mathbf1\{j\in T\},\qquad
c_j=\max\{b\le a_j:b\equiv\ell_j\pmod2\}.
\]

Every selected fold has \(c_j\ge1\), and

\[
\sum_j\ell_j=t,\qquad
\sum_jc_j=n-|r-t|\ge N.
\]

Starting from \(b_j=\ell_j\), distribute the remaining \(N-t\) active observations in increments of two, greedily up to each capacity \(c_j\). This is possible because \(N-t\) is even and lies between zero and \(\sum_j(c_j-\ell_j)\). It takes \(O(k)\) arithmetic operations.

The least integer satisfying (4) is \(\max(r-z,\epsilon)\), since \(r-z\equiv N\pmod2\). This proves the last assertion. \(\square\)

The lemma isolates the precise role of zero votes: each one can remove an odd-fold obstruction until the mandatory total parity remains. It also records the upper limit on odd active folds, which is needed for the \(s=2\) construction.

### 3. A signed-total capacity lemma

**Lemma Z3.** Suppose \(b_1,\ldots,b_\ell>0\), \(\ell\ge2\), \(\sum_jb_j=N\), and \(3\le s\le N\), with \(s\equiv N\pmod2\). There are integers \(v_j\) such that

\[
|v_j|\le b_j,\qquad v_j\equiv b_j\pmod2,
\qquad \sum_jv_j=s,\qquad v_j< s\text{ for every }j.
\tag{5}
\]

They can be constructed in \(O(\ell)\) operations. Reflecting every sign gives, for \(s\le-3\), a feasible vector with \(v_j>s\) for every \(j\).

*Proof.* Let \(u_j\) be the largest integer of the same parity as \(b_j\) satisfying \(u_j\le\min(b_j,s-1)\). If there is no truncation, \(\sum_ju_j=N\ge s\). Otherwise some truncated term is at least \(s-2\), and each other term is at least one. Hence \(\sum_ju_j\ge s-1\). Its parity equals \(N\), hence equals \(s\), so in fact \(\sum_ju_j\ge s\).

The feasible intervals \([-b_j,u_j]\), on their respective lattices of step two, have a sum containing every integer of parity \(N\) between \(-N\) and \(\sum_ju_j\). Initialize \(v_j=-b_j\) and add increments of two greedily until the sum is \(s\). Every \(v_j\le u_j< s\), as desired. \(\square\)

### 4. Proof of Theorem Z1

#### Lower bounds

For any active allocation, the number of its odd active folds is \(t\ge r_N\). Since \(V_j\equiv b_j\pmod2\),

\[
\sum_j|V_j|\ge t\ge r_N.
\tag{6}
\]

If \(s=0\), the positive and negative masses are equal, so (1) gives
\(nD_\pi=\tfrac12\sum_j|V_j|\ge r_N/2\).

If \(s=1\), all positive fold sums contribute to (1), so
\(nD_\pi=\tfrac12(1+\sum_j|V_j|)\ge(r_N+1)/2\).

If \(s=2\) and \(r=z=0\), the active counts equal the even prescribed capacities, so all \(V_j\)'s are even. At least one is positive. Every positive one is at least two and contributes to (1); consequently \(nD_\pi\ge2\). In every remaining case, nonnegativity is the claimed lower bound.

#### Attainment at \(s=0,1,-1\)

Use Lemma Z2 with \(t=r_N\). Put \(+1\) in \((t+s)/2\) of the odd active folds and \(-1\) in the others; put zero in the even active folds. This constructs valid fold sums whenever \(s\in\{0,1,-1\}\) is feasible. Formula (1) gives \(t/2\), \((t+1)/2\), and zero, respectively. This includes \(N=0\) and \(N=1\).

#### Attainment at \(s=-2\)

Here \(N\) and \(t=r_N\) are even. If \(t\ge2\), use the same \(\pm1\) construction, now summing to \(-2\). Every fold sum is at least \(-1\), and the penalty is zero. If \(t=0\), some active count is at least two. Put \(-2\) in that fold and zero in every other fold. The threshold in (1) is strict for negative \(s\), so the penalty is again zero.

#### Attainment at \(s=2\)

If \(r=z=0\), every fold has even size at least two; put \(+2\) in one fold and zero in the rest. This attains \(nD=2\).

Otherwise we can select an attainable even value

\[
t=\max(r_N,2).
\tag{7}
\]

Indeed, if \(r_N\ge2\), this is already attainable. If \(r_N=0\), then \(r\le z\). Moreover \(r+z\) is even and positive, so \(r+z\ge2\). Along with \(k\ge2\) and \(N\ge2\), these facts verify every condition in (4) for \(t=2\). Put \(+1\) in \((t+2)/2\) odd active folds, \(-1\) in the remaining odd active folds, and zero elsewhere. Their total is two, every fold sum is strictly below two, and (1) is zero.

#### Attainment at \(|s|\ge3\)

There exists an active allocation with at least two nonempty active folds: reserve one active observation in each of two distinct folds, then greedily allocate the remaining \(N-2\) active observations to the remaining capacities. This is possible since \(k\ge2\), all actual fold sizes are positive, and \(3\le N\le n\). Delete folds having zero active count and use Lemma Z3 for the others. For positive \(s\) every \(V_j< s\); for negative \(s\) every \(V_j>s\). Empty active folds have sum zero and also incur no penalty. Thus (1) is zero.

#### From fold counts to an actual partition

For each fold, set the numbers of positive, negative, and zero votes to

\[
p_j=(b_j+V_j)/2,\qquad
m_j=(b_j-V_j)/2,\qquad
q_j=a_j-b_j.
\]

These are nonnegative integers with the required totals \((N+s)/2\), \((N-s)/2\), and \(z\). Scan the observations once to create the three index lists and distribute them to folds according to these counts. This costs \(O(n+k)\) time. All lower bounds are attained by an actual partition, completing the proof. \(\square\)

### 5. Immediate checks and scope

For fixed \(N\), the prescribed profile permits the empirical score \(\overline A-|S|/(2n)\) on **every** feasible vote configuration exactly in the following cases:

- \(N=0\); or
- \(N\ge2\) is even, \(z\ge r\), and \(z>0\).

For odd \(N\), the configuration with total \(S=1\) always has a positive unavoidable penalty. For even \(N\ge2\), if \(z< r\), the total-zero configuration has a positive unavoidable penalty; if \(z=r=0\), the total-two configuration has the extra parity obstruction. These observations prove the criterion directly from (3).

The formula does not require independence, a known bias, or probabilistic stratification. It is a deterministic optimization conditional on the realized vote vector. Its transfer to a statistical risk theorem requires separately accounting for both the random active count \(N\) and, for two general classifiers, the empirical common-loss component \(\overline A\).

---

## Part IV-B. Uniform risk of two classifiers with equal population risks

### 1. Model, procedure, and main conclusions

Fix two binary classifiers before collecting the observations. For observation \(i\), let their zero-one losses be \((\ell_{0i},\ell_{1i})\), and set

\[
Z_i=\ell_{0i}-\ell_{1i}\in\{-1,0,1\},
\qquad A_i=(\ell_{0i}+\ell_{1i})/2.
\]

The independent loss pairs have distribution

\[
\begin{array}{c|cccc}
(\ell_0,\ell_1)&(1,0)&(0,1)&(1,1)&(0,0)\\ \hline
\Pr& q/2&q/2&u&1-q-u.
\end{array}
\tag{1}
\]

Here \(q\) is the probability that the classifiers disagree, and \(u\) is their common-error probability. Fix \(0<\varepsilon<1/2\), and allow

\[
q\in[\varepsilon,1-\varepsilon],\qquad 0\le u\le1-q.
\tag{2}
\]

Their common population risk is

\[
a=\mathbb E A_i=u+q/2.
\]

Empirical risk minimization selects the classifier according to the sign of \(S=\sum_iZ_i\), with the fixed convention \(\sigma(s)=1\) for \(s>0\), \(-1\) otherwise. Its population risk is exactly \(a\), including ties. Write

\[
T=\sum_iA_i,\quad N=\sum_i\mathbf 1\{Z_i\ne0\},\quad
e_m=m\bmod2.
\]

Fix arbitrary positive fold sizes \(\boldsymbol\ell=(\ell_1,\ldots,\ell_k)\), summing to \(n\), with \(k\ge2\). Thus the theorem includes the requested \(k\ge3\) setting and permits arbitrarily unequal folds. The score weights validation losses by observations, so a fold of size \(\ell_j\) receives weight \(\ell_j/n\). If \(V_j\) is its signed loss total, then

\[
C_\pi=\frac Tn-\frac1{2n}\sum_jV_j\sigma(S-V_j)
=\frac Tn-\frac{|S|}{2n}+D_\pi,
\qquad D_\pi\ge0.
\tag{3}
\]

Partitions may depend on all observed losses. Let \(C_*\) denote a score from an actual partition minimizing \(D_\pi\) for the realized sample. The combinatorial theorem supplies an \(O(n+k)\) construction. It uses no unknown population parameter.

Only the number of odd prescribed fold sizes enters the risk:

\[
r=\#\{j:\ell_j\text{ is odd}\},\qquad
\rho_n=r/n,\qquad t=q+\rho_n-1,
\qquad t_+=\max(t,0).
\tag{4}
\]

#### Theorem 1. Uniform risk expansion

There is a finite constant \(K_\varepsilon\), independent of \(n\), the entire fold-size profile, \(q\), and \(u\), such that

\[
\boxed{
\left|\mathbb E(C_*-a)^2
-\frac{a(1-a)}n
-\frac{t_+^2}{2\sqrt{2\pi q n}}\right|
\le K_\varepsilon n^{-3/2}.
}
\tag{5}
\]

In particular this implies the proposed uniform little-oh expansion with denominator \(n^{-1}+t_+^2n^{-1/2}\), with a stronger absolute remainder. The result accounts for the covariance between common loss and the absolute empirical margin; it does not replace the random disagreement count by its expectation without controlling the error.

#### Theorem 2. Sharpness over all convex mixtures when the extra error dominates

Let \(C\) be any convex combination of scores using the same prescribed fold-size profile. Its partitions, weights, and auxiliary randomization may depend arbitrarily on the complete observed sample. Define

\[
B=T/n-a-|S|/(2n),\qquad D_*=\min_\pi D_\pi.
\]

The following finite-sample bound always holds:

\[
\boxed{
\mathbb E(C-a)^2
\ge
\left(\sqrt{\mathbb E D_*^2}
-\sqrt{\mathbb E B^2}\right)_+^2.
}
\tag{6}
\]

Consequently, along every sequence satisfying (2) and

\[
t_+n^{1/4}\longrightarrow\infty,
\tag{7}
\]

every such convex mixture satisfies

\[
\mathbb E(C-a)^2
\ge (1-o(1))\frac{t_+^2}{2\sqrt{2\pi q n}},
\tag{8}
\]

and the actual partition defining \(C_*\) attains equality to first order. This proves an obstruction for the entire data-dependent convex class precisely in the excess-dominated regime. It does not identify that class's best achievable \(n^{-1}\) constant at or below the transition.

#### Consequences and interpretation

An agreement observation has \(Z_i=0\). It can change the active parity of a fold without changing that fold's vote. The exact optimization shows that the remaining odd-fold obstruction is essentially \((r-(n-N))_+\). Thus its population-scale threshold is

\[
q_c=1-\rho_n.
\tag{9}
\]

For \(t_+n^{1/4}\to0\), the score has risk \(a(1-a)/n+o(n^{-1})\). If \(t_n n^{1/4}\to\gamma\), \(q_n\to q_0\), and \(a_n\to a_0\), then

\[
n\mathbb E(C_*-a_n)^2
\longrightarrow a_0(1-a_0)
+\frac{(\gamma_+)^2}{2\sqrt{2\pi q_0}}.
\tag{10}
\]

The geometric threshold therefore has a statistical transition on the \(n^{-1/4}\) scale above it. For positive excess much larger than \(n^{-1/4}\), the second term of (5) dominates and cannot be removed by score averaging, even with fully data-dependent weights.

This is a change in model and mechanism: \(q\) controls the random availability of zero votes, while \(u\) changes the common-error process. The leading extra error depends on \(q\) and \(\rho_n\); the usual \(n^{-1}\) term depends on \(a\). The unrandomized minimum-penalty rule automatically uses the realized agreements and needs neither \(q\) nor \(u\).

### 2. Exact combinatorial and probabilistic reductions

The zero-vote profile theorem gives

\[
r_m=\max\{r-(n-m),e_m\},\qquad H_m=r_m+e_m,
\]

\[
D_*=D_0+D_E,
\quad
D_0=\frac{H_N}{2n}\mathbf1\{S=e_N\},
\quad
D_E=\frac2n\mathbf1\{S=2,r=0,N=n\}.
\tag{11}
\]

The two terms have disjoint support. The expression includes \(N=0\), where \(H_0=0\), and all extreme loss configurations. Since \(r\equiv n\pmod2\),

\[
d=n-r\ge0\text{ is even},\quad
K_m=m-d\equiv e_m\pmod2.
\]

Consequently,

\[
0\le H_m-(m-d)_+\le2,\qquad H_m\le m+2,
\qquad |H_{m+1}-H_m|\le2.
\tag{12}
\]

Conditional on \(N=m\), the \(m\) nonzero votes are independent fair signs. The number \(J\) of common errors among the remaining \(n-m\) observations is independent of these signs and is binomial with parameter

\[
v=\frac{u}{1-q}\in[0,1].
\]

Thus

\[
N\sim\operatorname{Bin}(n,q),\qquad T=N/2+J,
\]

\[
\mathbb E[T-na\mid N,S]=b(N-nq),\qquad
\operatorname{Var}(T\mid N,S)=(n-N)v(1-v),
\quad b=1/2-v\in[-1/2,1/2].
\tag{13}
\]

The independence statement follows directly by factoring the four-category multinomial probabilities in (1). It also follows by first sampling the disagreement indicators, then fair signs on disagreements and Bernoulli common errors on agreements.

Let \(W_m\) denote a simple symmetric random walk of length \(m\), including \(W_0=0\), and put

\[
p_m=\Pr(W_m=e_m),\qquad g_m=\mathbb E|W_m|.
\tag{14}
\]

We use the following elementary estimates with absolute constants:

\[
p_m\le C(m+1)^{-1/2},\qquad
|p_{m+1}-p_m|\le C(m+1)^{-3/2},
\tag{15}
\]

\[
p_m=\sqrt{2/\pi}\,m^{-1/2}+O(m^{-3/2})\quad(m\ge1).
\tag{16}
\]

For completeness, \(p_0=1\),

\[
p_{2j}=2^{-2j}{2j\choose j},\qquad
p_{2j+1}=\frac{2j+1}{2j+2}p_{2j},\qquad
p_{2j+2}=p_{2j+1}.
\]

The central-binomial estimate from Stirling's formula proves (16) and the first estimate of (15). These exact recurrences prove the difference bound, including \(m=0\).

Two binomial facts will be used repeatedly. If \(M\sim\operatorname{Bin}(n-1,q)\), then for any function \(f\) on \(\{0,\ldots,n\}\),

\[
\mathbb E[(N-nq)f(N)]
=nq(1-q)\mathbb E[f(M+1)-f(M)].
\tag{17}
\]

This follows from \(\mathbb E[Nf(N)]=nq\mathbb Ef(M+1)\) and the mixture identity \(\mathbb Ef(N)=q\mathbb Ef(M+1)+(1-q)\mathbb Ef(M)\). Also, uniformly under (2),

\[
\mathbb E(M+1)^{-1/2}=O_\varepsilon(n^{-1/2}),
\qquad
\Pr(N< nq/2)\le e^{-nq/8}.
\tag{18}
\]

The first follows by splitting at \(M=(n-1)q/2\), applying the binomial lower-tail bound to the lower part, and bounding the integrand by \(C_\varepsilon n^{-1/2}\) on the upper part. Finitely many small \(n\) are absorbed into the constant.

### 3. Exact baseline second moment

Write \(U=T-na\), so \(B=U/n-|S|/(2n)\). Direct calculation gives

\[
\operatorname{Var}(A_i)=q/4+u-a^2,
\qquad \mathbb ES^2=nq,
\]

\[
\mathbb E B^2
=\frac{a(1-a)}n
-\frac b{n^2}\mathbb E[(N-nq)g_N].
\tag{19}
\]

The identity

\[
g_{m+1}-g_m=\Pr(W_m=0)
\tag{20}
\]

follows by conditioning on \(W_m\): the average of \(|x-1|\) and \(|x+1|\) is \(|x|+\mathbf1\{x=0\}\). Apply (17) to \(g\), and define

\[
\lambda_{n-1}(q)=\Pr(Z_1+\cdots+Z_{n-1}=0)
=\mathbb E\Pr(W_M=0).
\]

Then (19) becomes the exact identity

\[
\boxed{
\mathbb E B^2
=\frac{a(1-a)}n
-\frac{bq(1-q)}n\lambda_{n-1}(q).
}
\tag{21}
\]

Equations (15) and (18) give \(\lambda_{n-1}(q)=O_\varepsilon(n^{-1/2})\). Hence

\[
\mathbb E B^2=\frac{a(1-a)}n+O_\varepsilon(n^{-3/2}).
\tag{22}
\]

This calculation includes the nonzero covariance between \(T\) and \(|S|\). Dropping that covariance without a bound would not establish the uniform result.

### 4. The penalty second moment, uniformly through the threshold

From (11),

\[
\mathbb E D_0^2=\frac1{4n^2}\mathbb E[p_NH_N^2].
\tag{23}
\]

We prove

\[
\mathbb E[p_NH_N^2]
=\sqrt{2/\pi}\,\frac{(nq-d)_+^2}{\sqrt{nq}}
+O_\varepsilon(\sqrt n).
\tag{24}
\]

First replace \(H_N^2\) by \((N-d)_+^2\). By (12), their difference is nonnegative and at most \(4(N-d)_++4\). Multiplying by the first bound in (15), then averaging, produces an error bounded by \(C\mathbb E\sqrt{N+1}=O(\sqrt n)\).

For \(N\ge1\), replace \(p_N\) by \(\sqrt{2/\pi}/\sqrt N\). Equation (16) bounds the resulting error by

\[
C\mathbb E[\mathbf1\{N\ge1\}N^{-3/2}(N-d)_+^2]
\le C\mathbb E\sqrt N=O(\sqrt n).
\]

At \(N=0\), both the original term and \((N-d)_+^2\) vanish. It remains to average

\[
f_d(x)=\frac{(x-d)_+^2}{\sqrt x}\ (x>0),\qquad f_d(0)=0.
\tag{25}
\]

This function is continuously differentiable at \(x=d>0\). On its active region \(x>d\),

\[
f_d''(x)=\frac3{4\sqrt x}
+\frac d{2x^{3/2}}+\frac{3d^2}{4x^{5/2}}
\le\frac2{\sqrt x};
\tag{26}
\]

on \(0< x< d\) it is zero. Its first derivative is therefore Lipschitz with constant \(C_\varepsilon/\sqrt n\) on \([nq/2,n]\), including intervals crossing \(d\). Taylor's formula around \(x_0=nq\) gives, when \(N\ge nq/2\),

\[
|f_d(N)-f_d(nq)-f_d'(nq)(N-nq)|
\le C_\varepsilon n^{-1/2}(N-nq)^2.
\tag{27}
\]

On the complement the left side is at most \(C n^{3/2}\), since \(0\le f_d(x)\le x^{3/2}\) and \(0\le f_d'(nq)\le(3/2)\sqrt n\). Use (18), \(\mathbb E(N-nq)=0\), and \(\mathbb E(N-nq)^2=nq(1-q)\) to obtain

\[
\mathbb Ef_d(N)=f_d(nq)+O_\varepsilon(\sqrt n).
\tag{28}
\]

Crucially, the derivative bound is uniform over every \(d\in[0,n]\), so this reasoning remains valid when the threshold lies inside the central binomial fluctuations. It proves (24). Because \(nq-d=nt\), (23) yields

\[
\mathbb E D_0^2
=\frac{t_+^2}{2\sqrt{2\pi qn}}
+O_\varepsilon(n^{-3/2}).
\tag{29}
\]

The exceptional term in (11) has probability at most \(q^n\le(1-\varepsilon)^n\) and magnitude \(2/n\). Its support is disjoint from that of \(D_0\). Therefore

\[
\boxed{
\mathbb E D_*^2
=\frac{t_+^2}{2\sqrt{2\pi qn}}
+O_\varepsilon(n^{-3/2}).
}
\tag{30}
\]

### 5. The cross term is uniformly smaller

Condition on \(N\) and use (13). Since \(|S|=e_N\) on the support of \(D_0\),

\[
2\mathbb E[BD_0]
=\frac b{n^2}\mathbb E[(N-nq)H_Np_N]
-\frac1{2n^2}\mathbb E[e_NH_Np_N].
\tag{31}
\]

Put \(F_m=H_mp_m\). From (12) and (15),

\[
|F_{m+1}-F_m|
\le |H_{m+1}-H_m|p_{m+1}
+H_m|p_{m+1}-p_m|
\le C(m+1)^{-1/2}.
\tag{32}
\]

Apply the exact binomial identity (17), followed by (18), to get

\[
|\mathbb E[(N-nq)F_N]|
\le Cnq(1-q)\mathbb E(M+1)^{-1/2}
=O_\varepsilon(\sqrt n).
\tag{33}
\]

Also \(\mathbb E[e_NH_Np_N]\le C\mathbb E\sqrt{N+1}=O(\sqrt n)\). Since \(|b|\le1/2\),

\[
2\mathbb E[BD_0]=O_\varepsilon(n^{-3/2}).
\tag{34}
\]

The exceptional \(D_E\) contributes exponentially little, because \(|B|\le1\). Combining (22), (30), and (34) proves Theorem 1.

For exact computation, the cancellations in (31) can also be retained. The full finite-sample identity is

\[
\begin{aligned}
\mathbb E(C_*-a)^2
={}&\frac{a(1-a)}n
-\frac{bq(1-q)}n\lambda_{n-1}(q)\\
&+\frac1{4n^2}\mathbb E\!\left[p_N(r_N^2-e_N)\right]
+\frac b{n^2}\mathbb E\!\left[(N-nq)H_Np_N\right]\\
&+\mathbf1\{r=0\}\frac{4(1/2-a)}n
\,q^n\Pr(W_n=2).
\end{aligned}
\tag{35}
\]

Indeed \(H_N^2-2e_NH_N=r_N^2-e_N\). On the exceptional event \(r=0,N=n,S=2\), one has \(T=n/2\) and \(B=1/2-a-1/n\), so adding \(D_E=2/n\) changes the squared error by exactly \(4(1/2-a)/n\). This proves the last line, including its sign. Formula (35) shows that the complete finite-sample risk, not merely its expansion, depends on the prescribed profile only through \(r\).

### 6. Proof of the universal convex-mixture obstruction

For every realized sample and every partition with the profile, \(D_\pi\ge D_*\). Convex mixtures preserve this inequality, regardless of how their partitions and weights were chosen. Thus

\[
(C-a)_+\ge(B+D_*)_+.
\]

Furthermore \(D_*\le(B+D_*)_++|B|\) pointwise. The triangle inequality in \(L^2\) implies

\[
\sqrt{\mathbb E(C-a)^2}
\ge\|(B+D_*)_+\|_2
\ge\|D_*\|_2-\|B\|_2.
\]

Taking the positive part proves (6). This argument still applies if an oracle used knowledge of \(a,q,u\) in choosing the convex weights: it is a pointwise constraint imposed by the fixed profile.

Let

\[
Q_n=\frac{t_+^2}{2\sqrt{2\pi qn}}.
\]

Under (7), \(nQ_n\to\infty\). Equations (22) and (30) give \(\mathbb E B^2=O_\varepsilon(n^{-1})=o(Q_n)\) and \(\mathbb E D_*^2\sim Q_n\). Substitution in (6) proves (8). Theorem 1 gives \(\mathbb E(C_*-a)^2\sim Q_n\), proving sharpness.

At scales with \(nQ_n=O(1)\), the bound (6) need not recover the leading \(n^{-1}\) constant. An analysis of attainable score intervals and estimation of the common-risk component would be needed to characterize the entire convex class there. That question is left open by this document.

---

## Part V. Preserved label-independent repeated-CV theorem

This part retains the complete original label-independent mathematical argument. Its section references, numbered bibliography, restrictions, and diagnostic paths are local to this part; its scope limitations do not restrict the different adaptive classes in Parts I--IV. The previously recorded diagnostics refer to the original accompanying implementation.

### 2. Model and principal results

#### Definition 2.1. Labels, learner, and target

Let \(k\ge2\) and \(m\ge1\) be integers and put \(n=km\). Let \(Y_1,\ldots,Y_n\) be independent with values in \(\{-1,+1\}\) and
\[
\Pr_\mu(Y_i=+1)=p=\frac{1+\mu}{2},\qquad -1<\mu<1.
\]
Let \(S=\sum_iY_i\), and define the tie convention
\[
\sigma(s)=
\begin{cases}
1,&s>0,\\
-1,&s\le0.
\end{cases}
\]
The full-sample learner predicts \(\sigma(S)\). Its conditional population risk is the random variable
\[
L_\mu(S)=\frac12-\frac{\mu\sigma(S)}2.
\tag{2.1}
\]
The randomness in this target is retained in every squared error below.

A balanced partition \(\pi=(I_1,\ldots,I_k)\) has disjoint blocks of size \(m\) covering \(\{1,\ldots,n\}\). Put \(V_j=\sum_{i\in I_j}Y_i\). Its cross-validation estimate is
\[
C_\pi=\frac12-\frac1{2n}\sum_{j=1}^kV_j\sigma(S-V_j).
\tag{2.2}
\]
Let \(\mathcal P_{n,m}\) be the finite set of balanced partitions. An allowed mixture has the form
\[
C_W=\sum_{\pi\in\mathcal P_{n,m}}W_\pi C_\pi,\qquad
W_\pi\ge0,\qquad \sum_\pi W_\pi=1,
\tag{2.3}
\]
where the entire random vector \(W\) is independent of the labels. There is no requirement that the selected partitions be independent or individually uniform. A countable list of repetitions is equivalent to (2.3) after collecting equal partitions.

Write
\[
R_W(n,m,\mu)=\mathbb E_\mu[(C_W-L_\mu(S))^2].
\]
Uniform averaging over all partitions is denoted by \(C_*\), with risk \(R_*\). It is also exhaustive leave-\(m\)-out cross-validation: each held-out subset has the same multiplicity in the partition average.

#### Theorem 2.2. Uniform sharp law

For every fixed \(C>0\), as integers \(k,m\to\infty\) and \(n=km\),
\[
\sup_{\substack{n\mu^2\le C\log k\\W\ \text{as in }(2.3)}}
\left|
\frac{R_W(n,m,\mu)}
{\,1/(4n)+\exp(-n\mu^2/2)/(2\sqrt2\,\pi\sqrt{nm})\,}-1
\right|\longrightarrow0.
\tag{2.4}
\]
There is no extra relation between \(m\) and \(\log k\). The assertion includes every parity class and the tie rule in Definition 2.1.

Moreover, uniformly on this margin set, for all sufficiently large \(k,m\),
\[
0\le R_W-R_*\le \frac{K_C}{n\sqrt k}
\tag{2.5}
\]
for a constant \(K_C\) independent of the mixture.

The proof of (2.4) is completed in Section 6. The result compares the full risks, not just their variances.

#### Corollary 2.3. The transition window

Put \(a_n=n\mu_n^2-\log k_n\), subject to the assumptions of Theorem 2.2. If \(a_n\to a\in\mathbb R\), then uniformly over allowed mixtures,
\[
nR_W\longrightarrow\frac14+
\frac{e^{-a/2}}{2\sqrt2\,\pi}.
\tag{2.6}
\]
If \(a_n\to+\infty\), then \(R_W\sim1/(4n)\). If \(a_n\to-\infty\), the second term in (2.4) dominates. In the original Bernoulli parameter, the transition is
\[
n(p-\tfrac12)^2=\tfrac14\log k+O(1).
\tag{2.7}
\]
The statement \(a_n\to+\infty\) is restricted to the displayed moving-margin band; it is not a theorem about arbitrary remote alternatives.

#### Theorem 2.4. Weak limits miss the dominant moments

Suppose \(k,m\to\infty\) and \(\sqrt n\,\mu_n\to b\in\mathbb R\). For every sequence of allowed mixtures,
\[
\sqrt n\,(C_W-L_{\mu_n}(S))
\Longrightarrow
-\frac12Z\,\operatorname{sign}(Z+b),
\qquad Z\sim N(0,1).
\tag{2.8}
\]
The value of the sign at zero does not matter in this limit. Nevertheless,
\[
\sqrt n\,\mathbb E_{\mu_n}(C_W-L_{\mu_n}(S))\to0,
\tag{2.9}
\]
whereas the mean of the limit in (2.8) is \(-\phi(b)<0\), with
\(\phi(u)=(2\pi)^{-1/2}e^{-u^2/2}\). Also
\[
nR_W\sim\frac{e^{-b^2/2}\sqrt k}{2\sqrt2\,\pi}\to\infty.
\tag{2.10}
\]
The sequence is not uniformly integrable even in first moment. In particular, for fair labels the weak limit is \(-|Z|/2\), although every unscaled CV error has mean zero.

#### Corollary 2.5. Exact binary ERM on a one-point experiment

Let a binary hypothesis class contain two functions disagreeing at a point \(x_0\), and let the input distribution be supported on \(x_0\), with label mean \(\mu\). Any exact empirical risk minimizer predicts the sample majority at \(x_0\) away from ties. Allow arbitrary tie-breaking, including independent internal randomness. The uniform law (2.4), and hence (2.6), still holds for its allowed-mixture CV error against its own full-sample conditional risk.

In particular, the supremum over data distributions of the allowed-mixture CV MSE for every such ERM is at least
\[
(1+o(1))\frac{\sqrt k}{2\sqrt2\,\pi n}
\]
along growing \(k,m\). This is a limitation of this class of CV estimators. It is not a lower bound for arbitrary risk estimation procedures.

### 3. Finite identities and a sufficient conditioning statistic

#### Lemma 3.1. Error decomposition

The empirical risk of the full-sample majority is
\[
C_{\mathrm{emp}}=\frac12-\frac{|S|}{2n}.
\]
Define
\[
B=-\frac{\sigma(S)}2(S/n-\mu),\qquad
D_\pi=\frac1{2n}\sum_jV_j\{\sigma(S)-\sigma(S-V_j)\}.
\tag{3.1}
\]
Then
\[
C_\pi-L_\mu(S)=B+D_\pi,\qquad D_\pi\ge0,
\quad
\mathbb E_\mu B^2=\frac{1-\mu^2}{4n}.
\tag{3.2}
\]
For a fixed total \(s\), put
\[
d_s(v)=
\begin{cases}
v\,1_{\{v\ge s\}},&s>0,\\
-v\,1_{\{v< s\}},&s\le0.
\end{cases}
\]
Then \(D_\pi=(km)^{-1}\sum_jd_S(V_j)\).

**Proof.** Subtract (2.1) from (2.2), adding and subtracting \(\sigma(S)S/(2n)\). If a positive full-sample majority changes sign after removal, the removed sum is positive and at least \(S\). If a nonpositive full-sample majority changes sign, the removed sum is negative and strictly below \(S\). These are exactly the two branches of \(d_s\), including ties. Finally \(\sigma(S)^2=1\), even at zero, so \(\mathbb E B^2=\operatorname{Var}(S/n)/4\). \(\square\)

In particular the empirical-risk estimator has exactly \((1-\mu^2)/(4n)\) MSE for every \(n,\mu\). This control shows why the preceding lower bound must not be interpreted as a general impossibility of estimating risk.

#### Lemma 3.2. Common conditional mean

Given \(S=s\), the label vector is uniform among sign vectors with that total. Thus
\[
g_{n,m}(s):=\mathbb E_\mu[D_\pi\mid S=s]
=\frac1m\mathbb E[d_s(V)\mid S=s]
\tag{3.3}
\]
is independent of \(\mu\) and of the fixed partition \(\pi\). For every allowed \(W\),
\[
\mathbb E[D_W\mid S,W]=g_{n,m}(S),
\qquad D_W=\sum_\pi W_\pi D_\pi.
\tag{3.4}
\]
Complete averaging satisfies \(D_*=g_{n,m}(S)\) for each sample.

**Proof.** Every sign placement with \(t=(n+s)/2\) positives has probability \(p^t(1-p)^{n-t}\). Conditioning removes this common factor. Each fold is consequently a uniformly chosen size-\(m\) subset. Independence of \(W\) and the labels preserves the conditional law after \(W\) is given. Under complete averaging each subset occurs equally often, proving the last assertion. \(\square\)

#### Lemma 3.3. Exact boundary formula

Let \(N=n-m\), \(\varepsilon=N\bmod2\), and
\[
q_a(x)=2^{-a}\binom a{(a+x)/2},
\]
with value zero if the lower index is invalid. For feasible \(s\equiv n\pmod2\), put
\[
t=(n+s)/2,\qquad r=(m+s+\varepsilon)/2,
\]
\[
h_j=\frac{\binom tj\binom{n-t}{m-j}}{\binom nm}.
\]
These are the conditional probabilities for the number \(J=(m+V)/2\) of positive labels in one fold. Define
\[
\tau_s=
\begin{cases}
\Pr(V\ge s\mid S=s),&s>0,\\
\Pr(V< s\mid S=s),&s\le0.
\end{cases}
\]
Then, with zero-mass conventions at the boundaries,
\[
g_{n,m}(s)
=\frac{|s|}{n}\tau_s+
\frac{(m+s+\varepsilon)(N+\varepsilon)}{2mn}h_r,
\qquad
h_r=\frac{q_m(s+\varepsilon)q_N(-\varepsilon)}{q_n(s)}.
\tag{3.5}
\]

**Proof.** Put \(\lambda_j=(t-j)(m-j)\) and \(\nu_j=j(n-t-m+j)\). The adjacent-mass relation
\[
\lambda_jh_j=\nu_{j+1}h_{j+1},
\qquad \nu_j-\lambda_j=nj-tm
\]
gives by telescoping
\[
\mathbb E[(J-mt/n)1_{\{J\ge r\}}\mid S=s]=\frac{\nu_rh_r}{n},
\]
and the corresponding expression with \(J< r\) is its negative. This remains true outside or at the endpoints of the support: the missing masses are zero and the boundary products vanish. Since \(\mathbb E[V\mid S=s]=ms/n\) and
\[
\nu_r=(m+s+\varepsilon)(N+\varepsilon)/4,
\]
substitution into (3.3) proves the first identity. The event \(J=r\) is \(V=s+\varepsilon\); its complement sum is \(-\varepsilon\). Computing this conditional probability under fair independent labels proves the second identity. \(\square\)

### 4. Local profile and an integrable envelope

#### Lemma 4.1. Binomial local estimates

For each fixed \(M<\infty\), uniformly over feasible \(|x|\le M\sqrt a\),
\[
q_a(x)=\frac2{\sqrt a}\phi(x/\sqrt a)\{1+O_M(a^{-1})\}.
\tag{4.1}
\]
Also \(\sup_xq_a(x)\le K/\sqrt a\) for \(a\ge1\). More generally, for sign sums of length \(a\) with mean \(\mu\in[-1/2,1/2]\), their largest atom is at most \(K/\sqrt a\).

**Proof.** The standard Stirling factorial estimate, with logarithmic remainder bounded by \(1/(12j)\), gives the exponential factor
\[
-a I(x/a),\quad
I(z)=\tfrac12[(1+z)\log(1+z)+(1-z)\log(1-z)]
=z^2/2+O(z^4)
\]
and the prefactor \(\sqrt{2/(\pi a)}(1-x^2/a^2)^{-1/2}\). Both relative errors are \(O_M(a^{-1})\) on the asserted window. The fair-label global bound follows from unimodality and the central estimate, increasing the constant for small \(a\). For the biased binomial, the maximum is attained at a mode within distance one of \(ap\), where \(p=(1+\mu)/2\). Stirling at that mode gives at most a constant times \([ap(1-p)]^{-1/2}\); \(p\in[1/4,3/4]\) makes this uniform. Finitely many small \(a\) are again absorbed into the constant. \(\square\)

#### Lemma 4.2. Compact-window profile

As \(k,m\to\infty\), for every fixed \(M\),
\[
g_{n,m}(s)
=m^{-1/2}\{\phi(s/\sqrt m)+o(1)\}
\tag{4.2}
\]
uniformly on feasible \(|s|\le M\sqrt m\).

**Proof.** Since \(m/n=1/k\to0\), (4.1) gives
\[
\frac{q_N(-\varepsilon)}{q_n(s)}=1+o(1),
\qquad
h_r=\frac2{\sqrt m}\phi(s/\sqrt m)\{1+o(1)\}.
\]
The coefficient of \(h_r\) in (3.5) tends uniformly to \(1/2\). The other term lies between zero and \(M/(k\sqrt m)\). The shift by \(\varepsilon\in\{0,1\}\) is \(o(1)\) in the normal coordinate. This proves the claim, without any restriction on \(m/\log k\). \(\square\)

#### Lemma 4.3. Global envelope

For \(k\ge2,m\ge1\), all feasible totals satisfy
\[
0\le g_{n,m}(s)\le m^{-1/2}G(s/\sqrt m),
\quad
G(u)=\bigl(|u|+\sqrt{\pi/2}\bigr)e^{-u^2/8}.
\tag{4.3}
\]

**Proof.** Conditional on the total \(s\), reveal the \(m\) labels in the selected fold successively. If the first \(i\) labels sum to \(a_i\), the Doob martingale of the final fold sum is
\[
M_i=\frac{n-m}{n-i}a_i+\frac{m-i}{n-i}s.
\]
Given the first \(i-1\) labels, the range of \(M_i-M_{i-1}\) has length at most \(2(n-m)/(n-i)\le2\), for \(1\le i\le m\). A conditionally centered variable with range length at most two has log moment-generating function at most \(\theta^2/2\). Indeed the second derivative of the log moment-generating function is the tilted variance, bounded by one; integrate twice from zero. Iterating this inequality and optimizing the exponential Markov bound gives
\[
\Pr(\pm(V-ms/n)\ge x\mid S=s)\le e^{-x^2/(2m)},\qquad x\ge0.
\tag{4.4}
\]
Set \(r_0=|s|\). Reflect \(V\) for \(s\le0\). In either case the relevant variable \(W'\) has mean \(r_0/k\), and the truncated first moment in (3.3) is bounded by
\[
r_0e^{-(r_0-r_0/k)^2/(2m)}
+\int_{r_0}^{\infty}e^{-(u-r_0/k)^2/(2m)}\,du.
\]
The strict threshold for \(s\le0\) only decreases this bound. For \(a\ge0\),
\[
\int_a^\infty e^{-v^2/(2m)}\,dv
\le \sqrt{\pi m/2}\,e^{-a^2/(2m)};
\]
this follows by differentiating \(e^{a^2/(2m)}\) times the integral, or by comparing \((a+w)^2\) with \(a^2+w^2\). Since \(1-1/k\ge1/2\), division by \(m\) yields (4.3). The same argument covers \(s=0\). \(\square\)

### 5. Moving margins and complete-average risk

Throughout this section \(C>0\) is fixed and \(n\mu^2\le C\log k\).

#### Lemma 5.1. Exact tilt and uniform local mass

For every feasible \(s\),
\[
\Pr_\mu(S=s)=q_n(s)T_\mu e^{\lambda s},
\quad T_\mu=(1-\mu^2)^{n/2},\quad \lambda=\operatorname{arctanh}\mu.
\tag{5.1}
\]
Uniformly in the stated band,
\[
T_\mu=e^{-n\mu^2/2}\{1+o(1)\},\qquad
|\lambda|\sqrt m=o(1).
\tag{5.2}
\]
For fixed \(M\), uniformly on \(|s|\le M\sqrt m\),
\[
\Pr_\mu(S=s)=\frac{2\phi(0)}{\sqrt n}
e^{-n\mu^2/2}\{1+o(1)\}.
\tag{5.3}
\]
Globally,
\[
\Pr_\mu(S=s)\le\frac K{\sqrt n}
e^{-n\mu^2/2}e^{|\lambda||s|}.
\tag{5.4}
\]

**Proof.** Factoring \(p^{(n+s)/2}(1-p)^{(n-s)/2}\) gives (5.1). The logarithmic relative error in replacing \(T_\mu\) is \(O(n\mu^4)\), at most \(O_C((\log k)^2/n)=o(1)\). Also
\[
|\lambda|\sqrt m\le(1+o(1))\sqrt{C\log k/k}=o(1).
\]
Use (4.1) and \(s^2/n=O_M(1/k)\) for (5.3), and the global maximal-atom bound for (5.4). These are relative bounds even when \(e^{-n\mu^2/2}\) is a small power of \(k\). \(\square\)

#### Lemma 5.2. Sharp second moment of the boundary profile

Uniformly over the margin band,
\[
\mathbb E_\mu g_{n,m}(S)^2
\sim A_{n,m,\mu}
:=\frac{e^{-n\mu^2/2}}{2\sqrt2\,\pi\sqrt{nm}}.
\tag{5.5}
\]
In addition,
\[
\mathbb E_\mu g_{n,m}(S)
\le K\frac{e^{-n\mu^2/2}}{\sqrt n},\qquad
\mathbb E_\mu[|S|g_{n,m}(S)]
\le K e^{-n\mu^2/2}\sqrt{m/n}.
\tag{5.6}
\]

**Proof.** Fix \(M\). Applying (4.2) and (5.3) and noting that the lattice spacing of \(u=s/\sqrt m\) is \(2/\sqrt m\),
\[
\begin{split}
\mathbb E_\mu[g(S)^2 1_{\{|S|\le M\sqrt m\}}]
&=(1+o(1))\frac{2\phi(0)e^{-n\mu^2/2}}{m\sqrt n}
\sum_{\substack{s\equiv n\ (2)\\|s|\le M\sqrt m}}\phi(s/\sqrt m)^2\\
&=(1+o(1))\frac{\phi(0)e^{-n\mu^2/2}}{\sqrt{nm}}
\int_{-M}^{M}\phi(u)^2\,du.
\end{split}
\tag{5.7}
\]
Parity translates the mesh by at most one mesh interval and does not alter its Riemann limit.

For the omitted tails, use (4.3) and (5.4). After division by \(e^{-n\mu^2/2}/\sqrt{nm}\), their upper bound is a constant times a mesh Riemann sum of
\[
G(u)^2e^{a_{n,m}|u|}1_{\{|u|>M\}},
\qquad a_{n,m}=|\lambda|\sqrt m=o(1).
\]
For large \(k,m\) this is dominated by an integrable function of the form \(K(1+|u|)^2e^{-u^2/8}\). Bounding lattice sums by integrals of suprema on adjacent intervals makes the tail bound uniform over the parity shift and \(\mu\). Its limit superior tends to zero as \(M\to\infty\). First take the large-\(k,m\) limit at fixed \(M\), then let \(M\to\infty\) in (5.7). The Gaussian integral
\[
\phi(0)\int_{\mathbb R}\phi(u)^2\,du
=\frac1{2\sqrt2\,\pi}
\]
gives (5.5).

The same tail argument with \(G\) and \(|u|G\) instead of \(G^2\) gives (5.6), with the corresponding powers of \(m\). No global normal approximation to biased tails has been assumed. \(\square\)

#### Lemma 5.3. The mixed term is smaller

Uniformly in the same band,
\[
|\mathbb E_\mu[B g_{n,m}(S)]|
\le K A_{n,m,\mu}
\left(\frac1k+|\mu|\sqrt m\right)
=o(A_{n,m,\mu}).
\tag{5.8}
\]

**Proof.** The bound \(|B|\le(|S|/n+|\mu|)/2\), followed by (5.6), gives
\[
|\mathbb E Bg(S)|
\le K e^{-n\mu^2/2}
\left(\frac{\sqrt m}{n\sqrt n}+\frac{|\mu|}{\sqrt n}\right).
\]
Divide by \(A_{n,m,\mu}\). The two resulting factors are \(1/k\) and \(|\mu|\sqrt m\le\sqrt{C\log k/k}\), both tending to zero. In particular, an unproved cancellation of opposite signs is unnecessary. \(\square\)

#### Proposition 5.4. Complete-average asymptotic

The complete-average risk satisfies
\[
R_*=\frac1{4n}+A_{n,m,\mu}
+o(n^{-1}+A_{n,m,\mu})
\tag{5.9}
\]
uniformly in the stated band.

**Proof.** By Lemma 3.2 its error is \(B+g(S)\). Expand its square and apply (3.2), (5.5), and (5.8). The replacement of \((1-\mu^2)/(4n)\) by \(1/(4n)\) has error \(o(n^{-1})\), uniformly. \(\square\)

### 6. Why every allowed partition mixture has the same first term

#### Lemma 6.1. Conditional nonpositive fold covariance

For any fixed partition and any feasible \(s\), if \(i\ne j\), then
\[
\operatorname{Cov}(d_s(V_i),d_s(V_j)\mid S=s)\le0.
\tag{6.1}
\]
Consequently
\[
\operatorname{Var}(D_\pi\mid S=s)
\le\frac{\mathbb E[d_s(V_1)^2\mid S=s]}{k m^2}.
\tag{6.2}
\]

**Proof.** Given \(S=s,V_i=v\), the number of positive labels among the remaining positions decreases when \(v\) increases. Couple uniformly random sets of positive positions by one uniform ordering of those remaining positions and take nested initial subsets. The resulting \(V_j\) is stochastically nonincreasing as a function of \(v\).

When \(s>0\), \(d_s\) is nondecreasing, so
\(v\mapsto\mathbb E[d_s(V_j)\mid V_i=v,S=s]\) is nonincreasing. When \(s\le0\), \(d_s\) is nonincreasing and that conditional expectation is nondecreasing. In both cases their covariance is nonpositive: for independent copies \(X,X'\), twice \(\operatorname{Cov}(f(X),g(X))\) is
\(\mathbb E[(f(X)-f(X'))(g(X)-g(X'))]\), nonpositive for oppositely monotone functions. The law of total covariance proves (6.1). Expand the variance of \((km)^{-1}\sum_jd_s(V_j)\), drop the nonpositive cross terms, and bound each variance by its second moment to get (6.2). This argument supplies the required dependence property directly. \(\square\)

#### Lemma 6.2. Integrated conditional variance

For every fixed \(C>0\), uniformly on \(n\mu^2\le C\log k\) and sufficiently large \(k,m\),
\[
\mathbb E_\mu\operatorname{Var}(D_\pi\mid S)
\le \frac{K_C}{n\sqrt k}.
\tag{6.3}
\]

**Proof.** Let \(V=V_1\) and \(T=S-V\); these are independent sign sums of lengths \(m,N\). If \(d_S(V)>0\), then \(|T|\le|V|\). Indeed for \(S>0\), \(0< S\le V\) implies \(-V< T\le0\); for \(S\le0\), \(V< S\le0\) implies \(0< T\le-V\). Thus, using Lemma 4.1 and the fact that \([-|v|,|v|]\) contains at most \(|v|+1\) points of the appropriate step-two lattice,
\[
\mathbb E d_S(V)^2
\le \frac K{\sqrt n}\mathbb E(|V|^3+V^2).
\tag{6.4}
\]
Here \(N\ge n/2\), and eventually \(|\mu|\le1/2\).

Writing \(V=m\mu+X\), independence and centeredness give \(\mathbb E X^4\le3m^2+16m\). Hölder's inequality bounds \(\mathbb E|X|^3\) by a constant times \(m^{3/2}\). Since \(|\mu|\sqrt m\le\sqrt{C\log k/k}=o(1)\), the deterministic mean adds at most the same order. Hence \(\mathbb E(|V|^3+V^2)\le K_Cm^{3/2}\). Integrate (6.2), insert (6.4), and use \(n=km\):
\[
\frac{K_Cm^{3/2}}{km^2\sqrt n}
=\frac{K_C}{n\sqrt k}.
\]
\(\square\)

#### Proposition 6.3. An exact sandwich for all mixtures

For every admissible \(W\),
\[
R_W-R_*=
\mathbb E\operatorname{Var}(D_W\mid S,W)\ge0.
\tag{6.5}
\]
The upper bound in (2.5) follows uniformly in the moving-margin band.

**Proof.** Conditional on \(S,W\), all component means equal \(g(S)\). Conditional centering removes the cross term against the \(S\)-measurable \(B+g(S)\), proving (6.5). Pointwise convexity gives
\[
\left(\sum_\pi W_\pi(D_\pi-g(S))\right)^2
\le\sum_\pi W_\pi(D_\pi-g(S))^2.
\]
Conditional expectation bounds the variance of the mixture by the corresponding weighted average of single-partition conditional variances. Each has the same bound (6.2), regardless of dependencies between partitions. Integrate and use Lemma 6.2. \(\square\)

**Completion of Theorem 2.2 and Corollary 2.3.** Combine (5.9) with (2.5). The additional term is \(o(n^{-1})\), so it is also \(o(n^{-1}+A)\). This proves (2.4), uniformly over all external mixing laws. Multiply by \(n\) and substitute \(a_n=n\mu^2-\log k\) to obtain all parts of Corollary 2.3. \(\square\)

For independent uniformly randomized repetitions, an exact finite-sample identity further reads
\[
R_{r\,\mathrm{repeats}}=R_*+\frac{R_{\mathrm{one}}-R_*}{r},
\qquad r=1,2,\ldots .
\tag{6.6}
\]
It follows by conditioning on the entire observed sample. This familiar identity explains what ordinary averaging changes; it is not the source of the sharp result. Equations (5.5) and (6.3) identify the two terms' different asymptotic sizes.

### 7. Rare samples, weak convergence, and tie robustness

#### Proof of Theorem 2.4

Set \(Z_n=(S-n\mu_n)/\sqrt n\). Since \(\mu_n\to0\), \(Z_n\Rightarrow Z\sim N(0,1)\). For completeness, its characteristic function is
\[
\left[e^{-it\mu_n/\sqrt n}
\{\cos(t/\sqrt n)+i\mu_n\sin(t/\sqrt n)\}\right]^n,
\]
whose logarithm tends to \(-t^2/2\). The continuity theorem then gives the asserted central limit.

Equation (2.5), equivalently its conditional-variance proof, gives
\[
\sqrt n\{D_W-g(S)\}\to0\quad\text{in }L^2.
\]
Also \(\sqrt n\,g(S)\to0\) in probability. To see this, fix \(a>0\). On \(|S|\ge a\sqrt n\), (4.3) bounds it by
\(\sqrt k\,G(S/\sqrt m)\), whose supremum for \(|S|/\sqrt m\ge a\sqrt k\) tends to zero. On the complement, the limiting probability is at most \(2a/\sqrt{2\pi}\), since \(S/\sqrt n\Rightarrow Z+b\). Let \(a\downarrow0\).

Thus the root-\(n\) CV error differs by \(o_{\Pr}(1)\) from
\[
\sqrt n B=-\tfrac12 Z_n\sigma(Z_n+\sqrt n\mu_n).
\]
The discontinuity set has zero limiting probability. This proves (2.8).

Every held-out observation is independent of its training complement. Therefore \(\mathbb E C_W\) equals the mean population risk of majority trained on \(N=n-m\) independent observations, regardless of \(W\). If \(T_N\) is that training sum,
\[
\mathbb E(C_W-L_\mu(S))
=\frac{\mu}{2}\{\mathbb E\sigma(S)-\mathbb E\sigma(T_N)\}.
\tag{7.1}
\]
The two sign expectations converge to \(2\Phi(b)-1\), where \(\Phi\) is the standard normal distribution function, since \(N/n\to1\). Multiplication by \(\sqrt n\) proves (2.9).

Direct normal integration gives
\[
\mathbb E[-Z\operatorname{sign}(Z+b)/2]=-\phi(b),\qquad
\mathbb E[Z^2\operatorname{sign}(Z+b)^2/4]=1/4.
\]
The mismatch of the means implies failure of uniform integrability. Finally (2.4) with \(n\mu_n^2\to b^2\) gives (2.10). \(\square\)

#### Proposition 7.1. Location of the excess second moment

Under Theorem 2.4, for every fixed \(M>0\),
\[
\Pr_\mu(|S|\le M\sqrt m)
\sim \frac{2M\phi(b)}{\sqrt k},
\tag{7.2}
\]
and uniformly over allowed mixtures,
\[
\frac{\mathbb E_\mu[D_W^2 1_{\{|S|\le M\sqrt m\}}]}
{e^{-n\mu^2/2}/\sqrt{nm}}
\longrightarrow
\phi(0)\int_{-M}^{M}\phi(u)^2\,du.
\tag{7.3}
\]
As \(M\to\infty\), these windows exhaust the leading excess second moment.

**Proof.** Sum (5.3) on the step-two lattice to obtain (7.2). Formula (5.7) proves (7.3) for \(g(S)^2\). Conditional centering shows that the difference for \(D_W^2\), restricted to any \(S\)-measurable event, is nonnegative and no larger than the total variance bound (6.3). That bound divided by \(e^{-n\mu^2/2}/\sqrt{nm}\) is \(O(1/k)\) when \(n\mu^2\to b^2\). The tail conclusion follows from the proof of Lemma 5.2. \(\square\)

The probability in (7.2) tends to zero. On this band, however, the conditional mean excess \(g(S)\) is of order \(m^{-1/2}\), so its root-\(n\) scale is \(\sqrt k\). This precise concentration of moments explains how the weak limit misses the MSE-leading events.

#### Proposition 7.2. Robustness to arbitrary tie-breaking

Replacing the canonical tie rule by any majority-respecting rule at each training sample and at the full sample changes the error by a quantity \(\Delta\) satisfying, uniformly in the band of Theorem 2.2,
\[
\mathbb E_\mu\Delta^2
\le K_C\frac{A_{n,m,\mu}}{\sqrt m}.
\tag{7.4}
\]
Thus the risk ratio in (2.4) still tends to one.

**Proof.** A training tie can alter a fold's validation loss by at most \(|V|/m\), and only when the complement sum \(T\) equals zero. Apply Jensen to the folds and to the partition mixture, and then use independence of \(T,V\):
\[
\mathbb E(\Delta C)^2
\le \left(\frac{1-\mu^2}{m}+\mu^2\right)\Pr_\mu(T=0).
\]
If \(N\) is odd this probability is zero. Otherwise the exact central tilt gives
\[
\Pr_\mu(T=0)=q_N(0)(1-\mu^2)^{N/2}
\le K e^{-n\mu^2/2}/\sqrt n,
\]
because \(m\mu^2=o(1)\) uniformly. The prefactor is \(O(1/m)\). A full-sample tie changes the target risk by at most \(|\mu|1_{\{S=0\}}\), whose squared mean is at most
\(K\mu^2e^{-n\mu^2/2}/\sqrt n\). This is smaller by \(m\mu^2=o(1)\). Combining the two perturbations proves (7.4).

For any square-integrable error \(E\),
\[
|\mathbb E(E+\Delta)^2-\mathbb E E^2|
\le2\sqrt{\mathbb E E^2\,\mathbb E\Delta^2}+\mathbb E\Delta^2.
\]
Since \(R_W\asymp n^{-1}+A\), the relative change is \(O(m^{-1/4})=o(1)\). The bound allows arbitrary randomized choices on tie events; it does not assume that those choices are independent across folds. \(\square\)

**Proof of Corollary 2.5.** At \(x_0\), an empirical risk minimizer must predict the empirical majority whenever the labels are not tied, since both possible predictions are represented in the class. Apply Proposition 7.2 to this experiment, including its full-sample target. For the distribution-free lower bound take \(\mu=0\) and use (2.4). \(\square\)

### 8. Reproducible diagnostics and their limits

Two complementary programs accompany the manuscript. The exact-arithmetic program enumerates small label samples and independently evaluates fold losses, complete held-out-subset averages, and conditional moments. It checks the finite identities, both parity classes, and the covariance sign. The large-sample program evaluates the hypergeometric formula with floating-point binomial probabilities. Neither program is used in the proof of the universal asymptotic.

The following positive-margin diagnostics set \(a=n\mu^2-\log k=0\). The limiting prediction is
\[
1/4+1/(2\sqrt2\,\pi)=0.3625395\ldots.
\]

| \(k\) | \(m\) | \(n R_*\), numerical | Ratio to the asymptotic prediction |
| ---: | ---: | ---: | ---: |
| 20 | 25 | 0.373955 | 1.031487 |
| 80 | 51 | 0.367608 | 1.013980 |
| 320 | 101 | 0.363892 | 1.003729 |
| 1280 | 201 | 0.362748 | 1.000576 |
| 5120 | 401 | 0.362510 | 0.999919 |

The supplied report also contains negative margins, \(a=\pm2\), fair labels, and slowly growing even \(m\). It records the summation range and included mass. These floating-point values are not interval certificates, and their apparent convergence does not prove uniformity. The exact finite checks likewise certify only the enumerated cases. Reproduction commands and environment details are provided outside this mathematical manuscript.

### 9. Interpretation and limitations

The main theorem separates two uses of additional computation. More partitions can reduce the conditional partition contribution; (2.5) quantifies that contribution in this model. They do not alter the leading boundary term generated by the observed sample itself. Moving the population label probability away from one half suppresses that term exponentially, giving the exact logarithmic margin window.

The theorem does not make a universal recommendation for the number of folds. It does not cover model selection, nonbinary labels, features that influence a richer learner, losses other than zero–one loss, label-dependent stratification, data-adaptive partition selection, or nonlinear aggregation. In particular a procedure that deliberately balances labels in each fold is not label-independent and is outside (2.3). Fixed-\(m\) cases such as leave-one-out have separate lattice constants; substituting \(m=1\) into the growing-\(m\) constant is invalid.

The narrow model has a useful contrasting estimator: its empirical risk already has exactly inverse-sample-size MSE. Consequently, failure of repeated CV to remove the floor does not imply that the statistical experiment has that minimax floor. The ERM corollary preserves this distinction.

The provenance claims are bounded by the sources actually checked. We do not claim a worldwide priority certificate, external journal acceptance, or completed formal verification.

### References

1. I. Nachum, R. Urbanke and T. Weinberger. *Minimax Limits of \(k\)-Fold Cross-Validation via Majority*. Proceedings of COLT 2026, PMLR 336:6811–6848. Latest checked author version: arXiv:2605.25859v2, 19 June 2026. [Proceedings](https://proceedings.mlr.press/v336/nachum26a.html); [author full text](https://arxiv.org/html/2605.25859v2).

2. A. Celisse and T. Mary-Huard. *Theoretical Analysis of Cross-Validation for Estimating the Risk of the \(k\)-Nearest Neighbor Classifier*. Journal of Machine Learning Research 19(58):1–54, 2018. [Journal page](https://jmlr.org/papers/v19/15-498.html); [full text](https://jmlr.org/papers/volume19/15-498/15-498.pdf).

3. S. Arlot and M. Lerasle. *Choice of V for V-Fold Cross-Validation in Least-Squares Density Estimation*. Journal of Machine Learning Research 17(208):1–50, 2016. [Full text](https://jmlr.org/papers/volume17/14-296/14-296.pdf).

4. S. Bates, T. Hastie and R. Tibshirani. *Cross-validation: what does it estimate and how well does it do it?* Journal of the American Statistical Association 119(546):1434–1445, 2024; first online 2023. [doi:10.1080/01621459.2023.2197686](https://doi.org/10.1080/01621459.2023.2197686).

5. A. Celisse. *Optimal cross-validation in density estimation with the \(L^2\)-loss*. The Annals of Statistics 42(5):1879–1910, 2014. [doi:10.1214/14-AOS1240](https://doi.org/10.1214/14-AOS1240); [author version](https://arxiv.org/pdf/0811.0802).

6. P. Burman. *A Comparative Study of Ordinary Cross-Validation, v-Fold Cross-Validation and the Repeated Learning-Testing Methods*. Biometrika 76(3):503–514, 1989. [doi:10.1093/biomet/76.3.503](https://doi.org/10.1093/biomet/76.3.503). Bibliography and abstract checked; no proof step in this manuscript depends on its unavailable full text.

7. B. Fava. *Cross-Fitting Under Nonregularity: Normality and Inference via Locality*. arXiv:2610.02944v1, October 2026. [Full text](https://arxiv.org/pdf/2610.02944).

8. R. Kohavi. *A Study of Cross-Validation and Bootstrap for Accuracy Estimation and Model Selection*. IJCAI 1995. [Proceedings entry](https://ijcai.org/proceedings/1995/147).

9. M. Austern and W. Zhou. *Asymptotics of cross-validation*. Annales de l'Institut Henri Poincaré, Probabilités et Statistiques 61(4):2804–2865, 2025. [doi:10.1214/24-AIHP1488](https://doi.org/10.1214/24-AIHP1488); [earlier author version](https://arxiv.org/pdf/2001.11111). The journal identity is distinct from The Annals of Statistics.

---

## Part VI. Preserved earlier adaptive benchmarks

These two earlier calculations are included with their proofs and are not new contributions of this manuscript.

### Exact majority cross-validation with label-stratified folds

Use the original \(n=km\), iid labels \(\pm1\) of mean \(\mu\), canonical tie \(-1\), and \(k\geq3\). Write \(S=s\) for the total and \(V_j\) for the held-out fold sums. The original decomposition is \(C_\pi-L_\mu=B+D_\pi\), where \(B=-\sigma(S)(S/n-\mu)/2\) and, for \(s>0\), \(nD_\pi=\sum_j V_j1_{V_j\ge s}\). For \(s\le0\), \(nD_\pi=\sum_j(-V_j)1_{V_j< s}\).

Assign positive labels among the \(k\) folds as evenly as possible and fill the remaining positions with negatives. This label-dependent partition attains the pointwise minimum nonnegative fold-sign penalty over all balanced partitions. On the feasible lattice, its exact value is
\[
D_{\min}(s)=
\begin{cases}
(k+1)/(2n),&m,k\text{ odd},\ s=1,\\
k/(2n),&m\text{ odd},\ k\text{ even},\ s=0,\\
2/n,&m\text{ even},\ s=2,\\
0,&\text{otherwise}.
\end{cases}
\]

Indeed the stratified sums have the same parity as \(m\), range at most two, and each differs from \(s/k\) by less than two unless all coincide (then the difference is zero). For \(|s|\ge3\), all sums lie on the proper side of the training sign threshold. For \(s=-2,-1\), negativity of \(s/k\) and the fold parity give all \(V_j\ge s\). For \(s=2\) and odd \(m\), the values are \(\pm1\) with no penalty. For even \(m\) and \(s=2\), all positive fold sums contribute, so their sum is at least two; one fold of sum two achieves it. For even \(m\), \(s=0\) allows all zero. If \(m\) is odd, the number of positive folds is \(h\) and positive and negative masses are at least \(h,k-h\), respectively. At \(s=0\) their masses agree, hence each is at least \(k/2\). At \(s=1\) the positive mass is larger by one, so it is at least \(\max(h,k-h+1)\ge(k+1)/2\). Stratified \(\pm1\) folds attain these bounds. A data-dependent convex mixture cannot reduce the penalty below its pointwise minimum.

For \(m,k\to\infty\) and \(n\mu^2\le C\log k\), the label-stratified rule has
\[
R_{\rm strat}=\frac{1}{4n}+
1_{\{m\ {\rm odd}\}}
  \frac{e^{-n\mu^2/2}}{2\sqrt{2\pi}\,m^2\sqrt n}
+o\!\left(n^{-1}+
1_{\{m\ {\rm odd}\}}\frac{e^{-n\mu^2/2}}{m^2\sqrt n}\right),
\]
uniformly on that band. To verify this, \(\mathbb E B^2=(1-\mu^2)/(4n)\). The sole possible active total lies in \(\{0,1,2\}\) and has probability \((2/\sqrt{2\pi n}) e^{-n\mu^2/2}(1+o(1))\) by the exact local binomial tilt and Stirling. Substitute the displayed penalty. The mixed term is negligible by Cauchy–Schwarz, since \(\mathbb E[B^2;D_{\min}>0]\le O((1+\log k)/n^{3/2})=o(1/n)\).

Thus even folds attain empirical-risk order \(1/n\) throughout the original band, while odd folds leave a thinner parity penalty. This is the risk of the pointwise penalty-minimizing stratified rule, rather than a claim that it minimizes squared error among arbitrary label-dependent choices. The penalty \(D_\pi\ge0\) can offset \(B\) on some samples. Stratification itself is standard and the exact formula is for this majority learner and tie convention. The original lower bound for label-independent partitions is unaffected.

On the odd-fold subsequence, the ratio of the parity term to \(1/n\) is a fixed constant times \(e^{-n\mu^2/2}\sqrt k/m^{3/2}\). Its crossover is therefore \(n\mu^2=\log k-3\log m+O(1)\), when this margin is feasible. If \(e^{-n\mu^2/2}\sqrt k/m^{3/2}\to\infty\), the stratified rule is sharp among all label-dependent convex mixtures for the leading risk: then \(k/m^3\to\infty\) and \(m|\mu|=o(1)\) throughout the stated margin band. On the unique active total, \(|B|=o(D_{\min})\), so every such rule incurs at least \((1-o(1))D_{\min}^2\) there. The matched lower bound in this regime does not require an averaging assumption.

The usual class-count balancing definition is stated in the StratifiedKFold reference documentation, [https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.StratifiedKFold.html](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.StratifiedKFold.html). That documentation is a behavior reference, not a source of the exact penalty or risk law.

### Exact label-dependent cross-validation risk at the balanced Bernoulli law

Let $n=km$, $k\ge3$, and $Y_i\in\{-1,1\}$ be iid with mean $\mu$. Training and the full-sample majority use the tie rule $\sigma(0)=-1$. A balanced partition $\pi$ has $k$ folds of size $m$. Its score $C_\pi$ averages the holdout error over all observations. Consider all label-dependent convex combinations of the scores of balanced partitions. The averaging is performed on the scores before the squared loss is evaluated. The target is the conditional risk $L_\mu=(1-\mu\sigma(S))/2$ for a new label, where $S=\sum_iY_i$.

## Theorem

At the balanced law $\mu=0$, the least possible squared risk over this class is exactly
\[
\frac{\mathbb E_0[S^2\mathbf1_{\{S>m\text{ or }S\le-m\}}]}{4n^2}
+\sum_{s\in\mathcal A}\mathbb P_0(S=s)
        \left(D_{\min}(s)-\frac{|s|}{2n}\right)^2 ,
\tag{1}
\]
where
\[
(\mathcal A,D_{\min}|_{\mathcal A})=
\begin{cases}
(\{1\},(k+1)/(2n)),&m,k\text{ odd},\\
(\{0\},k/(2n)),&m\text{ odd},\ k\text{ even},\\
(\{2\},2/n),&m\text{ even}.
\end{cases}
\tag{2}
\]
There is a deterministic optimal rule using a convex combination of at most two partition scores. If $m^2/n\to\infty$ then (1) is $o(n^{-1})$. In contrast, over the local family $\mu=\pm h/\sqrt n$ for any sufficiently small fixed $h>0$, every risk estimator based on the labels has worst-case mean square error at least $c_h/n$. This latter statement allows even estimators outside the convex-combination class.

## Proof

For a holdout fold of sum $V_j$, its training majority is $\sigma(S-V_j)$. The score is $1/2-(2n)^{-1}\sum_j\sigma(S-V_j)V_j$. Subtracting $L_\mu$ gives
\[
C_\pi-L_\mu=-\tfrac12\sigma(S)(S/n-\mu)+D_\pi,\qquad
nD_\pi=
\begin{cases}
\sum_j V_j\mathbf1_{\{V_j\ge S\}},&S>0,\\
\sum_j(-V_j)\mathbf1_{\{V_j< S\}},&S\le0 .
\end{cases}
\tag{3}
\]
In particular $D_\pi$ is nonnegative. For fixed labels, convex mixtures of scores realize the full closed interval between the minimum and maximum possible $D_\pi$. The smallest squared error at $\mu=0$ is thus the squared distance from $|S|/(2n)$ to that interval.

Here is the exact minimum. Divide the number of positive labels as evenly as possible among the folds and fill with negative labels. The fold sums have the parity of $m$ and are the lattice neighbors of the average $S/k$. For $S\ge3$ the largest fold sum is strictly below $S$ because $S/k+2\le S$ for $k\ge3$, with strict deviation below two. For $S\le-3$ the smallest fold sum is at least $S$ by the same inequality. For $S=-1,-2$ the neighboring lattice points are also at least $S$. For $S=1$ and even $m$, the total is infeasible. For odd $m$ and $S=2$, the neighboring values are $\pm1$. For $S=0$ and even $m$, all fold sums are zero. The remaining three cases are precisely (2). When $m$ is odd and $S=1$ or $0$, every fold has absolute sum at least one. If the number of positive folds is $q$, the positive and negative fold masses are at least $q$ and $k-q$. With total one the positive mass is at least $\max(q,k-q+1)\ge(k+1)/2$; with total zero both masses are at least $\max(q,k-q)\ge k/2$. Balanced $\pm1$ folds attain these lower bounds. With even $m$ and total two, all strictly positive fold sums are at least two and their sum is at least two. A single fold with sum two and all remaining sums zero attains two.

If $S>m$ or $S\le-m$, the strict and nonstrict switches in (3) imply $D_\pi=0$ for every partition. Otherwise, when $S\ne0$, choose one all-positive fold for $S>0$ and one all-negative fold for $S<0$. Such a fold exists because the sign in question has more than $n/2\ge m$ representatives. Its penalty alone is $m/n\ge |S|/(2n)$. At zero the target is zero, automatically no higher than the maximal penalty. It follows that except at the parity cases or in the tails the target belongs to the convex interval. One can implement the optimum by choosing the even label stratification for the minimum and the all-one-sign construction for an upper endpoint above target, when available, then using the linear interpolating score. This proves (1).

As $m^2/n\to\infty$, the tail term is $o(1/n)$ by integrating the Hoeffding bound $\mathbb P_0(|S|\ge x)\le2e^{-x^2/(2n)}$. The probability of a feasible fixed $s$ in (2) is asymptotic to $2/\sqrt{2\pi n}$ by Stirling's formula. For odd $m$, the added parity term is asymptotic to $1/(2\sqrt{2\pi}\,m^2\sqrt n)$; for even $m$ it is $O(n^{-5/2})$. Both are $o(1/n)$ under the condition.

For the local minimax obstruction, any candidate estimate $\widehat L$ induces $\widehat\mu=\sigma(S)(1-2\widehat L)$, with $(\widehat\mu-\mu)^2=4(\widehat L-L_\mu)^2$. At the two values $\pm h/\sqrt n$, the labels have joint relative entropy at most a constant times $h^2$ by the product Bernoulli formula. For fixed sufficiently small $h$ the two laws have total variation at most $1/2$. Testing by the sign of $\widehat\mu$ gives a lower bound of order $h^2/n$ for its worst squared error and hence for that of $\widehat L$.

## Scope and comparison

The exact expression and interpolating rule apply at the known balanced point. The local testing result shows that vanishing first-order risk cannot extend uniformly over a full $n^{-1/2}$ neighborhood. The prior stratification calculation minimizes $D_\pi$ sample by sample and leaves the baseline $1/(4n)$; interpolating distinct label-dependent scores can cancel it on most samples. Nachum, Urbanke and Weinberger, *Minimax Limits of k-Fold Cross-Validation via Majority*, give the finite-fold lower bounds under label-independent partitions. Their Theorems 8–9 provide the relevant fair-label fold-size comparison. [Author text](https://arxiv.org/abs/2605.25859v2)

---

## Reproducibility and scope of computational evidence

The universal statements above follow from their proofs. The accompanying programs check finite cases by independent enumeration, exact arithmetic, or constructions that return actual observation indices. They distinguish these finite checks from floating-point illustrations of asymptotic conclusions.

| Evidence | Coverage | Arithmetic and meaning |
|---|---|---|
| Majority profile optimization | 444 profiles, 5,705 profile-total states, 11,054 attainable penalties | Independent integer dynamic programming; 44,216 exact symmetric-posterior comparisons |
| Separate profile implementation | 493 profiles, 6,237 profile-total states | Separate author program including two-fold boundaries, exact risk identities and flexible-size constructions |
| Actual majority index partitions | 12,947 prescribed-profile constructions, 1,480 selected-profile constructions, 9,394 two-score constructions | Integer partitions and rational scores; checks feasibility, weighting and interpolation |
| Zero-vote optimization | 898 profiles and 103,018 profile/active-count/total states | Independent integer dynamic programming, including 5,388 cases with at most two active observations |
| Two-classifier finite risk | 53 profiles, 2,921 capacity states, 477 risk comparisons | Four-category exact multinomial risk compared to a separate conditional-binomial implementation |
| Finite-family actual partitions | 23,703 loss-table multisets, 72,234 partition and tie-bound checks, 720 larger stress checks | Actual index partitions; exact bounds over all training-complement ERM tie choices |

The finite-family implementation covers two and three loss functions. The general fixed-family construction is supplied as an explicit finite algorithm in Part I, with a potentially large constant depending on the family size. It has not been benchmarked as a practical large-family algorithm.

The independent local-risk diagnostic computes exact binomial expectations for actual two-score constructions and compares them with numerical Gaussian integrals. The largest scaled risks on its chosen local parameter grid are approximately 0.909373 at \(n=400,m=20\), 0.899173 at \(n=1600,m=40\), and 0.894903 at \(n=6400,m=80\). The Gaussian-grid value is approximately 0.891120. These are grid diagnostics, not certified continuous supremum values; the continuous uniform bound proved in Part III is 0.9514309016.

For the two-classifier expansion, 144 complete finite-binomial-sum diagnostics, using \(n\) from 128 to 8192, give a largest observed \(n^{3/2}\)-scaled residual of 0.125731. This checks selected cases of the uniform remainder, not its general constant. The proof in Part IV-B establishes uniformity.

Every algorithm uses observed losses or labels and known design quantities. The local two-score improvement additionally uses a known parameter-range width \(H\); it does not estimate an unknown \(H\). The equal-risk two-classifier expansion has no claim for a nonzero population risk difference. The label-independent law retained in Part V has both \(k,m\to\infty\) and its stated moving-margin band. None of these restrictions is removed by the finite computations.
