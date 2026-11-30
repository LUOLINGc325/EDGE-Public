# Driving rank and self-stress control stability in adaptive flow networks

Research manuscript v2 — 29 November 2026

## Abstract

We study a finite hydraulic network whose positive conductances adapt to the mean squared edge flows. The source second moment is fixed during adaptation and has rank r. For arbitrary connected graphs, arbitrary positive edge gains, and every positive response exponent γ, we identify the complete linearized spectrum with that of −I+2γA, where A is the entrywise product of a weighted cycle projection and the correlation matrix of pressure differences. This gives the necessary condition r>2γ for a cyclic positive equilibrium to be locally exponentially stable. Uniform-gain, uniform-conductance networks with any prescribed positive number of cycles attain the bound. We identify the unit eigenspace of A with self-stresses of the pressure framework. At γ=1/2, if a positive equilibrium exists, all positive equilibria for the same data form exactly one bounded, relatively open affine self-stress fiber. Subdivision of every connected cyclic base graph attains the rank bound with uniform gains and conductances, while preserving its cycle space and allowing new internal sources. For a fixed cyclic cactus topology, the exact best spectral decay margin is 1−2γ/min(r,girth−1) under source and edge-length design. The results concern the averaged, fixed-source model and positive equilibria; they do not assert global topology selection or stability of the unaveraged forcing problem.

## 1. Problem, prior results, and contribution

A conduit that carries a larger root-mean-square flow can adapt by increasing its conductivity. Such models describe a simplified feedback mechanism in biological and geophysical transport networks. The distinction between a time-varying scalar amplitude and several independent spatial forcing patterns is already established in the literature.

Waszkiewicz et al. [1] analyze geometric forcing constraints for a single triangular loop, principally at the square-root response. Lonardi et al. [2] relate the source second-moment rank to tree and loop outcomes; their higher-rank comparison is numerical. Multi-commodity shared-infrastructure adaptation and the possibility of advantageous loops were developed in [3]. The square-root Physarum model, its Lyapunov structure, and flow–pressure optimization duality were studied rigorously in [4]. These ingredients are background, not claims of this paper.

Our question is more specific: for a given positive equilibrium on an arbitrary graph, how do the number of independent source patterns and the simultaneous geometry of all pressure differences constrain the full adaptation spectrum? The question is formulated here from that literature; no preceding author is claimed to have stated our precise inequality as a conjecture.

The statements proved below are the joint spectral formula; the sharp rank–response obstruction, including attainment on subdivisions of arbitrary connected cyclic base graphs; local cycle-span obstructions; the exact self-stress identification and complete critical positive-equilibrium fiber; and an optimal stability-margin classification for each fixed cactus topology. The affine-fiber argument is a direct structural consequence of known convex duality, integrated here with the spectral result; it is not presented as a new variational principle. Standard projection algebra, Gram matrices, and rigidity theory are used explicitly. In the frequently studied interval 1/2<γ<1, the integer rank obstruction distinguishes r=1 from r≥2; the self-stress test carries additional geometric information. Higher rank thresholds occur for larger response exponents.

## 2. Fixed-source hydraulic model

Let G be a finite connected loopless undirected graph, with n≥2 vertices and m edges. Parallel edges are permitted; the sharp examples below can be chosen simple. Choose an orientation and let B be its n-by-m incidence matrix, with +1 at an edge's tail and −1 at its head. Write b_e for column e. Let H={x:1ᵀx=0}.

For positive conductances g=(g_e), put W=diag(g) and L_g=BWBᵀ. On H, L_g is positive definite. Its inverse on H, extended by zero on the constant vectors, is denoted L_g†. All inverse derivatives below are ordinary derivatives of an invertible finite matrix on the fixed space H.

Fix F∈R^{n×r}, with 1ᵀF=0 and rank F=r≥1. Its columns are independent source patterns. Thus r≤n−1. The raw source second moment is Σ=FFᵀ. This includes any mean-source contribution: it is not necessarily the centered covariance. Equivalently, take a random vector ξ with E[ξξᵀ]=I_r and source s=Fξ. A finite realization is ξ=±√r e_j with probability 1/(2r) for each sign and j.

Define

$$
X=L_g^\dagger F,\qquad d_e=b_e^\top X,\qquad
 h_e=\|d_e\|,\qquad q_e=g_e d_e.
$$

