# Boolean Lautum Information: Exact Boundary Optimization and an Unbounded Separation from Parity

## Abstract

Two terminals observe uniform binary vectors related by a binary symmetric channel and each report one bit. We maximize the relative entropy from the independent output law to the correlated output law, namely the lautum information of the reported bits. We determine its exact leading coefficient when the reference crossover probability tends to zero, with an error uniform over the dimension and all Boolean encoder pairs. The coefficient reduces to a separated-set product problem on the discrete cube and hence, by Harper's vertex-isoperimetric theorem, to an explicit finite optimization over simplicial initial segments. Its optimum is asymptotic to $\kappa\sqrt n$, where $\kappa=\max_{\delta\ge0}\delta\Phi(-\delta)^2\approx0.0479290955$. Every asymptotically optimal pair has a unique forbidden zero-noise output cell whose set separation is asymptotic to $0.4520128144\sqrt n$ and whose two marginal masses tend to $0.3256298755$. In contrast, every balanced Boolean pair has leading coefficient at most $1/2$. An exact rational certificate at $n=128$ gives a strict gap exceeding $1.264$ nats over the entire balanced class. This disproves the unrestricted nonlocal parity upper bound proposed as a possible route to the most discriminative Boolean function problem. It does not contradict the corresponding mutual-information or local Fisher-information results. The main asymptotic first takes the noise to zero at fixed dimension; a uniform remainder also gives a specified simultaneous limit.

## 1. Problem, contribution, and prior work

Information extremizers can depend strongly on the direction of relative entropy. For a joint law $P_{UV}$, ordinary mutual information is $D(P_{UV}\Vert P_U P_V)$, whereas lautum information is $D(P_U P_V\Vert P_{UV})$. The latter quantity and its information-theoretic interpretations were introduced by Palomar and Verdú [PV08]. We study its optimal retention when two correlated binary vectors are separately reduced to one bit.

For the forward direction, Pichler, Piantanida, and Matz [PPM18] proved that dictator functions maximize the mutual information between the two reported bits. Amari [A11] studied multiterminal compression for local statistical inference. Chen, Watanabe, and Yu [CWY26a] subsequently considered relative entropy between outputs at two different correlations. Their Theorems 1 and 2 establish parity-level optimality for balanced encoder pairs, and for identical encoders at nonnegative correlations. Their Section III-D leaves the different, biased case open. Section IV displays a proposed unrestricted KL upper bound which would imply the Fisher-information comparison: it is numbered (49) in the v1 PDF and (53) in the v1 HTML. The local Fisher problem was later resolved in [CWY26b]; that paper explicitly separates its local conclusion from finite parameter separation.

Here the first correlation is zero and the second tends to one. The resulting KL direction is exactly lautum information, because the individual output marginals do not depend on the source correlation. A rare joint event under the highly correlated reference can have positive mass under independence. Its Hamming separation then enters the coefficient of the logarithmic divergence. Balanced encoders cannot exploit this mechanism at its full strength.

**We determine the exact leading coefficient over every Boolean encoder pair and show that its optimum grows as $\kappa\sqrt n$, whereas every balanced pair has coefficient at most $1/2$.** The result includes a finite-dimensional global optimization, a sharp high-dimensional constant, convergence of optimal separation and marginal parameters, a uniform remainder, and a strictly certified finite counterexample. The optimization is over all separate Boolean functions; it does not assume threshold structure.

The classical tools are stated with their provenance. Harper's vertex-isoperimetric theorem [H66, R19] supplies the finite geometric compression. The uniform normal approximation to a symmetric binomial is a standard Berry--Esseen input [E45]. We give the concentration and one-variable optimization arguments needed to pass from this profile to the global sharp constant. We do not claim a new isoperimetric theorem, a new information measure, or a new general principle that nonlinear encoders can outperform linear codes. The latter phenomenon already occurs in the positive-rate distributed testing results of Girish, Cung, and Telatar [GCT26]. Their vector-valued coding and blocklength exponent problem differs from our fixed total of two output bits. Wu and Watanabe [WW26] study testing against dependence with a compressed first terminal and the entire second vector available at the receiver, which is also a different communication model. Li and Médard [LM21] provide a further technical comparison through boundary extremizers of Boolean noise moments; their objective is not the two-bit lautum functional studied here.

All logarithms are natural. Numerical certificates supplement the proofs and are not used to justify the universal asymptotic statements.

## 2. Model and principal results

Let $Q_n=\{0,1\}^n$, $n\ge1$, with uniform probability $\mu_n$. The unnormalized Hamming distance is $d_H$. For $0<\varepsilon<1/2$, draw $X$ uniformly and set

$$
Y=X\mathbin\oplus Z,\qquad Z_i\stackrel{\mathrm{iid}}\sim\operatorname{Bernoulli}(\varepsilon),
\tag{1}
$$

