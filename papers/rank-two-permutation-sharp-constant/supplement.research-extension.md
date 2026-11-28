# Critical coding phases in rare-noise binary permutation channels

## Abstract

We study binary symmetric noise followed by a uniform output permutation in the singular regime in which the expected number of bit flips tends to a finite positive number and the number of messages is proportional to the blocklength. The average-error problem has a concave local resource formula, while the maximal-error problem is governed by the translation number of an ordered interval-packing map. A capacity formula alone does not determine optimal risks at a critical message density: a bounded integer defect can select different limiting branches. We prove that every strictly subunit message density nevertheless has a unique maximal-error limit, for every positive noise intensity and for both deterministic full-output codes and codes with independent private randomness. The key is an exact two-piece greedy map, realized by a suitable Skellam composition and logarithmically conjugate to every rigid rotation greater than one. This rules out every common rational locking interval in this density range. We also close the density-one case above unit noise intensity, retain its previously established two-point phase below unit intensity, and identify an additional parity obstruction to locking at higher densities. At each integer density at least two, a low-noise regime has an exact two-point critical set and different deterministic and private-random thresholds, separated by precisely twice the density minus two messages. The resulting same-blocklength randomization gain persists asymptotically. A uniform two-symbol deterministic simulation repairs the gain, and two symbols are necessary in the stated integer examples. Complete proofs of the original-model reductions, construction and converse, local certificates, and all new structural statements are included.

## Reader's guide

After permutation, messages are distinguished through their counts of ones. A finite expected number of flips keeps integer count spacing visible even as the word length grows. The average-error problem can sacrifice labels, while the maximal-error problem must protect every label. At a critical density, one additional label can therefore change the limiting optimum. Theorem 1 proves that this ambiguity disappears below one message per coordinate. Theorems 2–4 identify where it survives and how private decision randomness and a small increase in word length affect it. Theorem 5 makes the unique frontier certifiable by a finite calculation with an input-dependent error budget.

## 1. Model and notation

An encoder maps one of \(M\) equiprobable messages to a word in \(\{0,1\}^n\). Each coordinate passes independently through a binary symmetric channel of crossover probability \(0<\delta<1/2\), followed by an independent uniformly random permutation of the \(n\) output coordinates. The decoder observes the complete permuted word. Class \(D\) uses deterministic encoders and decoders. Class \(P\) permits independent private randomness at the encoder and decoder; there is no shared seed or feedback. Input words, weights, and output laws may be repeated. A label that is never decoded is permitted and must be counted in the average-error problem.

Write \(S_{\mathrm{av}}^C(n,M,\delta)\) for the optimal average success and \(S_{\max}^C(n,M,\delta)\) for the optimal minimum per-message success, where \(C\in\{D,P\}\). Thus the corresponding errors are one minus these quantities. All asymptotic statements quantify over every triangular array

\[
n\delta_n\longrightarrow\lambda\in(0,\infty),\qquad M_n/n\longrightarrow c>0.
\]

An attainable limiting risk means a limit of the **optimal** error along an allowed message sequence. It does not mean the risk of a deliberately worsened decoder. Cluster sets, where explicitly used, comprise subsequential limits and are a separate notion.

The sufficient statistic is the output count. At input weight \(w\), its law is

\[
Y_w=w+\operatorname{Bin}(n-w,\delta)-\operatorname{Bin}(w,\delta),
\]

with independent binomials. At composition \(w/n\to\theta\), the local displacement law is

\[
q_{\lambda,\theta}(j)=\Pr\{\operatorname{Poi}(\lambda(1-\theta))-\operatorname{Poi}(\lambda\theta)=j\}.
\]

For interior compositions it has positive, strictly log-concave masses. Add uniform jitter on \([0,1)\) only to represent a randomized allocation of an output atom. If \(F_{\lambda,\theta}\) is the resulting continuous CDF and \(Q_{\lambda,\theta}\) its inverse, define the earliest-finish map

\[
T_{\lambda,\theta,s}(x)=\min_{z\in\mathbb Z}\{z+Q_{\lambda,\theta}(F_{\lambda,\theta}(x-z)+s)\},
\]

where infeasible candidates have value \(+\infty\). The relevant finite candidate ranges and arithmetic bounds are proved below. This is a degree-one increasing lift; its translation number is denoted \(\rho_{\lambda,\theta}(s)\). The normalized maximal message capacity is

\[
C_\lambda(s)=\int_0^1\rho_{\lambda,\theta}(s)^{-1}\,d\theta,\qquad 0< s<1.
\tag{M1}
\]

In particular, this formula is a resolved local decision problem with a quantitative finite approximation, rather than a new name for an infinite operational code optimization.

## 2. Principal results and their logical relation

### 2.1 Complete subunit-density universality

**Theorem 1.** For every \(\lambda>0\) and every \(0< c<1\), the equation \(C_\lambda(s)=c\) has exactly one solution \(s_\lambda(c)\). For every allowed noise and message array and both original code classes,

\[
S_{\max}^D(n,M_n,\delta_n),\ S_{\max}^P(n,M_n,\delta_n)\longrightarrow s_\lambda(c).
\tag{M2}
\]

Theorem 1 settles rational densities as well as irrational ones. Its proof constructs, for every rational rotation \(r>1\), an interior composition at which the entire local locking interval collapses to one success value. The two-piece formula, its global optimality over all integer centers, the logarithmic conjugacy, and the complete composition-coverage argument are proved in Module K. The common-locking implication needed for the global conclusion is proved in Module F, and the passage to arbitrary original codes is proved in Modules B–E.

**Theorem 2.** At density \(c=1\), write \(p=e^{-\lambda}\). For \(0<\lambda<1\), put \(\beta=p/(2-\lambda)\) and \(I_n=\mathbf1\{M_n>n+1\}\). Then, for both classes,

\[
S_{\max}^C(n,M_n,\delta_n)=(1-I_n)p+I_n\beta+o(1).
\tag{M3}
\]

The complete limiting-success set is the two-point set \(\{\beta,p\}\), not the interval between them. At \(\lambda=1\) the set is the singleton \(\{e^{-1}\}\). At every \(\lambda>1\) it is also a singleton, the unique solution of \(C_\lambda(s)=1\). The first two assertions and their exact finite threshold are retained with complete proofs in Modules G–I. The last assertion follows from the new equal-neighbor-atom construction in Module K.

For \(c>1\), eventually \(M_n>n+1\). Encoder derandomization and the pigeonhole principle then put at least two labels on the same count law, so their success probabilities sum to at most one. Consequently \(S_{\max}^P\le1/2\), and hence \(S_{\max}^D\le1/2\). Thus no maximal-error branch strictly below error \(1/2\) is omitted by restricting the complete low-error classification to \(c\le1\). The two-point density-one result also retains the high-error branch at that same relevant density. Further high-error conclusions are stated precisely below; a classification at every \(c>1\) is not asserted.

### 2.2 Exact integer defects and a persistent randomization gain

**Theorem 3.** Let \(k\ge2\) be an integer and

\[
0<\lambda<\log\frac{k+2}{k+1},\qquad
A_k=e^{-\lambda}\frac{I_0(\lambda)(I_0(\lambda)+I_1(\lambda))}{(k+1)I_0(\lambda)+(k-1)I_1(\lambda)}.
\]

For every fixed \(A_k< s< e^{-\lambda}/k\), the largest original message count at minimum success at least \(s\) is, eventually,

\[
N_n^P(s)=k(n+1),\qquad N_n^D(s)=k(n-1)+2.
\tag{M4}
\]

For every \(M_n/n\to k\), either class's optimum equals its upper branch \(e^{-\lambda}/k+o(1)\) at or below its own threshold in (M4), and its lower branch \(A_k+o(1)\) above that threshold. Each class therefore has the same complete two-point limiting-success set, but the same message sequence in

\[
k(n-1)+2< M_n\le k(n+1)
\tag{M5}
\]

has a private-random success advantage converging to \(e^{-\lambda}/k-A_k>0\). The interval (M5) contains exactly \(2(k-1)\) integers.

Modules M–N give the full proof. The analytic maximum of the local lower threshold occurs at the central composition, reversing the endpoint maximum at unit density. A finite \(k\)-phase barrier and a restricted positive TP2 subprobability experiment prove the exact constants in (M4); an \(O(1)\) error term in a normalized capacity theorem would not suffice. Original finite-channel witnesses are replayed with exact rational arithmetic.

**Theorem 4.** Every private-random \(n\)-symbol \(M\)-message code admits a deterministic \(n+2\)-symbol code with the same \(M\) and crossover probability, with each success reduced by at most

\[
2\delta(1-\delta)+2\delta+\frac1{n+2}.
\tag{M6}
\]

The construction appends a fixed zero and a fixed one, then partitions each full-output type deterministically. It requires no shared random seed. For the integer examples in Theorem 3 with \(k\ge3\) and \(M_n=k(n+1)\), zero or one added symbol leaves the lower deterministic branch, whereas two added symbols attain the upper branch. Here two added symbols are both sufficient and necessary. At \(k=2\), one added symbol suffices. Module J proves the uniform simulation and noise-array stability; Modules N and S prove the matching integer examples.

### 2.3 Additional universality, average error, and literal constraints

If a positive rational density has even denominator in lowest terms, its maximal optimal-risk limit is unique for every positive intensity, including the part of this family above density one. Module L proves this through reflection symmetry and the orbit of all greedy-map breakpoints. This parity statement does not claim to settle the remaining high-density rationals.

For average success, put

\[
A_\theta(d)=\max_a\sum_{j=a}^{a+d-1}q_{\lambda,\theta}(j),\qquad
F_\theta(r)=r\overline A_\theta(1/r),
\]

where the bar denotes linear interpolation and \(F_\theta(0)=0\). The retained average theorem, proved in Module A, is

\[
S_{\mathrm{av}}^D=S_{\mathrm{av}}^P\longrightarrow U_\lambda(c)/c,
\quad U_\lambda(c)=\sup_{0\le r\le1,\ \int r\le c}\int_0^1F_\theta(r(\theta))\,d\theta.
\tag{M7}
\]

The D/P equality holds at each finite blocklength. Its scalar price dual, arbitrary-code converse, original-code construction and finite rational primal/dual certificates are included. The average error \(1-U_\lambda(c)/c\) is continuous and strictly increasing, so its inverse gives the literal fixed-error normalized code-size limit. For maximal error, the corresponding literal limit is \(C_\lambda(1-\epsilon)\), for either class and every \(0<\epsilon<1\). This remains meaningful at a risk plateau because it is a fixed-success capacity statement. One must distinguish this fact from inversion at a fixed message sequence.

Average and maximal error need not agree. For instance, at density one and \(0<\lambda<1\), the average success is the integral of the modal Skellam mass, strictly greater than \(e^{-\lambda}\), while the best maximal success on the underloaded branch tends to \(e^{-\lambda}\). Module E includes the explicit comparison and the role of sacrificed labels.

### 2.4 An explicit inverse-frontier error budget

**Theorem 5.** For rational \(\lambda>0\), rational \(0< c<1\), and rational tolerance \(\eta>0\), the unique maximal-error frontier has a finite rational enclosure of width at most \(\eta\), with every success grid, composition grid, probability cutoff, iterate count and rounding precision bounded before the computation by explicit expressions in the inputs. The same holds for \(c=1,\lambda>1\); the remaining unit-density branches have direct exponential-series certificates. No dimension depends on the original blocklength. Module Q proves this stronger quantitative conclusion.

The proof does not numerically locate the special composition used in Theorem 1. Instead it rounds a local lift on \(N\) phase points, obtaining an auxiliary rational rotation with denominator at most \(N\). A sufficiently small global capacity drop would force that same rational rotation at every composition. Rational separation identifies it as \(1/c\), and the exact finite-order composition then contradicts the assumed small drop. This gives a positive explicit inverse modulus. A single preassigned batch of fixed-success capacity certificates consequently brackets the root, with no unknown outer stopping margin. Module R gives corresponding direct budgets for the integer-density Bessel thresholds.

## 3. Literature and contribution boundary

Makur's *Coding Theorems for Noisy Permutation Channels*, IEEE Transactions on Information Theory 66(11), 6723–6748 (2020), DOI [10.1109/TIT.2020.3009468](https://doi.org/10.1109/TIT.2020.3009468), supplies the established noisy-permutation model and rank-based coding bounds. That paper already recognizes that randomization can matter under maximal error. We do not claim first discovery of that general possibility. The contribution in Theorem 3 is the exact optimal rare-noise separation at the same (n,M), the complete two-point sets, and the finite integer thresholds; Theorem 4 supplies its sharp bounded-length repair in the specified examples.

Tang and Polyanskiy's *Capacity of Noisy Permutation Channels*, IEEE Transactions on Information Theory 69(7), 4145–4162 (2023), DOI [10.1109/TIT.2023.3247812](https://doi.org/10.1109/TIT.2023.3247812), determines the capacity exponent for every fixed strictly positive DMC. Their theorem concerns the leading coefficient of \(\log M\) relative to \(\log n\) with vanishing error. The present theorem concerns a binary triangular array with vanishing crossover, fixed positive expected noise, and the exact linear message-density risk. The channel scope here is narrower; it does not subsume their general-DMC theorem. The technical distinction is the critical integer and local-rotation structure invisible to the fixed-positive exponent.

Feng and coauthors' divergence-packing work, DOI [10.3390/e27111101](https://doi.org/10.3390/e27111101), and their current [volume-refined approximation manuscript](https://arxiv.org/abs/2605.25699), use fixed positive channel assumptions and channel-dependent constants. The finite-noise limit is not obtained by substituting a vanishing crossover into a nonuniform Gaussian approximation. Their [nonasymptotic converse work](https://arxiv.org/abs/2406.15031) is also relevant; the current source comparison for that item is limited to the official abstract and version metadata.