The rows of X are a pressure framework in R^r, not the physical positions of the vertices. Edge e has mean squared flow

$$
S_e(g)=\|q_e\|^2=g_e^2h_e^2.
$$

Changing the factor F by a right orthogonal matrix does not change these quantities or the results.

For fixed a_e>0 and γ>0, consider

$$
\dot g_e=a_e S_e(g)^\gamma-g_e.                       \tag{2.1}
$$

The data F and a remain fixed when this vector field is differentiated. A positive equilibrium g* has every g*_e>0 and consequently h_e>0. The vector field is smooth in a neighborhood of such an equilibrium.

Equation (2.1) also accommodates a common material response with edge lengths. If the conductivity is k_e and length is ℓ_e>0, conductance is g_e=k_e/ℓ_e. The law $\dot k_e=a\langle Q_e^2\rangle^\gamma-k_e$ becomes (2.1) with a_e=a/ℓ_e. Arbitrary positive a_e therefore have to be disclosed as edge parameters or chosen lengths; they are not silently assumed uniform.

Throughout, strict linear stability means that all Jacobian eigenvalues have negative real part. For this smooth finite-dimensional system it is equivalent to local exponential stability. A zero eigenvalue alone gives neither nonlinear instability nor nonlinear asymptotic stability.


### Relation to two neighboring adaptation laws

For clarity, equality of equilibria and equality of entire trajectories are different claims. In the conductivity variable μ_e=ℓ_eg_e, the slow-adaptation law in [2] has the form
$\dot\mu_e=S_e(\mu)/\mu_e^\eta-\mu_e$.
When η+1>0, setting γ=1/(η+1) and a_e=1/ℓ_e in (2.1) gives the same positive equilibria. At a shared equilibrium their Jacobians satisfy

$$
J_{\mathrm{[2]}}=(\eta+1)J_{\mathrm{(2.1)}}.
$$

Both matrices here use the same conductivity coordinates, or both use the same conductance coordinates. Indeed S_e=μ_e^{η+1} at equilibrium; differentiating gives
$\mu_e^{-\eta}\,dS_e-(\eta+1)\,d\mu_e$ for [2] and
$(\eta+1)^{-1}\mu_e^{-\eta}\,dS_e-d\mu_e$ for (2.1). Thus strict stability and eigenspaces transfer, with a positive change in linearized time scale, without a claim of identical nonlinear trajectories.

The shared-conductivity model in [3] is
$\dot\mu_e=\mu_e^{\beta-2}S_e-\mu_e$.
It is the preceding law with η=2−β. Accordingly γ=1/(3−β) and the Jacobian factor is 3−β. The usual range 0<β<2 corresponds to 1/3<γ<1. The extension here to arbitrary γ>0 is mathematical and does not assert that every such exponent describes a measured hydraulic material.

## 3. Projection and pressure correlation

All quantities in this section are evaluated at a fixed positive equilibrium unless stated otherwise. Set

$$
T=B^\top L_g^\dagger B,\quad
 P=W^{1/2}TW^{1/2},\quad C=I-P,\quad
 u_e=d_e/h_e,\quad R_{ef}=u_e\cdot u_f,
$$

and use $\circ$ for entrywise matrix product. Define

$$
K=P\circ R,\qquad A=C\circ R.
$$


### Lemma 3.1 — The hydraulic cut and cycle projections

P is the orthogonal projection onto im(W^{1/2}Bᵀ). C is the orthogonal projection onto ker(BW^{1/2}). Their ranks are n−1 and c=m−n+1, respectively.

Proof. Symmetry follows from symmetry of L_g†. Multiplication gives

$$
P^2=W^{1/2}B^\top L_g^\dagger L_gL_g^\dagger BW^{1/2}=P,
$$

because every column of B belongs to H. Its image is the displayed cut space: inclusion is immediate, and for y∈H,
$P W^{1/2}B^\top y=W^{1/2}B^\top y$.
Connectedness gives rank B=n−1. The orthogonal complement is the stated kernel. ∎

### Lemma 3.2 — Positivity, contraction, trace, and rank

The matrices A and K are positive semidefinite, A+K=I, and

$$
0\preceq A\preceq I,\qquad \operatorname{tr}A=c,\qquad
 \operatorname{rank}A\le rc.                            \tag{3.1}
$$