independently of $X$. The source correlation in the sign representation is $\rho=1-2\varepsilon$. Encoders $f,g:Q_n\to\{0,1\}$ act separately, without interaction. Write $P_\varepsilon^{f,g}$ for the law of $(f(X),g(Y))$, and $P_{\mathrm{ind}}^{f,g}=P_{1/2}^{f,g}$ for the law with independent input vectors. Define

$$
K_n(\varepsilon)=\max_{f,g}D(P_{\mathrm{ind}}^{f,g}\Vert P_\varepsilon^{f,g}).
\tag{2}
$$

The maximum exists because there are finitely many deterministic encoder pairs. The law in (1) has full support, so every output cell with positive independent mass also has positive reference mass.

For nonempty sets $A,B\subseteq Q_n$, put $d(A,B)=\min_{x\in A,y\in B}d_H(x,y)$. Empty cells will always have zero weight and are omitted. For $u,v\in\{0,1\}$, write $A_u=f^{-1}(u)$ and $B_v=g^{-1}(v)$, and define

$$
C_n(f,g)=\sum_{u,v:\,A_u,B_v\ne\varnothing}
\mu_n(A_u)\mu_n(B_v)d(A_u,B_v),\qquad
\Gamma_n=\max_{f,g}C_n(f,g).
\tag{3}
$$

For an integer $t\ge0$, the closed neighborhood is

$$
N_t(A)=\{x\in Q_n:d_H(x,A)\le t\},\qquad N_t(\varnothing)=\varnothing.
\tag{4}
$$

Identify a vertex with its set of one-coordinates. The simplicial order first sorts by cardinality; within a layer, $S$ precedes $T$ when the least element of $S\triangle T$ belongs to $S$. Let $I_m$ be its first $m$ vertices, including $I_0=\varnothing$ and $I_{2^n}=Q_n$.

**Theorem 1 (exact boundary optimization and uniform remainder).** For every $n\ge1$ and $0<\varepsilon<1/2$, with $L=\log(1/\varepsilon)$,

$$
\Gamma_n L-n\log2
\ \le\ K_n(\varepsilon)\ \le\
\Gamma_n L+n\log\frac{2}{1-\varepsilon}.
\tag{5}
$$

In particular, $K_n(\varepsilon)/L\to\Gamma_n$ as $\varepsilon\downarrow0$ at fixed $n$. Its exact value is

$$
\Gamma_n=\max\left\{\frac12,
\max_{\substack{1\le d\le n\\0\le m\le2^n}}
\frac{d\,m\,[2^n-|N_{d-1}(I_m)|]}{4^n}\right\}.
\tag{6}
$$

Independent private randomization, or a shared seed independent of both the hypothesis and source that may be revealed to the receiver, cannot increase the two-hypothesis divergence maximum $K_n(\varepsilon)$.

Formula (6) is a finite exact reduction. We make no polynomial-time claim for evaluating it as a function of $n$.

Let $\Phi$ and $\phi$ be the standard normal distribution function and density, and write $Q(t)=\Phi(-t)$.

**Theorem 2 (sharp dimension law and optimal parameters).** There is a unique $\delta_*>0$ satisfying

$$
Q(\delta_*)=2\delta_*\phi(\delta_*).
\tag{7}
$$

With $\kappa=\delta_*Q(\delta_*)^2$, one has

$$
\frac{\Gamma_n}{\sqrt n}\longrightarrow\kappa,
\qquad
\delta_*\approx0.4520128144,\quad
\kappa\approx0.0479290955.
\tag{8}
$$

Suppose a sequence of deterministic encoder pairs satisfies $C_n(f_n,g_n)/\sqrt n\to\kappa$. For all sufficiently large $n$, their zero-noise output table has exactly one empty cell. After relabeling the outputs, let that cell be $A_n\times B_n$, with $A_n\cap B_n=\varnothing$, and put $d_n=d(A_n,B_n)$. Then

$$
\frac{d_n}{\sqrt n}\to\delta_*,\qquad
\mu_n(A_n)\to Q(\delta_*),\qquad
\mu_n(B_n)\to Q(\delta_*).
\tag{9}
$$

Opposite complete Hamming balls attain these asymptotics. Equation (9) concerns separation and marginal masses; it is not a uniqueness or symmetric-difference stability theorem for the sets themselves.

**Corollary 3 (a specified simultaneous limit).** If $\varepsilon_n\in(0,1/2)$ and

$$
\frac{\log(1/\varepsilon_n)}{\sqrt n}\longrightarrow\infty,
\tag{10}
$$

then

$$
\frac{K_n(\varepsilon_n)}{\sqrt n\log(1/\varepsilon_n)}\longrightarrow\kappa.
\tag{11}
$$

