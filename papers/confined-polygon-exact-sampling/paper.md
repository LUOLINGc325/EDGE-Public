# Uniform linear-time exact sampling of confined polygons and interacting strip bridges

目标读者为研究随机算法、条件随机游走与随机多边形的读者。

## 摘要

A closed polygon sampled by conditioning an isotropic flight has two sources of rare events. The chain must close, and it may have to survive in a ball for arbitrarily many diffusion times. We give an exact independent sampler with expected work linear in the output length, including initialization, uniformly over every ball radius at least the longest edge, for prescribed edge lengths within a factor of two. The model uses ideal random reals. We also obtain linear work for inhomogeneous walks in a strip, including fixed-dimensional interacting systems. A random test of a transition density retains its entire conditional bridge. Early killing pays for amplification of small entrance probabilities. A second use of amplification implements a difference of two products of unknown densities on a common reference space. This allows shared perfect simulation even when the block transition densities cannot be evaluated.

## 精确命题

**Theorem 1 (closed flights).** Fix $n\ge4$, any deterministic list $a_1,\ldots,a_n\in[1/2,1]$, and any real $R\ge1$. Take independent isotropic directions in three dimensions with these successive lengths, condition on closure at the origin by endpoint density, and retain polygons whose vertices are in the closed radius-$R$ ball about the origin. One algorithm outputs all vertices with exactly this law using at most $C n$ expected operations, with a single absolute constant $C$ independent of the lengths, radius and number of edges. This includes preprocessing, all rejections and all spatial coordinates. Independent runs give independent unweighted samples. The equilateral case includes $n=3$ by direct rotation. Taking $R=n$ gives unrestricted space. Rescaling lengths and radius together gives the version in physical units.

The proof first reduces the spatial law to a one-dimensional strip bridge. Sections 3–6 construct random tests with a positive lower bound for long enough pieces, Section 7 joins the pieces, and Section 8 accounts for setup and output.

The operation model charges one for a real field operation with nonzero divisor, comparison, square root, random access, independent uniform real in $(0,1)$ or uniform integer in a specified finite initial segment. An explicit list of vertices takes at least linear work to write in this model. No density evaluation for a block, integration, real exponentiation, sorting, large integer encoding of tables or inversion of a continuous CDF is supplied. All bounds concern exact arithmetic.

## 正文

### 1. The sampling problem and its precedents

Cantarella and Shonkwiler [1, Propositions 18 and 23] identify the fan polytope law and study sampling by a Markov chain. Conditional volumes already give correct sequential distributions [2, sections 3–4]. At the tight radius one for unit edges, Shonkwiler and Theis [3, Theorem 5] achieve direct linear sampling. At the other extreme the progressive action-angle algorithm [4, Theorem 4] has quadratic expected cost for unrestricted equilateral polygons. The linear-time weighted construction in [5] has a different output guarantee. A radius-dependent polynomial preparation and linear-in-length cost with radius-dependent coefficient would still leave a gap for growing balls, even if every transition query after preparation were exact.

We use three established principles. Sine expansions control killed convolution. Linear Bernoulli factories amplify unknown probabilities [6]. A decomposition of local updates permits backward and forward perfect simulation [7, section 5]. Spatial mixing as a route to perfect sampling also has continuous hard-constraint precedents [8]. In particular, the separated-ratio factory of [8, Lemma 3.1] gives another way to implement the subtraction in Section 7, by multiplying a coin for $U$ by the complement of an independent coin for $\alpha V/U$. The point here is to obtain the required operations on whole diffusive blocks with signed residuals, through local simulations only. We provide the details, including an elementary implementation of the linear factory, to account for arithmetic as well as random inputs.