Proof. R is a Gram matrix of unit vectors in R^r. If a positive semidefinite matrix M has a Gram factor $M_{ef}=v_e\cdot v_f$, then $M\circ R$ is the Gram matrix of $v_e\otimes u_e$. Apply this to P and C. Also $(P+C)\circ R=I\circ R=I$. Since R_ee=1, tr A=tr C=c. A Gram factor for C can be chosen with c columns, so its tensor Gram factor with the r-dimensional u_e has at most cr columns. This proves the rank bound, including c=0. ∎

## 4. Exact adaptation spectrum

### Theorem 4.1 — Full positive-equilibrium spectrum

Let $J_{\log}$ be the Jacobian of the log-conductance dynamics at g*. With

$$
D=\operatorname{diag}(\sqrt{g_e}\,h_e),
$$

one has the exact similarity

$$
D J_{\log}D^{-1}=-I+2\gamma A
                 =(2\gamma-1)I-2\gamma K.              \tag{4.1}
$$

Consequently the eigenvalues are real and are exactly

$$
-1+2\gamma\lambda_i(A).                               \tag{4.2}
$$

Strict linear stability is equivalent to

$$
2\gamma\lambda_{\max}(A)<1.                           \tag{4.3}
$$

The same eigenvalues apply to the original conductance coordinates.

Proof. Differentiate $L_gX=F$ while keeping F fixed. Since X is centered,

$$
\frac{\partial X}{\partial g_f}
   =-L_g^\dagger b_f d_f,\qquad
 \frac{\partial d_e}{\partial g_f}=-T_{ef}d_f.
$$

Using $S_e=g_e^2h_e^2$ gives

$$
\frac{\partial\log S_e}{\partial\log g_f}
 =2\delta_{ef}-2g_fT_{ef}\frac{d_e\cdot d_f}{h_e^2}.    \tag{4.4}
$$

For z_e=log g_e, the vector field is $a_eS_e^\gamma/g_e-1$. At equilibrium its first term equals one. Thus

$$
(J_{\log})_{ef}=(2\gamma-1)\delta_{ef}
   -2\gamma g_fT_{ef}\frac{d_e\cdot d_f}{h_e^2}.
$$

Multiplication by D on the left and D^{-1} on the right changes the second matrix to P∘R. This proves (4.1); it is a similarity, not an entrywise equality between $J_{\log}$ and the symmetric matrix. The original-coordinate Jacobian is
$\operatorname{diag}(g)J_{\log}\operatorname{diag}(g)^{-1}$.
The spectral and stability conclusions follow. ∎

For a tree c=0 and A=0, so every positive equilibrium has all eigenvalues −1 for every γ>0. For every graph, γ<1/2 makes every positive equilibrium strictly stable, since λ_max(A)≤1. These are local statements conditional on the existence of a positive equilibrium.

## 5. A sharp driving-rank obstruction

### Theorem 5.1 — Necessary rank for stable cycles

If G contains a cycle, then

$$
\lambda_{\max}(A)\ge 1/r.
$$

In particular, a locally exponentially stable positive equilibrium necessarily satisfies

$$
r>2\gamma.                   \tag{5.1}
$$


Proof. Now c>0 and tr A=c>0. Let k=rank A. Its k positive eigenvalues sum to c, so λ_max(A)≥c/k. Lemma 3.2 gives k≤rc, hence c/k≥1/r. Combining this with (4.3) proves the strict inequality. If r=2γ, the argument only guarantees a nonnegative Jacobian eigenvalue and excludes exponential stability. It does not resolve nonlinear behavior at equality. ∎

A further bound following from the same data is λ_max(A)≥c/m. These inequalities are necessary for any individual instance. They are not a sufficiency test for a prescribed graph and prescribed F.

### Theorem 5.2 — Uniform sharpness with arbitrarily many cycles

For every integer r≥1, every integer c≥1, and every γ>0, there is a finite simple connected cactus graph, a fixed rank-r source factor F, and a_e=g*_e=1 on all edges such that g* is an equilibrium for every γ and

$$
\operatorname{spec}J=\{-1+2\gamma/r\text{ with multiplicity }rc;
                      -1\text{ with multiplicity }m-rc\}. \tag{5.2}
$$

It is locally exponentially stable exactly when r>2γ.

Proof for r≥2. Let ℓ=r+1. Choose ℓ unit vectors v_1,…,v_ℓ in R^r with

$$
\sum_jv_j=0,\qquad v_i\cdot v_j=-1/r\quad(i\ne j).
$$

