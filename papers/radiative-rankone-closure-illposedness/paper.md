# Finite-resolution stability and exact information limits for radiative moment prediction

Crossing beams, unavoidable finite-window amplification, and a sharp noisy fourth-moment law

# Abstract

We study two separate constraints on second-order radiation moment prediction: amplification caused by a local closure and information lost by observing only low angular moments. In dimension $d\ge2$, consider a differentiable orthogonally equivariant, tensor-compatible cubic closure at an isotropic-pressure state with nonzero flux, and assume its parallel characteristic speeds are real and lie in $[-1,1]$. A normalized departure $0\le\chi\le1/[2(d+1)]$ from the rank-one third-moment value forces amplification of order at least $1+\min\{Z^2,\chi^{-1}\}$ on a finite Fourier-time window $|z|\le Z$. Arbitrary pressure feedback cannot postpone this growth beyond $Z\asymp\chi^{-1/2}$. A familiar causal mixture attains the same order for the supremum over propagation directions. Its upper bound holds uniformly in direction on the complete independent state space, in the original Euclidean/Frobenius norm. A strictly positive smooth kinetic initialization converts the result into a genuine collisionless-transport discrepancy. For the mixture, even with the entire initial third-moment first jet matched, the error has sharp order $\min\{Z^2,\chi^{-1}\}$.

We then give an exact physical interpretation and a separate information result. Heat-smoothed crossing beams have isotropic pressure and the mixture's third-moment value, with $\chi=(1-e^{-2(d+2)\tau})/(d+2)$. Different transverse beam frames have identical complete initial fields through the third moment. Nevertheless, their future pressure components differ. For $0 < kt\le\pi/2$, a Jacobi-semigroup shape argument determines the complete attainable interval and its exact minimax prediction risk in every dimension $d\ge3$. In three dimensions, one additional fourth-moment reading gives an exact risk formula under bounded adversarial sensor noise. Its small-window leading term is

$$
\frac{a(kt)^2}{2}\min\{\eta,p e^{-20\tau}/4\},
$$

with a uniform relative remainder. Two fourth-moment components recover the full transverse frame, while a specified successive even-moment sensing convention in general dimension has an exact prefix threshold. These are finite-resolution and information-theoretic statements for stated preparation classes. They do not assert nonlinear closed-PDE convergence, impossibility of every moment method, or a new general optimal-recovery principle.

# 1. Motivation, contribution, and relation to previous work

Crossing radiation beams are a concrete test of angular closure. Monte Carlo-assisted moment transport and half-moment methods address failures of low angular descriptions on such configurations [F18, MF25]. The latter also show why improving one angular partition does not resolve every crossing geometry. Rigorous control of the discrepancy between an angularly reduced model and the transport equation is a separate task from controlling the error of a solver for the reduced model [DGM20]. These considerations motivate asking both how a closure propagates perturbations and what the supplied moments can determine in the first place.

Gnedin and Katz analyze instabilities of second-order radiative closures, including a family containing a rank-one cubic flux and its isotropic mixtures [GK26]. A prior companion [C26] proves a value-level obstruction and an inverse-defect *infinite-window* propagation cost, allowing arbitrary pressure feedback. It also supplies the common symmetrizer and the positive angular realization used here. We reproduce the structural arguments and the attaining-family verification so that the present results are self-contained; these inherited results are not counted as new contributions. The new finite-window theorem rules out a gap left by an infinite-time supremum: the large gain cannot be postponed to an arbitrarily remote Fourier-time scale.

The two prediction problems in this paper are deliberately different. Sections 3--5 compare a local closure with a fixed operator-defined family of positive kinetic preparations. Sections 6--11 instead give a finite-dimensional physical prior of crossing beams, hide only its transverse frame, and ask for optimal prediction from the stated observations. The latter lower bounds apply to any predictor using the same supplied information, not just to a particular local flux formula. They do not apply when an observer is additionally given the frame, actual measured past histories, or higher angular information.

Memory and gradient-based moment reduction have substantial precedents. Frank and Seibold derive radiation moment closures through optimal prediction and memory [FS11]. Huang and collaborators obtain special-preparation exact gradient closures in free streaming [H22]. Thus finite moments should not be declared universally incapable of exact prediction. Common symmetrizers and multidirectional closure constructions also have established roles [H26IV, LL20], while nonnormal transient amplification is classical [TTRD93]. Our contribution is a precise finite-window lower bound in the tensor-compatible class, its matching singular-family upper bound, and a fully specified transport comparison.

The information statements use established optimal-recovery and uncertainty-quantification ideas [MR77, OUQ13]. Interval midpoints, moment identities, heat multipliers, divided differences, and polynomial reconstruction are tools, not claimed inventions. The new calculations solve the entire attainable interval and the noisy fourth-moment risk for the heat-smoothed crossing-beam experiment. The heat parameter has a physical angular-width interpretation, so the closure defect is not introduced solely to optimize an abstract matrix constant.

Unless explicitly stated otherwise, all amplification and kinetic-comparison results concern frozen linear perturbations. All heat-smoothing statements use finite $\tau$; atomic beams occur only as the stated $\tau=0$ endpoint.

# 2. Radiation model and inherited causal structure


With physical propagation speed normalized to one, the closed moment equations are

$$
\partial_t E+\partial_jm_j=0,\qquad
 \partial_t m_i+\partial_jP_{ij}=0,\qquad
 \partial_tP_{ij}+\partial_kQ_{ijk}(m,P)=0.
 \tag{R.1}
$$

The pressure $P$ is symmetric. The closure $Q$ is fully symmetric of order three and obeys

$$
\operatorname{tr}_{12}Q=m,\qquad E=\operatorname{tr}P.
 \tag{R.2}
$$

Consequently the energy equation is the trace of the pressure equation. The independent perturbation space, its norm, and the principal symbol are

$$
\mathcal V_d=\mathbb R^d\oplus\operatorname{Sym}_d,\qquad
 \|(v,S)\|^2=|v|^2+\|S\|_F^2,
$$


$$
A_n(v,S)=\left(Sn,\; D_mQ[v]\mathbin{\lrcorner}n+
                           D_PQ[S]\mathbin{\lrcorner}n\right),
 \quad (T\mathbin{\lrcorner}n)_{ij}=T_{ijk}n_k.
 \tag{R.3}
$$

The pressure variation $S$ is not required to have zero trace. Adding energy as a separate norm coordinate would change the constants below. All operator norms use the Hermitian extension of this fixed norm when complex Fourier modes are considered.

Fix $d\ge2$, a unit vector $u$, and a state

$$
(m_0,P_0)=(fu,pI),\qquad f,p > 0.
 \tag{R.4}
$$

The closure is $C^1$ on a neighborhood of the orthogonal orbit of this state and is $O(d)$-equivariant:

$$
Q(Om,OPO^T)=O^{\otimes3}Q(m,P),\qquad O\in O(d).
 \tag{R.5}
$$

All derivatives in Sections 2 and 3 are evaluated at (R.4). Only local equivariance near this orbit is needed. Reflection symmetry is part of the hypothesis; a merely $SO(d)$-equivariant chiral class is not covered.

The rank-one value is $Q_0(fu)=fu^{\otimes3}$, from $Q_0(m)=m^{\otimes3}/|m|^2$. The following structural lemmas and obstruction are inherited from [C26] and are proved here for completeness.

## 2.1. Transverse tensor derivatives and causal saturation


Write $q=d-1$, $U=uu^T$, and $V=I-U$. We use

$$
[\operatorname{sym}(a\otimes I)]_{ijk}
 =a_i\delta_{jk}+a_j\delta_{ik}+a_k\delta_{ij},
 \tag{C.1}
$$

with no division by three. Stabilizer invariance at (R.4) implies

$$
Q(fu,pI)=a\,u^{\otimes3}+b\,\operatorname{sym}(u\otimes I),
 \qquad a+(d+2)b=f.
 \tag{C.2}
$$

Indeed, its invariant cubic polynomial is a linear combination of $x^3$ and $x|w|^2$ for a vector $xu+w$ with $w\perp u$. Define

$$
\chi=\frac bf,\qquad c=1-(d+1)\chi.
 \tag{C.3}
$$

In particular, $\chi=Q(u,n,n)/f$ for any unit $n\perp u$, and $\chi=0$ is exactly the rank-one value at this state.

**Lemma 2.1 (the two transverse derivative rows).** There exists a real number $h$, depending on the pressure derivative at (R.4), such that for every unit $n\perp u$ and every $(v,S)\in\mathcal V_d$,

$$
(DQ[v,S])_{uun}=c(n\cdot v)+hS_{un},
$$


$$
(DQ[v,S])_{nnn}=3\chi(n\cdot v)-\frac{3h}{d+1}S_{un},
 \qquad S_{un}=u^TSn.
 \tag{C.4}
$$

No radial flux derivative or other pressure derivative is specified.

*Proof.* First let $v\perp u$. Differentiate (R.5) along a rotation whose variation of $fu$ is $v$ and whose variation of $pI$ is zero. In (C.2), the coefficients $a,b$ are constant along that orbit, while $D u[v]=v/f$. Thus the $uun$ and $nnn$ entries are $(a+b)(n\cdot v)/f=c(n\cdot v)$ and $3b(n\cdot v)/f=3\chi(n\cdot v)$. A radial flux variation preserves the transverse reflection fixing $u$ and sending $w$ to $-w$. Both selected entries have an odd number of transverse indices and therefore vanish for that radial variation. This does not assert that the entire radial derivative vanishes.

Let $T=D_PQ$. It is equivariant under the stabilizer $O(q)$ and satisfies $\operatorname{tr}_{12}T(S)=0$ for every $S$, by (R.2). Decompose

$$
S=sU+u\beta^T+\beta u^T+C,\qquad \beta\perp u,\quad Cu=0.
$$

The transverse reflection leaves $sU+C$ fixed, so that part contributes zero to the two odd transverse entries. The invariant polynomial of the shear part has the form

$$
T(u\beta^T+\beta u^T)[xu+w]^3
       =(\beta\cdot w)(A x^2+B|w|^2).
 \tag{C.5}
$$

