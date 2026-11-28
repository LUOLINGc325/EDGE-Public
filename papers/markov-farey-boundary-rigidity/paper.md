# Sharp spectral boundary laws and singular realizability for thermodynamic Markov operators

## Abstract

Finite-state Markov generators with a stationary edge-affinity cap obey a thermodynamically compressed Farey polygon bound. Convex containment does not determine which boundary points can be eigenvalues, near eigenvalues, or correlation quotients. We establish an explicit smallest-singular-value bound at every open polygon edge whose endpoint orders exceed one, uniformly over all positive stationary distributions, including arbitrarily small stationary masses. At each fixed interior point its dependence on the affinity parameter is optimal in order. For four states, we determine the exact first-order spectral distance near the period-two endpoint of the first nontrivial short edge. The coefficient is attained by a uniform-stationary circulant family, and the lower bound follows from a sharp spectral tangent-cone theorem for all nonnegative four-dimensional contractions. Independently, we characterize every limit of stationary-square-root similarities by a positive common subinvariant vector and a nonzero nonnegative common invariant vector. An explicit two-scale reservoir construction proves sufficiency without increasing dimension. This gives two linear feasibility certificates for a fixed proposed operator, the joint closure for centered observables, and exact positive distances from an unrealizable contraction with a strictly contractive transient block. We also retain complete proofs of the qualitative Farey boundary classification and earlier explicit bounds. All results use the edge-affinity model and exact maximal escape normalization; no solution of the full inverse spectral problem or of the more general cycle-affinity model is claimed.

## 1. Model, normalization, and relation to prior work

We use row generators acting on observables. Let \(Q\in\mathbb R^{n\times n}\), \(n\ge3\), be irreducible, with \(Q_{ij}\ge0\) for \(i\ne j\), \(Q\mathbf1=0\), and stationary probability \(\pi>0\), \(\pi^TQ=0\). Fix \(0\lt \beta\lt 1\) and impose

\[
 |\pi_iQ_{ij}-\pi_jQ_{ji}|
 \le\beta(\pi_iQ_{ij}+\pi_jQ_{ji})\qquad(i\ne j).                 \tag{1.1}
\]

This is an upper bound, not a requirement that a present edge attain the cap. Every present edge has both directions, and its stationary log-flow ratio has absolute value at most \(2\operatorname{artanh}\beta\). Put \(\alpha=\max_i(-Q_{ii})>0\). Until a scaling statement is made, normalize **\(\alpha=1\) exactly**. Thus \(P=I+Q\) is stochastic and \(\min_iP_{ii}=0\). Let

\[
 D=\operatorname{diag}\pi,\qquad P^*=D^{-1}P^TD,
 \qquad S=\frac{P+P^*}{2}+\frac{P-P^*}{2\beta}.
\]

The edge inequality makes \(S\) nonnegative. It is stochastic, stationary for \(\pi\), and has the same diagonal as \(P\). Conversely every irreducible stochastic \(S\) with positive stationary \(\pi\) and \(\min_iS_{ii}=0\) yields (1.1) through

\[
 P=a_\beta S+b_\beta S^*,\qquad
 a_\beta=\frac{1+\beta}{2},\quad b_\beta=\frac{1-\beta}{2}.
\]

Indeed the stationary flows of \(P\) have sum equal to the sum of the two opposite \(S\)-flows, and difference equal to \(\beta\) times their difference. Irreducibility is equivalent here: a balanced nonnegative flow with positive vertex masses has no edges between distinct strongly connected components, so the support of \(S\) and its symmetrization are connected simultaneously. Define the canonical stationary-square-root operators

\[
 A=D^{1/2}SD^{-1/2},\qquad
 T=D^{1/2}PD^{-1/2}=L_\beta(A):=a_\beta A+b_\beta A^T,
 \qquad \phi_\beta(z)=\Re z+i\beta\Im z.                       \tag{1.2}
\]

Jensen's inequality and stationarity show \(\|A\|_2\le1\). For every complex vector \(x\),
\(x^*L_\beta(A)x=\phi_\beta(x^*Ax)\). All matrix norms without subscripts are Euclidean operator norms; \(\|M\|_{\max}=\max_{ij}|M_{ij}|\) is the entrywise maximum norm. Singular values and resolvents of \(T\) correspond to stationary \(L^2(\pi)\), not unweighted coordinates of \(P\).

Let \(\mathcal R_n\) be the roots of unity with primitive order at most \(n\), and \(K_n=\operatorname{conv}\mathcal R_n\). Let \(\Sigma_{n,\beta}\) be the union of the spectra of \(T\) over the normalized model. Write

\[
 \mathcal E=\phi_\beta^{-1}(\Sigma_{n,\beta}),\quad
 \mathcal N=\bigcup_A\phi_\beta^{-1}(W(L_\beta(A))),\quad
 \mathcal N_0=\bigcup_{A,\pi}\{
 \phi_\beta^{-1}(x^*L_\beta(A)x):\|x\|=1,(\sqrt{\pi})^T x=0\}.
\]

Closures fix \(n,\beta\). Generator spectral coordinates are \(\alpha(\kappa-1)\); a physical distance for \(P\) is multiplied by \(\alpha\) for \(Q\).

For real observables \(a,b\), define \(C_{ab}(t)=\langle a,e^{tQ}b\rangle_\pi\). Writing \(f=a+ib\) gives the correlation interpretation [1]

\[
 \frac{\langle f,Qf\rangle_\pi}{\|f\|_\pi^2}
 =\frac{\dot C_{aa}(0)+\dot C_{bb}(0)
       +i\,[\dot C_{ab}(0)-\dot C_{ba}(0)]}
 {C_{aa}(0)+C_{bb}(0)}.                                      \tag{1.3}
\]

This follows by expanding the complex inner product; its first argument is conjugated. The centered numerical range restricts both real observables to have zero stationary mean.

### 1.1. Prior work and precise scope of the additions

Xu, Kolchinsky, Delvenne and Ito [1] establish a universal edge-force ellipse and its interpretation through stationary numerical ranges and correlation derivatives. Their supplementary argument uses the Levinger reduction (1.2). We use that reduction as a known starting point. The general affine numerical-range identity for Levinger transformations and perturbation methods also have earlier matrix-analytic precedents [3].

Kolchinsky, Ohga and Ito [2, Theorems 4–5] obtain winding-resolved localization and a Farey convex outer bound using a cycle-mean-affinity cap, a weaker assumption than (1.1). We do not claim that convex localization as new. Our comparison concerns additional restrictions on realization, approximate eigenvectors, and the local sharp boundary under (1.1). In Section 7.1 an explicit four-state graph shows that the polygon in [2, Theorem 4] still contains an entire short Farey edge excluded by our singular-value theorem. This is a comparison with a stated bound, not an assertion that no further consequences can be developed from that paper.

Xu and Meng [7, Theorem 1 and Corollaries 1–3] give a geometric-mean kinetic refinement for a single Markov ring, including uniformity at nonreal ellipse saturation. Those saturation statements are prior results. Their main-text model is unicyclic; it does not state the multicyclic approximate-eigenvector bound, the four-state nonnegative-contraction tangent cone, or the fixed-operator compactification studied here. The main text and proof sketch were inspected; the separate supplemental arguments are not used.

Kirkland [4] studies spectra with a prescribed positive stationary distribution and limiting matrices with vanishing stationary coordinates. Classical stochastic spectral boundary theory and its realization problem are treated in [5,6]. Our compactification fixes the actual matrix in canonical stationary-square-root coordinates, allows the stationary distribution to vary, requires both common-vector conditions, and includes a sufficient dimension-preserving irreducible completion. It does not turn the general inverse eigenvalue problem into linear programming.

The quantitative additions below are an explicit stationary-mass-independent singular-value margin, its optimal order as \(\beta\downarrow0\), an exact four-state spectral endpoint coefficient, and exact operator-realizability distances. The qualitative exposed-face results are stated and proved in Appendix A to retain their full scope, including edges incident to 1. Section 5 supplies a full singular compactification rather than only a necessary subsequence structure. The literature comparison is limited to the sources and versions identified in the references; it is not a claim of exhaustive priority.

## 2. Cycle energy and Farey arithmetic

For any stationary stochastic \(S\), the flow \(F_{ij}=\pi_iS_{ij}\) is balanced: both its row and column sums equal \(\pi_i\). A finite nonnegative balanced flow decomposes into simple directed cycles, including loops. To see this constructively, start with a positive edge, continue through positive edges using balance, stop at a repeated vertex, and subtract the minimum flow on the resulting directed cycle. Each subtraction removes an edge and preserves balance. Thus, with positive weights \(\omega_C\),

\[
 \|f\|_\pi^2=\sum_C\omega_C\sum_{i\in C}|f_i|^2,
 \qquad
 \langle f,Sf\rangle_\pi
 =\sum_C\omega_C\sum_{i\in C}\overline{f_i}f_{\operatorname{next}_C(i)}. \tag{2.1}
\]

The cyclic shift on \(\ell\) vertices has an orthonormal Fourier basis with eigenvalues the \(\ell\)-th roots of unity. Each quotient is a convex combination of these roots, proving \(\mathcal E,\mathcal N,\mathcal N_0\subseteq K_n\). For a supporting direction \(\theta\), put \(h=\max_{w\in K_n}\Re(e^{-i\theta}w)\). Counting-measure orthonormal Fourier coordinates give the exact identity

\[
 h\|f\|_\pi^2-\Re(e^{-i\theta}\langle f,Sf\rangle_\pi)
 =\sum_C\omega_C\sum_{k=0}^{\ell_C-1}
 [h-\Re(e^{-i\theta}e^{2\pi i k/\ell_C})]|\widehat f_{C,k}|^2. \tag{2.2}
\]

All summands are nonnegative. If the face is an edge \([u,v]\), equality permits only the available \(u\)- and \(v\)-modes. A nonzero single-root restriction has constant modulus and satisfies \(f_{\operatorname{next}(i)}=u f_i\) or its \(v\) analogue.

Write adjacent roots as \(u=e^{2\pi i a/b}\), \(v=e^{2\pi i c/d}\) in circular Farey order, with reduced fractions. The elementary neighbor identities are

\[
 bc-ad=1,\quad \gcd(b,d)=1,\quad b+d>n,
 \quad h=\cos\frac\pi{bd}.                                  \tag{2.3}
\]

The orientation can be reversed by conjugation, with the corresponding determinant sign. When both orders exceed one, \(bd\ge b+d>n\) and hence \(h>\cos(\pi/n)\). In particular no cycle of length at most \(n\) carries both distinguished roots. Edges incident to 1 have the other endpoint \(e^{\pm2\pi i/n}\).

## 3. A uniform pseudospectral gap without a stationary mass floor

### 3.1. Theorem and constants

Let \(n \ge  3\), let \(S\) be any real \(n\times n\) stochastic matrix with a strictly positive stationary probability \(\pi\), and let

\[
D=\operatorname{diag}(\pi),\quad A=D^{1/2}SD^{-1/2},\quad
T=\tfrac{1+\beta}{2}A+\tfrac{1-\beta}{2}A^T,
\qquad 0\lt \beta\le1.
\]

Set \(\phi_\beta(z)=\Re z+i \beta \Im z\). Suppose \(u,v\) are consecutive vertices of the convex hull \(K_n\) of all roots of unity of order at most \(n\), and their primitive orders \(b,d\) are both at least two. Farey arithmetic gives \(\gcd(b,d)=1\) and \(bd>n\). For \(0\lt t\lt 1\), define

\[
z=tu+(1-t)v,\quad m=\min(t,1-t),\quad
L=|\phi_\beta(u)-\phi_\beta(v)|,
\]
\[
H=\lfloor b/2\rfloor+\lfloor d/2\rfloor,\quad
c=\frac{m}{2(n-1)},\quad \Delta=2\sin\frac{\pi}{bd}.
\]