For example, the scaled centered standard basis vectors in the r-dimensional subspace of R^{r+1} orthogonal to 1 have these properties. Form a directed ℓ-cycle. Assign successive vertex pressures by partial sums so that its edge differences are v_1,…,v_ℓ. The zero sum closes the cycle and the differences span R^r.

Glue c copies at articulation vertices, translating each pressure framework to agree at the shared vertex. All conductances and gains are one. Center X and put F=L_GX. Then rank F=r, its columns are balanced, and every edge has squared flow norm one. Thus (2.1) vanishes for all γ.

The graph's cycle space is the orthogonal direct sum of the edge-disjoint single-cycle spaces. On each cycle its projection is $11^\top/\ell$. The pressure Gram block is
$R_0=(\ell/r)I-(1/r)11^\top$.
Therefore each A block is R_0/ℓ, with eigenvalues 1/r of multiplicity r and zero of multiplicity one. Entries between distinct cycle blocks vanish regardless of correlations between their directions. Equation (4.2) proves the assertion.

For r=1 use a four-cycle with successive scalar pressure differences +1,+1,−1,−1. Its direction Gram matrix is ssᵀ, s=(1,1,−1,−1), and its A block is ssᵀ/4, a rank-one projection. Glue c copies as before. The same spectrum follows. This avoids treating a two-edge multicycle as a simple graph. ∎

Thus there is no upper bound on the number of stable cycles depending only on r and γ when r>2γ and the graph and forcing may be designed. This does not contradict ensemble-dependent empirical correlations between rank and loop count.


### Theorem 5.3 — Scaling mode, density, and local cycle obstructions

The positive vector z with entries $z_e=\sqrt{g_e}h_e$ satisfies Az=0. If c>0, then

$$
\lambda_{\max}(A)\ge
 \frac{c}{\min(rc,m-1)}.
                                                               \tag{5.3}
$$

For any simple cycle $\mathcal C$, let $s_{\mathcal C}$ be the dimension of the span of its pressure differences. Then

$$
\lambda_{\max}(A)\ge 1/s_{\mathcal C},\qquad
 1\le s_{\mathcal C}\le\min(r,|\mathcal C|-1).             \tag{5.4}
$$

Thus strict stability requires $2\gamma< s_{\mathcal C}$ on every simple cycle. In particular, a triangular cycle precludes strict stability for γ≥1, regardless of the total source rank.

Proof. For each coordinate j, the edge vector with entries $\sqrt{g_e}(d_e)_j$ belongs to the cut space and is fixed by P. Therefore

$$
(Kz)_e
 =u_e\cdot\sum_f P_{ef}\sqrt{g_f}d_f
 =u_e\cdot\sqrt{g_e}d_e=z_e.
$$

This proves Az=0. Since z is nonzero, rank A≤m−1; use the trace argument from Theorem 5.1 to get (5.3).

Give the chosen cycle a cyclic orientation. In the globally chosen edge orientation let σ_e be +1 or −1 according to agreement with that cyclic direction. Define v_e=σ_e/$\sqrt{g_e\sum_{f\in\mathcal C}1/g_f}$ on the cycle and zero off it. Then $\|v\|=1$ and $BW^{1/2}v=0$. Because C is the orthogonal cycle projection, $C-vv^\top\succeq0$. Taking its entrywise product with R preserves positivity by the tensor Gram argument. Hence

$$
A\succeq \operatorname{diag}(v)R\operatorname{diag}(v).
$$

The right side is a Gram matrix with trace one and rank exactly $s_{\mathcal C}$: all cycle diagonal weights are nonzero and normalizing d_e does not change their span. Its largest eigenvalue is at least $1/s_{\mathcal C}$, proving the lower bound. Finally the oriented telescoping identity
$\sum_{e\in\mathcal C}\sigma_e d_e=0$
is a nontrivial dependence of these nonzero vectors. Their span has dimension at most $|\mathcal C|-1$ and at most r. ∎

### Theorem 5.4 — Sharp spectrum on a subdivision of every base graph

Let H_0 be any finite connected loopless graph with at least one edge, n_0 vertices, m_0 edges, and cycle rank c_0. For an integer r≥1, replace every base edge by a path of ℓ=r+1 edges, giving a graph G with

$$
n=n_0+rm_0,\qquad m=(r+1)m_0,\qquad c=c_0.
$$