For $w\ne0$, invariance under its stabilizer makes the coefficient linear functional of $\beta$ a multiple of $\beta\cdot w$; homogeneity gives the two displayed terms. Polynomial continuity includes $w=0$. In transverse dimension one the same statement follows directly from reflection parity. The Euclidean Laplacian of this cubic is $2[A+(q+2)B](\beta\cdot w)$. Trace-freeness is equivalent to its vanishing. Taking $h=A/3$ gives $B=-3h/(q+2)$, and comparison of cubic coefficients gives (C.4). $\square$

**Lemma 2.2 (causal saturation in the parallel shear block).** Suppose all eigenvalues of $A_u$ are real and belong to $[-1,1]$. Then

$$
0\le\chi\le\frac2{d+1},\qquad |h|\le(d+1)\chi.
 \tag{C.6}
$$


*Proof.* For each unit transverse vector $a$, the subspace with $v$ parallel to $a$ and $S$ a multiple of $ua^T+au^T$ is invariant under $A_u$. The rotational derivative used above gives its flux stiffness $c$, and the shear polynomial (C.5), contracted with $u$, contributes only to the same pressure shear. In the scalar coordinates $(v_a,S_{ua})$, the restriction is

$$
\begin{pmatrix}0&1\\c&h\end{pmatrix},
 \qquad p(\lambda)=\lambda^2-h\lambda-c.
 \tag{C.7}
$$

This is an invariant restriction, not merely a principal submatrix. In orthonormal Frobenius coordinates its off-diagonal entries become $1/\sqrt2$ and $\sqrt2c$, so its characteristic polynomial is unchanged. If both roots lie in $[-1,1]$, then $p(1)\ge0$ and $p(-1)\ge0$, yielding $|h|\le1-c=(d+1)\chi$. The product of the roots is $-c$ and lies in $[-1,1]$, so $c\ge-1$. These inequalities give (C.6). Parallel diagonalizability has not been assumed. $\square$

**Theorem 2.3 (causal rigidity at the rank-one value).** Under (R.2)--(R.5), suppose $Q(fu,pI)=fu^{\otimes3}$ and the parallel symbol has real speeds in $[-1,1]$. Then every perpendicular symbol $A_n$, $n\perp u$, has a zero Jordan block of length at least three. In particular it is not diagonalizable over $\mathbb C$. No causal all-direction strongly hyperbolic neighborhood containing this state exists for such a closure.

*Proof.* The value condition gives $\chi=0,c=1$; Lemma 2.2 gives $h=0$. Use the original Hilbert identification of the dual and set

$$
e_U=(0,uu^T),\quad e_n=(n,0),\quad e_N=(0,nn^T).
 \tag{C.8}
$$

These three vectors are mutually orthogonal unit vectors. Equations (R.3) and (C.4) give

$$
A_n^*e_U=e_n,\qquad A_n^*e_n=e_N,\qquad A_n^*e_N=0.
 \tag{C.9}
$$

They form the asserted Jordan chain. The proof leaves all other permitted derivative coefficients arbitrary. It does not imply $A_n^3=0$ for a general pressure-dependent closure. $\square$

# 3. Unavoidable amplification on a finite window

The hypotheses are those of Section 2, including that the parallel symbol has real spectrum contained in $[-1,1]$. Assume

$$
0\le\chi\le\frac1{2(d+1)},\qquad
 c=1-(d+1)\chi,\qquad \ell=\frac3{d+1}.
$$

Then $1/2\le c\le1$ and $|h|\le(d+1)\chi\le1/2$. No other pressure derivative is bounded or prescribed.

For a unit vector $n\perp u$, let $B=A_n^*$ and introduce


$$
e_U=(0,uu^T),\quad e_n=(n,0),\quad e_N=(0,nn^T),
$$


$$
e_x=(u,0),\quad e_b=(0,(un^T+nu^T)/2).
$$


The first four displayed vectors are unit vectors and mutually orthogonal; $\|e_b\|=1/\sqrt2$. The structural identities are


$$
Be_x=e_b,\quad Be_U=c e_n+h e_b,\quad
 Be_n=e_N,\quad Be_N=3\chi e_n-\ell h e_b.
 \tag{D.1}
$$


They are identities in the full state space. The span of all five vectors need not be invariant because $Be_b$ is unrestricted.


Define


$$
M_{Q,n}(Z)=\sup_{|z|\le Z}\|e^{-izA_n}\|,\qquad Z\ge0.
$$


For a finite window this number is finite for every finite matrix, including a matrix with nonreal eigenvalues. The lower-bound argument needs the causal parallel constraint on $h$; it does not assume diagonalizability in the perpendicular direction.

**Theorem F1.** Under the above assumptions, putting $a=\sqrt{1+h^2}$,


$$
M_{Q,n}(Z)\ \ge\
 \frac{c Z^2}{2a+(3\chi a+\ell c|h|)Z^2}.
 \tag{F1}
$$


Also $M_{Q,n}(Z)\ge1$. In particular,


$$
M_{Q,n}(Z)\ge
 \frac{Z^2}{8+18\chi Z^2}
 \ge \frac1{26}\min\{Z^2,\chi^{-1}\},
 \tag{F2}
$$


where at $\chi=0$ the last minimum means $Z^2$. Consequently


$$
M_{Q,n}(Z)\ge\frac1{27}
       \bigl(1+\min\{Z^2,\chi^{-1}\}\bigr).
 \tag{F3}
$$


**Proof.** Set


$$
Y=e_U-h e_x,\qquad
 Z_0=c e_N-3\chi e_U+\ell h e_x.
$$


Equation (D.1) gives $BY=ce_n$ and $BZ_0=0$. Let $F(z)=e^{-izB}$, $g(z)=F(z)Y$, and $v(z)=F(z)e_x$. Then


$$
g''(z)=-c F(z)e_N
       =-Z_0-3\chi F(z)e_U+\ell h F(z)e_x.
$$


Since $Fe_U=g+hv$ and $\ell-3\chi=\ell c$,


$$
g''+3\chi g=\ell c h v-Z_0.
 \tag{F4}
$$


Take the scalar $e_N$ component, $y(z)=\langle e_N,g(z)\rangle$. It satisfies $y(0)=y'(0)=0$, and $\langle e_N,Z_0\rangle=c$. Double integration therefore gives


$$
y(z)=-\frac{c z^2}{2}
       -3\chi\int_0^z(z-s)y(s)\,ds
       +\ell c h\int_0^z(z-s)\langle e_N,v(s)\rangle\,ds.
 \tag{F5}
$$


For $0\le s\le Z$, $\|F(s)\|\le M_{Q,n}(Z)$ because adjoints and reversal of $z$ preserve the window supremum. Thus $|y(s)|\le aM$ and $|\langle e_N,v(s)\rangle|\le M$. Evaluate (F5) at $Z$, use the triangle inequality, and rearrange:


$$
\frac{c Z^2}{2}
 \le M\left[a+\frac{(3\chi a+\ell c|h|)Z^2}{2}\right].
$$


This proves (F1). Since $a\le2$, $c\ge1/2$, and $\ell c|h|\le3\chi$, (F2) follows. Finally $\max\{1,s/26\}\ge(1+s)/27$ for $s\ge0$, proving (F3). No unproved control of $Be_b$, large derivatives, nonzero spectral gaps, or infinite-time average is used. At $\chi=0$ the stronger exact formula from the proof is $M\ge Z^2/2$.

**Operational consequence.** If the amplification is at most $M$ on the window, (F2) requires


$$
\chi\ge\frac1{18M}-\frac4{9Z^2},
$$


whenever the right-hand side is positive. This coarse finite-resolution bound complements the infinite-window value-error bound of [C26]. Constants are not asserted optimal.

# 4. An attaining family and the complete all-direction upper bound


Use the mixture considered in [GK26, C26] with $r=\chi$, $w=1-(d+2)r$, $g=w+r$,


$$
Q_r(m)=w\frac{m^{\otimes3}}{|m|^2}
               +r\operatorname{sym}(m\otimes I),
 \qquad 0 < r\le\frac1{d+2}.
$$


The same formulas make sense at $r=0$. At a fixed flux axis, for any unit $n$,


$$
A_n=\begin{pmatrix}0&C_n\\R_n&0\end{pmatrix},\quad C_nS=Sn,
$$



$$
R_n v=w\{(n\cdot v)uu^T+\alpha[u(Vv)^T+(Vv)u^T]\}
       +r\{vn^T+nv^T+(n\cdot v)I\},
$$


where $\alpha=u\cdot n$, $V=I-uu^T$. Let $B_n=C_nR_n$. This subsection uses $B_n$ for the squared-speed matrix; it is not the adjoint $B$ in Section 3.

**Theorem F2.** For every $d\ge2$, every $0\le r\le1/(d+2)$, every unit $n$, and every real $z$,


$$
\|e^{-izA_n}\|\le1024(1+z^2).
 \tag{F6}
$$


For $r > 0$, the common symmetrizer proved in Appendix A also gives


$$
\sup_{n,|z|\le Z}\|e^{-izA_n}\|
 \le\min\left\{1024(1+Z^2),\frac1{\sqrt2 r}\right\}.
 \tag{F7}
$$


At $P=I/d$ and $0 < f < \binom{d+2}{3}^{-1}$, Appendix A gives one positive angular realization neighborhood for the entire mixture. Together with Theorem F1, this proves a matching finite-window order $1+\min\{Z^2,r^{-1}\}$ in the same locally positive, equivariant, causal closure class. The constant $1024$ is deliberately loose; optimizing it is not a new result.

### Proof: the useful plane bounds

Choose a unit $e$ perpendicular to $u$ so $n=\alpha u+\beta e$, $\beta\ge0$; at a parallel direction any such $e$ works. Put


$$
x=w\alpha^2,\qquad s^2=x+r.
$$


For positive $r$, $0 < s\le1$. On the complement of $\operatorname{span}\{u,e\}$, $B_n=s^2I$. On the plane,


$$
B_P=\begin{pmatrix}
 s^2+2r\alpha^2&2\alpha\beta(w+r)\\
 2r\alpha\beta&s^2+2r\beta^2
 \end{pmatrix}.
$$


Its eigenvalues are


$$
\lambda_\pm=x+2r\pm\sqrt{r^2+4rx(1-\alpha^2)}.
$$


They obey