Let \(\theta\) be the outward normal of this edge, let \(h=\Re(e^{-i \theta}u)=\Re(e^{-i \theta}v)\), and let

\[
\eta=\min_{w\in\mathcal R_n\setminus\{u,v\}}
       \{h-\Re(e^{-i\theta}w)\}>0.
\]

Here \(R_n\) is the finite set of roots defining \(K_n\). Define

\[
\boxed{\quad
\varepsilon_0=
\frac{\beta\eta c^H}{n}
\min\!\left\{
 \frac{m^2L^2}{1024},
 \frac{\Delta^2}{64H^2}
\right\}.\quad}
\]

Then

\[
s_{\min}(T-\phi_\beta(z)I)>\varepsilon_0.
\]

No lower bound on any \(\pi_i\) is assumed. Irreducibility and an exactly saturated escape bound are not required for this theorem. Thus it applies, in particular, to every normalized admissible generator of the edge-affinity model (1.1).

Consequently every eigenvalue \(\kappa\) of \(T\) satisfies \(|\kappa-\phi_\beta(z)|>\varepsilon_0\). More generally, whenever \(|w-\phi_\beta(z)|\lt \varepsilon_0\),

\[
\|(T-wI)^{-1}\|_2
\le \frac{1}{\varepsilon_0-|w-\phi_\beta(z)|}.
\]

This is equally a resolvent bound for \(P=(1+\beta)S/2+(1-\beta)S^{*}/2\) in stationary \(L^2(\pi)\). For \(Q=\alpha(P-I)\), multiply the singular-value margin and spectral distances by \(\alpha\) and divide the resolvent bound by \(\alpha\) after rescaling its argument.

### 3.2. Proof: energy and local mixing

Suppose, for contradiction, a unit Euclidean vector \(x\) has residual

\[
\varepsilon=\|(T-\phi_\beta(z)I)x\|_2\le\varepsilon_0.
\]

Write \(f=D^{-1/2}x\), so \(\|f\|_\pi=1\), and \(\rho=(P-\phi_\beta(z)I)f\). Then \(\|\rho\|_\pi=\varepsilon\) and \(|\rho_i|\le \varepsilon/\sqrt{\pi_i}\).

Put \(q=\langle f,Sf\rangle_\pi\). The Levinger identity gives \(\langle f,Pf\rangle_\pi=\phi_\beta(q)\), hence \(|\phi_\beta(q-z)|\le \varepsilon\). The operator norm of \(\phi_\beta^{-1}\) on the plane is \(1/\beta\), so the nonnegative support defect satisfies

\[
0\le h-\Re(e^{-i\theta}q)\le\varepsilon/\beta.
\]

Decompose the balanced stationary flow \(F_{ij}=\pi_i S_{ij}\) into weighted simple directed cycles. A cycle of length at most \(n\lt bd\) cannot support both distinguished Fourier roots. On a cycle supporting \(r\in\{u,v\}\), write its restriction as \(f|_C=g_C+e_C\), where \(g_C\) is its orthogonal \(r\)-eigenmode. On every other cycle put \(e_C=f|_C\). The exact support-defect identity gives

\[
E:=\sum_C\omega_C\|e_C\|_2^2
\le\bar E:=\frac{\varepsilon}{\beta\eta}.
\]

Let \(p_i\) and \(q_i\) be the total \(u\)-type and \(v\)-type cycle weights through \(i\), divided by \(\pi_i\); let \(d_i=1-p_i-q_i\). Cycles of zero distinguished projection can still be assigned to their available root type; the estimates remain valid. The cycle reconstruction of \(P\) and Cauchy-Schwarz give

\[
\left| (Pf)_i-[p_i\phi_\beta(u)+q_i\phi_\beta(v)]f_i\right|
\le3\sqrt{E/\pi_i},
\qquad d_i|f_i|\le\sqrt{E/\pi_i}.
\]

For clarity, the factor three consists of: distinguished neighboring errors, distinguished current-coordinate errors, and undistinguished neighboring errors. Each weighted sum is at most \(\sqrt{\pi_i E}\) before division by \(\pi_i\). The last inequality follows from \(\pi_i d_i |f_i|^2\le E\) and \(0\le d_i\le 1\).

More explicitly, write \(a=(1+\beta)/2\), \(b_0=(1-\beta)/2\). On a distinguished cycle with root r, its contribution to the reconstruction error at i is \(\omega_C[a e_{\mathrm{next}}+b_0 e_{\mathrm{prev}}-(a r+b_0 \overline{r})e_i]\). The sum of neighboring errors over distinguished cycles has modulus at most \(\sqrt{\pi_i E}\) because \(a+b_0=1\); the current-coordinate sum has the same bound because \(|a r+b_0 \overline{r}|\le 1\). On undistinguished cycles only \(\omega_C[a e_{\mathrm{next}}+b_0 e_{\mathrm{prev}}]\) occurs and contributes at most a further \(\sqrt{\pi_i E}\). For each of these applications, the total cycle weight through i is at most pi_i, while the selected-coordinate squared errors are a sub-sum of E. These estimates also hold at beta=1, when b0=0.

Comparing the residual equation to \(\phi_\beta(z)f_i\), and replacing \(q_i\) by \(1-p_i-d_i\), gives, whenever \(f_i \ne  0\),

\[
|p_i-t|,\ |q_i-(1-t)|
\le\frac{4\sqrt{\bar E}+\varepsilon}
 {L\sqrt{\pi_i}|f_i|}.
\tag{1}
\]

### 3.3. Heavy balanced subflows replace the stationary floor

For \(r=u\) or \(v\), define \(G^r_{ij}\) as the sum of weights of all \(r\)-type cycles whose directed successor edge is \(i\to j\). This subflow is nonnegative and balanced:

\[
\sum_jG^u_{ij}=\sum_jG^u_{ji}=p_i\pi_i,
\qquad
\sum_jG^v_{ij}=\sum_jG^v_{ji}=q_i\pi_i.
\]

It has zero diagonal because each distinguished root has order at least two. Its entries satisfy \(G^r_{ij}\le \pi_j\) (full-flow column sum) and \(G^r_{ji}\le \pi_j\) (full-flow row sum). Moreover,

\[
\sum_{ij}G^r_{ij}|f_j-rf_i|^2\le4E,
\quad
\sum_{ij}G^r_{ji}|f_j-\bar r f_i|^2\le4E.
\tag{2}
\]

Indeed, on each cycle the distinguished mode cancels, and \(\|\operatorname{shift}(e)-r e\|^2\le 4\|e\|^2\).

If \(p_i,q_i\ge m/2\), then for each of the four multipliers \(u,\overline u,v,\overline v\) there is a successor \(j\) for the corresponding forward or reversed subflow with

\[
G\ge\frac{m\pi_i}{2(n-1)}=c\pi_i.
\]

Equations (2) imply

\[
\boxed{\quad \pi_j\ge c\pi_i,\qquad
|f_j-rf_i|\le2\sqrt{\bar E/(c\pi_i)}.\quad}
\tag{3}
\]

The simultaneous mass propagation and phase propagation are the substantive repair: one never divides by a global \(\pi_\min\).

### 3.4. Orbit packing contradiction

Choose \(i_0\) with \(\sqrt{\pi_{i_0}}|f_{i_0}|\ge 1/\sqrt{n}\) and write \(g=|f_{i_0}|>0\). Along a word of length \(k\le H\) using the four multipliers, (3) inductively gives \(\pi_i\ge c^k \pi_{i_0}\) and accumulated phase error at most

\[
2\sqrt{\frac{\bar E}{c\pi_{i_0}}}
 \sum_{j=0}^{k-1}c^{-j/2}
\le 2H\sqrt{\frac{\bar E}{c^H\pi_{i_0}}}
\le 2Hg\sqrt{\frac{n\bar E}{c^H}}
\le\frac{\Delta g}{4}.
\tag{4}
\]

We must justify the induction's local mixing hypothesis. The last bound follows from the second term in \(\varepsilon_0\). In particular all visited amplitudes are at least \(g/2\), since \(\Delta\le 2\). Therefore

\[
\sqrt{\pi_i}|f_i|\ge\frac{c^{H/2}}{2\sqrt n}.
\]

The displayed epsilon bound implies \(\varepsilon\le 1\) because \(\beta \eta\le 2\), \(mL\le 1\), and \(n\ge 3\). Hence \(\varepsilon\le \sqrt{2 \overline{E}}\): for positive epsilon this is equivalent to \(\varepsilon \beta \eta\le 2\), and the zero case is immediate. No lower bound on the actual Fourier residual E is used—only the deterministic upper budget \(\overline{E}=\varepsilon/(\beta \eta)\). The first term in \(\varepsilon_0\), substituted in (1), then gives

\[
|p_i-t|,|q_i-(1-t)|
\le\frac{(4+\sqrt2)m}{16}\lt \frac m2.
\]

Thus the required successors always exist, and the induction is valid at every step.

Represent each residue modulo \(b\) by an integer of absolute value at most \(\lfloor b/2\rfloor\), and similarly modulo \(d\). Each of the \(bd\) distinct phase values \(u^j v^k f_{i_0}\) is reachable by a word of length at most \(H\). Coprimality and primitivity show these values form a rotated and scaled set of all \(bd\)-th roots; their pairwise distance is at least \(\Delta g\). By (4), a state selected for one target is within \(\Delta g/4\) of that target. Two different targets cannot select the same state, since that would put their separation at most \(\Delta g/2\). We have forced \(bd\) distinct states, contradicting \(bd>n\).

This proves the singular-value theorem. The resolvent tube follows from the 1-Lipschitz dependence of the smallest singular value on the scalar spectral parameter.

### 3.5. Sharp near-equilibrium order, including exact escape normalization

Let \(z\) be any fixed interior point of one of the preceding nontrivial edges. The adjacent vertices have different real parts. Otherwise two distinct unit-circle points with the same real part are conjugate, and either \(1\) or \(-1\), both vertices of \(K_n\), separates them in circular order. Consequently

\[
L\ge L_0:=|\Re u-\Re v|>0.
\]

Replace \(L\) by \(L_0\) in the bound and denote the resulting positive beta-independent coefficient by

\[
C_{n,z}=\frac{\eta c^H}{n}
\min\{m^2L_0^2/1024,\Delta^2/(64H^2)\}.
\]

Every admissible normalized matrix then has \(s_\min(T-\phi_\beta(z)I)>\beta C_{n,z}\).

For the matching order upper bound, put \(x=\Re z\in (-1,1)\) and \(a=(1-x)/2\in (0,1)\). On \(n\) states let a reversible generator have rates \(Q_{12}=Q_{21}=a\), \(Q_{2j}=\delta\), \(Q_{j2}=1\) for every \(j\ge 3\), with other rates zero. For \(0\lt \delta\lt (1-a)/(n-2)\), its exact maximal escape is one. It is irreducible and has stationary measure proportional to \((1,1,\delta,...,\delta)\). All stationary currents vanish, so it satisfies every positive beta cap. As \(\delta\) tends to zero its spectrum tends to a set containing \(x-1\); equivalently \(P=I+Q\) has an eigenvalue tending to \(x\). The corresponding stationary similarity is real symmetric. Therefore

\[
\inf_Q s_{\min}(T_Q-\phi_\beta(z)I)
\le\beta|\Im z|.
\]

The infimum is over the original irreducible edge-cap class with exact maximal escape one. Combined with the lower bound,

\[
\boxed{\quad
\beta C_{n,z}\le
\inf_Q s_{\min}(T_Q-\phi_\beta(z)I)
\le\beta|\Im z|.\quad}
\]

Thus the optimal uniform margin is \(\Theta(\beta)\) as the affinity cap tends to zero, and the worst-case stationary-L2 resolvent norm is \(\Theta(\beta^{-1})\). The same two-sided order holds for distance to the admissible spectral union. Constants can be chosen uniformly on compact interior subsegments of a fixed nontrivial edge. This order result allows the stationary masses in the upper construction to vanish, so no fixed stationary floor can be implicitly reintroduced.

