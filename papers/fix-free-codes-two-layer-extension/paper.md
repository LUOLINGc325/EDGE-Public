# Sharp two-layer extension and length sequences of Fibonacci growth for q-ary fix-free codes

目标读者为研究变长编码及组合构造的信息论读者。

## 摘要

We study the Kraft threshold $3/4$ with exact length counts. Any given fix-free code of maximum length $b$ can be extended by two lengths $c,c+d$ whenever $c\ge2b$ and $d\ge b$. These two inequalities are necessary for a guarantee uniform in the old code and the alphabet, as shown by a single alphabet of size twelve. If the first inequality fails but the second holds, we determine the optimal uniform cap on the old Kraft sum, exactly $1/4$. Neither the number of old lengths nor their distribution is restricted. For four lengths we also give constructions with no gap condition when the first length is one, and when the first divides all the others. A further construction treats short final shifts for separated boundary tests. For arbitrarily many lengths, we prove a Kraft bound of $37/50$ whenever each length from the third onward is at least the sum of the preceding two. The unrestricted four-length problem remains open in this work.

## 精确命题

Let $q\ge2$ be an integer. A finite set of nonempty words over $q$ letters is fix-free if no two distinct words are in a prefix or suffix relation. Each length-$j$ word has Kraft mass $q^{-j}$. We ask whether at most four distinct positive lengths with positive integer counts and total mass at most $3/4$ always have a realization using exactly the prescribed word counts and no other lengths.

We prove the following partial results, each at the stated budget with exact counts.

1. Theorem 2 extends any fixed code at maximum length at most $b$ by layers $c,L=c+d$ if $c\ge2b$ and $d\ge b$. Theorem 2B proves necessity for this universal guarantee. In particular any four lengths $a<b<c<L$ in that range work. For the first two layers choose the lexicographically first short words. Avoiding those words at the two ends of a random $b$-word are increasing events, so the joint probability is at least the square of the free probability $z$, hence at least $z-1/4$. Positive association follows from the one-coordinate covariance formula and conditioning successively on independent coordinates.
2. Theorem 3 realizes four lengths whenever $a=1$ or, more generally, $a$ divides $b,c,L$. Section 3C gives a further sufficient spacing condition on the distinct boundary positions.
3. Theorem 4 realizes four lengths when $c\ge2b+d$ and either $d\ge a$ or the shortest mass is at most $\lfloor q^2/4\rfloor/q^2$. Two additional ranges for dense shortest layers are given in Section 4E.
4. Theorem 5 permits arbitrarily many lengths under the sum condition at the reduced budget $37/50$. It uses only Lemma 1 and an exact rational certificate.
5. Theorem 6 shows that $d\ge b$ alone suffices at budget $3/4$ if the old code has mass at most $1/4$. This cap is sharp for every $b<c<2b$. It also gives a multiplicity criterion for the full budget under Fibonacci growth.

## 正文

### Introduction and prior work

The question asks for simultaneous instantaneous decoding in both directions. The original conjecture [1] is binary. The survey [2] records its finite-alphabet version. A central difficulty is that successively adding legal words can deplete the pool at a later length. Congero and Zeger [3] treat three binary lengths. Gao and Shan [4] give a three-length result for every alphabet in a preprint. We use neither result as a proof premise. Matrix representations of prefix and suffix overlaps, integer interpolation, lower bounds for separated layers, and fixed-count sampling have substantial precedents in [2–5].

An unrefereed public research log [5] gives particularly relevant extension results. In our notation its December 7 result for fixed codes assumes $3c/2\le L\le2c-b$, or one shared bit in binary with $c\ge2b$. It also treats very late adjacent layers under additional conditions. Its December 6 entry includes $c\ge6b$, $c+b\le L\le2c-2b$ and a separate high-mass result. Theorem 2 uses the same overlap count and the idea of filling incident rows and columns. The steps needed here include rounding for arbitrary graph supports, degree bounds with overlapping labels and a product-matrix construction for heterogeneous conditional probabilities. For example $c=2b+1$, $d=b$, $b\ge2$ gives overlapping labels outside the first displayed December 7 interval. Theorems 3 and 4 instead choose the initial code. The December 5 result in [5] allows arbitrary gaps with sufficiently large shortest length and lower bounds on the last two masses. These conditions do not enter our results. The cap in Theorem 6 concerns $c<2b$, where even achieving the first new count can fail. The $1/4$ threshold for the two simultaneous new demands uses the geometry of the conditional degree vectors. No priority claim is made.

All densities below use uniformly independent letters. $E$ denotes expectation, with sampling randomness explicitly distinguished when needed. Counts are converted to probabilities by dividing by the number of words at their own length. Local variable names are reset between theorems.

The distinction between extending every old code and choosing an old code is essential. Reference [5], December 7, also shows a one-word obstruction at binary gap three and gives a sufficient boundary condition for extending a half-mass code by sufficiently late layers at fixed gap. Our necessity argument retains the one-word test and propagates it by shifted sums of symbols, while our positive result is uniform at finite lengths. The first-mass range at least $\lceil q/2\rceil/q$ is already covered by Deppe and Schnettler as reported in [6, Theorem 1.41(2)]. We do not count that range as new. The two-variable exchange in Lemma 1 is an instance of the general pipage rounding method [7]. Its special content here is the residual arc classification and absolute error bound.

### 1. Fractional rounding on an overlap graph

A prefix of length $r$ comprises the first $r$ symbols. A suffix comprises the last $r$. An earlier code is held fixed. A word is legal if it begins and ends in no earlier codeword. Give eligible words of length $c$ weights $x_w\in[0,1]$ of prescribed integer sum. The fractional capacity at $L>c$ is the sum, over all legal $L$-words, of
$$
(1-x_{\mathrm{pref}_c})(1-x_{\mathrm{suff}_c}),
$$
where an ineligible index has weight zero. Equal indices give a square. Integral weights recover the actual count. Additional terms linear in the variables are allowed in the next lemma.

**Lemma 1.** For $L<2c$, a selection of the prescribed size loses at most $1/2$ in unnormalized capacity relative to this fractional expression. For $L\ge2c$ the quadratic term is constant at fixed size and there is no loss. When the objective takes integer values at integral selections, a fractional capacity at least an integer demand suffices.

Write $k=2c-L$. For $k>0$ regard each eligible word as a directed arc from its first $k$ symbols to its last $k$. The quadratic part sums products over ordered composable arcs, including repeated loops. Each composable ordered pair determines a unique legal $L$-word. This remains true with restricted pools and other fixed fractional layers when the union of variable pools is fix-free and compatible with the fixed code. For a pair of fractional entries, vary them with constant sum. The objective is convex along this line if the number of loops in the pair is at least the number of ordered cross adjacencies. In this case take the better endpoint, permanently making at least one entry integral. A loop always allows this exchange since mutual adjacency with it requires two loops.

When no such exchange remains, the fractional arcs are pairwise composable in at least one order and loopless. Given one arc $u\to v$, every other arc starts at $v$ or ends at $u$, at most one of each kind. A reverse pair excludes a third. Three remaining arcs form a directed triangle. A single fractional entry is impossible. For a pair, round to one arc with probabilities its two weights, preserving every linear term in expectation and losing at most $2x(1-x)\le1/2$. In a triangle of total one the loss is at most $1/3$ by the sum of squares. For total two, round the complements in the same way. Some outcome attains at least this expectation. For $k\le0$ the quadratic part is $q^{-k}(\sum x)^2$ and linear optimization at fixed integer size is immediate.

### 2. Extending an arbitrary fixed code

**Theorem 2.** Let any fixed fix-free code have words of lengths at most $b$. Let $c\ge2b$, $d\ge b$, and $L=c+d$. Any prescribed counts at $c,L$ keeping total Kraft sum at most $3/4$ can be appended without changing the old words.

Write $u=1-K$ for the old free mass, $e=u-1/2$, and $a$ for the new mass at $c$ in this section only. The density of legal $c$-words is $u^2$ by independence of the two length-$b$ boundaries. Thus $a\le u-1/4\le u^2$ fits. The same boundary count at $L$, now with the enlarged code, settles $d\ge c$. Otherwise put $k=c-d>0$, $M=q^k$, $D=q^d$. On each vertex of Lemma 1 divide incoming and outgoing weights by $D$, calling the resulting values $T_i,R_i$. Put $J=E(RT)$, with uniform averaging over the $M$ vertices. The available density at $L$ is
$$
u^2-2ua+J.
$$
Indeed each occupied prefix leaves an independent opposite boundary of size $b$, and similarly for the suffix. The composable pairs contribute $MD^2 J=q^LJ$. It suffices to prove $J\ge2ea-e^2$, automatic when $e\le0$.

**Long common block, $k>b$.** The eligible arcs run from vertices passing the old prefix test to those passing the old suffix test. Each eligible source has total outgoing capacity $u$ and each eligible sink has incoming capacity $u$, since $d\ge b$. Let $H$ be the intersection and $h=|H|/M\ge2u-1$.

If $u\ge3/4$, weight each arc by the average of its two endpoint indicators of membership in $H$. The mass is $uh$. For vertices in $H$ the sum of incoming and outgoing deficits below $u$, averaged over all vertices with zero outside $H$, is at most $u(u-h)$. Indeed there are $2u(u-h)$ outside incidences in normalized units, each accounting for at most a half-unit loss inside. Using $RT\ge u^2-u[(u-R)+(u-T)]$ on $H$ gives
$$
J\ge u^2(2h-u)\ge (uh)^2,
$$
since $(1-h)^2\le4(1-u)^2\le1-u$. Scale all weights down for $a\le uh$. For larger $a$ interpolate to full capacity. The deficit bound is affine under this interpolation, so its lower bound for $J$ suffices at both endpoints, the full endpoint giving $u^2h\ge2eu^2$.

If $u<3/4$, saturate both directions of one common vertex after another. If all are saturated, extra mass goes anywhere and $J=u^2h$ suffices. Otherwise let $j$ vertices be processed and $y$ be the additional mass at the next vertex. Then
$$
a\le 2uj/M+y,\qquad J\ge ju^2/M+My^2/4.
$$
Indeed $My\le2u$. Fill both directions to at least $My/2$ including previous weights. Each deficit can be filled and their sum costs at most $My$, with loops helping both sides. Use any remaining amount there. For $u\le2/3$, $u^2\ge4eu$ and $My^2/4-2ey\ge-4e^2/M\ge-e^2$ because $M\ge4$. For $2/3<u<3/4$, completing a square gives $J\ge ua/2-u^2/(4M)$. Subtracting $2ea-e^2$ and using $a\le u-1/4$ gives at least $u(3/4-u)/2-u^2/(4M)\ge0$, since $u$ is a multiple of $q^{-b}$ and $M\ge2q^b$.

**Short common block, $1\le k\le b$.** Let $\alpha_i$ be the conditional fraction passing the old prefix test given first block $i$, and $\beta_i$ the analogous fraction for the last block and suffix test. Both means are $u$. The length-$b$ boundaries of a $c$-word are disjoint. In cell $(i,j)$ there are exactly $q^{c-2k}\alpha_i\beta_j$ eligible words. Therefore choosing cell weights with capacity $\alpha_i\beta_j$ gives precisely the desired normalized degrees by row and column averaging, each chosen cell mass spread uniformly among its eligible words. The product-matrix assertion below completes Theorem 2 by Lemma 1. All parameters in its proof are local to that assertion.

### 2A. Heterogeneous product capacities

Let $1/2<u\le1$, $e=u-1/2$, $\lambda=2e$ and $0\le\alpha_i,\beta_i\le1$ on the same finite uniform space, with $E\alpha=E\beta=u$. A feasible matrix has $0\le w_{ij}\le\alpha_i\beta_j$. Its row and column means are $R_i,T_i$, its mass is $a=ER=ET$, and its objective is $J=E(RT)$. Put $S=\min(\alpha,\beta)$ and $\eta=ES\ge\lambda$.

**Lemma.** For any $0\le a\le\min(u\eta,\lambda)$, there exists a feasible matrix of mass $a$ satisfying $E(RT)\ge a^2$.

**Proof.** Let $t=u-\sqrt{u^2-a}$ so $a=2ut-t^2$. The bound $a\le\lambda$ implies $t\le\lambda$ since $\lambda\le u$ and $2u\lambda-\lambda^2=\lambda$. Thus $t\le a$. Use the matrix
$$
w_{ij}=\alpha_i\beta_j-(\alpha_i-X_i)(\beta_j-Y_j),
\qquad 0\le X\le\alpha,\quad 0\le Y\le\beta,\quad EX=EY=t.
$$
Its marginals $R_i=t\alpha_i+(u-t)X_i$ and $T_i=t\beta_i+(u-t)Y_i$ can be chosen independently in the respective intervals $[t\alpha_i,u\alpha_i]$ and $[t\beta_i,u\beta_i]$, provided both have mean $a$. Indeed, subtraction and division recover the required variables, unless $u=t=1$ in which case take the full matrix.