$$
\frac{s^2}{3}\le\lambda_-\le s^2,
 \qquad \lambda_+\le4s^2.
 \tag{F8}
$$


For the lower inequality, replace the square root by $\sqrt{r^2+4rx}$ and square $(2x+5r)/3\ge\sqrt{r^2+4rx}$; the difference of the squared numerators is $4(x-2r)^2$. The upper inequality follows from $\sqrt{r^2+4rx}\le r+2\sqrt{rx}$ and $2\sqrt{rx}\le r+x$.

Let $P$ be the orthogonal plane projector and let $J=P(B_n-\lambda_-I)P$, extended by zero off the plane. Direct estimates give


$$
\|C_n\|\le1,\quad \|R_n\|\le4,\quad
 \|R_nu\|\le3s,\quad
 \|J\|\le8s,\quad \|R_nJ\|\le36s^2.
 \tag{F9}
$$


Here are details for the estimates that avoid a spurious $z^3$ or $z^4$ loss. The rank-one part of $R_n$ has norm at most $1+\sqrt2$, the isotropic part at most $r(2+\sqrt d)\le1$, giving $\|R_n\| < 4$. Also


$$
\|R_nu\|\le w|\alpha|+r(2+\sqrt d)\le s+2\sqrt r\le3s.
$$


Each diagonal entry of $J$ has magnitude at most $4s^2$; its upper-right entry is at most $4s$ and lower-left entry at most $2s^2$. The Frobenius estimate gives $\|J\| < 8s$. The $u$ column of $R_nJ$ has norm at most $4s^2(3s)+2s^2(4)\le20s^2$, and its $e$ column at most $(4s)(3s)+(4s^2)(4)\le28s^2$. Their squared sum proves $\|R_nJ\| < 36s^2$. This is the crucial extra factor $s$ after applying $R_n$.

### Proof: divided differences and the full exponential

For $z\ge0$ define


$$
h_z(t)=\cos(z\sqrt t),\quad
 f_z(t)=\frac{\sin(z\sqrt t)}{\sqrt t},\quad
 q_z(t)=\frac{\cos(z\sqrt t)-1}{t}.
$$


On $t\in[s^2/3,4s^2]$,


$$
|h_z|\le1,\quad
 |h_z'|\le\min\{z^2/2,\sqrt3 z/(2s)\},
$$


$$
|f_z|\le z,\quad
 |f_z'|\le\min\{z^3/6,3z/(2s^2)+3\sqrt3/(2s^3)\},
$$


$$
|q_z|\le z^2/2,\quad
 |q_z'|\le\min\{z^4/24,3\sqrt3 z/(2s^3)+18/s^4\}.
 \tag{F10}
$$


The low-$z$ bounds follow by differentiating the integral representations $f_z(t)=\int_0^z\cos(a\sqrt t)\,da$ and $q_z(t)=-\int_0^z(z-a)\cos(a\sqrt t)\,da$; the other bounds follow from their explicit derivatives. For any of these functions,


$$
h(B_n)=h(s^2)(I-P)+h(\lambda_-)P
               +h[\lambda_-,\lambda_+]J,
 \tag{F11}
$$


with the derivative interpreted when eigenvalues coincide. The mean-value bound on the divided difference applies because both eigenvalues are real and positive.

Using (F9)--(F11) and separating $sz\le1$ from $sz\ge1$ gives


$$
\|h_z(B_n)\|\le1+7z,
 \quad \|f_z(B_n)C_n\|\le z+33z^2,
$$


$$
\|R_nf_z(B_n)\|\le152z,
 \quad \|I+R_nq_z(B_n)C_n\|\le1+744z^2.
 \tag{F12}
$$


For transparency: the divided-difference contribution to $fC$ is at most $8s\min\{z^3/6,1.5z/s^2+2.599/s^3\}\le33z^2$; to $Rf$ it is at most the same minimum times $36s^2$, which is at most $148z$; to $RqC$ it is at most $36s^2\min\{z^4/24,2.599z/s^3+18/s^4\}\le742z^2$. The scalar parts give the remaining displayed terms.

The exponential is exactly


$$
e^{-izA_n}=\begin{pmatrix}
 h_z(B_n)&-i f_z(B_n)C_n\\
 -i R_nf_z(B_n)&I+R_nq_z(B_n)C_n
 \end{pmatrix}.
 \tag{F13}
$$


This follows from the absolutely convergent power series. Summing the four block norms yields $2+160z+777z^2\le1024(1+z^2)$. Negative $z$ gives the same estimates. At $r=0$ use matrix-exponential continuity, keeping $z,n$ fixed. The bound is uniform, so it includes the nilpotent perpendicular endpoint. Combining with the common-symmetrizer bound in Appendix A proves (F7).

# 5. Comparison with genuine collisionless transport


## 5.1. A fixed initialization family

Use normalized surface measure $\sigma$ on $S^{d-1}$, and define


$$
\Pi a=\left(\int\omega a\,d\sigma,
             \int\omega\omega^T a\,d\sigma\right).
$$


Its operator norm from angular $L^2$ to $\mathcal V_d$ is exactly $1/\sqrt d$. Indeed, the odd linear functions and even quadratic functions are orthogonal; the squared singular values are $1/d$ on vectors and scalar pressure and $2/[d(d+2)]$ on traceless pressure. The scalar energy is encoded as $\operatorname{tr}P$.

Take $0 < f < \binom{d+2}{3}^{-1}$, $m_0=fu$, $P_0=I/d$, and the strictly positive degree-three density of Appendix A realizing $Q_0(m)=m^{\otimes3}/|m|^2$. Its derivative as a map of the independent moments is the fixed linear lift


$$
\begin{split}
 L_0(v,S)(\omega)={}&\operatorname{tr}S+d v\cdot\omega
 +\frac{d(d+2)}2\left(S-\frac{\operatorname{tr}S}{d}I\right):\omega^{\otimes2}\\
 &+\frac{d(d+2)(d+4)}6 T_0'[v]:\omega^{\otimes3},
 \end{split}
 \tag{K1}
$$


where


$$
DQ_0[v]=\operatorname{sym}(v\otimes u\otimes u)
                      -2(u\cdot v)u^{\otimes3},
 \quad T_0'[v]=DQ_0[v]-\frac{\operatorname{sym}(v\otimes I)}{d+2}.
$$


The three-place $\operatorname{sym}$ has no factor of one third. In particular $\Pi L_0=\operatorname{Id}$ and its third moment is exactly $DQ_0[v]$.

The four angular harmonic degrees are orthogonal. Write $v=au+b$, $b\perp u$, and $S_0=S-(\operatorname{tr}S/d)I$. Then


$$
\|L_0(v,S)\|_{L^2}^2
 =\frac{d(d+1)(d+2)}6 a^2
 +\frac{d(d+2)(d+3)}2|b|^2
 +(\operatorname{tr}S)^2
 +\frac{d(d+2)}2\|S_0\|_F^2.
 \tag{K2}
$$


To check the cubic contribution, $\|DQ_0[v]\|_F^2=a^2+3|b|^2$, while the orthogonal trace component has norm squared $3|v|^2/(d+2)$. The $L^2$ norm of a harmonic cubic $T:\omega^{\otimes3}$ is $6\|T\|_F^2/[d(d+2)(d+4)]$. This gives (K2) and


$$
\|L_0\|=\sqrt{d(d+2)(d+3)/2},\quad
 B_d:=\|\Pi\|\|L_0\|=\sqrt{(d+2)(d+3)/2}.
 \tag{K3}
$$


For a Fourier mode with $z=t|k|$ and $n=k/|k|$, free transport has the exact moment map


$$
T_{0,n}(z)=\Pi e^{-iz\omega\cdot n}L_0,
 \quad T_{0,n}(0)=I,\quad \|T_{0,n}(z)\|\le B_d.
 \tag{K4}
$$


This is a real physical initialization: if $I_0$ is the positive base density, then


$$
I_\delta(x,\omega)=I_0(\omega)
       +\delta\operatorname{Re}[e^{ik\cdot x}L_0W(\omega)]
$$


is smooth and strictly positive for sufficiently small $\delta$, uniformly in $k$ and in every unit complex $W$. This follows from finite-dimensionality of the lift and the positive base margin. Exact free transport preserves positivity and the angular/spatial amplitude bound. The initial first, second, and third moments agree with the rank-one initialization through first order in $\delta$. The finite linear family is not asserted to satisfy the nonlinear rank-one relation at order $\delta^2$.

**Theorem K1 (fixed physical initialization family versus all candidate closures).** Let $Q$ satisfy the structural and parallel-causality hypotheses of Sections 2--3 at $(m_0,P_0)=(fu,I/d)$, with $0\le\chi\le1/[2(d+1)]$. Set


$$
D_Q(Z)=\sup_{|n|=1,|z|\le Z}
          \|e^{-izA_n(Q)}-T_{0,n}(z)\|.
$$


For each perpendicular $n$ and its associated $h$,


$$
D_Q(Z)\ge
 \left[\frac{cZ^2}{2\sqrt{1+h^2}+
 (3\chi\sqrt{1+h^2}+\ell c|h|)Z^2}-B_d\right]_+.
 \tag{K5}
$$


In particular, for every sequence of admissible candidates with $\chi\to0$ and a fixed $Z$,


$$
\liminf D_Q(Z)\ge[Z^2/2-B_d]_+.
 \tag{K6}
$$


Thus for every $Z > \sqrt{2B_d}$ the discrepancy cannot tend to zero, however the pressure derivative varies with $\chi$. The initialization operator $L_0$, its whole unit-input preparation family, and its norm bound are independent of that derivative and of $\chi$. The direction and unit input witnessing the operator supremum may depend on the candidate closure. No single preselected witness vector is asserted to work for every candidate.

**Proof.** The reverse triangle inequality gives $D_Q(Z)\ge\sup\|e^{-izA_n}\|-B_d$. Apply F1 and $h=O(\chi)$. The complex operator witnesses correspond to real conjugate Fourier perturbations, so the estimate is not based on unphysical complex intensities. A nonlinear closed PDE error is not inferred.

## 5.2. The mixture with its own matched third-moment first jet