### 3.6. Scope and remaining questions

- The explicit theorem handles all nontrivial Farey edges, including the short edges where numerical-range saturation is attained and therefore cannot exclude spectra by numerical-range estimates alone.
- Edges incident to \(1\) are not covered by this proof, since their root-1 cycles can be loops and a cycle may contain both distinguished modes. The qualitative exact-escape theorem in Appendix A remains relevant there; it is not silently upgraded to a quantitative pseudospectral result.
- The dimension and endpoint constants are conservative. No sharp dependence as \(n\) grows or \(t\) tends to zero is claimed. The sharp statement proved here concerns beta scaling for each fixed interior point/compact subsegment.
- This is a stationary edge-affinity cap theorem. No extension to a maximum cycle-mean affinity cap is proved.

## 4. The exact four-state spectral endpoint law

### 4.1. The sharp asymptotic result

Fix \(0\lt \beta\lt 1\). Let \(\mathcal C_\beta\) denote the normalized class (1.1) of irreducible four-state generators with maximal escape rate exactly one and the stationary edge-flow cap beta. Write \(P=I+Q\) and let \(\Sigma_\beta\) be the union of the spectra of these \(P\) matrices. Put

\[
\omega=e^{2\pi i/3},\qquad
z_t=(1-t)(-1)+t\omega,
\qquad
\kappa_t=\phi_\beta(z_t)
=-1+\frac t2+i\frac{\sqrt3\beta t}{2}.
\]

Then the exact first-order distance to the entire admissible spectral union is

\[
\boxed{\quad
\lim_{t\downarrow0}\frac{\operatorname{dist}(\kappa_t,\Sigma_\beta)}{t}
=\frac{\beta(\sqrt3-1)}{2\sqrt{1+\beta^2}}.
\quad}
\tag{T1}
\]

This is the short Farey edge with endpoint orders two and three in \(K_4\). The asymptotic is for each fixed beta; no uniform joint \((\beta,t)\) limit is claimed. For the original generator spectra, translate by minus one; an arbitrary maximal escape rate alpha multiplies the distance by alpha.

The extremizing first-order family is explicit and has uniform stationary measure. If \(R\) is the four-cycle permutation matrix, let

\[
S_\varepsilon=(1-\varepsilon)R^2+\varepsilon R,
\qquad
P_{\beta,\varepsilon}
=\frac{1+\beta}{2}S_\varepsilon
+\frac{1-\beta}{2}S_\varepsilon^T.
\]

For \(0\lt \varepsilon\lt 1\), this is irreducible, stochastic, has zero diagonal, and gives an admissible generator with exact maximal escape one. Its spectrum contains

\[
-1+\varepsilon+i\beta\varepsilon.
\tag{1}
\]

The choice

\[
\varepsilon_*(t)=
\frac{1+\sqrt3\beta^2}{2(1+\beta^2)}t
\]

therefore gives the upper bound in (T1), with the displayed constant, exactly for all sufficiently small t. The proof below shows that no other stationary distribution, nonnormal matrix, reducible limit, or vanishing stationary-mass construction improves its leading constant.

### 4.2. A broader tangent-cone theorem

The key lower bound is valid for the larger compact class of all real entrywise nonnegative four-by-four Euclidean contractions \(A\), not just stationary similarities. Set

\[
T_\beta(A)=\frac{1+\beta}{2}A+\frac{1-\beta}{2}A^T.
\]

For every sequence of nonreal eigenvalues \(\lambda_j\) of such matrices \(T_\beta(A_j)\) with \(\lambda_j\to -1\),

\[
\limsup_j
\frac{|\Im\lambda_j|}{1+\Re\lambda_j}\le\beta.
\tag{T2}
\]

The denominator is positive for nonreal eigenvalues of a contraction. The line in (1) attains equality in this local slope. Thus the tangent cone at minus one is exactly

\[
\mathcal W_\beta=
\{a+ib:a\ge0,\ |b|\le\beta a\}
\]

in the sense relevant to spectral approach, with both boundary rays attained. The statement does not claim that the full spectral set near the endpoint is exactly this wedge at positive distance.

Every interior ray is also attained: replace R in the construction by \(a R+(1-a)R^3\), \(0\le a\le 1\). The relevant eigenvalue becomes \(-1+\varepsilon+i \beta \varepsilon(2a-1)\). Thus all slopes between minus beta and beta occur in admissible irreducible chains.

### 4.3. Classification of the limiting matrix

Pass to a convergent subsequence \(A_j\to A_0\), using compactness of the nonnegative contraction class. The conjugate pair \(\lambda_j,\overline{\lambda_j}\) tends to minus one, so \(T_\beta(A_0)\) has minus one with algebraic multiplicity at least two. An eigenvalue of modulus one of a contraction is semisimple: a nontrivial Jordan block would make powers of the contraction unbounded. Thus its minus-one eigenspace has dimension at least two.

If \(T_\beta(A_0)x=-x\), taking real parts of the inner product and using contraction of \(A_0\) yields

\[
\Re\langle x,A_0x\rangle=-\|x\|^2.
\]

Equality in Cauchy-Schwarz forces \(A_0 x=-x\). Equality in norm contraction then also gives \(A_0^T x=-x\). Hence the nonnegative symmetric contraction

\[
H_0=(A_0+A_0^T)/2
\]

has a minus-one eigenspace of dimension at least two.

Each connected component of a nonnegative symmetric matrix contributing an eigenvalue minus one has Perron root one, is bipartite, and contributes a simple minus-one eigenvalue. To recall the elementary equality argument, if \(H y=-y\), then \(|y|\le H|y|\); pairing with the strictly positive Perron vector forces equality, and equality in the triangle inequality forces alternating signs on every edge. Connectedness makes the negative eigenspace one-dimensional. Such a component has at least two vertices. In dimension four, two minus-one directions therefore require precisely two disjoint two-vertex components. Each has zero diagonal and off-diagonal entry one. After relabeling,

\[
H_0=C=
\begin{pmatrix}0&1&0&0\\1&0&0&0\\0&0&0&1\\0&0&1&0\end{pmatrix}.
\]

Since \(A_0\) is nonnegative, every zero entry of \(H_0\) forces the corresponding two entries of \(A_0\) to vanish. At each matched pair their sum is two, while each is at most one by contraction. Thus \(A_0=C\) itself.

There are only three pairings of four coordinates. Passing to a subsequence fixes one, so it suffices to analyze \(A_j\to C\).

### 4.4. The nonnegative entry budget controls the whole perturbation

Write \(A=C+E\) and define

\[
r=4-(A_{12}+A_{21}+A_{34}+A_{43}).
\]

Each matched entry is at most one, hence \(r\ge 0\). Furthermore

\[
\sum_{ij}A_{ij}=\langle\mathbf1,A\mathbf1\rangle\le4.
\]

Consequently the sum of all unmatched entries of A is at most r, and

\[
\|E\|_2\le\|E\|_F\le\sum_{ij}|E_{ij}|\le2r.
\tag{2}
\]

If r=0, A=C and no nonreal eigenvalue occurs; therefore r is positive along the sequence under consideration and tends to zero.

Use the orthonormal minus-one basis

\[
v_1=(1,-1,0,0)^T/\sqrt2,\qquad
v_2=(0,0,1,-1)^T/\sqrt2,
\]

and let \(M=V^T E V\). Its trace has the exact expression

\[
\operatorname{tr}M
=\frac12\left(r+\sum_iA_{ii}\right)\ge r/2.
\tag{3}
\]

Put `k=(M_12-M_21)/2`. Each of the eight cross-pair entries contributes to k with coefficient of modulus one quarter. Hence

\[
|k|\le\frac14\sum_{i\in\{1,2\},j\in\{3,4\}}(A_{ij}+A_{ji})
\le r/4\le\operatorname{tr}M/2.
\tag{4}
\]

The compression of the perturbation of T onto this minus-one space is

\[
B=\frac{M+M^T}{2}+\beta\frac{M-M^T}{2}.
\]

Its symmetric part is positive semidefinite, since `I+(A+A^T)/2` is positive semidefinite for every contraction A. Its trace equals `tr M`.

For any real two-by-two matrix `B=H+beta k J`, with H symmetric and J the standard skew matrix, a nonreal eigenvalue w has

\[
\Re w=\frac{\operatorname{tr}H}{2},\quad
(\Im w)^2
=\beta^2k^2-
\left(\frac{H_{11}-H_{22}}2\right)^2-H_{12}^2
\le\beta^2 k^2.
\tag{5}
\]

Equations (3)–(5) are exact finite-matrix identities and inequalities. No stationary mass appears.

### 4.5. Rescaled spectral convergence at a potentially defective limit

Complete \(v_1,v_2\) to an orthonormal basis of the minus and plus eigenspaces of C. In this basis,

\[
T_\beta(A)=
\begin{pmatrix}
-I+B & U\\ W & I+G
\end{pmatrix},
\]

where every perturbation block has norm at most \(2r\) by (2). As C is normal, its perturbed eigenvalues are within \(2r\) of \(\{-1,1\}\): for any eigenvector, the norm of \((C-\lambda I)x\) is bounded by \(2r\|x\|\). In particular \(\mu=(\lambda+1)/r\) is bounded for the pair near minus one.

Along a further subsequence, \(E/r\) converges; therefore \(B/r\to B_\infty\). For \(\lambda=-1+r \mu\), the plus block is invertible and its inverse remains bounded. Its Schur-complement contribution to the minus block is

\[
U(\lambda I-I-G)^{-1}W=O(r^2).
\]

After dividing the minus-block eigenvalue equation by r, the determinant therefore converges to \(\det(\mu I-B_\infty)\). The two scaled eigenvalues near minus one converge, with multiplicity, to the two eigenvalues of \(B_\infty\). For an explicit multiplicity check, denote the two eigenvalues near \(+1\) by \(\nu_{1,r},\nu_{2,r}\), and those near \(-1\) by \(-1+r\mu_{1,r},-1+r\mu_{2,r}\). The separated spectral clusters have two members each, by continuity at \(C\). Both \(\mu_{i,r}\) are bounded by the perturbation estimate. With \(\chi_r\) the characteristic polynomial,
\[
 r^{-2}\chi_r(-1+r\mu)
 =\prod_{i=1}^2(\mu-\mu_{i,r})
   \prod_{j=1}^2(-1+r\mu-\nu_{j,r})
 \longrightarrow 4\det(\mu I-B_\infty)
\]
uniformly for \(\mu\) in bounded sets, by the Schur formula. The second product tends uniformly to \(4\). Hence the monic quadratic factor \(\prod_i(\mu-\mu_{i,r})\) converges coefficientwise to \(\det(\mu I-B_\infty)\); for example, its values at three fixed points determine its coefficients. Continuity of the roots of this quadratic gives the asserted convergence with multiplicity. Root continuity suffices here; an estimate of order \(r^2\) for individual eigenvalue errors is not required and may fail at a defective compressed block.

The conjugate pair has scaled limits \(\mu,\overline{\mu}\) (possibly coincident and real). From (3),

\[
2\Re\mu=\operatorname{tr}B_\infty\ge1/2,
\qquad \Re\mu\ge1/4.
\]

If the limiting pair is real, its imaginary-to-real ratio is zero. Otherwise (4) and (5), divided by r and passed to the limit, give

\[
|\Im\mu|\le\beta|k_\infty|
\le\beta\operatorname{tr}B_\infty/2
=\beta\Re\mu.
\]

Every subsequential limit of the original ratio is therefore at most beta, proving (T2). The positive lower bound on \(\Re \mu\) also shows that \(r=O(1+\Re \lambda)\) along all such sequences, but no quantitative uniform remainder is needed for (T1).