On $u S_i\ge a$ impose $R_i,T_i\ge a$, and on the complement impose $R_i,T_i\le a$. The original minima are at most $t\le a$, and the original maxima are both at least $u S_i$, so both modified intervals are nonempty. Each modified lower end is at most $a$ and each modified upper end at least $u S_i$, whose mean is $u\eta\ge a$. Interpolating between lower and upper ends for each vector separately achieves mean $a$. Then $(R_i-a)(T_i-a)\ge0$ pointwise, proving the claim.

**Lemma (large mass).** Every $a_*\le a\le u^2$, where $a_*=\eta(2u-\eta)$, admits $E(RT)\ge\lambda a-\lambda^2/4$.

Take the same star formula with $X=Y=S$, so $t=\eta$. Then
$$
E(RT)=\eta^2 E(\alpha\beta)+\eta(u-\eta) E[S(\alpha+\beta)]+(u-\eta)^2 E S^2=u\eta E(\alpha\beta)+u(u-\eta)ES^2.
$$
Here $S(\alpha+\beta)=S^2+\alpha\beta$. By $E(\alpha\beta)\ge \lambda$ and $ES^2\ge\eta^2$, the claimed surplus is at least
$$
(u-\eta)\eta(u\eta-\lambda)+\lambda^2/4
=(u\eta-\lambda/2)^2+(\lambda-u\eta)\eta^2\ge0,
$$
using the first expression for $u\eta\ge\lambda$ and the second otherwise. The remaining capacity is supported from $\alpha_i>\beta_i$ to $\alpha_j<\beta_j$, so linear interpolation to full capacity varies each product $R_iT_i$ affinely. The full matrix has $E(RT)=u^2 E(\alpha\beta)\ge u^2\lambda$, which completes this range.

**Lemma (a full product-matrix regime).** Put $V=\max(\alpha,\beta)$ and partition the indices into $A$ where $\alpha\ge\beta$ and $B$ where $\beta\ge\alpha$, assigning ties arbitrarily. Let $E_A,E_B$ mean expectation with indicator, not conditional expectation. Put $x=E_B S$, $y=E_A S$, so $x+y=\eta$. If $x,y\le\lambda$ and $u\eta\le\lambda$, every $0\le a\le u^2$ admits $E(RT)\ge\lambda a-\lambda^2/4$.

**Proof.** The case $u=1$ is immediate. Otherwise $\lambda<u$. Let $\delta_A=E_A(1-V)$ and $\delta_B=E_B(1-V)$, so $\delta=\delta_A+\delta_B=\eta-\lambda$. Write $D_I=E_I[S(1-V)]$. Start with all capacities filled except on $A\times B$. The mass is $a_0=u\eta-xy$, since the unfilled rows have total weight $u-x$ and the unfilled columns total weight $u-y$. On $A$ the row and column means are $(yV,uS)$ and on $B$ they are $(uS,xV)$. Thus
$$
J_0=u[y(y-D_A)+x(x-D_B)],\qquad
J_0-\lambda a_0+\lambda^2/4=
\frac{(x-y)^2+\delta^2}{4}+\frac{\lambda\eta\delta}{2}-u(yD_A+xD_B).
$$
Increasing an entry in $A\times B$ changes the objective $J-\lambda a$ at rate $u(S_i+S_j)-\lambda$ per unit of added mass, constant throughout, since the opposite marginals are saturated. On a row $i\in A$ with $uS_i>\lambda$ take the proportion $p_i=y(1-V_i)/[V_i(u-y)]$ of its residual capacity. Set $p_i=0$ otherwise. For $j\in B$ use $p'_j$ defined analogously with $x$ in place of $y$. These proportions lie in $[0,1]$ since $uV_i\ge uS_i>\lambda\ge y$ on active rows, and likewise for active columns. Use proportion $\max(p_i,p'_j)$ on each residual cell.

The total increase in mass is at most $y\delta_A+x\delta_B\le xy$, since $\delta=x+y-\lambda\le\min(x,y)$. For the objective, each selected cell contributes at least its residual mass times
$$
p_i(uS_i-\lambda)+p'_j(uS_j-\lambda)
$$
because when both are positive the rate pays both requested terms, and when just one is positive it pays that term. Summing gives a gain at least $u(yD_A+xD_B)-\lambda(y\delta_A+x\delta_B)$. The surplus at the new endpoint is at least
$$
\frac{(x-y)^2+\delta^2}{4}-\frac{\lambda |x-y|\delta}{2}\ge0.
$$
Its mass is at most $u\eta\le\lambda$, covered by the first lemma. The remaining capacities all lie in $A\times B$, so affine interpolation to the full matrix proves the result.

**Lemma (the asymmetric case).** Suppose $u\eta\le\lambda$ and $x>\lambda$ with the preceding notation. Then all $a\in[0,u^2]$ satisfy the same existence conclusion.

Since $u>1/2$, $x+y=\eta\le\lambda/u<2\lambda$. Hence $y<\lambda<x$ and $y<\delta=x+y-\lambda<x$. Set $z=xy/\delta$. We have
$$
y\le z\le\lambda,
$$
the second inequality following from $(x-\lambda)(y-\lambda)\le0$.
Keep the starting matrix with all capacities filled except on $A\times B$, and keep the preceding row proportions. For columns in $B$ with $uS_j>\lambda$ use
$$
p'_j=\frac{z(1-V_j)}{V_j(u-x)},
$$
and zero otherwise. Here $u<1$ since $x>\lambda$, and $x\le\eta\le\lambda/u<u$ since $(1-u)^2>0$. The proportions are at most one. Indeed,
$$
\begin{aligned}
(u-\lambda)xy-\lambda(u-x)\delta
&=(x-\lambda)[uy-\lambda(u-x)],\\
uy-\lambda(u-x)&=u\eta-\lambda u-(u-\lambda)x\\
&\le(1-u)(\lambda-x)<0.
\end{aligned}
$$
Consequently $z\le\lambda(u-x)/(u-\lambda)$, and on active columns $(1-V_j)/V_j\le(u-\lambda)/\lambda$.

Use the larger of the row and column proportions per cell. The total increase in mass is at most $y\delta_A+z\delta_B\le z\delta=xy$. Repeating the per-cell objective bound, the gain is at least
$$
u(yD_A+zD_B)-\lambda(y\delta_A+z\delta_B).
$$
Thus the deduction from $[(x-y)^2+\delta^2]/4+\lambda\eta\delta/2$ in the final surplus is at most
$$
u(x-z)D_B+\lambda(y\delta_A+z\delta_B)
\le ux(\delta-y)+\lambda xy,
$$
using $D_B\le\delta$ and $y\le z\le x$. Subtracting gives
$$
\frac{(x-y)^2+\delta^2}{4}+\frac{\lambda\eta\delta}{2}-ux(\delta-y)-\lambda xy
=\frac{\lambda^2}{4}-uy(\lambda-y)\ge(1-u)\frac{\lambda^2}{4}\ge0.
$$
The new endpoint thus has nonnegative surplus and mass at most $u\eta\le\lambda$. The first lemma covers every smaller mass, and the remaining capacities on $A\times B$ again allow affine interpolation up to the full matrix. The case $y>\lambda$ follows by transposition.

**Combined range.** These arguments cover all masses if $u\eta\le\lambda$. If $u\eta>\lambda$, the first lemma covers all $a\le\lambda$, and the large-mass lemma covers $a\ge a_*$. The intervening interval in this latter case is addressed separately by the $t\ge\lambda$ bound.

### The remaining interval $\lambda\le t\le\eta$

Here the scalar $t$ is the parameter of the star formula. This lemma applies for every $1/2<u<1$. It covers $\lambda\le a\le a_*$. Write $w=u-t$, $\delta=\eta-\lambda$, $V=\max(\alpha,\beta)$, $H=E(SV)$ and $J=E(RT)$. Take $X=Y=tS/\eta$ in the star formula. The identity $S(\alpha+\beta)=S^2+\alpha\beta$ yields
$$
J=t^2(\eta+w)\left(\frac{H}{\eta}+w\,\frac{E S^2}{\eta^2}\right).
$$
We need $J\ge C=\lambda t(2u-t)-\lambda^2/4$. First, $H\ge\lambda$, giving the bound
$$
J\ge t^2(\eta+w)(\lambda/\eta+w).
$$
Second, $E(1-V)=\delta$. The variance of $1-V$ is at most $\delta(1-\delta)$. By Cauchy–Schwarz with $s^2=\operatorname{Var}(S)$,
$$
H\ge\eta(1-\delta)-s\sqrt{\delta(1-\delta)} .
$$
For $w>0$, minimizing the quadratic in $s/\eta$ gives
$$
J\ge t^2(\eta+w)\left(1-\delta+w-\frac{\delta(1-\delta)}{4w}\right).
$$

Here is a finite rational certificate for the two bounds together. Set $X_0=\lambda$, $Y_0=(t-\lambda)/(1-u)$, $Z_0=(\eta-t)/w$. These coordinates run in the unit cube. If $w=0$ take $Z_0=0$. Equivalently $u=(1+X_0)/2$, $t=X_0+(1-X_0)Y_0/2$ and $\eta=t+wZ_0$. Define
$$
G=t^2(\eta+w)(\lambda+w\eta)-\eta C,
$$
$$
F=\frac{t^2(\eta+w)[4w(w+1-\delta)-\delta(1-\delta)]-4wC}{1-X_0}.
$$
The latter division cancels polynomially since both $w$ and $\delta$ are divisible by $1-X_0$. The following table gives the minimum tensor Bernstein coefficient of each polynomial after mapping the indicated box affinely onto unit-cube parameters. Unspecified coordinates have the full unit interval.

|Polynomial and box|Degrees|Coefficient count|Minimum|
|---|---|---:|---:|
|$F$, both $X_0,Y_0\le3/10$|$(4,5,3)$|120|0|
|$G$, $Y_0\ge3/10$|$(5,5,2)$|108|0|
|$G$, $X_0\ge3/10$|$(5,5,2)$|108|$2547/1600000$|

For exact replication expand the substituted polynomial into monomials with coefficients $c_j$ and multidegree $D$. For every index $0\le i\le D$ compute
$$
b_i=\sum_{j\le i} c_j\prod_{\nu=1}^3
\frac{\binom{i_\nu}{j_\nu}}{\binom{D_\nu}{j_\nu}}.
$$
The table is obtained by direct rational arithmetic using the accompanying [certificate](reproduction/bernstein.py). Indeed the polynomial equals the mean of $b_I$ for three independent binomial variables with sizes $D_\nu$ and success probabilities the three unit coordinates, by the binomial factorial moment identity (count the successful subsets of each size). This proves nonnegativity on each entire box. The first box has $w>0$ and uses the second bound for $J$, while the other two use the first bound. Thus all masses in this interval are covered.

Combining the lemmas, if $u\eta\le\lambda$ the block construction and its transpose cover every mass. Otherwise the first lemma goes up to $\lambda$, the present lemma reaches $a_*$ and the large-mass lemma reaches $u^2$. For $u=1$ take the constant matrix of value $a$. This proves the full product-matrix assertion.

### 2B. Exact boundary for preserving an arbitrary code

**Theorem 2B.** Fix positive integers $b<c<L=c+d$. The universal extension property of Theorem 2, quantified over all finite alphabets and all codes of maximum length $b$, holds if and only if $c\ge2b$ and $d\ge b$. Both failures already occur over the same alphabet of size 12 with only length $b$ in the old code. Both appended counts can be required positive. This concerns preservation of an arbitrary existing code. It imposes no obstruction to redesigning it.

For $c<2b$ put $s=c-b$. Map each of the twelve letters to one of four colors with equal fibers. Let a length-$b$ word be free if its colors at positions $0,s$ form one of the eight pairs in the following matrix, with rows and columns in order from 0 to 3.
$$
\begin{pmatrix}
1&0&1&1\\
0&1&1&1\\
0&0&1&0\\
0&0&0&1
\end{pmatrix}.
$$
All other $b$-words constitute the old code. Its mass is $1/2$. A $c$-word passes both tests precisely when its three independent colors at $0,s,2s$ give a two-step walk. The number of walks is the dot product of the column and row sums, $12$, so only $3/16$ of the $c$-words are legal. Request $12^c/4-1$ of them and $12^d$ last words. The budget is exact and the first request already fails.

For $c\ge2b$ but $d<b$, work over the additive group of residues modulo 12. Put $j=\lfloor(b-1)/d\rfloor\ge1$. Associate to a $b$-word $v$ the two residues
$$
U(v)=\sum_{i=0}^{j-1} v_{id},\qquad V(v)=\sum_{i=1}^{j}v_{id}.
$$
These are independent uniform residues under the uniform word law by conditioning on the interior summands. Fix a set of nine residues. Call a $b$-word free when $U,V$ are two distinct members of this set. The free density is $9\cdot8/12^2=1/2$. Take all other $b$-words as the old code. Request one $c$-word and $12^L/4-12^d$ last words.

