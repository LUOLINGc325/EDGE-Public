# Generic incompatibility of prescribed toroidal foliations with static MHD and steady Euler flow

## Results

Let $I=[a,b]$, $a<b$, and let $X:I\times\mathbb T^2\to\mathbb R^3$ be a $C^k$ embedding, $4\le k<\infty$, or a smooth embedding. Write $s$ for the real coordinate and $z=(z^1,z^2)$ for the two marked periodic angles. The images $\Sigma_s=X(\{s\}\times\mathbb T^2)$ form the prescribed toroidal foliation of its shell. There is no curvature, aspect-ratio, proximity or symmetry assumption. We consider classical $C^1$ solenoidal fields $B$ tangent to these leaves with tangent curl. The force is $f\nabla s=(\operatorname{curl}B)\times B$. For exact equilibria with $P=P(s)$, tangency of $B$ already implies tangency of its curl. At zeros this follows by continuity from the complement or from vanishing on an open set.

Choose the harmonic basis with angular periods $dz^1,dz^2$, as detailed below, and denote the field's two coefficients by $c(s)\in\mathbb R^2$. Norms on angular scalar functions use a fixed coordinate Haar measure. For any one embedding the weighted and unweighted angular norms are equivalent.

**Theorem 1.** An open dense subset of the $C^k$ space of such embeddings has the following property. A constant $\gamma_X>0$ works simultaneously on every leaf, for every $c,c'\in\mathbb R^2$ and every real $P'$:
$$
 \|f-P'\|_{L^2(\mathbb T^2)}
 \ \ge\ \gamma_X\bigl(|c|^4+|c|^2|c'|^2+|P'|^2\bigr)^{1/2}.                  \tag{1}
$$
The same assertion holds for the smooth Fréchet topology. In particular the only classical exact equilibrium tangent to this full prescribed foliation with flux pressure has $B=0$ and constant $P$. For steady incompressible Euler, the prescribed scalar is the Bernoulli function $-P$, and the conclusion gives zero velocity. Physical fluid pressure differs from Bernoulli by the kinetic energy per unit mass.

For each specified nonempty angular patch $V$ the theorem also holds with $L^2(V)$ on the left and a constant $\gamma_{X,V}>0$. Its fields are determined on the entire torus by their periods. Equations for fields defined only on a coordinate patch constitute a separate local problem. Density can be achieved by perturbations in that same angular patch. One can keep the physical shell and any finite set of its marked interior tori pointwise fixed. A finite-dimensional smooth family through each smooth initial embedding has the asserted property for Lebesgue-almost every sufficiently small parameter. The geometry variation needed for the property on the entire shell may extend through the entire radial interval. For a compact band $K\subset I$ inside a chosen relative radial neighborhood $U$, one may instead support the perturbation in $U$ times the angular patch and obtain (1) on $K$. Expectations for unmodified leaves outside $U$ are determined by the original embedding.

**Theorem 2.** Suppose in addition that the complete first jets of $X$ must stay fixed on any specified finite collection of leaves, optionally including the two boundaries. Within that class, a residual set of embeddings excludes a nonzero compatible field jet on *every* leaf of the prescribed band. The same almost-every-parameter local construction applies, still keeping both physical boundary surfaces fixed. More precisely, for each $N<\infty$ there is an open dense condition giving a uniform positive lower bound for the normalized force over $|c|=1,\ |c'|+|P'|\le N$ on that band. Their countable intersection excludes every finite compatible jet. The large-derivative coercivity in (1) has a genuine extra issue on a frozen first jet. For example if $G(u,v)=B_u\cdot B_v$ is constant there for two nonzero harmonic directions, taking $c=u,\ c'=nv$ and adjusting $P'$ to cancel the constant makes the ratio in (1) tend to zero.

At just one marked leaf there is also a constructive certificate. A single signed angular test, supported in an arbitrarily small chosen patch, annihilates the full original force, every pressure slope and every possible transverse coefficient derivative. A prescribed second transverse derivative changes the measurement by a definite quadratic form in $c$. On arbitrarily large finite dimensional slices of the second jet with the first jet fixed, the exceptional coefficients lie on the image of one smooth curve. These conclusions are proved in Sections 2 and 3.