For comparison on path space, Lee, Doucet and Łatuszyński [9, sections 5 and 7] combine atomic regeneration with Bernoulli factories, with quadratic cost in the path length under their stated controls. Ensemble rejection sampling [10, Proposition 4 and its cost discussion] gives a cubic bound under two-sided bounds on incremental weights. On the overlap with a common independent proposal and known positive lower and upper weight bounds, Section 7 scales weights by the upper bound, absorbs a one-site initial weight into an edge from a dummy pin, and can append a final edge of weight one. This gives a linear sum of costs even when the scaled factors can only be tested by coins. Those earlier complexity estimates refer to particular algorithms. The assumptions across models are different. In particular, the raw polygon factors have zeros. A direct appeal to partial rejection sampling [11] would also require additional structure or bounds on bad events that a path graph alone does not ensure.

### 2. A strip problem that includes the polygon

Write $I=[0,R]$. For a step of length parameter $a\in[1/2,1]$ use either of the two subprobability densities on $I$

$$
 F_a(x,y)=\frac{\mathbf1_{\{|x-y|\le a\}}}{2a},\qquad
 P_a(x,y)=F_a(x,y)\mathbf1_{\{x+y\ge a\}} .
$$

Fix one type throughout each coordinate. We allow $d$ coordinates in $I^d$, each with its own arbitrary deterministic list of step parameters. Multiply the product density of step $i$ by $b_i(x,y)$ for the two vector states $x,y$. Assume $1-1/(2R^2)\le b_i\le1$ and access to independent coins of these measurable probabilities in bounded expected work given their arguments. This includes identically one and interactions across coordinates without any continuity or reversibility. A bridge of $N$ steps has density proportional to the product of the specified step densities, including the factors, with respect to Lebesgue measure of its $N-1$ interior states at pinned endpoints.

**Theorem 2 (interacting bridges).** For every fixed $d$, all $N\ge2$ and all endpoint coordinates in $[1/2,1]$, these bridges have positive mass and admit perfect sampling in expected $O_d(N)$ operations, uniformly in the ordered list and $R$. The bound includes the coin costs, with the constant depending on their uniform cost bound. If $N\ge \lceil 128 R^2\rceil$, the endpoints may be arbitrary in $I^d$, excluding zero coordinates of type $P$. 

For example, with two ordinary strip walks one can penalize crossings determined by the order of their two heights at consecutive times, by a factor $1-1/(2R^2)$ per crossing. The cumulative lower bound from accepting all penalties at once decays exponentially in $N/R^2$. The algorithm below controls the work even in this regime.

To deduce Theorem 1, the first and penultimate radii are $a_1,a_n$. Starting at radius $x>0$, the cosine against the outward direction is uniform on $[-1,1]$, hence the next radius has density $(y/x)P_a(x,y)$ before imposing the upper wall, with an independent uniform azimuth. For clarity, disintegration of the final step at zero uses uniform surface measure on the sphere of radius $a_n$ as the law of the reversed final step. Averaging over the isotropic orientation at the penultimate vertex replaces its radial density by its value at $a_n$ divided by $4\pi a_n^2$. Equivalently first disintegrate the first $n-1$ steps by their vector sum and then integrate against this surface measure. For $n\ge4$ the interior radial integral is continuous there by bounded convergence on a bounded box, since the last triangular equality has a free adjacent radius and hence zero volume. The ball restriction is imposed after closure, so equality of either pinned radius with the wall is allowed. The product of the Jacobian ratios telescopes to $a_n/a_1$. This leaves precisely the scalar $P$ bridge, $N=n-2$, with step parameters $a_2,\ldots,a_{n-1}$. Given the radii, start with a uniform direction, generate successive uniform azimuths using the cosine law and return to the origin. For the reversed last step the spherical weight depends on the radius alone, preserving those azimuths. Degenerate interior triangles have zero volume. Disk and ball rejection with normalization generate the needed circle and sphere directions in bounded mean work. A perpendicular frame can be built by projecting the coordinate axis least aligned with the current direction. Thus the reconstruction costs $O(n)$.

### 3. Coins with an arithmetic cost

By a marked coin with scale $D$ for a finite measure $\nu$ we mean a procedure whose success with mark in $A$ has probability $\nu(A)/D$. Its total success probability is called its bias. When only the bias is used, discard marks. Always use fresh randomness for a new call.