Initially there are $12^L/4$ legal last words. For any legal $c$-word, let $v$ be its terminal $b$-word. Appending $d$ letters translates this terminal window by $d$. The new $U$ equals $V(v)$, while the new $V$ is uniform since $(j+1)d$ lies in $[b,b+d-1]$. Exactly $8\cdot12^{d-1}$ right extensions therefore pass both old tests. The same holds for left extensions by applying the inverse shift to the first $b$-word, using the new initial letter in $U$. At most one word is counted in both lists since $d<c$. Hence the loss on choosing any such word is at least $16\cdot12^{d-1}-1>12^d$. This contradicts the requested count.


**A binary consequence.** For $c\ge2b$, $d\ge3$, $b-d\ge2$ the latter obstruction also exists over the binary alphabet. When $b-d\ge3$, take three residue classes $r=0,1,2$ modulo $d$ and in each form the same pair of sums modulo two along the full chain of positions $r,r+d,\ldots<b$, excluding the last position for the first sum and the first position for the second. Each chain has at least two positions. The resulting independent uniform three-bit vectors are viewed as indices of an $8\times8$ array. As in the binary gap-three example in [5], take the free set on six indices per side with four diagonal pairs removed. It has 32 cells and every incident row and column has degree at least five. The shift passes the same vector from one side to the other, with three fresh bits in the next vector.

If $b-d=2$, use instead the first and last two bits of a $b$-word as the two indices. Allow the same three indices on each side. In their $3\times3$ square allow all middle strings, except that in two different diagonal cells remove half the middle strings each. This is possible since $b=d+2\ge5$. The free mass is $1/2$ and every active row and column allows at least $5/8$ of the remaining symbols. Translating by $d$ shares exactly the two indicated bits. In both constructions the one-word loss is at least $2(5/8)2^d-1>2^d$, sufficient for the same contradiction to extension. Thus the obstruction in [5] at $b=6,d=3$ propagates to all the indicated lengths.

### 3A. Endpoint lemma for whole cells

**Theorem.** Suppose the first length is one, $1<b<c<L$ and the alphabet has $q$ letters. Write $r,m,n,l$ for the respective counts. If $q^{b-2}$ divides $m$, $r>0$ and the total Kraft sum is at most $3/4$, all four counts are realizable. There is no restriction on the last two gaps or on the Kraft sum of the first two layers besides the total budget. In particular this holds for all counts at lengths $1,2,c,L$. Allowing any first length $a$ and taking $a$-blocks in place of letters proves the corresponding statement when $a$ divides all lengths and $q^{b-2a}$ divides $m$.

#### Construction

Use any $r$ letters as the first layer. Put $T$ equal to the remaining $t=q-r$ letters and put $M=m/q^{b-2}$. Set
$$
w=r/q,\quad z=1-w,\quad p=M/q^2,\quad A=z-p .
$$
We have $A\ge1/4$, $z^2\ge z-1/4\ge p$. When $M=0$, one may use the formulas below with the graph empty and omit quantities divided by $p$.

Take a symmetric zero-one matrix $R$ on $T$, loops allowed, with $M$ ones and row counts as equal as possible. Here is a construction. Write $M=kt+j$, $0\le j<t$. For $M=t^2$ use all entries. Otherwise if $kt$ is even there is a loopless symmetric $k$-regular matrix, using the nearest $\lfloor k/2\rfloor$ neighbours on either side on a cycle of size $t$ and the antipodal matching when $k$ is odd. Add $j$ loops. If $kt$ is odd, $k$ and $t$ are odd, so there is a loopless symmetric $(k+1)$-regular matrix. To obtain $M$ ones by deleting $t-j$ entries, delete $\lfloor(t-j)/2\rfloor$ disjoint undirected edges from the nearest-neighbour cycle. If $t-j$ is odd, instead delete $\lceil(t-j)/2\rceil$ disjoint edges and restore one loop at an affected vertex. This last recipe needs $\lceil(t-j)/2\rceil\le\lfloor t/2\rfloor$. In the remaining case $j=0$ use a loopless $(k-1)$-regular matrix and add every loop.

Extend $R$ by zeros outside $T$. Take all $b$-words with first and last letters forming an entry of $R$ as the second layer. This gives exactly $m$ legal words. For independent uniform letters $(X_i)$, set $h=b-1$, $s=c-b$, $d=L-c$, and
$$
f_i=1_T(X_i)-R(X_i,X_{i+h}),\qquad
g_i=1_T(X_{i+h})-R(X_i,X_{i+h}).
$$
These indicate absence of early prefixes and suffixes. They both have mean $A$ and are exchanged by reversal.

Write $\beta(x)=q^{-1}\sum_y R(x,y)$, $a(x)=z-\beta(x)$, and denote uniform letter averaging by $E$. Thus $E\beta=p$, $Ea=A$ and $\sigma_*=Ea^2\ge A^2$. For $p>0$ set $\theta=E\beta^2/p$ and $v=\theta-p$. Then $0\le v\le w$. Indeed, with $u=M/t=k+\eta$, $0\le\eta<1$,
$$
v=\frac{wu+\eta(1-\eta)/u}{q}.
$$
For $0<u<1$ one has $\eta(1-\eta)\le u(1-u/q)$; for $1\le u\le q-1$, $u(1-u/q)\ge1/2$. This proves the bound using $qw=r\ge1$. In particular
$$
H=E[f_0 f_h]=E[a(X)1_T(X)(1-\beta(X))]=\sigma_*-wp\le A^2 .
$$

#### All overlaps

The fraction of available $c$-words is $\sigma=E[f_0g_s]$, which is $\sigma_*$ when $s=h$ and $A^2$ otherwise. Since $\sigma\ge A^2\ge A-1/4$, one can give each legal $c$-word the fractional weight $\rho=n/(q^c\sigma)\in[0,1]$. The resulting normalized fractional last capacity (a square for identical endpoints, including loops) is
$$
C=E[f_0(1-\rho g_s)g_{s+d}(1-\rho f_d)] .
$$
We show that $C\ge A-1/4-\rho\sigma$. In all but one auxiliary bound we will prove the stronger $C\ge(A-\rho\sigma)^2$. Put $Y=f_0(1-\rho g_s)$ and $Z=g_{s+d}(1-\rho f_d)$. Under the reflection $i\mapsto s+d+h-i$ the factors are interchanged. Their coordinate supports are $\{0,h,s,s+h\}$ and $\{d,d+h,s+d,s+d+h\}$. Disjoint supports give equality with the square. If exactly one index is shared it is fixed under reflection, and conditional independence and identical conditional means give the square bound by Jensen. For $d\ne s,h$ at most one index is shared. Indeed the possible positive differences besides $s,h$ are $s+h$ and $|s-h|$, each with multiplicity at most one if it differs from $s,h$.

If $d=h\ne s$, $\sigma=A^2$ and
$$
C=A^2-2\rho A H+\rho^2 E[f_0 f_h g_s g_{s+h}] .
$$
The displayed linear term uses independence of $g_{s+h}$ from $(f_0,f_h)$, and reversal. The last expectation is at least $H^2$, since the two reflected pairs have coordinate supports $\{0,h,2h\}$ and $\{s,s+h,s+2h\}$, disjoint except for their common centre when $s=2h$. Thus $C\ge(A-\rho H)^2\ge(A-\rho\sigma)^2$.

If $d=s\ne h$, the middle pair $(f_s,g_s)$ is independent of $(f_0,g_{2s})$. With $J=E[f_0g_{2s}]\ge A^2$ and $R_0=E[f_s g_s]=z^2-p$, we have
$$
C=J(1-2\rho A+\rho^2R_0).
$$
The factor in parentheses is nonnegative. If $A\ge1/2$ then $R_0-A^2=p(2z-1-p)\ge0$, giving the square bound. If $A\le1/2$, then $C\ge A^2-2\rho A^3\ge A-1/4-\rho A^2$.

Finally let $d=s=h$. Then $\sigma=\sigma_*$. For independent $X,Y$ put
$$
\lambda=E[a(X)a(Y)R(X,Y)],\qquad
\tau=p(2z-1)-E\beta^2.
$$
Let $F=E[a(X)a(Y)(1_T(X)-R(X,Y))]$ and $U=E[a(X)a(Y)(1_T(X)-R(X,Y))(1_T(Y)-R(X,Y))]$. Conditioning on the middle two letters gives
$$
C=A^2-2\rho F+\rho^2 U.
$$
Now $F=A(z^2-p)-\lambda$, $A-\sigma=zw+\tau$ and $z^2-p-\sigma=\tau$. Hence $D=A\sigma-F=\lambda-A\tau$. Also
$$
2D+U-\sigma^2=z^2w^2+\lambda-(zw+\tau)^2 = \lambda-2zw\tau-\tau^2 .
$$
Indeed at $\rho=1$ the two middle positions must either both lie outside $T$ or form an edge in $R$. It suffices to show $D\ge0$ and $2D+U-\sigma^2\ge0$, since $C-(A-\rho\sigma)^2=2\rho(1-\rho)D+\rho^2(2D+U-\sigma^2)$.

If $\tau\le0$, both inequalities follow from $\lambda\ge0$ and $zw+\tau=A-\sigma\ge0$. Otherwise $p>0$, $z>1/2$ and $w<1/2$. Put $\phi=z-\theta=A-v$, so $\tau=p(\phi-w)>0$. In a uniform directed edge of $R$ either end has mean $\beta$ equal to $\theta$. The endpoint degrees range over an interval of length at most $1/q$. Cauchy–Schwarz and the interval variance bound therefore imply
$$
\lambda/p\ge \phi^2-1/(4q^2)\ge \phi^2-w^2/4.
$$
Consequently
$$
D/p\ge Aw-\phi v-w^2/4\ge (A-\phi)w-w^2/4
$$
where the last bound alone may be insufficient. Instead, if $v\ge w/4$, the last expression is nonnegative. If $v<w/4$, then $\phi v\le Aw/4$ and $A\ge1/4>w/3$, which also suffices. Further,
$$
(2D+U-\sigma^2)/p\ge (1-p)(\phi-w)^2+2w^2(\phi-w)+3w^2/4\ge0 .
$$
This proves the square bound in the last case and completes the fractional estimate.

#### Passage to exact counts

The fractional $c$-weights have integer sum $n$. If $d\ge c$, the last capacity is exactly $(A-n/q^c)^2$ after any integral choice by disjointness. Otherwise use pair rounding in the overlap graph (arcs from the $(c-d)$-prefix to the $(c-d)$-suffix). The unnormalized loss is at most $1/2$ by the clique rounding argument. Since the integral last count is at most $q^L(A-1/4-\rho\sigma)$, the remaining integer capacity is sufficient. Select the required number of last words.

### 3B. Theorem 3 for four lengths beginning at one

**Theorem.** Let $q\ge2$, and let the lengths be $1<b<c<L$, with counts $r,m,n,l$ respectively. Assume $r,m,n,l>0$ and $r/q+m/q^b+n/q^c+l/q^L\le3/4$. All four counts are realizable by a fix-free code. The same conclusion follows by blocking for lengths $a,b,c,L$ whenever $a$ divides the other three lengths. The proof uses the common fractional rounding lemma and the endpoint lemma in Section 3A. No separation is needed on $s=c-b$, $d=L-c$ or $h=b-1$.

Write $T$ for the $t=q-r$ remaining letters, $z=t/q$, $w=1-z$, and $N=n/q^c$. If $z\le1/2$, greedily use words starting and ending in $T$. At every later length and for total previously added Kraft mass $u$ beyond the first layer, the remaining fraction is at least $z^2-2zu\ge z-1/4-u$, by the union bound and independence of the opposite end. We assume $z>1/2$ below. In particular $q\ge3$.

#### 1. Endpoint reserve and notation

Put $Q=q^{b-2}$, $M=\lceil m/Q\rceil$, $p=M/q^2$, $\kappa=m/(MQ)$, $\delta=(1-\kappa)p<q^{-2}$ and $A=z-p$. The true free mass is $B=A+\delta$ after the first two layers. Since $q^2(z-1/4)\le t^2$, $M\le t^2$. Take the symmetric almost regular graph $R$ with $M$ ordered pairs on $T$ from the endpoint lemma, ensuring there is at least one loop. If necessary replace the two orientations of one edge by the two corresponding loops, preserving degrees. Use all $MQ$ words with endpoint pairs in $R$ as a reserve. Adopt $f_i,g_i,a,\beta,\sigma_*,H,v$ from that lemma. In particular
$$
\sigma=E[f_0g_s]=\begin{cases}\sigma_* &s=h,\\ A^2&s\ne h,\end{cases}
\quad H=A^2-P,\quad P=p(w-v)\ge0 .
$$
These identities, including the degree estimate $v\le w$, use only $t\le q-1$ and $M\le t^2$. When $N\le\sigma$, assign weight $\kappa$ to each reserve word and weight $\rho=N/\sigma$ to each $c$-word avoiding the full reserve and the first layer. These two pools are completely compatible. Write $f_i^*=1_T(X_i)-\kappa R(X_i,X_{i+h})$, and likewise $g_i^*$. The fractional final capacity is
$$
C=E[(f_0^*-\rho f_0g_s)(g_{s+d}^*-\rho g_{s+d} f_d)] .
$$
A lower bound $C\ge B-1/4-N$ suffices.