Every sequence of exact deterministic maximizers in (2), at these noise levels, also satisfies the parameter conclusion (9). No claim is made here for other simultaneous scales.

**Theorem 4 (finite strict separation from every balanced pair).** At $n=128$, take

$$
A=\{x:|x|\le61\},\qquad B=\{y:|y|\ge67\},\qquad f=\mathbf1_A,\quad g=\mathbf1_B.
\tag{12}
$$

For every $0<\varepsilon\le2^{-32}$,

$$
D(P_{\mathrm{ind}}^{f,g}\Vert P_\varepsilon^{f,g})
-\max_{\substack{\mu_n(h^{-1}(1))=1/2\\\mu_n(j^{-1}(1))=1/2}}
D(P_{\mathrm{ind}}^{h,j}\Vert P_\varepsilon^{h,j})>1.264.
\tag{13}
$$

The same existence statement holds for every $n\ge128$ by ignoring the additional coordinates. The comparison includes all matching parity functions and all Boolean functions whose sign representations are concentrated on a single nonzero Fourier level. The number 128 is a certified witness dimension, not a claimed minimum.

## 3. Balanced encoders and randomization

**Proposition 5 (balanced benchmark).** For $n\ge1$ and $0<\varepsilon<1/2$, the maximum in (13) equals

$$
B(\varepsilon)=-\frac12\log\bigl(1-(1-2\varepsilon)^2\bigr)
=-\frac12\log\bigl(4\varepsilon(1-\varepsilon)\bigr).
\tag{14}
$$

*Proof.* Use the sign encoders $F=(-1)^h$ and $G=(-1)^j$. Balance means $\mathbb EF=\mathbb EG=0$. With the orthonormal Fourier characters $\chi_S(x)=(-1)^{\sum_{i\in S}x_i}$, the noise operator is diagonal:

$$
c=\mathbb E[F(X)G(Y)]
=\sum_{S\ne\varnothing}\widehat F(S)\widehat G(S)\rho^{|S|}.
\tag{15}
$$

This identity follows by expanding both functions and using independence of the coordinate pairs: $\mathbb E[\chi_S(X)\chi_T(Y)]=0$ unless $S=T$, in which case it is $\rho^{|S|}$. Parseval and Cauchy--Schwarz give

$$
|c|\le\rho\sum_{S\ne\varnothing}|\widehat F(S)\widehat G(S)|\le\rho.
\tag{16}
$$

The reference output cells have probabilities $(1+uvc)/4$ for $u,v\in\{-1,1\}$, while the independent output is uniform on four points. Its divergence is $-\tfrac12\log(1-c^2)$, which is increasing in $|c|$. The matching dictators $F(x)=(-1)^{x_1}$ and $G(y)=(-1)^{y_1}$ attain $c=\rho$. This proves (14). Matching degree-$k$ parities give $-\tfrac12\log(1-\rho^{2k})$, whose maximum for $0<\rho<1$ is attained at $k=1$. $\square$

This is an elementary special case of the balanced comparison in [CWY26a], reproduced to make the benchmark and its full scope explicit. In particular,

$$
\frac{B(\varepsilon)}{\log(1/\varepsilon)}\longrightarrow\frac12.
\tag{17}
$$

**Lemma 6 (randomization does not improve the maximum).** The deterministic maximum (2) remains the maximum when the separate encoders use any random seeds independent of the hypothesis and source, with or without their revelation to the receiver.

*Proof.* Conditional on all seeds, the two encoders are deterministic maps. Private randomization can be represented this way because their input sets and output alphabets are finite. Conditional divergences are at most $K_n(\varepsilon)$. If the seeds are revealed, the chain rule for relative entropy makes the divergence their average, since their marginal law is the same under both hypotheses. If they are hidden, marginalizing them cannot increase divergence. For completeness, the last assertion follows from the log-sum inequality applied separately to each output cell; for an arbitrary seed space its integral form follows from Jensen's inequality for the convex function $t\mapsto t\log t$. A deterministic maximizing pair is permitted in either class, giving equality of optima. $\square$

For randomized protocols, Lemma 6 compares the two induced hypothesis laws. With a hidden common seed, their divergence need not equal the lautum information of the unconditioned output pair, since that seed can itself correlate the outputs under independent inputs. A seed correlated with the hypothesis or unknown source, interaction between terminals, and additional messages are not covered.

## 4. Uniform expansion and the four-cell support geometry

**Lemma 7 (uniform cell-distance expansion).** For every deterministic pair and the entire range $0<\varepsilon<1/2$,

$$
C_n(f,g)L-n\log2
\le D(P_{\mathrm{ind}}^{f,g}\Vert P_\varepsilon^{f,g})
\le C_n(f,g)L+n\log\frac{2}{1-\varepsilon}.
\tag{18}
$$

