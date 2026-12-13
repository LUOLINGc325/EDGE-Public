# Unbounded entropy loss under acceleration on bounded-degree graphs and oscillation on a fixed group

目标读者为研究随机游走、概率论与信息论的读者。

## 摘要

We give a negative answer to the bounded-factor question of Lyons and White for the mean Shannon entropy of a finite continuous-time walk. At a common time, speeding up a single involution on a finite Cayley graph can make the entropy arbitrarily small relative to its former value. Both rate functions can be positive on the same generating set. With a separate construction one can use nested generating sets with unit rates. The proof recursively compares the dimensions of spans seen along two stationary walks. Random embeddings pack successive contributions into one space in the slower walk. In the faster walk these contributions occupy different tensor factors and overlap. An equivariant lift converts the resulting dimension loss to entropy loss. Further transfers give weighted Cayley graphs of degree at most seven and unit-rate bipartite graphs of degree at most three. On a single finitely generated group two fixed ordered walks of finite jump entropy have a ratio of endpoint entropies oscillating between arbitrarily small and arbitrarily large values.

## 精确命题

On a finite nonempty vertex set let $r(x,y)=r(y,x)\ge 0$ for $x\ne y$, with absent edges of rate zero. Write $L_r$ for the Laplacian with off-diagonal entries $-r(x,y)$ and zero row sums. Put

$$
h_r(t)=\frac1{|V|}\sum_{x\in V} H(e^{-tL_r}(x,\cdot)),\qquad
H(p)=-\sum_y p_y\log p_y ,
$$

using natural logarithms and $0\log 0=0$. Equivalently this is $H(X_t\mid X_0)$ for a uniform start. On a finite group we give each right step $x\mapsto xg$ rate $r(g)=r(g^{-1})$ for $g\ne 1$. All rows have the same entropy by left translation.

**Theorem 1.** For every $M>1$ there are a finite group, a symmetric generating set and two positive symmetric rate functions on this set with $r\le r'$ such that