### 4.6. From the tangent cone to the exact chord-gap constant

Every original stationary similarity \(A=D^{1/2}SD^{-1/2}\) is an entrywise nonnegative Euclidean contraction: Jensen's inequality gives \(\|Sf\|_\pi\le \|f\|_\pi\). Thus (T2) applies to model (1.1) even when the stationary masses vary or tend to zero.

The circulant construction (1), with \(\varepsilon=\varepsilon_*(t)\), gives

\[
\operatorname{dist}(\kappa_t,\Sigma_\beta)
\le\frac{\beta(\sqrt3-1)}{2\sqrt{1+\beta^2}}t.
\]

For the reverse first-order inequality, take any sequence \(t_j\to 0\) and any approximately minimizing eigenvalues \(\lambda_j\), with approximation error \(o(t_j)\). The upper bound forces \(\lambda_j\to -1\) and bounds \((\lambda_j+1)/t_j\). Any convergent subsequence of these scaled points has a limit in \(\mathcal W_\beta\): real eigenvalues lie in \([-1,1]\), while nonreal ones obey (T2). Therefore

\[
\liminf_j\frac{|\lambda_j-\kappa_{t_j}|}{t_j}
\ge\operatorname{dist}
\left(\tfrac12+i\tfrac{\sqrt3\beta}{2},\mathcal W_\beta\right).
\]

The target is strictly above the upper boundary ray of the wedge; its orthogonal projection onto that ray has positive coordinate. Elementary Euclidean projection gives the distance

\[
\frac{\beta(\sqrt3-1)}{2\sqrt{1+\beta^2}},
\]

which proves (T1).

### 4.7. Scope

- The exact leading coefficient is a spectral-distance statement. A sharp pseudospectral leading coefficient is not proved by the eigenvalue tangent-cone argument.
- The result is uniform over all stationary distributions at fixed beta and over all matrices in the original four-state class. It is not limited to circulant or normal competitors.
- The upper construction is irreducible and has zero diagonal, so it satisfies the exact escape normalization rather than only an upper bound on escape.
- The broad nonnegative-contraction theorem explicitly permits singular stationary limits; it does not require proving a stationary-similarity compactification first.
- The two-by-two perturbation argument uses rescaled spectral convergence; individual eigenvalue errors at defective limits are not assumed Lipschitz.

## 5. Exact singular compactification and fixed-operator certificates

Let \(\mathcal M_n\) consist of all canonical stationary-square-root matrices \(A=D^{1/2}SD^{-1/2}\) with \(S\) irreducible stochastic, \(\pi>0\) stationary, and \(\min_iS_{ii}=0\). The definition in this section is also used for \(n=2\) when discussing a one-state killed block with one reservoir. The closure is taken in a fixed Euclidean coordinate system. Call a nonnegative matrix \(C\) *conservative* if it has a vector \(w>0\) satisfying \(Cw=C^Tw=w\). Call a nonnegative matrix \(B\) *bidirectionally subinvariant* if there is \(v>0\) with \(Bv\le v\) and \(B^Tv\le v\), componentwise.

### 5.1. The compactification theorem

**Theorem 5.1.** A real \(n\)-by-\(n\) matrix belongs to \(\overline{\mathcal M_n}\) if and only if

\[
 A\ge0,\quad \min_i A_{ii}=0,\quad
 \exists v>0:\ Av\le v,\ A^Tv\le v,\quad
 \exists w\ge0,\ w\ne0:\ Aw=A^Tw=w.                         \tag{5.1}
\]

Equivalently, after a simultaneous permutation of rows and columns,

\[
 A=C\oplus B,                                                \tag{5.2}
\]

where \(C\) is nonempty and conservative, \(B\) is bidirectionally subinvariant (possibly empty), and \(\min_i A_{ii}=0\). Every such matrix has an irreducible approximating sequence using the same \(n\) states and only two stationary mass scales.

*Necessity.* For a convergent sequence \(A^{(m)}\in\mathcal M_n\), let \(w^{(m)}=\sqrt{\pi^{(m)}}>0\), of unit Euclidean norm. Then

\[
 A^{(m)}w^{(m)}=(A^{(m)})^Tw^{(m)}=w^{(m)},\qquad
 0\le A^{(m)}_{ij}\le
 \min\{w_i^{(m)}/w_j^{(m)},w_j^{(m)}/w_i^{(m)}\}\le1.           \tag{5.3}
\]

Pass to a subsequence on which every ratio converges in \([0,\infty]\). Two indices are equivalent when their ratio tends to a finite positive number. Distinct classes have ratio zero or infinity, so (5.3) makes all entries between classes vanish in the limit. On a class \(E\), fix \(j\in E\) and set \(v_i=\lim_mw_i^{(m)}/w_j^{(m)}>0\). Taking limits of positive partial sums in both invariant-vector equations gives \(A_Ev\le v\) and \(A_E^Tv\le v\).

The indices with positive limits of \(w_i^{(m)}\) form one nonempty class \(E_0\). On it, the limit vector \(w\) is strictly positive. Contributions from other classes vanish since their \(w_i^{(m)}\) vanish and the matrix entries are bounded by one. Hence \(A_{E_0}w=A_{E_0}^Tw=w\). Combine all remaining blocks and their positive subinvariant vectors by direct sum to obtain (5.2). The zero minimum diagonal is preserved by continuity.

*Sufficiency and construction.* Suppose (5.2) holds with witnesses \(w>0\) on \(C\) and \(v>0\) on \(B\). Set

\[
 F^C_{ij}=w_iC_{ij}w_j,\qquad F^B_{ij}=v_iB_{ij}v_j,
 \quad r_i=v_i^2-\sum_jF^B_{ij},\quad
 c_i=v_i^2-\sum_jF^B_{ji},\quad R=\sum_i r_i=\sum_i c_i.         \tag{5.4}
\]

The deficits are nonnegative. Choose one reservoir index \(a\) in \(C\). For \(\epsilon>0\), use internal flow \(F^C\) on \(C\), internal flow \(\epsilon F^B\) on \(B\), and cross flows

\[
 F_\epsilon(i,a)=\epsilon r_i,\qquad
 F_\epsilon(a,i)=\epsilon c_i\qquad(i\in B).
\]

This is balanced. Its degree on \(B\) is exactly \(\epsilon v_i^2\), on other reservoir indices it is \(w_i^2\), and at \(a\) it is \(w_a^2+\epsilon R\). Add \(\epsilon^2\) to every ordered off-diagonal entry. These symmetric bridges preserve balance and give strict positivity off the diagonal. With resulting degrees \(d_i(\epsilon)>0\), define

\[
 S_{\epsilon,ij}=\frac{F_{\epsilon,ij}}{d_i(\epsilon)},\qquad
 \pi_{\epsilon,i}=\frac{d_i(\epsilon)}{\sum_jd_j(\epsilon)},\qquad
 A_{\epsilon,ij}=
 \frac{F_{\epsilon,ij}}{\sqrt{d_i(\epsilon)d_j(\epsilon)}}.       \tag{5.5}
\]

The matrices \(S_\epsilon\) are irreducible stochastic and stationary for \(\pi_\epsilon\). At least one diagonal flow was zero originally and no diagonal bridge was added, so the exact escape normalization remains true. Internal entries converge to \(C\) and \(B\); cross deficit entries are \(O(\sqrt\epsilon)\), cross bridges \(O(\epsilon^{3/2})\), bridges inside \(B\) are \(O(\epsilon)\), and normalizing-degree errors are \(O(\epsilon)\). Therefore \(A_\epsilon\to C\oplus B\), with \(\|A_\epsilon-A\|=O(\sqrt\epsilon)\). If \(B\) is empty, use \(F^C\) and symmetric off-diagonal bridges alone. The two scales are order one and order \(\epsilon\) in stationary probability; an arbitrarily long hierarchy of original mass scales is unnecessary for realizing the same matrix limit.

Finally, (5.1) and (5.2) are equivalent without choosing a partition in advance. A block certificate gives (5.1) by direct sum, extending the conservative vector by zero. Conversely, if \(E=\operatorname{supp}w\), nonnegativity and the two equations at every index outside \(E\) force both directions of all cross entries to vanish. The restriction to \(E\) is conservative and the restriction of \(v\) to its complement is bidirectionally subinvariant. This proves the theorem.

### 5.2. Two linear feasibility problems for a fixed matrix

For a **fixed** rational matrix \(A\), (5.1) reduces to the entrywise conditions and the two rational linear feasibility problems

\[
 v_i\ge1,\quad (I-A)v\ge0,\quad (I-A^T)v\ge0;                \tag{5.6}
\]
\[
 w\ge0,\quad \mathbf1^Tw=1,\quad (I-A)w=0,\quad(I-A^T)w=0.  \tag{5.7}
\]

Homogeneity permits the normalizations. Feasibility gives rational witnesses, and no enumeration of partitions is required. For a fixed \(0\lt \beta\lt 1\),

\[
 L_\beta^{-1}(T)=\frac{T+T^T}{2}+\frac{T-T^T}{2\beta}.         \tag{5.8}
\]

Thus a proposed real normalized physical operator \(T\), in canonical stationary-square-root coordinates, lies in the closure of the model exactly when (5.8) satisfies the two entrywise conditions and (5.6)–(5.7). Rational \(T,\beta\) give rational coefficients. The certificate and rational choices of \(\epsilon\) give rational flows, physical stochastic matrices, and stationary distributions in (5.4)–(5.5); square-root coordinates may have algebraic entries.

The matrix is part of the input here. If its entries are unknown, they multiply the unknown witnesses, so these statements do not supply a linear program for the general inverse eigenvalue problem. They also do not determine realizability in an unknown orthonormal basis.

### 5.3. Spectral, numerical-range, and centered joint closures

Compactness from (5.3), continuity of characteristic-polynomial roots, and Theorem 5.1 give

\[
 \overline{\Sigma_{n,\beta}}
 =\bigcup_{C,B}\bigl[\operatorname{spec}L_\beta(C)
                    \cup\operatorname{spec}L_\beta(B)\bigr], \tag{5.9}
\]

where the union is over the certificates in (5.2), including the zero-diagonal condition. The analogous numerical-range closure is the union of

\[
 W(L_\beta(C)\oplus L_\beta(B))
 =\operatorname{conv}\bigl(W(L_\beta(C))\cup W(L_\beta(B))\bigr). \tag{5.10}
\]

It is a convex hull within each direct sum, not merely a union of its two block ranges. Equations (5.10) and (5.11) below use the physical \(T\)-plane; applying the homeomorphism \(\phi_\beta^{-1}\) to each set gives the closures of \(\mathcal N\) and \(\mathcal N_0\) defined in Section 1.

For centered observables, the limiting stationary vector must also be retained. Normalize the conservative witness \(w\) on \(C\) to norm one and extend it by zero to \(B\). The exact centered closure is the union, over these certificates and witnesses, of

\[
 \{x^*L_\beta(C\oplus B)x:\|x\|=1,\ w^Tx=0\}
 =\operatorname{conv}\bigl(
 W(L_\beta(C)|_{w^\perp})\cup W(L_\beta(B))\bigr).             \tag{5.11}
\]

An absent summand contributes the empty set. For necessity, pass to simultaneous limits of \(A^{(m)}\), its unit stationary square-root vector, and a centered unit observable. The maximal-mass class in the proof of Theorem 5.1 supplies exactly this \(w\); orthogonality persists. For sufficiency, use the construction for the chosen certificate. Its stationary square-root vectors \(w_\epsilon\) tend to \(w\). For any target unit \(x\perp w\),

\[
 x_\epsilon=\frac{x-(w_\epsilon^Tx)w_\epsilon}
 {\|x-(w_\epsilon^Tx)w_\epsilon\|}
\]

