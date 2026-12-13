# Sharp prediction and identification from a single tunable network port

Target readers include researchers in system identification, circuit theory and inverse problems.

## 摘要

How much information about an unknown passive network can one obtain by observing one port while controlling the other components? For resistors we show that, at every finite Gaussian budget, the minimax risk over all finite sizes equals that of a scalar positive-real experiment. Hidden permutations of a calibrated simple graph prevent even adaptive, independently chosen edge controls from beating this scalar benchmark. The resulting fixed-contrast power is set by harmonic measure. We also obtain the exact loss from finite mixed derivatives, the optimal setting count at high precision for calibrated hardware, and recovery without supplied hardware values from normalized readings. A signed integral description of feasible voltage drops permits polynomial-time decoding. Under the scattering representation we study the broader reciprocal load-control problem. With continuous loads the almost-sure exact minimum equals the number of independent complex entries. With three fixed loads an adaptive algorithm handles vanishing direct couplings. A path-product bound gives a sharp weak-coupling exponent for stable internal identification. For a common three-state alphabet, adaptivity reduces the worst-case exact setting cost from exponential to at most quadratic even on simple resistor graphs. With noisy three-state data we prove uniform external recovery using cubic settings with at most single-exponential amplification. We match the weak-path exponent for the internal block and prove an exponential feedback advantage at fixed internal accuracy with a linear number of precision bits per reading.

## 精确命题

For the graph model in §1, the training range is $[M_0^{-1},M_0]^m$. In prediction the target is supplied before measurement. The loss is absolute relative error in normalized conductance. In identification the experiment must work for all subsequent targets. We separate these quantifiers throughout.

1. Sections 2–18 establish the active second-order identity, balanced-edge obstructions, finite noisy prediction certificates and finite-size bounds. Section 19 proves the exact order-$k$ derivative risk $2r_M^{k+1}/(1+r_M^{2k+2})$, $r_M=(M-1)/(M+1)$.
2. For known baseline and scale and fixed $1 < M_0 < M$, §§20–22 give an exact finite-budget risk identity, Gaussian order $N^{-\omega/2}$ and bounded-error order $\epsilon^\omega$ under a subexponential setting budget in dimension. Here $\omega$ is harmonic measure of the training slit in §22. The unrestricted full-box bounded-noise exponent remains open.
3. For fixed hardware contrast bound, §§23–25 give the calibrated count $\Theta(\max(1,m\log(m+1)/b))$ for error $2^{-b}$ at $b\ge Cm$. With unknown hardware but normalized observations the information count for exponentially conditioned simultaneous replay is linear for fixed $B>1$. A distinct polynomial-time decoder uses quadratic settings.
4. Sections 26–28 change to complex reflection at one frequency on an unknown symmetric contraction. For $m$ continuously tunable hidden loads the minimum for exact recovery of the rooted block up to signs is $(m+1)(m+2)/2$ with pointwise probability one. For $1\le D\le m$, assume each reachable port has a path of length at most $D$ with couplings of modulus at least $\tau$. In the small-noise regime the worst-case amplification exponent is $2D$ as $\tau$ decreases at fixed dimension. Three arbitrary strictly passive states per port suffice for exact adaptive identification within $1+2m+m(m-1)$ readings. Section 28 gives a lower bound exponential in the ratio of hidden ports to adaptive batches when all ports use the same triple.
5. Section 29 proves a deterministic three-state $O(m^3)$ setting bound. On any fixed compact load disk and with uniformly separated states there, the uniform response error is at most $C^m\eta$ at reading error $\eta$. The internal bound is $\min(2,C^m\eta/\gamma^2)$ under the path-product promise of §26.3. For a fixed common real triple and $m=4+4d$, one class with this promise has a polynomial versus exponential setting gap even at constant internal accuracy. The necessary and sufficient precision in bits is linear in $m$.

## 正文

### Background and direct precedents

The common observation is a scalar response under separate changes of labeled components. A resistor network gives a structured real subfamily of the one-port scattering experiment by §26.1. It allows sharper statements based on its grounded incidence matrix. Conversely an arbitrary reciprocal device can have chains of ports that are invisible to perturbations involving only one or two loads at a fixed reference.

Lin and Chu [V5] used a three-state product grid with phase information in root selection. Del Hougne [V1, §§II–III] already gave an ideal single-accessible-port configuration allowance of $1+2m+m(m-1)$, with sign ambiguity and a scheme based on single and pair changes. We credit that count and strategy, including their relevance to §11. The question addressed in §27 is whether the same allowance works for every passive reciprocal matrix with strictly passive individual states, even when the default coupling used for division vanishes. We show why a fixed reference can fail and prove recovery of precisely the connected block by changing the reference along the discovered support. Section 26 instead exploits continuous load choices. A parameter count such as the one discussed for a different fixture problem in [V6] alone does not prove attainability or an adaptive lower bound.

The path and feedback viewpoint is related to the complete identifiability criterion of van Waarde, Tesi and Camlibel [V4, Theorems 2–3]. They test a given directed support using a measured transfer matrix. We infer an unknown reciprocal block modulo signs through controlled diagonal loading and quantify noise losses. Principal-minor queries [V3] give different data from scalar ratios of determinants. Nominal Fisher-information design with a tunable load network [V2] addresses local accuracy with different access and coupling options. Worst-case Pick-based identification from frequency data already appears in [V7]. We use its available abstract only. The physical lower construction in §20 must still defeat arbitrary labeled interventions, even though scalar analytic continuation and optimal recovery are classical [E2,E3]. Further comparisons and source limitations are in §§13, 18 and the references.

In particular [V1, §V-B2, Fig. 7] reports noise sensitivity and identifies weak coupling as an obstacle. Adaptive set-membership design for static systems with access throughout a regressor domain is prior work. Theorem 6 of [V8] states a finite-time guarantee on the radius of information. We do not use it as a lemma. The maximum-determinant interpolation principle [V9] and multivariate polynomial product inequalities [V10] are also classical. In §29 we choose measurements on an unchanging finite alphabet from noisy partial network fits. The additional step is to control the error of using those fits to design the next observations, uniformly through all hidden ports.

### 1. Model, data, and the identification question

Let a finite connected loop-free undirected network have vertex set V, distinct terminals s,t, and m labeled edges. Parallel edges are permitted in the general results. The explicit indistinguishability examples below are simple graphs. Every edge has a strictly positive conductance c_e. Fix boundary potentials u_s=1 and u_t=0. All remaining potentials minimize the dissipated power

$$G(c)=\min_{u_s=1,\ u_t=0}\sum_e c_e (u_{e^+}-u_{e^-})^2.$$

This minimum is the two-terminal effective conductance. The terminals constitute one measurement port. Edge orientations are arbitrary conventions, not diodes. Write n=|V|, I=V\{s,t}, C=diag(c), and let B be the vertex-by-edge oriented incidence matrix. Its interior rows form B_I. Put d=B^T u and L=B_I C B_I^T. Connectedness implies that L is positive definite when I is nonempty: its quadratic form vanishes only for an interior potential with zero edge differences and zero terminal values, hence only at zero. The empty interior case is interpreted by the unique empty solve.

Fix a baseline c^0>0, set c(theta)=c^0 elementwise multiplied by exp(theta), and define F(theta)=log G(c(theta)). The observable data are

$$G_0=G(c^0),\qquad p=\nabla F(0),\qquad H=\nabla^2 F(0).$$

All coordinates and mixed derivatives refer to the labeled edge controls. We assume independently addressable edge conductances and exact differential data, not just a temperature sweep or a scalar joint control. A full second-order data set has quadratically many entries in m; “one port” does not mean one experimental reading. A baseline is active when every d_e is nonzero. Positive conductance alone does not imply activity.

The question is whether these local scalar-response data determine the same port's response after an arbitrary finite independent positive rescaling r of every edge. Identification here means equality of the full conductance function in the edge labels. It does not mean unique geometric reconstruction of a wiring diagram.

The classical foundations are Dirichlet minimization, transfer-resistance sensitivity, and positive matrix elimination. In particular, Hessian/transfer-matrix factorizations and weighted transfer projections predate this work [R1,R2]; sensitivity-based synthesis also has a much older multiport history [R3]. We make no novelty claim for those foundations. The main quantitative contribution is the complete mixed-jet minimax comparison in Section 10. Sections 11 and 12 give finite measurement protocols and observation restrictions that explain its experimental limits.

### 2. Classical differentiation and a normalized identity

All formulas in this section hold at the selected baseline. Analyticity follows by solving the positive definite interior linear system: the potentials and G are rational functions of the positive conductances. Set

$$T=B_I^T L^{-1}B_I.$$

A perturbation of c_j changes the interior equilibrium by

$$\partial_{c_j}u_I=-L^{-1}(B_I)_j d_j,$$

so that

$$\partial_{c_j}d_i=-T_{ij}d_j,\qquad
\partial_{c_i}G=d_i^2,\qquad
\partial_{c_i}\partial_{c_j}G=-2d_i d_j T_{ij}.$$

The middle equality follows either by differentiating the minimizing energy and using interior stationarity or directly by substitution. Applying the logarithmic chain rule gives

$$p_i=\frac{c_i d_i^2}{G},\qquad
H_{ij}=\delta_{ij}p_i-p_i p_j-
\frac{2c_i c_j d_i d_j}{G}T_{ij}. \tag{2.1}$$

In particular p_i>=0 and sum_i p_i=1, by the energy formula. Homogeneity G(lambda c)=lambda G(c) gives H1=0.

For an active baseline we may orient each edge along its baseline voltage drop. In this orientation define

$$q_i=\sqrt{p_i}>0,\quad W=\operatorname{diag}(p),\quad
P=C^{1/2}T C^{1/2},\quad K=W^{-1/2}H W^{-1/2}.$$

Then P is the orthogonal projector onto im(C^{1/2}B_I^T). Indeed P is symmetric and

$$P^2=C^{1/2}B_I^T L^{-1}(B_I C B_I^T)L^{-1}B_I C^{1/2}=P.$$

Its rank is n-2. Interior stationarity B_I C d=0 gives Pq=0, and the energy identity gives q^T q=1. Equation (2.1) becomes

$$K=I-2P-qq^T,\qquad
P=\frac{I-qq^T-K}{2}. \tag{2.2}$$

Thus the scalar port's first and second edge-control derivatives recover the normalized interior variation subspace. The choice of baseline-downhill orientations is legitimate even if they are not observed. Reversing orientations conjugates the corresponding edge space by a diagonal sign matrix, which commutes with every diagonal conductance rescaling.

#### Proposition 2.1. Inertia and consistency

At an active baseline the inertia of H, in the order (positive, negative, zero), is

$$(m-n+1,\ n-2,\ 1). \tag{2.3}$$

Moreover,

$$HW^{-1}H=W-pp^T. \tag{2.4}$$

Proof. The mutually orthogonal spaces im P, span(q), and their common orthogonal complement exhaust R^m. On them K acts respectively by -1, 0, and +1. Their dimensions are n-2, 1, and m-n+1. Congruence by W^{1/2} preserves inertia. Squaring K gives K^2=I-qq^T, which yields (2.4). This also covers n=2, including m=1 where H=0. QED.

The negative count determines the number n-2 of interior vertices of an active realization; the positive count gives the cycle rank m-n+1. These facts do not reconstruct the graph. The equalities p>0, sum p=1, H1=0, and (2.4) are necessary conditions for active network data. They are not asserted to characterize which abstract projectors come from actual graphs.

### 3. Exact global replay from the second-order data

#### Theorem 3.1. Active second-order completeness

For any active baseline and any positive diagonal rescaling R=diag(r), the exact normalized response is

$$\frac{G(c^0\odot r)}{G_0}
=\min_{y\in\operatorname{im}P}(q+y)^T R(q+y). \tag{3.1}$$

Equivalently, with A_R=PRP+I-P,

$$\frac{G(c^0\odot r)}{G_0}
=q^TRq-q^TRP A_R^{-1}PRq. \tag{3.2}$$

Consequently, two networks with the same labeled baseline data (G_0,p,H) have identical responses to every positive labeled multiplier r. The networks need not have known wiring. The conclusion is about their full response functions, not their unique physical realizations.

Proof. Every potential vector with the same terminal values differs from the baseline solution by an interior potential v_I. Its normalized weighted edge-drop vector is

$$\frac{C^{1/2}(d+B_I^T v_I)}{\sqrt{G_0}}
=q+\frac{C^{1/2}B_I^T v_I}{\sqrt{G_0}}.$$

The second term ranges over im P, because the baseline conductances and G_0 are positive. Evaluating the new energy at conductances c^0 elementwise multiplied by r proves (3.1). Crucially, q+y is allowed to have either sign. No constraint preserving the old current directions is imposed.

For any vector z,

$$z^TA_Rz=(Pz)^TR(Pz)+\|(I-P)z\|^2
\ge \min\{\min_i r_i,1\}\|z\|^2.$$

Thus A_R is positive definite and commutes with P. The unique minimizer in im P is y_*=-A_R^{-1}PRq. Substitution yields (3.2). Both q and P are determined by (G_0,p,H), using (2.2). The same formula then applies to both networks. QED.

Only the baseline must be active. The target r may create zero-current edges. The theorem is proved for strictly positive finite r; it does not by itself cover deletion of edges, negative conductance, switching to a different topology, nonlinear elements, capacitive dynamics, or partial edge access.

A rational implementation avoids square roots. Set

$$J=\frac{I-\mathbf1p^T-W^{-1}H}{2}
=W^{-1/2}P W^{1/2}.$$

Then J^2=J, J1=0, and WJ=J^T W. With B_R=JRJ+I-J, the minimizing vector in this coordinate system is z=1-B_R^{-1}JR1 and

$$G(c^0\odot r)/G_0=z^TWRz. \tag{3.3}$$

Indeed these statements are the preceding orthogonal formulas conjugated by W^{1/2}. B_R is similar to A_R and therefore invertible. This form is useful for exact rational certificates.

#### Proposition 3.2. First-order data do not suffice, even for simple graphs

Consider two four-edge cycles with opposite terminal pairs, with labeled series branches grouped as follows:

- Network A has branches (1,2) and (3,4).
- Network B has branches (1,3) and (2,4).

They have the response functions

$$G_A=\frac{c_1c_2}{c_1+c_2}+\frac{c_3c_4}{c_3+c_4},\quad
G_B=\frac{c_1c_3}{c_1+c_3}+\frac{c_2c_4}{c_2+c_4}.$$

At c^0=(1,1,1,1), both have G_0=1 and p_i=1/4, and every edge voltage drop has magnitude 1/2. Both graphs are simple with n=4 and m=4. But the same r=(2,2,1,1) gives G_A=3/2 and G_B=4/3. Therefore even knowledge of the scale, all first derivatives, edge count, vertex count, and baseline conductances cannot replace the second derivatives. Combined with Theorem 3.1, order two is optimal on the class of active baselines.

The same pair yields a stronger observation boundary. For each individual edge label k, varying only c_k=r and fixing the other three edges at 1 gives the same entire response curve r/(1+r)+1/2 in both networks. Therefore even complete finite-amplitude single-edge response curves, and all pure single-edge derivatives of every order, do not determine joint responses. The mixed entries of the Hessian are essential. The underlying unlabelled cycles may be isomorphic; the networks differ as systems of independently labeled controls.

### 4. What the initial result does and does not establish

Theorem 3.1 is an exact identification theorem, not an experimental error estimate. It assumes every edge is independently labeled and tunable. It does not say that topology is uniquely identifiable from one unperturbed boundary response. It also does not claim that all sensitivity inversion is new: the old multiport synthesis problem [R3] uses a different collection of observations, and existing sensitivity theory already gives transfer matrices and finite-perturbation formulas [R1,R2].

The following sections distinguish generic active points, balanced points with some zero-current edges, and noisy observations approaching balance. A singular normalization at p_i=0 alone would not prove impossibility: the active rows of H can still carry information about a dormant edge. For that reason a real indistinguishability construction is required; merely dividing by a zero p_i would not establish a negative theorem.

### 5. Balanced networks with arbitrarily high identical local data

We now construct actual networks with matching finite-order data, rather than infer nonidentifiability from a singular formula.

#### Lemma 5.1. An exact bridge identity

Let a two-terminal internal subnetwork of effective conductance x>0 connect junctions u,v. Add outer terminals S,T and four arms: a on S-u, b on u-T, c on S-v, and d on v-T. All conductances are positive. The outer effective conductance is

$$\mathcal W_{a,b,c,d}(x)
=g+h^2\frac{x}{1+\rho x}, \tag{5.1}$$

where

$$g=\frac{ab}{a+b}+\frac{cd}{c+d},\quad
h=\frac{a}{a+b}-\frac{c}{c+d},\quad
\rho=\frac1{a+b}+\frac1{c+d}.$$

For two positive internal conductances x,y,

$$\mathcal W(x)-\mathcal W(y)
=\frac{h^2(x-y)}{(1+\rho x)(1+\rho y)}. \tag{5.2}$$

Proof. At unit outer voltage, the arm energy is
a(1-u)^2+bu^2+c(1-v)^2+dv^2.
Completing squares gives g+(a+b)(u-u_0)^2+(c+d)(v-v_0)^2, with u_0=a/(a+b), v_0=c/(c+d). The inner subnetwork contributes exactly x(u-v)^2 by homogeneity of its Dirichlet problem. If D=u-v, the two stationarity equations give D=h/(1+rho x). Substitution into the energy gives (5.1). Subtract the two fractions to obtain (5.2). The same derivation proves that the internal bridge voltage is h/(1+rho x). QED.

#### Theorem 5.2. Same-size simple networks indistinguishable to order 2d-1

For every integer d>=1 there are two simple connected networks A_d,B_d with

$$m=4+4d,\qquad n=4+2d,$$

the same edge labels and unit baseline conductances, such that every edge lies on some simple outer-terminal path. Their effective conductances and every mixed derivative of total order at most 2d-1 agree at baseline. Some derivative of total order 2d differs. This holds in ordinary conductance coordinates, in logarithmic conductance coordinates, and for log conductance as the output.

Proof. The two seeds are four-edge cycles. A_0 has opposite terminals, hence unit-baseline conductance 1. B_0 has adjacent terminals, hence unit-baseline conductance 1+1/3=4/3. Label their four edges in any fixed correspondence. Each seed is simple, has four vertices and four edges, and every edge is on a terminal path.

At each stage add two new outer terminals and four new arms as in Lemma 5.1; use the previous network as the internal connection. Both sequences use the same new arm labels at each stage. This adds two vertices and four edges and preserves simplicity. An old edge lying on a simple u-v path lies on the simple outer path S-u-(old path)-v-T. Each of the four new arms lies on one of the two-arm paths S-u-T or S-v-T. Thus no edge is hidden by a disconnected component, a dangling branch, or a terminal-irrelevant decoration.

Write Delta_j=G_{A_j}-G_{B_j}. Repeated use of (5.2) gives the exact factorization

$$\Delta_d=\Delta_0
\prod_{j=1}^d
\frac{h_j^2}
{(1+\rho_j G_{A_{j-1}})(1+\rho_j G_{B_{j-1}})}. \tag{5.3}$$

All denominator factors are positive near the unit baseline. At that baseline each h_j=0, Delta_0=-1/3, and each wrapped conductance is 1. If delta a_j,delta b_j,delta c_j,delta d_j denote ordinary conductance deviations, then

$$h_j=\frac{\ell_j}{4}+O(\|\delta\|^2),\quad
\ell_j=\delta a_j-\delta b_j-\delta c_j+\delta d_j.$$

The innermost denominator at baseline is (1+1)(1+4/3)=14/3, and each later denominator is 4. Consequently the first nonzero homogeneous Taylor term is

$$\Delta_d
=-\frac{2}{7\,64^d}\prod_{j=1}^d\ell_j^2
+O(\|\delta\|^{2d+1}). \tag{5.4}$$

The product polynomial is nonzero because the arm coordinates at different levels are distinct. All derivatives below total order 2d therefore vanish for the difference, while at least one derivative at order 2d does not.

The logarithmic coordinate change has invertible linear part at a positive baseline, so it preserves the first nonzero total degree. Taking log of two positive outputs also preserves their difference's vanishing order, because log x-log y=(x-y) times an analytic factor nonzero on the diagonal x=y>0. This proves all stated versions. QED.

For a one-dimensional check set a_j=e^t at every layer and keep all other conductances at 1. Equation (5.4) becomes

$$\Delta_d(t)=-\frac{2}{7\,64^d}t^{2d}+O(t^{2d+1}). \tag{5.5}$$

The multivariate factorization, not this diagonal check alone, is what proves matching of all mixed derivatives.

At the finite setting a_j=2 and other conductances 1,

$$\mathcal W(x)=\frac{7+6x}{6+5x}.$$

For d=1, the two responses are 13/11 and 45/38, differing by -1/418. For d=2, they are 155/131 and 536/453, differing by -1/59343.

### 6. The worst required derivative order grows linearly with network size

Define K_M to be the least integer k with the following property: for any two connected positive-conductance networks with a common set of m<=M labeled edge controls, equality of the full response k-jets at the same positive multiplier baseline forces equality of their response functions for all positive multipliers. A k-jet includes the value and every mixed derivative of total order at most k. This definition concerns derivative order, not the number of derivative entries or experiments. Unknown baseline values can be absorbed into the coefficients, but are fixed within each response function.

#### Theorem 6.1. Size-dependent upper bound and linear-order lower bound

For M>=8,

$$2\left\lfloor\frac{M-4}{4}\right\rfloor
\le K_M\le 2M-1. \tag{6.1}$$

Thus K_M has order M. The constants in (6.1) are not asserted to be optimal.

Proof of the upper bound. Ground terminal t and partition the resulting (n-1)-dimensional Laplacian by s and the interior vertices. The interior block is L. Schur elimination and the unit-boundary energy identity give

$$G(c)=\frac{\det L^{(t)}(c)}{\det L(c)}. \tag{6.2}$$

Both matrices are positive definite on the positive orthant; when n=2 the denominator is the empty determinant 1. Their entries are linear in conductances. Therefore the numerator is a polynomial of degree n-1 and the denominator one of degree n-2. This is also the familiar tree/forest representation [R6], but no combinatorial enumeration is needed for the proof.

For two networks the difference is a polynomial N divided by a denominator nonzero near the baseline. The degree of N is at most n_1+n_2-3. A connected network with m edges has n<=m+1, so this degree is at most 2M-1. If all derivatives of the response difference through that degree vanish, the same is true of N, by multiplication by the analytic denominator. A polynomial of degree at most 2M-1 whose Taylor coefficients through that degree are all zero is identically zero. Hence the two rational functions agree on the entire positive orthant. Local exponential control coordinates and positive logarithmic output do not change finite-order equality, by the argument used after (5.4).

For the lower bound choose d=floor((M-4)/4). Theorem 5.2 gives two networks using at most M edges with equal (2d-1)-jets and unequal response functions. Thus K_M>=2d. QED.

In particular the negative result is not that a fixed finite network needs infinitely many derivatives. Size supplies a finite upper bound. What fails is a universal finite order valid across arbitrarily large balanced networks. The active subclass, by contrast, admits the uniform optimal order two.

### 7. Exact active identification has no unconditional uniform stability

#### Theorem 7.1. Instability at fixed size and bounded conductances

There exist two fixed simple connected graphs with n=8,m=12, a family of common labeled baseline conductances in [1,2], and a fixed labeled multiplier r in {1,2}^12, such that:

1. Every baseline edge current in both graphs is nonzero.
2. Their observable tuples (G_0,p,H) approach one another.
3. Their finitely rescaled effective conductances remain separated in the limit by 1/59343.

Therefore there is no modulus tending to zero with the raw data error that controls global replay uniformly over all active baselines, even under these size, conductance, and multiplier bounds.

Proof. Take d=2 in Theorem 5.2. At both layers set a_j=1+epsilon with 0 < epsilon<=1 and all other conductances to 1. Both seeds have nonzero edge drops under a nonzero terminal voltage. At every wrapping level h_j>0, so the inner voltage difference h_j/(1+rho_j x) is nonzero. Each junction lies strictly between the outer potentials, so the four arm drops are nonzero. Induction proves that every edge of both full networks is active.

At epsilon=0 the two analytic conductance functions differ only from total degree four onward, by (5.4). Their value, first derivatives, and second derivatives therefore approach one another as epsilon tends to zero. This remains true for the data (G_0,p,H) based on logarithmic controls.

Fix r to multiply the a arm of each layer by 2 and leave every other edge unchanged. The target a arms tend to 2 as epsilon tends to zero. Continuity and the explicit d=2 calculations after (5.5) give limiting target responses 155/131 and 536/453, whose difference is -1/59343. A proposed uniform recovery modulus would tend to zero along this pair while the actual error remains separated, which is impossible. QED.

This is a uniform statement across two unknown graphs, not a failure of continuity of the forward problem on a fixed graph. It also does not contradict Theorem 3.1: the exact jets differ at every positive epsilon. The small edge power fractions tend to zero as balance is approached.

### 8. A quantitative stable regime

#### Proposition 8.1. A spectral margin from the weakest active edge

Let rho=min_i p_i>0. Every nonzero singular value, and thus every absolute nonzero eigenvalue, of H is at least rho. Also norm(H)<=max_i p_i<=1, using the Euclidean operator norm.

Proof. H=W^{1/2}KW^{1/2}; the nonzero singular values of K are 1 and its rank is m-1. The min-max characterization of singular values gives sigma_j(AB)>=sigma_min(A)sigma_j(B) for invertible A, and the analogous inequality for right multiplication. Applying both inequalities yields sigma_j(H)>=rho for j<=m-1. The upper bound follows from norm(K)<=1 and norm(W^{1/2})^2=max p_i. When m=1 there are no nonzero singular values and the lower assertion is vacuous. QED.

If a symmetric measurement Hhat satisfies norm(Hhat-H) < rho/2, its eigenvalues outside [-rho/2,rho/2] have the correct positive and negative counts by the eigenvalue min-max perturbation bound. This provides a conditional way to recover the counts in Proposition 2.1. It does not certify arbitrary noisy data as graph-realizable.

#### Theorem 8.2. Uniform replay bounds on a sensitivity-restricted class

Consider two genuine active network data sets of the same edge dimension, with normalized vectors q,q' and projectors P,P'. Set

$$\delta=\|q-q'\|,\quad \eta=\|P-P'\|.$$

For constants 0 < a<=b and a common positive multiplier matrix with aI<=R<=bI, set kappa=b/a and

$$E=\delta+\eta\sqrt{\kappa-1}.$$

Writing f and f' for their normalized responses G(c^0 odot r)/G_0, one has

$$|f-f'|\le 2b\sqrt{\kappa}\,E+bE^2. \tag{8.1}$$