There are fixed balanced rank-r source data F and uniform $a_e=g_e^*=1$, independent of γ, for which g* is an equilibrium for every γ>0 and

$$
\operatorname{spec}J=
 \{-1+2\gamma/r\ \text{with multiplicity }rc_0;\
    -1\ \text{with multiplicity }m-rc_0\}.               \tag{5.5}
$$

For c_0>0 it is locally exponentially stable exactly when r>2γ; for c_0=0 it is stable for all γ>0.

The construction permits external sources at new internal vertices. It is not a claim about passive subdivision under fixed original-terminal loads.

Proof. Choose the regular simplex unit vectors $u_1,\ldots,u_\ell$ of Theorem 5.2, with u_1=1,u_2=−1 if r=1. Orient each base edge and all its segments consistently. Set the pressure vectors of all original vertices equal to zero. On the j-th internal vertex of every base-edge path put

$$
X_{e,j}=-\sum_{k=1}^j u_k,\qquad 1\le j\le r.
$$

The zero sum of the u_k makes the terminal pressure zero, and each segment's pressure difference is u_j. Subtract column means and set F=L_GX with unit conductances. Balance follows from the Laplacian row sums. The edge differences span R^r, so the centered X has rank r; invertibility of L_G on H gives rank F=r. All squared flow norms are one, which proves the equilibrium condition for all γ.

Let C_0 be the unweighted cycle projection of the base graph and define the isometric edge-space embedding

$$
S=I_{m_0}\otimes(\mathbf1_\ell/\sqrt{\ell}).
$$

A circulation on G is constant along each subdivided path, because its divergence at each new degree-two vertex is zero. The remaining conservation equations are precisely those of a base circulation. Thus

$$
\ker B_G=S(\ker B_{H_0}),\qquad
 C_G=SC_0S^\top=C_0\otimes(\mathbf1_\ell\mathbf1_\ell^\top/\ell).
$$

This argument is about circulation vectors, not the actual forced edge flows.

Every path has the same ordered pressure directions. Therefore

$$
R_G=(\mathbf1_{m_0}\mathbf1_{m_0}^\top)\otimes R_0,
 \qquad R_0=(\ell/r)I_\ell-(1/r)\mathbf1_\ell\mathbf1_\ell^\top.
$$

Taking the entrywise product gives

$$
A_G=C_0\otimes(R_0/\ell).            \tag{5.6}
$$

C_0 has eigenvalue one of multiplicity c_0 and otherwise zero. R_0/ℓ has eigenvalue 1/r of multiplicity r and otherwise zero. The tensor product spectrum proves (5.5). Here D=I, so the log Jacobian itself is symmetric. Base bridges cause zero rows of C_0 and need no separate assumption.

Finally, at the j-th internal vertex its source row is $u_{j+1}-u_j$, which is nonzero. This explicitly exhibits the distributed-source resource used by the construction. The same graph and source factor are kept fixed as γ varies. ∎

Theorem 5.4 preserves every base cycle, including overlapping cycles, as a graph subdivision. It does not preserve the original graph's vertex count or the restriction of sources to original vertices. When c_0>0, at γ=r/2 the displayed zero modes give nonhyperbolicity; no nonlinear stability assertion is made.


## 6. Pressure self-stress and critical equilibria

For a pressure framework X define its rigidity map

$$
(\mathcal R_X Y)_e=d_e\cdot(b_e^\top Y),
 \quad Y\in H\otimes R^r.
$$

A self-stress is a vector ω∈R^m satisfying

$$
B\,\operatorname{diag}(\omega)B^\top X=0.              \tag{6.1}
$$

This is exactly $\mathcal R_X^\top\omega=0$. The definition is independent of edge orientation. It is a standard framework self-stress, applied to pressure coordinates.

### Theorem 6.1 — Exact self-stress eigenspace

There is a linear bijection

$$
\ker K\longleftrightarrow\ker\mathcal R_X^\top,\qquad
 \omega_e=y_e\sqrt{g_e}/h_e.                           \tag{6.2}
$$

Equivalently, the self-stress space is the unit eigenspace of A up to this diagonal change of variables. Its dimension is $m-\operatorname{rank}\mathcal R_X$. Every nonzero self-stress gives the original-coordinate Jacobian eigenvector δg=ω with eigenvalue 2γ−1.

Proof. For y∈R^m, a tensor Gram factor for K gives