$$
h_r(1)> M h_{r'}(1)>0.
$$

The rates differ only at one involution. Thus the changed undirected edges form a perfect matching. In a separate version one may take all present rates equal to one on nested symmetric generating sets of a common finite group, at a common positive time depending on the example.

**Theorem 2.** Each of the following additional restrictions separately permits an arbitrarily large ratio of the slower entropy to the faster one, with positive denominator.

(a) In the first assertion of Theorem 1 the degree is at most seven.

(b) Both graphs are finite, simple, connected and bipartite, have maximum degree at most three, and have unit rates on all present edges. The faster graph adds a matching. The common observation time may vary between examples.

**Theorem 3.** On the fixed finitely generated group $\mathrm{Sym}_{\mathrm{fin}}(\mathbb Z)\rtimes\mathbb Z$ with the shift action there are symmetric rates $q_s\le q_f$ of finite total intensity and the same generating support, with increases only on commuting involutions, for which the identity-start endpoint entropies satisfy

$$
\liminf_{t\to\infty}\frac{H_{q_s}(t)}{H_{q_f}(t)}=0,\qquad
\limsup_{t\to\infty}\frac{H_{q_s}(t)}{H_{q_f}(t)}=\infty.
$$

Both entropies grow sublinearly. Both normalized jump laws have finite entropy and finite word moments of every order $p$ with $0 < p < 1$. These walks have infinite support. Order is on the rates before normalization.

## 正文

### 1. The comparison problem

Lyons and White [1, p. 1114] disprove exact monotonicity using a star and ask whether the loss is bounded by a constant. Their Section 3.2 also gives a Cayley failure of monotonicity. The uniform-start, constant-factor formulation appears in [2, slide headed “Entropy Monotonicity?”]. A strict reversal alone leaves that question open. The dihedral even-power comparison in [3, abstract and Theorem A] concerns distances to stationarity. The perturbations in [4, Theorem 1.2] concern a mixing threshold. Here the quantity compared is the entropy itself at the same time.

We first construct two finite chains observing the same subspaces. Our intermediate quantity is the rank of the union of the observed bases. Although this is a submodular function of the visited set, the independent-sampling guarantee studied in [5] does not compare two dependent path laws. The key is to keep a nearly linear gain for the slow walk while forcing a strictly concave gain for the fast walk, then repeat at multiple time scales. Each level uses an independently chosen finite size after the preceding level has been fixed.

Sections 9 and 10 implement the comparison under degree constraints by two different mechanisms. The former uses randomly placed batches of generators. The latter controls projected transition laws from a uniform start, even though the test function can depend on the individual microscopic start. Sections 11 and 12 treat a different question, asking how unstable the comparison can be over time on one group. Oscillations in the entropy growth exponent of a single walk [6] and constructions prescribing growth up to constants [7] give important context. Here we fix both the group and an ordered pair and compare them at identical times. For this particular group, Silva [8, Propositions 2.5 and 4.9] embeds finite-lamp wreath products and studies an example with sub-first moments and a transient projection. Our projection is recurrent. The new comparison uses many disjoint copies of a finite group over a window wider than the typical shift range.

### 2. An equivariant rank problem

A system consists of a finite set $Z$, two symmetric rate arrays $q_s\le q_f$ on it, a binary vector space $V$ of dimension $d\ge1$, and subspaces $U_z\subset V$. Require a finite group $K$ acting transitively on $Z$, preserving both arrays, and acting linearly by $\rho$ on $V$ with $U_{gz}=\rho(g)U_z$. All chains start uniformly unless specified. The law of the observed dimension defined below is then independent of the starting state, by transport under $K$.

For a trajectory define

$$
D(t)=\dim\sum_{0\le u\le t} U_{Z_u}.
$$

Let $T$ be an independent exponential time of rate one. Set $s=\mathbb E_s D(T)/d$, $f=\mathbb E_f D(T)/d$. We use systems in which each label subspace is nonzero, so $s,f>0$. The singleton with $U_z=V=\mathbb F_2$ gives $s=f=1$.

**Lemma 2 (one level).** Given any such system and any fixed $a>0$, there are finite systems indexed by integers $N\to\infty$ with

$$
s_N\longrightarrow a(1-e^{-1/a}),\qquad
\limsup_{N\to\infty} f_N\le\frac{a f/s}{1+a f/s}.
$$

**Construction.** Set $D=Nd$, $W=\mathbb F_2^D$, $m=N^3$, $R=Na/s$ and $b=\sqrt N$. Here $D$ without a time argument denotes the dimension of one tensor factor. Write $\mathcal J$ for all injective linear maps $V\to W$. The new label states are triples $(i,J,z)\in [m]\times\mathcal J\times Z$. Their subspaces in $W^{\otimes m}$ are

$$
W^{\otimes(i-1)}\otimes J U_z\otimes W^{\otimes(m-i)} .
$$

Both chains run the respective child on $z$ at speed $R$ and at independent rate $R$ resample $(J,z)$ uniformly, keeping $i$. Only the fast chain additionally resamples the entire triple uniformly at rate $b$. Refreshes may return the same state. A rate-$u$ uniform refresh on a fiber of size $l$ adds rate $u/l$ to each distinct pair within it. Thus these rules give finite symmetric generators ordered on every edge, including when several mechanisms use the same edge.

For equivariance use the direct product of $K$ with the group of independent invertible maps on the $m$ factors and their permutations. With a permutation $\pi$, output maps $B_j\in\mathrm{GL}(W)$ and $g\in K$, the action is

$$
(i,J,z)\mapsto (\pi i,B_{\pi i}J\rho(g)^{-1},gz).
$$

On the ambient tensor space permute the factors and apply the $B_j$ in the output slots. The child action cancels inside the image. These transformations form a group action by composition, preserve all three mechanisms and carry each subspace to the specified one. Transitivity follows by choosing $g$ and $\pi$ and extending an isomorphism between the two image subspaces to an invertible map on $W$.

### 3. Packing in the slow chain

Fix a deterministic $t>0$. The slow chain uses one axis. Split at every refresh, including returns to the same state. Within a piece let $r_j$ be the dimension spanned in the child, stopping the last piece at $t$. Conditional on the lengths and child trajectories, their images under the independently uniform injections are independent, uniform subspaces of the specified dimensions in $W$. The observed dimension divided by $D^m$ is exactly the dimension of their sum divided by $D$.

For any fixed finite list of dimensions the expected deficit of that sum from $\min(D,\sum_j r_j)$ is less than one. Expose uniform ordered frames in the pieces, stopping after $D$ vectors if necessary. At the $l$-th exposure suppose the current piece already contributed $p$ vectors and the total span has dimension $v$. The conditional probability of dependence is

$$
\frac{2^v-2^p}{2^D-2^p}\le 2^{l-1-D}.
$$

This holds because the next vector is uniform off the current frame's span and $v\le l-1$. Summing the geometric bound proves the assertion.

In child time the successive complete pieces have independent exponential lengths of mean one and independent fresh uniform starts. The pairs of lengths and rewards are independent and identically distributed with expected reward $ds$. The number completed by $Rt$ divided by $Rt$ tends to one, by the law of large numbers for the lengths. The averages of the complete rewards tend to $ds$ along these random indices by the ordinary strong law on the same infinite sequence. Independence of a reward from its length is unnecessary. The last reward is at most $d$. Consequently $\sum_j r_j/D\to at$ in probability. The packing bound and bounded convergence for the truncated fractions give a limiting expected slow fraction $\min(at,1)$.

### 4. Overlap in the fast chain

Keep $t$ fixed. Split now at both kinds of refresh, whose combined rate is $u=R+b$. Let $k_i$ count pieces in axis $i$, and define $x_i$ as the sum of their child dimensions divided by $D$. Let $A_i\subset W$ be the sum of their embedded subspaces. Then $y_i=\dim A_i/D\le\min(x_i,1)$ and $x_i\le k_i/N$. The total observed fraction is exactly

$$
1-\prod_{i=1}^m(1-y_i).
$$

Indeed the quotient by the sum of the tensor subspaces has dimension $\prod_i(D-\dim A_i)$, as one sees in bases adapted to each $A_i$. For $x\ge0$ the difference $e^{-x}-(1-x)_+$ lies in $[0,x^2/2]$, by the Taylor bound on $[0,1]$ and $1/2>e^{-1}$ above it. Telescoping the products of numbers in $[0,1]$ bounds the observed fraction by

$$
1-\exp(-\textstyle\sum_i x_i)+\tfrac12\sum_i x_i^2 . \qquad (1)
$$

At each piece start, its untruncated child length has law $(R/u)T$, independent of the past, and the child is fresh uniform. Its expected truncated reward is at most $df$ by pathwise monotonicity in duration. Summing over starts before $t$, including zero, gives

$$
\mathbb E\sum_i x_i\le (1+ut) f/N.
$$

To bound the error, condition on the combined clock times. With $l=1+\operatorname{Poisson}(ut)$ pieces, each separating event independently redraws the axis with probability $p=b/u$. Two pieces $j$ steps apart in the list share their axis with probability at most $(1-p)^j+1/m$. Counting ordered pairs gives

$$
\mathbb E\sum_i x_i^2\le
\frac{\mathbb E[l](1+2/p)+\mathbb E[l^2]/m}{N^2}=o(1).
$$

Here $u=O(N)$, $1/p=O(\sqrt N)$, and $\mathbb E[l^2]=(1+ut)^2+ut$. Jensen's inequality for $1-e^{-x}$ in (1) gives a limiting upper bound $1-\exp(-at f/s)$ on the expected fast fraction.

Both fractions are bounded by one. Integrating the fixed-time limits or upper limits against $e^{-t}\,dt$ by dominated convergence and the reverse Fatou inequality gives respectively $a(1-e^{-1/a})$ and $(a f/s)/(1+a f/s)$. This proves Lemma 2.

### 5. No positive lower ratio

**Lemma 3.** The infimum of $f/s$ among these finite equivariant systems is zero.

Suppose the infimum is $\gamma>0$. For any fixed $a>0$ and any attainable $c=f/s$, Lemma 2 implies

$$
\gamma\le \frac{c}{(1+ac)(1-e^{-1/a})}.
$$

Take attainable $c$ tending to $\gamma$. This forces $(1+a\gamma)(1-e^{-1/a})\le1$, impossible for sufficiently small positive $a$ since $e^{-1/a}=o(a)$. This argument uses only finite iterations starting with the singleton if the infimum is restricted to those iterations.

In particular, for any $B>1$ choose a finite system with $s>Bf$. Integration implies that for some deterministic $t>0$ its expected dimensions satisfy $\mathbb E_s D(t)>B\mathbb E_f D(t)$. From now on the system and this time are fixed. No entropy at a randomized time is being compared.

### 6. From ranks to Shannon entropy on a group

**Lemma 4.** Finite group walks with symmetric generator rates have unbounded entropy ratios under coordinatewise rate increases.

Use the system and $t$ at the end of Section 5. Fix $o\in Z$ and let $K_o$ be its stabilizer. For either $q=q_s,q_f$, lift the environment to a right walk on $K$ with generator rates

$$
w(g)=q(o,go)/|K_o| \quad (go\ne o),\qquad w(g)=0 \quad(go=o).
$$

These are symmetric by invariance and symmetry of $q$, and ordered between the two walks. From $k$, the steps sending $ko$ to any $z'\ne ko$ number $|K_o|$ and each has rate $q(ko,z')/|K_o|$. Hence $k_u o$ is the desired label chain. We can start at the identity because the dimension law is independent of the starting label.