**Lemma 3 (linear amplification).** Given a coin of bias $p$, a known $C>0$ and a known fixed $0\lt \epsilon\le1/2$ with $Cp\le1-\epsilon$, a $Cp$ coin costs $O_\epsilon(1+C)$ expected flips and elementary operations apart from the flips. A successful output can retain a mark with the input success law conditional on success.

Here is a bounded-step variant of the martingale method of Huber [6]. Thin directly if $C\le1$. Otherwise start at integer height $i=1$ representing $(Cp)^i$. In phase $j\ge0$ use parameters $C_j,e_j,k_j$, initially $C,\epsilon,\lceil 16/\epsilon\rceil$. Below $k_j$ and above zero move down with probability $r/(1+r)$ and up otherwise, where $r=C_jp$. This logistic coin uses a race. At each trial move up with probability $1/(1+C_j)$, otherwise flip the input and move down on success, repeating on failure. Thus the expected trials per move are at most $1+C_j$. The represented value $r^i$ is harmonic, with value one at height zero. Return success there. At $k_j$ put $\beta=1+e_j/2$. With probability $\beta^{-k_j}$ continue from this height with $C_{j+1}=\beta C_j$, $e_{j+1}=e_j/2$, $k_{j+1}=2k_j$, otherwise return failure. This preserves the represented value in expectation and $C_jp\le1-e_j$ by induction.

The continuation probability is at most $\exp(-k_j e_j/4)\le e^{-4}$. The upward drift is at least $e_j/2$, hence the expected number of moves in a reached phase is at most $2k_j/e_j$ by stopping first at a finite time bound and then letting it increase. The known power test takes $O(k_j)$ multiplications. Since $C_j\le C\exp(\epsilon)$, the weighted work sums by $4e^{-4}\lt 1$. Bounded martingale stopping proves exactness. On output success a down step used an input success. Retain its mark and only use binary outcomes for decisions. For thinning keep the thinned mark. Independence conditional on outcomes proves the marking assertion. The same cost accounting works if the cost of a fresh input is correlated with its own outcome, since the call is requested before that outcome.

### 4. A full bridge in a density test

**Lemma 4 (middle).** For $h\ge2$ steps from $x$ to $y$ in one coordinate, either type and arbitrary ordered parameters, a marked coin for the unweighted bridge measure has scale $20/\sqrt h$ and uses $O(h)$ work. This upper bound on work holds even on a failed attempt.

Leave the last increment determined by the displacement. For each of the first $M=h-1$ increments, its unrestricted uniform distribution on $[-a,a]$ is a half-and-half mixture of the uniform law on $[-1/2,1/2]$ and a residual. The residual has density $1/a-\mathbf1_{[-1/2,1/2]}$ on $[-a,a]$, sampled by interval lengths times density. In a common-component draw use $-1/2+U/2+B/2$, with $U$ uniform on $(0,1)$ and $B$ a fair bit.

Let $q_k=2^{-M}\binom Mk$, $u_k(j)=2^{-k}\binom kj$ and $m_k=\max_j u_k(j)$. Put $Z=\sum q_k m_k$. Instead of using $q_k$, draw $k$ with probabilities $q_k m_k/Z$ and choose a uniform $k$-subset of positions for the common component. Reveal the offsets and residuals, leaving just $k$ fair bits. If the sum already exposed is $s$, the admissible counts are

$$
 J=\{0\le j\le k:\ |y-x-s-j/2|\le a_h\}.
$$

There are at most five. With $S=\sum_{j\in J}u_k(j)$ accept this stage with probability $S/(5m_k\,2a_h)$. On acceptance choose $j$ proportionally to its mass on $J$, choose the positions of the $j$ ones uniformly, fill the last increment by subtraction, and test every wall and triangle constraint. Failed tests return failure. The trial's marked measure is the unnormalized bridge divided by $5Z$ because the tilt cancels and $1/(2a_h)$ is the final increment density with unit Jacobian. This identity integrates over full paths, even though the last increment has no random draw of its own.

