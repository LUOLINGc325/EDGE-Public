---
title: "Purification of Fixed-Marginal Quantum Tests"
subtitle: "Counterexamples and sharp resource laws"
date: "27 November 2026"
lang: en
---

# Abstract

We study the conditional hypothesis-testing entropy with the true marginal as reference and normalization by actual acceptance. Its proposed same-threshold purification rule fails even for three qubits and two gates. We determine the order of the replacement correction in two resource models. In the original model of arbitrary two-qubit gates, simple terminal projections and no auxiliary registers, the worst same-budget defect after discarding one qubit obeys $(r+\log_2(1/\eta))/13\le D_2(r,\eta)\le 2r+\log_2(1/\eta)$ for every integer $r\ge1$ and $0<\eta\le1$, and is zero for $r=0$. The upper bound holds for arbitrary mixed states; a one-gate construction makes the acceptance term necessary. With controlled coherent oracle access and initialized workspace, a universal state-independent conversion achieving dimension-independent normalized cost has optimal worst-case query order $\Theta(1+a\sqrt{(1-\delta)/\delta})$ for every discarded dimension $a\ge2$ and relative acceptance loss $0<\delta<1$. The lower bound covers arbitrary qualifying output effects and any finite cost factor independent of the retained dimension. We also give the sharp-order unrestricted two-threshold ratio $\Theta(a/\delta)$ for $a\ge2$ and $0<\delta<1$, exact-acceptance pure- and mixed-state dimension frontiers, and explicit failures of an unconditional numerical decoupling converse. All lower bounds specify their growing dimensions and all algorithmic statements distinguish coherent access from the original gate model.

# 1. Setting and scope

Let all Hilbert spaces be finite dimensional, and let $\rho_{XR}$ be a normalized density operator. For a measurement class $\mathcal M(XR)$ and $0 < \eta\leq1$, define

$$
Z^{\mathcal M}_\eta(X\mid R)_\rho
=\inf_{\substack{Q\in\mathcal M(XR)\\\operatorname{Tr}(Q\rho_{XR})\geq\eta}}
\frac{\operatorname{Tr}[Q(I_X\otimes\rho_R)]}
{\operatorname{Tr}(Q\rho_{XR})},
\qquad h^{\mathcal M}_\eta(X\mid R)_\rho=\log_2 Z^{\mathcal M}_\eta(X\mid R)_\rho.
\tag{1}
$$

The denominator in (1) is the actual acceptance probability. The conditioning operator is the actual marginal $\rho_R$, without optimization over another reference state. These two choices are essential.

We first distinguish three measurement classes; a fourth, coherent access model is specified separately in Section 9.

1. **Unrestricted effects**, denoted $\mathcal E$: all operators $0\leq Q\leq I$.
2. **Finite-circuit tests**, denoted $\mathcal M_r$: on a register of qubits, the effects $U^\dagger P U$, where $U$ is a circuit of at most $r$ arbitrary two-qubit $SU(4)$ gates and $P$ is a tensor product of $I_2$ and $|0\rangle\langle0|$. There are no free auxiliary registers. All gates act on the stated system, with arbitrary pairs permitted.
3. **Dyadic projections**, denoted $\mathcal D$: all orthogonal projections whose ranks are powers of two, on a register of qubits. We include the identity. For at least two qubits, this is the union of the finite-circuit test classes: exact finite synthesis with arbitrary two-qubit gates implements a unitary taking any such projection to a simple one [8]. A one-qubit system requires separate attention, since the specified gate set contains no gate acting on it alone.

Every $\mathcal M_r$ effect is a projection of dyadic rank. Allowing unlimited gate count does not produce all effects, or even projections of arbitrary rank. We abbreviate $h^{\mathcal M_r}_\eta$ by $h^{r,\eta}$ and use the same gate budget on $ABR$ and $BR$ whenever comparing them.

Munson et al. [1, Conjecture 1, Eq. (58); Appendix K, Conjecture 2, Eq. (K1)] proposed

$$
h^{r,\eta}(B\mid R)_\rho
\leq h^{r,\eta}(AB\mid R)_\rho+\log_2 d_A.
\tag{2}
$$

Equation (1), in bits, is the negative of their complexity-constrained divergence with the reference operator of their conditional definition [1, Eqs. (12), (51)]. Their unbarred notation uses natural logarithms; (2) is the corresponding base-two statement. The finite-circuit model above is their main-text unitary model [1, Eqs. (10), (11)].

Our finite-budget counterexamples and the resource law in Section 11 address exactly this gate model. The dimension frontiers in Sections 4 and 6 have different scopes: they concern unrestricted effects, or specified larger projection classes, rather than every smaller finite gate budget. A general effect, a fractional effect, and a projection can have different feasibility properties when $\eta < 1$.

The main conclusions are as follows.

- Define $D_2(r,\eta)$ as the supremum of $h^{r,\eta}(B\mid R)-h^{r,\eta}(AB\mid R)$ over finite qubit $B,R$ and arbitrary states with $d_A=2$. For every $r\ge1$, it has the uniform order $\Theta(r+\log_2(1/\eta))$. Both parameters are necessary even though only one qubit is discarded.
- For unrestricted effects and $0<\eta'<\eta\le1$, relative acceptance loss $\delta=1-\eta'/\eta$ restores a ratio bound $a/\delta$, with lower bound $a/(15\delta)$ for $a\ge2$.
- A universal coherent converter realizes an $O(a/\delta)$ ratio with $O(1+a\sqrt{(1-\delta)/\delta})$ oracle calls. Every state-independent oracle-only converter with any finite retained-dimension-independent cost factor has matching worst-case query order for $a\ge2$ and $0<\delta<1$. The lower bound is a task lower bound, with arbitrary output effects, rather than a requirement to realize a chosen spectral filter.
- Three qubits and two gates suffice to violate (2), including every $\eta\in(3/4,1]$ for one fixed state.
- For every fixed $\eta\in(0,1)$, one can keep $d_A=2$ and use $O(\log m)$ gates while the entropy difference grows at least as $\tfrac12\log_2m+o(1)$.
- For pure states at $\eta=1$, the sharp unrestricted raw ratio is $[a+1+(a-1)\sqrt d]/2$, where $a=d_A$, $d=d_R$, and $d_B\geq\max(a,d)$.
- For arbitrary states at $\eta=1$, $d_A=d_R=2$, and $d_B=b$, the sharp unrestricted raw ratio is $2$, $16/7$, $(10+8\sqrt2)/7$, or $b$, according as $b=1$, $b=2$, $b=3$, or $b\geq4$.

Here a raw ratio is $Z(B\mid R)/Z(AB\mid R)$, so its base-two logarithm is the entropy difference. Sharpness below means an exact supremum; attainment is addressed separately.


The resource classifications are worst-case statements. In $D_2$, the finite retained and reference registers may grow with the parameters. The query lower bound permits an instance dimension depending on the allowed cost factor and already uses exact joint acceptance with a trivial reference. It does not lower-bound a state-specific optimization supplied with a full classical description, nor the synthesis cost of a known classical circuit. The constants in the two resource classifications are not asserted optimal.

The argument uses familiar mathematical tools: support projections, positive block inequalities, two-reflection amplification and the quantum-query hybrid method. The conclusions to be established are their simultaneous implications for this fixed-reference testing task, with the precise resource classes and quantifiers above.

# 2. Exact acceptance and support projections

**Lemma 1 (support reduction).** Let $\omega$ be a density operator, $\Gamma\geq0$, and $P_\omega$ the orthogonal projection onto its support. If $0\leq Q\leq I$ and $\operatorname{Tr}(Q\omega)=1$, then $Q\geq P_\omega$. Consequently

$$
\inf_{\substack{0\leq Q\leq I\\\operatorname{Tr}(Q\omega)=1}}
\operatorname{Tr}(Q\Gamma)=\operatorname{Tr}(P_\omega\Gamma).
\tag{3}
$$

The same equality holds for a smaller measurement class if $P_\omega$ belongs to that class.

*Proof.* The positive operator $\omega^{1/2}(I-Q)\omega^{1/2}$ has trace zero, hence vanishes. Thus $(I-Q)^{1/2}\omega^{1/2}=0$, and $Q$ is the identity on the support of $\omega$. Self-adjointness makes the cross blocks with its orthogonal complement zero. Therefore $Q-P_\omega\geq0$, which proves the lower bound. The support projection itself attains it. $\square$

For a tripartite state, put

$$
\sigma=\rho_R,\quad P=P_{\rho_{ABR}},\quad T=P_{\rho_{BR}},\quad
D=\operatorname{Tr}[P(I_{AB}\otimes\sigma)],\quad
N=\operatorname{Tr}[T(I_B\otimes\sigma)].
\tag{4}
$$

For unrestricted effects at $\eta=1$, the raw ratio is exactly $N/D$. This also holds at a finite common budget whenever both support projections in (4) are available. If only the joint support test is available, its cost is an upper bound on $Z(AB\mid R)$; a separate lower bound on the marginal objective can still prove a violation.

# 3. A three-qubit, two-gate counterexample

**Theorem 2 (finite counterexample).** Let $A,B,R$ be qubits, $1/2 < p < 1$, and

$$
|\psi_p\rangle=\sqrt p\,|0\rangle_A|\Phi^+\rangle_{BR}
+\sqrt{1-p}\,|1\rangle_A|01\rangle_{BR},
\qquad |\Phi^+\rangle=\frac{|00\rangle+|11\rangle}{\sqrt2}.
\tag{5}
$$

At common budget $r=2$ and $\eta=1$,

$$
Z^{2,1}(AB\mid R)=1-p+\frac{p^2}{2},\qquad
Z^{2,1}(B\mid R)=\frac{3-p}{2}.
\tag{6}
$$

Thus (2) is false. For $p=3/4$, the excess over its proposed one-bit allowance is $\log_2(18/17)$.

*Proof.* Direct partial traces give

$$
\sigma=\operatorname{diag}(p/2,1-p/2),\qquad
\rho_{BR}=p|\Phi^+\rangle\langle\Phi^+|+(1-p)|01\rangle\langle01|.
\tag{7}
$$

We verify the circuit budget explicitly. In the basis $00,01,10,11$, let

$$
U_1=\begin{pmatrix}
\sqrt p&0&0&-\sqrt{1-p}\\
0&1&0&0\\0&0&1&0\\
\sqrt{1-p}&0&0&\sqrt p
\end{pmatrix},\qquad
U_2=\begin{pmatrix}
1/\sqrt2&1/\sqrt2&0&0\\
0&0&1&0\\
0&0&0&-1\\
1/\sqrt2&-1/\sqrt2&0&0
\end{pmatrix}.
\tag{8}
$$

Both matrices are unitary with determinant one. Applying $U_1$ on $AB$, then $U_2$ on $BR$, maps $|000\rangle$ to (5). Reversing these two gates and measuring the all-zero simple effect implements the joint support test. Moreover,

$$
U_2\operatorname{diag}(1,0,1,0)U_2^\dagger
=|\Phi^+\rangle\langle\Phi^+|+|01\rangle\langle01|=T.
\tag{9}
$$

The diagonal projection in (9) is $I_B\otimes|0\rangle\langle0|_R$, so the marginal support test costs one gate. Both tests are available at budget two. Lemma 1 makes them optimal even among all effects. Their costs are $D=\operatorname{Tr}\sigma^2$ and $N=\operatorname{Tr}[T(I_B\otimes\sigma)]$, giving (6). Finally,

$$
N-2D=(1-p)(p-1/2)>0.
\tag{10}
$$

At $p=3/4$, $D=17/32$, $N=9/8$, and $N/(2D)=18/17$. $\square$

**Theorem 3 (a threshold interval).** The state (5) with $p=3/4$ violates (2) at budget $r=2$ for every $\eta\in(3/4,1]$.

*Proof.* The largest eigenvalue of $\rho_{BR}$ is $3/4$. No rank-one projection accepts it with probability exceeding $3/4$. An admissible marginal test must therefore have rank two or four. Set $\Gamma=I_B\otimes\sigma$ and $c=17/16$. In the computational basis,

$$
\Gamma-c\rho_{BR}=\frac1{128}
\begin{pmatrix}
-3&0&0&-51\\0&46&0&0\\0&0&48&0\\-51&0&0&29
\end{pmatrix}.
\tag{11}
$$

Its eigenvalues in increasing order are

$$
\frac{13-\sqrt{2857}}{128},\quad\frac{46}{128},\quad
\frac{48}{128},\quad\frac{13+\sqrt{2857}}{128}.
$$

Their smallest pair sums to $(59-\sqrt{2857})/128>0$. The variational characterization of sums of eigenvalues implies $\operatorname{Tr}[Q(\Gamma-c\rho_{BR})]>0$ for every rank-two projection. For rank four the test is the identity and the trace is $15/16>0$. Hence every admissible marginal test has ratio strictly greater than $17/16$. The joint pure-state test still accepts with probability one and has ratio $17/32$. Therefore $Z^{2,\eta}(B\mid R)>2Z^{2,\eta}(AB\mid R)$. The positive spectral margin is uniform over all rank-two projections, so taking the infimum preserves strictness. $\square$

# 4. The sharp pure-state frontier

**Theorem 4 (pure states).** Let $a=d_A$, $d=d_R$, and $d_B\geq\max(a,d)$. Among pure states on $ABR$, with unrestricted effects and $\eta=1$,

