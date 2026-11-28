# Coherence ordering in quantum repeater chains with stored endpoints

**Research manuscript, 28 November 2026.** Produced by a collaborative research system. This is a theoretical research draft; no external peer review or Lean verification is claimed.

## Abstract

Consider a homogeneous quantum repeater chain whose elementary links succeed independently in discrete rounds with probability $p$. Swapping is deterministic and instantaneous, and both end memories remain stored until completion. We prove that parallel generation with earliest adjacent swapping has at least as much average coherence as fully sequential link generation, for every chain length and every exponential memory-decay parameter. Writing $F_n$ for pair-storage time, $q=1-p$, and $g=pz/(1-qz)$, the comparison is $\mathbb E z^{F_n}\ge g^{n-1}$, with strict inequality for $n\ge2$ and $z<1$. A boundary-edge certificate also gives the finite-size lower bound $(q,p)B^{n-1}\mathbf1$, where $B=\left(\begin{smallmatrix}qg&pg\\qg&p\end{smallmatrix}\right)$. Its explicit positive eigenvector yields a lower bound on the coherence ratio that grows exponentially with chain length. The certificate extends to component-storage processes on finite connected graphs under precisely stated conditional joint-success lower bounds. The graph extension is mathematical; a physical graph protocol is not assumed. We retain endpoint noise throughout and distinguish this result from known pathwise swap optimality, exact generating-function methods, and arbitrary-policy optimization. An exact tail counterexample shows why the conclusion is a Laplace comparison rather than usual stochastic dominance.

## 1. Question, model, and contribution

### 1.1 The specified protocols

There are $n\ge1$ elementary links in a path, indexed by $V=\{1,\ldots,n\}$. A link attempt occupies one round. In the parallel protocol all unfinished elementary links are attempted every round. Their first successful rounds $T_i$ are independent with

$$
\Pr(T_i=k)=p q^{k-1},\qquad k=1,2,\ldots,\quad 0< p\le1,\quad q=1-p. \tag{1.1}
$$

The parallel protocol immediately swaps adjacent ready segments until each occupied component has become one pair. Swaps are ideal, instantaneous and deterministic, with their known Pauli outcomes corrected or tracked. Let $F_n$ be the accumulated pair-storage cost of this protocol, defined precisely in Section 2. There is no cutoff, discarding, purification, encoding, multiplexing, or additional communication delay. Both end memories of the final pair remain stored until the full chain is ready. We start each successfully prepared elementary link in an ideal Bell state and count waiting after successful preparation; noise inside the preparation round is excluded. Each ready component retains its two boundary qubits after internal qubits have been measured. Memory dephasing is homogeneous, independent between stored qubits, and independent of link-success histories. A surviving single-qubit coherence factor is multiplied by $\lambda\in[0,1]$ in each stored round. We use the **pair-storage parameter**

$$z=\lambda^2. \tag{1.2}$$

The fully sequential comparator generates link 1, then link 2, and so on, swapping the growing ready segment immediately after the next link succeeds. Its independent waiting times are $G_1,\ldots,G_n$ with law (1.1). No pair is stored during the first wait; one pair is stored during each subsequent wait. Its pair-storage cost is therefore

$$Y_n=\sum_{i=2}^nG_i,\qquad \mathbb E z^{Y_n}=g^{n-1},\quad g=\frac{pz}{1-qz}. \tag{1.3}$$

We adopt $0^0=1$ for probability generating functions at zero. Thus the single-link case has transform one, including at $z=0$.

### 1.2 What the comparison resolves

Kamin et al. [Q1] give (1.3) in Eqs. (25)–(26) and use the fully sequential values as an extrapolated dephasing-dependent bound beyond eight links in their Table IV discussion. Our principal result establishes that **specific all-length comparison** in the homogeneous no-cutoff geometric-arrival model with retained end memories. It does not settle their broader comparison against every partially sequential or adaptive generation strategy.

Two close precedents are essential. The public theorem project [Q3] already gives the all-length earliest-pair optimality result and the deterministic potential used below. We credit that result and supply a short self-contained derivation; it is not an originality claim of this manuscript. Goodenough et al. [Q4] already provide all-length generating-function machinery, explicit moments through 25 links, and exponentially tight approximations. Their main exact analysis removes end-memory noise. The present contribution is a uniform comparison and lower certificate for the retained-endpoint cost, rather than a first all-length analysis or an exact formula for its full transform.

Related work [Q2] optimizes raw waiting times through Markov decision methods, including probabilistic swapping. Our deterministic-swap model is narrower. Our result gives an analytic stored-coherence comparison for the two specified protocols; it does not replace that more general waiting-time optimization problem. The memory-corrected model of [Q5] introduces further physical mechanisms that are also outside the present theorem.

### 1.3 Main statements

For every $n\ge1$, $0< p\le1$, and $0\le z\le1$,

$$\Phi_n(p,z):=\mathbb E z^{F_n}\ \ge\ g^{n-1}. \tag{1.4}$$