The central binomial recursion yields $m_k^2\le 2/(k+1)$ (for even $k=2l$, $m_{2l}=\prod_{i=1}^l(2i-1)/(2i)\le1/\sqrt{l+1}$ by induction, and $m_{2l+1}\le m_{2l}$). Since $\sum q_k/(k+1)\le2/h$, Cauchy–Schwarz gives $5Z\le10/\sqrt h$. Thin by $5Z\sqrt h/20$ to obtain the stated scale. The tilted draw is important because $m_0=1$ for any $h$. The arrays $q_k,m_k$ are formed by successive ratios and the central recursion, then one row $u_k$ suffices. Scans and subset selection by remaining counts use linear work, with no rounding primitive.

### 5. Charging amplification to early death

Let $K_m(x,y)$ denote the density after integrating all interior variables of a consecutive scalar block of $m$ steps, with its own parameter list and no interaction. Define

$$
 D(x)=\min(x+\delta,R-x+1),\qquad w_m(x)=\min(1,D(x)/\sqrt m),
$$

where $\delta=0$ for $P$ and $1$ for $F$. Endpoint weights always refer to that coordinate's type.

**Lemma 5 (two entrances).** For $m\ge12$ there is a marked coin with bias

$$
 \frac{\sqrt m\,K_m(x,y)}{A w_m(x)w_m(y)},\qquad A=10^{11},
$$

in expected $O(m)$ operations at every allowed pair of endpoints. The conditional mark is the full bridge.

First consider an ordinary walk from distance $z\ge0$ to one wall, with centered uniform steps of half-widths in $[1/2,1]$. Its probability of avoiding that wall through $t\ge1$ steps is at most $\min(1,30(z+1)/\sqrt t)$. For $z\lt H=\sqrt t$, stop at exit from $[0,H]$ or at $t$. The probability of upper exit is at most $(z+1)/(H+1)$ by the mean of the stopped position $Z$. Also $0\le Z+1\le H+2$, so the second moment of $Z+1$ is at most $(H+2)(z+1)$. Each step adds at least $1/12$ to the conditional second moment before stopping. For $t\ge4$ the expected stopped duration is therefore at most $24H(z+1)$. Markov's inequality bounds survival without exit. Smaller $t$ or larger $z$ is immediate. These arguments allow the reversed list too.

From each end take $l=\lfloor m/3\rfloor$ steps, leaving $h=m-2l$. Compute the exact first-step mass $f$ by intersecting $[x-a,x+a]$ with $I$ and, for type $P$, with $[a-x,\infty)$. Divide its length by $2a$. Draw uniformly from this intersection and then take ordinary steps, aborting on the first violation. This input coin has probability $p$ equal to entrance mass divided by $f$. Put $v=\min(1,(D(x)+2)/\sqrt m)$. The nearer wall in the definition of $D$ has actual distance at most $D(x)+1$ after the first move. Applying the preceding bound at $l-1\ge m/6$ gives $p\le100v$. Summing the survival bounds through $l$ gives mean work $O(mv)$ including failure and first-step costs. For $D(x)\ge1$, $fv\le3 w_m(x)$. For $D(x)\lt 1$ we have type $P$ and $D(x)=x$, so $f\le x/a\le2x$ and $fv\le6w_m(x)$.

Apply Lemma 3 with multiplier $f/(2000 w_m(x))$ and slack $1/2$. This returns a marked coin for entrance mass divided by $2000 w_m(x)$ with cost $O(mv(1+f/w_m(x)))=O(m)$. Conditioning the first move separately prevents even the cost of a first random draw from diverging as $x$ tends to zero. Keep only the successful entrance. Do this independently at both ends, using the reversed step order from the right. At their inner endpoints use Lemma 4. These marked measures multiply and integrate to the block bridge divided by $2000^2 w_m(x)w_m(y)\,20/\sqrt h$. Further thinning gives the displayed bias since $20\cdot2000^2\sqrt{m/h}\le A$. This proves the lemma. Index floors for known sizes may be found by counting while traversing a block.

### 6. A uniform lower bound with two different walls