$$
\sup\frac{Z^{\mathcal E}_1(B\mid R)}{Z^{\mathcal E}_1(AB\mid R)}
=C(a,d):=\frac{a+1+(a-1)\sqrt d}{2}.
\tag{12}
$$

The upper bound is valid for every $d_B$, and for every state at a finite common budget where both support tests are available. For $a,d>1$, the unrestricted supremum in (12) is not attained. For $a=1$ or $d=1$, it is attained under the displayed dimension assumption.

*Proof of the upper bound.* For a pure state, write $m=\operatorname{rank}\rho_{BR}\leq a$ and $\tau=\operatorname{Tr}_B T$. Then

$$
D=\operatorname{Tr}\sigma^2,\qquad N=\operatorname{Tr}(\tau\sigma).
$$

Since $T-\rho_{BR}\geq0$, the operator $\tau-\sigma$ is positive with trace $m-1$. Therefore

$$
\frac ND\leq1+(m-1)\frac{\lambda_{\max}(\sigma)}{\operatorname{Tr}\sigma^2}.
\tag{13}
$$

For $d>1$, put $\lambda=\lambda_{\max}(\sigma)$. Cauchy--Schwarz on the other eigenvalues gives

$$
\operatorname{Tr}\sigma^2\geq\lambda^2+\frac{(1-\lambda)^2}{d-1},\qquad
\frac{\lambda}{\operatorname{Tr}\sigma^2}\leq\frac{\sqrt d+1}{2}.
\tag{14}
$$

For completeness, set $s=\sqrt d$. Clearing the positive denominators in the second bound reduces it to the identity

$$
(s+1)\bigl[(d-1)\lambda^2+(1-\lambda)^2\bigr]-2(d-1)\lambda
=(s+1)(s\lambda-1)^2\geq0.
$$

Equality in both bounds occurs at the spectrum

$$
\lambda_0=1/\sqrt d,\qquad
\lambda_j=1/[\sqrt d(\sqrt d+1)]\quad(1\leq j < d).
\tag{15}
$$

Combining (13), (14), and $m\leq a$ proves (12) as an upper bound. For $d=1$, (13) directly gives $N/D=m\leq a=C(a,1)$.

*Sharpness.* Assume $a,d>1$. Let $\sigma_*$ have spectrum (15), and define orthonormal vectors

$$
|v_0\rangle=\sum_{j=0}^{d-1}\sqrt{\lambda_j}|j\rangle_B|j\rangle_R,
\qquad |v_i\rangle=|i\rangle_B|0\rangle_R\quad(1\leq i < a).
$$

For $0 < \epsilon < 1$, use

$$
|\Psi_\epsilon\rangle=\sqrt{1-\epsilon}|0\rangle_A|v_0\rangle
+\sqrt{\frac\epsilon{a-1}}\sum_{i=1}^{a-1}|i\rangle_A|v_i\rangle.
\tag{16}
$$

For every positive $\epsilon$, the marginal support is the span of all $v_i$, and

$$
\sigma_\epsilon=(1-\epsilon)\sigma_*+\epsilon|0\rangle\langle0|,
\qquad \tau=\sigma_*+(a-1)|0\rangle\langle0|.
$$

Consequently $N/D\to1+(a-1)\lambda_0/\operatorname{Tr}\sigma_*^2=C(a,d)$ as $\epsilon\downarrow0$.

*Nonattainment and boundary cases.* If equality holds with $a,d>1$, then $m=a$, $\sigma$ has spectrum (15), and $\tau-\sigma$ is supported on the one-dimensional largest-eigenvalue eigenspace of $\sigma$. In a Schmidt decomposition across $A:BR$, write $\rho_{BR}=\sum_{i=1}^a p_i|w_i\rangle\langle w_i|$ with every $0 < p_i < 1$, and put $\sigma_i=\operatorname{Tr}_B|w_i\rangle\langle w_i|$. Then $\tau-\sigma=\sum_i(1-p_i)\sigma_i$. Positivity forces every $\sigma_i$ into that same one-dimensional subspace. This makes $\sigma$ pure, contradicting (15). When $a=1$, the ratio is identically one. When $d=1$, a maximally entangled pure state on $A$ and an $a$-dimensional subspace of $B$ gives ratio $a$. $\square$

When the register dimensions are powers of two, the support ranks in (16) are one and $a$, both dyadic. Each individual member is therefore available at some finite common budget by exact synthesis [8]. No uniform small budget is claimed for this sharpness construction. In particular, holding $a=2$ fixed and allowing $d$ to grow already rules out every additive repair depending only on $d_A$, even in the support-accessible subclass.

There is a simple positive subcase: if a pure state's reference marginal is maximally mixed, then $N=m/d$, $D=1/d$, and $N/D=m\leq a$. The defect arises from the interaction of nonuniform reference weights with support projections.

# 5. Unbounded defects at each fixed nonzero threshold

**Theorem 5 (fixed-threshold circuit family).** Fix $0 < \eta < 1$. For every sufficiently large integer $n$, set $m=2^n$. There is a pure state with $d_A=2$, $d_B=d_R=2m$, and a common gate budget $r=2n+3$ such that

$$
\frac{Z^{r,\eta}(B\mid R)}{Z^{r,\eta}(AB\mid R)}
\geq(1+o(1))\sqrt m\qquad(m\to\infty).
\tag{17}
$$

In particular, no finite correction depending only on $d_A$ and $\eta$ can replace $\log_2d_A$ in (2) uniformly over these register sizes and budgets.

*Construction.* Regard $B$ and $R$ as a flag qubit and $n$ data qubits. Let

$$
|v_0\rangle=|0,0^n\rangle_B|0,0^n\rangle_R,
\qquad
|v_1\rangle=\frac1{\sqrt m}\sum_{j=0}^{m-1}|1,j\rangle_B|1,j\rangle_R.
$$

Set

$$
\Delta=\frac{2\eta}{\sqrt m},\qquad q=\eta-\Delta,\qquad
p=1-\eta+\Delta,
\qquad
|\psi\rangle=\sqrt p|0\rangle_A|v_0\rangle+\sqrt q|1\rangle_A|v_1\rangle.
\tag{18}
$$

For $m>4$, $p,q\in(0,1)$. The marginal $\sigma$ has eigenvalue $p$ on $|0,0^n\rangle_R$ and eigenvalue $q/m$ on the flag-one data space, and is zero on the remaining subspace.

*Marginal lower bound.* For any effect $0\leq Q\leq I$, put $a_0=\langle v_0|Q|v_0\rangle$ and $a_1=\langle v_1|Q|v_1\rangle$. If its acceptance is $z=pa_0+qa_1\geq\eta$, then

$$
\operatorname{Tr}[Q(I_B\otimes\sigma)]\geq pa_0+\frac qm a_1.
$$

Indeed $v_0$ and $v_1$ are orthogonal eigenvectors of $I_B\otimes\sigma$, with these eigenvalues, and the other diagonal contributions are nonnegative. Since $0\leq a_1\leq1$,

$$
\frac{\operatorname{Tr}[Q(I_B\otimes\sigma)]}{z}
\geq1-\frac{q(1-1/m)}z
\geq\frac{\Delta+q/m}{\eta}.
\tag{19}
$$

This is a lower bound for every effect and hence for every finite-circuit test. In the unrestricted class it is attained by $Q=(\Delta/p)|v_0\rangle\langle v_0|+|v_1\rangle\langle v_1|$. This fractional effect is not needed for the circuit-model result.

*Joint test.* Define positive amplitudes

$$
u=\sqrt{p\eta}-\sqrt{q(1-\eta)},\qquad
v=\sqrt{q\eta}+\sqrt{p(1-\eta)}.
$$

Then $u^2+v^2=1$ and $\sqrt p\,u+\sqrt q\,v=\sqrt\eta$. The normalized vector

$$
|\phi\rangle=u|0\rangle_A|v_0\rangle+v|1\rangle_A|v_1\rangle
\tag{20}
$$

defines a rank-one test with acceptance exactly $\eta$ and reference cost

$$
D_m=pu^2+\frac qm(1-u^2).
\tag{21}
$$

It follows that $Z^{r,\eta}(AB\mid R)\leq D_m/\eta$ if this test is implementable.

*Gate count.* The preparation of either (18) or (20) starts with one rotation of $A$, embedded as a two-qubit gate on $A$ and the flag of $B$. It then copies $A$ to both flags using two controlled-NOT gates. For each of the $n$ data pairs, apply controlled-Hadamard from $A$ to the $B$ data qubit, followed by controlled-NOT from that $B$ qubit to its partner in $R$. The total is $1+2+2n=2n+3$ gates. Multiplying any determinant-minus-one gate by a scalar phase puts it in $SU(4)$ without changing the prepared ray or projection. The flag registers belong to $B$ and $R$, so no external ancillary system is used. Reversing the preparation of (20), followed by the all-zero simple test, implements its projector with the same count.

*Asymptotics.* For fixed $\eta\in(0,1)$, Taylor expansion at $\Delta=0$ gives

$$
u=\frac{\Delta}{2\sqrt{\eta(1-\eta)}}+O(\Delta^2),\qquad
u^2=\frac{\Delta^2}{4\eta(1-\eta)}+O(\Delta^3),
$$

and hence $D_m=2\eta/m+O(m^{-3/2})$. Combining (19)--(21),

$$
\frac{Z^{r,\eta}(B\mid R)}{Z^{r,\eta}(AB\mid R)}
\geq\frac{\Delta+q/m}{D_m}=(1+o(1))\sqrt m.
\tag{22}
$$

The constants implicit in the expansion may depend on the fixed $\eta$; no uniform endpoint expansion is asserted. $\square$

# 6. The complete mixed-state frontier for two qubit registers

We next keep both the discarded register and the reference register fixed. This section concerns exact acceptance.

**Theorem 6 (mixed states, unrestricted effects).** If $d_A=d_R=2$ and $d_B=b$, then

$$
\sup_{\rho_{ABR}}\frac{Z^{\mathcal E}_1(B\mid R)}{Z^{\mathcal E}_1(AB\mid R)}
=F_b:=\begin{cases}
2,&b=1,\\
16/7,&b=2,\\
(10+8\sqrt2)/7,&b=3,\\
b,&b\geq4.
\end{cases}
\tag{23}
$$

The supremum is attained for $b=1$ and is not attained for any $b\geq2$.

*Upper bound.* Let $t=\operatorname{rank}\rho_{ABR}$ and let the eigenvalues of $\sigma$ be $x,1-x$, with $1/2\leq x\leq1$. Since $P-\rho_{ABR}\geq0$ has trace $t-1$,

$$
D\geq x^2+(1-x)^2+(t-1)(1-x).
\tag{24}
$$

Also $N\leq b$ and $\operatorname{rank}T\leq2t$: the support of the marginal is spanned by the two $A$-slices of each vector in a basis of the joint support.

If $t\geq3$, (24) equals

$$
1+(t-3)(1-x)+2(1-x)^2\geq1,
$$

so $N/D\leq b$. If $t=2$, put $f(x)=2x^2-3x+2$. The sum of the four largest eigenvalues of $I_B\otimes\sigma$, or the sum of all its eigenvalues when fewer than four exist, gives

$$
\frac ND\leq
\begin{cases}
2/f(x),&b=2,\\
(1+2x)/f(x),&b=3,\\
4x/f(x),&b\geq4.
\end{cases}
\tag{25}
$$

The first expression has maximum $16/7$ at $x=3/4$. The derivative numerator of the second is $-4x^2-4x+7$, so its maximum occurs at $x=\sqrt2-1/2$ and equals $(10+8\sqrt2)/7$. For the third, $f(x)-x=2(1-x)^2\geq0$, giving a bound of $4\leq b$.

For $t=1$, Theorem 4 bounds the ratio by $(3+\sqrt2)/2$, below all the asserted values for $b\geq2$. For $b=1$, $N=1$ and $D\geq\operatorname{Tr}\sigma^2\geq1/2$, giving the bound two directly. A maximally entangled pure state on $AR$ attains it.

*Sharpness for $b=2$.* In basis order $A,B,R$, let

$$
|\psi\rangle=\sqrt p|000\rangle+\sqrt{1-p}|101\rangle,\qquad
|\varphi_s\rangle=\sqrt{1-s}|011\rangle+\sqrt s|110\rangle,
$$

and $\rho=(1-\epsilon)|\psi\rangle\langle\psi|+\epsilon|\varphi_s\rangle\langle\varphi_s|$, where $0 < \epsilon,s,p < 1$. Its marginal support is all of $BR$. With $w=(1-\epsilon)p+\epsilon s$,

$$
N=2,\qquad D=(p+s)w+(2-p-s)(1-w).
\tag{26}
$$

Taking $p=3/4$ and $\epsilon,s\downarrow0$ gives $D\to7/8$, proving sharpness.

*Sharpness for $b=3$.* Give $B$ labels $0,1,2$, and set

$$
|\psi_\delta\rangle=\sqrt{1-\delta}|0\rangle_A
\bigl(\sqrt p|00\rangle_{BR}+\sqrt{1-p}|11\rangle_{BR}\bigr)
+\sqrt\delta|1,1,0\rangle,
$$