*Proof.* Consider any nonempty output cell $S\times T$. Let $p=\mu_n(S)\mu_n(T)>0$, $q=P_\varepsilon(X\in S,Y\in T)$, and $d=d(S,T)$. The exact noise formula is

$$
q=2^{-n}\sum_{x\in S,y\in T}\varepsilon^{d_H(x,y)}(1-\varepsilon)^{n-d_H(x,y)}.
\tag{19}
$$

There is at least one pair at distance $d$, so

$$
q\ge2^{-n}\varepsilon^d(1-\varepsilon)^n.
\tag{20}
$$

Every pair in the sum has distance at least $d$. Since both noise factors are at most one,

$$
q\le2^{-n}|S||T|\varepsilon^d=2^n p\varepsilon^d.
\tag{21}
$$

The latter inequality gives $p\log(p/q)\ge p(dL-n\log2)$. Summing over all nonempty cells, whose independent probabilities sum to one, proves the lower bound. The former gives

$$
\sum p\log(p/q)
\le C_n(f,g)L+n\log2-n\log(1-\varepsilon)+\sum p\log p.
\tag{22}
$$

Since $\sum p\log p\le0$, the upper bound follows. Empty cells have zero mass under both laws and contribute zero. The estimates are independent of the encoder pair, allowing the maximization in (2) before taking any limit. $\square$

Define the separated-set profile

$$
M_n(d)=\max\{\mu_n(A)\mu_n(B):d(A,B)\ge d\},\qquad 1\le d\le n,
\tag{23}
$$

where empty sets are permitted with product zero.

**Lemma 8 (complete support classification).** For every $n\ge1$,

$$
\Gamma_n=\max\left\{\frac12,\max_{1\le d\le n}dM_n(d)\right\}.
\tag{24}
$$

*Proof.* If either encoder is constant, its output law does not depend on $\varepsilon$, and $C_n(f,g)=0$. Suppose both encoders are nonconstant. At zero noise, a cell $A_u\times B_v$ is occupied precisely when $A_u\cap B_v\ne\varnothing$, equivalently when its set distance is zero. All four independent cell masses are positive.

There can be zero, one, or two empty zero-noise cells. Three or four would make an output marginal empty. If two cells are empty, they cannot be in the same row or column, again because both output marginals are nonempty. They must therefore be opposite cells. After output relabeling, the two encoder partitions coincide: $A=B$ and the other class is $A^c$. Any nonempty proper subset of the connected cube has an edge to its complement, so $d(A,A^c)=1$. Writing $a=\mu_n(A)$ gives

$$
C_n(f,g)=2a(1-a)\le\frac12.
\tag{25}
$$

Matching dictators attain equality. If there is exactly one empty cell, relabel it as $A\times B$, where $A,B$ are disjoint and nonempty. All other cells have distance zero. Consequently $C_n(f,g)=d(A,B)\mu_n(A)\mu_n(B)\le\max_d dM_n(d)$. If there is no empty cell, the coefficient is zero. This proves the upper bound in (24).

Conversely choose any sets with distance at least $d$ and use their indicators. If their union is not the whole cube, the only empty zero-noise cell is $A\times B$, so its coefficient is at least $d\mu_n(A)\mu_n(B)$. If their union is the cube, they are complementary nonempty sets, their distance is one, and their two-empty-cell coefficient is at least the same product. Empty sets give zero. Maximizing over these pairs and including matching dictators proves the lower bound. $\square$

The separate $1/2$ term is essential: a formula retaining only one forbidden cell would miss the dictator benchmark.

## 5. Exact finite geometry and uniform normal profile

We use the following classical input in precisely its vertex-neighborhood form. Harper's theorem [H66], as stated and extended to all integer radii in [R19, Theorem 1 and the following paragraph], says

$$
|N_t(A)|\ge|N_t(I_{|A|})|\qquad(t\ge0).
\tag{26}
$$

The neighborhood of a simplicial initial segment is itself a simplicial initial segment, so the one-step theorem iterates. No edge-boundary isoperimetric statement is being substituted for (26).

**Lemma 9 (finite profile).** For $1\le d\le n$,

$$
M_n(d)=\max_{0\le m\le2^n}
\frac{m}{2^n}\left(1-\frac{|N_{d-1}(I_m)|}{2^n}\right).
\tag{27}
$$

*Proof.* For a fixed $A$, every set at distance at least $d$ is contained in $Q_n\setminus N_{d-1}(A)$, and this full complement maximizes its size. Equation (26) can only enlarge this complement while preserving $|A|$. Conversely the initial segment and its indicated neighborhood complement are an admissible pair. Empty and full initial segments contribute zero. $\square$

Combining Lemmas 7--9 with Lemma 6 proves Theorem 1. In particular the neighborhood radius is $d-1$, because the required distance is at least $d$.

Let