For $n\ge2$ the inequality is strict whenever $z<1$. For $0< p,z<1$ we strengthen it to

$$
\Phi_n(p,z)\ge (q,p)B^{n-1}\mathbf1\ge C\rho^{n-1},
\qquad g<\rho<1,\quad 0< C<1, \tag{1.5}
$$

with explicit $B,\rho,C$ in Section 5. Consequently $\Phi_n/g^{n-1}\ge C(\rho/g)^{n-1}$. The constants in this statement are independent of $n$. The average coherence itself need not grow with $n$, and $\rho$ is a certified lower-bound base, not an identified exact asymptotic decay rate.

## 2. The deterministic storage cost

### 2.1 Component accounting

For a ready-time list $x=(x_1,\ldots,x_n)$ of positive integers, let $M=\max_i x_i$ and $S_t=\{i:x_i\le t\}$. Let $c(S)$ count the connected components of the induced path on $S$, including $c(\varnothing)=0$. Define the charged component count

$$d(S)=\begin{cases}c(S),&S\ne V,\\0,&S=V.\end{cases} \tag{2.1}$$

Completion incurs no subsequent storage. Instantaneous swaps leave one stored entangled pair per occupied component. Hence the pair-storage time is

$$F(x)=\sum_{t=0}^{M-1}c(S_t). \tag{2.2}$$

**Lemma 2.1 (known potential and endpoint identity).** For every nonempty list $x$,

$$
F(x)=M+\sum_{i=1}^{n-1}\max(x_i,x_{i+1})-\sum_{i=1}^nx_i,
\tag{2.3}
$$

and

$$
2F(x)=2M-x_1-x_n+\sum_{i=1}^{n-1}|x_i-x_{i+1}|. \tag{2.4}
$$

*Proof.* If $e(S)$ is the number of path edges internal to $S$, its induced graph is a forest, so $c(S)=|S|-e(S)$. Summing $\mathbf1_{x_i\le t}$ over $0\le t< M$ gives $M-x_i$; summing $\mathbf1_{\max(x_i,x_{i+1})\le t}$ gives $M-\max(x_i,x_{i+1})$. Subtraction proves (2.3). Applying $2\max(a,b)=a+b+|a-b|$ and collecting endpoint terms proves (2.4). The singleton case gives zero directly. $\square$

The actual sum of single-qubit storage times is $Q=2F$. Equation (2.4) includes the endpoint term $2M-x_1-x_n$. Removing that term changes the observable, which is why the endpoint convention cannot be silently exchanged with that of [Q4]. Under the stipulated pure-dephasing model the output coherence multiplier is $\lambda^Q=z^F$.

### 2.2 Relation to swap-order optimization

The adjacent-merge rule replaces $(a,b)$ by $m=\max(a,b)$ at cost $|a-b|$. A complete history reduces the list to one entry. An earliest-pair step chooses an adjacent pair with minimum adjacent maximum, allowing every tie choice.

**Lemma 2.2 (credited pathwise optimality [Q3]).** Every complete merge history costs at least (2.3), and every complete earliest-pair history attains it.

*Proof.* Let $l,r$ be the exterior neighbors of the selected pair when they exist. Cancellation in (2.3) gives

$$
|a-b|+F(\text{merged }x)-F(x)
=[\max(l,m)-\max(l,a)]+[\max(m,r)-\max(b,r)], \tag{2.5}
$$

omitting a bracket at an absent neighbor. Both are nonnegative. If $b>a$ and the pair is earliest, comparison with $(l,a)$ forces $l\ge b$ when $l$ exists; the other bracket is already zero. The case $a>b$ is symmetric, and $a=b$ is immediate. Thus earliest steps give equality. Telescoping to a singleton, for which $F=0$, proves both assertions. A finite nonempty set of adjacent pairs has a minimum at every nonterminal step, so a complete earliest history exists. $\square$

We write $F_n=F(T_1,\ldots,T_n)$. The next sections concern its random transform; they do not count Lemma 2.2 as new.

## 3. A boundary-edge certificate

### 3.1 Two elementary expectation inequalities

**Lemma 3.1 (one Bernoulli variable).** If $0\le p\le1$, $q=1-p$, and $r_1,\ldots,r_m\ge1$, then

$$q+p\prod_{j=1}^m r_j\ \ge\ \prod_{j=1}^m(q+pr_j). \tag{3.1}$$

The empty product is one. To prove the induction step, write $A,B\ge1$ and use

$$q+pAB-(q+pA)(q+pB)=pq(A-1)(B-1)\ge0. \tag{3.2}$$

In particular, $q+pr^m\ge(q+pr)^m$. A missing vertex incident to several selected boundary edges must be handled by (3.1); pretending those edge events are independent is incorrect.

**Lemma 3.2 (joint-success lower bounds).** Let $U$ be finite, $B_v\in\{0,1\}$, and $p_v\in[0,1]$. Suppose

$$\mathbb E\prod_{v\in A}B_v\ge\prod_{v\in A}p_v\quad\text{for every }A\subseteq U. \tag{3.3}$$