If additionally p_i,p'_i>=rho>0, epsilon_p=norm(p-p')_2, and epsilon_H=norm(H-H')_op, the input quantities can be bounded by

$$\delta\le\frac{\epsilon_p}{2\sqrt{\rho}},\qquad
\eta\le\delta+\frac{\epsilon_H}{2\rho}
+\frac{\epsilon_p}{2\rho^2}. \tag{8.2}$$

Proof. Let y be the minimizing variation for (q,P). The trial y=0 gives f<=b. Since q is unit and orthogonal to y, f>=a(1+norm(y)^2), so norm(y)<=sqrt(kappa-1) and norm(q+y)<=sqrt(kappa). The vector P'y is feasible for the second minimization. Its corresponding full vector differs from q+y by at most delta+eta norm(y)<=E. Expanding the quadratic energy changes its value by at most 2b sqrt(kappa)E+bE^2. This proves an upper bound on f'-f; exchange the roles to obtain (8.1).

For (8.2), the coordinate identity
sqrt(p_i)-sqrt(p'_i)=(p_i-p'_i)/(sqrt(p_i)+sqrt(p'_i))
gives the first bound. Let D=W^{-1/2}, D'=W'^{-1/2}. Their operator norms are at most rho^{-1/2}, and the scalar derivative of x^{-1/2} on [rho,infinity) gives
norm(D-D')<=epsilon_p/(2rho^{3/2}).
Expanding DHD-D'H'D' and using norm(H')<=1 yields

$$\|K-K'\|\le \epsilon_H/\rho+\epsilon_p/\rho^2.$$

Finally P=(I-qq^T-K)/2 and norm(qq^T-q'q'^T)<=2delta give the claimed eta bound. QED.

These bounds compare realizable exact data, or two candidate physical models compatible with an error budget. They do not assert that an arbitrary perturbed matrix is already a projector. The constants are certified, not claimed sharp. Unnormalized output error also requires control of G_0; for example, since a<=f,f'<=b,

$$|G_0f-G'_0f'|\le G_0|f-f'|+b|G_0-G'_0|.$$

### 9. Generic activity and why the obstruction is not universal

#### Proposition 9.1. Active baselines are open and dense for terminal-relevant graphs

If every edge lies on some simple s-t path, the set of positive conductances at which all edge voltage drops are nonzero is open and dense.

Proof. Each edge voltage drop is a rational function with nonvanishing positive-orthant denominator. Fix one edge e and choose an s-t simple path containing it. Set path conductances to 1 and all off-path conductances to epsilon>0. The path-only unit-voltage energy has a unique minimizing potential profile along the path, with nonzero drop on each path edge. Extend that profile to all other vertices with values in [0,1]. Its extra energy is at most m epsilon. The true minimizer therefore has path energy at most the path minimum plus m epsilon. By the strictly positive quadratic energy gap for perturbations of the fixed-endpoint path, its path voltage differences converge to the nonzero path-only values. In particular the voltage drop of e is not an identically zero rational function.

A nonzero real polynomial cannot vanish on an open set. Hence the zero set of the numerator for each edge drop is closed with empty interior within the positive orthant; its complement is open dense. A finite intersection of these complements is open dense. QED.

Thus an ideal independent change of operating point can generically recover the active setting of Theorem 3.1. No quantitative sensitivity margin or noise guarantee follows merely from density. Theorem 7.1 explains why this qualification matters. Proposition 11.4 supplies a finite exact-measurement rebasing procedure, with its noise limitation stated explicitly.

### 10. Sharp relative prediction from a complete mixed jet

The exact-identification cutoff of Section 6 does not describe how accurately a lower-order jet can predict a finite perturbation. We now give a dimension-uniform answer, including its dependence on the allowed control contrast. Activity is not assumed anywhere in this section.

#### 10.1. Information model and minimax loss

For a network with a positive baseline, write

$$f(r)=\frac{G(c^0\odot r)}{G(c^0)},\qquad r\in(0,\infty)^m.$$

Let $J_k f$ denote its complete ordinary mixed jet at the all-ones vector: the value and every partial derivative of total order at most $k$. The integer $k$ may be zero. The observed edge dimension and labels, $J_k f$, and a target $r\in[M^{-1},M]^m$ are supplied to an estimator; the wiring is unknown. Equivalently, one can supply the baseline scale and the complete jet in logarithmic control coordinates, with either conductance or its logarithm as output. Analytic changes of variables and scalar reciprocation determine either finite jet from the other.

An estimator is a family of functions, one for each finite edge dimension, of these observations. Define

$$\mathcal E_k(M)=\inf_{\mathcal A}\ \sup_{m,\,G,\,c^0,\,r\in[M^{-1},M]^m}
\left|\frac{\mathcal A(m,J_k f,r)}{f(r)}-1\right|. \tag{10.1}$$

The supremum ranges over the finite connected positive networks of Section 1 and all their positive baselines. No bound on $m$ is imposed. The same upper bounds below apply if the class is restricted to simple graphs with every edge on a terminal path, and the lower bounds are realized within that restricted class. Including the exact baseline conductances, vertex count and baseline scale as additional data does not invalidate those lower bounds, because the two lower examples share them.

This definition concerns exact derivative information, not a budget of scalar readings. A full $m$-variable jet has $\binom{m+k}{k}$ entries before accounting for identities among them. Randomization cannot improve the risk if it is defined with worst-case expected absolute relative loss: replacing a randomized prediction by its conditional mean can only decrease that loss by convexity.

#### Theorem 10.1. Uniform sharp exponential rate

For $M>1$, put $r_M=(M-1)/(M+1)$. For every integer $k\ge0$,

$$\frac{r_M^{\,2\lfloor k/2\rfloor+2}}7
\ \le\ \mathcal E_k(M)
\ \le\ \frac{2r_M^{k+1}}{1+r_M^{2k+2}}. \tag{10.2}$$

In particular, for every $M\ge2$ and $k\ge0$,

$$\boxed{\frac1{21}r_M^{k+1}\le\mathcal E_k(M)\le2r_M^{k+1}.} \tag{10.3}$$

The constants in (10.3) are independent of dimension, contrast and derivative order. Section 19 attains the upper bound as a supremum. At $M=1$ the target equals the baseline and $\mathcal E_k(1)=0$.

##### Proof of the upper bound

Ground terminal $t$, but retain the source terminal $s$ among the unknowns. Let $L_0^{(t)}$ be this entire grounded baseline Laplacian and $L_r^{(t)}$ the target Laplacian. Both are positive definite by connectedness. Applying a unit current at $s$ and extracting its voltage gives the effective resistance

$$R_0=e_s^T(L_0^{(t)})^{-1}e_s=\frac1{G_0}.$$

This equality follows directly by rescaling the unit-voltage equilibrium: its source current is $G_0$, so dividing its voltages and currents by $G_0$ gives the unit-current solution. Define

$$A=(L_0^{(t)})^{-1/2}L_r^{(t)}(L_0^{(t)})^{-1/2},\qquad
u=\frac{(L_0^{(t)})^{-1/2}e_s}{\sqrt{R_0}}.$$

Then $u^Tu=1$ and $M^{-1}I\le A\le MI$, because the same inequalities hold between the two Laplacian quadratic forms. Along the affine control path $r(t)=\mathbf1+t(r-\mathbf1)$, linearity of the Laplacian gives

$$h(t):=\frac1{f(r(t))}=u^T[I+t(A-I)]^{-1}u. \tag{10.4}$$

The complete jet determines the first $k$ derivatives along this path by the multivariate chain rule. Since $f(\mathbf1)=1$, finite reciprocal-series arithmetic determines the first $k$ derivatives of $h$. Expanding the inverse near zero yields

$$\mu_j:=u^T(A-I)^j u=\frac{(-1)^j}{j!}h^{(j)}(0),\qquad 0\le j\le k. \tag{10.5}$$

The binomial identity therefore determines $u^TA^j u$ for $j\le k$ from the supplied observations. The unknown matrix and vector only prove the representation; they are not required inputs to the estimator.

Set $a=M^{-1}$, $b=M$, and $n=k+1$. Let $T_n$ be the Chebyshev polynomial characterized by $T_n(\cos\theta)=\cos(n\theta)$, or equivalently by $T_0=1$, $T_1=x$, $T_{n+1}=2xT_n-T_{n-1}$. Define

$$Q_n(x)=\frac{T_n((a+b-2x)/(b-a))}{T_n((a+b)/(b-a))},
\qquad p_k(x)=\frac{1-Q_n(x)}x. \tag{10.6}$$

Since $Q_n(0)=1$, the apparent division in $p_k$ cancels, leaving a polynomial of degree at most $k$. On $[a,b]$ the numerator of $Q_n$ has absolute value at most one. For $z>1$, the recurrence gives

$$T_n(z)=\tfrac12\left[(z+\sqrt{z^2-1})^n+(z-\sqrt{z^2-1})^n\right].$$

At $z=(a+b)/(b-a)$ one has $z-\sqrt{z^2-1}=r_M$. Thus

$$|Q_n(x)|\le\varepsilon_n:=\frac{2r_M^n}{1+r_M^{2n}}<1
\quad (a\le x\le b). \tag{10.7}$$

Use (10.5) to evaluate the scalar $\widehat h=u^Tp_k(A)u$. Diagonalizing the real symmetric positive matrix $A$ and applying the scalar residual bound term by term gives

$$ (1-\varepsilon_n)h(1)\le\widehat h\le(1+\varepsilon_n)h(1).$$

In particular $\widehat h>0$. Return

$$\widehat f=\frac{1-\varepsilon_n^2}{\widehat h}. \tag{10.8}$$

Because $h(1)=1/f(r)$, the preceding two inequalities imply

$$1-\varepsilon_n\le\frac{\widehat f}{f(r)}\le1+\varepsilon_n.$$

This proves the upper bound for every network and target in (10.1). No nonzero-current condition or lower bound on a single edge sensitivity was used. The positive-resolvent representation and Chebyshev residual construction are classical matrix and moment methods; the claim of this theorem is their comparison with the complete mixed-jet lower bound in the same physical class.

##### Proof of the lower bound

Take the simple unit-baseline pair $A_d,B_d$ of Theorem 5.2 with $d=\lfloor k/2\rfloor+1$. Its two normalized response jets agree through degree $2d-1\ge k$, and both baseline conductances equal one. Leave the seed edges at one. At every wrapping layer choose the crossed arms

$$a_j=d_j=M,\qquad b_j=c_j=M^{-1}.$$

To distinguish the arm $d_j$ from the layer count, the latter remains the integer $d$. Put $\zeta=2M/(M^2+1)$. Formula (5.1) gives $g=\rho=\zeta$ and $h^2=1-\zeta^2$, so the bridge acts by

$$\mathcal W(x)=\frac{x+\zeta}{1+\zeta x}.$$

The change of variable $z=(x-1)/(x+1)$ converts this map into multiplication by

$$\frac{1-\zeta}{1+\zeta}=r_M^2.$$

The seed values $1$ and $4/3$ correspond to $z=0$ and $z=1/7$. Their final target responses are therefore

$$ f_A=1,\qquad f_B=\frac{7+r_M^{2d}}{7-r_M^{2d}}. \tag{10.9}$$

For positive numbers $x < y$, a common scalar estimate $v$ has minimal possible maximum relative loss

$$\inf_v\max\{|v/x-1|,|v/y-1|\}=\frac{y-x}{y+x}. \tag{10.10}$$

Indeed, estimates outside $[x,y]$ cannot improve either endpoint comparison, and inside that interval the increasing and decreasing errors are equal at $v=2xy/(x+y)$. Applying (10.10) to (10.9) gives $r_M^{2d}/7$. The two inputs to any estimator are identical, proving the first inequality of (10.2).

The pair uses $m=4d+4$ edges and $n=2d+4$ vertices. Every edge lies on a simple terminal path. In terms of $k$, its edge count is $2k+8$ for even $k$ and $2k+6$ for odd $k$. Since $2d\le k+2$, and $r_M\ge1/3$ when $M\ge2$, the lower bound in (10.3) follows. QED.

#### Corollary 10.2. Joint order–contrast transition

For any sequence $M_j\ge2$ and integers $k_j\ge0$,

$$\mathcal E_{k_j}(M_j)\longrightarrow0
\quad\Longleftrightarrow\quad
\frac{k_j+1}{M_j}\longrightarrow\infty. \tag{10.11}$$

For $0<\delta<1$ the explicit necessary and sufficient inequalities are

$$\mathcal E_k(M)\le\delta
\ \Longrightarrow\ 
k+1\ge\frac{[\log(1/(21\delta))]_+}{\log((M+1)/(M-1))}, \tag{10.12}$$

$$k+1\ge\frac{\log(2/\delta)}{\log((M+1)/(M-1))}
\ \Longrightarrow\ \mathcal E_k(M)\le\delta. \tag{10.13}$$

Proof. With $x=1/M\le1/2$, integration of $1/(1-t^2)$ gives

$$\frac2M\le\log\frac{M+1}{M-1}=2\int_0^{1/M}\frac{dt}{1-t^2}\le\frac8{3M}.$$

Combine these inequalities with (10.3). The logarithms in (10.12)–(10.13) follow by rearranging the same bounds; $[x]_+=\max\{x,0\}$. QED.

Thus, as the tolerance tends to zero, the required order plus one is $\Theta(M\log(1/\delta))$, uniformly for $M\ge2$. In terms of the maximal control contrast $\kappa=M^2$, this is $\Theta(\sqrt\kappa\log(1/\delta))$. These are statements about the full-jet oracle. They do not imply stable numerical differentiation from noisy measurements. They also do not assert a positive error at arbitrarily high order for a fixed finite $m$: Theorem 6.1 supplies an exact finite-degree cutoff at each fixed size.


### 11. Finite measurements at an active operating point

The full-jet oracle is an information model. The next result replaces derivatives by a concrete list of finite scalar measurements when the baseline is active. It then gives a fully specified reconstruction from inaccurate readings under an explicit sensitivity margin.

#### Lemma 11.1. A finite subset perturbation

Use the unit vector $q$ and orthogonal projector $P$ of Section 2. For a subset $S$ of edge labels, let $q_S$ be its restricted vector and $P_S$ its principal submatrix. If the edges in $S$ are multiplied by $1+t$, with $|t|\le1/2$, then

$$f_S(t)=1+tq_S^T(I+tP_S)^{-1}q_S. \tag{11.1}$$

Proof. Let $E_S$ insert vectors on the coordinates of $S$, so the perturbed multiplier matrix is $I+tE_SE_S^T$. By (3.1), the minimizing variation $y\in\operatorname{im}P$ satisfies

$$y+tPE_SE_S^Ty=-tPE_Sq_S.$$

Consequently $E_S^T(q+y)=(I+tP_S)^{-1}q_S$. The inverse exists because $P_S$ is a positive contraction. Substituting the minimizing vector into the quadratic energy gives

$$1+tq_S^Tq_S-t^2q_S^TP_S(I+tP_S)^{-1}q_S,$$

which equals (11.1). This is a finite rank-update identity, with no differentiation limit. QED.

#### Theorem 11.2. An explicit two-edge protocol

At an active baseline, exactly $m^2+m+1$ scalar conductance readings suffice for an explicit protocol to recover the full response to every positive multiplier. Each nonbaseline reading changes at most two edges, and uses only the multipliers $1/2$ and $3/2$ relative to that baseline.

Proof and protocol. Measure $G_0$ once. For every singleton and every unordered pair $S$, measure the normalized responses at $t=1/2$ and $t=-1/2$, and form

$$U_S=f_S(1/2)-1,\qquad V_S=1-f_S(-1/2),$$

$$B_S=\frac{4U_SV_S}{U_S+V_S},\qquad
A_S=\frac{2(V_S-U_S)}{U_S+V_S}. \tag{11.2}$$

Both $U_S$ and $V_S$ are positive at an active baseline, by (11.1). For a singleton $i$, writing $a_i=P_{ii}$ gives

$$U_i=\frac{p_i}{2+a_i},\qquad V_i=\frac{p_i}{2-a_i},\qquad
B_i=p_i,\quad A_i=a_i. \tag{11.3}$$

For $S=\{i,j\}$, write $p=p_i+p_j$, $s=a_i+a_j$, $c=P_{ij}$, $D=a_ia_j-c^2$, and

$$\beta=p_i a_j+p_j a_i-2\sqrt{p_ip_j}\,c.$$

Direct inversion of the two-by-two matrix in (11.1) gives

$$f_S(t)-1=\frac{pt+\beta t^2}{1+st+Dt^2}. \tag{11.4}$$

At the two measured values of $t$, multiplying by the respective denominators gives

$$U_S(4+2s+D)=2p+\beta,\qquad
V_S(4-2s+D)=2p-\beta.$$

The sum solves for $4+D$; substituting it in the difference yields $\beta=sB_S-pA_S$. Hence

$$P_{ij}=\frac{p_i a_j+p_j a_i-(a_i+a_j)B_{ij}+(p_i+p_j)A_{ij}}
{2\sqrt{p_ip_j}}. \tag{11.5}$$

Equations (11.3)–(11.5) recover $q$ and $P$, and Theorem 3.1 replays every positive target. The reading count is $1+2m+2\binom m2=m^2+m+1$. QED.

This is a constructive upper bound on this protocol's cost, not an optimality theorem for exact real-valued scalar queries. In particular, when the baseline edge weights are all known and only a finite collection of graph topologies is possible, generic infinite-precision real readings can distinguish finitely many different analytic response functions. An unrestricted parameter-space dimension argument would not justify a matching query lower bound for those discrete physical models.

#### Theorem 11.3. A computable noise certificate

Suppose the true baseline satisfies $p_i\ge\rho>0$ for every edge, and each normalized nonbaseline reading in Theorem 11.2 has absolute error at most $\epsilon$. The errors may be arbitrary and correlated. Assume

$$0<\epsilon\le\frac{\rho^2}{2304m}. \tag{11.6}$$

The following procedure returns a unit vector $\widehat q$ and orthogonal projector $\widehat P$ satisfying $\widehat P\widehat q=0$, with

$$\delta:=\|\widehat q-q\|\le\frac{16\sqrt m\epsilon}{\sqrt\rho},\qquad
\eta:=\|\widehat P-P\|\le\frac{576m\epsilon}{\rho^2}. \tag{11.7}$$

For $aI\le R\le bI$, put $\kappa=b/a$ and $E=\delta+\eta\sqrt{\kappa-1}$. The surrogate prediction

$$\widehat f(R)=\min_{y\in\operatorname{im}\widehat P}
(\widehat q+y)^TR(\widehat q+y) \tag{11.8}$$

then satisfies

$$|\widehat f-f|\le2b\sqrt\kappa E+bE^2,\qquad
\left|\frac{\widehat f}{f}-1\right|\le2\kappa^{3/2}E+\kappa E^2. \tag{11.9}$$

The procedure is as follows. Form $\widehat U_S,\widehat V_S$ from the observed readings and evaluate (11.2). For a singleton, clip its estimated $B_i$ to $[\rho/2,1]$ and call the result $\widehat p_i$; clip its estimated $A_i$ to $[0,1]$ and call it $\widehat a_i$. For a pair, clip its estimated $A_{ij}$ to $[0,1]$ and $B_{ij}$ to $[0,2]$. Form a symmetric matrix $Z$ with $Z_{ii}=\widehat a_i$ and the off-diagonal formula (11.5), replacing each input by these clipped quantities. Let

$$v_i=\sqrt{\widehat p_i},\quad \widehat q=v/\|v\|,\quad
\Pi=I-\widehat q\widehat q^T,\quad C=\Pi Z\Pi.$$

Finally, let $\widehat P$ be the spectral projector of $C$ onto eigenvalues greater than $1/2$. Evaluate (11.8) by the positive linear solve in (3.2), using the computed pair. This construction does not assert that the surrogate is the response of a physical graph.

##### Proof: scalar errors

Set $p_S=\|q_S\|^2$. Diagonalize the positive contraction $P_S$ with eigenvalues $\lambda_l\in[0,1]$ and squared coordinates $w_l\ge0$ of $q_S$. Then

$$U_S=\tfrac12\sum_l\frac{w_l}{1+\lambda_l/2},\qquad
V_S=\tfrac12\sum_l\frac{w_l}{1-\lambda_l/2}.$$

It follows that

$$U_S\ge p_S/3,\quad V_S\ge p_S/2,\quad
p_S\le U_S+V_S\le4p_S/3. \tag{11.10}$$

Moreover, $A_S$ is the weighted mean of the $\lambda_l$ with weights $w_l/(1-\lambda_l^2/4)$, so $0\le A_S\le1$. Since $4UV\le(U+V)^2$ and $p_S\le1$, one has $0 < B_S\le4/3$. Thus all clipping intervals contain the exact values.

For every nonempty queried subset $p_S\ge\rho$. Assumption (11.6) implies $\epsilon\le\rho/6$, so the noisy $\widehat U_S,\widehat V_S$ and all points on the segment joining them to the exact pair are positive, with sum at least $\rho/2$. Along this segment,

$$|\partial_U B|,|\partial_V B|\le4,\qquad
|\partial_U A|,|\partial_V A|\le8/\rho.$$

For example $\partial_U B=4V^2/(U+V)^2$ and $|\partial_U A|=4V/(U+V)^2$. The mean-value estimate gives

$$|\widehat B_S-B_S|\le8\epsilon,\qquad
|\widehat A_S-A_S|\le16\epsilon/\rho. \tag{11.11}$$

Clipping cannot enlarge these distances.

##### Proof: matrix correction

Let $N_{ij}$ denote the numerator of (11.5) and $\widehat N_{ij}$ its clipped estimate. Product telescoping, using $p_i+p_j\le1$, $\widehat p_i\le1$, the bounds $0\le a_i,\widehat a_i,A_{ij},\widehat A_{ij}\le1$, and $\widehat B_{ij}\le2$, yields

$$|\widehat N_{ij}-N_{ij}|\le48\epsilon+96\epsilon/\rho\le144\epsilon/\rho. \tag{11.12}$$

Here the first two products contribute at most $16\epsilon+16\epsilon/\rho$ together; the product involving $B_{ij}$ contributes at most $16\epsilon+64\epsilon/\rho$; and the product involving $A_{ij}$ contributes at most $16\epsilon+16\epsilon/\rho$. These bounds follow by choosing the exact sum $p_i+p_j$ in the factor multiplying the $A$ error and the clipped factors in the remaining product differences.

The exact $w_{ij}=\sqrt{p_ip_j}$ is at least $\rho$, its estimate is at least $\rho/2$, and

$$|\widehat w_{ij}-w_{ij}|\le16\epsilon/\sqrt\rho.$$

To see the last bound, apply $|\sqrt x-\sqrt y|=|x-y|/(\sqrt x+\sqrt y)$ to each factor; each exact $p$ is at least $\rho$ and each other square-root factor is at most one. Since $|P_{ij}|\le1$ and $N_{ij}=2w_{ij}P_{ij}$, division in (11.5) gives

$$|Z_{ij}-P_{ij}|\le144\epsilon/\rho^2+32\epsilon/\rho^{3/2}
\le176\epsilon/\rho^2.$$

The diagonal error is at most $16\epsilon/\rho$, so a convenient common operator bound is

$$\|Z-P\|\le256m\epsilon/\rho^2. \tag{11.13}$$

The coordinate square-root error is at most $8\epsilon/\sqrt\rho$. For any nonzero $v$ and unit $q$, $\|v/\|v\|-q\|\le2\|v-q\|$ by the reverse triangle inequality. This proves the first bound in (11.7). Also $Pq=0$ implies $\|\Pi P\Pi-P\|\le2\delta$. Therefore

$$\|C-P\|\le256m\epsilon/\rho^2+2\delta
\le288m\epsilon/\rho^2\le1/8. \tag{11.14}$$

The min-max eigenvalue principle places every eigenvalue of $C$ within $\|C-P\|$ of either zero or one. Rounding at $1/2$ changes $C$ by at most that same norm, proving $\|\widehat P-P\|\le576m\epsilon/\rho^2$. Finally $C\widehat q=0$, so the rounded positive spectral subspace is orthogonal to $\widehat q$ and $\widehat P\widehat q=0$ exactly.

##### Proof: prediction

The proof of (8.1) uses only unit vectors and orthogonal projectors annihilating those vectors, so it applies to the computed surrogate. Explicitly, the true minimizer $y$ obeys $a(1+\|y\|^2)\le f\le b$, giving $\|y\|\le\sqrt{\kappa-1}$ and $\|q+y\|\le\sqrt\kappa$. The surrogate feasible vector $\widehat P y$ changes the full vector by at most $E$. Expansion of its $R$-energy gives one side of (11.9); exchanging the two admissible pairs gives the other. Since $f\ge a$, division proves the relative bound. QED.

Neither the constants nor the powers of $\rho$ in this sufficient certificate are claimed optimal. A known sensitivity margin is an actual assumption, not a conclusion of positivity of conductances. If the baseline itself is measured with raw error at most $\epsilon_{\rm raw}G_0$, and all query readings obey the same raw bound, then for $\epsilon_{\rm raw}\le1/2$ normalization introduces error at most $5\epsilon_{\rm raw}$. Indeed the true queried ratios lie in $[1/2,3/2]$, and

$$\left|\frac{f+e}{1+e_0}-f\right|
\le\frac{\epsilon_{\rm raw}(1+f)}{1-\epsilon_{\rm raw}}
\le5\epsilon_{\rm raw}.$$

Use $\epsilon=5\epsilon_{\rm raw}$ in (11.6)–(11.9); multiplying back by the measured baseline incurs the additional scale error described after (8.2).

#### Proposition 11.4. Finite randomized rebasing

If every edge lies on a simple terminal path, there is an exact-measurement protocol that changes the baseline by finite factors in $[1,2]$, finds an active point with expected fewer than two independent draws, and then applies Theorem 11.2. It uses an expected $O(m^2)$ scalar readings. A version stopped after $L\ge1$ attempts fails with probability less than $2^{-L}$ and uses $O(m^2+mL)$ readings.

Proof. Proposition 9.1 shows that each edge drop is a nonzero rational function of the relative conductances. Its denominator is the positive interior determinant. By Cramer's rule, each numerator has total degree at most $n-2\le m-1$: an interior potential numerator replaces one of the $n-2$ linear columns by a linear boundary column; a terminal-to-interior drop subtracts that numerator from the determinant. For $n=2$, the empty determinant is one and drops are nonzero constants.

Independently choose every relative conductance from any $N=\max\{1,2m(m-1)+1\}$ distinct numbers in $[1,2]$. A nonzero polynomial of total degree at most $D$ vanishes on a uniformly chosen Cartesian grid with probability at most $D/N$. For completeness, write it as a polynomial in its last variable with leading degree $j$ and nonzero leading coefficient of degree at most $D-j$ in the other variables. By induction, that leading coefficient vanishes with probability at most $(D-j)/N$; otherwise the last-variable polynomial has at most $j$ roots. The union of the two events has probability at most $D/N$. The one-variable start is the elementary root count.

A union bound over the $m$ edge numerators gives failure probability at most $m(m-1)/N<1/2$. An edge is active exactly when a positive singleton perturbation increases the scalar response, by (11.1); this identity also holds at a zero-current coordinate by retaining its signed normalized edge vector. Thus a baseline reading and $m$ positive singleton tests check a draw. Independent retries have success probability greater than one half, so the expected number is less than two and the failure probability after $L$ is less than $2^{-L}$. The final successful draw supplies the baseline for Theorem 11.2. Convert any desired original target to multipliers relative to this new baseline before replay. QED.

The polynomial zero bound is the classical finite-grid argument commonly called the Schwartz–Zippel bound. This proposition assumes exact readings; it gives no dimension-uniform lower bound on the smallest nonzero $p_i$. Dense rebasing is also an additional capability compared with the sparse original-baseline interventions considered below. For noisy training restricted to a box, every actual queried setting, including the tests after rebasing, must belong to that box for the corresponding lower bound to apply.


### 12. Finite training regions, noise and coordinated controls

This section considers scalar function evaluations, rather than exact derivatives. The training settings are constrained to a fixed box around the unit baseline. The target may lie in a larger box and is not directly queried. Without that observation restriction, a scalar target could simply be measured.

#### Lemma 12.1. Sharp logarithmic contraction of one bridge

If all four arms of (5.1) lie in $[\ell,u]$, where $0<\ell\le u$, then for every $x,y>0$,

$$|\log\mathcal W(x)-\log\mathcal W(y)|
\le q_{\ell,u}|\log x-\log y|,
\qquad q_{\ell,u}=\left(\frac{\sqrt u-\sqrt\ell}{\sqrt u+\sqrt\ell}\right)^2. \tag{12.1}$$

The coefficient is attained as a local logarithmic derivative with crossed extreme arms $a=d=u$, $b=c=\ell$, at load $x=\sqrt{\ell u}$.

Proof. Write $A=g\rho+h^2$, so $\mathcal W(x)=(Ax+g)/(\rho x+1)$. Its logarithmic derivative is

$$D(x):=\frac{d\log\mathcal W(x)}{d\log x}
=\frac{h^2x}{(1+\rho x)(g+Ax)}\ge0.$$

Dividing the denominator by $x$ and applying the arithmetic–geometric mean inequality gives

$$\rho Ax+(A+\rho g)+g/x\ge(\sqrt A+\sqrt{\rho g})^2.$$

Equality holds at $x=\sqrt{g/(\rho A)}$. Thus

$$\sup_{x>0}D(x)=\frac{h^2}{(\sqrt A+\sqrt{\rho g})^2}
=\frac{\sqrt{1+h^2/(g\rho)}-1}{\sqrt{1+h^2/(g\rho)}+1}. \tag{12.2}$$

For $s=a+b$, $t=c+d$, $\theta=a/s$ and $\phi=c/t$, the bridge parameters are

$$g=s\theta(1-\theta)+t\phi(1-\phi),\quad
\rho=s^{-1}+t^{-1},\quad h=\theta-\phi.$$

Cauchy–Schwarz yields

$$g\rho\ge\left(\sqrt{\theta(1-\theta)}+\sqrt{\phi(1-\phi)}\right)^2.$$

Both $\theta$ and $\phi$ belong to $[\ell/(\ell+u),u/(\ell+u)]$. Set $X=\sqrt{\theta/(1-\theta)}$, $Y=\sqrt{\phi/(1-\phi)}$ and $T=\sqrt{u/\ell}$. Then $X,Y\in[T^{-1},T]$, and simplification gives

$$\frac{|\theta-\phi|}{\sqrt{\theta(1-\theta)}+\sqrt{\phi(1-\phi)}}
=\frac{|X-Y|}{1+XY}\le\frac{T-T^{-1}}2
=\frac{u-\ell}{2\sqrt{\ell u}}.$$

To verify the middle inequality, assume $X\ge Y$ by symmetry. The fraction increases with $X$ and decreases with $Y$, since its respective derivatives have numerators $1+Y^2$ and $-(1+X^2)$. Its maximum on the rectangle is attained at $X=T,Y=T^{-1}$. It follows that $h^2/(g\rho)\le(u-\ell)^2/(4\ell u)$. Substitution in the increasing expression (12.2) proves $D(x)\le q_{\ell,u}$, and integration in $\log x$ proves (12.1). With crossed extreme arms all inequalities are equalities; then $A=1$ and $g=\ell u\rho$, so the maximizing load is $\sqrt{\ell u}$. QED.

#### Theorem 12.2. The sharp training-box scale of the graph pair

For the pair $A_d,B_d$ of Theorem 5.2 and any fixed $M_0>1$, define

$$Q_d(M_0)=[M_0^{-1},M_0]^{4d+4},\quad
q_0=\left(\frac{M_0-1}{M_0+1}\right)^2,\quad
C_0=M_0\log(4M_0^2/3).$$

For every integer $d\ge1$,

$$\frac{2q_0^d}{7-q_0^d}
\le\sup_{r\in Q_d(M_0)}|G_{A_d}(r)-G_{B_d}(r)|
\le C_0q_0^d. \tag{12.3}$$

Thus the exponential base $q_0$ is sharp for this family, with constants independent of $d$.

Proof. Monotonicity and homogeneity of the Dirichlet minimum give seed ranges $G_{A_0}\in[M_0^{-1},M_0]$ and $G_{B_0}\in[4/(3M_0),4M_0/3]$. Consequently

$$|\log G_{A_0}-\log G_{B_0}|\le\log(4M_0^2/3).$$

Apply Lemma 12.1 through each wrapping layer. With $\ell=M_0^{-1}$ and $u=M_0$, its contraction factor is $q_0$. Every wrapped unit-baseline response equals one, so its response anywhere in the full multiplier box is at most $M_0$. The scalar inequality $|x-y|\le\max(x,y)|\log x-\log y|$ then proves the upper bound. The crossed-arm setting of (10.9) with $M=M_0$ proves the lower bound exactly. QED.

#### Proposition 12.3. A constant target gap at polynomial contrast

For each $d\ge1$ choose $M_1=4d+1$. Keep all seed controls at one and use crossed arms with amplitude $M_1$ in every layer. At this common target $r^*$,

$$G_{A_d}(r^*)=1,\qquad G_{B_d}(r^*)-G_{A_d}(r^*)\ge1/10. \tag{12.4}$$

All target multipliers belong to $[M_1^{-1},M_1]$, so their contrast is $M_1^2=(4d+1)^2$, polynomial in the edge count $m=4d+4$.

Proof. In (10.9) the factor $z=r_{M_1}^{2d}$ becomes $(1+1/(2d))^{-2d}$. For every positive integer $N$,

$$\left(1+\frac1N\right)^N
=\sum_{j=0}^N\binom NjN^{-j}\le\sum_{j=0}^N\frac1{j!}<3.$$

The final bound follows from $j!\ge2^{j-1}$ for $j\ge1$, with strict improvement for $j\ge3$; the first two values of $N$ also satisfy it directly. Hence $z>1/3$, and the gap $2z/(7-z)$ is at least $1/10$. QED.

#### Theorem 12.4. Bounded-error and adaptive Gaussian observations

Fix the training box $Q_d(2)=[1/2,2]^{4d+4}$ and put

$$D_d=2\log(16/3)\,9^{-d}.$$

Use the target $r^*$ of Proposition 12.3. The following conclusions hold even when every training query may tune every edge, and even when queries are chosen adaptively.

1. If each reading has an unknown absolute error at most $\epsilon\ge D_d/2$, no estimator can guarantee target absolute error strictly below $1/20$ on both graphs. Arbitrarily many queries, or the entire noisy training response function, do not remove this obstruction. The same lower bound holds for the maximum expected absolute loss of randomized estimators.
2. If readings have fresh independent Gaussian noise of variance $\sigma^2>0$, the two full transcript laws of any strategy making $N$ queries satisfy

$$\operatorname{KL}(\mathbb P_A,\mathbb P_B)\le\frac{ND_d^2}{2\sigma^2}. \tag{12.5}$$

If $N\le\sigma^2/(4D_d^2)$, the maximum of the two expected absolute target errors is at least $3/80$.

Proof of the first assertion. Theorem 12.2 bounds the two responses' difference by $D_d$ at every permitted setting. The common oracle

$$\overline G(r)=\tfrac12(G_{A_d}(r)+G_{B_d}(r))$$

is within $D_d/2$ of either truth. It supplies exactly the same answers under both hypotheses, including along an adaptive query history. Their target values differ by at least $1/10$, so the triangle inequality makes one of the two errors at least $1/20$. For randomized algorithms, integrate the same inequality over their private randomness; the sum of the two expected losses is still at least the target gap.

Proof of the second assertion. Include all private randomness in the transcript, with the same distribution under both graphs. At a fixed realized history, the next query is the same measurable function of the history and private randomness under both hypotheses. The two conditional observation distributions are normal with variance $\sigma^2$ and mean difference at most $D_d$. Direct integration of their log-density ratio gives a conditional divergence at most $D_d^2/(2\sigma^2)$. Factoring the joint density into conditional densities and integrating the sum of log ratios proves (12.5).

The stated bound on $N$ makes this divergence at most $1/8$. The classical Pinsker inequality gives total variation at most $\sqrt{\operatorname{KL}/2}\le1/4$. Let $a,b$ be the target values, with gap $\Delta\ge1/10$, and let $p_A,p_B$ be transcript densities with respect to a common dominating measure. For any estimate $Z$, including its randomness in that measure,

$$\mathbb E_A|Z-a|+\mathbb E_B|Z-b|
\ge\int\min(p_A,p_B)(|Z-a|+|Z-b|)
\ge\Delta(1-\operatorname{TV}).$$

The maximum risk is at least half this sum, hence at least $3/80$. QED.

For fixed nonzero noise variance, this is a necessary Gaussian reading count of order at least $81^d$ for a uniform risk strictly below $3/80$. The deterministic result requires noise amplitude below an exponentially small scale to guarantee error below $1/20$. The corresponding number of precision bits grows linearly in $d$; the number of bits is not exponential. These are lower bounds under the stated observation restrictions, not matching minimax noise theorems for all graphs.

#### Theorem 12.5. An obstruction at fixed training and target contrasts

Fix $1 < M_0 < M_1$ and write

$$q_j=\left(\frac{M_j-1}{M_j+1}\right)^2\quad(j=0,1),\qquad
\alpha=\frac{\log q_1}{\log q_0}\in(0,1),\qquad
C_0=M_0\log(4M_0^2/3).$$

Consider arbitrarily many training queries in $[M_0^{-1},M_0]^m$, with adversarial absolute error at most $\epsilon$. Over the union of the simple graph pairs in all dimensions, for every sufficiently small $\epsilon>0$, worst-case absolute target prediction risk at some setting in $[M_1^{-1},M_1]^m$ is at least

$$\frac{q_1}{7}\left(\frac{2\epsilon}{C_0}\right)^\alpha. \tag{12.6}$$

In particular a uniform error modulus $o(\epsilon^\alpha)$ is impossible.

Proof. Choose

$$d=\left\lceil\frac{\log(2\epsilon/C_0)}{\log q_0}\right\rceil.$$

For sufficiently small $\epsilon$, this is at least one and $C_0q_0^d\le2\epsilon$. The midpoint of the two response functions is an admissible common training oracle by (12.3). At the crossed-arm target of amplitude $M_1$, their gap is $2q_1^d/(7-q_1^d)\ge(2/7)q_1^d$. Since $d\le\log(2\epsilon/C_0)/\log q_0+1$, the gap is at least $(2q_1/7)(2\epsilon/C_0)^\alpha$. Half the gap gives (12.6), also for worst-case expected loss under randomization. QED.

The preceding lower-bound argument alone does not establish a matching upper modulus for arbitrary physical graphs. Sections 14--16 below add same-model upper bounds and consistency classifications; Sections 20–22 resolve the fixed-contrast Gaussian and subexponential-budget exponents. The exponent is an explicit impossibility exponent, not a globally optimal Hölder law. Unlike Proposition 12.3, both permitted contrasts in this theorem are fixed; the indistinguishable dimension grows as the noise tolerance decreases.

#### Corollary 12.6. Sparse simultaneous interventions

For the same pair at depth $d$, every positive setting differing from the unit baseline on at most $d-1$ edge labels has exactly the same response in the two graphs. Thus any number of such experiments, even with unrestricted perturbation amplitudes and adaptive randomization, cannot identify the joint target response. The conclusion also holds for identical observation-noise channels conditional on the true scalar response.

Proof. The $d$ layers have disjoint four-arm label sets. At most $d-1$ changed labels leave at least one layer's four arms all equal to one. Its $h_j$ in (5.3) vanishes, so the whole response difference is zero. This holds regardless of changes to seed edges. Identical responses imply identical conditional observation laws; induction on the adaptive history proves identical transcript laws. An explicit distinguishing joint setting is given by (10.9). QED.

This is a direct operational consequence of the inherited bridge factorization, not an additional independent mechanism. It concerns the number of controls changed simultaneously, not the number of readings. Theorem 12.4 is different: it permits dense changes throughout the training box, and its obstruction comes from finite accuracy rather than an unchanged exactly balanced layer.


### 13. Interpretation and comparison with prior work

The results distinguish three observation regimes. At an active baseline, a quadratic amount of complete differential data, or the explicit finite protocol of Theorem 11.2, determines every positive rescaling. Without activity, a complete jet of fixed order leaves a nonzero worst-case uncertainty over all dimensions. Theorem 10.1 identifies that uncertainty's exponential dependence on order and control contrast with universal multiplicative constants. With inaccurate function evaluations restricted to a training region, Section 12 supplies physical graph pairs that remain uniformly close throughout that entire region but separate at a target outside it.

Table 1 compares the information models of Sections 1–12.

| Observation regime | Conclusion | Necessary qualification |
| --- | --- | --- |
| Active, exact complete second jet | Exact global response | Every labeled edge independently controlled |
| Active, first jet or all single-edge curves | Joint response not determined | Labeled four-cycle counterexample |
| Arbitrary baseline, at most $L$ edges | Worst exact order between $2\lfloor(L-4)/4\rfloor$ and $2L-1$ | Order is not the number of jet entries |
| Arbitrary baseline, complete order-$k$ jet | Relative minimax rate comparable to $((M-1)/(M+1))^{k+1}$ | Supremum over all finite graph sizes; $M\ge2$ for uniform constants |
| Active, finite scalar readings | Explicit $m^2+m+1$-reading protocol | This query count is not asserted optimal |
| Active with $p_i\ge\rho$ and inaccurate readings | Computable corrected-projector error bound | Sufficient noise threshold and constants, not optimal ones |
| Terminal-relevant graph, exact dense rebasing | Finite randomized activity search | No uniform sensitivity margin follows |
| Bounded training region, noisy scalar readings | Exponential amplitude/sample obstructions | Target query is outside the permitted training region |

#### 13.1. Sensitivity and finite updates

The differentiation in Section 2, weighted projection identity and finite rank updates are classical. Bonifaci [R1] explicitly gives the transfer-Hessian factorization and weighted projector in a fixed-injection formulation. Manik et al. [R2] treat finite perturbation denominators through matrix inverse updates. The earlier multiport synthesis and higher-sensitivity literature [R3,R4,R7,R8] already makes broad claims about sensitivity-based reconstruction and arbitrary derivative orders. Consequently no priority claim is made for sensitivity computation, the projection representation, or the general idea of passing from differential to finite response.

The finite protocol here specifies a different observation interface: the wiring is unknown, only one scalar conductance is read, and all labeled edges can be independently set. The formula for pairs recovers the needed off-diagonal transfer data without local voltage or current readout. Its exact count and its fully specified noisy correction must be assessed in that interface. They do not establish the optimal unrestricted scalar query count.

#### 13.2. Moment bounds and multivariate continued fractions

Golden and Papanicolaou [R9] connect effective conductivity derivatives with spectral moments and derive response bounds from limited information. Milton and Golden [R10] include genuinely multicomponent mixed expansions and reflection operators. Milton's field-equation recursion [R11,R12] applies to multicomponent, multiport electrical networks and constructs matrix-valued multivariate functions. These sources cannot be dismissed as merely univariate analogies.

The precise information difference matters. In Part II, pp. 343–346, Milton [R12] discusses the failure of a finite set of multivariate Taylor coefficients to uniquely determine the recursion's weight and normalization matrices when there are at least three component variables. The ensuing optimal wedge bounds are formulated with those geometric matrices given. The paper distinguishes optimality within its function class from physical realizability, and gives geometric convergence results. Theorem 10.1 instead fixes the information to a scalar response's complete mixed jet and realizes the lower bound using positive simple graphs with individually labeled edge variables and unit baselines. It uses no assumed realization of an arbitrary moment measure or projector.

The spectral upper construction uses classical inverse approximation. In particular the contrast factor $(\sqrt\kappa-1)/(\sqrt\kappa+1)$ is familiar from Chebyshev and conjugate-gradient analysis, and also appears in contemporary resolvent work [R18]. It is not itself new. The candidate contribution of Theorem 10.1 is the matched lower bound despite access to *all* mixed derivatives, its realization in the stated physical graph class, and the uniform order–contrast comparison in that same information model. A lower bound for a single directional moment sequence would not on its own prove the mixed-jet statement.

Bruno [R13] also studies bounds from truncated multicomponent Taylor information. Its complete original text, Milton Part I's complete original text, and the exact original journal texts of [R4,R7,R8] were not all available for equation-level comparison in this study. Abstract-level findings from those sources are distinguished from the full-text comparisons above. The literature search supports a specific contribution candidate, not a certificate that no equivalent theorem exists anywhere.

#### 13.3. Contemporary network inference and learning

Guzman et al. [R5] study physical susceptibilities and the microscopic structure of learned solutions. Their physical state Hessian and parameter cost Hessian are distinct from the log-conductance Hessian in (2.1). Lin et al. [R14] exploit edge-current information and reciprocal physical modes for analytical learning; their noise analysis includes target-label perturbations. Those observations and losses differ from scalar conductance noise at an unknown graph in Section 12. This manuscript does not claim to introduce noise analysis for physical learning networks.

Warton et al. [R15] use selectable vertex-pair effective-resistance queries for graph inference. Their final published completion result determines $k$ missing adjacency weights from the $k$ corresponding resistance values when the remaining weights are known. Fiedorowicz and Basu [R16] study identifying a single faulty edge in a known network using nonadaptive resistance tests. Nguyen and Vu [R17] analyze first-order blind directions and finite response fibers under boundary observations. These works motivate finite observation costs and identifiability but do not share every hypothesis, observation and target in (10.1).

The precise minimax problem in this manuscript is formulated here. No cited passage has been verified to pose exactly that problem as a previously published open conjecture. In particular, the open question in Milton [R12, pp. 343–344] about whether complete analytic response determines internal recursion parameters is different: the present minimax theorem does not establish that internal uniqueness statement. Background motivation is not substituted for exact open-problem provenance.

#### 13.4. Limits of the conclusions

The results through Section 12 assume finite passive linear resistor networks, positive conductances and independent edge controls. They do not cover topology changes, negative conductances, unknown cross-talk, nonlinear elements or frequency-dependent impedances. Identification is of the scalar response function, not unique wiring. Exact-jet information, exact finite readings and noisy finite readings are separate models. The dimension grows in the sharp jet lower bound and the fixed-contrast noise obstruction. The constant-gap noise construction has target contrast growing quadratically with dimension. Sections 1–12 leave open the fixed-contrast noise powers and optimal sensitivity-margin exponent; Sections 14--16 give additional margin-free certificates and joint consistency classifications. No laboratory validation, external peer review or formal proof assistant verification is claimed.


### 14. Uniform prediction from finitely many noisy scalar readings

Sections 10--12 separate the exact-jet model from finite noisy observations. We now supply an upper bound in the same physical class as the full-training-box lower bound. The results of this section require neither an active baseline nor a lower bound on the sensitivity of any edge.

#### 14.1. A common observation contract

Fix M_0>1. The unknown object is a finite connected loop-free undirected positive-conductance network with m labeled, independently addressable edges and fixed terminals. The topology is not supplied to the estimator. The supplied information consists of the labeled baseline vector c^0, its exact scalar response G_0, any explicitly stated size bound, and the target control vector. If both wiring and all conductances were supplied, the target could be computed directly; the lower bounds do not concern that different information model. Write
$$f(r)=G(c^0\odot r)/G_0.$$
All noisy readings below are readings of f. This normalization is part of the information contract: uniform relative recovery under fixed raw absolute noise and an arbitrarily small unknown G_0 is not asserted.

Before the queries, a target r^* in [M^{-1},M]^m is supplied, where M>=M_0. Every training query must be in [M_0^{-1},M_0]^m. Dense simultaneous changes of the controls are allowed. The algorithm may depend on the target; it does not reconstruct every future target from a single fixed data set. Monotonicity and homogeneity give
$$M^{-1}\le f(r^*)\le M.$$
The loss is |hat f/f(r^*)-1|. Bounded errors may be arbitrary and correlated, including adaptive errors. In the Gaussian model each reading has fresh independent centered normal noise of fixed variance sigma^2. Worst-case risk takes the supremum over all admitted graphs, all positive baselines, and all supplied targets; randomized algorithms are evaluated in expected loss. An algorithm is allowed to use the known labels, c^0 and G_0. The lower-bound pairs share this information exactly.

Let
$$a=\frac{M_0-1}{M_0+1},\quad b=\frac{M-1}{M+1},\quad
 \rho=\frac{1+\sqrt{1-a^2}}a,\quad
 \tau=\frac{b+\sqrt{b^2-a^2}}a,$$
$$\beta(M)=1-\frac{\log\tau}{\log\rho},\qquad
 C_a=\frac{2a}{(1-a)\sqrt{1-a^2}(1-\rho^{-2})}. \tag{14.1}$$
Here 0 < a<=b<1, rho>1 and 0 < beta<=1. The parameter beta is an explicit comparison exponent, not the exact harmonic measure of a slit domain.

#### Lemma 14.1. A physically admissible positive-real path

Put
$$d_i=\frac{(r_i^*-1)/(r_i^*+1)}b,\qquad
 r_i(z)=\frac{1+d_i z}{1-d_i z}. \tag{14.2}$$
Then |d_i|<=1, r(b)=r^*, and r(z) is an admissible training setting for real z in [-a,a]. The normalized network response
$$F(z)=G(c^0\odot r(z))/G_0$$
extends analytically to the open unit disk, has Re F(z)>0 there, and satisfies F(0)=1.

Proof. For |z|<1,
$$\Re r_i(z)=\frac{1-d_i^2|z|^2}{|1-d_i z|^2}>0.$$
The interior grounded Laplacian has strictly positive Hermitian part, by connectedness and the zero boundary values of an interior variation. It is therefore invertible throughout the disk. Its inverse and the equilibrium voltage vector are analytic. With source potential 1 and sink potential 0, multiply the Kirchhoff equations by the conjugate node voltages and sum. The interior contributions vanish and the terminal contribution equals the port current, yielding
$$\Re G(z)=\sum_e\Re(c_e^0r_e(z))\,|\Delta u_e(z)|^2>0.$$
At least one drop is nonzero on a source-to-sink path. The empty-interior case is covered by the same energy identity. At z=0 the original real network is recovered. For real |z|<=a, each multiplier is between (1-a)/(1+a)=M_0^{-1} and its reciprocal. This proves every assertion. QED.

#### Lemma 14.2. Finite positive-real interpolation and relative diameter

For a reindexed list of distinct real interpolation nodes z_i in (-1,1), put the exact baseline first: z_0=0 and v_0=1. These indices are local to this lemma and are not the Lobatto node indices below. Real prescribed values v_i have a positive-real analytic interpolant F on the disk with F(0)=1 if and only if
$$K(v)_{ij}=\frac{v_i+v_j}{1-z_i z_j}\succeq0. \tag{14.3}$$
Every feasible v_i satisfies
$$\frac{1-|z_i|}{1+|z_i|}\le v_i\le
\frac{1+|z_i|}{1-|z_i|}. \tag{14.4}$$
For two such interpolants F_1,F_2, the function
$$H(z)=\tanh\!\left(\frac{\Log F_1(z)-\Log F_2(z)}4\right) \tag{14.5}$$
is analytic with $|H(z)|<1$. At each real $x$ **where both interpolants take real values**, in particular at the real interpolation data or on the whole real interval $(-1,1)$ for conjugate-symmetric interpolants, we have
$$\frac{|F_1(x)-F_2(x)|}{F_1(x)+F_2(x)}
 =\frac{2|H(x)|}{1+|H(x)|^2}. \tag{14.6}$$

Proof. The equivalence (14.3) is the classical positive-real Nevanlinna--Pick theorem [R19]; it also follows by applying the Schur version to (F-1)/(F+1) and a positive diagonal congruence. An interpolant with nonnegative real part and F(0)=1 has strictly positive real part by the minimum principle. For real data one may always replace a feasible $F$ by $(F(z)+\overline{F(\bar z)})/2$. This preserves all prescribed values and positivity of the real part and gives a function real on the real axis. Positive real part alone does not imply that symmetry. The 2-by-2 principal minor at 0 and z_i gives
$$4v_i/(1-z_i^2)-(1+v_i)^2\ge0,$$
which is precisely (14.4).

The principal logarithm of each F_j is analytic with imaginary part in (-pi/2,pi/2). Thus the argument of tanh in (14.5) has imaginary part in (-pi/4,pi/4). For real u,v with |v| < pi/4,
$$|\tanh(u+iv)|^2=
\frac{\sinh^2u+\sin^2v}{\cosh^2u-\sin^2v}<1.$$
This also excludes poles. For positive real F_1,F_2, use tanh(2t)=2tanh(t)/(1+tanh(t)^2) to obtain (14.6). QED.

The interpolation theorem and Pick matrix are inherited tools. We use an analytic superclass, not a characterization of functions realizable by a prescribed physical graph.

#### Lemma 14.3. From finitely many readings to a uniform slit estimate

Let H be analytic and bounded in modulus by one on the disk. At the n+1 nodes
$$z_j=a\cos(j\pi/n),\qquad j=0,\ldots,n,\quad n\ge1,$$
suppose |H(z_j)|<=h. Then
$$\sup_{[-a,a]}|H|\le 2nh+C_a\rho^{-n}. \tag{14.7}$$
If the right hand side eta is below one, then for b in [a,1),
$$|H(b)|\le\eta^{\beta(M)}. \tag{14.8}$$

Proof. Let P_n interpolate H at these nodes. The discrete cosine formula for the coefficients of P_n in the basis T_k(z/a) bounds their absolute sum by 2nh: the two endpoint coefficients are bounded by h and the n-1 interior coefficients by 2h. This proves ||P_n||<=2nh.

The monic node polynomial is
$$w(z)=2^{1-n}a^{n-1}(z^2-a^2)U_{n-1}(z/a).$$
Its real nodes occur in opposite pairs, with an additional zero when necessary. For |z|=R>a, |z^2-x^2|>=R^2-x^2 for each pair, hence |w(z)|>=w(R)>0. For real |x|<=a, the identity U_{n-1}(cos theta)=sin(n theta)/sin theta yields
$$|w(x)|\le2^{1-n}a^{n+1}.$$
At R=1, interpreted as a limit from inside the disk,
$$w(1)=2^{-n}a^n\sqrt{1-a^2}(\rho^n-\rho^{-n}).$$
Cauchy's interpolation remainder on |z|=R gives
$$|H(x)-P_n(x)|
 \le\frac{R}{R-a}\frac{|w(x)|}{w(R)}.$$
Let R increase to one. The resulting bound is
$$\frac{2a}{(1-a)\sqrt{1-a^2}}\,
  \frac1{\rho^n-\rho^{-n}}\le C_a\rho^{-n}.$$
This proves (14.7).

For (14.8), on the complex plane slit along [-a,a], choose the branch
$$g(z)=\log\left|z/a+\sqrt{(z/a)^2-1}\right|$$
that behaves as log|2z/a| at infinity. This is harmonic outside the segment and equals zero on either bank. Its level curves are the confocal Joukowski ellipses. An ellipse parameter s has maximum modulus a(s+s^{-1})/2, attained on the real axis. Consequently g(z)>=log rho on |z|=1. Set v(z)=1-g(z)/log rho. It is one on the slit and nonpositive on the unit circle.

Apply the maximum principle to the subharmonic function log|H|-(log eta)v. On the slit it is nonpositive by (14.7); on the circle it is nonpositive because |H|<=1 and log eta<0. Zeros cause only downward singularities and no obstruction. To avoid an assumption on radial boundary continuity, first use an outer radius R in (b,1), replace rho by (R+sqrt(R^2-a^2))/a, and pass to the limit. At b, v(b)=beta. The endpoint b=a follows directly from (14.7). This proves (14.8). QED.

#### Theorem 14.4. Dimension-independent finite noisy prediction

Let
$$n=\max\{1,\lceil\log(C_a/\epsilon)/\log\rho\rceil\},
 \qquad \eta=(M_0n+1)\epsilon<1.$$
There is a deterministic procedure using at most n+1 scalar training readings, and two finite semidefinite optimization problems, such that every admitted network and every realization of errors of magnitude at most epsilon satisfy
$$\left|\frac{\widehat f(r^*)}{f(r^*)}-1\right|
 \le \frac{2\eta^{\beta(M)}}{1+\eta^{2\beta(M)}}. \tag{14.9}$$
The number of scalar readings is O_{M_0}(log(1/epsilon)), independent of m, topology and edge sensitivities. Describing and setting each dense control vector still involves m coordinates.

Proof and procedure. Query (14.2) at the nodes of Lemma 14.3, with observed normalized values y_j. Combine duplicate nodes, append the exact value F(0)=1, and reindex the resulting interpolation list with the exact baseline first, as in Lemma 14.2. Introduce a real variable for the value at each node and at b, constrain |v_j-y_j|<=epsilon at measured nodes, and impose (14.3). If b is already a measured node, retain a single variable with both roles. Minimize and maximize v_b to obtain L,U. The true response is feasible by Lemma 14.1. Equation (14.4) makes the finite feasible set compact and bounds its target values between M^{-1} and M. Thus 0 < L<=U < infinity and both extrema are attained.

Choose conjugate-symmetric $F_1,F_2$ interpolating any two feasible vectors as in Lemma 14.2, including their prescribed values at the target. At each training node, their difference is at most 2epsilon and both are at least M_0^{-1}. The real logarithm is M_0-Lipschitz on this range, so (14.5) gives |H(z_j)|<=M_0 epsilon/2. Lemma 14.3 gives |H(b)|<=eta^beta. In particular the extreme target values satisfy
$$(U-L)/(U+L)\le2\eta^\beta/(1+\eta^{2\beta}).$$
Return the harmonic midpoint hat f=2LU/(L+U). For positive L<=x<=U its maximum relative error is exactly (U-L)/(U+L), by monotonicity on each side of hat f. This proves (14.9). QED.

The two optimizations are exact finite convex definitions and certificates. This theorem does not assert that a floating-point solver has already been run or that its bit complexity and near-singular feasibility tolerances are controlled. Nor does it claim physical realizability of every feasible interpolation endpoint.

#### 14.2. What was and was not closed

Theorem 14.4 removes the sensitivity-margin assumption for target-specific finite-reading prediction. The same training box, normalized noise, graph class and loss can now be used on both sides of a comparison with Theorem 12.2. This argument alone leaves a gap at fixed $M_0,M$. The upper exponent beta(M) and the physical lower exponent $\log b/\log a$ generally differ. It would be incorrect to call (14.9) the exact fixed-contrast minimax rate.

Analytic extrapolation from noisy finite data, fractional-power accuracy, positive-real interpolation and one-dimensional paths through several control variables all have substantial antecedents [R19--R23]. The candidate increment here is the physically admissible scalar experiment, the relative comparison without a growing target-scale prefactor, and the resulting matching consistency boundary below.

### 15. Exact joint noise--contrast consistency boundaries

#### Theorem 15.1. Bounded-error consistency over all finite networks

Let epsilon_j decrease to zero and M_j>=M_0. There exist procedures using finitely many training readings whose worst-case relative risks over all finite positive networks tend to zero if and only if
$$\frac{\log(1/\epsilon_j)}{M_j}\longrightarrow\infty. \tag{15.1}$$
The impossibility direction holds even with an entire admissible noisy training-response function, arbitrary adaptive query selection, and private randomization.

Proof of sufficiency. Since log rho=arcosh(1/a) and log tau=arcosh(b/a),
$$\beta(M)=\frac1{\log\rho}\int_b^1\frac{dx}{\sqrt{x^2-a^2}}
 \ge\frac1{M\sqrt{1-a^2}\log\rho}. \tag{15.2}$$
Indeed 1-b=2/(M+1)>=1/M. The query degree in Theorem 14.4 is O(log(1/epsilon)), and
$$\log(1/\eta)=\log(1/\epsilon)-O_{M_0}(\log\log(1/\epsilon)).$$
Under (15.1), beta log(1/eta) tends to infinity, so (14.9) tends to zero.

Proof of necessity. Use the actual labeled simple graph pair A_d,B_d from Theorems 5.2 and 12.2, whose common baseline response and edge weights are all one. Let q_0=a^2 and C_0=M_0 log(4M_0^2/3). For sufficiently small epsilon choose
$$d=\left\lceil\frac{\log(2\epsilon/C_0)}{\log q_0}\right\rceil\ge1.$$
The full training-box distance is at most C_0q_0^d<=2epsilon. Its midpoint is therefore a common legal bounded-error oracle. At the crossed target of amplitude M the values are exactly
$$u=1,\qquad v=\frac{7+b^{2d}}{7-b^{2d}}. \tag{15.3}$$
For any common random estimate Z, the pointwise triangle inequality gives
$$u\,\mathbb E|Z/u-1|+v\,\mathbb E|Z/v-1|\ge v-u.$$
Hence its worst relative expected loss is at least
$$(v-u)/(v+u)=b^{2d}/7. \tag{15.4}$$
If (15.1) fails, a subsequence has log(1/epsilon_j)/M_j bounded. Along it M_j tends to infinity and d_j/M_j stays bounded. Since -M log((M-1)/(M+1)) tends to 2, b_j^{2d_j} is bounded below by a positive number along that subsequence. The risk cannot tend to zero. QED.

#### Theorem 15.2. Gaussian consistency with a bounded reading budget

Fix sigma>0. With at most N readings having independent N(0,sigma^2) noise on the normalized response, the minimax expected relative risk over the same all-size physical class tends to zero along M_N>=M_0 if and only if
$$\frac{\log N}{M_N}\longrightarrow\infty. \tag{15.5}$$

Proof of sufficiency. Set n=max{1,ceil(log N/log rho)}, K=n+1 and L=floor(N/K). For all sufficiently large N, N>=2K. Query each of the K nodes L times and average, discarding unused budget. Let delta=N^{-3} and
$$\epsilon_N=\sigma\sqrt{2\log(2K/\delta)/L},\qquad
 \eta_N=M_0n\epsilon_N+C_a\rho^{-n}.$$
The Gaussian exponential bound and a union bound show that all mean errors are at most epsilon_N with probability at least 1-delta. On that event repeat the interpolation procedure using tolerance epsilon_N. Lemma 14.3, with this possibly non-optimal degree, gives the same relative bound with eta_N. If the optimization is infeasible on the complementary event, return 1; always clip the estimate to [M^{-1},M]. Clipping cannot increase the relative loss on the good event, and on the bad event the loss is at most M^2+1. Therefore
$$R_N\le
 \frac{2\eta_N^{\beta(M)}}{1+\eta_N^{2\beta(M)}}+
 (M^2+1)N^{-3}. \tag{15.6}$$
Here eta_N tends to zero and
$$\log(1/\eta_N)=\tfrac12\log N-O_{M_0,\sigma}(\log\log N).$$
Under (15.5), M=o(log N), so (15.2) makes the first term vanish and the second also vanishes.

Proof of necessity. Again use (15.3), and choose
$$d=\max\left\{1,\left\lceil
 \frac{\log(4NC_0^2/\sigma^2)}{-2\log q_0}
 \right\rceil\right\}.$$
The full-box distance is at most C_0q_0^d, so the adaptive Gaussian chain-rule calculation in Theorem 12.4 gives KL<=1/8 and total variation at most 1/4. With z=b^{2d}, the target values satisfy v<=4/3 and v-u=2z/(7-z). For any estimator, integrate the triangle inequality against the minimum of the transcript densities. The maximum expected absolute loss is at least (v-u)(1-TV)/2; dividing by the larger target value gives a relative lower bound
$$R_N\ge\frac{v-u}{2v}(1-TV)
 \ge\frac{3z}{32}. \tag{15.7}$$
This uses (v-u)/v=2z/(7+z)>=z/4. If log N/M_N does not diverge, a subsequence has M_N tending to infinity and d/M_N bounded. The same argument as in (15.4) makes z bounded away from zero. QED.

These theorems settle a necessary-and-sufficient joint consistency criterion; they do not assert equality of the finite-parameter upper and lower risks. The necessity uses already-proved physical graph obstructions. This inherited part is explicitly deducted from the current increment.

### 16. Fixed-size recovery with a linear number of scalar readings

A fixed upper bound on network size allows a different guarantee. Its constants need not be uniform as that bound grows, so it does not contradict Section 15. The construction below uses linear programming rather than reconstructing the active projection of Sections 3 and 11.

#### Lemma 16.1. A positive-coefficient rational response on a monotone path

Let a_*=min_i r_i^*, kappa=max_i r_i^*/a_*, and R'=diag(r^*/a_*). If kappa=1 the target is exactly a_* by homogeneity. Otherwise put X=R'-I, so 0<=X<=(kappa-1)I. Let r be the dimension of the interior-potential subspace; r=n_vertices-2<=m-1. Without any activity assumption,
$$F(t)=G(c^0\odot(\mathbf1+t(r^*/a_*-\mathbf1)))/G_0
 =N(t)/D(t), \quad 0\le t\le1, \tag{16.1}$$
where N,D have nonnegative coefficients, degrees at most r+1,r, and N(0)=D(0)=1. Moreover
$$1\le F(1)\le\kappa,\qquad 1\le D(1)\le\kappa^r. \tag{16.2}$$

Proof. Let z be the real normalized weighted baseline edge-drop vector, retaining its signs and zero coordinates. It has norm one. Let the columns of U be an orthonormal basis of the normalized interior-potential variation space. Kirchhoff stationarity gives U^Tz=0. With
$$\alpha=z^TXz,\quad h=U^TXz,\quad B=U^TXU,\quad
 S=[z,U]^TX[z,U]=
 \begin{pmatrix}\alpha&h^T\\h&B\end{pmatrix}\succeq0,$$
Dirichlet minimization gives
$$F(t)=1+t\alpha-t^2h^T(I+tB)^{-1}h
 =\frac{\det(I+tS)}{\det(I+tB)}.$$
Both determinant polynomials have nonnegative coefficients, since they are products of 1+t lambda over nonnegative eigenvalues. Their degrees and values at zero are as stated. The eigenvalues of B are at most kappa-1, proving the bound for D(1); monotonicity and homogeneity prove the bound for F(1). Empty matrices are allowed. QED.

#### Theorem 16.2. A margin-free linear-programming certificate

Suppose a nonnegative integer bound r_max>=r is known, for example r_max=m-1. Put
$$L=2r_{\max}+1,\qquad
 s=\min\{1,(M_0^2-1)/(\kappa-1)\},$$
and define L+1 Lobatto nodes in [0,s] by
$$t_j=\frac{s}{2}(1-\cos(j\pi/L)),\quad j=0,\ldots,L.$$
Use L actual readings, for j>=1, at
$$\widetilde r(t_j)=M_0^{-1}
 (\mathbf1+t_j(r^*/a_*-\mathbf1)).
$$
These settings are in the training box. Multiply each normalized reading by M_0, obtaining y_j with error at most eta=M_0 epsilon about F(t_j). The value F(0)=1 is exact.

Consider unknown polynomial coefficients
$$p(t)=\sum_{k=0}^{r_{\max}+1}p_kt^k,\qquad
 q(t)=\sum_{k=0}^{r_{\max}}q_kt^k,$$
subject to the linear constraints
$$p_k,q_k\ge0,\quad \sum q_k=1,\quad
 1\le\sum p_k\le\kappa,\quad
 p_0=q_0\ge\kappa^{-r_{\max}},$$
$$|p(t_j)-y_jq(t_j)|\le\eta q(t_j),
 \qquad j=1,\ldots,L. \tag{16.3}$$
The feasible set is nonempty and compact. Let ell and u be the minimum and maximum of the linear objective p(1). Then F(1) is in [ell,u]. If cal L_j are the Lagrange polynomials at t_0,...,t_L and
$$C_L(s)=\sum_{j=1}^L|\mathcal L_j(1)|
 \le T_L(2/s-1),$$
the estimator hat f=a_*(ell+u)/2 obeys
$$|\widehat f-f(r^*)|\le a_*M_0\epsilon C_L(s),
 \qquad
 |\widehat f/f(r^*)-1|\le M_0\epsilon C_L(s). \tag{16.4}$$

Proof. For every j, 1<=1+t_j(r_i^*/a_*-1)<=M_0^2, proving training feasibility. Normalize the true polynomials of Lemma 16.1 by D(1) and pad coefficients with zeros. Equations (16.2) prove every non-observation constraint in (16.3), and the true readout errors prove the remaining constraints. Nonnegative coefficient sums bound all variables, so the feasible set is compact.

For two feasible pairs (p,q) and (tilde p,tilde q), put
$$H(t)=p(t)\widetilde q(t)-\widetilde p(t)q(t).$$
It has degree at most L and H(0)=0. At each positive node, subtract the two residual constraints after cross multiplication:
$$|H(t_j)|\le2\eta q(t_j)\widetilde q(t_j)\le2\eta.$$
The final inequality follows from 0 < t_j<=1, nonnegative coefficients and q(1)=tilde q(1)=1. Exact polynomial interpolation gives
$$|p(1)-\widetilde p(1)|=|H(1)|\le2\eta C_L(s).$$
Apply this to the two optimizing pairs. The scalar Chebyshev identity for the sum of the absolute Lagrange weights to the right of the Lobatto nodes is T_L(2/s-1): the signs of those weights agree with the alternating values of T_L at the nodes. Dropping the error-free t_0 weight gives the stated inequality. The midpoint error is half the interval width; F(1)>=1 gives the relative bound. QED.

The bound uses at most 2m-1 readings and O(m) variables and scalar constraints. It is target-specific and allows dense changes, unlike the all-target two-edge protocol of Theorem 11.2. No optimal query-count or favorable bit-complexity assertion is made. If kappa<=M_0^2, a scaled copy of the target itself lies in the training box and one reading suffices; the interpolation theorem is principally useful for extrapolation.

#### Corollary 16.3. Unknown residual scale and Gaussian risk at fixed size

The compact coefficient constraints of (16.3) do not depend on eta. Minimize over this compact set the continuous residual
$$\max_j |p(t_j)/q(t_j)-y_j|,$$
which is well defined because q(t_j)>=q_0>=kappa^{-r_max}. Write its minimum as eta_*. Each trial bound on eta can be checked by an LP; optimizing eta simultaneously with q is not itself one LP because their product occurs in (16.3). Choose a minimizing pair using a fixed measurable rule and return a_*p(1).

If E=max_j|y_j-F(t_j)|, the true pair shows eta_*<=E. The cross-product proof above, now with residual bounds eta_* and E, gives
$$|\widehat f-f(r^*)|\le2a_*C_L(s)E. \tag{16.5}$$
An eta tolerance delta_alg adds at most a_*C_L(s)delta_alg.

With N>=2L Gaussian readings of normalized standard deviation sigma, average floor(N/L) readings at each node. The maximum of L centered normal errors after multiplying by M_0 has expectation at most
$$M_0\sigma\sqrt{2\log(2L)/\lfloor N/L\rfloor}.$$
This follows from the Gaussian exponential moment and the union over both signs. Thus
$$\mathbb E|\widehat f-f(r^*)|
 \le4a_*M_0\sigma C_L(s)
       \sqrt{L\log(2L)/N}. \tag{16.6}$$
For fixed size and fixed contrasts this is O(N^{-1/2}), with no additional log N factor.

#### Theorem 16.4. Physical lower bounds at fixed size

Fix 1 < M_0 < M_1 and an integer d>=1. Set
$$q_j=((M_j-1)/(M_j+1))^2,\qquad
 C_{\mathrm{fix}}=\tfrac43M_0^3.$$
For each experiment below (bounded errors at any given $\epsilon>0$, or $N\ge1$ Gaussian readings with $\sigma>0$), there are two simple graphs with $m=4d+6$ edges, the same labeled strictly positive baseline vector known to the estimator, and common $G_0=1$, such that arbitrary dense adaptive training queries obey the corresponding lower bounds. The common baseline may depend on the experiment as detailed below. At zero bounded error the displayed lower bound is trivial.

With bounded errors of size $\epsilon$, worst-case expected absolute target error is at least
$$\frac{q_1^d}{15}\min\{1,2\epsilon/(C_{\mathrm{fix}}q_0^d)\}, \tag{16.7}$$
and relative error is at least the same minimum times $q_1^d/35$.

With N Gaussian readings, worst-case expected absolute target error is at least
$$\frac{q_1^d}{20}
 \min\{1,\sigma/(2C_{\mathrm{fix}}q_0^d\sqrt N)\}, \tag{16.8}$$
and relative error is at least the same minimum times $3q_1^d/140$.

Proof. Start with the four-edge cycle seeds $A_0,B_0$ of Section 5, whose unit-conductance responses are 1 and 4/3. Give the four seed edges a common baseline $\delta\in(0,1]$. In parallel with each seed add a two-edge path through a fresh vertex, each of whose edges has baseline conductance 2. This path has conductance one and does not create a parallel edge in either simple graph. The two load conductances are
$$x_A=1+\delta,\qquad x_B=1+4\delta/3.$$
Wrap each load in d copies of the four-arm bridge with unit baseline arms. The resulting baseline conductances are both exactly one, and $m=4d+6$.

In the full training box the added path has conductance at least $1/M_0$, while the seed difference has magnitude at most $(4/3)M_0\delta$. Therefore the log-load difference is at most $(4/3)M_0^2\delta$. Apply Lemma 12.1 through d layers, then use the full network bound $G\le M_0$:
$$\sup_{\text{training}}|G_A-G_B|\le C_{\mathrm{fix}}\delta q_0^d. \tag{16.9}$$

At the target, leave the seed and the added path at baseline and cross every bridge with amplitudes $M_1,M_1^{-1}$. A bridge multiplies the Cayley coordinate $z(x)=(x-1)/(x+1)$ by $q_1$. Direct subtraction gives
$$z(x_B)-z(x_A)=\frac{\delta}{(2+\delta)(3+2\delta)}
 \ge\delta/15.$$
After d layers the target gap is at least $(2/15)\delta q_1^d$. Both target values lie between 1 and 7/3.

For bounded noise choose $\delta=\min\{1,2\epsilon/(C_{\mathrm{fix}}q_0^d)\}$. The midpoint training function is a common legal oracle. Half the target gap proves (16.7); dividing the target gap by the sum of the target values, at most 14/3, proves the relative statement, also for randomized estimators.

For Gaussian noise choose $\delta=\min\{1,\sigma/(2C_{\mathrm{fix}}q_0^d\sqrt N)\}$. The adaptive chain rule gives $\mathrm{KL}\le 1/8$ and $\mathrm{TV}\le1/4$. The minimum-density triangle inequality gives maximal expected absolute loss at least (3/8) of the target gap, proving (16.8). Dividing by the larger target, at most 7/3, proves its relative version. QED.

Consequently, for any fixed upper size bound $m_{\max}\ge10$ and fixed $1<M_0<M_1$, the worst-case relative risk uniformly over all strictly positive baseline vectors has order $\Theta(\epsilon)$ in bounded noise and $\Theta(N^{-1/2})$ in fixed-variance Gaussian noise. The upper bound uses $r_{\max}=m_{\max}-1$ and $\kappa\le M_1^2$; the lower bound uses d=1 inside that same size class. Constants may deteriorate with size and contrast.

The qualifier "uniformly over all positive baselines" is essential. Delta may depend on epsilon or N, while the two alternatives for each experiment have the same known delta. This is not a lower bound for one fixed unit-baseline finite topology family. It also does not settle the sharp size-dependence of the condition number. By retaining d in (16.7), one sees an exponential factor $(q_1/q_0)^d$ in the small-noise regime, but the upper size exponent need not match it.

### 17. Calibrated hardware and identification of the entire response

The target-specific certificates above do not by themselves identify a response function once for all targets. This section considers an additional uniform restriction on the already known hardware: the m labeled baseline conductances obey
$$0 < c_{\min}\le c_e^0\le c_{\max},\qquad B=c_{\max}/c_{\min}\ge1.$$
The wiring remains unknown, while c^0 and the true G_0 are exact inputs. Whenever a target contrast M_1 is used below, assume M_1>1. The training box is Q_m(M_0)=[M_0^{-1},M_0]^m, with M_0>1. All readings are normalized by the same supplied G_0. In contrast to Sections 14--16, the experiment here is chosen before any later target, and its output is an entire response-equivalence class.

Two labeled graphs A,B are response-equivalent if G_A(x)=G_B(x) for every positive conductance vector x. This is weaker than unique wiring reconstruction. For fixed m there are only finitely many candidates up to relabeling interior vertices: a connected graph with m edges has at most m+1 vertices. Allowing parallel edges does not alter finiteness. Exact real hardware inputs and unrestricted computation are part of this information-theoretic model; neither graph-enumeration cost nor finite-bit representation of those inputs is included in the reading count.

#### Theorem 17.1. Uniform separation on a three-point product grid

Put
$$\mathcal S_m=\{M_0^{-1},1,M_0\}^m,\qquad
 C(M_0)=\frac{2(M_0^2+1)}{(M_0-1)^2},$$
and define
$$\Delta_m(B,M_0)=
 \frac{1}{mB[4C(M_0)]^m(BM_0)^{2m-2}}. \tag{17.1}$$
For any fixed permitted c^0 and any two non-response-equivalent m-edge graphs,
$$\max_{r\in\mathcal S_m}
 \frac{|G_A(c^0\odot r)-G_B(c^0\odot r)|}{G_0}
 \ge\Delta_m(B,M_0), \tag{17.2}$$
where G_0 may be the baseline conductance of the true candidate. In particular, no baseline-current or sensitivity margin is needed.

Proof. The weighted matrix-tree identity writes
$$G_A(x)=T_A(x)/F_A(x),$$
where T_A is the spanning-tree weight polynomial and F_A is the weight polynomial of spanning two-component forests separating the two terminals. These are multiaffine polynomials with nonnegative integer coefficients. The identity follows, for example, by taking the ratio of the grounded-Laplacian tree cofactor and the two-terminal deleted cofactor in the Schur complement for the port conductance. For n_A vertices their degrees are n_A-1 and n_A-2 respectively. Both are positive on the positive orthant.

The cross-product
$$P(x)=T_A(x)F_B(x)-T_B(x)F_A(x)$$
is nonzero precisely when the two responses differ. It has integer coefficients and degree at most two in each variable; some coefficient consequently has absolute value at least one. The two graphs may have different numbers of vertices. This changes their total degrees but not the per-variable bound or integrality.

By homogeneity, divide all conductances and $G_0$ by $c_{\min}$ and assume $1\le c_e^0\le B$. Substitution $x_e=c_e^0 r_e$ multiplies each monomial coefficient by a positive product at least one and does not mix different monomials. Hence the coefficient maximum norm of $Q(r)=P(c^0\odot r)$ is at least one.

For quadratic polynomials at nodes M_0^{-1},1,M_0, the point-values-to-coefficients matrix has absolute row sums
$$\frac{M_0^2+1}{(M_0-1)^2},\quad
 \frac{2(M_0^2+1)}{(M_0-1)^2},\quad
 \frac{2M_0}{(M_0-1)^2}.$$
These follow by expanding the three Lagrange basis polynomials. Its infinity operator norm is therefore C(M_0). Tensoring the interpolation identity in all m variables gives
$$1\le\|\operatorname{coeff}Q\|_\infty
 \le C(M_0)^m\max_{\mathcal S_m}|Q|.$$
At a grid point, a forest polynomial contains at most 2^m edge subsets and every monomial has degree at most m-1. Since each conductance is at most BM_0,
$$F_A,F_B\le2^m(BM_0)^{m-1}.$$
The Dirichlet trial with all interior potentials zero gives G_0<=sum_e c_e^0<=mB. Combining these inequalities with |G_A-G_B|=|P|/(F_AF_B) proves (17.2). QED.

The response-equivalence relation does not depend on the chosen strictly positive baseline. Equality throughout a training open box implies $P(c^0\odot r)=0$ on an open set and hence P=0 as a polynomial. This observation concerns equality of the entire controlled response, not equality of its single baseline value.

#### Theorem 17.2. Full-response identification from bounded or Gaussian errors

Under bounded normalized errors |e|<=epsilon, if
$$2\epsilon<\Delta_m(B,M_0), \tag{17.3}$$
the 3^m grid readings identify the exact response-equivalence class. On successful identification every later positive target can be predicted exactly, with no fixed target-box restriction.

For independent Gaussian normalized errors of variance sigma^2>0, average s>=1 readings at every grid point and select a nearest candidate in maximum norm. The probability of choosing a wrong response class is at most
$$2\,3^m\exp\left(-\frac{s\Delta_m(B,M_0)^2}{8\sigma^2}\right). \tag{17.4}$$
In particular, for 0 < alpha<1, a sufficient total reading budget is
$$N_{\mathrm{upper}}
 =3^m\left\lceil
 \frac{8\sigma^2}{\Delta_m(B,M_0)^2}
 \log\frac{2\,3^m}{\alpha}
 \right\rceil. \tag{17.5}$$

Proof. Enumerate the finite labeled graph candidates using the known c^0 and normalize all candidate predictions by the same true G_0. In the bounded-error model the true candidate is epsilon-consistent. Two non-equivalent epsilon-consistent candidates would differ by at most 2epsilon at every grid point, contrary to (17.2). Thus every retained candidate is response-equivalent to the true graph. One may also discard candidates whose baseline response differs from G_0, but this optional filtering is unnecessary for correctness.

For Gaussian noise, if every averaged error has magnitude less than Delta_m/2, the true candidate is strictly closer to the average vector than every non-equivalent candidate. A single averaged error has tail probability at most 2 exp(-s Delta_m^2/(8sigma^2)) at that threshold. Taking the union over 3^m points proves (17.4). Ties at the threshold have probability zero. Equation (17.5) follows. QED.

Correct response-class identification implies simultaneous exact prediction on the entire positive orthant. An expected-error statement needs a bounded target set: on Q_m(M_1), clip any predicted normalized value into [M_1^{-1},M_1]. The worst expected absolute error, including the supremum over this whole target box, is at most (M_1-M_1^{-1}) times (17.4); its relative counterpart is at most (M_1^2-1) times (17.4). For fixed m,B,M_0,M_1,sigma this gives exponential decay as the total number of readings grows, with unused readings permitted. It does not give a uniform finite absolute-risk bound on the unbounded positive orthant.

#### Corollary 17.3. Matching orders of precision and statistical resources

Fix B>=1 and M_0>1 and let m tend to infinity. For worst-case exact response-class identification, the required accuracy of normalized bounded-error readings is exponential in m: the necessary and sufficient order of accuracy bits log_2(1/epsilon) is Theta(m). The necessary bound allows arbitrarily many adaptive readings; the sufficient bound uses 3^m settings. This is not a claim that 3^m settings are necessary.

Fix also sigma>0 and 0 < alpha<1/2. The worst-case number of Gaussian readings needed to identify the exact response class with error probability at most alpha satisfies
$$N_{\mathrm{identify}}(m)=\exp(\Theta(m)). \tag{17.6}$$
Adaptive designs are included in the lower bound.

Proof. Equation (17.1) gives log(1/Delta_m)=O(m) for fixed B,M_0, so (17.3) supplies the precision upper bound. For necessity use the inherited simple-graph bridge pair of Section 12, with m_d=4d+4, identical known unit baseline and common G_0=1. Let
$$q_0=((M_0-1)/(M_0+1))^2,\qquad
 C_{\mathrm{br}}=M_0\log(4M_0^2/3).$$
Its responses satisfy
$$\sup_{Q_{m_d}(M_0)}|G_{A_d}-G_{B_d}|
 \le C_{\mathrm{br}}q_0^d.$$
The graphs are not response-equivalent, as their crossed-target values differ. Whenever 2epsilon>=C_br q_0^d, the midpoint of their complete training functions is a common legal oracle. No amount of adaptive querying can then guarantee exact response-class identification. Hence the required accuracy bits are Omega(m). This same lower pair belongs to every class with B>=1.

For Gaussian noise the adaptive chain rule gives
$$\mathrm{KL}(P_A^{(N)}\Vert P_B^{(N)})
 \le\frac{NC_{\mathrm{br}}^2q_0^{2d}}{2\sigma^2}.$$
If each hypothesis is correctly classified with probability at least 1-alpha, the total variation is at least 1-2alpha. Pinsker's inequality consequently implies
$$N\ge
 \frac{4\sigma^2(1-2\alpha)^2}
 {C_{\mathrm{br}}^2q_0^{2d}}. \tag{17.7}$$
This is exp(Omega(m)), while (17.5) is exp(O(m)). To cover every sufficiently large m, take d=floor((m-4)/4) and add identical unit-conductance dangling edges to each bridge graph. Such edges can use fresh leaves, preserve connected simple graphs, and do not change the response under any independent control. QED.

The accuracy-bit count concerns only the normalized response readings. It excludes the representation of exact c^0 and G_0, the accuracy of the applied controls, graph enumeration and symbolic computation. Nor does (17.6) specify an optimal exponential constant.

#### Proposition 17.4. An exact two-graph adaptive-query benchmark

For a binary class consisting only of the following two unit-baseline four-edge simple graphs, put h(x,y)=xy/(x+y) and
$$G_A(r)=h(r_1,r_2)+h(r_3,r_4),\qquad
 G_B(r)=h(r_1,r_3)+h(r_2,r_4).$$
Both have G_0=1. Define
$$d(M)=\frac{(M-M^{-1})^2}{2(M+M^{-1})}.$$
The maximal absolute training-response separation is d(M_0), attained at
$$r^\dagger=(M_0,M_0,M_0^{-1},M_0^{-1}).$$
At the target r^*=(M_1,M_1,M_1^{-1},M_1^{-1}) the target gap is d(M_1).

For any allowed number of bounded-error readings at least one, the minimax absolute target risk is
$$R_{\mathrm{det}}=
 \begin{cases}
 0,&2\epsilon < d(M_0),\\
 d(M_1)/2,&2\epsilon\ge d(M_0).
 \end{cases} \tag{17.8}$$
For exactly N>=1 independent Gaussian readings, allowing adaptive and randomized designs, it is
$$R_N=d(M_1)\Phi\!\left(-\frac{d(M_0)\sqrt N}{2\sigma}\right), \tag{17.9}$$
where $\Phi$ is the standard normal distribution function. Repeating $r^\dagger$ attains this value.

Proof. Write the response difference as
$$h(x,y)+h(w,z)-h(x,z)-h(w,y),$$
with x=r_1,y=r_2,z=r_3,w=r_4. Its magnitude is the absolute rectangular integral of
$$h_{xy}(x,y)=2xy/(x+y)^3>0.$$
The largest possible rectangle has both coordinate intervals equal to [M_0^{-1},M_0]. Evaluation at its corners gives d(M_0).

If 2epsilon < d(M_0), one extreme-setting reading has disjoint feasible observation intervals and identifies the true candidate. Otherwise the midpoint of the two entire training-response functions is a common admissible oracle. The target midpoint attains the resulting half-gap lower bound, proving (17.8).

For Gaussian readings, label the two candidates by theta=+1,-1. An extreme-setting reading after subtraction of its known center is
$$Z=\theta\,d(M_0)/2+\sigma\xi.$$
At an arbitrary setting r let
$$\mu(r)=(G_A(r)+G_B(r))/2,\qquad
 \gamma(r)=(G_A(r)-G_B(r))/d(M_0).$$
Since $|\gamma(r)|\le1$, a fresh Z and an independent standard normal xi' produce
$$\widetilde Y=\mu(r)+\gamma(r)Z
 +\sigma\sqrt{1-\gamma(r)^2}\,\xi'.$$
For either hypothesis its distribution is exactly N(G_theta(r),sigma^2). The simulation rule does not depend on theta. If r is chosen from the earlier simulated observations and private randomness, the same conditional argument applies at each step using a fresh Z. Thus N extreme-setting readings statistically dominate every N-query adaptive experiment.

Under equal prior probabilities, the absolute-loss Bayes estimator selects the target endpoint of the more likely candidate. For the extreme-setting experiment the two classification errors are equal and have probability Phi(-d(M_0)sqrt N/(2sigma)). Its Bayes risk is therefore also its maximum risk. The preceding simulation proves the matching lower bound for every adaptive design, establishing (17.9). QED.

This is a binary-class result, not an exact minimax formula for all graphs. In particular, it does not establish an optimal query count for Theorem 17.2. For this binary class alone, a desired risk 0 < r < d(M_1)/2 is achieved precisely when
$$N\ge\left\lceil\frac{4\sigma^2}{d(M_0)^2}
 \left[\Phi^{-1}(1-r/d(M_1))\right]^2\right\rceil.$$

#### Proposition 17.5. Positive hardware bounds do not replace exact calibration

To isolate the information assumption, now change the contract: the topology is a known four-edge simple cycle with opposite terminals, but the actual baseline hardware is not supplied. Its two series branches have conductances (2p,2p) and (2(1-p),2(1-p)), where p is unknown in [1/4,3/4]. Every conductance lies in [1/2,3/2], and G_0=1 for every p. Write
$$A(x,y)=2xy/(x+y),\qquad
 G_p(r)=pA(r_1,r_2)+(1-p)A(r_3,r_4).$$
Let w_j=M_j-M_j^{-1}, and take the target
r^*=(M_1,M_1,M_1^{-1},M_1^{-1}). The minimax absolute target risk under arbitrary many bounded-error training queries, at least one being available, is exactly
$$R_{\mathrm{unknown\ hardware}}
 =w_1\min\{1/4,\epsilon/w_0\}. \tag{17.10}$$
For fixed M_0,M_1 and sigma>0, its Gaussian risk has order
$$\Theta\!\left(\frac{\sigma w_1}{w_0\sqrt N}\right)
 \quad\text{as }N\longrightarrow\infty. \tag{17.11}$$

Proof. On the training box, A takes values in [M_0^{-1},M_0], so the largest coefficient of p in the response is w_0. The extreme setting (M_0,M_0,M_0^{-1},M_0^{-1}) attains that coefficient. One such bounded-error reading restricts p to an interval of radius at most min{1/4,epsilon/w_0}; its midpoint gives the upper bound. For the lower bound choose
$$p_\pm=\tfrac12\pm\min\{1/4,\epsilon/w_0\}.$$
Their entire training functions differ by at most 2epsilon, while half their target gap is exactly (17.10). The common midpoint oracle proves necessity even for adaptive randomized strategies.

For Gaussian noise, repeat the extreme query N times, estimate p from the average, and clip to [1/4,3/4]. This gives expected absolute target error at most
$$\sqrt{2/\pi}\,\frac{\sigma w_1}{w_0\sqrt N}.$$
For all sufficiently large N, take p_pm=1/2 +/- sigma/(4w_0 sqrt N). Both parameters are allowed. The full-box mean difference is at most sigma/(2sqrt N), so the adaptive KL is at most 1/8 and TV at most 1/4. Their target gap is sigma w_1/(2w_0 sqrt N). The minimum-density triangle bound gives maximal expected absolute loss at least 3sigma w_1/(16w_0 sqrt N), proving (17.11). QED.

This example never approaches a zero conductance. Its continuous uncertainty comes from not supplying the exact hardware. With exact c^0, finite topology uncertainty permits the thresholds and exponential statistical behavior of Theorem 17.2. With c^0 unknown, a fixed positive hardware interval alone permits the linear and square-root orders above. This changed information contract is not a counterexample to the calibrated theorem.

### 18. Scope of the preceding bounds

The physical graph assumptions in Sections 1–12 continue to apply through Section 22. Section 13's historical comparison is supplemented by the following distinctions.

* Theorem 14.4 supplies a dimension-independent, finite-reading, normalized-noise upper certificate without an activity margin. The Pick theorem, Chebyshev machinery and analytic-continuation principle are classical [R19--R23]; their novelty is not claimed.
* Theorems 15.1--15.2 pair that upper bound with the original manuscript's realized simple-graph obstruction, proving the joint criteria log(1/epsilon)/M -> infinity and log N/M -> infinity. The inherited bridge lower bound is not counted again as a newly invented construction.
* Theorems 16.2--16.4 address fixed size under the same observation contract: a target-specific LP upper bound and a matched epsilon or N^{-1/2} order over all positive baselines. The determinant representation, polynomial interpolation and statistical two-point method are prior tools.
* Theorem 17.1 supplies an explicit full-response separation bound for the physical graph class with known, bounded-contrast hardware. Finite-class classification is classical; the new comparison pairs this separation with the inherited physical bridge obstruction to close the orders of response-accuracy bits and Gaussian samples. Its once-for-all objective is stronger than the target-specific prediction in Sections 14--16 and its hardware contrast restriction is explicit. The binary benchmark does not prove optimal setting counts for the full class.
* Sections 19–25 sharpen the preceding rates and address setting counts, finite precision, inaccurate controls and unknown calibration with normalized observations. Section 17 resolves full-response identification under exact hardware calibration and bounded hardware contrast only. Neither unique wiring reconstruction nor a computationally efficient graph-enumeration algorithm is asserted.

Demanet--Townsend [R20] already establishes fractional-power recovery from noisy analytic samples, so a generic Holder estimate alone is not counted as an independent physical breakthrough. Grabovsky [R21] already uses positive Stieltjes structure, finite approximate data and interpolation geometry; a unique least-residual fit is not the same as uniqueness of a physical graph or its unmeasured response. The present optimization is deliberately described as an outer certificate. Frequency-domain passive extrapolation [R22] and discrete analytic recovery [R24] are further direct antecedents. Their information sets and realization classes must not be silently identified with labeled independent control of every resistor.

None of these results solves Milton's internal-factor uniqueness question discussed in Section 13.2. The finite-noise minimax problem is explicitly posed here as this manuscript's own problem. Its originality and significance require comparison against the precise information models and realized classes in those earlier works. The polynomial interpolation and finite-hypothesis statistical principles in Section 17 are also prior tools; its physical separation and resource-order consequences require their own novelty and significance comparison. No claim of global priority, external peer-review acceptance or Lean verification is made.

### 19. Exact mixed-jet minimax loss

#### Theorem 19.1

For every $M\ge1$ and $k\ge0$, the risk (10.1) is exactly
$$
 \mathcal E_k(M)=\frac{2r_M^{k+1}}{1+r_M^{2k+2}}.
$$
The value is unchanged if the estimator also knows the labeled baseline conductances, the baseline response and the number of vertices, even on simple graphs with every edge on a terminal path and every baseline conductance one.

**Proof.** The upper bound is (10.2). Suppose $M>1$. In the lower examples take $d$ equal-arm bridge layers as in Section 5 with the common crossed target of Section 10. In Cayley coordinates $C(x)=(x-1)/(x+1)$ each layer multiplies the target coordinate by $r_M^2$. In the full independent variables the seed difference gains at least two orders of vanishing per layer by (5.2).

If $k=2d-1$ with $d\ge1$, use $t$ internally disjoint parallel paths between the seed terminals with $t^3$ edges altogether, $t\ge2$. In one seed all lengths are $t^2$. In the other, $t-1$ lengths are two and the last is $t^3-2(t-1)$. Vertex and edge counts agree. Keep seed controls at one. The seed conductances are $1/t$ and $(t-1)/2+1/(t^3-2(t-1))$, tending to zero and infinity. The first wrapping already makes the baseline responses one.

If $k=2d$ with $d\ge0$, divide the seed labels into two groups of $t^2(t^2+1)$ edges each. One group forms $t^2$ parallel paths of length $t^2+1$, the other forms $t$ parallel paths of length $t(t^2+1)$. All paths are internally disjoint and have the same endpoints. Swap groups in the second seed. Each seed has baseline conductance $t^2/(t^2+1)+1/(t^2+1)=1$, so its difference from the other vanishes to order at least one. Set the first group to $M$ and the other to $1/M$. The seed responses tend to $M$ and $1/M$.

In both cases the wrapped graphs share their full order-$k$ jets and supplied metadata. They are simple and all edges remain terminal-relevant. The limiting target Cayley coordinates are $\pm r_M^{k+1}$. Applying (10.10) and taking the supremum over finite $t$ proves the lower bound. The case $M=1$ is immediate. QED.

### 20. Reduction of the entire finite Gaussian experiment

Use the common information and loss of Section 14.1. Fix $1 < M_0 < M<\infty$, let $I=[-a,a]$ with $a,b$ as in (14.1), and set
$$
 X(z)=\frac{1+z}{1-z},\qquad
 \Lambda(z)=M_0\frac{1-|z|}{1+|z|}\quad(z\in I).
$$
Write $\mathcal P$ for the analytic functions $F$ on the unit disk with positive real part, real on the real axis and $F(0)=1$. In the scalar problem a query $z\in I$ has mean $\Lambda(z)F(z)$ and the target is $F(b)$. In both problems the readings have independent $N(0,\sigma^2)$ errors, $\sigma>0$. The minimax risks use expected absolute relative loss and allow arbitrary measurable randomized adaptive policies with at most $N$ readings. In the network problem the supremum is over all finite sizes, with the estimator informed of the size.

#### Theorem 20.1. Equality at each finite reading budget

For every finite $N$, the all-size network risk equals the scalar risk over $\mathcal P$. This remains true on simple graphs of unit baseline conductances with every edge on a terminal path, even if the number of vertices is supplied. On that restricted class the lower bound uses only two target multipliers, $M$ and $1/M$.

One direction follows directly from Lemma 14.1. At $z\in I$ multiply *all* controls of (14.2) by $\Lambda(z)$. Their largest possible value is $M_0$ and their smallest is at least $M_0/X(|z|)^2\ge1/M_0$. By homogeneity this reads exactly the scalar mean, with the original additive noise. At $b$ the unscaled path gives the target.

The other direction must allow the experimenter to change every edge separately. We prove it by approximating a whole scalar experiment with common, exactly calibrated hardware and a concealed permutation of the edge labels. The control map and error estimates are uniform over the permitted choices of the next query.

#### Lemma 20.2. Common counts and exact baseline matching

For any $\eta>0$ there is a finite family of real functions $\widetilde F$ approximating every $F\in\mathcal P$ within $\eta$ uniformly on $[-b,b]$. Each has an expression
$$
 \widetilde F(z)=\sum_{j=1}^J\frac{p_jq_j}{p_jX(z)+q_j/X(z)},\qquad
 p_j,q_j\in\mathbb Q_{>0},\qquad
 \sum_j\frac{p_jq_j}{p_j+q_j}=1,\qquad
 \sum_j p_j=\sum_j q_j=L. \tag{20.1}
$$
Both $J$ and the positive integer $L$ are common to the entire family.

**Proof.** The real-symmetric Herglotz representation gives
$$
 F(z)=\int_{-1}^1 K_t(z)\,d\mu(t),\qquad
 K_t(z)=\frac{1-z^2}{1-2tz+z^2},
$$
where $\mu$ is a probability measure. To see this, use the Poisson formula on $F(rz)$ for $r<1$, with boundary density $\Re F(re^{i\theta})/(2\pi)$ of mass one. Its analytic extension with real value one at zero uses the kernel $(e^{i\theta}+z)/(e^{i\theta}-z)$. Pair $\theta$ and $-\theta$ and push forward under $t=\cos\theta$. This gives $K_t$. Pass to a weakly convergent subsequence as $r\uparrow1$.

By uniform continuity of the kernels on $[-1,1]\times[-b,b]$, a fixed finite grid of rational $t$ in $(-1,1)$ and a finite net of strictly positive rational probability vectors on that grid suffice for error below $\eta/2$. For weight $h$ on $t$ put $p=2h/(1+t)$ and $q=2h/(1-t)$. Then $hK_t=pq/(pX+q/X)$ and $pq/(p+q)=h$. These parameters alone need not match the two group counts.

For each net element let $P,Q$ be the preliminary sums of $p,q$. Choose a common integer $L>\max(P,Q)$ over the finite family. Add atoms at $t=\pm(1-s)$ for a small positive rational $s$. Assign weights $u,v$ respectively and multiply the original weights by $1-u-v$. With $D=2/s$ and $E=2/(2-s)$ the count equations are
$$
 (E-P)u+(D-P)v=L-P,\qquad
 (D-Q)u+(E-Q)v=L-Q.
$$
As $s\downarrow0$ the system for $(Du,Dv)$ tends to the invertible system with solution $(L-Q,L-P)$. Thus the weights are rational and strictly positive for small rational $s$, and $u+v\to0$. A single $s$ works for the whole finite family and changes the responses by less than $\eta/2$. The weights still sum to one. This proves (20.1). QED.

#### Lemma 20.3. Independent controls under a concealed wiring

Choose $T$ tending to infinity through multiples of a common denominator in (20.1). Each member of the finite family has a distribution on labeled simple graphs with
$$
 m=4TL,\qquad n=2+J+2TL,\qquad c_e^0=1,\qquad G_0=T/2.
$$
All have the same two groups of labels, each of size $2TL$. Set the target to $M$ on the first group and $1/M$ on the second. The target normalized response equals $\widetilde F(b)$ for every wiring in the distribution.

For every fixed admissible query vector $r$, there are common quantities $z(r)\in I$ and $0<\lambda(r)\le\Lambda(z(r))$ computable from $r$ and the group labels alone. For every fixed $\xi>0$ there are constants $c,C>0$, uniform over the family, the query and $T$, such that
$$
 \Pr\!\left\{\left|f(r)-\lambda(r)\widetilde F(z(r))\right|>\xi\right\}
 \le C e^{-cm}. \tag{20.2}
$$
This is a bound on the probability for any fixed query. It makes no assertion that a single wiring works simultaneously on the full training box.

**Proof.** For each $j$ introduce a separate junction between the terminals. Connect the source to it by $Tp_j$ internally disjoint paths of length two and connect it to the sink by $Tq_j$ such paths. Use a fresh internal vertex for every path. Permute the first group of edge labels uniformly over the source-side slots and the second independently over the sink-side slots. The graph is simple and every edge lies on a terminal path. Each path has baseline conductance $1/2$. Series and parallel reduction gives the counts, baseline and target as stated.

For each label group form the average over all pairs of distinct labels in that group of
$$
 h(r_i,r_k)=\frac{2r_ir_k}{r_i+r_k}.
$$
Call the two averages $U,V$. Each is in $[1/M_0,M_0]$. Put
$$
 \lambda=\sqrt{UV},\qquad z=\frac{\sqrt U-\sqrt V}{\sqrt U+\sqrt V}.
$$
Then $U=\lambda X(z)$ and $V=\lambda/X(z)$, so $|z|\le a$ and $\lambda X(|z|)=\max(U,V)\le M_0$. Replacing each path multiplier by its group average gives the normalized response $\lambda\widetilde F(z)$ by (20.1).

Within a bundle of $l$ paths the mean of their actual multipliers has expectation $U$ or $V$. Transposing any two labels changes this mean by at most $2(M_0-M_0^{-1})/l$. Reveal the permutation one slot at a time. Completions after two different choices for the next slot are coupled by one transposition, so the same expression bounds the absolute increments of the conditional-expectation martingale. The Azuma inequality over $2TL$ slots gives an exponentially small tail in $m$ at every fixed positive tolerance, since $l/m$ is bounded below by a positive constant for this finite family. A union bound covers all $2J$ bundles. When all bundle means differ from their respective averages by at most $\tau$, their ratios to those averages are within $M_0\tau$ of one. For $M_0\tau<1$ monotonicity and homogeneity give the same relative bound for the port response. Its reference value is at most $M_0$, so taking $M_0^2\tau\le\xi$ proves (20.2). QED.

#### Proof of the reverse inequality in Theorem 20.1

Clip outputs to $[1/M,M]$ throughout, which cannot increase relative loss. Fix a physical policy and give it the common metadata from Lemma 20.3. A scalar policy runs this physical policy internally. At each requested $r$ it makes one scalar query at $z(r)$, multiplies the reading by $\lambda(r)/\Lambda(z(r))$ and adds fresh independent centered Gaussian noise of variance
$$
 \sigma^2\left(1-\lambda(r)^2/\Lambda(z(r))^2\right).
$$
The supplied reading has mean $\lambda(r)F(z(r))$ and variance $\sigma^2$. This simulation uses neither $F$ nor the identity of its approximant.

For comparison fix any $F$ and a corresponding $\widetilde F$ in Lemma 20.2. Attach an independent hidden random permutation as in Lemma 20.3 to the simulated transcript. Compare this joint law to the law using that random physical graph and the actual policy. Compute relative entropy **from the simulated law to the physical law**. The permutation and private random seed have the same initial laws. Under the simulated law, even the adaptive query selected from past readings is independent of the permutation. Thus (20.2) applies conditional on each simulated history. Since both actual and reference normalized physical means are in $[1/M_0,M_0]$, the Gaussian chain rule gives
$$
 D_{\rm KL}(\mathrm{sim}\Vert\mathrm{phys})
 \le \frac{N}{2\sigma^2}
 \left((\xi+M_0\eta)^2+4M_0^2 C e^{-cm}\right). \tag{20.3}
$$
An early stop can be padded with ignored readings. The reverse direction of the divergence would require a posterior concentration argument and is unnecessary here.

The loss of a clipped output is bounded by $M^2+1$ and varies by at most $M^3\eta$ when the target changes from $F(b)$ to $\widetilde F(b)$. Pinsker's inequality now bounds the simulated worst-case risk by the physical worst-case risk plus $M^3\eta$ and $(M^2+1)\sqrt{D_{\rm KL}/2}$ with (20.3). For fixed $N$ choose $\eta,\xi$ arbitrarily small and then $T$ arbitrarily large. All choices of hardware metadata were uniform over $F$, and the physical risk bounds every average over the hidden permutations. Taking infima proves the reverse inequality. QED.

There is no equality assertion for a prescribed finite graph size. The reduction takes the all-size supremum at each fixed budget. The same proof gives equality on the larger class because the restricted lower examples and the general upper bound already agree.

### 21. Exact bounded-error modulus with a limit on the number of settings

Let $\epsilon>0$. For the information in Section 14.1 define
$$
 \mathcal D(\epsilon)=
 \sup_{\substack{F_1,F_2\in\mathcal P\\
 \|\Lambda(F_1-F_2)\|_{C(I)}\le 2\epsilon}}
 \frac{|F_1(b)-F_2(b)|}{F_1(b)+F_2(b)}. \tag{21.1}
$$
Let $R_{\rm unif}(\epsilon)$ be the infimum of the all-size worst-case expected relative loss over policies with a finite upper bound on the number of readings independent of $m$. The bound may depend arbitrarily on $\epsilon,M_0,M$ and the policy. Let $R_{\rm sub}(\epsilon)$ allow a deterministic upper bound $Q(m)\ge1$ with $\log Q(m)=o(m)$ for each fixed $\epsilon$. The noise may be arbitrary subject to the bound $\epsilon$.

#### Theorem 21.1

$$
 R_{\rm sub}(\epsilon)=R_{\rm unif}(\epsilon)=\mathcal D(\epsilon).
$$
The same equalities hold with the simple calibrated graph restrictions of Theorem 20.1.

**Proof of the upper bound.** Query the scaled path of Section 20 on successively finer nested finite grids dense in $I$, using one finite grid per policy. Keep every scalar $F\in\mathcal P$ fitting all readings to within $\epsilon$. The true path is feasible. The class is compact for uniform convergence on $[-b,b]$ by the probability representation in Lemma 20.2 and continuity of its kernel. Thus the feasible target extrema exist, are positive and are measurable functions of the feasible data. In detail, for fixed grid and a closed target constraint the data admitting an interpolant are a compact projection of the functions and the bounded errors. Use the harmonic mean of the extreme targets as in (10.10). Its worst-case error is at most the analogue of (21.1) constrained only on the grid. These upper bounds decrease to $\mathcal D(\epsilon)$ by compactness of nested feasible pair sets and continuity on the dense union. The uniform-budget infimum therefore satisfies the upper bound.

**Proof of the lower bound.** Fix a pair in (21.1). For $0<\theta<1$ replace each member by $(1-\theta)F_i+\theta$. This preserves membership, gives training slack $2\theta\epsilon$ and changes the objective continuously. Denote the resulting pair by $H_i$. Use the common graphs of Lemmas 20.2 and 20.3, with $M_0\eta+\xi<\theta\epsilon$. For every query define the same reference answer in both worlds,
$$
 y(r)=\lambda(r)\frac{H_1(z(r))+H_2(z(r))}{2}.
$$
Each physical graph has a legal deterministic oracle returning $y(r)$ clipped to $[f(r)-\epsilon,f(r)+\epsilon]$. On a query satisfying (20.2)'s good event the clipping does nothing, by the slack and $\lambda\le\Lambda$.

Couple both policies to a reference run replying with $y(r)$, using the same private random seed throughout and independent hidden permutations in the two worlds. Conditional on this seed the reference list is fixed before exposing either permutation. The probability that any clipping is needed along the reference list is at most $2Q(m)Ce^{-cm}$, tending to zero along the common sizes. Until that first clipping, the adaptive runs coincide. If no clipping occurs, their final estimates are identical. With $v_i=\widetilde H_i(b)$ the two true targets, the pointwise inequality
$$
 v_1 |Z/v_1-1|+v_2 |Z/v_2-1|\ge |v_1-v_2|
$$
on this event bounds the larger expected risk below by its probability times $|v_1-v_2|/(v_1+v_2)$. Averaging over wirings only lowers the worst-case risk. Let $T$ grow first, then send the approximation error to zero and finally $\theta$ to zero. Supremizing over pairs proves the claim. QED.

The estimates control every individual query uniformly in its choice. They need not control the supremum over a realized graph's entire training box. Theorem 21.1 leaves open the unrestricted bounded-error problem in which the query budget may be exponential or larger in $m$, including an oracle giving the entire noisy training function.

### 22. Sharp fixed-contrast noise powers and finite linear designs

Let $\omega=\omega(b,I,\mathbb D\setminus I)$ denote harmonic measure of the slit at $b$, with boundary values one on $I$ and zero on the unit circle. Let $R_N$ denote the Gaussian risk of Theorem 20.1.

#### Theorem 22.1

For fixed $1 < M_0 < M<\infty$ and fixed $\sigma>0$,
$$
 R_N\asymp_{M_0,M,\sigma}N^{-\omega/2},
 \qquad
 R_{\rm sub}(\epsilon)=R_{\rm unif}(\epsilon)
 \asymp_{M_0,M}\epsilon^\omega \tag{22.1}
$$
as $N\to\infty$ and $\epsilon\downarrow0$. The upper orders use nonadaptive linear estimates with $O_{M_0}(\log N)$ and $O_{M_0}(\log(1/\epsilon))$ different settings, respectively. The exponent satisfies
$$
 0<\beta(M)<\omega<\frac{\log b}{\log a}<1.
$$
Here $\beta(M)$ is (14.1). The constants in the risk estimates need not be uniform as the contrasts vary.

**The scalar modulus.** The two-constants theorem applied to the function in (14.5) gives, for $F_1,F_2\in\mathcal P$,
$$
 |F_1(b)-F_2(b)|
 \le C_{M_0,M}\,\|F_1-F_2\|_{C(I)}^\omega . \tag{22.2}
$$
Indeed, on $I$ the absolute value of (14.5) is at most $M_0\|F_1-F_2\|_{C(I)}/4$ by (14.4). In the disk it is bounded by one. Apply the subharmonic maximum principle to its logarithm using harmonic measure and then (14.6), with $F_j(b)\le M$. The case of identical data follows by analyticity. Since $\Lambda\ge1$, (22.2) bounds (21.1) above by $C\epsilon^\omega$.

For the matching scalar obstruction, use the classical conformal equivalence of a doubly connected domain with two nondegenerate boundary components to an annulus [E1]. Choose a conformal map $w$ of $\mathbb D\setminus I$ onto $s<|w|<1$, $0 < s<1$, taking the slit to the inner boundary in modulus and satisfying $w(b)>0$. To justify the boundary statement directly, the preimage of a compact middle subannulus is compact. Connected sufficiently thin collars at the slit and at the outer circle must each map into one end, necessarily different ends by surjectivity. Invert by $w\mapsto s/w$ if needed and rotate. Hence $\log|w|/\log s$ is the harmonic measure function. The conjugate-reflected map has identical boundary moduli and value at $b$, so the harmonic maximum principle for their log modulus difference and the open mapping theorem give $w(\bar z)=\overline{w(z)}$.

For each integer $j\ge1$ set
$$
 B_j(z)=z\,\frac{w(z)^j+s^{2j}w(z)^{-j}}{1+s^{2j}}. \tag{22.3}
$$
This expression extends analytically over the slit. Indeed its imaginary part tends continuously to zero there because the two summands inside the numerator have asymptotically equal moduli and opposite arguments. At any interior slit point reflect that harmonic imaginary part oddly across a short real interval. A local harmonic conjugate recovers the analytic extension from above after fixing a real additive constant. The reflected analytic function agrees below by conjugate symmetry. The two endpoints are removable by boundedness. For $s\le t\le1$ the function $t^j+s^{2j}t^{-j}$ increases to $1+s^{2j}$. Consequently $|B_j(z)|\le |z|$ in the disk, $\|B_j\|_{C(I)}\le2s^j$ and
$$
 B_j(b)\ge (b/2)s^{j\omega}.
$$
The two positive-real functions $F_\pm=(1\pm B_j)/(1\mp B_j)$ belong to $\mathcal P$. For sufficiently large $j$,
$$
 \|\Lambda(F_+-F_-)\|_{C(I)}\le C_0' s^j,\qquad
 \frac{F_+(b)-F_-(b)}{F_+(b)+F_-(b)}
 =\frac{2B_j(b)}{1+B_j(b)^2}\ge (b/2)s^{j\omega}. \tag{22.4}
$$
One may take $C_0'=16M_0$. Taking the first sufficiently large $j$ with $C_0's^j\le2\epsilon$ proves the lower order for (21.1). This annular symmetrization is the classical Chebyshev mechanism behind continuation from a focal segment [E2]. The factor $z$ enforces the known baseline.

To obtain the Gaussian lower bound in the scalar problem, take the first sufficiently large $j$ with $C_0's^j\le\sigma/(2\sqrt N)$. The adaptive Gaussian chain rule gives relative entropy at most $1/8$ and total variation at most $1/4$. Integrating the weighted triangle inequality in Section 21 against the common part of the transcript laws gives a worst-case risk at least $3/4$ times the relative gap in (22.4). Theorem 20.1 transfers this bound to the physical problem.

To compare exponents, the comparison harmonic function in Lemma 14.3 is one on the slit and nonpositive on the circle, strictly negative on an open arc. The strong maximum principle gives $\beta(M)<\omega$. The harmonic function $\log|z|/\log a$ on the slit disk has boundary value zero on the circle and at least one on the slit, strictly greater than one away from the endpoints. At zero it tends to positive infinity. Apply the minimum principle after removing a small disk about zero, then the strong principle, to get the strict upper comparison.

**A linear design without logarithmic loss.** We give details because a high-probability simultaneous bound on equal-size batches would introduce logarithms. The argument uses the classical connection between optimal recovery, affine estimation and a modulus of continuity [E3].

Let $\mathcal V$ be the real span of $\mathcal P$. Define $\|g\|_*$ to be the infimum of $\sum_i |c_i|$ over all finite representations $g=\sum_i c_i F_i$ with $F_i\in\mathcal P$. This is a norm since each evaluation in the disk is bounded on $\mathcal P$ by the Herglotz formula. If $\|g\|_*\le1$, use a representation of cost at most two. By convexity write $g=A F_1-B F_2$ with $A,B\ge0$ and $A+B\le2$, using an arbitrary member for any missing term. Set $d=\|g\|_{C(I)}$. We have $|A-B|=|g(0)|\le d$ and $A\|F_1-F_2\|_{C(I)}\le (1+M_0)d$. Equation (22.2) therefore gives
$$
 |g(b)|\le C A^{1-\omega}d^\omega+Md\le C' d^\omega, \tag{22.5}
$$
where the first term is zero if $A=0$ and $d\le2M_0$.

For $0<\delta<1/2$ choose $k=O_{M_0}(\log(1/\delta))$ so that every $\|g\|_*\le1$ admits a degree-$k$ Taylor approximation within $\delta$ on $I$. This follows from the Herglotz formula, whose positive-degree Taylor coefficients have absolute value at most two for each $F$. At nodes $x_i=a\cos(\pi i/K)$, $0\le i\le K$, $K=\lceil 4\pi k\rceil$ with $k\ge1$, every polynomial $P$ of degree at most $k$ obeys
$$
 \|P\|_{C(I)}\le2\max_i|P(x_i)|.
$$
Indeed $P(a\cos\theta)$ is a trigonometric polynomial with derivative bounded by $k$ times its supremum by Bernstein's inequality, and a maximizing point in $[0,\pi]$ lies within $\pi/(2K)$ of a node angle. If $\|g\|_*\le1$ and $\max_i|g(x_i)|\le\delta$, we obtain $d\le5\delta$. By (22.5) evaluation at $b$ has norm at most $C\delta^\omega$ on the graph of $g\mapsto(g(x_i))_i$ in the product space with norm
$$
 \|(g,v)\|=\max\{\|g\|_*,\delta^{-1}\|v\|_\infty\}.
$$
Extend the functional by the real Hahn–Banach theorem. Restricting the extension to each factor separately gives weights $w_i$ with
$$
 \sup_{F\in\mathcal P}\left|F(b)-\sum_i w_i F(x_i)\right|\le C\delta^\omega,
 \qquad W=\sum_i |w_i|\le C\delta^{\omega-1}. \tag{22.6}
$$
Equivalently one can minimize the sum of the worst absolute bias and $\delta W$ over the weights. The bias is precisely the maximum absolute residual on the kernels $K_t$, $-1\le t\le1$, by the probability representation. A minimizer exists by continuity and coercivity. No efficient bit complexity claim is needed.

Use the unscaled path (14.2) at the nodes. For bounded errors set $\delta=\epsilon$ and read each once, giving total absolute error at most $C\delta^\omega+\epsilon W$. For Gaussian errors set $\delta=N^{-1/2}$. If $W>0$, allocate
$$
 n_i=1+\left\lfloor (N-K-1)|w_i|/W\right\rfloor
$$
readings per node for all sufficiently large $N$, and apply the weights to node averages. Total cost is at most $N$. The output variance is at most $\sigma^2 W^2/(N-K-1)$, by summing over nonzero weights. If $W=0$ there is no variance. The bias and the standard deviation are both $O(N^{-\omega/2})$. The expected absolute loss is bounded by their sum. Relative loss costs at most a further factor $M$. This proves (22.1). QED.

The proof distinguishes two roles of the positive-real class. The analytic upper bound uses an enclosing function class, as in Section 14. Its sharpness against independent physical interventions uses the exact balancing and randomization in Section 20. A scalar analytic obstruction by itself would not imply that result. For unrestricted bounded-error access the linear upper bound still holds, while Theorem 12.5 continues to give only the smaller lower bound with exponent $\log b/\log a$.

### 23. Optimal setting counts at finite precision

Throughout Sections 23–25 the training box is $Q_m(M_0)$ with fixed $M_0>1$ and the hardware contrast is at most a fixed $B\ge1$. A constant in $2^{O(m)}$ may depend on these bounds. One setting is one vector of independent edge multipliers. Repeat readings can be averaged at that setting. In the adversarial model the same error can recur on every repeat. Identification of a response class means recovery of the function $x\mapsto G(x)$ in the physical edge labels. It does not require recovering a unique drawing or even a unique wiring. All algorithms below are target independent.

#### Lemma 23.1. A product small-ball bound

Let $I$ be a fixed nondegenerate closed interval in the interior of $[M_0^{-1},M_0]$, and let $R$ have independent uniform coordinates on $I$. For every nonzero polynomial $Q$ of degree at most two in each of $m$ variables, write $|Q|_c$ for the maximum absolute monomial coefficient. There is a constant $L=L(I)$ such that
$$
\mathbb P\{|Q(R)|\le t|Q|_c\}\le L^m t^{1/4},\qquad t>0. \tag{23.1}
$$

Proof. For a univariate quadratic or lower-degree polynomial $p$ with $|p|_c=1$, let $E=\{x\in I:|p(x)|\le t\}$ have length $v>0$. Three points of $E$ can be chosen with pairwise distances at least $v/5$, since two excluded intervals of radius $v/5$ have combined length less than $v$. Quadratic interpolation on them gives $1\le C_I t/v^2$ by bounding every Lagrange numerator coefficient and both denominator factors. Hence the uniform sublevel probability is at most $C'_I\sqrt t$. Integrating the tail of $|p|^{-1/4}$ yields $\mathbb E |p|^{-1/4}\le L$. For the multivariate induction select the first-coordinate power in a largest monomial and let $Q_j$ denote its coefficient polynomial in the remaining variables. Conditional integration bounds the negative moment by $L|Q_j|^{-1/4}$, allowing infinity on its zero set. The induction uses $|Q_j|_c=|Q|_c$ and Tonelli's theorem. Markov's inequality finishes the proof.

Every coefficient-normalized polynomial here has $\ell_\infty$-input Lipschitz constant at most $2m3^m M_0^{2m}$ on the training box by direct differentiation. Thus any lower separation $t$ in these units survives, up to a factor two, after rounding all settings to dyadics with $O(m+\log^+(1/t))$ fractional bits. One may sample on a rational dyadic subinterval $I$ and truncate random binary expansions, so finite random bits suffice for the rounded designs. QED.

#### Theorem 23.2. Calibrated setting–precision tradeoff

Use the calibrated contract of Section 17 with bounded normalized error $\epsilon=2^{-b}$. For all sufficiently large $m$ and $b\ge C m$ the worst-case optimal number of settings for exact response-class identification is
$$
\Theta\!\left(\max\left\{1,\frac{m\log(m+1)}{b}\right\}\right). \tag{23.2}
$$
The upper bound uses a nonadaptive design allowed to depend on the supplied calibration. It holds deterministically by existence, with a randomized construction succeeding simultaneously for all candidate wirings at that calibration with probability at least $1-2^{-\Omega(b)}$. The lower bound allows adaptive randomized algorithms with any fixed worst-case failure probability below $1/2$. The assertion concerns the high-precision regime, leaving the sharp constant in the necessary linear bit threshold open.

Proof. Normalize $\min_i c_i^0=1$. The number $H_m$ of graph candidates satisfies $H_m\le(m+1)^{2m+3}$ by recording endpoints and terminals on at most $m+1$ vertices. For two inequivalent candidates the cross-product $Q$ of Theorem 17.1 has $|Q|_c\ge1$. The common denominator $G_0 F_A F_B$ is at most $2^{C_0m}$ on the whole training box. By (23.1), the probability at one setting that
$$
|Q(R)|\le 2^{-b/2}|Q|_c
$$
is at most $2^{-b/16}$ after increasing $C$. At $k=\lceil C_1(1+m\log(m+1)/b)\rceil$ independent settings the union bound over pairs is at most $H_m^2 2^{-kb/16}$. With $C_1$ large this is $2^{-\Omega(b)}$. The rounding in Lemma 23.1 leaves the separating normalized response gap at least $2^{-1-b/2-C_0m}>4\epsilon$. Nearest-candidate decoding in maximum norm succeeds on that event. For exact rational inputs, one can verify separation by finite enumeration and retry. Polynomial running time is not asserted for this decoder.

For a lower bound let $2h=2\lfloor m/2\rfloor$ unit edges be partitioned into pairs. Each pair forms a two-edge series path through a fresh vertex, with all paths in parallel. Pad by a fixed dangling edge if needed. The resulting simple graphs share $G_0=h/2$ and the complete supplied calibration. They give $(2h-1)!!$ distinct functions, since a mixed second partial at unit conductances is nonzero exactly for paired distinct coordinates, by $\partial_x\partial_y[xy/(x+y)]=2xy/(x+y)^3$. A valid oracle rounds the true normalized response to the nearest multiple of $2\epsilon$. Its alphabet has at most $C_2 2^b$ symbols since every answer before rounding belongs to $[1/M_0,M_0]$. Repeat calls reveal no new information. For each fixed random seed a decision tree of $k$ distinct settings can correctly name at most $(C_2 2^b)^k$ classes. Average over a uniform prior on the pairings and over the seed. Constant positive worst-case success requires this count to be at least a constant times $(2h-1)!!$. Taking logarithms proves (23.2). QED.

In particular $\Theta(\log m)$ settings suffice and are necessary at $b=C' m$ for sufficiently large fixed $C'$. A single setting suffices at $b\ge C''m\log(m+1)$ by using $k=1$ in the same union bound. The inherited bridge obstruction still rules out $b=o(m)$ even with unlimited settings.

#### Lemma 23.3. A universal linear-size measurement set for unknown hardware

Drop both supplied calibration inputs, retaining access to the normalized readings $f(r)=G(c^0\odot r)/G(c^0)$. There is a set $\mathcal D_m\subset Q_m(M_0)$ of at most $C_3m$ dyadic settings with $O(m)$ fractional bits, independent of all hardware and wiring, for which every pair of such networks satisfies
$$
\sup_{r\in Q_m(M_0)}|f_A(r)-f_B(r)|
\le 2^{C_4 m}\max_{r\in\mathcal D_m}|f_A(r)-f_B(r)|. \tag{23.3}
$$
This comparison itself does not require a hardware contrast bound. Independent random settings rounded as in Lemma 23.1 work simultaneously with probability at least $1-2^{-\Omega(m^2)}$ for sufficiently large constants.

Proof. Write $f_A=U_A/V_A$ with $U_A(r)=T_A(c_A^0\odot r)/T_A(c_A^0)$ and $V_A(r)=F_A(c_A^0\odot r)/F_A(c_A^0)$, and similarly for $B$. Each is a positive-coefficient average of monomials of degree at most $m$ and belongs to $[M_0^{-m},M_0^m]$ on the box. It suffices to norm all nonzero $Q=U_AV_B-U_BV_A$ in units of $|Q|_c$, since $|Q(r)|\le 3^m M_0^{2m}|Q|_c$.

Here is the entropy step for arbitrarily close hardware pairs. For a fixed pair of wirings, every coefficient vector of $Q/|Q|_c$ has coordinates in $[-1,1]$ and is obtained by evaluating $3^m$ polynomials of degree at most $4m+1$ in $2m+1$ real variables. Indeed multiply $Q$ by the four positive baseline denominators and include one free scalar multiplying the remaining polynomial. This includes the desired normalization even arbitrarily near coincidence.

Set $t=2^{-D m}$ and $\eta=t/(4\cdot3^m M_0^{2m})$. Bin each coefficient into intervals of length at most $\eta$, using a common regular mesh with $O(1/\eta)$ cuts. The number of occupied bins in the product space is at most $2^{O_D(m^2)}$. To see this, retain one parameter witness for each occupied bin, assigning equalities at a cut to the upper interval. Shift each cut slightly down so that the finitely many classifications of these witnesses are strict and unchanged. Apply Warren's strict sign-pattern bound [W] to the $s=O(3^m/\eta)$ polynomial comparisons in $n=2m+1$ parameters, of degree $d\le4m+1$. For $s\ge n$ it bounds the count by $(4eds/n)^n$. Multiplying by $H_m^2$ leaves the claimed order. This argument uses no lower bound on $|Q|_c$.

For fixed large $D$, (23.1) makes the chance of $|Q(R)|\le 2t|Q|_c$ at most $2^{-c m}$ for each representative. With $C_3m$ independent settings a union bound gives the stated probability. Two normalized vectors in the same original bin differ in value by at most $t/4$ on the box. Rounding the design to cost at most another $t/4$ in these units leaves a gap of at least $t$ for every normalized polynomial. Using $M_0^{-2m}\le V_A V_B\le M_0^{2m}$ now proves (23.3). QED.



### 24. A polynomial-time decoder without supplied calibration

#### Theorem 24.1. Recovery of the physical response and relevant conductance ratios

The available readings are normalized as in Lemma 23.3. Neither $c^0$ nor $G_0$ is supplied. For each fixed admissible network a randomized nonadaptive experiment uses at most $1+m^2+m$ settings. With probability at least $1-2^{-m}$ over the design, the following conclusions hold simultaneously for every vector of reading errors bounded by $\epsilon\le2^{-C_5m}$.

1. The experiment identifies exactly the labels on simple terminal paths and returns an exact signed integral affine description giving $G(x)$ at every $x>0$ in the physical labels.
2. On every such relevant label it estimates $c_i^0/G_0$ with absolute log-ratio error at most $2^{C_6m}\epsilon$. In particular the estimated normalized response obeys
$$
\sup_{r>0}|\log(\widehat f(r)/f(r))|\le 2^{C_6m}\epsilon . \tag{24.1}
$$
If the actual hardware is supplied, the affine description alone gives exact replay even with these noisy readings.

The design uses $O(m)$ fractional control bits per coordinate. For $\epsilon=2^{-b}$ in the stated regime, the decoder with readings rounded to $b+O(1)$ fractional bits can be implemented in time polynomial in $m,b$, with a change of the constants. Evaluation at a rational target takes polynomial time also in its input length. For $\epsilon=0$ the exact-data claims refer to real arithmetic. There is no inference of an absolute conductance scale from normalized readings.

Proof. We give the construction and its conditioning.

**Activation.** Call an edge relevant if it lies on a simple terminal path. At every positive assignment a nonzero drop gives a strictly downhill current edge. Conservation extends that edge in both directions to a simple terminal path, since potentials strictly decrease. Conversely, forcing unit conductances on any simple terminal path and tending to zero off it gives the path's linear voltage profile in the limit. Indeed the potentials are bounded in $[0,1]$ by the maximum principle and every subsequential limit solves the path equations there. Thus every relevant drop is a nonzero rational function. Edges off all paths carry zero current at every assignment. Deleting them and the resulting isolated vertices preserves the response, because the remaining potentials satisfy the core equations and have the same energy.

Use the connected core of relevant edges for analysis, and normalize the smallest original conductance to one. Cramer's rule writes each core drop as an integer-coefficient polynomial divided by $F$, the positive interior determinant on this core. The numerator is multiaffine. In the replaced-column determinant each edge contributes a rank-at-most-one matrix even after the column is replaced by the Dirichlet right-hand side, since the edge contributes the same left incidence vector in every column. Two columns using the same edge have zero determinant. Drops are differences of these numerators or involve the determinant itself, giving the assertion also for boundary edges. Substitution $x=c^0\odot r$ leaves each nonzero numerator with a coefficient of modulus at least one. Also $F\le 2^m(BM_0)^m$ in the entire training box.

Choose a fixed dyadic $0 < h<1/2$ and a dyadic subinterval $I$ around one with $(1\pm h)I$ inside the training range. Draw a product setting $r$ on $I$ and round it inside $I$ as in Lemma 23.1. Apply (23.1) to all at most $m$ numerators with $t=2^{-D_1m}$ for a sufficiently large constant $D_1$. The union failure probability is at most $2^{-m}$. On success the absolute drops on all relevant labels exceed $2^{-D_2m}$, since the rounded numerator has modulus at least $t/2$ and the determinant satisfies the preceding bound. At the new operating point $x=c^0\odot r$, $x_i\ge1/M_0$ and $G(x)\le m B M_0$. Hence for a fixed dyadic threshold $\rho=2^{-D_3m}$ every relevant $p_i=x_i d_i^2/G(x)$ exceeds $\rho$ and every irrelevant $p_i$ is zero. The constants can be fixed from $B,M_0$ before any readings. This activation event depends only on the design and the unknown network.

**Finite differences with no truncation.** Take the reading at $r$ and both readings with each singleton and each pair multiplied by $1\pm h$ relative to $r$. Normalize by the reading at $r$, whose true value is at least $1/M_0$. The resulting errors are at most $C\epsilon$ by the quotient rule for differences since all numerators are at most $M_0$ before noise. Let $U_S,V_S$ be the two positive increments as in (11.2) with $h$ in place of $1/2$. For singletons $U_i=h p_i/(1+hP_{ii})$, including the zero case by direct stationarity. Threshold its estimate at $h\rho/(2(1+h))$ to identify the core. Use only core coordinates from now on, oriented downhill, with $P,q$ those of the core at $x$.

For a singleton or a core pair, put
$$
B_S=\frac{2U_S V_S}{h(U_S+V_S)},\qquad
A_S=\frac{V_S-U_S}{h(U_S+V_S)}.
$$
For singletons these are $p_i,a_i=P_{ii}$. For pairs the identity (11.5) holds unchanged with these $A_S,B_S$. Indeed adding and subtracting the two cross-multiplied evaluations of (11.4) at $\pm h$ gives $\beta=(a_i+a_j)B_S-(p_i+p_j)A_S$. By (11.1), $U_S,V_S\ge h\rho/(1+h)$ and both are bounded above by $h/(1-h)$. It follows that errors in $A_S,B_S$ are $O_h(\epsilon/\rho)$, allowing the normalization constant to depend on $M_0$. This follows directly by varying the numerator and denominator of each fraction, using bounded true quotients. The estimated $p_i$ remain above $\rho/2$. In (11.5) the numerator error is $O(\epsilon/\rho)$ and the relative denominator error is $O(\epsilon/\rho^2)$. The exact quotient has modulus at most one. Taking square roots for $q$ gives the conservative bound
$$
\|\widehat P-P\|_2+\|\widehat q-q\|_2\le C m\epsilon/\rho^2=:\delta. \tag{24.2}
$$
Increasing $C_5$ makes $\delta$ smaller than any fixed inverse polynomial in $m$ required below.

**An integral coordinate system.** Write $D=\operatorname{diag}(\sqrt{x_i})$, $A=B_I^T$ on the core, and $\Gamma=B M_0^2$. Let $a$ denote the edge drops from the assignment that sets $s$ to one and all other vertices to zero. The unit-voltage affine space of drops is $a+\operatorname{im}A$. The augmented matrix $[A\ a]$ is a column submatrix of the transposed incidence matrix. All its square minors lie in $\{0,1,-1\}$. To see this, expand on a row with zero or one nonzero entry, or observe that if every row has two entries their sum is zero across columns.

For any row basis $J$ of $A$, set
$$
U=A A_J^{-1},\quad z=a-Ua_J,\quad W=D U D_J^{-1}.
$$
Here $D_J$ is the principal diagonal restriction. Cramer's rule gives $U_{ij}\in\{0,1,-1\}$, and $z_i$ has the same property by the bordered minor with rows $J,i$ and columns $[A\ a]$, divided by $\det A_J$, with $z_J=0$. The empty basis uses the empty product conventions. Since $P$ projects onto $\operatorname{im}(DA)=\operatorname{im}W$ and $W_J=I$,
$$
P_{JJ}=(W^TW)^{-1},\qquad W=P_{:J}P_{JJ}^{-1},\qquad
w:=q-Wq_J=D z/\sqrt{G(x)}. \tag{24.3}
$$
The last equality uses $d-Ud_J=z$. In particular
$$
W_{ij}=U_{ij}\sqrt{x_i/x_j},\qquad w_i=z_i\sqrt{x_i/G(x)}.
$$
The coordinates of $J$ index the columns in these identities.

**Finding the basis from noisy data.** Every nonempty independent row set $S$ extends to a basis $J$. Since $\|W\|_2\le m\sqrt\Gamma$, the least eigenvalue of $P_{SS}$ is at least $\lambda=1/(m^2\Gamma)$ by (24.3) and principal restriction. Every dependent set gives singular $P_{SS}$, since the rank of the restricted projection Gram matrix is the row rank of $(DA)_S$. Greedily scan rows, accepting an enlarged set when $\widehat P_{SS}-(\lambda/2)I$ is positive definite. For $\delta<\lambda/4$ this chooses a true basis, even though $P$ itself need not have been rounded to a projector. The computation may use a fixed rational upper bound on $\Gamma$. If no row is accepted, the core has no interior vertices.

Use this $J$ in (24.3) with the estimated quantities. The inverse norm is at most $2/\lambda$, and the inverse difference is at most $2\delta/\lambda^2$ by the resolvent identity. Consequently
$$
\|\widehat W-W\|_2+\|\widehat w-w\|_2\le C\delta/\lambda^2.
$$
Nonzero entries of $W$ have magnitude at least $1/\sqrt\Gamma$ and those of $w$ at least $1/\sqrt{m\Gamma}$, using $G(x)\le m\max_i x_i$. Threshold at half these margins and take signs to recover $U,z$ exactly. The available target-independent physical response is therefore
$$
G(y)=\min_{v\in\mathbb R^{|J|}}\sum_{i\ \mathrm{relevant}} y_i(z_i+(Uv)_i)^2,\qquad y>0. \tag{24.4}
$$
This follows from the parametrization $v=d_J$ of unit-voltage feasible drops. Edge orientation choices do not affect its value.

**Self-calibration.** Form a graph on the core labels connecting each $i\notin J$ to the $j\in J$ for which $U_{ij}\ne0$. Every component contains an anchor with $z_i\ne0$. Otherwise setting the component's basis coordinates to zero would make all its drops zero in (24.4), independently of the other components. Positivity would give zero drops there at the minimum, contrary to activation. This also handles isolated labels. An anchor gives $x_i/G(x)=w_i^2$. A link gives $x_i/x_j=W_{ij}^2$. Propagate the estimated ratios from one anchor along a spanning tree in each component. Along at most $m$ factors the absolute logarithmic errors add. The nonzero margins and (24.2) bound the result by $C m\sqrt{m\Gamma}\delta/\lambda^2$. Finally multiply by the measured $f(r)$ and divide coordinatewise by $r_i$ to obtain $c_i^0/G_0$. Formula (24.4), monotonicity and homogeneity give (24.1) with no target-dependent condition number.

All strict margins above can be halved to accommodate rounding. More explicitly, round each input to $b+O(1)$ fractional bits and compute $A_S,B_S$ and singleton $p_i$ by rational arithmetic. Compute square roots of positive $p_i$ by bisection to absolute error $2^{-b-O(1)}$. The resulting error in (11.5) is absorbed in (24.2) by $p_i\ge\rho$, as are the errors in $q$. Use rational values thereafter. The positivity tests and inverses use polynomially many determinants of rational matrices of dimension at most $m$ with polynomial bit lengths. Clearing denominators and the determinant expansion bound the bit lengths of all minors by a polynomial. Fraction-free elimination, direct minors for inverse entries, and at most $m$ products of squared ratios thus suffice in polynomial bit time. Thresholds involving square roots can be compared by squaring. Evaluation in (24.4) uses a positive definite rational system since $U_J=I$. Invalid computations outside the promised event may return failure, including failed denominator, positivity or anchor checks. QED.

A multiplicative control error bounded by $|\log(r'_i/r_i)|\le\xi$ independently at each setting adds at most $M_0(e^\xi-1)$ to the normalized error by monotonicity and homogeneity. This can be added to $\epsilon$ in the preceding theorem. The commanded settings have fixed slack so that sufficiently small errors keep the realized controls within the box. This statement allows even different errors on different readings. It does not infer the particular applied control errors.

#### Corollary 24.2. A deterministic inverse bound on the response family

Suppose two admissible instances have $\|f_A-f_B\|_{\infty,Q_m(M_0)}\le u\le2^{-C_7m}$. Then their physical response classes and relevant sets coincide, and
$$
\max_{i\ \mathrm{relevant}}
\left|\log\frac{c^0_{A,i}/G_{A,0}}{c^0_{B,i}/G_{B,0}}\right|
\le 2^{C_8m}u. \tag{24.5}
$$
Proof. In the activation step increase $D_1$ to make each failure probability less than $1/4$. A single rounded design then activates both cores with the required margins. Present the exact readings of $A$ to the same real-arithmetic decoder on that design. They are exact for $A$ and within $u$ for $B$. The decoder's common output has both guarantees. The design may depend on this pair in the proof, while the bound is uniform. QED.

### 25. Unknown hardware, simultaneous recovery and lower bounds

#### Theorem 25.1. Linear setting complexity of simultaneous stable recovery

Keep the contract of Section 24. For every $m$ there is one nonadaptive design of $O(m)$ settings such that for all networks and all errors bounded by $\epsilon\le2^{-C_9m}$, the exact physical response class, the relevant labels and the estimates in (24.1) and (24.5) are recovered with absolute log-ratio errors at most $2^{C_{10}m}\epsilon$ where applicable. This is an information bound. The decoder here may use unrestricted computation.

For fixed $B>1$, set $\epsilon=2^{-b}$. For any fixed $A>0$ and $b\ge C_A m$ with $C_A$ sufficiently large, attaining simultaneous log error at most $2^{A m-b}$ requires $\Omega(m)$ distinct settings, even with adaptive randomized queries and fixed positive worst-case success probability. In particular with $A=C_{10}$, the order is $\Theta(m)$. The lower bound already holds for simple graphs of known wiring and known $G_0$. It concerns accurate replay, not identification of just the discrete physical class.

Proof. Choose the universal design of Lemma 23.3. Fit any candidate minimizing maximum discrepancy on these settings. The candidate set is compact after common rescaling into $[1,B]^m$ and finite union over wiring. Its normalized predictions differ from truth by at most $2\epsilon$ at the design. Equation (23.3) gives a uniform training-box error at most $2^{C_4m+1}\epsilon$. Apply Corollary 24.2 and then monotonicity and homogeneity to arbitrary positive targets. This also proves the claim in the absence of noise. A sufficiently fine finite hardware net and an extra constant in the discrepancy suffice when $\epsilon>0$, since a log-coordinate hardware perturbation of size $v$ changes normalized responses on the box by at most $M_0(e^{2v}-1)$.

For the converse put $h=\lfloor m/4\rfloor$ and take $2h$ parallel length-two paths and fixed dangling padding. In each path put conductance $p_j$ on both edges, with consecutive path pairs having $p_{2i-1}=p_*+u_i$ and $p_{2i}=p_*-u_i$, where $p_*=(1+B)/2$ and $|u_i|\le(B-1)/4$. Thus $S=\sum p_j=2hp_*$ and $G_0=S/2$ are fixed. At a target multiplying path $j$ by $t=\sqrt{2h+1}$ and the others by $1/t$,
$$
f_j=\frac{S+2h p_j}{t S}.
$$
The derivative of $\log f_j$ in $p_j$ with $S$ fixed is $1/(p_*+p_j)\ge1/(2B)$. On each independent $u_i$ coordinate take a grid of step $6B\,2^{A m-b}$. Distinct grid vectors are separated in some target log response by at least $3\cdot2^{A m-b}$. The log cardinality of the packing is $\Omega(h b)$ when $b\ge C_A m$. A successful estimate uniquely specifies the grid vector. The quantized oracle and seed-averaging argument of Theorem 23.2 now give $k\ge\Omega(h b)/(b+O(1))=\Omega(m)$. QED.

#### Theorem 25.2. Conditioning is exponentially costly even with known wiring

Let $B>1$ and $d=\lfloor(m-1)/4\rfloor\ge1$, $q_0=((M_0-1)/(M_0+1))^2$. Measure simultaneous prediction error by
$$
L(\widehat f,f)=\min\big\{1,\sup_{r>0}|\widehat f(r)/f(r)-1|\big\}.
$$
Let $R_{m,\epsilon}$ be the minimax expected loss for bounded normalized errors with unlimited queries. Let $R_{m,N}$ use $N\ge1$ independent Gaussian readings of variance $\sigma^2$ at possibly adaptive settings. Then
$$
c\min\{1,q_0^{-d}\epsilon\}
\le R_{m,\epsilon}\le \min\{1,2^{C m}\epsilon\},
\qquad
c\min\{1,q_0^{-d}\sigma/\sqrt N\}
\le R_{m,N}\le \min\{1,2^{C m}\sigma/\sqrt N\}. \tag{25.1}
$$
Here $\sigma>0$ is fixed and the upper constant may depend on it. The lower bounds hold for known simple wiring and common supplied $G_0$, and need just a single target of contrast parameter $4d+1$. The two exponential constants in (25.1) are not asserted equal.

Proof. Theorem 25.1 supplies the bounded-error upper bound, since for small log errors absolute relative error is at most twice the log error and outside the threshold the loss is at most one. The minimum-discrepancy decoder need not know the actual error. Use any fixed good design of $k=O(m)$ settings. For $N\ge 2k$ repeat each setting $\lfloor N/k\rfloor$ times and average. The expectation of the maximum absolute averaged noise is at most the root mean squared Euclidean norm, at most $\sqrt 2 k\sigma/\sqrt N$. Apply the preceding pointwise inequality to the realized errors and absorb the polynomial factor into $2^{C m}$. For $N<2k$ use the trivial bound one and increase $C$. A measurable minimizer exists by compactness and continuity, for example by taking the first minimizing wiring and successively minimizing coordinates on its compact minimizer set.

For the lower bound wrap one seed edge of conductance $1$ or $1+v$ in $d$ layers of the unit-arm bridge (5.1). Use identical dangling padding and $0 < v\le v_*=\min(1,B-1)$. Every wrapped baseline has $G_0=1$. Everywhere in the training box the two seed log conductances differ by $\log(1+v)$, independent of the multiplier on that edge. Lemma 12.1 therefore bounds the uniform normalized gap by $M_0 q_0^d v$. At the crossed setting with amplitude $M_1=4d+1$ and unchanged seed, the bridge sends $(x-1)/(x+1)$ to $q_1(x-1)/(x+1)$ with $q_1=((M_1-1)/(M_1+1))^2$, by (5.1). Thus the target responses are one and
$$
1+\frac{2q_1^d v}{2+(1-q_1^d)v}.
$$
Their gap is at least $2v/9$, since $q_1^d>1/3$ as in Proposition 12.3, and both responses are at most two. The sum of the two clipped relative losses at any common estimate is at least half the gap, by the triangle inequality when neither loss clips, and trivially otherwise.

Take $v=\min(v_*,2\epsilon/(M_0 q_0^d))$ for positive bounded noise. The midpoint of the entire training functions is legal in both models. For Gaussian readings take $v=\min(v_*,\sigma/(2M_0 q_0^d\sqrt N))$. The adaptive KL bound of (12.5) with this uniform gap is at most $1/8$, so total variation is at most $1/4$. Integrate the pointwise two-loss inequality against the common part of the transcript laws. These bounds prove (25.1). QED.

For a computational version at fixed confidence, Theorem 24.1 can be run on averaged data at $1+m^2+m$ settings. Given $0<\eta<1$, $k=1+m^2+m$ and $s$ repeats per setting, the maximum averaged error is at most $\sigma\sqrt{2\log(2k/\eta)/s}$ with probability at least $1-\eta$. Substitution for $\epsilon$ gives the theorem's recovery guarantees with probability at least $1-\eta-2^{-m}$ when below threshold. Increasing the activation constant reduces the design failure probability to $2^{-D m}$ for any fixed $D$ with a corresponding change of constants. The unrestricted decoder in (25.1) and this polynomial-time fixed-confidence guarantee serve different purposes.

#### Proposition 25.3. Uncapped expected loss on the entire positive orthant

With at least four labels and unknown wiring, any finite Gaussian budget of positive variance has minimax expected uncapped simultaneous relative loss exactly one, even for supplied unit baselines and $G_0$. In fact this holds also for the supremum of expected pointwise relative losses over targets after a target-independent experiment.

Proof. Take the two unit four-edge graphs of Proposition 17.4 with common dangling padding. At $(t,t,t^{-1},t^{-1})$ the ratio $f_B/f_A$ tends to zero as $t\to\infty$. Their finite transcript laws, including any random seed, are mutually absolutely continuous because each conditional Gaussian density is strictly positive under either graph. Under $B$, any procedure with finite uniform expected pointwise relative error has $\mathbb E_B |\widehat f|/f_A\to0$ along these targets. Therefore $\widehat f/f_A\to0$ in $B$-probability and hence in $A$-probability by absolute continuity of the fixed transcript laws. The liminf of expected relative loss under $A$ is at least one, by restricting to the event $|\widehat f/f_A|\le\eta$ and sending $\eta\downarrow0$. The zero estimate attains one for both objectives. QED.

Thus the full positive domain permits a simultaneous high-confidence accuracy statement even when the expected uncapped relative loss degenerates. A bounded target box also permits ordinary expected relative error control by clipping predictions to its known range as in Theorem 17.2.

### 26. One accessible port with independently tunable terminations

#### 26.1. Observation and exact embedding

Consider the reciprocal one-accessible-port problem in [V1, §§II–III] with $m\ge1$ hidden ports throughout §§26–29. At one frequency a complex symmetric contraction and the observed complex reflection are

$$S=\begin{pmatrix}s&b^T\\ b&A\end{pmatrix},\qquad
 f_S(z)=s+b^T Z(I-AZ)^{-1}b,\qquad Z=\operatorname{diag}(z_1,\ldots,z_m).$$

All loads are strictly inside the unit disk. Transposes are bilinear. A read returns a single complex number. The control set here is the full product of disks $|z_i|\le R$, $0 < R<1$. Section 27 treats three fixed choices instead. Declare an edge wherever an off-diagonal entry of $S$ is nonzero. The recoverable object consists of the labels in the component of port 0 and its principal block up to conjugation by a diagonal sign matrix fixing 0. The complementary block is unobservable. The loss on a common label set is the least entrywise maximum error over signs. Give a label-set error loss 2 and restrict block estimates to contractions. Block decoupling and commutation with $Z$ prove these ambiguities unavoidable.

For the original resistor model use the signed vector $q=C^{1/2}d/\sqrt{G_0}$ and projector $P$ of §2, allowing zeros. Then

$$s=0,\quad b=q,\quad A=I-qq^T-2P,\quad z_i=(r_i-1)/(r_i+1),\quad
 f_S=(g-1)/(g+1),\qquad g=G(c^0\odot r)/G_0.$$

Indeed $S$ is a symmetric orthogonal matrix by $Pq=0$. For the minimizing vector $e\in q+\operatorname{im}P$ and $j=\operatorname{diag}(r)e$, stationarity gives $Pj=0$, $q^T j=e^T j=g$. Put $x=(j+e)/(1+g)$ and $y=(j-e)/(1+g)=Zx$. Resolving along $q$, $\operatorname{im}P$ and their orthogonal complement gives $x=q+Ay$ and $q^T y=(g-1)/(g+1)$. This embeds the scalar experiment exactly. For bounded positive contrast both scalar changes of coordinates are bi-Lipschitz on their ranges. The general complex problem allows more systems and controls. Its matrix lower bounds below are for that larger class.

#### 26.2. Sharp count for continuous loads

**Theorem 26.1.** In the full disk model the minimum worst-case budget for exact recovery with probability one for each fixed device is

$$p=1+2m+\binom m2=(m+1)(m+2)/2.$$

The upper bound uses one random base and adaptive pair settings. The lower bound admits arbitrary measurable adaptive strategies with private randomness. In particular the same count applies to learning the full reflection function in this class.

Write $v=(I-AZ)^{-1}b$ and $K=(I-AZ)^{-1}A=K^T$. At an interior base the resolvent identity gives

$$f_S(z+t)=f_S(z)+v^T T(I-KT)^{-1}v,\qquad T=\operatorname{diag}(t). \tag{26.1}$$

Indeed the new internal vector solves $v'=v+KTv'$, and the change in reflection is $v^TTv'$. On $|z_i|\le r=R/4$ we have $\|K\|,\|v\|\le L=(1-r)^{-1}$. A coordinate $v_i$ is identically zero exactly off the root component. To prove sufficiency of connectivity, follow a shortest path from 0 to $i$. The coefficient in the Neumann series of the product of the intermediate variables equals the product of path couplings. Any other nonzero walk contributing to that monomial would have to be a shortest path with the same vertices. Their distances from 0 prescribe their order. Thus at independent uniform phases $z_i=r e^{\mathrm i\theta_i}$ all reachable coordinates are simultaneously nonzero almost surely, by polynomial zero-set exclusion in each variable.

Read the base and the two increments $t_i=\pm d$, $d=R/8$, separately for every label. The two changes $\pm d v_i^2/(1\mp dK_{ii})$ detect reachability and recover $v_i^2,K_{ii}$ there. Choose either square root per label. For a pair $i,j$, write $u=v_i,w=v_j,h=K_{ij}$ in these signs. With $a=t_i/(1-t_iK_{ii})$, $c=t_j/(1-t_jK_{jj})$, the change is

$$D(h)=\frac{a u^2+c w^2+2acuw h}{1-ac h^2}.\tag{26.2}$$

Take $\delta=R/1000$, $H=\delta\min(|u|,|w|)$, $a=H/u$, $c=H/w$, and use $t_i=a/(1+aK_{ii})$, $t_j=c/(1+cK_{jj})$. These are admissible. Each pair needs just this one further reading. In fact on $|h|,|k|\le L$,

$$D(h)-D(k)=
\frac{ac(h-k)[2uw(1+ac hk)+(a u^2+c w^2)(h+k)]}
{(1-ac h^2)(1-ac k^2)} .$$

Since $|a u^2+c w^2|\le 2\delta |uw|$, the modulus is at least $H^2 |h-k|$. Finally on the reachable set invert the rebase by

$$A=(I+KZ)^{-1}K,\qquad b=(I+KZ)^{-1}v,\qquad s=f_S(z)-b^T Z v.$$

These operations are equivariant under the chosen signs. Hence equal functions have the same recoverable block. One may take a common generic base for the two devices.

For the converse take a smooth density on a small open ball of strictly contractive complex symmetric matrices with all $b_i\ne0$. This is a complex $p$-dimensional parameter with finite sign orbits. Conditional on a random seed the first read is holomorphic. The following disintegration argument permits even discontinuous choices of subsequent loads. Before any read, and conditionally after $k$ reads for almost every history, the law is a countable mixture of laws absolutely continuous in complex manifold charts of dimension at least $p-k$. To induct, fix the history. On each connected chart the next read is now one holomorphic function. A constant reading leaves that component unchanged. Otherwise its critical set has chart volume zero, since at least one partial derivative is nontrivial. On a countable cover of its regular set take the read as the first complex coordinate by the implicit function theorem. Restrict to disjoint measurable pieces of that cover. Fubini disintegrates each piece into densities on the remaining coordinates. The conditional laws combine with their conditional mixture weights. This use of charts can be made jointly measurable by carrying the selected read equations and their nonsingular coordinate minors as labels, refining into rational coordinate boxes where the local implicit solution is unique (or equivalently using local inverse charts in the coefficients of the fixed read equations as additional parameters). There are finitely many minors and a countable base. Critical sets on nonconstant charts contribute zero conditional mass. Constant pieces can also be retained by observing that the conditional atom at their value has zero contribution from a nonconstant chart. This proves the induction. With fewer than $p$ reads no finite orbit has positive conditional mass. Averaging over seeds and inputs excludes pointwise almost-sure success, even pointwise positive success on the whole ball. Early stopping can be padded. QED.

The single-accessible-port count in [V1, §III-A] is $1+2m+m(m-1)$ with fixed loads in the ideal regime. The gain in Theorem 26.1 uses continuously adjustable, pair-dependent loads. It does not lower the number of states needed at each individual port in a fixed three-state experiment.

#### 26.3. The inverse condition number is governed by two traversals of a path

For each reachable hidden port let $p_i$ be the largest product of the moduli of couplings on a simple path from 0 to it. Let $\pi=\min_i p_i$, with empty minimum 1. In particular, reachability by paths of length at most $D$ and couplings at least $\tau$ gives $\pi\ge\tau^D$. This condition permits smaller entries, arbitrary phases and cancellation. For a known $0<\gamma\le1$ restrict attention to $\pi\ge\gamma$.

**Theorem 26.2.** Fix $R$ and $0<\alpha<1/4$. Constants $C>1$ below can depend on them. With at most $p$ settings, entrywise complex reading errors of modulus at most $\eta$, and probability at least $1-\alpha$ over the design, the loss is at most

$$\min(2,C^m\eta/\gamma^2). \tag{26.3}$$

The event works simultaneously for all such errors for a fixed device, even if errors depend on the loads. Alternatively, a deterministic nonadaptive three-state grid with arbitrary fixed distinct loads per port of moduli at most $R$ and mutual separation at least $\rho>0$ achieves the bound with $C=C(R,\rho)$. This latter design uses $3^m$ readings. For independent Gaussian errors with variance $\sigma^2$ per real component, the deterministic grid gives worst expected loss at most $\min(2,C^m \sigma/(\gamma^2\sqrt N))$ for $N\ge 3^m$. For $N\ge p$ the $p$-setting scheme gives the analogous fixed-confidence bound.

Conversely, for $1\le D\le m$ and $0<\tau\le1/8$, on the class with the above length and coupling promise the worst expected loss is at least

$$c^m\min(1,\eta/\tau^{2D})\qquad\text{or}\qquad
 c^m\min(1,\sigma/(\sqrt N\,\tau^{2D})) \tag{26.4}$$

respectively, for a constant $0 < c<1$ and arbitrary adaptive strategies, with unlimited settings in the first case. The same orders hold as lower bounds for fixed-confidence radii with $\alpha<1/4$. Thus at fixed $m,D$ the exponent $2D$ is sharp. Constants in dimension are not matched. On connected chains take $D=m$. On setting $D=m$ and $\tau=\gamma^{1/m}$ this also gives a matching dependence on the product promise for $0<\gamma\le8^{-m}$.

**A simultaneous lower bound at a single rebasing.** For independent uniform phases on the radius-$r$ torus let $\mathcal L(g)=\mathbb E\log|g(z)|$. All nonzero rational functions used below have denominators bounded away from zero on the closed polydisk. Logarithmic integrability of their numerators follows by iterating the univariate formula $\int\log|a+b e^{\mathrm i\theta}|\,d\theta/(2\pi)=\log\max(|a|,|b|)$ for multiaffine polynomials, or by factoring for higher degrees. In particular $\mathcal L(g)\ge\log|g(0)|$ by subharmonicity.

For $i\ne j$ the variation of $v_i$ in $z_j=w$ has form $a+b'w/(1-c'w)$ with the other variables fixed, $|c'|\le L$. Its log mean is $\log\max(|a|,r|b'-ac'|)$. Its derivative has log mean $\log|b'|$ because $rL<1$. Since $r|b'|\le(1+rL)\max(|a|,r|b'-ac'|)$ and $\partial_j v_i=K_{ij}v_j$,

$$\mathcal L(v_i)\ge\log(r/(1+rL))+\log |A_{ij}|+\mathcal L(v_j).$$

Iterate along a maximizing path, starting with $\mathcal L(v_j)\ge\log|b_j|$ at the first vertex. This avoids any shortest-path or no-cancellation requirement on that path. It yields $\mathcal L(v_i)\ge\log\gamma-O_R(m)$. The denominator $\det(I-AZ)$ has log mean zero by the zero-free identity and value one at zero. By Cramer's rule the numerator is multiaffine. At least one coefficient, scaled by $r$ to its total degree, therefore has modulus at least $\gamma/C_0^m$ since there are at most $2^m$ of them.

For complex $a,b'$ the mean of $|a+b'e^{\mathrm i\theta}|^{-1/2}$ is at most a universal constant times $\max(|a|,|b'|)^{-1/2}$. Divide by the larger coefficient. If the remaining modulus is below $1/2$ use the triangle inequality, otherwise use the integrable bound by a constant times $|\sin(\theta/2)|^{-1/2}$ after rotation. Iteration along the selected monomial as in Lemma 23.1 and $|\det(I-AZ)|\le(1+r)^m$ give $\mathbb E |v_i|^{-1/2}\le C_1^m/\sqrt\gamma$. By Markov's inequality and a union bound, with probability at least $1-\alpha$ every reachable coordinate has modulus at least $\lambda=\gamma/C_2^m$. Choose $C_2$ sufficiently large, using $m\le2^m$. Unreachable coordinates vanish identically.

**A stable inverse using the same count.** It suffices to treat $\eta\le c_R\lambda^2/m$ for a sufficiently small constant, enlarging $C$ for the complementary trivial bound. Constants in the estimates below depend only on $R$. The difference of the two measured single increments divided by $2d$ estimates $v_i^2/(1-d^2 K_{ii}^2)$ within $\eta/d$. A threshold $\lambda^2/2$ separates the components. On them the ratio of the sum of the increments to $d$ times their difference estimates $K_{ii}$ with error $O(\eta/|v_i|^2)$. Back-substitution estimates $v_i^2$ within $O(\eta)$, and choosing the closer true sign gives $|\widehat v_i-v_i|\le O(\eta/|v_i|)$ by the product of the two root differences. In a tie choose either sign. All such choices are legitimate in the quotient.

Use hats on all design variables in (26.2), including $\widehat H$, and realize the physical increments using the estimated diagonals. For clarity the coefficients actually induced by these increments satisfy

$$a_{\rm true}=\widehat a/[1+\widehat a(\widehat K_{ii}-K_{ii})],\qquad
 c_{\rm true}=\widehat c/[1+\widehat c(\widehat K_{jj}-K_{jj})].$$

Thus $|a_{\rm true}-\widehat a|\le O(|\widehat a|^2\eta/|u|^2)$ and likewise for $c$. At the true $h$ the predicted change using hats differs from the actual change by $O(\eta)$ uniformly. To verify this, the two single terms in the numerator each cost $O(\eta)$ by the squared-amplitude bound. The mixed term costs $O(\widehat H^2\eta(|u|^{-2}+|w|^{-2}))=O(\eta)$ by relative errors. The denominator change is bounded by $O(|\widehat a\widehat c|\eta(|u|^{-2}+|w|^{-2}))$. Its effect is multiplied by a numerator of size $O(\widehat H(|u|+|w|))$, and $|\widehat a\widehat c|\widehat H(|u|+|w|)=O(\widehat H^2)$ since $\widehat H\le O(\min(|u|,|w|))$. Denominators are bounded away from zero. Minimizing absolute residual over $|h|\le L$ therefore gives error $O(\eta/\widehat H^2)$ by the lower Lipschitz estimate in §26.2, which uses only the designed relation and is valid for the hats. Each recovered entry has error $O(\eta/\lambda^2)$ or smaller. The inverse rebase has bounded operator norms since $(I+KZ)^{-1}=I-AZ$ and the matrix perturbation in operator norm is $O(m\eta/\lambda^2)$. The same order controls the recovered block by the inverse difference identity and $\|v\|\le L$. Projecting to a closest symmetric contraction in maximum norm at most doubles this bound. This proves (26.3). On invalid data the procedure may always return a fixed admissible output. Gaussian averaging in $p$ groups of $\lfloor N/p\rfloor$ observations and conditional Gaussian tails at each adaptively chosen setting prove the confidence version, allocating half the failure budget to the design.

**Deterministic alternative.** A difference of two responses has a numerator of degree at most two in each coordinate over the product of the two determinants. This follows by the bordered determinant formula for $f$ with block rows $(s,-b^TZ)$ and $(b,I-AZ)$. Each determinant on the closed radius-$R$ polydisk has modulus between $(1-R)^m$ and $(1+R)^m$. Three-point tensor interpolation on the numerator bounds the disk supremum of a difference by $C_3^m$ times its grid supremum, since each Lagrange factor is at most $4/\rho^2$. Fit a minimax candidate in the promised class on the grid. The class is compact, being a finite union over root sets with zero cross-block and finitely many closed path tests. A measurable minimizer can be selected by successive coordinate minima on the compact minimizing set, or by the measurable maximum theorem. The true and fitted functions are within $2 C_3^m\eta$ throughout the disk. Choose a common good random base for the two devices, possible by the union bound. Feed the exact data of one through the stable algorithm for both, using the disk discrepancy as noise allowance. The resulting common estimate and the triangle inequality prove the deterministic bound. The loss of 2 across distinct label sets is compatible with that inequality. With Gaussian readings, the expected maximum error of the grid averages is $O(\sigma\sqrt{(1+m)3^m/N})$ by integration of the Gaussian union bound. This proves the stated expected loss.

**Path lower bound.** Use a chain $0,\ldots,D$ of real couplings $\tau$, padding by isolated labels, all diagonals zero except the last, which is either 0 or $h\in(0,1/4]$. Row and column sums ensure contraction. The reflection difference at any allowed load is $h(z_D v_D)^2/(1-h z_D K_{DD})$ using the zero-diagonal device as reference, by rank-one inversion. Here $\|A\|\le 2\tau$, so the denominator has modulus at least $2/3$. In $v_D$ the Neumann terms vanish through degree $D-2$, and the remainder has modulus at most $\tau(2\tau)^{D-1}/(1-2\tau)$. Thus the entire response gap is at most $C_4^m h\tau^{2D}$. The diagonal gap $h$ survives every sign choice. For bounded errors take $h=\min(1/4,2\eta/(C_4^m\tau^{2D}))$ and return common midpoints. For Gaussian readings take $h=\min(1/4,\sigma/(2\sqrt N C_4^m\tau^{2D}))$. The adaptive KL divergence is then at most $1/8$. The two-point triangle and testing bounds give (26.4), including a failure probability at least $3/8$ at radius $h/3$ for one hypothesis. QED.

A nonzero direct coupling is unnecessary. In contrast, if the quantitative promise is dropped, letting $\tau$ tend to zero at fixed nonzero noise precludes uniform recovery of the internal block. The exterior prediction results in §§14–22 have a different loss. Principal-minor inversion [V3] and fixed-support transfer identifiability [V4] concern other observation maps. The local Fisher design in [V2] motivates asking how many adaptive readings buy a prescribed accuracy. The bounds here concern worst-case global stability in the single-port diagonal experiment and leave the optimal dimension-dependent constants open.

### 27. Exact recovery with three fixed loads, including vanishing direct couplings

This section uses a single coherent, scalar measurement port. Let $S=S^T$ be an unknown complex contraction indexed by $0,1,\ldots,m$. Port $0$ is measured. Each other port $i$ has three prescribed, distinct, known reflection coefficients in the open unit disk. Only individual terminations are used. A setting $x$ returns the complex number
$$
 f_S(x)=S_{00}+S_{0H}X(I-S_{HH}X)^{-1}S_{H0},\qquad
 H=\{1,\ldots,m\},\quad X=\operatorname{diag}(x_i).
$$
Here transpose does not conjugate. The support graph has an undirected edge between distinct indices $i,k$ when $S_{ik}\ne0$. Write $R$ for the component of $0$. Simultaneous row and column sign changes, with the sign at $0$ fixed, preserve the readings. Disconnected blocks make no contribution.

**Theorem (three-state recovery).** There is a deterministic adaptive algorithm that uses at most
$$
 1+2m+2\binom{m}{2}
$$
exact scalar readings, all on the specified three-state product set. It finds $R$ and recovers $S_{RR}$ up to those signs. In particular it determines the external response at all strictly passive diagonal terminations. Two devices agree on the product set if and only if their rooted blocks agree, with the same labels, up to signs. This matches the configuration allowance stated for one accessible port in [V1, Sec. III-A] while giving a worst-case guarantee even for a chain of arbitrarily many initially invisible couplings. The theorem concerns exact data. Its divisions are not claimed to be uniformly well conditioned.

**Change of reference load.** Choose a default $e_i$ among the three loads at each port, put $e_0=0$, $E=\operatorname{diag}(e_i)$ and $D=(I-E^*E)^{1/2}$. The equivalent matrix is
$$
 T=-E^*+DS(I-ES)^{-1}D .
$$
Indeed, if $b=Sa$ are the original outgoing waves, use new incident and outgoing waves $u,v$ satisfying
$$
 a=Eb+Du,\qquad v=Db-E^*u.
$$
This map from $(b,u)$ to $(a,v)$ is unitary, as checked separately at each port. It gives $v=Tu$, and $\|v\|\le\|u\|$ follows from $\|b\|\le\|a\|$. The identity $S(I-ES)^{-1}=(I-SE)^{-1}S$ gives $T=T^T$. At the root, $a_0=u_0$ and $v_0=b_0$. A termination $u_i=y_i v_i$ corresponds to $a_i=x_i b_i$ with
$$
 x_i=\frac{e_i+y_i}{1+\overline e_i y_i}.
$$
Thus the three transformed loads are zero and two distinct nonzero numbers of modulus less than one. The inverse change uses $-E$, since $u=-Ev+Da$ and $b=Dv+E^*a$. Both changes preserve every block partition and commute with simultaneous diagonal signs. The rooted components therefore coincide and one may undo the change on the rooted block alone. In what follows we rename $T$ as $S$ and work with the transformed loads.

**Elimination identities.** Allow a known setting $x$ supported on some hidden indices and append $x_0=0$ to its diagonal matrix, now denoted by $X$. Set
$$
 Q(x)=S(I-XS)^{-1}.
$$
This symmetric matrix is well defined by strict passivity, and $Q_{00}(x)=f_S(x)$. Changing coordinate $i$ by $\delta$ gives
$$
 Q(x+\delta e^{(i)})=Q(x)+
 \frac{\delta}{1-\delta Q_{ii}(x)}Q_{:i}(x)Q_{i:}(x),
$$
where $e^{(i)}$ is the coordinate vector. The identity follows by rank-one inversion. The denominator cannot vanish, by the determinant ratio of the two invertible systems. In particular, varying an initially zero coordinate $i$ to its two nondefault loads $w$ gives increments
$$
 \frac{w Q_{0i}(x)^2}{1-w Q_{ii}(x)}.
$$
Either both increments vanish and $Q_{0i}=0$, or they determine $Q_{0i}^2$ and $Q_{ii}$ uniquely by fitting the affine function of $w$ obtained by dividing $w$ by its increment. A single zero increment suffices for the first decision.

For a support contained in $C$, one also has
$$
 Q_{ik}(x)=S_{ik}+S_{iC}X_C(I-S_{CC}X_C)^{-1}S_{Ck}.
$$
Consequently all eliminations on a known block can be computed locally. If $i$ is outside that block but its row on $C$ is known, the correction to $S_{ik}$ is known for every $k$ in the block.

**Discovery.** Measure the all-default reading, which is $S_{00}$. Maintain a recovered rooted block $B$ in an ordered list starting with $0$. Process its indices in insertion order. At the start of processing $p\in B$, each as yet undiscovered index $j$ has zero coupling to every previously processed index. The root counts as the first index to process. Each added vertex has a parent that was processed when it was added.

For $p=0$, test each undiscovered $j$ by varying $j$ at the all-default setting. For $p\ne0$, take the path from $0$ to $p$ along the parent links and load all its nonroot vertices to any nondefault state. No chord joins nonconsecutive path vertices, since that would have discovered a descendant earlier. At this setting
$$
 Q_{0j}(x)=\lambda S_{pj}
$$
with a known $\lambda\ne0$. To see this, activate the vertices in path order. The first vertex couples directly to the root. Each next vertex is uncoupled to the root and all earlier vertices except its predecessor before that predecessor is loaded. The rank-one identity therefore makes its root coupling a product of nonzero factors. Just before loading $p$, the root coupling of $p$ is nonzero, $Q_{pj}=S_{pj}$ and $Q_{0j}=0$. The last update proves the formula. For $p=0$ the formula holds with $\lambda=1$.

Use the two-load test on $j$, computing the reference reading from the recovered block. A null result records $S_{pj}=0$. Otherwise choose one square root of $Q_{0j}^2$ and hence fix $S_{pj}$ up to the free sign of $j$. All entries of the row of $j$ on the path are now known. Subtracting the known elimination correction from $Q_{jj}(x)$ gives $S_{jj}$. Complete the row to the already recovered $B$ by the procedure below, append $j$ to $B$ with parent $p$, and omit $j$ from future discovery tests. The other tests at $p$ are unaffected because the newly appended vertices remain at zero in the discovery settings. When the list is exhausted, every remaining vertex has zero coupling to $B$. Since all additions used a nonzero edge to $B$, the list is exactly $R$.

**Completing one row.** Let $C\subseteq B$ consist of the indices with known $S_{ji}$, including the root and the discovery path. Initially take the discovery setting, supported on $C$ with $a=Q_{0j}(x)\ne0$. Keep these two invariants as $C$ grows. We know $a$ with its chosen sign, $Q_{jj}$, and $Q_{BB}$ from the preceding formulas.

If $B\setminus C$ is nonempty, choose a shortest path in the support graph of $Q_{BB}(x)$ from $0$ to that set. Such a path exists. Indeed $Q_{BB}=S_{BB}(I-X_B S_{BB})^{-1}$ is connected whenever $S_{BB}$ is, since the inverse formula $S_{BB}=Q_{BB}(I+X_BQ_{BB})^{-1}$ preserves any block partition. Every interior vertex of the chosen path lies in $C$. Switch each interior vertex in path order to one of its other two states. At every step the new $Q_{0j}$ is
$$
 a+\frac{\delta Q_{0i}Q_{ij}}{1-\delta Q_{ii}} .
$$
Its numerator after clearing the denominator is affine with nonzero constant $a$, so at least one choice keeps it nonzero. The choice is computable using the known entries. The path is chordless, so the same rank-one propagation as above makes the root coupling to the next vertex nonzero for either nontrivial switch. More explicitly, before switching an interior vertex, all previously switched vertices had zero entries to its successor in the matrix at the start of this path. Those updates leave the successor column unchanged. The present update creates a nonzero root entry in that column. Thus at the endpoint $k\in B\setminus C$ we have $b=Q_{0k}(x)\ne0$ and $a\ne0$. These preparatory choices cost no readings.

Only $h=Q_{jk}(x)$ is now needed. Load $j$ to one nondefault state $z$, put $v=z/(1-zQ_{jj})\ne0$, and load $k$ to each nondefault state in turn. Both $j$ and $k$ were initially at zero. The reference reading with $j$ alone added is $Q_{00}+va^2$, already known. Relative to it the two-load test at $k$ concerns the quantities
$$
 (b+vah)^2,\qquad Q_{kk}+vh^2 .
$$
If the increments vanish, $h=-b/(va)$. Otherwise the second recovered quantity gives $h^2$, and the first determines $h$ by subtraction of $b^2+v^2a^2h^2$ and division by $2bva\ne0$. Subtract the known correction to get $S_{jk}$, include $k$ in $C$, and keep the setting from before loading $j$ and $k$. This preserves the invariants. Iteration completes the row.

**Count and scope.** Each pair consisting of the root and a hidden vertex costs at most two readings. Each unordered hidden pair is used at most once, either in discovery or in row completion. Discovery records the corresponding entry, and row completion never remeasures a known entry. No unmeasured reference value requires an oracle call. This proves the count. With a fixed ordering and square-root convention, identical grid data give identical recovered blocks. The converse follows from sign invariance and decoupling, proving the assertion about external equivalence.

For example, a four-port tridiagonal contraction on the chain $0,1,2,3$ with zero diagonal and all three adjacent entries $1/4$ cannot be distinguished from one with $S_{33}=1/4$ by changing at most two loads from the matched setting. Both are strict contractions by the row and column sum bounds. With all three loads positive and less than one, the last diagonal change affects the response through the unique path, as follows by the rank-one identity or expansion in nonnegative walks. This illustrates why a uniform fixed-default two-change guarantee needs additional hypotheses. It does not contradict successful nondegenerate experiments.

### 28. An exponential advantage of feedback with a common three-state alphabet

**Corollary 28.1.** For any three distinct positive multipliers available at each labeled resistor (the triples may differ), at most $1+2m+m(m-1)$ exact, adaptive, normalized conductance readings identify the full multiplier response at every positive target. Neither an active baseline nor a supplied hardware vector is required. The reachable labels are exactly the edges on simple terminal paths.

Indeed §26.1 transforms each state into a strictly passive load by a known scalar map and turns each normalized reading into an exact reflection. Apply §27, evaluate the recovered reflection, and invert its Cayley transform. A label outside the root component cannot affect this function. Conversely, by §24 a relevant edge has nonzero voltage at some positive operating point, hence nonzero derivative by §2. For the reverse implication from reachability, $\partial_i f_S=v_i^2$ by (26.1), and the shortest-path proof gives a nonzero real rational function for a reachable label of a real device. It cannot vanish on every real open box. Thus it affects the response and must be relevant. QED.

**Theorem 28.2.** Suppose all labels have the same three distinct positive multipliers, for instance $\{1/2,1,3/2\}$. Even with the wiring restricted to simple networks on which every label is relevant, unit calibration, known $G_0$ and known vertex count, the worst-case nonadaptive exact identification cost with error probability at most $1/3$ is exponential in $m$. For at most $k$ batches, where a batch is fixed before any of its answers are seen, and hard total budget $Q$, a necessary condition for all sufficiently large $m$ is

$$ Q\ge \tfrac13 (1-6^{-4})^{-\lfloor d/(2k)\rfloor},\qquad d=\lfloor(m-4)/4\rfloor. \tag{28.1}$$

This applies also to continuous private randomization in selecting the lists of discrete settings. The same obstruction holds for strictly contractive reciprocal scattering matrices with connected support and a common three-state real load alphabet. In particular a polynomial reading budget requires $\Omega(m/\log m)$ batches. Enumerating all $3^m$ settings gives the matching exponential order for a single batch by §27. No tight upper tradeoff at intermediate batch counts is asserted.

**Proof.** Start with the two cycles and $d$ enclosing bridges of §5. Add $m-4-4d$ unit edges in series outside the construction to cover every size. These preserve simplicity and relevance and change both baseline responses in the same known way. Fix the padding labels, and uniformly permute the other $4+4d$ labels identically in both worlds. The seed type is an independent fair bit. The underlying functions for a given permutation differ even on the permitted grid. Keep the seed and padding at a common multiplier, assign that same multiplier to all arms except for the first arm of each bridge, and assign a different one to each first arm. Every factor in (5.3) is then positive and the seed difference is nonzero. The outer series map is strictly increasing.

For any fixed setting reveal the permuted slots layer by layer from the outside. Whenever at least 18 labels remain, some value occurs on at least a third of them. The chance that the next four are all that value is at least $6^{-4}$ by successive sampling without replacement. Such a layer has $h=0$ in (5.1), so the answer depends only on this layer and the previously exposed exterior. For $d=3$ without padding this already explains an exact failure at default 1 on 16 labels. Every query changing at most two labels leaves an entire layer at default, while a query changing one arm per layer distinguishes the two cycles.

For the general randomized bound let $l=\lfloor d/(2k)\rfloor$. In a simulated run fix the private seed. Select the current batch using only previously exposed slots, then reveal the next $l$ layers. For each listed setting that hits a monochromatic layer in this segment compute its true reading from the exposed prefix alone. If any setting misses, stop and count failure. Before a new segment, the unexposed permutation is still uniform because all preceding decisions and the event of reaching this batch are determined by the exposed prefix. At most half the layers are used, so the size condition holds for all large $d$. The conditional failure probability is at most the current batch length times $(1-6^{-4})^l$. Summation in expectation costs at most $Q(1-6^{-4})^l$. A strategy can always be truncated at the hard budget. For $l=0$ the claimed inequality follows simply from the need for a reading.

On success of the simulation the two actual transcripts coincide. An output common to the two seeds is correct for at most one. Thus the prior success probability is at most $1/2+Q(1-6^{-4})^l/2$, proving (28.1). This is a lower bound even for exact readout and computation without cost.

Finally let $S$ be the orthogonal representation from §26.1 and replace it by $\kappa S$, $0<\kappa<1$. The new reflection is $\kappa f_S(\kappa z)$. A common triple of distinct real loads in the open disk still induces three distinct common positive multipliers. Support stays connected by Corollary 28.1. The hidden seed and the distinguishing assignment therefore work for strict contractions, for which $I-\kappa S$ is also invertible. QED.

This separation is about a shared finite alphabet. With arbitrary real settings a single generic exact reading can already separate finitely many calibrated graph candidates. It would be incorrect to apply (28.1) to such designs. Conversely a lower bound for exact classification on the grid does not give an absolute error lower bound of constant size at fixed contrast. The deep distinguishing signals can be exponentially small. The fixed-alphabet requirement also distinguishes this separation from the target-aware noisy risk in §22.

### 29. Stable identification using only three states

Here we keep the discrete controls throughout the noisy experiment. The order of the observations can depend on past readings. No direct-coupling or lower path bound is needed for prediction.

**Theorem 29.1.** Fix $0<R<1$ and $\rho>0$. Each hidden port has any three known states in $|z|\le R$ separated pairwise by at least $\rho$. There is a deterministic adaptive procedure valid for every symmetric contraction in §26 using at most

$$
 Q_m=1+\sum_{n=0}^{m-1}\left( [1+2(m-n)](n+1)+3\binom{n+2}{2}+\binom{n+3}{2}\right)
$$

scalar readings, in at most $1+3m$ batches. From readings with maximum complex error $\eta$ it returns a symmetric contraction with

$$
 \sup_{|z_i|\le R}|f_{\widehat S}(z)-f_S(z)|\le C^m\eta. \tag{29.1}
$$

Here and below $C>1$ depends only on $R,\rho$. Neither the procedure nor its choices require $\eta$. If the true device has $\pi\ge\gamma$ and the final fit is restricted to this promised class, the rooted-block loss is at most

$$
 \min(2,C^m\eta/\gamma^2). \tag{29.2}
$$

With $N\ge Q_m$ and the Gaussian convention of §26, the corresponding expected bounds hold with $\eta$ replaced by $\sigma/\sqrt N$, enlarging $C$. Thus for fixed dimension and $1\le D\le m$ the weak-coupling exponent $2D$ in (26.4) is attained with a polynomial number of settings on the prescribed alphabet. We do not assert that the cubic setting allowance is minimal. The procedure uses unrestricted computation, including finite grid optimization and continuous fitting.

The proof has three parts per new port. First find a port that is well excited somewhere, or show in the error analysis that the remaining ports have little external effect. Second compare its two switched responses on a set adapted to an approximate network. Finally repeat the design on the enlarged block, using the first variation of the response. The last measurements keep the loss from multiplying across all the preceding stages.

#### 29.1. Two uniform estimates

Use the zero-default transformation of §27. All resulting grid points lie in a disk of some radius $r<1$, and all pairwise separations are at least some $d>0$, depending only on $R,\rho$, by compactness and injectivity. Enlarge $r$ within $(0,1)$ to include the transformed image of the entire original radius-$R$ disk. We work in the new coordinates. Write $X=\operatorname{diag}(0,z)$, $Q=S(I-XS)^{-1}$ and $v_i=Q_{i0}$ as in §27. The original resolvents $(I-XS)^{-1},(I-SX)^{-1}$ in these coordinates and $Q$ have norm bounded by $L=(1-r)^{-1}$. In particular when changing a zero load to $t$,
$1-tQ_{jj}$ and its reciprocal are bounded in modulus by $1+rL$, using the reverse change for the reciprocal. All norms of scalar functions below are suprema over the indicated closed radius-$r$ polydisk. We write $C^m$ for bounds whose base may increase a fixed number of times within a single step. The iteration will use a fixed uniform constant after each step.

**Norming a known linear space.** The entries of $w=(1,(z_i v_i)_{i\in B})^T$ on a block of $n$ hidden ports are ratios of multiaffine polynomials to $P=\det(I-A_B Z_B)$, by Cramer's rule applied to the incident waves. The denominator has modulus between $(1-r)^n$ and $(1+r)^n$. Consider either the span of the entries of $w$ or the span of their pairwise products, including squares. These spaces have dimension at most $n+1$ and $\binom{n+2}{2}$ respectively. In either space one can choose as many grid points as its dimension such that

$$
 \|g\|_\infty\le C^m\max_{\text{chosen points}}|g|. \tag{29.3}
$$

Indeed after multiplication by $P$ or $P^2$ the coordinate degrees are at most two. Tensor interpolation as in §26.3 bounds the continuous norm by $C^m$ times the full grid norm and proves injectivity. In an evaluation matrix for any basis take a square submatrix of largest absolute determinant by selecting rows. Every other row is a linear combination with each coefficient of modulus at most one by row replacement. Absorb the dimension into $C^m$. Thus (29.3) requires no sampling outside the three states.

**Weighted inverse on a partial block.** For the reflection restricted to $B$ (all other loads zero), put

$$
 U_i=\sup_{z_B}|v_i(z_B)|,\qquad U_0=1,\qquad \lambda=\min_{i\in B\cup\{0\}}U_i .
$$

For two devices with restricted functions at distance at most $E$, if $\lambda>0$ for the first and $E\le c^m\lambda^2$ for sufficiently small $c>0$, signs on $B$ can be chosen so that, with primes for the second,

$$
 \|v_i'-v_i\|_\infty\le C^m E/U_i,\qquad
 |S'_{ik}-S_{ik}|\le C^m E/(U_iU_k) \quad(i,k\in B\cup\{0\}). \tag{29.4}
$$

The first bound for $i=0$ refers to the reflection. To prove this, $\partial_i f=v_i^2$ and a Cauchy estimate give $\|v_i'^2-v_i^2\|_\infty\le C^m E$. Here derivatives up to the boundary are controlled by first extending the *difference* to radius $(1+r)/2$. Its numerator after clearing both determinants has coordinate degrees at most two, so tensor interpolation at three points of radius at most $r$ and the determinant bounds give a loss of at most $C^m$. The same derivative estimate applies to differences of entries of $Q$.

For the rational functions used here we have the reverse product estimate

$$
 \|gh\|_\infty\ge c^m\|g\|_\infty\|h\|_\infty. \tag{29.5}
$$

In this application each denominator is a bounded number of the preceding determinants and each numerator has bounded degree in every coordinate. To see the polynomial assertion, on the distinguished radius-$r$ torus the log mean of the modulus of a one-variable polynomial of degree $a$ is at least its log maximum minus $a\log 2$, by factoring and the circle log formula. Fix a maximizing tuple, integrate one variable at a time and use this inequality with the value at the fixed coordinate in place of the maximum. This bounds the multivariate log mean from below by the log supremum minus the sum of coordinate degrees times $\log 2$. Integrability follows by the same induction since the positive parts are bounded, and specializations containing the maximizing tuple are nonzero. Add the inequalities for the two factors and use the determinant bounds. Zero factors need no argument.

Apply (29.5) to the two root differences $v_i'\pm v_i$. The larger norm is at least $U_i$, which gives the first inequality of (29.4) with one fixed sign for each function. The smallness condition ensures $U_i'\le 2U_i$. Since $\partial_k v_i=Q_{ik}v_k$, (29.5) and the derivative estimate give $\|Q'_{ik}\|_\infty\le C^m U_i/U_k$, as well as the transposed bound. In
$$
 (Q'_{ik}-Q_{ik})v_k=\partial_k(v_i'-v_i)-Q'_{ik}(v_k'-v_k)
$$
use the transposed bound on the last term and apply (29.5) once more. Evaluation at zero gives (29.4) for hidden pairs, and $v_i(0)=S_{i0}$ for hidden $i$ handles the root. This proves the estimate without any choice of signs depending on the setting.

#### 29.2. Extending the experiment

Maintain an ordered set $B$ of $n$ revealed hidden indices, initially empty. Read the all-default setting once. At every stage a representative is a full symmetric contraction minimizing maximum discrepancy on the readings so far. Such a fit exists by compactness. One can make deterministic measurable choices by lexicographic minimization on compact minimizer sets, and break all finite ties in label or grid order. The finite grids, continuous residuals and determinant tests also permit semialgebraic selection for the real and imaginary coordinates. Do not impose a path promise on the intermediate representatives.

For analysis only, fix any actual error bound $\eta$. Every device fitting the transcript within $\eta$ is called feasible, including the truth and the current representative. Later feasible sets only shrink. For an outside label $j$, at settings supported on $B$ write
$$
 u_j=S_{j0}+\sum_{i\in B}S_{ji}z_i v_i,\qquad
 H_j=Q_{jj},\qquad
 f(z_B,t_j)=f(z_B)+\frac{t_j u_j^2}{1-t_j H_j}. \tag{29.6}
$$
The two nondefault changes give $u_j^2$ within $C\eta$ even when $u_j$ vanishes, in the following pairwise sense. For two feasible devices let $D(t)$ be the increment. In the difference of $D(t)/t$ clear both denominators. The resulting affine polynomial in $t$ has constant coefficient $u_j^2-(u_j')^2$ and values of modulus at most $C\eta$ at both nonzero loads. Interpolation proves the claim. Moreover any one increment has modulus comparable to $|u_j|^2$.

The induction statement is that the diameter of the restricted reflections of all feasible devices on $B$ is at most $E=K^m\eta$, with $K$ fixed below. It holds at the start for $K\ge2$. Whenever the proof proceeds past a selection, every selected label has acquired a witness of squared amplitude at least $a T^m\eta$ for every then feasible device, for a fixed $a>0$ and a sufficiently large $T$. These witnesses persist because future labels may be left at zero. We will separately require positive witnesses when $\eta=0$. Thus (29.4) applies at the start of a continuing step. On the empty block no smallness condition is needed for the root discrepancy.

**First batch.** Form the linear space of $w$ from the current representative on $B$. At its selected points (29.3), read the baseline and the two changes of each remaining $j$. Pick $j$ and a point attaining the largest observed absolute increment, denoting this maximum by $h^2$. The following two alternatives are for analysis only. The algorithm always continues.

For any feasible device after this batch, replace its $w$ by the original representative's $w$, after alignment by (29.4). The representative need only fit the pre-batch data. Its use changes any outside $u_l$ uniformly by at most $C^m E/\lambda$, where $\lambda$ is calculated on that representative. Indeed the row coefficients are bounded by one. At the selected settings $|u_l|\le C(h+\sqrt\eta)$ by (29.6). By (29.3) and the replacement bound,
$$
 \max_{l\notin B}\|u_l\|_\infty\le C^m(h+\sqrt\eta+E/\lambda). \tag{29.7}
$$
For $B$ empty the replacement error is zero.

If $h^2\le T^m\eta$, the full reflections of all feasible devices are already within $C_*^m\eta$ for a fixed $C_*$ independent of the step. In fact loading all remaining ports $O$ changes the value by
$$
 u_O^T Z_O(I-Q_{OO}Z_O)^{-1}u_O.
$$
The inverse is uniformly bounded because it equals $I+Q_{OO}^{\rm new}Z_O$, with $Q^{\rm new}$ evaluated at the complete setting. Use (29.7), the witness bound for $\lambda$ when needed and the induction hypothesis. If $\eta=0$ and $h=0$ all these changes vanish. Every later fit within $\eta$ inherits this conclusion, so further analysis along this transcript is unnecessary.

Otherwise (29.6) at the maximizing point gives $|u_j|\ge a^{1/2}h$ for every post-batch feasible device, upon taking $T$ large enough. This supplies the new witness, also for $\eta=0$. Its coordinate is left at zero when evaluating the witnessing wave on the enlarged block. We also have
$$
 h\le C^m\lambda,\qquad \|u_j\|_\infty\le C^m h. \tag{29.8}
$$
For the first inequality, $h$ at the present stage is bounded by $C^m$ times the corresponding maximum $h_s$ at **each** earlier continuing stage $s$. Apply (29.7) at $s$ to the true device, using $E/\lambda_s\le C h_s$ there (with zero replacement on the empty set). Its entire then-remaining vector has norm at most $C^m h_s$. Arbitrarily loading any subset of those remaining ports multiplies this vector by $(I-Q_{OO}Z_O)^{-1}$ of uniformly bounded norm. This accounts for all later settings used for the current comparison in one operation. The measured increments have another error at most $2\eta$. Each earlier witness is at least $a^{1/2} h_s$ in the current representative, giving (29.8), including the root by boundedness of the true signal and $h^2>T^m\eta$. For the second inequality use (29.7) at the present stage.

**Second batch.** Use (29.3) for pairwise products of the same representative's $w$. At these points read the baseline and both changes of the chosen $j$. For each feasible device the replaced $u_j$, denoted by $g$, is a linear form in that $w$. Its square differs from the true device-specific $u_j^2$ by at most $C^m E$ on the whole disk, by (29.8), the replacement estimate and $E/\lambda\le C h$ (zero replacement for the empty block). At the new samples any two such squares differ by at most $C^m E$, by the two-change interpolation in (29.6). Apply (29.3) to their difference and undo the replacement. Thus any two remaining feasible devices satisfy

$$
 \|u_j^2-(u_j')^2\|_\infty\le C^m E,\qquad
 \|u_j-u_j'\|_\infty\le C^m E/h, \tag{29.9}
$$

where the second conclusion uses (29.5), the witness, and one choice of the sign at $j$. To compare $H_j$ at the witness, clear the denominators in one measured increment and use the lower bound on $|u_j|$. This gives $|H_j-H_j'|\le C^m E/h^2$ there. Across the whole polydisk,
$$
 \partial_i H_j=Q_{ji}^2,\qquad \partial_i u_j=Q_{ji}v_i\quad(i\in B).
$$
All old $U_i$ of either feasible device are at least $c^m h$ by the earlier witnesses and the comparison with $h_s$. Apply (29.4) to the two old blocks. Sign choices on $B$ leave $u_j$ and $H_j$ unchanged. Differentiating the second bound in (29.9) by the extension estimate and using $|Q'_{ji}|\le L$ gives
$$
 \|(Q_{ji}-Q'_{ji})v_i\|_\infty\le C^m E/h .
$$
By (29.5), $\|Q_{ji}-Q'_{ji}\|_\infty\le C^m E/h^2$. Integrate the first derivative identity from the witness along coordinate segments. This proves $\|H_j-H_j'\|_\infty\le C^m E/h^2$ throughout. Substituting in (29.6), including arbitrary $|t_j|\le r$, bounds the new restricted diameter on $B^+=B\cup\{j\}$ by $F=C_1^m E$. Simply iterating this last bound would lose a factor exponential in $m^2$.

**Third batch.** Take a fresh representative on the enlarged block and write $S_*$ for its principal matrix there. Any feasible principal matrix is $S_*+\Delta$. Set $D=\operatorname{diag}(U_i)$ with the new representative's weights, including the root, and put $\lambda_+=\min U_i$. For sufficiently large $T$ we may use (29.4) with the preliminary bound $F$, since $\lambda_+^2\ge\min(1,aT^m\eta)$ and a continuing step forces $T^m\eta$ bounded by a fixed constant. In particular $\|D\Delta D\|\le C^m F$ in operator norm. Write $w_*=(I-XS_*)^{-1}e_0$, so $\|D^{-1}w_*\|\le\sqrt{m+1}$. The exact two-term resolvent identity gives
$$
 f_{S_*+\Delta}-f_{S_*}
 =w_*^T\Delta w_*+
 w_*^T\Delta (I-X(S_*+\Delta))^{-1} X\Delta w_* . \tag{29.10}
$$
Indeed the first difference is $w_*^T\Delta w_{\rm new}$, and $w_{\rm new}-w_*=(I-X(S_*+\Delta))^{-1}X\Delta w_*$. Thus the second term is at most $C_2^m F^2/\lambda_+^2$ uniformly, using $\|\Delta w_*\|\le C^m F/\lambda_+$. Only **two** inverse powers of the weakest amplitude occur here.

Select points by (29.3) for the pairwise products of the new $w_*$ and measure the reflection there. For any two devices still feasible, the difference of their linear terms in (29.10) has modulus at most $2\eta+2C_2^m F^2/\lambda_+^2$ at these points. Their common expansion center need not itself fit the new measurements. Hence, whenever the remainder is at most $\eta$, the new diameter is at most $C_3^m\eta$, using (29.3) and adding the remainders back. This estimate no longer contains the old diameter as a multiplicative factor.

For clarity about constants, take $K\ge\max(2,C_3)$ first. In the continuing case $h^2>T^m\eta$ with $h^2\le 2+2\eta$ by passivity, hence $T^m\eta\le4$ for $T\ge4$. Each continuing witness has squared modulus at least $aT^m\eta$, and $\lambda_+^2\ge\min(a,1/4)T^m\eta$. For a previous nonempty block the same bound holds at its creation. Take $T$ sufficiently large compared to $K$ and the fixed bases in (29.3)–(29.10). This ensures the smallness hypotheses of (29.4), $E/\lambda\le h$ in continuing steps, and $C_2^m(C_1K)^{2m}\eta^2/\lambda_+^2\le\eta$. The constants $C_1,C_2$ in continuing steps are independent of $T,K$ once these smallness tests are met. In particular (29.7) is used there with $\sqrt\eta$ and $E/\lambda$ bounded by $h$. The stopping estimate may depend on the chosen $T$. When $\eta=0$, continuing witnesses are positive and all the error bounds vanish. This completes the induction with a single exponential in dimension.

The three batch sizes are the three summands in the parentheses defining $Q_m$. At the end take a minimum-discrepancy fit on the full transcript, in the promised class in the original coordinates if requested. Both it and the truth fit within $\eta$. Either the early diameter conclusion applies or the induction reaches all labels. Transform back by §27 to obtain (29.1). For (29.2), take a common good base for the two promised devices in the original disk as in the deterministic alternative of §26.3, and apply the continuous inverse comparison there. This is an inequality between devices and costs no further readings. In particular no lower bound for path products after changing defaults was assumed. For Gaussian noise use $\lfloor N/Q_m\rfloor$ repetitions per read, with unused readings discarded. Conditional tails and the union bound give expected maximum averaged noise at most $C\sigma\sqrt{Q_m\log(2Q_m)/N}$. Both conclusions are pointwise in that maximum. Absorb the polynomial factor into $C^m$. QED.

#### 29.3. Constant internal accuracy, fixed hardware and the cost of feedback

**Theorem 29.2.** Fix a common triple of distinct real loads strictly inside the disk, and fix $0<\kappa\le1$. Take $m=4+4d$ with $d\ge1$ and consider devices with $\|S\|\le\kappa$, connected support, and $\pi\ge(\kappa/7)^m$. For a sufficiently small fixed rooted-block error radius, for example $\kappa/10$, the following hold.

* Adaptive deterministic recovery on this entire class is possible with $O(m^3)$ settings at worst-case error in each reading at most $\exp(-C m)$. The necessary number of binary digits of absolute precision has order $m$, even allowing unlimited settings.
* For probability of success at least $2/3$ on each device, every $k$-batch strategy still obeys (28.1) even at zero noise. In particular the nonadaptive setting cost is exponential. This remains true at the same bounded noise allowance as in the adaptive upper bound.
* With independent Gaussian noise of fixed positive variance per component the adaptive raw reading budget has order $\exp(\Theta(m))$ at this accuracy and confidence. The polynomial bound above counts settings, not noisy repetitions.

Here $b$ precision bits means an absolute error allowance $2^{-b}$ for each complex reading. The constants can depend on the triple and $\kappa$. It suffices for the lower bounds to use the two permuted resistor examples of §28, represented by their orthogonal matrices scaled by $\kappa$.

**Proof.** We check both the promise and the internal separation, since distinguishability of exact functions alone does not imply either. Use unit conductances, no padding and the original real representation of §26.1. Before multiplying by $\kappa$, $q$ has modulus $1/2$ on the four outer arms and vanishes elsewhere. The projection $P$ is onto edge drops from potentials fixed at zero at the outer terminals. It is the sum of orthogonal projections onto the following spaces.

For each bridge with interior junctions $u,v$, vary the voltage difference $u-v$ by one, keeping its mean and the potentials exterior to that pair at zero and extending harmonically through the enclosed network. The resulting vector of drops has entries of modulus $1/2$ on the four arms of this bridge and is the unit-voltage pattern on the enclosed network. Its squared norm is $1+G_{\rm in}$, with $G_{\rm in}$ equal to $1$ or $4/3$. Also take the common shift of both junctions by one with the entire interior shifted equally. Its drops are supported on these arms only and it is orthogonal to the difference vector by symmetry of the arms. Both vectors are orthogonal to any interior variation vanishing at $u,v$, by stationarity or zero interior drops. Continuing inward leaves the seed's own zero-terminal variations. These spaces span by successively subtracting the two junction values in mean and difference coordinates.

Between an arm of one layer and an arm of the next layer only the first layer's difference vector contributes to $P$, since an earlier harmonic pattern is constant beyond its first enclosed balanced bridge. The same holds across the last layer and each seed edge. The enclosed pattern has modulus $1/2$ on its first arms or at least $1/3$ on every seed edge. Thus each such entry of $2P$ has modulus at least $1/7$, and $qq^T$ gives zero there. Paths starting at the root therefore have couplings at least $\kappa/7$ after scaling. This proves the connectedness and product promise.

On any seed edge of the opposite-terminal cycle, its zero-terminal projection diagonal is $1/2$ (a two-edge path with a free midpoint). The innermost difference vector adds $(1/2)^2/(1+1)=1/8$. In the adjacent-terminal cycle the direct seed edge has zero projection onto seed variations and receives $1/(1+4/3)=3/7$ from the innermost difference vector. Earlier difference vectors and all common shifts give zero on seed edges. At the label of this direct edge the two hidden diagonals thus differ by
$$
 2\kappa\left(5/8-3/7\right)=11\kappa/28 .
$$
Signs do not affect the diagonal. For $\kappa<1$ the diagonal comparison here uses the unscaled $q,P$ and scales the resulting matrix once. A common answer cannot be within $\kappa/10$ of both. The stopped simulation of §28 therefore gives exactly (28.1) for this radius, since the scaled reflection is $\kappa f_S(\kappa z)$ and a monochromatic layer still blocks the interior. With one batch the exponential upper bound follows by fitting on the entire grid as in §26.3, including under sufficiently small exponentially bounded noise.

All effective multipliers $(1+\kappa z)/(1-\kappa z)$ on the training alphabet lie in some fixed $[1/M_0,M_0]$. Theorem 12.2 and the scalar Cayley transform give a simultaneous reflection gap at most $C_4 q_0^d$ with $q_0<1$ for each paired permutation. Midpoint readings are possible in both worlds at half this bound, regardless of feedback. For a Gaussian budget $N$, adaptive relative entropy is at most $NC_4^2 q_0^{2d}/(2\sigma^2)$, so a sufficiently small constant times $\sigma^2 q_0^{-2d}$ observations cannot achieve the required confidence, by the two-point test. The matching orders of digits and Gaussian budget follow from (29.2) and Markov's inequality. QED.

The radius in Theorem 29.2 concerns internal entries modulo signs. On a fixed training box the exterior difference in this construction goes to zero. A constant tolerance for the exterior training response alone has no such lower bound from these pairs. The control alphabet, the precision per reading and the count of settings are distinct resources.

### Appendix A. Earlier finite diagnostics

This appendix records computations from an earlier edition. The counts refer only to that edition.

The earlier direct-network script constructs explicit labeled graphs and solves their grounded Laplacians. It does not evaluate responses by the bridge recursion being checked. All exact comparisons use rational arithmetic; the fixed-seed random training-box experiment is labeled separately as floating-point evidence. The checks below refer to that earlier run.

The recorded run checked ten explicit graph topologies at depths one through five, fifteen exact crossed-arm target evaluations, 297 exact Chebyshev predictions obtained from independently generated Dirichlet response series, and twenty-four exact finite-protocol replays on six active graphs. Three additional zero-current examples were correctly excluded from the active protocol. Two hundred paired full-box random evaluations used seed 20261205 and satisfied the stated training bound within the recorded rounding tolerance. The extraction checks also verify the rational similarity representation's identities $J^2=J$ and $J\mathbf1=0$.

These finite diagnostics help detect construction, normalization and implementation mistakes. They do not replace the all-network proofs, establish global novelty, or certify any unimplemented formalization.

### Appendix B. Checks of the finite constructions

With Python 3 and NumPy, run `python3 check.py` and `python3 three_state.py` from the reproduction directory. These scripts fix their random seeds. The first checks 96 finite seed inequalities and 1,088 scalar kernel identities by rational arithmetic. For the 16-label pair of §28, states $1/2,1,3/2$ and default 1, exact recursive reduction gives equality at all 513 settings with up to two changes and a gap $1/198657714$ when the first arm of each layer is changed to $3/2$. A separate floating grounded solve checks this comparison. The script also checks the scattering embedding at 120 settings and tests 108 continuous-load recoveries, with pair step factor $R/50$ in place of the conservative $R/1000$ for floating arithmetic. The second tests three-state discovery on 160 devices including chains and separated blocks. It checks the setting allowance and 800 subsequent reflections, using numerical thresholds for zero tests. Floating diagnostics assess the implementations on these inputs only. They give no uniform finite-precision guarantee for exact three-state inversion.

Two further scripts concern §29. Run 'python3 robust_test.py' with NumPy and 'python3 diag.py' with the standard library. The former uses local determinant exchanges and perturbed true blocks as representative fits. It checks individual identities and sampling steps on 24 small devices. There are 952 single-change amplitude checks, 78 quadratic extensions and 78 local linearization checks, with 5,424 grid evaluations of the last identity. The largest floating-point residual in (29.10) is below $10^{-14}$ in this run. The script reports a separate bookkeeping bound that charges a fresh baseline with each single-port test. The formula for $Q_m$ in Theorem 29.1 shares the baseline across those tests and includes one initial reading. This diagnostic neither solves the full feasible-set optimization nor tests the complete algorithm end to end. The second script uses exact rational elimination on the original grounded incidence matrices at depths 1 through 8. It verifies the two unscaled diagonal entries $-1/4$ and $1/7$ and the adjacent-layer coupling lower bound directly.

## 参考文献

[R1] V. Bonifaci, A Laplacian approach to l1-norm minimization, Computational Optimization and Applications 79, 441-469 (2021). DOI: https://doi.org/10.1007/s10589-021-00270-x . Publisher full text: https://link.springer.com/article/10.1007/s10589-021-00270-x . In particular Section 2.4, Corollary 2.2, and the weighted projection lemma. Its transfer-Hessian factorization is prior work, despite the different optimization problem.

[R2] D. Manik et al., Network susceptibilities: Theory and applications, Physical Review E 95, 012319 (2017). DOI: https://doi.org/10.1103/PhysRevE.95.012319 . Author-hosted full text: https://cfaed.tu-dresden.de/files/user/mtimme/publications/Manik_et_al_Network%20Suceptibilities_Theory%20and%20applications_PRE_2017.pdf . Edge perturbations, transfer structure, and the finite-perturbation discussion are relevant antecedents.

[R3] M. G. Govindarajulu Naidu, K. Thulasiraman, M. N. S. Swamy, The n-Port Resistive Network Synthesis from Prescribed Sensitivity Coefficients, IEEE Transactions on Circuits and Systems CAS-22(6), 482-485 (June 1975). Author-hosted full text: https://www.cs.ou.edu/~thulasi/Graphs/01084083.pdf . The verified metadata here come from the paper; a DOI has not been independently confirmed in this research package.

[R4] A. K. Seth and P. H. Roe, Higher derivative network sensitivities using adjoint network, International Journal of Circuit Theory and Applications 1, 215-226 (1973), DOI: https://doi.org/10.1002/cta.4490010302 . Bibliographic/abstract-level comparison only in this package; no claim of complete equation-level exclusion of overlap.

[R5] M. Guzman, F. Martins, M. Stern, A. J. Liu, Microscopic Imprints of Learned Solutions in Tunable Networks, Physical Review X 15, 031056 (27 August 2025). DOI: https://doi.org/10.1103/f2hb-c9s1 . Publisher metadata/abstract: https://journals.aps.org/prx/abstract/10.1103/f2hb-c9s1 . Published-version author repository: https://ir.amolf.nl/pub/11213/17121publishedVersion.pdf . The published text, rather than an assumed identical preprint, was used for the comparison in Section 13.

[R6] S. Jukna and H. Seiwert, Tropical Kirchhoff's Formula and Postoptimality in Matroid Optimization. Author-hosted manuscript: https://web.vu.lt/mif/s.jukna/ftp/Kirchhoff.pdf . Used only for the classical conductance tree-polynomial ratio; the proof in Section 6 instead derives the needed degree bound directly by Schur determinants. Publication metadata beyond this author-hosted source are not asserted here.

[R7] J. Solymosi and T. Trón, General interpretation of sensitivity functions, International Journal of Circuit Theory and Applications 4(1), 75-80 (1976). DOI: https://doi.org/10.1002/cta.4490040106 . Publisher abstract and metadata: https://onlinelibrary.wiley.com/doi/abs/10.1002/cta.4490040106 . Its abstract already describes arbitrary-order sensitivities through transfer-function products. Full-text equation-level comparison remains outstanding.


[R8] J. V. Leeds and G. I. Ugron, Simplified Multiple Parameter Sensitivity Calculation and Continuously Equivalent Networks, IEEE Transactions on Circuit Theory 14(2), 188–191 (1967). DOI: https://doi.org/10.1109/TCT.1967.1082687 . The exact journal text was not obtained; a related primary report by J. V. Leeds Jr., Automatic Transient/A-C Sensitivity Analysis with Applications, appears in NASA-TM-X-59610, printed pp. 35–38: https://ntrs.nasa.gov/api/citations/19670013292/downloads/19670013292.pdf?attachment=true . The related report is not treated as the journal article.

[R9] K. Golden and G. Papanicolaou, Bounds for Effective Parameters of Heterogeneous Media by Analytic Continuation, Communications in Mathematical Physics 90, 473–491 (1983). DOI: https://doi.org/10.1007/BF01216179 . Author full text: https://www.math.utah.edu/~golden/docs/publications/Golden_Papanicolaou_CMP_1983.pdf . Sections 4–6 connect spectral representation, derivatives, moments and bounds.

[R10] G. W. Milton and K. Golden, Representations for the conductivity functions of multicomponent composites, Communications on Pure and Applied Mathematics 43, 647–671 (1990). DOI: https://doi.org/10.1002/cpa.3160430504 . Author full text: https://www.math.utah.edu/~golden/docs/publications/Milton_Golden_CPAM_1990.pdf . The multivariate expansion in Section 5 is a relevant antecedent.

[R11] G. W. Milton, Multicomponent composites, electrical networks and new types of continued fraction I, Communications in Mathematical Physics 111, 281–327 (1987). DOI: https://doi.org/10.1007/BF01217763 . The available abstract describes field-equation recursion; a complete original-text comparison was not achieved.

[R12] G. W. Milton, Multicomponent composites, electrical networks and new types of continued fraction II, Communications in Mathematical Physics 111, 329–372 (1987). DOI: https://doi.org/10.1007/BF01238903 . The author-uploaded text on ResearchGate was read, including pp. 334, 343–346 and 360–362. Its hosting entry incorrectly labels the item Part I; the uploaded document's title page and printed pages identify Part II: https://www.researchgate.net/publication/227037789_Multicomponent_composites_electrical_networks_and_new_types_of_continued_fraction_I . Source identity is determined from the document itself, not that entry's label.

[R13] O. P. Bruno, Taylor expansions and bounds for the effective conductivity and the effective elastic moduli of multicomponent composites and polycrystals, Asymptotic Analysis 4(4), 339–365 (1991). DOI: https://doi.org/10.3233/ASY-1991-4404 . Abstract-level comparison only; the full original text was not obtained.

[R14] J. Lin, A. Desai, F. Barrows and F. Caravelli, How to Train Your Resistive Network: Generalized Equilibrium Propagation and Analytical Learning, APL Machine Learning (2026). DOI: https://doi.org/10.1063/5.0326359 . Detailed equation comparison uses author version https://arxiv.org/abs/2602.03546v3 , including Appendix L; the formal DOI metadata and the version used for formulas are distinguished.

[R15] E. Warton, H. Bennett, M. Black and A. Nayyeri, Graph Inference with Effective Resistance Queries, Proceedings of Algorithmic Learning Theory, PMLR 313 (2026). Final published version: https://proceedings.mlr.press/v313/warton26a.html . The completion comparison uses the final version's Section 6.2–6.3.

[R16] B. Fiedorowicz and A. Basu, Identifying faulty edges in resistive electrical networks, Discrete Applied Mathematics, DOI: https://doi.org/10.1016/j.dam.2026.08.008 . Author text: https://arxiv.org/abs/2512.23527v3 . The public author version and official publication record were available; the listed volume date of 31 December 2026 is later than this study's source-access date and is not treated as an already elapsed issue date.

[R17] Q.-B. Nguyen and T.-S. Vu, Blind directions of physical learning networks: where to measure and what to measure, author preprint (2026), https://arxiv.org/abs/2609.06582v2 . No final journal publication status is asserted.

[R18] G. W. Milton, Using subspace substitution to obtain rapidly convergent series expansions for a class of resolvents, author preprint (2024), https://arxiv.org/html/2407.15751v2 . The projection-action information and the contrast-dependent convergence factor are compared; this work's open question about its own truncated series is not claimed to be solved here.


[R19] C. I. Byrnes, T. T. Georgiou and A. Lindquist, A Generalized Entropy Criterion for Nevanlinna--Pick Interpolation With Degree Constraint, IEEE Transactions on Automatic Control 46(6), 822--839 (2001). DOI: https://doi.org/10.1109/9.928584 . Author text: https://www.math.kth.se/old/optsyst/optsyst/alq/BGL1.pdf . Equation (1.2) supplies the classical positive-real interpolation criterion; the paper's degree-constrained parameterization is a stronger separate contribution and is not claimed here.

[R20] L. Demanet and A. Townsend, Stable Extrapolation of Analytic Functions, Foundations of Computational Mathematics (published DOI: https://doi.org/10.1007/s10208-018-9384-1). Author text: https://math.mit.edu/icg/papers/stable-extrapolation.pdf ; institutional record: https://hdl.handle.net/1721.1/131505 . Finite noisy analytic extrapolation and fractional-power error control are antecedents.

[R21] Y. Grabovsky, Reconstructing Stieltjes Functions from Their Approximate Values: A Search for a Needle in a Haystack, SIAM Journal on Applied Mathematics 82(4), 1135--1166 (2022). DOI: https://doi.org/10.1137/21M1392279 . Author version: https://arxiv.org/pdf/2101.02775 . Sections 2.1--2.4 and Theorem 2.6 are relevant to interpolation feasibility and noisy fitting, not automatically the physical graph minimax rate considered here.

[R22] Y. Grabovsky and N. Hovsepyan, On the Feasibility of Extrapolation of the Complex Electromagnetic Permittivity Function Using Kramers--Kronig Relations. DOI: https://doi.org/10.1137/20M1369427 . Author version: https://arxiv.org/pdf/2009.12441 . The frequency-domain problem and its worst-case bounds are related antecedents; its stated power-law conjecture is not recast here as a proved exact exponent.

[R23] L. N. Trefethen, Numerical analytic continuation, Japan Journal of Industrial and Applied Mathematics 40, 1587--1636 (2023). DOI: https://doi.org/10.1007/s13160-023-00599-2 . The one-variable continuation framework and Chebyshev convergence are established tools.

[R24] N. Hovsepyan, On the optimal analytic continuation from discrete data, author preprint (2021), https://arxiv.org/pdf/2106.01471 . The fixed finite RKHS sampling problem differs from the growing-query all-network consistency limit here.

[E1] Y. Komatu, Existence theorem of conformal mapping of doubly-connected domains. DOI https://doi.org/10.2996/kmj/1138833531 . The ring mapping theorem is used in Section 22.

[E2] Y. Grabovsky and N. Hovsepyan, Explicit power laws in analytic continuation problems via reproducing kernel Hilbert spaces, https://arxiv.org/pdf/1907.13325 , Theorem 2.6 and Section 4. The bounded analytic continuation exponent for a Bernstein ellipse and the reciprocal symmetry in the annular coordinate are antecedents.

[E3] D. L. Donoho, Statistical Estimation and Optimal Recovery, Annals of Statistics 22 (1994), 238–270. DOI https://doi.org/10.1214/aos/1176325367 . Author text https://web.stanford.edu/dept/statistics/cgi-bin/donoho/wp-content/uploads/2018/08/SEOR.pdf . The connection between Gaussian linear estimation and modulus-based recovery is established theory. The graph reduction and the choice of independent control settings are separate applications developed here.

[W] H. E. Warren, “Lower bounds for approximation by nonlinear manifolds,” Transactions of the American Mathematical Society 133 (1968), 167–178, DOI 10.1090/S0002-9947-1968-0226281-1. The strict sign-pattern theorem is the ingredient used here.

[V1] P. del Hougne, Virtual VNA: Minimal-Ambiguity Scattering Matrix Estimation With a Fixed Set of “Virtual” Load-Tunable Ports, IEEE Transactions on Instrumentation and Measurement 74 (2025), article 8004519, 1–19. DOI [10.1109/TIM.2025.3551897](https://doi.org/10.1109/TIM.2025.3551897). [Author version, arXiv:2403.08074v3](https://arxiv.org/html/2403.08074v3), especially Sections II-A and III-A, equations (2), (5)–(10), Algorithm 1, Fig. 7 and Table I.

[V2] M. Räsänen, J. Tapie, J. Ala-Laurinaho, V. Viikari and P. del Hougne, Virtual VNA 4.0: DUT-Aware Multiport Antenna Characterization With a Tunable Load Network and Fisher-Information-Based Measurement Design, [arXiv:2612.08415v1](https://arxiv.org/html/2612.08415v1), 4 December 2026, Sections II–III, V-E and VI. Preprint.

[V3] V.-E. Brunel and J. Urschel, Recovering a magnitude-symmetric matrix from its principal minors, Linear Algebra and its Applications 703 (2024), 232–267. DOI [10.1016/j.laa.2024.09.004](https://doi.org/10.1016/j.laa.2024.09.004). [Author manuscript](https://math.mit.edu/~urschel/preprints/signedDPP.pdf), Section 5, Theorems 2–3 and Example 1.

[V4] H. J. van Waarde, P. Tesi and M. K. Camlibel, Necessary and Sufficient Topological Conditions for Identifiability of Dynamical Networks, IEEE Transactions on Automatic Control 65(11) (2020), 4525–4537. DOI [10.1109/TAC.2019.2957345](https://doi.org/10.1109/TAC.2019.2957345). [Version of record](https://pure.rug.nl/ws/portalfiles/portal/206608020/Necessary_and_Sufficient_Topological_Conditions_for_Identifiability_of_Dynamical_Networks.pdf), Section VI, Theorems 2–3, pp. 4533–4534.

[V5] Y.-C. Lin and T.-H. Chu, S-parameter Measurement of an N-port Reciprocal Network Using One-port Vector Network Analyzer, International Journal of Science and Engineering 4(2) (2014), 183–185. [Journal text](https://scieng.nutn.edu.tw/en/download.php?DownSn=212&opp=download), Section II, Table I and Section IV. Distinct from their 2015 IEEE TMTT article.

[V6] P. del Hougne, Low-Complexity Wireless Multi-Port Sensing by Multiplexed De-Embedding of an Over-the-Air Fixture, [arXiv:2509.24537v1](https://arxiv.org/html/2509.24537v1), Sections I–II and V. The comparison uses this author version.

[V7] J. Chen, C. N. Nett and M. K. H. Fan, Worst case system identification in H-infinity: validation of a priori information, essentially optimal algorithms, and error bounds, IEEE Transactions on Automatic Control 40(7) (1995), 1260–1265. DOI [10.1109/9.400481](https://doi.org/10.1109/9.400481). Abstract-level comparison. The [1992 ACC institutional record](https://scholars.cityu.edu.hk/en/publications/worst-case-system-identification-in-h-validation-of-apriori-infor/) is used separately.

[V8] M. Karimshoushtari and C. Novara, Design of experiments for nonlinear system identification: A set membership approach, Automatica 119 (2020), 109036. DOI https://doi.org/10.1016/j.automatica.2020.109036 . [Author postprint](https://iris.polito.it/retrieve/handle/11583/2854559/413440/AUT_doe_postprint.pdf), Algorithm 3 and Theorem 6. [Alternative institutional copy](https://iris.polito.it/bitstream/11583/2854559/4/AUT_doe_postprint.pdf).

[V9] M. Briani, A. Sommariva and M. Vianello, Computing Fekete and Lebesgue points: simplex, square, disk. [Author manuscript](https://www.math.unipd.it/~alvise/PAPERS/ComputingFeketeAndLebesguePoints.pdf), introduction on maximum-determinant interpolation.

[V10] K. Mahler, On Some Inequalities for Polynomials in Several Variables, Journal of the London Mathematical Society s1-37 (1962), 341–344. DOI https://doi.org/10.1112/jlms/s1-37.1.341 . [Reprint](https://ems.press/books/dms/252/4991). Background on product inequalities. Our sup-norm variant is proved in §29.1.