$$
y^\top Ky
 =\sum_{j=1}^r
 \left\|(L_g^\dagger)^{1/2}
 \sum_{e=1}^m y_e\frac{\sqrt{g_e}}{h_e}\,b_e(d_e)_j\right\|^2.
$$

Each vector before $(L_g^\dagger)^{1/2}$ lies in H. This square root is injective on H. Hence the sum vanishes precisely when (6.1) holds with the weights in (6.2). All diagonal factors are positive, so the correspondence is bijective. Since K=I−A, this is the unit eigenspace of A. Converting y to log coordinates gives $z=D^{-1}y=\omega/g$, and converting to conductance coordinates gives δg=ω. ∎

For γ>1/2, any nonzero self-stress is a genuine positive-growth direction. For γ=1/2, absence of self-stress is equivalent to strict linear stability. One must not replace absence of self-stress by the rank of F alone.

### Theorem 6.2 — The complete positive-equilibrium fiber at γ=1/2

Fix F, a, and γ=1/2, and suppose g*>0 is an equilibrium with pressure framework X*. The set of all positive equilibria for these same data is exactly

$$
\mathcal E_+
 =\{g*+\omega>0:\mathcal R_{X*}^\top\omega=0\}.          \tag{6.3}
$$

Every such equilibrium has the same centered pressure framework X*. This set is bounded, convex, and relatively open in its affine hull. Its dimension is the self-stress dimension. It has compact closure; points of that closure with zero conductance are not asserted to be equilibria of the present positive model.

If the stress space is zero, g* is the unique positive equilibrium and is locally exponentially stable. Otherwise every positive equilibrium has distinct equilibria arbitrarily close to it and cannot be locally asymptotically stable as an individual point.

Proof. Set c_e=a_e^{-2}. At a positive square-root equilibrium, division by g_e gives $a_eh_e=1$, hence $h_e^2=c_e>0$. Define

$$
{\cal D}(g)=\operatorname{tr}(F^\top L_g^\dagger F),
 \qquad E(g)={\cal D}(g)+\sum_ec_eg_e.
$$

The elementary quadratic variational identity

$$
{\cal D}(g)=\max_{Y:\,1^\top Y=0}
       \{2\operatorname{tr}(F^\top Y)-\operatorname{tr}(Y^\top L_gY)\} \tag{6.4}
$$

has the unique maximizer Y=L_g†F. It follows by completing a square on H and also proves convexity of ${\cal D}$ as a function of g. Differentiation yields
$\partial E/\partial g_e=c_e-h_e^2$.
Thus every positive equilibrium is a minimizer of the differentiable convex E.

For any positive $\tilde g$, evaluating (6.4) at X* gives

$$
E(\tilde g)\ge
 2\operatorname{tr}(F^\top X*)
 -\sum_e\tilde g_e\|d_e^*\|^2+\sum_ec_e\tilde g_e
 =2{\cal D}(g*)=E(g*).
$$

Equality holds exactly when $L_{\tilde g}X*=F$. Any other positive equilibrium minimizes E and hence has equality. Conversely, that equality fixes the same pressure differences, which have lengths $a_e^{-1}$, and therefore is sufficient for equilibrium. Subtracting $L_{g*}X*=F$ proves (6.3).

Taking the inner product of (6.1) with X* gives
$\sum_ec_e\omega_e=0$. Consequently all fiber points satisfy
$\sum_ec_eg_e=\sum_ec_eg_e^*$, a fixed positive constant. Since every c_e>0, this bounds every conductance. The nonempty positive intersection of the affine stress space is relatively open and has its full affine dimension. Its closure is closed and bounded in finite dimension. A nonzero stress has both signs and provides a nontrivial equilibrium segment through every positive point. Such a segment precludes pointwise asymptotic attraction. The remaining assertions follow from Theorem 6.1. ∎

The variational framework in (6.4) is standard and related to [4]. The claimed contribution here is its explicit complete self-stress fiber identification for these data, together with the spectral correspondence.

## 7. Fixed-topology realizability and an explicit obstruction

### Theorem 7.1 — What framework independence permits

Fix a connected graph and 1≤r≤n−1. A rank-r centered pressure framework with nonzero edge differences and no self-stress exists if and only if there are rank-r source data and positive edge gains admitting a strictly stable positive equilibrium at γ=1/2. When such a framework exists, it also admits a strictly stable realization for some γ>1/2, sufficiently close to 1/2. Conversely, a strictly stable positive equilibrium at any γ≥1/2 has no self-stress.