For an integer $l\ge1$, form $G=V^l\rtimes K$ with the diagonal action, so

$$
(v,k)(v',g)=(v+\rho(k)^{\oplus l}v',kg).
$$

Use the above rates on $(0,g)$. Independently at rate $A$ multiply on the right by $(v',1)$ with $v'$ uniform in $U_o^l$, including zero. These steps are symmetric because the vector group has exponent two. They do not affect the label process. They give exactly the same generator rates in both walks, so edgewise order holds on the whole group.

Let $S$ be the subset of labels present at these additional rings up to time $t$, and $D_A=\dim\sum_{z\in S}U_z$, zero for the empty set. Conditional on the group environment path and ring times, the vector endpoint $Y$ from zero is uniform on $(\sum_{z\in S}U_z)^l$. Indeed each independent increment is uniform on its current subspace, and the summation map from the product of these spaces is linear with equal-sized fibers. The resulting law depends only on $S$. Thus, for the entropy $h$ of the whole endpoint from the identity,

$$
l(\log 2)\,\mathbb E D_A
\ \le\ h\ \le\
l(\log 2)\,\mathbb E D_A+ |Z|\log 2+\log |K|. \qquad (2)
$$

The lower bound uses $H(Y,k_t)\ge H(Y)\ge H(Y\mid S)$. For the upper bound append $S$ and bound the remaining group coordinate by $\log|K|$. In particular the cost of the random embedding choices is paid once, independently of $l$.

At fixed $t>0$ almost surely there are finitely many label jumps and none at $t$, so every visited label has positive occupation time. Conditional on this path a label with occupation time $v>0$ is missed with probability $e^{-Av}$. Bounded convergence gives $\mathbb E D_A\to\mathbb E D(t)$ for both walks. Choose $A$ finite preserving the strict rank inequality with factor $B$, then choose $l$ finite so that (2) preserves the strict entropy inequality with factor $B$. The fast entropy is positive because a nonzero step has positive rate and no ring also has positive probability.

If necessary add an identical sufficiently small positive rate to all nonidentity elements in both walks. Matrix exponentials and finite-alphabet entropy are continuous, so the strict inequality persists with both supports generating. Rescale both arrays by $t$ for observation at time one. This proves Lemma 4.

### 7. Only one accelerated involution

Take a pair on a group $G$ from Lemma 4 with rates $\alpha\le\beta$ positive on the same generating set and $h_\alpha(1)>2M h_\beta(1)$. Taking a finite direct power with independent coordinate clocks multiplies each entropy by the power, so we can and do arrange

$$
h_\alpha(1)> M(2h_\beta(1)+\log 2).
$$

On $(G\times G)\rtimes C_2$ let the nonidentity element of $C_2$ interchange the two factors. Use right steps in the first factor with rates $\alpha$ and in the second with rates $2\beta-\alpha$. All are symmetric and nonnegative. Give the pure swap involution rate $v$. A right swap changes only the bit in the displayed semidirect product coordinates. While the bit is one the two horizontal rate arrays exchange their roles.

At $v=0$ the entropy from the identity is $h_\alpha(1)+h_{2\beta-\alpha}(1)$. As $v\to\infty$ it converges to $2h_\beta(1)+\log 2$. To see this, generate horizontal candidate times by a Poisson process of constant rate equal to the combined exit rate of the two factors. At each candidate select the horizontal step proportionally to the rates for the current bit. Given the candidate times, the bit at those times and at time one tends jointly to independent fair bits. Indeed each successive gap $\Delta$ is positive almost surely and the two-state transition probabilities are $(1\pm e^{-2v\Delta})/2$. In the limit the candidate step law is the equal mixture, giving rate $\beta$ in each coordinate, independently of the terminal bit. Poisson splitting yields independent coordinate walks. Integrating over the finite candidate list by bounded convergence proves endpoint convergence and hence entropy convergence.

The strict margin therefore persists for some $\infty>v_{\mathrm{high}}>v_{\mathrm{low}}>0$. Both walks are connected. Right multiplication by the same nonidentity involution pairs every vertex with a distinct partner, proving the first assertion of Theorem 1.

### 8. Unit rates on nested sets

Start with any strict pair in Lemma 4 for $B=M$. By continuity approximate the symmetric rates by ordered rationals with the same support, using the same rounded value on inverse pairs. Write the resulting rates as $a_g/D_0\le b_g/D_0$ with positive integers on the support. Denote the corresponding time-one entropies by $h_s>M h_f>0$.

Choose a binary vector group $F$ of size at least $\max_g b_g$. For each inverse pair choose nested subsets $A_g\subseteq B_g\subseteq F$ of cardinalities $a_g,b_g$, identical for inverses. In $G^j\times F$ use all steps consisting of $g$ in one chosen coordinate, identity in the other coordinates, and a mark from $A_g$ for the slower walk or $B_g$ for the faster one. Include the same pure basis steps of $F$ in both sets. These are nested symmetric generating sets without repetitions. Each step has rate one.

At time $1/D_0$ the projection onto $G^j$ consists of $j$ independent copies of the corresponding rational-rate walk at time one. Its entropy is $j h_s$ or $j h_f$, and the extra coordinate costs at most $\log |F|$. Choose $j$ with $j h_s>M(jh_f+\log |F|)$. This proves the second assertion.

### 9. Seven neighbors on a weighted Cayley graph

We now prove Theorem 2(a). Take the first pair from Theorem 1 with a strict margin. By continuity take common rational rates $a_g/D_0$ for the steps other than the exceptional involution $s_0$. Let $v$ denote either rate of $s_0$. The positive integer multiplicities are symmetric. Put $k=\sum_g a_g$ over the common steps, which are nonempty since a two-state symmetric walk has increasing entropy. Make a list of these $k$ elements with their multiplicities.

Set $I=\mathbb F_2^n$ and $N=2^n$, now independent of the parameters in Lemma 2. Use $G^I\rtimes K$ where $K=\mathrm{AGL}(n,2)$ acts by permuting positions. Place the list in $k$ affinely independent slots in a single tuple $w\in G^I$, using identity entries elsewhere. Take $n\ge k+1$. Use the following right steps.

* Use $w$ and its inverse with total rate $N/D_0$, split equally, adding rates if the steps coincide.
* Place $s_0$ at just one slot, with other entries identity, at rate $Nv$.
* On $K$ use the cycle of basis vectors and its inverse, one elementary transvection between consecutive coordinates, and translation by the first basis vector, all at a common rate $B$.

The four auxiliary steps generate $K$. Conjugating supplies transvections around the directed cycle. The elementary commutator identity for distinct indices, $[1+E_{ij},1+E_{jk}]=1+E_{ik}$, supplies all others. Row addition generates the binary general linear group since swaps are products of three additions, and translations follow by conjugation. The pure $s_0$ step differs from both tuple steps because the list excludes $s_0$.

For fixed $n$ first let $B$ tend to infinity. Given the times of the tuple and single-slot rings up to time one, the successive auxiliary positions converge jointly to independent uniform permutations from $K$. Indeed the finite symmetric auxiliary Laplacian has kernel exactly the constants, so on each positive gap its heat kernel converges to uniform averaging. Multiplication on the right applies the current permutation to the incoming tuple. Thus the vector endpoint converges to the product of independent randomly placed updates with the given Poisson times, by bounded convergence. Its entropy converges on this fixed alphabet. The entire group endpoint costs at most $\log |K|=O(n^2)$ more entropy.

The affine group acts transitively on ordered affinely independent $k$-tuples, by extending a basis of differences. The placement is therefore uniform among them. Inversion of the list just reorders the elements, hence has identical placement law. Independent uniform positions fail affine independence with probability at most $2^k/N$, by revealing positions successively and counting the affine span so far. Couple each placement to independent uniform positions with this error. In the independent model multiply colliding entries in list order. The expected number of sites touched by any failed coupling is at most $2k(N/D_0)2^k/N$, bounded as $n$ grows. Later common positionwise right updates do not spread discrepancies.

We compare this independent-position model to $N$ independent copies of the prescribed walk on $G$. Split time one into $L=\lceil\sqrt N\rceil$ equal bins. The number $J$ of tuple events per bin is Poisson with mean $N/(D_0L)$. For step $g$ there are $a_g J$ placements. The target has independent Poisson counts $C_g$ of means $a_gN/(D_0L)$, and independent uniform placements by Poisson splitting. Couple by using the same lists of independent uniform positions per type and bin up to the shorter count. Keep single-slot involution events identical, with uniform positions. Keep the original event orders of each process, sampling the target times uniformly given the counts. All required marginals are preserved.

The expected total number of unmatched placements is $O(\sqrt{NL})$ by bounding $\mathbb E|a_gJ-C_g|$ using the two standard deviations in each bin. The expected number of site-bin pairs with two or more hits in either model is $O(N/L+1)$. Indeed given the total $P$ of placements in one bin of either model, they have independent uniform positions and the expected number of colliding pairs is $\mathbb E[P(P-1)]/(2N)$ after averaging. This factorial moment is $O((N/L)^2+N/L)$ by the fixed list size and the Poisson counts. Outside those sites and sites of unmatched placements, the per-site words coincide. The expected Hamming distance is therefore $o(N)$.

If coupled vectors differ on an expected fraction $\epsilon$ of sites, either conditional entropy is at most $N[h_2(\epsilon)+\epsilon\log |G|]$ by encoding the mismatch indicators and the differing entries, using concavity of binary entropy $h_2$. Hence the vector entropy divided by $N$ tends to the required time-one entropy for either rate. Since $n^2=o(N)$, take $n$ large and then a common finite $B$ large enough to retain the strict ratio. Restrict to the subgroup generated by the common support. This does not change the identity-start endpoint entropy. There are at most seven neighbors, and still only one accelerated involution.

### 10. Unit rates and maximum degree three

Here is a second transfer principle. Start with a fixed nested unit-rate pair from Theorem 1 on $G$ at time $t$. Take $j$ independent coordinates, with state set $X=G^j$ and either macro generator $Q$ in the convention of nonnegative off-diagonal entries. Let $d=O(j)$ be the larger maximum degree. We simulate these walks on a common vertex set. All bounds below are uniform over the two choices.

Replace each vertex by an identical complete binary tree of height $h$, order $m=2^{h+1}-1$, with $j^9\le m\le 3j^9$ for large $j$. Assign each incident edge of the larger graph its own leaf. Join the two assigned leaves by a path of even length $L=2j^4$, with disjoint new interiors. For the smaller graph delete just one middle edge of each path representing an absent edge. Both graphs are connected because both macro graphs are connected, and both are bipartite by coloring the roots alike. The changed edges are disjoint and the maximum degree is three. All present edges have rate one.

Write $\pi$ for the map to $X$ that contracts each tree and assigns each path interior to one endpoint, identically in both graphs. Write $A$ for the microscopic generator sped up by $mL$. For any function $f$ on $X$ define a linear extension $Ff$ as follows. Start with tree values $f(x)$, interpolating linearly on intact paths and constantly on each broken stub from its own end. The unscaled generator applied on a tree then gives $b_x$, equal at an intact port to $(f(y)-f(x))/L$ and zero elsewhere.

On the tree at $x$ choose a correction $g_x$ vanishing at the root satisfying

$$
Q_{\mathrm{tree}}g_x=(Qf)(x)/(mL)-b_x.
$$

Here $Q_{\mathrm{tree}}$ uses just tree edges at unit rates. The right side sums to zero. On each parent-child edge take the value at the parent minus the value at the child equal to the sum of the right side over the child's subtree. This gives the equation at all vertices including the root. Each edge difference is bounded by $4d\|f\|_\infty/L$. Use $f(x)+g_x$ on the tree and reinterpolate the paths as above to obtain $Ff$. For $\|f\|_\infty\le1$ the correction costs at most $\eta=4dh/L$ everywhere, and $Ff$ differs from $f\circ\pi$ by at most $\eta$ on trees and $2+\eta$ elsewhere.

Let $\nu$ be the uniform microscopic law. Its path-interior mass is at most $dL/m$ and port mass at most $d/m$. At every tree vertex $AFf$ equals $Qf(x)$ up to an error at most $2m\eta$ confined to intact ports, due to the change of slopes. On path interiors $AFf=0$, including the ends of broken stubs. Since $\|Qf\|_\infty\le2d$, we obtain

$$
\mathbb E_\nu \sup_{\|f\|_\infty\le1}|AFf-FQf|
\le 4d\eta+2d(1+\eta)dL/m=o(1).
$$

The supremum here is pointwise, justified by the uniform local estimates. Likewise the averaged pointwise supremum of $|Ff-f\circ\pi|$ is $o(1)$. Integrate the derivative of $e^{(t-u)A}Fe^{uQ}$ from zero to $t$. Sup-norm contraction on the right and stationarity of $\nu$ on the left bound the averaged pointwise supremum of the difference at the two ends by $t$ times the preceding residual bound. Replacing the extension at both ends by pullback under $\pi$ costs $o(1)$ by the same argument. Equivalently, for a uniform microscopic start the mean total variation distance between the projected endpoint row and the macro row from the projected start tends to zero.

The entropy difference of these rows, averaged over starts, is $o(j)$ by maximal coupling and the binary mismatch bound with alphabet size $|G|^j$. The macro row entropy is the same from every vertex. The remaining conditional entropy within a fiber of $\pi$ is at most $\log(m+dL)=o(j)$. Thus at actual time $tmL$ the two entropies divided by $j$ converge to the two original entropies. A sufficiently large finite $j$ proves Theorem 2(b).

### 11. A fixed group and a pair of walks with oscillating entropy ratio

Let $\Gamma=\mathrm{Sym}_{\mathrm{fin}}(\mathbb Z)\rtimes\mathbb Z$, where translations act by shifting the support of a finitary permutation. Use as word generators the shifts by one in both directions and the transposition of zero and one. They generate by conjugating that transposition. This group is amenable as a locally finite group extended by a cyclic group. In this section $H_q(t)$ denotes endpoint entropy from identity under symmetric right jump rates $q$ of finite total intensity. The rates below give both shifts rate one, and all other jumps are finitary permutations.

**Lemma 5 (implanting a finite comparison).** Fix two ordered finite-support backgrounds as above. Let $G$ be a finite group with symmetric ordered rates $r_s\le r_f$ of common positive generating support. For arbitrarily large $T$ add finite families of ordered permutation rates to the backgrounds so that the new walks satisfy, for $\sigma=s,f$,

$$
H_{q_\sigma^{\mathrm{new}}}(T)=R h_{r_\sigma}(1)+o(R),\qquad
R=\lceil\sqrt T(\log T)^4\rceil.
$$

For either added array $w$, and any fixed $0 < p < 1$, the cost

$$
\sum_{g:w(g)>0} w(g)\big(1+|\log w(g)|+|g|^p\big)
$$

tends to zero, where $|g|$ is word length. If the finite rates differ only on an involution, the new rate differences occur only on mutually disjoint copies of that involution, away from the old supports.

**Proof.** Number the points of the regular action of $G$ by $k=0,\ldots,|G|-1$. For each $x=1,\ldots,R$ put a copy of this action on

$$
\{4R+x+2Rk:0\le k < |G|\}.
$$

At that slot add the permutation for each step $g$ at rate $r_\sigma(g)/T$. Use the left regular representation, so multiplication of permutations is a homomorphic image of multiplication in $G$. The total added intensity is $O_G(R/T)$ with constants allowed to depend on the fixed rates. Each permutation has word length $O_G(R)$. A transposition at distance $O_G(R)$ in this interval can be performed by sweeping adjacent transpositions to the other endpoint and back, with consecutive conjugating shifts telescoping, and only a bounded number of transpositions is needed per group element. The cost is $O_{G,p}((R/T)(1+\log T+R^p))=o(1)$.

Let $S_u$ be the shift coordinate, an independent rate-one walk in each direction in the sense that its clocks are independent of all permutation clocks. Right multiplication places every permutation at its support translated by the current $S_u$. Put $b=\lceil\sqrt T\log T\rceil$. Except on an event of probability at most $2\exp(-c\log^2 T)$ for an absolute $c>0$, the path stays in $[-b,b]$. Indeed the nonnegative exponential martingale with exponent $\theta S_u-2u(\cosh\theta-1)$ and $\theta=b/(4T)$ gives this by the maximal inequality in both directions.

Condition on a shift path in this good event. Each fixed interior slot $b+1\le y\le R-b$ receives, at time $u$, the clocks from $x=y-S_{u-}$. The deterministic relabeling conditional on this path yields independent Poisson clocks of the prescribed rates divided by $T$ for every interior slot. This follows by restricting to successive constant-shift intervals and using independent increments. All shifted slots in $[1-b,R+b]$ have mutually disjoint position sets since the width is less than $2R$. The shifted background acts only in $[-C-b,C+b]$ for a fixed $C$, disjoint from those slots for large $T$.

Consequently the interior permutations are independent copies of the target endpoint. Their joint law is the same for every good shift path and has entropy $(R-2b)h_{r_\sigma}(1)$. On the good event the other slots number at most $4b$, with at most $|G|$ possibilities each. The background permutation on at most $2(C+b)+1$ points and the final shift cost $O_G(b\log T)=o(R)$ additional entropy, even after forgetting the path.

The bad event contributes $o(R)$ to entropy. For clarity, encode the number of rings in unary and their ordered types in fixed-length binary words of length $O_G(\log T)$ each. This determines the endpoint. The ring count has second moment $O_G(T^2)$. By Cauchy–Schwarz the expected code length times the bad-event indicator is $o(1)$. Conditional entropy on the bad event times its probability is bounded by this quantity times $\log 2$ by the prefix code inequality. Including or conditioning on the event costs at most $\log 2$. This proves the lemma.

### 12. Retaining infinitely many comparisons

For a fixed finite background and fixed observation time $t$, the endpoint entropy changes by $o(1)$ when an independent family of clocks of rates $w$ is added with $\delta=\sum w(g)(1+|\log w(g)|)\to0$. Here the family can be countable. To verify this, write $\lambda=\sum w(g)$ and condition on the event of at least one extra ring, with probability $p_t=1-e^{-\lambda t}$. On its complement the original endpoint law is unchanged, giving the lower bound $(1-p_t)H_{\mathrm{old}}(t)$. For an upper bound append the event bit, paying $h_2(p_t)$, and on the event encode the full ordered jump word. The old word has fixed finite entropy and is independent of the event. A unary count for extra rings costs on average at most $\lambda t+p_t$ bits weighted by this event. Their marks cost $\lambda t H(w/\lambda)$ in nats, tending to zero since $\lambda H(w/\lambda)\le\delta$ for $\lambda\le1$. The interleaving costs at most one bit per ring, with weighted mean bounded by $p_t$ times the expected old count plus $\lambda t$. This proves the continuity assertion, also showing finiteness by the ordered word bound.

Start both backgrounds at rate one on the three word generators. At step $i\ge1$ use Lemma 5 with a fresh finite target. At odd steps use Theorem 1 with ratio greater than $4i$. At even steps use the group of order two with a single step at a very small positive rate versus rate one, giving ratio less than $1/(4i)$ by continuity. Take $T_i$ larger than $T_{i-1}+1$ (start with $T_0=0$), sufficiently large to retain ratios greater than $2i$ or less than $1/(2i)$ respectively, and to put all new supports beyond previous ones. At each step both truncated endpoint entropies are positive. Choose $\delta_i>0$ using the continuity just proved, so every later total addition of cost below $\delta_i$ to either array retains the respective strict inequality with $i$ or $1/i$ at $T_i$ when both arrays are perturbed within that budget.

At step $j$ require the full cost of Lemma 5 with $p_j=1-1/(j+1)$ for each addition to be less than

$$
2^{-j}\min(1,\delta_1,\ldots,\delta_{j-1}).
$$

The minimum for the first step is one. These conditions can be imposed when choosing $T_j$ because all earlier data and the current target are then fixed. The tails meet every previous budget. The limiting arrays are symmetric, ordered, of identical generating support and finite total rate. Their normalized jump laws have finite Shannon entropy and finite word moments of every order strictly between zero and one by summing the costs. All increased generators are involutions with disjoint unshifted supports. This yields Theorem 3.

In fact both walks have zero asymptotic entropy per unit time. By the estimates in Lemma 5 each truncated entropy divided by $T_i$ can also be required to be less than $1/i$ and the tail perturbation in entropy less than one at $T_i$, by decreasing $\delta_i$ before the next step. Entropy is subadditive by independent increments and locally bounded by the Poisson word bound, so the resulting subsequence forces convergence to zero.

### 13. Scope

The finite constructions allow large parameters and prove existence without a sharp size bound. The degree-seven Cayley result permits large rate changes. The subcubic version adds edges and does not assert transitivity. The infinite-group theorem uses infinitely supported measures and gives no first-moment claim. It does not address stability for finite generating measures, bounded relative perturbations or invariant percolation.

## 参考文献

1. R. Lyons and G. White. [Monotonicity for continuous-time random walks](https://rdlyons.pages.iu.edu/pdf/major-pub.pdf). Annals of Probability 51 (2023), 1112–1138. DOI 10.1214/22-AOP1615.
2. R. Lyons. [Questions on Finite Graphs Motivated by Infinite Graphs](https://app.icerm.brown.edu/assets/484/6047/6047_4133_100120231130_Slides.pdf). ICERM, 2023.
3. C. Defant and K. Ono. [Proof of the Lyons–White Conjecture](https://arxiv.org/abs/2608.27708). Preprint, 2026.
4. J. Hermon and G. Kozma. [Sensitivity of mixing times of Cayley graphs](https://doi.org/10.4153/S0008414X23000421). Canadian Journal of Mathematics 76 (2024), 1400–1431.
5. E. Husić, Z. K. Koh, G. Loho and L. A. Végh. [On the correlation gap of matroids](https://doi.org/10.1007/s10107-024-02116-w). Mathematical Programming 210 (2025), 407–456.
6. J. Brieussel. [Behaviors of entropy on finitely generated groups](https://arxiv.org/abs/1110.5099).
7. J. Brieussel and T. Zheng. [Speed of random walks, isoperimetry and compression of finitely generated groups](https://annals.math.princeton.edu/2021/193-1/p01). Annals of Mathematics 193 (2021), 1–105.
8. E. Silva. [The Poisson boundary of lampshuffler groups](https://doi.org/10.1007/s00209-024-03607-4). Mathematische Zeitschrift 308 (2024), article 46.