For the mixture define $L_r$ by (K1), replacing $T_0'$ by $wT_0'$. Use the corresponding positive base density $I_r$; the same strict positive neighborhood works uniformly in $0\le r\le1/(d+2)$ by the realization formula in Appendix A. Then


$$
\Pi L_r=I,\quad\|L_r\|\le\|L_0\|,
 \quad \Pi(\omega\cdot n)L_r=A_n(r).
 \tag{K7}
$$


Its third moment is exactly $DQ_r[v]$. Thus the exact kinetic map


$$
T_{r,n}(z)=\Pi e^{-iz\omega\cdot n}L_r
$$


and the closed map agree at $z=0$ and in their first derivative. Here the experiment depends on $r$, but its physical positivity and all norm bounds are uniform. This is an additional result, not a substitution for the candidate-independent initialization family in Section 5.1.

**Theorem K2 (sharp finite-window error of the mixture).** For each fixed $d\ge2$, there are positive finite constants $a_d^{\rm err},C_d^{\rm err}$ such that for every $0\le r\le1/[2(d+1)]$ and every $Z\ge0$,


$$
a_d^{\rm err}\min\{Z^2,r^{-1}\}\le
 \sup_{|n|=1,|z|\le Z}
       \|e^{-izA_n(r)}-T_{r,n}(z)\|
 \le C_d^{\rm err}\min\{Z^2,r^{-1}\}.
 \tag{K8}
$$


At $r=0$ the minimum means $Z^2$. One possible lower constant is $a_d^{\rm err}=1/(16\pi^2B_d)$; no sharp constant is claimed.

One may take the explicit upper constant $C_d^{\rm err}=2048+B_d$; the small-window Taylor constant appearing below is smaller than this number.

### Small-window lower bound with a single pressure input

Take $n\perp u$ and $W=(0,nn^T)$, of unit state norm. Its lift is independent of $r$:


$$
L_rW(\omega)=\frac d2[(d+2)(\omega\cdot n)^2-1].
 \tag{K9}
$$


The closed $uu$ pressure output is exactly


$$
p_{\rm cl}(z)=\frac{g}{3r}\{
                  \cos(\sqrt{3r}\,z)-1\},\quad g=1-(d+1)r,
 \tag{K10}
$$


with continuous value $-z^2/2$ at $r=0$. The exact kinetic output is


$$
p_{\rm kin}(z)=\int(\omega\cdot u)^2
 e^{-iz\omega\cdot n}L_rW(\omega)\,d\sigma.
$$


It is real and even, has value zero at zero, and


$$
p_{\rm kin}''(0)=
 -\frac{d+1}{(d+2)(d+4)}=:-a.
 \tag{K11}
$$


The coefficient follows from the sphere moments
$\int x^2y^2\,d\sigma=1/[d(d+2)]$ and
$\int x^2y^4\,d\sigma=3/[d(d+2)(d+4)]$, for orthogonal unit coordinates $x,y$.

The fourth-order remainder in $p_{\rm kin}$ is at most $z^4/96$. Indeed,


$$
\int x^2y^4|L_rW|\,d\sigma
 \le\frac12\left\{
 \frac{15}{(d+4)(d+6)}+
 \frac3{(d+2)(d+4)}\right\}\le\frac14.
$$


The corresponding closed remainder is at most $rz^4/8\le z^4/48$. Since $g\ge1/2$ and $a\le1/8$, for $0 < |z|\le1$,


$$
|p_{\rm cl}(z)-p_{\rm kin}(z)|
 \ge\frac{3z^2}{16}-\frac{z^4}{32}
 \ge\frac{z^2}{8}.
 \tag{K12}
$$


This is an explicit genuine-transport discrepancy despite matching the entire initial third-moment first jet; it identifies a missing fourth-moment response. It is not a consequence of unequal initial low moments.

### Remaining scales and upper bound

From (K10), maximizing over $0\le z\le Z$ and using $1-\cos t\ge2t^2/\pi^2$ on $[0,\pi]$,


$$
\sup_{0\le z\le Z}|p_{\rm cl}(z)|
 \ge\frac1{\pi^2}\min\{Z^2,r^{-1}\}.
$$


The exact kinetic term is bounded by $B_d$. If the minimum is at least $2\pi^2B_d$, this gives error at least the minimum divided by $2\pi^2$. Otherwise, for $Z\ge1$, monotonicity of the error window and (K12) at $z=1$ give $1/8$, which is at least the minimum divided by $16\pi^2B_d$. For $Z\le1$, use (K12) directly. This proves the stated lower constant.

For $|z|\le1$, use (K7) and a second-order Taylor remainder. Since $\|A_n\|\le4$, the closed second derivative has norm at most $16e^4$ on this interval; the exact kinetic second derivative has norm at most $B_d$. Thus the error is at most $(16e^4+B_d)z^2/2$. For $Z\ge1$, use F7 and the kinetic bound to obtain at most $(2048+B_d)\min\{Z^2,r^{-1}\}$. This proves (K8).

# 6. Crossing beams give the closure defect a physical meaning

Let $d\ge3$, $q=d-1$, and let $u,n$ be perpendicular unit vectors. Fix $p > 0$, $0 < b < p$, $0 < a < 1$ and $k > 0$. For an arbitrary orthonormal frame $e_1,\ldots,e_q$ of $u^\perp$, define the positive angular measure

$$
\mu_e=\frac{p+b}{2}\delta_u+\frac{p-b}{2}\delta_{-u}
       +\frac p2\sum_{j=1}^q(\delta_{e_j}+\delta_{-e_j}).
 \tag{I.1}
$$

It consists of $2d$ crossing beams. Cancellation of each balanced pair gives, independently of the transverse frame,

$$
E=dp,\qquad m=bu,\qquad P=pI,\qquad Q=b u^{\otimes3}.
 \tag{I.2}
$$


Let $H_\tau=\exp(\tau\Delta_{S^{d-1}})$ be the spherical heat semigroup and put $\mu_{e,\tau}=H_\tau\mu_e$. For every $\tau > 0$ this is a smooth strictly positive density. The degree-$l$ harmonic multiplier is

$$
\lambda_l(\tau)=e^{-l(l+d-2)\tau}.
$$

The mass, isotropic second moment, and flux therefore become

$$
E_\tau=dp,\quad P_\tau=pI,\quad
 m_\tau=f_\tau u,\qquad f_\tau=b\lambda_1.
$$

The harmonic decomposition

$$
u^{\otimes3}=\operatorname{STF}(u^{\otimes3})
             +\frac{\operatorname{sym}(u\otimes I)}{d+2}
$$

gives the exact third moment

$$
Q_\tau=f_\tau\left[
 \frac{\lambda_3}{\lambda_1}u^{\otimes3}
 +\frac{1-\lambda_3/\lambda_1}{d+2}
                  \operatorname{sym}(u\otimes I)\right].
 \tag{I.3}
$$

Thus its value coefficient is precisely

$$
\chi_\tau=\frac{1-e^{-2(d+2)\tau}}{d+2}\sim2\tau.
 \tag{I.4}
$$

For a single smoothed unit beam centered at $v$, its mean squared chordal width is

$$
\mathbb E|\Omega-v|^2=2(1-\lambda_1)
                   \sim2(d-1)\tau.
$$

The finite-window theorem therefore applies to a physically specified small-angular-width family. For sufficiently small $\tau$, any local closure satisfying the structural and parallel-causality hypotheses of Theorem F1 and matching these third-moment values has necessary gain of order at least $1+\min\{Z^2,\tau^{-1}\}$. The onset scale is $Z\asymp\tau^{-1/2}$, or the reciprocal angular width. This is an application of the finite-window theorem, not a separate new amplification mechanism.

The imbalance $b$ is fixed in this family, so $f_\tau$ decreases as the beams broaden. Holding instead a smoothed flux $f > 0$ fixed would require the initial imbalance $f/\lambda_1$, and positivity would require $f < p\lambda_1$. We do not take $\tau\to\infty$ at fixed $p,f > 0$ under that alternative parametrization.

## 6.1. A specified prediction experiment

Modulate every angular component by the same positive spatial field:

$$
A(x)=1+a\cos(k n\cdot x),\qquad
 I_{e,\tau}(x,\omega,0)=A(x)\mu_{e,\tau}(\omega).
 \tag{I.5}
$$

The full initial spatial fields $E,m,P,Q$ are the same for every transverse frame. Their collisionless evolution is exactly

$$
I_{e,\tau}(x,\omega,t)=A(x-t\omega)\mu_{e,\tau}(\omega).
$$

The target is the scalar $P_{nn}(0,t)$. All parameters, the heat width, the modulation, and the initial fields through $Q$ are supplied to the predictor. Only the transverse frame is hidden. This is a restricted physical prior, not all possible angular densities.

A deterministic predictor based only on those supplied data has the same output for every member of the family. Adding internal memory initialized as a deterministic function of the same data does not change that fact. The claim does not cover a measured past history, an external angular oracle, supplied higher moments, or hidden initial variables correlated with the true frame. A randomized predictor cannot improve the worst-case expected absolute error: replacing its output by its conditional mean only decreases absolute-loss risk by convexity.

## 6.2. Exact simplex reduction

Put $z=kt$, and define on $0\le x\le1$

$$
h_z(x)=x\cos(z\sqrt x),\qquad
 F_{\tau,z}(x)=\left(H_\tau[\mu^2\cos(z\mu)]\right)(\mu=\sqrt x).
 \tag{I.6}
$$

The functions are analytic at zero. Set $x_j=(n\cdot e_j)^2$. Then $x_j\ge0$ and $\sum_jx_j=1$. Conversely, every point of this simplex occurs: the vector $(\sqrt{x_1},\ldots,\sqrt{x_q})$ is a unit vector, and an orthogonal transformation of $u^\perp$ can give it as the coordinates of $n$ in a frame.

The target kernel is even. The longitudinal imbalance has zero integral against it. Self-adjointness of heat smoothing and (I.1) give

$$
P_{nn}(0,t)=p+ap\left[F_{\tau,z}(0)+
                              \sum_{j=1}^qF_{\tau,z}(x_j)\right].
 \tag{I.7}
$$

The base-state $p$ is the unchanged isotropic pressure. The term $F(0)$ comes from the total longitudinal mass $p$; after smoothing it must not be omitted.