For any $a_v\ge0$,

$$\mathbb E\prod_{v\in U}(1+a_vB_v)\ge\prod_{v\in U}(1+a_vp_v). \tag{3.4}$$

*Proof.* Expand both products over subsets $A$. The coefficient $\prod_{v\in A}a_v$ is nonnegative, so (3.3) applies term by term. The same argument proves the inequality for any polynomial in the bits with nonnegative coefficients, after reducing $B_v^k=B_v$ for positive integers $k$. $\square$

### 3.2 Tree boundaries

Let $H=(V,E)$ be a finite connected simple graph with $n=|V|\ge1$, and fix a spanning tree $\mathcal T$. For $S\subseteq V$, write $e_{\mathcal T}(S)$ for the number of tree edges with both endpoints in $S$, $c_{\mathcal T}(S)$ for its occupied tree-component count, and $c_H(S)$ for the occupied component count in $H$. Set $d_H(V)=0$ and $d_H(S)=c_H(S)$ otherwise. Since adding graph edges only merges components,

$$c_H(S)\le c_{\mathcal T}(S),\qquad e_{\mathcal T}(V)=n-1. \tag{3.5}$$

**Lemma 3.3 (boundary allocation).** For nonempty proper $S$, one can choose a distinct tree edge leaving each occupied tree component. If $m_v$ is the number of chosen edges incident to the missing vertex $v\notin S$, then

$$\sum_{v\notin S}m_v=c_{\mathcal T}(S). \tag{3.6}$$

When the missing vertices with $B_v=1$ are added, the number $K$ of newly internal tree edges satisfies $K\ge\sum_v m_vB_v$.

*Proof.* Each proper occupied component has a leaving tree edge because the tree is connected. Its other endpoint cannot be in another occupied component: that tree edge would join them already. A chosen edge has a unique occupied endpoint component, so different components cannot choose the same edge. Each successful missing endpoint completes every selected edge assigned to it. These edges are distinct, and any additional newly internal edges only increase $K$. $\square$

### 3.3 The one-round inequality

For $0< p\le1$ and $0< z\le1$, define $g=pz/(1-qz)$. Its denominator is positive, $0< g\le1$, and

$$q+p/g=1/z. \tag{3.7}$$

The potential is

$$w_{\mathcal T}(S)=g^{n-1-e_{\mathcal T}(S)}. \tag{3.8}$$

It is positive, at most one, increasing in $S$, equals one at $V$, and equals $g^{n-1}$ at the empty state.

**Lemma 3.4 (local certificate).** Suppose that, conditional on the present history and occupied set $S$, the missing-vertex success indicators satisfy (3.3) with every $p_v=p$. For $S'=S\cup\{v:B_v=1\}$,