Set $L=\lceil128 R^2\rceil$. We need estimates for every block length $L\le m\lt 2L$, and for shorter full bridges only at the prescribed pins. We give loose constants to make the construction effective.

**Lemma 6 (sandwich).** For $L\le m\lt 2L$ we have

$$
 c\frac{D(x)D(y)}{R^3}\le K_m(x,y)\le A\frac{D(x)D(y)}{R^3}
 \quad\text{with}\quad c=2^{-300000}.
$$

For $12\le m\lt L$ and $x,y\in[1/2,1]$ we have $K_m(x,y)\ge c\,m^{-3/2}$.

The upper bound follows from Lemma 5. For the lower bound first take $8\le H\le R$ and restrict to $[0,H]$. Acting on odd $2H$-periodic extensions by convolution with the uniform step gives the nonnegative kernel

$$
 \frac{\mathbf1_{\{|x-y|\le a\}}-\mathbf1_{\{x+y\le a\}}-\mathbf1_{\{2H-x-y\le a\}}}{2a}.
$$

It is dominated by either strip kernel, up to irrelevant boundary equalities. On $\sin(j\pi x/H)$ it acts by $\operatorname{sinc}(j\pi a/H)$, with $\operatorname{sinc}(u)=\sin(u)/u$. For any ordered list of $64H^2\le s\le260H^2$ steps, the product kernel is bounded below by

$$
 2^{-1000} H^{-1}\sin(\pi x/H)\sin(\pi y/H).
$$

Here are details establishing uniformity and the sign. Write $u=\pi a/H$ for a single factor. Then $\operatorname{sinc}(u)\ge\exp(-u^2/5)$ by the quadratic Taylor lower bound at $0\le u\le\pi/8$, and the first product is at least $\exp(-52\pi^2)>2^{-1000}$. For $2\le j\le H$, the absolute ratio to the first factor is at most $\exp(-j^2/(5H^2))$ using $\operatorname{sinc}(v)\le\exp(-v^2/6)$ on $[0,\pi]$ from the sine product. For $j>H$ the ratio is at most $0.7 H/j$ by the inverse-argument bound and $a\ge1/2$. Since $|\sin(jt)|\le j\sin t$ on $[0,\pi]$, the relative tail is at most

$$
 \sum_{j\ge2}j^2 e^{-64 j^2/5}
 +0.7^s (H^2+H^3/(s-3))\lt 1/2 .
$$

For the second sum use a first term and the integral of the decreasing power from $H$ onward. For the first one the ratio of successive terms is below $1/2$. The basis normalization is $2/H$. Absolute uniform convergence and continuity of kernels after two steps identify the representative also at fixed endpoints. This proves the assertion.

For $R\ge8$ use $H=R$ for the middle $m-2$ steps. Each outer step integrated against $\sin(\pi z/R)$ contributes at least $D(x)/(100 R)$ at its pinned end. Indeed for $x\lt 1/4$ use $[a-x,a]$ for $P$, and $[a/2,a]$ for $F$. For $1/4\le x\le2$ use $[\max(x,a),\max(x,a)+1/8]$. For $x>2$ use $[x-1/2,x-1/4]$. These intervals satisfy the indicated constraints and the bound follows from $\sin(\pi z/R)\ge2\min(z,R-z)/R$ and density at least $1/2$. For the short case with $m\ge8192$ take $H=\sqrt{m/128}\le R$ directly for the whole bridge. The two pinned sines are at least $1/H$.

For completeness, at $R\lt 8$ move to the interval $J=[0.70,0.74]$ in a fixed number of steps. While $x>1$, decrease by a value in $[1/4,3/8]$ until $x\le1$, which leaves $x>1/2$. From $x\in[1/2,1]$ move directly to $J$ and remain there. From $0\lt x\lt 1/2$ of type $P$ first use $[a-x,a+x]\cap[1/2,1]$ of length at least $x$. From $0\le x\lt 1/2$ of type $F$ first use $[1/4,1/2]$, from which $J$ is accessible. All costs here are lower bounds on path mass. In 32 moves the mass ending in $J$ is at least $2^{-210} D(x)$, by multiplying the indicated interval lengths times $1/2$ and using $D\le9$. Apply this from both ends, and integrate every remaining free variable on $J$ with each step density at least $1/2$. Since $128\le m\lt 2L\le16384$, this suffices for the stated $c$. For $m\lt 8192$ at the short pins simply use $J$ for every interior variable, for every $R$. This completes both lower bounds.