# 7. A complete shape argument for the smoothed transport kernel

For an even zonal function, the change of variables $x=\mu^2$ turns the spherical heat generator into

$$
L_d=4x(1-x)\partial_x^2+(2-2dx)\partial_x.
 \tag{S.1}
$$

Repeated differentiation yields the polynomial identity

$$
\partial_x^jL_d=L_{d,j}\partial_x^j-c_{d,j}\partial_x^j,
$$


$$
L_{d,j}=4x(1-x)\partial_x^2+
                  [4j+2-(8j+2d)x]\partial_x,
 \quad c_{d,j}=2j(2j+d-2).
 \tag{S.2}
$$


## 7.1. Positivity and differentiation of the Jacobi semigroup

We give a polynomial construction sufficient for every use below. The operator $L_{d,j}$ preserves each finite-dimensional space of polynomials of degree at most $N$. Exponentiating its matrix there gives consistent polynomial evolution operators. Their generator has nonnegative diffusion coefficient, and its drift is strictly inward at both endpoints: $4j+2 > 0$ at zero and $2-4j-2d < 0$ at one. The maximum principle therefore applies on the closed interval without a Dirichlet boundary condition. At an interior minimum the first derivative vanishes and the second derivative is nonnegative. At a minimum at zero the right derivative is nonnegative; at a minimum at one the left derivative is nonpositive. The inward drift gives the same sign at these endpoints. Adding a strictly positive time-growing constant excludes a first negative minimum, and then letting that constant tend to zero proves positivity preservation. Applying the same argument to constants minus a polynomial proves supremum-norm contraction.

The operators preserve constants and extend uniquely by polynomial density to positive contraction operators $T_{d,j,\tau}$ on $C([0,1])$. The semigroup property and strong continuity follow first on polynomials and then by contraction and density. This is the Jacobi Markov semigroup with parameters $j+1/2$ and $j+(d-1)/2$, with time factor four. The construction specifies its natural endpoint behavior.

For polynomials, (S.2) and uniqueness of the finite-dimensional differential equation give

$$
\partial_x^jH_\tau f
 =e^{-c_{d,j}\tau}T_{d,j,\tau}f^{(j)}.
 \tag{S.3}
$$

For $h_z$, its power series and every differentiated series converge uniformly on $[0,1]$. Approximation in $C^j$, positivity and contraction extend (S.3) to this analytic function. Uniform convergence of all derivatives up to order $j$, together with the fundamental theorem of calculus, justifies differentiation of the limit. Thus

$$
F_{\tau,z}^{(j)}=e^{-c_{d,j}\tau}
                         T_{d,j,\tau}h_z^{(j)}.
 \tag{S.4}
$$


## 7.2. Strict concavity and all higher derivative signs

Assume $0 < z\le\pi/2$ and write

$$
B(z)=3\frac{\sin z}{z}+\cos z.
$$

Direct differentiation gives, with $y=z\sqrt x$,

$$
h_z''(x)=-\frac{z^2}{4}
                     \left(3\frac{\sin y}{y}+\cos y\right).
$$

Both sinc and cosine decrease on $[0,\pi/2]$, with the continuous value at zero understood. Hence

$$
-z^2\le h_z''(x)\le-z^2B(z)/4 < 0.
$$

Applying (S.4) and writing $\lambda_4=e^{-4(d+2)\tau}$ yields

$$
-\lambda_4z^2\le F''(x)
               \le-\lambda_4z^2B(z)/4 < 0.
 \tag{S.5}
$$


We will also need strict signs of higher derivatives. For every integer $j\ge2$,

$$
h_z^{(j)}(x)=\sum_{k\ge j-1}
       \frac{(-1)^kz^{2k}(k+1)!}{(k+1-j)!(2k)!}
                 x^{k+1-j}.
 \tag{S.6}
$$

The ratio of the next absolute term to the current one, when $x > 0$, is

$$
\frac{z^2x(k+2)}{(k+2-j)(2k+2)(2k+1)}
 \le\frac{z^2(j+1)}{2j(2j-1)}
 \le\frac{z^2}{4}\le\frac{\pi^2}{16} < 1.
 \tag{S.7}
$$

The first inequality follows because each factor in the denominator increases with $k$ and $(k+2)/(k+2-j)$ decreases. The first term has sign $(-1)^{j-1}$ and nonzero magnitude independent of $x$. The alternating-series bound therefore proves that sign strictly on the whole interval, including $x=0$. Equation (S.4) preserves this strict uniform sign for every finite $\tau$. In particular $F^{(4)} < 0$.

For later uniform estimates,

$$
0\le4-B(z)\le z^2.
 \tag{S.8}
$$

Indeed, $1-\sin z/z\le z^2/6$ and $1-\cos z\le z^2/2$ give the upper bound after multiplication by three and addition.

# 8. Exact risk from the common low-moment information

**Theorem I1 (complete target interval and minimax risk).** In the experiment of Section 6, for $d\ge3$, finite $\tau\ge0$ and $0 < z\le\pi/2$, the target's attainable set is exactly

$$
\left[p+ap\{F(1)+qF(0)\},\quad
       p+ap\{F(0)+qF(1/q)\}\right],
 \tag{I.8}
$$

where $F=F_{\tau,z}$. Under absolute loss, the exact minimax risk from the stated initial information is

$$
R_0(\tau,z)=\frac{ap}{2}
      [qF(1/q)-F(1)-(q-1)F(0)].
 \tag{I.9}
$$


**Proof.** Strict concavity and the simplex constraint give

$$
F(1)+(q-1)F(0)\le\sum_jF(x_j)\le qF(1/q).
$$

For the lower bound use $F(x)\ge(1-x)F(0)+xF(1)$ and sum; the upper bound is Jensen's inequality. A vertex of the simplex attains the lower endpoint and its barycenter attains the upper endpoint. The simplex is connected, and its continuous target map has interval image, so there are no gaps between the extrema. Section 6.2 realizes every simplex point by an actual beam frame. Every predictor sees the same supplied data at the two endpoint models, so its worst absolute error is at least half their separation. The midpoint of the displayed interval achieves that half-width over every compatible model. Convexity of absolute loss gives the same conclusion for randomized prediction in expected loss. $\square$

The midpoint is an optimal scalar rule for this specified prior and target. It is not claimed to define a causal, globally realizable moment PDE.

**Corollary I2 (uniform leading term).** With $\lambda_4=e^{-4(d+2)\tau}$,

$$
\frac{ap\lambda_4 z^2}{16}(1-1/q)B(z)
 \le R_0(\tau,z)\le
 \frac{ap\lambda_4 z^2}{4}(1-1/q).
 \tag{I.10}
$$

Consequently, if $C_0=ap\lambda_4z^2(1-1/q)/4$, then

$$
(1-z^2/4)C_0\le R_0\le C_0.
 \tag{I.11}
$$


**Proof.** If $-M\le F''\le-m < 0$, subtracting the corresponding quadratic functions and applying the preceding simplex argument bounds the Jensen gap in (I.9) between $m(1-1/q)/2$ and $M(1-1/q)/2$. Insert $m=\lambda_4z^2B(z)/4$ and $M=\lambda_4z^2$ from (S.5), then use (S.8). $\square$

At $\tau=0$ the exact formula simplifies to

$$
R_0(0,z)=\frac{ap}{2}
                  [\cos(z/\sqrt q)-\cos z].
$$

At every finite positive smoothing time the examples are smooth and strictly positive, and the risk remains positive for $z > 0$. Supplying exact initial $Q$ does not change the risk, because it is common to the whole family. At $z=0$ define the risk by continuity as zero.

# 9. One noisy fourth-moment sensor in three dimensions

Now set $d=3$, $q=2$, write $x=x_1$, $x_2=1-x$, and introduce

$$
r=x^2+(1-x)^2\in[1/2,1],\quad
 x(r)=\frac{1+\sqrt{2r-1}}2,
$$


$$
G_{\tau,z}(r)=F_{\tau,z}(x(r))+F_{\tau,z}(1-x(r)),
 \qquad \lambda_4=e^{-20\tau}.
 \tag{N.1}
$$

Here $r$ is a sensing parameter; it is unrelated to the mixture parameter used in Sections 4--5. The target is

$$
T(r)=p+ap[F(0)+G(r)].
$$


## 9.1. The sensor and the curvature that determines its worst noise interval

The normalized directional fourth moment is

$$
W(r)=\int(n\cdot\omega)^4\mu_{e,\tau}(d\omega)
     =p[3/5+\lambda_4(r-3/5)].
 \tag{N.2}
$$

To verify it, decompose the quartic into harmonics of degrees zero, two, and four. Its uniform value is $1/5$ per unit mass; the total mass is $3p$. The degree-two contribution is zero because the second moment is isotropic. The initial fourth moment is $pr$, and the remaining degree-four contribution is multiplied by $\lambda_4$. If the sensor is applied to the modulated field in (I.5), divide by the known $A(x)$; the noise below is specified after this normalization.

Although $x'(r)$ is singular at $r=1/2$, $G$ is smooth there. The even Taylor series of $F(1/2+s/2)+F(1/2-s/2)$ in $s$, with $s^2=2r-1$, proves the extension. For $r > 1/2$,

$$
G'(r)=\frac{F'((1+s)/2)-F'((1-s)/2)}{2s}
      =\frac12\operatorname{avg}_{[(1-s)/2,(1+s)/2]}F''.
 \tag{N.3}
$$

Therefore

$$
-\lambda_4z^2/2\le G'(r)
                     \le-\lambda_4z^2B(z)/8 < 0.
 \tag{N.4}
$$

The function $F''$ is strictly concave because $F^{(4)} < 0$. Its average on intervals symmetric about $1/2$ strictly decreases as their radius grows: differentiation of that average gives the endpoint average minus the interval average, divided by the radius, and strict concavity makes this difference negative. Hence $G'$ strictly decreases. At the center the Taylor series gives

$$
G'(1/2)=F''(1/2)/2,\qquad
 G''(1/2)=F^{(4)}(1/2)/24 < 0.
$$

Thus $G$ is strictly decreasing and strictly concave on the entire closed parameter interval. This curvature identifies the exact worst sensor interval.

## 9.2. Exact minimax formula with bounded adversarial noise