## 1. The normal force and dependence on the embedding

Put $h_{ij}=X_i\cdot X_j,\ J=|\det(X_s,X_1,X_2)|,\ A^{ij}=Jh^{ij}$ with $i,j=1,2$ angular indices. For each $u\in\mathbb R^2$ regard $u_i dz^i$ as a constant one-form and solve
$$
 \partial_i\{A^{ij}(u_j+\partial_j U_u)\}=0,\qquad \int_{\mathbb T^2} U_u\,dz=0.
$$
Write $\omega_u=u_i dz^i+d_zU_u,\ B_u=h^{ij}\omega_{u,j}X_i$. Closedness of the leaf restriction of $B^\flat$ is precisely current tangency. With $B$ tangent, solenoidality is $\partial_i(JB^i)=0$. Subtracting the period class of a closed one-form leaves an exact form, so elliptic uniqueness proves that all double-tangent solenoidal fields are exactly $B_{c(s)}$. For $C^1$ fields their periods, hence $c$, are $C^1$.

Fix constants $u,v$ when defining
$$
 G(u,v)=B_u\cdot B_v,\qquad D(u,u)=d(B_u^\flat)(B_u,X_s).
$$
Polarization defines $D(u,v)$. In coordinates $D(u,u)=B_u^i[\partial_i(B_u\cdot X_s)-\partial_s\omega_{u,i}]$. Cartan contraction of $dB^\flat$, or the preceding formula applied to variable periods, gives
$$
 f=D(c,c)-G(c,c').                                                            \tag{2}
$$
This is the two-period normal equation from the weighted-harmonic description. The matrix $A$ is uniformly elliptic for each fixed compact embedded shell. The mean-zero inverse depends continuously on the coefficients and differentiably on finite smooth parameters. In particular $G,D$ are continuous in the embedding in $C^3$ with values in $C^0(I\times\mathbb T^2)$. For the $C^4$ embeddings used below these outputs are $C^1$ in $s$ and in our finite perturbation parameters. One justification is to differentiate the periodic equations: a coefficient derivative produces the divergence of $-(\partial A)\omega$. Iterating twice, the $s$- and parameter derivatives of the potentials solve the same uniformly elliptic mean-zero equation. Angular $W^{2,p}$ estimates, $p>2$, control gradients needed after two such derivatives. For example $A$ has angular $W^{1,\infty}$ after two derivatives in $s$ for $C^4$ geometry, and in the family $X(s+g_t,z)$ the mixed derivatives up to the same order use at most four derivatives of the original $X$. Equivalently use the difference equation and its difference quotients. Continuity on compact parameter neighborhoods supplies the uniform local bounds below. [Sato and Abe, Theorems 1.7–1.9 and equation (1.19)](https://arxiv.org/html/2608.11547v1#S1.SS3)

## 2. Varying the second transverse derivative

At a fixed leaf make a graph change $X_g(s,z)=X(s+g(s,z),z)$. If $g=g_s=0,\ g_{ss}=k(z)$ on that leaf, $X,X_s,X_i,X_{si}$ agree there and $X_{ss}$ changes by $kX_s$. The induced metric and its first transverse derivative agree. The determinant identity $J_g=(1+g_s)J(s+g,z)$ gives $A_g=A,\ (\partial_s A)_g=\partial_s A+kA$. Let
$$
 L=\partial_i(A^{ij}\partial_j),\qquad
 Lv_{u,k}=-J B_u^i\partial_i k,\qquad \int v_{u,k}dz=0.                       \tag{3}
$$
The right side is $-\operatorname{div}(kJ B_u)$ and has zero integral. Differentiating the harmonic equation gives $(\partial_s U_u)_g-\partial_s U_u=v_{u,k}$. Thus $G$ stays fixed and
$$
 D_g(u,u)-D(u,u)=-B_u^i\partial_i v_{u,k},\qquad
 \int J l\,[D_g(u,u)-D(u,u)]\,dz
   =\int A^{ij}\partial_i v_{u,l}\partial_j v_{u,k}\,dz .                     \tag{4}
$$
The second identity follows by integration by parts twice. Both are exact for finite $k$ whenever the graph defines a diffeomorphism. This step uses ordinary Euclidean physical force on the new leaves.

Here is an angular localization fact. For any nonempty angular open set $V$ and any nonzero $u$, $B_u$ cannot vanish on an open subset of $V$. On the universal cover $\omega_u=d_z(u\cdot z+U_u)$ and the potential solves the homogeneous divergence equation with smooth uniformly elliptic coefficients. Vanishing on an open set would make it constant by planar elliptic unique continuation, contradicting its periods. The same argument holds in the finite regularity in the theorem. Thus the linear functionals $u\mapsto \lambda(B_u(x))$ with $x\in V,\ \lambda\in T_x^*\mathbb T^2$, span the dual of $\mathbb R^2$. Choose two independent ones at distinct points $x_1,x_2$, using continuity to move the second point if necessary. A bump $k\in C_c^\infty(V)$ with the two specified gradients then satisfies $B_u\cdot d k\not\equiv0$ for each $u\ne0$. One may also impose finitely many moments $\int Jk H_j=0$ for prescribed continuous functions $H_j$. Indeed the moment images of test functions vanishing near $x_1,x_2$ equal the full moment image. Any linear functional annihilating the former makes the continuous linear combination of the $JH_j$ vanish off the two points in $V$, hence throughout $V$. Subtract a correcting test vanishing near the two points. [Alessandrini, planar elliptic unique continuation](https://arxiv.org/abs/1004.4527)

Now impose moments for $1,G_{11},G_{12},G_{22},D_{11},D_{12},D_{22}$ on the original leaf. For any original data $c,c',P'$, the $Jk$ measurement of (2) minus $P'$ vanishes. After a change of second jet $tk$, (4) makes it $t\int A|d v_{c,k}|^2$, strictly of the sign of $t$ for $c\ne0$. Compactness on $|c|=1$ gives a strictly positive smallest eigenvalue. Taking $g=t h(s)k(z)$ with $h=h'=0,\ h''=1$ at that leaf, supported in any allowed radial neighborhood, yields arbitrarily small $C^k$ perturbations fixing the complete first jet.

## 3. Arbitrary finite-dimensional second-jet probes

Choose any number $M$ of disjoint subpatches of $V$ and in each construct $k_j$ as above, imposing only the moments $1,G_{11},G_{12},G_{22}$. For fixed $u\ne0$ the matrix
$$
 H_{ij}(u)=\int A^{ab}\partial_a v_{u,k_i}\partial_b v_{u,k_j}\,dz
$$
is positive definite. Indeed a linear combination of its vectors has zero energy precisely if $B_u\cdot d(\sum t_j k_j)=0$. On the separate supports this forces every $t_j=0$. The least eigenvalue is uniformly positive for $|u|=1$ on this fixed leaf. By (4), a compatible second jet $\sum_j t_jk_j$ must satisfy
$$
  t=-H(u)^{-1}d(u),\qquad d_i(u)=\int Jk_iD(u,u)\,dz .
$$
Both $H,d$ are quadratic in $u$, so the right hand side is a smooth map of the compact projective line $\mathbb {RP}^1$ into $\mathbb R^M$. It is a necessary condition for compatibility even with unrestricted $c'$ and $P'$. When the three original $D$ moments are also killed the curve collapses to the origin. With fixed first jet, the span of $1,G_{ij}$ is fixed. A small change of $D$ preserves a positive lower bound on $\min_{|u|=1}\operatorname{dist}_{L^2}(D(u,u),\operatorname{span}\{1,G_{ij}\})$ whenever one has been obtained by (4). This gives an open dense sufficient condition in that second-jet fibre.

## 4. The limiting obstruction for unbounded derivatives

Normalize $u=c/|c|$ when $c\ne0$. Introduce $(a_0,v,p)$ on the closed hemisphere $a_0^2+|v|^2+p^2=1,\ a_0\ge0$, and consider
$$
 R_X(s,u,a_0,v,p)=a_0D(u,u)-G(u,v)-p .
$$
The absence of zeros of this angular function for all parameters on the compact set $K\times S^1\times S^3_+$ is equivalent to a strictly positive minimum of its $L^2$ norm. It implies (1) by multiplying by $H=(|c|^4+|c|^2|c'|^2+|P'|^2)^{1/2}$ and substituting $(a_0,v,p)=(|c|^2,|c|c',P')/H$. If $c=0$ the inequality follows directly, reducing the constant if needed. The open hemisphere $a_0>0$ corresponds to finite field jets. On the equator $a_0=0$, a zero with $v\ne0$ requires the dot product of two nonzero harmonic fields to be constant. When $v=0$ one has $p=\pm1$ and there is no zero.

To remove the equator, keep the leaf fixed and vary only its transverse Jacobian. Infinitesimally a graph variation with $g=0,\ g_s=k$ has $\dot h=0,\ \dot J=kJ,\ \dot A=kA$ there. Thus $\dot U_u=v_{u,k}$ as in (3), and
$$
 T_{u,v}k:=\dot G(u,v)=B_v\cdot d_zv_{u,k}+B_u\cdot d_zv_{v,k}.               \tag{5}
$$
For any fixed nonzero $u,v$ and any angular patch, the following real high-frequency computation produces as many independent tested values of (5) as desired. On some smaller open set both $B_u,B_v$ are nonzero by the localization fact. Choose a constant covector $\xi$ in a coordinate patch so that $(B_u\cdot\xi)(B_v\cdot\xi)$ has one strict sign there. For $\eta\in C_c^\infty$ in the patch and $k_N=\eta\cos(N\xi\cdot z)$,
$$
 T_{u,v}k_N=-\frac{2J(B_u\cdot\xi)(B_v\cdot\xi)}
                        {A^{ij}\xi_i\xi_j}\, k_N+O_{L^2}(N^{-1}).              \tag{6}
$$
The bump makes the local phase globally harmless. To verify the error, use as an approximate solution of (3) the mean-zero version of
$$
 -\frac{J(B_u\cdot\xi)\eta}{N A^{ij}\xi_i\xi_j}\sin(N\xi\cdot z).
$$
Its order-$N$ term under $L$ matches the exact source in (3). The remaining terms have the form of a compactly supported $C^1$ amplitude times $\cos(N\xi\cdot z)$ and an $L^2$-bounded amplitude times $N^{-1}\sin(N\xi\cdot z)$. Their combined $H^{-1}$ norm is $O(1/N)$ by integration by parts once in the constant $\xi$ direction. Coercivity on the mean-zero torus then bounds the angular gradient error by $C/N$ in $L^2$. The same computation for $v$ gives (6). The regularity $k\ge4$ supplies the angular coefficient derivatives used here.

In $M$ disjoint smaller patches take nonzero such bumps $k_{j,N}$, using an appropriate covector in each. The matrix with entries $\int k_{i,N}T_{u,v}k_{j,N}\,dz$ converges as $N\to\infty$ to a diagonal matrix with entries one half of the integrals of the symbol in (6) times $\eta_j^2$. All diagonal entries are nonzero, so the matrix is invertible at a sufficiently large *finite* frequency. The tests and directions can then be held fixed on a neighborhood of $(s,u,v/|v|)$. This calculation tests the metric variation with coordinate area so that no derivative of the measuring density enters (5).

## 5. Simultaneously treating all leaves

Fix a compact band $K$ and an angular patch $V$. We first work at a fixed base embedding $X$. For each $s_0\in K$ choose a block of six disjointly supported angular functions from Section 3, with positive-definite Gram matrices for every unit $u$. The moment conditions are unnecessary here. By continuity and compactness of the unit circle, the same six functions work on a neighborhood of $s_0$. Finitely many such blocks cover $K$. For the stronger Theorem 1 also choose five-probe blocks from Section 4. Finitely many cover the compact $K\times S^1\times S^1$ of labels and direction pairs $(u,v/|v|)$. One may take the smaller covering sets with closures inside neighborhoods of invertibility. After forming all blocks, let $k_j(z)$ list the resulting finite collection of functions.

Choose a smooth scalar $\chi$ supported in the allowed radial neighborhood and form the finite parameter family
$$
  g_t(s,z)=\chi(s)\sum_j(t_{j0}+t_{j1}s+t_{j2}s^2)k_j(z),\qquad
  X_t(s,z)=X(s+g_t(s,z),z).                                                    \tag{7}
$$
For Theorem 1 prescribe simple zeros of $\chi$ at the boundary labels and at any marked labels in the active band where the position must be fixed. For Theorem 2 prescribe double zeros at the labels where the full first jet must be fixed, including the physical boundaries if desired. Elsewhere on $K$ use $\chi\ne0$. Boundary labels outside the active region may be left untouched by the cutoff. Such a function is obtained from a cutoff equal to one near $K$ times the product of the stated linear or squared factors. On the full interval take the cutoff equal to one. Since $1+\partial_s g_t>0$ for small $t$ and endpoints are fixed, $(s,z)\mapsto(s+g_t,z)$ is a diffeomorphism of the same parameter domain. Physically the new leaf has graph $s_{\rm old}=s+g_t(s,z)$ in the old shell, and the Euclidean metric is the given fixed metric throughout. Outside the angular support the graph is unchanged, while inside it the transverse position of the new leaf genuinely varies. This perturbation changes the prescribed physical leaves and keeps the magnetic field free to range over *all* possible coefficients.

Here are the variations available in the tangent space to (7) at any small $t$. A direction belonging to $k_j$ is $\dot g=\chi(s)q(s)k_j(z)$ with an arbitrary quadratic polynomial $q$. At any target label with $\chi\ne0$, $\dot g=\partial_s\dot g=0,\ \partial_s^2\dot g=k_j$ can be achieved by $q(\sigma)=(\sigma-s)^2/(2\chi(s))$. At a simple zero take $q(\sigma)=(\sigma-s)/(2\chi'(s))$, and at a double zero take $q=1/\chi''(s)$. These are the second-jet directions. For first-jet directions with $\dot g=0,\ \partial_s\dot g=k_j$, use $q(\sigma)=(\sigma-s)/\chi(s)$ away from zeros and $q=1/\chi'(s)$ at a simple zero. Only Theorem 1 needs first-jet directions. Relative to the current $X_t$, the effective scalar in either variation formula (4) or (5) is $b_j=k_j/(1+\partial_sg_t)$, since $\partial_sX_t=(1+\partial_sg_t)X_s(s+g_t,z)$. In the second-jet direction the first derivative and every angular position are unchanged to first order, so $J_t$ and $b_i$ are unchanged to first order there as well.

In each six-probe block, test $R_{X_t}$ against the six functions $J_t b_i$ using coordinate area. In the six second-jet directions the derivative matrix is $a_0$ times the current Gram matrix of (4), positive definite for $a_0>0$. The Gram matrices depend continuously on $t,s,u$. The finite covering and compactness give invertibility for all sufficiently small $t$ over the indicated sets. This test derivative is independent of $v,p$, apart from the displayed overall factor $a_0$ from the $D$ term. On the equator use the five fixed coordinate-area tests $k_i$ from (6). In the five first-jet directions the derivative matrix is $-\int k_iT^{X_t}_{u,v}b_j\,dz$. After removing the scalar $|v|$, it remains invertible in the appropriate covering neighborhood for all sufficiently small $t$, by continuity from the finite matrices of Section 4. The terms $p$ and any change of $D$ contribute zero to these derivatives.

Write $d$ for the total number of real parameters in (7), counting separate parameter blocks even if some directions coincide between blocks. In the open hemisphere the parameter space besides $t$ has dimension $1+1+3=5$, accounting for $s$, the direction $u$, and the hemisphere point. The map of its six tested residuals is a $C^1$ submersion because of the six independent parameter derivatives. Its zero set in the product therefore has dimension $d+5-6=d-1$. On the equator with $v\ne0$, the complementary parameter space has dimension four and the five tested residuals likewise have a zero set of dimension $d-1$. At radial endpoints use one-sided charts or restrict to the smaller dimensional endpoint strata. The projections of these zero sets to $\mathbb R^d$ have Lebesgue measure zero. Indeed each submanifold is second countable and is covered by countably many locally Lipschitz charts of dimension at most $d-1$. This argument allows unrestricted $v/a_0,p/a_0$ in the open hemisphere. An untested angular residual that vanishes identically must pass the tests for the covering block at its parameters. Thus almost every sufficiently small $t$ excludes all zeros as stated in the respective theorem. The number of tests exceeds the parameter dimension before projection in both cases.

Both strata have been excluded by the same small choice of parameters outside the union of their two null exceptional projections. For Theorem 1 compactness of the complete closed hemisphere now gives the strictly positive lower bound in (1), also in the norm restricted to the patch since all the tests are supported there. Its defining minimum varies continuously with $X$ by Section 1, giving openness. The family (7) tends to $X$ in $C^k$, and in every fixed seminorm for smooth $X$, giving density. For Theorem 2 the open-hemisphere argument works also at double zeros of $\chi$. The residual normalized by $|c|=1$, restricted to $|c'|+|P'|\le N$, has a positive minimum on a compact parameter set for the almost-every-parameter choices just obtained. Positivity of this minimum is relatively open and dense, including in the class fixing the specified first jets and with deformations localized as stated. The Baire intersection over positive integers $N$ gives the conclusion. The embedding spaces are open subsets of the $C^k$ Banach or smooth Fréchet mapping spaces on the compact cylinder, and the specified jet equalities impose closed affine restrictions. Fixed physical boundary parametrizations can be treated as further closed restrictions. For a restricted radial band the conclusion for exact fields is $B=0$ and $P'=0$ on that band. Only when the band is the whole shell does this argument give global triviality.

## Relation to previous work and scope

Sato and Yamada solve the two tangency constraints on a prescribed toroidal foliation by leafwise elliptic equations. Sato and Abe pose the admissible-foliation question and derive the two harmonic coefficients and the necessary and sufficient normal flux equation. Here the variables being perturbed are the prescribed leaves embedded in fixed Euclidean space. The tests (4) and (6) yield single-leaf certificates, all-leaf generic incompatibility and the quantitative estimate (1). [Sato and Yamada](https://arxiv.org/abs/2211.10757) · [Sato and Abe, Question 1.2 and Theorem 1.9](https://arxiv.org/html/2608.11547v1#S1.SS1)

Other nonexistence results prescribe different data. Enciso and Peralta-Salas derive a differential obstruction for a prescribed nonconstant multiplier in the Beltrami equation. The same authors address topological relaxation in a space of magnetic fields. Neither data space fixes a full family of embedded magnetic tori in the sense used above. Smooth nonaxisymmetric equilibria with their own admissible flux surfaces are compatible with these results. A boundary-value problem in which the interior leaves can vary asks a different existence question. The open, dense and residual statements here use the stated space of marked embeddings, including the relative topology when jets are fixed. The value of the coercivity constant depends on the marking and norms. All conclusions here concern classical force balance and the specified full foliation. The proof makes no claim about weak current sheets, arbitrary Bernoulli functions on rational leaves, or a generic absence of equilibria on toroidal domains with only their boundary specified. [Prescribed Beltrami multipliers](https://arxiv.org/abs/1402.6825) · [Obstructions to topological relaxation](https://doi.org/10.1007/s00205-024-02078-5) · [Exact nonaxisymmetric equilibria](https://arxiv.org/abs/2609.26742)