is defined for small \(\epsilon\), exactly centered, and converges to \(x\). Finally \(Cw=C^Tw=w\) makes \(w^\perp\) a reducing subspace, proving the right side of (5.11).

### 5.4. Reservoir size and a fully explicit killed-path limit

A substochastic kernel \(K\ge0\), \(K\mathbf1\le\mathbf1\), with a positive measure \(\mu\) satisfying \(\mu^TK\le\mu^T\), corresponds to
\(B=\operatorname{diag}(\sqrt\mu)K\operatorname{diag}(1/\sqrt\mu)\)
with common subinvariant vector \(v=\sqrt\mu\); the converse follows by the reverse transformation. Thus (5.4) is a stationary completion of a killed process.

For a \(k\)-state \(B\) with some zero diagonal, \([1]\oplus B\) is realized in the closure with one additional reservoir state. If every diagonal of \(B\) is positive, use the two-state swap \(C_2=\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)\) and obtain \(C_2\oplus B\) with two additional states. These counts are minimal among completions preserving the specified entire block \(B\) at zero stationary mass: a positive-mass conservative reservoir is necessary, and a single-state conservative reservoir is \([1]\), unable to supply a zero diagonal. No minimum-dimension claim for realizing just one eigenvalue is intended.

For the path shift \(B=J_k\) with ones immediately above the diagonal, \(v=\mathbf1\) works and one reservoir suffices. Diagonal similarity transforms \(a_\beta J_k+b_\beta J_k^T\) into a symmetric tridiagonal matrix. Its spectrum is

\[
 \sqrt{1-\beta^2}\cos\frac{j\pi}{k+1},\qquad j=1,\ldots,k.     \tag{5.12}
\]

For outward direction \(\theta\), the Hermitian part has off-diagonal magnitude \(\tfrac12\sqrt{\cos^2\theta+\beta^2\sin^2\theta}\). A diagonal unitary removes its phase, so its largest eigenvalue is

\[
 \cos\frac\pi{k+1}\sqrt{\cos^2\theta+\beta^2\sin^2\theta}.      \tag{5.13}
\]

This is the support function of the filled ellipse with semiaxes \(\cos(\pi/(k+1))\) and \(\beta\cos(\pi/(k+1))\). For \(k=n-1\), its inverse-\(\phi_\beta\) disk touches the two Farey supporting lines incident to 1, although the physical path spectrum in (5.12) is real. Equation (5.11) shows that every point of this killed-block ellipse is a limit of centered correlation quotients in the full irreducible process.

## 6. Exact positive distances for inverse realizability

### 6.1. Definitions and scope

For a real matrix \(X\), write
\[
 \|X\|_{\max}=\max_{i,j}|X_{ij}|.
\]
This is the maximum of the entry magnitudes in the specified canonical stationary
square-root coordinates. It is not the induced infinity norm or the Euclidean
operator norm.

Let \(\mathcal M_4\) consist of the irreducible nonnegative \(4\times4\) matrices
\(A\) satisfying
\[
 Aw=A^{\mathsf T}w=w\quad\text{for some }w>0,
 \qquad \min_i A_{ii}=0.
\]
Equivalently, \(A=\operatorname{diag}(w)S\operatorname{diag}(w)^{-1}\)
for an irreducible row-stochastic matrix \(S\) with positive stationary
distribution proportional to \(w_i^2\), and with exact maximum escape equal
to one. For \(0\lt \beta\lt 1\), put
\[
 a_\beta=\frac{1+\beta}{2},\qquad
 b_\beta=\frac{1-\beta}{2},\qquad
 L_\beta(A)=a_\beta A+b_\beta A^{\mathsf T},
 \qquad \mathcal T_{4,\beta}=L_\beta(\mathcal M_4).
\]
These are fixed-matrix realizability classes. The theorem does not concern
realizing an unordered spectrum or optimizing over unknown changes of basis.

Consider
\[
 B_0=\begin{pmatrix}3/4&1/4\\1/2&1/5\end{pmatrix},
 \qquad A_0=[1]\oplus B_0\oplus[0],
 \qquad T_0=L_\beta(A_0).
\]
Although \(A_0\ge0\), \(\|A_0\|_2=1\), \(1\in\sigma(A_0)\), and
\(\min_i(A_0)_{ii}=0\), this matrix is not realizable even as a limit.
Indeed, \(\|B_0\|_2^2\le\|B_0\|_{\mathrm F}^2=183/200\lt 1\), so the
obstruction is not a failure of Euclidean contraction.

### 6.2. Exact distances and attainment

The following exact distances hold:
\[
 \boxed{\displaystyle
 \operatorname{dist}_{\max}(A_0,\mathcal M_4)
 =\operatorname{dist}_{\max}(A_0,\overline{\mathcal M_4})
 =\frac1{41}.}
 \tag{I1}
\]
For every \(0\lt \beta\lt 1\),
\[
 \boxed{\displaystyle
 \operatorname{dist}_{\max}(T_0,\mathcal T_{4,\beta})
 =\operatorname{dist}_{\max}(T_0,\overline{\mathcal T_{4,\beta}})
 =\delta_\beta
 :=\frac{2\beta}{
 20+21\beta+\sqrt{320+840\beta+521\beta^2}}.}
 \tag{I2}
\]
Both infima are attained by members of the original irreducible classes.
In particular, passage to a reducible limit is not needed to attain either
optimal distance.

#### A necessary two-coordinate inequality

If a nonnegative matrix \(A\) has a positive common subinvariant vector
\(v\), every \(2\times2\) principal block
\[
 B=\begin{pmatrix}u&b\\c&d\end{pmatrix}
\]
satisfies
\[
 c^2\le(1-u)(1-d).
 \tag{I3}
\]
To see this, restrict \(v\) to the two coordinates. Nonnegativity and
\(Av\le v\), \(A^{\mathsf T}v\le v\) give, respectively,
\[
 c v_1\le(1-d)v_2,\qquad
 c v_2\le(1-u)v_1.
\]
Multiplication and cancellation of \(v_1v_2>0\) prove (I3).
For \(\mathcal M_4\) itself, its positive common invariant vector suffices.
Since (I3) is a closed inequality in the matrix entries, it also holds
throughout \(\overline{\mathcal M_4}\). Thus this lower-bound argument
does not require the full compactification theorem.

#### Lower bound in (I1)

If \(\|A-A_0\|_{\max}\le\eta\lt 1/41\), its principal block on coordinates
\(2,3\) has
\[
 c\ge\frac12-\eta,\qquad
 1-u\le\frac14+\eta,\qquad
 1-d\le\frac45+\eta.
\]
For an admissible matrix, (I3) would therefore imply
\[
 \left(\frac12-\eta\right)^2
 \le\left(\frac14+\eta\right)\left(\frac45+\eta\right).
\]
But the difference of the left and right sides is exactly
\[
 \frac{1-41\eta}{20}>0.
 \tag{I4}
\]
This contradiction proves the lower bound for the closure, and hence for
the original class.

#### A boundary certificate at distance \(1/41\)

Set \(\delta=1/41\) and
\[
 B_*=
 \begin{pmatrix}
 3/4-\delta&1/4\\
 1/2-\delta&1/5-\delta
 \end{pmatrix}
 =
 \begin{pmatrix}
 119/164&1/4\\39/82&36/205
 \end{pmatrix}.
\]
For \(v=(26,15)^{\mathsf T}\), exact arithmetic gives
\[
 v-B_*v=\begin{pmatrix}555/164\\0\end{pmatrix},
 \qquad
 v-B_*^{\mathsf T}v=\begin{pmatrix}0\\481/82\end{pmatrix}.
 \tag{I5}
\]
Consequently \(B_*\) has a positive common subinvariant vector. The
construction below proves that \([1]\oplus B_*\oplus[0]\) belongs to the
closure and gives attainment in the original class as well. The block
diagonal certificate has entry distance exactly \(1/41\) from \(A_0\).

#### A directed reservoir completion that preserves the optimal distance

Suppose \(B\ge0\) admits \(v=(v_1,v_2)^{\mathsf T}>0\) and positive
numbers \(p,q\) with
\[
 v-Bv=(p,0)^{\mathsf T},\qquad
 v-B^{\mathsf T}v=(0,q)^{\mathsf T}.
 \tag{I6}
\]
Taking inner products with \(v\) shows
\(p v_1=q v_2=:K\).
For sufficiently small \(\varepsilon,\eta>0\), define
\[
 A_{\varepsilon,\eta}=
 \begin{pmatrix}
 1-K\varepsilon^2-\eta^2&0&q\varepsilon&\eta\\
 p\varepsilon&u&b&0\\
 0&c&d&0\\
 \eta&0&0&0
 \end{pmatrix},
 \qquad
 w_{\varepsilon,\eta}=
 \begin{pmatrix}1\\\varepsilon v_1\\\varepsilon v_2\\\eta\end{pmatrix}.
 \tag{I7}
\]
Direct multiplication gives
\[
 A_{\varepsilon,\eta}w_{\varepsilon,\eta}
 =A_{\varepsilon,\eta}^{\mathsf T}w_{\varepsilon,\eta}
 =w_{\varepsilon,\eta}.
\]
For the blocks used here, \(c>0\). Thus the support contains
\(2\to1\to3\to2\) and \(1\leftrightarrow4\), making the matrix irreducible.
The fourth diagonal entry remains exactly zero. Choosing the two parameters
small enough makes the first diagonal entry nonnegative and all newly
introduced entries arbitrarily small. Therefore
\(A_{\varepsilon,\eta}\in\mathcal M_4\).

For \(B=B_*\), use the certificate (I5), so
\[
 p=555/164,\quad q=481/82,\quad K=7215/82.
\]
One explicit choice is \(\varepsilon=\eta=10^{-3}\). Every new off-block
entry then has magnitude below \(1/41\), as does
\(K\varepsilon^2+\eta^2\). The three prescribed block changes are exactly
\(1/41\), proving attainment in (I1).

#### Lower bound in (I2)

The inverse Levinger map in these fixed coordinates is
\[
 L_\beta^{-1}(T)
 =\frac{T+T^{\mathsf T}}2+\frac{T-T^{\mathsf T}}{2\beta}.
 \tag{I8}
\]
In particular, its diagonal entries agree with those of \(T\), and its
\((3,2)\) entry is
\[
 A_{32}=\frac{a_\beta T_{32}-b_\beta T_{23}}{\beta}.
\]
If \(T\) is at entry distance at most \(\eta\) from \(T_0\), its inverse
image \(A\) satisfies
\[
 A_{32}\ge\frac12-\frac{\eta}{\beta},\qquad
 1-A_{22}\le\frac14+\eta,\qquad
 1-A_{33}\le\frac45+\eta.
 \tag{I9}
\]
For an admissible \(T\), (I3) forces
\[
 F_\beta(\eta):=
 \left(\frac12-\frac{\eta}{\beta}\right)^2
 -\left(\frac14+\eta\right)\left(\frac45+\eta\right)
 \le0,
 \tag{I10}
\]
as long as the lower bound for \(A_{32}\) is positive.

The function \(F_\beta\) has a unique zero in \((0,\beta/8)\).
Indeed, \(F_\beta(0)=1/20>0\), while
\[
 F_\beta(\beta/8)
 =\frac9{64}
 -\left(\frac14+\frac{\beta}{8}\right)
  \left(\frac45+\frac{\beta}{8}\right)\lt 0;
\]
and throughout this interval
\[
 F_\beta'(\eta)
 =-\left(\frac1\beta+\frac{21}{20}\right)
   +2\left(\frac1{\beta^2}-1\right)\eta
 \lt 0.
\]
Solving
\[
 20(1-\beta^2)\eta^2-\beta(20+21\beta)\eta+\beta^2=0
\]
and rationalizing its smaller root gives exactly \(\delta_\beta\) in
(I2). Hence every \(\eta\lt \delta_\beta\) contradicts (I10), establishing
the required lower bound. In particular, all quantities squared in this
argument are positive.