For vector states put $W(x)=\prod_{j=1}^d \left(D_j(x_j)/R\right)$ and write $K$ for the vector block including interactions. By independent scalar coins and the product of interaction tests on their marks we obtain a marked coin with bias

$$
 p(x,y)=\frac{R^d K(x,y)}{A^d W(x)W(y)}
 \quad\text{and}\quad \eta=2^{-1000}(c/A)^d\le p(x,y)\le1 .
$$

Indeed Lemma 5's denominator in measure units for each coordinate is $A D(x)D(y)/m^{3/2}$ since $D\le R+1\lt \sqrt m$. Thin by $(R/\sqrt m)^3$ for each coordinate. In particular $W(x)=R^{-d}\prod_{j=1}^d D_j(x_j)$, so the product of all the scalar denominators after thinning is $A^d W(x) W(y)/R^d$. The total interaction weight on fewer than $2L$ steps is at least $\exp(-m/R^2)>2^{-1000}$ by $\log(1-t)\ge-2t$ for $0\le t\le1/2$. Conditional on success the marks are the full weighted bridge. Cost is $O_d(m)$.

If $N\lt L$, use Lemma 5 directly for $N\ge12$ on all coordinates followed by the interaction tests. Since $D$ at either pin is at most two, the lower bounds give a constant success probability depending only on $d$. For smaller $N$ propose the first $N-1$ increments unconditionally, check all restrictions and accept with the final step density in each coordinate (at most one), then test the interactions. Restricting every free variable to $J$ bounds the success probability below by a positive constant. Repeating these marked trials solves the short case.

### 7. From local density tests to an exact joint sample

The following transfer result isolates the part of the proof that does not use the structure of a strip.

**Theorem 7 (path of marked kernels).** On a common state space with sampleable probability measure $\mu$, consider an ordered path with $M\ge1$ edges, pinned ends, interior reference measure $\mu^{M-1}$ and unnormalized weight $\prod_i p_i(x_{i-1},x_i)$. For a known $0<\eta\le1$ suppose every factor is in $[\eta,1]$, and independent marked coins with precisely these biases cost at most $T_i\ge1$ in expectation, uniformly in the arguments. Marks are to be independent conditional on the complete state path, with the corresponding conditional success laws. Counting a $\mu$ draw and state manipulation at unit expected cost, the full sample including all marks costs $O_\eta(\sum_i T_i)$ in expectation. The procedure uses no pointwise numerical access to the factors.

**Proof.** Group consecutive factors in lengths between $B$ and $2B-1$, absorbing a remainder in the last group, with a fixed $B\ge2$ so large that

$$
 \eta^{-2}(1-\eta)^{B-1}\le 1/32.
$$

One can find $B$ by repeated multiplication. For $M\lt B$ use a single group. The parameters $B$ and all constants in the amplification tests are fixed by the input bound $\eta$ and can be prepared once. A group kernel $Q$ is obtained by integrating the product over the intervening $\mu$ variables. Propose those variables independently from $\mu$ and ask for all its coins to succeed. This gives a $Q$ coin, bounded below by $\rho=\eta^{2B}$, with a full conditional group mark. Store or discard the mark as needed. One group alone is handled by repeating until success.

For a group of length at least $B$, compare two rows of a partial product of its kernels, beginning with two different input states, and denote the pointwise ratio by $r$. It starts in $[\eta,1/\eta]$. On appending a kernel $p$ the new ratio at $z$ is the average of $r(u)$ against the second row times $p(u,z)\mu(du)$, normalized. Each averaging law contains at least $\eta$ times the normalized second row against $\mu$, independent of $z$. Thus the oscillation contracts by $1-\eta$ at every extension, while the minimum stays at least $\eta$. The final ratio has supremum at most $33/32$ times its infimum. The column statement follows by reversing all factors and transposing them. This argument requires no common eigenfunction.

