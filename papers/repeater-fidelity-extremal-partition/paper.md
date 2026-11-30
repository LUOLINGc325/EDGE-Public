# Calibration, observation and control resources for qubit repeater chains

Exact correlation hierarchies, local statistical frontiers and sharp primitive budgets

# Abstract

We study the guaranteed fidelity and entanglement of ideal, outcome-averaged qubit repeater chains when calibration, observation and control resources are restricted. The independent-input extremal and randomized-subset results are retained with their complete proofs. For correlated preparations, we solve the controlled Bell-return problem at every calibration order in the domain of total homogeneous error at most one. The exact finite-chain values form an odd/even hierarchy; a feasible heterogeneous extension proves that this hierarchy persists for arbitrary sparse error profiles. Three-link calibration gives a nonvanishing entanglement margin where pairwise data do not. We then determine the full-class sample complexity of estimating the twirled output from at most $b$ accessed link pairs per preparation. Under a hard error-count bound $d$, the ideal risk scales as $\min\{1,\binom nd/[M\binom bd]\}$; in a separately specified noisy binary-readout experiment it scales as $\min\{1,[n(1+n\nu)/b]^d/M\}$. A factorial-moment envelope removes the hard cutoff, includes independent rare errors, and gives a matched leading accuracy exponent in a stated joint regime. Finally, for independent links we prove a sharp approximation law uniform over every chain length and heterogeneous fidelity list: the worst ideal full-twirl benchmark deficit with $k$ expected twirls is $(1/(9e^2)+o(1))/k$. A complete budget/noise scaling frontier and a sharp square-root primitive-noise floor have matching lower bounds against arbitrary randomized subset policies. These are distinct, explicitly declared source and observation models. Standard moment constructions and population-recovery methods are attributed; no claim concerns unrestricted LOCC, throughput or secret-key capacity.

# Introduction and model map

High local fidelity, knowledge of low-order correlations, the ability to access a limited number of pairs, and a budget of physical control operations describe different resources. A guarantee that uses one does not automatically remain valid when it is replaced by another. We keep the target Bell state fixed at $\Phi^+$, use ideal Bell measurements with corrected Pauli feedforward, and average every measurement outcome. No outcome is discarded. An ideal full bilateral twirl preserves the target fidelity and makes the other three Bell probabilities equal. A counted twirl is this complete channel on one link, not one elementary gate or one unit of laboratory time.

| Parts | Source assumptions | Additional resource or question |
|---|---|---|
| A--C | Independent two-qubit input links; known fidelities in $[1/2,1]$ | Exact extremal values, finite subset-control games and precision-sensitive exact complexity |
| D--E | Arbitrary correlations; specified exact subset or aggregate calibration moments | Robust guarantee under jointly randomized local bilateral Clifford controls |
| F | Independent preparations of one unknown correlated source; hard count bound or explicit factorial-moment envelope | At most $b$ distinct pairs accessed per preparation; ideal quantum access or a separate terminal noisy-readout experiment |
| G | Independent input links; arbitrary heterogeneous fidelity lists | Approximation to ideal full twirling using an expected primitive count and specified post-twirl depolarization |

## Main new conclusions and their limits

For the calibrated source game, put $t=-1/3$, and let $K$ be the number of failed target-Bell tests. Full independent twirling makes the output fidelity $(1+3\mathbb E t^K)/4$. Part E evaluates the exact extremum from every prescribed order $r$ when $np\le1$. For $p=c/n$, its limit is the Taylor polynomial of $e^{-4c/3}$ through the largest odd degree at most $r$. The corresponding entanglement thresholds begin at $c_1=c_2=1/2$ and $c_3=c_4=3/4$, and approach $(3/4)\log3$ factorially. At $p=2/(3n)$, three-link calibration guarantees a limiting negativity of $61/1458$, whereas the pairwise-compatible invariant adversary in Part D has fidelity tending to $1/3$. The same limiting hierarchy holds for heterogeneous profiles with maximum error tending to zero and total error tending to $c\lt 1$.

Part F explains the observation cost in two additional source classes. For fixed $d\ge2$, sources with $K\le d$ admit matching ideal upper and lower risk bounds with amplification $\binom nd/\binom bd$. The lower bound permits arbitrary quantum operations and memory on the pairs actually accessed, with classical choice of addresses. Fewer than $d$ accessible pairs can be exactly uninformative even for opposite, fixed-margin entanglement conclusions and identical full lower-order marginals. The noisy theorem concerns a fixed terminal binary channel; it does not constrain a different POVM that bypasses that channel. On the separate envelope $\mathbb E(K)_j\le1$, which includes independent sources of total mean at most one, the leading number of preparations obeys


$$
\log M_*(\varepsilon)=(1+o(1))\frac{\log(1/\varepsilon)}{\log\log(1/\varepsilon)}\log\mathcal A,
$$


under the access and high-amplification assumptions stated in Corollary F6. This does not identify the sample complexity of the unrestricted calibration class of Part E.

Part G returns to independent links and takes a supremum over every chain length and fidelity list. It proves a sharp $1/k$ ideal approximation loss with an explicit one-pass heterogeneous randomized selector. For an ideal benchmark with a fixed positive entanglement margin, the required expected count depends on the requested error and the margin, rather than on the chain length. The joint limit for primitive log-noise $\nu$ with $\nu k^2\to\zeta$ is explicit. Even unlimited expected control cannot beat the worst-case loss $\sqrt\nu/(2\sqrt3e)+o(\sqrt\nu)$, witnessed by chains whose ideal benchmark tends to $(1+3/e)/4>1/2$. The count is an expectation; the sharp constants are not asserted for a hard cap. Approximation to the full-twirl benchmark is also distinct from a constant improvement over passive operation: that improvement vanishes on every independent sparse profile of bounded total error and vanishing largest error.

## Retained results and relation to earlier work

Parts A--D retain the complete earlier mathematical arguments. The Bell-diagonal physical reduction and attainable upper fidelity come from Davies, Avis and Wehner [1]; finite-group Fourier composition is background [2]. Part A derives the sharp three-partition minimum and its consequences. Part B gives the exact homogeneous randomized-cardinality game and its expected-budget envelope. The same-budget advantage and the earlier linear count saving live in a shrinking output-margin window. Part C proves exact fixed-threshold NP-completeness with potentially exponentially small gaps; its approximation scheme and all qualifications remain. Part D uses the attributed pairwise-independent law of Ramachandra and Natarajan [8]; the law itself is not new.

For Part E, the higher-order endpoint laws are attributed to Berend, Ernst, Kontorovich and Kumar [BEKK26]. Móri's Bonferroni generating-function comparison [Mori96] is stated on the nonnegative interval; the negative-character certificate is proved here, without asserting universal historical priority. Part F uses established finite-difference, thinning, polynomial-estimation and testing methods [PSW17, DOS20, PW26]. Population recovery already has a quantum Pauli-error application [FO21], and a fixed-precision order-$1/n$ SPAM crossover is already present in [OS26]. The increment is the explicit rate for the declared finite-population access experiment, its operational lower witnesses and the moment-envelope accuracy law, rather than a new general minimax method. Global-access certification results [Wang25, Du26] use different access resources. Their positive results are not contradicted. The limitations of replacing complete network errors by simplified noise models are also already studied [Freund26].

This is a mathematical research manuscript without external peer review or completed Lean verification. The accompanying finite checks test identities, examples, boundaries and implementations; they do not prove universally quantified statements. Literature comparisons state the actual access scope, and no global priority certificate is asserted.

# Part A. Independent-link extremal fidelity and established baseline

## A.1. Problem and attribution

Let $n\geq 1$ and let $f_i\in[1/2,1]$ be the fidelity of the $i$th link to a fixed, consistently labelled Bell state $\Phi_0$. We fix the convention $\Phi_0=|\Phi^+\rangle\langle\Phi^+|$, where $|\Phi^+\rangle=(|00\rangle+|11\rangle)/\sqrt2$; a different target Bell state is first brought to this convention by a fixed local basis change. What is the smallest possible fidelity after ideal non-postselected entanglement swapping, when only the $f_i$ are known?

Davies, Avis and Wehner [1, Theorem 1] prove that the output Bell diagonal is unchanged by independently Bell-twirling the input links. Their Lemma 4 and Corollary 4 give the lower bound $\prod_i f_i$ and the attainable upper bound


$$
U(f)=\frac{1+\prod_i(2f_i-1)}2.
$$


Following their equation (33), they leave the tight lower bound for more than two links for future investigation. We work in the nonnegative Fourier regime $f_i\geq1/2$. The physical twirling reduction is an existing result, not a new claim of this study. Finite Abelian convolution and its Fourier transform are also established tools [2, Appendix C].

## A.2. Exact algebraic model

Write $G=\mathbb F_2^2$, with identity $0$ and nonzero labels $a,b,c=a+b$. A Bell-diagonal link is represented by a probability distribution $p_i:G\to[0,1]$, with $p_i(0)=f_i$. Bell labels add under the corrected swap, so


$$
q(g)=(p_1*\cdots*p_n)(g),\qquad F=q(0).
$$


This classical formula is exact for the Bell diagonal of arbitrary independent two-qubit inputs by [1]. Conversely, every such distribution is realized by a density matrix $\sum_gp_i(g)\Phi_g$. Thus optimizing this model does not merely produce a relaxation of the fidelity problem.

Put $x_i=2f_i-1$. For an assignment $\alpha:\{1,\ldots,n\}\to\{a,b,c\}$, define


$$
A=\prod_{\alpha(i)=a}x_i,\quad B=\prod_{\alpha(i)=b}x_i,\quad C=\prod_{\alpha(i)=c}x_i,
$$


with empty products equal to one. Define


$$
Q_\alpha(x)=\frac{1+AB+AC+BC}{4}.
$$


**Theorem A1 (exact attainable interval).** For every $f\in[1/2,1]^n$,


$$
\{F:p_i(0)=f_i\}=[L(f),U(f)],\qquad L(f)=\min_\alpha Q_\alpha(x).
$$


Both endpoints are attained by links supported on the target Bell state and one other Bell state.

**Proof.** If $f_i\lt 1$, write the error distribution as a convex combination of the three point masses at $a,b,c$. Expanding the convolution shows that $q(0)$ is a convex combination of the values for the three choices on every link. If $f_i=1$, the choice of error label is immaterial. Therefore every extremum is attained at an assignment of one nonzero label per link.

For a nontrivial character $\chi$ of $G$, exactly one nonzero element belongs to its kernel. The character expectation of $f_i\delta_0+(1-f_i)\delta_{\alpha(i)}$ is one if $\chi(\alpha(i))=1$, and $x_i$ otherwise. Independence and character orthogonality give


$$
q(0)=\frac14\left(1+\sum_{\chi\ne1}\prod_i\widehat p_i(\chi)\right)=Q_\alpha(x).
$$


The minimum follows. For $A,B,C\in[0,1]$,


$$
1+2ABC-AB-AC-BC\geq0.
$$


For example this multi-affine polynomial takes nonnegative values at every vertex of $[0,1]^3$, and hence throughout the cube. It follows that $Q_\alpha\leq(1+ABC)/2=U$. All errors assigned to the same label attain $U$. Finally, the product of the input probability simplexes is compact and connected; its continuous scalar image is a compact interval. The Bell-diagonal inputs realize the entire interval. $\square$

**Remark.** The finite minimum formula itself remains valid for $f_i\in[0,1]$, because its proof uses only the convex decomposition. The displayed expression for the upper endpoint and all nonnegative-Fourier consequences in this study are restricted to $f_i\geq1/2$.

## A.3. Homogeneous links and degenerate cases

**Theorem A2 (homogeneous minimum).** Suppose $f_i=f$ and set $x=2f-1$. Write $n=3m+r$ with $r\in\{0,1,2\}$. Then


$$
L_n(f)=\begin{cases}
(1+3x^{2m})/4,&r=0,\\
(1+x^{2m}+2x^{2m+1})/4,&r=1,\\
(1+2x^{2m+1}+x^{2m+2})/4,&r=2.
\end{cases}
$$


For $0\lt x\lt 1$, a minimizing assignment has group sizes differing by at most one, and these are the only minimizing size triples up to permutation.

**Proof.** If the three sizes are $s_1,s_2,s_3$, the quantity to minimize is $\sum_jx^{n-s_j}$. Suppose $s_1\geq s_2+2$. Moving one element from group 1 to group 2 strictly decreases this sum, since the original sum minus the new sum for these two terms is


$$
(1-x)\bigl(x^{n-s_1}-x^{n-s_2-1}\bigr)>0.
$$


Repeated balancing ends at the stated sizes, which yields the formulas. The endpoint values follow directly from the original products, with $0^0=1$ interpreted as the empty product. At $x=1$, every assignment minimizes. At $x=0$, there are additional minimizers, so the uniqueness statement must not be extended to that endpoint. $\square$

**Proposition A3 (zero factors).** If at least two $x_i$ vanish, $L=1/4$. If exactly one vanishes, then


$$
L=\frac{1+\prod_{x_i>0}x_i}{4}.
$$


**Proof.** Two zero factors can be placed in different groups, annihilating all three pair products; no $Q_\alpha$ is below $1/4$. With one zero, only the product of the two other groups remains. It is minimized by putting every positive factor outside the zero group. $\square$

## A.4. Exact robustness of entanglement

For a density matrix $\rho$, use the negativity


$$
\mathcal N(\rho)=\frac{\|\rho^\Gamma\|_1-1}{2},
$$


where $\Gamma$ is partial transposition on either qubit.

**Theorem A4 (worst negativity and entanglement guarantee).** Over all independent two-qubit inputs with the prescribed $f_i\in[1/2,1]$, the minimum output negativity is


$$
\min\mathcal N(\rho_{\mathrm{out}})=\max\{0,L(f)-1/2\}.
$$


In particular, every compatible input produces an entangled output if and only if $L(f)>1/2$. If $L(f)\leq1/2$, an explicit minimizing Bell-diagonal assignment produces a separable output.

**Proof.** The partial transpose of the target Bell projector is half the swap operator $S$. Since $\|S\|_\infty=1$,


$$
F=\frac12\operatorname{tr}(S\rho^\Gamma)\leq\frac12\|\rho^\Gamma\|_1=\frac12+\mathcal N(\rho).
$$


Thus every compatible output has the stated lower bound. For every link and every nontrivial character, $\widehat p_i(\chi)\geq2f_i-1\geq0$. The output Fourier coefficients are products of these nonnegative numbers. Fourier inversion therefore gives $q(0)\geq q(g)$ for every $g$.

For a Bell-diagonal state, the four partial-transpose eigenvalues are $1/2-q(g)$, up to permutation. Its negativity is consequently $\max\{0,q(0)-1/2\}$. A minimizing Bell-diagonal assignment attains the lower bound. The two-qubit positive-partial-transpose criterion [3] makes this witness separable exactly when all $q(g)\leq1/2$. $\square$

The condition applies to every compatible state, not to an assertion that every state below the threshold is separable. Some other compatible outputs can remain entangled.

For $n=3m$ with $m\geq1$, the homogeneous strict threshold is


$$
f>\frac{1+3^{-1/(2m)}}2.
$$


At equality the worst-case output is separable. For the other two residues, Theorem A2 supplies an exact monotone polynomial inequality.

## A.5. A product-budget envelope

Let $X=\prod_i x_i$. Arithmetic-geometric mean applied to $AB,AC,BC$ yields


$$
L(f)\geq\frac{1+3X^{2/3}}4.
$$


For $X>0$, equality is possible precisely when the factors can be partitioned into three groups with $A=B=C$. Thus $X>1/(3\sqrt3)$ is a simple sufficient guarantee of entanglement for every compatible input. It is not a necessary condition for a given heterogeneous list; indivisibility can make the exact minimum larger. For homogeneous chains of length divisible by three, equality holds.


## A.6. When is the old product lower bound sharp?

**Proposition A5.** In the parameter range of this paper,


$$
L(f)=\prod_i f_i
$$


holds if and only if at most two links are nonperfect, meaning $f_i\lt 1$.

**Proof.** For zero or one nonperfect link the assertion is immediate. With two, put their errors on distinct axes: only the no-error event returns the identity, and its probability is $\prod_i f_i$.

Suppose there are at least three nonperfect links. At any extremal assignment, choose three of these links. If two have the same nonzero label, the event with errors on that pair and no error elsewhere has a strictly positive probability and returns the identity. If their labels are all different, the event with errors on exactly those three has strictly positive probability and returns the identity because $a+b+c=0$. Every no-error factor is positive since $f_i\geq1/2$. In either case there is a positive contribution in addition to the no-error event. Every one of the finitely many extremal assignments is strictly above the product bound. The convex decomposition of Theorem A1 proves the claim. $\square$

This closes the tightness question in [1] on the stated parameter domain and characterizes its degenerate exceptions. It does not claim a sharp classification for $f_i\lt 1/2$.

## A.7. The exact worst error of the Werner approximation

Set


$$
y_i=\frac{1+2x_i}{3}=\frac{4f_i-1}{3},\quad
W(f)=\frac{1+3\prod_i y_i}{4},\quad
\Delta(f)=U(f)-W(f).
$$


$W$ is the fidelity after replacing every link by its isotropic, commonly called Werner, state with the same target fidelity. The upper endpoint $U$ is already known [1]. The precise new assertion here is the attainable worst absolute approximation error and its asymmetric control; [1, Appendix A.2, equations (193)-(194)] already gives the global bound $|F-W|\leq U-\prod_i f_i$.

**Theorem A6 (sharp global approximation error).** For every compatible input,


$$
-\frac{\Delta(f)}2\leq F-W(f)\leq\Delta(f),\qquad
\max |F-W(f)|=\Delta(f).
$$


Moreover, writing $\epsilon_i=1-f_i$,


$$
0\leq\Delta(f)\leq\frac23\sum_{i\lt j}\epsilon_i\epsilon_j.
$$


The absolute-error bound is attained by aligning all nonzero error axes. The factor $1/2$ on the negative side and the factor $2/3$ in the quadratic bound are both sharp. For a particular list of more than two nonperfect links, the negative-side inequality need not be attained.

**Proof.** Werner inputs are allowed, so $W\leq U$ and $\Delta\geq0$. The upper inequality is Theorem A1. For a fixed assignment $\alpha$, define


$$
H_\alpha(x)=2Q_\alpha(x)+U(x)-3W(x).
$$


This is multi-affine in the $x_i$. A multi-affine polynomial on $[0,1]^n$ is a convex combination of its values at the Boolean vertices, obtained by successive interpolation in each coordinate. We therefore check those vertices.

Delete the coordinates equal to one, and let $k$ be the number of zero coordinates. If $k=0$, then $Q_\alpha=U=W=1$, so $H_\alpha=0$. If $k\geq1$, then $U=1/2$ and $W=(1+3^{1-k})/4$. If all zero coordinates have the same color, $Q_\alpha=1/2$, giving


$$
H_\alpha=\frac34(1-3^{1-k})\geq0.
$$


If at least two colors occur among the zeros, $k\geq2$ and $Q_\alpha=1/4$, giving


$$
H_\alpha=\frac14(1-3^{2-k})\geq0.
$$


Hence $2Q_\alpha\geq3W-U$, and convex combinations yield the lower inequality for every input. It follows that the maximal absolute error is the positive-side value $U-W$, which the aligned assignment attains.

For the quadratic estimate, the difference


$$
D(x)=\frac23\sum_{i\lt j}\frac{1-x_i}{2}\frac{1-x_j}{2}-\Delta(x)
$$


is again multi-affine. At a vertex with $k\leq1$ zeros it vanishes. With $k\geq2$ zeros it equals


$$
D=\frac{k(k-1)}{12}-\frac{1-3^{1-k}}4\geq0.
$$


For $k=2$ this is equality; for $k\geq3$, the first term is at least $1/2$ and the second at most $1/4$. Interpolation proves the estimate. If exactly two links have positive infidelity, direct convolution gives $\Delta=2\epsilon_1\epsilon_2/3$, and placing their errors on distinct axes gives $F-W=-\epsilon_1\epsilon_2/3=-\Delta/2$. Thus both constants are sharp. $\square$

**A computable predictor.** The shifted prediction $\widehat F=W+\Delta/4$ satisfies


$$
|F-\widehat F|\leq3\Delta/4.
$$


This is an $O(n)$ arithmetic-operation bound and is sharp uniformly, as shown by two nonperfect links. It is not the exact minimax predictor for every prescribed list: since the attainable interval is $[L,U]$, that predictor is $(L+U)/2$, with radius $(U-L)/2$. Computing $L$ exactly is the distinct problem treated next. The $O(n)$ statement counts arithmetic operations; rational bit complexity also accounts for the lengths of the products.

## A.8. Exact threshold decisions and certified approximation

### A.8.1 An exact decision problem

The input consists of binary-encoded rationals $f_1,\ldots,f_n\in[1/2,1]$ and a binary-encoded rational threshold $t$. The decision is whether $L(f)\leq t$. We do not call a real-valued function itself “NP-complete.”

**Theorem A7 (exact decision complexity).** This decision problem is NP-complete. For every fixed rational $\eta\in(0,1/2)$, it remains NP-complete on inputs satisfying


$$
\sum_i(1-f_i)\lt \eta.
$$


In particular every individual link can be arbitrarily close to perfect. This theorem does not assert strong NP-hardness. Its threshold is part of the input; Part C gives a separate reduction at the fixed physical threshold $t=1/2$.

**Proof.** An assignment of $n$ axis labels is a certificate. Its rational products and its comparison with $t$ are computable in polynomial bit complexity. Theorem A1 proves membership in NP.

Reduce from PARTITION [6]. Given positive integers with sum $2B$, append one additional item of weight $B$. Let the resulting weights be $a_1,\ldots,a_n$, set $W_0=\sum_i a_i=3B$, and $Q_0=\sum_i a_i^2$. Inputs with arbitrary parity can first have all their weights doubled, preserving the PARTITION answer and ensuring an even sum. A partition of the augmented list into three equal loads exists if and only if the original list has a partition into two equal loads: the appended item has to occupy one group alone, because every other weight is positive.

Choose an integer


$$
K>\max\{W_0^3,W_0/\eta\},\qquad x_i=1-a_i/K,\quad f_i=1-a_i/(2K).
$$


The integer $K$ has polynomially many bits, for example by taking the sum of twice $W_0^3$, the ceiling of $W_0/\eta$, and one. This does not encode the weights as exponentially long powers. Also $x_i>0$ and $\sum_i(1-f_i)=W_0/(2K)\lt \eta$.

For any axis assignment let its three group loads be $S_1,S_2,S_3$, which sum to $W_0$. Bonferroni inequalities applied to independent Bernoulli events give, for every subset $T$,


$$
1-\frac{\sum_{i\in T}a_i}{K}+\frac{\sum_{i\lt j\in T}a_ia_j}{K^2}
-\frac{\sum_{i\lt j\lt k\in T}a_ia_ja_k}{K^3}
\leq\prod_{i\in T}(1-a_i/K)
\leq1-\frac{\sum_{i\in T}a_i}{K}+\frac{\sum_{i\lt j\in T}a_ia_j}{K^2}.
$$


Apply these inequalities to the three complements of the groups, and use $\sum_{i\lt j\lt k\in T}a_ia_ja_k\leq W_0^3/6$. The formula in Theorem A1 becomes


$$
Q_\alpha=1-\frac{W_0}{2K}
+\frac{W_0^2+S_1^2+S_2^2+S_3^2-2Q_0}{8K^2}+R_\alpha,
$$


where


$$
-\frac{W_0^3}{8K^3}\leq R_\alpha\leq0.
$$


To check the quadratic term explicitly, the sum of the squares of the three complementary loads is $\sum_j(W_0-S_j)^2=W_0^2+\sum_jS_j^2$, and each $a_i^2$ occurs in exactly two complements.

Let


$$
T_0=1-\frac{W_0}{2K}+\frac{W_0^2+3B^2-2Q_0}{8K^2},\qquad
t=T_0+\frac{1}{8K^2}.
$$