The replacement v2 manuscripts of Shvets, [arXiv:2603.10073v2](https://arxiv.org/abs/2603.10073v2) and [arXiv:2603.13407v2](https://arxiv.org/abs/2603.13407v2), concern uniform rare-count local experiments and fixed finite-family reconstruction, respectively. Poisson approximation and nearby statistical experiments are credited inputs, not new coding results. No withdrawn v1 hybrid argument is used. Growing-message transmission at zero-one loss is a different optimization from fixed-family reconstruction or real-valued counting risk.

Weighted minimax testing, TP2 and log-concavity, translation-number estimates, and scalar resource duality are classical. The corresponding proofs and precise assumptions needed here are reproduced. The strict comparison of ordered circle lifts is attributed to Campbell, Galeeva, Tresser and Uherka, *Piecewise Linear Models for the Quasiperiodic Transition to Chaos*, Appendix A-2, [arXiv:chao-dyn/9502018](https://arxiv.org/abs/chao-dyn/9502018), related DOI [10.1063/1.166159](https://doi.org/10.1063/1.166159). Piecewise-linear conjugacy and same-orbit break mechanisms are also established subjects; see Adouani and Marzougui, *Computation of rotation numbers for a class of PL-circle homeomorphisms*, Discrete and Continuous Dynamical Systems 32(10), 3399–3419 (2012), DOI [10.3934/dcds.2012.32.3399](https://doi.org/10.3934/dcds.2012.32.3399). We claim the exact occurrence of a rigid two-piece family inside the greedy coding optimization and its composition coverage, rather than a new general theorem about PL conjugacy.

There is a closer precedent for the exact two-piece family: Glendinning, Ma and Montaldi, *Piecewise linear circle maps and conjugation to rigid rational rotations* (2026), Nonlinearity 39(3), 035016, DOI [10.1088/1361-6544/ae49d2](https://doi.org/10.1088/1361-6544/ae49d2), equations (39)–(40), describe the same family after subtracting its integer displacement and the same logarithmic rotation formula, with attribution to Coelho, Lopes and da Rocha (1995). Thus neither this circle-map family, its logarithmic conjugacy, nor the finite-order no-locking consequence is a new dynamical-systems result here. The new structural content is the proof that this family is the true interval-greedy optimum over **all** integer translates of a positive strictly log-concave kernel under the stated atom conditions, that Skellam composition realizes every required rotation, and that these facts resolve the original coding limits. This closer comparison is incorporated into the claimed contribution, not treated as a reason to relabel the known mechanism.

The original 1995 source is Zaqueu Coelho, Artur Lopes and Luiz Fernando da Rocha, *Absolutely continuous invariant measures for a class of affine interval exchange maps*, Proceedings of the American Mathematical Society 123(11), 3533–3542, DOI [10.1090/S0002-9939-1995-1322918-6](https://doi.org/10.1090/S0002-9939-1995-1322918-6). Its Proposition 1, Remark 1 and Theorem 2 contain the relevant finite-order and logarithmic-slope precedents.

The source search is bounded. The cited documents support the comparisons stated here; they do not prove a global priority claim or external peer-review status.

## 4. Proof guide, notation, and scope

The full mathematical dependency order is as follows. Module A proves the average theorem independently. Modules B and C prove original-code reductions and the ordered local complete class, including repeats and arbitrary private decoders. Modules D and E transfer local density to the original inhomogeneous channel with both a construction and an arbitrary-code converse. Module F identifies the only possible nontrivial global plateaus. Modules G–I prove the retained unit-density phase and the exact finite greedy theorem. Module J proves stable noise transfer and deterministic padding. Module K gives the new all-subunit resolution. Module L gives the parity theorem, and Modules M–N give the integer critical classification. The final certificate modules give rational probability, phase, composition and iteration bounds independent of the original blocklength.

Equation and theorem labels inside each named module are local to that module; the module letter resolves reused labels. The letter \(c\) denotes message density in the overview. Some local proofs use \(a,b,c\) for adjacent kernel masses; those local meanings are declared where used. \(I_0,I_1\) denote modified Bessel functions of the first kind.

All high-density conclusions are limited to their stated families and intensity ranges. We make no claim to classify optimal-risk critical sets at every \(c>1\), and no claim of polynomial certificate runtime. Mathematical theorems, exact finite diagnostic computations, and illustrative floating calculations have different roles; only the first two contribute proof or certified bounds. A general certificate that is proved to terminate by an unresolved positive-margin search is distinguished from a certificate with all dimensions bounded in advance from its inputs.

## 5. Complete proof modules

## Module A. Average-error frontier, construction, converse, and certificates

### 1. Statement and notation

Let a length-$n$ binary word pass through a BSC of crossover probability
$0<\delta<1/2$, then through an independent uniform output permutation.
There are $M$ equally likely messages. Repeated input words, types and output
laws are allowed. Class $D$ uses deterministic encoding and deterministic
full-output decoding; class $P$ allows separate private randomness, without
shared randomness or feedback. Write $P_{\rm av}^C=1-E_{\rm av}^C$ for the best
average probability of correct decoding in class $C$.

Fix $\lambda>0$. For $0\le\theta\le1$, let $q_\theta$ be the integer mass function
of

\[
D_\theta=\operatorname{Poi}(\lambda(1-\theta))
             -\operatorname{Poi}(\lambda\theta),                       \tag{1}
\]

with independent Poissons. Put

\[
A_\theta(0)=0,\qquad
A_\theta(d)=\max_{a\in\mathbb Z}\sum_{k=a}^{a+d-1}q_\theta(k)
\quad(d\in\mathbb N).                                                   \tag{2}
\]

Let $\bar A_\theta$ be the linear interpolation between consecutive integer
arguments, and define

\[
F_\theta(0)=0,\qquad F_\theta(r)=r\bar A_\theta(1/r)\quad(r>0).            \tag{3}
\]

In particular $F_\theta(r)=A_\theta(1)$ for $r\ge1$. Define

\[
U_\lambda(c)=
\max_{\substack{0\le r(\theta)\le1\ {\rm measurable}\\
                 \int_0^1r(\theta)d\theta\le c}}
\int_0^1F_\theta(r(\theta))d\theta\qquad(c\ge0).                         \tag{4}
\]

The cap and inequality in (4) do not exclude original messages: densities
above one provide no additional total success, and unused message slots can
be filled with duplicate words whose labels are never selected.

**Theorem A.1 (average-error frontier and literal inversion).** For every
$\delta_n$ with $n\delta_n\to\lambda\in(0,\infty)$ and every positive integer
sequence $M_n$ with $M_n/n\to c>0$,

\[
P_{\rm av}^{D}(n,M_n,\delta_n)
=P_{\rm av}^{P}(n,M_n,\delta_n)
\longrightarrow \frac{U_\lambda(c)}c.                                  \tag{5}
\]

The finite-$n$ equality holds for every $n,M,\delta$. The function $U_\lambda$
is concave, nondecreasing and $1$-Lipschitz, and has the scalar formula

\[
U_\lambda(c)=\min_{0\le t\le1}
 \left[ct+\int_0^1G_\theta(t)d\theta\right],\qquad
G_\theta(t)=\max\left\{0,\sup_{d\ge1}\frac{A_\theta(d)-t}{d}\right\}.
                                                                         \tag{6}
\]

For $c\ge1$, $U_\lambda(c)=\int_0^1A_\theta(1)d\theta$. The error function
$e_\lambda(c)=1-U_\lambda(c)/c$ is continuous and strictly increasing on
$(0,\infty)$, with limits $0$ and $1$ at the two ends. Consequently for every
fixed $0<\epsilon<1/2$ there is a unique $c_\lambda(\epsilon)>0$ satisfying
$e_\lambda(c_\lambda(\epsilon))=\epsilon$, and, with the literal finite-$n$
constraint $E_{\rm av}^C\le\epsilon$,

\[
\frac{M_{{\rm av},C}^*(n,\epsilon,\delta_n)}n
  \longrightarrow c_\lambda(\epsilon),\qquad C\in\{D,P\}.               \tag{7}
\]

Thus there is no average-error ambiguity at an integer-gap transition.
Section 7 supplies an explicitly bounded finite rational certificate for (6),
not an additional infinite operational coding problem.

The concentration-function facts, Poisson approximation, perspective
concavity and scalar-price duality are classical inputs (Bertin, Supplementary reference 1; Shvets, arXiv:2603.10073v2; Boyd–Vandenberghe, Supplementary reference 2).
The contribution asserted for this part is their identification with the
heterogeneous growing-message original coding optimum, with arbitrary-code
bounds, an original-model construction, finite certificates and strict
fixed-error inversion. The earlier fixed-positive-channel theorem does not
establish this singular limit.

### 2. Finite experiments and prior probabilistic tools

**Lemma A.2 (exact average-risk reduction).** Let

\[
K_{n,\delta}(w,y)=\Pr\{w+\operatorname{Bin}(n-w,\delta)
                         -\operatorname{Bin}(w,\delta)=y\},            \tag{8}
\]

where the binomials are independent. Then

\[
M P_{\rm av}^{D}(n,M,\delta)
=M P_{\rm av}^{P}(n,M,\delta)
=\max_{0\le w_1\le\cdots\le w_M\le n}
 \sum_{y=0}^{n}\max_i K_{n,\delta}(w_i,y).                               \tag{9}
\]

*Proof.* Conditional on the output count, output order is uniform and
message-independent. A full-output decision rule therefore induces a
randomized count rule with the same messagewise successes. Fix such a rule.
For each message, its success is linear in the encoding distribution, so a
single input type maximizes it. Choosing these types separately cannot
reduce any success. For the resulting deterministic types, the average
success is maximized, at each count, by assigning the output to a label of
largest likelihood. This MAP rule is deterministic and count-based, hence
belongs to class $D$ on the original full output. Its total success is the
sum in (9). Sorting types has no effect and repetitions remain allowed. The
finite maximum is attained. This proves both inequalities and the equality
of classes. $\square$

We use $\operatorname{TV}(P,Q)=\frac12\|P-Q\|_1$. For a fixed code with $M$
conditional laws, replacing each law by one within TV distance $b$ changes
its optimal average success by at most $b$. Indeed every decision probability
lies in $[0,1]$, so each messagewise success changes by at most $b$; optimize
in both directions. Thus the optimized **total** success changes by at most
$Mb$, not $2Mb$.

Classical independent Bernoulli–Poisson coupling (Shvets, arXiv:2603.10073v2, Lemma 2.2) and a
Poisson-mean coupling imply, uniformly in $w$,

\[
\operatorname{TV}\bigl(K_{n,\delta}(w,\cdot),
                  q_{w/n}(\cdot-w)\bigr)
 \le b_n:=n\delta^2+|n\delta-\lambda|.                                  \tag{10}
\]

The first term compares the two binomials with Poissons of their own means;
the sum of the two mean perturbations is $|n\delta-\lambda|$. Extending the
finite count law by zero outside $\{0,\ldots,n\}$ makes this a common-space
comparison. For the stated triangular arrays, $b_n\to0$.

A common Poisson number $N$ of rate $\lambda$, whose jumps receive sign
$-1$ when a uniform mark is at most $\theta$, gives

\[
\operatorname{TV}(q_\theta,q_{\theta'})
 \le1-e^{-\lambda|\theta-\theta'|}\le\lambda|\theta-\theta'|,
\quad
\Pr\{|D_\theta|>R\}\le\tau_R:=\Pr\{\operatorname{Poi}(\lambda)>R\}.       \tag{11}
\]

These established local approximation tools are not counted as new results.
The masses $q_\theta$ are unimodal, including the one-sided Poisson endpoints;
for $0<\theta<1$ every integer mass is strictly positive. Log-concavity under
convolution and reflection is one standard verification (Shvets, arXiv:2603.10073v2, Lemma 2.3).

### 3. Common-noise envelopes and the finite density program

**Lemma A.3 (elementary unimodal envelope).** If $q$ is any integer unimodal
probability mass function and $x_1\le\cdots\le x_m$ are integers, $m\ge1$, then

\[
\sum_y\max_i q(y-x_i)
 =1+\sum_{i=1}^{m-1} A_q(x_{i+1}-x_i),                                  \tag{12}
\]

where $A_q(d)$ is the largest mass of $d$ consecutive integers and $A_q(0)=0$.
It equals the sum of the $d$ largest masses. Consequently $A_q$ is discretely
concave and nondecreasing, with limit $1$.

*Proof.* At fixed $y$, the sequence $f_i=q(y-x_i)$ is unimodal, even with ties
or repeated locations. Hence
$\max_i f_i=f_1+\sum_i(f_{i+1}-f_i)_+$. Summing over $y$ gives $1$ plus the
sum of the adjacent TV distances. To evaluate the distance for gap $d>0$,
choose a mode $a$. The difference $q(y-d)-q(y)$ is nonpositive for $y\le a$
and nonnegative for $y\ge a+d$. Between these points its first term is
nondecreasing and second term nonincreasing. It therefore has one crossing,
allowing zero intervals. Summing its positive part telescopes to a
$d$-point window. Conversely every such window is a difference of two
half-line probabilities and is at most the TV distance. This proves the
window identity. The largest $d$ values can be selected consecutively:
start with a mode and repeatedly add the larger of the two adjacent unused
masses. Unimodality ensures no unselected farther mass is larger. Ties can
be resolved toward either side. The selected values are nonincreasing,
proving discrete concavity. Finite support is covered by adding zero values.
The case $d=0$ is immediate. $\square$

This is concentration-function machinery, with the length convention made
explicit; (Bertin, Supplementary reference 1, §§2,4) supplies its classical background. Equation (12) needs
only unimodality. It is not valid with a different $q$ at each location,
which is why the localization in the next section is necessary.

Let $a_d=A_\theta(d)-A_\theta(d-1)$ be the sorted masses. On
$r\in[1/(d+1),1/d]$,

\[
F_\theta(r)=a_{d+1}+r\bigl(A_\theta(d)-d a_{d+1}\bigr).                 \tag{13}
\]

Its slopes lie in $[0,1]$ and decrease as $r$ increases. Indeed
$[A(d+1)-(d+1)a_{d+2}]-[A(d)-d a_{d+1}]
=(d+1)(a_{d+1}-a_{d+2})\ge0$.
Together with $F(0)=0$, this proves concavity, monotonicity and
$1$-Lipschitz continuity on $[0,1]$. Also $0\le F(r)\le r$ and $F(r)\le A(1)$.
By (11) and the maximum-window definition,

\[
|A_\theta(d)-A_{\theta'}(d)|\le\lambda|\theta-\theta'|,
\quad
|F_\theta(r)-F_{\theta'}(r)|\le\lambda|\theta-\theta'|
\quad(0\le r\le1).                                                     \tag{14}
\]

At $r=0$ the second bound is immediate; otherwise interpolate the first bound
and multiply by $r\le1$.

For integers $J,D\ge1$, set $\theta_j=(j-1/2)/J$, $1\le j\le J$. Consider the
finite linear program

\[
V_{J,D}(c)=\max\frac1J\sum_{j=1}^J\sum_{d=1}^D
                  x_{jd}\frac{A_{\theta_j}(d)}d,                        \tag{15}
\]

subject to $x_{jd}\ge0$ for $d=0,\ldots,D$,
$\sum_{d=0}^D x_{jd}=1$, and
$J^{-1}\sum_{j,d\ge1}x_{jd}/d\le c$.
The alternative $d=0$ denotes empty physical space, not a zero interpoint gap.
Its dual is

\[
V_{J,D}(c)=\min_{0\le t\le1}
 \left[ct+\frac1J\sum_jG_{j,D}(t)\right],\qquad
G_{j,D}(t)=\max\left\{0,\max_{1\le d\le D}
                   \frac{A_{\theta_j}(d)-t}{d}\right\}.                \tag{16}
\]

Finite LP duality applies to this nonempty bounded feasible set. The usual
nonnegative price need not exceed $1$, because every reward is at most its
resource cost and $t=1$ makes all $G$ terms zero. Alternatively, one can
verify strong duality directly by filling the marginal segments of the
concave polygon with vertices $(0,0)$ and $(1/d,A(d)/d)$ in descending
slope order, across all $J$ bins. This gives a feasible allocation and a
threshold price with equal primal and dual values. Section 7 uses exactly
this finite rational construction.

For $0\le t\le1$, discarded alternatives satisfy
$0\le G_\theta(t)-G_{\theta,D}(t)\le1/(D+1)$.
Furthermore $G_\theta(t)$ is $\lambda$-Lipschitz in $\theta$, uniformly in $t$,
and is continuous and $1$-Lipschitz in $t$. If $U^{\rm dual}$ denotes the right
side of (6), midpoint quadrature gives the conservative bounds

\[
U^{\rm dual}(c)-\frac{\lambda}{2J}-\frac1{D+1}
\le V_{J,D}(c)\le U^{\rm dual}(c)+\frac{\lambda}{2J}.                     \tag{17}
\]

There is no hidden infinite optimization in this approximation: all
truncation errors are uniform in the scalar price and hence remain valid
after minimization.

### 4. Arbitrary-code converse and matching original-code construction

Put $c_n=M/n$. The following explicit estimates imply (5). They hold for
all integers $J,D\ge1$, $R\ge0$, and, for the lower bound, $n\ge J$:

\[
\frac{M P_{\rm av}(n,M,\delta)}n
 \le U^{\rm dual}(c_n)+\frac Jn+c_n b_n
                    +\frac{(c_n+1)\lambda}{2J},                       \tag{18}
\]

\[
\begin{split}
\frac{M P_{\rm av}(n,M,\delta)}n
\ge U^{\rm dual}(c_n)
 &-\frac1{D+1}-\frac{(c_n+1)\lambda}{2J}
  -c_n(\tau_R+b_n)\\
 &-\frac{J+JD(2R+2)+c_n\lambda J}{n}.
\end{split}                                                           \tag{19}
\]

**Converse.** By (9), take any multiset of input weights. Divide their
normalized locations into $J$ intervals of length $1/J$, putting $1$ in the
last interval. In interval $j$, replace every original law by
$q_{\theta_j}(\cdot-w)$. Each replacement costs at most
$b_n+\lambda/(2J)$ in TV, so the total success changes by at most
$M[b_n+\lambda/(2J)]$. The global likelihood envelope is no larger than the
sum of its within-bin envelopes. If bin $j$ contains $m_j\ge1$ messages,
(12) and $A_{\theta_j}(d)\le t+dG_{\theta_j}(t)$ give

\[
S_j\le1+(m_j-1)t+
 (\max_i w_i-\min_i w_i)G_{\theta_j}(t)
 \le m_jt+1+\frac nJ G_{\theta_j}(t).
\]

A vacant bin contributes zero and also satisfies the final upper bound.
This argument includes repeated types and every gap layout. Summing,
dividing by $n$, comparing the midpoint sum with the integral, and minimizing
in $0\le t\le1$ proves (18). No periodicity or interval-decoder restriction
has been imposed on the original code.

**Construction.** Choose an optimum $x$ in (15) with budget $c_n$.
Let $B=\lfloor n/J\rfloor$. The first $JB$ integer output positions are
partitioned into $J$ consecutive blocks, each with $B$ positions. In block
$j$, allocate a consecutive subblock of
$b_{jd}=\lfloor Bx_{jd}\rfloor$ positions to each $d=1,\ldots,D$; the
remainder is unused. In such a subblock beginning at $a$, put

\[
m_{jd}=\max\{0,\lfloor(b_{jd}-2R)/d\rfloor\}
\]

messages at weights $a+R,a+R+d,\ldots,a+R+(m_{jd}-1)d$.
Whenever $m_{jd}>0$, these lie in the subblock with a guard of at least $R$
positions at either end. Their total count $m$ satisfies

\[
m\le B\sum_{j,d\ge1}x_{jd}/d\le M.
\]

Fill the remaining $M-m$ slots by duplicates; do not select their labels
when decoding within an active subblock. If there are no active messages,
an arbitrary constant code supplies the harmless zero lower bound.
Use the within-subblock MAP rule for the frozen common kernel
$q_{\theta_j}$, restricted to outputs in that subblock. Subblocks have
disjoint output sets, so these rules combine into a deterministic count
rule and therefore a deterministic full-output decoder. For an active
message the restriction loses probability at most $\tau_R$. By (12), its
subblock's unrestricted total success is
$1+(m_{jd}-1)A_{\theta_j}(d)\ge m_{jd}A_{\theta_j}(d)$.
The constructed rule thus has frozen total success at least
$\sum m_{jd}A_{\theta_j}(d)-M\tau_R$.

Since $m_{jd}\ge Bx_{jd}/d-(2R+2)$ and $JB\ge n-J$, division by $n$ yields

\[
S_{\rm frozen}/n
 \ge V_{J,D}(c_n)-\frac{J+JD(2R+2)}n-c_n\tau_R.
\]

All chosen normalized weights in physical block $j$ are within
$1/(2J)+J/n$ of $\theta_j$: using $B$ instead of $n/J$ shifts block starts
by less than $J/n$. Equations (10)–(11) therefore cost at most
$c_n[b_n+\lambda/(2J)+\lambda J/n]$ in normalized total success when the
original count laws are restored. Apply (17) to obtain (19).
Every encoder is an actual word of its chosen weight, for example a word
with its first $w$ bits equal to one. The construction uses no shared
randomness and no Gaussian surrogate.

For $c_n\to c>0$, the scalar infimum in (6) is $1$-Lipschitz in $c$.
First let $n\to\infty$ in (18)–(19) with $J,D,R$ fixed; then send these
three integers to infinity. Here $\tau_R\to0$ and $b_n\to0$. This proves
(5) with $U^{\rm dual}$, for every allowed triangular sequence.

### 5. Variational identity, existence and all-density properties

It remains to justify (4) and the properties needed for literal inversion.
By (13), the supremum of $F_\theta(r)-tr$ over $0\le r\le1$ is $G_\theta(t)$:
on each linear segment its maximum occurs at an endpoint, and the remaining
endpoint is $r=0$. Consequently the variational supremum in (4) is at most
$U^{\rm dual}(c)$ by weak duality.

Conversely, for any feasible $x$ in (15), put
$r_j=\sum_{d\ge1}x_{jd}/d$ and extend $r_j$ constantly across interval $j$.
Concavity gives
$F_{\theta_j}(r_j)\ge\sum_{d\ge1}x_{jd}A_{\theta_j}(d)/d$.
Equation (14) loses at most $\lambda/(2J)$ on integration. Thus the
variational supremum is at least $V_{J,D}(c)-\lambda/(2J)$.
Equation (17), followed by $J,D\to\infty$, proves (4)–(6) as identities of
values. This also establishes strong duality without assuming in advance
that an infinite-dimensional Lagrange theorem applies.

For completeness the maximum in (4) is attained. Its feasible set is weak-*
compact in $L^\infty[0,1]$; on this bounded set one can extract subsequences,
since $L^1[0,1]$ is separable. If $r_k$ converges weak-* to $r$, then for
any dyadic partition into $J$ bins, Jensen and (14) give

\[
\limsup_k\int F_\theta(r_k(\theta))d\theta
 \le\frac1J\sum_jF_{\theta_j}\left(J\int_{I_j}r(\theta)d\theta\right)
       +\frac\lambda{2J}.
\]

The conditional cell averages of $r$ converge to $r$ in $L^1$ as the dyadic
mesh shrinks. The $1$-Lipschitz property of $F$ in its density argument and
(14) make the right side converge to $\int F_\theta(r)d\theta$.
This proves upper semicontinuity and attainment. The budget constraint is
weak-* closed. These compactness facts are used only to prove a qualitative
property; the evaluator of Section 7 remains finite.

Nonnegativity and $U(0)=0$ are immediate. The value is nondecreasing by
inclusion of feasible sets, concave by mixing feasible densities, and
$1$-Lipschitz by (6), whose prices lie in $[0,1]$. For $c\ge1$, the constant
density one is feasible and pointwise maximizes $F$, proving saturation.
For every $c>0$ the value is positive: use any positive constant density not
exceeding $\min(c,1)$. Also $U(c)\le\min(c,1)$.

### 6. Strict error monotonicity and literal fixed-error capacity

For $0<\theta<1$, every integer Skellam mass is positive. Hence
$\bar A_\theta(s)$ is strictly increasing at every finite $s\ge0$.
For any $0<\alpha<1$ and $0< r\le1$ it follows that

\[
F_\theta(\alpha r)>\alpha F_\theta(r).                                 \tag{20}
\]

Take $0< c_1< c_2$ and an optimizer $r_2$ in (4) for $c_2$.
Set $\alpha=c_1/c_2$. The density $\alpha r_2$ is feasible for $c_1$.
Since $U(c_2)>0$, the set where $r_2>0$ has positive measure, and its
intersection with $0<\theta<1$ still has positive measure. Integrating
(20) gives

\[
U(c_1)>\frac{c_1}{c_2}U(c_2).
\]

Thus $U(c)/c$ is strictly decreasing for all $c>0$, including the saturated
$c>1$ region. Continuity follows from Lipschitz continuity of $U$ away from
zero. As $c\downarrow0$, the constant density $c$ gives
$U(c)/c\ge\int\bar A_\theta(1/c)d\theta\to1$; the convergence follows, even
uniformly in $\theta$, because $|D_\theta|$ is dominated by
$\operatorname{Poi}(\lambda)$ and a sufficiently long symmetric window
has mass arbitrarily close to one. The reverse inequality is $U(c)\le c$.
As $c\to\infty$, the saturated finite value divided by $c$ tends to zero.
This proves the asserted continuous strictly increasing range of $e_\lambda$.

Optimal finite-$n$ average error is nondecreasing in $M$. To see this,
retain any smaller number of messages with largest messagewise successes
in a code, redirect decoder outputs from removed messages arbitrarily to
retained ones, and renormalize the uniform prior. Their average success
cannot decrease. Taking optimal values gives the claim for both classes.
Moreover (9) gives $MP_{\rm av}\le n+1$, so admissible $M$ at error $\epsilon$
satisfy $M\le(n+1)/(1-\epsilon)$ and a largest integer exists.

For any $a>0$ small enough that $c_\lambda(\epsilon)-a>0$, apply (5) to
$M_n=\lfloor n(c_\lambda(\epsilon)-a)\rfloor$ and
$M_n'=\lceil n(c_\lambda(\epsilon)+a)\rceil$.
Their limiting errors are strictly below and strictly above $\epsilon$,
respectively. Eventually the first is feasible and the second infeasible.
Finite-$n$ monotonicity brackets $M^*$ between them. Let $a\downarrow0$.
This proves (7) under the literal $\le\epsilon$ constraint, with no
unproved exchange of an inverse and a limit. Integer-gap changes in slope
do not create an average-error plateau.

### 7. Finite exact-rational certificates

This section fixes rational inputs $\lambda,c,\eta>0$ and constructs a
certificate whose interval for $e_\lambda(c)$ has width at most $\eta$.
All computations below are rational additions, products, divisions,
comparisons and integer loops. No real-number equality oracle is used.

#### 7.1 Rational subprobability kernels

Choose an integer $R$ with $R+2>\lambda$ and put

\[
S_R=\sum_{m=0}^{R}\frac{\lambda^m}{m!},\quad
B_R=\frac{\lambda^{R+1}}{(R+1)!}
          \frac1{1-\lambda/(R+2)},\quad
\ell_R=\frac1{S_R+B_R},\quad
\beta_R=1-\ell_R S_R.                                                  \tag{21}
\]

The ratio of successive omitted exponential-series terms is at most
$\lambda/(R+2)$, so $S_R\le e^\lambda\le S_R+B_R$. Therefore
$\ell_R\le e^{-\lambda}$.
For rational $\theta$, define the finite rational mass

\[
q^-_\theta(k)=\ell_R\sum_{m=0}^{R}\frac{\lambda^m}{m!}
 \Pr\{X_1+\cdots+X_m=k\},\qquad
\Pr(X_i=-1)=\theta,\quad\Pr(X_i=1)=1-\theta.                            \tag{22}
\]

It is supported on $[-R,R]$, lies below $q_\theta$ at every integer, and has
mass exactly $1-\beta_R$, independently of $\theta$.
Let $A^-_\theta(d)$ be the sum of its $d$ largest entries, padding by zeros.
This truncated subprobability need not be assumed unimodal. Since the true
$A_\theta(d)$ is a top-$d$ sum, pointwise domination and the common mass
deficit prove

\[
0\le A_\theta(d)-A^-_\theta(d)\le\beta_R\quad(d\ge1).                   \tag{23}
\]

Sorting the finite rational list computes every required $A^-$. The gap
sequence of these top-$d$ sums is still concave, regardless of whether
$q^-_\theta$ is itself unimodal.

There is an explicit cutoff bound. The elementary factorial estimate
$m!\ge(m/e)^m$ and $e<3$ show that when
$R\ge\max\{1,\lceil6\lambda\rceil\}$,
$B_R<2^{-R}$ and hence $\beta_R<2^{-R}$.
Thus for any rational $b>0$, taking additionally $2^{-R}\le b$ ensures
$\beta_R\le b$. The latter integer condition is checked exactly; the
cutoff is at most the maximum of $1,\lceil6\lambda\rceil$ and the least
nonnegative integer $h$ with $2^h\ge1/b$.

#### 7.2 Finite primal and dual witnesses

Use $\theta_j=(2j-1)/(2J)$. Replace $A$ by $A^-$ in (15), obtaining a finite
rational LP. A primal witness consists of nonnegative rational $x_{jd}$
with the stated row sums and budget. A dual witness consists of rational
$t\in[0,1]$ and $z_j\ge0$ such that

\[
z_j\ge\frac{A^-_{\theta_j}(d)-t}{d}\quad(1\le d\le D).                 \tag{24}
\]

Write

\[
P=\frac1J\sum_{j,d\ge1}x_{jd}\frac{A^-_{\theta_j}(d)}d,
\qquad Q=ct+\frac1J\sum_jz_j.
\]

For any such witnesses, not only optimal ones, (14), (17) and (23) imply

\[
\boxed{\quad
\max\{0,P-\lambda/(2J)\}\le U_\lambda(c)
\le\min\{c,1,Q+\beta_R+1/(D+1)+\lambda/(2J)\}.
\quad}                                                               \tag{25}
\]

For the lower bound, a primal mixture gives a feasible step density and
true $F$ dominates its mixture payoff; composition freezing costs at most
$\lambda/(2J)$. For the upper bound, the true finite LP optimum exceeds
the subprobability LP by at most $\beta_R$: equivalently the true and lower
finite dual $G$ functions differ by at most $\beta_R$. Use (17) and weak
finite duality with (24). These arguments also justify (25) when a witness
is suboptimal. Reversing the success bounds and dividing by $c$ gives a
certified interval for $e_\lambda(c)$.

An exact optimizing witness can be found without a floating-point LP solver.
For each $j$, form the concave polygon through $(0,0)$ and
$(1/d,A^-_{\theta_j}(d)/d)$, $d=D,D-1,\ldots,1$.
Its marginal slopes are nonincreasing, in $[0,1]$. Each segment has resource
capacity equal to its horizontal length divided by $J$. Sort all segments
by descending slope, preserving within-row precedence when slopes tie,
and fill resource up to $\min(c,1)$. This produces densities $r_j$ and
mixtures of the two adjacent polygon vertices in each row. If $c\ge1$,
take $t=0$; otherwise take the threshold slope where the resource filling
stops. The supporting-line property of every concave polygon gives
$z_j=\max_d\{0,(A^-_j(d)-t)/d\}$ and $P=Q$. All of these checks are rational.
For $c<1$ the budget is used exactly, including zero-slope segments if
necessary. Degenerate ties do not require choosing a unique optimizer.

For a requested width $\eta$ in the error frontier, put $b=c\eta/4$.
It suffices to choose

\[
J=\max\{1,\lceil4\lambda/(c\eta)\rceil\},\qquad
D=\max\{1,\lceil4/(c\eta)\rceil\},\qquad
R\ge\max\{1,\lceil6\lambda\rceil,h\},\quad 2^{-h}\le b.                \tag{26}
\]

Then with $P=Q$, the un-clipped width in (25) is at most
$\beta_R+1/(D+1)+\lambda/J\le3c\eta/4$; clipping can only narrow it.
The returned error interval therefore has width at most $\eta$.
The construction needs $J$ kernels, each computable by at most $R$ steps
of a two-neighbor rational random-walk recursion, sorting $2R+1$ masses,
and sorting $JD$ marginal segments. These are explicit finite dimensions
independent of the original blocklength $n$. Fraction bit lengths may grow;
no unsupported complexity claim about a unit-cost real-arithmetic model is
made. Rational bit arithmetic and its termination are the computational
model.

The accompanying solver writes witnesses. Its verifier regenerates (21)–(22)
and all top-$d$ sums from the rational inputs, checks primal and dual
feasibility, checks the reported arithmetic, and verifies the requested
interval width. A failed or edited witness cannot be accepted merely because
floating-point primal and dual values are close.

#### 7.3 Reproducible arithmetic checkpoint

`code/average_frontier_certificate.py` implements the rational construction,
optimizer and checker using only the Python standard library. From the case
root, `python code/average_frontier_certificate.py demo` regenerates
`results/average_frontier_certificates.json`. The separate command
`python code/average_frontier_certificate.py verify results/average_frontier_certificates.json`
regenerates every probability table and verifies the saved witnesses.

Four representative rational inputs were generated and checked. Every finite
LP primal–dual gap is **exactly zero**, and every returned error interval has
exact rational width below the requested $1/10$. For orientation, their
endpoints rounded outward to six decimal places are:

| $\lambda$ | $c$ | $(J,D,R)$ | Certified interval for $e_\lambda(c)$, outward rounded |
|---:|---:|---:|---:|
| $1/4$ | $1/2$ | $(20,80,7)$ | $[0.029134,\ 0.078826]$ |
| $1$ | $3/4$ | $(54,54,6)$ | $[0.409943,\ 0.458989]$ |
| $3$ | $1$ | $(120,40,18)$ | $[0.727973,\ 0.777364]$ |
| $1$ | $5/4$ | $(32,32,6)$ | $[0.617301,\ 0.666612]$ |

The last two inputs also check saturation and densities beyond one; the main
fixed-error range remains $\epsilon<1/2$. The authoritative bounds are
the exact fraction strings in the JSON. This arithmetic verification concerns the average-error reduction
proved above. The maximal-error certificates are given in Modules O–R.

## Module B. Original-channel reductions and ordered local decisions

### 1. Finite original-channel reductions

Let P_w(k) be the count law for a deterministic binary input of weight w. Conditional on count k, the full permuted output is uniform on N_k=binom(n,k) words, independently of the message. The established count identity is Y_w=w+Bin(n−w,δ)−Bin(w,δ), with independent terms. Random seeds of the encoder and decoder are private and independent.

#### R1. Messagewise encoder derandomization

For any fixed randomized decoder, a randomized encoder can be replaced by a deterministic encoder without decreasing any message's success.

**Proof.** For message m the success is a convex combination, over its input x, of the finitely many numbers sum_z W_n(z|x)d_m(z). Choose a maximizing x separately for each m. No distinct-input restriction is used. ∎

Averaging a decoder within each output type gives d_m(k)=N_k^(−1)sum_{|z|=k}d_m(z), preserving every message's success. This produces a randomized count decoder, not necessarily a deterministic one.

#### R2. Average-error equality at finite n

For every n,M,δ, E_av^D=E_av^P, and their average-error M* values coincide.

**Proof.** Apply R1. For the resulting deterministic encoder, at each count choose a label with the largest count likelihood. This deterministic count MAP rule maximizes average success under the uniform message prior and is a valid deterministic full-output rule. It weakly dominates the starting P code in average success. The reverse inequality follows from D⊂P. Repeated weights remain permitted and may correspond to sacrificed labels. ∎

#### R3. Same-M deterministic simulation below error one half

If every success of a P code is strictly greater than 1/2, a D code with the same n,M,δ has each error at most the original error plus

\[
\kappa_n=2\delta+1/n. \tag{R3.1}
\]

Therefore, whenever E_max^P(n,M,δ)<1/2,

\[
0\le E_{\max}^D-E_{\max}^P\le\kappa_n. \tag{R3.2}
\]

**Proof.** After R1, all weights are distinct: two labels sharing one output law have success sum at most one under one decoder. Symmetrize to d_m(k). For each interior count 1≤k≤n−1, take integer allocations a_m summing to N_k with |a_m−N_kd_m(k)|≤1 (take floors and distribute the remaining units). Assign the N_k equally likely output words deterministically in these amounts. For each label, all interior counts together lose at most 1/n success, since N_k≥n.

Assign the unique all-zero output to the weight-zero label if present, otherwise arbitrarily; assign the all-one output analogously to the weight-n label. A label with the corresponding endpoint weight cannot lose there. For every other weight, P_w(0)=δ^w(1−δ)^(n−w)≤δ when w≥1, and P_w(n)≤δ when w≤n−1. The endpoint loss is at most 2δ per message. This proves the construction, with no factor M and no deleted messages. The private optimum is attained by compactness of its finite stochastic-matrix parameter sets, so applying the construction to an optimizer proves (R3.2). ∎

For fixed ε∈(0,1/2) and κ_n<ε, the precise consequence is

\[
M^*_{\max,P}(n,\epsilon-\kappa_n,\delta)
\le M^*_{\max,D}(n,\epsilon,\delta)
\le M^*_{\max,P}(n,\epsilon,\delta). \tag{R3.3}
\]

When nδ_n→λ, risks along the same sequence with a limit strictly below 1/2 coincide in D and P, with an O(1/n) bound. This does not by itself prove literal fixed-ε equality at an atomic threshold, or equality of branches with error at least 1/2.

### 2. Obstruction checks

#### C1. The critical density c=1 need not have a universal single risk

For 0<λ< log 2 and every nδ_n→λ, both classes C∈{D,P} satisfy

\[
\limsup_n E_{\max}^C(n,n+1,\delta_n)\le1-e^{-\lambda}<1/2,
\qquad E_{\max}^C(n,n+2,\delta_n)\ge1/2. \tag{C1.1}
\]

**Proof.** R1 and the identical-law argument show that success greater than 1/2 requires at most n+1 distinct weights. For n+1 messages, use every weight and decode the output count. Every label succeeds on the no-flip event; the endpoint labels succeed exactly on that event. This D code has maximal error 1−(1−δ_n)^n, tending to 1−e^(−λ). ∎

Both message sequences have M_n/n→1; compactness of the bounded risk sequences gives separated attainable subsequential limits. This preliminary obstruction alone does not establish the optimality of the all-weights code or identify the overloaded limit. Module I proves the complete two-point critical set and the exact finite threshold in the present intensity range.

#### H1. All unweighted subset capacities still do not suffice

For local rows q_i, success at least s for every label implies the necessary inequalities

\[
|A|s\le G(A):=\sum_y\max_{i\in A}q_i(y)\quad(A\subseteq[M]). \tag{H1.1}
\]

They are not sufficient, even for two consecutive positions of a full-support interior Skellam channel.

**Proof.** First take q=Poi(1/2), centers 0,1, and p=e^(−1/2). Singleton capacities are one, and G({0,1})=1+p, since row 0 wins at count 0 and row 1 wins at every positive count. Thus s=3/4 passes all unweighted conditions.

The prior (2/3,1/3) instead bounds the minimum success by

\[
B=\sum_y\max\{(2/3)q(y),(1/3)q(y-1)\}=(2p+1)/3<3/4. \tag{H1.2}
\]

The first row wins at zero, there is a tie at one, and the second wins above one. This bound is attained: assign count zero to label 0 and a fraction 2(1−p)/(3p) of count one to label 0, assigning all remaining probability to label 1. Both successes then equal B.

Now choose θ=1/100 and λ=1/2, giving q_θ=Skellam(0.495,0.005). Couple it to Poi(0.5) by changing the sign of negatively marked jumps of a common total Poisson process. Each shifted row changes in TV by less than 1/200. A Bayes success changes by at most that amount, and G for two rows by at most 1/100. The elementary exponential series bounds give

\[
13/8< e^{1/2}<1+1/2+\frac{1/8}{1-1/6}=33/20,
\quad\text{hence}\quad20/33< p<8/13.
\]

For the upper series bound, successive term ratios starting with the quadratic term are at most 1/6 and later strictly smaller. Therefore the interior prior bound is strictly less than 29/39+1/200<3/4, while its two-label capacity is greater than 1+20/33−1/100>3/2. All subsets pass but the target is infeasible. ∎

This refutes interval-only Hall sufficiency as well. Weighted Bayes duality is classical; the example is an obstruction to an insufficient proposed simplification, not a solution of the density problem.

### 3. Local experiment and ordered complete class

Let q be a strictly positive mass function on Z with

\[
q(k)^2>q(k-1)q(k+1)\qquad(k\in\mathbb Z). \tag{L0.1}
\]

The local channel is x+D, x∈Z, D∼q. Introduce independent U∼Unif[0,1). The CDF F of D+U obeys

\[
F(k+u)=\sum_{j< k}q(j)+u q(k),\quad0\le u\le1. \tag{L0.2}
\]

F is continuous and strictly increasing; write Q=F^(−1) and μ=Q(1/2). The jitter represents private decision randomization and contains no message information.

For Skellam with both Poisson means positive, (L0.1) follows from the Bessel mass formula and Baricz, Supplementary reference 3, Theorem 2.1: I_k(u)^2>I_(k−1)(u)I_(k+1)(u) for u>0, using I_−k=I_k. This strict log-concavity is an existing tool. The global argument may restrict to θ∈[a,1−a], a>0, so it need not assert continuity of endpoint Poisson greedy maps.

#### L1. Ordered interval decoders attain the fixed-codebook minimax value

For fixed x_1<⋯< x_M, an optimal minimum-success decoder has intervals with ordered boundaries −∞=b_0≤⋯≤b_M=∞ on the jittered observation, and successes

\[
s_i=F(b_i-x_i)-F(b_{i-1}-x_i). \tag{L1.1}
\]

**Proof.** The attainable success-vector set is compact and convex. For compactness, take a coordinatewise convergent decoder subsequence on the countable output space and use the summability of its finitely many row laws; convexity is decoder randomization. Finite-dimensional minimax gives the familiar dual

\[
t_* =\min_{a\in\Delta_M}\sum_y\max_i a_i q(y-x_i). \tag{L1.2}
\]

To avoid an unjustified strictly positive least-favorable-prior assumption, first constrain a_i≥η, where 0<η<1/M. The corresponding primal objective is η sum_i s_i+(1−Mη)min_i s_i. Its saddle value is at least t_*, and its optimal decoder has minimum success at least t_*−Mη, since the objective exceeds the minimum success by at most Mη.

At its saddle prior all weights are positive, and the decoder selects only weighted MAP maximizing labels. Strict log-concavity makes q(y−x_i)/q(y−x_j) strictly increasing in integer y whenever i>j. Hence at counts y< z every maximizing label at y is no greater than every maximizing label at z. The contrary would violate the strict ratio inequality. Within a single count atom, assign the decoder's label fractions to consecutive pieces of U in increasing label order. This preserves all successes because each row's density is constant on that atom. The resulting rule is globally an ordered interval rule; it can have empty intervals.

Let η↓0 and extract a subsequence of its M−1 boundaries in the compact extended real line. Formula (L1.1) is continuous under this convergence, including infinite endpoints, so the limiting ordered rule has minimum success at least t_*. ∎

**Subprobability common-window variant.** Restricting all rows to one finite consecutive count window, without renormalizing them, leaves the compact success-set argument and likelihood-ratio order unchanged. The same proof gives an ordered rule within its jittered window. Alternatively, any truncated sub-decoder can be completed outside the window to a decoder for the full experiment without reducing success; all full-experiment upper bounds below apply directly. Individual row normalization would change the target and is not used.

#### L2. A success interval above one half contains the shifted median

For s>1/2, if [a,b) has q-shift-x probability at least s, then

\[
a< x+\mu< b. \tag{L2.1}
\]

**Proof.** F(a−x)≤1−s<1/2 and F(b−x)≥s>1/2, and F is strictly increasing. ∎

Thus centers of consecutive disjoint success intervals are strictly increasing, even when separately chosen. In particular they are distinct integers. This is the precise reason a center-free greedy state is valid for s>1/2; it is not asserted for s≤1/2.

### 4. Greedy quantile lift

For a left boundary a and integer x define

\[
B_{s,x}(a)=x+Q(F(a-x)+s)
\quad\text{if }F(a-x)+s<1,
\]

and B_(s,x)(a)=+∞ otherwise. Put

\[
T_s(a)=\min_{x\in\mathbb Z}B_{s,x}(a). \tag{L3.1}
\]

The equality case is infinite because full support requires an infinite right endpoint to collect all remaining mass.

#### L3. Lift properties and exact greedy optimality

T_s is finite, continuous, strictly increasing, jointly continuous in (a,s)∈R×(1/2,1), strictly increasing pointwise in s, and satisfies T_s(a+1)=T_s(a)+1 and T_s(a)>a. Each minimum is attained by an integer center and its interval has probability exactly s.

**Proof.** A sufficiently large positive x is feasible. As x→∞, B_(s,x)(a)=x+Q(s+o(1))→∞; sufficiently negative x is infeasible. Only finitely many branches can compete below any fixed feasible upper bound, so the minimum is attained.

For a_2>a_1, choose a minimizing branch at a_2. It is feasible at a_1 and strictly increases, so T_s(a_2)>T_s(a_1). The same comparison proves strict increase in s. Translation by one is absorbed by replacing x by x+1, and positive success requires positive interval length.

For continuity restrict (a,s) to a compact neighborhood. One sufficiently large fixed center supplies a uniform finite upper bound. Competitors are bounded above by this bound minus min Q(s), and bounded below by feasibility F(a−x)<1−s. Thus only finitely many branches matter locally. Finite branches are continuous and tend to infinity as their CDF argument reaches one, which cannot create a finite jump of their minimum. The exact success follows from F(Q(u))=u. ∎

If a_0<⋯< a_K is any consecutive chain whose intervals each achieve success at least s for some integer center, then

\[
T_s^j(a_0)\le a_j\quad(1\le j\le K). \tag{L3.2}
\]

Indeed each right boundary is at least T_s of its left boundary, and monotonicity permits induction. Conversely, iterating T_s yields exactly-s intervals and, by L2, strictly increasing centers. Hence greedy optimality does not assume equal gaps, periodicity, or preselected centers.

#### L4. Translation number and finite-iteration error

There is a number ρ_s≥1, independent of a, with

\[
\rho_s=\lim_{K\to\infty}\frac{T_s^K(a)-a}{K},
\qquad |T_s^K(a)-a-K\rho_s|\le1. \tag{L4.1}
\]

It is nondecreasing and continuous in s.

**Proof.** The existence and unit displacement bound are classical monotone degree-one-lift facts (Supplementary references 6 and 7); a short argument also fixes the constants. Let u_K=sup_a(T_s^K(a)−a) and ell_K=inf_a(T_s^K(a)−a). Reducing two arguments modulo one and using monotonicity gives u_K−ell_K≤1. Composition makes u_K subadditive and ell_K superadditive, so their normalized limits exist and their gap at most 1/K makes the limits equal. Call the common limit ρ_s. The subadditive/superadditive bounds give ell_K≤Kρ_s≤u_K, proving (L4.1).

For a greedy chain, L2 gives x_1>a_0−μ, x_K≥x_1+K−1, and a_K>x_K+μ. Thus a_K−a_0>K−1 and ρ_s≥1. Pointwise order of lifts implies order of iterates and of ρ. For continuity, at any fixed K the normalized displacement is continuous in s by L3 and approximates ρ uniformly to within 1/K. First choose K large, then vary s slightly. This includes rational rotation plateaus. ∎

In particular rigorous enclosures of K finite iterates give

\[
\frac{T_s^K(a)-a-1}{K}\le\rho_s
\le\frac{T_s^K(a)-a+1}{K}. \tag{L4.2}
\]

Floating-point iterates alone are not such enclosures. The probability, quantile and iterative arithmetic certificates used with these enclosures are supplied in Modules O–Q.

### 5. Exact optimal local density with a uniform finite-window bound

Let N_q(L,s) be the largest number of messages whose integer centers lie in [0,L], with arbitrary private-randomized encoders/decoders and every success at least s>1/2. Here L≥0 is integer. Duplicate centers are allowed in the definition but excluded after encoder derandomization by the success requirement.

#### Theorem L5. Local packing equals reciprocal translation number

\[
\left\lfloor\frac L{\rho_s}\right\rfloor
\le N_q(L,s)
\le\frac{L+1}{\rho_s}+2
\le\frac L{\rho_s}+3. \tag{L5.1}
\]

Consequently the optimal local density is

\[
\alpha_q(s)=\lim_{L\to\infty}N_q(L,s)/L=1/\rho_s\in(0,1]. \tag{L5.2}
\]

**Upper bound.** After encoder derandomization, sort the distinct centers 0≤x_1<⋯< x_M≤L and use L1 to choose an ordered decoder. For M≥3 discard its first and last intervals. By L2 its remaining boundary span obeys b_(M−1)−b_1< x_M−x_1≤L. L3 and L4 then give

\[
(M-2)\rho_s-1
\le T_s^{M-2}(b_1)-b_1
\le b_{M-1}-b_1< L.
\]

This proves the asserted bound; M≤2 is immediate. The last inequality in (L5.1) uses ρ_s≥1.

**Lower bound.** Set K=floor(L/ρ_s), and start a greedy chain at a_0=μ. Its centers are strictly increasing positive integers by L2, and

\[
x_K< a_K-\mu\le K\rho_s+1\le L+1.
\]

Thus all centers lie in {1,…,L}. Assign the consecutive finite greedy intervals to their labels and distribute all remaining outputs arbitrarily. Each message succeeds with probability at least s. For K=0 the lower bound is vacuous. ∎

This optimizes over all codebooks and randomized decisions, not only periodic or equal-gap codes. The approximation error in the count is bounded by a constant independent of q,s,L. No statement that a finite-period optimizer exists is used.

**Output-window construction.** An interval [a,b] of length H≥1 contains at least floor((H−1)/ρ_s) complete greedy intervals because T_s^K(a)−a≤Kρ_s+1. Their centers lie between a−μ and b−μ. This form allows the global construction to reserve guard bands and keep decoding intervals of different macro-bins disjoint.

**Truncated-window converse.** A common-window sub-decoder with every retained success at least s can be completed to a full decoder without reducing any success. Therefore (L5.1) applies directly to its center span, without renormalizing row masses. For a macro-bin genie, freezing whole count rows in TV also permits applying (L5.1) without output truncation at all.

### 6. Continuity on interior Skellam parameter sets

Fix λ>0. For q_θ=Skellam(λ(1−θ),λθ), the lifts T_(θ,s) depend continuously on (θ,s), uniformly for a∈[0,1], on compact subsets of (0,1)×(1/2,1). The corresponding ρ_(θ,s) and α_(θ,s) are continuous.

**Proof outline with all compactness requirements.** The common-total-Poisson coupling gives TV continuity of q_θ, hence uniform CDF continuity. On a compact θ,s set, the bound |D|≤Poi(λ) gives uniform quantile bounds away from probability zero and one. One far-right integer center supplies a uniform finite candidate endpoint. Feasibility and this endpoint bound restrict all competing centers to one finite set. At their bounded relevant right endpoints, the jitter density is bounded below by the minimum of finitely many positive q_θ(k), uniformly on the compact θ-range. The inverse-CDF branches relevant to the minimum are therefore jointly continuous; a branch reaching level one diverges and cannot disrupt the bounded minimum. This proves uniform lift continuity. Finite iterates inherit it, and the 1/K estimate proves continuity of ρ. Since ρ≥1, reciprocals are continuous as well. ∎

Explicit bounds for competing centers, relevant quantiles, positive cell masses and iterative arithmetic are supplied in Modules O and P; Module Q supplies the input-explicit fixed-density inverse budget. The present qualitative lemma is used only for continuity. At θ=0 or 1 the full-support assumption fails; no endpoint-map continuity is asserted here. The global construction and certificate bounds control the omitted endpoint composition bands explicitly.

## Module C. Complete local packing at every positive success

### A. Model and notation

Let q be a strictly positive, strictly log-concave mass function on Z. The local row with center x in Z is q(y-x). Introduce a single independent U uniform on [0,1), representing private decoder randomization. The density of D+U is

\[
 f(t)=q(\lfloor t\rfloor),\qquad
 F(k+u)=\sum_{j< k}q(j)+u q(k),\quad 0\le u\le1.
\]

Thus F is continuous, strictly increasing, and 1-Lipschitz. Write Q=F^{-1} on (0,1).

A finite code may repeat centers. The decoder may randomize, and encoder randomness is private and independent of decoder randomness. For integer L>=0, N_q(L,s) denotes the largest number of messages with all centers in {0,...,L} and all success probabilities at least s. Encoder randomization over this set is also allowed in its definition.

The same finite-message derandomization proved in Module B applies: fixing the decoder, choose separately for each label a center maximizing its success. Every success weakly increases. Consequently repeated deterministic centers suffice. If r labels share one center and every label succeeds with probability at least s, then

\[
 r s\le1,\qquad r\le \lfloor 1/s\rfloor.                 \tag{A.1}
\]

This follows by summing their disjoint decoder probabilities under their common row. It does not justify forbidding repeats when s<=1/2.

### B. Ordered complete class with repeated centers

**Lemma B.1.** Fix a multiset of centers x_1<=...<=x_M. Its optimal minimum success is attained by an ordered interval decoder on the jittered observation, with consecutive boundaries

\[
 -\infty=b_0\le b_1\le\cdots\le b_M=\infty.
\]

The success of label i is F(b_i-x_i)-F(b_{i-1}-x_i). This holds for all M and all success levels.

**Proof.** The attainable success-vector set is compact and convex. Compactness follows by a diagonal subsequence of decoder probabilities on the countable output space and dominated convergence under the finitely many summable rows; convexity is decoder randomization. Its ordinary minimax dual is the weighted Bayes success

\[
 \min_{a\in\Delta_M}\sum_y\max_i a_i q(y-x_i).
\]

For 0< eta<1/M, constrain a_i>=eta. Writing a_i=eta+(1-M eta)b_i identifies its primal objective as
eta times the sum of successes plus (1-M eta) times their minimum.
At a saddle point the minimum success is at least t_*-M eta, where t_* is the original optimum. Since independent uniform guessing gives t_*>=1/M, choose eta<1/(2M^2). Every label then has strictly positive success.

The saddle decoder is supported on weighted-MAP maximizing labels. Labels with the same center must have the same prior weight: otherwise any label with smaller weight is strictly dominated at every output, so has zero success, a contradiction. Collapse each equal-center group temporarily.

Strict log-concavity makes the likelihood ratio between two distinct integer centers strictly increasing in integer y. Therefore a higher-center group cannot maximize at an earlier count while a lower-center group maximizes at a later count. Within each count, arrange the groups' decoder fractions in increasing center order on the interval of jitter values U. This preserves each group's aggregate success and gives ordered, contiguous group intervals.

Within one such group, all rows are identical. The sum of the original individual successes equals that group's probability mass under its common row. Because the jittered common distribution is atomless, split its contiguous interval by cumulative probability into consecutive subintervals having exactly those original individual successes, in any fixed order of the repeated labels. This preserves every success and creates an ordered individual-label rule.

Finally let eta decrease to zero. Extract a subsequence of the M-1 boundaries in the compact extended real line. Continuity of F, including its limits at infinity, passes the successes to the limit. The resulting ordered decoder has minimum success at least t_*, and hence is optimal. ∎

For a common finite observation window, one can complete any sub-decoder outside that window without decreasing success. Therefore the full-experiment upper bounds below also apply to truncated, unnormalized rows. No separate normalization of the rows is permitted.

### C. Greedy centers remain ordered for all s>0

For finite a and integer x, set

\[
 B_{s,x}(a)=x+Q(F(a-x)+s)
\]

when F(a-x)+s<1, and set it to infinity otherwise. Define

\[
 T_s(a)=\min_{x\in\mathbb Z}B_{s,x}(a).                \tag{C.1}
\]

At each minimum choose the smallest integer minimizing center.

**Lemma C.1.** The minimum is finite and attained. T_s is strictly increasing and continuous in a, jointly continuous in (a,s) in R times (0,1), and

\[
 T_s(a+1)=T_s(a)+1,\qquad T_s(a)\ge a+s,              \tag{C.2}
\]
\[
 T_{s_2}(a)\ge T_{s_1}(a)+(s_2-s_1)
       \quad(0< s_1< s_2<1).                          \tag{C.3}
\]

Every selected interval [a,T_s(a)) has row probability exactly s.

**Proof.** A sufficiently large positive x is feasible. As x tends to positive infinity, B_{s,x}(a)>=x+Q(s) tends to infinity; sufficiently negative x is infeasible. This leaves finitely many competitors below a fixed finite candidate. On a compact neighborhood of (a,s), one fixed positive center supplies a uniform finite candidate, feasibility bounds competitors below, and the candidate endpoint bounds them above. Thus a finite set suffices locally. Its finite branches are continuous, with value tending to infinity as their probability argument tends to one, so their minimum is continuous.

Choose a minimizing branch at a larger a to obtain strict increase in a, since that branch is feasible and strictly smaller at the smaller a. Translation equivariance follows by replacing x with x+1. Since f<=1, collecting probability s takes length at least s. Also Q(v)-Q(u)>=v-u, so every branch feasible at s_2 exceeds its s_1 value by at least s_2-s_1. Taking minima, including the possibly larger feasible set at s_1, proves (C.3). ∎

**Lemma C.2.** The smallest minimizing centers along a greedy chain
a_j=T_s(a_{j-1}) are nondecreasing, for every s in (0,1).

**Proof.** Consider two successive intervals I_1=[a,b), I_2=[b,c) with selected centers x and y. Both selected row probabilities equal s. Suppose x>y. Integer-shift log-concavity implies TP2 of the jittered rows: the ratio f(t-x)/f(t-y) is nondecreasing in t. Integrating the pointwise cross-product inequality over I_1 times I_2 gives

\[
 P_x(I_1)P_y(I_2)\le P_y(I_1)P_x(I_2).
\]

Hence s^2<=A B, where A=P_y(I_1), B=P_x(I_2).

If A>s, center y can attain s strictly before b, contradicting first-step minimality. If A=s, y is a first-step minimizing center smaller than x, contradicting the prescribed tie rule. If A< s, then B>s, so center x can attain s on I_2 strictly before c, contradicting second-step minimality. These exhaust all cases. Positive density and finite endpoints justify strict advancement whenever the mass is strictly larger. Thus x<=y. ∎

This argument replaces the median argument and permits repeats. A repeated center automatically appears in one consecutive block of the chain, with at most floor(1/s) labels by (A.1). No assumption of equal gaps or periodic centers has been made.

For every feasible consecutive interval chain with left endpoint a_0 and successive right endpoints b_j, each b_j is at least T_s(b_{j-1}). Induction gives

\[
 T_s^j(a_0)\le b_j.                                 \tag{C.4}
\]

Conversely the greedy chain is a valid code, by Lemma C.2. Together with Lemma B.1 this is an exact decision and center-selection reduction.

### D. Translation number and local density

Classical monotone degree-one lift theory supplies rho_s, independent of a, with

\[
 \left|T_s^m(a)-a-m\rho_s\right|\le1,\qquad
 \rho_s=\lim_m\frac{T_s^m(a)-a}{m}.                   \tag{D.1}
\]

For completeness, the maximum and minimum displacements of T_s^m differ by at most one; their sequences are subadditive and superadditive. Their normalized limits coincide, yielding (D.1). By (C.2),

\[
 \rho_s\ge s>0.                                      \tag{D.2}
\]

The stronger rho_s>=1 applies only when s>1/2. Order of lifts makes rho nondecreasing in s. Joint continuity of finite iterates and the uniform 1/m error show that rho_s is continuous for all s in (0,1), including plateaus. Thus alpha_q(s)=1/rho_s is continuous, nonincreasing, and at most 1/s.

Define

\[
 \ell_s=Q(s),\quad h_s=Q(1-s),\quad
 R_s=\max\{h_s-\ell_s,0\}.                            \tag{D.3}
\]

**Theorem D.1.** For every integer L>=0 and s in (0,1),

\[
 \left\lfloor\frac{(L-R_s)_+}{\rho_s}\right\rfloor
 \le N_q(L,s)
 \le \frac{L+R_s+1}{\rho_s}+2.                        \tag{D.4}
\]

In particular,

\[
 \lim_{L\to\infty}\frac{N_q(L,s)}L=\frac1{\rho_s},
 \qquad
 -\frac{R_s}{\rho_s}-1
 \le N_q(L,s)-\frac L{\rho_s}
 \le\frac{R_s+1}{\rho_s}+2.                           \tag{D.5}
\]

**Upper bound.** Derandomize the encoder and use Lemma B.1 for the sorted multiset of centers in [0,L]. If M>=3, the first message's success implies
b_1>=x_1+ell_s, and the last message's success implies
b_{M-1}<=x_M+h_s. Therefore

\[
 b_{M-1}-b_1\le L+h_s-\ell_s\le L+R_s.
\]

Apply (C.4) to the M-2 middle intervals and (D.1) to obtain
(M-2)rho_s-1<=L+R_s. For M<=2 the displayed upper bound is immediate.

**Lower bound.** Put K=floor((L-R_s)_+/rho_s). If K=0 there is nothing to prove. Start the greedy chain at a_0=h_s. For every finite exactly-s interval with center x, positivity of both omitted tails implies

\[
 x>a-h_s,\qquad x< b-\ell_s.                           \tag{D.6}
\]

Thus the first center is a positive integer, and all later centers are no smaller by Lemma C.2. Also

\[
 x_K< a_K-\ell_s
 \le h_s-\ell_s+K\rho_s+1
 \le L+1.
\]

Every center is therefore an integer in {1,...,L}. Assign the finite greedy intervals to the K labels and distribute observations outside them arbitrarily. Every success is at least s. The bounds in (D.5) follow, including L< R_s where the stated lower discrepancy is negative. ∎

An output interval [a,b] of length H>=1 contains at least
floor((H-1)/rho_s) complete greedy intervals. Their centers lie in

\[
 (a-h_s,\ b-\ell_s).
\]

This supplies finite guards for a global construction. Unlike the s>1/2 median form, the guard width now depends on the two success quantiles.

For the interior Skellam family, |D| is bounded in coupling by Poi(lambda). This gives explicit uniform quantile and R_s bounds. For rational lambda,s, put A=ceil(lambda) and choose an integer K>=0 with

\[
 3^A/2^{K+1}<\tfrac12\min(s,1-s).
\]

The elementary bound E[2^{Poi(lambda)}]=exp(lambda)<3^A gives a tail bound beyond K. Both Q(s) and Q(1-s) lie in (-K,K+1), so R_s<2K+1. This choice uses rational comparisons and gives a finite, n-independent boundary constant. It does not replace the separate probability/quantile arithmetic certification needed to evaluate T.

### E. Interior parameter continuity

Fix compact ranges 0< lambda_min<=lambda<=lambda_max, theta in [a,1-a] with a>0, and s in [s_min,s_max] contained in (0,1). Skellam rows have a uniform Poisson absolute-tail bound and strictly positive masses on every fixed finite integer window. Their masses and CDFs vary continuously, uniformly on such windows; coupling gives uniform CDF continuity as well.

As in Lemma C.1, a fixed far-right center supplies a uniform finite candidate, and only finitely many centers can compete on these compact ranges. At the bounded endpoint/center differences relevant to those competitors, the jitter density has a positive uniform lower bound. The inverse-CDF branches relevant to the minimum are consequently jointly continuous; a branch reaching probability one tends to infinity and cannot affect a bounded minimum. Thus T is jointly continuous uniformly in a modulo one. Equation (D.1), first fixing m and then letting m grow, implies joint continuity of rho. Since rho>=s_min, alpha=1/rho is jointly continuous.

No continuity of the reflected-Poisson endpoint lift is asserted by this argument. For a candidate global integral

\[
 C_\lambda(s)=\int_0^1\alpha_{\lambda,\theta}(s)\,d\theta,
\]

the endpoints have measure zero, interior continuity holds at every theta in (0,1), and alpha<=1/s_min locally in s. Dominated convergence therefore proves continuity of this integral in s in (0,1), without an endpoint-lift continuity assumption. This does not itself prove that the integral equals the original-channel capacity.

### F. Original-channel D/P reduction at every fixed success

Let N_n^P(s) and N_n^D(s) denote maximum original code sizes at per-message success at least s. These are success-threshold versions of M*.

**Lemma F.1.** For n>=2, 0< delta<1, 0< s<1, and kappa_n=2delta+1/n,

\[
 N_n^D(s-\kappa_n)
 \ge N_n^P(s)-2\lfloor1/s\rfloor                     \tag{F.1}
\]

whenever s>kappa_n, with a nonpositive right side interpreted as the trivial bound.

**Proof.** Fix a P code and derandomize its encoder messagewise. At most floor(1/s) messages have any given input weight by (A.1). Delete all labels of weight 0 or n, losing at most 2floor(1/s) labels. If none remain the claimed bound is trivial. Reassign the deleted labels' decoder probabilities arbitrarily among retained labels, so retained successes do not decrease, and symmetrize by output count.

For an interior output count k, assign the binom(n,k) equally likely full output words among retained labels in integer amounts whose differences from their desired fractional amounts have absolute value at most one. Since binom(n,k)>=n, the total success loss of any retained label from interior counts is at most 1/n, without a factor equal to the number of labels.

Assign each of the two endpoint output words arbitrarily. Every retained input weight w lies between 1 and n-1, so P_w(0)<=delta and P_w(n)<=delta. Thus its additional endpoint loss is at most 2delta. All retained messages have deterministic input words and deterministic full-output decoding, and succeed with probability at least s-kappa_n. ∎

**Corollary F.2 (conditional on the global P formula).** Suppose n delta_n tends to lambda and, for every fixed t in (0,1), N_n^P(t)/n tends to a continuous function C_lambda(t). Then for every fixed s in (0,1),

\[
 N_n^D(s)/n\longrightarrow C_\lambda(s).              \tag{F.2}
\]

Indeed, for fixed h>0 with s+h<1, eventually kappa_n< h. Apply (F.1) at s+h, divide by n, and use monotonicity to get
liminf N_n^D(s)/n>=C_lambda(s+h). Send h down to zero and use N_n^D(s)<=N_n^P(s).

This argument uses a fixed positive margin before taking its limit. It does not assume uniform convergence at the moving threshold s+kappa_n. Without continuity, it yields only the corresponding right-limit lower bound and pointwise upper bound.

Deleting a bounded number of labels can cross a critical cardinality. Consequently (F.1)-(F.2) do not imply equality of E_max^D(n,M_n,delta_n) and E_max^P(n,M_n,delta_n) at the same M_n when success is at most one half, nor equality of all critical attainable-risk sets. The earlier same-M result for success strictly above one half remains a separate, stronger reduction in that region.

## Module D. The original-model global construction and converse

### 1. Statement and definitions

Fix a finite intensity lambda > 0. For theta in (0,1), let

\[
D_{\lambda,\theta}=P_+-P_-,\qquad
P_+\sim\operatorname{Poi}(\lambda(1-\theta)),\quad
P_-\sim\operatorname{Poi}(\lambda\theta)
\]

independently, and let q denote its integer probability mass function. Introduce an independent U uniform on [0,1), and write H for the continuous piecewise-linear CDF of D+U. Jitter is a representation of a randomized decision within each observed count atom, not an additional observation of the channel input.

For a target per-message success s in (1/2,1), define

\[
T_{\lambda,\theta,s}(a)=
\min_{x\in\mathbb Z}\left\{
x+H^{-1}\bigl(H(a-x)+s\bigr):H(a-x)+s<1
\right\}.
\tag{1}
\]

For interior theta, H is strictly increasing with full real support. The minimum exists: a sufficiently long interval has probability at least s for an integer translate with its median in the interval. Its defining optimization is over a finite explicitly bounded set locally in a.

The local results needed below are:

1. Any finite family of ordered integer translates, including its restriction to a common bounded output window without row normalization, has a minimax decoder representable by ordered intervals in the jittered observation.
2. For s>1/2 each successful interval contains the unique median of its own translate. Hence adjacent intervals have distinct, ordered integer centers.
3. Greedily applying T gives the maximal number of such intervals fitting a prescribed output window, without restricting the original input positions in advance.
4. T is a continuous nondecreasing degree-one lift. Its rotation number r is positive, independent of the starting point, and

\[
|T^m(a)-a-mr|\le 1.
\tag{2}
\]

The rotation estimate is classical; see Stark–Feudel–Glendinning–Pikovsky, *Rotation numbers for quasi-periodically forced monotone circle maps*, §1.1, equations (1.6)–(1.7), [author manuscript](https://eprints.maths.manchester.ac.uk/257/1/rotnosub.pdf). The coding identification with this greedy lift is proved in Module B and extended to all positive success in Module C, including arbitrary randomized decoders and atomic ties.

Define

\[
\alpha_{\lambda,\theta}(s)=\frac1{r(T_{\lambda,\theta,s})},
\qquad
C_\lambda(s)=\int_0^1\alpha_{\lambda,\theta}(s)\,d\theta.
\tag{3}
\]

Only interior theta is required in this integral. The two endpoint values can be assigned arbitrarily without changing it. The local median argument implies 0< alpha<=1: over m cells their distinct integer centers lie in an interval whose length differs from the cells' total length by a bounded median offset, so r>=1.

**Theorem G (conditional only on the proved local lemmas above).** For every fixed epsilon in (0,1/2), every sequence 0< delta_n<1/2 with n delta_n -> lambda, and both code classes C=D,P from the original model,

\[
\lim_{n\to\infty}\frac{M^*_{\max,C}(n,\epsilon,\delta_n)}n
=C_\lambda(1-\epsilon).
\tag{4}
\]

The finite-n constraint in (4) is literally error <= epsilon. No unspecified shift of the error tolerance, distinct-type restriction on the original problem, or unproved equality of the two code classes is used.

### 2. Uniform comparison with the original fixed-composition experiment

For a deterministic input of weight w, the original output count is

\[
Y_w=w+\operatorname{Bin}(n-w,\delta_n)-\operatorname{Bin}(w,\delta_n),
\]

with the binomial variables independent. The classical Bernoulli–Poisson product coupling gives distance at most n delta_n^2 to the corresponding difference of Poisson variables. Credit for the composition-uniform rare-count experiment is retained to Shvets, arXiv:2603.10073v2, Lemma 2.2 and Theorem 3.1; this transfer is known machinery.

A single marked-Poisson construction gives the useful continuity bound

\[
\operatorname{TV}(q_{\lambda,\theta},q_{\lambda',\theta'})
\le |\lambda-\lambda'|+\lambda|\theta-\theta'|
\tag{5}
\]

when the intensity change is performed first to lambda and the mark change second. Couple the common number of jumps, then couple their Bernoulli signs: the probability of any changed sign is at most lambda times the difference of the mark probabilities. The count of unmatched intensity jumps is bounded by the intensity difference.

Consequently, for every chosen representative theta_j,

\[
\operatorname{TV}\!\left(\mathcal L(Y_w-w),q_{\lambda,\theta_j}\right)
\le \nu_n+\lambda|w/n-\theta_j|,
\quad
\nu_n=n\delta_n^2+|n\delta_n-\lambda|\longrightarrow0.
\tag{6}
\]

Every decision success probability changes by at most this quantity. The bound remains valid after adding the independent jitter, by the data-processing inequality for total variation. No iid input-composition approximation appears in (6).

### 3. Quantitative finite-block upper bound

Write s=1-epsilon>1/2. First remove encoder randomness by choosing separately, for each message and the fixed decoder, a deterministic input maximizing that message's success. If each success is at least s, two messages cannot have the same input weight: their decoder success probabilities under the identical output law sum to at most one. Thus every original feasible code has at most n+1 messages and a distinct-type deterministic representative. This is a proved consequence of the success requirement, not a change to the code definition.

Choose disjoint integer intervals I_j=[l_j,u_j] of input weights in an interior composition region, put L_j=u_j-l_j+1, and choose theta_j in each interval divided by n. Let

\[
e_j=\nu_n+\lambda\max_{w\in I_j}|w/n-\theta_j|.
\]

Messages outside their union number at most n+1-sum_j L_j. Give the decoder the interval index of each remaining message. This genie can only improve the achievable successes. Apply (6) to whole probability rows in each interval; its subcode then has success at least s-e_j in the constant-kernel experiment, with integer centers in a span of length L_j-1.

The local packing theorem, proved using the ordered complete class, the median bounds and (2), gives for a center span H:

\[
N_q(H,t)\le H\alpha_q(t)+3,\qquad t>1/2.
\]

It applies to arbitrary decoders on the complete output space. In particular, no output truncation or row normalization is needed in this converse. If s-e_j>1/2, both original code classes therefore obey

\[
M^*_{\max,C}(n,1-s,\delta_n)
\le n+1-\sum_j L_j
 +\sum_j\bigl[(L_j-1)\alpha_{\lambda,\theta_j}(s-e_j)+3\bigr].
\tag{7}
\]

All losses are explicit. The converse compares whole count rows and does not assume independence between subcodes or equal-gap placements. The construction in Section 4 uses a Poisson tail to control the median and its guard bands.

### 4. Quantitative construction, including deterministic full-output decoding

Let kappa_n=2 delta_n+1/n. The separate finite-n rounding lemma constructs a D code from a P code of success above one half with the same message count and loss at most kappa_n per message. It uses the uniform distribution on each output type class, rounds each label's assigned number of permutations within one, and treats the all-zero/all-one outputs separately. In particular, the construction does not discard a small number of messages at a potentially critical density.

Write tau_R=Pr{Poi(lambda)>R}. Choose R with tau_R<1/2 and use the trimmed output window

\[
J_j=[l_j+R,u_j-R+1],\qquad |J_j|=L_j-2R.
\]

Apply the greedy local construction at success s+e_j+kappa_n, assumed below one. For every integer

\[
m_j\le
\left\lfloor (L_j-2R-1)_+
\alpha_{\lambda,\theta_j}(s+e_j+\kappa_n)\right\rfloor,
\tag{8}
\]

equation (2) guarantees all m_j intervals end inside J_j. Each contains the median of its own translate. The base median lies strictly between -R and R+1, since tau_R<1/2. Therefore all associated integer centers lie in I_j. They are distinct and increasing because every interval has probability greater than one half.

Use these centers as original input weights and choose, for instance, the word with the corresponding number of leading ones. The intervals from different blocks occupy disjoint output windows, so their jittered decoders can be combined. Unassigned outputs may be assigned arbitrarily. Each original-channel success is at least s+kappa_n by (6). The full-output rounding lemma gives a deterministic original code of success at least s. Thus

\[
M^*_{\max,D}(n,1-s,\delta_n)
\ge\sum_j
\left\lfloor (L_j-2R-1)_+
\alpha_{\lambda,\theta_j}(s+e_j+\kappa_n)\right\rfloor.
\tag{9}
\]

The same lower bound holds for P. The only randomness used in the intermediate construction is a private decoder variable, and its removal is quantitatively justified.

### 5. Continuity and passage to the literal fixed-error limit

On any compact interior parameter set theta in [a,1-a], success in [s_-,s_+] contained in (1/2,1), and positive intensities in a compact interval, Poisson tails give a uniform bound on the candidate centers and interval lengths in (1). Every integer mass in the resulting finite range has a positive uniform lower bound. The piecewise-linear CDF, its relevant quantiles and the minimum defining T consequently vary continuously, uniformly on a phase period. The rotation estimate (2), finite iteration and monotonicity give continuity of r and alpha. A fully explicit modulus is provided in the certificate specification rather than inferred from a numerical plot.

In particular, alpha(theta,s) is continuous on the interior and lies in [0,1]. Dominated convergence therefore gives continuity of C_lambda(s) for s in (1/2,1), even if C has plateaus. Endpoint continuity of the one-sided Poisson greedy map is not needed.

For (7) and (9), first fix an interior cutoff a>0, a finite uniform partition of [a,1-a], and R. Let n grow: nu_n and kappa_n vanish, while L_j/n converges to its bin width and the integer/fixed-boundary losses vanish. Next refine the composition partition, using local continuity. Any fixed R with tau_R<1/2 suffices for the construction, so no unquantified tail limit remains in the converse. Finally let a->0. The discarded composition region contributes at most 2a, by distinctness of the types. The two bounds converge to the same integral (3), proving (4).

This order of limits is a proof, not a recipe for unquantified numerical extrapolation. Equations (7)–(9), the continuity modulus and the local rotation certificates give finite bounds with dimensions selected before the original blocklength is considered.

## Module E. All-success capacity, sharp envelopes, and average/maximal comparison

### 1. The original maximal-error capacity at every fixed success

Keep the original D/P code classes, all repeated input types, full-output decoders, no feedback and no shared randomness. For s in (0,1), let N_n^C(s) be the largest message count with every success at least s. Let q_(lambda,theta) be the signed-Poisson local kernel and T_(lambda,theta,s) its greedy quantile lift. The all-success local theorem gives

\[
\alpha_{\lambda,\theta}(s)=1/r(T_{\lambda,\theta,s}),
\qquad 0<\alpha_{\lambda,\theta}(s)\le1/s,
\]

and local continuity in all interior parameters. Define

\[
C_\lambda(s)=\int_0^1\alpha_{\lambda,\theta}(s)\,d\theta.
\tag{G1}
\]

**Theorem G-all.** For every fixed lambda>0, every sequence 0< delta_n<1/2 with n delta_n->lambda, every fixed s in (0,1), and C=D or P,

\[
N_n^C(s)/n\longrightarrow C_\lambda(s).
\tag{G2}
\]

C_lambda is continuous and nonincreasing on (0,1). In particular the literal finite-n inequality success>=s is preserved even at a plateau of the limiting capacity function.

#### Proof: precise changes to the below-one-half-error bridge

Derandomize each encoder message separately, preserving its success. There are at most floor(1/s) labels at any single input weight, since their decoding probabilities under the common row sum to one. Thus a discarded set of B possible input weights contains at most B floor(1/s) messages.

For a macro-bin I_j of L_j integer weights, let theta_j be a representative, and put

\[
e_j=n\delta_n^2+|n\delta_n-\lambda|
 +\lambda\max_{w\in I_j}|w/n-\theta_j|.
\]

After revealing the bin to the decoder, whole-row TV comparison gives a constant-kernel subcode of success at least s-e_j. If e_j< s, the all-success local packing bound gives

\[
m_j\le
\bigl(L_j+R_j(s-e_j)\bigr)\alpha_{\lambda,\theta_j}(s-e_j)+2,
\tag{G3}
\]

where R_j(t)=max{Q_j(1-t)-Q_j(t),0}. In a fixed interior composition region and a compact success neighborhood these quantile offsets are uniformly finite, by the Poisson absolute-tail bound. Summing (G3), adding at most floor(1/s) times the number of excluded weights, and dividing by n gives the same Riemann-sum converse as before. In particular the finite-window constants disappear while the end composition intervals contribute at most their length times floor(1/s).

For achievability choose a fixed h>0 with s+2h<1. Restrict to interior macro-bins and choose a fixed guard R so both local quantiles Q_j(s+h) and Q_j(1-s-h) lie in (-R,R+1). Greedy intervals of success s+h fit in a trimmed output window with count at least floor((L_j-2R-1)alpha_j(s+h)). Their centers lie in the corresponding original input bin: an exactly-success-t finite interval [a,b] with center x satisfies

\[
x>a-Q_j(1-t),\qquad x< b-Q_j(t).
\]

Repeated centers are allowed and have multiplicity at most floor(1/(s+h)); the greedy intervals still define a legitimate code. Combine the disjoint output windows of different bins. For all sufficiently large n and sufficiently fine fixed bins, e_j< h/2. The original-channel P code has every success at least s+h/2.

All construction centers lie strictly between 0 and n because only an interior composition region is used. Consequently the deterministic full-output rounding of Module B, R3 loses at most 2delta_n+1/n per label, even with repeated interior centers: round each label's number of output permutations within one at each interior count, and assign the two endpoint outputs arbitrarily. No input endpoint label is present. For large n this loss is less than h/2. The result is a D code of the same constructed size and literal success at least s.

Take n->infinity first, refine the composition partition, remove the endpoint composition cutoff, and send h down to zero. Interior continuity and the local bound alpha<=1/s_min justify all Riemann and dominated-convergence limits. This proves the matching D lower and P upper bounds. D subset P completes (G2).

Module C, Lemma F.1 gives an alternative D/P transfer, losing at most 2floor(1/s) labels. That alternative is sufficient for normalized capacities but is not used to equate the two classes at the same critical finite message count. ∎

### 2. Range and continuity of the capacity curve

Interior lift continuity and the classical unit rotation estimate imply alpha continuity on compact interior theta,s ranges. Since alpha<=1/s_min there, dominated convergence proves that C_lambda is continuous on (0,1). Monotonicity follows either from the success constraint or from pointwise lift order.

Furthermore,

\[
\lim_{s\downarrow0}C_\lambda(s)=\infty,
\qquad
\lim_{s\uparrow1}C_\lambda(s)=0.
\tag{G4}
\]

For the first limit, choose an integer R with Pr(Poi(lambda)>R)<1/4, and use centers spaced by d=2R+1. In their disjoint count windows the mass is at least 3/4 at every composition. Put k=floor(3/(4s)) repeated labels at each center and divide the window's probability equally between them. This gives local density at least k/d, uniformly in theta. Sending s down to zero proves the first claim.

For the second, restrict theta to a compact interior interval. Two messages at integer distance at most d have minimum success at most (1+A_theta(d))/2, where A_theta(d) is the largest d-point consecutive mass. By full support, continuity and compactness, max_theta A_theta(d)<1 for every fixed d. When s is above that two-message bound, all distinct centers have gaps exceeding d; also repeats are forbidden since s>1/2. Thus the local density is at most 1/(d+1). First let s approach one, then d grow, and finally remove the endpoint composition interval. Its contribution is bounded by its length because alpha<=1 for s>1/2. This proves the second limit.

### 3. Sharp envelopes for every fixed message density

For c>0, continuity, monotonicity and (G4) make the level set

\[
\{s\in(0,1):C_\lambda(s)=c\}=[a_\lambda(c),b_\lambda(c)]
\tag{G5}
\]

nonempty and compact, possibly a singleton. Let S_n^C(M)=1-E_max^C(n,M,delta_n) be the optimal minimum success at the prescribed message count.

**Theorem E.** For every permitted triangular array and M_n/n->c, every subsequential limit of S_n^C(M_n) lies in [a_lambda(c),b_lambda(c)]. Both endpoints are actually attainable by sequences in each code class. Thus the exact lower and upper optimal-error envelopes are

\[
\underline E_{\max}^C(\lambda,c)=1-b_\lambda(c),
\qquad
\overline E_{\max}^C(\lambda,c)=1-a_\lambda(c),
\qquad C=D,P.
\tag{G6}
\]

In particular the two code classes have the same sharp envelopes, even though equality of their entire critical attainable sets has not been proved.

**Proof.** If s< a_lambda(c), then C_lambda(s)>c. By (G2), eventually N_n^C(s)>M_n, so S_n^C(M_n)>=s. If s>b_lambda(c), then C_lambda(s)< c, and eventually N_n^C(s)< M_n, so S_n^C(M_n)< s. These inequalities give the enclosure of every cluster limit, with the endpoints obtained by taking s toward them.

For attainment fix, for example, delta_n=lambda/n for all sufficiently large n, with any legal values at the finitely many smaller n. The finite-n optimum is attained: after encoder derandomization the remaining decoder feasible set is finite-dimensional and compact. N_n^C(s) is finite because at most floor(1/s) messages can share any of the n+1 input types.

Set M_n=N_n^C(b_lambda(c)). Equation (G2) gives M_n/n->c, while S_n^C(M_n)>=b_lambda(c). The universal upper bound on cluster limits forces convergence to b_lambda(c). For the other endpoint set M_n=N_n^C(a_lambda(c))+1. Then M_n/n->c and S_n^C(M_n)< a_lambda(c); the universal lower bound forces convergence to a_lambda(c). This proves attainability of both endpoints separately in D and P. ∎

If a=b, the optimal fixed-density risk has a universal single limit, for every triangular array and both code classes. If a< b, Theorem E proves only the enclosure and its sharp endpoints. It does not assert that every interior point is attained. That distinction is essential and is not a mere technical caveat.

### 4. A rigorously missing interior branch at density one

The independent critical analysis proves that for 0< lambda< log(2), every sequence M_n<=n+1 with M_n/n->1 has

\[
S_n^D(M_n),S_n^P(M_n)\longrightarrow e^{-\lambda}.
\tag{G7}
\]

When M_n>=n+2, success strictly greater than one half is impossible by messagewise derandomization and the type pigeonhole argument. Consequently the part of the optimal-success attainable set strictly above one half is exactly the singleton {exp(-lambda)}. In particular no value strictly between one half and exp(-lambda) is attained, despite lying inside the generalized-inverse level interval whenever the latter spans those values.

This is an explicit reason not to identify the interval in (G5) with the complete attainable set. For this density-one example, Module I proves that the overloaded success converges to e^{-lambda}/(2-lambda), so the complete attainable set has exactly two points. Module K resolves all strictly subunit densities and the density-one case above unit intensity. The remaining high-density cases outside the families stated in Modules L and N are not classified here.

### 5. An explicit average/maximal separation with a closed-form coefficient

Let V_lambda=integral_0^1 max_k q_(lambda,theta)(k) dtheta. The average-error theorem in Module A gives limiting average success V_lambda/c for c>=1. For 0< lambda<=1, this coefficient has the closed form

\[
V_\lambda=\frac{1-e^{-2\lambda}}{2\lambda}.
\tag{G8}
\]

To prove the mode assertion needed here, use the positive Bessel series:
I_1(z)<=(z/2)I_0(z). For the Skellam mass this yields
q(1)/q(0)<=lambda(1-theta)<=1 and
q(-1)/q(0)<=lambda theta<=1. Log-concavity makes zero a mode. At the endpoints the same conclusion follows directly from the Poisson probabilities for lambda<=1. Finally,

\[
\int_0^1q_{\lambda,\theta}(0)d\theta
=e^{-\lambda}\sum_{k=0}^{\infty}
\frac{\lambda^{2k}}{(k!)^2}\int_0^1\theta^k(1-\theta)^k d\theta
=e^{-\lambda}\sum_{k=0}^{\infty}\frac{\lambda^{2k}}{(2k+1)!},
\]

which equals (G8). Positive terms justify interchanging the sum and integral; the beta integral cancels the two factorials.

Take lambda=1/4 and epsilon=1/3. The maximal normalized code size is exactly one: no code with maximum error below one half can exceed n+1 types, and the no-flip construction asymptotically exceeds success 2/3. The average-error theorem and V_(1/4)>3/4 instead give

\[
\lim_n\frac{M^*_{\mathrm{av},C}(n,1/3,\delta_n)}n
=3(1-e^{-1/2})>9/8>1
=\lim_n\frac{M^*_{\max,C}(n,1/3,\delta_n)}n,
\quad C=D,P.
\tag{G9}
\]

The decimal value of the average coefficient is approximately 1.18040802; the exponential expression, not its decimal rounding, is the conclusion. This proves that repeated or sacrificed labels can alter the leading average-error code size. They cannot be excluded merely because the allowed average error is below one half.

For every 0< lambda< log(2), V_lambda>exp(-lambda), since the zero Skellam mass at every interior theta includes a strictly positive cancellation contribution beyond the no-jump event. Thus at density one the universal average error 1-V_lambda is strictly below even the lower maximal-error envelope 1-exp(-lambda). This comparison holds for all permitted triangular arrays.

## Module F. A global plateau forces common rational locking

### 1. A nontrivial global plateau forces common rational locking

The following result uses the proved local lift properties in the all-success extension, not a hypothesis that the kernel is symmetric.

**Theorem 3 (conditional on the integral representation).** Fix lambda>0. If C_lambda(s) is constant on a nondegenerate interval [s_1,s_2] contained in (0,1), then there is one positive rational number r=p/q in lowest terms such that

\[
 \rho_{\lambda,\theta,s}=r
 \quad\text{for every }\theta\in(0,1),\ s\in[s_1,s_2]. \tag{3.1}
\]

The common global density is c=q/p, hence rational.

**Proof.** Each local alpha=1/rho is nonincreasing in s and continuous in interior theta. Equality of the integrals at s_1 and s_2 forces their nonnegative difference to be zero almost everywhere; theta-continuity makes it zero at every interior theta. Thus rho_theta has equal endpoint values and is constant on the entire interval in s.

The 1-Lipschitz CDF implies

\[
 T_{\theta,s_2}(a)\ge T_{\theta,s_1}(a)+(s_2-s_1)
\]

for every a, as proved in the extension. For continuous nondecreasing degree-one lifts, strict pointwise order forces strict order of translation numbers if either translation number is irrational. This classical strict-comparison theorem is explicitly stated for non-strictly monotone lifts in Campbell–Galeeva–Tresser–Uherka, Appendix A-2, Theorem A(i); the continuity in Theorem A(ii) is also sufficient here. Therefore each common local value is rational.

Finally theta->rho_theta,s_1 is continuous on the connected interval (0,1) and takes values in Q. It must be constant: a nonconstant continuous image would contain a real interval and hence an irrational. This proves (3.1). ∎

Thus irrational c cannot have a nontrivial inverse plateau for the capacity representation in Module E, equation (G1). This is a structural conclusion about possible critical densities, not a classification of their finite-size phases.

The cited classical statement was independently checked in the current primary arXiv HTML and full PDF:

- David K. Campbell, Roza Galeeva, Charles Tresser, David J. Uherka, Piecewise Linear Models for the Quasiperiodic Transition to Chaos, arXiv:chao-dyn/9502018v1 (24 February 1995), Appendix A-2, Theorem A(i)-(ii), printed page 43.
- https://arxiv.org/html/chao-dyn/9502018v1
- https://arxiv.org/pdf/chao-dyn/9502018
- Related publication DOI: 10.1063/1.166159.

This use credits the strict-comparison theorem as classical. The inference from an integrated coding plateau to a common rational value is the application proved above.

## Module G. The unit-density Bessel endpoint inequality

### 1. Statement, including both composition endpoints

Let \(0<\lambda\le1\), \(0\le\theta\le1\), and let \(q_{\lambda,\theta}\) be the mass function of
\[
D_{\lambda,\theta}
=\operatorname{Poi}(\lambda(1-\theta))
-\operatorname{Poi}(\lambda\theta),
\]
where the two Poisson variables are independent. Write
\[
p=e^{-\lambda},\qquad
a=q_{\lambda,\theta}(-1),\quad b=q_{\lambda,\theta}(0),\quad
d=q_{\lambda,\theta}(1),\qquad
\beta_{\lambda,\theta}=\frac{b^2-ad}{2b-a-d}.
\tag{BE1}
\]

**Lemma BE.1 (extended endpoint maximum).** The denominator in (BE1) is positive for all these parameters, and
\[
\boxed{\quad
\max_{0\le\theta\le1}\beta_{\lambda,\theta}
=\frac{e^{-\lambda}}{2-\lambda}.
\quad}
\tag{BE2}
\]
Equality holds precisely at \(\theta=0,1\). In particular, the strict interior inequality remains true at \(\lambda=1\).

More quantitatively, for \(0< z\le\lambda\le1\),
\[
2I_0(z)-\frac{2\lambda}{z}I_1(z)
-(2-\lambda)\bigl(I_0(z)^2-I_1(z)^2\bigr)
\ \ge\ \frac{7}{128}\lambda z^2>0.
\tag{BE3}
\]
At \(z=0\), the left side is defined by its continuous limit and equals zero. The constant \(7/128\) is conservative; no optimality of this remainder constant is asserted.

### 2. Series identity and the larger-range tail bound

Put \(x=z^2/4\). The classical modified-Bessel series [DLMF, 10.25.2] gives
\[
A(x)=I_0(z)=\sum_{k=0}^{\infty}\frac{x^k}{(k!)^2},\qquad
B(x)=\frac{2I_1(z)}z
=\sum_{k=0}^{\infty}\frac{x^k}{k!(k+1)!}.
\tag{BE4}
\]
The second expression at zero is interpreted as \(B(0)=1\). All series converge absolutely.

Let \(C_k=(k+1)^{-1}\binom{2k}{k}\). The Cauchy products and Vandermonde identity give
\[
A(x)^2-xB(x)^2
=\sum_{k=0}^{\infty}\frac{C_k}{(k!)^2}x^k.
\tag{BE5}
\]
For explicit verification, the coefficient of \(x^k\) in \(A^2\) is
\(\binom{2k}{k}/(k!)^2\), while for \(k\ge1\) the coefficient in \(xB^2\) is
\[
\frac1{(k!)^2}
\sum_{j=0}^{k-1}\binom{k}{j}\binom{k}{j+1}
=\frac1{(k!)^2}\binom{2k}{k-1}
=\frac{k}{k+1}\frac1{(k!)^2}\binom{2k}{k}.
\]
Subtracting proves (BE5), including the constant term one.

For \(0\le x\le1/4\), set
\[
R(x)=\sum_{k=2}^{\infty}\frac{C_k}{(k!)^2}x^k.
\]
Its first term is \(x^2/2\). For \(x>0\), the ratio of the \((k+1)\)-st to the \(k\)-th term, with \(k\ge2\), is
\[
x\frac{C_{k+1}}{C_k(k+1)^2}
=x\frac{2(2k+1)}{(k+2)(k+1)^2}
\le\frac{4x}{(k+1)^2}
\le\frac{4x}{9}
\le\frac19.
\]
Thus the whole infinite tail, not merely finitely many coefficients, satisfies
\[
0\le R(x)\le\frac{x^2/2}{1-1/9}=\frac9{16}x^2.
\tag{BE6}
\]
At \(x=0\) the same inequality follows directly from \(R(0)=0\).

### 3. Proof of the analytic inequality

The left side of (BE3) equals
\[
\mathcal D_\lambda(x)
=2A(x)-\lambda B(x)
-(2-\lambda)\sum_{k=0}^{\infty}\frac{C_k}{(k!)^2}x^k.
\]
The constant coefficient vanishes; the coefficient of \(x\) is \(\lambda/2\). For \(k\ge2\), the coefficient is
\[
\frac{2-\lambda/(k+1)-(2-\lambda)C_k}{(k!)^2}
\ge-\frac{2C_k}{(k!)^2}.
\tag{BE7}
\]
Indeed \(2-\lambda/(k+1)>0\) and \(\lambda C_k\ge0\) for the full range \(0<\lambda\le1\).

Since \(0\le x=z^2/4\le\lambda^2/4\le1/4\), (BE6) and (BE7) imply
\[
\begin{aligned}
\mathcal D_\lambda(x)
&\ge\frac{\lambda x}{2}-2R(x)\\
&\ge\frac{\lambda x}{2}-\frac98x^2\\
&\ge\lambda x\left(\frac12-\frac{9\lambda}{32}\right)\\
&\ge\frac7{32}\lambda x
=\frac7{128}\lambda z^2.
\end{aligned}
\tag{BE8}
\]
The penultimate bound uses \(\lambda\le1\), and its coefficient remains strictly positive at \(\lambda=1\). This proves (BE3). At zero, (BE4) gives the limiting value \(2-\lambda-(2-\lambda)=0\).

### 4. Transfer to the Skellam coefficient and endpoint cases

For \(0<\theta<1\), put \(z=2\lambda\sqrt{\theta(1-\theta)}\). Then \(0< z\le\lambda\), and the classical signed-Poisson series gives
\[
b=pI_0(z),\qquad
a=p\sqrt{\frac{\theta}{1-\theta}}I_1(z),\qquad
d=p\sqrt{\frac{1-\theta}{\theta}}I_1(z).
\tag{BE9}
\]
These formulas also follow directly by summing the independent Poisson probabilities, so no additional special-function inequality is needed.

The termwise series comparison \(B(x)\le A(x)\), equivalently \(I_1(z)\le(z/2)I_0(z)\), gives
\[
\frac ab\le\lambda\theta,\qquad
\frac db\le\lambda(1-\theta),\qquad
2b-a-d\ge(2-\lambda)b>0.
\tag{BE10}
\]
In particular \(b\ge p\), strictly for interior compositions. The denominator remains positive at \(\lambda=1\).

Using (BE9),
\[
\beta_{\lambda,\theta}
=p\,
\frac{I_0(z)^2-I_1(z)^2}
{2I_0(z)-(2\lambda/z)I_1(z)}.
\tag{BE11}
\]
Its denominator is positive by (BE10). Inequality (BE3) says that this denominator strictly exceeds \((2-\lambda)(I_0^2-I_1^2)\). Therefore
\[
\beta_{\lambda,\theta}<\frac p{2-\lambda},
\qquad 0<\theta<1,
\]
including \(\lambda=1\).

At \(\theta=0\), the three masses are \((a,b,d)=(0,p,\lambda p)\). At \(\theta=1\), they are reflected. Consequently the denominator is \((2-\lambda)p>0\) and \(\beta_{\lambda,\theta}=p/(2-\lambda)\) at both endpoints. Together with the interior strict inequality this proves (BE2). \(\square\)

### 5. Mode and phase facts used in Module I

By established log-concavity of the signed-Poisson masses, (BE10) makes zero a mode. At every interior composition both neighboring ratios are strictly below one, even when \(\lambda=1\), so zero is the unique mode there. When \(\lambda<1\), zero is also the unique mode of either one-sided endpoint law.

At \(\lambda=1\) and \(\theta=0\), the endpoint Poisson law has the two adjacent modes 0 and 1; at \(\theta=1\) they are 0 and \(-1\). Thus a claim of a unique endpoint mode at \(\lambda=1\) would be incorrect and is not used here.

For interior \(\theta\), a unit-length jittered interval beginning at phase \(t\in[0,1]\) has maximal mass over integer shifts
\[
H_{\lambda,\theta}(t)
=\max\{(1-t)b+td,\ (1-t)a+tb\}.
\tag{BE12}
\]
Unimodality excludes farther shifts. Since \(a< b\) and \(d< b\), the two lines cross at
\[
t_*=\frac{b-a}{2b-a-d}\in(0,1),\qquad
\min_tH_{\lambda,\theta}(t)=\beta_{\lambda,\theta},\qquad
\max_tH_{\lambda,\theta}(t)=b.
\tag{BE13}
\]
The already established full-support degree-one lift therefore has unit-rotation success interval \([\beta_{\lambda,\theta},b]\).

All mass expressions in (BE1) are continuous in \(\theta\), and their denominator has the uniform lower bound \((2-\lambda)p\). Hence \(\beta_{\lambda,\theta}\) extends continuously to both composition endpoints with the endpoint value in (BE2). This assertion is about the mass coefficient, not continuity of a finite-support endpoint lift.

In particular, at \(\lambda=1\) every interior composition satisfies
\[
\beta_{1,\theta}< e^{-1}< b(1,\theta),
\tag{BE14}
\]
while both bounding mass functions tend to \(e^{-1}\) at either composition endpoint. The separate global proof may use these strict inequalities directly at \(\lambda=1\); no exchange of the limits \(n\to\infty\) and \(\lambda\uparrow1\) is warranted or needed by this lemma.

## Module H. Exact original finite-channel greedy structure

### 1. Model and theorem

Fix an integer \(n\ge1\), \(0<\delta<1/2\), and the original BSC followed by
an independent uniform output permutation. Input weight \(w\in\{0,\ldots,n\}\)
has count law

\[
K_w(y)=\Pr\{w+\operatorname{Bin}(n-w,\delta)
                 -\operatorname{Bin}(w,\delta)=y\},\qquad 0\le y\le n.
\tag{F1}
\]

The binomials in (F1) are independent. Throughout this module, the code
class is **P**, allowing separate private randomization at encoder and
decoder, repeated types, and the original full output. No shared seed or
feedback is introduced. A code is feasible at success \(s\) if every
message has correct-decoding probability at least \(s\).

Let \(F_w\) be the CDF after adding an independent uniform
\(U\in[0,1)\) to the output count. For \(0\le k\le n\) and \(0\le u\le1\),

\[
 F_w(k+u)=\sum_{y< k}K_w(y)+uK_w(k).
\tag{F2}
\]

It is strictly increasing from zero to one on \([0,n+1]\). Its inverse
\(Q_w:[0,1]\to[0,n+1]\) includes \(Q_w(0)=0\) and \(Q_w(1)=n+1\).

For a target \(0< s\le1\), define

\[
 B_{s,w}(a)=
 \begin{cases}
 Q_w(F_w(a)+s),&F_w(a)+s\le1,\\
 +\infty,&F_w(a)+s>1,
 \end{cases}
 \quad
 T_s(a)=\min_{0\le w\le n}B_{s,w}(a).
\tag{F3}
\]

Starting with \(a_0=0\), repeatedly put \(a_{j+1}=T_s(a_j)\) as long as
the result is finite. Among ties for the minimizing weight choose the
smallest weight. Let \(N_{n,\delta}(s)\) be the number of finite steps.
If a step ends at \(n+1\), there is no further finite step.

**Theorem F.1.** For every \(n,\delta,s\) as above,

\[
 M^*_{\max,P}(n,1-s,\delta)=N_{n,\delta}(s).
\tag{F4}
\]

The greedy weights and intervals give an attaining private-randomized
count decoder, and hence a code in the original full-output model. The
greedy weights are nondecreasing; repeats are allowed. Each weight occurs
at most \(\lfloor1/s\rfloor\) times. In particular the usual distinct-type
restriction when \(s>1/2\) follows from the theorem, rather than being
imposed on the model.

For rational \(\delta,s\), every kernel entry and greedy boundary is
rational. The count in (F4) and its complete interval-code witness are
therefore computable by finite exact rational arithmetic. In particular,

\[
 S_{\max}^P(n,M,\delta)
   =\max\{s\in[0,1]:N_{n,\delta}(s)\ge M\}.
\tag{F5}
\]

The meaning at \(s=0\) in (F5) is that all finite \(M\) are feasible.
The maximum in (F5) is attained by the finite experiment.

This is an exact optimization over all original codebooks and private
decoders. Its finite-channel dimension grows with \(n\).
The limiting-frontier certificates in Modules O–R instead use dimensions
that are independent of the original blocklength.

### 2. Strict TP2 of the original count kernel

First note that the coefficient sequence of a sum of independent,
nondegenerate Bernoulli variables is strictly log-concave throughout its
finite support, with zeros outside. Here is a direct verification sufficient
for this use. Start with the single point mass and repeatedly convolve by
\((a,b)\), where \(a,b>0\). If the current sequence \(p\) is log-concave
and has no internal zero, the new sequence is \(r_k=ap_k+bp_{k-1}\), and

\[
\begin{split}
r_k^2-r_{k-1}r_{k+1}
={}&a^2(p_k^2-p_{k-1}p_{k+1})
+b^2(p_{k-1}^2-p_{k-2}p_k)\\
&+ab(p_kp_{k-1}-p_{k-2}p_{k+1}).
\end{split}
\tag{F6}
\]

All three terms are nonnegative: the last inequality follows by multiplying
the adjacent ratio inequalities, with the zero-extension boundary cases
immediate. At every point of the new support at least one of the first two
terms is strictly positive if the old support satisfies the same strict
property. This proves the claim inductively, including a single Bernoulli
and the zero-variable point mass.

Compare input weights \(w,w+1\), using words that differ at one input
coordinate. Let \(A_y\) be the output-count law of their common \(n-1\)
coordinates. The differing coordinate has output-one probability
\(\delta\) in the first word and \(1-\delta\) in the second. Therefore

\[
 K_w(y)=(1-\delta)A_y+\delta A_{y-1},\qquad
 K_{w+1}(y)=\delta A_y+(1-\delta)A_{y-1}.
\tag{F7}
\]

The ratios \(r_y=A_{y-1}/A_y\) increase strictly for
\(y=0,\ldots,n\), with endpoints zero and infinity. By (F6),

\[
 \frac{K_{w+1}(y)}{K_w(y)}
   =\frac{\delta+(1-\delta)r_y}{(1-\delta)+\delta r_y}
\tag{F8}
\]

is strictly increasing in \(y\), since the fractional-linear function has
positive derivative proportional to \(1-2\delta\). Every \(K_w(y)>0\).
Products of adjacent ratios give strict monotone likelihood ratios for
every pair of distinct input weights. Equivalently, for \(w< v\) and \(y< z\),

\[
 K_w(y)K_v(z)>K_v(y)K_w(z).
\tag{F9}
\]

For jittered observations the corresponding density ratios are
nondecreasing: they are constant within each unit output cell and strictly
increase from one cell to the next. This distinction is relevant when
several randomization boundaries lie inside one count atom.

### 3. Ordered intervals form a complete class

For a fixed multiset of encoded weights \(w_1\le\cdots\le w_M\), encoder
randomization is unnecessary: with a fixed decoder, each message's success
is linear in its input distribution, so a deterministic input can be chosen
separately for every message without lowering any success. Conditional on
the observed count, output order is uniform and independent of the message.
Averaging a full-output decoder over that order preserves each risk and
gives a randomized count rule. Conversely, private decoder randomness
implements every randomized count rule in the original experiment.

It remains to prove that the maximum of the minimum success for the fixed
multiset is attained by ordered intervals of the jittered output. This is
a finite decision problem. Its success-vector set is compact and convex.
The standard finite minimax dual is

\[
 t^*=\min_{\pi\in\Delta_M}\sum_{y=0}^{n}\max_i\{\pi_iK_{w_i}(y)\}.
\tag{F10}
\]

Weighted Bayes/minimax duality is a classical input, not a novelty claim;
see the decision-theory source listed at the end.

To avoid assuming that a least-favourable prior has full support, restrict
the prior to \(\pi_i\ge\eta\), with
\(0<\eta<1/(2M^2)\). The resulting decoder problem maximizes

\[
 \eta\sum_i p_i+(1-M\eta)\min_i p_i,
\tag{F11}
\]

where \(p_i\) is the success of message \(i\). Its saddle decoder has
minimum success at least \(t^*-M\eta>0\): a maximin decoder supplies value
at least \(t^*\), while (F11) is at most \(M\eta+\min_i p_i\).
Here \(t^*\ge1/M\), by a decoder that ignores the observation and chooses
a label uniformly.

At a positive saddle prior the decoder assigns mass only to weighted MAP
maximizers. If two labels have the same weight but unequal prior
coefficients, the smaller-prior label is strictly dominated at every
output and has zero success. This contradicts the preceding positive
lower bound. Thus all labels with an identical encoded weight have equal
prior coefficients.

Group the labels by distinct weights. By (F9), if an earlier count is
assigned to a larger-weight group and a later count to a smaller-weight
group, the two MAP inequalities contradict the strictly increasing
likelihood ratio. Thus all groups that receive positive allocation are
ordered across different count cells. At a cell with several tied groups,
partition its private uniform jitter consecutively in increasing group
order, in amounts equal to their original allocations. Every group retains
the same total success and occupies a consecutive interval.

Within an identical-weight group, all labels have the same probability
density. Partition the group's interval into consecutive pieces whose
masses under that common density are the labels' original successes.
Continuity and positivity of the jittered density make this possible.
This preserves **each** label's success, including duplicate labels.

We have therefore obtained an ordered interval rule with the same
successes as the positive-prior saddle decoder. Its boundaries lie in the
compact set

\[
 0=b_0\le b_1\le\cdots\le b_M=n+1.
\]

Let \(\eta\downarrow0\) and extract a convergent boundary subsequence.
Every interval success
\(F_{w_i}(b_i)-F_{w_i}(b_{i-1})\) is continuous in its boundaries. Its limit
has each success at least \(t^*\), proving exact attainment by an ordered
interval rule. In particular, if any fixed codebook has all successes
at least \(s\), some ordered interval decoder for that codebook has the
same feasibility. No distinct-center assumption has been inserted.

### 4. Earliest finishing intervals solve the codebook optimization

For each weight \(w\), the quantity \(B_{s,w}(a)\) in (F3) is exactly the
earliest right boundary that supplies success \(s\), starting at \(a\).
It is nondecreasing as an extended-valued function of \(a\).
Consequently so is \(T_s\). The equality case
\(F_w(a)+s=1\) is feasible and ends at \(n+1\). It must not be discarded as
in an infinite-support quantile formula.

Suppose any original \(M\)-message code is feasible. After the reductions
and complete-class argument, it supplies boundaries
\(0=b_0\le\cdots\le b_M=n+1\) and weights with

\[
 F_{w_i}(b_i)-F_{w_i}(b_{i-1})\ge s.
\]

Inductively the greedy boundaries satisfy \(a_i\le b_i\): if
\(a_{i-1}\le b_{i-1}\), then

\[
 a_i=T_s(a_{i-1})
 \le T_s(b_{i-1})
 \le B_{s,w_i}(b_{i-1})
 \le b_i.
\tag{F12}
\]

Thus at least \(M\) finite greedy steps fit in the output interval.

Conversely, \(M\) finite greedy steps supply disjoint consecutive intervals,
each of mass exactly \(s\) under its chosen weight. They are a valid
randomized count decoder: in count cell \(y\), assign labels with
probabilities equal to the lengths of the intersections with
\([y,y+1)\). Assign any remaining output segment after \(a_M\) to a label.
This cannot lower a success. Choose an actual binary input word of each
specified weight. Repeated weights remain legal. This constructs an
original class-P code, proving (F4).

Every density in a unit cell is a probability \(K_w(y)\le1\).
A finite greedy interval of mass \(s\) therefore has length at least \(s\).
There can be at most \(\lfloor(n+1)/s\rfloor\) such intervals, so the
algorithm terminates. Together with the compact finite decoder space and
the finite list of encoded multisets for a fixed \(M\), this also proves
the attainment and interpretation of (F5).

#### Ordered minimizing weights and multiplicity

The following additional property is useful but not needed to make the
greedy code legal. Consider consecutive greedy intervals
\(I=(a,b)\), \(J=(b,c)\), with minimizing weights \(x,y\).
If \(x>y\), integrate the non-strict jittered TP2 inequality over
\(I\times J\) to obtain

\[
 s^2=P_x(I)P_y(J)\le P_y(I)P_x(J).
\tag{F13}
\]

Put \(A=P_y(I)\). If \(A>s\), positivity permits weight \(y\) to finish the
first interval strictly before \(b\), contradicting its earliest finish.
If \(A=s\), weight \(y< x\) ties for the first finish, contradicting the
smallest-weight tie rule. If \(A< s\), (F13) implies \(P_x(J)>s\), so weight
\(x\) can finish the second interval strictly before \(c\), again a
contradiction. Therefore the minimizing weights are nondecreasing.

Intervals assigned to one weight are disjoint and have total probability
at most one. Its multiplicity is therefore at most \(\lfloor1/s\rfloor\).
This argument works for all \(s>0\), including thresholds at which an
additional duplicate becomes possible. It does not infer a universal
asymptotic risk limit at those thresholds.

## Module I. Complete unit-density phases through unit intensity

### 1. Results and quantifiers

Let \(0<\delta_n<1/2\), \(n\delta_n\to\lambda\), and use the original
D/P code classes, full output, independent private randomization for P,
and all permitted repeated types. Write

\[
 S_n^C(M)=1-E_{\max}^C(n,M,\delta_n),\qquad
 p_\lambda=e^{-\lambda},\qquad
 \beta_\lambda=\frac{e^{-\lambda}}{2-\lambda}.
\tag{A1}
\]

**Theorem A.1.** For every fixed \(0<\lambda<1\) and every fixed
\(\beta_\lambda< s< p_\lambda\), eventually

\[
 M^*_{\max,D}(n,1-s,\delta_n)
 =M^*_{\max,P}(n,1-s,\delta_n)=n+1.
\tag{A2}
\]

**Theorem A.2.** For every fixed \(0<\lambda<1\), every noise sequence as
above and every positive integer sequence \(M_n/n\to1\), putting
\(I_n=\mathbf 1\{M_n>n+1\}\), one has, for both classes,

\[
 S_n^C(M_n)
   =(1-I_n)p_\lambda+I_n\beta_\lambda+o(1).
\tag{A3}
\]

Thus the complete set of attainable limits of the **optimal** maximal
error at density one is

\[
 \mathcal A_{\max}^D(\lambda,1)
 =\mathcal A_{\max}^P(\lambda,1)
 =\{1-p_\lambda,\ 1-\beta_\lambda\},
 \qquad 0<\lambda<1.
\tag{A4}
\]

Both values occur for every permitted noise array, by using \(M_n=n+1\)
and \(M_n=n+2\), respectively. Switching sides infinitely often produces
the corresponding two subsequential limits; deliberately worsening a
decoder is not part of this attainable-set argument.

**Theorem A.3.** At the limiting intensity \(\lambda=1\), for every
\(n\delta_n\to1\), every \(M_n/n\to1\), and both original classes,

\[
 S_n^C(M_n)\longrightarrow e^{-1},\qquad
 \mathcal A_{\max}^C(1,1)=\{1-e^{-1}\}.
\tag{A5}
\]

The proof of (A5) uses G-all directly at \(\lambda=1\). It does not exchange
the limits \(n\to\infty\) and \(\lambda\uparrow1\).
The exact finite code-count assertion (A2) is not claimed at
\(\lambda=1\), where its open success interval is empty.

All eventual statements concern each specified triangular array and each
fixed strict success margin. No rate of convergence of \(n\delta_n\) is
assumed and no uniform assertion over vanishing margins is made.

### 2. The local unit-capacity interval

For \(0<\lambda\le1\), let \(q_\theta\) be the signed-Poisson kernel and
write

\[
 b_\theta=q_\theta(0),\quad
 a_\theta=q_\theta(-1),\quad c_\theta=q_\theta(1),
\]
\[
 D_\theta=2b_\theta-a_\theta-c_\theta,\quad
 t_\theta=\frac{b_\theta-a_\theta}{D_\theta},\quad
 \beta_\theta=\frac{b_\theta^2-a_\theta c_\theta}{D_\theta}.
\tag{A6}
\]

The extended, separately proved coefficient lemma gives

\[
 b_\theta\ge p_\lambda,\qquad
 a_\theta/b_\theta\le\lambda\theta,\qquad
 c_\theta/b_\theta\le\lambda(1-\theta),
\]
\[
 D_\theta\ge(2-\lambda)p_\lambda>0,\qquad
 \beta_\theta\le\beta_\lambda,
\tag{A7}
\]

with strict inequality in the last statement for every interior
\(\theta\). Equality is attained at the two endpoint compositions.
For \(0<\lambda<1\), all \(t_\theta\) lie in \((0,1)\), with

\[
 t_0=\frac1{2-\lambda},\qquad
 t_1=\frac{1-\lambda}{2-\lambda}.
\tag{A8}
\]

At \(\lambda=1\), the interior phases remain in \((0,1)\) and the endpoint
phases are their continuous limits \(1,0\).

For an interior composition, unimodality with unique mode zero shows that
the largest mass of a unit jittered interval with phase \(u\) is

\[
 H_\theta(u)=
 \max\{(1-u)b_\theta+u c_\theta,\
       (1-u)a_\theta+u b_\theta\}.
\tag{A9}
\]

Its range is \([\beta_\theta,b_\theta]\), and the two lines agree at
\(u=t_\theta\), where each equals \(\beta_\theta\).
The full-support greedy lift therefore has rotation number one exactly
when its target success is in that interval. Below it, the lift has
displacement strictly less than one at every phase, uniformly on a period;
above it the displacement is strictly larger. This uses the true
all-success local theorem, including repeated centers.

Let \(C_\lambda(s)\) be the G-all capacity function. The probability masses
in (A6) are continuous up to the endpoint compositions. It follows that

\[
 C_\lambda(s)>1\quad(0< s<\beta_\lambda),\qquad
 C_\lambda(s)=1\quad(\beta_\lambda\le s\le p_\lambda),\qquad
 C_\lambda(s)<1\quad(p_\lambda< s<1).
\tag{A10}
\]

Here is the argument for both strict signs, including targets below one
half. For \(s<\beta_\lambda\), the inequality \(s< p_\lambda\le b_\theta\)
makes every interior local density at least one. Near an endpoint,
\(\beta_\theta>s\), so the local density is strictly greater than one on
a set of positive measure. For \(s>p_\lambda\), one has
\(s>\beta_\lambda\ge\beta_\theta\), so every local density is at most one;
near an endpoint \(b_\theta< s\), giving strict inequality there.
The middle case is pointwise equality of the local density to one.
The argument is valid also at \(\lambda=1\), when
\(\beta_1=p_1=e^{-1}\) and the middle interval is a singleton.
No endpoint quantile-lift continuity is assumed.

### 3. A finite BSC column-mode lemma without a majority atom

Let \(K_w(k)\) be the original count row at fixed \(n,\delta\).
The following condition suffices:

\[
 0<\delta<1/2,\qquad n\delta<1.
\tag{A11}
\]

For adjacent input weights \(w,w+1\), let \(A_k\) denote the output-count
law of their common \(m=n-1\) coordinates, containing \(w\) input ones.
It is a sum of independent nondegenerate Bernoulli variables, so its
coefficient sequence is strictly log-concave on its support; the elementary
convolution proof is in finite Theorem F.1. The \(m=0\) point-mass case
has the same stated mode.

Write its signed flip error as \(U-V\), with independent
\(U\sim\operatorname{Bin}(m-w,\delta)\) and
\(V\sim\operatorname{Bin}(w,\delta)\). Comparing consecutive binomial
probabilities term by term gives

\[
 \frac{A_{w-1}}{A_w}\le\frac{w\delta}{1-\delta},\qquad
 \frac{A_{w+1}}{A_w}\le\frac{(m-w)\delta}{1-\delta}.
\tag{A12}
\]

Missing support entries have mass zero. Each upper bound is at most

\[
 \frac{(n-1)\delta}{1-\delta}<1,
\]

where the strict inequality is exactly \(n\delta<1\).
Thus \(w\) is the unique mode of the shared row. Strict log-concavity
then makes its masses strictly increase before \(w\) and strictly decrease
after \(w\). This proof does **not** use \(A_w>1/2\); that property need
not hold in the present parameter range.

The one-coordinate identities are

\[
 K_w(k)=(1-\delta)A_k+\delta A_{k-1},\qquad
 K_{w+1}(k)=\delta A_k+(1-\delta)A_{k-1}.
\]

Hence

\[
 K_{w+1}(k)-K_w(k)
  =(1-2\delta)(A_{k-1}-A_k).
\tag{A13}
\]

For fixed output count \(k\), this difference is strictly positive when
\(w< k\), and strictly negative when \(w\ge k\).
Consequently each output column has its unique mode at input weight \(k\).

For every \(k=0,\ldots,n-1\) and every \(u,v\ge0\), it follows that

\[
 \max_{0\le w\le n}\{uK_w(k)+vK_w(k+1)\}
 =
 \max_{w\in\{k,k+1\}}\{uK_w(k)+vK_w(k+1)\}.
\tag{A14}
\]

Below \(k\), both columns increase; above \(k+1\), both decrease.
Thus (A14) accounts for **all** input weights exactly, including distant
ones. No nonuniform replacement of distant original rows is hidden in
the localization below.

For every fixed \(0<\lambda<1\), assumption (A11) holds eventually along
every specified \(n\delta_n\to\lambda\).

### 4. An explicit original-kernel barrier

Fix \(0<\lambda<1\) and \(\beta_\lambda< s< p_\lambda\). Abbreviate
\(p=p_\lambda,\beta=\beta_\lambda\), and put

\[
 p_n=(1-\delta_n)^n,\qquad
 \nu_n=n\delta_n^2+|n\delta_n-\lambda|\longrightarrow0.
\]

The marked-Poisson coupling gives TV distance at most
\(\lambda|\theta-\phi|\) between local kernels. Each mass in (A6)
therefore has this Lipschitz bound. Because \(0< b_\theta-a_\theta< D_\theta\),
the quotient estimate gives the explicit bound

\[
 |t_\theta-t_\phi|
 \le L_\lambda|\theta-\phi|,\qquad
 L_\lambda=\frac{6\lambda}{(2-\lambda)p}<\infty.
\tag{A15}
\]

It holds uniformly through the endpoint compositions for this fixed
\(\lambda<1\).

For \(j=1,\ldots,n+1\), define

\[
 \theta_j=(j-1)/n,\qquad z_j=j-1+t_{\theta_j}.
\tag{A16}
\]

The barriers are strictly ordered because all phases lie in \((0,1)\).
The interval \([z_j,z_{j+1}]\) uses exactly the two count cells \(j-1,j\),
with row probability

\[
 (1-t_{\theta_j})K_w(j-1)
       +t_{\theta_{j+1}}K_w(j).
\tag{A17}
\]

Under (A11), its maximum is attained among \(w=j-1,j\), by (A14).
The standard whole-row Poisson comparison freezes the first of these to
the translate of \(q_{\theta_j}\) with TV error at most \(\nu_n\).
For the second row, changing its local composition \(j/n\) to
\(\theta_j\) costs at most another \(\lambda/n\).
Replacing the right phase by the left phase costs at most
\(L_\lambda/n\), since a jitter density is bounded by one.
The two resulting probabilities equal \(\beta_{\theta_j}\).
Thus, uniformly over all \(j\) and **all** original rows,

\[
 \max_w\Pr_w\{Y+U\in[z_j,z_{j+1}]\}
 \le\beta+\nu_n+\frac{\lambda+L_\lambda}{n}.
\tag{A18}
\]

Choose \(n\) large enough that

\[
 n\delta_n<1,\qquad p_n>s,\qquad
 \frac{p_n}{2-\lambda}< s,\qquad
 \nu_n+\frac{\lambda+L_\lambda}{n}< s-\beta.
\tag{A19}
\]

Each condition eventually holds with the specified strict margins;
no convergence rate is presumed.

Let \(T_{n,s}\) be the exact finite-channel earliest-finish map and let
\(a_0=0,a_{j+1}=T_{n,s}(a_j)\) be its boundaries. The map is nondecreasing.
Equation (A18) gives

\[
 T_{n,s}(z_j)>z_{j+1}.
\tag{A20}
\]

The count laws are stochastically increasing in \(w\), by coupling the
changed output Bernoulli with a common uniform variable. The smallest
first quantile is therefore supplied by weight zero. From \(s< p_n\),

\[
 a_1=Q_0(s)=s/p_n>\frac1{2-\lambda}=z_1.
\tag{A21}
\]

The deterministic all-types code with count decoding succeeds on the
no-flip event for every message, so it supplies \(n+1\) labels at
success at least \(p_n>s\). Exact finite Theorem F.1 ensures that the
first \(n+1\) greedy steps are finite. Inductively (A20)–(A21) imply
\(a_j\ge z_j\) for all those steps.

At the final boundary, stochastic order makes the largest remaining tail
probability occur at weight \(n\). Since the last barrier is
\(n+t_1\), this tail is at most

\[
 \Pr_n\{Y+U\ge n+t_1\}
  =(1-t_1)K_n(n)=\frac{p_n}{2-\lambda}< s.
\tag{A22}
\]

No \((n+2)\)-nd greedy step is possible. The finite theorem gives
\(M^*_{\max,P}\le n+1\), while the preceding deterministic construction
gives \(M^*_{\max,D}\ge n+1\). Inclusion \(D\subseteq P\) proves (A2).

The proof uses neither \(s>1-p\), which can fail here, nor a majority
no-flip atom. Its only original-row comparison involving infinitely many
asymptotic parameter values is the already uniform TV bound in (A18).

### 5. From the exact integer threshold to the full critical set

First use G-all and (A10), without making an inverse-interval attainment
assumption. For every \(M_n/n\to1\), every fixed \(t<\beta_\lambda\)
has normalized deterministic capacity \(C_\lambda(t)>1\).
Eventually a D code of success at least \(t\) has more than \(M_n\)
labels. Keeping \(M_n\) labels and redirecting removed decisions preserves
their successes. Conversely, every fixed \(s>p_\lambda\) has normalized
P capacity \(C_\lambda(s)<1\), so \(M_n\) labels eventually cannot all
succeed at least \(s\). Hence

\[
 \beta_\lambda\le\liminf S_n^D(M_n)
 \le\limsup S_n^P(M_n)\le p_\lambda,
\tag{A23}
\]

with the usual separate liminf/limsup consequences for each class.

For \(0<\lambda<1\), along any subsequence with \(M_n\le n+1\),
choose distinct types and use count decoding. Every message succeeds on
the no-flip event. Equation (A23) and \(p_n\to p_\lambda\) give
\(S_n^C(M_n)\to p_\lambda\) on that subsequence. This argument does not
require the limiting success to be above one half.

Along a subsequence with \(M_n>n+1\), (A2) at each fixed
\(\beta_\lambda< s< p_\lambda\) gives
\(\limsup S_n^P(M_n)\le\beta_\lambda\).
The matching D lower bound is already in (A23). Therefore both classes
converge to \(\beta_\lambda\) on every overloaded subsequence. Combining
the two alternatives proves (A3) and the complete set (A4).

At \(\lambda=1\), equation (A10) gives the same strict capacity signs on
either side of \(e^{-1}\). Thus (A23), applied **at** that parameter,
has identical lower and upper endpoints and proves (A5) for every
cardinality sequence. No eventual assumption \(n\delta_n<1\) is used in
this case; the noise sequence may approach one from either side.

### 6. All density-one cases relevant to error below one half

The preceding theorem covers every density-one case whose attainable
maximal-error set has a value below one half. Precisely, for \(\lambda>0\),

\[
 \mathcal A_{\max}^C(\lambda,1)
 \text{ contains a value below }1/2
 \quad\Longleftrightarrow\quad
 \lambda<\log2.
\tag{A24}
\]

For \(0<\lambda<1\), this follows from (A4):
\(p_\lambda>1/2\) exactly when \(\lambda<\log2\), whereas
\(\beta_\lambda<1/2\) for all positive \(\lambda<1\).
The latter function decreases strictly from \(1/2\), as its logarithmic
derivative is \(-1+(2-\lambda)^{-1}<0\).
At \(\lambda=1\), (A5) has success below one half.

For \(\lambda>1\), compare with the lower-noise BSC of crossover
\(\delta'_n=1/n\) for sufficiently large \(n\). Since
\(\delta_n>\delta'_n\) eventually, put

\[
 \tau_n=\frac{\delta_n-\delta'_n}{1-2\delta'_n}\in[0,1/2).
\]

A BSC with crossover \(\delta'_n\), followed by an independent BSC with
crossover \(\tau_n\), has crossover \(\delta_n\).
Independent coordinatewise BSC noise commutes in distribution with the
uniform output permutation. A private decoder in the lower-noise
experiment can therefore simulate the higher-noise observation and then
its decoder. For any fixed \(M_n\),

\[
 S^D_{n,\delta_n}(M_n)
 \le S^P_{n,\delta_n}(M_n)
 \le S^P_{n,\delta'_n}(M_n).
\]

When \(M_n/n\to1\), the last term tends to \(e^{-1}<1/2\), by (A5).
Thus no below-one-half error branch occurs at density one when
\(\lambda>1\). Module K, Theorem B, completes that parameter range by
proving that its entire optimal-error limiting set is a singleton.

For every \(0<\lambda<\log2\), both points of (A4) are retained,
including the overloaded high-error point at a density that also admits
low error.

### 7. Rational certificates for the unit-density branches

For rational \(0<\lambda\le1\), the endpoints in (A4)–(A5) have finite
rational enclosures independent of the original blocklength. With

\[
 S_R=\sum_{j=0}^{R}\frac{\lambda^j}{j!},\qquad
 B_R=\frac{\lambda^{R+1}}{(R+1)!}
       \frac1{1-\lambda/(R+2)},
\]

one has

\[
 \frac1{S_R+B_R}\le p_\lambda\le\frac1{S_R},\qquad
 \frac1{(2-\lambda)(S_R+B_R)}
 \le\beta_\lambda\le\frac1{(2-\lambda)S_R}.
\tag{A25}
\]

All entries are rational. For
\(R\ge\max(1,\lceil6\lambda\rceil)\), the factorial bound
\((R+1)!\ge((R+1)/e)^{R+1}\), together with \(e<3\), gives
\(\lambda^{R+1}/(R+1)!<2^{-(R+1)}\).
Also \(1-\lambda/(R+2)>5/6\), so \(B_R<2^{-R}\). Choosing additionally
\(2^{-R}\le\eta\) gives width at most \(\eta\) for each success
enclosure, since \(2-\lambda\ge1\). Reverse endpoints to enclose the
optimal errors. At \(\lambda=1\) the two expressions coincide, as required.
These certify the limiting branch values; they are not asserted to
bound every finite-\(n\) error without the specified margins.

## Module J. Uniform noise stability and deterministic two-symbol simulation

### 1. Original model and notation

The channel takes an arbitrary binary input of length n, flips each bit independently with probability d in [0,1/2), and applies an independent uniform permutation to the resulting word. Class D consists of deterministic encoders and deterministic decoders on the full output word. Class P allows independent private encoder and decoder randomness, without shared randomness. Repeated input words and weights are permitted. For a positive integer M, let S_{j,C}(n,M,d) be the maximum success under the uniform-message average criterion j=av, or the minimum-message success criterion j=max, in class C in {D,P}.

Every finite optimum is attained. For P this follows from compactness of the finite products of encoder and decoder simplices and continuity; D is a finite set. Encoder derandomization at a fixed decoder can only improve each individual message success, by separately choosing a maximizing input for each label. Conditional on the output weight y, the full output is uniform on its binomial(n,y) words, independently of the transmitted message.

### 2. A uniform finite-channel perturbation bound

**Theorem NS.1.** For every n,M, both criteria, both code classes, and d,d' in [0,1/2),

    |S_{j,C}(n,M,d)-S_{j,C}(n,M,d')|
      <= 1-(1-|d-d'|)^n <= n|d-d'|.

**Proof.** For each coordinate use one uniform variable U_i to define flips 1{U_i< d} and 1{U_i< d'}. Couple the final permutations identically. The two full outputs agree whenever none of the n flip decisions differs, an event of probability (1-|d-d'|)^n, uniformly in the input word. Thus each channel row has total variation distance at most the displayed quantity. Apply any one encoder/decoder, using the same private random seeds in the comparison. Each message success changes by at most that quantity. Taking its average or its minimum preserves this bound. Taking suprema over the same code class in both directions completes the proof. The final inequality is the union bound. No growing-message factor appears. QED.

**Corollary NS.2 (canonical-noise reduction).** Fix lambda>0. For every legal array n d_n -> lambda and every positive integer sequence M_n, irrespective of its growth rate,

    S_{j,C}(n,M_n,d_n)-S_{j,C}(n,M_n,lambda/n) -> 0.

The expression lambda/n is used only for sufficiently large n; initial terms can be chosen legally in any way. Indeed the absolute difference is at most |n d_n-lambda|. Consequently the entire set of critical optimal-success limits at any specified message density is unchanged if the noise sequence is fixed to lambda/n. Noise approach rates cannot create additional limiting branches. Integer message offsets and blocklength phases can still determine a critical branch, as the exact integer examples in Module N show.

The critical-limit classification can therefore use canonical noise without adding a noise-approach parameter. The coupling is standard; its role here is the uniform original-channel reduction in Corollary NS.2.

### 3. Hausdorff stability of the critical limit sets

For c>0, define A_{j,C}(lambda,c) as all subsequential limits of S_{j,C}(n,M,lambda/n) along n tending to infinity and M/n tending to c. Equivalently this is the union of the cluster sets of all complete integer arrays M_n/n->c: any subsequence can be filled at omitted indices without changing that limit point. We use cluster sets specifically in this section; it does not assert that every cluster value can be realized as a convergent optimum along every blocklength. Corollary NS.2 separately applies without change to either full-sequence limits or subsequential limits.

**Theorem NS.3.** The sets A_{j,C}(lambda,c) are nonempty compact subsets of [0,1]. For any positive lambda,lambda',

    d_H(A_{j,C}(lambda,c), A_{j,C}(lambda',c))
      <= 1-exp(-|lambda-lambda'|).

**Proof.** Nonemptiness follows by applying compactness of [0,1] to M_n=max(1,ceil(c n)). For closedness, let a_r in A approach a. For each r choose n_r>n_{r-1}, an integer M_r with |M_r/n_r-c|<1/r, and a success value within 1/r of a_r. Their successes converge to a. Bounded closed subsets of [0,1] are compact.

For a in the first set, take its defining sequence and use exactly the same n and M in the lambda' channel. Along a further subsequence the latter successes converge to some b in the second set. Theorem NS.1 bounds |a-b| by the limit of 1-(1-|lambda-lambda'|/n)^n, namely 1-exp(-|lambda-lambda'|). Reverse the two intensities to obtain the Hausdorff bound. This statement does not assert interval-valued limit sets or rule out disconnected critical sets. QED.

### 4. A uniform two-symbol deterministic simulation

**Theorem PAD.1.** Let n>=1, M>=1, and 0<=d<1/2. Every P code of length n can be converted into a D code of length N=n+2 with the same M messages and crossover probability d, with loss in each message's success at most

    e_pad(n,d) = 2d(1-d)+2d+1/(n+2).

In particular, simultaneously for average and maximal success,

    S_{j,D}(n+2,M,d) >= S_{j,P}(n,M,d)-e_pad(n,d).

The construction uses a fixed zero and a fixed one appended to each deterministic input word. These symbols are not a shared random seed.

**Proof.** First derandomize the old encoder separately for each message. Let \(w_m\in\{0,\ldots,n\}\) be the resulting input weight of message \(m\). Symmetrize the old decoder within each output-weight class, obtaining probabilities \(a_m(t)\) with \(\sum_m a_m(t)=1\) for every old count \(t=0,\ldots,n\). Append \(01\) to each input. The new input weight of message \(m\) is \(w_m+1\in\{1,\ldots,N-1\}\), even when old weights were endpoints or repeated.

Couple the old \(n\) noise coordinates and use independent flips on the two appended coordinates. If \(Y\) is the old output count, the new count is
\[
Z=Y+1+B_0-B_1,
\]
where \(B_0,B_1\) are independent \(\operatorname{Bernoulli}(d)\) variables. Define the new randomized count rule by \(b_m(y)=a_m(y-1)\) for \(y=1,\ldots,N-1\). At each new endpoint \(y=0,N\), choose any probability vector \((b_m(y))_{m=1}^M\). On the event \(B_0=B_1\), one has \(b_m(Z)=a_m(Y)\). Since \(\Pr(B_0\ne B_1)=2d(1-d)\), this new private count decoder loses at most \(2d(1-d)\) in each message's success.

For every interior new count \(y\), put \(L_y=\binom{N}{y}\ge N\). Choose nonnegative integers \(A_m(y)\) with \(\sum_m A_m(y)=L_y\) and \(A_m(y)\ge\lfloor L_y b_m(y)\rfloor\); distribute the unassigned words arbitrarily. Assign the \(L_y\) equally likely full output words to labels according to these integer allocations. Write \(K_m^{\mathrm{pad}}(y)=\Pr\{Z=y\mid\text{message }m\}\) for the new length-\(N\) count law. For each label \(m\), the total loss on interior counts is at most
\[
\sum_{y=1}^{N-1}\frac{K_m^{\mathrm{pad}}(y)}{L_y}\le\frac1N,
\]
because \(A_m(y)/L_y\ge b_m(y)-1/L_y\). There is no factor \(M\).

Assign the all-zero and all-one output words arbitrarily. Since the new input weight \(w_m+1\) is interior, \(K_m^{\mathrm{pad}}(0)=d^{w_m+1}(1-d)^{N-w_m-1}\) and \(K_m^{\mathrm{pad}}(N)=d^{N-w_m-1}(1-d)^{w_m+1}\), each at most \(d\), with \(d=0\) interpreted directly. The additional per-message loss is at most \(2d\). Combining the three losses proves the theorem. The same deterministic encoder and decoder meet both success criteria. QED.

**Corollary PAD.2.** Uniformly over every sequence of message counts, if n d_n->lambda in (0,infinity), the preceding simulation loss tends to zero, with explicit bound at most 4d_n+1/(n+2). The receiving length-(n+2) experiment still has finite expected corruption intensity tending to lambda. If both blocklengths use their respective canonical crossover probabilities lambda/n and lambda/(n+2), an additional application of NS.1 costs at most 2lambda/n; thus the same conclusion holds with an explicit O(1/n) bound.

This is a comparison across two different blocklengths. It does not imply same-n D/P equality at critical density. The separate integer-density theorem gives sequences where same-n equality is false, and where one additional symbol is insufficient while two are sufficient.

## Module K. All subunit-density critical sets and density one above unit intensity

### 1. Result and prior inputs

Write \(S_n^C(M_n)\) for optimal minimum success in original code class
\(C\in\{D,P\}\). The existing all-success global theorem gives a continuous
nonincreasing function

\[
 C_\lambda(s)=\int_0^1\frac{1}{\rho_{\lambda,\theta}(s)}\,d\theta,
 \qquad 0< s<1,
\tag{1.1}
\]

with limits infinity and zero at the two success endpoints. Its sharp
enclosure theorem puts all success limits at density \(c\) in the level
interval \(\{s:C_\lambda(s)=c\}\). Its common-locking theorem says that a
nondegenerate such interval forces every interior-composition local lift to
have one common rational rotation \(1/c\) on that whole interval. These are
prior inputs from Module E and
Module F, not new claims here.

**Theorem A (all subunit densities).** For every \(\lambda>0\) and every
\(0< c<1\), there is a unique \(s_\lambda(c)\in(0,1)\) satisfying
\(C_\lambda(s_\lambda(c))=c\). For every sequence of integer message counts
\(M_n/n\to c\), every noise array \(n\delta_n\to\lambda\), and each original
class \(C=D,P\),

\[
 S_n^C(M_n)\longrightarrow s_\lambda(c).
\tag{1.2}
\]

Thus the complete original D/P optimal-error attainable set at every
strictly subunit density is the singleton \(\{1-s_\lambda(c)\}\). This is
not an assertion that the endpoints of every rational envelope are
attainable with every prescribed message sequence; it proves that those
endpoints coincide throughout the stated density range.

**Theorem B (density one above the threshold).** For \(\lambda>1\), the
level set of \(C_\lambda\) at density one is also a singleton, and the same
full-sequence conclusion holds. At \(\lambda=1\), the already established
density-one theorem supplies the singleton \(\{e^{-1}\}\) in success. At
\(0<\lambda<1\), the existing two-point success set
\(\{e^{-\lambda}/(2-\lambda),e^{-\lambda}\}\), with its original message
thresholds, is retained exactly.

The new ingredient is a local map construction: for every rational
\(r>1\), some interior Skellam composition has a success at which its
greedy lift is conjugate to a rigid translation by \(r\). Its rational
iterate is an exact translation on every phase, so this composition cannot
lock at \(r\) over any nontrivial success interval.

### 2. A two-piece map from three kernel atoms

Let \((q_i)_{i\in\mathbb Z}\) be a positive strictly log-concave probability
mass function. With jittered row density \(f(x)=q_{\lfloor x\rfloor}\),
define

\[
 G(x,y)=\max_{z\in\mathbb Z}\int_x^y f(t-z)\,dt,
 \qquad G(x,T_s(x))=s.
\tag{2.1}
\]

The established greedy-map theory supplies a continuous strictly increasing
degree-one lift \(T_s\), strictly increasing in \(s\).

Fix an integer \(k\ge1\) and an integer \(j\). Suppose

\[
 a=q_{j-1},\qquad b=q_j,\qquad d=q_{j+k},\qquad 0< a< d< b.
\tag{2.2}
\]

Put

\[
 H=\sum_{\ell=j+1}^{j+k-1}q_\ell,\qquad
 u=\frac{d-a}{b-a},\qquad
 v=\frac{a(b-d)}{d(b-a)},\qquad
 s=H+b+\frac{a(b-d)}{b-a},
\tag{2.3}
\]

where the sum is empty when \(k=1\). Then \(0< u,v<1\), and
\(s\in(0,1)\); the latter also follows directly from the interval masses
computed in the proof below.

**Lemma 1 (exact two-piece greedy map).** At the success in (2.3), for
\(0\le x\le1\),

\[
 T_s(x)=
 \begin{cases}
 k+v+(b/d)x,&0\le x\le u,\\
 k+1+(a/d)(x-u),&u\le x\le1.
 \end{cases}
\tag{2.4}
\]

The two pieces agree at \(T_s(u)=k+1\), and the endpoint values differ by
one. No other row gives a larger mass on either proposed interval.

**Proof.** We first record the elementary ordering needed to check that
last assertion. Strict log-concavity means that \(q_{i+1}/q_i\) strictly
decreases with \(i\). From \(a< b\), all preceding ratios are larger than
one, so \(g=q_{j-2}< a\). From \(b>d\), the last ratio in the product
\(d/b\) is smaller than one, so \(f=q_{j+k+1}< d\). All intermediate terms
between \(b\) and \(d\) are greater than their smaller endpoint \(d\).
In particular, with \(e=q_{j+1}\), \(c_*=q_{j+k-1}\),

\[
 e\ge d,\qquad c_*>d,
\tag{2.5}
\]

where for \(k=1\) the definitions give \(e=d\), \(c_*=b\).

For any fixed real interval, its mass as a function of integer row shift
is log-concave. One way to verify this elementary fact is to write that
mass as a convolution of \((q_i)\) with the interval's cell-overlap
weights. Those weights have two endpoint fractions, intervening ones,
and zeros outside, and hence are log-concave without internal zeros.
Convolution preserves log-concavity: their Toeplitz matrices are TP2, and
the two-by-two Cauchy–Binet identity preserves nonnegative minors under
matrix multiplication. The second factor has finite support here, so
there is no convergence issue in that argument. Consequently, a row
whose mass is no smaller than both neighboring rows is globally maximal.

For \(0\le x\le u\), put \(\nu=v+(b/d)x\in[v,1]\) and consider the
interval \([x,k+\nu]\). The row with left-cell index \(j\) has mass

\[
 (1-x)b+H+\nu d=H+b+dv=s.
\tag{2.6}
\]

Its mass minus that of the row with left-cell index \(j-1\) is

\[
 c_*-a-x(b-a)+\nu(d-c_*).
\tag{2.7}
\]

This is affine in \(x\), vanishes at \(x=u,\nu=1\), and has derivative
\(a-bc_*/d<0\). It is therefore nonnegative throughout the first piece.
Its mass minus that of the row with left-cell index \(j+1\) is

\[
 b-d-x(b-e)+\nu(d-f)
 =(1-x)(b-d)+x(e-d)+\nu(d-f)>0.
\tag{2.8}
\]

Thus this row is globally maximal.

For \(u\le x\le1\), put \(\nu=(a/d)(x-u)\in[0,v]\) and consider
\([x,k+1+\nu]\). The row with left-cell index \(j-1\) has mass

\[
 (1-x)a+b+H+\nu d=b+H+a(1-u)=s.
\tag{2.9}
\]

Its mass minus that of the row with left-cell index \(j\) is

\[
 a-d+x(b-a)+\nu(d-f).
\tag{2.10}
\]

This vanishes at \(x=u,\nu=0\) and has strictly positive derivative.
Its mass minus that of the row with left-cell index \(j-2\) is

\[
 (1-x)(a-g)+(1-\nu)(c_*-a)+\nu(d-a)>0.
\tag{2.11}
\]

Again it is globally maximal. Positivity of every kernel atom makes the
maximal interval mass strictly increasing with its right endpoint, so
these mass identities identify the earliest finish exactly. They also
show \(0< s<1\), because each interval is bounded and the row has full
support. This proves (2.4). ∎

### 3. Exact conjugacy and disappearance of a rational tongue

Set

\[
 h=\frac{a}{b-a}>0,\qquad
 \Phi(x)=\frac{\log((x+h)/h)}{\log(b/a)}\quad(0\le x\le1),
\tag{3.1}
\]

and extend \(\Phi\) by \(\Phi(x+1)=\Phi(x)+1\). This is a strictly
increasing circle-lift homeomorphism, since \((1+h)/h=b/a\).

**Lemma 2 (rigid conjugacy).** The map in Lemma 1 satisfies

\[
 \Phi(T_s(x))=\Phi(x)+r,
 \qquad
 r=k+\frac{\log(b/d)}{\log(b/a)}\in(k,k+1).
\tag{3.2}
\]

**Proof.** On the first piece,
\(h+v+(b/d)x=(b/d)(h+x)\). On the second,
\(h+(a/d)(x-u)=(a/d)(h+x)\). Substitution in (3.1), keeping the respective
integer parts \(k\) and \(k+1\), gives (3.2) in both cases. ∎

If \(r=p/q\) is rational in lowest terms, Lemma 2 gives

\[
 T_s^q(x)=x+p\qquad\text{for every }x.
\tag{3.3}
\]

At any smaller success \(s'\), strict pointwise monotonicity implies
\(T_{s'}^q(x)< x+p\) on every phase; compactness makes the displacement
gap uniform. The displacement bound for translation numbers then gives
\(\rho(s')< p/q\). At every larger success the reverse strict inequality
holds. Thus **this composition's complete locking interval at \(p/q\)
is the single success in (2.3)**. This is stronger than merely finding a
periodic orbit, which by itself would not exclude locking.

The logarithmic conjugacy is a standard type of piecewise linear
circle-map mechanism. The contribution here is its exact occurrence in
the interval greedy optimization, and the composition argument below;
no priority claim for general PL conjugacy is made.

### 4. Skellam composition realizes every rotation above one

For \(0<\theta<1\), the local signed-Poisson law is

\[
 q_i(\theta)=e^{-\lambda}
 \left(\frac{1-\theta}{\theta}\right)^{i/2}
 I_{|i|}\bigl(2\lambda\sqrt{\theta(1-\theta)}\bigr).
\tag{4.1}
\]

It is positive and strictly log-concave, as established and sourced in the
existing local manuscript. It is continuous up to \(\theta=0,1\), where
it becomes positive and negative Poisson noise, respectively. In
particular,

\[
 \frac{q_\ell(\theta)}{q_{-\ell}(\theta)}
 =\left(\frac{1-\theta}{\theta}\right)^\ell
 \quad(\ell\ge1).
\tag{4.2}
\]

At \(\theta=1/2\), it is symmetric and strictly decreases with \(|i|\).

**Lemma 3 (coverage).** Fix \(\lambda>0\), integer \(k\ge1\), and
\(0<\tau<1\). There exist an interior composition \(\theta\) and an
integer \(j\) for which (2.2) holds and

\[
 \frac{\log(b/d)}{\log(b/a)}=\tau.
\tag{4.3}
\]

**Proof for even \(k=2m\), \(m\ge1\).** Choose \(j=-m\), so
\(a=q_{-m-1},b=q_{-m},d=q_m\). At \(\theta=1/2\),
\(a< b=d\). For every \(\theta>1/2\), (4.2) gives \(d< b\).
As \(\theta\uparrow1\), \(a\) tends to the strictly positive Poisson
mass at \(m+1\), whereas \(d\) tends to zero. Hence there is a first
\(\theta_+\in(1/2,1)\) with \(a=d\). On
\((1/2,\theta_+)\), one has \(a< d< b\). The continuous ratio in (4.3)
has limits zero at the left endpoint and one at the right endpoint.
The intermediate value theorem supplies every \(\tau\in(0,1)\).

**Proof for odd \(k=2m+1\), \(m\ge1\).** Choose \(j=-m\), so
\(a=q_{-m-1},b=q_{-m},d=q_{m+1}\). For every \(\theta<1/2\),
(4.2) gives \(a< d\). At \(\theta=1/2\), \(a=d< b\).
As \(\theta\downarrow0\), \(b\) tends to zero while \(d\) tends to a
strictly positive Poisson mass. Let \(\theta_-\in(0,1/2)\) be the left
endpoint of the connected component of \(\{\theta:b>d\}\) containing
\(1/2\). Then \(b=d\) at \(\theta_-\), and on
\((\theta_-,1/2)\) one has \(a< d< b\). The ratio in (4.3) again runs
continuously from zero to one. No monotonicity in composition is assumed
or needed.

**Proof for \(k=1\).** Take \(j=0\), so
\(a=q_{-1},b=q_0,d=q_1\). Again \(a< d\) for \(\theta<1/2\), and
\(a=d< b\) at \(1/2\). Define \(\theta_-\in[0,1/2)\) as the left
endpoint of the component of \(\{b>d\}\) adjacent to \(1/2\).
If \(\theta_->0\), the preceding argument applies unchanged. If
\(\theta_-=0\), then as \(\theta\downarrow0\),

\[
 a\to0,\qquad b\to e^{-\lambda},\qquad
 d\to\lambda e^{-\lambda}>0.
\tag{4.4}
\]

The denominator \(\log(b/a)\) tends to infinity while
\(\log(b/d)\) stays bounded. Hence their ratio tends to zero.
It tends to one at \(\theta=1/2\), completing this final case. ∎

Lemma 3 and Lemma 2 construct a composition with an exactly rigid
rational iterate at every noninteger rational rotation \(r>1\).

### 5. The integer rotations

For completeness the integer rotations admit a simpler construction.

**Lemma 4 (equal endpoint atoms).** If a strictly log-concave positive
kernel has \(q_a=q_{a+L}\) for an integer \(L\ge1\), then at

\[
 s_0=\sum_{i=a}^{a+L-1}q_i
\tag{5.1}
\]

the greedy map is \(T_{s_0}(x)=x+L\) for every real \(x\).

**Proof.** Write \(W_j=\sum_{i=j}^{j+L-1}q_i\). The ratio
\(q_{j+L}/q_j\) strictly decreases in \(j\), so
\(W_{j+1}-W_j=q_{j+L}-q_j\) is positive for \(j< a\), zero for
\(j=a\), and negative for \(j>a\). Therefore
\(W_a=W_{a+1}=s_0\) is the largest length-\(L\) integer-cell mass.
Every length-\(L\) interval at phase \(x\in[0,1]\), in any row, has
mass \((1-x)W_j+xW_{j+1}\le s_0\). The row with left-cell index \(a\)
has mass exactly \(s_0\) for every phase because its endpoint atoms
agree. Thus \(G(x,x+L)=s_0\), proving the claim. ∎

For even \(L=2m\ge2\), take the symmetric composition and \(a=-m\).
For odd \(L=2m+1\ge3\), take \(a=-m\): at the positive-Poisson endpoint
\(q_{-m}=0< q_{m+1}\), whereas at the symmetric composition
\(q_{-m}>q_{m+1}\). Continuity supplies an interior equality. Thus every
integer rotation \(L\ge2\) also has an interior composition with an exact
translation and hence a zero-width locking interval.

For \(L=1\) and \(\lambda>1\), compare \(q_0,q_1\). At
\(\theta=0\), \(q_1=\lambda q_0>q_0\); at \(\theta=1/2\),
\(q_0>q_1\). Their interior equality supplies Lemma 4 with \(L=1\).
This proves the additional local fact needed for Theorem B.

### 6. Passage to every original triangular array

Suppose a nondegenerate level interval of \(C_\lambda\) had density
\(0< c<1\). The existing common-locking theorem forces a common rational
rotation \(r=1/c>1\) at every interior composition on that interval.
If \(r\) is a noninteger rational, Lemmas 1–3 construct an interior
composition whose locking interval at \(r\) is a singleton, a
contradiction. If \(r\) is an integer at least two, Lemma 4 gives the
same contradiction. Irrational common rotations are already excluded by
the prior common-locking theorem. Thus the level interval at every
\(0< c<1\) is a singleton.

Existence follows from the continuity and endpoint range of
\(C_\lambda\). The prior sharp-enclosure theorem then gives (1.2),
separately for original D and P and for every allowed noise and message
array. This proves Theorem A without any additional assumption on finite
offsets or rates of convergence. The \(L=1\), \(\lambda>1\) case of
Lemma 4 proves Theorem B by the same argument. No high-error same-message
derandomization is asserted or used.

## Module L. Parity obstruction and even-denominator universality

### 1. New result and its exact dependence on the existing work

Let \(C_\lambda(s)\) denote the normalized maximal-error fixed-success capacity in the existing all-success theorem G-all. Thus, for every \(\lambda>0\), \(0< s<1\), every \(n\delta_n\to\lambda\), and both original classes \(C\in\{D,P\}\),

\[
 N_n^C(s)/n\longrightarrow C_\lambda(s)
 =\int_0^1\rho_{\lambda,\theta}(s)^{-1}\,d\theta.
\tag{1.1}
\]

The existing common-locking theorem states that a nondegenerate constant interval of \(C_\lambda\) at density \(c\) forces all interior composition lifts to have one common rational rotation \(1/c\) throughout that interval. The earlier irrational-density result uses that statement to exclude irrational \(c\).

**Theorem 1 (new parity obstruction).** If \(C_\lambda(s)=c\) on a nondegenerate success interval, then \(c\) is rational and its denominator in lowest terms is odd.

**Corollary 2 (new full-sequence universality).** Let \(c=u/v>0\) be in lowest terms with \(v\) even. For every \(\lambda>0\), the equation

\[
 C_\lambda(s)=c
\tag{1.2}
\]

has exactly one solution \(s_\lambda(c)\in(0,1)\). For every integer message sequence \(M_n/n\to c\), every permissible noise sequence \(n\delta_n\to\lambda\), and both original code classes,

\[
 S_n^D(M_n)\longrightarrow s_\lambda(c),\qquad
 S_n^P(M_n)\longrightarrow s_\lambda(c).
\tag{1.3}
\]

Consequently the complete optimal-error attainable sets agree and are the singleton \(\{1-s_\lambda(c)\}\). This includes all positive intensities and all positive rational densities with even reduced denominator; no success-above-one-half restriction is imposed.

In particular all densities \(1/2,1/4,3/4,1/6,5/6,3/10,7/10\), and infinitely many others, have universal limits even though they are rational. The parity argument alone leaves, for example, \(c=1,2/3,3/11\) in the potentially critical class. Module K resolves the strictly subunit examples. The density-one two-point set in Module I remains unchanged.

The new mathematical input is the symmetric local-kernel theorem below. It applies to every positive, strictly unimodal symmetric integer noise law, not only to Skellam noise. Its proof is elementary and uses the actual greedy map, not an assumption of equally spaced optimal codes.

### 2. Symmetric local kernels and even-window masses

Let \((q_j)_{j\in\mathbb Z}\) be a probability mass function satisfying

\[
 q_j=q_{-j}>0,\qquad q_0>q_1>q_2>\cdots.
\tag{2.1}
\]

The jittered density is \(f(x)=q_{\lfloor x\rfloor}\), symmetric about \(1/2\), and its integer translates are the available local rows. For \(a< b\), put

\[
 G(a,b)=\max_{z\in\mathbb Z}\int_a^b f(x-z)\,dx.
\tag{2.2}
\]

For \(0< s<1\), define the earliest-finish map \(T_s(a)\) by \(G(a,T_s(a))=s\). Positivity gives uniqueness of the right endpoint. The usual finite-competitor argument proves that \(T_s\) is a continuous strictly increasing degree-one lift. The same properties and exact correspondence with the local packing problem are proved for the log-concave kernels in Module C. The present geometric calculation itself needs only (2.1).

For \(m\ge1\), define

\[
 A_{2m}=q_0+2\sum_{j=1}^{m-1}q_j+q_m,
 \qquad A_0=0.
\tag{2.3}
\]

Then \(A_{2m}\uparrow1\), and

\[
 A_{2m+2}-A_{2m}=q_m+q_{m+1}.
\tag{2.4}
\]

**Lemma 3 (even-window identity).** For every real \(a\) and integer \(m\ge0\),

\[
 G(a,a+2m)=A_{2m}.
\tag{2.5}
\]

**Proof.** Translate \(a\) into \([0,1]\). The mass of an interval of a fixed length under a symmetric unimodal density is nonincreasing in the distance between its midpoint and the density's symmetry center. Indeed, shifting an interval toward that center adds mass on the nearer side and removes mass at no smaller radial distance; this comparison also follows by integrating the pointwise radial monotonicity of \(f\). Hence among the integer translates, an optimum has symmetry center nearest the interval midpoint. For \([a,a+2m]\), row shift \(m\) is such a choice. Its mass is

\[
 (1-a)q_m+\sum_{j=-m+1}^{m-1}q_j+a q_m=A_{2m}.
\]

The degenerate interval \(m=0\) has zero mass. The choice is valid also at tied endpoints \(a=0,1\). ∎

Consequently \(T_{A_{2m}}(a)=a+2m\) when \(m\ge1\). Between consecutive such successes, fix the unique \(m\ge0\) satisfying

\[
 A_{2m}< s< A_{2m+2},
\]

and write

\[
 r=\frac{q_{m+1}}{q_m}\in(0,1),\qquad
 t=\frac{s-A_{2m}}{q_m}\in(0,1+r),\qquad
 b_* =1-\frac{t}{1+r}.
\tag{2.6}
\]

The greedy interval length is strictly between \(2m\) and \(2m+2\).

### 3. An exact three-breakpoint formula

**Lemma 4.** For \(0\le a\le1\),

\[
 T_s(a)=2m+F_{r,t}(a),
\tag{3.1}
\]

where the following pieces are used only on their nonempty indicated intervals:

\[
F_{r,t}(a)=
\begin{cases}
 a+t,&0\le a\le1-t\quad(t\le1),\\
 1+(a+t-1)/r,&\max(0,1-t)\le a\le b_*,\\
 1+t-r+ra,&b_*\le a\le\min(1,1-(t-1)/r),\\
 1+a+(t-1)/r,&1-(t-1)/r\le a\le1\quad(t\ge1).
\end{cases}
\tag{3.2}
\]

The pieces agree at their boundaries and satisfy \(F_{r,t}(1)=F_{r,t}(0)+1\). Modulo integers, every affine breakpoint of \(T_s\) belongs to

\[
 \{0,\ T_s^{-1}(0),\ b_*\}\pmod1.
\tag{3.3}
\]

Moreover \(b_*\) is the unique phase in \([0,1)\) satisfying

\[
 b_*+T_s(b_*)=2m+2\in2\mathbb Z.
\tag{3.4}
\]

**Proof.** By the midpoint comparison used in Lemma 3, for an interval starting at \(a\in[0,1]\) and having length between \(2m\) and \(2m+2\), one may choose its optimal row shift among \(m,m+1\). The two centers exchange optimality when \(a+T_s(a)=2m+2\), that is, when the interval midpoint lies halfway between their symmetry centers. Before the right boundary crosses \(2m+1\), the first row gives extra mass \(q_m(T_s(a)-2m-a)\), yielding the first piece. When the right boundary is \(2m+1+v\), the two candidate extra masses above \(A_{2m}\) are

\[
 (1-a)q_m+v q_{m+1},\qquad
 (1-a)q_{m+1}+v q_m.
\tag{3.5}
\]

Solving for the earliest right boundary gives the second and third pieces. Their intersection is \(a=b_*\), with \(v=t/(1+r)\). If the right boundary crosses \(2m+2\), the selected row has equal density \(q_{m+1}\) at both boundary cells, giving the last piece. This proves (3.2).

If \(t<1\), the extra breakpoint \(1-t\) is mapped to the integer \(2m+1\). If \(t>1\), the extra breakpoint \(1-(t-1)/r\) is mapped to \(2m+2\). At \(t=1\), that breakpoint coincides with phase zero. The seam at zero and the center-switch point \(b_*\) are the only other possible breakpoints. This proves (3.3). Equation (3.4) follows by substitution. Since \(a+T_s(a)\) is strictly increasing and increases by two as \(a\) increases by one, it meets exactly one even integer per period, with the stated value. ∎

### 4. Reflection symmetry and the even-numerator theorem

Integer translation and reflection of (2.2) give

\[
 G(a,b)=G(-b,-a).
\tag{4.1}
\]

The reflection takes row \(z\) to row \(-z-1\); this accounts for the jitter's center at \(1/2\). It follows exactly that

\[
 T_s(-T_s(a))=-a,
 \qquad T_s^{-1}(x)=-T_s(-x).
\tag{4.2}
\]

**Theorem 5 (symmetric local parity theorem).** Let \(p/q>0\) be in lowest terms and suppose \(p\) is even. There is a unique success \(s_0\in(0,1)\) for which the local translation number is \(p/q\). At this success one has the stronger identity

\[
 T_{s_0}^{\,q}(a)=a+p\qquad\text{for every }a\in\mathbb R.
\tag{4.3}
\]

In particular the locking interval at \(p/q\) has zero width. More explicitly,

\[
 s< s_0\implies\rho(s)< p/q,
 \qquad s>s_0\implies\rho(s)>p/q.
\tag{4.4}
\]

**Proof.** The function \(s\mapsto T_s^q(0)\) is continuous and strictly increasing. Its limit is zero as \(s\downarrow0\), since a sufficiently short interval in a positive-density cell suffices for each of the fixed \(q\) iterations. Its limit is infinity as \(s\uparrow1\), since no interval of uniformly bounded length can capture probability approaching one from a full-support row, uniformly in starting phase. Thus there is a unique \(s_0\) with

\[
 T_{s_0}^{\,q}(0)=p.
\tag{4.5}
\]

If \(s_0=A_{2m}\), Lemma 3 already gives \(T_{s_0}(a)=a+2m\); reducedness forces \(q=1\), and all conclusions follow. Otherwise Lemma 4 applies. Abbreviate \(T=T_{s_0}\). Since \(p\) is even and coprime to \(q\), the integer \(q\) is odd.

The period of the orbit of zero on the circle is exactly \(q\). If it had a smaller period, its lift displacement divided by that period would give a nonreduced representation of \(p/q\), a contradiction. Relation (4.2) and (4.5) imply for every \(0\le j\le q\)

\[
 T^{q-j}(0)=p-T^j(0).
\tag{4.6}
\]

Indeed \(T^{-j}(0)=-T^j(0)\), while \(T^{q-j}(0)=T^{-j}(p)=T^{-j}(0)+p\).

Take \(j=(q-1)/2\), and set \(a=T^j(0)\). Then

\[
 a+T(a)=p\in2\mathbb Z.
\tag{4.7}
\]

By the uniqueness in (3.4), the phase of \(a\) is \(b_*\). Therefore the center-switch breakpoint belongs to the periodic orbit of zero. The other breakpoint classes in (3.3), namely zero and its inverse image, plainly belong to that same orbit.

It remains to use this complete breakpoint inventory. Cut the circle at all \(q\) points of this periodic orbit. On each intervening arc \(T\) is affine, because there is no breakpoint in its interior. The increasing homeomorphism \(T\) permutes these arcs cyclically. Consequently \(T^q\) is affine on each arc and fixes both its endpoints on the circle; in the lift its endpoint displacement is \(p\). An affine map with these two endpoint values is exactly \(a\mapsto a+p\) on that arc. Continuity covers the orbit points. This proves (4.3).

For \(s< s_0\), strict monotonicity of the maps and of composition gives \(T_s^q(a)< a+p\) for every phase. Compactness of a period makes the gap uniformly positive, so the standard displacement bound gives \(\rho(s)< p/q\). The argument above \(s_0\) is identical with the inequalities reversed. This proves both uniqueness and (4.4). ∎

The key point is not reflection symmetry alone. A general reversible circle map can have rational locking. Here the explicit three-breakpoint formula puts *every* breakpoint on one periodic orbit when the numerator is even, forcing the finite-order identity (4.3).

### 5. Application to the original coding problem

At composition \(\theta=1/2\), the signed-Poisson kernel is symmetric:

\[
 q_j=e^{-\lambda}I_{|j|}(\lambda)>0.
\tag{5.1}
\]

It is strictly log-concave by Module B, Section 3, equation (L0.1), using Baricz's Theorem 2.1 (Supplementary reference 3). Symmetry and strict log-concavity imply \(q_0>q_1>q_2>\cdots\): at zero, \(q_0^2>q_{-1}q_1=q_1^2\), and the positive adjacent ratios decrease thereafter. Thus (2.1) holds for every \(\lambda>0\).

Suppose a nondegenerate global plateau had density \(c=u/v\) in lowest terms with even \(v\). The existing common-locking theorem forces the central-composition lift to have constant rotation \(v/u\) throughout that interval. Its numerator \(v\) is even, contradicting Theorem 5. Combining this with the earlier irrational exclusion proves Theorem 1.

The function \(C_\lambda\) is continuous, nonincreasing, tends to infinity at zero success and to zero at unit success, by G-all and its range lemma. Its level set at any positive density is therefore a nonempty closed interval. Theorem 1 makes that interval a singleton for every even-denominator rational density. The existing sharp-enclosure theorem then gives (1.3) for every permitted sequence and for D and P separately. This proves Corollary 2 without a same-message derandomization assertion on a critical plateau.

## Module M. The replicated Bessel bottleneck occurs at central composition

### Statement

Let k>=2 be an integer, 0< lambda<=1/2, and theta in [0,1]. Write p=exp(-lambda) and let (a,b,d) be the probabilities at -1,0,1 of Poi(lambda(1-theta))-Poi(lambda theta). Define

    beta_k(theta)
      = b (b^2-a d)
        / ((k+1)b^2-b(a+d)-(k-1)a d).

The denominator is positive. The coefficient is strictly increasing as a function of x=lambda^2 theta(1-theta). Consequently its unique maximum is at theta=1/2 and its minima are at theta=0,1:

    min_theta beta_k(theta) = p/(k+1-lambda),

    max_theta beta_k(theta)
      = p I_0(lambda) (I_0(lambda)+I_1(lambda))
        / ((k+1)I_0(lambda)+(k-1)I_1(lambda)).

For every theta,

    beta_k(theta)-p/(k+1-lambda)
      >= [491 p/(7680 (k+1-lambda)^2)] lambda^2 theta(1-theta).

The positive constant is conservative, not sharp. In contrast, the existing k=1 theorem has its maximum at the two composition endpoints. Thus a literal extension of the old endpoint-maximum argument to k>=2 would be false.

### Positive series and elementary bounds

Put

    A(x)=sum_{j>=0} x^j/(j!)^2,
    B(x)=sum_{j>=0} x^j/[j!(j+1)!],
    C(x)=A(x)^2-x B(x)^2.

Independent Poisson summation gives, with x=lambda^2 theta(1-theta),

    b=p A(x),       a+d=p lambda B(x),
    a d=p^2 x B(x)^2.

These equalities include the endpoints by their continuous values. The usual Bessel notation is A(x)=I_0(2 sqrt(x)) and sqrt(x) B(x)=I_1(2 sqrt(x)). They are merely names for the displayed convergent series.

The Cauchy product and the finite Vandermonde identity give

    C(x)=sum_{j>=0} Cat_j x^j/(j!)^2,
    Cat_j=binomial(2j,j)/(j+1).

For completeness, the coefficients in A^2 and x B^2, after multiplication by (j!)^2, are binomial(2j,j) and binomial(2j,j-1), respectively. Their difference is Cat_j. All the series converge absolutely, so the products and termwise derivatives used below are legitimate.

For 0<=x<=1/16, we have

    1 <= A,       1 <= A' <= A <= 16/15,
    1 <= C,       1 <= C',             C <= 16/15,
    0 <= B' and B <= A.

Indeed A' has coefficients 1/[j!(j+1)!], so A'=B<=A; A<=sum_j x^j=1/(1-x)<=16/15. The first two Catalan coefficients are one. For the tail of C beginning at j=2, the first term is x^2/2 and each subsequent ratio is at most 4x/(j+1)^2<=1/9. Hence

    C <= 1+x+(9/16)x^2
      <= 1+1/16+9/4096 = 4361/4096 < 16/15.

This proves every bound, including the endpoints. The geometric estimate deliberately uses the looser 1/9 bound already valid for x<=1/4.

### Reciprocal representation and derivative sign

Let E=2A-lambda B and R=E/C. Since B<=A and lambda<=1/2,

    E >= (2-lambda)A >= 3/2.

Direct substitution and cancellation yield the exact identity

    beta_k(theta)=p/g_k(x),
    g_k(x)=R(x)+(k-1)/A(x).

Equivalently 1/beta_k = 1/beta_1+(k-1)/b. All terms are positive. In particular the denominator in the statement is positive.

Now E'=2A'-lambda B'<=2A'<=32/15. Since C>=1, C'>=1, C<=16/15, and E>=3/2,

    R' = E'/C - E C'/C^2
       <= 32/15 - (3/2)(15/16)^2
        = 32/15 - 675/512.

Also A'>=1 and A<=16/15 give

    (k-1) A'/A^2 >= 225/256.

Therefore

    g_k' = R'-(k-1)A'/A^2
         <= 32/15-1125/512
          = -491/7680 < 0.

It follows that beta_k is strictly increasing in x. At x=0, A=B=C=1 and g_k(0)=k+1-lambda. Because g_k decreases while remaining positive,

    d(p/g_k)/dx = -p g_k'/g_k^2
       >= 491 p/[7680 (k+1-lambda)^2].

Integration from zero proves the quantitative lower bound. The map theta -> theta(1-theta) has its unique maximum at one half, proving the extremizer statements.

At theta=1/2, a=d=p I_1(lambda), b=p I_0(lambda). Factoring numerator and denominator by b-a gives the stated maximum formula. The cancellation is legal: A-Bessel neighbor comparison yields I_1(lambda)< I_0(lambda) for this parameter range, or directly a/b<=lambda/2<1. At the endpoints (a,b,d)=(0,p,lambda p) or its reflection, giving p/(k+1-lambda). QED.

### Consequences and exact scope

At k=1, Module G places the largest lower plateau coefficient at a one-sided Poisson endpoint. Module N identifies beta_k(theta) as the replicated lower locking threshold. The coefficient proved here is instead largest at the symmetric composition for every k>=2 and lambda<=1/2.

This module proves the analytic coefficient statement. The local coding interpretation, global original-channel finite-defect theorem, and deterministic endpoint phase are proved in Modules N and S. No monotonicity assertion is made for lambda>1/2 or for noninteger replication parameters.

## Module N. Complete low-noise integer-density phases and exact defects

### 1. Exact theorem and the required analytic input

Keep the original binary BSC/permutation channel, the complete-output
deterministic class D, and the independent-private-randomized class P.
Let \(k\ge2\) be an integer and suppose
\[
0<\lambda<\log\frac{k+2}{k+1}.
\tag{K1}
\]
Set \(p=e^{-\lambda}\), and let
\[
q_\theta(j)=\Pr\{\operatorname{Poi}(\lambda(1-\theta))
                     -\operatorname{Poi}(\lambda\theta)=j\},
\quad 0\le\theta\le1.
\]
The two Poisson variables are independent. Write
\[
b_\theta=q_\theta(0),\quad
a_\theta=q_\theta(-1),\quad c_\theta=q_\theta(1),
\]
and define
\[
\beta_{\theta,k}
=\frac{b_\theta(b_\theta^2-a_\theta c_\theta)}
{(k+1)b_\theta^2-b_\theta(a_\theta+c_\theta)
 -(k-1)a_\theta c_\theta},\qquad
A_k=\max_{0\le\theta\le1}\beta_{\theta,k}.
\tag{K2}
\]
All denominators are positive. A useful identity is
\[
\frac1{\beta_{\theta,k}}
=\frac1{\beta_{\theta,1}}+\frac{k-1}{b_\theta},
\qquad
\beta_{\theta,1}=\frac{b_\theta^2-a_\theta c_\theta}
 {2b_\theta-a_\theta-c_\theta}.
\tag{K3}
\]

**Analytic input B (proved in Module M).** For every
\(k\ge2\) and \(0<\lambda\le1/2\), the expression
\(\beta_{\theta,k}\) strictly increases with
\(\theta(1-\theta)\). Consequently its unique maximum is at
\(\theta=1/2\), and
\[
A_k=
p\frac{I_0(\lambda)(I_0(\lambda)+I_1(\lambda))}
{(k+1)I_0(\lambda)+(k-1)I_1(\lambda)}.
\tag{K4}
\]
The proofs in Sections 2--5 use the maximum definition in (K2).
The closed form (K4) follows from the complete analytic proof in Module M,
which applies because (K1) implies lambda < 1/2.

**Theorem K.** Under (K1), for every noise sequence
\(0<\delta_n<1/2\), \(n\delta_n\to\lambda\), and every fixed
\(A_k< s< p/k\), eventually
\[
N_n^P(s)=k(n+1),\qquad N_n^D(s)=k(n-1)+2.
\tag{K5}
\]
Moreover, for every positive integer sequence \(M_n/n\to k\), put
\[
B_n^P=\mathbf1\{M_n>k(n+1)\},\qquad
B_n^D=\mathbf1\{M_n>k(n-1)+2\}.
\]
Then
\[
S_n^C(M_n)=(1-B_n^C)\frac pk+B_n^C A_k+o(1),
\qquad C\in\{D,P\}.
\tag{K6}
\]
In particular the complete attainable sets of optimal maximal errors
at this integer density are equal as sets:
\[
\mathcal A_{\max}^D(\lambda,k)
=\mathcal A_{\max}^P(\lambda,k)
=\{1-p/k,\ 1-A_k\}.
\tag{K7}
\]
Their branch-selection thresholds differ. In the entire message window
\[
k(n-1)+2< M_n\le k(n+1),
\tag{K8}
\]
the exact limiting private-randomization gain in success is
\[
S_n^P(M_n)-S_n^D(M_n)\longrightarrow p/k-A_k>0.
\tag{K9}
\]
Thus set equality does not imply equality along the same original
blocklength and message-count sequence.

### 2. An exact three-piece local greedy map

First consider any strictly positive strictly log-concave mass function
\(q\) on the integers whose unique mode is zero. Write
\(b=q(0)\), \(a=q(-1)\), \(c=q(1)\), and \(\tau=1-b\).
Suppose
\[
\tau< s< b.
\tag{K10}
\]
For the jittered observation \(z+D+U\), \(U\sim\operatorname{Unif}[0,1)\),
let \(T_s(x)\) be the earliest right endpoint of an interval beginning
at \(x\) that has probability \(s\) for some integer center \(z\).
It is the same lift as in the original all-success local theorem.
It obeys \(T_s(x+m)=T_s(x)+m\).

For \(0\le x\le1\), put
\[
d=s/b,\qquad h=(b-c)/(b^2-ac).
\]
Then
\[
T_s(x)=
\begin{cases}
x+d,&0\le x\le1-d,\\
1+\{s-b(1-x)\}/c,&1-d\le x\le1-hs,\\
1+\{s-a(1-x)\}/b,&1-hs\le x\le1.
\end{cases}
\tag{K11}
\]
The pieces agree at their junctions, including the degree-one endpoint.

To prove this, any center \(z\le-1\) has at most \(\tau< s\)
probability remaining to the right of \(x\ge0\), because its modal
cell lies entirely to the left. A center \(z\ge2\) has at most
\(\tau< s\) mass before coordinate 2. Center 1 always supplies the
target before coordinate 2, since its earliest endpoint is
\(1+\{s-a(1-x)\}/b\in(1,2)\) whenever the target is not reached in
the first cell. Thus only centers 0 and 1 can be minimizing. Before
coordinate 1, center 0 is best because \(b>a\). After coordinate 1,
the two candidate endpoints are the last two formulas in (K11);
their equality is exactly \(x=1-hs\). An infeasible center-0
endpoint beyond coordinate 2 cannot beat center 1 and is excluded
automatically by the minimum. This proves the entire formula.

Because each jitter density is at most \(b\),
\[
T_s(x)-x\ge s/b=d.
\tag{K12}
\]
The lift is continuous and strictly increasing, with positive piecewise
slopes \(1,b/c,a/b\). It is therefore an orientation-preserving
circle homeomorphism lift; its rotation number equals \(1/k\) exactly
when \(T_s^k(x)=x+1\) has a solution. This is the same classical
rational-rotation criterion used in the original manuscript.

#### Exact local locking interval

Within (K10),
\[
\rho(T_s)=1/k
\quad\Longleftrightarrow\quad
\beta_k\le s\le b/k,
\tag{K13}
\]
where \(\beta_k\) is (K2) for the present \(a,b,c\).

Indeed, (K12) excludes \(s>b/k\). If a k-cycle has winding one,
start it immediately after its only integer crossing. Writing its first
phase as \(v\), its first \(k-1\) steps stay in one cell and each
has increment \(d\); its last step crosses to \(1+v\). Hence
\[
1-kd\le v\le1-(k-1)d.
\tag{K14}
\]
There are two possible last branches of (K11), giving respectively
\[
v_- =\frac{b-ks}{b-c},\qquad
v_+ =\frac{s\{1+(k-1)a/b\}-a}{b-a}.
\tag{K15}
\]
The relevant last-branch junction for \(v\) is
\(v_*=1-(k-1)s/b-hs\). Substitution and multiplication by the
positive denominators show
\[
v_-\le v_*\ \Longleftrightarrow\ s\ge\beta_k,
\qquad
v_+\ge v_*\ \Longleftrightarrow\ s\ge\beta_k.
\tag{K16}
\]
These are linear inequalities in \(s\), with common root (K2).
There are no other crossing branches.

For completeness, the phase-range conditions introduce no further
restriction when \(\tau< s\le b/k\). For \(v_-\), the lower bound
in (K14) follows from \(b/(b-c)>1\); the upper bound is equivalent
to \(s\ge bc/[b+(k-1)c]\), which follows from \(s>\tau\ge c\).
For \(v_+\), its upper bound in (K14) is equivalent to \(ks\le b\).
If its branch condition in (K16) holds, the lower bound follows because
\(v_*>1-ks/b\). Thus (K13) is necessary and sufficient, including
the coincident endpoint cases by continuity. Below \(\beta_k\) the
rotation is strictly smaller than \(1/k\), by monotonicity and the
absence of a rational periodic point; above \(b/k\) it is strictly
larger by (K12).

### 3. The global density-k plateau

For the Skellam kernels with \(\lambda<1\), the historical Bessel
lemmas give
\[
b_\theta\ge p,\quad a_\theta/b_\theta\le\lambda\theta,
\quad c_\theta/b_\theta\le\lambda(1-\theta),\quad
\beta_{\theta,1}\le p/(2-\lambda).
\tag{K17}
\]
The first three inequalities also follow directly from the positive
series and log-concavity; the last is the already proved endpoint-maximal
density-one Bessel inequality. All endpoint quantities are interpreted
by their continuous one-sided limits.

Since \(b\ge a,c\),
\(\beta_1\ge b/2\): multiply by its positive denominator and use
\(b(a+c)\ge2ac\). Identity (K3) therefore gives
\[
\beta_{\theta,k}\ge b_\theta/(k+1)\ge p/(k+1)>1-p.
\tag{K18}
\]
The final strict inequality is exactly (K1). In the other direction,
using \(b_\theta\le1\), (K3) and (K17) imply
\[
\beta_{\theta,k}
\le\frac p{2-\lambda+(k-1)p}<\frac pk.
\tag{K19}
\]
For the last strict comparison, \(p>1-\lambda\) and
\(\lambda<1/(k+1)<1/k\) give
\(2-\lambda+(k-1)p>k+1-k\lambda>k\).
Consequently
\[
1-p< A_k< p/k.
\tag{K20}
\]
In particular the entire global plateau falls inside the domain (K10)
for every interior composition.

The existing all-success theorem identifies
\(C_\lambda(s)=\int_0^1 1/\rho(T_{\theta,s})\,d\theta\)
as both original classes' normalized fixed-success capacities. By
(K13),
\[
\{s:C_\lambda(s)=k\}=[A_k,p/k].
\tag{K21}
\]
Here is the strictness argument, which matters for critical inversion.
On this interval every local rotation is \(1/k\). For
\(1-p< s< A_k\), a neighborhood of a maximizer of \(\beta_{\theta,k}\)
has rotation less than \(1/k\), while all other compositions have
rotation at most \(1/k\) because \(s< p/k\le b_\theta/k\).
The integrand is thus at least \(k\) everywhere and strictly greater
on a positive-measure set. Hence \(C_\lambda(s)>k\). Smaller positive
\(s\) follow by monotonicity. For \(s>p/k\), compositions near an
endpoint satisfy \(s>b_\theta/k\) and have rotation greater than
\(1/k\); elsewhere monotonicity from \(A_k\) gives rotation at least
\(1/k\). Thus \(C_\lambda(s)< k\). These arguments need only
continuity of the interior local rotations and masses, already proved
in the original local theorem.

### 4. A finite barrier with k phases in each output cell

Fix \(A_k< t< s< p/k\). For \(0\le\theta\le1\), set
\[
x_\theta=\frac{b_\theta-kt}{b_\theta-c_\theta},\qquad
r_{\theta,j}=x_\theta+(j-1)t/b_\theta,
\quad 1\le j\le k.
\tag{K22}
\]
These are strictly increasing phases in \((0,1)\).
Positivity follows from \(kt< p\le b_\theta\).
For the upper endpoint, direct subtraction gives
\[
1-r_{\theta,k}
=\frac{t\{b_\theta+(k-1)c_\theta\}-b_\theta c_\theta}
{b_\theta(b_\theta-c_\theta)}>0,
\tag{K23}
\]
because \(t>1-p\ge c_\theta\). The phases are the \(v_-\)
periodic orbit in (K15). Thus each interval between consecutive phases
in one cell has maximum row mass exactly \(t\), and the wrap interval
from \(r_{\theta,k}\) to \(1+r_{\theta,1}\) also has maximum mass
\(t\). For the wrap interval, zero is one maximizing center; center
one has mass at most \(t\) by the middle-branch condition in (K16).
All other integer centers are dominated because the mode is zero and
the two columns are monotone away from their respective modes.

We now use the original finite kernel, without substituting a limit
inside a cardinality equality. Put
\[
\nu_n=n\delta_n^2+|n\delta_n-\lambda|,
\quad d_0=(1-\lambda)p>0,
\quad L_x=3\lambda/d_0^2.
\tag{K24}
\]
The standard marked-Poisson coupling gives
\(\operatorname{TV}(K_w(\cdot),q_{w/n}(\cdot-w))\le\nu_n\).
Each local mass is \(\lambda\)-Lipschitz in composition. Since
\(b-c\ge d_0\), the quotient in (K22) is \(L_x\)-Lipschitz:
\[
|x_\theta-x_\phi|
\le\left(\frac\lambda{d_0}+\frac{2\lambda}{d_0^2}\right)
|\theta-\phi|\le L_x|\theta-\phi|.
\tag{K25}
\]
Here \(0< b-kt<1\), and \(d_0\le1\), justify the displayed bound.

For any contiguous block of original count cells
\(w=A,\ldots,B\), place the \(k(B-A+1)\) barriers
\[
z_{w,j}=w+r_{w/n,j}.
\tag{K26}
\]
Assume \(n\delta_n<1\). The exact finite column-mode lemma already
proved in Module I, (A12)--(A14), says
that column \(y\) has its unique maximum at input weight \(y\), and
every nonnegative combination of columns \(w,w+1\) is maximized at
one of input weights \(w,w+1\). This applies to all original rows,
including rows far from the output interval.

It follows that the maximum row probability between any consecutive
barriers is at most
\[
t+\epsilon_n,
\qquad \epsilon_n=\nu_n+\frac{\lambda+L_x}{n}\longrightarrow0.
\tag{K27}
\]
For an interval inside a cell, the exact maximizing row is that cell's
weight and the only error is at most \(\nu_n\). For a wrap interval,
the two candidate original rows are frozen at composition \(w/n\),
costing at most \(\nu_n+\lambda/n\). Replacing the next cell's first
phase \(x_{(w+1)/n}\) by \(x_{w/n}\) costs at most \(L_x/n\), since
every jitter density is at most one. The resulting local masses are at
most \(t\), as established above. This proves (K27) uniformly.

#### A finite-subprobability complete-class observation

The exact greedy theorem remains valid after restricting to a contiguous
input-weight set and a contiguous output interval, even though each
restricted row may have total mass less than one. All row entries inside
the interval are strictly positive, and strict TP2 is inherited.
For a fixed repeated-weight multiset, the success-vector set is compact
and convex. Its minimax dual is unchanged except that the sum is over
retained outputs. A decoder choosing all labels uniformly has strictly
positive minimum success. Restricting its dual prior to positive weights
and then sending the restriction to zero gives a positive-success saddle
approximation just as in the original finite proof. Weighted MAP regions
are ordered by TP2; identical-row groups can be split by probability mass
into consecutive jitter intervals. A compact boundary limit therefore
gives an ordered-interval rule with the optimal minimum success. Earliest
finishing intervals then greedily dominate all feasible ordered rules.
No step uses row total mass one; the bound on perturbing the prior only
uses row mass at most one. Infeasible targets are exactly those above a
row's remaining subprobability mass.

#### Full interval: P capacity at most k(n+1)

Use cells \(A=0,B=n\) and success \(s\). For sufficiently large
\(n\), \(\epsilon_n< s-t\) and \(s< p_n=(1-\delta_n)^n\).
The first greedy boundary is \(s/p_n\), by stochastic ordering, and
\[
\frac{s}{p_n}>x_0=\frac{p-kt}{p(1-\lambda)}
\tag{K28}
\]
eventually. To check the strict limiting inequality, it suffices that
\(t/p>x_0\), equivalent to \(t>p/(k+1-\lambda)\). This holds
because \(t>A_k\ge\beta_{0,k}=p/(k+1-\lambda)\).

If two consecutive barriers bound maximum mass less than \(s\),
their earliest-finish relation is \(T_{n,s}(z_i)>z_{i+1}\).
Monotonicity and (K28) therefore imply that the j-th finite greedy
boundary lies after the j-th barrier. After \(k(n+1)\) steps it lies
after \(z_{n,k}\). The remaining tail is at most
\[
(1-r_{1,k})K_n(n)=\frac{t}{p}p_n< s
\tag{K29}
\]
eventually; stochastic ordering puts the largest remaining tail at input
weight \(n\). Hence there is no further step. The exact finite greedy
theorem gives \(N_n^P(s)\le k(n+1)\). The repeated-all-weights
construction gives the reverse inequality because \(p_n/k>s\)
eventually. This proves the first equality in (K5).

#### Interior interval: deterministic capacity at most k(n-1)+2

Suppose a D code has minimum success at least \(s\). Since
\(s>A_k>1-p\), eventually \(s>1-p_n\). As proved in
Module S, Section 2, each endpoint input weight can then
occur for at most one label: otherwise a label misses the unique all-zero
or all-one output and succeeds with probability at most \(1-p_n\).

Remove those at most two endpoint-input labels, and discard output counts
0 and \(n\). Every remaining input has \(1\le w\le n-1\), so
\[
K_w(0)=\delta_n^w(1-\delta_n)^{n-w}\le\delta_n,
\quad K_w(n)\le\delta_n.
\tag{K30}
\]
All retained labels still succeed on the interior outputs with probability
at least \(s_n'=s-2\delta_n\). Averaging over complete output words of
each interior type gives a fractional count decoder in the restricted
positive TP2 subprobability experiment. The preceding complete-class
observation applies; this does not assert that the original deterministic
code itself had an interval count decoder.

Use the barriers (K26) on \(A=1,B=n-1\). Eventually
\(s_n'>t+\epsilon_n\). The first greedy endpoint is
\[
1+s_n'/K_1(1),
\tag{K31}
\]
because it lies inside count cell 1 and that column is maximized by input
weight 1. Here \(K_1(1)\to p\) and \(s_n'\to s< p\).
Equation (K28)'s strict limiting margin shows (K31) is larger than the
first barrier \(1+x_{1/n}\). After \(k(n-1)\) possible steps, the
greedy boundary is past the last barrier in cell \(n-1\). The only
remaining retained output cell is \(n-1\). Its largest remaining mass
is
\[
(1-r_{(n-1)/n,k})K_{n-1}(n-1)\longrightarrow t< s,
\tag{K32}
\]
by column maximality, endpoint continuity, and (K29)'s phase calculation.
It is eventually less than \(s_n'\), so no further restricted message
fits. The original code has at most \(k(n-1)+2\) labels.

Conversely the explicit deterministic full-output type-class subdivision in Module S, Section 1,
construction gives \(k(n-1)+2\) labels with success at least
\(p_n/k-1/n>s\) eventually. This proves the second equality in (K5).
The argument never uses the false implication that deleting \(O(1)\)
labels preserves a critical optimal risk: it tracks both deleted labels
and the exact restricted capacity throughout.

### 5. Completion of the attainable-set proof

By (K21) and the original all-success capacity theorem, every sequence
\(M_n/n\to k\) in either class has
\[
A_k\le\liminf_n S_n^C(M_n)\le
\limsup_n S_n^C(M_n)\le p/k.
\tag{K33}
\]
This follows from the strict capacity comparisons on each side, exactly
as in the historical sharp-envelope argument; it does not declare the
interior of the inverse interval attainable.

On the lower-cardinality side of each threshold, the corresponding
explicit construction has success \(p_n/k\) or \(p_n/k-1/n\).
Combined with (K33), this forces the limit \(p/k\).
On the upper-cardinality side, every fixed \(s\in(A_k,p/k)\)
eventually permits at most the threshold count by (K5), strictly less
than \(M_n\). Thus \(\limsup S_n^C(M_n)\le s\); send
\(s\downarrow A_k\) and use (K33) to get limit \(A_k\).
These arguments apply to every infinite subsequence on either side;
if the side alternates, each error term in (K6) still tends to zero.
This proves (K6), (K7), and the exact same-sequence gap (K9).

## Module O. Exact rational probability and translation-number certificates

### 1. A rational finite kernel with a proved total-variation bound

Take rational lambda>0 and theta in (0,1). Represent D as a sum of N signed jumps, N~Poi(lambda), each positive with probability 1-theta. Conditional on N<=R, its mass function is rational:

\[
\widetilde q_R(k)=\frac1{S_R}
\sum_{\substack{0\le t\le R,\ 0\le a\le t\\2a-t=k}}
\frac{\lambda^t}{t!}\binom ta(1-\theta)^a\theta^{t-a},
\qquad S_R=\sum_{t=0}^R\lambda^t/t!.
\tag{C1}
\]

No approximation of exp(-lambda) is needed: it cancels under the conditioning. The conditional joint law differs from the original joint law in total variation by Pr(N>R); taking the signed sum cannot increase distance. Markov's inequality for the factorial moment gives

\[
\operatorname{TV}(q,\widetilde q_R)
\le\beta_R:=\min\{1,\lambda^{R+1}/(R+1)!\}.
\tag{C2}
\]

This is a conservative exact rational bound, not an empirical tail fit. The verifier independently obtains (C1) by summing the product of the positive and negative Poisson-series coefficients over a+b<=R, then normalizing by S_R.

### 2. Order bounds for the true greedy lift

Let T_q,s be the earliest right endpoint of a translate interval, starting at a, that has q probability at least s. Define T_tilde analogously for the jittered finite kernel. Include equality when its CDF target equals one; its upper support endpoint then attains the quantile. For beta_R< min(s-1/2,1-s), total variation gives, pointwise in a,

\[
T_{\widetilde q_R,s-\beta_R}(a)
\le T_{q,s}(a)
\le T_{\widetilde q_R,s+\beta_R}(a).
\tag{C3}
\]

Indeed an interval attaining s for q attains at least s-beta_R for the finite kernel, and an interval attaining s+beta_R for the finite kernel attains at least s for q. Every map in (C3) is nondecreasing and commutes with integer translation. The finite-kernel map may have jumps at support boundaries. This causes no difficulty: the order sandwich and iteration bounds below do not assume its continuity, strict log-concavity, or coding optimality. Only the true Skellam map needs the separate complete-class identification.

Use a dyadic mesh h=2^(-b). Starting with a_0^-=a_0^+=0, round each lower-map iterate down and each upper-map iterate up:

\[
a_{i+1}^-=h\left\lfloor T_{\widetilde q_R,s-\beta_R}(a_i^-)/h\right\rfloor,
\quad
a_{i+1}^+=h\left\lceil T_{\widetilde q_R,s+\beta_R}(a_i^+)/h\right\rceil.
\tag{C4}
\]

Monotonicity proves a_m^-<=T_q,s^m(0)<=a_m^+. Thus the classical unit rotation bound yields

\[
r_-:=\max\{1,(a_m^- -1)/m\}\le r(T_{q,s})
\le r_+:=(a_m^+ +1)/m,
\quad
1/r_+\le\alpha_q(s)\le1/r_-.
\tag{C5}
\]

The lower truncation at one uses the proved distinct-center theorem for the **true** q and s>1/2. It must be removed or replaced when extending this implementation to lower success targets. There is no floating-point acceptance test.

### 3. Independently checkable interval witnesses

The builder computes rational CDF inverses. The verifier does not call the builder's CDF, quantile or lift. It checks each claimed lower endpoint l by integrating the finite piecewise-constant masses directly over [a,l] for every integer center whose support intersects that interval. Each such integral must be <=s-beta_R.

Equality requires an extra support check: l must not lie strictly beyond that center's upper support. Otherwise a flat tail could allow an earlier first quantile even though the final interval mass equals the target. The finite conditional kernel has positive mass on every integer from -R to R, so this extra condition is sufficient to exclude an earlier quantile followed by a flat tail. Strictly smaller masses are already sufficient.

Each upper endpoint carries one integer-center witness whose direct interval mass is >=s+beta_R. This proves the required upper-map inequality. Centers beyond the finite support-intersection range have zero mass and cannot invalidate a lower witness. The final rational reciprocal and rotation calculations are rechecked exactly.

These witnesses separate discovery of a greedy endpoint from verification of its enclosing inequalities. A decimal rendering of the resulting interval is only a display; the saved rational endpoints are the certificate.

### 4. Certified integration over composition

For L uniform bins take theta_j=(2j+1)/(2L) and d=lambda/(2L). The marked-Poisson coupling proves TV(q_theta,q_theta_j)<=d in that bin. Passing between their local code families changes every success by at most d. The local packing-density theorem therefore gives

\[
\alpha_{\lambda,\theta_j}(s+d)
\le\alpha_{\lambda,\theta}(s)
\le\alpha_{\lambda,\theta_j}(s-d),
\tag{C6}
\]

provided both shifted successes exceed one half and are below one. If l_j and u_j are rational local bounds at those stricter and looser targets, then

\[
\frac1L\sum_j l_j
\le C_\lambda(s)\le\frac1L\sum_j u_j.
\tag{C7}
\]

The global verifier checks all local witnesses, their exact target shifts, their midpoint compositions and the rational sum. No original blocklength n is used anywhere in this certificate.

The implementation exposes L,m,b and the Poisson tail target explicitly. Increasing them supplies progressively tighter rational intervals. The saved runs report their actual widths; they are not described as meeting a smaller requested tolerance than they do.

### 5. Explicit a priori refinement bounds

For completeness, very conservative finite parameter choices show that an arbitrary rational width eta>0 is attainable without a dimension depending on n. Efficiency is not claimed. One can certify an interior integral and bound the two discarded composition intervals by their total length, because 0<=alpha<=1.

Choose 0< a<=min(1/4,eta/16) and a compact success neighborhood [s_-,s_+] inside (1/2,1). Choose an integer R0 with Pr(Poi(lambda)>R0)<(1-s_+)/4, using the rational bound (C2). The trial center x=ceil(a_left)+R0+1 gives a right endpoint at most a_left+B, B=2R0+3. Every minimizing center is within B+R0+1 of the left endpoint, by the median condition. All relevant CDF arguments are therefore in [-K,K], where K=3R0+7 is a conservative integer choice.

Uniformly for theta in [a,1-a] and |k|<=K,

\[
q_{\lambda,\theta}(k)
\ge m_0:=3^{-\lceil\lambda\rceil}
\frac{\min\{1,(\lambda a)^K\}}{K!}>0.
\tag{C8}
\]

To verify this, use the event that the opposite-sign Poisson count is zero and the count of the desired sign is |k|. Its mass is exp(-lambda) times a Poisson-series coefficient. The inequality exp(-lambda)>=3^(-ceil(lambda)) follows from e<3. This bound deliberately sacrifices sharpness for rational computability.

The relevant inverse CDF is 1/m0-Lipschitz. The lift is K0=1/m0-Lipschitz in its starting boundary and at most 1/m0-Lipschitz in its success target, locally within the selected compact neighborhood; subdividing increments extends the bounds across that neighborhood. If two lifts differ by at most z, their m-th iterates differ by at most z S_m, where S_m=sum_(i=0)^(m-1) K0^i. Together with the unit displacement bound in Module C, equation (D.1), their rotations differ by at most 2/m+z S_m/m. Reciprocals do not enlarge this difference because rotations are at least one.

For example, choose m>=ceil(64/eta). Choose the composition-induced target shift d, the tail bound beta_R and dyadic rounding mesh h small enough that

\[
d,\beta_R\le
\min\{(s_--1/2)/8,(1-s_+)/8,\eta m m_0/(1024S_m)\},
\qquad h\le\eta m/(1024S_m).
\tag{C9}
\]

Use an interior midpoint partition whose bin width is at most 2d/lambda. The targets occurring in the comparison lie in the slightly enlarged interval

\[
[s_--3(s_--1/2)/8,\;s_++3(1-s_+)/8].
\]

The R0 tail budget above still gives a bounded trial endpoint for this enlargement: the remaining upper-tail allowance is at least 5(1-s_+)/8, exceeding twice the chosen tail: 2 tau_R0<(1-s_+)/2. This is the required margin for the left and right omitted tails of the trial interval. Thus the same B,K,m0 can be used. The finite-kernel lift at s±beta differs from the true lift at s by at most 2beta/m0; after m rounded steps the positional error is at most E_m=(2beta/m0+h)S_m. Including the success shifts ±d and both unit rotation errors, the final rotation enclosure width is bounded by

\[
\frac{2+(2d/m_0+4\beta_R/m_0+2h)S_m}{m}
\le 5\eta/128.
\]

Reciprocals cannot enlarge it. For the interior grid use weights (1-2a)/L, and add 2a only to the upper bound. Since 2a<=eta/8, the total integral enclosure has width at most 21eta/128< eta. Every selected number is a rational expression or a terminating factorial-tail search in lambda,s,eta. Formula (C9) can be extremely costly; it is an existence bound for a fully specified finite local algorithm, not a polynomial-time claim.

The supplied program implements the sharper observed rational brackets (C4)–(C7), with a full-domain grid. Its fixed-parameter certificates remain valid independently of these conservative refinement estimates. This module certifies fixed-success capacities. The inverse-frontier error budget needed for a fixed density is proved separately in Module Q; a fixed-success certificate alone does not identify a critical limiting-risk set.

## Module P. A priori finite refinement for every fixed success

### 1. Necessary changes below one-half success

The all-success local theorem proves `rho >= s`, hence `alpha <= 1/s`.
The old floor `rho >= 1` applies only when `s>1/2` and must not be reused.
The program `code/certified_all_success_capacity.py` uses the correct floor
`s`, and separately binds the unchanged base arithmetic module. Its
independent verifier integrates interval masses directly and reconstructs
the probability table from a different finite expansion.

Module O, equations (C1)–(C4), remain valid when
`beta_R < min(s,1-s)`. The conclusion becomes

\[
 r_-:=\max\{s,(a_m^- -1)/m\}\le\rho\le
 r_+:=(a_m^++1)/m,
 \qquad 1/r_+\le\alpha\le1/r_-.
 \tag{A1}
\]

Likewise Module O's midpoint composition bounds (C6)–(C7) hold whenever the two
shifted success targets lie in `(0,1)`. Their proof transfers every message's
success under total variation and invokes the all-success packing theorem;
it does not presume that centers are distinct.

### 2. Explicit uniform local bounds on an interior composition interval

Take rational `lambda>0`, `0< s<1`, `eta>0`, and put

\[
 \eta_0=\min(\eta,1),\quad s_*=s/2,\quad s^*=(1+s)/2,
 \quad a=\min\{1/4,\eta_0 s_*/16\}.
\]

Discard the composition intervals `[0,a]` and `[1-a,1]` for the lower
integral bound and add `2a/s` for the upper. This is justified by `alpha<=1/s`
and contributes width at most `eta_0/16`.

Choose integer `R0>=1` so the factorial tail bound in Module O, equation (C2), is strictly below
`min(s_*/4,(1-s^*)/4)`. Set

\[
 B=2R_0+3,\quad K=3R_0+7,\qquad
 m_0=3^{-\lceil\lambda\rceil}
       \frac{\min\{1,(\lambda a)^K\}}{K!}>0.
 \tag{A2}
\]

These constants apply uniformly to compositions in `[a,1-a]` and success
targets in `[s_*,s^*]`. To see that every greedy interval has length at most
`B`, starting at `u` try the integer center `ceil(u)+R0+1`. An interval of
length at most `B` then includes every jittered outcome with `|D|<=R0`,
whose mass exceeds `s^*`. A minimizing center `x` must satisfy

\[
 u-R_0-1\le x\le u+B+R_0;
 \tag{A3}
\]

otherwise that interval lies entirely outside its central `|D|<=R0`
event, giving probability below `s_*`. Thus all relevant CDF and quantile
arguments stay inside `[-K,K]`. This argument replaces the median-containment
argument used in the earlier `s>1/2` proof.

For `|k|<=K`, the single Poisson event with no opposite-sign jumps gives
`q_theta(k)>=m0`. Here `exp(-lambda)>=3^(-ceil(lambda))`, and the uniform
coefficient lower bound follows from `theta,1-theta>=a`. Consequently the
inverse CDF has Lipschitz constant `1/m0` on all relevant intervals. The
greedy lift is at most `K0=1/m0` Lipschitz in its starting point and at most
`1/m0` Lipschitz in its success target. One proves these inequalities first
for a sufficiently short increment using a minimizing center and the
positive cell densities, then subdivides increments. Taking the minimum
over centers preserves the resulting bound. Set

\[
 S_m=\sum_{i=0}^{m-1}K_0^i.
\]

### 3. A fully specified terminating choice

Choose integer `m>=ceil(16/(eta0*s_*^2))`. Choose positive rational `d`, a
Poisson cutoff `R`, and a dyadic mesh `h=2^(-b)` so that

\[
 d,\beta_R\le
 \min\left\{\frac{s}{16},\frac{1-s}{16},
       \frac{\eta_0s_*^2m m_0}{256S_m}\right\},
 \qquad
 h\le\frac{\eta_0s_*^2m}{256S_m}.
 \tag{A4}
\]

Partition `[a,1-a]` into equal rational bins of width at most `2d/lambda`.
Their midpoints are interior, and the composition-induced total variation
is at most `d`. Use the certificate at success `s+d` for each lower bound
and `s-d` for each upper bound. Conditional-kernel maps at their targets
`s±d±beta_R` are sandwiched between true maps at `s±d±2beta_R`, all still
inside `[s_*,s^*]` by A4. Rounding and the probability approximation give
at most `(2*beta_R/m0+h)*S_m` positional error at step `m`. The true-map
composition perturbations add at most `(d/m0)*S_m` on each side.

Using the two unit rotation errors, the resulting rotation enclosure has
width at most

\[
 \frac{2+(2d/m_0+4\beta_R/m_0+2h)S_m}{m}
 \le\frac{5\eta_0s_*^2}{32}.
 \tag{A5}
\]

All lower rotation endpoints are at least `s-d>=s_*`, by A1 at the
appropriate shifted target. Taking reciprocals therefore multiplies the
width by at most `1/s_*^2`. The weighted interior integral has width at
most `5eta0/32`. Adding the omitted endpoints gives total width at most
`7eta0/32< eta`.

All choices use rational arithmetic, factorial tail searches and finite
iteration. The dimension depends on `lambda,s,eta`, and never on the
original blocklength `n`. The bound can be very expensive and is not a
complexity claim. The original fixed-success implementation uses full-domain grids.
The accompanying interior-grid adapter implements the construction above,
including its omitted-endpoint bound. Both report their actual rational
interval widths. Neither construction
turns a first-order capacity plateau into the complete attainable critical
risk set.

## Module Q. An input-explicit inverse-frontier certificate budget

### 1. Result and arithmetic model

Let lambda > 0 and c = Q/P be positive rationals in lowest terms. This
module applies when either 0 < c < 1, or c = 1 and lambda > 1. Module E, Theorem G-all, gives

\[
 C_\lambda(s)=\int_0^1\alpha_\theta(s)\,d\theta,
 \qquad \alpha_\theta(s)=1/\rho(T_{\theta,s}),\quad 0< s<1.
\tag{E1}
\]

Its unique root at level c is denoted s_c. The rigid-composition construction in Module K, Lemmas 1–4,
supplies an interior theta_* and a success s_* for which

\[
 T_{\theta_*,s_*}^{\,Q}(x)=x+P\quad\hbox{for every real }x.
\tag{E2}
\]

For c < 1, this includes both integer and noninteger P/Q > 1. For c = 1,
lambda > 1, it is the equal-adjacent-atom translation in that theorem.
The success s_* in (E2) need not equal the global inverse s_c.

**Theorem E.** Given rational lambda,c in this domain and rational eta > 0,
the finite procedure below returns a rational interval of width at most eta
containing s_c. Every success-grid size, composition-grid size, probability
cutoff, iterate count, and rounding precision has a bound fixed from the
inputs before any capacity evaluations. There is no unbounded outer precision
search. Reversing interval endpoints certifies the unique maximal-error
frontier in both original code classes.

The arithmetic model consists of exact integers and rational numbers,
factorials, integer powers, floors, ceilings, and finite loops with the bounds
given below. Large dimensions may be specified by exact power expressions,
such as A*2^E; this is a preassigned integer, not a stopping-time description.
No efficiency or polynomial complexity is asserted. No dimension depends on
the original blocklength n, and no original length-n codebooks are enumerated.

Section 4 supplies an explicit capacity-separation bound.
Sections 5 and 6 use it to prescribe the outer success grid and every
inner certificate dimension before computation.

### 2. Uniform step bounds and a finite-grid rational rotation

Fix a rational success bracket 0 < L < U < 1. Write A = ceil(lambda), and
choose an integer R with

\[
 3^A/2^{R+1}<1-U,\qquad B=2R+3.
\tag{E3}
\]

The total signed-Poisson jump count N has
Pr(N>R) <= 3^A/2^(R+1), uniformly in composition. For a left endpoint x,
the integer center ceil(x)+R+1 collects all outcomes with |D| <= R by
coordinate ceil(x)+2R+2 <= x+B. Therefore, for every interior composition
and every s in [L,U],

\[
 s\le T_{\theta,s}(x)-x\le B,
 \qquad s\le\rho(T_{\theta,s})\le B.
\tag{E4}
\]

The lower bound uses the fact that every jitter density is at most one.
The same fact gives the existing success-order inequality

\[
 T_{\theta,s+t}(x)\ge T_{\theta,s}(x)+t
 \quad(0< s< s+t<1).
\tag{E5}
\]

**Finite-grid lemma.** For any strictly increasing degree-one lift T and
integer N >= 1, define a map only on the lattice (1/N)Z by

\[
 F(j/N)=\frac1N\left\lceil N T(j/N)\right\rceil.
\tag{E6}
\]

It is nondecreasing, commutes with integer translation, and maps this lattice
to itself. Modulo one, every orbit eventually enters a cycle with at most N
states. If the cycle has length q and integer winding p, its rotation is p/q
with reduced denominator at most N. All starting lattice states have that
same rotation: for x <= y <= x+1, monotonicity gives
F^m(x) <= F^m(y) <= F^m(x)+1 for every m.

If two nondecreasing degree-one real lifts f,g satisfy
f(x) <= F(x) <= g(x) on the lattice, induction along F's lattice orbit gives
f^m(x) <= F^m(x) <= g^m(x). Hence rho(f) <= p/q <= rho(g).
In particular, if 1/N <= e, applying (E5) on the lattice gives

\[
 \rho(T_{\theta,s})\le p/q\le\rho(T_{\theta,s+e}).
\tag{E7}
\]

This is a rational rotation of a deliberately rounded auxiliary map. It
does not assume that an optimal local code or the true greedy map has a
bounded period. No continuity of a step-function extension of F is needed.

### 3. A global small drop controls every local drop

Take u,v in [L,U] with v-u >= h > 0. Put

\[
 e=h/8,\qquad w=\min\{1,e/\lambda\},\qquad
 D=C_\lambda(u)-C_\lambda(v),\qquad N=\lceil1/e\rceil.
\tag{E8}
\]

The marked-Poisson coupling gives TV(q_theta,q_phi) <= lambda|theta-phi|.
Therefore, whenever |theta-phi| <= w,

\[
 \alpha_\phi(u)\ge\alpha_\theta(u+e),\qquad
 \alpha_\phi(v)\le\alpha_\theta(v-e).
\tag{E9}
\]

The intersection of [theta-w,theta+w] with [0,1] has length at least w,
even for a composition arbitrarily close to an endpoint. Integrating the
nonnegative outer difference gives, for every interior theta,

\[
 0\le\alpha_\theta(u+e)-\alpha_\theta(v-e)\le D/w.
\tag{E10}
\]

Thus, using the upper rotation bound B,

\[
 0\le\rho_\theta(v-e)-\rho_\theta(u+e)\le B^2D/w.
\tag{E11}
\]

No composition endpoint is discarded and no lower bound on theta_* is needed.

Let s=(u+v)/2. Both s and s+e lie in [u+e,v-e], since v-u >= 8e.
Lemma (E7) supplies a rational r_theta=p/q in that rotation interval, with
q <= N. Also 0< r_theta<=B, so its reduced positive numerator satisfies
p<=BN. Distinct rationals with denominator at most N are separated by at
least 1/N^2.

If B^2D/w < 1/(2N^2), each such interval contains at most one rational
with denominator at most N. The existing interior composition continuity of
the true rotation numbers then makes r_theta locally constant: at a given
composition, every other rational in the finite set
{p/q: 1<=q<=N, 1<=p<=BN} has a positive distance from that short interval;
nearby intervals cannot acquire another candidate. Existence (E7) holds at
every nearby composition, so the candidate remains the same. Connectedness
of (0,1) therefore gives one common rational r for every composition.

It follows by integration that

\[
 C_\lambda(u+e)\ge 1/r\ge C_\lambda(v-e).
\tag{E12}
\]

### 4. Explicit inverse separation

Suppose additionally C_lambda(u) >= c >= C_lambda(v), with c=Q/P reduced.
Define the positive rational

\[
 \Delta(\lambda,c,h;B)=
 \min\left\{
 \frac{w}{2B^2N^2},\quad
 \frac1{2PBN},\quad
 \frac{we}{B^2Q}
 \right\},
 \qquad e=h/8, w=\min(1,e/\lambda), N=\lceil1/e\rceil.
\tag{E13}
\]

**Inverse-separation lemma.** Under these conditions,

\[
 C_\lambda(u)-C_\lambda(v)\ge\Delta(\lambda,c,h;B).
\tag{E14}
\]

**Proof.** Suppose instead D < Delta. The first term in (E13), by Section 3,
gives a common r=p/q with q<=N and p<=BN. By (E12), both c and 1/r belong
to [C_lambda(v),C_lambda(u)], so |c-1/r|<=D. If they differ, exact rational
arithmetic gives

\[
 |c-1/r|=\left|\frac QP-\frac qp\right|
 =\frac{|Qp-Pq|}{Pp}\ge\frac1{PBN}>D,
\tag{E15}
\]

a contradiction. Thus r=P/Q=1/c. Notice that the numerator p, rather than
the denominator q, is the relevant bound in (E15).

Use the rigid composition (E2). Monotonicity and (E5) imply, for t>0,

\[
 T_{\theta_*,s_*+t}^{\,Q}(x)\ge x+P+t,
 \qquad T_{\theta_*,s_*-t}^{\,Q}(x)\le x+P-t,
\tag{E16}
\]

whenever the targets lie in (0,1). Indeed induction preserves order through
Q-1 steps and the final step supplies at least the extra t. Iterating the
uniform Q-step displacement bounds gives

\[
 \rho_{\theta_*}(s_*+t)\ge r+t/Q,
 \qquad \rho_{\theta_*}(s_*-t)\le r-t/Q.
\tag{E17}
\]

At theta_*, the common rational r belongs to
[rho(u+e),rho(v-e)]. The strict comparisons in (E17) force
s_* in [u+e,v-e]. Applying (E17) to the two ends yields

\[
 \rho_{\theta_*}(v-e)-\rho_{\theta_*}(u+e)
 \ge\frac{v-u-2e}{Q}\ge\frac{6e}{Q}.
\tag{E18}
\]

But (E11) and the last term of (E13) make the same difference less than e/Q.
This contradiction proves (E14). The sixfold slack leaves all buffer
inequalities strict. No quantitative location of theta_* or s_* was used. ∎

### 5. A fully specified inverse algorithm

Here are rational brackets, restated from the earlier envelope procedure
with direct integer choices. Let A=ceil(lambda), R_b=2A+2, d_b=2R_b+1,
k_b=ceil(2c*d_b), and

\[
 L=1/(2k_b).
\tag{E19}
\]

Spacing centers by d_b and sharing each disjoint noise window among k_b
labels proves C_lambda(L)>=k_b/d_b>=2c. The window probability exceeds 3/4
because 3^A/2^(R_b+1)<1/4. Repetitions are permitted in the original model.

Set h_c=c/8, D_c=ceil(4/c), J_c=D_c+1, and

\[
 d_c=3^{-A}\frac{\min\{1,(\lambda h_c)^{J_c}\}}{J_c!},
 \qquad U=1-d_c/4.
\tag{E20}
\]

Since c<=1, these are the earlier global upper-bracket constants. The
two-message bound on interior compositions and the omitted endpoint bound
give C_lambda(U)< c/2; Module S, Section 4, writes out all intermediate inequalities. Thus L< s_c< U.

Write ell(x)=max{0,ceil(log_2(x))}; it is evaluated exactly by comparing the
numerator and denominator of a rational with integer powers of two. Choose

\[
 R=2A+\ell\bigl(4/(1-U)\bigr),\qquad B=2R+3.
\tag{E21}
\]

This satisfies (E3). Let eta_0=min(eta,1/4). If U-L<=eta_0, return [L,U].
Otherwise put

\[
 J=\left\lceil\frac{4(U-L)}{\eta_0}\right\rceil,\qquad
 h=(U-L)/J,\qquad s_i=L+ih\quad(0\le i\le J),
\tag{E22}
\]

and compute Delta from (E13). Prescribe

\[
 \gamma=\min\{\Delta,c/4\},\qquad \kappa=\gamma/4.
\tag{E23}
\]

Perform one finite batch of the existing exact CapacityInterval procedure
at the grid points, each at width at most kappa. The analytical strict signs
at L,U may be reused in place of evaluations there. Return any grid pair
u< v with v-u<=eta_0 whose lower capacity bound at u is strictly above c
and upper capacity bound at v is strictly below c.

**Why this one batch succeeds.** Choose an index i with
s_i<=s_c< s_(i+1), treating an exact grid equality by either adjacent interval.
Set u=s_max(0,i-1), v=s_min(J,i+2). Their distance is at most 3h< eta_0.
Unless u=L, the distance s_c-u is at least h, so (E14) applied to [u,s_c]
gives C_lambda(u)-c>=Delta. If u=L, its analytical margin is at least c.
Similarly, unless v=U, (E14) applied to [s_c,v] gives
c-C_lambda(v)>=Delta; at U the margin exceeds c/2. All selected margins
are therefore at least gamma. Capacity intervals of width kappa=gamma/4
certify both strict signs. The returned interval contains s_c by
monotonicity, and its reversed endpoints certify the optimal error.

If one retains the old dyadic outer stages instead, a pre-run bound on the
required stage is ell(4/gamma), since 2^(-j)<=gamma/4 suffices. This is an
explicit expression in the inputs; it does not search for an unknown
positive comparison margin.

### 6. Explicit common budgets for every capacity evaluation

Here the auxiliary bracket endpoints are written with an underline and overline; they are unrelated to the rigid success s_* in (E2).

For completeness, the old fixed-success refinement bounds can be made
uniform over the entire grid without constructing an enormous power as a
decimal string. Use the kappa,L,U fixed above, and define

\[
 a=\kappa L/32,\quad \underline{s}=L/2,\quad \overline{s}=(1+U)/2,
 \quad R_0=2A+\ell\bigl(32/\min(L,1-U)\bigr),\quad K=3R_0+7,
\]
\[
 m_0=3^{-A}\frac{\min\{1,(\lambda a)^K\}}{K!},\quad
 l=\max\{1,\ell(1/m_0)\},\quad
 m=\left\lceil\frac{64}{\kappa L^2}\right\rceil,
\tag{E24}
\]

and

\[
 E=\max\left\{
 \ell(16/L),\ \ell(16/(1-U)),\
 l(m+1)+\ell\bigl(1024/(\kappa L^2)\bigr)
 \right\}.
\tag{E25}
\]

Take success shift d=2^(-E), dyadic rounding mesh 2^(-E), and

\[
 J_\theta=A2^E,\qquad
 H=E+\lceil4\lambda^2\rceil+1,\qquad R_{\rm prob}=2H-1.
\tag{E26}
\]

Use J_theta equal composition bins on [a,1-a]. Their midpoint TV error is
at most lambda/(2J_theta)<=d. The conditional-Poisson probability table has
support [-R_prob,R_prob]. Its factorial tail satisfies

\[
 \beta_{R_{\rm prob}}
 \le\frac{\lambda^{2H}}{(2H)!}
 \le\left(\frac{\lambda^2}{H}\right)^H
 \le4^{-H}\le2^{-E},
\tag{E27}
\]

because the last H factors of (2H)! are at least H and H>=4lambda^2.
The probability table is the exact rational finite conditional law already
used in the original certificates; no floating exponential is required.

The lower atom bound m_0 and step window K are the uniform bounds proved in
Module P, now on [a,1-a] and \([\underline{s},\overline{s}]\).
The choice of R_0 has more than the required tail slack. Since
K_0=1/m_0<=2^l,

\[
 S_m=\sum_{j=0}^{m-1}K_0^j\le m2^{lm}.
\tag{E28}
\]

Consequently (E25) gives precisely the sufficient inequalities

\[
 d,\beta_{R_{\rm prob}}\le
 \min\left\{L/16,(1-U)/16,
 \frac{\kappa \underline{s}^2m m_0}{256S_m}\right\},
 \qquad 2^{-E}\le\frac{\kappa \underline{s}^2m}{256S_m}.
\tag{E29}
\]

The original finite-iterate error proof now applies to every s_i. Reciprocals
use the uniform rotation floor \(\underline{s}\). The interior integral enclosure width
is at most 5kappa/32, and the omitted endpoint contribution is at most
2a/L=kappa/16. Thus the total width is at most 7kappa/32< kappa.

These are preassigned finite local dimensions. For example, a conditional
probability table uses at most (R_prob+1)(R_prob+2)/2 nonnegative terms.
There are at most J+1 success targets, two local target certificates per
composition bin, and m iterates per local bound. Each finite-support step
needs only centers whose support intersects its bounded interval; a crude
bound is 2R_prob+(2R_0+3)+6 centers. Exact interval integration and the
existing finite certificate verifier check the endpoint inequalities.
The sizes can be impractical. Their finiteness and approximation errors
are nevertheless explicit before running any search.

### 7. Density one and the relevant error region

The new procedure directly covers c=1, lambda>1, because (E2) is then an
exact one-step translation. At c=1, lambda=1, the previous density-one
theorem gives success e^(-1). At c=1, 0< lambda<1, the two sharp success
envelopes are e^(-lambda)/(2-lambda) and e^(-lambda), with the already
proved two-point critical set and original message thresholds. Rational
Taylor bounds for exp(lambda), reciprocal interval arithmetic, and the
positive rational denominator 2-lambda give direct input-explicit
certificates there. These unit-density branches do not need the inverse
algorithm or an equality oracle.

For maximal error below one half, no c>1 is omitted. With a fixed private
decoder, each message's encoder can be derandomized independently without
lowering its success. Two labels using the same input weight have identical
output laws and their successes sum to at most one. Hence minimum success
strictly greater than 1/2 forces distinct input weights and M<=n+1, in both
original D and P. Any c>1 sequence eventually has maximal success at most
1/2. This exclusion does not apply to average error: sacrificed labels are
allowed there, and its all-density frontier and certificates are given in Module A.

### 8. Dependencies and limits of the claim

The proof uses the established actual-model global capacity theorem,
interior composition continuity, success monotonicity and coupling bounds,
the existing finite fixed-success certificate verifier, and the separate
rigid-composition theorem. Its new contribution is the bounded-denominator
rounding argument and explicit inverse separation (E13), removing the
unknown outer margin from the earlier rational envelope procedure.

The existence of theta_* is used analytically, not supplied by an unbounded
root search. No bound on its location is needed because the one-sided
composition neighborhood always has length at least w and (E2) supplies
the quantitative Q-step comparison directly. The proof does not assume
s_*=s_c. The integer grid denominator N bounds only an auxiliary rounded
map, not an exact optimal local period.

The companion parameter generator records exact rational outer constants
and exact integer exponents for the preassigned inner budgets. A parameter
record is not itself an executed full frontier certificate. Independently
checking this theorem and separately running a returned finite witness are
different tasks; neither is represented as a completed formal proof here.

## Module R. Input-explicit integer critical scalar certificates

### 1. Inputs and a priori truncation

Let \(k\ge2\) be an integer, \(0<\lambda\le1/2\) rational, and \(\eta>0\) rational. This module encloses the explicit scalar formulas

\[
p/k,\qquad A_k=p\frac{a(a+b)}{(k+1)a+(k-1)b},\qquad p/k-A_k,
\]

where \(p=e^{-\lambda}\), \(a=I_0(\lambda)\), and \(b=I_1(\lambda)\). The complete original-channel interpretation has the stricter intensity range in the integer phase theorem. Arithmetic uses exact integers and rational numbers.

Before evaluating any probability, choose the least integer \(N\ge0\) satisfying

\[
64\,2^{-N}\le\min(\eta,1).
\tag{IC1}
\]

This is an explicit dyadic bound and gives \(N\ge6\). Set \(x=\lambda^2/4\le1/16\). Sum the first \(N+1\) terms of

\[
e^\lambda=\sum_{j\ge0}\lambda^j/j!,\qquad
a=\sum_{j\ge0}x^j/(j!)^2,\qquad
b=\frac\lambda2\sum_{j\ge0}x^j/[j!(j+1)!].
\]

Bound each tail by its first omitted term divided, respectively, by

\[
1-\frac\lambda{N+2},\qquad
1-\frac{x}{(N+2)^2},\qquad
1-\frac{x}{(N+2)(N+3)}.
\tag{IC2}
\]

Successive positive terms have decreasing ratios, so these are valid geometric upper bounds for the complete tails. Invert the exponential interval to enclose \(p\). The three resulting rational intervals \([p_-,p_+]\), \([a_-,a_+]\), and \([b_-,b_+]\) have width at most \(\varepsilon=2^{-N}\). For example the exponential tail is at most \((4/3)2^{-(N+1)}<\varepsilon\); inversion does not enlarge its width because the partial sum is at least one. The Bessel tails are even smaller under \(x\le1/16\). The same geometric bounds give

\[
0< p_-\le p_+\le1,\quad 1\le a_-\le a_+<2,\quad 0< b_-\le b_+<2.
\]

### 2. Propagation of interval error

Put \(D_\pm=(k+1)a_\pm+(k-1)b_\pm\). An enclosing interval for \(A_k\) is

\[
\left[\frac{p_-a_-(a_-+b_-)}{D_+},\quad
\frac{p_+a_+(a_++b_+)}{D_-}\right].
\tag{IC3}
\]

The numerator interval has width at most \(16\varepsilon\): changing \(p\), \(a\), and \(b\) contributes at most \(8\varepsilon\), \(6\varepsilon\), and \(2\varepsilon\), respectively. Its upper endpoint is at most 8. Also \(D_-\ge k+1\) and \(D_+-D_-\le2k\varepsilon\). Thus the width in (IC3) is at most

\[
\frac{16\varepsilon}{k+1}+\frac{16k\varepsilon}{(k+1)^2}
\le16\varepsilon.
\tag{IC4}
\]

The interval for \(p/k\) has width at most \(\varepsilon\), and subtracting the interval (IC3) gives a gap interval of width at most \(17\varepsilon\le\eta\). Every claimed scalar error follows by reversing the success interval endpoints. The number of terms, all interval operations, and all probability errors are fixed from \((k,\lambda,\eta)\), with no dependence on an original blocklength and no unbounded outer-stage search.

The stronger phase condition \(e^{-\lambda}>(k+1)/(k+2)\) can be certified when the lower endpoint \(p_-\) exceeds that rational threshold. If an otherwise valid low-noise input is too close to the threshold for this initial enclosure, the formula enclosures remain valid; deciding applicability to the complete phase theorem may require a separate stricter rational margin. The theorem itself assumes that strict condition and is not inferred from a floating comparison.

### 3. Executable witnesses

The accompanying `integer_critical_threshold_certificate.py` implements (IC1)–(IC3) and records all partial sums and rational tail bounds. Four saved runs at tolerance \(10^{-10}\) certify the complete-theorem condition and a positive gap for \((k,\lambda)=(2,1/10),(3,1/10),(4,1/20),(5,1/25)\). The mathematical argument above proves the error budget for every allowed input, rather than extrapolating these four computations.

## Module S. Finite attaining constructions and exact boundary substitutions

### 1. Attaining the integer thresholds

Fix an integer \(k\ge2\), blocklength \(n\ge2\), and crossover \(0<\delta<1/2\). Put \(p_n=(1-\delta)^n\). For every input weight \(w\), the count law satisfies \(K_w(w)\ge p_n\), since no bit flip is one event contributing to this diagonal entry.

For class \(P\), use \(k\) labels at each of the \(n+1\) weights, with a fixed deterministic word at that weight for each label. On output count \(w\), choose uniformly among the \(k\) labels at weight \(w\), using only the decoder's private randomness. Every label succeeds with probability \(K_w(w)/k\ge p_n/k\). This supplies \(k(n+1)\) labels.

For class \(D\), use one label at weight zero, one at weight \(n\), and \(k\) labels at each of weights \(1,\ldots,n-1\). At an interior output weight \(w\), partition the \(\binom nw\) full output words into \(k\) sets whose sizes differ by at most one, and assign these sets to the \(k\) labels at weight \(w\). Conditional on its count, the full permuted word is uniform, independently of the message. Each interior label therefore has success at least

\[
K_w(w)\frac{\lfloor\binom nw/k\rfloor}{\binom nw}
\ge K_w(w)\left(\frac1k-\frac1{\binom nw}\right)
\ge \frac{p_n}{k}-\frac1n.
\tag{FC1}
\]

Here \(\binom nw\ge n\) for \(1\le w\le n-1\), and \(K_w(w)\le1\). Decode the unique all-zero and all-one output words to their respective endpoint labels. Each endpoint label has success at least \(p_n\). The construction supplies \(k(n-1)+2\) labels. Along every \(n\delta_n\to\lambda\), it eventually attains every fixed success \(s< e^{-\lambda}/k\).

Deleting labels from either construction does not reduce the success of the retained labels: keep their encoding and reassign the deleted labels' decoding outcomes arbitrarily to retained labels. Thus these are lower bounds at every smaller message count as well. No equal-count deterministic decoder is substituted for full-output class \(D\); the partition within a type is essential.

### 2. The endpoint restriction in the deterministic converse

Suppose a deterministic code has two labels at input weight zero. Its unique all-zero output word can be decoded to at most one of them. The other label has success at most \(1-p_n\), since the no-flip event already produces that word with probability \(p_n\). The same argument applies to two labels at input weight \(n\). Therefore, whenever every success is strictly greater than \(1-p_n\), each endpoint input weight supports at most one label.

In the integer phase theorem, \(s>A_k>1-e^{-\lambda}\). Hence eventually \(s>1-p_n\), exactly the strict inequality needed above. Removing the at most two endpoint labels leaves at least \(M-2\) labels at interior weights. For an interior weight, each endpoint output has probability at most \(\delta\). Discarding both endpoint outputs reduces that label's success by at most \(2\delta\). This supplies the restricted positive TP2 subprobability experiment used in Module N without changing its stated integer count or normalizing its rows.

Together with Module N's finite barrier converse, Section 1 proves both equalities in (M4), including the exact constant terms.

### 3. Why one added symbol is insufficient when \(k\ge3\)

Fix \(k\ge2\), \(0<\lambda<\log((k+2)/(k+1))\), an allowed noise sequence \(n\delta_n\to\lambda\), and messages \(M_n=k(n+1)\). Compare lengths \(N=n+j\) for fixed \(j\in\{0,1,2\}\), retaining the same crossover \(\delta_n\). Then \(N\delta_n\to\lambda\) and \(M_n/N\to k\), so Module N applies to each length sequence separately.

The deterministic branch threshold at length \(N\) is \(k(N-1)+2\). Subtracting it from \(M_n\) gives

\[
M_n-[k(N-1)+2]=k(2-j)-2.
\tag{FC2}
\]

For \(j=0\) this is positive for every \(k\ge2\). For \(j=1\) it is positive exactly when \(k\ge3\), and it is zero when \(k=2\). For \(j=2\) it is \(-2\). Thus, for \(k\ge3\), the optimal deterministic successes at lengths \(n\) and \(n+1\) both tend to \(A_k\), while at length \(n+2\) they tend to \(e^{-\lambda}/k\). The private optimum at the original length \(n\) also tends to \(e^{-\lambda}/k\), because \(M_n=k(n+1)\) is exactly its threshold.

The strict positive gap therefore prevents any one-symbol deterministic repair from preserving asymptotic success in these examples, regardless of the proposed construction. Module J's uniform two-symbol construction attains the upper limit, establishing sufficiency and necessity. For \(k=2\), the \(j=1\) equality selects the upper branch and one symbol suffices. The same conclusions hold with the canonical crossover for each length, since each of the finitely shifted triangular arrays has the same limiting intensity; Module J also provides a direct quantitative noise-transfer bound.

### 4. The explicit upper success bracket

Here is the full argument for Module Q's equation (E20). Its domain has \(0< c\le1\). Set \(A=\lceil\lambda\rceil\), \(h_c=c/8\), \(D_c=\lceil4/c\rceil\), \(J_c=D_c+1\), and

\[
d_c=3^{-A}\frac{\min\{1,(\lambda h_c)^{J_c}\}}{J_c!},\qquad
U=1-d_c/4.
\tag{FC3}
\]

For every \(\theta\in[h_c,1-h_c]\), the event of exactly \(J_c\) favorable jumps and no opposite jumps gives

\[
q_{\lambda,\theta}(\pm J_c)\ge d_c.
\tag{FC4}
\]

Every consecutive window of at most \(D_c\) integer cells misses at least one of the two atoms in (FC4), so its mass is at most \(1-d_c\). For two integer translates at gap \(g\le D_c\), log-concavity makes their likelihood ratio monotone. The difference of their two probability rows has one sign change; summing its positive part telescopes to the largest \(g\)-cell window mass. Their total variation is therefore at most \(1-d_c\).

Even with other labels present, the sum of these two labels' successes is at most \(1+\operatorname{TV}\le2-d_c\): combine all other decisions into one of the two labels to obtain a two-hypothesis rule, and use its optimal Bayes bound. Thus they cannot both have success \(U=1-d_c/4>1-d_c/2\). Repeats are excluded as \(U>1/2\). All successive centers in a successful local code are separated by more than \(D_c\), yielding

\[
\alpha_{\lambda,\theta}(U)\le\frac1{D_c+1}
\quad\text{for }\theta\in[h_c,1-h_c].
\tag{FC5}
\]

On the omitted two composition intervals, success above one half gives the general bound \(\alpha\le1\). Integrating gives

\[
C_\lambda(U)
\le 2h_c+\frac1{D_c+1}
<\frac c4+\frac c4=\frac c2.
\tag{FC6}
\]

This proves the strict upper bracket with its declared rational constants and supplies the intermediate inequalities needed by the inverse algorithm.

## Supplementary references and reproducibility

The main literature comparison appears in Section 3. The following references concern classical tools whose relevant special cases are proved in the modules.

1. E. M. J. Bertin, *Some results on unimodal distribution functions*, Proceedings of the Seventh Conference on Probability Theory (1985), pp. 51–56. Concentration functions and their discrete interpolation. [Original publisher preview](https://api.pageplace.de/preview/DT0400.9783112314036_A39774853/preview-9783112314036_A39774853.pdf). The distinct 1984 Bertin–Theodorescu article is not used as an inspected full-text source.
2. Stephen Boyd and Lieven Vandenberghe, *Convex Optimization*, Cambridge University Press (2004), perspective concavity and Lagrange duality. [Author text](https://web.stanford.edu/~boyd/cvxbook/bv_cvxbook.pdf).
3. Árpád Baricz, *Turán type inequalities for modified Bessel functions*, Bulletin of the Australian Mathematical Society 82 (2010), 254–264, Theorem 2.1. [DOI](https://doi.org/10.1017/S000497271000002X).
4. NIST Digital Library of Mathematical Functions, modified-Bessel power series, [equation 10.25.2](https://dlmf.nist.gov/10.25.E2). The Catalan coefficient identities and quantitative inequalities required in Modules G and M are proved there directly.
5. B. Dulek, C. Ozturk and S. Gezici, *Optimal Decision Rules for Simple Hypothesis Testing under General Criterion Involving Error Probabilities* (2020). [Primary author manuscript](https://www.ee.bilkent.edu.tr/~gezici/papers/2020_SPL1.pdf), §§I–II. Weighted randomized testing is a classical input; the ordered complete-class proof used here is included.
6. J. Stark, U. Feudel, P. Glendinning and A. Pikovsky, *Rotation numbers for quasi-periodically forced monotone circle maps* (2002), §1.1. [Primary author manuscript](https://eprints.maths.manchester.ac.uk/257/1/rotnosub.pdf). Only the unforced monotone-lift translation-number bound is used.
7. John Milnor, *Degree One Circle Maps*, §14. [Author lecture notes](https://www.math.stonybrook.edu/~jack/DYNOTES/dn14.pdf).
8. E. Haim, Y. Kochman and U. Erez, *The importance of tie-breaking in finite-blocklength bounds*, IEEE International Symposium on Information Theory (2013). [DOI](https://doi.org/10.1109/ISIT.2013.6620522). Deterministic fair tie-breaking for additive linear-code ensembles is relevant prior derandomization work; it does not state the critical permutation-channel thresholds proved here.

The accompanying exact checks use integer and rational arithmetic. For the symmetric-map family, one implementation checks 120 parameter cases, 20,400 algebraic identities and inequalities, and 43,956 independently evaluated interval masses. For the general two-piece family, 80 cases include 58,263 interval-mass comparisons from an exact infinite-kernel CDF and 2,368 finite-order identities. Independent diagnostic implementations check additional finite cases. These finite checks support the stated algebra; the proofs of the infinite parameter families are the written arguments in Modules K and L.

The original finite BSC greedy replay includes three instances with success below the elementary multiplicity bound: \((k,n,\delta,s)\) equal to \((2,40,1/400,8/25)\), \((3,60,1/600,6/25)\), and \((4,80,1/1600,39/200)\). Their private capacities are respectively 82, 183 and 324, and their deterministic capacities 80, 179 and 318. Each result uses the original finite count law and an exact greedy stopping witness. A finite example does not substitute for the eventual theorem over arbitrary arrays.

No numerical search is used to assert global novelty, and no floating approximation is promoted to an exact certificate. The proofs establish mathematical statements; an external journal decision and machine-checked full formalization are separate forms of verification.