#### 2. The coincident gaps $d=s=h$

For this case dispense with the reserve altogether. Instead prescribe an integer symmetric endpoint matrix with entries between zero and $Q$, total $m$ and row degrees differing by at most one. Put $\lfloor m/t^2\rfloor$ on each pair in $T^2$, and add the almost regular symmetric zero-one matrix for the remainder. For each pair take exactly the indicated number of interior strings, in any fashion. The resulting genuine early code satisfies the endpoint lemma for this collision by averaging over the disjoint interiors of the three windows beginning at $0,h,2h$. Specifically take $p=m/q^b$ and $A=z-p$ temporarily here, and use the endpoint matrix divided by $Q$ as the probability matrix $R$. Each of $f_i,g_i$ is still the actual indicator, but conditional on the two endpoints its forbidden event has probability $R$. In the central product $f_hg_h$ the two factors refer to the same event, so the conditional mean is $1_T(X_h)1_T(X_{2h})-R(X_h,X_{2h})$, without squaring $R$. The calculation of $F,U,\lambda$ in the endpoint lemma therefore remains identical, with endpoint sampling weighted by this matrix. The degree spread is at most $1/(qQ)$. Its $v\le w$ estimate follows by writing $u=m/t=k+\eta$, for then
$$
v=\frac{wu+\eta(1-\eta)/u}{qQ},\qquad
\eta(1-\eta)\le u(1-u/(qQ)).
$$
Here $u\le(q-1)Q$, and the inequality follows as in the endpoint lemma by treating $u<1$ and $u\ge1$ separately. The endpoint proof gives $\sigma\ge A^2$ and the desired square bound. Only the $c$ layer needs rounding.

#### 3. The reserve case $N\le\sigma$, excluding $d=s=h$

If $d\notin\{s,h\}$ the two factors defining $C$ are reflections, sharing at most one coordinate, so $C\ge(B-N)^2$ as in the endpoint lemma.

If $d=s\ne h$, put $V=\sigma_*-A^2$ when $2s=h$ and $V=0$ otherwise. The middle pair is independent of the outer pair, giving exactly
$$
C=B^2-2\rho A^2 B+\rho^2 A^2 R_0+V(\kappa^2-2\rho\kappa A+\rho^2R_0),\qquad R_0=z^2-p .
$$
For $R_0\ge A^2$ this gives $C\ge(B-N)^2$. Otherwise $p>2z-1\ge1/q$, $\kappa>1-1/q\ge2(1-z)>2A$, and $B<1-z+q^{-2}<1/2$. Thus the parenthesis is nonnegative, and $C\ge B^2-2BN\ge B-1/4-N$.

If $d=h\ne s$, conditioning on the shared endpoint gives $E[f_0^* f_h]=AB-\kappa P$. The two reflected pairs in the quadratic term give at least $H^2$, as in the endpoint lemma. Hence, with $x=B-N-1/2$,
$$
C-(B-1/4-N)\ge(x+\rho P)^2+2\rho P(1/2-z(1-\kappa)).
$$
This is sufficient except possibly when $\kappa<1-1/(2z)<1/2$. That requires $M=1$. The next section treats that exception directly.

#### 4. A sparse reserve exception at $d=h\ne s$

Now use exactly $m$ words beginning and ending at one fixed letter $u\in T$, so that their true fraction is $e=m/q^b=\kappa/q^2$. We still have $B=z-e$. In this section write $R_i$ for the actual indicator of membership in these words and use $f_i=1_T(X_i)-R_i$, $g_i=1_T(X_{i+h})-R_i$. Put
$$
b_0=qe,\quad a_0=z-b_0,\quad H_0=E[f_0f_h]=z^2-e-a_0e=B^2-V_0,
\qquad V_0=e(w-b_0+e)\ge0 .
$$
Let $S=E[f_0g_s]$, $F=E[f_0 f_h g_{s+h}]$, $F'=E[f_0 g_s g_{s+h}]$, $U=E[f_0 f_h g_s g_{s+h}]$.

For $s>h$ order the letters with $u$ greatest, and take the lexicographically largest $m$ interiors. Then $S=B^2$, $F=F'=BH_0$. Integrating out the first and last letters and expanding the two central factors gives
$$
U=(z^2-e)^2-2a_0 e(z^2-e)+a_0^2 E[R_hR_s]\ge H_0^2 .
$$
Here $R_h,R_s$ are increasing events under a product measure, so their intersection has probability at least $e^2$. The association fact used here and below follows by induction on the number of coordinates, conditioning on one coordinate at a time. On one coordinate it follows by averaging the product of the two function differences at independent samples.

For $s<h$ insist that interior offsets $s,h-s$ both avoid $u$. This leaves at least $(1-1/q)^2 Q>m$ possibilities. From them take the $m$ strings minimizing the sum of the two indicators that these positions are in $T$, counting the same position twice in the score if the two offsets coincide. Their average sum is at most $2(t-1)/(q-1)=2(z-\gamma)$, where $\gamma=w/(q-1)$. Membership indicators $R_i$ at offsets differing by $s$ or $h-s$ cannot simultaneously equal one. Consequently
$$
S=z^2-2ze=B^2-e^2,\qquad
F=F'=zH_0-(z^2-e)e,\qquad
U\ge (z^2-e)^2-2z a_0 e(z-\gamma).
$$
For the middle identities, expand $g_{s+h}$ in $F$ and use $R_h R_{s+h}=0$ to obtain $E[f_0 f_h R_{s+h}]=(z^2-e)e$. The reversal gives $F'$ for the reversed set, with the same formula. For the last inequality expand the central two factors. The term without $R_s,R_h$ is $(z^2-e)^2$ and their joint term vanishes. In the term with $R_h$, the expectation of $f_0$ conditional on $X_h=u$ equals $a_0$. At $X_{s+h}\ne u$ the conditional mean of $g_{s+h}$ is $z$, leaving the indicator at offset $s$ in the interior of $R_h$. The other term gives offset $h-s$ by reversal. This proves the bound independently of any symmetry of the chosen interior set.