In a yes-instance, equal loads give $Q_\alpha\leq T_0\lt t$. In a no-instance the integral deviations $S_j-B$ sum to zero and are not all zero, so $\sum_jS_j^2\geq3B^2+2$. Therefore every assignment satisfies


$$
Q_\alpha\geq T_0+\frac{2}{8K^2}-\frac{W_0^3}{8K^3}
>T_0+\frac{1}{8K^2}=t.
$$


The rational construction and threshold have polynomial encoded length, proving NP-hardness. $\square$

**Meaning of the precision.** The separation in this reduction can be exponentially small in the encoded input length. Indeed its near-perfect instances already satisfy the elementary fidelity lower bound $F\geq\prod_i f_i\geq1-\sum_i(1-f_i)>1/2$. They all guarantee entanglement. Thus Theorem A7 alone concerns exact numerical optimization. The physical yes/no threshold requires the distinct anchor construction in Part C. A certified approximation remains possible.

### A.8.2 A rational-grid algorithm

**Theorem A8 (FPTAS with an interval certificate).** For binary rational $f_i\in[1/2,1]$ and rational accuracy $0\lt \varepsilon\leq1$, there is an algorithm polynomial in the total input bit length and $1/\varepsilon$ that returns an actual assignment $\widehat\alpha$ and rational numbers $B_\varepsilon,C_\varepsilon$ with


$$
B_\varepsilon\leq L(f)\leq C_\varepsilon=Q_{\widehat\alpha}(x),\qquad
C_\varepsilon-B_\varepsilon\leq\varepsilon/4.
$$


Consequently $C_\varepsilon\leq(1+\varepsilon)L(f)$. No floating-point logarithms are needed. This is an application of classical rounding and dynamic-programming ideas [7], not a claim to invent a general approximation paradigm.

**Proof.** Zero factors are handled exactly by Proposition A3, so suppose all $x_i>0$. Set $b=1+\varepsilon/(4n)$ and find the smallest integer $k_i\geq0$ such that $b^{-k_i}\leq x_i$, by binary search with exact rational powers. Put $z_i=b^{-k_i}$; then


$$
z_i\leq x_i\lt bz_i.
$$


For any fixed assignment, each of its three pair products has at most $n$ factors, so


$$
0\leq Q_\alpha(x)-Q_\alpha(z)\leq E:=\frac34(b^n-1).
$$


If a complementary product is empty, its difference is zero and the same estimate still applies. The binomial coefficients satisfy $\binom{n}{j}\leq n^j$, whence


$$
b^n\leq\sum_{j=0}^{\infty}(\varepsilon/4)^j=\frac1{1-\varepsilon/4},\quad
E\leq\frac{3\varepsilon}{4(4-\varepsilon)}\leq\frac\varepsilon4.
$$


The rounded problem is solved exactly by a finite dynamic program. Let $M=\sum_i k_i$. After processing each item, store all reachable pairs of group sums $(s_1,s_2)$ and one assignment for each; the third sum follows from the processed total. The three transitions put the item in group 1, 2 or 3. At the final step, the rounded objective associated with a state is


$$
\frac{1+b^{-(M-s_1)}+b^{-(M-s_2)}+b^{-(s_1+s_2)}}4.
$$


Choose the minimum state by exact rational comparison, and let $\widehat\alpha$ be its stored assignment. Define $B_\varepsilon=Q_{\widehat\alpha}(z)$ and $C_\varepsilon=Q_{\widehat\alpha}(x)$. Since $Q_\alpha(z)\leq Q_\alpha(x)$ for all assignments,


$$
B_\varepsilon=\min_\alpha Q_\alpha(z)\leq L(f)\leq C_\varepsilon\leq B_\varepsilon+E.
$$


Finally, let $\ell_i$ be the binary denominator length of the positive rational $x_i$. Then $-\log x_i\leq\ell_i\log2\leq\ell_i$, while $\log b\geq\varepsilon/(8n)$. Hence


$$
k_i\leq1+8n\ell_i/\varepsilon,\qquad
M=O(n+n\ell/\varepsilon),\quad\ell=\sum_i\ell_i.
$$


There are at most $(M+1)^2$ states per layer and $O(nM^2)$ transitions. Rational powers up to $M$ have $O(M)$ times the bit length of $b$ bits, and all other rational products have polynomial bit length. Exact arithmetic therefore gives the asserted bit-complexity bound. Since $L\geq1/4$, the additive error also yields the relative approximation. $\square$

The interval permits a three-way decision. If $B_\varepsilon>1/2$, entanglement is guaranteed for all compatible inputs. If $C_\varepsilon\leq1/2$, the returned Bell-diagonal assignment is a separable counterexample. Otherwise the certificate is inconclusive at this accuracy. The algorithm must not silently label the interval-crossing case a success or a failure.

## A.9. Active twirling and a concrete resource decision

The preceding sections describe an unmodified, fixed swap-and-correct protocol. A fidelity-preserving bilateral Clifford twirl is a genuine physical preprocessing operation, whereas replacing a state by a Werner state in a calculation is an approximation. They have different meanings [1].

**Proposition A9 (restricted control benchmark).** Allow random bilateral Clifford conjugations $U\otimes\overline U$ on each input link, followed by the fixed ideal swapping protocol. Random choices may be jointly distributed across the links. In this class of preprocessing controls, the optimal guaranteed output fidelity over all compatible independent inputs is exactly $W(f)$.

**Proof.** Independent uniform Clifford twirls send every link to its Werner state with the same $f_i$, so they guarantee $W$. Conversely, the adversary may choose Werner input states to begin with. Each is invariant under every allowed conjugation, so no distribution of those controls can change the output fidelity from $W$. This upper bound and the uniform-twirl construction agree. $\square$

This benchmark prevents an overinterpretation of Theorem A7: its complexity is not a universal computational barrier to the robust control problem when these ideal twirls are free. Nothing here optimizes general LOCC, distillation, communication rates, waiting times or imperfect control gates.

**Proposition A10 (partial-twirl resource frontier).** Let $T\subseteq[n]$ be the links on which a full ideal independent Clifford twirl is applied, and let $R=[n]\setminus T$. On the remaining links retain the original uncertainty. The sharp worst output fidelity is


$$
L_T=\frac{1+Y_T S_R}{4},\qquad
Y_T=\prod_{i\in T}y_i,\qquad
S_R=\min_{R_a\sqcup R_b\sqcup R_c=R}(AB+AC+BC),
$$


where the group products use only the $x_i$ in $R$. If $R$ is empty, $S_R=3$. The minimum negativity is $\max\{0,L_T-1/2\}$, and $L_T$ is nondecreasing under inclusion of $T$.

For homogeneous links and $k=|T|$, put $m=n-k$. Define


$$
s_m(x)=\begin{cases}
3x^{2j},&m=3j,\\
x^{2j}+2x^{2j+1},&m=3j+1,\\
2x^{2j+1}+x^{2j+2},&m=3j+2.
\end{cases}
$$


Then


$$
L_{n,k}(f)=\frac{1+y^k s_{n-k}(x)}4.
$$


Consequently the exact smallest number of ideal link twirls needed to guarantee entanglement is the smallest $k\in\{0,\ldots,n\}$ with $y^k s_{n-k}(x)>1$, or no such number if the set is empty.

**Proof.** A twirled link multiplies each of the three nontrivial Fourier coefficients by the same $y_i$. On the remaining links, the vertex argument of Theorem A1 still applies, proving the formula and attainability. All Fourier coefficients are nonnegative, so the negativity and separability proof of Theorem A4 remains valid. Twirling one additional link replaces its allowed probability simplex by the single Werner point in that simplex; the minimization domain shrinks, so the minimum cannot decrease. The homogeneous formula is Theorem A2 on the unprocessed links, including $s_0=3$. $\square$

**Exact example.** Let $n=3$ and each $f=39/50=0.78$. Then $x=14/25$ and $y=53/75$. With no twirl,


$$
L_{3,0}=1213/2500=0.4852\lt 1/2,
$$


so the calibration data allow a separable output. One ideal twirl gives


$$
L_{3,1}=94363/187500\approx0.503269333>1/2.
$$


Thus exactly one twirled link is necessary and sufficient in this restricted homogeneous resource problem. Two or three twirls give $W\approx0.514670222$. The resource is the number of links receiving an ideal full twirl, not the number of elementary hardware gates, a loss budget or a claimed experimental advantage. Part B distinguishes this fixed-subset resource problem from a fresh randomized subset chosen after input preparation.

# Part B. Optimal randomized full-twirl resources

Throughout this part, the links are independent, Bell measurements are ideal, Pauli feedforward is correct, and all measurement outcomes are retained. The preprocessing operations and their resource costs are specified explicitly. In particular, the control class considered here consists of complete twirl channels applied to selected links; it is not the class of all possible operations on a prescribed number of sites.

## B.1. Control model and notation

Let $n\geq1$. In the homogeneous model, every independent two-qubit input link has the same fixed fidelity $f\in[1/2,1]$ to the consistently labelled target Bell state. Write


$$
x=2f-1,\qquad y=\frac{1+2x}{3}.
$$


An adversary chooses a product of $n$ compatible input states before the controller draws its random seed. The controller selects a subset $T\subseteq[n]$ and applies an independent, complete, ideal, fidelity-preserving bilateral Clifford twirl to each link in $T$. It then performs the fixed swapping protocol. The output state is averaged over the subset seed, the internal random choices realizing the full twirls, and all corrected swap outcomes.

One resource unit means that the complete twirl channel is applied to one link, including its internal randomization. This is neither an elementary-gate count nor a random-bit count. The subset seed must be fresh with respect to input preparation; its role is clarified further in Section B.3.

The Bell-diagonal reduction of Davies, Avis and Wehner, used in Part A, reduces the fidelity calculation to product Bell probabilities $p_i$ on $G=\mathbb F_2^2$, with $p_i(0)=f$. The payoff is multi-affine in the error probabilities. It consequently has a minimizing vertex input of the form


$$
p_i=f\delta_0+(1-f)\delta_{\alpha_i},
\qquad
\alpha_i\in\{a,b,c\},
$$


where $a,b,c$ are the three nonzero elements of $G$. For a fixed subset $T$, the corresponding target-fidelity signal, defined as four times the target fidelity minus one, is


$$
\sum_{j\in\{a,b,c\}}
y^{|T|}
x^{\,|\{i\notin T:\alpha_i\neq j\}|}.
$$


Empty products equal one. The coefficient formulas below avoid negative powers at the endpoint $x=0$.

For integers $0\leq k\leq n$ and $0\leq s\leq n$, define


$$
h_{n,k}(s)
=[z^k](1+yz)^s(x+yz)^{n-s}.
$$


Let $(s_1,s_2,s_3)$ be a balanced nonnegative integer triple summing to $n$, meaning that its entries differ by at most one. Set


$$
H_{n,k}(x)
=\frac{h_{n,k}(s_1)+h_{n,k}(s_2)+h_{n,k}(s_3)}
{\binom nk},
\qquad
V_{n,k}(f)=\frac{1+H_{n,k}(x)}4.
$$


Coefficient extraction gives the explicit nonnegative polynomial


$$
h_{n,k}(s)
=y^k
\sum_{r=\max\{0,k-(n-s)\}}^{\min\{k,s\}}
\binom sr\binom{n-s}{k-r}
x^{\,n-s-k+r}.
$$


Every exponent in this sum is nonnegative.

## B.2. Exact minimax values under hard and expected budgets

**Theorem B1 (homogeneous randomized-resource frontier).** In the control model of Section B.1, the following statements hold.

1. Among all distributions over subsets of exactly $k$ links, the maximum worst-case target fidelity is $V_{n,k}$. Uniform selection of a $k$-element subset attains this value.
2. A single vertex input $\alpha^\ast$ whose global color counts are $(s_1,s_2,s_3)$ is least favorable for every uniform-subset strategy, simultaneously for $k=0,\ldots,n$.
3. The sequence $V_{n,k}$ is nondecreasing in $k$. Consequently the optimum under the hard constraint $|T|\leq k$ almost surely is also $V_{n,k}$.
4. Under the expected-resource constraint $\mathbb E|T|\leq c$, where $0\leq c\leq n$, the exact optimum is


$$
\max\left\{
\sum_{j=0}^{n}\lambda_jV_{n,j}:
\lambda_j\geq0,\quad
\sum_{j=0}^{n}\lambda_j=1,\quad
\sum_{j=0}^{n}j\lambda_j\leq c
\right\}.
$$


This is the upper concave envelope of the resource-value points, with the stated inequality budget. At most two cardinalities are needed. Conditional on either cardinality, the controller selects its subset uniformly.

5. For the uniform-subset strategies and optimal mixtures just described, the minimum output negativity over all compatible independent quantum inputs is


$$
\max\{0,V-1/2\},
$$


where $V$ is the strategy's sharp worst-case fidelity. Thus $V>1/2$ is necessary and sufficient for a uniform entanglement guarantee. When $V\leq1/2$, a compatible Bell-diagonal input produces a separable averaged output.

**Proof.** The payoff is affine in the distribution of $T$, so its minimum over compatible inputs is concave in that distribution. Permuting the $n$ link labels preserves the homogeneous uncertainty set and every cardinality budget. Average an arbitrary controller strategy over all $n!$ permutations. Its guaranteed value cannot decrease. For a fixed cardinality, the resulting strategy is uniform over all subsets of that size; with varying cardinalities, it is a mixture of such uniform strategies. Equivalently, at each input the symmetrized payoff is an average of the original strategy's payoffs on permuted compatible inputs, each at least the original guarantee.

For a vertex coloring $\alpha$, let $s_j$ denote the number of occurrences of color $j$. Uniform selection of a $k$-element subset gives the signal


$$
\frac{h_{n,k}(s_a)+h_{n,k}(s_b)+h_{n,k}(s_c)}{\binom nk}.
$$


Indeed, for a fixed Fourier coordinate $j$, an unprocessed link of color $j$ contributes one, an unprocessed link of another color contributes $x$, and a twirled link contributes $yz$ to the coefficient-generating product. Thus the displayed formula is an exact count.

For $0\leq s\leq n-2$, one has


$$
\begin{aligned}
&h_{n,k}(s+2)-2h_{n,k}(s+1)+h_{n,k}(s)\\
&\qquad=(1-x)^2
[z^k](1+yz)^s(x+yz)^{n-s-2}
\geq0.
\end{aligned}
$$


Hence $h_{n,k}$ is discretely convex. Whenever two color counts differ by at least two, transferring one item from the larger count to the smaller cannot increase their contribution. Repeated balancing proves that the minimum is attained by $(s_1,s_2,s_3)$. If $0\lt x\lt 1$ and $k\leq n-2$, the coefficient on the right is positive, so these are precisely the minimizing count triples, up to permutation. The endpoint cases follow from the polynomial formula and continuity. Multi-affinity identifies the vertex minimum with the minimum over the full product of probability simplexes. This proves the first two assertions and supplies the common least favorable input $\alpha^\ast$.

To prove monotonicity, let $\mathsf E_i$ act on payoff functions by twirling input link $i$, and let $\mathsf P_k$ average the products of these operators over all $k$-element subsets. The operators commute and satisfy $\mathsf E_i^2=\mathsf E_i$. Counting whether an additional uniformly chosen index already belongs to the subset yields


$$
\mathsf P_1\mathsf P_k
=\frac{k}{n}\mathsf P_k
+\frac{n-k}{n}\mathsf P_{k+1},
\qquad k\lt n.
$$


On every compatible product input, $\mathsf P_kF\geq V_{n,k}$. Each single-link twirl maps a compatible product input to another compatible product input. It follows that $\mathsf P_1\mathsf P_kF\geq V_{n,k}$. Evaluate this inequality at $\alpha^\ast$, where


$$
\mathsf P_kF=V_{n,k},
\qquad
\mathsf P_{k+1}F=V_{n,k+1}.
$$


We obtain


$$
\frac{k}{n}V_{n,k}
+\frac{n-k}{n}V_{n,k+1}
\geq V_{n,k},
$$


and therefore $V_{n,k+1}\geq V_{n,k}$. A symmetrized strategy satisfying a hard cap $k$ is a mixture of cardinalities no larger than $k$. Its value cannot exceed $V_{n,k}$, establishing the third assertion.

For a mixture $\lambda$ of uniform-cardinality strategies, every input has payoff at least $\sum_j\lambda_jV_{n,j}$, and $\alpha^\ast$ attains this sum. The exact value of the mixture is therefore the sum itself. This proves the expected-budget formula.

The feasible set in that formula is a compact polytope. A linear objective has an extreme-point maximizer. If three weights were positive, a nonzero signed perturbation could preserve both their total mass and total cost; sufficiently small perturbations in both directions would remain feasible. Hence an extreme point has at most two positive weights. If the cost inequality is slack, an extreme point has only one positive weight. This argument does not assume that the sequence $V_{n,j}$ itself is concave.

For the last assertion, use the two-qubit witness inequality


$$
F\leq\frac12+\mathcal N(\rho),
$$


proved in Part A. At the vertex input $\alpha^\ast$, the output is Bell diagonal for every seed and remains Bell diagonal after averaging. Its nontrivial Fourier coefficients are averages of nonnegative products of $x$ and $y$, so the target Bell coefficient is the largest. The Bell-diagonal negativity formula gives exactly $\max\{0,V-1/2\}$. The two-qubit positive-partial-transpose criterion of the Horodeckis then gives separability when $V\leq1/2$. This proves the matching lower bound and attainability. $\square$

At $k=n-1$ and $k=n$, the formula gives


$$
H_{n,k}=3y^n,\qquad V_{n,k}=W.
$$


Thus $n-1$ full link twirls already reach the all-free-twirl minimax value of Part A. The three Fourier coefficients of the single remaining untwirled link sum to $3y$, making its unknown error orientation irrelevant.

## B.3. Strict advantage over fixed subsets

Write $m=n-k$ and define


$$
s_m(x)
=\min_{\substack{u_1,u_2,u_3\in\mathbb Z_{\geq0}\\
u_1+u_2+u_3=m}}
\sum_{j=1}^3x^{m-u_j},
$$



$$
D_{n,k}(x)=y^ks_{n-k}(x),
\qquad
V^{\mathrm{det}}_{n,k}(f)=\frac{1+D_{n,k}(x)}4.
$$


Part A proves this deterministic-subset value and the balanced-count formula for $s_m$. Every deterministic $k$-element subset has the same value in the homogeneous chain.

**Theorem B2 (strict advantage and an exact entanglement separation).** For every $n\geq1$, $0\leq k\leq n$, and $x\in[0,1]$,


$$
H_{n,k}(x)\geq D_{n,k}(x).
$$


When $0\lt x\lt 1$, equality holds exactly in the following cases:


$$
k=0,\qquad
k\geq n-1,\qquad\text{or}\qquad
k=1\ \text{and}\ 3\mid n.
$$


In all other cases, random subset selection strictly improves the guarantee at the same hard resource budget.

In particular, for


$$
n=4,\qquad f=\frac{33}{40},\qquad
x=\frac{13}{20},\qquad y=\frac{23}{30},\qquad k=1,
$$


the exact values are


$$
V^{\mathrm{det}}_{4,1}
=\frac{7887}{16000}\lt \frac12,
\qquad
V_{4,1}
=\frac{961091}{1920000}>\frac12.
$$


Uniform randomization therefore guarantees an entangled averaged endpoint state while twirling exactly one link in every run, whereas no fixed one-link choice has such a guarantee. The sharp guaranteed negativity is


$$
\frac{1091}{1920000}.
$$


**Proof.** At the common balanced input $\alpha^\ast$, the payoff of every fixed subset $T$ is at least the deterministic minimum. Averaging gives $H_{n,k}\geq D_{n,k}$. If $0\lt x\lt 1$ and $m\geq2$, a residual coloring attains the deterministic minimum only when its $m$ color counts are balanced. Equality is immediate when $k=0$ or $m\leq1$. If $k=1$ and the original three counts are equal, deleting any one item leaves balanced residual counts, again giving equality.

In every other case, some residual $m$-element subset has two color counts differing by at least two. To see this explicitly, let $A$ and $B$ be the largest and smallest original balanced counts, and let $C$ be the third count. If $k=1$ and $3\nmid n$, retain every item of the largest color and remove one item of the smallest color. The resulting difference is at least two. The nontrivial condition $m\geq2$ excludes the small exceptional values of $n$.

If $k\geq2$ and $m\geq2$, then $A\geq2$. Form a residual subset with


$$
\min\{m,A\}
\quad\text{items of the largest color, and}\quad
\max\{0,B-k\}
\quad\text{items of the smallest color}.
$$


Fill the remaining positions from the third color. These counts are feasible. If $m\lt A$, every retained item can belong to the largest color. Otherwise, using $n=A+B+C$ and $m=n-k$, the required third count lies between zero and $C$. If $B\leq k$, the first two counts differ by $\min\{m,A\}\geq2$. If $B>k$, then $m\geq A$ and their difference is $A-B+k\geq2$. Thus this subset has strictly larger payoff than the deterministic minimum and has positive probability under uniform selection. The average is strictly larger.

For $n=4$, the balanced global counts are $(2,1,1)$. Direct coefficient extraction yields


$$
H_{4,1}
=\frac y2(x^3+4x^2+x),
\qquad
D_{4,1}=3yx^2,
$$


and hence


$$
H_{4,1}-D_{4,1}
=\frac{yx(1-x)^2}{2}.
$$


At the stated rational parameters,


$$
H_{4,1}=\frac{481091}{480000},
$$


which gives the claimed fidelities and negativity. $\square$

The guarantee concerns the density matrix averaged over the selected subset, all internal full-twirl random choices, and all corrected swap outcomes. It does not imply that every output conditioned on a particular subset is entangled. The result also retains link independence and the input-before-seed order of information.

A fixed subset allows the least favorable input to depend on that subset. A fresh random subset requires one input to perform badly across all possible selections. The theorem computes the difference between these two quantifier orders. The adversarial language describes a guarantee from incomplete calibration data; it does not require a physical source to act maliciously.

**Order of information.** Suppose the adversary learns the selected $k$-element subset $T$ before choosing its compatible independent input, while the subsequent internal full-twirl randomness remains independent of preparation. The value is then $V^{\mathrm{det}}_{n,k}$ for every distribution of $T$. The adversary can choose a least favorable product input separately for each subset, and every deterministic subset has the same homogeneous value. The matching lower bound holds separately in every branch.

Consequently the subset seed in Theorem B1 must be fresh with respect to input preparation. It need not remain cryptographically secret after the inputs have been fixed or after the protocol. This observation does not grant the adversary knowledge of the full twirl's internal future random choices.

## B.4. Linear savings in a specified high-fidelity critical window

The following limit concerns a narrow, explicitly prescribed parameter window. It is not a constant-factor improvement asserted throughout parameter space. In this window the fidelity guarantee is only $O(1/n)$ above or below $1/2$.

Let $n$ tend to infinity through multiples of three. Fix $\theta\in(0,1)$ and set


$$
a_0=\frac32\log3,\qquad
b=\frac{\theta a_0^2}{6},\qquad
a_n=a_0+\frac bn,
$$



$$
x_n=\exp(-a_n/n),\qquad
f_n=\frac{1+x_n}{2},\qquad
y_n=\frac{1+2x_n}{3}.
$$


Let $K_{\mathrm{det}}(n)$ and $K_{\mathrm{rand}}(n)$ denote the least integers $k$ for which, respectively,


$$
V^{\mathrm{det}}_{n,k}(f_n)>\frac12,
\qquad
V_{n,k}(f_n)>\frac12.
$$


**Theorem B3 (minimal hard-budget fractions).** These integers exist for all sufficiently large $n$, and


$$
\frac{K_{\mathrm{det}}(n)}n\longrightarrow\theta,
\qquad
\frac{K_{\mathrm{rand}}(n)}n
\longrightarrow1-\sqrt{1-\theta}.
$$


In particular,


$$
K_{\mathrm{det}}(n)-K_{\mathrm{rand}}(n)
=\bigl(\theta-1+\sqrt{1-\theta}\bigr)n+o(n).
$$