Proof. The converse is Theorem 6.1. For the forward direction choose any g*>0 and the stipulated framework X, then set F=L_g*X. This preserves rank r and balance. For a desired γ, choose
$a_e=g_e^*/[(g_e^*)^2\|d_e\|^2]^\gamma$.
This makes g* an equilibrium. Since K is positive definite, λ_max(A)<1. The stability criterion holds at γ=1/2 and throughout a nonempty interval to its right. This inverse design chooses the gains explicitly; it is not a sufficiency theorem for preassigned gains or sources. ∎

Framework independence can be studied with existing rigidity theory [5]. We do not claim a new characterization of the classical rigidity matroids.

For a concrete obstruction, take K4 and pressure vertices
$x_1=(0,0),x_2=(1,0),x_3=(1,1),x_4=(0,1)$, centered if desired. Set g*=1 and choose a_e=$\|d_e\|^{-2\gamma}$. Put stress +1 on the four perimeter edges and −1 on the two diagonals. Directly summing the incident vectors at each vertex verifies (6.1). The rank of F=L_g*X is two. Nevertheless, for every γ>1/2 this equilibrium has a growth rate 2γ−1. At γ=1/2 its positive equilibrium fiber contains perimeter conductances 1+t and diagonal conductances 1−t for −1< t<1. Thus r>2γ is not sufficient for a fixed graph and fixed pressure geometry, even at a physically common exponent such as γ=0.6.


### Theorem 7.2 — Exact optimal stability margin for a fixed cactus topology

Let G be a fixed finite simple connected cactus graph with at least one cycle; a cactus means that each edge belongs to at most one simple cycle. Fix 1≤r≤n−1 and let $g_{\rm cyc}$ be the number of edges in its shortest simple cycle. Write

$$
s_*=\min(r,g_{\rm cyc}-1).
$$

Over all positive conductances, positive edge gains, and balanced rank-r source factors producing a positive equilibrium on this same graph,

$$
\min\lambda_{\max}(A)=1/s_*.                  \tag{7.1}
$$

The minimum is attained. Equivalently, the largest achievable spectral decay margin is

$$
1-2\gamma/s_* .                \tag{7.2}
$$

A strictly stable positive equilibrium exists under these explicit design freedoms if and only if $2\gamma< s_*$.

The attaining design can use one common material coefficient a=1 and conductivities k_e=1, with positive edge lengths chosen in the construction. It does not hold with arbitrary preassigned lengths or source locations.

Proof. Apply Theorem 5.3 to a shortest cycle: its pressure span dimension is at most s_*, so λ_max(A)≥1/s_*.

For the reverse inequality, consider a cycle of length ℓ and set s=min(r,ℓ−1). Partition its ℓ ordered edges into s+1 nonempty consecutive groups, with sizes k_1,…,k_{s+1}. Choose a regular simplex of unit vectors $v_1,\ldots,v_{s+1}$ in an s-dimensional subspace of R^r. On a group-j edge set

$$
d_e=v_j/k_j,\qquad g_e=k_j,\qquad a_e=k_j.
$$

The pressure differences sum to $\sum_jv_j=0$ around the cycle. Every q_e equals v_j and has squared norm one, so each conductance satisfies its equilibrium equation for all γ. The unit weighted cycle vector has squared component

$$
z_e^2=\frac{1/k_j}{s+1}
$$

on that edge, because $\sum_e1/g_e=s+1$. The nonzero eigenvalues of the cycle A block are those of

$$
\sum_e z_e^2u_eu_e^\top
   =\frac1{s+1}\sum_{j=1}^{s+1}v_jv_j^\top
   =\frac1s I_s.                                       \tag{7.3}
$$

Thus this block has largest eigenvalue 1/s.

For each bridge select a unit pressure difference and set g_e=a_e=1. The block-incidence structure of a cactus is a tree: start at one block and attach each successive edge block or cycle block at its unique already assigned articulation vertex. Translate the new pressure framework to match that vertex. There is no further closure condition between blocks. The cycle projection is block diagonal on its edge-disjoint cycles and zero on bridges, even with the chosen weights. Hence λ_max(A) is the maximum of 1/min(r,ℓ−1) over its cycles, namely 1/s_*.