$$
F_n(r)=2^{-n}\sum_{j=0}^{\min(r,n)}\binom nj,
\quad F_n(r)=0\ (r<0),\qquad
p_n=\max_j2^{-n}\binom nj,
\tag{28}
$$

and set

$$
L_n(d)=\max_{0\le r\le n}F_n(r)[1-F_n(r+d-1)].
\tag{29}
$$

**Lemma 10 (partial-layer control).** Uniformly in $1\le d\le n$,

$$
L_n(d)\le M_n(d)\le L_n(d)+p_n.
\tag{30}
$$

*Proof.* The complete ball $A=\{|x|\le r\}$ and the opposite tail $B=\{|y|\ge r+d\}$ have product (29) and separation at least $d$. This gives the lower bound. For a nonempty proper $I_m$, choose the largest $r\ge0$ for which the complete ball $\{|x|\le r\}$ is contained in $I_m$. Then

$$
\{|x|\le r\}\subseteq I_m\subseteq\{|x|\le r+1\}.
\tag{31}
$$

The $d-1$ neighborhood of the inner ball is the ball of radius $r+d-1$, saturated at the whole cube when appropriate. Hence its product in (27) is at most

$$
F_n(r+1)[1-F_n(r+d-1)]\le L_n(d)+p_n.
\tag{32}
$$

The empty and full segments have product zero. A singleton has $r=0$, so no expansion formula for an empty ball of radius $-1$ is needed. $\square$

Partial layers cannot be discarded in an exact finite formula. For example, $M_2(1)=1/4$, whereas $L_2(1)=3/16$.