Supply a scalar reading

$$
Y=W(r)+\xi,\qquad |\xi|\le\eta,
$$

with no probability model for the noise. The worst loss is taken over both the frame parameter and the allowed noise. For a feasible reading $y$, its compatible parameter set is the nonempty closed interval

$$
J_y=[1/2,1]\cap\{r:|p[3/5+\lambda_4(r-3/5)]-y|\le\eta\}.
$$

Define

$$
L_\eta=\min\{1/2,2\eta/(p\lambda_4)\},\qquad
 r_\eta=1-L_\eta.
$$


**Theorem N1 (exact noisy fourth-moment risk).** For every finite $\tau\ge0$, $\eta\ge0$, and $0 < z\le\pi/2$, the exact global minimax risk is

$$
R_\eta(\tau,z)=\frac{ap}{2}[G(r_\eta)-G(1)].
 \tag{N.5}
$$

Conditional on a feasible reading, the midpoint of $T(J_y)$ is an optimal estimator.

**Proof.** Conditional on $y$, both endpoint parameters of $J_y$ are compatible with the same reading, so every estimate incurs worst error at least half the target diameter. The midpoint attains it. Every compatible interval has length at most $L_\eta$. If $2\eta/(p\lambda_4)\le1/2$, the reading $y=W(1)-\eta$ gives exactly $[1-L_\eta,1]$. In the saturation case $\eta\ge p\lambda_4/4$, the midpoint of $W(1/2)$ and $W(1)$ makes the entire interval compatible. For a decreasing concave $G$, the drop $G(v)-G(v+L)$ increases with $v$, since its derivative is $G'(v)-G'(v+L)\ge0$. Its drop also increases with interval length. The largest compatible target diameter is therefore attained at the upper endpoint $r=1$ with the stated length. This proves (N.5). $\square$

**Corollary N2 (sharp sensor-noise and angular-width law).**

$$
\frac{az^2B(z)}8\min\{\eta,p\lambda_4/4\}
 \le R_\eta\le
 \frac{az^2}2\min\{\eta,p\lambda_4/4\}.
 \tag{N.6}
$$

Equivalently, for $C_\eta=(az^2/2)\min\{\eta,p e^{-20\tau}/4\}$,

$$
(1-z^2/4)C_\eta\le R_\eta\le C_\eta.
 \tag{N.7}
$$

These are uniform inequalities, including arbitrarily small positive $\lambda_4$ and arbitrary $\eta$. When $C_\eta > 0$, the relative error from the displayed leading term is at most $z^2/4$. When $C_\eta=0$, the exact risk is zero and no relative division is used.

**Proof.** Integrate the derivative bounds (N.4) on $[r_\eta,1]$ and multiply by $ap/2$. Since $\lambda_4L_\eta=\min\{\lambda_4/2,2\eta/p\}$, the resulting constants are exactly (N.6). Equation (S.8) gives (N.7). $\square$

At zero noise the affine sensor is injective and the scalar target is recovered exactly. At $\eta\ge p\lambda_4/4$, (N.5) equals the risk without the sensor. At $z=0$ the target is the common initial pressure $p(1+a)$ and the risk is zero. As $\tau\to\infty$ with the original imbalance $b$ fixed, all models converge to the same uniform angular density and the risk tends to zero; no formula dividing by $\lambda_4$ is evaluated at infinity. This theorem predicts one specified pressure component at one specified wave number and time. It does not recover an arbitrary angular field from one scalar moment.

# 10. Recovering the full transverse frame in three dimensions

Fix an orthonormal basis $(v,w)$ of $u^\perp$. The unordered unsigned transverse frame is a rotation by $\theta$ modulo $\pi/2$. Direct calculation for the two transverse axes gives

$$
M_4(v,v,v,v)=p(3+\cos4\theta)/4,
 \quad M_4(v,v,v,w)=p\sin4\theta/4
$$

before smoothing. The isotropic second moment removes degree-two terms in the quartic harmonic decomposition. Thus after smoothing,

$$
M_4(v,v,v,v)=p[3/5+\lambda_4(3/20+\cos4\theta/4)],
$$


$$
M_4(v,v,v,w)=p\lambda_4\sin4\theta/4.
 \tag{N.8}
$$

For the mixed quartic, its lower-degree trace term is proportional to the cross second moment and vanishes, so only the degree-four multiplier remains. At every finite $\tau$, the two readings therefore recover $(\cos4\theta,\sin4\theta)$ and hence the frame up to its irrelevant signed permutations. The stated prior then determines the entire initial angular density and its exact characteristic transport.

Two continuous scalar probes are minimal for global recovery of this circle-valued prior. A continuous injective map from the circle to $\mathbb R$ would be a homeomorphism onto a nondegenerate compact interval. Removing a point whose image lies in the interval interior disconnects that interval, whereas the circle with one point removed remains connected, a contradiction. This is a topological statement for continuous probes, not a bit-complexity claim. It does not contradict the single-sensor result: one fourth moment determines the particular scalar target through $r$, whereas the second component resolves the full frame.

# 11. Exact threshold for successive even-moment sensing

For general $d\ge3$, keep one specified propagation direction $n$ and let $q=d-1$. The relevant unknown is the multiset $\{x_1,\ldots,x_q\}$ of squared frame coordinates, not the entire transverse orientation. Consider the convention of successively supplying normalized even directional moments $M_{2j}(n)$ for $j=2,3,\ldots$ in addition to the observations already stated.

**Theorem I3 (prefix threshold in the specified sensing convention).** At every finite $\tau$, the $q-1$ additional moments of orders $4,6,\ldots,2q$ determine the target for every $z$. For each fixed $0 < z\le\pi/2$, the prefix ending at order $2(q-1)$ is insufficient at every multiset of distinct strictly positive coordinates: arbitrarily close compatible multisets have different target values.

**Proof of sufficiency.** Write $s_j=\sum_i x_i^j$, with $s_0=q$ and $s_1=1$ known. The polynomial $H_\tau x^j$ has degree $j$ and leading coefficient $\lambda_{2j}$. This follows directly from the triangular generator (S.1), whose degree-$j$ diagonal coefficient is $-2j(2j+d-2)$. The observed moment is

$$
M_{2j}(n)=p\left[(H_\tau x^j)(0)
                   +\sum_{i=1}^q(H_\tau x^j)(x_i)\right].
$$

The longitudinal contribution at zero is known. Subtracting it and the lower power-sum terms leaves $p\lambda_{2j}s_j$. Its coefficient is nonzero for finite $\tau$, so the supplied moments recursively determine $s_2,\ldots,s_q$. Newton's identities,

$$
j e_j=\sum_{i=1}^j(-1)^{i-1}e_{j-i}s_i,\qquad e_0=1,
$$

recover the elementary symmetric coefficients and the monic polynomial with roots $x_i$. This works with repeated or zero roots as well. The root multiset determines $\sum_iF_{\tau,z}(x_i)$ for every $z$, proving sufficiency.

**Proof of necessity for a shorter prefix.** Start with $q$ distinct positive coordinates summing to one, and form $P_0(X)=\prod_i(X-x_i)$. Vary only its constant coefficient: $P_t(X)=P_0(X)+t$. For sufficiently small $t$, the implicit function theorem gives $q$ distinct real positive root branches $x_i(t)$; continuity keeps them in $(0,1)$. The coefficient of $X^{q-1}$ is unchanged, so their sum remains one. Newton's identities show that $s_1,\ldots,s_{q-1}$ are unchanged, and therefore every even observation through order $2(q-1)$ is unchanged. The lower moments through $Q$ were already common to the full prior.

Differentiating the roots gives $x_i'(t)=-1/P_t'(x_i(t))$. Hence