$$
|\varphi_s\rangle=\sqrt{1-s}|1,1,1\rangle+\sqrt s|0,2,0\rangle,
\qquad
\rho=(1-\epsilon)|\psi_\delta\rangle\langle\psi_\delta|
+\epsilon|\varphi_s\rangle\langle\varphi_s|.
\tag{27}
$$

All three small parameters lie in $(0,1)$. The two displayed vectors are orthonormal. The $A$-slices of $\varphi_s$ supply $|11\rangle_{BR}$ and $|20\rangle_{BR}$; those of $\psi_\delta$ then supply $|00\rangle_{BR}$ and $|10\rangle_{BR}$. Thus these four basis vectors span the marginal support exactly. Put $v_0=p+\delta(1-p)$ and $w=(1-\epsilon)v_0+\epsilon s$. Direct traces give

$$
N=1+2w,\qquad D=(v_0+s)w+(2-v_0-s)(1-w).
\tag{28}
$$

Let $\epsilon,\delta,s\downarrow0$ and $p=\sqrt2-1/2$. Equations (28) approach the second optimum in (25).

*Sharpness for every $b\geq4$.* With $B$ labels $0,\ldots,b-1$, define orthonormal vectors

$$
|\psi_0\rangle=|0,0,1\rangle,\qquad
|\psi_j\rangle=\sqrt{1-s}|0,j,0\rangle+\sqrt s|1,j,1\rangle
\quad(1\leq j < b),
$$

$$
\rho=(1-\epsilon)|\psi_0\rangle\langle\psi_0|
+\frac\epsilon{b-1}\sum_{j=1}^{b-1}|\psi_j\rangle\langle\psi_j|.
\tag{29}
$$

Put $w=\epsilon(1-s)$. The joint support has rank $b$, the marginal support has rank $2b-1$, and

$$
N=b-w,\qquad
D=(1-w)+(b-1)\bigl[(1-s)w+s(1-w)\bigr].
\tag{30}
$$

Letting $\epsilon,s\downarrow0$ gives $N/D\to b$.

*Nonattainment.* If $\sigma$ is mixed and $t\geq3$, the right side of (24) is strictly larger than one. If $\sigma$ is pure, the joint support lies in $AB\otimes\operatorname{supp}\sigma$, so $D=t$ and $N\leq2t$, giving ratio at most two. For $t=2$ and mixed $\sigma$ with $x>1/2$, equality in (24) would require $P-\rho$ to be supported entirely in the minimum-eigenvalue subspace of $I_{AB}\otimes\sigma$. Both nonzero eigenvalues of $\rho$ lie strictly between zero and one, so $P-\rho$ is positive definite on the joint support. That support would itself lie in the minimum-eigenvalue reference space, contradicting mixedness of $\sigma$. This excludes equality at the $b=2$ and $b=3$ optimizing values of $x$. At $x=1/2$, (25) is strictly below those optima. For $b=4$, the $t=2$ bound reaches four only at $x=1$, already excluded by the pure-reference argument; for $b>4$ it is too small. The pure-state bound excludes all remaining cases. $\square$

**Corollary 7 (dyadic projections and finite-budget obstructions).** If $b=2^n$, the supremum in (23) is unchanged when unrestricted effects are replaced by arbitrary dyadic-rank projections. The $b=1$ value also holds for the original gate model at every common budget of at least one. For $b\geq4$, the family (29) has finite common budgets at which the raw ratio approaches $b$; in particular, no correction depending only on $d_A,d_R$ is valid uniformly over mixed states and sufficient finite budgets.

*Proof.* For the dyadic class, choose a minimizing joint projection $P'$ and let $t'=\operatorname{rank}P'$ be a power of two. Such a minimizer exists because there are finitely many possible ranks and each corresponding feasible Grassmannian is compact. The argument for (24) applies with $P'$ and $t'$, since $P'\geq\rho$. If $t'\geq4$, it gives $D'\geq1$, while the marginal identity gives objective at most $b$. If $t'=2$, the actual joint support has dimension at most two, so the marginal support has dimension at most four. For $b\geq2$, it is contained in a rank-four projection, whose weighted trace is bounded by precisely the eigenvalue sums used in (25). For $t'=1$, the state is pure, its marginal support has rank one or two, and that support projection is dyadic. The pure-state bound applies. For $b=1$, the identity gives the marginal objective one and $D'\geq1/2$.

The sharp $b=2$ family has joint rank two and full marginal support, so its costs (26) are already dyadic. In (29), joint rank $b$ is dyadic, whereas marginal rank $2b-1$ exceeds the largest proper dyadic rank $b$. Thus the only feasible dyadic marginal projection is the identity: its cost is $b$, rather than $b-w$. The joint support cost is still $D$ in (30). Both required tests can be implemented at some finite common budget, and their ratio tends to $b$. For $b=1$, a Bell state on $AR$ is prepared with one $SU(4)$ gate; the marginal identity suffices. $\square$

The upper bound for $\mathcal D$ does not automatically hold at each smaller common budget. Reducing the measurement class changes both infima in a ratio; these changes need not cancel or preserve a bound.

# 7. Consequences for the conditional decoupling converse

The operational model of [1, Eqs. (55)--(59)] gives Alice a memory of $L$ qubits and allows her a circuit of complexity $r_0$, after which she discards $k$ qubits. The remaining memory is $B$. A referee with budget $r_1$ tries to accept the resulting state $\rho_{BR}$ with probability at least $\eta$, while accepting $\pi_B\otimes\rho_R$ with probability at most $\beta$, where $\pi_B=I_B/d_B$. Alice succeeds if no allowed test achieves both inequalities. As in [1], the referee may use a classical acceptance coin, replacing a projection $Q$ by $cQ$ for $0\leq c\leq1$. This does not change the normalized trace ratio, and all-effects lower bounds cover these tests as well. We use strict margins below, avoiding dependence on a boundary convention.

For $r_1\geq r_0$, and assuming the conjectured chain rule, [1, Theorem 4] derives the necessary bound

$$
k\geq\frac12\left[L-h^{r_1-r_0,\eta}(AB\mid R)_\rho+\log_2(\beta/\eta)\right].
\tag{31}
$$

The conditional implication proved there is not contradicted as a logical implication. We show that the numerical statement (31) is false when its chain-rule assumption is removed.

**Proposition 8 (strict finite protocol).** For (5) at $p=3/4$, let Alice apply the identity and discard $A$. Take $L=2$, $k=1$, $r_0=0$, $r_1=2$, $\eta=1$, and $\beta=35/64$. Alice succeeds, but the right side of (31) is strictly larger than one.

*Proof.* By Lemma 1 and (6), every effect accepting $\rho_{BR}$ with probability one accepts $\pi_B\otimes\sigma$ with probability at least $(9/8)/2=9/16>35/64$. Thus no referee test meets both conditions. The joint entropy exponential is $17/32$, so the right side of (31) is

$$
\frac12\left[2-\log_2(17/32)+\log_2(35/64)\right]
=1+\frac12\log_2(35/34)>1.
\tag{32}
$$

Alice nevertheless discarded exactly one qubit. $\square$

**Proposition 9 (unbounded protocol discrepancy).** For each fixed $\eta\in(0,1)$, the family in Theorem 5 gives successful one-qubit-discard protocols for which the right side of the unconditional version of (31) tends to infinity.

*Proof.* Use $L=n+2$, $k=1$, $r_0=0$, $r_1=2n+3$, and

$$
\beta=\frac{\Delta}{2d_B}=\frac{\Delta}{4m}.
\tag{33}
$$

For every effect with acceptance $z\geq\eta$, (19) implies the unnormalized reference cost is at least $\Delta+q/m$. Its type-II acceptance is therefore at least $(\Delta+q/m)/d_B>\beta$. This proves success even against all effects. More strongly, (19) gives the normalized type-II ratio at least $(\Delta+q/m)/(\eta d_B)>\beta/\eta$, so the divergence condition in [1, Eq. (K5)] is also satisfied. Meanwhile (21) gives $h^{r_1,\eta}(AB\mid R)\leq\log_2(D_m/\eta)$. Hence the right side of (31) is at least

$$
\frac12\log_2\frac{\Delta}{D_m}
=\frac14\log_2m+o(1).
\tag{34}
$$

For fixed $\eta>0$, this diverges while $k=1$. The threshold $\beta$ varies with $m$; the result is not a constant-$\beta$ claim. $\square$

# 8. A sharp-order unrestricted threshold tradeoff

In this section $Z_\eta$ means $Z_\eta^{\mathcal E}$, with the same true reference marginal as in (1).