#### Optimal physical perturbation and irreducible attainment

At \(\delta=\delta_\beta\), put
\[
 B_\beta=
 \begin{pmatrix}
 u&b\\c&d
 \end{pmatrix}
 :=
 \begin{pmatrix}
 3/4-\delta&1/4+\delta/\beta\\
 1/2-\delta/\beta&1/5-\delta
 \end{pmatrix}.
 \tag{I11}
\]
Since \(0\lt \delta\lt \beta/8\), all its entries are positive, \(c>b\), and
\(u,d\lt 1\). Equation (I10) at equality gives
\[
 c^2=(1-u)(1-d).
\]
Choose
\[
 v=(c,1-u)^{\mathsf T}>0.
\]
A direct calculation yields
\[
 v-B_\beta v
   =((1-u)(c-b),0)^{\mathsf T},\qquad
 v-B_\beta^{\mathsf T}v
   =(0,c(c-b))^{\mathsf T}.
 \tag{I12}
\]
Both nonzero deficits are strictly positive, so (I7) applies.

The physical perturbation of the principal block is particularly simple:
\[
 L_\beta(B_\beta)-L_\beta(B_0)
 =\begin{pmatrix}-\delta&\delta\\-\delta&-\delta\end{pmatrix}.
 \tag{I13}
\]
Its maximum entry magnitude is exactly \(\delta\). In (I7), choose
\(\varepsilon,\eta>0\) sufficiently small that
\[
 K\varepsilon^2+\eta^2\lt \delta,\qquad
 \varepsilon\max(p,q)\lt \delta,\qquad \eta\lt \delta.
\]
The new physical off-block entries are convex combinations of a new
entry and its transpose, hence also have magnitude below \(\delta\).
The matrix \(T_{\varepsilon,\eta}=L_\beta(A_{\varepsilon,\eta})\)
therefore belongs to \(\mathcal T_{4,\beta}\) and satisfies
\[
 \|T_{\varepsilon,\eta}-T_0\|_{\max}=\delta_\beta.
\]
This proves the upper bound and attainment in (I2).

### 6.3. Interpretation

The obstruction measures failure of a positive common subinvariant vector,
which is a global stationary realizability constraint. The example already
passes entrywise nonnegativity, Euclidean contraction, the presence of a
stationary eigenvalue, and the exact escape normalization. Moreover,
\(T_0\) has a nonnegative inverse image under \(L_\beta\), so it also
passes the local entrywise constraints of the Levinger representation.
Its positive distance from the admissible class therefore isolates the
additional global constraint.

The exact physical distance satisfies
\[
 \delta_{1/2}=\frac1{60},\qquad
 \lim_{\beta\uparrow1}\delta_\beta=\frac1{41},\qquad
 \lim_{\beta\downarrow0}\frac{\delta_\beta}{\beta}
 =\frac12-\frac1{\sqrt5}.
\]
The formula at \(\beta=1\) is only an endpoint extension when the manuscript
works with \(0\lt \beta\lt 1\). The first distance (I1) is independent of this
extension.

These are exact distances for specified matrices in specified coordinates.
They do not assert that the eigenvalues of \(T_0\) are at a positive distance
from all realizable spectra, and they do not establish an inverse spectral
classification.

## 7. Comparison, consequences, and reproducibility

### 7.1. A localization polygon that still contains the forbidden short edge

The following calculation identifies a concrete difference from the winding-localization outer region in [2, Theorem 4]. Take \(0\lt a\lt 1\) and

\[
 S=\begin{pmatrix}
 0&a&1-a&0\\1&0&0&0\\0&0&0&1\\1&0&0&0
 \end{pmatrix},\qquad
 \pi=\frac{(1,a,1-a,1-a)}{3-a},\qquad
 P=a_\beta S+b_\beta S^*,\quad Q=P-I.                         \tag{7.1}
\]

The support is a two-cycle and a three-cycle sharing one vertex. All diagonals are zero, the process is irreducible, and its exact maximal escape is one. The two-cycle is reversible. On each directed edge of the three-cycle, the stationary forward/backward flow ratio is \((1+\beta)/(1-\beta)\); its total affinity is \(3\log((1+\beta)/(1-\beta))\). There are no other nontrivial simple cycles.

In the normalization of [2, Theorem 4], this graph's only driven cycle has length three and normalized affinity \(\beta\). The stated winding polygon in generator coordinates is consequently

\[
 \Omega=\operatorname{conv}\{-2,0,-3/2+i\beta\sqrt3/2,
                                      -3/2-i\beta\sqrt3/2\}. \tag{7.2}
\]

It includes the full upper segment from \(-2\) to \(-3/2+i\beta\sqrt3/2\). This is the physical image of the Farey edge with endpoint orders two and three. Section 3 excludes every interior point from every admissible spectrum and provides a positive singular-value margin, while (7.2) retains the segment. Section 4 determines the exact leading spectral distance near its left endpoint. These are additional realization restrictions under the edge cap; the comparison does not enlarge the model to a cycle-mean-only cap.

### 7.2. Consequences for resolvents and for inference of operators

At any fixed nontrivial open-edge point, Section 3 controls the response to an additive residual in stationary \(L^2\). A perturbation \(E\) with \(\|E\|\lt \varepsilon_0\) cannot create an eigenvalue at the target, because \(s_{\min}(T+E-\phi_\beta(z)I)\ge s_{\min}(T-\phi_\beta(z)I)-\|E\|>0\). This conclusion permits arbitrary perturbations in the canonical norm; it does not assert that such perturbations remain Markov generators.

For fixed matrix data, Sections 5–6 distinguish local edge constraints and contractivity from simultaneous global stationarity. The exact positive operator distances in Section 6 are exclusion certificates even for candidates passing the simpler necessary conditions. They are not bounds on how far the candidate's unordered spectrum lies from all realizable spectra. Centered observables require the joint stationary-vector limit in (5.11), which is essential when a component loses all stationary mass.

### 7.3. Reproducible finite diagnostics

The companion Python programs use exact rational arithmetic for the obstruction identities and deterministic numerical checks for the reservoir limits, path spectra, support functions, and the circulant extremizers. The principal diagnostic uses seed 271126, dimensions 3 through 8, and 30 balanced-flow samples per dimension for the singular-value inequality. It also checks path lengths 1 through 8 and the four-state attaining family at several values of \(\beta\) and the edge parameter. The inverse-distance diagnostic checks the physical formula and irreducible attaining certificates separately.

The exact identities and finite diagnostics supplement the written proofs. Sampling does not verify universal quantifiers, independent novelty, or optimality. In particular, the endpoint lower bound is established by the limiting contraction argument, not by observing the circulant family in a finite search. Reproduction commands and detailed outputs accompany the manuscript.

## 8. Limits of the conclusions

The explicit singular-value theorem treats the nontrivial edges \(b,d\ge2\). Appendix A retains the qualitative spectral exclusion on edges incident to 1, but an explicit sharp singular-value law there is not established. The uniform gap constant in Section 3 has deliberately conservative dependence on dimension and distance along the edge. The exact four-state coefficient in Section 4 is a **spectral-distance** coefficient at the period-two endpoint, for each fixed \(\beta\); it is not a sharp pseudospectral coefficient or a uniform joint limit in \((\beta,t)\). The other endpoint is not assigned an unproved sharp law.

The complete matrix compactification in Section 5 and the distances in Section 6 concern specified canonical stationary-square-root coordinates. They leave the full nonconvex inverse spectral region open. All thermodynamic assertions retain the edge-flow cap and exact escape normalization. The broader cycle-mean-affinity assumption of [2] is not covered by the new quantitative results. The literature comparison uses the full sources specified below and does not certify exhaustive priority. For [7], the main-text theorem statements, corollaries, and proof sketch were compared; separate supplemental arguments were not inspected. No claim is made about stronger unstated consequences of that work.

## References