$$z^{d_H(S)}\mathbb E[w_{\mathcal T}(S')\mid\text{history}]\ge w_{\mathcal T}(S). \tag{3.9}$$

*Proof.* The full state is absorbing and gives equality. For the empty state the charge is zero and monotonicity of $w$ proves the assertion. Otherwise choose the boundaries of Lemma 3.3. With $c=c_{\mathcal T}(S)$,

$$
\begin{aligned}
\frac{\mathbb E[w(S')\mid\text{history}]}{w(S)}
&=\mathbb E[g^{-K}\mid\text{history}]\\
&\ge\mathbb E\prod_{v\notin S}g^{-m_vB_v}\\
&\ge\prod_{v\notin S}(q+pg^{-m_v})\\
&\ge(q+p/g)^{\sum_v m_v}=z^{-c}.
\end{aligned} \tag{3.10}
$$

The first inequality uses $g\le1$ and Lemma 3.3. The second is Lemma 3.2 with $a_v=g^{-m_v}-1\ge0$. The third is Lemma 3.1. Finally $d_H(S)\le c$ and $0< z\le1$, so $z^{d_H(S)-c}\ge1$. This proves (3.9). $\square$

## 4. Completion, dependence, and the all-length comparison

### 4.1 Precisely permitted stochastic dependence

Start at $S_0=\varnothing$ and only add vertices. At round $t+1$, let $B_{t+1,v}$ describe success at each still missing vertex. Let $\mathcal F_t$ be the natural filtration generated by $S_0,\ldots,S_t$. We require, almost surely, for every subset $A\subseteq V\setminus S_t$,

$$
\Pr(B_{t+1,v}=1\text{ for every }v\in A\mid\mathcal F_t)\ge p^{|A|}. \tag{H+}
$$

Because the state space is finite, this can equivalently be specified by a transition distribution for the additions at each finite history, requiring (H+) at histories of positive probability. Kernels may depend on the entire state history and on time. A joint-success lower bound conditional on a larger history filtration implies (H+) for this natural filtration by the tower property. Unconditional positive correlation alone does not satisfy the stated hypothesis.

Independent Bernoulli attempts with success probability $p$ satisfy (H+) with equality. Conditional independence with success probabilities at least $p$ also suffices. More generally, conditional association together with conditional marginal success probabilities at least $p$ suffices: by this we mean that the conditional covariance of any two coordinatewise increasing functions of the missing success bits is nonnegative. Apply this property successively to the increasing products $\prod_{v\in A}B_v$ and the next bit. Induction gives the product lower bound from the marginal bounds. This is the usual association concept [P1], used here conditionally, rather than a claim that all correlated processes are admissible.

Let

$$A_t=\sum_{u=0}^{t-1}d_H(S_u),\quad \tau=\inf\{t:S_t=V\},\quad F_H=A_\tau. \tag{4.1}$$

**Lemma 4.1 (absorption and truncation).** Under (H+),

$$\Pr(\tau>t)\le n q^t,\qquad t\ge0. \tag{4.2}$$

In particular $\tau<\infty$ almost surely. For $0< z\le1$,

$$0\le \mathbb E z^{A_t}-\mathbb E z^{F_H}\le n q^t. \tag{4.3}$$

*Proof.* For each fixed vertex the conditional probability of still failing the next round, if it is missing, is at most $q$, by the singleton instance of (H+). Inductively its probability of being missing at time $t$ is at most $q^t$. A union bound proves (4.2). The limit is zero; thus absorption is almost sure. On $\{\tau\le t\}$ the two costs in (4.3) coincide. Otherwise $A_t\le F_H$ and both powers lie in $[0,1]$, which bounds their difference by the indicator of noncompletion. $\square$

**Theorem 4.2 (connected-graph component-storage comparison).** Under (H+), for every finite nonempty connected simple graph $H$,

$$\mathbb E z^{F_H}\ge g^{n-1},\qquad 0< p\le1,\quad0< z\le1. \tag{4.4}$$

*Proof.* Fix a spanning tree and write $Z_t=z^{A_t}w_{\mathcal T}(S_t)$. Since $A_t$ is known at time $t$, Lemma 3.4 and conditional expectation give

$$\mathbb E Z_{t+1}\ge\mathbb E Z_t\ge\mathbb E Z_0=g^{n-1}. \tag{4.5}$$

Moreover $0\le Z_t\le1$ and

$$\big|\mathbb E Z_t-\mathbb E z^{F_H}\big|\le\Pr(\tau>t)\le n q^t, \tag{4.6}$$

because $Z_t=z^{F_H}$ after completion. Taking $t\to\infty$ in (4.5) proves the theorem. This uses an explicit finite-horizon error bound; no optional-stopping theorem is needed. The proof also gives $\mathbb E z^{F_H}\ge\mathbb E Z_s$ for every fixed round $s$. $\square$

This theorem is about the graph cost $F_H$ in (4.1). Outside a path, one stored physical Bell pair per occupied graph component is not established here. No routing, multipartite state, or general-network quantum implementation follows without that separate bridge.

### 4.2 Independent geometric links and a finite recursion

**Theorem 4.3 (parallel versus fully sequential).** In the model of Section 1, (1.4) holds for every $n\ge1$. For $n\ge2$ and $0\le z<1$ it is strict. Equality holds at $z=1$ and for $n=1$.

*Proof for $0< z\le1$.* Independent fresh Bernoulli attempts produce the independent geometric ready times (1.1). Lemma 2.1 identifies $F_H$ on the path with $F_n$. Apply Theorem 4.2. The geometric sum gives

$$\mathbb E z^{G_i}=\sum_{k\ge1}p q^{k-1}z^k=\frac{pz}{1-qz}, \tag{4.7}$$

and independence gives (1.3). To prove strictness, observe that the first round costs zero, $w(S_1)\ge g^{n-1}$ always, and $S_1=V$ has probability $p^n$. Hence

$$\Phi_n(p,z)\ge\mathbb Ew(S_1)\ge g^{n-1}+p^n(1-g^{n-1})>g^{n-1} \tag{4.8}$$

when $n\ge2$ and $z<1$. The identity $g<1$ follows from $pz<1-qz$, equivalent to $z<1$. This includes $p=1$. $\square$

For completeness, the homogeneous Markov case has a finite algebraic representation. Let $V_z(S)$ denote the transform of the future cost starting from $S$, and set $V_z(V)=1$. If $S$ is proper, $r=n-|S|$, first-step conditioning and independent attempts give

$$
V_z(S)=\frac{z^{d(S)}\displaystyle\sum_{\varnothing\ne U\subseteq V\setminus S}
p^{|U|}q^{r-|U|}V_z(S\cup U)}{1-z^{d(S)}q^r}. \tag{4.9}
$$

The denominator is at least $1-q^r>0$. Starting with $V$, induction on the number of missing vertices uniquely defines (4.9); it equals the actual transform by conditioning, since all larger states have already been identified. Separating the self-loop term in Lemma 3.4 proves $V_z(S)\ge w(S)$ by the same induction. Thus the baseline can also be proved by a finite recurrence without a stochastic convergence argument. We use (4.9) for exact rational cross-checks, not as a replacement for the uniform proof.

**Proposition 4.4 (boundary values).** For $n=1$, $F_1=Y_1=0$. For every $n$, $\Phi_n(p,1)=1$. At $p=1$, $F_n=0$ and $Y_n=n-1$. If $n\ge2$, then

$$\Phi_n(p,0)=\Pr(F_n=0)=\frac{p^n}{1-q^n}>0,\qquad\mathbb E0^{Y_n}=0. \tag{4.10}$$

*Proof.* The first three assertions follow directly from the definitions. For $n\ge2$, a nonempty proper occupied set has at least one component. Thus $F_n=0$ exactly when all ready times are equal. Sum the probabilities $p^n q^{n(k-1)}$ over their common value $k\ge1$. Since $q<1$ the series gives (4.10). $\square$

## 5. A two-state quantitative certificate

### 5.1 Retaining the entire first-round gain

**Theorem 5.1 (transfer-matrix lower bound).** On a path, under (H+) and for $0< p\le1$, $0< z\le1$,

$$
\mathbb E z^{F_H}\ge L_n(p,z):=(q,p)B^{n-1}\binom11,
\qquad B=\begin{pmatrix}qg&pg\\qg&p\end{pmatrix}. \tag{5.1}
$$

For independent geometric links this bounds $\Phi_n$. The fully sequential reference in the dependent extension remains the independent geometric comparator (1.3).

*Proof.* Equation (4.5) with $s=1$ gives $\mathbb E z^{F_H}\ge\mathbb E w(S_1)$, since $A_1=d(\varnothing)=0$. Write the first-round bits as $b_i$. For independent Bernoulli($p$) bits,

$$w(S_1)=\prod_{i=1}^{n-1}g^{1-b_i b_{i+1}}. \tag{5.2}$$

Sum successively over adjacent bits. The initial weight is $(q,p)$ and the weight from bit $a$ to bit $b$ is $\Pr(b)g^{1-ab}$, exactly the displayed entry of $B$. This proves the equality of the independent expectation and $L_n$.

For dependent bits satisfying (H+), write (5.2) as

$$g^{n-1}\prod_{i=1}^{n-1}\bigl[1+(g^{-1}-1)b_i b_{i+1}\bigr]. \tag{5.3}$$

It is a polynomial with nonnegative coefficients. Reduce repeated bits using $b_i^k=b_i$ and apply Lemma 3.2 termwise to bound its expectation below by that for independent Bernoulli($p$) bits. The rest of the proof is unchanged. $\square$

The matrix computes a lower certificate obtained from one round, **not** the exact transform of the entire growth process. In particular it should not be presented as a new exact PGF formula. Monotonicity of $w$ gives $L_n\ge g^{n-1}$, including all finite $n$.

### 5.2 An explicit exponential separation

**Theorem 5.2 (spectral lower certificate).** Assume $0< p<1$ and $0< z<1$. Define

$$
\rho=\frac{p+qg+\sqrt{(p-qg)^2+4pqg^2}}2,
\qquad a=\frac{pg}{\rho-qg},\qquad C=p+qa. \tag{5.4}
$$

Then $g<\rho<1$, $0< a<1$, and $0< C<1$. For every $n\ge1$,

$$\Phi_n(p,z)\ge L_n(p,z)\ge C\rho^{n-1},\qquad
\frac{\Phi_n(p,z)}{g^{n-1}}\ge C\left(\frac\rho g\right)^{n-1}. \tag{5.5}$$

The same lower bounds hold for the path process under (H+).

*Proof.* The characteristic polynomial of $B$ is

$$\chi(x)=x^2-(p+qg)x+pqg(1-g). \tag{5.6}$$

Its discriminant is $(p-qg)^2+4pqg^2>0$, and $\rho$ is its larger root. Substitution gives

$$\chi(g)=-p^2g(1-g)<0. \tag{5.7}$$

For a monic quadratic with two real roots, a negative value lies strictly between the roots; thus $\rho>g$. Consequently $\rho-qg>pg>0$ and $0< a<1$. The root equation yields

$$B\binom a1=\rho\binom a1. \tag{5.8}$$

The second component gives $\rho=p+qga< p+qg<1$. Also $C=p+qa$ lies strictly between zero and one. Since $B$ has nonnegative entries, coordinatewise order is preserved by every nonnegative integer power. Apply $B^{n-1}$ to $\binom11\ge\binom a1$ and premultiply by $(q,p)$. The result is $L_n\ge C\rho^{n-1}$. Division by $g^{n-1}>0$ proves the ratio bound. $\square$

For fixed $p,z\in(0,1)$, the certified relative factor tends to infinity with $n$. This does not assert a positive distance-independent absolute rate. Both protocols can have vanishing coherence, and changing $n$ at fixed total distance generally changes $p$, which is a different scaling question.

## 6. Operational meaning and an exact limitation

### 6.1 Pure-dephasing state and a scoped rate consequence

With ideal initial Bell states, ideal swaps up to tracked Pauli corrections, and only the stipulated pure dephasing, a fixed storage history with coherence $c$ produces

$$\rho(c)=\tfrac12\bigl(|00\rangle\langle00|+|11\rangle\langle11|
+c|00\rangle\langle11|+c|11\rangle\langle00|\bigr). \tag{6.1}$$

To see the multiplier, represent phase damping by independent Pauli $Z$ bits whose sign means are the single-qubit coherence factors. In a corrected Bell swap the two incoming phase bits combine by exclusive-or; their sign therefore multiplies. Iterating swaps and storage multiplies the factors over all stored qubit-rounds, giving $c=\lambda^{2F_n}=z^{F_n}$. Averaging histories replaces $c$ by $\Phi_n$, so its Bell fidelity is $(1+\Phi_n)/2$. This identifies precisely the average physical quantity compared by Theorem 4.3. It does not compare every conditioned output or every statistic of the state distribution.

**Corollary 6.1 (a monotone pooled-rate functional).** Let $f:[0,1]\to[0,\infty)$ be nondecreasing, and suppose a modeled yield is $f$ of the averaged coherence for both protocols. With rounds counted as in Section 1, define

$$R_{\rm par}=\frac{f(\Phi_n)}{\mathbb E\max_iT_i},\qquad
R_{\rm seq}=\frac{f(g^{n-1})}{n/p}. \tag{6.2}$$

Then $R_{\rm par}\ge R_{\rm seq}$.

*Proof.* Monotonicity of $f$ and Theorem 4.3 compare numerators. Pointwise $\max_iT_i\le\sum_iT_i$, so $0<\mathbb E\max_iT_i\le n/p$. The denominators and the nonnegative numerators give the result. $\square$

For example, the ideal asymptotic pooled BB84 fraction used in this pure-dephasing setting is $f(c)=1-h_2((1-c)/2)$, with $h_2(x)=-x\log_2x-(1-x)\log_2(1-x)$, continuously extended at 0 and 1 [Q1]. On $(0,1/2)$, $h_2'(x)=\log_2((1-x)/x)\ge0$; continuity handles the endpoints. Thus the displayed $f$ is nonnegative and nondecreasing on $[0,1]$. This illustration presupposes that asymptotic error model and pooled processing. The corollary is not a finite-key security proof, does not analyze optimized record binning, and does not establish arbitrary-policy optimality. The spectral ratio of coherences in (5.5) is not asserted as a general key-rate ratio.

### 6.2 Laplace order does not imply ordinary stochastic order

**Proposition 6.2 (tail crossing).** For $n=3$ and $p=1/2$,

$$\Pr(F_3>14)\ge\frac{16}{16384}>\frac{15}{16384}=\Pr(Y_3>14). \tag{6.3}$$

*Proof.* On the event $T_1=T_3=1$ and $T_2\ge9$, formula (2.3) gives $F_3=2(T_2-1)\ge16$. This event has probability $(1/2)^2(1/2)^8=1/1024=16/16384$. The sum of two independent positive Geom($1/2$) variables has mass $\Pr(Y_3=k)=(k-1)/2^k$ for $k\ge2$. Summing its tail beyond 14, or asking for at most one success in the first 14 Bernoulli trials, gives $(1+14)/2^{14}=15/16384$. $\square$

In particular, (1.4) cannot be replaced by $\Pr(F_n>x)\le\Pr(Y_n>x)$ for every threshold $x$. No universal cutoff improvement, variance bound, or comparison of every higher moment follows from our theorem.

## 7. Verification and scope of the evidence

The proof uses finite graph combinatorics, elementary Bernoulli inequalities, a uniform absorption bound, and a two-dimensional nonnegative matrix. Equation (4.9) permits exact rational calculations at rational $p,z$; independent occupancy enumeration can test the first-round matrix identity. Such checks support implementation and catch convention errors. They do not prove the infinite family of inequalities, whose proof is above.

### 7.1 Exact illustrative calculations

For $p=1/5$, $z=7/10$ (hence $g=7/22$), the exact subset recurrence gives the following rounded display values. Rational values and every state of the three shorter examples are included in the accompanying data.

| Links $n$ | Parallel $\Phi_n$ | Fully sequential $g^{n-1}$ | Coherence ratio |
|---:|---:|---:|---:|
| 3 | 0.1934959946 | 0.1012396694 | 1.911267 |
| 5 | 0.05491655978 | 0.01024947066 | 5.357990 |
| 8 | 0.009451247329 | 0.0003301623251 | 28.626062 |
| 10 | 0.00304020207 | 3.342552465e-05 | 90.954506 |

![Exact coherence comparison and two lower certificates at fixed $p,z$. The spectral curve uses a verified rational subeigenvector approximation. Both vertical axes are logarithmic.](figures/coherence_comparison.png){width=100%}

The plotted ratio grows while both absolute coherences decrease. The matrix certificate improves the sequential baseline at every length. The simpler spectral certificate can be below that baseline at small $n$; it is its uniform exponential relative growth that Theorem 5.2 certifies. Numerical tests are corroboration, not the all-length proof.

### 7.2 Literature and remaining scope

The contribution claimed after the bounded literature search is the combination of the original discrete retained-endpoint comparison, the finite-size quantitative certificate, and its conditional-success generalization. We found no prior proof of that exact combination in the sources actually examined. This is not a worldwide priority certificate. A recent source update read the different four-hop model in [Q6] at v2; only publisher or arXiv abstract screening was available for [Q7]–[Q9], so those full texts are not claimed to be excluded. The deterministic potential and earliest-pair result are explicitly credited to [Q3], while [Q4]'s all-length analytics are not reduced to their illustrative finite computation sizes.

The unresolved questions include partially sequential or adaptive launches, physical implementations of the abstract graph cost, failed swaps, cutoff optimization, spatially varying memory decay, and security analyses beyond the stated pooled asymptotic setting. Classical communication delays and endpoint measurement conventions must be rederived before applying these bounds to another protocol. Section 8 treats unequal success rates and gives two exact limits to possible generalizations.

## 8. Heterogeneous success and sharp limits of the assumptions

The same local certificate admits heterogeneous lower success probabilities. This is a guarantee, not a solution of heterogeneous protocol optimization. The dephasing multiplier $z$ remains common to every stored pair.

### 8.1 Weighted spanning-tree certificate

Assign $0< p_v\le1$ to each vertex of a finite connected graph. Replace (H+) by

$$\Pr(B_{t+1,v}=1\text{ for every }v\in A\mid\mathcal F_t)
\ge\prod_{v\in A}p_v\quad(A\subseteq V\setminus S_t). \tag{Hhet}
$$

For $0< z\le1$, put

$$q_v=1-p_v,\qquad g_v=\frac{p_vz}{1-q_vz},\qquad
\alpha_{\{u,v\}}=\min(g_u,g_v). \tag{8.1}$$

**Theorem 8.1 (weighted certificate).** For every spanning tree $\mathcal T$ of $H$,

$$\mathbb E z^{F_H}\ge\prod_{e\in\mathcal T}\alpha_e. \tag{8.2}$$

Consequently the maximum of this product over all spanning trees is also a valid bound. In a path, reusing $F_n$ for the same cost (2.2) with these heterogeneous ready times, it reduces to

$$\mathbb E z^{F_n}\ge\prod_{i=1}^{n-1}\min(g_i,g_{i+1}). \tag{8.3}$$

The empty product is one when $n=1$.

*Proof.* Define

$$w(S)=\prod_{\substack{e\in\mathcal T\\e\not\subseteq S}}\alpha_e. \tag{8.4}$$

Each weight lies in $(0,1]$. Thus $0< w(S)\le1$, $w(V)=1$, and $w$ increases with occupancy. Choose one boundary edge per occupied tree component as in Lemma 3.3. Let $E_v$ be the selected edges ending at missing vertex $v$. The ratio $w(S')/w(S)$ includes the inverse weights of all newly completed edges, so

$$\frac{w(S')}{w(S)}\ge\prod_{v\notin S}R_v^{B_v},\qquad
R_v=\prod_{e\in E_v}\alpha_e^{-1}\ge1. \tag{8.5}$$

Using (Hhet) and Lemma 3.2,

$$
\begin{aligned}
\frac{\mathbb E[w(S')\mid\mathcal F_t]}{w(S)}
&\ge\prod_{v\notin S}(q_v+p_vR_v)\\
&\ge\prod_{v\notin S}\prod_{e\in E_v}(q_v+p_v/\alpha_e)\\
&\ge z^{-c_{\mathcal T}(S)}.
\end{aligned} \tag{8.6}
$$

The second line applies Lemma 3.1 separately to the inverse edge weights incident to each missing vertex. The last line uses $\alpha_e\le g_v$ and $q_v+p_v/g_v=1/z$. Empty and full states work as before. Since $d_H(S)\le c_{\mathcal T}(S)$, (8.6) proves the same one-step inequality as (3.9).

The singleton parts of (Hhet) give

$$\Pr(\tau>t)\le\sum_{v\in V}q_v^t\longrightarrow0. \tag{8.7}$$

The proof of Theorem 4.2 now applies with (8.4), yielding (8.2). A finite connected graph has a nonempty finite set of spanning trees; the inequality holds for each, hence for a maximizing tree. $\square$

### 8.2 Heterogeneity prevents an unrestricted sequential comparison

**Proposition 8.2 (heterogeneous counterexample).** With two independent links, take $p_1=1/10$, $p_2=1$, and $z=1/2$. Parallel generation gives

$$\mathbb E z^{F_2}=\mathbb E z^{T_1-1}
=\frac{p_1}{1-(1-p_1)z}=\frac2{11}. \tag{8.8}$$

Sequential generation that starts the slow link first stores a pair only during the single round needed for the fast link; its transform is $z=1/2>2/11$. Thus Theorem 4.3 cannot be extended to arbitrary heterogeneous probabilities with an optimally ordered sequential comparator. The valid bound (8.3) in this example is $1/11$, consistent with (8.8).

### 8.3 Marginal success bounds do not preserve the matrix gain

**Proposition 8.3 (negative-dependence control).** There is a two-vertex process whose conditional success probability at every missing vertex is at least $p=1/2$, but whose coherence equals $g$ and is strictly below the independent first-round matrix certificate $L_2=g+p^2(1-g)$ whenever $0< z<1$.

*Proof.* At the first round, choose exactly one vertex to succeed, each with probability $1/2$. At all later rounds, try the single remaining missing vertex independently with probability $1/2$. Every relevant singleton success floor is satisfied. But the first-round probability that both vertices succeed is zero, contradicting (H+) for their pair. The cost is exactly the positive geometric wait $G$ of the remaining vertex, so its transform is $g$. Equation (5.2) for independent first-round bits gives $L_2=g+p^2(1-g)>g$. $\square$

This counterexample disproves a relaxation of Theorem 5.1 to mere marginal lower bounds. It does not disprove the weaker baseline inequality under such a relaxation; that broader question is not settled here. Temporal conditioning and the joint subset conditions are kept explicit throughout.


## References

- **[Q1]** L. Kamin, E. Shchukin, F. Schmidt, P. van Loock. *Exact rate analysis for quantum repeaters with imperfect memories and entanglement swapping as soon as possible*. Physical Review Research **5**, 023086 (2023). DOI: [10.1103/PhysRevResearch.5.023086](https://doi.org/10.1103/PhysRevResearch.5.023086). Primary manuscript actually inspected: [arXiv:2203.10318v1](https://arxiv.org/abs/2203.10318v1), Eqs. (25)–(26), the optimal-swap section, and the Table IV extrapolation. The corresponding published locator is p. 023086-28.
- **[Q2]** E. Shchukin, P. van Loock. *Optimal Entanglement Swapping in Quantum Repeaters*. Physical Review Letters **128**, 150502 (2022). DOI: [10.1103/PhysRevLett.128.150502](https://doi.org/10.1103/PhysRevLett.128.150502). Technical text inspected via [arXiv:2109.00793](https://arxiv.org/abs/2109.00793).
- **[Q3]** trureturing / The Omega Institute. *Swapping an earliest adjacent pair minimizes dephasing for every number of segments*. [Public theorem and proof description](https://www.trureturing.org/research/kamin-shchukin-schmidt-van-loock-2023-swap-earliest-dephasing/), accessed 28 November 2026. Repository theorem claim, not a journal article. Its Lean build was not independently reproduced here.
- **[Q4]** K. Goodenough, T. Coopmans, D. Towsley. *On noise in swap ASAP repeater chains: exact analytics, distributions and tight approximations*. Quantum **9**, 1744 (2025). DOI: [10.22331/q-2025-05-15-1744](https://doi.org/10.22331/q-2025-05-15-1744). Primary text: [arXiv:2404.07146v5](https://arxiv.org/html/2404.07146v5), especially Section 3.1 and Discussion.
- **[Q5]** A. Romanova, P. van Loock. *Memory-corrected quantum repeaters with adaptive syndrome identification*. Physical Review Research **7**, 013117 (2025). DOI: [10.1103/PhysRevResearch.7.013117](https://doi.org/10.1103/PhysRevResearch.7.013117). See Appendix A; its encoded-memory model is not covered by this manuscript.
- **[P1]** J. D. Esary, F. Proschan, D. W. Walkup. *Association of random variables, with applications*. Annals of Mathematical Statistics **38**, 1466–1474 (1967). DOI: [10.1214/aoms/1177698701](https://doi.org/10.1214/aoms/1177698701). Definition 1.1 and Theorem 4.1 supply classical background; the conditional finite-bit implication actually used is also proved in Section 4.1.


- **[Q6]** P. Srivastava et al. *Sequential vs. Synchronized Entanglement Swapping: QKD Secret-Key Rate under Optimized Link-Layer Control*. [arXiv:2605.04047v2](https://arxiv.org/abs/2605.04047v2), revised 13 October 2026. DOI: [10.1145/3839338.3857253](https://doi.org/10.1145/3839338.3857253).
- **[Q7]** L. Tavanti. *Analytical computation of entanglement distribution time in first-generation quantum repeater chains*. npj Quantum Information (2026). DOI: [10.1038/s41534-026-01299-8](https://doi.org/10.1038/s41534-026-01299-8). Publisher abstract screened; full text unavailable in this review.
- **[Q8]** S. Chander, X. Chen, A. Zang. *Entanglement Distillation and Swapping Scheduling in Quantum Repeaters with Noisy Memories*. [arXiv:2607.24557](https://arxiv.org/abs/2607.24557) (2026). Primary abstract screened; full text unavailable in this review.
- **[Q9]** J. Benito Díaz et al. *Entanglement Swapping Scheduling for Quantum Repeater Chains under Decoherence during Classical Communications*. [arXiv:2610.07991](https://arxiv.org/abs/2610.07991) (2026). Primary abstract screened; full text unavailable in this review.