The coefficient is strictly positive for every fixed $\theta\in(0,1)$. When $\theta=3/4$, the required fractions tend to $3/4$ and $1/2$, saving $n/4+o(n)$ complete link twirls per run. The limiting ratio of the randomized fraction to the deterministic fraction is


$$
\frac{1}{1+\sqrt{1-\theta}},
$$


which lies strictly between $1/2$ and $1$.

**Proof.** Write $\rho=k/n$. We establish the two expansions


$$
n\log D_{n,k}(x_n)
=\frac{a_0^2}{9}(\rho-\theta)+o(1),
\tag{B3a}
$$



$$
n\log H_{n,k}(x_n)
=\frac{a_0^2}{9}\bigl(\rho(2-\rho)-\theta\bigr)+o(1),
\tag{B3b}
$$


with errors uniform over every integer $0\leq k\leq n$. This uniformity is needed to infer the behavior of the minimum resource counts.

For deterministic control, write the balanced residual counts as


$$
u_j=\frac{n-k}{3}+\delta_j,
\qquad
\sum_{j=1}^3\delta_j=0,
\qquad
|\delta_j|\leq\frac23.
$$


Then


$$
s_{n-k}(x_n)
=3\exp\!\left[-\frac{2a_n(n-k)}{3n}\right]
\left(\frac13\sum_{j=1}^3\exp(a_n\delta_j/n)\right).
$$


The parenthesized factor equals $1+O(n^{-2})$, uniformly in $k$: its linear terms cancel and the $\delta_j$ are uniformly bounded. Taylor expansion on a common bounded interval also gives


$$
\log y_n
=-\frac{2a_n}{3n}+\frac{a_n^2}{9n^2}+O(n^{-3}).
$$


Consequently


$$
\log D_{n,k}(x_n)
=\log3-\frac{2a_n}{3}
+\frac{k a_n^2}{9n^2}
+O(n^{-2}),
$$


uniformly in $k$. This proves (B3a).

For randomized control, all three global color counts equal $n/3$. Let $J$ count selected twirl sites within a fixed collection of $2n/3$ sites. Then


$$
J\sim\operatorname{Hypergeometric}(n,2n/3,k)
$$


and


$$
H_{n,k}(x_n)
=3y_n^k\exp(-2a_n/3)\,
\mathbb E\exp(a_nJ/n).
$$


Its mean and variance are exactly


$$
\mathbb EJ=\frac{2k}{3},
\qquad
\operatorname{Var}(J)
=\frac29\frac{k(n-k)}{n-1}.
$$


Put $Z=J-2k/3$ and $t=a_n/n$. We first obtain a remainder estimate uniform in $k$. With $\ell=\min\{k,n-k\}$, sampling without replacement satisfies


$$
\mathbb E e^{uZ}\leq e^{u^2\ell/8},
\qquad
\mathbb P(|Z|\geq r)\leq2e^{-2r^2/\ell},
\qquad
\mathbb EZ^4\leq\ell^2\leq\frac{n^2}{4}.
\tag{B3c}
$$


When $\ell=0$, $Z$ is identically zero and the tail formula is unnecessary. Here is a direct bounded-increment proof for $\ell>0$. If $k\leq n/2$, expose the sampled zero-one marks $X_1,\ldots,X_k$ and put $J_i=\sum_{r=1}^iX_r$. The conditional-expectation martingale is


$$
M_i
=J_i+\frac{(k-i)(2n/3-J_i)}{n-i}.
$$


Its $i$th difference is


$$
M_i-M_{i-1}
=\frac{n-k}{n-i}
\left[
X_i-\frac{2n/3-J_{i-1}}{n-i+1}
\right].
$$


Conditional on the earlier marks, this difference has mean zero and range length at most one. The conditional Hoeffding estimate bounds its exponential moment by $\exp(u^2/8)$. Iterating conditional expectations gives $\mathbb E e^{uZ}\leq\exp(ku^2/8)$. For $k>n/2$, use the complementary sample, for which $Z=-Z_{\mathrm{complement}}$ and the sample size is $n-k$. Chernoff's inequality yields the tail bound in (B3c). Integrating that tail gives


$$
\mathbb EZ^4
\leq8\int_0^\infty r^3e^{-2r^2/\ell}\,dr
=\ell^2.
$$


For completeness, the conditional Hoeffding estimate follows by bounding the exponential by its chord on an interval of length one. The resulting centered two-point exponential moment has a logarithm whose second derivative is a tilted Bernoulli variance, at most $1/4$. Its value and first derivative vanish at zero. Integrating this bound twice gives the logarithmic estimate $u^2/8$. Thus (B3c) requires no normal approximation.

Hölder's inequality now gives


$$
\mathbb E|Z|^3
\leq(\mathbb EZ^4)^{3/4}
=O(n^{3/2}),
$$


uniformly in $k$. Moreover, $|tZ|$ is uniformly bounded. Taylor's theorem with exponential remainder therefore yields


$$
\mathbb E e^{tZ}
=1+\frac{t^2}{2}\operatorname{Var}(J)+O(n^{-3/2}),
$$



$$
\log\mathbb E e^{tZ}
=\frac{t^2}{2}\operatorname{Var}(J)+O(n^{-3/2}),
$$


again uniformly over $0\leq k\leq n$. The mean term $t\mathbb EJ$ cancels the linear term in $k\log y_n$ exactly. Consequently


$$
\begin{aligned}
\log H_{n,k}(x_n)
={}&\log3-\frac{2a_n}{3}\\
&+\frac{a_n^2}{9n^2}
\left[k+\frac{k(n-k)}{n-1}\right]
+O(n^{-3/2}).
\end{aligned}
$$


Using $\log3=2a_0/3$ proves (B3b), with a uniform $O(n^{-1/2})$ error after multiplication by $n$.

The limiting expressions in (B3a) and (B3b) are continuous and strictly increasing on $[0,1]$, with unique zeros in $(0,1)$ at


$$
\theta
\qquad\text{and}\qquad
\rho_\ast=1-\sqrt{1-\theta},
$$


respectively. Fix a positive $\delta$ smaller than the relevant distances to the endpoints. Uniform convergence implies that every $k/n$ at most the corresponding zero minus $\delta$ has signal strictly below one for all sufficiently large $n$. Conversely, an integer $k$ with $k/n$ within $1/n$ of that zero plus $\delta$ has signal strictly above one. Thus the minimum integer counts lie between these two fractions up to $O(1/n)$. Letting $\delta$ decrease proves both limits. Evaluating the same expansions at $\rho=1$ proves eventual existence. The argument includes the strict fidelity threshold and all integer-rounding effects. $\square$

## B.5. An explicit imperfect-control model

Suppose each selected complete twirl is followed by an independent depolarizing channel on one qubit of that link,


$$
\mathcal D_\lambda(\rho)
=\lambda\rho+(1-\lambda)\frac{I}{2},
\qquad
0\leq\lambda\leq1.
$$


The same known parameter $\lambda$ applies to every selected link. The fidelity $f$ describes the input before preprocessing, and an unselected link incurs no additional operation. This is a specified noise model for the primitive; it does not represent arbitrary hardware errors.

**Theorem B4 (noisy full-twirl frontier).** For exactly $k$ selected links, the optimal homogeneous guarantee is


$$
V^\lambda_{n,k}
=\frac{1+\lambda^kH_{n,k}}4,
$$


where $\lambda^0=1$. A uniform $k$-element subset attains the value, and the same balanced input attains the corresponding minimum.

For a hard cap of $k$ selected links, the optimum is


$$
\max_{0\leq j\leq k}V^\lambda_{n,j}.
$$


For an expected budget, the optimum is the upper concave envelope of the points $(j,V^\lambda_{n,j})$, with the budget inequality as in Theorem B1. Unlike the ideal case, the value need not be nondecreasing in the number of selected links.

For the example $n=4$, $f=33/40$, $k=1$, the randomized strategy guarantees entanglement exactly when


$$
\lambda>\frac{480000}{481091}.
$$


At equality its worst output is separable.

**Proof.** The selected link's three nontrivial Bell Fourier coefficients become $\lambda y$ instead of $y$. At fixed cardinality, every target-fidelity signal therefore receives the common factor $\lambda^k$. Symmetrization and the common-minimizer argument of Theorem B1 are unchanged. The nonnegative Fourier coefficients also give the same exact negativity and separability statements. The finite rational threshold follows by solving $\lambda H_{4,1}>1$. $\square$

The critical-window noise scale can be stated explicitly. Under the assumptions of Theorem B3, let


$$
\lambda_n=\exp(-\gamma/n^2),
\qquad \gamma\geq0.
$$


The uniform expansion becomes


$$
n\log\!\left(\lambda_n^kH_{n,k}(x_n)\right)
=\frac{a_0^2}{9}
\bigl(\rho(2-\rho)-\theta\bigr)
-\gamma\rho+o(1).
$$


For deterministic selection, $\rho(2-\rho)$ is replaced by $\rho$. Thus the ideal linear-saving law has a specified control-accuracy scale: a per-selected-link deviation from unit depolarizing factor of order $n^{-2}$ already contributes at the same asymptotic order. The linear-saving statement must not be interpreted as independent of control noise.

## B.6. Heterogeneous deterministic selection

Allow $f_i\in[1/2,1]$ to vary with the link. Put


$$
x_i=2f_i-1,\qquad
y_i=\frac{1+2x_i}{3},\qquad
e_i=\frac{1-x_i}{1+2x_i},\qquad
Y=\prod_{i=1}^ny_i.
$$


Then $e_i\in[0,1]$ and $e_i$ decreases with $f_i$. The deterministic-subset formula in Part A can be normalized as


$$
4L_T-1
=Y\,g\bigl((e_i)_{i\notin T}\bigr),
$$


where


$$
g(e_1,\ldots,e_m)
=\min_{\alpha\in\{a,b,c\}^m}
\sum_{j\in\{a,b,c\}}
\prod_{i=1}^m
\left[
1+e_i\bigl(3\mathbf1_{\{\alpha_i=j\}}-1\bigr)
\right].
$$


**Theorem B5 (weakest-first deterministic selection).** For any $k$, some optimal deterministic $k$-link full-twirl subset consists of the $k$ smallest fidelities. Ties may be resolved arbitrarily. Thus equal-cost deterministic subset selection requires only sorting, although evaluating its residual exact fidelity guarantee remains the separate partition problem.

**Proof.** The function $g$ is symmetric. Fix all colors except one, and write the three products contributed by the fixed colors as $Z_j\geq0$. Minimizing over the last color gives


$$
\sum_jZ_j
+e\left(3\min_jZ_j-\sum_jZ_j\right).
$$


Since $3\min_jZ_j\leq\sum_jZ_j$, this expression is nonincreasing in $e$. Taking the minimum over the other colorings preserves that monotonicity. Hence $g$ is nonincreasing in every coordinate.

Among residual lists of $n-k$ entries, the list consisting of the $n-k$ smallest $e_i$ is coordinatewise no larger, after sorting, than any other such list. It therefore maximizes $g$. Its complement contains the largest $e_i$, equivalently the smallest $f_i$. The common factor $Y$ does not depend on $T$. $\square$

The sorting rule concerns deterministic subsets with equal per-link costs and ideal twirls. It does not extend here to nonuniform costs, noisy preprocessing, or arbitrary randomized subset strategies.

## B.7. Exact cost of the full minimax value

Continue with heterogeneous independent inputs and ideal full-twirl primitives. Let


$$
\mathcal I=\{i:f_i\lt 1\},
\qquad r=|\mathcal I|,
$$


and let $c_i\geq0$ be the deterministic cost of twirling link $i$. The controller may use any distribution over subsets, including correlated choices of which links to select. Its random seed remains independent of input preparation.

**Theorem B6 (almost-sure and expected-cost requirement for the full value).** A random-subset policy guarantees the all-free-twirl minimax value


$$
W=\frac{1+3\prod_{i=1}^ny_i}{4}
$$


for every compatible independent input if and only if at most one nonperfect link remains untwirled almost surely:


$$
\mathbb P\bigl(|\mathcal I\setminus T|\leq1\bigr)=1.
$$


In that case, every compatible input has target fidelity exactly $W$. If $r\geq1$, the least possible expected cost is


$$
\sum_{i\in\mathcal I}c_i-\max_{i\in\mathcal I}c_i.
$$


It is attained deterministically by leaving one largest-cost nonperfect link untwirled and twirling all other nonperfect links. If $r=0$, the cost is zero. In particular, when costs are one, $r-1$ full link twirls are necessary and sufficient. Random subset selection cannot lower this exact full-value threshold.

**Proof.** For sufficiency, each twirled nonperfect link has three equal Fourier coefficients $y_i$. If at most one uncertain nonperfect link remains, its three Fourier coefficients sum to $3y_i$. Perfect links contribute ones. Thus every branch has target fidelity $W$, independently of the orientation of the remaining uncertainty.

For necessity, suppose two nonperfect links $i,j$ are simultaneously untwirled with probability $p>0$. Make every other input Werner. Put


$$
u_i=\frac{1-f_i}{3},
\qquad
u_j=\frac{1-f_j}{3},
\qquad
0\lt \delta\leq\min\{u_i,u_j\}.
$$


Choose opposite perturbations of the Werner error probabilities on these two links:


$$
\begin{aligned}
p_i(a)&=u_i+\delta,&
p_i(b)&=u_i-\delta,&
p_i(c)&=u_i,\\
p_j(a)&=u_j-\delta,&
p_j(b)&=u_j+\delta,&
p_j(c)&=u_j,
\end{aligned}
$$


with $p_i(0)=f_i$ and $p_j(0)=f_j$. These are genuine independent compatible Bell-diagonal input states. Their Fourier vectors are


$$
y_i\mathbf1+2\delta(1,-1,0),
\qquad
y_j\mathbf1-2\delta(1,-1,0).
$$


Write $Y=\prod_\ell y_\ell$. If either perturbed link is twirled, the signal equals $3Y$. If both are untwirled, the signal equals


$$
3Y-8\delta^2\prod_{\ell\neq i,j}y_\ell.
$$


The policy's averaged target fidelity is consequently


$$
W-2\delta^2p\prod_{\ell\neq i,j}y_\ell\lt W.
$$


Any policy guaranteeing $W$ must therefore assign probability zero to every simultaneously untwirled nonperfect pair. There are only finitely many pairs, so this is equivalent to the almost-sure condition in the theorem.

Every branch satisfying that condition must incur cost at least


$$
\sum_{i\in\mathcal I}c_i-\max_{i\in\mathcal I}c_i.
$$


Expectation cannot lower this bound, and the stated deterministic policy attains it. Finally, Werner inputs already give $W$ and are unchanged by every ideal full twirl. No policy in this class can guarantee more than $W$. $\square$

## B.8. Interpretation and scope

The results determine the optimized randomized full-twirl resource game, exhibit an exact entanglement separation at a fixed hard budget, and establish a linear saving in the specified high-fidelity critical window. The weakest-first rule and the full-value cost theorem provide complementary deterministic and impossibility statements.

Link independence is substantive throughout. The guarantees concern the averaged output under fresh preprocessing randomness. They do not assert entanglement in every conditional branch, and they do not remain valid when an input can depend on the selected subset before preparation.

The primitive counted here is one complete fidelity-preserving twirl channel on a link. No identification with elementary hardware gates, communication latency, energy consumption, or random-bit cost is made. The imperfect-control statement uses exactly the declared depolarizing model. The asymptotic resource advantage occurs near the entanglement threshold and has the explicit accuracy scale in Section B.5.

Symmetrization, discrete convexity, finite-group Fourier analysis, and bounded-increment exponential estimates are established methods. The conclusions above are the exact values, sharpness statements, resource classifications, and asymptotic consequences within the specified model. They do not optimize arbitrary local operations and classical communication, distillation, general operations on $k$ sites, secret-key rates, quantum capacity, or unknown cross-link correlations.

# Part C. The computational boundary at the physical entanglement threshold

The exact lower fidelity established above reduces passive certification to a finite three-group optimization. This part determines its complexity at the physical threshold $1/2$. The result concerns independent two-qubit links, the fixed ideal Bell-swapping protocol with correct Pauli feedforward, and an average over all measurement outcomes. It does not optimize arbitrary local operations, postselection, distillation or communication capacity.

## C.1. The decision problem

For a finite list of binary-encoded rational fidelities $f=(f_1,\ldots,f_N)\in[1/2,1]^N$, put $x_i=2f_i-1$. For an assignment $\sigma:[N]\to\{1,2,3\}$, define


$$
A_j(\sigma)=\prod_{\sigma(i)=j}x_i,
\qquad
Q_\sigma(f)=\frac{1+A_1A_2+A_1A_3+A_2A_3}{4},
$$


where an empty product is one. The exact lower fidelity is


$$
L(f)=\min_\sigma Q_\sigma(f).
$$


The decision problem asks whether $L(f)\le1/2$. The threshold is fixed and is not part of the input.

**Theorem C1 (fixed-threshold complexity at arbitrarily high local fidelity).** The decision problem $L(f)\le1/2$ is NP-complete. For every prescribed fixed rational $\eta\in(0,1/2)$, it remains NP-complete under the additional requirement


$$
f_i\ge1-\eta\qquad\text{for every }i.
$$


Consequently, deciding whether every compatible collection of independent two-qubit link states produces an entangled output under the stated swapping protocol is coNP-complete, even under this individual-fidelity requirement.

The local Hilbert-space dimension is fixed; the number of links varies. The reduction below gives strict separation from $1/2$ on both sides. Its separation can nevertheless be exponentially small in the binary input length. The theorem does not assert strong NP-hardness, hardness with an inverse-polynomial promise gap, or intractability at fixed finite precision.

The proof adds identical calibration links to a near-perfect PARTITION encoding. Their number in each error-axis group is forced by a strict balancing inequality. A rational bisection then transfers the encoded threshold to $1/2$ without changing the prescribed decision problem.

## C.2. Balanced calibration links

**Lemma C2 (anchor balance and stability under data perturbations).** Let $m\ge1$ be an integer and $0\lt z\lt 1$. Distribute $3m$ identical factors $z$ among three groups, with counts $k_1+k_2+k_3=3m$. Their objective is


$$
H_z(k_1,k_2,k_3)=\sum_{j=1}^3z^{3m-k_j}.
$$


Its unique minimizing count triple is $(m,m,m)$. Every other count triple satisfies


$$
H_z(k_1,k_2,k_3)
\ge3z^{2m}+z^{2m-1}(1-z)^2.
\tag{C.1}
$$


Now include additional factors $x_i=1-a_i/K$, where the $a_i$ are positive integers of total $W\lt K$. If


$$
z^{2m-1}(1-z)^2>\frac{2W}{K},
\tag{C.2}
$$


every global minimizing assignment of all the factors has exactly $m$ factors $z$ in each group. Its objective is therefore


$$
z^{2m}\min_\sigma(A_1A_2+A_1A_3+A_2A_3),
\tag{C.3}
$$


where the products in (C.3) contain only the additional factors $x_i$.

**Proof.** If $k_a\ge k_b+2$, moving one factor $z$ from group $a$ to group $b$ decreases the objective by


$$
(1-z)\bigl(z^{3m-k_a}-z^{3m-k_b-1}\bigr)>0.
$$


Repeated balancing reaches $(m,m,m)$. The last nonbalanced triple must be a permutation of $(m+1,m,m-1)$, whose excess over the balanced objective is exactly $z^{2m-1}(1-z)^2$. This proves (C.1) and uniqueness.

For an assignment of the additional factors, let $s_j$ be the sum of the weights $a_i$ in group $j$. The additional-factor product in the term excluding group $j$ is between $1-(W-s_j)/K$ and $1$. This follows from


$$
1-\sum_{i\in T}\frac{a_i}{K}
\le\prod_{i\in T}\left(1-\frac{a_i}{K}\right)\le1
$$


for every subset $T$. Since the anchor powers are at most one and $\sum_j(W-s_j)=2W$, the full objective for fixed counts lies between


$$
H_z(k_1,k_2,k_3)-\frac{2W}{K}
\quad\text{and}\quad
H_z(k_1,k_2,k_3).
\tag{C.4}
$$


Under (C.2), every nonbalanced count triple consequently has objective strictly greater than $3z^{2m}$. A balanced assignment has objective at most $3z^{2m}$, so no nonbalanced assignment can minimize. With balanced counts, each of the three pair products contains exactly $2m$ anchors. This gives (C.3). $\square$

## C.3. A polynomial-length encoding of PARTITION