At a nonpinned group junction with neighbors $x,y$ the conditional weight relative to $\mu$ is $q(z)=Q_-(x,z)Q_+(z,y)$. Let $q_0$ be the same expression with both neighbors replaced by fixed reference states (one may draw these independently once from $\mu$ and condition on them). Write $Z=\int q\,d\mu$ and $Z_0=\int q_0\,d\mu$. Row and column comparisons bound the spread of $q/q_0$ by $(33/32)^2$. Averaging with weight $q_0$ gives

$$
 q(z)Z_0\ge(32/33)^2 q_0(z)Z .
$$

At each update choose, with probability $\alpha=3/4$, the neighbor-independent distribution $q_0/Z_0$ relative to $\mu$, sampled by direct rejection. Otherwise the required density is proportional to

$$
 H(z)=q(z)Z_0-\alpha q_0(z)Z\ge ((32/33)^2-\alpha)\rho^4\ge \rho^4/8 .
$$

It integrates to $(1-\alpha)ZZ_0$. Both $U=q(z)Z_0$ and $V=q_0(z)Z$ have coins using fresh group coins and an independent $\mu$ draw for the integrated factor. For a proposal $z\sim\mu$, mix the complement of the $U$ coin and the $V$ coin with probabilities $1/(1+\alpha)$ and $\alpha/(1+\alpha)$. The result has bias $(1-H(z))/(1+\alpha)$. Amplify by $1+\alpha$ with Lemma 3 and slack $\rho^4/8$, then complement the result. Acceptance is exactly $H(z)$. Thus both branches are implementable with bounded expected numbers of calls depending only on $\eta$. Crucially the integrals were themselves sampled. Subtracting an unnormalized common part and choosing a fixed branch probability without correcting its mass could change the target law.

For clarity, here are the joint sampling and cost arguments. Consider independent rate-one clocks at internal junctions and the preceding update at each ring. Trace all junctions at time zero simultaneously backwards. Repeatedly take the latest preceding ring among active junctions, remove its site from the active set, and record its site and branch. For the dependent branch insert both nonpinned neighbors, merging duplicates. Ignored rings outside the active set cannot affect the requested values before the next explored ring. Independent increments of the Poisson processes in the backward direction make the next site uniform among active sites, so there is no need to generate times. A list with a position array supports selection, insertion and removal by exchange with the last entry in constant work.

The expected change of active count is at most $-1+2(1-\alpha)=-1/2$, so the expected record count is at most twice the initial count, by truncation at any fixed number of records. Moreover, if $e_j$ is the expected number of records at site $j$, each removal can be charged to initial activity or an attempted insertion. Hence $e_j\le 1+(e_{j-1}+e_{j+1})/4$, with zero boundary counts, so $\max_j e_j\le2$. This local estimate permits unequal costs $T_i$.

Read the records in reverse, using fresh branch-specific simulation at the recorded site. All values needed by that branch have already been assigned or pinned. To verify the law, couple to a process started in the junction target law a finite time in the past with the same clocks and branch seeds. Each update preserves the target by its conditional distribution. As the starting time tends to minus infinity the probability that the finite backward exploration reaches it tends to zero. On the complementary event all requested values agree. Thus the algorithm samples the full junction law. The uniforms for evaluating a branch can be supplied as independent streams, separate from the branch selectors.

Each update costs at most a constant depending on $\eta$ times the sum of the two adjoining groups' costs, measured as sums of the $T_i$. After junctions are generated, for each group repeat its marked coin at the sampled endpoints until success, independently across groups. The expected cost is at most the group's trial bound divided by $\rho$, and the conditional law is exact by factorization. The local record bound and one final sweep give the stated sum. This proves Theorem 7.

### 8. Assembly, setup cost and limitations