[1] G.-H. Xu, A. Kolchinsky, J.-C. Delvenne, and S. Ito, *Thermodynamic Geometric Constraint on the Spectrum of Markov Rate Matrices*, Physical Review Letters **135**, 257102 (2025). [DOI: 10.1103/z4t2-18cx](https://doi.org/10.1103/z4t2-18cx). Author full text: [arXiv:2507.08938v2](https://arxiv.org/html/2507.08938v2). The ellipse, numerical-range interpretation, and supplementary Levinger reduction were compared.

[2] A. Kolchinsky, N. Ohga, and S. Ito, *Cycle affinity and winding localize eigenvalues of Markov generators*, [arXiv:2605.15884v3](https://arxiv.org/html/2605.15884v3) (2026). The comparison uses the versioned full text, especially Theorems 1 and 3–5 and Supplement 6. Publisher identifier: [DOI: 10.1103/dhmz-wlwh](https://doi.org/10.1103/dhmz-wlwh). No volume or article number is inferred from an acceptance record.

[3] M. Adam and J. Maroulas, *The generalized Levinger transformation*, Journal of Computational and Applied Mathematics **233**, 3018–3029 (2010). [DOI: 10.1016/j.cam.2009.11.051](https://doi.org/10.1016/j.cam.2009.11.051). Author preprint: [arXiv:0712.3883](https://arxiv.org/pdf/0712.3883).

[4] S. Kirkland, *Eigenvalues for stochastic matrices with a prescribed stationary distribution*, Electronic Journal of Linear Algebra **39**, 556–571 (2023). [DOI: 10.13001/ela.2023.7971](https://doi.org/10.13001/ela.2023.7971). [Publisher full text](https://journals.uwyo.edu/index.php/ela/article/download/7971/6411/18315).

[5] D. N. Munger, A. L. Nickerson, and P. Paparella, *Demystifying the Karpelevič theorem*, [arXiv:2309.03849v5](https://arxiv.org/html/2309.03849v5). The classical stochastic spectral region and Farey parameterization provide context.

[6] S. Kirkland and H. Šmigoc, *Stochastic matrices realising the boundary of the Karpelevič region*, Linear Algebra and its Applications **635**, 116–138 (2022). [DOI: 10.1016/j.laa.2021.11.016](https://doi.org/10.1016/j.laa.2021.11.016); [author preprint](https://arxiv.org/abs/2110.01040). Bibliographic and abstract-level comparison only.

[7] R. Xu and C. Meng, *Kinetic heterogeneity tightens thermodynamic bounds on spectra of Markov cycles*, [arXiv:2608.22934v2](https://arxiv.org/abs/2608.22934v2) (3 October 2026). [Versioned main text](https://arxiv.org/html/2608.22934v2). The single-ring setup, Theorem 1, Corollaries 1–3, proof sketch, and discussion were compared; separate supplemental arguments were not inspected.

## Appendix A. Complete boundary classification and earlier bounds

The qualitative exposed-face classification and the earlier quantitative estimates are retained here with proofs. The basic cycle and path tools are classical; their use is distinguished from the additional results in Sections 3–6.

### A.1. Model, normalization, and the stationary transformation

Let Q be an irreducible row generator on n states, where n is at least three. Its stationary probability pi is strictly positive. Let

\[
\alpha=\max_i(-Q_{ii})>0,
\qquad 0\lt \beta\lt 1,
\]

and impose the stationary edge-flow cap

\[
|\pi_iQ_{ij}-\pi_jQ_{ji}|
\le\beta(\pi_iQ_{ij}+\pi_jQ_{ji}),\qquad i\ne j.
\tag{A.1}
\]

Zero edges are permitted. This is an upper cap, not a requirement that some edge saturate it. In the normalized variables

\[
P=I+Q/\alpha,\quad D=\operatorname{diag}(\pi),\quad
P^*=D^{-1}P^TD,
\]

both P and its stationary adjoint are stochastic, with stationary pi, and \(\min_i P_{ii}=0\). Define

\[
S=\frac{P+P^*}{2}+\frac{P-P^*}{2\beta},\qquad
A=D^{1/2}SD^{-1/2},\quad T=D^{1/2}PD^{-1/2}.
\tag{A.2}
\]

Condition (A.1) makes S nonnegative. It is stochastic and stationary for pi; its diagonal equals that of P. Conversely, a stochastic S with positive stationary pi and minimum diagonal zero gives

\[
P=\frac{1+\beta}{2}S+\frac{1-\beta}{2}S^*,
\qquad
T=\frac{1+\beta}{2}A+\frac{1-\beta}{2}A^T,
\tag{A.3}
\]

and satisfies (A.1). A strongly connected S gives an irreducible P. Write

\[
\phi_\beta(w)=\Re w+i\beta\Im w.
\]

For every unit Euclidean x, or equivalently \(f=D^{-1/2}x\) of unit stationary norm,

\[
x^*Tx=\phi_\beta(x^*Ax),\qquad
\langle f,Pf\rangle_\pi
=\phi_\beta(\langle f,Sf\rangle_\pi).
\tag{A.4}
\]

The stationary inner product is conjugate-linear in the first argument. The generator quotient is therefore \(\alpha(\phi_\beta(w)-1)\).

Let \(R_n\) be the set of roots of unity of order at most n and let \(K_n=\operatorname{conv}(R_n)\). In the normalized, uncompressed plane, let \(E\) be the union of \(\phi_\beta^{-1}(\operatorname{spec} P)\) over the stated generator class, let \(N\) be the union of its uncompressed stationary numerical ranges, and let \(N_0\) be the analogous union restricted to stationary mean-zero observables. All closures below keep n and beta fixed and retain the exact maximal-escape normalization.

### A.2. Balanced flows, Fourier masses, and Farey geometry

The flow \(F_{ij}=\pi_i S_{ij}\) has row and column sums pi. Any finite nonnegative balanced flow decomposes as

\[
F=\sum_C\omega_C F_C,\qquad \omega_C>0,
\]

where C ranges over simple directed cycles, including loops, and each \(F_C\) puts unit flow on its cycle edges. One proves this by following positive edges until a cycle occurs, subtracting the minimum edge flow on that cycle, and repeating. Balance ensures that following a positive incoming edge never terminates at a vertex without a positive outgoing edge; each subtraction removes at least one positive edge.

For a complex observable f,

\[
\|f\|_\pi^2
=\sum_C\omega_C\sum_{i\in C}|f_i|^2,
\qquad
\langle f,Sf\rangle_\pi
=\sum_C\omega_C\sum_{i\in C}\overline{f_i}f_{\operatorname{next}_C(i)}.
\tag{A.5}
\]

The cyclic shift on a cycle of length ell is unitary in counting measure. Its orthonormal Fourier eigenmodes have eigenvalues among the ell-th roots of unity. Thus, for unit f, its global quotient is a convex combination of roots in \(R_n\). If theta is a supporting direction and

\[
h=\max_{w\in K_n}\Re(e^{-i\theta}w),
\]

the exact nonnegative defect identity is

\[
h\|f\|_\pi^2-\Re(e^{-i\theta}\langle f,Sf\rangle_\pi)
=\sum_C\omega_C\sum_{w^{|C|}=1}
\bigl(h-\Re(e^{-i\theta}w)\bigr)
\|P_{C,w}f_C\|_2^2.
\tag{A.6}
\]

Here the projection is orthogonal in counting measure. On an exposed edge \([u,v]\), equality forces every nonzero Fourier mode on every positive-weight cycle to have eigenvalue u or v.

Write consecutive circular Farey vertices as

\[
u=e^{2\pi ia/b},\qquad v=e^{2\pi ic/d},
\]

with reduced fractions and with denominator one at the vertex 1. In increasing Farey order their determinants satisfy \(bc-ad=1\); their denominators are coprime and \(b+d>n\). The angular gap is \(2\pi/(bd)\), and the supporting value is

\[
h=\cos\frac{\pi}{bd}.
\]

If both denominators are at least two, then \(bd\ge b+d>n\), so no cycle of length at most n supports both distinguished roots. Also \(h>\cos(\pi/n)\). The two edges incident to 1 instead have the other endpoint \(\exp(\pm 2\pi i/n)\) and supporting value \(\cos(\pi/n)\).

### A.3. Retained convex envelope and attainment theorem

**Theorem A.1.** The sets \(\mathcal E,\mathcal N,\mathcal N_0\) are contained in \(K_n\), and their closed convex hulls all equal \(K_n\). Every vertex of \(K_n\) belongs to E and to the closure of \(N_0\).

For adjacent vertices of denominators b,d and every \(0\lt t\lt 1\), put \(z=tu+(1-t)v\). Then:

1. The point z belongs to \(N_0\) and N if and only if \(b+d=n+1\).
2. If \(b+d>n+1\), z does not belong even to the closure of N.
3. No open edge point z belongs to the closure of E.

The constructions in the first item are irreducible and have maximal escape exactly one. The theorem classifies exposed edges; it does not determine the full nonconvex spectral region or the full numerical-range union.

Containment follows from (A.5)–(A.6). We first give the attaining constructions; the exclusions are proved in A.4–A.6.

#### A.3.1. A short edge with neither endpoint equal to 1

Suppose \(b,d\ge 2\) and \(b+d=n+1\). Take a directed b-cycle and a directed d-cycle sharing one vertex and otherwise disjoint. Give them flow weights \(t/b\) and \((1-t)/d\). The resulting row sums form a positive probability pi. Let S be the corresponding stochastic matrix.

Set the observable equal to consecutive powers of u on the first cycle and consecutive powers of v on the second, with value one at the common vertex. Every value has modulus one. Each cycle sum is zero, so (A.5) gives

\[
\langle\mathbf1,f\rangle_\pi=0,\quad
\|f\|_\pi=1,\quad
\langle f,Sf\rangle_\pi=tu+(1-t)v.
\]

The support is strongly connected, and there are no loops, so S has zero diagonal. Equations (A.2)–(A.4) produce the required admissible chain and centered quotient.

#### A.3.2. An edge incident to 1

Let \(u=\exp(\pm 2\pi i/n)\) and \(g_j=u^j\), with j from zero to n minus one. Let nu give mass one half to states zero and one. For \(0\lt r\le 1\), set

\[
\pi_j=r/n+(1-r)\nu_j,\quad s=r/n,
\]
\[
S_{j,j+1}=s/\pi_j,\qquad S_{jj}=1-s/\pi_j,
\]

with cyclic indexing. The cycle flow is s on every edge; loops supply the remaining flow. Because n is at least three, a state outside the support of nu has zero diagonal. Thus the maximal escape is exactly one.

Let \(\mu=\sum \pi_j g_j=(1-r)(1+u)/2\) and \(f_j=g_j-\mu\). Then f is centered and has squared stationary norm \(1-|\mu|^2\). A direct telescoping sum gives

\[
\frac{\langle f,Sf\rangle_\pi}{\|f\|_\pi^2}
=1+\frac{r}{1-|\mu|^2}(u-1).
\tag{A.7}
\]

The coefficient is continuous, equals one at r equal to one, and tends to zero as r decreases to zero because \(|(1+u)/2|\lt 1\). It belongs to \([0,1]\): indeed \(|\mu|^2\le (1-r)^2\le 1-r\). The intermediate value theorem therefore realizes every open point of the edge, and also shows that 1 lies in the closure of \(N_0\).

#### A.3.3. Every root vertex

For a root of order ell between two and n, partition the n states into ell nonempty classes. Move from each class uniformly into the next class. The stationary measure gives total mass \(1/\ell\) to each class, uniformly within it. A root-mode observable constant on each class is centered, and S and its stationary adjoint act on it by opposite cyclic shifts. Thus P has eigenvalue \(\phi_\beta(u)\). Its diagonal is zero and its support is strongly connected. The vertex 1 is always the stationary eigenvalue. Together with (A.7), this proves the convex-hull assertion.

The vertex 1 itself is not a centered quotient of an irreducible chain: equality in the symmetric stationary Dirichlet form forces the observable to be constant, which is incompatible with nonzero norm and mean zero.

### A.4. Limiting stationary similarities and cemetery paths

This argument retains the treatment of sequences in which stationary masses vanish. Let

\[
A^{(m)}=\operatorname{diag}(\sqrt{\pi^{(m)}})
S^{(m)}\operatorname{diag}(\pi^{(m)})^{-1/2},
\]

where the stationary probabilities are positive and \(\min_i S_{ii}^{(m)}=0\). Stationarity and stochasticity imply

\[
0\le A_{ij}^{(m)}
\le\min\!\left\{
\sqrt{\pi_i^{(m)}/\pi_j^{(m)}},
\sqrt{\pi_j^{(m)}/\pi_i^{(m)}}\right\}\le1.
\tag{A.8}
\]

Pass to a subsequence for which A converges and every stationary-mass ratio has a limit in the extended positive half-line. Indices whose ratios tend to a finite strictly positive number form equivalence classes B. Equation (A.8) makes the limiting matrix block diagonal across these classes. Within a class choose a reference k and put

\[
v_i=\lim_m\sqrt{\pi_i^{(m)}/\pi_k^{(m)}}>0.
\]

The limiting block satisfies

\[
A_Bv\le v,\qquad A_B^Tv\le v.
\tag{A.9}
\]

If B is the entire state set, both inequalities are equalities. The limit also has minimum diagonal zero.

For a block define \(F_{ij}=v_i(A_B)_{ij} v_j\). Its row deficits and column deficits relative to \(v_i^2\) are nonnegative and have the same total. Adjoin a cemetery vertex zero, direct each row deficit from i to zero, and direct each column deficit from zero to i. The resulting flow is balanced. Decompose it into simple cycles as in A.2 and evaluate observables with value zero at the cemetery vertex.

A cycle avoiding zero contributes an ordinary cycle shift. A cycle containing zero contributes a directed path on k ordinary vertices, with \(k\le |B|\). Formula (A.5) remains valid, with the denominator \(\sum_i v_i^2|f_i|^2\) and with path shifts included. For a vector x in the block use \(f_i=x_i/v_i\).

For the k-vertex path shift J, the Hermitian matrix

\[
\frac{e^{-i\theta}J+e^{i\theta}J^T}{2}
\]

is unitarily similar to the tridiagonal matrix with off-diagonal entries one half. Its maximal eigenvalue is \(\cos(\pi/(k+1))\), by the sine eigenbasis. Equality holds exactly for vectors

\[
f_j=c\,e^{i\theta j}\sin\frac{j\pi}{k+1},
\qquad j=1,\ldots,k.
\tag{A.10}
\]

In a proper block \(|B|\le n-1\), so every path support value is at most \(\cos(\pi/n)\). A full block has no deficits and hence no cemetery paths. Accordingly, at the support normal of any nontrivial Farey edge, every nonzero path contribution is strictly below the edge value. Equality in the global support inequality therefore forces the observable to vanish identically on every positive-weight path.

### A.5. Exclusion of long correlation chords

Suppose \(b+d>n+1\) and a sequence of numerical-range quotients tends to \(z=tu+(1-t)v\) with \(0\lt t\lt 1\). Apply A.4 and pass also to a convergent sequence of unit Euclidean vectors. In the limit, support equality forces all nonzero cycle modes to have root u or v, and all path restrictions to vanish. Both root types occur, since the quotient is an interior edge point.

If the two types occur in different blocks, their supports require at least \(b+d\) states, a contradiction. In a common block, one nonzero u-cycle supplies b distinct nonzero observable values of the form \(\gamma u^j\), and one nonzero v-cycle supplies d distinct values \(\tau v^k\). The two sets can have at most one common value. Otherwise, dividing two distinct common values would give a nontrivial root of unity whose order divides both b and d, contradicting their coprimality. Their union therefore contains at least \(b+d-1>n\) distinct values. This is again impossible on n states.

Thus no open long chord belongs to the closure of N. Farey adjacency gives \(b+d\ge n+1\); combined with the constructions in A.3, this proves the exact numerical-range classification in Theorem A.1.

### A.6. Exclusion of every open spectral chord

Suppose eigenvalues of \(T^{(m)}\) tend to \(\phi_\beta(z)\), where z is an interior edge point. Choose unit eigenvectors and take the subsequences from A.4. The limiting vector is an eigenvector of the limiting block-diagonal T. Choose a block on which it is nonzero. Its quotient for A is z by (A.4), so the support equality conditions apply separately on that block.

#### A.6.1. Both endpoints have nontrivial order

At every nonzero coordinate f_i there is no positive cemetery path. Every positive cycle through i has exactly one available root type. If \(p_i\) is the fraction of its cycle weight of u-type, reconstruction of the eigenvalue equation gives

\[
\phi_\beta(z)f_i
=\bigl[p_i\phi_\beta(u)+(1-p_i)\phi_\beta(v)\bigr]f_i.
\]

The total cycle weight through i equals \(v_i^2\), because paths are absent there. Injectivity of \(\phi_\beta\) gives \(p_i=t\). Both cycle types therefore have positive weight at every nonzero coordinate. A successor of each type multiplies the observable by u or v, respectively. The finite set of nonzero observable values is closed under multiplication by both roots, and hence contains at least bd distinct values starting from any one of them. Since \(bd>n\), this is impossible.

#### A.6.2. An edge incident to 1: a full limiting block

Let \(u=\exp(\pm 2\pi i/n)\) and \(z=1+t(u-1)\), with \(0\lt t\lt 1\). If the chosen block is full, there are only ordinary cycles. An interior edge quotient requires a nonzero u-mode, necessarily on an n-cycle. Along that cycle,

\[
f_j=a+c u^j,\qquad c\ne0.
\]

These n values are pairwise distinct. Any shorter positive cycle supports only root 1 and must have constant restriction; it can therefore only be a loop. Every other positive n-cycle has the same arithmetic mean a and the same successor rule \(f_{\mathrm{next}}-a=u(f_i-a)\), so it is the same ordered n-cycle. Thus the stationary flow is a single directed n-cycle of weight s, plus loops.

Write its step probabilities as \(q_j=s/\pi_j\). They are positive and satisfy \(\max q_j=1\) by the exact minimum-diagonal condition. Using (A.3), the eigenvalue equation, after canceling the nonzero number \(\phi_\beta(u)-1\), reads

\[
t(a+c u^j)=q_j c u^j
\qquad\text{for every }j.
\tag{A.11}
\]

All q_j are real. Since u is nonreal, the numbers \((a/c)u^{-j}\) cannot all be real unless a is zero. Equation (A.11) then forces every q_j to equal t, contradicting \(\max q_j=1\). No division by f_j is used, so a possible zero coordinate causes no exception.

#### A.6.3. An edge incident to 1: a proper limiting block

A proper block cannot support root u on an ordinary cycle. Its quotient differs from 1, so a nonzero path contribution is necessary. The supporting value is \(\cos(\pi/n)\); by A.4 equality requires a path of n minus one vertices. The block therefore has exactly that many vertices. On the path its values have the form

\[
f_j=c\,e^{i\theta j}\sin(j\pi/n),\qquad
j=1,\ldots,n-1,\quad \theta=\pm\pi/n.
\]

They are nonzero and have pairwise distinct phases. All positive ordinary cycles must be loops, because root-1 restrictions are constant. Every other positive path must also have length n minus one, and its ordering is uniquely forced by the successive phase increments theta. Hence \(A_B\) has a diagonal and a single directed chain of positive off-diagonal entries.

The corresponding T block has both directions on each chain edge, in the fixed positive ratio \((1+\beta)/(1-\beta)\). A positive diagonal similarity makes it symmetric. It therefore has real eigenvalues, contradicting the nonzero imaginary part of \(\phi_\beta(z)\). This proves exclusion of the remaining edges and completes Theorem A.1.

Because the closures of the bounded spectral and numerical-range unions are closed, every compact subsegment of an open edge has positive distance from the spectral union; long-edge subsegments also have positive distance from the numerical-range union. The exact-escape normalization matters at edges incident to 1: allowing only an escape upper bound would permit lazy cycles with eigenvalues on those chords.

### A.7. Earlier mass-free numerical-range bound on a long edge

For completeness, the earlier explicit numerical-range bound on a long edge is stated and proved here.

**Theorem A.2.** Let S be any n-state stochastic matrix with a positive stationary probability pi; irreducibility and exact escape are not needed. Let \([u,v]\) be a long Farey edge, so \(b+d>n+1\). Fix \(0\lt t\lt 1\), and put

\[
z=tu+(1-t)v,\quad m=\min(t,1-t),\quad
\Delta=|u-v|=2\sin\frac{\pi}{bd},
\]
\[
\eta=\min_{w\in\mathcal R_n\setminus\{u,v\}}
\{h-\Re(e^{-i\theta}w)\}>0.
\]

Every unit-stationary-norm quotient \(\zeta=\langle f,Sf\rangle_\pi\) satisfies

\[
|\zeta-z|>\rho,
\qquad
\rho=\min\!\left\{
\frac{m\Delta}{2(1+2/\eta)},
\frac{\eta m\Delta^2}{128n}
\right\}.
\tag{A.12}
\]

In particular the distance to the closure of the whole quotient union is at least rho, uniformly over arbitrarily small stationary masses.

**Proof.** Let \(\delta=|\zeta-z|\), and let E be the total Fourier mass on all roots except u and v in (A.6). Then \(E\le \delta/\eta\). Let \(p_u,p_v\) be the masses of the two distinguished modes. Expanding the mean from each endpoint gives

\[
|p_u-t|,\quad |p_v-(1-t)|
\le\frac{\delta+2E}{\Delta}.
\]

Assume \(\delta\le \rho\). The first bound in (A.12) implies \(p_u,p_v\ge m/2\). No cycle carries both distinguished roots because \(bd>n\).

On the u-type cycles, the weighted sum of residual norms squared is at most E and the weighted sum of distinguished-mode norms squared is p_u. Some cycle with nonzero u-mode therefore has residual-to-mode squared-norm ratio at most \(E/p_u\). Its distinguished projection is \(\gamma u^j\), and every coordinate error is at most

\[
|\gamma|\sqrt{|C|E/p_u}
\le |\gamma|e,
\qquad e=\sqrt{\frac{2n\delta}{\eta m}}.
\]

Choose a v-type cycle similarly, with projection \(\tau v^k\) and coordinate errors at most \(|\tau|e\). The cycle weights cancel in these ratio estimates, which is why no stationary-mass floor is needed.

Choose one state representative for each of the b distinct u-phases, and one for each of the d distinct v-phases. These two sets of state indices overlap in at least \(b+d-n\ge 2\) states. For two of these states,

\[
|\gamma u^{j_i}-\tau v^{k_i}|
\le e(|\gamma|+|\tau|),\qquad i=1,2.
\]

The second bound in (A.12) gives \(e\le \Delta/8\le 1/4\). The first overlap inequality implies \(|\tau|/|\gamma|\le (1+e)/(1-e)\le 5/3\). Eliminating tau between the two overlap inequalities yields

\[
|u^{j_1-j_2}-v^{k_1-k_2}|\le\frac{16}{3}e.
\]

Both exponent differences are nonzero modulo their orders because the representatives have distinct phases. Coprimality makes the two resulting roots distinct, and both are bd-th roots. Their distance is at least Delta, whereas the last bound is at most \(2\Delta/3\). This contradiction proves (A.12). The physical generator distance is at least \(\alpha \beta \rho\), by the least singular value of the affine compression. The compact-subsegment version follows by using the minimum m on that subsegment. ∎

### A.8. Earlier eigenvalue bound with a stationary-mass floor

An earlier quantitative bound also treats short edges when a positive stationary-mass floor is assumed. The uniform theorem in Section 3 removes that assumption and controls approximate eigenvectors.

**Theorem A.3.** Let S be n-state stochastic with stationary probabilities \(\pi_i\ge p_*>0\), let \(0\lt \beta\le 1\), and let \(P=(1+\beta)S/2+(1-\beta)S^{*}/2\). For any nontrivial Farey edge with endpoints of primitive orders b,d at least two, fix \(0\lt t\lt 1\) and put

\[
z=tu+(1-t)v,\quad m=\min(t,1-t),\quad
L=|\phi_\beta(u)-\phi_\beta(v)|,
\quad \Delta=2\sin\frac{\pi}{bd},
\]

and use the support gap eta from A.7. Every eigenvalue kappa of P satisfies

\[
|\phi_\beta^{-1}(\kappa)-z|>R_*,
\]
\[
R_*=
\min\!\left\{
\frac{mL}{4},
\eta p_*\left(\frac{mL}{32}\right)^2,
\frac{\eta p_*m}{8}
\left(\frac{\Delta}{4(b+d)}\right)^2
\right\}.
\tag{A.13}
\]

**Proof.** Normalize an eigenvector f by \(\|f\|_\pi=1\) and put \(\delta=|\phi_\beta^{-1}(\kappa)-z|\). Its quotient for S is \(\phi_\beta^{-1}(\kappa)\). Project each cycle restriction onto its available distinguished mode, or onto zero if neither mode is available. The total weighted residual energy E satisfies \(E\le \delta/\eta\).

Let p_i and q_i be the u-type and v-type cycle-weight fractions through i, and let \(d_i=1-p_i-q_i\). Cycle reconstruction and Cauchy-Schwarz give

\[
\left|\kappa f_i-
[p_i\phi_\beta(u)+q_i\phi_\beta(v)]f_i\right|
\le3\sqrt{E/\pi_i},\qquad
d_i|f_i|\le\sqrt{E/\pi_i}.
\]

Consequently, for nonzero f_i,

\[
|p_i-t|,\quad |q_i-(1-t)|
\le\frac{\delta}{L}
+\frac{4\sqrt{E/\pi_i}}{L|f_i|}.
\tag{A.14}
\]

Under the assumption \(\delta\le R_*\), the first two bounds in (A.13) imply \(p_i,q_i\ge m/2\) whenever \(|f_i|\ge 1/2\).

For either root r, the cycle-weighted sum of squared successor discrepancies \(|f_{\mathrm{next}}-rf_i|^2\) is at most \(4E\). The total weight of cycles of that type through i is at least \(m \pi_i/2\). Some successor therefore satisfies

\[
|f_j-rf_i|\le\sqrt{\frac{8E}{m\pi_i}}
\le\sqrt{\frac{8E}{mp_*}}.
\tag{A.15}
\]

There is a starting state with \(|f_{i_0}|\ge 1\), since the stationary norm is one. Follow up to b minus one u-steps and d minus one v-steps. The third bound in (A.13) makes each error in (A.15) at most \(\Delta/[4(b+d)]\). Every path has total error at most \(\Delta/4\); thus intermediate amplitudes stay at least one half and the induction remains valid.

The bd target values \(u^j v^k f_{i_0}\) are distinct and separated by at least Delta, because b,d are coprime and \(|f_{i_0}|\ge 1\). Every target has a selected state within \(\Delta/4\), so two targets cannot use the same state. This forces \(bd>n\) distinct states on an n-state space, a contradiction. The physical distance is at least \(\alpha \beta R_*\) after generator rescaling. ∎

### A.9. Retained limitations and attribution boundaries

The qualitative theorem keeps the exact maximal-escape normalization and treats vanishing stationary masses. The first quantitative bound treats long numerical-range edges without a mass floor. The second treats every nontrivial spectral edge with a mass floor. None of these earlier results determines the entire nonconvex region, an optimal dimension-dependent exclusion constant, or a cycle-mean-only affinity analogue. The conclusions here retain those precise scopes; Sections 3–6 contain the additional quantitative and realizability results.