We reduce from the classical NP-complete problem PARTITION; its role is the established source problem, not a new complexity assumption. The general reduction framework is classical; see [Karp (1972)](https://doi.org/10.1007/978-1-4684-2001-2_9).

Let the source instance be positive integers $w_1,\ldots,w_r$, and write $B=\sum_iw_i$. Replace these integers by $2w_1,\ldots,2w_r$ and append one additional integer $B$. Call the resulting list $a_1,\ldots,a_{r+1}$, and put


$$
W=\sum_i a_i=3B,
\qquad Q_0=\sum_i a_i^2.
$$


This list has a partition into three groups of equal load $B$ if and only if the source instance has a partition into two equal loads. Indeed, the appended item of weight $B$ must occupy one equal-load group alone; the other two groups then partition the doubled source weights.

If a source item exceeds $B/2$, the source answer is immediately no. Such an instance can be mapped to any fixed no-instance consisting solely of perfect links. We may therefore assume $2w_i\le B$ for every source item. Every augmented item then satisfies $a_i\le B$, whence


$$
Q_0\le B\sum_i a_i=3B^2.
\tag{C.5}
$$


**Lemma C3 (separated data objective).** Let $K>W$ be an integer and set $x_i=1-a_i/K$. For a three-group assignment with loads $s_1,s_2,s_3$, let


$$
S_\sigma=A_1A_2+A_1A_3+A_2A_3.
$$


Then


$$
\begin{aligned}
S_\sigma
&=3-\frac{2W}{K}
+\frac{W^2+s_1^2+s_2^2+s_3^2-2Q_0}{2K^2}
+R_\sigma,\\
-\frac{W^3}{2K^3}&\le R_\sigma\le0.
\end{aligned}
\tag{C.6}
$$


Define


$$
C_0=3-\frac{2W}{K}
+\frac{W^2+3B^2-2Q_0}{2K^2},
\qquad
C=C_0+\frac1{2K^2}.
\tag{C.7}
$$


If the source instance is yes, some assignment satisfies $S_\sigma\le C_0$. If the source instance is no and $K\ge2W^3$, every assignment satisfies


$$
S_\sigma\ge C+\frac1{4K^2}.
\tag{C.8}
$$


**Proof.** Bonferroni inequalities give, for each subset $T$,


$$
\begin{aligned}
\prod_{i\in T}(1-a_i/K)
&\ge1-\frac{\sum_{i\in T}a_i}{K}
+\frac{\sum_{i\lt j\in T}a_ia_j}{K^2}\\
&\qquad-\frac{\sum_{i\lt j\lt \ell\in T}a_ia_ja_\ell}{K^3},\\
\prod_{i\in T}(1-a_i/K)
&\le1-\frac{\sum_{i\in T}a_i}{K}
+\frac{\sum_{i\lt j\in T}a_ia_j}{K^2}.
\end{aligned}
$$


Apply these bounds to the three group complements. Their total linear load is $2W$. The quadratic identity follows from


$$
\sum_{j=1}^3(W-s_j)^2=W^2+\sum_{j=1}^3s_j^2
$$


and the fact that each $a_i^2$ occurs in exactly two complements. Each complementary cubic sum is at most $W^3/6$, so the sum of the three remainder bounds is $W^3/(2K^3)$. This proves (C.6).

In a yes-instance, equal loads give $S_\sigma\le C_0$. In a no-instance, the integral deviations $s_j-B$ sum to zero and are not all zero. At least one is positive and at least one is negative, so


$$
\sum_{j=1}^3s_j^2
=3B^2+\sum_{j=1}^3(s_j-B)^2
\ge3B^2+2.
$$


Consequently, if $K\ge2W^3$,


$$
S_\sigma
\ge C_0+\frac1{K^2}-\frac{W^3}{2K^3}
\ge C_0+\frac{3}{4K^2}
=C+\frac1{4K^2}.
$$


This proves (C.8). $\square$

The encoding uses the rational factors $1-a_i/K$; it does not represent a weight $a_i$ by an integer power whose explicit representation could have exponential length. The intermediate threshold $C$ will be absorbed into the calibration factors and is not supplied to the output decision problem.

## C.4. Rational calibration of the physical threshold

Fix the rational $\eta\in(0,1/2)$ in Theorem C1. Choose


$$
m=\max\left\{2,\left\lceil\frac1{2\eta}\right\rceil\right\},
\qquad
\alpha=1-\frac1m,
\qquad
\beta=1-\frac1{4m},
$$



$$
\delta=\alpha^{2m-1}(1-\beta)^2
=\frac{\alpha^{2m-1}}{16m^2}>0.
\tag{C.9}
$$


These quantities are fixed constants for the restricted decision problem. Set


$$
K=2W^3+4mW+\left\lceil\frac{4W}{\delta}\right\rceil+1.
\tag{C.10}
$$


This integer has polynomial bit length in the source input. It satisfies


$$
K\ge2W^3,
\qquad K>4mW,
\qquad \frac{2W}{K}\lt \frac\delta2.
\tag{C.11}
$$


**Lemma C4 (certified rational threshold calibration).** With $C$ as in (C.7), one can compute in polynomial time a rational $z\in[\alpha,\beta]$ such that


$$
1-\frac{\alpha^{2m}}{8K^2}
\le Cz^{2m}\le1.
\tag{C.12}
$$


The numerator and denominator of $z$ have polynomial binary length.

**Proof.** By (C.5), the quadratic correction to $C_0$ in (C.7) is nonnegative. Since $K>4W$, this gives $C>5/2$. For the upper bound,


$$
C\le3-\frac{2W}{K}
+\frac{2W^2/3+1/2}{K^2}\lt 3,
$$


using $W=3B\ge3$ and $K>4W$. Thus


$$
\frac52\lt C\lt 3.
\tag{C.13}
$$


Furthermore,


$$
\alpha^{-m}
=\left(1+\frac1{m-1}\right)^m
\ge1+\frac{m}{m-1}>2,
$$


so $\alpha^{2m}\lt 1/4$. Bernoulli's inequality gives $\beta^{2m}\ge1/2$. Hence


$$
C\alpha^{2m}\lt 1\lt C\beta^{2m}.
$$


Perform exact rational bisection on $[\alpha,\beta]$ for the increasing polynomial $Cu^{2m}$. Maintain lower and upper endpoints $z,v$ satisfying


$$
Cz^{2m}\le1\le Cv^{2m}.
$$


Stop when


$$
v-z\le\frac{\alpha^{2m}}{48mK^2}.
\tag{C.14}
$$


If a midpoint gives equality, it can itself be used as $z$. For $0\le z\le v\le1$, the factorization


$$
v^{2m}-z^{2m}
=(v-z)\sum_{j=0}^{2m-1}v^{2m-1-j}z^j
\le2m(v-z)
$$


and $C\lt 3$ imply


$$
1-Cz^{2m}
\le C(v^{2m}-z^{2m})
\le6m(v-z)
\le\frac{\alpha^{2m}}{8K^2}.
$$


This proves (C.12). For fixed $m$, the bisection requires $O(\log K)$ iterations. Its endpoints gain at most a constant number of bits per iteration, and every comparison uses rational arithmetic and a power of the fixed degree $2m$. The resulting computation and output representation therefore have polynomial bit complexity. No irrational arithmetic or numerical oracle is required. $\square$

## C.5. Proof of Theorem C1

Given a nontrivial source instance, output the $r+1$ data links with fidelities $(1+x_i)/2$, together with $3m$ anchor links of common fidelity $(1+z)/2$, where $z$ is supplied by Lemma C4. The output has $N=r+1+3m$ links. Every anchor fidelity satisfies


$$
\frac{1+z}{2}\ge\frac{1+\alpha}{2}
=1-\frac1{2m}\ge1-\eta.
$$


Every data fidelity satisfies


$$
\frac{1+x_i}{2}
=1-\frac{a_i}{2K}
\ge1-\frac{W}{2K}
>1-\frac1{8m}
\ge1-\eta.
$$


Also,


$$
z^{2m-1}(1-z)^2
\ge\alpha^{2m-1}(1-\beta)^2
=\delta>\frac{2W}{K}.
$$


Lemma C2 forces exactly $m$ anchors in each group at every global minimum. Writing $f'$ for the output list, we obtain


$$
4L(f')-1=z^{2m}\min_\sigma S_\sigma.
\tag{C.15}
$$


If the source instance is yes, Lemma C3 and (C.12) give


$$
\begin{aligned}
4L(f')-1
&\le z^{2m}C_0\\
&=z^{2m}C-\frac{z^{2m}}{2K^2}\\
&\le1-\frac{\alpha^{2m}}{2K^2}.
\end{aligned}
$$


If the source instance is no, the same results give


$$
\begin{aligned}
4L(f')-1
&\ge z^{2m}\left(C+\frac1{4K^2}\right)\\
&\ge1-\frac{\alpha^{2m}}{8K^2}
+\frac{\alpha^{2m}}{4K^2}\\
&=1+\frac{\alpha^{2m}}{8K^2}.
\end{aligned}
$$


Define the explicit rational separation


$$
\gamma=\frac{\alpha^{2m}}{32K^2}>0.
$$


The two cases satisfy


$$
\begin{aligned}
\text{PARTITION yes}&\quad\Longrightarrow\quad
L(f')\le\frac12-4\gamma,\\
\text{PARTITION no}&\quad\Longrightarrow\quad
L(f')\ge\frac12+\gamma.
\end{aligned}
\tag{C.16}
$$


The output fidelities, including all anchors, have polynomial encoded length. Equations (C.10) and (C.14) give polynomial-time constructions of $K$ and $z$, and the number $3m$ of anchors is fixed for the prescribed $\eta$. This proves NP-hardness with the fixed threshold $1/2$ and the stated local-fidelity restriction.

For membership in NP, an assignment of one of three error labels to each link is a certificate. The rational products in $Q_\sigma$ and their comparison with $1/2$ have polynomial bit complexity. The exact lower-fidelity formula shows that such a certificate exists precisely when $L\le1/2$.

Finally, the minimum-negativity identity gives


$$
\min\mathcal N(\rho_{\mathrm{out}})=\max\{0,L(f)-1/2\}.
$$


When $L\le1/2$, a minimizing three-axis Bell-diagonal assignment yields a separable output. When $L>1/2$, every compatible input yields an entangled output. Thus universal entanglement certification is the complementary coNP-complete problem. $\square$

**Remark (three anchors suffice without an arbitrarily high fidelity floor).** The basic fixed-threshold reduction can use exactly three anchors, with $m=1$ and the fixed bracket $1/2\le z\le2/3$. The nonbalanced penalty is then at least


$$
z(1-z)^2\ge\frac1{18}.
$$


Taking $K$ sufficiently large forces one anchor per group, and rational bisection calibrates the factor $z^2$ as above. The construction with $m\ge2$ provides an explicit uniform bracket and accommodates every prescribed individual-fidelity floor below one.

## C.6. Finite precision and calibration uncertainty

The construction in (C.16) crosses the physical boundary: its yes-instances admit a separable output, whereas its no-instances guarantee entanglement for all compatible inputs. This differs from the preceding variable-threshold reduction, whose near-perfect instances all remained within the entangled region.

The distinction does not remove the precision qualification. The integer $W$ can be exponentially large in the binary length of the source PARTITION instance. Accordingly, the separation $\gamma$ in (C.16) can be exponentially small. Neither an inverse-polynomial-gap hardness result nor a contradiction to the previously established FPTAS follows.

**Corollary C5 (a promised gap is efficiently certifiable).** Under the promise $|L(f)-1/2|\ge g>0$, the side of the physical threshold can be decided in time polynomial in the input bit length and $1/g$.

**Proof.** Run the preceding certified approximation algorithm until its interval $[B_\varepsilon,C_\varepsilon]$ containing $L$ has width less than $g$. The entire interval must then lie strictly on the same side of $1/2$ as $L$. The algorithm runs in time polynomial in the input length and the reciprocal requested accuracy. For example, its width guarantee $C_\varepsilon-B_\varepsilon\le\varepsilon/4$ suffices with $\varepsilon=\min\{1,2g\}$. $\square$

**Corollary C6 (monotone calibration and a uniform sensitivity bound).** For $f,h\in[1/2,1]^N$, the function $L$ is nondecreasing in every coordinate and satisfies


$$
|L(f)-L(h)|\le\sum_{i=1}^N|f_i-h_i|.
\tag{C.17}
$$


Consequently, for independently specified calibration intervals, the worst guaranteed fidelity is obtained by setting every link fidelity to its lower endpoint. A total absolute calibration uncertainty at most $e$ can change $L$ by at most $e$.

**Proof.** In a fixed-assignment objective $Q_\sigma$, each $x_i$ occurs in two of the three pair products. Holding the other variables fixed, its coefficient is nonnegative and at most $1/2$. Since $x_i=2f_i-1$, the coefficient of $f_i$ is between zero and one. Thus every $Q_\sigma$ is coordinatewise nondecreasing and has the common bound


$$
|Q_\sigma(f)-Q_\sigma(h)|\le\sum_i|f_i-h_i|.
$$


Taking a minimum over the finite assignments preserves monotonicity and this common Lipschitz bound. $\square$

These conclusions use the actual endpoint formula; they do not presume that a numerical value close to $1/2$ already constitutes a certificate. The approximation interval is inconclusive until it excludes the threshold.

## C.7. A tractable bounded-heterogeneity class

**Corollary C7 (fixed number of fidelity types).** If a chain has at most $d$ distinct fidelity values and $d$ is fixed, its exact lower fidelity and its side of the threshold $1/2$ can be computed in polynomial bit complexity.

**Proof.** Let the $\ell$th distinct value occur $n_\ell$ times. An assignment is determined, as far as its objective is concerned, by how many copies of each value enter groups 1 and 2; the count in group 3 is then determined. There are at most $(n_\ell+1)^2$ choices for that value, and at most


$$
\prod_{\ell=1}^d(n_\ell+1)^2\le(N+1)^{2d}
$$


combined count states. Evaluate each state's three rational products and compare the resulting objectives exactly. Powers have exponents at most $N$, so their binary representations and comparisons have polynomial length in the original input. For fixed $d$, the number of states is also polynomial. $\square$

This is a direct count-enumeration consequence, not a new general approximation method. It distinguishes standardized chains with finitely many fidelity types from the unrestricted heterogeneous family used in Theorem C1.

## C.8. Scope of the computational conclusion

Theorem C1 concerns exact passive certification from local scalar fidelities. It establishes a physical-threshold complexity boundary in the stated independent-input model. It does not establish hardness of arbitrary quantum control: when the ideal fidelity-preserving Clifford twirls considered earlier are available without a resource constraint, their separate minimax guarantee still has a simple closed form.

The reduction uses the classical PARTITION problem, Bonferroni estimates and rational bisection. Its additional device is the balanced anchor construction: a strictly positive anchor-allocation gap enforces a common multiplicative calibration, while polynomial-length rational data retain the encoded combinatorial distinction. Claims about correlated inputs, noisy swaps, postselection, rates or broader local-operation classes require separate statements.

# Part D. What complete pairwise calibration can guarantee

## D.1 Two information sets and the permitted controls

The preceding independent-link model is an assumption about preparation. It is stronger than knowing every one- and two-link reduced density matrix. This part changes that assumption explicitly; it does not apply the product formula to a correlated state.

Let $n\ge2$, let $P=\Phi_0$ be the target two-qubit Bell projector, and set $Q=I-P$, $\tau_0=P$, $\tau_1=Q/3$, and


$$
\omega_p=(1-p)P+p\tau_1,\qquad 0\le p\le\frac12.
$$


There are two calibration classes of density matrices on the $n$ disjoint link pairs. The scalar class $\mathcal C^{\rm sc}_{n,p}$ requires


$$
\operatorname{tr}(\rho Q_i)=p,\qquad
\operatorname{tr}(\rho Q_iQ_j)=p^2\quad(i\ne j).
$$


Here $Q_i$ acts on the $i$th pair, so the second observation is the joint probability that both link Bell tests fail. The stronger class $\mathcal C^{\rm full}_{n,p}$ requires


$$
\rho_i=\omega_p,\qquad \rho_{ij}=\omega_p\otimes\omega_p\quad(i\ne j).
$$


Consequently $\mathcal C^{\rm full}_{n,p}\subseteq\mathcal C^{\rm sc}_{n,p}$. Neither class assumes independent preparation. The full class specifies every observable on every pair of links, not just pairwise scalar covariance. Arbitrary higher-order classical or quantum correlations are allowed.

The control class $\mathfrak U$ consists of all joint random distributions of local bilateral Clifford conjugations $U_i\otimes\overline{U_i}$. The input is fixed before the control seed is drawn. After the controls we perform the same ideal corrected Bell swaps and average all measurement and control outcomes. This includes independent full twirls but excludes filtering, postselection, distillation, added entanglement and arbitrary LOCC.

For a calibration class $\mathcal C$, define


$$
V_F(\mathcal C)=\sup_{\Pi\in\mathfrak U}\inf_{\rho\in\mathcal C}
 F(\mathcal S(\Pi(\rho))),
$$



$$
V_{\mathcal N}(\mathcal C)=\sup_{\Pi\in\mathfrak U}\inf_{\rho\in\mathcal C}
 \mathcal N(\mathcal S(\Pi(\rho))),
$$


where $\mathcal S$ is the corrected swapping channel and $\mathcal N$ is two-qubit negativity. Put


$$
g_k=\frac{1+3(-1/3)^k}{4},\qquad
v_{n,p}=1-np+(n-1+g_n)p^2.
$$


## D.2 A finite-size saddle point for both information sets

**Theorem D1 (pairwise-calibrated control value).** If


$$
0\le p\le\min\left\{\frac12,\frac1{n-1}\right\},
$$


then both information sets have the same exact values:


$$
V_F(\mathcal C^{\rm sc}_{n,p})
=V_F(\mathcal C^{\rm full}_{n,p})=v_{n,p},
$$



$$
V_{\mathcal N}(\mathcal C^{\rm sc}_{n,p})
=V_{\mathcal N}(\mathcal C^{\rm full}_{n,p})
=\max\{0,v_{n,p}-1/2\}.
$$


Independent full bilateral twirling attains the lower guarantees. A single explicitly specified state in the stronger class is invariant under every permitted control and attains the adversarial upper bounds. Thus full pair-state information offers no improvement over the two scalar Bell-test moments for this particular robust objective and control class.

**Proof.** We first establish the lower bound for the larger scalar class. The standard two-qubit isotropic twirl is the linear map


$$
\mathcal T(X)=\operatorname{tr}(PX)P+\operatorname{tr}(QX)\frac Q3.
$$


It can be implemented by bilateral Pauli dephasing in the Bell basis followed by a uniform cyclic permutation of the three nonzero Bell labels. Both stages are bilateral Clifford operations preserving $P$. This is an established twirling operation; no new physical twirl construction is claimed [1,9].

For an arbitrary globally correlated $\rho$, linearity of the tensor-product map gives


$$
\mathcal T^{\otimes n}(\rho)
=\sum_{e\in\{0,1\}^n}w(e)\bigotimes_{i=1}^n\tau_{e_i},
$$



$$
w(e)=\operatorname{tr}\!\left[\rho\bigotimes_{i=1}^n
 \begin{cases}P,&e_i=0,\\Q,&e_i=1.\end{cases}\right].
$$


The projectors in this joint measurement are positive, orthogonal and sum to identity. Hence $w$ is a probability distribution. The scalar calibration implies


$$
\mathbb E e_i=p,\qquad \mathbb E e_ie_j=p^2\quad(i\ne j).
$$


Writing $K=\sum_i e_i$, we have


$$
\mathbb E K=np,\qquad \mathbb E K(K-1)=n(n-1)p^2.\tag{D1}
$$


Conditional on an occupancy pattern with $K=k$, each erroneous Bell label is independent uniform on the three nonzero elements of $\mathbb F_2^2$. Every nontrivial character has expectation $-1/3$ on that distribution. Character inversion therefore gives return probability $g_k$. The output conditional on $K=k$ is isotropic, so the complete averaged output is isotropic with fidelity $\mathbb E g_K$.

For an exact lower certificate, define


$$
a_n=\frac{n-1+g_n}{n(n-1)},\qquad
q_n(k)=1-k+a_nk(k-1).
$$


At $k=0,1,n$ this polynomial equals $g_k$. At every intermediate integer $2\le k\le n-1$,


$$
q_n(k)=(k-1)(a_nk-1)\le0\le g_k,
$$


because $a_nk\le(n-1+g_n)/n\le1$. Consequently (D1) yields


$$
F=\mathbb E g_K\ge\mathbb E q_n(K)
=1-np+(n-1+g_n)p^2=v_{n,p}.\tag{D2}
$$


For the matching state, use


$$
\begin{aligned}
\rho_*={}&(1-np+(n-1)p^2)P^{\otimes n}\\
&+p(1-p)\sum_{i=1}^n
 P^{\otimes(i-1)}\otimes\tau_1\otimes P^{\otimes(n-i)}\\
&+p^2\tau_1^{\otimes n}.
\end{aligned}\tag{D3}
$$


The occupancy probabilities in (D3) are the classical pairwise-independent construction of Ramachandra and Natarajan [8, Eq. (4.13), with $q=p$]. We reuse that construction; it is not a new probability law. The additional argument here concerns its Bell-return objective, exact control invariance and quantum calibration consequences.

The first coefficient is $(1-p)(1-(n-1)p)\ge0$, and all coefficients sum to one. A fixed link is erroneous with probability $p(1-p)+p^2=p$. A fixed pair is jointly erroneous only in the all-error term, of probability $p^2$. The other three pair-occupancy probabilities are $(1-p)^2,p(1-p),p(1-p)$. The conditional pair states factorize, so $\rho_*\in\mathcal C^{\rm full}_{n,p}$ exactly.

Both $P$ and $\tau_1$ are invariant under every bilateral $U\otimes\overline U$. Thus (D3) is invariant under every product control and every joint random mixture of these controls. Its corrected output is isotropic with


$$
F=(1-np+(n-1)p^2)g_0+np(1-p)g_1+p^2g_n=v_{n,p}.
$$


This upper bound against all controls for the smaller information class matches (D2) for the larger class, proving both fidelity identities by inclusion. The general witness inequality $\mathcal N\ge\max\{0,F-1/2\}$ and its equality for isotropic states prove both negativity identities using the same strategy and adversary. $\square$

**Equality after full twirling.** For $n\ge3$, the polynomial minorant is strictly below $g_k$ at every $2\le k\le n-1$. Every fidelity minimizer after full twirling must therefore have $K\in\{0,1,n\}$. The pair moments force mass $p^2$ on the all-one pattern, and each first moment then forces mass $p(1-p)$ on its singleton. Thus the fully twirled minimizing state is uniquely (D3). This does not claim uniqueness of an original untwirled state.

## D.3 The entanglement threshold on the full local-fidelity range

**Corollary D2.** For either calibration class and every $0\le p\le1/2$, the specified controls guarantee an entangled averaged output if and only if


$$
p\lt p_{\rm crit}(n):=
\frac1{n+\sqrt{n^2-2(n-1+g_n)}}.\tag{D4}
$$


At equality a compatible output is separable. The scaled threshold satisfies $np_{\rm crit}(n)\to1/2$.

**Proof.** In the domain of Theorem D1, $v_{n,p}$ decreases strictly. For $n\ge3$, its derivative at the upper endpoint $1/(n-1)$ is at most $-n+2+2g_n/(n-1)\lt 0$; the $n=2$ domain ends at $1/2$, where its derivative is $-2/3\lt 0$. The equation $v_{n,p}=1/2$ has the smaller root (D4), obtained by rationalizing the quadratic formula. It lies inside the domain: $v_{n,0}=1$, while $v_{2,1/2}=1/3$ and $v_{n,1/(n-1)}=g_n/(n-1)^2\lt 1/2$ for $n\ge3$.

It remains to exclude a guarantee beyond this domain. This additional region occurs only for $n\ge4$. If $p>1/(n-1)$, the independent state $\omega_p^{\otimes n}$ belongs to the stronger class and is invariant under every allowed control. Its output fidelity is


$$
W_n(p)=\frac{1+3(1-4p/3)^n}{4}\lt \frac12,
$$


because


$$
(1-4p/3)^n\le
\left(1-\frac4{3(n-1)}\right)^n
\le\exp\left(-\frac{4n}{3(n-1)}\right)
\lt e^{-4/3}\lt \frac13.
$$


The last strict inequality follows, for example, from $e^{4/3}>1+4/3+(4/3)^2/2=29/9>3$. The output is isotropic and separable. This establishes the threshold on the full interval without extending the exact fidelity formula (D2) beyond its proved domain. The limit in (D4) is direct. $\square$

## D.4 A separation undetectable by complete pairwise tomography

**Corollary D3.** For every integer $n\ge3$, set $p_n=2/(3n)$. There are two states with identical one- and two-link reduced density matrices, each local link having fidelity $1-2/(3n)$, such that one gives an entangled averaged output and the other gives a separable averaged output that no control in $\mathfrak U$ can change.

**Proof.** Compare $\omega_{p_n}^{\otimes n}$ and (D3). Their one- and two-link density matrices are exactly the same. The first yields


$$
W_n=\frac{1+3(1-8/(9n))^n}{4}>\frac12,
$$


while the second yields


$$
v_{n,p_n}=\frac13+\frac{4(n-1+g_n)}{9n^2}\lt \frac12.
$$


For the first inequality, $(1-a/n)^n$ increases with $n>a$. Indeed the derivative of $n\log(1-a/n)$ is $\log(1-u)+u/(1-u)>0$ for $u=a/n\in(0,1)$, as follows by differentiating the latter expression in $u$ from its value zero at $u=0$. At $n=3$, $(19/27)^3=6859/19683>1/3$. For the second inequality use $g_n\le1/3$ for $n\ge2$ and $8(n-2/3)\lt 3n^2$ for $n\ge3$. Both outputs are isotropic; Theorem D1 gives control invariance of the second. $\square$

The distinction persists with growing chains and increasing local quality:


$$
W_n\longrightarrow\frac{1+3e^{-8/9}}4>\frac12,
\qquad v_{n,p_n}\longrightarrow\frac13.
$$


More generally, at $p=c/n$ with fixed $0\lt c\lt 1$, the two fidelities tend to $[1+3e^{-4c/3}]/4$ and $1-c$. Their limiting entanglement thresholds are $c=(3/4)\log3$ and $c=1/2$. The first is a product-preparation threshold; the second is the robust threshold when only the stated pairwise data are known.

Pairwise independence failing to imply joint independence is an old fact, and low-order quantum marginal ambiguity and correlated-noise effects have extensive precedents [10-13]. The task-specific result is the exact finite-size controlled value and its calibration interpretation. It does not contradict efficient Pauli-channel learning under additional bounded-locality Markov-field assumptions [13,14], and it makes no claim about optimal LOCC, network throughput or secret-key capacity.

# Part E. Exact calibration-order hierarchy and heterogeneous universality

## E.1. Model and exact statement

Retain Part D's $P=\Phi_0$, $\tau_0=P$, $\tau_1=(I-P)/3$, $\omega_p=(1-p)\tau_0+p\tau_1$, ideal corrected and outcome-averaged swaps, and arbitrary jointly randomized local bilateral Clifford controls, with the input fixed before the control seed.

For $1\le r\le n$, define the scalar calibration class by


$$
\operatorname{tr}(\rho\prod_{i\in S}Q_i)=p^{|S|}\quad(1\le |S|\le r),
$$


and the full calibration class by $\rho_S=\omega_p^{\otimes |S|}$ for every $|S|\le r$. The latter is contained in the former. Arbitrary higher-order correlations are permitted.

Put $t=-1/3$, $s=1-t=4/3$, and


$$
B_m(k)=\sum_{j=0}^{m}(-s)^j\binom{k}{j},\qquad S_m(n,p)=\sum_{j=0}^{m}(-s)^j\binom{n}{j}p^j,
$$


where binomial coefficients vanish when $j>k$. For $0\le p\le1/n$, define


$$
M_{n,r}(p)=\begin{cases}
S_r(n,p),&r\text{ odd},\\
S_{r-1}(n,p)+p^r\{t^n-B_{r-1}(n)\},&r\text{ even}.
\end{cases}
$$


**Theorem E1 (exact finite-size calibration hierarchy).** For both scalar and full calibration classes, the exact robust fidelity and negativity values are


$$
V_F=\frac{1+3M_{n,r}(p)}4,\qquad V_{\mathcal N}=\max\{0,V_F-1/2\}.
$$


Independent full twirling achieves both lower guarantees. A single explicitly specified state in the stronger full class is invariant under every permitted control and achieves both upper bounds. The result covers every finite $n$, every $r\le n$, and the whole interval $np\le1$. It is not restricted to the homogeneous independent-input class of Parts A–C.

**Aggregate-data strengthening.** The same exact values hold for the still larger class that specifies only the $r$ aggregate count moments


$$
\operatorname{tr}\!\left[\rho\binom{\sum_iQ_i}{j}\right]=\binom njp^j,\qquad1\le j\le r,
$$


where the polynomial of the commuting projector sum is defined by its integer spectrum. Individual subset moments or full reduced states are unnecessary for this objective. The lower certificate uses only these aggregate moments and the matching state lies in the strongest full class, so inclusion proves all three equalities. This information equivalence is a statement about exact data, not the number of preparations required to estimate it.

For odd $r$, the attaining count distribution has support $0,\ldots,r$. For even $r$, it has support $0,\ldots,r-1,n$. In the scalar and full classes, which fix every required subset moment, the fully twirled fidelity-minimizing state is unique (not necessarily the original untwirled state). In the weaker aggregate class only the fidelity-minimizing count law is unique; different allocations of that count among link subsets may give different minimizing states. This is not a uniqueness statement for negativity minimizers when its value is zero.

## E.2. A signed-binomial polynomial certificate

The following proof is self-contained. It is a finite scalar certificate for the particular negative character $t=-1/3$; it must not be presented as a new discovery of inclusion–exclusion or of general finite moment duality.

**Lemma E2 (alternating inequalities beyond the nonnegative interval).** For every integer $k\ge r\ge1$ and $0\le s\le2$,


$$
(-1)^r\left[(1-s)^k-\sum_{j\lt r}(-s)^j\binom{k}{j}\right]\ge0.
$$


For $s=4/3$ the inequality is strict. Taylor's integral remainder is


$$
(1-s)^k-B_{r-1}(k)=(-1)^r r\binom{k}{r}\int_0^s(s-u)^{r-1}(1-u)^{k-r}\,du. \tag{E.1}
$$


For $s\le1$, positivity is immediate. For $1\lt s\le2$, if $k-r$ is even the integrand is nonnegative. If $k-r$ is odd, split the positive part at $2-s$ and pair $u=v$ with $u=2-v$ for $v\in[2-s,1]$. The paired integrand is


$$
[(s-v)^{r-1}-(s-2+v)^{r-1}](1-v)^{k-r}\ge0.
$$


The remaining integral on $[0,2-s]$ is nonnegative; for $s=4/3$ it is positive. This proves the lemma, including $r=1$.

**Lemma E3 (normalized remainder monotonicity).** For even $r\ge2$ and $k\ge r$, set


$$
R_r(k)=\frac{t^k-B_{r-1}(k)}{\binom{k}{r}}.
$$


Then $R_r(k)>R_r(k+1)>0$. Equation (E.1) gives positivity and


$$
R_r(k)-R_r(k+1)=r\int_0^{4/3}u(4/3-u)^{r-1}(1-u)^{k-r}\,du.\tag{E.2}
$$


When $k-r$ is odd, the same reflection pairs the weights


$$
v(4/3-v)^{r-1}\quad\text{and}\quad(2-v)(v-2/3)^{r-1},\qquad 2/3\le v\le1.
$$


Write $A=4/3-v$ and $B=v-2/3$. We have $A\ge B\ge0$ and


$$
vA-(2-v)B=\frac43(1-v)\ge0.
$$


Since $r-1\ge1$, multiplication by the remaining powers proves $vA^{r-1}\ge(2-v)B^{r-1}$. The unpaired interval $(0,2/3)$ contributes strictly positively. For even $k-r$ positivity is immediate.

For odd $r$, Lemma E2 with index $r+1$ says that $B_r(k)\le t^k$ for all $k$, with equality exactly at $k\le r$. For even $r$, define


$$
q_{n,r}(k)=B_{r-1}(k)+R_r(n)\binom{k}{r}.
$$


It equals $t^k$ at $k=0,\ldots,r-1,n$ and is strictly smaller at $r\le k\lt n$, by Lemma E3. Thus these are global minorants on the entire integer count interval, not merely local interpolants.

## E.3. Attaining count laws and attribution

For odd $r$, set


$$
w_k=\binom nk p^k\sum_{\ell=0}^{r-k}(-1)^\ell\binom{n-k}{\ell}p^\ell\quad(0\le k\le r),\qquad w_k=0\ (k>r).\tag{E.3}
$$


For even $r$, set


$$
w_n=p^r,\qquad w_k=\sum_{j=k}^{r-1}(-1)^{j-k}\binom jk\binom nj(p^j-p^r)\quad(0\le k\lt r),\tag{E.4}
$$


and $w_k=0$ for $r\le k\lt n$. In (E.4), when $r=n$, the formula means precisely the binomial distribution.

Both are standard finite inclusion–exclusion / truncated-moment constructions. In particular, (E.4) is the count-mass version of Berend, Ernst, Kontorovich and Kumar (2026) [BEKK26], Theorem 2.2, Eq. (10), which gives the per-pattern mass


$$
v_k=(1-p)p^k B(n-k-1,r-k-1,p),\quad k\lt r,\qquad v_n=p^r,
$$


with $B(N,m,p)=\sum_{j=0}^m(-p)^j\binom Nj$. Their admissible range $p\le1/(n-r+1)$ is stronger than the sufficient domain $np\le1$ used here. The distribution itself and its general extremal-moment provenance are not novel claims of this continuation. The odd law (E.3) is the familiar finite Bonferroni law; related boundary laws appear in the same paper, Theorem 2.3, Eq. (12), after complementing bits where applicable.

For completeness, positivity in the stated range can be checked directly. In (E.3), the magnitudes of successive terms in the bracket have ratio $(n-k-\ell)p/(\ell+1)\le np\le1$. Every initial alternating sum is nonnegative by pairing adjacent positive and negative terms. For (E.4), put $N=n-k$, $m=r-1-k$ and use


$$
\frac{w_k}{\binom nk p^k}=\sum_{\ell=0}^{m}(-1)^\ell\binom N\ell p^\ell-(-1)^m\binom{N-1}m p^{m+1}.\tag{E.5}
$$


If $m$ is odd, the alternating sum is nonnegative and the correction is positive. If $m$ is even, pair all terms before the last, and the final difference is


$$
\binom Nm p^m\left(1-p\frac{N-m}{N}\right)\ge0.
$$


The case $p=0$ is interpreted directly as mass one at zero.

For either law, finite binomial inversion gives


$$
\sum_{k=j}^n\binom kjw_k=\binom njp^j\qquad(0\le j\le r).\tag{E.6}
$$


The $j=0$ equality proves normalization. To see the inversion without assuming it, substitute (E.3) and use


$$
\binom nk\binom kj\binom{n-k}{\ell}=\binom nj\binom{n-j}{k-j}\binom{n-k}{\ell}
$$


and $\sum_{h=0}^{a}(-1)^h\binom ah=\mathbf1_{a=0}$. The analogous calculation in (E.4) gives $\binom nj(p^j-p^r)$ from the low-support component and $\binom njp^r$ from the atom at $n$ for $j\lt r$; for $j=r$ only the atom at $n$ contributes.

Condition on $K=k$ and choose its occupied subset uniformly among the $\binom nk$ subsets. Then (E.6) says that all inclusion moments on at most $r$ distinct coordinates equal $p^{|S|}$. Inclusion–exclusion recovers the entire Bernoulli product law on each such coordinate set. The quantum state


$$
\rho_w=\sum_{e\in\{0,1\}^n}\frac{w_{|e|}}{\binom n{|e|}}\bigotimes_i\tau_{e_i}\tag{E.7}
$$


therefore belongs to the full calibration class and is invariant under every allowed control.

## E.4. Proof of Theorem E1 and uniqueness

The tensor-product full twirl maps every state in the scalar class to an occupancy mixture with the moment constraints (E.6). Its corrected swapped output is isotropic with fidelity $(1+3\mathbb E t^K)/4$, exactly as proved in baseline Part D. For odd $r$, the minorant $B_r$ yields $\mathbb E t^K\ge S_r(n,p)$. For even $r$, $q_{n,r}$ yields


$$
\mathbb E t^K\ge S_{r-1}(n,p)+R_r(n)\binom nr p^r=M_{n,r}(p).
$$


The constructed laws are supported on the contact sets and hence attain equality. Their control invariance proves the matching upper bound for every randomized bilateral Clifford strategy in the stronger class. Inclusion of classes gives the same exact value for both information sets. The witness inequality $\mathcal N\ge\max\{0,F-1/2\}$ and equality for isotropic states give the exact negativity statement.

Strictness of the minorants forces any fidelity-minimizing fully twirled state to have its count in the corresponding contact set. In the scalar and full classes, every $r$-fold failure moment in the even case forces the all-one atom to have mass $p^r$; lower inclusion moments then uniquely determine every pattern of size below $r$. In the odd case, support at most $r$ together with the subset moments uniquely determines every pattern by finite inclusion–exclusion. Thus (E.7) is the unique fully twirled fidelity minimizer in those two classes. For the aggregate class the contact-set Vandermonde system uniquely fixes the count law but does not fix its allocation among subsets. No statement here asserts uniqueness of untwirled preimages or of all states attaining zero negativity.

## E.5. Complete entanglement-threshold decision on $0\le p\le1/2$

For $n\ge2$, let $p_{n,r}$ be the unique solution in $(0,1/n)$ of


$$
M_{n,r}(p)=1/3.\tag{E.8}
$$


Then all compatible inputs can be guaranteed entangled by the specified controls if and only if $p\lt p_{n,r}$. At equality the invariant adversary gives a separable output. For $n=1$ the corresponding statement is simply $p\lt 1/2$.

Existence follows because the exact value is one at $p=0$, whereas at $p=1/n$ the independent compatible state gives


$$
\frac{1+3(1-4/(3n))^n}4\lt \frac12.
$$


The last inequality follows from $(1-4/(3n))^n\le e^{-4/3}\lt 1/3$; all larger $p\le1/2$ likewise admit an independent separable output. Thus no exact fidelity formula beyond $np\le1$ is needed for the global entanglement decision.

For uniqueness and the threshold direction, take $0\le p_1\lt p_2\le1/n$, and apply independently to each link a symmetric Pauli noise with transfer factor


$$
\alpha=\frac{1-4p_2/3}{1-4p_1/3}\in(0,1).
$$


This local quantum channel maps every full $r$-calibrated invariant input for $p_1$ into a full $r$-calibrated invariant input for $p_2$. Its action multiplies the nontrivial global Bell character by $\alpha^n$, so


$$
V_F(p_2)\le\frac14+\alpha^n\{V_F(p_1)-1/4\}.\tag{E.9}
$$


This is an adversarial feasibility construction, not an enlargement of the allowed controller. If $V_F(p_1)\ge1/2$, (E.9) is strictly below $V_F(p_1)$; once $V_F(p_1)\le1/2$, (E.9) remains below $1/2$. Continuity of the explicit formula proves uniqueness and the asserted dichotomy.

## E.6. Sparse-chain hierarchy, parity plateaux and factorial convergence

Fix $r$ and $0\le c\le1$, and let $p=c/n$. Let $d(r)$ be the largest odd integer not exceeding $r$, and write


$$
T_d(-x)=\sum_{j=0}^d\frac{(-x)^j}{j!}.
$$


Then, uniformly for $c\in[0,1]$,


$$
M_{n,r}(c/n)\longrightarrow T_{d(r)}(-4c/3),\qquad n\to\infty.\tag{E.10}
$$


For odd $r$, this is the finite binomial-to-power limit. For even $r$, the correction $p^r(t^n-B_{r-1}(n))$ is $O_r(1/n)$ uniformly, so it has the same limit as the preceding odd order. Uniformity also follows directly from these finite polynomials. No simultaneous growing-$r$ limit is claimed in (E.10).

Define $c_r$ as the unique root in $(0,1)$ of $T_{d(r)}(-4c/3)=1/3$. Then $np_{n,r}\to c_r$, by uniform convergence and strict monotonicity around the root. The even partial sums in the derivative are strictly positive on $0\le4c/3\le4/3$, so the limiting polynomial is strictly decreasing.

In particular,


$$
c_1=c_2=\frac12,\qquad c_3=c_4=\frac34,
$$



$$
c_5=c_6\approx0.8193877000428791592,\quad c_7=c_8\approx0.8238539243569946481.
$$


The decimal values are illustrations, not certificates. The roots themselves and the first two values are exact statements.

Let $c_*=(3/4)\log3$ and $x_* =\log3$. Along odd $d\to\infty$,


$$
c_*-c_r\sim\frac94\frac{x_*^{d+1}}{(d+1)!},\qquad d=d(r).\tag{E.11}
$$


To prove this, the positive exponential Taylor remainder is


$$
e^{-x_*}-T_d(-x_*)=\frac1{d!}\int_0^{x_*}e^{-u}(x_*-u)^d\,du
\sim\frac{x_*^{d+1}}{(d+1)!}.
$$


After setting $u=x_*v/(d+1)$, or using concentration of the beta density near zero, the asymptotic follows by dominated convergence. The derivative of $T_d(-4c/3)$ converges uniformly near $c_*$ to $-(4/3)e^{-4c_*/3}=-4/9$. The mean value theorem gives (E.11).

At every finite $d$, explicit bounds sufficient for the order law are


$$
\frac14\frac{x_*^{d+1}}{(d+1)!}\le c_*-c_r\le\frac94\frac{x_*^{d+1}}{(d+1)!}.\tag{E.12}
$$


Indeed the remainder is between $e^{-x_*}x_*^{d+1}/(d+1)!$ and $x_*^{d+1}/(d+1)!$, while the derivative magnitude on $[0,c_*]$ is between $4/9$ and $4/3$. The upper derivative bound follows by pairing the alternating terms of the even partial sum; the lower bound follows from the alternating inequality for the exponential.

Consequently, if $r_*(\delta)=\min\{r:c_r>c_*-\delta\}$ is the limiting calibration order needed to certify entanglement at loading $c=c_*-\delta$, then


$$
r_*(\delta)\sim\frac{\log(1/\delta)}{\log\log(1/\delta)},\qquad\delta\downarrow0.\tag{E.13}
$$


This follows from (E.12) and $\log m!=m\log m-m+O(\log m)$. It is an exact necessary-and-sufficient calibration-order law for the stated sparse-chain limiting experiment, with the chain-length limit taken first; it is not a claim that $r$-link density matrices can be learned at no statistical cost.

## E.7. A constant-margin operational improvement over pairwise calibration

At the same setting used by baseline D3, $p=2/(3n)$, every $n\ge3$ satisfies the exact third-order value


$$
V_F^{(r=3)}=1-np+\frac23n(n-1)p^2-\frac8{27}n(n-1)(n-2)p^3
=\frac{395n^2-24n-128}{729n^2}>\frac12.\tag{E.14}
$$


The last inequality is equivalent to $61n^2-48n-256>0$, true at $n=3$ and strictly increasing thereafter. Its limiting negativity is


$$
\lim_{n\to\infty}V_{\mathcal N}^{(r=3)}=\frac{61}{1458}>0.
$$


In contrast, with only the pairwise product-Werner marginals the baseline exact value tends to $1/3$ and its robust negativity is zero. Thus upgrading from complete pairwise to complete triple-link calibration provides a strictly positive, chain-length-independent limiting guarantee even though arbitrary correlations of order above three remain allowed. This is not the shrinking $O(1/n)$ resource advantage of Part B. Statistical observation is a separate question. Part F treats it under the additional source promises stated there.

## E.8. Attribution and comparison

Berend, Ernst, Kontorovich and Kumar [BEKK26, Theorem 2.2, Eq. (10)] provide the even endpoint law used above; their Theorem 2.3 gives related complement laws. Their objective is the all-ones probability. The present objective is the negative-character expectation $\mathbb E(-1/3)^K$, with the global minorants, control-invariant lift and entanglement hierarchy proved above. Móri's generating-function Bonferroni lemma [Mori96, Eq. (5)] has the stated range $0\le z\le1$, which does not directly contain $z=-1/3$. These comparisons identify the inspected results and do not assert absence of every possible earlier negative-argument inequality.

Exchangeability, binomial inversion, finite moment duality, twirling and the attributed extremal count laws are established ingredients. The exact finite rational checks are supplementary to the analytic proofs.

## E.9. Heterogeneous preparations: exact odd levels and uniform even-level collapse

This extension retains the same physical model and controls, but prescribes distinct local failure probabilities $\mathbf p=(p_1,\ldots,p_n)$. Write $p_A=\prod_{i\in A}p_i$, $c=\sum_i p_i$, $p_{\max}=\max_i p_i$, and let $e_j(\mathbf p)=\sum_{|A|=j}p_A$. Scalar calibration specifies each inclusion moment $p_A$ for $|A|\le r$; full calibration specifies the product of the corresponding $\omega_{p_i}$ on each such subset. No independent preparation is assumed.

**Theorem E4 (heterogeneous odd-order exactness).** If $r$ is odd and $c\le1$, the exact robust fidelity in either calibration class is


$$
V_F=\frac14\left[1+3\sum_{j=0}^r(-4/3)^j e_j(\mathbf p)\right],\tag{E.15}
$$


and the exact robust negativity is $\max\{0,V_F-1/2\}$. The statement remains true if only the aggregate moments $\mathbb E\binom Kj=e_j(\mathbf p)$ are prescribed.

To prove this, the lower minorant $B_r(K)$ gives the bound. For each exact occupied subset $S$ with $|S|\le r$, assign probability


$$
\mu(S)=p_S\sum_{\substack{T\subseteq S^c\\|T|\le r-|S|}}(-1)^{|T|}p_T,\qquad \mu(S)=0\quad(|S|>r).\tag{E.16}
$$


For any nonnegative vector of total mass at most one, its elementary symmetric sums satisfy


$$
(j+1)e_{j+1}\le c e_j\le e_j.
$$


The first inequality follows by counting each $(j+1)$-fold product exactly $j+1$ times in $\sum_{|A|=j}p_A\sum_{i\notin A}p_i$. Hence the alternating sum in (E.16) is nonnegative by adjacent pairing. Multivariate finite inclusion–exclusion gives total mass one and $\sum_{S\supseteq A}\mu(S)=p_A$ for every $|A|\le r$. The associated $\tau$-mixture is control invariant, lies in the full class, and is supported on the contact set $K\le r$. This proves all assertions.

**Theorem E5 (heterogeneous even-order plateau with a finite error).** Let $r\ge2$ be even and $0\lt c\lt 1$. If


$$
p_{\max}\le\frac{1-c}{3},
$$


then the exact controlled negative-character value $M(\mathbf p,r)=\inf\mathbb E t^K$ for either the scalar or full calibration class satisfies


$$
0\le M(\mathbf p,r)-\sum_{j=0}^{r-1}(-s)^j e_j(\mathbf p)
\le(1+e^{s c})p_{\max}.\tag{E.17}
$$


The fidelity value is $(1+3M)/4$ and the negativity value is its excess above $1/2$, truncated at zero. The exact equality of scalar and full values follows from the same saddle argument: every feasible occupancy law has a control-invariant $\tau$-mixture lift with the full product marginals, while independent twirling extracts such an occupancy law from every scalar-calibrated input.

For a proof and an explicit adversary, choose any real number


$$
\frac{3}{1-c}\le a\le\frac1{p_{\max}}.
$$


Give a high-count component total weight $a^{-r}$ and, within it, take independent occupancies with probabilities $a p_i$. Add the low-count masses, for $|S|=k\le r-1$,


$$
\nu(S)=p_S\sum_{\substack{T\subseteq S^c\\|T|\le r-1-k}}(-1)^{|T|}p_T(1-a^{k+|T|-r}).\tag{E.18}
$$


The low-count masses are nonnegative. Indeed their bracket is


$$
B_{r-1-k}(\mathbf p_{S^c})-a^{k-r}B_{r-1-k}(a\mathbf p_{S^c}),
$$


where $B_m(\mathbf z)=\sum_{j=0}^m(-1)^j e_j(\mathbf z)$. Adjacent pairing gives $B_m(\mathbf p_{S^c})\ge1-c$, and


$$
|a^{k-r}B_{r-1-k}(a\mathbf p_{S^c})|
\le\frac1a\sum_{j=0}^{r-1-k}e_j(\mathbf p_{S^c})
\le\frac{e^c}{a}\lt \frac3a\le1-c.
$$


Here $a\ge1$, and all exponents $k+j-r$ are at most $-1$. Inclusion–exclusion shows that the low component has mass $1-a^{-r}$ and inclusion moments $p_A(1-a^{|A|-r})$ for $|A|\lt r$. The high component contributes $a^{|A|-r}p_A$ at these orders and contributes exactly $p_A$ at order $r$. Thus the total law exactly matches every required subset moment and lifts to a full-calibrated invariant quantum state.

Its exact negative-character expectation is


$$
G_a=\sum_{j=0}^{r-1}(-s)^j e_j(\mathbf p)(1-a^{j-r})
+a^{-r}\prod_i(1-s a p_i).\tag{E.19}
$$


Because $a p_i\in[0,1]$, the last product has absolute value at most one. Therefore


$$
\left|G_a-\sum_{j=0}^{r-1}(-s)^j e_j(\mathbf p)\right|
\le\frac{1+e^{s c}}a.
$$


The odd-degree minorant makes this difference nonnegative. Setting $a=1/p_{\max}$ proves (E.17). This is a genuine feasible distribution, not a moment sequence without a realizability proof. The high component may have local branch error probabilities above $1/2$, but the unconditional calibrated marginals remain the prescribed $p_i$; the model does not constrain hidden mixture branches separately.

**Corollary E6 (universality over sparse heterogeneous profiles).** Fix $r$. For any sequence of profiles with $\max_i p_i\to0$ and $\sum_i p_i\to c\lt 1$, the exact scalar/full controlled fidelity converges to


$$
\frac{1+3T_{d(r)}(-4c/3)}4.
$$


For odd $r$, use (E.15); for even $r$, use (E.17). In either case $e_j(\mathbf p)\to c^j/j!$: the difference between $(\sum_i p_i)^j$ and $j!e_j$ is bounded by the sum of terms with a repeated index, at most $\binom j2 p_{\max}(\sum_i p_i)^{j-1}$ (with the trivial zero cases handled directly). Thus the same odd/even calibration hierarchy and limiting thresholds are not artifacts of identical link fidelities.

The finite homogeneous formula remains stronger than (E.17) in its own scope. The heterogeneous even-order theorem is a sharp limiting statement and an explicit finite error bound, not an exact all-profile finite formula. The new mixture is an application of classical moment interpolation; its novelty must be judged with that lineage deducted.

The exact rational script `verify_heterogeneous.py` checked 360 odd-law cases and 354 even-mixture cases on nonuniform profiles, including profiles with zero entries and both endpoints of the admissible mixture-parameter interval. All 91,794 assertions passed: nonnegative pattern probabilities, normalization, every required subset inclusion moment, exact objective identities, and the refined finite error bound. Results are recorded in `HETEROGENEOUS_DIAGNOSTICS.json`. These checks support implementation accuracy and do not establish universal validity or priority.


# Part F. Local access, readout noise and statistical certification

The target throughout this part is the averaged output after independent full bilateral twirling and ideal corrected swaps. Preparations are independent copies of one unknown source state; links inside a preparation need not be independent.

## F.1. Quantum reduction and observation models

On link $i$ let $P_i$ be the target Bell projector and $Q_i=I-P_i$. The joint commuting $P/Q$ test produces $E=(E_1,\ldots,E_n)\in\{0,1\}^n$ and $K=\sum_i E_i$. Tensor-product bilateral twirling maps an arbitrary source state $\rho$ to


$$
\sum_e w(e)\bigotimes_i\tau_{e_i},\qquad \tau_0=P,\quad\tau_1=(I-P)/3.
$$


The corrected swap output is isotropic, with fidelity and negativity


$$
F_T(\rho)=\mathbb E g_K,\quad g_k=\frac{1+3(-1/3)^k}{4},\qquad \mathcal N_T=\max(0,F_T-1/2).\tag{F.1}
$$


This reduction is proved in inherited Part D. It is not asserted for the untwirled output of an arbitrary correlated state.

The hard-error class $S_{n,d}$ consists of all quantum states whose joint Bell-error count satisfies $K\le d$ almost surely. This is an explicit structural promise, not a consequence of high single-link fidelity. The class allows arbitrary coherences and arbitrary classical or quantum correlations inside that support. In the ideal local-access experiment, each fresh preparation permits access to at most $b$ distinct link pairs. Joint quantum operations and POVMs on accessed pairs, quantum memories, adaptive selection of later pairs, and adaptation across preparations are allowed. Link addresses are selected classically; a coherent oracle query touching a superposition of unselected links is not included. Untouched pairs cannot participate in an interaction. The cost is the number $M$ of independent preparations, with $b$ as a per-preparation bound. Repeated operations on an already accessed ideal pair do not count as new pairs.

We also define a separate, restricted noisy-readout experiment. On each selected pair, the available terminal readout is a binary Bell-error measurement passed through a known classical channel


$$
\Pr(Y=1\mid E=e)=\nu+\lambda e,\quad 0\le\nu,\quad 0\lt \lambda,\quad \nu+\lambda\le1.\tag{F.2}
$$


Readout noise is independent over selected pairs and preparations, conditional on their Bell-error pattern. There is at most one terminal readout on each pair. The protocol may choose pairs adaptively, but it has no alternate quantum measurement before the specified readout channel. This restriction is essential: a noisy detector does not constrain an unrestricted alternative POVM. The ideal model is recovered at $\nu=0,\lambda=1$. Constants for noisy bounds below are uniform when $\lambda\ge\lambda_0>0$; no claim is made as sensitivity collapses to zero.

## F.2. A finite-difference pair with opposite entanglement conclusions

**Theorem F1 (constant-margin, high-fidelity indistinguishability).** Let $2\le d\le n$ and put


$$
a_d=\frac34(1-3^{-1/d}),\quad c_d=da_d,\quad A_d=\frac34(4/3)^d.
$$


For every $|\theta|\le a_d^d/2$ define the error-count distribution


$$
w_\theta(k)=\binom dk a_d^k(1-a_d)^{d-k}+\theta(-1)^k\binom dk,\quad 0\le k\le d,\tag{F.3}
$$


and $w_\theta(k)=0$ otherwise. Conditional on $K=k$, choose a uniform $k$-subset of the $n$ links and use $\tau_1$ there and $\tau_0$ elsewhere. Denote the resulting density matrix by $\rho_\theta$. Then:

1. All $\rho_\theta$ belong to $S_{n,d}$, are invariant under every product bilateral unitary and every jointly randomized mixture of such products, and have the same exact reduced density matrices on every set of at most $d-1$ links.
2. Their single-link fidelity is $1-c_d/n$, with $1/2\lt c_d\lt(3/4)\log3\lt1$.
3. Their averaged output is isotropic and


$$
F_T(\rho_\theta)=\frac12+A_d\theta.\tag{F.4}
$$


Thus $\rho_+$ and $\rho_-$ at $\theta=\pm a_d^d/2$ have respectively entangled and separable outputs, separated from $1/2$ by the fixed positive margin


$$
\delta_d=\frac38(1-3^{-1/d})^d.\tag{F.5}
$$


The margin is independent of $n$ for fixed $d$. It decreases with $d$; there is no dimension-free lower margin as $d$ tends to infinity. With fewer than $d$ accessible pairs per preparation the two experiments are identical, even with arbitrarily many preparations and adaptive quantum processing.

**Proof.** Since $0\lt a_d\lt1/2$, $a_d^k(1-a_d)^{d-k}\ge a_d^d$. Consequently every $w_\theta(k)$ is at least half its positive binomial baseline. The signed finite difference $s_k=(-1)^k\binom{d}{k}$ has total mass zero and factorial moments


$$
\sum_{k=0}^d\binom kj s_k=0\ (j\lt d),\qquad \sum_{k=0}^d\binom kd s_k=(-1)^d.\tag{F.6}
$$


These identities follow by comparing coefficients in $\sum_k s_k(1+z)^k=(-z)^d$. In particular normalization and mean are preserved. For a uniform $k$-subset, the probability that any specified $j$ links are all erroneous equals $\binom{k}{j}/\binom{n}{j}$. Inclusion-exclusion determines all joint binary probabilities on a set from its all-one subset probabilities. Therefore (F.6) implies equality of all marginals through order $d-1$; multiplying by the fixed conditional states $\tau_e$ gives full density-matrix equality, not just equality of selected observables. The invariance follows from invariance of $P$ and $(I-P)/3$ under $U\otimes\overline U$.

The baseline generating function is $(1-a_d+a_dz)^d$. At $z=-1/3$ its value is $(1-4a_d/3)^d=1/3$. The signed perturbation has generating function $\theta(1-z)^d$. Equation (F.4) follows. The bounds on $c_d$ use $1-e^{-x}\lt x$ and, for $d\ge2$, monotonicity of $d(1-e^{-\log(3)/d})$; its $d=2$ value exceeds $1/2$. Isotropic two-qubit states are separable exactly when their target fidelity is at most $1/2$. An adaptive protocol touching fewer than $d$ pairs can be simulated by revealing their orthogonal occupancy labels and preparing $\tau_0$ or $\tau_1$. Exchangeability makes the successive distinct labels a sample without replacement from the same $K$; the joint law of any $d-1$ of them is identical. Subsequent quantum operations cannot distinguish identical input experiments. This also applies across independent preparations. QED.

This is a new use of the classical finite-difference moment-cancellation device. The device itself, two-point testing, and orthogonal classical-state embeddings are not claimed as inventions.

## F.3. Exact local thinning of the perturbation

Write


$$
H_{n,b,d}=\frac{\binom nd}{\binom bd},\qquad d\le b\le n.
$$


**Lemma F2 (finite-population observation identity).** For a uniform $b$-subset, let $J$ be its ideal error count under $\rho_\theta$. Its probability generating function differs from $\theta=0$ by


$$
\mathbb E_\theta z^J-\mathbb E_0z^J=\frac{\theta}{H_{n,b,d}}(1-z)^d.\tag{F.7}
$$


After the noisy binary readout (F.2), the observed count $Y_{\rm tot}$ has generating-function perturbation


$$
\frac{\theta\lambda^d}{H_{n,b,d}}(1-z)^d(1-\nu+\nu z)^{b-d}.\tag{F.8}
$$


For $b\lt d$ both perturbations vanish identically.

**Proof.** Conditional on $K$, $\mathbb E\binom{J}{j}=\binom{b}{j}\binom{K}{j}/\binom{n}{j}$. Expand $z^J$ in powers of $z-1$ and use (F.6); only degree $d$ survives. For noise put $A(z)=1-\nu+\nu z$ and $B(z)=1-\nu-\lambda+(\nu+\lambda)z$. Conditional on $J$ the generating function is $A(z)^{b-J}B(z)^J$. Substitute $B/A$ into (F.7) and use $A-B=\lambda(1-z)$. The expression is polynomial, so the identity also holds at a zero of $A$. QED.

For the exchangeable states used in a lower bound, adaptively selected distinct positions do not change the observation experiment. Given any revealed history, the unqueried labels remain exchangeable. The quantum state on those labels is a mixture of tensor products of two fixed orthogonal states. A simulator with the sequential classical occupancy labels can generate every permitted ideal quantum transcript. In the noisy model the same argument applies to the terminal noisy bits. Thus access to a fixed ordered $b$-tuple dominates every admissible adaptive protocol on one preparation. Across preparations, this simulator and data processing bound also apply to adaptive or joint processing of the accumulated information.

More explicitly, the simulator receives an ordered length-$b$ label sample for each preparation. When the protocol first requests a new classical address, it reveals the next label and produces the fixed state $\tau_e$; on a repeated address it retains the same already produced system. Given the revealed labels and full simulation history, every unqueried address has the exchangeable remaining-label law. Conditional on the full occupancy pattern, all unused quantum systems are fixed product states, so producing them only when requested does not alter any joint state. The protocol's ancillas, memory and intervening operations can be run unchanged. This constructs a parameter-independent classical-to-quantum channel from the product of $M$ fixed $b$-label experiments to the final protocol output, including interleaving preparations and a joint final POVM. The statement is required only for the exchangeable lower-bound family, not for every state in the full upper-bound class.


## F.4. Full-class sharp sample rates with ideal access

For an observation model define the minimax mean-squared risk as the infimum over allowed estimators and protocols, followed by the supremum over $\rho$ in $S_{n,d}$, of $\mathbb E(\widehat F-F_T(\rho))^2$.

**Theorem F3 (ideal locality and sample frontier).** Fix an integer $d\ge2$. There are positive finite constants $\kappa_d,K_d$ depending only on $d$ such that for every $n\ge b\ge d$ and $M\ge1$,


$$
\kappa_d\min\{1,H_{n,b,d}/M\}\le R^{\rm ideal}_{M,n,b,d}\le K_d\min\{1,H_{n,b,d}/M\}.\tag{F.9}
$$


The upper bound applies to all arbitrary quantum states in $S_{n,d}$. The lower bound still holds when the estimator is given the exact common density matrices of the family (F.3) on all subsets of at most $d-1$ links, and the exact common fidelity $1-c_d/n$. For $b\lt d$, the minimax risk is at least $\delta_d^2$ for every $M$. No nonzero known-mean lower bound of this kind is asserted for $d=1$.

For any fixed $d$ and accuracy $0\lt\epsilon\le\epsilon_d$, distinguishing the promise $F_T\ge1/2+\epsilon$ from $F_T\le1/2-\epsilon$ with error at most $\alpha\in(0,1/4)$ requires and suffices, up to $d$-dependent constants, to use


$$
M\asymp_d H_{n,b,d}\,\epsilon^{-2}\log(1/\alpha).\tag{F.10}
$$


Here the sufficiency holds for the full promise class $S_{n,d}$; the necessity is realized by the control-invariant states (F.3). It certifies the twirled output, not the optimal output of arbitrary LOCC on an arbitrary source.

**Proof of upper bounds.** Independently sample a uniform $b$-subset on each preparation and measure its commuting $P/Q$ labels. Let $J$ be the number of errors. Put $\gamma_j=\binom{n}{j}/\binom{b}{j}$, $\gamma_0=1$, and $s=4/3$. Use the real-valued statistic


$$
Z(J)=\frac14+\frac34\sum_{j=0}^d(-s)^j\gamma_j\binom Jj.\tag{F.11}
$$


Because $K\le d$, the binomial identity $(1-s)^K=\sum_{j=0}^d(-s)^j\binom{K}{j}$ is exact. Hypergeometric sampling makes $Z$ unbiased for $F_T$, without any exchangeability assumption on the source. Also $\gamma_j\le\gamma_d=H$. Since $J\le d$,


$$
\mathbb E\!\left[(\gamma_j\binom Jj)^2\right]\le\gamma_j\binom dj\mathbb E\binom Kj\le H\binom dj^2.
$$


The $L^2$ triangle inequality gives $\mathbb E Z^2\le H[1/4+(3/4)(7/3)^d]^2$. Average $M$ independent copies and clip the result to $[0,1]$; clipping cannot increase squared error at a target in $[0,1]$. This proves the upper MSE bound together with the constant estimator bound. For confidence, split the data into $O(\log(1/\alpha))$ groups each of size $C_dH/\epsilon^2$, average within a group and take their median. Chebyshev's inequality gives a fixed success probability above $1/2$ in each group; a binomial concentration argument gives the claimed confidence.

**Proof of lower bounds.** Let $u_j$ be the ideal $b$-subset count probabilities at $\theta=0$. Their $K=j$ contribution alone gives


$$
u_j\ge \binom dj a_d^j(1-a_d)^{d-j}/\gamma_j\quad(0\le j\le d).
$$


At either sign of a parameter $|\theta|\le a_d^d/2$, positivity at the full-source level implies the local probability is at least $u_j/2$. From (F.7), $\log x\le x-1$, and $\gamma_j\le H$,


$$
D(P_\theta\Vert P_{-\theta})\le\frac{8\theta^2}{H^2}\sum_{j=0}^d\frac{\binom dj^2}{u_j}
\le\frac{8\theta^2}{H[a_d(1-a_d)]^d}.\tag{F.12}
$$


Giving the protocol the classical $b$-label experiment dominates its ideal quantum access, as proved after Lemma F2. The labels conditional on the count are uniform and independent of $\theta$, as are their states within each error subspace. Thus (F.12) bounds the information in every one-preparation transcript. The chain rule or data processing on $M$ independent classical experiments bounds total relative entropy by $M$ times its right side. Take $\theta$ to be the smaller of $a_d^d/2$ and a sufficiently small $d$-dependent multiple of $\sqrt{H/M}$. Pinsker's inequality keeps the two transcript laws at total variation at most $1/2$. Classifying by the side of the midpoint converts any estimator with small MSE into a test; since the two target values are separated by $2A_d\theta$, the testing bound yields $\kappa_d\min(1,H/M)$.

For high-confidence testing choose $\theta=\epsilon/A_d$, for $\epsilon$ small enough. Binary data processing shows that a test with both error probabilities at most $\alpha\lt1/4$ requires relative entropy at least $(1-2\alpha)\log((1-\alpha)/\alpha)$. This is at least a positive absolute constant times $\log(1/\alpha)$, uniformly in that interval. Apply (F.12). When $b\lt d$ the two experiments are exactly identical by Lemma F2, and averaging their two squared errors is at least $\delta_d^2$ for any estimator. QED.

The finite-combinatorial factor is $H$, not an unqualified $n^d$ for every $b$. With $d$ fixed it is comparable, with $d$-dependent constants, to $(n/b)^d$. In particular full simultaneous access $b=n$ removes the locality amplification.

## F.5. Known readout noise changes the sample amplification

**Theorem F4 (locality and readout-noise frontier).** Fix $d\ge2$ and $\lambda_0>0$. Uniformly for $n\ge b\ge d$, $\lambda\ge\lambda_0$, $0\le\nu\le1-\lambda$ and $M\ge1$, define


$$
\mathcal A=\frac{n(1+n\nu)}b.
$$


There are constants $c_{d,\lambda_0},C_{d,\lambda_0}>0$ such that in the terminal binary-readout experiment,


$$
c_{d,\lambda_0}\min\{1,\mathcal A^d/M\}\le R^{\rm readout}_{M,n,b,d}
\le C_{d,\lambda_0}\min\{1,\mathcal A^d/M\}.\tag{F.13}
$$


The entanglement-promise sample bound (F.10) holds with $H$ replaced by $\mathcal A^d$. Exact nonidentifiability for $b\lt d$ remains. In particular, at fixed $d$, the noiseless rate is $(n/b)^d$, whereas a fixed positive false-positive rate gives rate $(n^2/b)^d$. The transition is at $\nu$ of order $1/n$. The existence of a $1/n$ SPAM scale in Pauli learning is already known in a different full-access, unrestricted-distribution model (O'Donnell--Sharma 2026); the result here is the stated explicit sparse-source/local-access exponent and its entanglement consequence.

**Proof of upper bounds.** For each measured bit define $B_i=(Y_i-\nu)/\lambda$. Conditional on the Bell-error pattern, $\mathbb E B_i=E_i$ and the readout variables are independent. For $j\ge0$ let $e_j(B)$ be the elementary symmetric polynomial of degree $j$ in the $b$ variables, $e_0=1$. Replace $\binom{J}{j}$ in (F.11) by $e_j(B)$. The resulting statistic remains unbiased on $S_{n,d}$.

Conditional second moments obey


$$
\mathbb E(B_i^2\mid E_i)\le C_{\lambda_0}(E_i+\nu).
$$


For two $j$-subsets of the measured positions with intersection size $\ell$, the expectation of their product is bounded in absolute value by


$$
C_{\lambda_0}^{\ell}(d/n)^{2j-2\ell}(\nu+d/n)^\ell.\tag{F.14}
$$


Indeed positions belonging to exactly one subset contribute their nonnegative conditional mean $E_i$; expand the factors $E_i+\nu$ on the intersection. A uniform random sample of any $q$ distinct coordinates has all-error probability $\mathbb E[(K)_q]/(n)_q\le(d)_q/(n)_q\le(d/n)^q$; if $q>d$ it is zero. This proves (F.14), including for nonexchangeable states.

There are $\binom{b}{j}\binom{j}{\ell}\binom{b-j}{j-\ell}$ ordered pairs of $j$-subsets with this intersection. For $b\ge j$, $\gamma_j\le j^j(n/b)^j$. Summing (F.14) over these pairs yields


$$
\mathbb E\!\left[(\gamma_j e_j(B))^2\right]\le C_{d,\lambda_0}\sum_{\ell=0}^j\left[\frac{n(d+n\nu)}b\right]^\ell
\le C'_{d,\lambda_0}\mathcal A^j.
$$


Terms with impossible intersections are simply absent. Because $\mathcal A\ge1$, the $L^2$ triangle inequality for (F.11) gives variance at most $C_{d,\lambda_0}\mathcal A^d$. Averaging, clipping and median-of-means yield the asserted upper bounds.

**Proof of lower bounds.** Noise cannot increase relative entropy, so (F.12) always provides the ideal lower-information bound. For $\nu>0$ let $q_j=\binom{b}{j}\nu^j(1-\nu)^{b-j}$. The $K=0$ component of the baseline gives noisy probabilities at least $w_0q_j$, where $w_0=(1-a_d)^d$. The probabilities at either perturbation sign are at least half their baseline.

The following exact binomial-score identity is useful:


$$
\sum_{j=0}^b\frac{([z^j](1-z)^d(1-\nu+\nu z)^{b-d})^2}{q_j}
=\frac1{\binom bd[\nu(1-\nu)]^d}.\tag{F.15}
$$


For completeness, for independent $\operatorname{Bernoulli}(\nu)$ variables $Y_i$ the score product on a $d$-subset is $\prod_{i\in S}\frac{Y_i-\nu}{\nu(1-\nu)}$. The average of these products over all $d$-subsets has expectation zero and squared norm $1/[\binom{b}{d}(\nu(1-\nu))^d]$: distinct subsets have a coordinate appearing only once and hence zero cross expectation. Its value conditional on the total count is the signed coefficient ratio on the left side, up to a sign, by differentiating the binomial probabilities $d$ times and dividing by $(b)_d$. This proves (F.15); it is the classical binomial/Krawtchouk orthogonality identity, not a new orthogonality theorem.

Using (F.8), (F.15) and the half-baseline bound gives


$$
D(P_\theta^{\nu,\lambda}\Vert P_{-\theta}^{\nu,\lambda})
\le \frac{8\theta^2\lambda^{2d}}{w_0H^2\binom bd[\nu(1-\nu)]^d}.\tag{F.16}
$$


For integers $n\ge b\ge d$, $\binom{n}{d}$ lies between $(n/d)^d$ and $n^d/d!$, with analogous inequalities for $b$. Also $1-\nu\ge\lambda_0$. Combining (F.12) and (F.16) shows


$$
D(P_\theta^{\nu,\lambda}\Vert P_{-\theta}^{\nu,\lambda})
\le C_{d,\lambda_0}\theta^2\left[\frac b{n(1+n\nu)}\right]^d.\tag{F.17}
$$


Use (F.12) when $n\nu\le1$ and (F.16) otherwise. The same two-point and confidence arguments used for Theorem F3 give the lower MSE and testing bounds. Conditional exchangeability makes adaptive choice of distinct positions equivalent to sequential sampling without replacement; the readout channel is fixed and terminal. QED.

## F.6. A moment-envelope extension that includes independent rare errors

The hard bound $K\le d$ does not include an independent binomial preparation with any positive error probability when $n>d$. We therefore give a separate, explicitly assumed moment-envelope result. For a fixed $C>0$ let $E_{n,C}$ be the class of source states satisfying


$$
\mathbb E[(K)_j]\le C^j\quad\text{for every }1\le j\le n.\tag{F.18}
$$


Independent errors with total mean at most $C$ satisfy (F.18), as do many dependent sources; (F.18) is not inferred merely from their first moments or pairwise calibration. The target and observation models remain unchanged.

**Theorem F5 (controlled approximation on the rare-error envelope).** In the noisy experiment, for any integer $d\ge1$ with $n\ge b\ge d$, the degree-$d$ statistic above has bias at most


$$
B_d(C)=\frac34\frac{(4C/3)^{d+1}}{(d+1)!}\tag{F.19}
$$


and variance at most $C_{d,C,\lambda_0}\mathcal A^d$. Only the moment bounds through order $\min(n,2d)$, together with order $d+1$ when $d\lt n$, are needed. The constants may be chosen with $\log C_{d,C,\lambda_0}=O_{C,\lambda_0}(d\log(d+1))$. If $d\ge n$ the bias is zero.

**Proof.** Taylor's integral remainder for $(1-s)^K$ at $s=0$, evaluated at $s=4/3$, has absolute value at most $s^{d+1}\binom{K}{d+1}$: along the segment, $|1-u|\le1$, and the derivative coefficient is $(K)_{d+1}$. It vanishes when $K\le d$. Taking expectation proves (F.19). For variance repeat (F.14) with moment averages bounded by $C^q/(n)_q$. For $q\le2d$ and $n\ge2d$, $(n)_q\ge(n/q)^q$, hence $C^q/(n)_q\le(2dC/n)^q$. For $n\lt2d$, $\mathcal A\ge n/b\ge1$ and a direct bounded-statistic estimate is at most $\exp(O_{C,\lambda_0}(d\log(d+1)))\mathcal A^d$. The same subset-pair count and $\gamma$ estimates give the stated variance and growth of constants. The constant growth can also be made explicit. For $n\ge2d$, put $T=2dC$ and $W_C=\max(1,T)$. Bounding the number of ordered intersecting $j$-subsets by $2^j b^{2j-\ell}$ and using $\gamma_j\le j^j(n/b)^j$ gives


$$
\mathbb E[(\gamma_j e_j(B))^2]\le(j+1)j^{2j}2^j\lambda_0^{-2j}W_C^{2j}\mathcal A^j.
$$


Its logarithmic prefactor is $O_{C,\lambda_0}(d\log(d+1))$ uniformly for $j\le d$. Summing the degree terms in $L^2$ preserves that order. For $n\lt 2d$, use $\gamma_j\le(2j)^j$ and $|e_j(B)|\le(2d/\lambda_0)^j$ directly; since $\mathcal A\ge1$, the same bound on logarithmic constants follows. QED.

The lower-bound pair (F.3) lies in $E_{n,1}$ for every $d\ge2$. For $j\lt d$ its factorial moment is $(d)_ja_d^j\le c_d^j\lt1$. At $j=d$ it is at most $(3/2)d!a_d^d\le(da_d)^d\lt1$, since $(3/2)d!\le d^d$ for $d\ge2$. Higher moments vanish. Thus the same positive constant-margin pair provides an information lower bound within a class that also contains independent rare-error preparations.

**Corollary F6 (leading accuracy exponent in a high-amplification regime).** Put $L_\epsilon=\log(1/\epsilon)/\log\log(1/\epsilon)$. Consider any parameter sequence with $\epsilon\to0$, $\lambda\ge\lambda_0$, $0\le\nu\le1-\lambda$, $n\ge b$, $b\ge d_+(\epsilon)$, where $d_+$ is the smallest integer with $B_{d_+}(1)\le\epsilon/8$, and


$$
\frac{\log\mathcal A}{\log\log(1/\epsilon)}\longrightarrow\infty.
$$


For confidence $3/4$, the minimax number $M_*(\epsilon)$ of preparations needed to estimate $F_T$ uniformly to additive $\epsilon$ over $E_{n,1}$ satisfies


$$
\log M_*(\epsilon)=(1+o(1))L_\epsilon\log\mathcal A.\tag{F.20}
$$


The same leading exponent applies to deciding the promise $F_T\ge1/2+\epsilon$ versus $F_T\le1/2-\epsilon$. This is a joint asymptotic with the displayed access and amplification assumptions, not a fixed-$n$ limit or a claim that all independent preparations are difficult.

**Proof.** Stirling bounds give $d_+=(1+o(1))L_\epsilon$. Theorem F5 and median-of-means give an upper count with logarithm at most $d_+\log\mathcal A+2\log(1/\epsilon)+O(d_+\log(d_++1))$. The last two terms are $o(L_\epsilon\log\mathcal A)$ by the amplification assumption.

For a lower bound choose the largest $d\ge2$ for which $\delta_d\ge4\epsilon$; such an integer exists for sufficiently small $\epsilon$. Since $\delta_d=(3/8)(1-3^{-1/d})^d$ and $1-3^{-1/d}=(\log3)/d+O(d^{-2})$, again $d=(1+o(1))L_\epsilon$. To verify that this degree is accessible, note that $B_r(1)=(4/3)^r/(r+1)!$ and $(r+1)!\le2r^r$ for every integer $r\ge1$. Therefore


$$
\frac{\delta_r}{B_r(1)}\le\frac34\left(\frac{3\log3}{4}\right)^r\lt 1.
$$


Since $\delta_r$ is strictly decreasing, $B_{d_+}(1)\le\epsilon/8$ implies $\delta_{d_+}\lt4\epsilon$ and hence $d\lt d_+\le b$. Choose $\theta=2\epsilon/A_d$. The pair (F.3) belongs to $E_{n,1}$, its target values differ by $4\epsilon$ and straddle $1/2$, and it is admissible since $\delta_d\ge4\epsilon$. From (F.17), whose explicit constants have logarithms $O(d\log(d+1))$, testing with constant success requires $\log M\ge d\log\mathcal A+2\log(1/\epsilon)-O(d\log(d+1))$. This is the matching leading lower bound. The ideal case follows by $\nu=0,\lambda=1$. QED.

## F.7. What is and is not inherited

Finite-difference moment matching, Le Cam testing, hypergeometric inclusion probabilities, binomial-score orthogonality, polynomial moment estimators and median-of-means are established tools. Closest general frameworks include Polyanskiy--Suresh--Wu on population recovery, Polyanskiy--Wu on functional-estimation moduli, Flammia--O'Donnell on Pauli error estimation, and O'Donnell--Sharma on SPAM tolerance. These are the methodological precedents for the comparisons in the introduction and source register. The claims developed here are the explicit $n,b,d,\nu$ rate for this finite-population local-access experiment, its arbitrary-quantum-protocol ideal lower bound, a constant-margin entanglement pair with all lower-order full marginals identical, and the moment-envelope accuracy exponent in the specified joint regime.

The exact all-order calibrated control game in Part E permits arbitrarily large rare error clusters and fixes product moments. The hard-error and moment-envelope statistical experiments here are different promise classes. Their statements are not combined without these additional assumptions. Neither the above controls nor the sample rates concern unrestricted LOCC, distillation throughput, or secret-key capacity.


# Part G. Sharp approximation budgets and primitive-noise frontier

## G.0. Scope and exact operational quantifiers

There are $n$ independent input links, with fidelities $f_i \in[1/2,1]$ to a common Bell state. The adversary chooses all input states before the controller draws its random subset. A chosen link receives a full bilateral Clifford twirl; its subsequent output may receive the specified one-qubit depolarizing noise of multiplier $\lambda=\exp(-\nu)\in(0,1]$. Bell measurements, Pauli feedforward, and all unselected links are ideal. Guarantees concern the averaged output state. There is no postselection.

Write


$$
\epsilon_i=1-f_i,\quad x_i=1-2\epsilon_i,\quad
 y_i=1-\frac43\epsilon_i,\quad
 e_i=\frac{2\epsilon_i}{3-4\epsilon_i},\quad
 A=\sum_i\epsilon_i,\quad Y=\prod_i y_i,
 \qquad W=\frac{1+3Y}{4}.
$$


$W$ is the ideal full-twirl Werner benchmark. For $k \ge0$, let $V^{\mathrm{exp}}_{k,\nu}(f)$ be the supremum of the worst-case averaged output fidelity over arbitrary distributions of twirl subsets satisfying $\mathbb E|T|\le k$. Let $V_{\infty,\nu}$ omit the budget condition. The worst case ranges over the same independent compatible quantum inputs as the baseline. The controller knows all $f_i$. No restriction to independent subset draws is imposed in these definitions.

The benchmark deficit is nonnegative: Werner inputs are invariant under the Clifford part, and added depolarization can only decrease their nonnegative signal. The main results concern **additive approximation to $W$**, not a constant improvement over passive operation on every family of long chains.

Define the worst-case approximation loss


$$
R_k(\nu)=\sup_{n\ge1}\sup_{f\in[1/2,1]^n}
       \bigl[W(f)-V^{\mathrm{exp}}_{k,\nu}(f)\bigr].
$$


The supremum permits every chain length and heterogeneous fidelity list. A constructive independent Bernoulli policy attains the asymptotic upper bounds. Homogeneous chains furnish matching lower bounds against every randomized expected-budget policy, including correlated subset draws.

### Inherited ingredients and the closest control comparison

The Bell-diagonal/vertex reduction, full-twirl benchmark $W$, homogeneous uniform-cardinality minimax theorem, and its expected-budget concave-envelope representation are pre-existing results. The baseline also contains the bounded-increment hypergeometric estimate reused below. They are not new contributions of this note. Classical AM–GM, Newton inequalities, Rolle's theorem, and Taylor expansion are mathematical inputs. The proposed new statements are the sharp universal minimax constants/frontier, the explicit heterogeneous policy proving them, the constant-margin noise obstruction, and the closed structural refinement of the baseline's homogeneous noise maximization.

Sparse symmetric Clifford twirling and added gadget noise are already studied by Tsubouchi, Mitsuhashi, Sharma and Yoshioka [TSMY25]. Their support size and Pauli-coefficient distance address a circuit-noise scrambling problem. Here the resource is an expected number of linkwise full twirls, and the objective is the worst repeater-output deficit over arbitrary heterogeneous lists and lengths. The general control-versus-added-noise idea is therefore inherited context; the sharp constants and declared minimax frontier require the specific proofs below.

## G.1. Exact heterogeneous certificate and an optimal scalar allocation inequality

At an input vertex the $i$th normalized Fourier coordinate is


$$
y_i[1+e_i d_{\alpha_i,j}],\qquad
 d_{\alpha,j}=3\mathbf 1_{\alpha=j}-1,
 \qquad \alpha,j\in\{1,2,3\}.
$$


Let the controller independently twirl link $i$ with probability $t_i$. Put


$$
q_i=1-t_i(1-e^{-\nu}),\qquad
 \eta_i=\frac{(1-t_i)e_i}{q_i},\qquad
 \ell(u)=-\frac13\log(1+2u)-\frac23\log(1-u).
$$


Use the limiting interpretation $\ell(1)=+\infty$. The averaged local Fourier coordinate is exactly


$$
y_iq_i[1+\eta_i d_{\alpha_i,j}].
$$


Independence of the draws permits multiplication of these averaged local coordinates. Multiplying the three coordinate products and applying AM–GM proves the exact certificate


$$
V(t;\nu)\ \ge\ \frac{1+3Y\exp(-h)}4,
 \qquad
 h=\sum_i[-\log q_i+\ell(\eta_i)].                 \tag{G.1}
$$


The inequality holds for every vertex coloring and thus, by multi-affinity and the baseline reduction, for all compatible independent quantum inputs. It is valid at $\eta_i=1$ by continuity. This is a computable $O(n)$ certificate; it does not enumerate the $3^n$ adversarial vertices.

Two elementary estimates will suffice:


$$
-\log q_i\le\nu t_i,\qquad
 \eta_i\le e^\nu(1-t_i)e_i.                      \tag{G.2}
$$


The first is Jensen's inequality for the convex exponential, equivalently $1-t+te^{-\nu} \ge e^{-\nu t}$. Also


$$
\ell'(u)=\frac{2u}{(1+2u)(1-u)}.
$$


For $0\le u\le1/2$, the denominator is $1+u-2u^2\ge1$, so


$$
0\le\ell(u)\le u^2.                            \tag{G.3}
$$


For any $\tau>0$, choose


$$
t_i=\min\{1,\tau\epsilon_i\}.                  \tag{G.4}
$$


Then $\sum_i t_i\le\tau A$. The pointwise inequality $u(1-u)^2\le4/27$, $0\le u\le1$, yields


$$
\sum_i\epsilon_i^2(1-\tau\epsilon_i)_+^2
 \le \frac{4A}{27\tau}.                        \tag{G.5}
$$


Indeed each summand is $(\epsilon_i/\tau)[(\tau\epsilon_i)(1-\tau\epsilon_i)^2]$. Equality in (G.5), apart from zero-error links, holds exactly when every nonzero $\epsilon_i=1/(3\tau)$. This equality case is the source of the sharp $n\approx3k$ lower-bound geometry.

If $\tau>4/3$, every partially selected link has $\epsilon_i\lt 1/\tau$; therefore


$$
\eta_i\le\frac{2e^\nu}{3-4/\tau}
       \epsilon_i(1-\tau\epsilon_i)_+,
 \qquad
 \max_i\eta_i\le\frac{e^\nu}{2(3\tau-4)}.
$$


Whenever the last bound is at most $1/2$, (G.1)–(G.5) imply the nonasymptotic certificate


$$
h\le A\left[\nu\tau+
       \frac{16e^{2\nu}}{27\tau(3-4/\tau)^2}\right].       \tag{G.6}
$$


Since $1-e^{-h}\le h$,


$$
W-V(t;\nu)
 \le\frac{3YA}{4}\left[\nu\tau+
       \frac{16e^{2\nu}}{27\tau(3-4/\tau)^2}\right].       \tag{G.7}
$$


All constants and validity conditions are explicit. If $A=0$, choose no control, and the deficit is zero.

For a desired expected count $m>0$, set $\tau=m/A$. Then $\sum_i t_i\le m$ and (G.7) becomes


$$
W-V(t;\nu)\le
 Y\left[\frac{3\nu m}{4}
 +\frac{4e^{2\nu} A^2}{9m(3-4A/m)^2}\right].             \tag{G.8}
$$


Its leading two terms are $Y[3\nu m/4 + 4A^2/(81m)]$. Their balancing, and not any enumeration of subset policies, produces the complete frontier below.

## G.2. Sharp dimension-free expected-budget law

**Theorem G1 (sharp universal ideal-primitive law).** For integer $k\to\infty$,


$$
\boxed{\lim_{k\to\infty} kR_k(0)=\frac1{9e^2}.}         \tag{G.9}
$$


In particular the number of expected twirls required to approximate the ideal full-twirl benchmark within additive error $\delta$, uniformly over every length and every heterogeneous fidelity list, is


$$
\left(\frac1{9e^2}+o(1)\right)\delta^{-1}
 \quad(\delta\downarrow0).                             \tag{G.10}
$$


This is an expected-count statement. It is not a hard-cap guarantee. An explicit policy attaining (G.9) is $t_i=\min(1,k\epsilon_i/A)$ independently across links.

**Proof of the upper bound.** For $A\le k/4$, this policy has $\tau\ge4$, so (G.8) applies at $\nu=0$ and gives


$$
W-V\le\frac{4YA^2}{9k(3-4A/k)^2}
 =\frac{4YA^2}{81k}\left(1-\frac{4A}{3k}\right)^{-2}.     \tag{G.11}
$$


For every fidelity list, $Y\le e^{-4A/3}$. On each fixed compact interval of $A$, multiplying (G.11) by $k$ gives the uniform limit superior $4A^2e^{-4A/3}/81$. Its maximum occurs at $A=3/2$ and equals $1/(9e^2)$.

To justify the supremum over unbounded $A$, on $M\le A\le k/4$ the same expression is bounded by $A^2e^{-4A/3}/9$, which tends uniformly to zero as $M\to\infty$. For $A>k/4$, use no control. Every Bell-coordinate factor is nonnegative, so the passive fidelity is at least $1/4$, and hence $k(W-V)\le(3k/4)e^{-k/3}\to0$. This proves the global uniform upper bound.

For a simple finite estimate, (G.11) and the tail bound give


$$
R_k(0)\le\max\left\{\frac1{4e^2k},\frac34e^{-k/3}\right\}.
                                                               \tag{G.12}
$$


For every integer $k\ge18$, the first term dominates.

The matching lower bound follows from Lemma G3 below with $B=2$, $n=3k$, and any randomized policy satisfying the expected budget. $\square$

### A family with fixed entanglement margin

Fix $0\le\gamma\lt 1/2$ and restrict to fidelity lists whose ideal benchmark satisfies $W\ge1/2+\gamma$. Set


$$
Y_\gamma=\frac{1+4\gamma}{3},\quad
 B_\gamma=\log\frac{3}{1+4\gamma},\quad
 C_\gamma=\frac{Y_\gamma B_\gamma^2}{36}.
$$


**Theorem G2 (fixed-margin restricted constant).** If $R_{k,\gamma}(0)$ denotes the supremum in Theorem G1 with this restriction, then


$$
\boxed{\lim_{k\to\infty}kR_{k,\gamma}(0)=C_\gamma.}       \tag{G.13}
$$


For integer $k\ge2$, the independent policy of Theorem G1 guarantees


$$
W-V\le\frac{C_\gamma}{k}
          \left(1-\frac{B_\gamma}{k}\right)^{-2}.        \tag{G.14}
$$


**Proof.** Since $Y\ge Y_\gamma$ and $Y\le e^{-4A/3}$, $A\le3B_\gamma/4$. Here $B_\gamma\le\log3$, and the maximum residual anisotropy satisfies


$$
\max\eta_i\le\frac{B_\gamma}{8(k-B_\gamma)}\lt \frac12
 \qquad(k\ge2).
$$


Equation (G.11) therefore applies. On $0\le A\le3B_\gamma/4\lt3/2$, the function $A^2e^{-4A/3}$ is increasing, and so is the denominator correction in (G.11); this proves (G.14). For the matching lower bound choose $n=3k$ and homogeneous $y=e^{-B_\gamma/n}$. Its benchmark is exactly $1/2+\gamma$; Lemma G3 gives (G.13). $\square$

Thus, for any fixed positive $\gamma$, a count independent of $n$ can guarantee, for example, fidelity at least $1/2+\gamma/2$ on every list with ideal benchmark at least $1/2+\gamma$. This removes the shrinking-output-margin restriction for the **approximation task**. It does not imply the chosen controls improve passive fidelity by a constant on all such lists.

## G.3. Matching homogeneous expansion against arbitrary randomized policies

**Lemma G3 (uniform fixed-signal expansion).** Fix $B>0$; take $n$ divisible by three, homogeneous $y_n=e^{-B/n}$, $x_n=(3y_n-1)/2$, and $Y=e^{-B}$. For all sufficiently large $n$, these are admissible fidelities. Let $H_{n,j}$ be the baseline's exact uniform-$j$ minimax signal. Uniformly over all integers $0\le j\le n$,


$$
\frac{H_{n,j}}{3e^{-B}}
 =1-\frac{B^2}{4n}\left(1-\frac jn\right)^2
   +O_B(n^{-3/2}).                                    \tag{G.15}
$$


For any fixed finite $C>0$, if $0\le\nu\le C/n^2$, then uniformly over $j$ and over this noise interval,


$$
W-\frac{1+e^{-\nu j}H_{n,j}}4
 =\frac{3e^{-B}}4\left[
     \frac{B^2}{4n}\left(1-\frac jn\right)^2+\nu j\right]
   +O_{B,C}(n^{-3/2}).                                \tag{G.16}
$$


The same uniform error holds after averaging with any distribution of $j$. Since the expression in square brackets is convex in $j$, Jensen's inequality reduces every expected-budget lower bound to its deterministic real mean.

**Proof.** Put $a_n=-n\log x_n$; then $a_n=3B/2+O_B(1/n)$, so it is uniformly bounded. A balanced coloring has exactly $n/3$ links in each error color. If $J$ is the number of selected links among the $2n/3$ unfavorable coordinates, the exact formula is


$$
H_{n,j}=3y_n^j e^{-2a_n/3}\,
       \mathbb E e^{a_nJ/n},\qquad
 J\sim\operatorname{Hypergeometric}(n,2n/3,j).
$$


Its mean is $2j/3$ and variance is $(2/9)j(n-j)/(n-1)$. For $Z=J-2j/3$, the baseline's bounded-increment proof (or the proof immediately below) gives $\mathbb E|Z|^3=O(n^{3/2})$, uniformly in $j$. Taylor expansion with bounded exponential remainder therefore gives


$$
\log H_{n,j}=\log3-\frac{2a_n}3
 +\frac{a_n^2}{9n^2}
     \left[j+\frac{j(n-j)}{n-1}\right]
 +O_B(n^{-3/2}).
$$


Also $n\log y_n=-2a_n/3+a_n^2/(9n)+O_B(n^{-2})$. Subtracting yields


$$
\log\frac{H_{n,j}}{3y_n^n}
 =-\frac{a_n^2}{9n^2}
       \frac{(n-j)(n-j-1)}{n-1}
    +O_B(n^{-3/2}).
$$


Replace $a_n^2/9$ by $B^2/4+O_B(1/n)$ and the last rational factor by $(n-j)^2/n+O(1)$, uniformly. Exponentiation proves (G.15); multiplication by $e^{-\nu j}$ proves (G.16).

For completeness, the moment estimate is dimensionally uniform even near $j=0,n$. Let $l=\min(j,n-j)$. Exposing an $l$-sample without replacement produces a conditional-expectation martingale whose increments have conditional range length at most one. The centered exponential moment is bounded by $\exp(u^2l/8)$; the latter follows by bounding each increment's exponential by its endpoint chord and observing that the second derivative of the centered two-point log moment is a Bernoulli variance, at most $1/4$. Chernoff gives $\Pr(|Z|\ge r)\le2\exp(-2r^2/l)$. Integrating gives $\mathbb E Z^4\le l^2$, hence $\mathbb E|Z|^3\le l^{3/2}=O(n^{3/2})$. At $l=0$, $Z=0$ identically.

Finally, the baseline symmetry theorem says that symmetrizing any subset policy cannot hurt the controller, and the single balanced coloring is simultaneously worst for every cardinality. Thus the exact value for a cardinality law is its average of the displayed signals. No restriction to independent subsets is being made in the lower bound. $\square$

At $n=3k$, $\nu=0$, a mean count at most $k$ makes the quadratic smallest at $j=k$; equation (G.16) yields


$$
W-V^{\mathrm{exp}}_{k,0}=\frac{e^{-B}B^2}{36k}+o_B(k^{-1}).       \tag{G.17}
$$


This proves both matching constants above.

## G.4. Sharp joint budget–noise frontier

**Theorem G4 (complete double-scaling minimax frontier).** Let $k\to\infty$ through positive integers and let $\nu_k\ge0$ satisfy $\nu_k k^2\to\zeta\in[0,\infty)$. Then


$$
\boxed{\lim_{k\to\infty} kR_k(\nu_k)=\Psi(\zeta),}     \tag{G.18}
$$


where


$$
\Psi(\zeta)=
 \begin{cases}
 \dfrac{B_*e^{-B_*}}{18},
   &0\le\zeta\le1/27,
     \quad B_*=1+\sqrt{1-27\zeta},\\[4pt]
 \dfrac{\sqrt\zeta}{2\sqrt3\,e},&\zeta\ge1/27.
 \end{cases}                                         \tag{G.19}
$$


An explicit attaining policy is as follows. Put $B=4A/3$. For $\zeta>0$, choose


$$
r(B)=\min\left\{1,\frac{B}{3\sqrt{3\zeta}}\right\},
 \quad m=r(B)k,\quad
 t_i=\min\{1,m\epsilon_i/A\},                         \tag{G.20}
$$


independently. For $\zeta=0$, use $m=k$. Using the current value $\zeta_k=\nu_k k^2$ instead of its limit gives the same conclusion. For $A=0$, use no control. The input requires one sum and one pass through the link list. The noisy primitive precision is a known control parameter.

**Proof: uniform upper bound.** On every compact interval of $A$, apply (G.8) with $m=rk$. When $r>0$, multiplication by $k$ and passage to the limit gives


$$
\limsup k(W-V)\le
 Y\left[\frac{4A^2}{81r}+\frac34\zeta r\right]
 \le e^{-B}\left[\frac{B^2}{36r}+\frac34\zeta r\right].  \tag{G.21}
$$


Near $A=0$ and $\zeta>0$, $m/A$ is a positive constant times $k$, so the denominator and residual-anisotropy estimates remain uniform there; both sides tend to zero with $A$. If $\zeta=0$, $r=1$ and uniformity is immediate. Minimizing the right side over $0\lt r\le1$ gives (G.20). Thus define


$$
g_\zeta(B)=e^{-B}\min_{0\lt r\le1}
          \left[\frac{B^2}{36r}+\frac34\zeta r\right]
 =e^{-B}\begin{cases}
   \dfrac{B\sqrt\zeta}{2\sqrt3},&B\le3\sqrt{3\zeta},\\
   \dfrac{B^2}{36}+\dfrac{3\zeta}{4},&B\ge3\sqrt{3\zeta}.
 \end{cases}                                         \tag{G.22}
$$


At $\zeta=0$, the second branch applies, including its continuous value at $B=0$.

The supremum over all $A$ is justified exactly as in Theorem G1. On $M\le A\le k/4$, for $M$ larger than the fixed threshold in (G.20), $r=1$; equation (G.8), with bounded $\nu_k k^2$, gives $k(W-V)\le C e^{-4A/3}(A^2+1)$. On $A>k/4$, choose no control and obtain an exponentially small bound. A hybrid policy using this harmless tail rule therefore proves uniform attainability. The tail rule is only needed to state one globally valid finite-$k$ policy; it has no effect on the limit.

It remains to maximize the scalar function (G.22). Let $z=27\zeta$. If $z\le1$, the second branch is maximized at $B_*=1+\sqrt{1-z}$; its stationarity relation is $B_*^2+z=2B_*$. The first branch and the join are no larger. This gives the first line of (G.19). If $z\ge1$, the first branch has its maximum at $B=1$, and the second branch is decreasing beyond its join. This gives the second line.

**Proof: matching lower bound.** First take $\zeta\le1/27$, $B=B_*$, and $n=3k$ with homogeneous $y=e^{-B/n}$. From Lemma G3, after writing $s=\mathbb E j/k\le1$, every cardinality distribution has scaled loss at least


$$
\frac{3e^{-B}}4\left[\frac{B^2}{12}(1-s/3)^2+\zeta s\right]+o(1).
$$


This convex expression is decreasing up to $s=1$ whenever $\zeta\le B^2/27$, which holds for the stated $B_*$. Its constrained minimum occurs at $s=1$ and equals $g_\zeta(B_*)=\Psi(\zeta)$.

For $\zeta\ge1/27$, take $B=1$, $r=1/(3\sqrt{3\zeta})\le1$, and $n=3\lfloor rk\rfloor$ (rounding affects only $o(1/k)$). In the same notation, the scaled loss is bounded below by


$$
\frac{3e^{-B}}4\left[\frac{B^2}{12r}(1-s/(3r))^2+\zeta s\right]+o(1).
$$


The convex quadratic has its unconstrained minimum at $s=r$, and this is feasible under $s\le1$. Its value is $e^{-1}\sqrt\zeta/(2\sqrt3)$. This proves the matching lower bound for arbitrary randomized policies. $\square$

### Restricted fixed-margin frontier

Under $W\ge1/2+\gamma$, the sharp limit in (G.18) is


$$
\Psi_\gamma(\zeta)
  =\max_{0\le B\le B_\gamma}g_\zeta(B).                \tag{G.23}
$$


This is explicit: put $\widehat B=\min(B_\gamma,B_*)$, where $B_*=1+\sqrt{1-27\zeta}$ for $\zeta\le1/27$ and $B_*=1$ otherwise, then evaluate $g_\zeta(\widehat B)$ using (G.22). The function (G.22) increases up to its stated global maximizer and decreases afterwards. The upper proof uses $A\le3B_\gamma/4$. For the matching lower construction, if $\widehat B\ge3\sqrt{3\zeta}$, take $n=3k$ and homogeneous $y=e^{-\widehat B/n}$: the constrained quadratic minimum is at mean count $k$. If $\widehat B\lt3\sqrt{3\zeta}$, set $r=\widehat B/(3\sqrt{3\zeta})$, take $n=3\lfloor rk\rfloor$, and use the same homogeneous value $y=e^{-\widehat B/n}$: the quadratic minimum is at mean count $rk\le k$. At $\zeta=0$ the first branch applies. In both cases the ideal benchmark is $(1+3e^{-\widehat B})/4\ge1/2+\gamma$, and the lower bound equals $g_\zeta(\widehat B)$. Thus both the budget-saturated and the unsaturated cases are covered.

## G.5. Noise floor even with unlimited expected budget

**Theorem G5 (sharp universal primitive-noise floor).** Define


$$
R_\infty(\nu)=\sup_{n,f}[W(f)-V_{\infty,\nu}(f)].
$$


Then


$$
\boxed{\lim_{\nu\downarrow0}
      \frac{R_\infty(\nu)}{\sqrt\nu}
       =\frac1{2\sqrt3\,e}.}                         \tag{G.24}
$$


The same leading upper bound is already achievable with expected count


$$
k_\nu=\left(\frac1{3\sqrt3}+o(1)\right)\nu^{-1/2},    \tag{G.25}
$$


independent of chain length. A matching worst-case family has


$$
Y=e^{-1},\qquad
 W=\frac{1+3/e}{4}\approx0.52590958,
 \qquad n\sim\frac1{\sqrt{3\nu}},
$$


and its optimal count is asymptotically $n/3$. Thus the sharp obstruction persists at a fixed positive entanglement margin, not merely in the baseline's $O(1/n)$ critical window.

**Proof.** Set $k_\nu\approx1/(3\sqrt{3\nu})$ in Theorem G4; then $\nu k_\nu^2\to1/27$, and (G.19) gives the upper bound (G.24) with the resource cap (G.25). For a lower bound without any resource cap, use the homogeneous family just displayed, with $n$ rounded to a multiple of three. Lemma G3 holds uniformly over all $0\le j\le n$. Minimizing the resulting convex quadratic over all cardinality distributions gives $\mathbb E j\approx n/3$ and the same coefficient $1/(2\sqrt3e)$. $\square$

Consequently, in the minimax additive-approximation task, primitive log-noise must be $\nu=O(\delta^2)$ to achieve error $\delta$ uniformly, even if unlimited twirls are allowed. The matching explicit policy gives sufficiency at that order while using $O(\delta^{-1})$ expected twirls. The full constant tradeoff is Theorem G4; an order-only assertion does not replace its coupled constants.

This statement does **not** say that the physical link noise must be $O(\delta^2)$: $\nu$ is the additional noise of each chosen twirling primitive in the specified baseline model.

## G.6. Exact homogeneous noise threshold and policy geometry

The baseline gives $H_{n,k}$ as a coefficient sum and leaves the noisy hard-budget value as $\max_{j\le k}\lambda^jH_{n,j}$, with a generic upper concave envelope for expected budgets. Here those finite optimization problems admit a structural simplification.

Take $n\ge2$, $0\lt x\lt 1$, $y=(1+2x)/3$, and $n=3m+r$. Define


$$
P(z)=\sum_{k=0}^n\binom nkH_{n,k}z^k.
$$


The balanced-color formula factors exactly as


$$
P(z)=
 \begin{cases}
 3(1+yz)^m(x+yz)^{2m},&r=0,\\
 (1+yz)^m(x+yz)^{2m}(1+2x+3yz),&r=1,\\
 (1+yz)^m(x+yz)^{2m+1}(2+x+3yz),&r=2.
 \end{cases}                                         \tag{G.26}
$$


Every root is real and negative. They are not all equal. Newton's inequalities therefore imply


$$
H_{n,k}^2>H_{n,k-1}H_{n,k+1}\qquad(1\le k\lt n).          \tag{G.27}
$$


**Theorem G6 (exact threshold, unique cardinality peak, one initial chord).** Put $Z_k=\lambda^kH_{n,k}$. Its successive ratios are strictly decreasing. Consequently its maximizers are either one cardinality or two consecutive cardinalities. A hard-cap optimum is obtained by increasing the cardinality while $\lambda H_{n,k+1}/H_{n,k}>1$, stopping at the cap or the first nonimproving step.

The exact no-action threshold is


$$
\lambda_{\rm crit}=\frac{H_{n,0}}{H_{n,1}}
    =\frac1{1+\kappa_n(x)(1-x)^2},                    \tag{G.28}
$$


where


$$
\kappa_n(x)=
 \begin{cases}
 2/(9x),&n=3m,\\
 2m/[3x(3m+1)],&n=3m+1,\\
 2[m(x+2)+1]/[3x(3m+2)(x+2)],&n=3m+2.
 \end{cases}                                         \tag{G.29}
$$


For $\lambda\lt\lambda_{\rm crit}$, choosing no twirls is uniquely optimal, irrespective of the available hard or expected budget. At equality, cardinalities zero and one tie and all later cardinalities are worse. For $\lambda>\lambda_{\rm crit}$, a one-twirl action strictly improves the passive guarantee, and any positive expected budget can obtain a strict improvement by mixing it with no action.

Moreover, the upper concave envelope of $Z_0,\ldots,Z_n$ on its useful increasing part consists of at most one initial chord from cardinality zero, followed by successive adjacent-cardinality line segments. Thus a generic search over all pairs of cardinalities is unnecessary.

**Proof.** Equations (G.27)–(G.29) follow from Newton's inequalities and direct extraction of the first two coefficients of (G.26). Strictly decreasing ratios give the unique-peak and threshold claims.

For the envelope statement, consider the Bernstein polynomial


$$
B_\lambda(t)=\sum_{k=0}^n\binom nk Z_k t^k(1-t)^{n-k}
             =(1-t)^n P\left(\frac{\lambda t}{1-t}\right).
$$


Because of (G.26), this polynomial is a product of real linear factors (constant factors are allowed). Its derivative has only real roots, by Rolle. Undoing the fractional-linear change of variable gives a real-rooted polynomial with Bernstein-normalized coefficients $Z_{k+1}-Z_k$. Explicitly,


$$
(1+z)^{n-1}B'_\lambda\!\left(\frac z{1+z}\right)
 =n\sum_{k=0}^{n-1}\binom{n-1}k(Z_{k+1}-Z_k)z^k.
$$


The possible degree loss only adds roots at $z=-1$. Newton's inequalities for this real-rooted polynomial show that the positive differences are log-concave. The positive differences form a prefix because the ratios of $Z$ decrease. A positive log-concave sequence is unimodal.

Let $K$ be the first global maximizing cardinality. If $K=0$, no action is optimal. Otherwise let


$$
k_* =\max\operatorname*{argmax}_{1\le j\le K}
          \frac{Z_j-Z_0}{j}.                         \tag{G.30}
$$


For a unimodal sequence of positive increments, this index is no earlier than the last increasing-increment phase: before that phase ends, appending the next increment cannot decrease the running average. Therefore all increments following $k_*$ decrease. The chord from zero to $k_*$ lies above every preceding point by its maximal-average definition; its slope is at least the next increment, again by maximality. The resulting chord followed by the successive segments is concave and touches every later point, proving it is the upper concave envelope. For an expected-budget inequality, stop at $K$ and extend the value constantly thereafter. $\square$

For the sparse family $f_n=1-a/n$ with fixed $a>0$, equation (G.29) gives $\kappa_n(x_n)\to2/9$; hence


$$
1-\lambda_{\rm crit}
     =\frac{8a^2}{9n^2}+O_a(n^{-3}).                  \tag{G.31}
$$


Thus any fixed extra primitive noise eventually makes zero control exactly optimal on that family, for every resource budget. This upgrades the baseline's critical-window observation to an exact global no-action statement for the homogeneous sparse-error regime.

### Boundary conventions

For $n=1$ or $x=1$, ideal twirling cannot improve the fidelity, so any positive added primitive noise makes no action optimal. At $x=0$, use the original coefficients directly; Theorems G1, G2, G4 and G5 do not exclude this boundary. Every ratio, strict threshold, one-twirl improvement and strict uniqueness assertion in Theorem G6 is restricted to $n\ge2$, $0\lt x\lt 1$. A one-sided limit of the threshold does not extend these strict conclusions: for example, when $n=6,x=0$, the first four signals $H_0,H_1,H_2,H_3$ all vanish, so one twirl gives no strict improvement for any positive $\lambda$.

## G.7. A universal no-go: approximation is not constant gain

The baseline passive bound is $L\ge(1+3X^{2/3})/4$, where $X=\prod_i(1-2\epsilon_i)$. Since the best ideal bilateral-Clifford guarantee is $W$, even a controller class larger than the subset class satisfies


$$
0\le W-L\le\frac34\left(Y-X^{2/3}\right).             \tag{G.32}
$$


Let $u=\max_i\epsilon_i\lt1/2$. Define


$$
d(\epsilon)=\log(1-4\epsilon/3)-\frac23\log(1-2\epsilon).
$$


Then $d(0)=0$ and


$$
d'(\epsilon)=\frac{8\epsilon}
                  {3(1-2\epsilon)(3-4\epsilon)}.
$$


Integrating using $\epsilon\le u$ gives


$$
0\le d(\epsilon)
 \le\frac{4\epsilon^2}{3(1-2u)(3-4u)}.
$$


Since $X^{2/3}=Y\exp(-\sum_i d(\epsilon_i))$, equations (G.32) and $1-e^{-s}\le s$ yield


$$
W-L\le\frac{Y\sum_i\epsilon_i^2}
               {(1-2u)(3-4u)}.                      \tag{G.33}
$$


The small-error leading coefficient of the right side is $(1/3)\sum_i\epsilon_i^2$, in agreement with the exact Taylor expansion $d(\epsilon)=4\epsilon^2/9+O(\epsilon^3)$.

If $A=\sum_i\epsilon_i$ stays bounded and $u\to0$, then $\sum_i\epsilon_i^2\le Au\to0$, and the maximal possible robust control gain tends to zero. Neither the dimension-free approximation theorem nor a fixed positive benchmark margin implies a constant gain on every sparse long-chain family. This distinction also applies to the interpretation of the sharp resource frontier.

## G.8. Interpretation and limitations

1. The new approximation problem changes the quantifier from a fixed homogeneous chain in a shrinking entanglement window to a uniform guarantee over every heterogeneous list and every length. The cost depends on required additive precision rather than length, and the constants are minimax sharp.
2. The independent randomized policy is explicit and admits an $O(n)$ certificate. Its expected-count condition is essential to the stated sharp constants. Replacing it by a hard cap needs a separate dependent-rounding analysis and is not claimed here.
3. The matching lower bounds already allow arbitrary distributions of subsets. Their homogeneous extremizers are deliberate adversarial witnesses, not the scope of the upper theorem.
4. The noise model is the baseline's identical, independent post-twirl depolarizing multiplier. Unknown, coherent, correlated, or link-dependent primitive errors are not covered by the sharp frontier without further assumptions.
5. These are constant-factor sharp approximation and noise laws, not a new physical protocol that beats the full-twirl benchmark or the passive sparse-chain no-go.



# Discussion and reproducibility

The results close three separate resource questions for a fixed repeater output. Exact calibration moments produce a parity-dependent robust value, finite access limits how rapidly the output functional can be learned under declared source promises, and noisy expected-count control produces a sharp approximation frontier. They share the Bell-return functional and explicit adverse constructions. Their different assumptions remain essential: an arbitrary calibrated source can have rare large error clusters that violate the statistical moment envelope, while the control-allocation upper bound needs independent input links.

The original exact-complexity conclusion remains precision-sensitive. Nothing here turns an exponentially small reduction gap into a robust promise-gap obstruction. The original randomized count saving remains a shrinking-margin result in its own regime. Part G proves a different, uniform approximation statement and a constant-margin noise obstruction; it does not relabel that earlier saving. None of the theorems optimizes general LOCC, entanglement distillation, waiting time, elementary-gate cost, throughput or key rate. The terminal observation channel and post-twirl primitive noise are separate models with separate parameters, despite the reused letter $\nu$ inside their respective parts.

The new constructions use standard classical ingredients where stated. Their significance must be assessed after subtracting the inherited exact games, endpoint occupancy laws, population-recovery framework and classical inequalities. The source register separates publisher text, author versions, full OCR, abstracts and unavailable material. A bounded search does not establish historical priority.

The reproducibility package reruns the seven preserved diagnostic programs and adds exact rational checks for the entire finite-calibration certificate, heterogeneous realizability, thinning identities, readout score norms, estimator moments, finite control geometry and explicit adversaries. High-precision calculations illustrate convergence to the analytically proved resource constants. Independent implementations are retained with their original scopes. Every finite computation is a diagnostic; the general proofs are the arguments in this manuscript.

# References

1. B. Davies, G. Avis and S. Wehner, *On the accuracy of twirled approximations in repeater chains*, arXiv:2509.16689v1 (2025). [Author text](https://arxiv.org/html/2509.16689v1). The explicit arXiv version identifies the source; a later HTML rendering date does not identify a new version. No formal journal publication was verified in this search.
2. K. Goodenough, T. Coopmans and D. Towsley, *On noise in swap ASAP repeater chains: exact analytics, distributions and tight approximations*, Quantum **9**, 1744 (2025). [DOI: 10.22331/q-2025-05-15-1744](https://doi.org/10.22331/q-2025-05-15-1744). [Author text](https://arxiv.org/html/2404.07146v5), Appendix C.
3. M. Horodecki, P. Horodecki and R. Horodecki, *Separability of mixed states: necessary and sufficient conditions*, Physics Letters A **223**, 1–8 (1996). [DOI: 10.1016/S0375-9601(96)00706-2](https://doi.org/10.1016/S0375-9601(96)00706-2). [Author version](https://arxiv.org/abs/quant-ph/9605038v2).
4. A. Ghosal, J. Ghai, T. Saha, S. Ghosh and M. Alimuddin, *Repeater-Based Quantum Communication Protocol: Maximizing Teleportation Fidelity with Minimal Entanglement*, Physical Review Letters **134**, 160803 (2025). [DOI: 10.1103/PhysRevLett.134.160803](https://doi.org/10.1103/PhysRevLett.134.160803). [Accepted author text](https://arxiv.org/html/2406.14216v2).
5. E. Shchukin and P. van Loock, *Optimal Entanglement Swapping in Quantum Repeaters*, Physical Review Letters **128**, 150502 (2022). [DOI: 10.1103/PhysRevLett.128.150502](https://doi.org/10.1103/PhysRevLett.128.150502). [Author text](https://arxiv.org/pdf/2109.00793).
6. R. M. Karp, *Reducibility among Combinatorial Problems*, in **Complexity of Computer Computations**, 85–103 (1972). [DOI: 10.1007/978-1-4684-2001-2_9](https://doi.org/10.1007/978-1-4684-2001-2_9). The standard NP-completeness of PARTITION is used; the reductions to fidelity decisions are proved here.
7. O. H. Ibarra and C. E. Kim, *Fast Approximation Algorithms for the Knapsack and Sum of Subset Problems*, Journal of the ACM **22**, 463–468 (1975). [DOI: 10.1145/321906.321909](https://doi.org/10.1145/321906.321909). Background for rounding and dynamic programming, not a source for the exact algorithm in Theorem A8.
8. A. K. Ramachandra and K. Natarajan, *Tight Probability Bounds with Pairwise Independence*, SIAM Journal on Discrete Mathematics **37**(2), 516–555 (2023). [DOI: 10.1137/21M1408294](https://doi.org/10.1137/21M1408294). [Author full text](https://www.arjunramachandra.com/_files/ugd/fca0b4_7826502081364bde9c31bcdef43be7ce.pdf), Eq. (4.13), $q=p$.
9. M. S. Anwar et al., *Practical implementations of twirl operations*, Physical Review A **71**, 032327 (2005). [DOI: 10.1103/PhysRevA.71.032327](https://doi.org/10.1103/PhysRevA.71.032327). [Author text](https://arxiv.org/pdf/quant-ph/0409142).
10. E. Schneidman, S. Still, M. J. Berry II and W. Bialek, *Network Information and Connected Correlations*, Physical Review Letters **91**, 238701 (2003). [DOI: 10.1103/PhysRevLett.91.238701](https://doi.org/10.1103/PhysRevLett.91.238701). [Author text](https://arxiv.org/pdf/physics/0307072).
11. S. N. Walck and D. W. Lyons, *Only n-Qubit Greenberger-Horne-Zeilinger States Are Undetermined by Their Reduced Density Matrices*, Physical Review Letters **100**, 050501 (2008). [DOI: 10.1103/PhysRevLett.100.050501](https://doi.org/10.1103/PhysRevLett.100.050501). [Author text](https://arxiv.org/pdf/0707.4428).
12. S. Pirandola, *Entanglement Reactivation in Separable Environments*, New Journal of Physics **15**, 113046 (2013). [DOI: 10.1088/1367-2630/15/11/113046](https://doi.org/10.1088/1367-2630/15/11/113046). [Author text](https://arxiv.org/pdf/1210.2119).
13. S. T. Flammia and J. J. Wallman, *Efficient estimation of Pauli channels*, ACM Transactions on Quantum Computing **1**(1), 1–32 (2020). [DOI: 10.1145/3408039](https://doi.org/10.1145/3408039). [Author text](https://arxiv.org/abs/1907.12976).
14. R. Harper, S. T. Flammia and J. J. Wallman, *Efficient learning of quantum noise*, Nature Physics **16**, 1184–1188 (2020). [DOI: 10.1038/s41567-020-0992-8](https://doi.org/10.1038/s41567-020-0992-8). [Author text](https://arxiv.org/pdf/1907.13022).
15. J. J. Wallman and J. Emerson, *Noise tailoring for scalable quantum computation via randomized compiling*, Physical Review A **94**, 052325 (2016). [DOI: 10.1103/PhysRevA.94.052325](https://doi.org/10.1103/PhysRevA.94.052325). [Author text](https://arxiv.org/pdf/1512.01098).

## Additional references for Parts E--G

- **[FO21]** Steven T. Flammia, Ryan O'Donnell, *Pauli Error Estimation via Population Recovery*, TQC 2021, LIPIcs 197, 8:1–8:16. [Source](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.TQC.2021.8). [DOI: 10.4230/LIPIcs.TQC.2021.8](https://doi.org/10.4230/LIPIcs.TQC.2021.8).
- **[OS26]** Ryan O'Donnell, Samvitti Sharma, *SPAM Tolerance for Pauli Error Estimation*, arXiv preprint; journal publication not verified. [Source](https://arxiv.org/abs/2510.00230).
- **[PSW17]** Yury Polyanskiy, Ananda Theertha Suresh, Yihong Wu, *Sample complexity of population recovery*, COLT 2017, PMLR 65:1589–1618. [Source](https://proceedings.mlr.press/v65/polyanskiy17a.html).
- **[DOS20]** Anindya De, Ryan O'Donnell, Rocco A. Servedio, *Sharp Bounds for Population Recovery*, Theory of Computing 16(6), 1–20. [Source](https://toc.cs.uchicago.edu/articles/v016a006/).
- **[PW26]** Yury Polyanskiy, Yihong Wu, *Dualizing Le Cam's method for functional estimation I: General theory*, Annals of Statistics 54(1), 1–24 (2026); verified from IMS official issue-PDF search index. [Source](https://people.lids.mit.edu/yp/homepage/data/dual2.pdf). [DOI: 10.1214/25-AOS2498](https://doi.org/10.1214/25-AOS2498).
- **[BEKK26]** Daniel Berend, Philip A. Ernst, Aryeh Kontorovich, Rishi Kumar, *Exact Expressions for the Maximal Probability that all k-wise Independent Bits are 1*, Journal of Theoretical Probability 39, article 58; online 2026-05-29. [Source](https://doi.org/10.1007/s10959-026-01487-4). [DOI: 10.1007/s10959-026-01487-4](https://doi.org/10.1007/s10959-026-01487-4).
- **[Wang25]** Zherui Jerry Wang, Joshua Carlo A. Casapao, Naphan Benchasattabuse, Ananda G. Maity, Jordi Tura, Akihito Soeda, Michal Hajdušek, Rodney Van Meter, David Elkouss, *Efficient graph-diagonal characterization of noisy states distributed over quantum networks via Bell sampling*, 2025. [Source](https://arxiv.org/abs/2512.06650).
- **[Du26]** Zhenyu Du, Jinchang Liu, Elias X. Huber, Zi-Wen Liu, Xiongfeng Ma, *Certifying Localizable Quantum Properties with Constant Sample Complexity*, Physical Review X 16, 041027, published 2026-10-27. [Source](https://journals.aps.org/prx/abstract/10.1103/rkl6-hfrn). [DOI: 10.1103/rkl6-hfrn](https://doi.org/10.1103/rkl6-hfrn).
- **[Freund26]** Freund, Miguel-Ramiro, Wallnöfer, Dür, *Limitations of Error Model Approximations in Quantum Network Simulation*, 2026. [Source](https://arxiv.org/abs/2607.00998).
- **[WGCE16]** Stephan Waeldchen, Janina Gertis, Earl T. Campbell, Jens Eisert, *Renormalizing Entanglement Distillation*, Physical Review Letters 116, 020502. [Source](https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.116.020502). [DOI: 10.1103/PhysRevLett.116.020502](https://doi.org/10.1103/PhysRevLett.116.020502).
- **[Mori96]** Tamás F. Móri, *Bonferroni inequalities and deviations of discrete distributions*, Journal of Applied Probability 33(1), 115–121, March 1996. [Source](https://www.cambridge.org/core/journals/journal-of-applied-probability/article/abs/bonferroni-inequalities-and-deviations-of-discrete-distributions/4456391B11532C2B5439B0E682AC3ECE). [DOI: 10.2307/3215268](https://doi.org/10.2307/3215268).
- **[TSMY25]** Kento Tsubouchi, Yosuke Mitsuhashi, Kunal Sharma, Nobuyuki Yoshioka, *Symmetric Clifford twirling for cost-optimal quantum error mitigation in early FTQC regime*, npj Quantum Information 11, article 104 (2025), published 16 June 2025. [Source](https://www.nature.com/articles/s41534-025-01050-9). [DOI: 10.1038/s41534-025-01050-9](https://doi.org/10.1038/s41534-025-01050-9).

Primary-source version and access limitations are recorded in the accompanying source register; a hosted author manuscript is not asserted to be byte-identical to the publisher edition.