$$
\frac d{dt}\sum_iF(x_i(t))
 =-\sum_i\frac{F'(x_i(t))}{\prod_{l\ne i}(x_i(t)-x_l(t))}
 =-[x_1(t),\ldots,x_q(t)]F'.
$$

For distinct real nodes the divided-difference mean-value identity gives

$$
[x_1,\ldots,x_q]F'=\frac{F^{(q)}(\xi)}{(q-1)!}
$$

for some intermediate $\xi$. It follows by subtracting the interpolation polynomial from $F'$ and repeatedly applying Rolle's theorem. Section 7 proves that $F^{(q)}$ has the strict sign $(-1)^{q-1}$. The displayed derivative thus has strict sign $(-1)^q$ and is nonzero. Two arbitrarily close parameters give different targets with identical supplied prefix data. Every root vector is realized by an actual frame as in Section 6.2. This proves necessity. $\square$

This is a threshold for the specified successive even-moment convention. It is not a lower bound for arbitrary sensor functions: a sensor that measures the target's own angular kernel would encode that particular target directly. Polynomial reconstruction and divided-difference identities are classical tools.

# 12. Scope and implications for model design

The finite-window theorem separates three questions that can otherwise be conflated. A closure can reproduce a third-moment value; its principal family can have causal real speeds; and its prediction from low-moment information can still have a large finite-time discrepancy. Heat-smoothed crossing beams connect the value condition to a physical angular-resolution parameter. The window $Z=TK$ shows where amplification has to appear at finite observation time and finite spatial resolution. This conclusion is uniform over arbitrary pressure feedback within the stated equivariant class.

The information result imposes a different limitation. Exact initial fields through $Q$ do not identify the transverse frame of the specified crossing-beam prior, and this ambiguity has the exact risk (I.9). A fourth-moment sensor removes the scalar ambiguity with the complete noisy risk (N.5). Two fourth components recover the entire transverse frame in three dimensions. These facts quantify which additional information changes the prediction problem, rather than declaring all moment reductions impossible.

The results do not construct a globally realizable nonlinear radiation solver. They do not prove nonlinear closed-PDE convergence or instability of the kinetic equation. The frame prior is finite dimensional and explicitly supplied; its exact scalar minimax predictor is not a universal moment closure. Genuine observed histories, additional angular measurements, special preparation classes [H22], and kinetic-assisted methods [F18] lie outside the negative information assertion when they provide information absent from this experiment. Existing moment closures and angular methods remain different choices with different accuracy and resource requirements.

The inherited companion [C26] retains its full directional Jordan results, exact nonlinear examples in their original scope, general pressure-feedback infinite-window bounds, the exact leading amplification constant for its specified mixture, and its axisymmetric-pressure extension. The present self-contained proofs use the subset needed for the finite-window and information conclusions; they do not change the earlier statements or claim their rediscovery.

# Appendix A. The attaining family: common energy, causality, and positive realization

The constructions and verifications in this appendix are inherited from [C26]. They are included with complete proofs to support the class membership used in Section 4.


Fix an integer $d \ge  2$, a unit vector $u$, and


$$
0 < \varepsilon\leq1,\qquad
r=\frac{\varepsilon}{d+2},\qquad
w=1-\varepsilon=1-(d+2)r,\qquad
g=w+r=1-(d+1)r.
$$


Thus $0 < r \le  1/(d+2)$, $w \ge  0$, $g \ge  r$, and $w+(d+2)r=1$. The letter $r$ denotes the regularization parameter; physical time remains $t$.

On $V_d = \mathbb R^d \oplus  \operatorname{Sym}_d$, use the original norm


$$
\|(v,S)\|^2=|v|^2+\|S\|_F^2.
$$


For $m \ne  0$, define the single rotation-covariant closure


$$
Q_\varepsilon(m,P)
 =w\frac{m^{\otimes3}}{|m|^2}
  +r\operatorname{sym}(m\otimes I).
 \tag{M.1}
$$


The $\operatorname{sym}$ notation is the sum of the three placements, with no factor $1/3$. This closure is independent of $P$; its tensor trace is exactly $m$. It changes the original flux derivative and the closure value. It does **not** preserve the free-streaming boundary when $\varepsilon > 0$, and therefore does not contradict a no-go theorem that imposes that boundary or retains the rank-one value.

Let $m=f u$ with $f > 0$. For a unit propagation vector $n$, set


$$
U=uu^T,\quad V=I-U,\quad \alpha=u\cdot n,
 \quad C_nS=Sn,
$$



$$
R_n^0v=(n\cdot v)U
       +\alpha\{u(Vv)^T+(Vv)u^T\},
$$



$$
R_n v=wR_n^0v
       +r\{vn^T+nv^T+(n\cdot v)I\},
 \qquad
 A_n(v,S)=(C_nS,R_n v).
 \tag{M.2}
$$


These are the actual derivatives of (M.1), on the trace-compatible state space. In particular $\operatorname{tr}(R_n v)=n\cdot v$.

## A.1. A common symmetrizer, valid in every direction

Define positive self-adjoint operators


$$
G=rU+gV,
$$



$$
M S=\frac12 S+\frac{w}{2r}VSV
                   -\frac g2(\operatorname{tr}S)I,
 \qquad H=\operatorname{diag}(G,M).
 \tag{M.3}
$$


The associated quadratic form is


$$
\mathcal H(v,S)
 =r(u\cdot v)^2+g|Vv|^2
  +\frac12\|S\|_F^2
  +\frac{w}{2r}\|VSV\|_F^2
  -\frac g2(\operatorname{tr}S)^2.
 \tag{M.4}
$$


**Proposition A.1 (a common uniformly positive symmetrizer).**

For every $d\ge 2$, every admissible $\varepsilon$, every unit $u$, and every vector $n$ (normalization is unnecessary for this assertion),


$$
H A_n=A_n^*H.
 \tag{M.5}
$$


Moreover,


$$
r\|W\|^2\leq\mathcal H(W)
                 \leq\frac{g}{2r}\|W\|^2
 \quad\text{for every }W\in V_d.
 \tag{M.6}
$$


In particular the entire directional family is symmetrizable by the **same** positive matrix at a given state; no separate directional feedbacks have been assembled into a fictitious closure.

### Proof of the symmetry identity

The Frobenius adjoint of $C_n$ is


$$
C_n^*z=\tfrac12(nz^T+zn^T).
$$


Put $y=Vv$ and $b=Vn$. Directly from (M.2),


$$
V R_n(v)V=r\{yb^T+by^T+(n\cdot v)V\},
 \qquad \operatorname{tr}(R_nv)=n\cdot v.
$$


Consequently,


$$
\begin{aligned}
 M R_nv
 =\frac12\big[&w\alpha(uy^T+yu^T)
          +r(vn^T+nv^T)\\
          &+w(yb^T+by^T)\big]
 =\tfrac12\{n(Gv)^T+(Gv)n^T\}
 =C_n^*Gv.
\end{aligned}
$$


The terms proportional to $n\cdot v$ cancel because $U+V=I$ and $r-g=-w$. This proves (M.5).

### Proof of the uniform positive bounds

Put $q=d-1$. Write uniquely


$$
S=aU+ub^T+bu^T+C,
 \quad b\perp u,\quad Cu=0,
 \quad c=\operatorname{tr}C,
 \quad C_0=C-(c/q)V.
$$


Then


$$
\|S\|_F^2=a^2+2|b|^2+\|C_0\|_F^2+c^2/q,
$$


and the pressure part of (M.4) equals


$$
\frac{r(q+2)}2a^2-gac
 +\frac{g(w+3r)}{2rq}c^2
 +|b|^2+\frac{g}{2r}\|C_0\|_F^2.
 \tag{M.7}
$$


On the orthonormal scalar coordinates $(a,c/\sqrt{q})$, the matrix is


$$
K=\frac12
 \begin{pmatrix}
 r(q+2)&-g\sqrt q\\
 -g\sqrt q&g(w+3r)/r
 \end{pmatrix}.
$$


For the lower bound, the first diagonal entry of $K-rI$ is $qr/2 > 0$, and


$$
\det(K-rI)=\frac{qrw}{2}\geq0.
 \tag{M.8}
$$


Thus $K-rI$ is positive semidefinite. For the upper bound, the second diagonal entry of $(g/(2r))I-K$ is $gq/2 > 0$, and


$$
\det\big((g/(2r))I-K\big)=\frac{gqw}{4r}\geq0.
 \tag{M.9}
$$


This matrix is also positive semidefinite. The shear block has eigenvalue $1/2$ in the Frobenius norm, and the transverse traceless block has eigenvalue $g/(2r)$; both lie between $r$ and $g/(2r)$, since $r\le 1/4$ and $g\ge r$. The argument also covers $d=2$, when the transverse traceless block is absent. Finally the eigenvalues of $G$ are $r$ and $g$, which satisfy the same two bounds. This proves (M.6). At $w=0$ the determinant equalities are allowed; $H$ itself remains positive definite. $\square$

For real $z$, (M.5) gives $(e^{-izA_n})^*H e^{-izA_n}=H$ by differentiation. Inserting the two bounds (M.6) yields

$$
\|e^{-izA_n}\|\le\frac{\sqrt g}{\sqrt2\,r}
                       \le\frac1{\sqrt2\,r}.
$$

This is the infinite-window upper bound used in (F7).

## A.2. Exact directional speeds and strict causality

Set $a=\alpha^2$. The squared-speed matrix is


$$
B_n=C_nR_n
 =w\{\alpha^2I+2\alpha u(n-\alpha u)^T\}
    +r(I+2nn^T).
 \tag{M.10}
$$


On the orthogonal complement of $\operatorname{span}\{u,n\}$ its eigenvalue is


$$
\mu_0=wa+r.
$$


On that plane (by continuity at the parallel directions), the other two eigenvalues are


$$
\mu_\pm(a)=wa+2r\pm
              \sqrt{r^2+4rwa(1-a)}.
 \tag{M.11}
$$


One way to verify this is to take an orthonormal frame $(u,e)$ with $n=\alpha u+\beta e$; the plane matrix is


$$
\begin{pmatrix}
 wa+r+2ra&2\alpha\beta(w+r)\\
 2r\alpha\beta&wa+r+2r(1-a)
 \end{pmatrix}.
 \tag{M.12}
$$


Its trace is $2wa+4r$, its two eigenvalues are (M.11), and


$$
\mu_+\mu_-=3r^2+w(w+4r)a^2 > 0.
 \tag{M.13}
$$


The matrix $B_n$ is self-adjoint in the positive $G$ inner product, either by (M.5) or directly from (M.12). Its positive spectrum therefore supplies complete eigenvectors even when eigenvalues coincide.

Since $B_n$ is invertible, $R_n$ is injective and


$$
\operatorname{Sym}_d=\operatorname{im}R_n\oplus\ker C_n.
$$


The full symbol has the speeds $\pm \sqrt{\mu_+}$, $\pm \sqrt{\mu_-}$, $\pm \sqrt{\mu_0}$ with the latter multiplicity $d-2$, and a semisimple zero eigenvalue of multiplicity $d(d-1)/2$. Coincidences at parallel/perpendicular directions do not impair semisimplicity. This is **strong hyperbolicity with a common symmetrizer**, not strict hyperbolicity.

The exact extrema over all directions are


$$
\Gamma_\pm
 =\frac{w+4r\pm\sqrt{(w+4r)(w+r)}}2,
 \qquad
 \min_n\lambda_{\min}(B_n)=\Gamma_-,\quad
 \max_n\lambda_{\max}(B_n)=\Gamma_+.
 \tag{M.14}
$$


For $w > 0$, differentiate (M.11). The minimizing/maximizing values of $a$ are


$$
a_\mp=\frac12\left(1\mp\sqrt{\frac{w+r}{w+4r}}\right).
$$


For $w=0$, (M.14) follows directly: the eigenvalues are $r$ and $3r$. The $\mu_0$ eigenvalue lies within these extrema because $\mu_-(0)=r$ and $\mu_+(1)=w+3r\ge w+r$.

In particular,


$$
\frac{3r}{4}\leq\Gamma_-\leq r,
 \qquad
 \Gamma_+ < w+4r=1-(d-2)r\leq1.
 \tag{M.15}
$$


For the lower estimate, use $\sqrt{(w+4r)(w+r)}\le w+(5/2)r$, whose squared difference is $(9/4)r^2$. The upper strict inequality follows from $g=w+r < w+4r$. Thus every nonzero speed is strictly below the physical unit speed for every $\varepsilon > 0$, including $d=2$. The positive squared-speed gap is uniform in direction.

## A.3. A common physically realizable state neighborhood


For completeness, let $\sigma$ be normalized surface measure on $S^{d-1}$. For any compatible tensors $(E,m,P,Q)$, set

$$
S_0=P-(E/d)I,\qquad T=Q-\operatorname{sym}(m\otimes I)/(d+2).
$$

Both tensors are trace-free. The density

$$
\begin{split}
 I_{E,m,P,Q}(\omega)={}&E+d\,m\cdot\omega+
 \frac{d(d+2)}2 S_0:\omega^{\otimes2}\\
 &+\frac{d(d+2)(d+4)}6 T:\omega^{\otimes3}
 \end{split}
 \tag{A.1}
$$

has exactly those four moments, although it need not be positive for an arbitrary tuple. To verify the claim, orthogonal invariance gives the second, fourth, and sixth moments of $\sigma$ as the sums over all index pairings divided respectively by $d$, $d(d+2)$, and $d(d+2)(d+4)$. The second moment follows by tracing $\int\omega\omega^T$. Contracting two indices in a pairing sum of order four or six multiplies the lower-order sum by $d+2$ or $d+4$, proving the stated constants. Odd moments vanish. Trace-freeness removes all contractions internal to $S_0$ or $T$. Two surviving pairings recover $S_0$ in the second moment; six recover $T$ in the third. The linear density term supplies $\operatorname{sym}(m\otimes I)/(d+2)$ to the third moment. This proves (A.1). Coefficient continuity on the compact sphere preserves a strictly positive minimum on nearby compatible tuples.

The finite-harmonic representation gives, at $P=I/d$, $m=f u$, $E=1$,


$$
I_\varepsilon(\omega)
 =1+f\{w p_d(u\cdot\omega)+\varepsilon d(u\cdot\omega)\},
$$


where $p_d(x)=d(d+2)[(d+4)x^3-3x]/6$ satisfies $|p_d(x)|\le C_d=\binom{d+2}{3}$ on $[-1,1]$. Its stationary points are $x=\pm1/\sqrt{d+4}$, where its absolute value is $d(d+2)/(3\sqrt{d+4})$; the endpoints have the larger value $C_d$. Since $C_d\ge d$, every $0 < f < C_d^{-1}$ gives the uniform bound


$$
I_\varepsilon(\omega)\geq1-fC_d > 0,
 \quad 0\leq\varepsilon\leq1.
 \tag{M.16}
$$


All coefficients in the finite-harmonic realizing density depend continuously on $(m,P,\varepsilon)$ near this base with $m\ne 0$. Compactness of $\varepsilon\in [0,1]$ and of the angular sphere therefore gives **one open state neighborhood independent of epsilon** where all moment tuples from (M.1) have strictly positive smooth angular realizations. For each fixed positive epsilon, (M.3) is a smooth common symmetrizer throughout that neighborhood, and its norm constants (M.6) do not depend on the state or the direction. The exact unregularized endpoint is physically realizable there too but lacks strong hyperbolicity.

This statement establishes state-neighborhood principal-symbol stability and moment realization. It does not claim that the pointwise realizing density solves the kinetic transport equation. No nonlinear solution-operator theorem is inferred from a finite symbol computation.

# Appendix B. A classical higher-moment comparison

The $P_3$ Galerkin method is classical and is not introduced as a new closure. It gives a useful comparison on the explicitly constructed preparation family, with a sharply different long-window behavior from the mixture. Positivity of arbitrary $P_N$ solutions is not assumed [MHB08].

Let $\mathsf P_3$ be the orthogonal projection onto all spherical polynomials of degree at most three, and let

$$
G_n=\mathsf P_3(\omega\cdot n)\mathsf P_3
$$

on that finite-dimensional angular space. It is self-adjoint and its spectrum lies in $[-1,1]$, since multiplication by $\omega\cdot n$ has norm at most one. The Galerkin evolution is unitary in angular $L^2$, and

$$
S_{r,n}(z)=\Pi e^{-izG_n}L_r
$$

has norm at most $B_d$ uniformly in $n,z,r$. It uses the same initialization and the same lower-moment output as Section 5.2.

The exact transport map and $S_r$ have equal Taylor coefficients through order two. Their coefficients of orders zero and one agree directly. For order two, the only possible difference is

$$
\Pi(\omega\cdot n)(I-\mathsf P_3)(\omega\cdot n)L_r.
$$

The middle factor is purely harmonic degree four, because $L_r$ has degree at most three. Multiplying it once more gives only harmonic degrees three and five, both annihilated by $\Pi$. The second-order difference is zero. Operator norms of the multiplication and compression are at most one, so exponential Taylor remainders give an $O_d(|z|^3)$ error near zero. At all times the error is at most $2B_d$ by the triangle inequality.

For a single real Fourier perturbation of the positive base density of Appendix A, this reconstruction can be made positive for all Fourier times. Its finite-dimensional $L^2$-to-$L^\infty$ bound and unitary angular evolution bound the perturbation uniformly; choosing its amplitude below the base density's positive margin suffices. This is a small-amplitude statement for the stated data, not positivity preservation for arbitrary $P_3$ inputs or a global nonlinear solver theorem. In three dimensions the extra angular variables are the seven independent harmonic cubic components. No minimality assertion over arbitrary nonlinear or history-dependent augmented models is made.

# References

[C26] *Causal rigidity and the unavoidable amplification cost of radiative moment closures: Arbitrary pressure feedback, an optimal inverse-defect rate, and a sharp multidirectional witness*. Companion research manuscript, 29 November 2026. The structural identities, common symmetrizer, positive moment realization and infinite-window conclusions reproduced here originate in that companion; the finite-window and exact transport-information conclusions are the subject of the present paper.

[GK26] N. Y. Gnedin and H. Katz. Second Order Closures for the Radiative Transfer Equation: Some Are Unstable. *The Open Journal of Astrophysics* **9** (2026). DOI: [10.33232/001c.168200](https://doi.org/10.33232/001c.168200). Author version: [arXiv:2603.22400v2](https://arxiv.org/html/2603.22400v2).

[FS11] M. Frank and B. Seibold. Optimal prediction for radiative transfer: A new perspective on moment closure. *Kinetic and Related Models* **4**(3) (2011), 717–733. DOI: [10.3934/krm.2011.4.717](https://doi.org/10.3934/krm.2011.4.717). Author version: [arXiv:0806.4707](https://arxiv.org/abs/0806.4707).

[H22] J. Huang, Y. Cheng, A. J. Christlieb and L. F. Roberts. Machine learning moment closure models for the radiative transfer equation I: directly learning a gradient based closure. *Journal of Computational Physics* **453** (2022), 110941. DOI: [10.1016/j.jcp.2022.110941](https://doi.org/10.1016/j.jcp.2022.110941). Author version: [arXiv:2105.05690v2](https://arxiv.org/html/2105.05690v2).

[H26IV] J. Huang. Machine learning moment closure models for the radiative transfer equation IV: enforcing symmetrizable hyperbolicity in two dimensions. Preprint (2026), [arXiv:2604.20143v1](https://arxiv.org/html/2604.20143v1). No journal publication is assumed here.

[LL20] R. Li and W. Li. 3D B2 Model for Radiative Transfer Equation. *International Journal of Numerical Analysis and Modeling* **17**(1) (2020), 118–150. [Official full text](https://www.math.ualberta.ca/ijnam/Volume-17-2020/No-1-20/2020-01-08.pdf).

[F18] F. Foucart. Monte Carlo closure for moment-based transport schemes in general relativistic radiation hydrodynamic simulations. *Monthly Notices of the Royal Astronomical Society* **475**(3) (2018), 4186–4207. DOI: [10.1093/mnras/sty108](https://doi.org/10.1093/mnras/sty108). Author version: [arXiv:1708.08452](https://arxiv.org/abs/1708.08452).

[MF25] D. Melon Fuksman, M. Flock, H. Klahr, G. Mattia and D. Muley. Multidimensional half-moment multigroup radiative transfer: Improving moment-based thermal models of circumstellar disks. *Astronomy & Astrophysics* **701** (2025), A97. DOI: [10.1051/0004-6361/202554994](https://doi.org/10.1051/0004-6361/202554994). Author version: [arXiv:2504.13999v2](https://arxiv.org/html/2504.13999v2).

[DGM20] W. Dahmen, F. Gruber and O. Mula. An Adaptive Nested Source Term Iteration for Radiative Transfer Equations. *Mathematics of Computation* **89** (2020), 1605–1646. DOI: [10.1090/mcom/3505](https://doi.org/10.1090/mcom/3505). Author version: [arXiv:1810.07035v2](https://arxiv.org/abs/1810.07035v2).

[MR77] C. A. Micchelli and T. J. Rivlin. A Survey of Optimal Recovery. In *Optimal Estimation in Approximation Theory* (1977), 1–54. DOI: [10.1007/978-1-4684-2388-4_1](https://doi.org/10.1007/978-1-4684-2388-4_1).

[OUQ13] H. Owhadi, C. Scovel, T. J. Sullivan, M. McKerns and M. Ortiz. Optimal Uncertainty Quantification. *SIAM Review* **55**(2) (2013), 271–345. DOI: [10.1137/10080782X](https://doi.org/10.1137/10080782X).

[TTRD93] L. N. Trefethen, A. E. Trefethen, S. C. Reddy and T. A. Driscoll. Hydrodynamic Stability Without Eigenvalues. *Science* **261**(5121) (1993), 578–584. DOI: [10.1126/science.261.5121.578](https://doi.org/10.1126/science.261.5121.578).

[MHB08] R. G. McClarren, J. P. Holloway and T. A. Brunner. On solutions to the Pn equations for thermal radiative transfer. *Journal of Computational Physics* **227**(5) (2008), 2864–2885. DOI: [10.1016/j.jcp.2007.11.027](https://doi.org/10.1016/j.jcp.2007.11.027).

The source comparison is limited to the material actually inspected. The full author texts of [GK26], [FS11], [H22] and [MF25], the official full text of [LL20], and the relevant portions of [DGM20] and [TTRD93] were available. For [F18], the publisher's indexed crossing-beam section and bibliographic record were inspected; a complete publisher PDF was not obtained. [MR77], [OUQ13] and [MHB08] are used only for background supported by their abstracts and metadata. No uninspected exact theorem is used as a premise of the proofs, and this comparison does not certify worldwide priority.