Here $U\ge H_0^2$ since $2z\gamma\ge2/q^2>(2+a_0)e$. Also $F\le BH_0$ because $BH_0-F=e(z^2-e-H_0)=a_0 e^2$. Finally $S\ge H_0$ since $V_0-e^2=e(w-b_0)\ge0$. The bound $S\ge B-1/4$ follows from $z-1/2\ge 2e$: this holds for $q\ge4$ from $e<1/(2q^2)$, and for $q=3$ from $\kappa<1-1/(2z)=1/4$. Thus in both cases use the actual pool at fraction $\xi=N/S$, obtaining
$$
B^2-\xi(F+F')+\xi^2U\ge(B-\xi H_0)^2\ge(B-N)^2 .
$$
Only the $c$ layer needs rounding here.

#### 5. Overflow $N>\sigma$

Now $\delta>0$, $d=s=h$ remains excluded. Take the whole reserve at first, and all $c$ candidates compatible with it. Let $C_0$ denote the resulting normalized last capacity. The endpoint calculations with $\rho=1$ give
$$
C_0-(A-1/4-\sigma)\ge1/16 .
$$
Indeed, whenever the square bound holds this follows from $A-\sigma\le A-A^2\le1/4$. The only possibly weaker case is $d=s\ne h$, $R_0<A^2$. There $\sigma=A^2$, and the deficit below $(A-A^2)^2$ is at most $A^2p(w-A)\le A^2(1/2-A)^2$, using $(z-A)(1-z-A)\le(1/2-A)^2$. Since $A<1/2$, this is absorbed by $(1/2-A+A^2)^2-1/16\ge(1/2)(1/2-A)^2$. These endpoint computations use only $M\le t^2$, even if the temporary reserve exceeds the budget. More explicitly, $A\ge1/4$ unless $q$ is odd and $M=\lceil q^2(z-1/4)\rceil$, in which event $A=1/4-1/(4q^2)$. The only place in the endpoint computations where the lower bound is used is the coincident gap $d=s=h$, already excluded.

Delete exactly $\delta q^b$ words at one loop $(u,u)$ of $R$. Choose the remaining interiors as an upper set in the coordinatewise order, with the following order on letters. The forbidden first letters come first, then the letters in $T$ by increasing endpoint degree. Place $u$ first among its degree ties. The averaged row counts, and likewise column counts, after any partial deletion from $(u,u)$ are nondecreasing in this order, since a full pair weighs one in the matrix of endpoint probabilities. The same holds conditional on any specified set of interior positions.

The new fraction of legal $c$ candidates is at least $B^2$. Indeed for the two actual early membership indicators $R_0',R_s'$ of length $b$ we have $E[R_0'R_s']\ge(p-\delta)^2$. If their windows overlap, condition on their common coordinates. The first and last outer letters are still free, so the conditional expectations are nondecreasing in each shared coordinate by the endpoint ordering and the interior upper set. Use product association as in Section 4. Expanding $E[(1_T(X_0)-R_0')(1_T(X_{s+h})-R_s')]$ proves the claim. Thus at least $N$ is available. Choose the additional fraction $N-\sigma$ from the newly legal words. Each such word already had a forbidden prefix or a forbidden suffix before deletion. Its addition can therefore destroy at most $q^d$ of the original final words, as at least one endpoint was already unavailable. More precisely, after deletion and before adding the extra $c$ words, additional final words could have become available. In the orientation where an endpoint was newly opened, such words may also be destroyed. The argument using only $C_0$ disregards these gains, giving at least $C_0-(N-\sigma)$. This suffices for $q\ge4$ since $\delta<q^{-2}\le1/16$.

#### 6. Ternary overflow

Here $t=2$. Identify $T=\{1,2\}$, and use the following graphs for $M=1,2,3,4$ respectively:
$$
\{22\},\quad \{11,22\},\quad \{12,21,22\},\quad T^2 .
$$
Delete part of the loop $22$ as above, using the specified order with $2$ first among its degree ties, which need not be numeric order. Put $V=R\setminus\{22\}$, $B_0=z-(M-1)/9$, $\epsilon=1/9-\delta$, $\nu=N-\sigma>0$, $U=B_0-1/4-\sigma$. Thus $B=B_0-\epsilon$, and the desired normalized capacity is $U-\epsilon-\nu$. For any choice of extras the capacity is at least $C_0-(2/3)\nu$, since in the one orientation where an original word can be destroyed the opposite outer letter still has to be in $T$. This suffices unless
$$
0\le\epsilon<U-C_0,\qquad 0<\nu\le\min(U-\epsilon,3(U-C_0-\epsilon)).
$$

In this remaining interval we use fractional weights on the extras followed by one rounding. For $J=R,V$ denote the early free indicators by $f_i(J),g_i(J)$, and put
$$
E_0=f_0(R)g_s(R),\quad E_d=f_d(R)g_{s+d}(R),\quad
Y_J=f_0(J)-E_0,\quad Z_J=g_{s+d}(J)-E_d.
$$
The quantities needed are
$$
\sigma=E E_0,\quad C_0=E[Y_R Z_R],\quad G=E[Y_V Z_V],\quad
D=2E[(f_0(V)g_s(V)-E_0)Z_V].
$$
$G$ is the capacity when the entire loop is deleted with the old $c$ pool fixed. Retaining the fraction $\epsilon$ of actual words instead loses at most $4\epsilon/3$, by the opposite-letter condition. For $d=h$ a more precise loss bound is available. Indeed for any retained prefix, $X_h=2$ is fixed and all other coordinates in $Z_V$ are to the right. As $s\ne h$, the conditional expectation is
$$
E[Z_V\mid X_h=2]=B_0-A(1-\beta(2))=1/9+A\beta(2).
$$
Use this conditional bound on both orientations. The loss estimate is obtained by using the actual value $1/9+A\beta(2)$ on both sides.

The extras pool has mass at least $B^2-\sigma$. Give all these words the same fractional weight with total normalized mass $\nu$. The linear coefficient of capacity loss per unit normalized mass is at most
$$
P=\min(4/3,D/(B^2-\sigma)).
$$
Indeed each orientation costs at most $2/3$ by the opposite-letter condition. The actual extras pool is contained in the full-deletion extras pool, and each actual opposite free indicator before adding extras is at most its full-deletion counterpart. Reversal gives equal contributions for the full-deletion bound. The quadratic term in the extras weight is nonnegative.

Here are exact finite details verifying sufficiency. The eight coordinates $0,h,s,s+h,d,d+h,s+d,s+d+h$ have only ten equality patterns outside $s=d=h$. If $s=h$, the remaining possibilities are $d=2h$ and generic. If $s\ne h$, the possibilities are $d=s$, $d=h$, $d=s+h$, $d=|s-h|$ or generic. Split $d=s$ when $h=2s$ and $d=h$ when $s=2h$. For $d=|s-h|$ outside these exceptions split by which is greater. These give the ten representatives in the script. On each pattern obtain $C_0,G,D,\sigma$ exactly by summing over all assignments to the distinct coordinates, at most $3^8$.

Whenever $U>C_0$, split $[0,U-C_0]$ into 256 equal intervals $[e_0,e_1]$. On each such interval take $P_*=\min(4/3,D/((B_0-e_1)^2-\sigma))$ and $W=\min(U-e_0,3(U-C_0-e_0))$. Set $k=4/3$ for $d\ne h$, and $k=2(1/9+A\beta(2))$ otherwise. The fractional capacity minus the target is at least
$$
G-U+\min((1-k)e_0,(1-k)e_1)-\max(0,P_*-1) W.
$$
The companion script ternary.py verifies positive denominators and positive bounds using integer fractions only. This finite calculation is part of the proof for arbitrary lengths, since the coordinate patterns exhaust all possibilities and the intervals cover the entire real parameter range.

#### 7. Rounding

All single-pool applications use the shared rounding lemma, losing at most half one last word. In Section 3 there may be two fractional pools. First round the $b$ pool, then the $c$ pool, with the other fixed in each step. Interaction with the fixed pool is linear and the pools are compatible. Loss is at most one last word in total. If $q$ is odd, the target $q^L(B-1/4-N)$ is nonintegral, so this suffices. For even $q\ge4$, if $L\ge 2b$ there is no first-round loss since the $b$ self-interaction is constant at fixed mass. If $L<2b$ then $2c-L\ge3$. An integral $c$ pool needs no rounding. Otherwise its size is $q^c\sigma\ge q^c/16$ as $A\ge1/4$ for even $q$. If equality $q^c\sigma=4q^d$ were possible at $q=4$, one would have $A=1/4$, hence $N<\delta\le1/16$. Here the first pool is nonempty. In this borderline size case the number of $c$-words incident at either of two overlap vertices is strictly less than $4q^d$ since the full pair of opposite arcs is counted in both directions. Thus always, when a pair of opposite nonloop arcs exists in the pool, there is a third arc disjoint from their endpoints. Along the direction $+1,+1,-2$ on these three initially fractional variables the capacity is strictly convex. Moving to a better extreme point earns a strictly positive gain before applying the half-unit bound. With no pair of opposite arcs the residual rounding loss is at most $1/3$. This gives strict loss below one in every needed case.

### 3C. A spacing condition without divisibility

For first length $a$ put $h=b-a$, $s=c-b$, $d=L-c$. Suppose distinct positions in
$$
0,\ h,\ s,\ h+s,\ d,\ d+h,\ d+s,\ d+s+h
$$
are at pairwise distances at least $a$. In the sparse exception $d=h,\ s<h$ also require $|h-2s|$ to vanish or be at least $a$. Then the same conclusion holds with arbitrary counts.

Use length-$a$ boundary blocks as letters of an alphabet of size $Q_0=q^a$. There are $q^{b-2a}$ choices of the interior of a $b$-word. The listed blocks are identical or independent as indicated by their starting points, so all calculations involving endpoint graphs and the reserve apply with those substitutions. For the equal-gaps proof the three interiors are disjoint. In the sparse exception with $s>h$ the two end blocks of the middle windows are separated as required by $s-h\ge a$. The comparison of the two interior events uses the coordinatewise order of the original letters, choosing the fixed block to be the largest string in that order. With $s<h$ the two restricted interior blocks are disjoint or identical by the extra condition. In the overflow argument relabel the endpoint blocks in the order specified there, assigning them in lexicographic order over the original alphabet. The degree order and the order for the retained interiors are then increasing in each underlying symbol. When the two $b$-windows overlap, their outer blocks lie outside the intersection since $s\ge a$. In fact if $s<h$ the overlap contains both inner endpoint blocks, as $h-s\ge a$. The conditional monotonicity proof therefore applies even when the interior length is not a multiple of $a$.

The reserve deletion costs and capacities use the new alphabet size. The ternary exception requires $q^a=3$, hence $a=1$. The rounding graphs still use the original letters. If $L<2b$, then $a+h-s-d>0$, hence $h\ge s+d$ by the spacing condition. Thus $2c-L\ge3a$, and the pool in the strict rounding argument has size at least $q^c/16\ge4q^d$ for even $Q_0\ge4$. The parity argument is unchanged. This proves the extension.

### 4. Choice of early layers for separated boundaries

**Theorem 4.** Write $a<b<c<c+d$ for the four lengths, and suppose $c\ge2b+d$. The prescribed counts are realizable at total mass at most $3/4$ whenever $d\ge a$ or the first mass is at most $\lfloor q^2/4\rfloor/q^2$.

Let $K$ be the mass of the selected first two layers, $A=1-K$. In a random stream let $P_j,Q_j$ indicate that the $b$-window beginning at offset $j$ passes, respectively, the prefix and suffix test against those layers. Write $B=E P_0P_d$, $B'=E Q_0 Q_d$. The legal $c$-pool has density $A^2$. Assign every member weight $\tau=\delta/A^2$ where $\delta$ is the prescribed third mass, so $\tau\le1$. The normalized fractional last capacity is exactly
$$
E[P_0(1-\tau P_d)Q_{c+d-b}(1-\tau Q_{c-b})]
=(A-\tau B)(A-\tau B').
$$
The two boundary pairs are independent because $b+d\le c-b$. Lemma 1 removes the need to estimate the difference between independent and fixed-size sampling of the third layer. When $d\ge b$ Theorem 2 suffices. The remaining cases are proved below using independent local notation.

### 4A. Biased selection and three-class rounding

Use letters indexed from zero. The lengths are $a<b<c<c+d$. Suppose
$d\ge a$ and $f=b-d-a\ge a$. Write $t=q^a$, $N=q^b$,
$\alpha=r/t$, $z=1-\alpha$, $m=M/N$, $K=\alpha+m\le1/2$,
$A=1-K$. Both $r$ and $M$ are positive integers. Let $B,B'$ be
the probabilities of two free prefix windows and two free suffix windows
of length $b$ at displacement $d$. Then **one early code works for all**
$0\le\delta\le A-1/4$, in the precise sense
$$
(A-\delta B/A^2)(A-\delta B'/A^2)\ge(A-\delta)^2 .
$$
In particular the original four-layer conjecture holds in this range if
$c\ge 2b+d$, by the fractional final-step construction and clique rounding.
The proof does not require source-paper interpolation results.

#### Fractional bias

Choose an increasing set of $t-r$ words of length $a$, e.g. a terminal
lexicographic interval. Use its complement as first code. Let $Y_j$ be
the indicator that the $a$-window starting at $j$ belongs to this
increasing set, in an iid uniform letter stream. Put
$$
\Delta=(E Y_d Y_f-z^2)/z\in[0,\alpha].
$$
The lower bound follows by positive association of increasing functions
of independent letters, obtained e.g. by conditioning one coordinate at
a time and using the one-dimensional covariance identity with two iid
copies. The other bound follows from $E Y_d=z$. For a $b$-window
starting at $j$, define fractional second-layer membership
$$
x_j=u Y_jY_{j+d+f}(1+\eta(Y_{j+d}+Y_{j+f}-2z)),
\qquad u=m/z^2,\qquad \eta=\alpha/z .
$$
The weights lie in $[0,1]$ as $u\le1/2$ and the parenthesis lies
between $1-2\alpha$ and $1+2\alpha^2/z\le2$. The endpoint constraints
are disjoint from each other and from the two inner windows. Thus
$E x_0=m$; only legal words receive weight.

For any fixed integral second-layer selection $X$ of these words,
write $X_j$ for its indicator at position $j$. Direct expansion gives
$$
B=z^2-zm-E X_0Y_d+E X_0X_d,\qquad
B'=z^2-zm-E X_0Y_f+E X_0X_d .
$$
Here e.g. $Y_0$ is independent of $X_d$, and the suffix cross term
$E Y_{d+f}X_d=E Y_f X_0$. With $x$ in place of $X$,
$$
E x_0Y_d=E x_0Y_f=m[z+\eta z(\alpha+\Delta)] .
$$
For $x_0x_d$ condition on $Y_0=Y_d=Y_{d+f}=Y_{2d+f}=1$, of probability
$z^4$. Each of $Y_f,Y_{2d}$ then has conditional mean $z+\Delta$.
Indeed the first can overlap only $Y_d$, the second only $Y_{d+f}$
among the conditioning windows. The two bias factors are then
$1+\eta V$ with $V=\alpha+Y_f-z$ and its analogue $V'$ for $Y_{2d}$.
Even if the two remaining windows overlap or coincide, their conditional
second moments equal $\alpha+(4\alpha-1)\Delta\le\alpha+\Delta$.
Hence $E(VV'\mid\text{conditioning})\le\alpha+\Delta$ by the
arithmetic mean of squares, and
$$
E x_0x_d\le m^2[1+(2\eta+\eta^2)(\alpha+\Delta)] .
$$
The fractional values of $B,B'$ are both at most $A^2-\lambda$, where
$$
\lambda=m(\alpha+\Delta)\eta(z-2m-m\eta)
\ge m (\alpha+\Delta)\alpha^2/(2z^2).
$$
The last inequality uses $m\le z-1/2$.

#### Rounding with two error estimates

Round the $N$ variables by exchanging mass between two fractional entries
until one hits an integer, randomizing the two possible endpoints so
each conditional mean is unchanged. First do this within each class
$W=Y_d-Y_f\in\{-1,0,1\}$ until at most one fractional entry per class
remains, then round the residual entries likewise. The sum is the integer
$M$. Products of distinct variables are supermartingales: for the exchanged
pair their conditional drop is the variance of the exchange; all other
products have unchanged conditional mean. Denote rounding expectation by
$E_R$, distinct from the iid letter expectation $E$.

For paired windows having the same $b$-word, the extra product cost
is $x(1-x)\le u(1+2\alpha^2/z)$. Equal windows mean a period-$d$
string, which has probability $1/N$; for the cost to be nonzero the
initial $a$-window must be allowed, with conditional probability $z$
since $a\le d$. Thus
$$
E_R B,\ E_R B'\le A^2-\lambda+\frac{m}{zN}(1+2\alpha^2/z).
$$

The signed sum $N(B'-B)=\sum_w W(w)X(w)$ has mean zero and before
the last rounding stage is exactly zero, since the class sums are
preserved. For the remaining fractions $r_+,r_-,r_0$ (absent entries
zero), their sum is 0, 1, or 2. If it is 1, the variance of the signed
sum is bounded by $r_++r_-$. If it is 2, the variance is at most 1 by
viewing the single excluded index, and $r_++r_-\ge1$. Each fraction
is bounded by the original mass of its class. Hence
$$
E_R (B-B')^2\le N^{-1} E(x_0 W^2)
=2m z(\alpha-\Delta)[1+\eta(1-2z)]/N\le2m z\alpha/N .
$$

#### Absorbing both errors

If $f=d$ then $\Delta=\alpha$ and $N\ge t^3$. Otherwise
$N\ge q t^3\ge2t^3$. Thus always $\lambda\ge m r^3/(Nz^2)$.
The bound
$$
r^3\ge z+2\alpha^2+z^3\alpha
$$
holds immediately for $r\ge2$. For $r=1$, $t\ge3$, so
$1-z-2\alpha^2-z^3\alpha=\alpha^2(1-3\alpha+\alpha^2)\ge0$.
Consequently, writing $J=(B+B')/2$, we obtain
$$
E_R J\le A^2-\tfrac12 E_R (B-B')^2 .
$$
There is one rounded code with $A^2-J\ge(B-B')^2/2$. Set
$\tau=\delta/A^2\in[0,1]$. Then
$$
(A-\tau B)(A-\tau B')-(A-\delta)^2
\ge 2(A-\delta)\tau(A^2-J)-\tau^2(B-B')^2/4\ge0
$$
since $A-\delta\ge1/4$. This works simultaneously for every allowed
third mass, completing the proof.

### 4B. Shorter overlaps

This extends the biased selection argument to every $d\ge a$, $d<b$,
$K\le1/2$ and $c\ge2b+d$. Keep notation $N=q^b$, $t=q^a$,
$\alpha=r/t$, $z=1-\alpha$, $m=M/N$, $K=\alpha+m$, $A=1-K$.
Write $k=b-d$, $f=k-a$, $e=b-a=d+f$. Our target is a legal
two-layer code with
$$
J+(B'-B)^2/2\le A^2,\qquad J=(B+B')/2.
$$
The final step of the biased selection proof converts this to a single
code valid for every allowed pair of remaining counts.

#### 1. Intermediate overlap, $a\le k<2a$

Here $0\le f<a$ and $e\ge a$. Choose the short code as an order
ideal of $r$ words. When $f>0$, arrange that coordinates 0 and $f$
are essential, meaning a change in that coordinate alone can change
membership. If $r$ is not a multiple of $q^{a-1}$, every initial
lexicographic segment of that size depends on two or more coordinates,
which we permute as needed. If $r=\ell q^{a-1}$, $0<\ell<q/2$,
start with the ideal $x_0<\ell$ and replace its maximum
$(\ell-1,q-1,\ldots,q-1)$ by $(\ell,0,\ldots,0)$.
These are incomparable, and the new point has all strict predecessors
in the ideal. Coordinate $f$ is now essential. The first coordinate
is essential since at all-zero other letters its cut is $\ell+1<q$.

Let $Y_i$ be the indicator of avoiding the ideal, as before. Set
$C=E Y_0Y_f$. We claim $C-z^2\ge 2/N$. If $f=0$ this is
$z\alpha=r(t-r)/t^2\ge2/t^2\ge2/N$ since $t\ge3$.
Otherwise condition on the letter at position $f$. The two conditional
expectations are increasing functions of that letter, each increasing
by at least $q^{1-a}$ from its smallest to largest value, by essentiality.
Their covariance is at least $q^{-2a}$ by counting just the two extreme
ordered pairs in the iid-copy covariance identity. The conditional
covariance is nonnegative by positive association on the other letters.
Since $N=q^{a+d+f}\ge2q^{2a}$, this proves the claim.

Take $x_0=uY_0Y_e$, $u=m/z^2$. The endpoint events are independent.
With $d,e\ge a$, the two cross terms $E x_0Y_d,E x_0Y_f$ are $u z C$,
and the paired product is $E x_0x_d=u^2 z^2 C$. Hence the fractional
$B,B'$ both equal $A^2-uA(C-z^2)$. Use precisely the three-class
rounding by $W=Y_d-Y_f$ described in the biased selection proof.
Its period cost is at most $uz/N$ and its signed second moment at most
$$
E_R (B-B')^2\le N^{-1}E x_0W^2
\le uN^{-1}E Y_0Y_e(2-Y_d-Y_f)
=2uz(z-C)/N\le 2u z^2\alpha/N.
$$
Thus the target holds in expectation since
$z+z^2\alpha\le1\le2A$.

#### 2. Short overlap, $1\le k<a$

Here $d\ge a\ge2$ and $e\ge k$. Take the short code to be
the initial lexicographic segment of size $r$. View each legal $b$-word
as a directed edge from its first to its last $k$-word. Use the uniform
probability measure on vertices, with expectation denoted by brackets.
Let $p_v$ denote the chance of avoiding the short code given prefix $v$
of an $a$-word, and $s_v$ the analogous chance given suffix $v$.
Let $C_{vw}$ count legal edges from $v$ to $w$. Its nonzero rows
and columns form a full rectangular support. In fact the two $k$-blocks
are disjoint, and each short test avoids the opposite block since
$e\ge k$. Given an active row and column, filling the middle with
maximal letters makes both tests pass by monotonicity.

Let $P=\sum C_{vw}/N=E Y_0Y_e\ge z^2$, by positive association.
Take $u=m/P\le1/2$ and initially give every legal edge weight $u$.
Write $o_v,i_v$ for outgoing and incoming weight totals at $v$ divided
by $q^d$. The four functions $p,s,o,i$ are increasing in the lexicographic
order, with
$$
0\le o_w-o_v\le u(p_w-p_v),\qquad
0\le i_w-i_v\le u(s_w-s_v) \quad(v\le w).
$$
Indeed the set of completions passing the prefix test grows by inclusion
with its fixed prefix; suffix feasibility does not depend on the fixed
prefix. The suffix argument uses the corresponding nesting of testing
a fixed suffix on each fixed preceding string.

For any weight selection, conditional independence outside the shared
$k$-block gives the two fractional functionals
$$
B=\langle(z-i)(p-o)\rangle,\qquad
B'=\langle(s-i)(z-o)\rangle .
$$
This uses $d\ge a$, so the left prefix test and right suffix test
have conditional mean $z$. For the initial weights the paired factors
have opposite monotonicity and both means $A$. Thus $B,B'\le A^2$.
Writing $D=B'-B=\langle pi-so\rangle$ gives
$J\le A^2-|D|/2$ and $|D|\le1/4$: each pair product of functions
in $[0,1]$ with means $A$ is at least $2A-1$.

### Independent feasibility of rounded margins

Round each row sum of $u C$ to its floor or ceiling, preserving total $M$,
and independently do the same for column sums. Any such pair of choices
is realizable as integral counts in $[0,C_{vw}]$. To see this take any
sets $I$ of rows and $H$ of columns in the active rectangle of size
$R\times S$, and write $j=|I|$, $l=|H|$. The cut condition
that their rounded totals sum to at most $M+C(I,H)$ has before rounding
slack
$$
(1-u)C(I,H)+u C(I^c,H^c)\ge
(1-u)jl+u(R-j)(S-l).
$$
If both sets are nonempty proper, put $x=\min(j,R-j)$,
$y=\min(l,S-l)$. The lower bound is at least $xy\ge x+y-1$,
and the rounding increase is strictly less than $x+y$, since the
complementary changes negate each sum change. Violation by an integer
amount is impossible. For empty sets the inequality follows from
nonnegativity and fixed total; for full sets use the row or column
capacity bound, preserved by ceiling. These are all cuts in the network
from source to rows, rows to columns, columns to sink. Integer capacities
admit an integral saturating flow: repeatedly augment by integral
bottlenecks along residual paths until none remain, when the reachable
set certifies equality to a cut. Distinct words can then be picked in
each cell.

### Choosing the margins

Use independent mean-preserving random pair exchanges on the fractional
parts of row sums, and likewise on column sums. Let $h,g$ denote the
resulting changes to $i,o$ respectively after division by $q^d$. Set
$X=\langle p h\rangle$, $Y=\langle s g\rangle$,
$L=\langle(p-o)h\rangle$. All these variables have mean zero.
We may assume $V=E_R X^2\ge E_R Y^2$ by interchanging incoming and
outgoing together with $p,s$ and $B,B'$ if needed. 

The preceding cut argument permits fixing the margins on one side while retaining the entire rounding distribution on the other. For the original, unbiased rounding of the incoming margins let $H=\max X$ and $-G=\min X$ over all floor/ceiling choices with the right sum. Both $H,G$ are nonnegative. Two such choices differ coordinatewise by at most $q^{-d}$ and have equal sum. Subtract the constant one from $p$ when pairing it with their difference. Since $\langle1-p\rangle=\alpha$, we obtain
$$
G+H\le\alpha q^{-d}\le\alpha^2\le1-2u .
$$
The last inequality follows from $P\ge z^2$ and $2m\le2z-1$, which give $1-2u\ge\alpha^2/z^2$. Averaging $(H-X)(X+G)\ge0$ gives $V\le GH$.

Fix the incoming rounding by rounding up the lexicographically largest possible indices among the nonintegral entries and rounding all others down, with the exact number of ceilings required. This maximizes the pairing with every nondecreasing vector. Thus $X=H$ and $\langle(up-o)h\rangle\ge0$, since $up-o$ is nondecreasing and the unbiased mean pairing is zero. Consequently $L\ge(1-u)H$. Keep the outgoing rounding unbiased. Conditional on these incoming margins, the two expected changes in $B,B'$ are $-L$ and $H-L$. Hence the new values obey
$$
E_R J_{\rm new}\le J-(1/2-u)H,\qquad D_{\rm new}=D+H-Y.
$$
In particular
$$
E_R D_{\rm new}^2\le D^2+2|D|H+H^2+GH\le D^2+2|D|H+(1-2u)H .
$$
Adding half this estimate yields the required bound $E_R[J_{\rm new}+D_{\rm new}^2/2]\le A^2$, since $-|D|/2+D^2/2+|D|H\le0$ by $|D|\le1/4$ and $H\le\alpha^2\le1/4$. This proves existence of the desired integral choice.

### 4C. Incompatible translates

Suppose $1\le d<a<b$, $e=b-a$, $g=a-d$, $N=q^b$.
Use notation $r, M$ for the positive counts at $a,b$ and
$\alpha=r/q^a$, $m=M/N$, $K=\alpha+m\le1/2$, $A=1-K$. Suppose
$$
\alpha\le\beta=\lfloor q^2/4\rfloor/q^2.
$$
Then there is a legal choice of the two early layers with
$J+(B-B')^2/2\le A^2$ for $J=(B+B')/2$, hence a single early code
working for every permitted pair of remaining multiplicities when
$c\ge2b+d$.

#### A fractional identity

Number positions from zero. Partition the alphabet into low and high
classes of sizes $\lfloor q/2\rfloor$ and $\lceil q/2\rceil$. Take
$r$ different $a$-words with letter 0 low and letter $d$ high.
Write $H_j$ for the indicator that the $a$-window starting at $j$ of an
iid uniform letter stream meets this short code. Thus $H_jH_{j+d}=0$.
Let $h=E H_0H_e$, $s=E(H_0H_{e+d}+H_dH_e)$, and put
$Z_j=(1-H_j)(1-H_{j+e})$. The legal $b$-word pool has density
$p=E Z_0=1-2\alpha+h\ge 1/2$ and adjacent-pair density
$R=E Z_0Z_d=1-4\alpha+2h+s$. No triple of the four short indicators
at positions $0,d,e,d+e$ can be simultaneously one, even when $e=d$,
as any three indices include one of the two conflicting pairs.

Set $u=m/p\le1/2$ and use the fractional membership $x_j=uZ_j$.
The two fractional correlations agree:
$$
\begin{aligned}
B_{\rm frac}=B'_{\rm frac}
&=1-2\alpha-u(2-6\alpha+2h+s)+u^2R,\\
A^2-B_{\rm frac}
&=[\alpha-(2\alpha-h)u]^2+u(1-u)s .
\end{aligned}
$$
Indeed $B_{\rm frac}=E(1-H_0-x_0)(1-H_d-x_d)$ and the suffix
version replaces $H_0,H_d$ by $H_e,H_{e+d}$ without changing the
two $x$ terms. Expand the products and discard the conflicting pairs
and all triples.

#### Fixed-size rounding

Choose uniformly $M$ distinct legal words. Equal adjacent $b$-windows
occur with probability $1/N$ and are always legal, since a period-$d$
string has each tested initial and offset-$d$ letter equal.
The usual without-replacement probability for a distinct eligible
pair is $u^2-u(1-u)/(pN-1)$. Thus the additional mean cost in $J$
is $u(1-u)(p-R)/(pN-1)$.

For each $b$-word $w$, write $W(w)$ for the conditional mean of
$$
H_{d+e}+H_{e-d}-H_d-H_{-d}
$$
given the $b$-window at zero is $w$, using a two-sided stream.
If $X(w)$ is the chosen second-layer indicator, expansion gives
$B'-B=N^{-1}\sum_w X(w)W(w)$; the sign is immaterial for the square.
Since the two fractional correlations agree, $\sum_w Z(w)W(w)=0$.
Write $V=N^{-1}\sum_w Z(w)W(w)^2$. The variance formula for a
uniform fixed-size sample, or expansion into distinct pairs, now gives
$$
E_R (B'-B)^2=\frac{u(1-u)p}{pN-1}V .
$$
By conditional Jensen, $V\le8\alpha$, since a signed sum of two
positive and two negative indicators has squared magnitude at most
twice the sum of all four indicators. Substituting $p-R=2\alpha-h-s$,
a sufficient criterion for $E_R[J+(B'-B)^2/2]\le A^2$ is
$$
s p N\ge 2\alpha-h+pV/2. \tag{1}
$$
In particular $sN\ge8\alpha$ suffices since $p\ge1/2$.

#### Choosing the short layer

* If $rq^e\ge8$, order coordinates by signs constant within residue
  classes modulo $d+e$. Choose the signs at 0 and $d$ oppositely so the
  low/high constraints define a lower ideal in this signed product order.
  The first $r$ members in a linear extension of this ideal form a lower
  ideal of the entire word space. The two indicators at 0 and $d+e$
  are both decreasing under common coordinate orientations, so positive
  association gives $s\ge\alpha^2$. Hence $sN\ge8\alpha$.
* If $d=e$, then $s\ge\alpha$ and $N\ge8$.
* If $\ell\in\{d+e,|d-e|\}$ is positive, $\ell\nmid d$,
  $q^{\ell-2}\lfloor q^2/4\rfloor\ge r$ and $q^{b-\ell}\ge8$,
  take $r$ words invariant under the shift $\ell$ wherever both
  coordinates are in the word. For $\ell\le a$, positions $0,d$
  belong to separate residue classes, so the displayed count guarantees
  enough choices. For $\ell>a$, any $r$ words in the original pool work.
  In either case the self-intersections alone give
  $s\ge r q^{-a-\ell}=\alpha q^{-\ell}$.

For completeness these three tests leave only a small finite set.
The first failure implies $2\le q\le7$, $1\le e\le2$,
$1\le r\le3$. If $d\ge5$, $\ell=d-e\ge3$ cannot divide $d$
since $d-e>e$. The count is sufficient: when $e=1$, $\ell\ge4$,
and when $e=2$, $r=1$. Also $b-\ell=g+2e\ge3$.
If $g\ge3$, use $\ell=d+e$, with $b-\ell=g$. Apart from $d=e$,
$\ell\ge3$ and the count suffices except possibly $q=2$,
$\ell=3$, $r=3$. This last case forces $(e,d)=(1,2)$.
Here use two words periodic at shift 3 obeying the low/high constraints
and a third arbitrary permitted word. Then
$sN/\alpha\ge 2\cdot2^g/3$, enough when $g\ge4$. For $g=3$
the same bound gives $16/3$; this case is included in the finite check.

Thus test $2\le q\le7$, $1\le e\le2$, $1\le r\le3$,
$1\le d\le4$, $1\le g\le3$ after the exclusions.
The adjacent script `check_no_overlap.py` performs exactly these loops,
tests (1) by integer arithmetic and checks the one special witness list.
It suffices to take the first $r$ words in ordinary lexicographic order
among the low/high pool, except $(q,e,r,d,g)=(2,1,1,2,1)$.
For this last tuple take $H=\{001\}$. In the table second-layer words
are written as integers padded to four bits, and the last two entries are
$64 B,64 B'$. They both lie below or at $64A^2=(14-M)^2/4$.

| $M$ | chosen second-layer words | $64B$ | $64B'$ |
|---:|---|---:|---:|
| 1 | 7 | 40 | 42 |
| 2 | 0,7 | 35 | 36 |
| 3 | 0,5,11 | 29 | 29 |
| 4 | 0,4,7,11 | 23 | 24 |
| 5 | 0,4,5,11,15 | 20 | 20 |
| 6 | 0,4,5,7,8,11 | 14 | 15 |

### 4D. Early mass above one half

The same ranges of early lengths and shortest counts are covered also
for $1/2<K<3/4$, with $A=1-K$. Now it is enough to obtain
$J=(B+B')/2\le A/2$. Indeed for $0\le\delta\le A-1/4$,
$$
(A-\delta B/A^2)(A-\delta B'/A^2)-(A-1/4-\delta)
=(A-1/2)^2+\delta(1-2J/A)+\delta^2BB'/A^4\ge0 .
$$
We use the same notation as the preceding arguments.

* When $d<a$ and $\alpha\le\beta$, the incompatible-translates proof
  still gives $J\le A^2$ outside the single direct-witness tuple. In fact $p\ge1-2\alpha\ge3/4-\alpha$
  since $\beta\le1/4$, so $u\le1$, which suffices throughout the
  moment argument. For the last exceptional tuple the table must be
  extended to $M=7,8,9$. This is done below.
* When $a\le d<b$ and $1\le k=b-d<a$, use the rectangular construction.
  We have $P\ge z^2\ge z-1/4>m$, so $u\le1$. The same monotonicity
  and independent feasibility proof applies. Without tilting, independent
  rounding of the two margin vectors preserves the expectation of each
  bilinear product, giving $E_R J\le A^2$.
* When $a\le d<b$ and $a\le k<2a$, if $\alpha\ge1/2$ simply
  take any initial lexicographic segment, so $C\ge z^2$. The period
  cost $uz/N=m/(zN)$ is bounded by $mA\le A(1/2-A)$ since
  $AzN\ge1$. Indeed for $N\ge16$ this follows from $z>A>1/4$.
  If $N<16$ then $t\le3$ by $N\ge t^2$. For $t=2$, $N=4$
  leaves no room for positive remaining counts and $N\ge8$ suffices
  with $z=1/2$. For $t=3$ the only possibility $N=9$, $z=1/3$
  leaves no room for $m\ge1/9$. If instead $\alpha<1/2$, take
  the same ideal attaining $C-z^2\ge2/N$, so $N\ge9$ and the uniform
  rounding estimate gives
  $$
  A/2-E_R J\ge A(1/2-A)+u(2A-z)/N
    =(1/2-A)(A-2u/N)+u\alpha/N\ge0.
  $$
* When $a\le d<b$ and $k\ge2a$, use any short set. With
  $f=k-a\ge a$, take $x_0=uY_0Y_{d+f}$, $u=m/z^2\le1$.
  The four tests at $0,d,d+f,2d+f$ are disjoint and thus
  $J_{\rm frac}=A^2$. If $\alpha\ge1/2$, the additional average
  cost at most $uz/N=m/(zN)$ is absorbed by
  $A(1/2-A)\ge A m$, since $AzN\ge1$: here $N\ge t^3$,
  $z>A>1/4$, and $t=2$ gives $z=1/2$.
  Otherwise $t\ge3$, $\alpha/z\le1-1/t$. Under uniform fixed-count
  sampling the paired-word density is $z^4$, the legal pool density
  $z^2$, and the legal period-$d$ probability at most $z/N$.
  Thus the additional mean cost is at most
  $$
  u(1-u)\frac{z-z^2}{z^2N-1}
  \le\frac{1-1/t}{4N(1-4/N)}
  \le\frac{1-1/N}{4N}\le A(1/2-A).
  $$
  The second inequality follows from $N\ge t^3\ge5t$; the last
  follows from $1/2-A\ge1/(2N)$ and monotonicity of
  $x(1/2-x)$ on $[0,1/4]$.

For $(q,e,r,d,g)=(2,1,1,2,1)$ use the same $H=\{001\}$.
For $M=7,8,9$ take the following second-layer sets in padded four-bit notation.
* For $M=7$ use (0, 4, 5, 6, 7, 8, 10), giving $(64B,64B')=(11,16)$.
* For $M=8$ use (0, 4, 5, 6, 7, 8, 10, 11), giving $(64B,64B')=(6,10)$.
* For $M=9$ use (0, 4, 5, 6, 7, 8, 10, 11, 12), giving $(64B,64B')=(4,6)$.
In each case $64(B+B')\le 4(14-M)=64A$.

### 4E. Two dense first-layer ranges

Assume $d<a$, put $t=q^a$, $e=b-a$, $\beta=\lfloor q^2/4\rfloor/q^2$,
and write $z=1-\alpha$ so $A=z-m>1/4$. Here $Y$ denotes the free
$a$-words and $Y_j$ their indicator at offset $j$.

If $e\ne d$ and $z\le\beta+1/16$, let $Y$ contain all words
in the low/high pool at offsets $0,d$ from the incompatible-translates
construction, and add words arbitrarily to reach $zt$. This is possible
since $z>1/4\ge\beta$. The pool and its $e$-translate test four distinct
letters, so the legal second-layer density is at least
$\beta^2\ge\beta-3/16\ge z-1/4>m$, using
$(\beta-1/4)(\beta-3/4)\ge0$. The pool and its $d$-translate are
incompatible. Thus any legal selection yields
$B,B'\le E Y_0Y_d\le2(z-\beta)\le1/8<A/2$.

If $e=d$ and $z\le1/2$, choose $Y$ of size $zt$ so that
$$
m\le P=E Y_0Y_d\le(z+m)/2.
$$
Indeed the mean $P$ over the uniform subsets of this size is $z^2$:
the two $a$-words coincide with probability $1/t$, and selection
probabilities in the equal and distinct cases are respectively $z$
and $zt(zt-1)/(t(t-1))$. Now $m<z-1/4\le z^2\le z/2$.
If $t\ge16$, walk from a minimizing set to a maximizing set by single
swaps. An increase is at most $2/t$ by counting the two possible
occurrences of the inserted word. The interval has width $A/2>1/8$,
so some set meets it. For $t<16$ all possibilities are listed below.
The entries are base-$q$ integers padded to length $a$. Each row gives
$z-1/4\le P\le z/2$ by counting the $t q^d$ strings.

| $q$ | $a$ | $d$ | $Y$ | $P$ |
|---:|---:|---:|---|---:|
| 2 | 2 | 1 | 0,1 | 2/8 |
| 2 | 3 | 1 | 0,1,2 | 3/16 |
| 2 | 3 | 1 | 0,1,2,3 | 4/16 |
| 2 | 3 | 2 | 0,1,2 | 6/32 |
| 2 | 3 | 2 | 0,1,2,3 | 8/32 |
| 3 | 2 | 1 | 0,1,2 | 3/27 |
| 3 | 2 | 1 | 0,1,3,5 | 6/27 |

The legal second pool has density $P$. For any second choice $X$ of
mass $m$, one has $X_0\le Y_0Y_d$. Thus
$B\le E[(Y_0-X_0)Y_d]=P-m$; likewise
$B'\le E[Y_d(Y_{2d}-X_d)]=P-m$. Hence $B,B'\le A/2$.

### 5. Arbitrarily many lengths under a sum condition

**Theorem 5.** For every $q\ge2$, let $\ell_1<\cdots<\ell_s$ be positive integers satisfying
$$
\ell_{i+2}\ge \ell_{i+1}+\ell_i\qquad(1\le i\le s-2).
$$
Every list of positive integer counts on these lengths with Kraft sum at most $37/50$ has an exact fix-free realization.

No lower bound on the first length or on individual masses is needed. For example start at $2,3$ and repeatedly take the sum, obtaining $5,8,13,21,\ldots$. Each successive length is less than twice the preceding one, so the two tests at each new length can overlap. From the fourth length onward the new gap is the sum of two previous gaps. Thus the signed-gap exclusion for arbitrarily many lengths in the December 4 entry of [5] need not hold. Nor can Theorem 2 simply be iterated here. The price in the present proof is a deficit of $1/100$ from the conjectured bound.

#### One-step estimate

We choose the code one length at a time, looking one further length ahead. Set $K=37/50$. Start with an initial lexicographic segment at the first length. Immediately before adding a new length $c$, write $b$ for the previous maximum length, $u$ for one minus the current Kraft sum and $M$ for the density of legal words at $c$. At the initial step $M\ge u^2$ by positive association as in the precise claim. For every step with a positive demand we have $1-K<u<1$. We will guarantee
$$
 M\ge u+K-1.
$$
This admits every requested mass $a=n/q^c$ within budget. If this is the last demand choose any $n$ legal words. Otherwise let $t=u-a$ and $L=c+d$ be the subsequent length, so $d\ge b$ and $t>1-K$. Write $M'$ for the legal density at $L$ after the selection. For $d\ge c$ we have $M'=t^2$ by disjoint boundaries.

For $b\le d<c$, form the arc set of Lemma 1 with $k=c-d$. On each vertex count the outgoing and incoming eligible arcs, dividing by $q^d$ to obtain $R,T$. Both are at most $u$. Indeed the opposite boundary of length $b$ is disjoint from the given $k$ symbols, even though the two $b$-boundaries of a $c$-word may intersect. Both means are $M$, so
$$
 E(RT)\ge\max(0,2uM-u^2)
$$
by averaging $(u-R)(u-T)\ge0$. Give every eligible word weight $a/M$. At length $L$ the old pool has density $u^2$, since $L\ge2b$. Each of the two single-end deductions is $ua$ by $d\ge b$. The two-end correction is $(a/M)^2 E(RT)$ by composition of arcs. Lemma 1 therefore permits
$$
 M'\ge q^{-L}\left\lceil q^L P-\tfrac12\right\rceil,
 \qquad P=t^2-a^2\beta^2,\qquad
 \beta=\min(1,u/M-1).
$$
The right side is nondecreasing in $M$ for $0<M\le u$. In particular a lower bound on $M$ suffices throughout. The estimate uses no independence between successive selections.

#### Finite initial states

Here are complete details of the rational certificate [fibonacci.py](reproduction/fibonacci.py). Put $Q=4096$. Call a state small when $q^c<Q$. Its key is $(q,b,c,v)$ with $v=u q^b$ an integer. For $q\ge16$ such a state can only have $c=2$ and a single preceding length, so the initial bound suffices. For $2\le q\le15$ iterate $2\le c\le11$ in increasing order subject to $q^c<Q$, $1\le b<c$, and $1\le v<q^b$ with $u>1-K$. We include even unreachable states. The lower bound at a key is the minimum of $q^{-c}\lceil q^c u^2\rceil$ and all incoming bounds from smaller lengths. The first term covers both initial states and disjoint boundaries.

Two keys admit the following improved choices, replacing the minimum. The assertion concerns existence with prescribed counts, so the first two layers may be chosen together.

* At $(2,3,5,5)$ the old mass is $3/8$. A single old layer gives at least $13/32$ by the initial bound and integrality. Otherwise length one is impossible, and there is one word each at lengths two and three. Use $00,111$. The free length-three prefixes grouped by final bit have sizes $3,2$. Reversal gives the same sizes on the other side, leaving $3^2+2^2=13$ legal words of length five.
* At $(3,2,3,5)$ the old mass is $4/9$. A single old layer gives at least $9/27$. Otherwise take $2,00$, the unique count pattern being one of each length. The corresponding group sizes are $1,2,2$, leaving nine words.

Each replacement occurs at the start of a construction and preserves all earlier counts. At each small key the certificate checks $M\ge u+K-1$ for its lower bound. For every positive integer $n\le (u+K-1)q^c$ with $t>1-K$ and each $c+b\le L<2c$ with $q^L<Q$, send the one-step bound to $(q,c,L,tq^c)$. This exhausts overlapping transitions to small keys because the lengths increase strictly. There are 6,703 small keys examined, 13,899 transitions and 3,991 distinct target keys.

#### Uniform induction after the initial states

Take $N=4000$, $R_0=8000$, and group free masses by $i=\lfloor Nu\rfloor$ for $1040\le i<N$. Let $S_i$ be the maximum of zero and all $\lceil R_0(u/M-1)\rceil$ from the enumerated small states in this bin, using the certified lower bounds. In descending order of $i$, compute
$$
\begin{aligned}
 m_i&=\max\big(\{R_0\}\cup\{(j+1-i)V_j:i<j<N\}\big),\\
 D_i&=\left(\frac{m_i}{NR_0}\right)^2+\frac1{2Q},
 &w_i&=\frac{i^2}{N^2}-D_i,\\
 V_i&=\min\left(R_0,\max\left(S_i,
 \left\lceil R_0\left(\frac{i+1}{Nw_i}-1\right)\right\rceil\right)\right).
\end{aligned}
$$
Use $V_i=R_0$ when $w_i\le0$. For all 2,960 bins the certificate verifies by rational arithmetic
$$
 1+w_i-\frac iN+\min\left(0,\frac{2i-N}{N^2}\right)\ge K.
$$
The minimum on the left is $189448523009031/256000000000000$ at $i=1790$. Expanding $u^2-u$ at $i/N$ and dropping a nonnegative square gives $u^2-D_i\ge u+K-1$ throughout the bin.

For every large state in bin $i$ we maintain $M\ge u^2-D_i$. It holds initially and at a disjoint transition. It gives $M\ge w_i$ and thus $\beta\le V_i/R_0$. The latter bound also holds at enumerated small states by $S_i$, and at unenumerated initial states by $M\ge u^2$. For a transition into a large state with $t$ in bin $i$ let $j\ge i$ be the source bin. If $j>i$, then $a=u-t<(j+1-i)/N$ and $a\beta\le m_i/(NR_0)$. If $j=i$, use $a<1/N$ and $m_i\ge R_0$. Since $q^L\ge Q$, the one-step estimate gives $M'\ge t^2-D_i$ in either case. This proves the induction, including arbitrarily many steps within one bin. All tables bound scalar quantities and are independent of the number of layers. This completes the proof.

### 6. The optimal bound on the old mass with overlapping boundaries

**Symmetric selection lemma.**

Let the old code be arbitrary with maximum length $b$ and free mass $u>1/2$. Suppose $b<c<2b$ and $b\le d<c$. For any prescribed positive integral count at $c$ of mass $a\le(2u-1)^2$, one can select that layer so that the available count at $L=c+d$ is at least
$$
\left\lceil q^L(u-a)^2-1/2\right\rceil .
$$
In particular every two-layer extension with this additional restriction and total Kraft sum at most $3/4$ succeeds.

To prove it, put $k=c-d\le c-b$. A uniform $c$-word consists of a left block of length $c-b$, the common middle block $W$ of length $2b-c$, and a right block of length $c-b$. Independently conditioning on the first $k$ letters $i$ of the left block and the last $k$ letters $j$ of the right block, let $P_i(W)$ be the probability the prefix test passes and $Q_j(W)$ the probability the suffix test passes, conditional on the indicated block and $W$. The left and right blocks are independent given $W$, so the density of eligible arcs in cell $(i,j)$ is exactly $E_W[P_i(W)Q_j(W)]$. Both conditional tests have total mean $u$.

Write $S_i(W)=\min(P_i(W),Q_i(W))$. The symmetric weights $B_{ij}=E_W[S_i(W)S_j(W)]$ do not exceed the cell densities. Their overall mean is
$$
E_W[(E_i S_i(W))^2]\ge(E_{W,i}S_i(W))^2\ge(2u-1)^2.
$$
Scaling down to the desired mass gives identical normalized incoming and outgoing vectors, so $J=E(RT)\ge a^2$. The common availability identity and rounding lemma give the asserted integral bound. The cases $d\ge c$ follow by independent end blocks and, for fitting $a$, the same conditional-product inequality (or its scalar version with $k=0$).

In particular, for a sequence satisfying the length sum condition, this is an exact $3/4$ step whenever $a\le(2u-1)^2$. For $u\ge3/4$ it covers every step that still leaves free mass at least $1/2$. Any step outside this bound leaves $u-a<u-(2u-1)^2\le9/16$. No assumption on the current legal-pool density beyond that forced by the old code entered the proof.

**Theorem 6.** Take any old fix-free code of maximum length $b$ and free mass $u\ge3/4$. For $b<c<2b$ and $d\ge b$, all requested counts at $c,c+d$ of total Kraft sum (including the old code) at most $3/4$ can be appended. In particular there is no first-gap requirement for these old masses. The analogous one-step statement for $c\ge2b$ is already Theorem 2.

Set $e=u-1/2$. The density $M$ of the current pool is at least $2u-1=2e$ by the union bound, so every requested mass $a\le u-1/4$ fits. For $d\ge c$ the next two ends are independent. Suppose $b\le d<c$. Use the conditional cells, $P_i(W),Q_i(W)$ and the symmetric submatrix $B$ of the symmetric selection lemma. Write $x=E_iP_i(W)$ and $y=E_iQ_i(W)$. We have $E_W x=E_W y=u$, $E_W xy=M$. The normalized full outdegrees and indegrees are $r_i=E_W[yP_i]$ and $t_i=E_W[xQ_i]$.

The important bound is
$$
\frac14 E_i(r_i-t_i)^2 \le \frac12 M(1-u)\le (M-e)^2.
$$
Indeed for fixed $W$, $P_i^2\le P_i$, $Q_i^2\le Q_i$ and $E_i P_iQ_i\ge x+y-1$ imply
$$
 E_i(yP_i-xQ_i)^2\le xy(2-x-y).
$$
The triangle inequality in the finite normalized Euclidean norm, followed by Cauchy–Schwarz in $W$, gives
$$
 \|r-t\|_2\le E_W\sqrt{xy(2-x-y)}\le\sqrt{M(2-2u)}.
$$
Since $M\ge2e$, $(M-e)^2\ge M^2/4\ge M e/2\ge M(1-u)/2$.

The symmetric submatrix has mass $m\ge4e^2\ge e$. For $a\le m$ scale it down. It gives $J\ge a^2\ge2ea-e^2$. Otherwise interpolate between it and the full matrix, giving weight $z=(a-m)/(M-m)$ to the full matrix. If $R,T$ are the resulting normalized degrees, then $R-T=z(r-t)$. Thus
$$
 J=E_i[(R+T)^2/4]-E_i[(R-T)^2/4]
 \ge a^2-z^2(M-e)^2\ge a^2-(a-e)^2.
$$
The final inequality uses $a-e=z(M-e)+(1-z)(m-e)$. Therefore $u^2-2ua+J\ge u-a-1/4$, enough after Lemma 1 since the final demand is integral.

The same calculation applies for $1/2<u<3/4$ if $m\ge e$, $M\ge a$, and $(M-e)^2\ge M(1-u)/2$ with $M\ge e$. In general the symmetric mass need only be $4e^2$, which is below $e$ on that interval. This is a genuine limitation of the sufficient condition. It does not give a counterexample to selection.

#### Optimality in the old mass

For each fixed $b<c<2b$ and $d\ge b$, the largest uniform upper bound on the old Kraft mass that guarantees the extension over all alphabets is exactly $1/4$.

To see sharpness take arbitrarily large even $q\ge4$ and split the letters into equal sets $A,B$. Fix $v\in A$ and put $s=c-b$. Forbid as the old code all length-$b$ words whose pair of symbols at positions $0,s$ belongs to $(A\times B)\cup\{(v,v)\}$. Its mass is $f=1/4+q^{-2}$. A length-$c$ word has both forbidden ends with probability $(q/2+1)/q^3$, because the two pairs read the independent symbols at $0,s,2s$, and their only possible common middle letter is $v$. The available density is therefore
$$
 M=1-2f+\frac{q/2+1}{q^3}
 <3/4-f.
$$
The shortfall in counts is $(q/2-1)q^{c-3}\ge1$, since $c\ge3$. Request $(3/4-f)q^c$ new words at $c$ if zero final demand is permitted. To require both counts positive, take $q\ge6$ and request one fewer at $c$ and $q^d$ at $c+d$. The first demand still fails. The old mass approaches $1/4$ from above. No redesign of this old code is allowed in this argument.

Together with Theorem 2 this gives the sharp old-mass cap over all $b<c$ when $d\ge b$, with no old-mass restriction beyond the budget in the region $c\ge2b$. For $c<2b$ the worst case already occurs before making any choice at the first new length.

#### Consequences for multiple lengths

For lengths satisfying the sum condition of Theorem 5, a sufficient criterion for the full $3/4$ budget is as follows. At every nonfinal step with previous maximum $b$, current length $c<2b$, and old free mass $1/2<u<3/4$, require the current mass to be at most $(2u-1)^2$. No further count condition is required. Indeed maintain that the current pool at $c$ has at least $\lfloor (u-1/4)q^c\rfloor$ words. The initial lexicographic choice suffices. At each step require the largest integral next demand within budget, namely $\lfloor (u-a-1/4)q^L\rfloor$ with $a$ the current mass. This enforces the integer invariant even at odd $q$. For $c\ge2b$ apply Theorem 2. For $c<2b$ and $u\ge3/4$ use Theorem 6. For $1/2<u<3/4$ and $c<2b$ use the symmetric selection lemma. For $u\le1/2$ the one-step identity gives at least $u^2-2ua\ge u-a-1/4$ directly for every integral selection. This proves the criterion.

In particular for four lengths $a<b<c<L$ with $L\ge b+c$, all profiles with the combined first two masses at most $1/4$ work, even when $c<2b$. This last assertion needs no restriction on $b-a$ or $c-b$. Choose the first two layers by positive association, then apply Theorem 6 or Theorem 2.

### Limitations and reproducibility

The overlap of endpoints can still prevent the early choices used above. For instance four lengths $(3,4,5,6)$ and binary counts $(3,1,1,18)$ meet the budget but are outside the sufficient ranges given here. This is an illustration of the remaining scope, without any claim of nonexistence. The case $a=1$ also has a much simpler known binary argument [2]. The fixed-code extension is not asserted for arbitrary smaller gaps.

The programs in [reproduction](reproduction/) use Python 3 without optimization and SymPy for the polynomial and auxiliary algebra tests. Run each script directly. The mathematical finite checks are the 336 coefficients of [bernstein.py](reproduction/bernstein.py), the 40 patterns with 7,424 interval bounds in [ternary.py](reproduction/ternary.py), and the 23 bounds plus nine witnesses in [check_no_overlap.py](reproduction/check_no_overlap.py). The separate [matrix test](reproduction/rankone_check.py) checks identities and examples. The [revision test](reproduction/check_revision.py) checks the margin argument on examples. Sample counts in these two tests have no role in the universal proof. Theorem 5 uses the rational recurrence in [fibonacci.py](reproduction/fibonacci.py).

## 参考文献

1. R. Ahlswede, B. Balkenhol and L. Khachatrian. [Some properties of fix-free codes](https://www.math.uni-bielefeld.de/ahlswede/homepage/public/118.pdf), 1996.
2. H. Schnettler. [On the 3/4-Conjecture for Fix-Free Codes — A Survey](https://arxiv.org/abs/0709.2598), 2007.
3. S. Congero and K. Zeger. [The 3/4 Conjecture for Fix-Free Codes With at Most Three Distinct Codeword Lengths](https://doi.org/10.1109/TIT.2022.3218212). IEEE Transactions on Information Theory 69(3), 1452–1485, 2023.
4. W. Gao and Z. Shan. [The 3/4 Conjecture for q-Ary Fix-Free Codes With at Most Three Distinct Codeword Lengths](https://arxiv.org/html/2609.18237v2), preprint, 2026.
5. Agentic Information Theory. [The 3/4 Conjecture for Binary Fix-Free Codes](https://www.gokhanmergen.com/agentic-information-theory/problems/fix-free-codes-three-quarters.html), unrefereed public research notes, especially December 4–7, 2026. [Source snapshot](https://github.com/gokhanmergen/agentic-information-theory/tree/89e36ef23248cdbc34883017621751fdb748aadf/attempts/fix-free-codes-three-quarters).

6. M. Bodewig. [An Introduction of Greedy Extension Sets for the Application on Fix-Free Codes](https://publications.rwth-aachen.de/record/479104/files/479104.pdf), RWTH Aachen, dissertation, 2015.
7. A. Ageev and M. Sviridenko. [Pipage rounding](https://doi.org/10.1023/B:JOCO.0000038913.96607.c2), Journal of Combinatorial Optimization 8, 307–328, 2004.

## 文献可得性与查新范围

We compared the stated results and methods with [1–5]. We have not verified all proofs in [4–5], nor independently obtained the full ISIT 2006 paper by Deppe and Schnettler, [On q-ary fix-free codes and directed de Bruijn graphs](https://doi.org/10.1109/ISIT.2006.262114). The constructions above are self-contained.