The standard uniform Berry--Esseen estimate for sums of unbiased Bernoulli variables [E45, Chapter III, Section 3, Theorem 1 and Remark 1, equation (15'), p. 43] gives an absolute constant $C_0$ such that

$$
\sup_{r\in\mathbb Z}\left|F_n(r)-\Phi\left(\frac{2r-n}{\sqrt n}\right)\right|\le\frac{C_0}{\sqrt n}.
\tag{33}
$$

Esseen uses the midpoint convention at CDF jumps; taking right limits yields the same uniform bound for the right-continuous CDF used here, since $\Phi$ is continuous. This is the only normal-approximation input. It also implies $p_n=O(n^{-1/2})$: subtract (33) at consecutive integers and bound the normal CDF increment by $2/\sqrt{2\pi n}$.

**Lemma 11 (uniform profile).** For an absolute constant $C_1$,

$$
\sup_{1\le d\le n}|M_n(d)-Q(d/\sqrt n)^2|\le\frac{C_1}{\sqrt n}.
\tag{34}
$$

*Proof.* Put $z_r=(2r-n)/\sqrt n$ and $\beta=(d-1)/\sqrt n$. By (33), the product in (29) differs uniformly by at most $2C_0/\sqrt n$ from

$$
H_\beta(z_r)=\Phi(z_r)\Phi(-z_r-2\beta).
\tag{35}
$$

The function $\log\Phi$ is strictly concave. Indeed if $R(z)=\phi(z)/\Phi(z)$, then

$$
R'(z)=-R(z)[z+R(z)]<0,
\tag{36}
$$

because $z\Phi(z)+\phi(z)=\int_{-\infty}^z(z-u)\phi(u)\,du>0$. Therefore $H_\beta$ is strictly log-concave and symmetric about $-\beta$; its unique maximum over the real line is $Q(\beta)^2$.

Choose an integer $r$ nearest to $(n-d+1)/2$, which belongs to $[0,n]$ for the stated range of $d$. Then $|z_r+\beta|\le1/\sqrt n$. Since $|H_\beta'(z)|\le2/\sqrt{2\pi}$ for all $z,\beta$, imposing this grid changes the maximum by $O(n^{-1/2})$, uniformly in $d$. Combine this with (30), (33), and $p_n=O(n^{-1/2})$. Finally $Q(t)^2$ has a uniformly bounded derivative, so replacing $(d-1)/\sqrt n$ by $d/\sqrt n$ has the same order of error. $\square$

## 6. Global optimization, tail control, and rigidity

The absolute error in (34) cannot be multiplied by a distance as large as $n$ and discarded. A separate tail estimate is needed.

**Lemma 12 (separated-set concentration).** For every $1\le d\le n$,

$$
M_n(d)\le\min\{1/4,\exp(-d^2/n)\}.
\tag{37}
$$

*Proof.* The first bound follows from disjointness. For the second, take a nonempty $A$ and set $W(x)=d_H(x,A)$, $a=\mathbb EW(X)$. Changing one coordinate changes $W$ by at most one. Reveal the independent unbiased coordinates successively. Conditional on the past, each Doob martingale difference has two equiprobable values $\pm c_i/2$ with $|c_i|\le1$: the difference of the two conditional means is at most one by coupling the unrevealed coordinates identically. Thus its conditional moment generating function is at most $\exp(\theta^2/8)$, using $\cosh t\le\exp(t^2/2)$. Iteration and the exponential Markov inequality yield, for $u\ge0$,

$$
\Pr(W-a\ge u),\ \Pr(W-a\le-u)\le\exp(-2u^2/n).
\tag{38}
$$

The hyperbolic-cosine inequality follows by integrating $(\log\cosh t)'=\tanh t\le t$ for $t\ge0$ and using evenness. Since $W=0$ precisely on $A$, its lower tail bounds $\mu_n(A)$ by $\exp(-2a^2/n)$. A separated $B$ is contained in $\{W\ge d\}$. If $a\le d$, use the upper tail at $d-a$; if $a>d$, use only $\mu_n(B)\le1$. In both cases,

$$
\mu_n(A)\mu_n(B)
\le\exp\left(-\frac{2[a^2+(d-a)_+^2]}n\right)
\le\exp(-d^2/n).
\tag{39}
$$

The final inequality follows by minimizing the bracket on $0\le a\le d$, and directly when $a>d$. Empty sets give zero. $\square$

This is a direct instance of the classical bounded-difference method; the proof above states all ingredients needed here.

**Proof of the value limit in Theorem 2.** Let $g(t)=tQ(t)^2$. On every bounded range $0\le d/\sqrt n\le R$, (34) implies

$$
\frac{dM_n(d)}{\sqrt n}=g(d/\sqrt n)+O(R/\sqrt n).
\tag{40}
$$

The mesh $1/\sqrt n$ becomes dense. Beyond that range, (37) gives

$$
\frac{dM_n(d)}{\sqrt n}\le\frac d{\sqrt n}\exp\left(-\frac{d^2}{n}\right),
\tag{41}
$$

whose supremum for $d/\sqrt n\ge R$ tends to zero as $R\to\infty$. Consequently the maximum of $dM_n(d)/\sqrt n$ converges to $\max_{t\ge0}g(t)$. The extra term $1/(2\sqrt n)$ in (24) tends to zero.

For $t>0$,

$$
g'(t)=Q(t)[Q(t)-2t\phi(t)],\qquad
\frac{Q(t)}{\phi(t)}=\int_0^\infty e^{-tu-u^2/2}\,du.
\tag{42}
$$

The last integral is strictly decreasing from $\sqrt{\pi/2}$ to zero, while $2t$ is strictly increasing from zero. They intersect exactly once. Since $g(0)=0$ and $g(t)\to0$ at infinity, that intersection is the unique maximizer $\delta_*$. This proves (7)--(8). Opposite complete balls with separation $d_n$ nearest to $\delta_*\sqrt n$ and a lower radius nearest to $(n-d_n+1)/2$ attain (40) by (29), (33), and (35). $\square$

**Proof of the parameter statement in Theorem 2.** Let $C_n(f_n,g_n)/\sqrt n\to\kappa>0$. Lemma 8 shows that for all large $n$ there must be exactly one empty zero-noise cell; every other support pattern has coefficient at most $1/2$. Relabel this cell as $A_n\times B_n$, and put $a_n=\mu_n(A_n)$, $b_n=\mu_n(B_n)$, $\delta_n=d_n/\sqrt n$. Then

$$
\delta_n a_n b_n\to\kappa.
\tag{43}
$$

By (37), the sequence $\delta_n$ stays in a compact subset of $(0,\infty)$; the small-distance assertion also uses $a_nb_n\le1/4$. It follows from (43) that $a_n,b_n$ are bounded away from zero, and from disjointness that they are bounded away from one.

Compress $A_n$ to an initial segment of the same size and choose its largest contained complete-ball radius $r_n$ as in Lemma 10. Put $z_n=(2r_n-n)/\sqrt n$. Equations (31), (33), and $p_n\to0$ imply $a_n-\Phi(z_n)\to0$, and $z_n$ stays bounded. The neighborhood comparison gives

$$
b_n\le1-F_n(r_n+d_n-1).
\tag{44}
$$

Along any convergent subsequence of $(\delta_n,z_n,a_n,b_n)$, write the limit $(\delta,z,a,b)$. Then $a=\Phi(z)$, $b\le\Phi(-z-2\delta)$, and

$$
\kappa=\delta ab
\le\delta\Phi(z)\Phi(-z-2\delta)
\le\delta Q(\delta)^2
\le\kappa.
\tag{45}
$$

All inequalities must be equalities. The uniqueness in (35)--(36) and (42) forces $\delta=\delta_*$, $z=-\delta_*$, and $a=b=Q(\delta_*)$. Every convergent subsequence has that same limit, proving (9). This argument does not identify the shapes of the original sets. $\square$

**Proof of Corollary 3.** Divide (5) by $\sqrt n\ell_n$, where $\ell_n=\log(1/\varepsilon_n)$. The remainder is bounded by $\sqrt n\log(2/(1-\varepsilon_n))/\ell_n$, which tends to zero under (10), and apply (8). If a deterministic pair attains $K_n(\varepsilon_n)$, apply both its upper bound in (18) and the lower bound in (5). They imply

$$
0\le\frac{\Gamma_n-C_n(f_n,g_n)}{\sqrt n}
\le\frac{\sqrt n[\log2+\log(2/(1-\varepsilon_n))]}{\ell_n}\to0.
\tag{46}
$$

The parameter statement follows from Theorem 2. $\square$

## 7. A reproducible strict finite counterexample

The sets in (12) have distance six and the same uniform mass

$$
p=2^{-128}\sum_{j=0}^{61}\binom{128}j
=\frac{112072216098675760894699833211890138653}{2^{128}}.
\tag{47}
$$

Put $w=p^2$ and $C=\binom{128}{6}$. Under independence, the cell $(1,1)$ has mass $w$. Under reference noise $\varepsilon$, its mass $q_\varepsilon$ is at most the probability that at least six coordinates flip. A union bound over all six-coordinate sets gives

$$
q_\varepsilon\le C\varepsilon^6.
\tag{48}
$$

The two-cell log-sum inequality, grouping this cell and its complement, gives

$$
\begin{aligned}
D(P_{\mathrm{ind}}^{f,g}\Vert P_\varepsilon^{f,g})
&\ge w\log\frac{w}{q_\varepsilon}+(1-w)\log\frac{1-w}{1-q_\varepsilon}\\
&\ge w\log\frac1{C\varepsilon^6}-h(w),
\end{aligned}
\tag{49}
$$

where $h(w)=-w\log w-(1-w)\log(1-w)$. The dropped term is $-(1-w)\log(1-q_\varepsilon)\ge0$.

At $\varepsilon=2^{-32}$, exact rational interval arithmetic yields the following outward bounds, in nats. The displayed intervals are widened for readability; the reproducibility materials retain 24 decimal places.

| Quantity | Lower endpoint | Upper endpoint |
|:--|--:|--:|
| Right side of (49) | $11.661295815489$ | $11.661295815490$ |
| $B(2^{-32})$ | $10.397207708515$ | $10.397207708516$ |
| Difference | $1.264088106973$ | $1.264088106974$ |

The first row is a certified lower-bound expression, not a claim to have computed the actual divergence or its global optimum.

For clarity, the certificate can be reconstructed from rational arithmetic alone. Given a positive rational $x$, write $x=2^k y$ with $1\le y<2$. For $z=(y-1)/(y+1)\in[0,1/3)$,

$$
0\le\log y-2\sum_{j=0}^{N-1}\frac{z^{2j+1}}{2j+1}
\le\frac{2z^{2N+1}}{(2N+1)(1-z^2)}.
\tag{50}
$$

The same formula with $y=2$ encloses $\log2$. Combine $k\log2+\log y$, reversing interval endpoints when multiplying by a negative number. The displayed bounds use $N=70$, exact binomial coefficients, and outward decimal rounding. Equation (50) follows by integrating the geometric series for $2/(1-z^2)$ and bounding its remaining positive terms. It supplies an independently checkable proof of the finite inequalities.

To obtain the full interval of noise levels in Theorem 4, subtract (14) from the lower bound (49), put $L=\log(1/\varepsilon)$, and write

$$
G(L)=(6w-1/2)L-w\log C-h(w)+\tfrac12\log[4(1-e^{-L})].
\tag{51}
$$

Exact integer comparison gives $6w>1/2$. Moreover

$$
G'(L)=6w-\frac12+\frac{e^{-L}}{2(1-e^{-L})}>0.
\tag{52}
$$

Thus the certified gap at $L=32\log2$ persists for every larger $L$, equivalently every smaller positive $\varepsilon$. Proposition 5 proves that the comparison is with the whole balanced class. This proves Theorem 4; padding the encoders with ignored coordinates proves the claim for $n\ge128$.

## 8. Interpretation and limits

For each fixed $n$, (5), (14), and (17) give

$$
\lim_{\varepsilon\downarrow0}\frac{K_n(\varepsilon)}{B(\varepsilon)}=2\Gamma_n,
\qquad
\lim_{n\to\infty}\frac1{\sqrt n}
\left[\lim_{\varepsilon\downarrow0}\frac{K_n(\varepsilon)}{B(\varepsilon)}\right]=2\kappa.
\tag{53}
$$

The same normalized ratio tends to $2\kappa$ in the joint region (10). These are the stated meanings of an unbounded separation. They do not assert a growing advantage when a positive noise level is held fixed as $n$ increases.

The mechanism is a support-distance tradeoff. A large forbidden-cell distance makes that cell rare under the correlated reference, but reduces its independent mass. The exact finite profile chooses the optimal tradeoff, and the Gaussian product $\delta Q(\delta)^2$ determines its large-dimensional scale. Two zero-noise forbidden cells force coincident partitions and a coefficient no greater than $1/2$; attaining the stronger scale instead uses a single forbidden cell with two biased, different encoders.

The finite witness and (53) rule out the unrestricted global KL parity inequality in [CWY26a, Section IV; PDF equation (49), HTML equation (53)]. They do not refute any of that paper's proved restricted comparisons, the forward mutual-information result of [PPM18], or the local Fisher-information theorem in [CWY26b]. They do not solve the complete two-correlation optimization away from the boundary. Exact finite-noise optimizers, sharp simultaneous asymptotics outside (10), and geometric stability of near-optimal sets remain open here.

The mathematical proof uses Harper's theorem in the precise version documented in [R19] and the classical estimate (33). All new reductions, uniform estimates, support cases, asymptotic optimizations, and parameter convergence arguments are proved above. There is no machine-checked formal proof in this manuscript.

### Literature access

Full versions of [CWY26a], [CWY26b], [GCT26], [WW26], [LM21], [R19], [A11], [PPM18], and [E45] were available for the comparison. Their identified model definitions and relevant results were inspected; this is not a line-by-line verification of all proofs in those papers. The original publisher text of [H66] was not obtained; its theorem was checked in [R19]. For [PV08], the definition and bibliographic facts were checked in official institutional records and available author-source material; the original full text was not obtained. The literature comparison is limited to the materials actually inspected and does not certify global priority or external peer review.

## References

- **[PV08]** D. P. Palomar and S. Verdú. *Lautum Information*. IEEE Transactions on Information Theory 54(3), 964--975, 2008. [doi:10.1109/TIT.2007.915715](https://doi.org/10.1109/TIT.2007.915715).
- **[A11]** S. Amari. *On Optimal Data Compression in Multiterminal Statistical Inference*. IEEE Transactions on Information Theory 57(9), 5577--5587, 2011. [doi:10.1109/TIT.2011.2162270](https://doi.org/10.1109/TIT.2011.2162270).
- **[PPM18]** G. Pichler, P. Piantanida, and G. Matz. *Dictator Functions Maximize Mutual Information*. Annals of Applied Probability 28(5), 3094--3101, 2018. [doi:10.1214/18-AAP1384](https://doi.org/10.1214/18-AAP1384).
- **[LM21]** J. Li and M. Médard. *Boolean Functions: Noise Stability, Non-Interactive Correlation Distillation, and Mutual Information*. IEEE Transactions on Information Theory 67(2), 778--789, 2021. [doi:10.1109/TIT.2020.3041028](https://doi.org/10.1109/TIT.2020.3041028); [author version, arXiv:1801.04462v6](https://arxiv.org/abs/1801.04462v6).
- **[CWY26a]** J. Chen, S. Watanabe, and L. Yu. *On The Most Discriminative Boolean Functions for Correlated Sources*. [arXiv:2607.28162v1](https://arxiv.org/abs/2607.28162v1), 2026.
- **[CWY26b]** J. Chen, S. Watanabe, and L. Yu. *A Sharp Fisher-Information Inequality for Boolean Pairs: Proof of the Amari--Kobayashi Conjecture*. [arXiv:2610.39355v1](https://arxiv.org/abs/2610.39355v1), 2026.
- **[GCT26]** A. Girish, R. D. H. Cung, and E. Telatar. *On the Suboptimality of Linear Codes for Binary Distributed Hypothesis Testing*. [arXiv:2601.10526v2](https://arxiv.org/abs/2601.10526v2), 2026; the arXiv record reports presentation at ISIT 2026.
- **[WW26]** H. Wu and S. Watanabe. *Distributed Hypothesis Testing Against Dependence*. [arXiv:2608.24403v2](https://arxiv.org/abs/2608.24403v2), 2026.
- **[H66]** L. H. Harper. *Optimal Numberings and Isoperimetric Problems on Graphs*. Journal of Combinatorial Theory 1(3), 385--393, 1966. [doi:10.1016/S0021-9800(66)80059-5](https://doi.org/10.1016/S0021-9800(66)80059-5).
- **[R19]** E. Räty. *Uniqueness in Harper's Vertex-Isoperimetric Theorem*. [arXiv:1806.11061v2](https://arxiv.org/abs/1806.11061v2), 2019. Theorem 1 and the following paragraph give the exact neighborhood version used here.
- **[E45]** C.-G. Esseen. *Fourier Analysis of Distribution Functions. A Mathematical Study of the Laplace-Gaussian Law*. Acta Mathematica 77, 1--125, 1945. [doi:10.1007/BF02392223](https://doi.org/10.1007/BF02392223). Chapter III, Section 3, Theorem 1 and Remark 1, equation (15'), p. 43.