The total pressure-span capacity of the blocks is
$\sum_{\mathcal C}\min(r,|\mathcal C|-1)+b$, where b is the number of bridges. It is at least r, since
$\sum_{\mathcal C}(|\mathcal C|-1)+b=n-1\ge r$.
Indeed, if a summand before truncation is at least r the assertion is immediate; otherwise no truncation changes that sum. Choose the block subspaces successively in R^r so that their combined span reaches r: whenever the existing span is smaller, rotate the next subspace to contribute as many missing independent directions as its dimension permits. Translating at articulation vertices does not change these spans. Thus the combined centered X has rank r. Set F=L_gX, which has rank r and balanced columns.

Finally put length ℓ_e=1/k_j on each group-j edge and length one on bridges. With conductivity k_e=1, its conductance is g_e=k_j and its effective gain is a_e=1/ℓ_e=k_j, exactly as required. All new choices are explicit and independent of γ. Equations (7.1) and (7.2) now follow from Theorem 4.1. ∎

For a fixed tree the optimum margin is one for all γ, since A=0 whenever a positive equilibrium exists; the inverse construction in Theorem 7.1 supplies such an equilibrium for any feasible rank with nonzero edge differences. The cactus result is a fixed-topology classification under source and length design, unlike the arbitrary-base construction, which changes the graph by adding driven vertices.


## 8. Scope, verification, and unresolved questions

All proofs are finite-dimensional and apply to the averaged equation (2.1). The pressure framework may have coincident nonadjacent vertices; edge differences at a positive equilibrium cannot vanish. A given factor F need not be interpreted as r independent Gaussian noises; only its raw second moment matters. Orientation changes conjugate the cut and cycle matrices by signs and change edge directions by the same signs, leaving A unchanged.

The constructions prove local exponential stability of designed equilibria, not convergence to them from arbitrary initial conductances. The arbitrary-base subdivision uses external sources at all newly introduced internal vertices. The fixed-cactus optimum permits choosing edge lengths and source patterns; it is not an optimization theorem for preassigned sources or lengths. Nonhyperbolic cases other than the complete critical fiber are not classified. Boundary supports with zero conductance, source-dependent adaptation, inertia, compliance, turbulent constitutive laws, and finite-frequency averaging errors remain outside the theorem. No experimental validation or external peer review is asserted.

Two reproducible implementations supplement the proofs. A seeded floating-point implementation checked 48 connected networks with 424 assertions, including fixed-source central differences, diagonal similarity, projection identities, trace, rank, and rigidity-kernel agreement. Its largest normalized entrywise Jacobian finite-difference discrepancy, |FD−J|/(1+|J|), was 1.103×10⁻⁸. A separate BigInt-fraction implementation passed 159 exact assertions, including nine subdivision instances on three base graphs at ranks 1, 2, and 3, plus the K4 self-stress fiber and its supercritical eigenmode. The implementations and machine-readable results are supplied with this manuscript. They were executed in a hosted V8 JavaScript runtime; native Node and Lean were not run. Finite checks do not replace the arbitrary-size proofs. No Lean compilation or kernel verification has been performed.

## References

[1] R. Waszkiewicz, J. B. Shaw, M. Lisicki, and P. Szymczak. Goldilocks Fluctuations: Dynamic Constraints on Loop Formation in Scale-Free Transport Networks. Physical Review Letters 132, 137401 (2024). https://doi.org/10.1103/PhysRevLett.132.137401

[2] A. Lonardi, E. Facca, M. Putti, and C. De Bacco. Infrastructure adaptation and emergence of loops in network routing with time-dependent loads. Physical Review E 107, 024302 (2023). https://doi.org/10.1103/PhysRevE.107.024302 . Author version: https://arxiv.org/abs/2112.10620

[3] A. Lonardi, E. Facca, M. Putti, and C. De Bacco. Designing optimal networks for multicommodity transport problem. Physical Review Research 3, 043010 (2021). https://doi.org/10.1103/PhysRevResearch.3.043010 . Author version: https://arxiv.org/abs/2010.14377

[4] V. Bonifaci et al. Physarum-inspired multi-commodity flow dynamics. Theoretical Computer Science 920, 1–20 (2022). https://doi.org/10.1016/j.tcs.2022.02.001 . Author version: https://arxiv.org/abs/2009.01498

[5] G. Laman. On graphs and rigidity of plane skeletal structures. Journal of Engineering Mathematics 4, 331–340 (1970). https://doi.org/10.1007/BF01534980