**Theorem 10 (unrestricted two-threshold law).** Let $0<\eta'<\eta\le1$, and put $\delta=1-\eta'/\eta$. For every state,
$$
Z_{\eta'}(B\mid R)\ \le\ \frac{a}{\delta}\, Z_\eta(AB\mid R).
$$
For each $a\ge2$ and every pair of thresholds, the supremum of the ratio over states and finite dimensions of $B,R$ is at least $a/(15\delta)$. For $\delta\ge1/2$ it is at least $a$. For $a=1$ the supremum is one. Thus logarithmic correction in the relative acceptance loss and in $a$ is necessary up to an absolute additive constant.

## 8.1. Conversion of an arbitrary effect

Write $a=\dim A$ and $T=\operatorname{Tr}_A Q$ for a joint effect $Q$. For any vector $\sum_i|i\rangle v_i$, the squared norm of $\sum_iQ^{1/2}(|i\rangle v_i)$ is at most $a$ times the sum of the squares of the individual norms. As $Q_{ii}\le T$, this proves $Q\le aI_A\otimes T$. If $v\in\ker T$, every $|i\rangle v$ is in $\ker Q$, so inverses below may be restricted to $A\otimes\operatorname{supp}T$.

For any $\gamma>0$, $(I_A\otimes T)^{-1/2}Q(I_A\otimes T)^{-1/2}\le aI$, whence
$$
 Q^{1/2}\bigl(I+\gamma(I_A\otimes T)^{-1}\bigr)Q^{1/2}
 \le(1+a\gamma)I.
$$
The eigenvalue bound also holds when the two factors in the associated product are interchanged. Congruence by $\bigl(I+\gamma(I_A\otimes T)^{-1}\bigr)^{-1/2}$ gives
$$
 Q\ \le\ (1+a\gamma)(I_A\otimes P_\gamma),
 \qquad P_\gamma=T(T+\gamma I)^{-1}.
$$
Use zero on the kernel of $T$. This is a valid marginal effect. If the original acceptance is $p$, the new acceptance is at least $p/(1+a\gamma)$. Also $P_\gamma\le T/\gamma$, so the new reference cost is at most the old reference cost divided by $\gamma$. Thus the ratio of marginal to joint objectives is at most $(1+a\gamma)/\gamma$. Setting $\gamma=(\eta/\eta'-1)/a$ proves the upper bound, including rank-deficient tests and marginals.

## 8.2. Matching lower bound

First take $a=2$ and assume $0<\delta<1/2$. Let $B$ and $R$ each have an orthogonal flag-zero point and an $m$-dimensional flag-one subspace. Use orthonormal $BR$ vectors $v_0=|0,0\rangle$ and $v_1=m^{-1/2}\sum_{j=1}^m |j,j\rangle$. Put $q=\eta(1-2\delta)$ and $p=1-q$, and define
$$
 |\psi\rangle=\sqrt p\,|0\rangle_A|v_0\rangle+
                    \sqrt q\,|1\rangle_A|v_1\rangle .
$$
The reference has weight $p$ at flag zero and $q/m$ on each light label. For any marginal effect with actual acceptance $z=p\langle v_0|Q|v_0\rangle+q\langle v_1|Q|v_1\rangle\ge\eta'$, its reference objective is at least
$$
 1-\frac{q(1-1/m)}z\ \ge\ 1-\frac{q}{\eta'}\ =\frac{\eta\delta}{\eta'} .
$$
All omitted diagonal contributions are nonnegative.

For the joint test choose the rank-one projector on $u|0,v_0\rangle+v|1,v_1\rangle$, where
$$
u=\sqrt{p\eta}-\sqrt{q(1-\eta)},\qquad
v=\sqrt{q\eta}+\sqrt{p(1-\eta)} .
$$
The vector has norm one and its squared overlap with $\psi$ is $\eta$. The identity
$$
u=\frac{\eta-q}{\sqrt{p\eta}+\sqrt{q(1-\eta)}}
$$
gives $p u^2\le4\eta\delta^2$. Its reference cost is $p u^2+(q/m)v^2\le5\eta\delta^2$ for any $m\ge\delta^{-2}$. Consequently the joint objective is at most $5\delta^2$ and the raw ratio is at least $1/(5\delta)$. This proof covers $\eta=1$ as written.

For general $a\ge2$ tensor this state with a maximally entangled state between an additional part of $A$ and $R$ of dimension $r=\lfloor a/2\rfloor$, and embed the used $2r$ dimensions into $A$. On the marginal test, the common factor $I_{R_2}/r$ in signal and reference leaves the exact optimization unchanged, by applying its normalized partial trace to the effect. On the joint test, tensoring with the maximally entangled projector multiplies the reference cost by $1/r$ and keeps acceptance. Thus the ratio is at least $r/(5\delta)\ge a/(15\delta)$. For $\delta\ge1/2$ use a single maximally entangled $AR$ state of Schmidt rank $a$ with trivial $B$. The marginal signal and reference agree, and the joint projector has objective $1/a$. For $a=1$, the state and test spaces agree, and monotonicity in the acceptance threshold gives the bound one with equality for a signal identical to the normalized reference.

The lower-bound joint projector with $a=2$ and $m$ dyadic uses the same controlled flag and data preparation as the fixed-threshold family. The upper bound proved here is for all effects. The operation $T(T+\gamma I)^{-1}$ need not be a projector, and no synthesis or gate-budget bound follows for the original no-auxiliary circuit class.

## 8.3. Consequence for an unrestricted decoupling referee

**Corollary 11 (unrestricted two-threshold converse).** Suppose Alice may apply an arbitrary unitary on $AB$ and then discard $A$, with $a=2^k$ and $d_B=2^{L-k}$. Let the referee succeed in distinguishing the output whenever an effect has acceptance at least $\eta'$ and reference acceptance at most $\beta$ against $I_B/d_B\otimes\sigma$. If no referee effect meets the two constraints, rescaling each effect to acceptance $\eta'$ and compactness give
$$
 Z_{\eta'}(B\mid R)>\frac{\beta d_B}{\eta'} .
$$
The joint quantity is invariant under Alice's unitary. The theorem then implies the unconditional necessary condition
$$
 k>\tfrac12\bigl[L-h_\eta(AB\mid R)+\log_2(\beta\delta/\eta')\bigr].
$$
This concerns an unrestricted referee and two different acceptance thresholds. It does not replace the same-threshold conjecture for a prescribed small circuit budget.

# 9. Coherent conversion with initialized workspace

Let $\rho_{ABR}$ be any state, $\sigma=\rho_R$, and $a=\dim A$. For a joint effect $0\preceq Q\preceq I$ write
$$
 p_Q=\operatorname{tr}(Q\rho_{ABR}),\qquad
 q_Q=\operatorname{tr}[Q(I_{AB}\otimes\sigma)].
$$
Assume $p_Q>0$. A joint-test implementation consists of a unitary $U$ with workspace initialized in a known pure state and a known output projector for acceptance, whose compression back to the initial workspace equals $Q$. We allow controlled calls to $U,U^\dagger$, fresh ancillary registers, and projective readout. The marginal effect on $BR$ may use this implementation and a newly prepared $A$ but does not have access to the discarded subsystem of the input state.

**Theorem 12 (coherent upper bound).** Let $0<\delta<1$. There is an absolute constant $C=24$ and a marginal effect $P$ implemented with at most
$$
 2(k-1)\ \text{calls to } U,U^\dagger,\qquad
 k=\max\!\left\{2,\left\lceil \pi a\sqrt{(1-\delta)/\delta}\right\rceil\right\},
 \tag{C1}
$$
such that
$$
 \operatorname{tr}(P\rho_{BR})\ge(1-\delta)p_Q,\qquad
 \frac{\operatorname{tr}[P(I_B\otimes\sigma)]}
      {\operatorname{tr}(P\rho_{BR})}
 \le C\frac{a}{\delta}\,\frac{q_Q}{p_Q}.
 \tag{C2}
$$
The extra registers, beyond the joint-test workspace, are two registers of dimension $a$ and a control register of dimension $k$. Conditions (C1)–(C2) allow singular reference marginals and effects.

For the threshold problem where a joint effect must accept with probability at least $\eta$, applying (C2) with $\delta=1-\eta'/\eta$ yields a marginal effect with acceptance at least $\eta'$ and controls the ratio using its actual acceptance.

## 9.1. The spectral comparison required by discarding

Put $T=\operatorname{tr}_A Q$. The diagonal blocks of $Q$ are bounded by $T$. Cauchy–Schwarz applied to $Q^{1/2}\sum_{j=1}^a |j\rangle|v_j\rangle$ gives $Q\preceq a I_A\otimes T$. The support of $Q$ lies in $A\otimes\operatorname{supp}T$. On that space let $\widetilde T=I_A\otimes T$. The bounds $Q\preceq I$ and $Q\preceq a\widetilde T$ give
$$
 Q^{1/2}(I+\gamma\widetilde T^{-1})Q^{1/2}\preceq(1+a\gamma)I .
$$
The operator bound follows because $\widetilde T^{-1/2}Q\widetilde T^{-1/2}\preceq aI$ and $Q^{1/2}\widetilde T^{-1}Q^{1/2}$ has the same nonzero eigenvalues. Interchanging the factors in the displayed bound and applying congruence gives
$$
 Q\preceq(1+a\gamma)(I_A\otimes T(T+\gamma I)^{-1})
 \quad(\gamma>0).
 \tag{C3}
$$
Thus any marginal effect dominating the rational filter on the right after the scalar factor is removed has signal acceptance at least $p_Q/(1+a\gamma)$.

## 9.2. A filter from two reflections

Prepare $A$ maximally entangled with an ancillary register $A'$ and prepare the original test workspace. Denote the isometry putting these registers ahead of the $BR$ input by $V$. Let $\Pi_{\mathrm{in}}=VV^\dagger$ and $\Pi_{\mathrm{hit}}$ be the joint-test acceptance projector conjugated by $U$. Then
$$
 V^\dagger\Pi_{\mathrm{hit}}V=T/a=:M
$$
by the maximally mixed marginal of $A$. The reflection about $\Pi_{\mathrm{in}}$ uses known preparations, while the reflection $I-2\Pi_{\mathrm{hit}}$ uses one call to $U$ and one to $U^\dagger$. Set $\mathcal G=(2\Pi_{\mathrm{in}}-I)(I-2\Pi_{\mathrm{hit}})$.

For an eigenvector of $M$ with eigenvalue $x$, the two projectors act on a space of dimension at most two generated by its lifted vector and the lift's projection under $\Pi_{\mathrm{hit}}$. For $0 < x<1$, in the orthonormal basis consisting of the lift and its normalized orthogonal remainder, the matrix of $\mathcal G$ has diagonal $1-2x$ and off-diagonal entries of opposite sign with magnitude $2\sqrt{x(1-x)}$. Thus its eigenphases are $\pm\theta$ with $\theta=2\arcsin\sqrt x$. At $x=0$ or $1$ the lifted vector is an eigenvector with eigenphase zero or $\pi$. The two-dimensional spaces from different input eigenvectors are orthogonal, since the matrix entries of $V^\dagger\Pi_{\mathrm{hit}}V$ are diagonal in that basis.

Prepare the uniformly weighted control state on $\{0,\ldots,k-1\}$, apply $\mathcal G^j$ controlled by its index, and reject exactly when the control projects back onto that uniform state. This circuit uses $k-1$ controlled powers of degree one, by applying the $m$th copy conditioned on $j\ge m$. The rejection amplitude on the working registers is $k^{-1}\sum_{j=0}^{k-1}\mathcal G^j$. Its norm squared is the same on both eigenphases of an input plane. Thus the acceptance effect on the original $BR$ input is $p_k(M)$, where
$$
 F_k(x)=\left|\frac1k\sum_{j=0}^{k-1}e^{2ij\arcsin\sqrt x}\right|^2,\qquad
 p_k(x)=1-F_k(x).
 \tag{C4}
$$

For every $k\ge2$ and $x\in[0,1]$,
$$
 \frac{k^2x/\pi^2}{1+k^2x/\pi^2}\le p_k(x)
                  \le \frac{\pi^2 k^2}{12}x .
 \tag{C5}
$$
For the upper bound write $p_k=k^{-2}\sum_{j,\ell}(1-\cos((j-\ell)\theta))$ and use $1-\cos z\le z^2/2$, the average $(j-\ell)^2=(k^2-1)/6$, and $\theta\le\pi\sqrt x$. For $k^2x\le2$, note
$$
 (k-1)\arcsin\sqrt x\le
 \frac{(k-1)\sqrt2}{\sqrt{k^2-2}}\le\sqrt2<\pi/2.
$$
Thus all angle differences have magnitude below $\pi$, and $1-\cos z\ge2z^2/\pi^2$ there. Since $\theta\ge2\sqrt x$, this gives $p_k\ge k^2 x/\pi^2$ using $k\ge2$. For $k^2x\ge2$, the geometric sum gives $F_k(x)\le(k^2x)^{-1}\le(1+k^2x/\pi^2)^{-1}$. This proves (C5) including $x=0,1$.

## 9.3. Guarantee and query comparison

Taking $P=p_k(T/a)$ and $\gamma=a\pi^2/k^2$, (C5) gives
$$
 T(T+\gamma I)^{-1}\preceq P\preceq \frac{\pi^2k^2}{12a}\,T.
$$
By (C1), $a\gamma\le\delta/(1-\delta)$, which proves the acceptance requirement using (C3). The upper operator inequality bounds the marginal reference cost by $\pi^2 k^2 q_Q/(12a)$. The ratio in (C2) relative to the original is consequently at most
$$
 \frac{\pi^2}{12a}k^2(1+a\gamma)
 =\frac{\pi^2}{12}\left(\frac{k^2}{a}+a\pi^2\right)
 \le C\,a/\delta ,
$$
using $k\le2+\pi a\sqrt{(1-\delta)/\delta}$ and $a\ge1$. Explicitly, $k^2\le8+2\pi^2a^2(1-\delta)/\delta$, and the preceding expression is at most
$$
\left(\frac{2\pi^2}{3}+\frac{\pi^4}{6}\right)\frac a\delta<24\frac a\delta.
$$
This proves the theorem.

The amplification and two-reflection principles used above are standard [10,11,14,15]. The uniform-power filter is an explicit implementation whose two operator bounds control both the signal acceptance and the reference cost.

A pointwise black-box filtering task at transition parameter $\varepsilon\in(0,1/2]$ requires acceptance zero at $x=0$ and at least $1/2$ at $x=\varepsilon$. A single-qubit oracle rotating by $\arcsin\sqrt x$ provides a test of probability $x$. The norm difference between the two oracles, also for their inverses or controlled versions, is at most $C_0\sqrt\varepsilon$. A query-by-query hybrid bounds the final pure-state distance by $C_0m\sqrt\varepsilon$ for $m$ calls, including algorithms with classical randomness or intermediate measurements by dilation. The difference in output probabilities is at most twice this distance. Therefore $m=\Omega(\varepsilon^{-1/2})$. The construction (C4) attains this transition scale up to constants. This lower bound is for the stated pointwise spectral-filtering task.


The last argument concerns only a prescribed pointwise filtering behavior. The next section instead derives hardness from the joint-to-marginal task itself, allowing any qualifying output effect.

# 10. Optimal queries for universal joint-to-marginal conversion

The coherent conversion problem requires one marginal measurement, determined by the joint-test oracle, to satisfy its guarantees for every unknown joint state. This order of quantifiers permits a query lower bound for the conversion task itself. The argument below uses arbitrary quantum query strategies; it does not assume that the output effect is a spectral function of the partially traced joint effect.

## 10.1. Access model and the exact-acceptance subproblem

Let $A$ and $B$ be finite-dimensional registers, with $a=\dim A$. A joint-test implementation is supplied as a unitary oracle, with a known initialized test workspace and a known accepting outcome. A **universal coherent test transformer** implements a binary measurement on one input $B$ register. For a fixed oracle, this measurement has an effect $0\le P_Q\le I_B$, so its acceptance probability on an input state $\omega_B$ is $\operatorname{Tr}(P_Q\omega_B)$.

The transformer may use arbitrary initialized workspace, arbitrary oracle-independent operations, classical randomization, intermediate measurements, and direct, inverse, controlled, or controlled-inverse oracle calls. The circuit may depend on $a$, the accuracy parameters, and all register dimensions. It receives neither the discarded original $A$ register nor a description or additional copies of the unknown joint input state. Registers of the same dimension as $A$ may be initialized and used as query workspace. No oracle-dependent classical advice or source-code description is supplied. Every oracle call, including preprocessing calls, is counted.

The query budget is the worst-case number of calls needed to implement this measurement, over its inputs and measurement branches. In particular, the output is one physical effect on the entire input space. A bound on expected stopping time only on promised inputs is a different resource convention and is not used here.

For a general reference register $R$, write

$$
p_Q=\operatorname{Tr}(Q\rho_{ABR}),\qquad
q_Q=\operatorname{Tr}\!\left[Q(I_{AB}\otimes\rho_R)\right].
$$

The universal conversion guarantee studied here has the form

$$
\operatorname{Tr}(P_Q\rho_{BR})\ge (1-\delta)p_Q,\qquad
\frac{\operatorname{Tr}[P_Q(I_B\otimes\rho_R)]}
     {\operatorname{Tr}(P_Q\rho_{BR})}
\le L(a,\delta)\frac{q_Q}{p_Q}.
$$

For the lower bound, it suffices to take $R$ one-dimensional, restrict $Q$ to projectors, and require the guarantee only at $p_Q=1$.

**Definition (Exact-acceptance conversion promise).** Fix $a\ge2$, $0<\delta<1$, and $0 < L=L(a,\delta)<\infty$. A transformer satisfies the exact-acceptance conversion promise if, for every finite-dimensional $B$, every joint projector $Q$, and every density operator $\rho_{AB}$ satisfying $\operatorname{Tr}(Q\rho_{AB})=1$, its effect satisfies

$$
\operatorname{Tr}(P_Q\rho_B)\ge1-\delta,\qquad
\frac{\operatorname{Tr}P_Q}{\operatorname{Tr}(P_Q\rho_B)}
\le L\,\operatorname{Tr}Q.
$$

The constant $L$ is independent of $\dim B$. For each fixed oracle the same effect $P_Q$ must satisfy these inequalities for all the promised joint states. The denominator is positive because $1-\delta>0$.

**Theorem 13 (Universal coherent-query lower bound).** Let $a\ge2$ and $0<\delta<1$. Any universal coherent test transformer satisfying the exact-acceptance conversion promise with a finite dimension-independent factor $L(a,\delta)$ has a finite-dimensional instance on which its worst-case query count $m$ satisfies

$$
m\ge
\max\left\{1,\frac{a}{32}\sqrt{\frac{1-\delta}{\delta}}\right\}
\ge
\frac1{64}\left(1+a\sqrt{\frac{1-\delta}{\delta}}\right).
$$

More explicitly, one may take $B=C\otimes F$, with

$$
\dim C=a,\qquad
\dim F=N+1,\qquad
N=\max\left\{1,\left\lceil\frac{4L(a,\delta)a}{1-\delta}\right\rceil\right\}.
$$

All the hard joint effects are rank-$a^2$ projectors and have canonical test oracles using a single test-output qubit. The lower bound permits arbitrary finite $L(a,\delta)$; its witnessing dimension depends on this factor.

The theorem is proved below. The two parameter regimes use the same oracle construction. When the allowed acceptance loss is small, the conversion guarantee forces a constant output gap for nearby oracles. When the required marginal acceptance is small, a square-root bound on accepting amplitudes retains the dependence on $1-\delta$.

## 10.2. Acceptance on two vectors

**Lemma 14 (Two-vector acceptance).** Let $|0\rangle$ and $|y\rangle$ be orthogonal unit vectors. For $0<\varepsilon\le1$, define

$$
|\phi_y\rangle
=\sqrt{1-\varepsilon}\,|0\rangle+\sqrt{\varepsilon}\,|y\rangle.
$$

If an effect $0\le p\le I$ satisfies

$$
\langle0|p|0\rangle\ge1-\delta,\qquad
\langle\phi_y|p|\phi_y\rangle\ge1-\delta,
$$

then

$$
\langle y|p|y\rangle
\ge
1-\frac{(1+\sqrt{1-\varepsilon})^2\delta}{\varepsilon}
\ge 1-\frac{4\delta}{\varepsilon}.
$$

**Proof.** Put $D=I-p\ge0$. The hypotheses imply

$$
\|D^{1/2}|0\rangle\|\le\sqrt{\delta},\qquad
\|D^{1/2}|\phi_y\rangle\|\le\sqrt{\delta}.
$$

Since
$\sqrt{\varepsilon}|y\rangle
=|\phi_y\rangle-\sqrt{1-\varepsilon}|0\rangle$,
the triangle inequality gives

$$
\sqrt{\varepsilon}\,\|D^{1/2}|y\rangle\|
\le
(1+\sqrt{1-\varepsilon})\sqrt{\delta}.
$$

Squaring and using $\langle y|p|y\rangle=1-\langle y|D|y\rangle$ proves the result. Neither commutativity nor any assumption on the rank of $p$ is needed. $\square$

For later use, set

$$
\alpha(\delta,\varepsilon)
=\max\left\{0,\,
1-\frac{(1+\sqrt{1-\varepsilon})^2\delta}{\varepsilon}\right\}.
$$

If $0<\delta\le1/4$ and
$\varepsilon=\min\{16\delta,1\}$, the lemma gives
$\langle y|p|y\rangle\ge3/4$. Indeed, for
$\delta\le1/16$ the weaker displayed estimate suffices, while for
$\delta\ge1/16$ one has $|\phi_y\rangle=|y\rangle$ and the second hypothesis gives $\langle y|p|y\rangle\ge1-\delta\ge3/4$.

## 10.3. Bell-sector instances and a common marginal probe

Let $C$ have dimension $a$, let $F$ have basis
$\{|0\rangle,\ldots,|N\rangle\}$, and set $B=C\otimes F$.
Choose a complete orthogonal family of rank-one maximally entangled projectors $\{\Phi_i\}_{i=1}^{a^2}$ on $A\otimes C$. Thus

$$
\Phi_i\Phi_j=0\quad(i\ne j),\qquad
\sum_{i=1}^{a^2}\Phi_i=I_{AC},\qquad
\operatorname{Tr}_A\Phi_i=\frac{I_C}{a}.
$$

For example, with $\omega=e^{2\pi i/a}$, the vectors

$$
|\beta_{r,s}\rangle
=\frac1{\sqrt a}\sum_{x=0}^{a-1}
\omega^{rx}|x\rangle_A|x+s\bmod a\rangle_C,
\qquad 0\le r,s < a,
$$

give such a family.

Consider the baseline projector

$$
Q_0=I_{AC}\otimes|0\rangle\langle0|_F.
$$

Its trace is $a^2$. Let $P_0$ be the effect implemented by the transformer with the baseline oracle and define
$p_0=a^{-1}\operatorname{Tr}_C P_0$.
Since $0\le P_0\le I_{CF}$, one has $0\le p_0\le I_F$.
Apply the reference-cost part of the promise to any joint density operator supported on $AC\otimes|0\rangle$. Its joint acceptance is one, and therefore

$$
\operatorname{Tr}P_0
\le
La^2\operatorname{Tr}(P_0\rho_B)
\le La^2.
$$

It follows that

$$
\sum_{y=1}^{N}\langle y|p_0|y\rangle
\le\operatorname{Tr}p_0
=\frac1a\operatorname{Tr}P_0
\le La.
$$

Hence there is a label $y\in\{1,\ldots,N\}$ such that

$$
\langle y|p_0|y\rangle\le\frac{La}{N}.
$$

The label is selected after the baseline algorithm is fixed. It is the same label for every adversarial oracle below, and $Q_0$ is independent of this selection.

Fix this $y$ and an arbitrary $0<\varepsilon\le1$. For each $i$, define

$$
Q_i=
(I_{AC}-\Phi_i)\otimes|0\rangle\langle0|
+\Phi_i\otimes|\phi_y\rangle\langle\phi_y|.
$$

The two terms act on orthogonal Bell sectors, so $Q_i$ is a projector of rank $a^2$. Write
$P_i$ for the transformer's effect and
$p_i=a^{-1}\operatorname{Tr}_C P_i$.
Two valid joint states are fully accepted by $Q_i$:

$$
\rho^{(i)}_{AB}=\Phi_i\otimes|\phi_y\rangle\langle\phi_y|,
\qquad
\rho^{(j,0)}_{AB}=\Phi_j\otimes|0\rangle\langle0|,
\quad j\ne i.
$$

An index $j\ne i$ exists because $a\ge2$. Their $B$ marginals are, respectively,

$$
\frac{I_C}{a}\otimes|\phi_y\rangle\langle\phi_y|,
\qquad
\frac{I_C}{a}\otimes|0\rangle\langle0|.
$$

The same effect $P_i$ must satisfy the acceptance guarantee for both joint states. Consequently,

$$
\langle\phi_y|p_i|\phi_y\rangle\ge1-\delta,\qquad
\langle0|p_i|0\rangle\ge1-\delta.
$$

The two-vector lemma yields

$$
\langle y|p_i|y\rangle\ge\alpha(\delta,\varepsilon)
\quad\text{for every }i.
$$

These inequalities constrain arbitrary output effects $P_i$. The partial trace defining $p_i$ only expresses their acceptance on maximally mixed inputs of $C$; it imposes no symmetry, commutativity, or spectral-filter form on the implemented measurement.

Now run each oracle-dependent measurement on the **same** probe state

$$
\tau_y=\frac{I_C}{a}\otimes|y\rangle\langle y|.
$$

Writing its acceptance probability as $r_i$, we have

$$
r_0\le\frac{La}{N},\qquad
r_i\ge\alpha(\delta,\varepsilon)\quad(1\le i\le a^2).
$$

The probe itself need not be the marginal of a promised joint state. Every implemented effect has a well-defined acceptance probability on it, and the lower bound on this probability was forced by two legitimate promised states. In the oracle comparison the input $\tau_y$ is independent of the hidden Bell index.

One also has

$$
\operatorname{Tr}_A Q_i
=I_C\otimes\left[
\left(a-\frac1a\right)|0\rangle\langle0|
+\frac1a|\phi_y\rangle\langle\phi_y|
\right],
$$

which is independent of $i$. Thus the argument does not obtain its Bell-index dependence by changing the partially traced target operator.

## 10.4. Canonical oracles and the hybrid estimate

Use a single test-output qubit $T$, with Pauli operator $X_T$.
For any projector $Q$, choose the canonical oracle

$$
U_Q=(I-Q)\otimes I_T+Q\otimes X_T.
$$

It is a Hermitian unitary. Initializing $T$ in $|0\rangle$ and accepting on $|1\rangle$ implements the effect $Q$ exactly. These oracles are therefore valid instances of coherent joint-test access. Write $U_i=U_{Q_i}$ and $U_0=U_{Q_0}$.

Let

$$
K_y=|\phi_y\rangle\langle\phi_y|-|0\rangle\langle0|,
\qquad
\Pi_y=|0\rangle\langle0|+|y\rangle\langle y|.
$$

On the span of $|0\rangle,|y\rangle$,

$$
K_y=
\begin{pmatrix}
-\varepsilon & \sqrt{\varepsilon(1-\varepsilon)}\\
\sqrt{\varepsilon(1-\varepsilon)}&\varepsilon
\end{pmatrix},
\qquad
K_y^2=\varepsilon\Pi_y.
$$

Since $U_i-U_0=\Phi_i\otimes K_y\otimes(X_T-I_T)$, orthogonality and completeness of the Bell projectors give the exact identity

$$
\sum_{i=1}^{a^2}(U_i-U_0)^\dagger(U_i-U_0)
=
\varepsilon I_{AC}\otimes\Pi_y\otimes(X_T-I_T)^2
\preceq4\varepsilon I.
$$

This estimate holds with arbitrary additional workspace. A controlled call inserts the same control projector into every summand. Moreover,
$U_i^\dagger=U_i$, so inverse and controlled-inverse calls satisfy precisely the same bound. Oracle-independent routing or embedding of the query registers conjugates the inequality by a common isometry or unitary and preserves it.

**Lemma 15 (Bell-sector hybrid estimate).** Consider any algorithm making at most $m$ coherent queries of the permitted types, with the same input state for all the canonical oracles above. It has purifications of its final states, denoted by $|\Psi_i\rangle$, for which

$$
\frac1{a^2}\sum_{i=1}^{a^2}
\|\Psi_i-\Psi_0\|
\le\frac{2m\sqrt{\varepsilon}}{a}.
$$

For any final accepting effect $0\le E\le I$, the corresponding probabilities satisfy

$$
\frac1{a^2}\sum_{i=1}^{a^2}|r_i-r_0|
\le\frac{4m\sqrt{\varepsilon}}{a}.
$$

**Proof.** Purify the common input and dilate randomization, measurements, and all oracle-independent channels. Any reference introduced solely to purify the input is inert; it is not an additional register accessible to the algorithm. A bounded adaptive strategy can be padded to $m$ query positions using control registers. Conditional choices of query registers are implemented by oracle-independent routing, and choices between forward and inverse queries coincide on the present Hermitian family.

Let $|\xi_t^0\rangle$ be the complete baseline state immediately before query $t$, and let $O_i^{(t)}$ denote the query at that position. Telescoping the two products of query and free unitaries, with an $i$-oracle suffix and a baseline prefix in each summand, yields

$$
\|\Psi_i-\Psi_0\|
\le
\sum_{t=1}^{m}
\|(O_i^{(t)}-O_0^{(t)})\xi_t^0\|.
$$

The suffix is unitary, so it disappears from the norm. The baseline state $\xi_t^0$ is the same for every $i$, which is essential when summing over Bell labels. Cauchy--Schwarz and the squared-difference estimate imply

$$
\begin{aligned}
\frac1{a^2}\sum_i\|\Psi_i-\Psi_0\|
&\le
\sum_{t=1}^{m}
\sqrt{\frac1{a^2}\sum_i
\|(O_i^{(t)}-O_0^{(t)})\xi_t^0\|^2}\\
&\le
\sum_{t=1}^{m}\frac{2\sqrt{\varepsilon}}a
=\frac{2m\sqrt{\varepsilon}}a.
\end{aligned}
$$

Finally, for unit vectors $u,v$ and an effect $E$,

$$
|\langle u|E|u\rangle-\langle v|E|v\rangle|
\le2\|u-v\|.
$$

Applying this to the final states proves the probability estimate. $\square$

This is the standard telescoping and query-magnitude method of quantum oracle lower bounds [13]. Here its application is determined by the Bell-sector squared-difference identity and by the output separation forced by the conversion promise.

## 10.5. Proof of the full-parameter lower bound

**Proof of the theorem.** Put $c=1-\delta$ and choose $N$ as in the theorem. Then $La/N\le c/4\le1/4$.

First suppose $0<\delta\le1/4$. Set
$\varepsilon=\min\{16\delta,1\}$.
The two-vector lemma and the Bell-sector construction force

$$
r_i\ge\frac34,\qquad r_0\le\frac14,
$$

so every probability gap is at least $1/2$. The hybrid estimate gives

$$
\frac12\le\frac{4m\sqrt{\varepsilon}}a,
\qquad
m\ge\frac{a}{8\sqrt{\varepsilon}}.
$$

If $\delta\le1/16$, this is $m\ge a/(32\sqrt{\delta})$.
If $1/16\le\delta\le1/4$, it gives
$m\ge a/8\ge a/(32\sqrt{\delta})$.
In either case,

$$
m\ge\frac{a}{32}\sqrt{\frac{c}{\delta}}.
$$

Now suppose $1/4<\delta<1$. Set $\varepsilon=1$, so that
$|\phi_y\rangle=|y\rangle$. The fully accepted joint state
$\Phi_i\otimes|y\rangle\langle y|$ forces $r_i\ge c$, whereas
$r_0\le c/4$. Instead of the linear probability estimate, use the reverse triangle inequality for accepting amplitudes:

$$
\sqrt{r_i}-\sqrt{r_0}
=
\|E^{1/2}\Psi_i\|-\|E^{1/2}\Psi_0\|
\le
\|\Psi_i-\Psi_0\|.
$$

The left side is at least $\sqrt c/2$. Averaging over $i$ and applying the hybrid estimate with $\varepsilon=1$ yields

$$
\frac{\sqrt c}{2}\le\frac{2m}{a},
\qquad
m\ge\frac{a\sqrt c}{4}
\ge\frac a8\sqrt{\frac c\delta}.
$$

The last inequality follows from $\delta>1/4$, and is stronger than the asserted $a/32$ bound. In both regimes the lower bound is strictly positive; an integer worst-case query budget therefore satisfies $m\ge1$. With $x=a\sqrt{c/\delta}$,
$\max\{1,x/32\}\ge(1+x)/64$, completing the proof. $\square$

## 10.6. Finite-dimensional query--reference-cost tradeoff

The dimension dependence used in the theorem can be retained explicitly.

**Proposition 16 (Finite-$N$ tradeoff).** Fix $a\ge2$, $0<\delta<1$, an integer $N\ge1$, and $0<\varepsilon\le1$. Suppose a transformer in dimension $\dim B=a(N+1)$ satisfies the exact-acceptance conversion promise with factor $L>0$. For this proposition $L$ may depend on $N$. Its worst-case query count obeys

$$
m\ge\frac{a}{4\sqrt{\varepsilon}}
\left(\alpha(\delta,\varepsilon)-\frac{La}{N}\right)_+,
\qquad (z)_+=\max\{z,0\}.
$$

Equivalently,

$$
L\ge\frac Na
\left(\alpha(\delta,\varepsilon)
-\frac{4m\sqrt{\varepsilon}}a\right)
$$

whenever the right-hand side is positive.

**Proof.** The baseline trace bound selects a common probe with
$r_0\le La/N$. The two-vector argument gives $r_i\ge\alpha(\delta,\varepsilon)$ for every Bell label. Combining this forced probability gap with the hybrid estimate proves the first inequality. Rearranging proves the second. $\square$

For example, suppose $0<\delta\le1/4$, choose
$\varepsilon=\min\{16\delta,1\}$, and assume
$m\le a/(32\sqrt{\delta})$. Then
$4m\sqrt{\varepsilon}/a\le1/2$, while
$\alpha(\delta,\varepsilon)\ge3/4$, and therefore

$$
L\ge\frac{N}{4a}.
$$

Thus reducing queries below this scale requires a reference-cost factor that grows with $N/a$, equivalently with $\dim B/a^2$. An arbitrarily large but fixed dimension-independent factor cannot eliminate the lower bound.

## 10.7. Matching upper bound, quantifiers, and method attribution

The coherent construction supplies a universal marginal effect with reference-ratio multiplier $C a/\delta$, for an absolute constant $C$, using at most $2(k-1)$ queries, where

$$
k=\max\left\{2,\left\lceil
\pi a\sqrt{\frac{1-\delta}{\delta}}
\right\rceil\right\}.
$$

Combined with the theorem, this gives the optimal dimension-uniform worst-case query order

$$
\Theta\!\left(1+a\sqrt{\frac{1-\delta}{\delta}}\right)
$$

for that universal coherent conversion task, for every $a\ge2$ and $0<\delta<1$. In the small-loss regime $0<\delta\le1/4$, the order is $\Theta(a/\sqrt{\delta})$. The lower bound in fact assumes only the exact-acceptance subproblem and allows any finite dimension-independent ratio factor.

The quantifier over unknown joint states is essential. For a fixed oracle, one effect must work simultaneously for the two fully accepted states used above. The result does not lower-bound a state-informed optimization in which a different measurement may be chosen after receiving a full classical description of each state. It also does not assert the sharp query complexity for every individual pair of interior thresholds: the exact joint threshold $1$ is already sufficient for the worst-case statement proved here. A classically described test circuit, oracle-dependent advice, and a promise-only expected-query bound are outside the stated access and resource conventions.

The case $a=1$ is excluded because no nontrivial subsystem is discarded: direct use of the supplied test implements $P_Q=Q$ in one query. If qubit registers are required and $a$ is a power of two, one can round $N+1$ upward to a power of two without weakening the argument. This produces finite qubit-dimensional instances. The query lower bound remains a black-box statement and does not by itself imply a gate-complexity lower bound for a known circuit description.

The hybrid technique is due to the established quantum-query methodology represented by Bennett, Bernstein, Brassard, and Vazirani [13]. Polynomial transformations of singular values, including their query limitations, belong to the quantum singular value transformation framework of Gilyén, Su, Low, and Wiebe [12]. The lower bound here does not assume a QSVT circuit or a pointwise scalar-filter specification. Its task-specific step is the reduction from the actual universal conversion requirements to a common-input Bell-sector oracle comparison. The operator and acceptance arguments above supply that reduction; the hybrid inequality supplies its query consequence.



# 11. The resource law in the original circuit model

This section keeps the measurement model, the gate budget, and the acceptance threshold unchanged. Every register is a finite register of qubits. A test on a register $X R$ has the form

$$
Q=U^\dagger\Pi U,
$$

where $U$ uses at most $r$ arbitrary two-qubit $SU(4)$ gates and 
$\Pi$ is a tensor product of $I_2$ and 
$|0\rangle\langle0|$. All gates act on the stated registers; no auxiliary register is supplied. Write this test class as $\mathcal M_r(XR)$. For a normalized state and its actual marginal $\sigma=\rho_R$, define

$$
Z^{r,\eta}(X\mid R)_\rho
=
\inf_{\substack{Q\in\mathcal M_r(XR)\\
                 \operatorname{Tr}(Q\rho_{XR})\geq\eta}}
\frac{\operatorname{Tr}[Q(I_X\otimes\sigma)]}
     {\operatorname{Tr}(Q\rho_{XR})},
\qquad
h^{r,\eta}(X\mid R)_\rho=\log_2 Z^{r,\eta}(X\mid R)_\rho,
$$

for $0<\eta\leq1$. The denominator is the actual acceptance probability. The identity test makes each feasible set nonempty. The operator inequality 
$\rho_{XR}\preceq d_X I_X\otimes\rho_R$ ensures that the objective is positive, including when the marginal is singular.

Let

$$
D_*(r,\eta)
=
\sup_{A,B,R,\rho_{ABR}}
\bigl[h^{r,\eta}(B\mid R)_\rho-h^{r,\eta}(AB\mid R)_\rho\bigr],
$$

where the supremum ranges over finite qubit registers and all normalized states, with no purity assumption. Let 
$D_2(r,\eta)$ denote the same supremum with the additional restriction $d_A=2$. Both quantities compare the same budget $r$ and the same threshold $\eta$ on the joint and marginal systems.

**Theorem 17 (Original-model resource law).** For every integer $r\geq1$ and every $0<\eta\leq1$,

$$
\frac{r+\log_2(1/\eta)}{13}
\ \leq\
D_2(r,\eta)
\ \leq\
D_*(r,\eta)
\ \leq\
2r+\log_2(1/\eta).
$$

At $r=0$,

$$
D_2(0,\eta)=D_*(0,\eta)=0.
$$

In particular, the worst possible correction in the original model has order 
$r+\log(1/\eta)$. A single discarded qubit suffices for the lower bounds. These are bounds on the worst-case order, not a claim of optimal constants. The registers in the lower families may increase with the parameters.

## 11.1. An upper bound using only touched qubits

**Lemma 18 (A reference-rank domination bound).** Let $\tau_{XR}\succeq0$ and $\Omega_R\succeq0$ satisfy 
$\tau_R\preceq\Omega$. Then

$$
\tau_{XR}
\preceq
\min\{d_X,\operatorname{rank}\Omega\}
(I_X\otimes\Omega).
$$

*Proof.* Positivity and $\tau_R\preceq\Omega$ imply that the support of $\tau$ lies in $X\otimes\operatorname{supp}\Omega$. Indeed, if $F$ projects onto the kernel of $\Omega$, then 
$\operatorname{Tr}[\tau(I_X\otimes F)]=0$, and a positive operator with this property annihilates $X\otimes\operatorname{ran}F$.

On the indicated support, put

$$
K=(I_X\otimes\Omega^{-1/2})\tau
  (I_X\otimes\Omega^{-1/2}).
$$

Its partial trace obeys

$$
\operatorname{Tr}_X K
=\Omega^{-1/2}\tau_R\Omega^{-1/2}
\preceq I_{\operatorname{supp}\Omega}.
$$

Consequently 
$\operatorname{Tr}K\leq\operatorname{rank}\Omega$, and positivity gives 
$K\preceq(\operatorname{rank}\Omega)I$. Congruence proves the rank bound.

For the dimension bound, write a vector as 
$v=\sum_{i=1}^{d_X}|i\rangle v_i$. Cauchy--Schwarz gives

$$
\begin{split}
\langle v,\tau v\rangle
&=\left\|\sum_i\tau^{1/2}(|i\rangle v_i)\right\|^2\\
&\leq d_X\sum_i
\langle v_i,\tau_{ii}v_i\rangle
\leq d_X\sum_i\langle v_i,\tau_Rv_i\rangle,
\end{split}
$$

because every diagonal block satisfies 
$\tau_{ii}\preceq\sum_j\tau_{jj}=\tau_R$. Thus 
$\tau\preceq d_X I_X\otimes\tau_R\preceq d_X I_X\otimes\Omega$. Combining the two bounds proves the claim. $\square$

**Proposition 19 (Same-budget, same-threshold upper bound).** For every normalized state on finite qubit registers, every integer $r\geq0$, and every $0<\eta\leq1$,

$$
Z^{r,\eta}(B\mid R)_\rho
\leq\frac{4^r}{\eta}
      Z^{r,\eta}(AB\mid R)_\rho.
$$

For each feasible joint test, the marginal witness used in the proof has zero gates.

*Proof.* Fix a joint test 
$Q=U^\dagger\Pi U$ with actual acceptance $p\geq\eta$. Let 
$A_1,B_1,R_1$ consist of all qubits touched by at least one gate of $U$, and let 
$A_0,B_0,R_0$ be the untouched qubits. Write

$$
a_1=\dim A_1,\qquad b_1=\dim B_1,\qquad d_1=\dim R_1,
$$

and let $s_A,s_B,s_R$ be the corresponding numbers of qubits. An empty register has dimension one. Since every gate touches two qubits,

$$
s_A+s_B+s_R\leq2r.
$$

The circuit acts trivially on the untouched qubits, so

$$
Q=Q_1\otimes\Pi_{A_0}\otimes\Pi_{B_0}\otimes\Pi_{R_0},
$$

up to reordering tensor factors, with $0\preceq Q_1\preceq I$. Set

$$
u=\operatorname{rank}\Pi_{A_0},\qquad
v=\operatorname{rank}\Pi_{B_0},\qquad
\Pi_0=\Pi_{A_0}\otimes\Pi_{B_0}\otimes\Pi_{R_0}.
$$

These simple projections are nonzero, so $u,v\geq1$. Define the subnormalized operator

$$
\tau=
\operatorname{Tr}_{A_0B_0R_0}
\bigl[(I_{A_1B_1R_1}\otimes\Pi_0)\rho
      (I_{A_1B_1R_1}\otimes\Pi_0)\bigr]
$$

and the reference operator

$$
\Omega=
\operatorname{Tr}_{R_0}
\bigl[(I_{R_1}\otimes\Pi_{R_0})\sigma
      (I_{R_1}\otimes\Pi_{R_0})\bigr].
$$

Then $\operatorname{Tr}\Omega\leq1$ and 
$\tau_{R_1}\preceq\Omega$. To verify the latter, test both operators against an arbitrary positive operator on $R_1$. The expression for $\tau_{R_1}$ contains the additional commuting factor 
$\Pi_{A_0}\otimes\Pi_{B_0}\preceq I_{A_0B_0}$, whose removal can only increase the trace against the positive state.

Let

$$
p=\operatorname{Tr}(Q_1\tau),\qquad
q=\operatorname{Tr}[Q(I_{AB}\otimes\sigma)],\qquad
q_1=\operatorname{Tr}[Q_1(I_{A_1B_1}\otimes\Omega)].
$$

Tracing the untouched $A_0,B_0$ identities gives $q=uvq_1$. The lemma gives

$$
p\leq c q_1,
\qquad
c=\min\{a_1b_1,\operatorname{rank}\Omega\}.
$$

Feasibility ensures $\Omega\neq0$. Therefore

$$
\frac qp\geq\frac{uv}{c}.
$$

Now choose the marginal simple test

$$
P=I_{B_1R_1}\otimes\Pi_{B_0}\otimes\Pi_{R_0}.
$$

It uses zero gates. Since $Q\preceq I_A\otimes P$, its actual acceptance $z$ satisfies $z\geq p\geq\eta$. Its reference cost is

$$
q_P=\operatorname{Tr}[P(I_B\otimes\sigma)]
    =v b_1\operatorname{Tr}\Omega.
$$

It follows that

$$
\frac{q_P/z}{q/p}
\leq
\frac{b_1c\operatorname{Tr}\Omega}{uz}
\leq
\frac{b_1\min\{a_1b_1,d_1\}}{u\eta}
\leq
\frac{b_1d_1}{\eta}
\leq
\frac{4^r}{\eta}.
$$

The last inequality uses 
$b_1d_1=2^{s_B+s_R}\leq2^{2r}$. The construction applies to every feasible joint test, and taking its infimum proves the proposition. $\square$

The intermediate bound retains state- and test-dependent information through 
$u$, 
$\operatorname{rank}\Omega$, 
$\operatorname{Tr}\Omega$, and $z$. No synthesis of a nonlinear spectral filter is required.

**Proposition 20 (Zero-gate boundary).** For every $0<\eta\leq1$,

$$
Z^{0,\eta}(B\mid R)_\rho
\leq Z^{0,\eta}(AB\mid R)_\rho.
$$

*Proof.* A zero-gate joint test is 
$Q=\Pi_A\otimes\Pi_{BR}$. Retain 
$P=\Pi_{BR}$ on the marginal. Its acceptance $z$ is at least the joint acceptance $p$, while

$$
\operatorname{Tr}[Q(I_{AB}\otimes\sigma)]
=\operatorname{rank}(\Pi_A)
 \operatorname{Tr}[P(I_B\otimes\sigma)].
$$

Thus its normalized objective is at most the joint objective. Taking infima proves the inequality. Equality is possible when $A$ is in a pure computational-basis state independent of $BR$, so both worst-case suprema at $r=0$ are zero. $\square$

The same argument applies to a particular joint circuit that never touches $A$: retain that circuit on $BR$, together with its simple output test. Its marginal witness remains within the original budget.

## 11.2. Acceptance dependence with one gate

**Proposition 21 (A one-gate acceptance family).** Fix $0<\eta\leq1$ and $0<\varepsilon<1$. Choose a power of two $m\geq2$ satisfying

$$
\frac{1-\eta}{m-1}\leq\eta\varepsilon.
$$

There is a state on $d_A=d_R=2$ and $d_B=m$ such that, for every $r\geq0$,

$$
Z^{r,\eta}(B\mid R)
=Z^{\mathcal E}_\eta(B\mid R)
=\frac1\eta,
$$

where $\mathcal E$ denotes all effects. For every common budget $r\geq1$,

$$
\frac{Z^{r,\eta}(B\mid R)}{Z^{r,\eta}(AB\mid R)}
\geq
\frac{1}{\eta+(1-3\eta)\varepsilon+2\eta\varepsilon^2}.
$$

*Proof.* In register order $A,B,R$, put

$$
|\chi_\varepsilon\rangle
=\sqrt{1-\varepsilon}|0,0,0\rangle
 +\sqrt\varepsilon|1,0,1\rangle,
$$

$$
\rho_{ABR}
=\eta|\chi_\varepsilon\rangle\langle\chi_\varepsilon|
 +\frac{1-\eta}{m-1}
  \sum_{j=1}^{m-1}|0,j,1\rangle\langle0,j,1|.
$$

Set

$$
x=\eta(1-\varepsilon),\qquad
 y=1-x,\qquad
 w=\frac{1-\eta}{m-1}.
$$

The actual reference marginal is 
$\sigma_R=\operatorname{diag}(x,y)$. The marginal signal is diagonal, with weight $x$ at 
$|0,0\rangle_{BR}$, weight 
$\eta\varepsilon$ at 
$|0,1\rangle_{BR}$, and weight $w$ at each 
$|j,1\rangle_{BR}$, $1\leq j < m$. All other signal entries vanish.

Let $0\preceq E\preceq I$ have actual acceptance $z\geq\eta$. Write 
$e_{00},e_{01},e_{j1}$ for the corresponding diagonal entries and put

$$
\gamma=\frac{y}{\eta\varepsilon}\geq1.
$$

Since $w\leq\eta\varepsilon$,

$$
\begin{split}
\operatorname{Tr}[E(I_B\otimes\sigma_R)]
&\geq xe_{00}+ye_{01}+y\sum_{j=1}^{m-1}e_{j1}\\
&\geq xe_{00}
 +\gamma\left(\eta\varepsilon e_{01}
               +w\sum_{j=1}^{m-1}e_{j1}\right)\\
&=\gamma z-(\gamma-1)xe_{00}\\
&\geq\gamma z-(\gamma-1)x.
\end{split}
$$

The omitted reference contributions are nonnegative. Off-diagonal matrix entries contribute to neither trace because both operators being tested are diagonal. The function 
$\gamma-(\gamma-1)x/z$ is nondecreasing in $z>0$, so

$$
\frac{\operatorname{Tr}[E(I_B\otimes\sigma_R)]}{z}
\geq
\gamma-\frac{(\gamma-1)x}{\eta}
=\frac1\eta.
$$

The simple test 
$P=|0\rangle\langle0|_B\otimes I_R$ accepts with probability exactly $\eta$ and has reference cost one. This proves the asserted marginal optimum even over all effects. When $\eta=1$, one has $w=0$ and $\gamma=1$, so the argument includes that endpoint without a limiting convention.

The joint test 
$Q=|\chi_\varepsilon\rangle\langle\chi_\varepsilon|$ is available with one gate on $AR$. In the $AR$ basis $00,01,10,11$, use the determinant-one rotation

$$
V_\varepsilon=
\begin{pmatrix}
\sqrt{1-\varepsilon}&0&0&-\sqrt\varepsilon\\
0&1&0&0\\
0&0&1&0\\
\sqrt\varepsilon&0&0&\sqrt{1-\varepsilon}
\end{pmatrix}.
$$

It prepares the $AR$ part of 
$|\chi_\varepsilon\rangle$ from $00$. Applying its inverse and then the all-zero simple projection on $ABR$ implements $Q$. No gate acts on $B$, and no extra register is used. This test has actual acceptance $\eta$ and reference cost

$$
\begin{split}
D(\eta,\varepsilon)
&=(1-\varepsilon)x+\varepsilon y\\
&=\eta+(1-3\eta)\varepsilon+2\eta\varepsilon^2.
\end{split}
$$

Thus 
$Z^{r,\eta}(AB\mid R)\leq D(\eta,\varepsilon)/\eta$ for $r\geq1$. Combining it with the exact marginal value proves the ratio bound. $\square$

For each fixed $\eta$, let 
$\varepsilon\downarrow0$ through positive values and choose increasing dyadic $m$ satisfying the stated condition. Then 
$D(\eta,\varepsilon)\to\eta$, which proves

$$
D_2(r,\eta)\geq\log_2(1/\eta)
\qquad(r\geq1).
$$

This is a supremum over growing finite registers, not a claim that the limiting state attains the bound. In particular, acceptance dependence cannot be removed from a bound based only on the number of touched qubits: the family already uses one gate and touches only $A,R$.

## 11.3. Gate-count growth uniformly over the threshold

**Proposition 22 (A uniform circuit-size lower bound).** Let $n\geq3$, $m=2^n$, and $0<\eta\leq1$. There is a pure state with 
$d_A=2$, 
$d_B=d_R=2m$ such that every common budget $r\geq2n+3$ satisfies

$$
\frac{Z^{r,\eta}(B\mid R)}{Z^{r,\eta}(AB\mid R)}
\geq\frac25\sqrt m.
$$

The constant is uniform in $\eta$, including $\eta=1$.

*Proof.* View $B,R$ as a flag qubit and $n$ data qubits, and set

$$
|v_0\rangle
=|0,0^n\rangle_B|0,0^n\rangle_R,
\qquad
|v_1\rangle
=\frac1{\sqrt m}\sum_{j=0}^{m-1}|1,j\rangle_B|1,j\rangle_R.
$$

Define

$$
\Delta=\frac{2\eta}{\sqrt m},\qquad
q=\eta-\Delta,\qquad p=1-q,
\qquad
|\psi\rangle=\sqrt p|0\rangle_A|v_0\rangle
             +\sqrt q|1\rangle_A|v_1\rangle.
$$

Since $m>4$, $p,q\in(0,1)$. The actual reference has weight $p$ at 
$|0,0^n\rangle_R$, weight $q/m$ at every flag-one data label, and zero weight elsewhere.

For an arbitrary marginal effect $0\preceq E\preceq I$, put

$$
a_0=\langle v_0|E|v_0\rangle,\qquad
 a_1=\langle v_1|E|v_1\rangle.
$$

Its acceptance is $z=pa_0+qa_1$. The two displayed vectors are orthogonal eigenvectors of 
$I_B\otimes\sigma_R$, so all remaining diagonal contributions to the reference trace are nonnegative and

$$
\operatorname{Tr}[E(I_B\otimes\sigma_R)]
\geq pa_0+(q/m)a_1.
$$

If $z\geq\eta$, then $a_1\leq1$ gives

$$
\frac{\operatorname{Tr}[E(I_B\otimes\sigma_R)]}{z}
\geq1-\frac{q(1-1/m)}z
\geq\frac{\Delta+q/m}{\eta}
\geq\frac2{\sqrt m}.
$$

This lower bound holds for all effects and hence for the original circuit class at every budget.

For the joint test, define

$$
u=\sqrt{p\eta}-\sqrt{q(1-\eta)},\qquad
v=\sqrt{q\eta}+\sqrt{p(1-\eta)}.
$$

These amplitudes satisfy 
$u^2+v^2=1$ and 
$\sqrt p\,u+\sqrt q\,v=\sqrt\eta$. The rank-one projector onto

$$
|\phi\rangle=u|0\rangle_A|v_0\rangle+v|1\rangle_A|v_1\rangle
$$

therefore accepts 
$|\psi\rangle$ with probability exactly $\eta$. Its reference cost is

$$
D_m=pu^2+(q/m)v^2.
$$

Rationalizing the expression for $u$ gives

$$
u=
\frac{\eta-q}{\sqrt{p\eta}+\sqrt{q(1-\eta)}}.
$$

The denominator is at least 
$\sqrt{p\eta}$, including at $\eta=1$. Hence

$$
pu^2\leq\frac{(\eta-q)^2}{\eta}
       =\frac{4\eta}{m},
\qquad
(q/m)v^2\leq\frac{\eta}{m},
$$

and consequently $D_m\leq5\eta/m$.

The projector onto 
$|\phi\rangle$ has a direct implementation with $2n+3$ gates. Starting from all zeros, rotate $A$, embedding this rotation as a two-qubit gate on $A$ and the flag of $B$. Copy $A$ into both flags with two controlled-NOT gates. For each of the $n$ data pairs, apply controlled-Hadamard from $A$ to the $B$ data qubit and then controlled-NOT from that qubit to its partner in $R$. Reversing this preparation and performing the all-zero simple test implements the projector. Gates with determinant minus one can be multiplied by a scalar phase to belong to $SU(4)$; this changes neither the prepared ray nor the projector. The flag and data qubits all belong to the stated input registers.

Thus, at every $r\geq2n+3$,

$$
Z^{r,\eta}(AB\mid R)\leq D_m/\eta\leq5/m.
$$

Combining the joint upper bound with the marginal lower bound proves the result. $\square$

## 11.4. Combining the lower bounds

A Bell state on $AR$, tensor a computational-basis pure state on a qubit $B$, gives a further exact lower bound

$$
D_2(r,\eta)\geq1
\qquad(r\geq1, 0<\eta\leq1).
$$

Indeed, the marginal signal is 
$|0\rangle\langle0|_B\otimes I_R/2$, so its normalized reference-to-signal ratio is at least one for every effect and equals one for the simple test 
$|0\rangle\langle0|_B\otimes I_R$. The joint Bell projector, with the $B$ projection included, uses one gate and has acceptance one and reference cost $1/2$. Since the joint reference is one-half the identity, no effect has a smaller normalized joint objective. Thus the entropy difference is exactly one.

We now prove 
$D_2(r,\eta)\geq r/12$ for every integer $r\geq1$. For $r\leq12$, the Bell construction suffices. For $r\geq13$, set

$$
n=\left\lfloor\frac{r-3}{2}\right\rfloor\geq5.
$$

Then $2n+3\leq r\leq2n+4$, and the uniform circuit-size family gives

$$
D_2(r,\eta)
\geq\frac n2-\log_2(5/2)
\geq\frac{2n+4}{12}
\geq\frac r{12}.
$$

For the middle inequality, use 
$\log_2(5/2)<4/3$, which follows from 
$(5/2)^3<16$, and $n\geq5$.

Writing $\ell=\log_2(1/\eta)$, the one-gate acceptance family and the gate-count bound together imply

$$
D_2(r,\eta)
\geq\max\{r/12,\ell\}
\geq\frac{r+\ell}{13}.
$$

The upper bound follows by taking logarithms in the same-budget proposition. The zero-gate proposition settles the remaining boundary and completes the proof of the original-model resource law.


## 11.5. An unconditional converse in the original gate model

**Corollary 23 (Gate-dependent decoupling converse).** In the protocol of Section 7, let $r_1\ge r_0$ be integer gate budgets, $0<\eta\le1$, and $0<\beta\le1$. Suppose Alice succeeds against the referee class $\mathcal M_{r_1}$ with the classical acceptance coin allowed there. Then, without assuming (2),

$$
k>L-h^{r_1-r_0,\eta}(AB\mid R)_\rho-2r_1+\log_2\beta.
\tag{G-converse}
$$

*Proof.* Write $\rho'=V\rho V^\dagger$, where Alice's unitary $V$ acts on the $L$-qubit memory and uses at most $r_0$ gates. Its reference marginal is still $\sigma=\rho_R$. If a referee projection $P$ has actual acceptance $z\ge\eta$ and normalized reference cost at most $\beta d_B/\eta$, multiplying it by the classical coin $\eta/z$ makes its acceptance exactly $\eta$ and its acceptance on $I_B/d_B\otimes\sigma$ at most $\beta$. Success therefore implies

$$
Z^{r_1,\eta}(B\mid R)_{\rho'}>\frac{\beta d_B}{\eta}.
$$

The strict inequality for the infimum follows from compactness: for fixed finite registers and finite budget, there are finitely many gate-location patterns and simple terminal projections, each unitary gate ranges over compact $SU(4)$, the feasible condition is closed, and the objective is continuous because its denominator is at least $\eta>0$.

A joint input test using at most $r_1-r_0$ gates conjugates by $V$ to an output test using at most $r_1$ gates. Its acceptance and reference cost are unchanged, since $V$ commutes with $I_{AB}\otimes\sigma$. Hence

$$
Z^{r_1,\eta}(AB\mid R)_{\rho'}
\le Z^{r_1-r_0,\eta}(AB\mid R)_\rho.
$$

Apply the same-threshold upper bound of this section to $\rho'$. Combining the three inequalities and using $d_B=2^{L-k}$ gives

$$
\beta 2^{L-k}
<4^{r_1} Z^{r_1-r_0,\eta}(AB\mid R)_\rho.
$$

Taking logarithms proves (G-converse). $\square$

This converse keeps the original measurement model and the same acceptance threshold, at the price of an explicit gate-dependent penalty. Its numerical lower bound can be nonpositive when the referee budget is large; it is informative only in the complementary parameter range. It neither recovers the conjectured dimension-only correction nor transfers the thermodynamic conclusions of [1] beyond their stated assumptions.


# 12. Comparison of the three resource regimes

The fixed true marginal and actual-acceptance normalization remain unchanged throughout. The available measurements and the permitted acceptance loss determine which replacement law applies.

| Regime | Acceptance and resources | Established replacement |
|:---|:---|:---|
| Original finite gate model | Same threshold $\eta$, same budget $r$, no auxiliary registers | Worst entropy defect $\Theta(r+\log(1/\eta))$ for $r\ge1$, already for $d_A=2$ |
| All effects | $0<\eta'<\eta\le1$, $\delta=1-\eta'/\eta$ | Worst normalized ratio $\Theta(a/\delta)$ for $a\ge2$ |
| Universal coherent conversion | Initialized workspace, controlled oracle and inverse access, relative acceptance loss $\delta$ | Ratio at most $24a/\delta$ with optimal worst-case query order $\Theta(1+a\sqrt{(1-\delta)/\delta})$, for $a\ge2$ |

The first result concerns an entropy optimization within the specified circuit class. The third concerns one physical transformer that must work for every input state, with no oracle-dependent classical description or state information. They answer different questions. The query classification does not imply a circuit-synthesis lower bound for a known classical gate list. Conversely, the zero-gate marginal witness in the original-model upper bound does not implement the coherent filter or provide its smaller threshold-relaxed cost guarantee.

## 12.1. Entropic chain rules and nearby definitions

The relevant hypothesis-testing entropy already appears in Dupuis et al. [9]. Their conditional definition fixes the true marginal and normalizes the reference cost by the required acceptance. For all effects, rescaling any feasible effect to meet the threshold exactly shows that their normalization agrees with the actual-acceptance convention in (1). This rescaling is generally unavailable in the original projection class. Their Corollary 5.1 relates a joint threshold $\epsilon+\sqrt{8\epsilon'}$ to a marginal threshold $\epsilon'$ with a logarithmic correction. Those coupled thresholds do not directly yield the arbitrary adjacent-threshold law of Section 8, nor do they state gate or coherent-query resource bounds.

The conditional smooth min- and max-entropies studied by Vitanov et al. [2] optimize reference states and smooth over nearby states. Their chain rules are not refuted by the fixed-marginal counterexamples here. Avidan et al. [3] prove a purification rule for a computational min-entropy defined by singlet recovery and fidelity; it is a different quantity. Avidan and Arnon [4] study guessing-based unpredictability entropy, and Yángüez et al. [5] study computational max- and measured Rényi divergences, with a different treatment of auxiliary registers. Meyer et al. [6] study regularized computational relative entropy, while Arora et al. [7] study work extraction and catalysts. In the inspected portions and versions, none of those results gives the two resource classifications proved here. This is a comparison with specified sources, not a certification of global priority.

## 12.2. Amplification and quantum-query lower bounds

Amplitude amplification [10], fixed-point search [11], witness-preserving QMA amplification [14], and fast QMA amplification [15] supply established relationships between small probabilities, two-reflection phases and query complexity. These tools allow initialized workspace. Preserving witness length is not the same resource constraint as supplying no auxiliary registers.

Quantum singular value transformation [12] gives a general framework for implementing matrix functions. Its Theorem 73 establishes lower bounds for implementing a prescribed eigenvalue transformation, including arbitrary circuits implementing that function. The lower bound in Section 10 does not assume that the output implements a selected function of $\operatorname{Tr}_A Q$. The universal task requirements themselves force distinguishability on a common marginal probe, after which the standard hybrid method [13] applies. The Bell-sector construction and the reduction from simultaneous acceptance and cost requirements provide the task-specific content; the hybrid method and square-root amplification are not new methods.

## 12.3. Scope and open refinements

The exact constants in the gate-defect and coherent-query classifications remain undetermined. The lower families let finite register dimensions grow, and the query lower-bound dimension depends on the permitted cost factor $L(a,\delta)$. No matching lower bound for every fixed retained dimension or every individual threshold pair with joint threshold strictly below one is asserted. A fixed classical description of an input state or oracle may enable procedures outside the universal oracle-only model.

The original gate-model law applies to arbitrary mixed states, singular marginals, every $0<\eta\le1$, and the same budget on both sides. The separate exact-acceptance dimension frontiers retain their stated measurement classes and nonattainment qualifications. The earlier fixed-$\eta$ asymptotic expansion in Section 5 is not uniform at the endpoints; the finite estimate in Section 11 supplies the required uniform bound independently of that expansion. The operational discrepancy in Section 7 uses a dimension-dependent type-II threshold $\beta$. No assertion about cryptographic pseudomixedness or preparation hardness follows from these examples.

# 13. Reproducibility and verification scope

All universal claims are supported by analytic proofs. The accompanying scripts additionally check the three-qubit example by exact algebra, reconstruct its circuit, evaluate the pure-state and fixed-threshold families, and test the mixed-state frontier by symbolic identities, explicit constructions and seeded finite-dimensional matrices. The new diagnostics verify the one-gate family's exact marginal optimum by rational fractional-knapsack arithmetic, its full density and reference matrices, the reference-rank domination inequality on finite positive matrices, the uniform gate-family estimates near the acceptance endpoints, and both spectral-filter inequalities.

The query diagnostics verify generalized Bell orthogonality and completeness, projector ranks, the identical partial-trace formula, the squared oracle-difference identity, and finite positive-semidefinite instances of the two-vector lemma. Exact arithmetic and floating-point tolerances are distinguished in the saved results. These calculations can expose algebraic or implementation errors in the examples, but they do not establish the universal statements and do not constitute proof-assistant verification.

# References

1. A. Munson, N. B. T. Kothakonda, J. Haferkamp, N. Yunger Halpern, J. Eisert, and P. Faist. *Complexity-Constrained Quantum Thermodynamics*. PRX Quantum **6**, 010346 (2025). DOI: [10.1103/PRXQuantum.6.010346](https://doi.org/10.1103/PRXQuantum.6.010346). The published version fixes the conjecture and equation numbering used here.
2. A. Vitanov, F. Dupuis, M. Tomamichel, and R. Renner. *Chain Rules for Smooth Min- and Max-Entropies*. IEEE Transactions on Information Theory **59**(5), 2603--2612 (2013). DOI: [10.1109/TIT.2013.2238656](https://doi.org/10.1109/TIT.2013.2238656). Inspected author version: [arXiv:1205.5231v2](https://arxiv.org/abs/1205.5231v2).
3. N. Avidan, T. A. Hahn, J. M. Renes, and R. Arnon. *Fully Quantum Computational Entropies*. [arXiv:2506.14068v2](https://arxiv.org/abs/2506.14068v2), 4 May 2026. Conference extended abstract: ITCS 2026, DOI: [10.4230/LIPIcs.ITCS.2026.13](https://doi.org/10.4230/LIPIcs.ITCS.2026.13). Mathematical comparison uses the full author version.
4. N. Avidan and R. Arnon. *Quantum Computational Unpredictability Entropy and Quantum Leakage Resilience*. IEEE Transactions on Information Theory **72**(5), 3129--3155 (2026). DOI: [10.1109/TIT.2026.3658830](https://doi.org/10.1109/TIT.2026.3658830). Inspected author version: [arXiv:2505.13710v2](https://arxiv.org/abs/2505.13710v2).
5. Á. Yángüez, T. A. Hahn, and J. Kochanowski. *Efficient Quantum Measurements: Computational Max- and Measured Rényi Divergences and Applications*. IEEE Transactions on Information Theory **72**(6), 4085--4114 (2026). DOI: [10.1109/TIT.2026.3680247](https://doi.org/10.1109/TIT.2026.3680247). Inspected author version: [arXiv:2509.21308v1](https://arxiv.org/abs/2509.21308v1).
6. J. J. Meyer et al. *Computational relative entropy*. [arXiv:2509.20472v2](https://arxiv.org/abs/2509.20472v2), 7 April 2026.
7. A. S. Arora et al. *Computational Work Extraction: The Complexity of Catalysts*. [arXiv:2609.40323v1](https://arxiv.org/abs/2609.40323v1), 30 September 2026.
8. A. Barenco et al. *Elementary gates for quantum computation*. Physical Review A **52**, 3457--3467 (1995). DOI: [10.1103/PhysRevA.52.3457](https://doi.org/10.1103/PhysRevA.52.3457).
9. F. Dupuis, L. Krämer, P. Faist, J. M. Renes, and R. Renner. *Generalized Entropies*. In *XVIIth International Congress on Mathematical Physics*, 134--153 (2013). DOI: [10.1142/9789814449243_0008](https://doi.org/10.1142/9789814449243_0008). Inspected author version: [arXiv:1211.3141v2](https://arxiv.org/abs/1211.3141v2).
10. G. Brassard, P. Høyer, M. Mosca, and A. Tapp. *Quantum Amplitude Amplification and Estimation*. Contemporary Mathematics **305**, 53--74 (2002). DOI: [10.1090/conm/305/05215](https://doi.org/10.1090/conm/305/05215). [arXiv:quant-ph/0005055](https://arxiv.org/abs/quant-ph/0005055).
11. T. J. Yoder, G. H. Low, and I. L. Chuang. *Fixed-Point Quantum Search with an Optimal Number of Queries*. Physical Review Letters **113**, 210501 (2014). DOI: [10.1103/PhysRevLett.113.210501](https://doi.org/10.1103/PhysRevLett.113.210501). [arXiv:1409.3305](https://arxiv.org/abs/1409.3305).
12. A. Gilyén, Y. Su, G. H. Low, and N. Wiebe. *Quantum Singular Value Transformation and Beyond: Exponential Improvements for Quantum Matrix Arithmetics*. Proceedings of STOC 2019, 193--204. DOI: [10.1145/3313276.3316366](https://doi.org/10.1145/3313276.3316366). Theorem numbering refers to the full [arXiv:1806.01838v1](https://arxiv.org/abs/1806.01838v1).
13. C. H. Bennett, E. Bernstein, G. Brassard, and U. Vazirani. *Strengths and Weaknesses of Quantum Computing*. SIAM Journal on Computing **26**(5), 1510--1523 (1997). DOI: [10.1137/S0097539796300933](https://doi.org/10.1137/S0097539796300933). [arXiv:quant-ph/9701001](https://arxiv.org/abs/quant-ph/9701001).
14. C. Marriott and J. Watrous. *Quantum Arthur--Merlin Games*. Computational Complexity **14**, 122--152 (2005). DOI: [10.1007/s00037-005-0194-x](https://doi.org/10.1007/s00037-005-0194-x). [arXiv:cs/0506068](https://arxiv.org/abs/cs/0506068).
15. D. Nagaj, P. Wocjan, and Y. Zhang. *Fast Amplification of QMA*. Quantum Information & Computation **9**(11--12), 1053--1068 (2009). DOI: [10.26421/QIC9.11-12-8](https://doi.org/10.26421/QIC9.11-12-8). [arXiv:0904.1549](https://arxiv.org/abs/0904.1549).