For $N\ge L$ divide into lengths $L$ through $2L-1$. At each internal cut the two neighboring vector densities contribute the same weight $W^2$. Use as reference $\mu$ the probability measure with density proportional to $W^2$ on $I^d$. Draw it coordinatewise by uniform rejection with acceptance $D_j(x_j)^2/(R+1)^2$. On the middle half of the interval $D_j\ge R/4$ so the mean cost is bounded in each coordinate. Endpoint weights are fixed. Consequently the remaining path weight relative to this reference is precisely proportional to the product of the $p$ factors from Section 6. Apply Theorem 7 with $T_i$ bounded by a dimension-dependent constant times the length of block $i$. Its marks supply every missing physical state. Positivity, exactness and the linear total follow. Compute $128R^2$ and compare with $N$ before forming an integer block size, so a short chain in a huge ball never incurs a radius-sized setup. All constants can be constructed by field operations and finite loops. This completes Theorems 2 and 1.

The output-order bound is asymptotic. In particular the conservative $\eta$ and the grouping length in Section 7 make literal use of the worst-case parameters impractical. We give no finite-bit cost, wall-clock improvement or floating-point exactness claim. The interaction bound constrains total loss per diffusion time. The argument does not establish the same bound for a fixed strong interaction per step at growing radius, self-avoidance, prescribed knot types or an unbounded ratio of edge lengths. The tests in Sections 4–6 avoid a table of continuous conditional volumes. Theorem 7 still requires a uniform positive lower bound for the rescaled block coins and a sampleable common reference. General rapidly mixing processes need not supply these inputs.

## 参考文献

1. J. Cantarella and C. Shonkwiler (2016). The symplectic geometry of closed equilateral random walks in 3-space. *Annals of Applied Probability* 26, 549–596. [DOI](https://doi.org/10.1214/15-AAP1100).
2. Y. Diao, C. Ernst, A. Montemayor and U. Ziegler (2012). Generating equilateral random polygons in confinement II. *Journal of Physics A* 45, 275203. [DOI](https://doi.org/10.1088/1751-8113/45/27/275203).
3. C. Shonkwiler and K. Theis (2026). Direct sampling of confined polygons in linear time. *SIAM Journal on Discrete Mathematics* 40, 505–535. [DOI](https://doi.org/10.1137/25M1747610).
4. J. Cantarella, H. Schumacher and C. Shonkwiler (2024). A faster direct sampling algorithm for equilateral closed polygons and the probability of knotting. *Journal of Physics A* 57, 285205. [DOI](https://doi.org/10.1088/1751-8121/ad54a8).
5. J. Cantarella and H. Schumacher. CoBarS: Fast reweighted sampling for polygon spaces in any dimension. [Preprint](https://arxiv.org/abs/2310.19134), [DOI](https://doi.org/10.1137/23M1620740).
6. M. Huber (2016). Nearly optimal Bernoulli factories for linear functions. *Combinatorics, Probability and Computing* 25. [Author manuscript](https://arxiv.org/abs/1308.1562).
7. A. Galves, N. L. Garcia, E. Löcherbach and E. Orlandi (2013). Kalikow-type decomposition for multicolor infinite range particle systems. *Annals of Applied Probability* 23, 1629–1659. [DOI](https://doi.org/10.1214/12-AAP882).
8. K. Anand, A. Göbel, M. Pappik and W. Perkins (2023). Perfect sampling for hard spheres from strong spatial mixing. *APPROX/RANDOM*. [DOI](https://doi.org/10.4230/LIPIcs.APPROX/RANDOM.2023.38).
9. A. Lee, A. Doucet and K. Łatuszyński (2014 preprint). Perfect simulation using atomic regeneration with application to Sequential Monte Carlo. [arXiv](https://arxiv.org/abs/1407.5770).
10. G. Deligiannidis, A. Doucet and S. Rubenthaler (2020 preprint). Ensemble Rejection Sampling. [arXiv](https://arxiv.org/abs/2001.09188).
11. H. Guo, M. Jerrum and J. Liu (2019). Uniform Sampling Through the Lovász Local Lemma. *Journal of the ACM* 66(3), Article 18. [DOI](https://doi.org/10.1145/3310131).
