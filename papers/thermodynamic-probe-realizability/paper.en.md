# What stationary data can determine in thermodynamic networks

Complete kinetic symmetries, sharp finite experiment bounds, and sparse-probe barriers

# Abstract

Consider a finite connected network of reversible first-order transitions with known forward/backward rate ratios and unknown independent, finite, strictly positive kinetic multipliers. Which parts of its kinetics can be determined from stationary probabilities alone? We characterize the complete ambiguity under all known static multiplier interventions: an arbitrary rate on each equilibrium-block edge, and one common timescale on each driven cycle-matroid block, are the only indistinguishable parameters. At an observable activated baseline, a topology-selected cotree design recovers all remaining rate ratios using one baseline observation and $\sum_B(g_B-1)$ single-edge finite interventions, where $g_B$ is the cycle rank of a driven block. A family of simple single-drive networks proves the matching worst-case number for deterministic adaptive single-edge designs. A randomized finite-grid procedure obtains an activated anchor with at most two measurements on average, with rejected anchors explicitly counted. Reconstruction is a linear nullspace problem. We give a data-dependent deterministic error certificate and show, on a fixed driven triangle, that no fixed finite design has a uniform inverse-accuracy modulus over all positive kinetics.

For a different observation task, even one-drive planar networks of treewidth three have strongly NP-complete consistency of sparse affine log-concentration observations. A fixed-coefficient reduction gives residual at most $7/8$ on satisfiable instances and at least $20/19$ on unsatisfiable ones, although every constructed instance admits residual $1/2$ in the complete convex/affine thermodynamic relaxation. These are distinct tasks, not a universal active/passive complexity dichotomy. We retain the earlier joint-attainability, convexity, representation and full-input classification results with their proofs. Established finite-response identities, cycle projections, matroid stabilizers, linear perturbation bounds and constraint-satisfaction hardness are explicitly credited; the new claims concern their complete physical inference consequences and sharp finite experimental limits.

# 0. Questions, scope, and comparison with prior results

Thermodynamic ratios constrain stationary states while kinetic multipliers determine which allowed state is realized. The earlier results retained below establish when all scalar thermodynamic windows suffice, and how much joint-state information can be lost by convexification. They do not identify an unknown shared kinetic mechanism. The present main question keeps that mechanism fixed across experiments: all forward/backward ratios and the support graph are known, and a control multiplies both directions of one edge by a known factor. Only the equilibrated state is measured; no trajectory, relaxation time, current observation or absolute kinetic clock is supplied.

Two observation problems are treated separately. In the first, each selected intervention reveals the full normalized stationary state, and the target is the identifiable rate vector. In the second, a single unknown steady state must explain a collection of sparse affine log observations. The negative complexity result for the second task does not imply a statistical lower bound for the first, and the finite reconstruction scheme does not solve arbitrary sparse-observation instances.

| Result | Precise information or resource statement | Qualification |
|---|---|---|
| Complete kinetic ambiguity | One scale per driven cycle block; every equilibrium-block edge arbitrary | All positive static controls, known graph and ratios |
| Compressed reconstruction | Baseline plus $\sum_B(g_B-1)$ finite single-edge interventions | Tested edges activated; same anchor and reset between experiments |
| Matching worst case | Fewer such interventions cannot guarantee identification on simple theta blocks | Deterministic adaptive full-state designs; not every graph's minimum |
| Anchor acquisition | Failure probability at most $|A|(n-1)/M$ on an integer multiplier grid | Exact zero tests; rejected observations count |
| Finite-precision reconstruction | Computable restricted-singular-value error certificate | Conditional; no prior-independent noise margin |
| Sparse observation consistency | Strong NP-completeness with $7/8$ versus $20/19$ residual gap | At most three log coordinates per observation, one fixed drive |
| Ideal affine relaxation | Residual $1/2$ on every reduction instance, including NO instances | All affine thermodynamic windows are included |

## 0.1 Established ingredients and the claimed increment

Aslyamov and Esposito [P1] derive the static cycle-response projection and topological response relations. Bao and Liang [P2] relate exact finite barrier responses to infinitesimal responses; Bebon and Speck [P4] prove mutual linearity of stationary probabilities under single-edge perturbations. Denham [P3] records the diagonal stabilizer of a represented matroid. The response identity and cycle-scaling arguments reproduced here are inherited tools. The inference contribution is proving that a finite, explicitly selected set of physical stationary experiments exposes precisely that full symmetry class, together with a matching worst-case experiment count and the treatment of equilibrium and accidental-zero degeneracies.

Gross and Bluethgen [P5] provide local-response rank, maximum-flow and matroid criteria for a general network-inference framework. Their freely parameterized Jacobian/sensitivity entries and local response assumptions differ from a conservative Markov generator with known paired rate ratios and current-dependent interventions. We neither claim the first use of steady perturbations for network inference nor rebrand a rank test as a new principle. Theorems below give exact finite controls, the full constrained kinetic equivalence relation, and a topology-selected worst-case-optimal count for the stated single-edge class.

For sparse observations, Bodirsky, Jonsson and von Oertzen [P6] already characterize hardness from non-essentially-convex semilinear constraints. General SAT encoding by a separated real relation is therefore not new. The contribution here is its exact bounded-precision realization within a fixed single-driven physical family, with finite positive rational kinetic witnesses and a uniform false-positive guarantee for the complete affine thermodynamic relaxation. All retained WLS and harmonic-network antecedents remain credited in Parts A and B.

The broad thermodynamic-space framework of Liang, De Los Rios and Busiello [P7] supplies necessary concentration/affinity bounds for more general chemical reaction networks and motivates topology inference. The present first-order-network results complement those necessary bounds. We do not attribute a claim of joint sufficiency, or an explicit conjecture with our exact quantifiers, to that work. Our graph is known in the kinetic-identification task; we are not reconstructing an unknown chemical topology.

No general nonlinear stability, physical equilibration-time, finite-sample security, resource-constrained rate-control or real-experiment guarantee is claimed. All true rates remain finite and strictly positive. Written mathematical proofs and finite diagnostics are distinct from Lean verification and external peer review.

# Part T. Complete inference from finite stationary interventions

## T1. Model and the observable task

Let G=(V,E) be a connected finite simple undirected graph with a fixed orientation of each edge. Write n=|V|, m=|E|. Its incidence matrix S has column s_e=1_head-1_tail. Fix r_e>0 and define the edge difference map T by

    (T x)_e = r_e x_tail(e) - x_head(e).

The unknown positive kinetic vector is c in (0,infinity)^E. A known control z>0 changes it to c*z coordinatewise, retaining each forward/backward ratio r_e. The Markov generator in column convention is

    Q_c = S C T,       C=diag(c).

Every such generator has a unique positive stationary vector pi_c of sum one. A static experiment at z reports pi_(c*z). In particular a single-edge intervention with a fixed t>0, t!=1 changes z_e=t and all other z_f=1. Each experiment starts from the same baseline kinetics, rather than accumulating interventions.

A block means a cycle-matroid component: a maximal edge set in which any two edges are connected by a chain of common simple cycles. For a simple graph the nontrivial blocks are its 2-vertex-connected edge blocks, and every bridge is a singleton block. A block is driven if some oriented simple cycle in it has nonzero sum of log r_e; otherwise it is an equilibrium block. Let A be the union of driven blocks and Z=E\A. Let B be the number of driven blocks and

    g = sum over driven blocks B0 of (|E(B0)|-|V(B0)|+1).

No parameter on Z is to be identified. On each driven block the natural unavoidable symmetry is a common positive multiplier of all its c_e.

## T2. Permanent zero currents are exactly equilibrium blocks

**Lemma T1 (permanent zero currents).** An edge e has (T pi_c)_e=0 for every c>0 if and only if e belongs to Z. Every edge of a driven block has a nonzero residual for some positive c. There is a dense open set of c>0 on which all edges in A have nonzero residual simultaneously.

**Proof.** Any circulation S j=0 is a sum of cycle circulations and hence restricts to a circulation on each block; bridges carry zero current. On an equilibrium block choose p_v>0 with r_e p_tail=p_head. This choice is possible because all cycle products equal one. Write x_v=p_v y_v. Its currents are

    j_e = c_e p_head (y_tail-y_head).

The block restriction of stationarity gives a positive-conductance harmonic equation at every vertex of this connected block. The maximum principle forces y constant, so every edge residual is zero, regardless of outside blocks and all positive c.

For the converse, fix an edge e of a driven nontrivial block. There is a nonzero-affinity simple cycle containing e. To justify this last assertion, suppose all simple cycles through e have zero affinity. If C is any simple cycle not containing e, 2-vertex connectivity supplies a C-ear P through e: after subdividing e, two internally vertex-disjoint paths from its new degree-two vertex to distinct vertices of C give such an ear. The two cycles formed by P and the two arcs of C both contain e; their oriented difference is C. Thus C also has zero affinity, contradicting that the block is driven. This argument also covers a chord e directly. The elementary two-path fact follows from the absence of a separating vertex.

Take a spanning tree containing C\{e}. Scale its edge rates to one and all other edge rates to epsilon>0. As epsilon decreases to zero, the unique normalized stationary vector tends to the positive detailed-balance vector of that tree: the tree itself remains an irreducible generator, so continuity follows either by its matrix-tree formula or by inversion on the sum-zero subspace. On this tree vector the e residual is nonzero precisely because the cycle affinity is nonzero. Thus it remains nonzero for small positive epsilon.

The matrix-tree formula writes each stationary coordinate as a positive homogeneous polynomial of degree n-1 in c divided by their positive sum. Consequently each residual has a polynomial numerator of degree n-1. For e in A that numerator is nonzero. Its zero set has empty interior, and a finite union of these proper algebraic zero sets does too. The complement is open and dense. QED.

**Block invariance.** If c'_e=lambda_B0 c_e on each driven block B0 and c'_e is arbitrary positive on Z, then pi_(c'*z)=pi_(c*z) for every z>0. Indeed at any stationary x the Z residuals vanish, and each driven-block circulation is merely multiplied by lambda_B0. Each block is internally balanced, so global stationarity is preserved. Uniqueness gives equality of the normalized states.

## T3. One finite intervention gives an exact response direction

Let H={v:sum_v v_v=0}. The restriction of Q_c to H is an invertible map H->H; denote its inverse by R_c. Let x=pi_c and x^(e)=pi_(c*z^(e)), where z^(e)_e=t and z^(e)_f=1 otherwise. Let q=T x and q^(e)=T x^(e).

**Lemma T2 (inherited finite-response identity).** For every edge e,

    x^(e)-x = -(t-1)c_e q^(e)_e R_c s_e.

Moreover x^(e)=x if and only if q_e=0. If q_e!=0 then q^(e)_e!=0 and

    -(x^(e)-x)/((t-1)q^(e)_e) = c_e R_c s_e.

**Proof.** Subtract Q_c x=0 from

    Q_c x^(e)+(t-1)c_e s_e q^(e)_e=0.

The difference x^(e)-x lies in H, giving the identity. If q_e=0, x is stationary also after the perturbation and uniqueness gives equality. Conversely equality forces (t-1)c_e s_e q_e=0, hence q_e=0. If q^(e)_e=0, the new state is stationary under Q_c too and therefore equals x, reducing to the preceding equivalence. QED.

This is an exact finite-intervention identity for any positive t!=1. It is not a truncation of a derivative expansion. The general exact finite barrier-response identity is inherited, not claimed as new; see Bao–Liang [P2]. The direct algebra above records the exact convention needed for the identification proof.

## T4. Full-response equivalence and a simple finite design

**Theorem T3 (complete observational equivalence).** Call a baseline activated if q_e!=0 for every e in A. If x and all activated-edge single-intervention states are observed, a positive candidate d agrees with these observations exactly when it has the block form in Section T2.

For necessity let D=diag(d), and use the baseline equation Q_d x=0. Subtraction of the candidate's perturbed equation, followed by Lemma T2, gives

    Q_d R_c s_e = (d_e/c_e) s_e       (e in A).

For any simple cycle in a driven block, its incidence columns have a one-dimensional dependence space, with all signed coefficients nonzero. Apply Q_d R_c to that unique cycle dependence. It follows that d_e/c_e is constant around the cycle; chains of cycles force a common ratio on the block. The block invariance already proved gives sufficiency.

Consequently equality of the entire response functions z -> pi_(c*z) and z -> pi_(d*z) has exactly the same characterization. For the nontrivial direction choose a positive z for which c*z is activated using Lemma T1, and apply the preceding finite test at that shared control; the candidate ratios (d_e z_e)/(c_e z_e) are d_e/c_e.

## T5. A compressed cotree design

The previous all-edge experiment list can be reduced from |A| interventions to exactly g-B interventions. Work separately in each driven block. Because every block restriction is internally balanced, the global measured state can be restricted to its vertices and renormalized to sum one; it is the stationary state of the block generator. Arbitrary state-dependent normalization factors do not affect spans of current vectors.

Fix a driven block with n0 vertices, m0 edges, and cycle rank g0=m0-n0+1. Choose any spanning tree F, write K=E(B0)\F for its cotree, and let pi_F be the normalized positive equilibrium state on the oriented tree with ratios r. Since the block is driven, some e0 in K satisfies

    (T pi_F)_e0 != 0.

Indeed the non-tree residuals are exactly the fundamental-cycle affinity tests, and their simultaneous vanishing would make the full block detailed balanced. Choose one such e0 using only G and r. No unknown kinetic parameter is needed for this choice.

At an activated baseline, apply the fixed multiplier t independently to each edge in K\{e0}, one experiment per edge. The baseline plus these g0-1 intervention states identifies all block kinetic ratios.

**Proof.** On this block define the edge-space operator

    P = I - C T R_c S.

This cycle-response projection is an established tool, not an original projection construction; see Aslyamov–Esposito [P1]. It is a projection onto ker S: S P=0, P acts as the identity on ker S, and P annihilates C T(H). The vectors P 1_e for e in K form a basis of ker S. To see independence, suppose w supported on K has P w=0. Then w=C T v for v in H. Its tree coordinates vanish, so (T v)_f=0 for every tree edge f. Thus v is a scalar multiple of the strictly positive tree-equilibrium vector. As v has sum zero, v=0 and w=0. There are |K|=g0 such vectors, proving the basis claim.

Let j=C T x be the baseline current and j^(e)=C diag(z^(e)) T x^(e) the new current. Lemma T2 gives the exact current identity

    j^(e) = j + alpha_e P 1_e,
    alpha_e=(t-1)c_e (T x^(e))_e.

Every tested alpha_e is nonzero by activation. Also

    j = P C T pi_F
      = sum_{e in K} c_e (T pi_F)_e P 1_e.

For the first equality, pi_F-x is in H and Q_c(pi_F-x)=Q_c pi_F; applying R_c proves it. The coefficients on the tree vanish by definition. The coefficient at e0 is nonzero. Therefore the current vectors j and j^(e), e in K\{e0}, span the entire g0-dimensional cycle space.

Now suppose d>0 reproduces these same states. In each experiment its current equals diag(d/c) times the true current, because the known intervention multipliers cancel in the ratio. Every such candidate current is balanced. Hence diag(d/c) maps the span of the true experiment currents, namely ker S, into ker S. The diagonal stabilizer of a representable matroid is a classical result [P3]. Here its elementary graphic instance suffices: a diagonal map preserving the cycle space has constant diagonal on every simple cycle: apply it to that cycle's signed unit circulation, and at each of its vertices conservation forces equality of the two incident cycle multipliers. Block cycle connectivity then gives one common multiplier. Block invariance gives the converse. QED.

**Theorem T4 (compressed finite identification).** Given an activated baseline, one baseline full-state measurement and g-B known single-edge finite interventions suffice to identify every driven-block kinetic vector up to one positive block scale. Every equilibrium-block edge remains entirely unidentifiable, even from all positive static controls. The experiment edges and excluded cotree edges are computed from G and r alone. For each block, it is enough that the tested cotree edges have nonzero baseline residual; requiring activation of all A is a simple sufficient condition.

**Linear reconstruction.** For every observed normalized full state x^(k) and known multiplier z^(k), form

    A_k = S diag(z^(k)) diag(T x^(k)).

Stack the A_k. Candidate kinetics satisfy A d=0 and d>0. The kernel is exactly

    span { c restricted to B0 : B0 driven } + span {unit vectors on Z}.

Its dimension is B+|Z|. To justify the claim for arbitrary real kernel vectors, add a sufficiently small real multiple of such a vector to the positive true c; the positive-candidate characterization then forces the vector into the displayed linear space. Conversely each displayed vector annihilates every data block by block balance or permanent zero residuals. Thus the identifiable parameters are recovered by linear algebra, with one normalization per driven block. The rank is m-B-|Z|. This is not a nonlinear statistical fitting statement.

## T6. Obtaining an activated baseline without infinitesimal control

**Theorem T5 (observable finite-grid activation).** The unknown physical baseline c may have accidental zero currents on edges of driven blocks. Fix an integer M>=1. Choose each anchor multiplier z_e independently uniformly from {1,...,M}, then measure x=pi_(c*z). Accept the anchor only when (T x)_e!=0 for all e in A, a condition calculable from the measured state and known ratios.

For each e in A, the numerator of (T pi_(c*z))_e is a nonzero polynomial in z with total degree at most n-1. The elementary grid polynomial bound (Schwartz-Zippel) therefore gives

    Pr(anchor rejected) <= |A|(n-1)/M.

Taking M>=2|A|(n-1) gives acceptance probability at least one half, independently of the unknown positive c. Independent repeated anchor trials have expected count at most two, and the probability that k trials all fail is at most 2^(-k). Rejected measurements must be counted; they are not free. Once accepted, all compressed interventions are relative to this known anchor. Dividing reconstructed c*z by the known z recovers the same block ratios of c.

This is an exact arithmetic/genericity guarantee. A tiny nonzero residual can be practically unstable in noisy data; it is not asserted that this procedure has a uniform noise margin or bounded physical equilibration time.

## T7. Sharp worst-case number of single-edge interventions

**Theorem T6 (sharp worst-case single-edge count).** The g0-1 count cannot be improved uniformly over all simple driven blocks of cycle rank g0 when the experiment class consists of individual edge multipliers relative to the same baseline, with exact full stationary-state observation. This statement allows adaptive edge choices and arbitrary positive multiplier values. It does not claim optimality against multi-edge interventions, time-series observations, or interventions on thermodynamic ratios.

For g0>=2 take g0+1 internally vertex-disjoint length-two paths from s to t. Write each path as s-v_i-t. Only one path has a nonunit ratio on one edge; every edge on the remaining g0 paths is passive. The graph is simple, has n0=g0+3, m0=2g0+2, and cycle rank g0; it is one driven block. A passive path with rates a_i on s-v_i and b_i on v_i-t satisfies

    x_vi=(a_i x_s+b_i x_t)/(a_i+b_i),
    I_i = G_i(x_s-x_t),       G_i=a_i b_i/(a_i+b_i)>0.

Scaling both rates of a path by lambda_i leaves its internal interpolation formula unchanged and multiplies G_i by lambda_i. The single driven path guarantees x_s!=x_t, so this family has an activated baseline.

If fewer than g0-1 individual edges are ever perturbed, at least two passive paths, say i and j, remain completely untouched. Change their baseline rates by common within-path factors

    lambda_i=1+epsilon,
    lambda_j=1-epsilon G_i/G_j,

with a nonzero epsilon small enough for both to stay positive. This leaves the sum of their effective conductances exactly unchanged and leaves both internal interpolation formulas unchanged. In every performed experiment, all other edge parameters are the same and the two selected paths are unperturbed. Their combined terminal current is therefore unchanged at every terminal concentration pair. The terminal balance equations, all path internal concentrations, and final normalization are identical under the two kinetic vectors. Thus every observed full stationary state is identical, but the kinetic vectors are not related by a common block scale.

For an adaptive procedure, choose the two untouched paths after following its transcript on the first kinetic vector. The constructed alternative reproduces every preceding observation, so it induces the same successive choices and transcript. This is a deterministic adaptive lower bound. Conditional-seed ambiguity also obstructs transcript-certified uniqueness, but it is not asserted to prove a bounded-error randomized lower bound.

Glue such blocks at articulation vertices to obtain the additive lower bound sum_B0(g_B0-1). If fewer total experiments are used, some block receives fewer than its own lower bound. The within-block ambiguity preserves its stationary ratios and thus the complete global stationary distribution in every experiment. This matches Theorem T4 in the worst case.


## T8. A posteriori deterministic error certificate

Fix a finite static design that identifies the driven-block rates up to their common block scales. It may be the cotree design after an activated anchor. Rates below are relative to that anchor; the known anchor multipliers can subsequently be divided out. Let A be the set of driven edges and let B_* be the number of driven blocks. If B_*=0, all rates are observationally invisible and there is no identifiable vector to estimate, so suppose B_*>0.

Normalize the unknown driven rates separately by

    sum_{e in block B} c_e = 1.

This is an observational gauge: it does not add an experimentally known absolute timescale. Equilibrium-block rates are ignored, since their exact residuals are identically zero in all experiments. For full incidence columns s_e, fixed ratios r_e, experiment multipliers z_e^(k), and exact stationary probabilities x^(k), define the matrix formed by stacking

    A_k = S_A diag(z_A^(k)) diag((T x^(k))_A),
    (T x)_e = r_e x_tail(e) - x_head(e).

The exact kernel consists of one true-rate vector on each driven block. Let

    H_0 = {v in R^A : sum_{e in B} v_e=0 for every driven block B},
    sigma = min { ||A v||_2 : v in H_0, ||v||_2=1 }.

If H_0 is nonzero, the finite-identification theorem gives sigma>0: a kernel vector on H_0 would be a blockwise multiple of c with zero block sums, hence zero. The unit sphere in H_0 is compact. (In the vacuous zero-dimensional case there is no estimation error.)

Assume the observed vector in each experiment has coordinate error at most delta. It need not itself be a stationary vector. Form A_tilde by the same formula. Then

    ||A_tilde-A||_2 <= epsilon = C_design delta,
    C_design^2 = sum_{k,e in A} ||s_e||_2^2 (z_e^(k))^2 (r_e+1)^2.

For the full incidence matrix of a simple graph, ||s_e||_2^2=2. The bound follows from the entrywise edge-difference error |(T(x_tilde-x))_e| <= (r_e+1)delta, followed by the Frobenius bound on operator norm.

Choose any global minimizer c_hat of ||A_tilde d||_2 over the product of closed block simplices

    d_e >= 0,   sum_{e in B} d_e=1 for every driven block B.

Such a minimizer exists by compactness. It is a convex quadratic optimization problem. A zero estimate on some edge is permitted as an estimator output; it does not reclassify the true physical model as allowing zero rates.

**Theorem T7 (conditional error certificate).** Under the preceding assumptions,

    ||c_hat-c||_2 <= 2 sqrt(B_*) epsilon / sigma.

Let sigma_tilde be the least singular value of A_tilde restricted to H_0. If sigma_tilde>epsilon, the entirely data-dependent bound is

    ||c_hat-c||_2 <= 2 sqrt(B_*) epsilon / (sigma_tilde-epsilon).

**Proof.** Every vector in the product of block simplices has Euclidean norm at most sqrt(B_*). Since A c=0, optimality gives

    ||A_tilde c_hat||_2 <= ||A_tilde c||_2 <= epsilon sqrt(B_*).

Thus

    ||A(c_hat-c)||_2 = ||A c_hat||_2
       <= ||A_tilde c_hat||_2 + epsilon ||c_hat||_2
       <= 2 epsilon sqrt(B_*).

The difference is in H_0, so the defining lower bound for sigma proves the first inequality. For each unit vector in H_0, the two residual norms differ by at most epsilon; taking infima yields |sigma_tilde-sigma|<=epsilon. The stated positive lower bound on sigma proves the second inequality. QED.

The perturbation inequality and constrained least squares are standard linear-algebra tools; the model-specific content is the proved exact nullspace and the measurable coefficient matrix that make this certificate apply to the complete identifiable kinetic vector. No claim of uniform conditioning follows from exact nonzero currents or graph topology alone.

## T9. No uniform accuracy over all positive rates for a fixed finite schedule

Consider the three-vertex triangle with passive path s--a--t and driven edge s->t of a fixed ratio rho>0, rho!=1. The two passive ratios are one. Compare the two strictly positive rate vectors, in the order (s-a,a-t,s-t),

    c^(epsilon) = (1/4, 3/4, epsilon)/(1+epsilon),
    d^(epsilon) = (3/4, 1/4, epsilon)/(1+epsilon),
    0< epsilon<=1.

The normalization fixes the one driven-block timescale gauge. Their Euclidean distance is 1/(sqrt(2)(1+epsilon)), at least 1/(2 sqrt(2)). They are therefore separated identifiable kinetic vectors, not representatives of the same block scale. The triangle is a single driven cycle. Every positive epsilon has a nonzero cycle current, so all its edges are activated without a genericity qualification.

**Theorem T8 (no prior-independent uniform modulus).** For every fixed finite list of positive static intervention vectors z^(1),...,z^(L),

    max_k ||pi_(c^(epsilon)*z^(k))-pi_(d^(epsilon)*z^(k))||_infinity -> 0

as epsilon tends to zero, while the displayed rate-vector separation stays bounded below. Consequently no inverse map based on this design has a uniform continuity modulus tending to zero over all strictly positive normalized kinetics of this fixed driven triangle. Under coordinatewise deterministic observation error delta>0, no estimator has uniformly vanishing worst-case kinetic error as delta decreases to zero.

**Proof.** The common overall factor 1/(1+epsilon) does not affect a stationary distribution. For any one fixed positive z^(k), set epsilon=0 in the remaining generator. The passive path remains connected and has equal forward/backward ratios on both edges, independently of the values 1/4,3/4 and the intervention multipliers. Its unique normalized stationary probability is (1/3,1/3,1/3). The matrix-tree expression has a positive denominator at this connected passive-tree limit, so both families of stationary probabilities converge to that same vector. Finitely many experiments give the asserted maximum convergence.

If a uniform inverse modulus existed, the observation convergence would force the two rate vectors to approach one another, contradicting their fixed separation. For the deterministic-error formulation, fix delta>0 and choose epsilon small enough that the two exact observation arrays differ coordinatewise by at most 2delta. Their coordinatewise midpoint is consistent with both physical models within error delta. Every estimate from that common array is at Euclidean distance at least half the separation from at least one of the two models, hence at least 1/(4 sqrt(2)) for this choice. QED.

This statement concerns each fixed finite schedule. It does not rule out data-adaptive arbitrarily large interventions, extra prior lower bounds on rates, timing data, or a guarantee conditional on an observed positive singular-value margin. It shows why exact all-positive identifiability and finite measurement count alone cannot support a uniform finite-precision claim.

# Part S. Sparse noisy joint observations

## S1. Fixed physical network and observation problem

For an integer g >= 3, let G_g have terminals s,t and private vertices a_i,b_i,c_i, i=1,...,g. Its edges are s--t and, for each i,

    s--a_i, a_i--t, s--b_i, b_i--t, a_i--c_i, c_i--b_i.

Orient the drive s -> t and fix its forward/reverse rate ratio to 2^(-16). Every other edge ratio is one. Each reversible edge pair has an arbitrary independent, finite, strictly positive multiplier. There is one fixed nonzero drive, not g separate drives.

Use dimensionless log coordinates z_v = log_2(x_v/x_t), with z_t=0, and denote z_s by v, z_{a_i} by alpha_i, z_{b_i} by beta_i, and z_{c_i} by gamma_i. The exact attainable set R_g is

    0 < v < 16,
    0 < alpha_i < v,  0 < beta_i < v,

and, for every i, exactly one of

    alpha_i < gamma_i < beta_i;
    beta_i < gamma_i < alpha_i;
    alpha_i = beta_i = gamma_i.

The last alternative retains zero current with positive rates. This is the inherited exact-domain theorem, in log_2 units. It is not counted again as a new result.

Let L be a rational measurement matrix and y a rational observed vector. Define

    D_g(L,y) = inf { ||Lz-y||_infinity : z in R_g }.

The decision problem **positive-rate measurement consistency** asks whether there exists z in R_g with ||Lz-y||_infinity <= 1. An affine log measurement is a monomial concentration-ratio probe with a fixed calibration offset absorbed into y. The problem has one unknown common stationary state, not an independently selected state for each measurement.

The fixed family G_g is planar and has treewidth exactly three. A width-three tree decomposition has one central bag {s,t}, bags {s,t,a_i,b_i} attached to it, and bags {a_i,b_i,c_i} attached to their corresponding four-vertex bags. Each individual module together with s--t is a subdivision of K4, so treewidth is at least three. Planarity follows by embedding each pair of s--t paths through a_i and b_i consecutively and drawing the a_i--c_i--b_i path in the intervening face. Every nonterminal degree is at most three. These are properties of the physical network, not of the measurement-incidence graph.

## S2. The theorem

**Theorem S (strong NP-completeness and a fixed precision gap).** Positive-rate measurement consistency is strongly NP-complete already on the above fixed single-drive planar, treewidth-three network family. Hard instances have 2g+q+1 observations, where q is the number of clauses of an exact-three-literal Boolean formula. Every row of L has at most three nonzero entries; all coefficients belong to {4, 1/8, -1/8}; every target belongs to {-1,0,1,2,24,32}. All physical biases and all numerical measurement coefficients are constants independent of the formula size.

More precisely, a polynomial construction from exact-three-literal CNF formulas Phi gives the promise separation

    Phi satisfiable   => D_g(L_Phi,y_Phi) <= 7/8,
    Phi unsatisfiable => D_g(L_Phi,y_Phi) >= 20/19.

In the satisfiable case the upper bound has an explicit finite, strictly positive rational rate realization of polynomial encoding length. In the unsatisfiable case every attainable state has residual strictly greater than 20/19; the infimum need not be attained.

The same reduction shows that every constructed observation box passes the ideal scalar-window/convex-hull relaxation:

    inf { ||L_Phi z-y_Phi||_infinity : z in conv R_g } <= 1/2.

Thus noisy simultaneous consistency can remain computationally difficult even though exact membership of a completely specified state in this network family is checked by O(g) comparisons, the network has only one drive and bounded treewidth, and the entire family of valid affine thermodynamic windows admits a state consistent with the data box.

### Scope of the complexity claim

NP-completeness concerns the existential decision problem at threshold 1, not an unqualified claim that testing D_g <= 1 is in NP at all possible nonattained boundary instances. The promise gap is stated for the infimum and is unaffected by nonattainment. No exponential measurement-number, unknown-rate lower bound, noisy-sample lower bound, dynamic-control result, or hardness for coordinate-only probes is claimed. The sparse rows, not the physical graph, carry the clause-incidence structure.

## S3. Construction

Start with an exact-three-literal CNF formula Phi on variables X_1,...,X_g. Each clause has three distinct variables and contains no complementary pair; this standard restricted 3SAT problem is NP-complete. Unused variables may be added so g >= 3. A literal is encoded by a sign sigma=+1 for X_i and sigma=-1 for its negation.

The observations are:

1. One terminal row: 4v, target 32.
2. For every i, one row 4(alpha_i+beta_i), target 32.
3. For every i, one row 4 gamma_i, target 24.
4. For a clause C with signed variables (i_1,sigma_1), (i_2,sigma_2), (i_3,sigma_3), one row

       L_C z = (sigma_1 beta_{i_1}+sigma_2 beta_{i_2}+sigma_3 beta_{i_3})/8,
       y_C   = (1+sigma_1+sigma_2+sigma_3)/2.

Writing w_i=beta_i-4, its signed residual is

       L_C z-y_C = (sum_{j=1}^3 sigma_j w_{i_j}-4)/8.

The target values for clause rows are -1,0,1,2. The construction uses O(g+q) constant-size entries and leaves the physical graph and its biases independent of all clause signs and incidences.

## S4. Satisfiable formulas: exact physical witnesses

Given a satisfying assignment tau_i in {-1,+1}, where +1 means true, choose

    v=8,  alpha_i=4-3 tau_i,  beta_i=4+3 tau_i,  gamma_i=6.

If tau_i=+1, the module values are (alpha,beta,gamma)=(1,7,6), and alpha< gamma< beta. If tau_i=-1, they are (7,1,6), and beta< gamma< alpha. All alpha and beta values lie strictly between zero and v. Hence the point lies in R_g.

The terminal and module-sum/center rows have residual zero. In a satisfied clause the three truth signs sigma_j tau_{i_j} sum to -1,1,or3, so sum sigma_j w_{i_j} is -3,3,or9. Its absolute row residual is respectively 7/8,1/8,or5/8. Therefore the full residual is at most 7/8.

The corresponding concentrations are rational integers:

    x_t=1, x_s=256, x_{c_i}=64,
    (x_{a_i},x_{b_i})=(2,128) or (128,2).

For completeness the positive rates can be given without invoking an unspecified realization oracle. Set q_i=sign(x_{a_i}-x_{b_i})=-tau_i. In the six reference orientations

    s->a_i, a_i->t, s->b_i, b_i->t, a_i->c_i, c_i->b_i,

prescribe currents

    ((3+q_i)/2, (3-q_i)/2, (3-q_i)/2, (3+q_i)/2, q_i, q_i).

They conserve current at the three private vertices, have the strict signs of the respective passive concentration differences, and have net source flow 3. On each passive edge choose its common forward/reverse rate to be current divided by the corresponding oriented concentration difference. Each is a finite positive rational. Choose the driven edge's reverse rate

    c_0 = 3g/(1-2^(-16)*256) = 256g/85,

and its forward rate c_0*2^(-16). Its current is -3g, balancing all modules. The integers in these rational rates have O(log g) bits. Normalizing x preserves stationarity and all measured concentration ratios.

## S5. Unsatisfiable formulas: the uniform gap

Suppose, toward a contradiction, that some z in R_g has full residual r <= 20/19. Put delta=r/4; thus 0 <= delta <= 5/19. The first three kinds of rows imply

    |v-8| <= delta,
    |alpha_i+beta_i-8| <= delta,
    |gamma_i-6| <= delta.

The equality branch alpha_i=beta_i=gamma_i is impossible. It would require both alpha_i+beta_i >=12-2delta and alpha_i+beta_i <=8+delta, hence delta>=4/3, contrary to delta<=5/19.

Each module therefore chooses one of the two strict branches. Declare X_i true if alpha_i< gamma_i< beta_i and false if beta_i< gamma_i< alpha_i. These choices are separated from beta_i=4:

- On the true branch, beta_i>gamma_i>=6-delta, so w_i>2-delta>0.
- On the false branch, alpha_i>gamma_i>=6-delta and alpha_i+beta_i<=8+delta, so beta_i<2+2delta and w_i<-2+2delta<0.

An unsatisfiable Phi has at least one clause false under this assignment. For a false positive literal, sigma_i w_i=w_i<-2+2delta. For a false negative literal, sigma_i w_i=-w_i<-2+delta<=-2+2delta. Summing all three gives

    sum_C sigma_i w_i < -6+6delta = -6+(3/2)r.

But the clause measurement's lower error bound says

    sum_C sigma_i w_i >= 4-8r.

These are incompatible because

    -6+(3/2)r <= 4-8r  whenever r <= 20/19.

The strict inequality in the first bound also excludes r=20/19. Every genuine positive-rate state consequently has residual greater than 20/19, proving the infimum bound. No assumed kinetic lower or upper bound, limiting zero edge, or numerical rank test enters the argument.

## S6. Membership in NP

On G_g, selecting one of the three alternatives of each module turns exact attainability into a conjunction of rational affine equalities and strict inequalities, together with 0< v<16 and the terminal bounds. The measurement box adds rational weak linear inequalities. Any feasible branch has a rational feasible point with polynomial encoding length.

Here is a self-contained certificate argument. Replace every strict inequality l(z)>0 by l(z)>=eta, impose 0<=eta<=1, retain all affine equalities and weak measurement inequalities, and include the redundant closed bounds 0<=all coordinates<=16. Any genuinely feasible point gives a feasible eta>0 by taking the minimum of its finitely many positive slacks and 1. The resulting compact rational polytope has a positive maximum eta. Its maximizing face contains a vertex, determined by a full-rank subsystem of active constraints in the affine hull. Cramer's rule and the determinant bound show that all vertex coordinates have polynomial bit length in the number of variables and the input coefficient length. This rational z, together with its module-branch choices, is a polynomial certificate. Direct rational arithmetic verifies the affine box and every exact strict/equality condition; inherited Theorem A then guarantees finite strictly positive physical rates.

This proves NP membership of positive-rate measurement consistency on the fixed graph family. The gap reduction from 3SAT proves NP hardness with constant numerical data; hence strong NP-completeness.

## S7. All scalar information still admits the data

Let z^+ use tau_i=+1 for every module and let z^- use tau_i=-1 for every module, irrespective of Phi. Both are exact finite-positive-rate states by the witness construction. Their midpoint z^0 has

    v=8, alpha_i=beta_i=4, gamma_i=6.

Thus z^0 lies in conv R_g. The terminal/module rows have residual zero. Every clause has w_i=0 at z^0 and therefore signed residual -1/2. Consequently

    ||L_Phi z^0-y_Phi||_infinity = 1/2  (for a nonempty formula).

Every strict or weak affine inequality valid on R_g is valid at this actual finite convex combination. Hence even the complete ideal family of affine thermodynamic windows admits a data-consistent state, including on all unsatisfiable instances. This is a uniform false-positive guarantee for the ideal convex relaxation, not a claim about a particular finite probe-enumeration implementation.

## S8. Sharpness of the universal 20/19 lower gap

The constant 20/19 cannot be raised for this reduction without additional restrictions on Phi. Take three variables and all eight three-literal clauses, one excluding each Boolean assignment. This formula is unsatisfiable. For any r>20/19 sufficiently close to 20/19, set

    delta=r/4, epsilon=(19r-20)/12,
    v=8,
    gamma_i=6-delta,
    alpha_i=gamma_i+epsilon,
    beta_i=8+delta-alpha_i=2+2delta-epsilon.

For example it is enough to take 20/19< r<=11/10. These obey 0< beta_i< gamma_i< alpha_i< v, so they are genuine attainable states. The gamma and module-sum rows have residual exactly r. All w_i are negative and equal; among the eight clauses the largest absolute residual is the all-positive clause. Its numerator magnitude is

    4+3|w_i| = 10-(3/2)r+3epsilon
              = 5+(13/4)r,

which is at most 8r exactly when r>=20/19. Every clause residual is therefore at most r, and the complete residual is exactly r. Taking r down to 20/19 proves D_g=20/19 for this unsatisfiable formula. The endpoint is not attained in R_g: the limiting alpha=gamma is unequal to beta, violating the exact zero-current alternative. This sharpness statement is deliberately about the infimum.

## S9. Approximation consequence and boundaries

The gap also has the following precise finite-encoding consequence. Fix a rational approximation factor c with 1<=c<160/133. Suppose an algorithm takes the rational observation instance and a positive rational allowance eta, runs in time polynomial in their binary encoding lengths, and returns a rational log-state z in the exact attainable domain with

    ||L z-y||_infinity <= c D_g(L,y)+eta.

The output's domain membership and residual are directly checkable by the strict/weak linear conditions in S1. Choose a fixed rational eta with 0< eta<20/19-7c/8. On satisfiable reduction instances the returned residual is strictly below 20/19; on unsatisfiable instances every attainable state has residual strictly above 20/19. Hence such a polynomial algorithm implies P=NP. The positive allowance explicitly accommodates a nonattained infimum; no exactly optimal state is presumed to exist.

Likewise, fix a rational error bound 0<=gamma<27/304. A polynomial algorithm returning a rational number d_hat with |d_hat-D_g(L,y)|<=gamma would distinguish the two promise cases by comparison with 293/304, the midpoint of 7/8 and 20/19. These are finite-encoding optimization consequences of the proved gap, not statistical minimax sample-complexity claims.

The new result does not claim that a single observed complete state is difficult to verify; that remains easy. It does not claim coordinate-only observation hardness, nor that topology treewidth bounds the complexity of an arbitrary measurement hypergraph. Precisely the lost common-state correlation and the freedom to ask sparse simultaneous monomial probes carry the Boolean constraints. The imposed probes are physically well-defined affine chemical-potential observables, but no experimental implementation or finite-sample noise model is being assumed.

The independent source comparison is summarized in Section 0.1 and the source audit; it is limited to the obtained primary material. The reduction uses standard 3SAT hardness and linear-polyhedron certificates. Its contribution is the exact placement of that hardness, fixed precision promise, and complete scalar-window false-positive property inside this particular single-drive finite-positive-rate thermodynamic model, with explicit rational rates and bounded physical graph treewidth.

# New primary references and access scope

[P1] T. Aslyamov and M. Esposito. General Theory of Static Response for Markov Jump Processes. Physical Review Letters 133, 107103 (2024). DOI [10.1103/PhysRevLett.133.107103](https://doi.org/10.1103/PhysRevLett.133.107103). Author full text, including equations (6)–(9) and Appendix E, obtained and compared.

[P2] R. Bao and S. Liang. Nonlinear Response Identities and Bounds for Nonequilibrium Steady States. [arXiv:2412.19602v6](https://arxiv.org/abs/2412.19602), 2 March 2026. Full 28-page author version obtained; finite symmetric-edge identities compared. No unverified journal publication is assigned.

[P3] G. Denham. Toric and tropical compactifications of hyperplane complements. Annales de la Faculte des Sciences de Toulouse 23(2), 297–333 (2014). DOI [10.5802/afst.1408](https://doi.org/10.5802/afst.1408). Full text obtained; Proposition 2.12 and equation (2.3) give the diagonal stabilizer by matroid components.

[P4] R. Bebon and T. Speck. Mutual Linearity Is a Generic Property of Steady-State Markov Networks. Physical Review Letters 136, 137401 (2026). DOI [10.1103/jcm3-57d8](https://doi.org/10.1103/jcm3-57d8). Official metadata and available full-text probability-response arguments checked.

[P5] T. Gross and N. Bluethgen. Identifiability and experimental design in perturbation studies. Bioinformatics 36, i482–i489 (2020). DOI [10.1093/bioinformatics/btaa404](https://doi.org/10.1093/bioinformatics/btaa404). Full eight-page author-hosted article obtained; model, local-response identifiability and experimental-design sections compared.

[P6] M. Bodirsky, P. Jonsson and T. von Oertzen. Essential convexity and complexity of semi-algebraic constraints. Logical Methods in Computer Science 8(4:5), 1–25 (2012). DOI [10.2168/LMCS-8(4:5)2012](https://doi.org/10.2168/LMCS-8(4:5)2012). Full paper obtained; Section 3 and Theorems 5.2/5.4 compared. General real-linear SAT hardness is credited to this literature.

[P7] S. Liang, P. De Los Rios and D. M. Busiello. Thermodynamic Space of Chemical Reaction Networks. Physical Review X 16, 041026 (2026). DOI [10.1103/g875-ldn5](https://doi.org/10.1103/g875-ldn5). Official 27-page full text obtained; physical model, probe uses and stated open directions compared.

[P8] R. M. Karp. Reducibility among combinatorial problems. In Complexity of Computer Computations, 85–103 (1972). DOI [10.1007/978-1-4684-2001-2_9](https://doi.org/10.1007/978-1-4684-2001-2_9). Standard 3SAT NP-completeness is the external complexity starting point; publisher metadata checked. The usual distinct-three-variable, no-complementary-pair restriction is used.

These references identify inherited results and the checked comparison scope. The complete 1983 Gilstein–Leamer WLS paper, cited in the retained foundations, remained unavailable; no claim that its unread sections lack an earlier result is made. The new kinetic-intervention experiment and sparse-data statements are separately compared with the more direct response, inverse-network and constraint-complexity sources above.

# Retained mathematical foundations: earlier Parts A and B

The following body retains the preceding cumulative manuscript's statements and proofs. Numbered statements in these Parts A and B retain their original local labels.

# Part A. Quantitative joint certification

## Abstract

Fix all forward/backward rate ratios of a finite reversible first-order reaction network and vary its independent finite, strictly positive kinetic multipliers. We study the complete attainable stationary log-ratio set, including zero-current states. For a simple network with one driven edge of bias magnitude $h$, $3g+2$ vertices and $6g+1$ edges, we prove an exact representation hierarchy: the minimum number of arbitrary convex covering sets is $2^g$, the minimum number of finite strict/weak affine-conjunction branches is $3^g$, and the minimum integer dimension of a closed mixed-integer convex lift is $g$. The latter is attained by an explicit globally convex second-order-cone construction of linear size. In a specified terminal log gauge and infinity norm, the minimum convex cover allowing one-sided error $\varepsilon$ is exactly $2^g$ for $0\leq\varepsilon< h/4$ and one for $\varepsilon\geq h/4$; the worst scalar-window over-admission distance is exactly $h/4$. The distinction between exact affine branches and closure-tolerant branches is explicit. On general input graphs, deciding whether a specified edge current is strictly positive for all kinetic choices is coNP-complete even for bias labels $0,1$; reversal is NP-complete. Full-domain convexity is in coNP. When a supplied gauge leaves only $k$ nonzero drives, complete forced-sign extraction and convexity recognition are fixed-parameter tractable in $k$, with an $O(nm^2)$ graph algorithm when $k=1$. Earlier fixed-driving convexity, sparse probe, all-driving cactus, and local-obstruction results are reproduced with their full proofs in Part B. These statements concern a specified physical model and representation language; they do not assert exponential membership time, experimental verification, global priority, or completed formal verification.

## A0. Question, model and contribution boundaries

Scalar thermodynamic bounds constrain separate affine observations of a state. A joint attainability question asks whether one finite positive kinetic choice can realize all coordinates simultaneously. The inherited results in Part B show exactly when all valid scalar windows suffice. This part asks how costly the missing joint information can be, how that cost changes with an explicit acceptance error, and whether extracting the requisite forced signs is tractable from the complete network input.

Let $G=(V,E)$ be a finite connected simple graph. Orient each edge, let $S$ be its reduced incidence matrix, and fix
$$
k_e^+=c_e e^{b_e},\qquad k_e^-=c_e,\qquad 0< c_e<\infty.
$$
For a positive stationary concentration vector $x$, use $u_v=\log(x_v/x_o)$ and $u_o=0$. The attainable set is $\mathcal R_G(b)$. Part B, N1 and Proposition 2.2, proves the exact interfaces
$$
u\in\mathcal R_G(b)
\iff \exists j:\ Sj=0,\quad\operatorname{sgn}j=\operatorname{sgn}(b-S^{\mathsf T}u)
\iff u=(SDS^{\mathsf T})^{-1}SDb\quad(D>0\text{ diagonal}).
$$
Sign equality includes zero. A zero-affinity edge carries zero current but still has a positive multiplier. There is no kinetic resource constraint, time-varying control, spatial diffusion, or nonlinear rate law. Each finite positive generator has a unique attracting normalized stationary state, as proved in Part B; no uniform relaxation-time bound is used.

For a set $R$, write $\operatorname{ccv}(R)$ for the minimum number of arbitrary convex sets whose union is exactly $R$. Write $\operatorname{pcc}(R)$ for the corresponding number of finite affine-conjunction sets, allowing strict and weak inequalities, equalities, and finite continuous affine lifts. For $\varepsilon\geq0$, a one-sided cover satisfies
$$
R\subseteq\bigcup_j C_j\subseteq R_\varepsilon,
\qquad R_\varepsilon=\{u:\operatorname{dist}_\infty(u,R)\leq\varepsilon\}.
$$
In particular, $R_0=\overline R$. Exact equality to $R$ and zero-error containment in its closure are different requirements. All accuracy results below fix the reference terminal and this norm.

### Main results at a glance

| Object or task | Exact result | Scope of the statement |
|---|---|---|
| Arbitrary convex cover of $\mathcal R_g(h)$ | $2^g$ | Full finite-positive-rate domain; arbitrary convex merging allowed |
| Exact finite affine branches | $3^g$ | Includes triple-equality strata; continuous affine lifts allowed |
| Closed mixed-integer convex lift | Integer dimension $g$ | Arbitrary integer coordinates in the lower bound; linear-size binary SOC upper bound |
| Convex or affine one-sided approximate cover | $2^g$ below $h/4$, one at or above | Uses $\operatorname{dist}_\infty$ in gauge $u_t=0$; even $\varepsilon=0$ permits closure |
| Scalar-window over-admission | Supremum distance $h/4$ | Same supremum for the convex hull and its closure |
| Specified forced-positive edge | coNP-complete | Unit bias labels suffice; finite positive kinetics |
| Full-domain convexity | In coNP | No matching recognition-hardness claim |
| Complete forced-sign extraction and convexity | FPT in supplied gauge drive count $k$ | Classical fixed-terminal linkage engine; $O(nm^2)$ graph time for one drive |

The new quantitative conclusions use established tools. Weighted-regression images and bounded polyhedral unions were studied by Gilstein and Leamer [J1]. Harmonic orientation chambers, inverse-conductance realizations and single-battery arrangements occur in Abrams--Kenyon [J2] and Lutz [J3]. Convexity-number lower bounds from invisible pairs are classical [J4]; the general mixed-integer midpoint/parity argument is due to earlier convex-representability theory [J5]. A convex set need not be a finite strict/weak affine conjunction [J6]. Thermodynamic directional-feasibility hardness was already proved in a broader stoichiometric model [J7]. We do not count any of these general methods as new. The claims here are the exact, matching counts and sharp error transition in one restricted finite-positive-rate family, together with a full-input computational classification for this model.

Liang, De Los Rios and Busiello's thermodynamic-space result [J8] gives necessary bounds in a broader chemical-network setting and discusses targeted pathways involving driven reactions. Our scalar-window incompleteness does not refute those bounds or attribute a joint-sufficiency claim to that paper. The supplied-drive algorithm addresses a narrower exact problem; it does not replace general elementary-flux-mode analysis. The 1983 weighted-regression paper was available only at abstract level in the present literature check, so absence of a matching result there is not asserted.

## A1. Exact one-drive family and convex-cover complexity

### A1.1. The network and its full domain

Fix an integer g >= 1 and h > 0. Let G_g have common terminal vertices s,t and, for each i=1,...,g, three private vertices a_i,b_i,c_i. The edges are the single driven edge s--t and the six passive edges

    s--a_i, a_i--t, s--b_i, b_i--t, a_i--c_i, c_i--b_i.

Thus |V|=3g+2 and |E|=6g+1; the cycle rank is 3g. The graph is connected and simple. Orient the drive s -> t and give it rate ratio exp(-h). Every other ratio is one. This family has only one nonzero edge bias, independent of g.

Use gauge u_t=0 and write v=u_s, alpha_i=u_{a_i}, beta_i=u_{b_i}, gamma_i=u_{c_i}. Denote the exact positive-rate attainable log-state set by R_g(h).

#### Theorem A: exact full attainable domain

The set R_g(h) consists exactly of the vectors satisfying

    0 < v < h,
    0 < alpha_i < v,  0 < beta_i < v,

and, independently for each i, one of the three alternatives

    alpha_i < gamma_i < beta_i;
    beta_i < gamma_i < alpha_i;
    alpha_i = beta_i = gamma_i.

The equality alternative is required: at equality the two transverse channels have zero current but retain finite strictly positive rates.

##### Necessity

At every interior vertex the stationary equation is the harmonic equation for positive passive conductances. If the terminal concentrations differ, the discrete strong maximum principle puts every interior concentration strictly between the two terminal values: an interior extreme propagates through positive edges to a terminal, and each module is connected to both terminals. If the terminal concentrations agree, all interior values agree with them; the nonzero driven-edge current then has nothing to balance it, so no stationary state results.

Suppose x_s < x_t. Every passive neighbor of s has concentration greater than x_s, so every passive current at s is incoming. The driven current in orientation s -> t equals c_0(exp(-h)x_s-x_t), which is also strictly negative. This contradicts stationarity at s. Therefore x_s > x_t. All passive current incident at s is now outward, so the driven current must be inward. Hence exp(-h)x_s < x_t, equivalently 0 < v < h.

The two neighbors of c_i are a_i and b_i. Its harmonic equation puts x_{c_i} strictly between them if they differ, and equal to their common value otherwise. The logarithm is strictly increasing, so the displayed three alternatives follow.

##### Explicit sufficiency with positive finite rates

Take x_t=1 and x_w=exp(u_w). For each module define q_i=sign(x_{a_i}-x_{b_i}), in {-1,0,1}. In orientations s->a_i, a_i->t, s->b_i, b_i->t, a_i->c_i, c_i->b_i, prescribe the respective currents

    ( (3+q_i)/2, (3-q_i)/2, (3-q_i)/2, (3+q_i)/2, q_i, q_i ).

They conserve current at all three interior vertices, take the exact sign of each passive concentration difference, and give net passive source flow 3 and sink inflow 3. For each nonzero current set its passive multiplier to current divided by the corresponding concentration difference. This is finite and strictly positive. When q_i=0, both transverse differences and currents are zero; choose their multipliers to be one. All four terminal-edge differences are strictly positive and their prescribed currents are positive.

Choose the driven-edge reverse multiplier

    c_0 = 3g / (x_t-exp(-h)x_s).

Its denominator is strictly positive, and its current is -3g. This balances the aggregate passive source/sink current, proving stationarity on the entire graph. Normalization of x scales all currents uniformly and preserves stationarity. No absent channel, infinite rate, or limiting rate is used.

### A1.2. Arbitrary convex covers

For one module let

    K_+ = {(alpha,beta,gamma): alpha< gamma< beta}
          union {(alpha,beta,gamma): alpha=beta=gamma},

and let K_- reverse the strict ordering. Both sets are convex. To check this, write the two oriented successive differences as nonnegative numbers. In K_+ they are either both strictly positive or both zero. A nontrivial convex combination containing a strict point has both differences strictly positive; a combination of only equality points retains equality. The same argument applies to K_-.

For sigma in {+,-}^g, let C_sigma consist of the common strict terminal/hub bounds in Theorem A together with membership in K_{sigma_i} for every module. This is an intersection of inverse images of convex sets under linear maps, hence convex. Theorem A yields

    R_g(h) = union_{sigma in {+,-}^g} C_sigma.

Consequently ccv(R_g(h)) <= 2^g. A half-domain K_+ or K_- is generally NOT an intersection of finitely many weak/strict affine halfspaces: the open-quadrant-plus-origin boundary convention matters. This upper bound is for arbitrary convex covering sets.

#### Theorem B: exact exponential complexity at a fixed drive

Fix h=7 log 2. Then

    ccv(R_g(7 log 2)) = 2^g.

In particular, increasing the number of alternative current patterns costs an exponential number of convex pieces even with a single, fixed-amplitude thermodynamic drive.

##### Rational finite-rate witnesses

Use unnormalized common terminal concentrations x_s=8 and x_t=1/8. Each module independently selects one of

    A: (x_a,x_b,x_c)=(1,4,3/2),
    B: (x_a,x_b,x_c)=(1,1/4,3/8).

Their passive reverse multipliers, in the six-edge orientation used above, are

    A: (1/7, 16/7, 1/2, 8/31, 2, 2/5),
    B: (2/7, 8/7, 4/31, 16, 8/5, 8).

The resulting passive currents are respectively

    A: (1,2,2,1,-1,-1),
    B: (2,1,1,2,1,1).

The drive ratio is 1/128. Set its reverse multiplier to 48g. Its current is 48g(8/128-1/8)=-3g, balancing all g modules. This produces 2^g exactly stationary states with all rates finite and strictly positive. If a g-independent upper bound on witness rates is desired, divide every displayed multiplier including 48g by g; the resulting drive multiplier is 48, every multiplier is at most 48, and stationarity is unchanged. The smallest witness multiplier then decreases with g; no uniform lower rate bound is asserted.

For two different binary words, choose a module where they differ. At the log-coordinate midpoint, that module has concentrations proportional to

    (x_a,x_b,x_c)=(1,1,3/4).

Its vertex c is a strict passive sink. For every allowed positive choice of the two incident multipliers,

    dot x_c = c_ac(1-3/4)+c_cb(1-3/4) > 0.

No other edge is incident to c, so the midpoint is unattainable, independently of all other modules or rates. Therefore any convex subset of R_g contains at most one of the 2^g witnesses. Every convex cover needs at least 2^g members, matching the upper bound.

Theorem A also gives the exact scaling identity R_g(h)=(h/(7 log 2)) R_g(7 log 2). Scalar multiplication is an invertible affine map, so ccv(R_g(h))=2^g for every fixed h>0. The rational realization above is a convenient fixed-amplitude certificate; the general-h realization follows from Theorem A and remains finite and strictly positive.

#### Corollary B1: regular affine description

Let R_g^reg be the subset where alpha_i != beta_i for every i. Then each C_sigma intersect R_g^reg is described by strict affine inequalities. These 2^g nonempty regions form the exact regular attainable domain, and its convex covering number and its minimum number of affine-conjunction disjuncts are both exactly 2^g. The same midpoint witness argument gives the lower bounds.

For the FULL domain, the three local alternatives of Theorem A give a sound complete affine strict/equality DNF with 3^g branches. Section A2 proves this upper bound is minimal. The $2^g$ arbitrary convex cover must not be mistaken for a $2^g$ finite-affine cover of the exact full domain.

### A1.3. Exact exclusion distance and sharp tolerance

Use the l-infinity norm in the fixed gauge u_t=0. Write L=log 2 and Delta=log(4/3). For a witness module,

    common: v=6L, alpha=3L,
    A: beta=5L, gamma=log 12,
    B: beta=L,  gamma=log 3.

If two words differ in a module, its log midpoint is

    alpha=beta=3L, gamma=log 6=3L-Delta.

#### Theorem C: exact midpoint distance

For any two distinct witnesses u^A,u^B from Theorem B,

    dist_infinity((u^A+u^B)/2, R_g(7L)) = Delta/2.

##### Proof

If a point is at l-infinity distance less than Delta/2 from the midpoint, then in any differing module both alpha-gamma and beta-gamma remain strictly positive. Thus c remains a strict sink and the point is unattainable. This proves the lower bound Delta/2.

For an attainable point exactly Delta/2 away, leave the common terminal coordinate and every nondiffering module unchanged. In every differing module set

    alpha=beta=gamma=3L-Delta/2.

All these three values remain strictly between 0 and 6L, and the equality branch of Theorem A applies. Each adjusted coordinate changes by exactly Delta/2, proving attainability at the asserted distance. The rate realization in Theorem A keeps the zero-current transverse channels strictly positive. This proves the exact distance, including attainment of the infimum.

#### Corollary C1: robust convex-cover lower bound

For every 0 <= epsilon < (1/2)log(4/3),

    ccv_epsilon(R_g(7 log 2)) = 2^g.

Indeed, any convex covering set containing two witnesses contains their midpoint, which lies outside R_epsilon by Theorem C. The exact 2^g-piece cover gives the reverse inequality. This conclusion includes certificates allowed to accept a fixed l-infinity neighborhood of the true attainable set. It is not merely a pathology at a zero-width or infinitely precise boundary.

#### Corollary C2: full-dimensional robust witness boxes

Every closed l-infinity box of radius eta=Delta/4 about a witness lies inside its corresponding strict-order chamber. All original strict differences are at least log(3/2), while a difference changes by at most 2eta=Delta/2 < log(3/2); the terminal bound has still larger margin. Midpoints of arbitrary points from two distinct such boxes retain a strict-sink gap at least Delta/2 in a differing module, and hence have distance at least Delta/4 from R_g. Thus the 2^g convex-piece obstruction persists for finite open-volume sets of success states and a uniform error margin.

The norm and coordinates are part of the theorem. No norm equivalence with constants independent of growing dimension is presumed. The result does not establish a noise model for any particular experiment.

Under the preceding h-scaling, the exact witness-midpoint distance becomes h log(4/3)/(14 log 2). Thus the robustness result holds at every positive fixed drive, with an explicitly specified drive-dependent radius that remains independent of g.

#### Theorem C3: sharp approximation threshold

The preceding fixed rational witnesses give a convenient robust certificate. The following stronger threshold specifies the entire approximation transition. For every h>0 and every g>=1,

    ccv_epsilon(R_g(h)) = 2^g,   0 <= epsilon < h/4;
    ccv_epsilon(R_g(h)) = 1,     epsilon >= h/4.

The threshold uses the same l-infinity norm in the gauge u_t=0; it is not claimed invariant under arbitrary gauge changes.

First, the closed convex hull H_g(h) is exactly

    0 <= v <= h,
    0 <= alpha_i,beta_i,gamma_i <= v,
    alpha_i+beta_i-v <= gamma_i <= alpha_i+beta_i,

for every i. For fixed v=d>0, the closure of the one-module attainable set is the union of the two closed order tetrahedra alpha<=gamma<=beta and beta<=gamma<=alpha inside [0,d]^3. Their six distinct vertices are

    (0,0,0), (0,d,0), (0,d,d), (d,0,0), (d,0,d), (d,d,d).

Their convex hull is the displayed cube with its two opposite offending corners cut off. This follows either by direct vertex enumeration of the displayed inequalities or by slicing at alpha,beta. At fixed d, the closure of the full domain is the product of the local closures, and the convex hull of a finite Cartesian product is the product of its convex hulls: combine finite convex representations using product weights. The variable d simply scales that product, with d=0 giving the common origin. These observations prove the formula for H_g(h), including its boundary points as limits of finite convex combinations of points in the original strict domain.

To estimate distance from H_g(h), take a point with terminal coordinate v=d. In a module where gamma is below both hubs, suppose alpha<=beta and put gap=alpha-gamma. The hull constraints give gap<=alpha and gap<=d-beta<=d-alpha. Therefore gap<=d/2. Decrease alpha and increase gamma by gap/2, keeping beta unchanged. The result has alpha=gamma<=beta and lies in the closure of the module domain, at coordinate error at most d/4. If gamma is above both hubs, the symmetric operation decreases gamma and increases the larger hub by half their gap; the same bound follows from gamma<=alpha+beta and gamma<=d. If gamma already lies between the hubs, no change is needed. Performing these operations independently across all modules leaves d unchanged and reaches the closure of R_g(h) within d/4<=h/4. Distances to a set and to its closure agree, so

    H_g(h) subset (R_g(h))_{h/4}.

The single convex set H_g(h) is therefore an admissible cover at every epsilon>=h/4.

For the matching lower bound below h/4, select d with 4epsilon< d< h and then eta with 0< eta< d/4-epsilon. In every module independently choose

    (alpha,beta,gamma)=(eta,d-eta,2eta)

or its alpha/beta swap. Since eta< d/4< d/3, all these states satisfy the strict middle-order condition and are attainable by Theorem A with finite positive rates. Any pair of different binary words has a differing module whose midpoint is

    alpha=beta=d/2, gamma=2eta.

Its distance from the exact attainable set is d/4-eta. For the lower bound, smaller perturbations leave gamma strictly below both hubs. For attainment of the matching distance, set all three coordinates in each differing module to d/4+eta, keeping the other modules and d unchanged. This satisfies the equality alternative of Theorem A. Consequently every such midpoint has distance greater than epsilon from R_g(h). Each convex cover element contained in R_epsilon can contain at most one of the 2^g states. This proves the exponential lower bound. The exact 2^g convex cover supplies the upper bound, completing the phase transition.

Allowing the terminal coordinate d to vary in the metric does not weaken the strict-sink lower bound: that obstruction involves only the three private module coordinates. At epsilon=h/4 the one-piece statement concerns distance, and does not require nearest points of R to exist on every hull boundary.


## A2. Exact affine branches and projected linear descriptions

A not-necessarily-closed (NNC) polyhedron means the solution set of finitely many affine equalities and strict or weak affine inequalities. Coefficients may be arbitrary real numbers. A finite affine certificate is a finite union of such sets; the branch may first be given with any finite number of existential real variables. Fourier--Motzkin elimination, keeping a strict flag when either combined inequality is strict, shows that a finite-dimensional linear projection of an NNC polyhedron is again an NNC polyhedron. Equalities are eliminated first. Thus arbitrary finite continuous linear lifts do not change this branch class.

Let pcc(R) be the minimum number of NNC polyhedra whose union is exactly R. The pieces need not be cells of the residual arrangement, and their coefficients or lifts need not respect the graph sparsity.

**Theorem R1.** For every integer g >= 1 and every h > 0,
$$
\operatorname{pcc}(\mathcal R_g(h))=3^g.
$$
This differs from the arbitrary-convex covering number $2^g$. The regular subset with no triple equality has both covering numbers $2^g$.

**Upper bound.** Choose, independently for each module, one of
$$
\alpha_i<\gamma_i<\beta_i,\quad
\beta_i<\gamma_i<\alpha_i,\quad
\alpha_i=\beta_i=\gamma_i.
$$
Together with $0< v< h$, $0<\alpha_i,\beta_i< v$, these are $3^g$ nonempty NNC polyhedra. The exact kinetic-domain theorem proves that their union is precisely the full attainable set.

**Two-dimensional separation lemma.** Set
$$
K=\{(x,y):x>0,\ y>0\}\cup
  \{(x,y):x<0,\ y<0\}\cup\{(0,0)\}.
$$
Let $Q\subseteq K$ be an NNC polyhedron.

(a) If $0\in Q$, then Q cannot contain $(t_n,t_n^2)$ for an infinite sequence of distinct positive $t_n\to0$. To prove this, write each weak inequality as
$$
A x+B y+C\ge0
$$
and each strict inequality with $>0$; use affine equations separately. Because 0 belongs to Q, weak constraints have $C\ge0$, strict constraints have $C>0$, and equations have $C=0$. An equation valid at infinitely many $(t_n,t_n^2)$ has A=B=0. For a weak constraint active at zero, $A t_n+B t_n^2\ge0$ implies $A\ge0$. Consequently every active weak constraint holds at $(\varepsilon,0)$ for every $\varepsilon>0$, while all finitely many inactive or strict constraints hold there for sufficiently small positive $\varepsilon$. Equations also hold. Hence Q contains $(\varepsilon,0)\notin K$, a contradiction. Reflecting both coordinates proves the corresponding statement for $(-t_n,-t_n^2)$.

(b) No convex subset of K can contain an infinite positive parabolic subsequence and an infinite negative parabolic subsequence. Choose distinct positive t,s from the two subsequences. The convex combination with positive-point weight $s/(t+s)$ is
$$
\frac{s}{t+s}(t,t^2)+
\frac{t}{t+s}(-s,-s^2)
=\left(0,\frac{st(t-s)}{t+s}\right)\notin K.
$$
This contradicts convexity.

**Lower bound.** Fix $d=h/2$, $A=d/2$, and any positive sequence $t_n\downarrow0$ with $t_n+t_n^2< d/2$. For each ternary word
$\sigma\in\{-1,0,1\}^g$, form attainable states $z_\sigma(t_n)$ by
$$
v=d,\quad
\alpha_i=A,\quad
\gamma_i=A+\sigma_i t_n,\quad
\beta_i=A+\sigma_i(t_n+t_n^2).
$$
The exact-domain theorem supplies finite strictly positive rates for every state; the zero symbol is the genuine triple-equality state with positive transverse rates.

Suppose $P_1,\ldots,P_N\subseteq\mathcal R_g(h)$ cover the attainable set. For each word sigma, the infinite pigeonhole principle gives an index $j(\sigma)$ containing infinitely many states of its sequence. If two different words sigma,tau choose the same index, select a module i where their symbols differ. Project that polyhedron linearly by
$$
(\alpha_i,\beta_i,\gamma_i)\longmapsto
(x,y)=(\gamma_i-\alpha_i,\beta_i-\gamma_i).
$$
Its image is an NNC polyhedron Q contained in K. If one symbol is zero, Q contains the origin and an infinite parabolic subsequence of one sign, contradicting (a). If the symbols are plus and minus, (b) gives the contradiction. Thus $j$ is injective on $3^g$ words and $N\ge3^g$. The argument already allows arbitrary continuous linear lifts because their projections are NNC polyhedra. This proves the theorem.

**Interpretation and boundaries.** The basic fact that a convex open region plus a selected boundary point need not be NNC polyhedral is classical (Bagnara--Hill--Zaffanella, Example 3.4). The result claimed here is the exact optimal branch count on the stated fixed-drive kinetic family, including arbitrary projected affine descriptions. The lower bound is not a measurement sample-complexity or computational-running-time lower bound.

If a finite affine formulation has b Boolean selectors, its at most $2^b$ projected affine branches imply
$$
b\ge\lceil g\log_2 3\rceil.
$$
This bound is attained as a selector-count statement by assigning distinct bit codes to the $3^g$ trichotomy branches, forbidding unused codes, and activating each bounded-domain branch's strict/equality tests by standard bounded-variable linear indicator constraints. The number of rows in that minimal-bit enumeration may be exponential. It is not claimed to be a small formulation. Ordinary closed MILP with only bounded integer variables cannot exactly project to the nonclosed attainable set; the affine formulation here explicitly permits strict tests.

## A3. Closed conic representation and exact integer dimension

The arbitrary-convex cover gives a g-bit existential convex-fiber representation. The following explicit construction shows that this can be implemented with one globally closed convex conic system and g binary variables, rather than a merely piecewise definition.

Put
$$
p_i=\gamma_i-\alpha_i,\quad q_i=\beta_i-\gamma_i,\quad M=2h.
$$
Choose $z_i\in\{0,1\}$. For each module introduce the affine expressions
$$
X_i^+=p_i+Mz_i,\qquad Y_i^+=q_i+Mz_i,
$$
$$
X_i^-=-p_i+M(1-z_i),\qquad
Y_i^-=-q_i+M(1-z_i).
$$
Introduce $T_i^+,T_i^-\ge0$, require $X_i^\pm,Y_i^\pm\ge0$, and impose
$$
(X_i^\pm)^2\le Y_i^\pm T_i^\pm,\qquad
(Y_i^\pm)^2\le X_i^\pm T_i^\pm. \tag{R2.1}
$$
Each inequality is a rotated second-order-cone constraint in affine expressions. All of them, including $0\le z_i\le1$, define a convex closed set before integrality.

Impose the strict common bounds
$$
v>0,\quad h-v>0,\quad
\alpha_i>0,\quad v-\alpha_i>0,\quad
\beta_i>0,\quad v-\beta_i>0,\quad
\gamma_i>0,\quad v-\gamma_i>0.
$$
For a genuinely closed formulation, replace every strict slack $s>0$ by an auxiliary $W_s\ge0$ and
$$
s\ge0,\qquad sW_s\ge1. \tag{R2.2}
$$
This is again a rotated cone. Its projection is exactly $s>0$: if s is positive choose $W_s=1/s$; if s=0 the product inequality fails. The O(g) auxiliaries are unbounded, which is how a closed lifted system can have a nonclosed projection.

For z_i=0, the plus constraints are active and project to
$$
(p_i,q_i)\in\{p_i>0,q_i>0\}\cup\{(0,0)\}.
$$
The minus expressions are $-p_i+M,-q_i+M>0$, because all three module coordinates lie strictly between 0 and v< h, so $|p_i|,|q_i|< h< M$. Hence finite $T_i^-$ always exist and the inactive side imposes no additional restriction. For z_i=1, the roles reverse and give the negative order or equality. Therefore the projection of the closed mixed-binary SOC system is exactly $\mathcal R_g(h)$. There are g binary variables, O(g) real variables and O(g) constant-size rotated cones.

**Theorem R2.** The minimum number of integer coordinates in any mixed-integer convex representation of $\mathcal R_g(h)$, allowing unbounded integers and arbitrary continuous convex lifts, is exactly g.

For the lower bound use the classical midpoint/parity lemma of Lubin--Vielma--Zadik. We include the short argument to fix the scope. For each of the $2^g$ pairwise-invisible witness states choose a feasible continuous/integer lift. If fewer than g integer coordinates were used, two integer lift vectors would have the same parity. Their midpoint is an integer vector. Convexity of the global lifted feasible set would then provide a feasible lift for the midpoint of those two states, contrary to its strict-sink obstruction. Thus at least g integer coordinates are necessary. The explicit binary construction above attains g.

The same lower bound holds for any lifted convex formulation of a set S with
$$
\mathcal R_g(h)\subseteq S\subseteq
\{u:\operatorname{dist}_\infty(u,\mathcal R_g(h))\le\varepsilon\},
\qquad \varepsilon< h/4,
$$
by the sharp-tolerance witnesses. At $\varepsilon\ge h/4$, the hull formulation has zero integer coordinates. This is an exact integer-dimension threshold for this one-sided approximation class.

The general midpoint lemma and conic reciprocal lift are established tools; the new proposed content is their exact attainment on the stated kinetic family and their sharp thermodynamic accuracy threshold. A nonlinear oracle is outside the lower-bound model.

## A4. Scalar-window loss and representation language

Theorem C3 proves
$$
\operatorname{ccv}_\varepsilon(\mathcal R_g(h))
=
\begin{cases}
2^g,&0\le\varepsilon< h/4,\\
1,&\varepsilon\ge h/4.
\end{cases}
$$
Here an epsilon-cover is a finite union of convex sets containing all attainable states and contained in the closed epsilon-neighborhood of that set, using the explicitly fixed log-ratio gauge and infinity norm.

In particular,
$$
\sup_{u\in H_g(h)}
\operatorname{dist}_\infty(u,\mathcal R_g(h))=h/4.
$$
The upper bound follows from the local hull repair. For sharpness, take the preceding midpoint witnesses with d tending upward to h and eta tending downward to zero. All are in the true convex hull, not just its closure, and their distances tend to h/4. Thus the same supremum is obtained even when every valid strict affine scalar window is enforced; merely excluding the closed hull boundary does not improve the worst error.

The meaningful physical reading is tied to the observation coordinates. The nonzero log rate ratio has magnitude h, and the maximum allowed error is in the log ratios of stationary concentrations relative to one fixed terminal. No claim is made that h/4 is unchanged under another reference gauge, an absolute concentration norm, independent noisy rate calibration, bounded kinetic budgets, or spatial/nonlinear models.

One can decide whether any proposed state belongs to $\mathcal R_g(h)$ using O(g) comparisons. The representation lower bound therefore does not imply an exponential decision algorithm. It rules out replacing a coupled logical/conic description by a small union of convex acceptance regions at accuracy below the stated threshold.



### Corollary A4.1. Affine outer covers and the exact-boundary distinction

Let $\operatorname{pcc}_\varepsilon(R)$ use the one-sided containment convention above, with every covering set an NNC polyhedron. Then
$$
\operatorname{pcc}_\varepsilon(\mathcal R_g(h))=
\begin{cases}
2^g,&0\leq\varepsilon< h/4,\\
1,&\varepsilon\geq h/4.
\end{cases}
$$
For the upper bound below the threshold, replace every strict module order by its weak version and permit the closed common bounds. The $2^g$ resulting closed order polyhedra have union exactly $\overline{\mathcal R_g(h)}$, so they are admissible even when $\varepsilon=0$. The convex-cover lower bound applies to every affine piece. At or above the threshold the single affine hull polytope $H_g(h)$ suffices. This proves the claim.

Thus $3^g$ is the cost of exact finite affine representation of the full nonclosed set, including its selected zero-current strata. It is not an extra finite-precision physical information cost. The robust obstruction is the $2^g$ count below $h/4$. In Boolean language this is $g$ selectors for convex lifts, not $2^g$ bits. A finite strict-affine selector formulation requires $\lceil g\log_2 3\rceil$ bits for exact equality to the domain, but its minimum-bit encoding may still have exponentially many rows. Unbounded-integer affine descriptions, arbitrary nonlinear oracles, and measurement sample complexity are outside that affine branch theorem.

![The exact counts concern specified representation languages. Curves show analytic formulas, not measured data.](figures/convex_affine_and_selector_counts.png){width=95%}

## A5. Complete-input complexity and a tractable drive parameter

### A5.1. Definitions and inherited interface

For an oriented edge e=s→t let b_e be its bias. The sign of a simple path bias is computed using +b_f when an edge is traversed in its reference direction and −b_f otherwise. The direct edge is included among the simple s–t paths. Write m_e and M_e for the minimum and maximum such path biases.

The parent N2 classification is

- Z: m_e=M_e=b_e;
- F+: m_e< b_e=M_e;
- F−: m_e=b_e< M_e;
- U: m_e< b_e< M_e.

For a stationary log-ratio vector u, a_e(u)=b_e−(u_t−u_s). Positive tree averaging and tree concentration, already proved in the parent and antecedent path-bound literature, imply

1. e∈F+ if and only if a_e(u)>0 for every attainable u;
2. there exists an attainable u with a_e(u)<0 if and only if a simple s–t path P has b(P)>b_e;
3. e∈U if and only if attainable stationary currents of both signs exist on e.

These are exact-sign statements at finite positive kinetics. They do not assert a uniform positive current margin as multipliers approach zero. The path-bound/tree-limit mechanism is inherited from Maes–Netočný [IC1] and the parent, not counted as a new invention.

The standard bit model below has a graph and rational b as input. All reductions actually use b_f∈{0,1}. The same reduction can instead use physical ratios r_f∈{1,2}: write b_f=(log 2)q_f with q_f∈{0,1}, and perform exact computations on q. This common change of affinity unit does not change a sign or convexity verdict. It is not a claim that log 2 is a rational input number.

### A5.2. Unit-bias forced-sign complexity

#### Theorem IC2.1: forced-positive current is coNP-complete

Given a finite connected simple graph, rational biases, and a designated directed edge e, deciding whether e∈F+ is coNP-complete under polynomial-time many-one reductions. Hardness holds with all reference biases in {0,1}, with b_e=1, and with the promise that e is either in F+ or in U.

Equivalently, on those promised instances, deciding whether varying finite positive kinetics can reverse the designated current is NP-complete. This theorem does not assert that deciding convexity of the entire attainable domain is coNP-hard.

##### Membership in coNP

Let S be the reduced incidence matrix and compute the rational unweighted least-squares potential

u_0=(SSᵀ)⁻¹Sb.

It has polynomial encoding length and can be computed by exact rational elimination in polynomial time. Its e-residual is rational. A certificate that e is not in F+ is either

- the deterministic check a_e(u_0)≤0; or
- a simple s–t path P with b(P)>b_e.

Both are checkable in polynomial time and each is sound by the inherited interface. They are complete: if no path has bias greater than b_e, all tree residuals on e are nonnegative. If at least one is positive, positive tree averaging gives e∈F+. Otherwise every tree residual is zero, hence a_e(u_0)=0. This proves the claimed complement is in NP, including the identically zero case. One must not omit this case when stating strict forced-sign complexity.

For current reversal alone, a simple path P with b(P)>b_e is directly an NP certificate; no unweighted check is needed.

##### Hardness construction

Start with a finite loop-free directed graph D_0 on n≥1 vertices. Deciding whether it has a directed Hamiltonian path is NP-complete. This follows, for example, from Karp's directed Hamiltonian circuit problem [IC2] by splitting one designated vertex into a source and a sink. Add fresh vertices s,t and all arcs s→v and v→t, v∈V(D_0), obtaining D on N=n+2 vertices. Then D has a directed Hamiltonian s–t path if and only if D_0 has a directed Hamiltonian path. Its underlying graph is connected regardless of D_0.

For every arc a=(v,w) of D create a private vertex z_a and the undirected two-edge path v–z_a–w. Give both edges the forward reference directions v→z_a→w and bias 1. An antiparallel pair of arcs uses distinct private vertices; hence the undirected physical graph remains simple. A simple s–t path in this subgraph visits a sequence of distinct original vertices of D and traverses each encountered arc subdivision completely. A forward traversal contributes +2 and a reverse traversal contributes −2. If it makes k transitions between original vertices, then k≤N−1 and

score(P)=2(f−r)≤2k≤2(N−1),

where f+r=k. Equality holds exactly when all N original vertices are visited and all traversals follow the corresponding directed arcs. Therefore

score(P)>2N−3  ⇔  score(P)=2N−2  ⇔  P encodes a directed Hamiltonian s–t path in D.

This explicitly handles reverse traversal of subdivisions; an undirected path using a reversed arc cannot meet the threshold.

Add a private zero-bias path s–z_0–t. Set C=2N−3 and add a separate private chain

s=q_0, q_1, …, q_C=t

with every chain edge oriented q_i→q_{i+1} and of bias 1. Its C−1 internal vertices are new. Let the designated edge be e=(q_0,q_1). Since N≥3, C≥3, and the resulting graph is finite, connected, and simple. All biases are now 0 or 1.

Every simple s–q_1 path is either the direct edge e or has the following forced shape: a simple s–t path avoiding the private chain, followed by the reverse of the chain suffix t=q_C,…,q_1. This follows because every internal chain vertex has degree two and its only attachment vertices are s,t. Such an alternative path has bias

b(P_alt)=score(P)−(C−1).

The zero-bias path supplies b(P_alt)=−(C−1)<1. The direct edge supplies bias 1. An alternative path has bias greater than 1 precisely when score(P)>C, equivalently when D_0 has a directed Hamiltonian path. Thus

- NO Hamiltonian path: every alternative bias is at most 0, so m_e<1=M_e and e∈F+;
- YES Hamiltonian path: an alternative has bias 2, while another is negative, so m_e<1< M_e and e∈U.

The construction has O(n+|A(D_0)|) vertices and edges and uses no large bias number. It is a reduction from the complement of directed Hamiltonian path to F+ and from directed Hamiltonian path to reversal. CoNP/NP completeness follows. ∎

The reduction also has a nonvanishing combinatorial affinity gap. In a NO instance, every alternative endpoint path has b_e−b(P)≥1. In a YES instance there are alternatives with b_e−b(P)≤−1 and with b_e−b(P)≥1. If the physical graph has v_* vertices, arbitrary coordinatewise bias perturbations of magnitude less than 1/(2v_*) preserve the F+ versus U verdict: each edge-versus-simple-path comparison uses at most v_* signed bias terms, so its change is less than 1/2. This is stability of the input classification; it is not a lower bound on current magnitude uniformly over positive kinetics.

#### Corollary IC2.2: the full-rank matrix problem

For rational full-row-rank S and rational b, deciding whether a specified residual b_e−s_eᵀu is positive at every u∈R(S,b) is coNP-complete.

Hardness follows because reduced incidence matrices are a subclass. For membership, replace the path certificate by a column basis B whose basic solution u_B has a negative e-residual; a basis has polynomial size and u_B is computable with polynomially many rational bits. If no such basis exists but the residual is not forced strictly positive, its value at u(I) is zero. This is the same positive-basis-averaging argument.

#### 2.3. Explicit finite rational physical kinetics in the reduction

The hardness is not merely a statement about an unattainable zero-rate boundary. Use ratios r_f=2^{q_f} with q_f∈{0,1}, and let v_* and m_* be the physical vertex and edge counts. A path with a strict bias inequality extends to a spanning tree T. Choose reverse multipliers c_f=1 on T and c_f=ε on all other edges, with

ε=2^{−(m_*+v_*+3)}.

All forward and reverse rates are finite positive rationals with polynomial encoding length. To verify their current sign, write W_s and W_t for the matrix-tree stationary numerators. For T itself, r_e w_T(s)−w_T(t) is an integer of magnitude at least 1 and of the sign prescribed by b_e−b(P); its factors are powers of 2. Each other spanning tree contains a non-T edge, hence contributes at most ε·2^{v_*−1} to either root weight, and at most ε·2^{v_*+1} to the absolute difference r_e w(s)−w(t). There are at most 2^{m_*} spanning trees, so the sum of all these errors is at most 1/4. The sign of the T term survives.

Using the zero-bias route gives positive current; using a Hamiltonian route when one exists gives negative current. No rate is set to zero, no infinite parameter is used, and the stationary state is the unique attracting finite-state Markov stationary state. The construction allows exponentially small rates in ordinary magnitude, consistent with the explicitly unrestricted kinetic control class; it does not prove hardness under a fixed bounded contrast budget.

### A5.3. Polynomial certificates for nonconvexity

#### Lemma IC3.1: small rational points in a strict linear system

A finite feasible system of rational linear equalities and weak/strict inequalities has a rational solution whose encoding length is polynomial in the number of variables, constraints, and input bit length.

Proof: after putting all strict inequalities in the form A_i x< b_i, introduce 0≤δ≤1 and replace them by A_i x≤b_i−δ. If the original system is feasible, this rational linear program has a feasible point with δ>0. Maximizing δ has a finite positive optimum. Split free variables into differences of nonnegative variables, introduce slack variables, and use an optimal basic feasible solution in standard form. Basic coordinates are ratios of determinants. Clear row denominators; Hadamard's determinant bound gives polynomial binary length in the input size. Thus δ and all coordinates have polynomial encoding length, with δ>0. This is a standard linear-programming small-solution argument, included to specify the bit issue rather than treating arbitrary real witnesses as NP certificates. ∎

#### Theorem IC3.2: convexity recognition belongs to coNP

For rational full-row-rank S and rational b, the language

{(S,b): R(S,b) is convex}

belongs to coNP. This includes reduced-incidence graph inputs and all degenerate residual strata. A certificate for nonconvexity can consist of just two polynomial-bit attainable rational potentials u_1,u_2, one rational t with 0< t<1, and a certificate that u=t u_1+(1−t)u_2 is unattainable. The mixing weight need not equal 1/2.

##### Rational witness construction

If R is nonconvex, its definition gives real u_1,u_2∈R and 0< t<1 with u=t u_1+(1−t)u_2∉R. Membership depends only on the exact signs of b−Sᵀu, including zeros. Freeze the three sign vectors σ_1,σ_2,σ_0 of these real witnesses; this is an existence proof, not an algorithm that guesses real coordinates.

Introduce variables t_1,t_2,w_1,w_2,u and impose

t_1>0, t_2>0, t_1+t_2=1, u=w_1+w_2.

For i=1,2 impose the signs σ_i on b_e t_i−s_eᵀw_i, and impose the signs σ_0 on b_e−s_eᵀu. A sign zero is an exact linear equality; positive and negative signs are strict rational linear inequalities. The system has O(d) variables and O(m+d) constraints and is feasible at w_i=t_i u_i. Lemma IC3.1 supplies a polynomial-bit rational solution. Division by positive t_i gives polynomial-bit rational u_i=w_i/t_i; the three exact sign vectors have not changed. Thus u_i remain attainable and u remains unattainable.

##### Polynomial verification: graph version

Compute each residual sign exactly by rational arithmetic. Delete zero-residual edges and orient the remaining edges according to their residual. A state is attainable exactly when every retained edge has both endpoints in one strongly connected component, by the inherited exact-sign circulation criterion. This can be checked in linear graph time after signs are known. An unattainable state can also be certified by a vertex cut with at least one strictly entering edge and no leaving edge. Such a cut contradicts a strictly positive circulation.

##### Polynomial verification: full-rank matrix version

For a fixed potential let I={e:a_e≠0} and A have columns σ_e s_e, e∈I. Attainability is equivalent to existence of z>0 with Az=0. This has a polynomial-size rational certificate: scale a feasible z to satisfy z≥1 and apply the standard rational small-solution bound. Nonattainability has a rational alternative certificate y with Aᵀy≥0 and at least one strict component. This is the strict-positive-kernel alternative (Gordan–Stiemke); its small rational size follows by setting the sum of these nonnegative components equal to 1 and applying the same lemma. All signs and matrix products are checked exactly in polynomial time. If I is empty, the state is attainable and no such negative certificate exists.

For clarity, the alternative follows directly from finite-cone separation. A positive null vector can be rescaled to z≥1; writing w=z−1 shows that it exists exactly when −A1 lies in the closed finitely generated cone {Aw:w≥0}. If that vector is outside the cone, separation gives y with Aᵀy≥0 and −yᵀA1<0, so at least one component of Aᵀy is positive. Conversely such a y has positive inner product with every z>0 and therefore rules out Az=0. Thus no strict-positivity boundary case is dropped.

Consequently nonconvexity is in NP and convexity is in coNP. ∎

This is an upper complexity bound, not a proof of coNP-completeness. It avoids an unjustified assumption that a real midpoint witness automatically has small rational coordinates. The use of arbitrary rational t is deliberate. The proof is a general sign-cell/perspective argument and should be credited at that level of generality, rather than portrayed as a new universal complexity principle.

### A5.4. Few driven edges

#### Theorem IC4.1: fixed-parameter extraction by the number of nonzero drives

Suppose a rational gauge φ is provided such that

b'_e=b_e−s_eᵀφ

is nonzero on at most k edges. From G,b,φ one can compute every exact m_e,M_e, hence the complete Z,F+,F−,U partition and the parent N3 convexity verdict, in f(k) times a polynomial in the graph and rational-input size. No bound on the number of passive cycles is required. A gauge can be verified directly; this theorem does not claim to find a gauge minimizing k.

It is enough to work with b', because every endpoint path bias and its direct-edge bias shift by the same endpoint potential difference. The residual classification and convexity are invariant under this translation of log-ratio coordinates. After computing extrema for b′, add φ_q−φ_p to recover the original extrema for endpoints p,q.

##### Step 1: isolate distinct marked terminals

For each of the k driven edges v→w, replace it by v–α_e–β_e–w, where α_e,β_e are private new vertices. Keep the original bias on the middle edge α_e→β_e and set both outer biases to zero. Other edges keep bias zero. Every original simple p–q path, p,q original distinct vertices, corresponds to exactly one simple path in this subdivision, with the same total bias, and conversely. The middle marked edges have pairwise distinct endpoints, even when original driven edges shared vertices.

Delete all k marked middle edges to form an undirected passive graph H. It has n+2k vertices. A simple p–q path can use each marked edge at most once and determines an ordered word

ω=((e_1,ε_1),…,(e_j,ε_j)), 0≤j≤k,

with distinct driven edges and ε_i∈{+1,−1}. There are

A_k=Σ_{j=0}^k 2^j k!/(k−j)! ≤ exp(1/2)·2^k k!

possible words. Its bias, if realizable, is Σ_i ε_i b'_{e_i}.

##### Step 2: an exact disjoint-path test

For a selected oriented word, let a_i be the entry endpoint and z_i the exit endpoint of its ith marked edge. The word occurs in a simple p–q path if and only if H contains mutually vertex-disjoint paths joining the j+1 prescribed pairs

(p,a_1), (z_1,a_2), …, (z_{j−1},a_j), (z_j,q).

All these terminals are distinct because p,q are original vertices and every marked edge has private endpoints. Thus no shared-terminal convention or zero-length connector is being hidden. For the empty word one only asks if H connects p and q.

Necessity follows by cutting a simple path at its marked edges. For sufficiency, concatenate the vertex-disjoint connector paths and the marked edges in the prescribed order. Their only intersections are the intended consecutive endpoints; the resulting path is simple. Connectors cannot pass through an unselected marked endpoint internally because after its marked edge is deleted that endpoint has degree one. Distinct marked endpoints also prevent accidental cross-use of selected terminals.

The classical Robertson–Seymour disjoint-path algorithm [IC3] decides a fixed number of terminal pairs in f(j+1)·|V(H)|³ time. Therefore each endpoint query has f(k)·poly(n,m,L) cost. Apply it to the endpoints of all original edges, take the minimum and maximum biases over feasible words, and then apply the parent's zero-edge contraction and SCC criterion. This proves the complete input-side claim. ∎

This uses the classical disjoint-path algorithm as an explicit external algorithmic dependency. It is a reduction, not a claim to have implemented that algorithm or improved its dependence on k.

#### Corollary IC4.2: one drive, polynomial full classification

When k=1 there are only three words: empty, forward, reverse. Empty-word feasibility is connectivity; each nonempty word is the ordinary undirected two vertex-disjoint paths problem. Shiloach's O(nm) algorithm [IC4] therefore gives O(nm²) graph time for the complete edge classification, up to the constant-size subdivision and polynomial rational arithmetic. It then yields a complete fixed-driving convexity verdict and, in convex cases, the parent’s sparse edge-probe description.

This is compatible with exponentially many convex pieces in a single-drive attainable domain: efficiently deciding a global property is different from writing an exact union of convex sets. The theorem does not bound the size of such a representation.

#### Corollary IC4.3: elementary cycle-rank enumeration

Let r=m−n+1. There is a direct exact algorithm with O(m(n+m)2^r) graph operations, plus polynomial rational bit arithmetic, requiring no disjoint-path subroutine.

Fix a spanning tree T and its r fundamental binary cycle sets C_1,…,C_r. For endpoints p,q let P_T be the unique tree path. Every simple p–q path has edge set

P_T ⊕ (⊕_{i∈I}C_i)

for exactly one subset I⊆{1,…,r}. Enumerate the 2^r edge sets in binary Gray-code order, updating the current set by XOR with the one changed fundamental cycle in O(n+m) time per step; retain precisely those forming a connected simple p–q path (degree one at p,q, degree two at each used other vertex, no other component), and compute their signed biases. This enumerates each simple path exactly once because the symmetric difference of two p–q paths is a cycle-space element. Repeating for m edge endpoint pairs gives the bound and the complete extremal-edge partition. The SCC step is then linear.

Cycle-space enumeration is standard. Its role here is an explicit verifiable alternative to unsupported claims that the final SCC test makes the entire input problem polynomial. The few-drive theorem can be much stronger: k=1 allows arbitrarily large r.

### A5.5. Algorithmic consequences and limits

They give a sharp algorithmic distinction within the exact model:

| Task | Result |
|---|---|
| Check a specified rational stationary log state | Polynomial; SCC/exact-sign circulation |
| Determine whether one edge current can reverse under positive kinetic tuning | NP-complete, even all bias labels 0 or 1 |
| Certify a strictly positive current for every kinetic tuning | coNP-complete, same unit-bias restriction |
| Recognize convexity of the full log-state attainable set | In coNP; no matching hardness claim here |
| Extract all forced signs and decide convexity with k supplied nonzero gauge drives | Fixed-parameter tractable in k |
| The same task with a single drive | O(nm²) graph time using the classical two-path algorithm |
| The same task at cycle rank r | Explicit 2^r times polynomial enumeration |

The new reduction rules out a general polynomial shortcut for exact forced-sign extraction unless P=NP, while the few-drive theorem gives a complete full-input tractability regime. The nonconvexity certificate settles the bit-size concern without pretending to solve the remaining recognition lower-bound problem. These results retain the model's exact physical assumptions and the inherited correct theorems.

### A5.6. Primary algorithmic references and access scope

These technical facts were checked through primary sources on 30 November 2026. No global novelty certificate is claimed. A search for the exact WLS-image/thermodynamic forced-current complexity results did not identify an equivalent theorem in the sources inspected; the 1983 WLS paper's full text remains an access limitation. Exact path extrema and all algorithmic primitives below are inherited.

- **[IC1]** C. Maes and K. Netočný, *Heat Bounds and the Blowtorch Theorem*, Annales Henri Poincaré 14, 1193–1202 (2013), DOI 10.1007/s00023-012-0214-8. Author PDF: https://fys.kuleuven.be/english/staff/christ/files/pdf/pub/heatbouds.pdf . Full text accessed; Proposition 2.1, Corollary 2.2, and Proposition 3.1 supply the path/tree and kinetic-sign-reversal background. Their theorem is not being rediscovered here; the added assertion is its computational classification and restricted-input algorithm.
- **[IC2]** R. M. Karp, *Reducibility Among Combinatorial Problems*, in *Complexity of Computer Computations* (1972), pp. 85–103; original DOI 10.1007/978-1-4684-2001-2_9. Authorized reprint with author introduction accessed at https://www.cs.umd.edu/~gasarch/BLOGPAPERS/Karp.pdf . The directed Hamiltonian circuit NP-completeness result is the standard source problem; path variants are reduced explicitly above. The scanned reprint’s text extraction was limited, and pages were visually requested; no claim of complete modern bibliographic reconstruction is made.
- **[IC3]** N. Robertson and P. D. Seymour, *Graph Minors XIII. The Disjoint Paths Problem*, Journal of Combinatorial Theory, Series B 63(1), 65–110 (1995), DOI 10.1006/jctb.1995.1006. Author institutional record: https://collaborate.princeton.edu/en/publications/graph-minors-xiii-the-disjoint-paths-problem/ . Official abstract and metadata accessed; the theorem there is a cubic-time algorithm for fixed numbers of terminal pairs. Publisher full text was blocked (403) in this run. The result is used as a named classical algorithm, with that access scope recorded.
- **[IC4]** Y. Shiloach, *A Polynomial Solution to the Undirected Two Paths Problem*, Journal of the ACM 27(3), 445–456 (1980), DOI 10.1145/322203.322207. Author employer record: https://research.ibm.com/publications/a-polynomial-solution-to-the-undirected-two-paths-problem . Official abstract and metadata accessed; it explicitly states O(nm) time for two vertex-disjoint paths with prescribed pairs. No claim to have rerun Shiloach's implementation is made.
- **[IC5]** C. Z. Gilstein and E. E. Leamer, *The Set of Weighted Regression Estimates*, JASA 78(384), 942–948 (1983), DOI 10.1080/01621459.1983.10477044. Publisher abstract accessed at https://www.tandfonline.com/doi/abs/10.1080/01621459.1983.10477044 . It already describes the bounded-polytope union and an efficient two-dimensional hull selection method. Full-text access remains limited; the present arbitrary-dimension hardness does not contradict fixed-dimension algorithms.
- **[IC6]** A. Abrams and R. Kenyon, *Fixed-Energy Harmonic Functions*, Discrete Analysis 2017:18, DOI 10.19086/da.2730; https://arxiv.org/pdf/1505.05785 . Full text accessed, particularly §§1.2 and 2.1. Harmonic orientation chambers and positive-conductance realization are established antecedents; they are not new complexity results of this note.

Searches covered exact and nearby phrases for weighted-regression image convexity/complexity, forced current reversal, antisymmetric simple-path weights, single-drive harmonic networks, and bounded complexes, using both search engines. Search failure is not proof of novelty. No search establishes worldwide priority or excludes overlooked equivalent work.



## A6. Reproducibility, limitations and relation to inherited results

The general assertions above have written proofs. Exact rational diagnostics check finite instances: 254 explicit network witnesses for $1\leq g\leq7$, their positive rates and every balance equation; 10,795 distinct witness pairs; 1,467 hull-grid repairs; 2,187 conic/trichotomy states including zero-current and partial-zero boundaries; 311 Hamilton-reduction instances and 17,193 physical simple paths; nine exact rational stationary solves; and 591 one-drive endpoint classifications. These diagnostics do not replace the universal proofs. The supplied executable scripts use exact integer and rational arithmetic. The classical disjoint-path algorithms are named dependencies, not implementations supplied with this manuscript.

The local domain has an $O(g)$ comparison test and an $O(g)$ logical description. Its exponential convex or affine disjunct count is compatible with easy point membership and a linear-size conic lift. The counts therefore do not imply exponential running time, exponentially many measured coordinates, or a universal lower bound on nonlinear learning. The $h/4$ threshold depends on the declared log gauge and norm. Finite-rate realizations may have very small multipliers and slow relaxation; bounded budgets and finite observation times are distinct problems. The complexity classification uses rational bias labels, or exact integer multiples of $\log2$ when physical rate ratios are restricted to $1,2$.

Part B retains the previous complete fixed-driving criterion, sparse edge-probe completeness, general-matrix criterion, minimal local-test obstruction, universal cactus classification, parallel-path theorem and inverse contrast calculations. The additions in Part A quantify the nonconvex representation gap, make its error dependence sharp, and resolve specified-edge extraction complexity with a structured tractable regime. No original correct statement is withdrawn. The full-domain recognition lower bound remains open here. No external peer review, physical experiment, or Lean kernel validation is asserted.

![A single common drive controls arbitrarily many passive modules; the minimum convex cover has a sharp tolerance threshold in the stated log norm. This is a theorem schematic.](figures/single_drive_and_sharp_tolerance.png){width=95%}

## A7. Primary references for representation and physical positioning

- **[J1]** C. Z. Gilstein and E. E. Leamer, *The Set of Weighted Regression Estimates*, Journal of the American Statistical Association 78(384), 942--948 (1983). DOI: [10.1080/01621459.1983.10477044](https://doi.org/10.1080/01621459.1983.10477044). Abstract accessed; full text unavailable in this review.
- **[J2]** A. Abrams and R. Kenyon, *Fixed-Energy Harmonic Functions*, Discrete Analysis 2017:18. DOI: [10.19086/da.2730](https://doi.org/10.19086/da.2730). Full author manuscript: [arXiv:1505.05785](https://arxiv.org/pdf/1505.05785).
- **[J3]** B. Lutz, *Electrical networks and hyperplane arrangements*, Advances in Applied Mathematics 110, 375--402 (2019). DOI: [10.1016/j.aam.2019.07.003](https://doi.org/10.1016/j.aam.2019.07.003). Full author manuscript: [arXiv:1709.01227](https://arxiv.org/pdf/1709.01227).
- **[J4]** J. Cibulka, M. Korbelář, J. Kynčl, V. Mészáros, R. Stolař and P. Valtr, *On three measures of non-convexity*, Israel Journal of Mathematics 218, 331--369 (2017). DOI: [10.1007/s11856-017-1467-1](https://doi.org/10.1007/s11856-017-1467-1). Full preprint: [arXiv:1410.0407](https://arxiv.org/pdf/1410.0407).
- **[J5]** M. Lubin, J. P. Vielma and I. Zadik, *Mixed-Integer Convex Representability*, Mathematics of Operations Research 47(1), 720--749 (2022). DOI: [10.1287/moor.2021.1146](https://doi.org/10.1287/moor.2021.1146). [Full author manuscript](https://optimization-online.org/wp-content/uploads/2017/06/6082.pdf), especially the midpoint lemma and closed convex lifts.
- **[J6]** R. Bagnara, P. M. Hill and E. Zaffanella, *Exact join detection for convex polyhedra and other numerical abstractions*, Computational Geometry 43(5), 453--473 (2010). DOI: [10.1016/j.comgeo.2009.09.002](https://doi.org/10.1016/j.comgeo.2009.09.002). [Full author preprint](https://support.bugseng.com/ppl/documentation/BagnaraHZ09TRb.pdf), Example 3.4.
- **[J7]** A. C. Müller and A. Bockmayr, *Fast thermodynamically constrained flux variability analysis*, Bioinformatics 29(7), 903--909 (2013). DOI: [10.1093/bioinformatics/btt059](https://doi.org/10.1093/bioinformatics/btt059). Main article accessed; supplementary reduction not obtained. Its broader flux feasibility problem has different zero-flux and potential conventions.
- **[J8]** S. Liang, P. De Los Rios and D. M. Busiello, *Thermodynamic Space of Chemical Reaction Networks*, Physical Review X 16, 041026 (2026). DOI: [10.1103/g875-ldn5](https://doi.org/10.1103/g875-ldn5). Published full text accessed; necessary bounds and targeted-drive computation discussion.

# Part B. Retained cumulative mathematical development

The preceding manuscript is reproduced below with its original internal Part I/Part II and theorem numbering. Heading depth is adjusted only to fit this cumulative document; the separate archived source preserves the predecessor bytes exactly. References to N1--N6 and to Proposition 2.2 in Part A refer to the corresponding statements below. The original title was *Exact fixed-driving convexity and finite probe completeness: Joint steady-state attainability and a minimal local-test obstruction*.

## Part I. Fixed-driving classification

### Abstract

For a finite reversible first-order reaction network, fix every forward/backward rate ratio and allow each reaction pair an independent, finite, strictly positive multiplier. We characterize, for each specified driving vector, when the complete attainable stationary log-ratio domain is convex. An edge is extremal when its prescribed bias is a maximum or minimum of all simple paths between its endpoints. Contract the edges whose endpoint-path biases all agree, and orient the remaining extremal edges by their forced current direction. The attainable domain is convex if and only if this directed quotient is strongly connected. In the convex cases, at most twice the quotient dimension in strict single-edge tests, together with a forest of equality tests, exactly replace the entire family of valid affine chemical-potential windows. Otherwise even the ideal family of all affine windows is insufficient. We also give a fixed-data theorem for general full-row-rank matrices, using positive spanning in place of strong connectivity. A five-state, seven-channel network with just one driven edge is a smallest single-driven-edge obstruction: every proper connected subnetwork is convex at the inherited driving, but the full network has rational positive-rate steady states with an impossible geometric midpoint. Zero currents on zero-affinity edges are preserved throughout. Weighted-regression hull geometry, path heat bounds, bounded-region tests and sign-compatible flow constructions are prior tools. The candidate increment is their complete fixed-driving criterion, exact probe compression and the minimal failure of local subnetwork certification. No external peer review, global priority or completed formal verification is asserted.

### N1. Model, inheritance and precise question

The earlier study is reproduced in full in Part II, with its numbered statements and proofs retained. It proves universal-in-driving convexity precisely for cactus supports, a fixed-driving classification for internally disjoint parallel paths, and quantitative examples and inverse-rate contrast formulae. None of those results is counted again as a new result.

Here the driving is fixed and the graph is arbitrary. A noncactus graph can be convex for some drivings and nonconvex for others. Applying the earlier parallel-path criterion to every theta subgraph is not sufficient, as Section N5 proves.

Let $G=(V,E)$ be finite, connected and simple, choose a reference vertex $o$, and put $n=|V|$. Each edge has a reference direction $t(e)\to h(e)$, a real bias $b_e$, and rates
$$
k_e^+=c_e e^{b_e},\qquad k_e^-=c_e,\qquad 0< c_e<\infty.
$$
For a positive state $x$, put $u_o=0$ and $u_v=\log(x_v/x_o)$. Let $S$ be the reduced incidence matrix, with column $s_e$, and define
$$
a_e(u)=b_e-s_e^{\mathsf T}u.
$$
The attainable stationary log-ratio set is $\mathcal R_G(b)$. A scalar probe is an affine functional of $u$; joint sign predicates, nonlinear tests and logical disjunctions are not scalar windows.

Part II, Proposition 2.2 and Section 3 supply the inherited identities
$$
u\in\mathcal R_G(b)
\iff \exists j:\ Sj=0,\quad\operatorname{sgn}j_e=\operatorname{sgn}a_e(u)
\iff u=u(D):=(SDS^{\mathsf T})^{-1}SDb
$$
for some positive diagonal $D$. Exact sign agreement includes zero on both sides. Each spanning tree $T$ defines $u_T$ by $S_T^{\mathsf T}u_T=b_T$. With
$$
H=\operatorname{conv}\{u_T:T\text{ spanning tree}\},
$$
the earlier result is
$$
\mathcal R_G(b)\subseteq\operatorname{relint}H,\qquad
\operatorname{conv}\mathcal R_G(b)=\operatorname{relint}H. \tag{N1.1}
$$
Thus convexity is equivalent to completeness of all valid strict and weak affine windows. The closed-window envelope is $H$, including limiting boundary states that need not be attainable at finite positive rates.

The weighted-regression polyhedral perspective is old [N1]. Strong connectivity as a boundedness test for a difference-constraint region is also old [N2], as are orientation descriptions of variable-conductance harmonic functions [N3]. The question addressed below is when the entire fixed-driving union, including degenerate current strata, is convex and can be described by a small number of edge probes.

### N2. Extremal edges and exact reduction of zero affinities

For $e=s\to t$, let $\mathcal P_{st}$ be the finite family of simple $s$-to-$t$ paths, including the edge itself. The signed sum of edge biases along $P$ is $b(P)$. Define
$$
m_e=\min_{P\in\mathcal P_{st}}b(P),\qquad
M_e=\max_{P\in\mathcal P_{st}}b(P).
$$
Partition the edges into
$$
\begin{aligned}
Z&=\{e:m_e=M_e=b_e\},\\
F_+&=\{e:b_e=M_e>m_e\},\\
F_-&=\{e:b_e=m_e< M_e\},\\
U&=\{e:m_e< b_e< M_e\}.
\end{aligned}\tag{N2.1}
$$
Write $F=F_+\cup F_-$, directed in the reference direction on $F_+$ and in the reverse direction on $F_-$. Elements of $Z$ are zero-affinity edges, not missing channels.

Every simple path extends to a tree, and a tree potential difference equals its path bias. Hence the same partition can be read from residuals on $H$: identically zero on $Z$, nonnegative and not identically zero on $F_+$, nonpositive and not identically zero on $F_-$, and both signs on $U$. This path interpretation uses prior path occupation bounds and tree limits [N4]; it is an input interface, not a new path-bound theorem. Positive tree averaging makes the signs on $F$ strict at every attainable state.

Contract the undirected components of $(V,Z)$, let their number be $q$, and call the directed image of $F$ the graph $\widehat F$. A one-vertex graph is strongly connected by the length-zero-path convention.

#### Theorem N2.1. Affine hull and exact lifting

Put $A=E\setminus Z$, $d=n-1$, and $W=\operatorname{span}(H-H)$. Then
$$
W=\ker S_Z^{\mathsf T},\qquad
\operatorname{span}S_Z\cap\operatorname{span}S_A=\{0\},\qquad
\operatorname{rank}S_Z+\operatorname{rank}S_A=d. \tag{N2.2}
$$
Moreover,
$$
\operatorname{aff}H=\{u:a_z(u)=0\ (z\in Z)\},\qquad
\dim H=q-1. \tag{N2.3}
$$
No edge of $A$ becomes a loop in the quotient. Any quotient circulation on the nonzero edges lifts to a circulation at each original vertex with current zero on $Z$.

**Proof.**
Certainly $W\subseteq\ker S_Z^{\mathsf T}$. For $e\in A$, $a_e(u(D))$ is rational in the positive diagonal entries of $D$, with positive denominator $\det(SDS^{\mathsf T})$. Its numerator is nonzero: some tree potential has a nonzero $e$-residual, and positive weights concentrating on that tree approximate its potential. A product of finitely many nonzero polynomials cannot vanish on the positive orthant. The elementary fact that a nonzero polynomial cannot vanish on an open box follows by induction on the number of variables from the univariate root bound. Thus a positive $D_0$ exists at which every $A$-residual is nonzero.

Write $L=SD_0S^{\mathsf T}$. Differentiating the weighted normal equation gives
$$
\left.\frac{\partial u}{\partial D_e}\right|_{D_0}
=a_e(u(D_0))L^{-1}s_e. \tag{N2.4}
$$
Every derivative lies in $W$, so $L^{-1}\operatorname{span}S_A\subseteq W$. Each $Z$-residual is identically zero, so its derivatives yield
$$
s_z^{\mathsf T}L^{-1}s_e=0\qquad(z\in Z,\ e\in A).
$$
The two column spans are orthogonal for the positive-definite $L^{-1}$ inner product and together span $\mathbb R^d$. They form a direct sum. Therefore
$$
\dim L^{-1}\operatorname{span}S_A
=d-\operatorname{rank}S_Z
=\dim\ker S_Z^{\mathsf T}.
$$
The inclusions prove (N2.2). Subtracting an attainable potential gives (N2.3). Its directions are precisely the potentials constant on each $Z$-component, modulo the reference gauge, of dimension $q-1$.

An $A$-edge within a $Z$-component would have constant residual on $\operatorname{aff}H$. A tree containing that edge makes the residual zero, so it would belong to $Z$, a contradiction.

Finally, quotient conservation means that the original divergence has total zero on each $Z$-component. Such divergence lies in $\operatorname{span}S_Z$, by the standard incidence column-space description, which follows by leaf elimination on a spanning tree. It also equals $S_Aj_A$ and lies in $\operatorname{span}S_A$. The direct sum forces it to be zero at every original vertex. Set every $j_z=0$. All zero-affinity channels can still have arbitrary finite positive multipliers. $\square$

The quotient is justified by the column-space identity. It must not be interpreted as allowing a zero-affinity channel to carry a nonzero hidden current.

### N3. A complete fixed-driving graph criterion

#### Theorem N3.1. Extremal-edge strong connectivity

For the specified $G,b$, the following are equivalent:

1. $\mathcal R_G(b)$ is convex.
2. All valid strict and weak affine scalar windows together characterize exact positive-rate attainability.
3. $\widehat F$ is strongly connected.

When they hold,
$$
\mathcal R_G(b)
=
P_F:=
\{u:a_z(u)=0\ (z\in Z),\
a_e(u)>0\ (e\in F_+),\
a_e(u)<0\ (e\in F_-)\}
=\operatorname{relint}H. \tag{N3.1}
$$

**Proof of sufficiency.**
The inclusion $\mathcal R_G(b)\subseteq P_F$ is inherited from positive tree averaging. For $u\in P_F$, orient every nonzero-affinity edge by its affinity and omit zero-affinity edges. The quotient contains the strongly connected skeleton $\widehat F$. Every retained edge lies on a directed cycle: return from its head to its tail along that skeleton. Sum one unit cycle circulation for every retained edge. This gives strictly positive current on every nonzero-affinity edge. Lift by Theorem N2.1, with zero current on all zero-affinity edges, including any that lie in $U$.

For $x_v=e^{u_v}$, choose
$$
c_e=j_e/(e^{b_e}x_{t(e)}-x_{h(e)})>0
$$
on nonzero-affinity edges and arbitrary finite positive $c_e$ on the others. This gives stationarity; normalization preserves it. Thus $P_F\subseteq\mathcal R_G(b)$. This is the inherited exact-sign realization mechanism, applied to the globally forced skeleton.

**Proof of necessity.**
If $\mathcal R_G(b)$ is convex, (N1.1) gives $\mathcal R_G(b)=\operatorname{relint}H$. If $\dim H=0$, then $q=1$ by Theorem N2.1, and the conclusion holds.

Otherwise work in $Q=\operatorname{aff}H$. Every relative facet of $H$ lies in some residual-zero hyperplane $a_e=0$, $e\in A$. Indeed, a point of the relative interior of the facet lying on none of these finitely many hyperplanes would have a small $Q$-neighborhood with a constant exact residual sign pattern. The neighborhood contains an attainable point in $\operatorname{relint}H$. Exact sign membership then makes every point of the neighborhood attainable, including points outside $H$, a contradiction. Thus the facet's relative interior is covered by these hyperplanes. A finite union of proper affine subspaces cannot cover a relatively open set, by the polynomial fact used in Theorem N2.1. At least one of the residual hyperplanes contains the facet.

That residual is one-sided and nonconstant on $H$, so its edge is in $F$. Every facet halfspace is consequently a weak $F$ inequality. Conversely all weak $F$ inequalities contain $H$. Therefore
$$
H=\{u\in Q:a_e(u)\ge0\ (e\in F_+),\
a_e(u)\le0\ (e\in F_-)\}. \tag{N3.2}
$$
If $\widehat F$ were not strongly connected, assign nonconstant values to its strongly connected components that weakly decrease along every edge of the acyclic condensation. A reverse topological ordering provides such values, including isolated components. Pull back to quotient vertices and subtract the reference value. The resulting nonzero direction belongs to $W$ and has $v_h-v_t\le0$ along every directed $F$ edge. It is a recession direction of (N3.2), contradicting compactness of the finite hull $H$. Hence $\widehat F$ is strongly connected. Equivalence with scalar-window completeness follows from (N1.1). $\square$

Only the final strong-connectivity test is elementary after the extremal edge data are supplied. A straightforward exact extraction may enumerate exponentially many simple paths or trees. No polynomial-time algorithm for the full input problem is asserted.

#### Corollary N3.2. Driving-space sign strata

For a fixed graph, the edge partition and convexity verdict are constant on each relative open sign stratum of the finite hyperplane arrangement
$$
\sum_{e\in C}\varepsilon_{C,e}b_e=0
$$
over oriented simple cycles $C$.

**Proof.**
A simple endpoint path different from the edge forms a simple cycle with that edge. The sign of $b_e-b(P)$ is a cycle-bias sign. Fixed signs determine whether each edge is zero, positive one-sided, negative one-sided or two-sided, and therefore determine the quotient and its strong connectivity. $\square$

This includes lower-dimensional balanced strata. It is an exact finite decomposition, not a small-size or efficient-enumeration claim.

### N4. When all probes suffice, sparse edge probes suffice

#### Theorem N4.1. Exact edge-probe compression

Suppose Theorem N3.1 applies with a strongly connected $\widehat F$. Choose a spanning forest $Z_0\subseteq Z$, so $|Z_0|=n-q$. Choose a root of the quotient, an out-arborescence from it and an in-arborescence to it. Let $F_0\subseteq F$ be their union of original edges; set $F_0=\varnothing$ if $q=1$. Then $|F_0|\le2(q-1)$ and
$$
\mathcal R_G(b)=
\{u:a_z(u)=0\ (z\in Z_0),\
\sigma_ea_e(u)>0\ (e\in F_0)\}, \tag{N4.1}
$$
where $\sigma_e=1$ on $F_+$ and $-1$ on $F_-$.

More generally, any chosen $F_1\subseteq F$, together with the $Z_0$ equalities, characterizes the exact attainable set if and only if $F_1/Z$ is strongly connected.

**Proof.**
Subtract an attainable potential from the forest equalities. The resulting differences are constant on each forest component, so every other $Z$ equality also holds.

The in- and out-arborescences together give a path from any vertex to the root and from the root to any destination. Their union is strongly connected and has at most $2(q-1)$ edges. For any potential satisfying its strict signs, the full nonzero-affinity support contains this skeleton. The circulation construction and exact lifting in Theorem N3.1 apply without any other $F$ inequalities. Every such potential is attainable, and every attainable potential satisfies the selected tests. This proves (N4.1) and the sufficiency for general $F_1$.

If $F_1/Z$ is not strongly connected, a nonconstant condensation potential is a recession direction for the selected strict inequalities in $Q=\operatorname{aff}H$. Their feasible set is nonempty, because it contains $\mathcal R_G(b)$, and is unbounded. The actual attainable set is bounded by $H$; equality is impossible. When $q=1$, both sets are the unique equilibrium potential. $\square$

The equality tests specify endpoint ratios equal to edge ratios; the strict tests specify one-sided endpoint ratios on selected edges. Thus whenever arbitrary affine scalar information can be exact, at most $n+q-2$ elementary tests, counting equalities and inequalities, already suffice. This is a guaranteed compression bound, not a claim of optimality for every simple graph. The in/out arborescence construction is classical; the consequence for complete scalar information follows from the new proposed global criterion.

If $\widehat F$ is not strongly connected, no enlargement of a family of affine monomial probes can repair its information loss. A joint condition is required. No noisy-measurement or finite-rate-budget assertion is implicit here.

### N5. A smallest single-drive failure of local certification

Take
$$
V=\{0,1,2,3,4\},\qquad E=(01,02,04,12,13,23,34)
$$
in the listed reference directions. All rate ratios are one except
$$
r_{12}=1/128,\qquad b_{12}=-7\log2. \tag{N5.1}
$$
The support is $K_{2,3}$, with hubs $0,3$ and other vertices $1,2,4$, plus the edge $12$.

#### Theorem N5.1. Positive-rate global obstruction

Two exact unnormalized stationary states, reverse rates and currents are
$$
\begin{aligned}
x^A&=(1,8,1/8,4,3/2),&
x^B&=(1,8,1/8,1/4,3/8),\\
c^A&=(1/7,16/7,2,48,1/2,8/31,2/5),\\
c^B&=(2/7,8/7,8/5,48,4/31,16,8),\\
j^A&=(-1,2,-1,-3,2,-1,1),&
j^B&=(-2,1,1,-3,1,-2,-1).
\end{aligned}\tag{N5.2}
$$
Their log-ratio midpoint corresponds to
$$
x^M=(1,8,1/8,1,3/4). \tag{N5.3}
$$
At that midpoint, every positive allowed kinetics has
$$
\dot x_4=(c_{04}+c_{34})/4>0. \tag{N5.4}
$$
Thus the complete network is nonconvex. Every proper connected subnetwork, with the inherited biases, has a convex attainable domain.

**Proof.**
Substitution into $j_e=c_e(r_ex_t-x_h)$ gives all seven displayed currents; their incidence sum is zero at each vertex. Every rate is finite and positive. Normalizing either state rescales all its currents by a common positive factor and preserves stationarity. Part II, Lemma 2.1 gives uniqueness and global attraction for each fixed generator.

The entrywise identities $(x_v^M)^2=x_v^Ax_v^B$ prove the midpoint assertion. The only edges incident to $4$ are passive $04$ and $34$. At the midpoint their other endpoint concentrations are both $1>3/4$, giving (N5.4). The same strict sign holds after normalization.

The graph has cycle rank $m-n+1=3$ and no bridge. Deleting any edge therefore first reduces cycle rank, and further deletion or restriction to a connected component cannot increase it. Every proper connected subnetwork consequently has cycle rank at most two. A connected noncactus graph of cycle rank two has one theta block with trees attached: a theta already uses two independent cycles, and an extra edge in its block would add another independent cycle. Cactus graphs are handled by Part II, Proposition 4.1. In a theta with at most one driven edge, its three internally disjoint terminal paths have at most two distinct total biases. The parent's Theorem 4.4 therefore gives convexity. Bridge attachments add fixed potential differences, and cactus blocks attached through articulation vertices give independent convex factors. If the driven edge is absent, the domain is a singleton. This proves the assertion for every proper connected subnetwork. $\square$

A subnetwork here is obtained by deleting edges and, if desired, unused vertices, retaining exactly the same bias on every retained edge. It does not use a newly selected driving or permit zero rates on edges that remain.

#### Corollary N5.2. Single-drive minimality

In finite connected simple graphs with at most one nonzero edge bias, nonconvexity requires cycle rank at least three, at least five vertices and at least seven edges. The graph above attains all three minima.

**Proof.**
Cycle rank at most two was covered in the preceding proof. Graphs on at most three vertices are cactus. On four vertices, only $K_4$ can have cycle rank at least three. For $K_4$, orient its unique nonzero drive $s\to t$ with bias $h>0$, choose gauge $u_s=0$, and call the other vertices $v,w$. Its exact domain is
$$
0< u_t< h,\qquad 0< u_v< u_t,\qquad 0< u_w< u_t. \tag{N5.5}
$$
For necessity, the two passive interior vertices $v,w$ are harmonic for positive conductances. If $x_s\ne x_t$, the discrete maximum principle places both strictly between the endpoint concentrations: an interior maximum or minimum outside that interval would propagate along positive edges to an endpoint. If $x_s=x_t$, both interior concentrations equal that common value, leaving the nonzero driven current unbalanced. If $x_t< x_s$, every edge incident to $s$, including the driven one, carries strictly outward current, again impossible. Hence $x_t>x_s$ and $x_s< x_v,x_w< x_t$. At $t$, the passive edges carry outward current, so the driven edge must carry strictly positive current into $t$. Thus $x_t< e^h x_s$, proving (N5.5). The inequalities are sufficient because $s\to t$, $t\to v\to s$, and $t\to w\to s$ form a strongly connected forced skeleton. Theorem N3.1 applies regardless of the sign or zero value on $vw$. Thus the domain is convex. A vanishing drive gives a singleton. Finally, a connected five-vertex graph with cycle rank at least three has at least seven edges. The example realizes equality. $\square$

These minima are specific to a single driven edge. They do not alter the parent's four-vertex five-edge example with multiple nonzero biases.

The passive part is a Wheatstone-type network with its transverse edge subdivided. Compatible harmonic orientations and the unsubdivided Wheatstone example already have direct predecessors [N3]. The candidate increment is the precise inherited-drive local-to-global obstruction and its minimum-size proof, not the general orientation mechanism.

### N6. General fixed-data positive weighted projections

Let $S\in\mathbb R^{d\times m}$ have full row rank, $b\in\mathbb R^m$, and define
$$
\mathcal R(S,b)=\{(SDS^{\mathsf T})^{-1}SDb:D>0\}.
$$
For each column basis $B$, let $S_B^{\mathsf T}u_B=b_B$ and $H=\operatorname{conv}\{u_B\}$. The inherited Cauchy--Binet identity is
$$
u(D)=\sum_B
\frac{\det(S_B)^2\prod_{e\in B}D_e}
{\sum_{B'}\det(S_{B'})^2\prod_{e\in B'}D_e}\,u_B. \tag{N6.1}
$$
Concentrating positive weights on a basis and taking convex hulls gives
$\operatorname{conv}\mathcal R(S,b)=\operatorname{relint}H$, exactly as in Part II. This is prior weighted-regression geometry [N1].

Classify residuals $a_e(u)=b_e-s_e^{\mathsf T}u$ on $H$. Let $Z$ mean identically zero, and let $F$ mean one-sided with a nonzero sign $\sigma_e$. All other residuals have both signs. Zero and repeated columns are allowed; in particular a zero column with $b_e\ne0$ has a constant nonzero residual and belongs to $F$.

Set $Q=\operatorname{aff}H$, $W=\operatorname{span}(H-H)$, and
$$
v_e=\sigma_e\operatorname{proj}_W s_e,\qquad
P_F=\{u\in Q:\sigma_ea_e(u)>0\ (e\in F)\}.
$$

#### Theorem N6.1. Fixed-data positive-spanning criterion

The following are equivalent:
$$
\mathcal R(S,b)\text{ convex}
\iff \operatorname{cone}\{v_e:e\in F\}=W
\iff P_F\text{ bounded in }Q. \tag{N6.2}
$$
When they hold,
$$
\mathcal R(S,b)=P_F=\operatorname{relint}H. \tag{N6.3}
$$
The cone of an empty family is $\{0\}$; $W=0$, including $F=\varnothing$, is covered.

**Proof.**
The polynomial and derivative proof of Theorem N2.1 uses only full row rank and basis averaging. It therefore gives
$$
W=\ker S_Z^{\mathsf T},\qquad
\operatorname{span}S_Z\oplus\operatorname{span}S_{E\setminus Z}
=\mathbb R^d. \tag{N6.4}
$$
Euclidean projection from the second summand to $W$ is an isomorphism: its kernel is its intersection with $W^\perp=\operatorname{span}S_Z$, and dimensions agree.

Finite-dimensional separation for a finitely generated closed cone says that the cone of the $v_e$ equals $W$ exactly when the only $w\in W$ satisfying $\langle v_e,w\rangle\le0$ for all $e\in F$ is zero. These are precisely recession directions of $P_F$. This set is nonempty by positive basis averaging. If an unbounded sequence belongs to it, subtract a fixed $u_0$, normalize the differences, and take a convergent subsequence on the unit sphere. Dividing the inequalities by the lengths gives a nonzero recession direction. Conversely such a direction yields an unbounded ray from $u_0$. This proves the second equivalence.

Assume now that the cone equals $W$, and choose $u\in P_F$. On coordinates outside $Z\cup F$, give each nonzero residual a current of its own sign and each zero residual current zero. Let their projected divergence be $z$. Cone spanning gives nonnegative coefficients $\alpha_e$ with $\sum_{e\in F}\alpha_ev_e=-z$. There is also a strictly positive coefficient vector $\lambda$ with $\sum_{e\in F}\lambda_ev_e=0$: express $-v_e$ as a nonnegative combination for each generator, add $v_e$, and sum the resulting zero combinations. Every coefficient receives its own unit contribution. This includes zero generators. If $F$ is empty, then $W=0$ and empty sums suffice.

Give $e\in F$ current $j_e=\sigma_e(\alpha_e+\lambda_e)$. The total projected divergence is zero. Its full divergence lies in $\operatorname{span}S_{E\setminus Z}$, so injectivity in (N6.4) makes it zero. Set $D_e=j_e/a_e(u)>0$ on nonzero residuals and arbitrary positive $D_e$ on zero residuals. Then $SD(b-S^{\mathsf T}u)=0$, proving $u\in\mathcal R(S,b)$. The reverse inclusion in $P_F$ follows from positive basis averaging, so $\mathcal R=P_F$ is convex.

If $\mathcal R$ is convex, it is $\operatorname{relint}H$. For positive relative dimension, the facet argument of Theorem N3.1 uses only exact-sign membership and shows that every facet is supplied by a one-sided residual. Thus $H$ is the weak $F$-halfspace intersection in $Q$, and $P_F$ is its bounded relative interior. In dimension zero, $P_F=Q=H$ is a singleton, even with constant nonzero residuals. $\square$

#### Corollary N6.2. Static exponential-balance models

Suppose freely varying log coordinates $u\in\mathbb R^d$ have fluxes
$$
J_e(u,\kappa)
=\kappa_eh_e(u)\bigl(\exp(b_e-s_e^{\mathsf T}u)-1\bigr),
\qquad h_e(u)>0,\quad 0<\kappa_e<\infty,
$$
with independent multipliers and full-row-rank $S$. Their stationary coordinates satisfying $SJ=0$ are exactly $\mathcal R(S,b)$.

**Proof.**
The affinity and the parenthesized factor have identical signs. Every allowed flux has that exact sign. Conversely divide any exact-sign stationary current by the nonzero positive-factor expression to obtain positive finite multipliers, choosing them arbitrarily on zero-affinity channels. This is precisely the positive diagonal sign-balance criterion above. $\square$

This is stationary membership, not nonlinear stability or uniqueness. Additional conservation manifolds require intersecting the unrestricted log-coordinate set with the physically allowed manifold; unrestricted convexity need not survive. Tied multipliers, bounded multiplier boxes and shared enzyme budgets are excluded.

### N7. Attribution, validation and remaining scope

The accompanying exact certificate checks the original rational balance equations, rates, midpoint and all theta triples of Section N5. Additional finite graph diagnostics compare the extremal-edge test with an independently implemented hull-facet criterion; their floating convex-hull calculation is diagnostic, not an exact universal certificate. The general claims rest on the proofs.

Part I's candidate increment is the full fixed-driving global criterion, its exact relative-dimension/current treatment, finite-probe completeness consequence, and minimum single-drive local-certification obstruction. The following contributions are explicitly inherited:

- Weighted-regression hull and bounded-polyhedral-union geometry [N1].
- Extreme path occupation bounds and tree-dominant kinetics [N4].
- Boundedness through strong connectivity for difference constraints [N2].
- Harmonic-potential orientation cells and positive-flow realization [N3].
- The earlier all-driving cactus mechanism and its nonlinear Hodge neighbor, discussed in Part II.
- Separate all-driving matrix classifications and controlled-network resource families, which are not claimed here.

The exact criterion closes the parent's general fixed-driving convexity gap. This does not by itself establish external acceptance or worldwide priority. The source audit records the literature access limits.

At the time of this retained study, no efficient complexity bound for extracting extremal edges had been established. Part A, IC4 now supplies the drive-parameter and cycle-rank algorithms, while IC2 supplies the unrestricted specified-edge hardness theorem. Finite precision, fixed kinetic resources, nonlinear stability, experimental molecular realization and arbitrary concentration constraints remain outside the conclusions.

### References added in Part I

[N1] C. Z. Gilstein and E. E. Leamer. The Set of Weighted Regression Estimates. Journal of the American Statistical Association 78(384), 942–948 (1983). DOI [10.1080/01621459.1983.10477044](https://doi.org/10.1080/01621459.1983.10477044). Official abstract and metadata accessed; complete text access remains limited. The abstract explicitly announces bounded polytope unions formed by residual-zero hyperplanes.

[N2] G. Hetyei. Labeling regions in deformations of graphical arrangements. [arXiv:2312.06513](https://arxiv.org/abs/2312.06513), including an accessible [author manuscript](https://math.charlotte.edu/wp-content/uploads/sites/909/2024/03/2023_06.pdf). Bounded-region/SCC criteria and flow/separation ingredients are prior; precise versions and theorem locations appear in the source record.

[N3] A. Abrams and R. Kenyon. Fixed-Energy Harmonic Functions. Discrete Analysis 2017:18. DOI [10.19086/da.2730](https://doi.org/10.19086/da.2730). [Author preprint](https://arxiv.org/abs/1505.05785). Orientation-cell representations and positive-flow constructions are direct predecessors.

[N4] C. Maes and K. Netočný. Heat Bounds and the Blowtorch Theorem. Annales Henri Poincaré 14, 1193–1202 (2013). DOI [10.1007/s00023-012-0214-8](https://doi.org/10.1007/s00023-012-0214-8). [Author manuscript](https://fys.kuleuven.be/english/staff/christ/files/pdf/pub/heatbouds.pdf). Pairwise path bounds and tree-dominant order constructions are inherited.

## Part II. Retained complete study

The following is the complete mathematical text of the predecessor manuscript, from its title through its reference list. Its original numbering and scope are preserved, so every parent theorem used above has an explicit statement and proof here. The earlier statements and proofs are included for self-contained reference; no external peer review or Lean verification is implied.



## Joint steady-state attainability under fixed thermodynamic driving

### Abstract

Thermodynamic bounds constrain individual chemical-potential observables, but their simultaneous satisfaction need not characterize a realizable steady state. We study finite connected reversible first-order networks in which every forward/backward rate ratio is fixed and the positive scale of each reaction pair can be adjusted independently. We prove that the attainable stationary log-ratio domain is convex for every driving vector if and only if the undirected support graph is a cactus, provided the graph is simple. On a cactus, the exact domain is affinely equivalent to a product of open simplices indexed by driven cycles. On every noncactus simple graph, two strictly positive kinetic choices yield globally attracting stationary states whose log-ratio midpoint has a strict inward cut and is unattainable for every admissible kinetic choice. For networks formed by internally disjoint parallel paths, we further classify convexity at each fixed driving: every path with an internal vertex must have extremal total bias. This distinguishes the attainable-set problem from an existing nonlinear Hodge cactus criterion. A four-state, five-channel example has entirely rational rates and probabilities. Its blind point passes every valid affine potential window, and its exact distance from the attainable set can be made arbitrarily large by increasing the driving. Classical weighted-regression geometry identifies the strongest possible closed scalar-window envelope with the convex hull of spanning-tree equilibrium potentials. We also give an exact, reference-dependent minimum multiplier-contrast formula, with constructive primal and cut-based dual certificates. All results concern the stated kinetic control class; they do not invalidate existing necessary thermodynamic inequalities.

### 1. Question, scope, and prior work

A thermodynamic window bounds a single observable, such as a chemical-potential difference or a logarithm of a concentration monomial. Recent chemical-probe bounds treat such observables for general reaction networks [1]. The inverse question studied here is different: after all such valid scalar windows have been satisfied, do there exist strictly positive kinetic parameters that make the proposed concentrations stationary?

We answer an exact structural version for reversible pseudo-first-order networks. The forward/backward ratio of **every edge** is fixed. Only a common positive multiplier of the two rates on that edge may vary. The graph is finite, connected and simple. Chemical potentials are expressed as logarithms of concentration ratios to a fixed reference species. Internal total concentration is fixed by normalization. External reservoirs can supply the nonconservative driving; an undriven equilibrium network is the special case in which all cycle biases vanish.

Our main contributions are the universal convexity classification in Theorem 4.3, the fixed-driving parallel-path classification in Theorem 4.4, and their consequences for the completeness of scalar-window information. The rational example, exact blind distance, robust extension to every noncactus graph, and inverse kinetic certificates make the distinction operational. No claim is made that nonlinear chemical feasible regions or sign-compatible flux constraints were previously unknown.

The separation of prior results is essential. Flux/force sign consistency and oriented-matroid methods are established in biochemical thermodynamics [2,3]. Metabolic thermodynamic analysis already restricts feasible force orthants [4], and related work describes unions of feasible metabolite and flux polytopes [5]. The weighted-least-squares geometry used in Section 3 has direct predecessors in Gilstein and Leamer [6], Ben-Tal and Teboulle [7], Hanke and Neumann [8], and Forsgren [9]. We reproduce the elementary determinant argument needed here, without claiming its priority. Pairwise occupation bounds for Markov networks also precede chemical-probe bounds [10]. A 2025 seminar announced a bounded-chamber characterization in a related current-space problem [11]; a full corresponding paper was not obtained in this audit, so no novelty claim is made for a general hyperplane-arrangement characterization.

The cactus structural motif itself is not new. Pardo-Guerra, Thapa, and Washburn [13, Theorem V.9] characterize when a nonlinear Hodge selector agrees with the ordinary Hodge projector for every input. They use edge-disjoint cycle supports and a shared-path obstruction, and identify the same smallest noncactus graph. Our question varies independent positive edge scales at a fixed driving vector and asks whether the resulting entire stationary-state set is convex. The two properties do not coincide pointwise in the driving: Section 4.4 gives an exact fixed-driving classification, and Section 4.5 shows a convex attainable set at the particular input where [13] demonstrates unequal selectors. Neither the graph motif nor the elementary minimality fact is counted as an original contribution here.

The precise stationary-attainability classifications were not found in the literature inspected for this manuscript. This is a bounded literature finding, not a worldwide priority certificate. In particular, the full texts of [6–9] were not obtained: only their publisher abstracts and metadata were checked. The mathematics below is self-contained for the stated claims and does not rely on an unexamined theorem from those papers. Source versions and access limits are recorded separately.

The comparison with [1] is to its published version, Physical Review X **16**, 041026 (26 October 2026), and accepted preprint arXiv:2407.11498v4. That work establishes necessary thermodynamic bounds. We neither attribute to it an unproved joint-sufficiency assertion nor claim that its valid inequalities are false. Here a *scalar window* always means an unconditional affine constraint in log-ratio coordinates. Joint sign tests, cut conditions, and conditional logical combinations are additional information, not members of that class.

### 2. Fixed-ratio networks and exact realizability

#### 2.1 Model

Let $G=(V,E)$ be a finite connected simple undirected graph. Choose one orientation $t(e)\to h(e)$ for each edge; this is only a notational choice. For $e\in E$, fix a real bias $b_e$ and ratio $r_e=e^{b_e}>0$. The admissible rate constants are

$$
k_e^+=c_e r_e,\qquad k_e^-=c_e,\qquad 0< c_e<\infty. \tag{2.1}
$$

For a positive concentration vector $x$, the net edge current and affinity are

$$
J_e=c_e(r_e x_{t(e)}-x_{h(e)}),\qquad
a_e=b_e+\log x_{t(e)}-\log x_{h(e)}. \tag{2.2}
$$

Let $B$ be the vertex-edge incidence matrix, with $-1$ at the tail and $+1$ at the head. The dynamics is $\dot x=BJ$. Consequently $\sum_v x_v$ is conserved. All examples are normalized to total concentration one; the same arguments apply at every positive total.

Fix a reference vertex $o$ and set

$$
u_o=0,\qquad u_v=\log(x_v/x_o)\quad(v\ne o).
$$

Every $u\in\mathbb R^{|V|-1}$ corresponds to exactly one positive probability vector

$$
\pi_v(u)=\frac{e^{u_v}}{\sum_w e^{u_w}}. \tag{2.3}
$$

Write $\mathcal R_G(b)$ for the set of $u$ for which some finite positive $c$ makes $\pi(u)$ stationary. Convexity will always refer to these $u$ coordinates, not to the probability simplex. Linear interpolation in $u$ is normalized geometric interpolation of probabilities.

The biases can be interpreted as fixed standard-potential and chemostat contributions in local detailed balance. Nonzero cycle sums require external driving. We do not identify this driven model with a closed, detailed-balanced isomerization system. A channel may include chemostatted reactants while remaining first order in the internal species.

#### 2.2 Positive kinetics and global attraction

**Lemma 2.1.** For every $c>0$ on a connected $G$, the dynamics at fixed total mass has exactly one positive stationary state. Every initial probability vector converges to it exponentially. The stationary vector depends continuously on the rates at every rate matrix whose positive support remains connected.

**Proof.** Use the row-generator convention: $Q_{ij}$ is the rate from $i$ to $j$, off-diagonal entries are nonnegative, and row sums are zero. For $\lambda>\max_i(-Q_{ii})$, $P=I+Q/\lambda$ is stochastic, has positive diagonal, and has the connected bidirectional support of $G$. A sufficiently high power of $P$ has all entries positive: any shortest path can be padded with diagonal steps. Hence $e^Q=e^{-\lambda}\sum_{k\ge0}\lambda^kP^k/k!$ is a positive stochastic matrix.

For a positive stochastic matrix $M$, let $\eta=|V|\min_{ij}M_{ij}>0$. If $\eta<1$, write $M=\eta\mathbf1 q^T+(1-\eta)R$, where $q$ is uniform and $R$ stochastic. For every signed row vector $z$ of total mass zero, $\|zM\|_1\le(1-\eta)\|z\|_1$. If $\eta=1$, $M$ has identical rows and the same conclusion holds with contraction factor zero. Contraction on the compact probability simplex gives a unique fixed point $\pi$ of $M=e^Q$. The vector $\pi e^{tQ}$ is another fixed point of $M$, so it equals $\pi$; differentiation gives $\pi Q=0$. Positivity follows from $\pi M=\pi$. Applying the contraction at integer times, and stochastic nonexpansiveness on the remaining fractional interval, proves exponential convergence (with any fixed positive exponent after one step when the contraction factor is zero).

For continuity, transpose the stationary equation and replace one row of $Q^T$ by $\mathbf1^T$, with corresponding right side one. The resulting square linear system is nonsingular. Indeed a homogeneous solution has zero total mass and satisfies all but possibly one stationary equation; the missing one follows from $\mathbf1^TQ^T=0$. Such a vector is invariant under the semigroup, and the preceding contraction forces it to vanish. The inverse matrix is continuous wherever its determinant is nonzero. This also proves continuity when some extra channels tend to zero, provided a connected positive subgraph survives. The single-vertex case is immediate. $\square$

This lemma is standard finite-state Markov theory; it is included to make stability and the later perturbation argument explicit. Stability does not need to be inferred from a thermodynamic inequality.

#### 2.3 Currents, cycles, and cuts

**Proposition 2.2 (exact realization).** A vector $u$ belongs to $\mathcal R_G(b)$ if and only if there exists $j\in\mathbb R^E$ such that

$$
Bj=0,\qquad \operatorname{sgn}(j_e)=\operatorname{sgn}(a_e(u))\quad(e\in E), \tag{2.4}
$$

where equality of signs includes $j_e=0$ when $a_e=0$.

**Proof.** Positive rates preserve the sign of $r_e x_t-x_h$, which is the sign of $a_e$ because the exponential is strictly increasing. Thus stationarity implies (2.4). Conversely take $x_v=e^{u_v}$. If $a_e\ne0$, put $c_e=j_e/(r_ex_t-x_h)>0$. If $a_e=0$, then $j_e=0$ and $r_ex_t=x_h$, so any positive $c_e$ works. This realizes $j$; normalization of $x$ preserves stationarity. $\square$

Orient every nonzero-affinity edge in the direction of its positive current, and omit zero-affinity edges. Condition (2.4) is equivalent to every retained edge belonging to a directed cycle. To prove necessity, take a strictly positive circulation on the retained directed edges. For an edge $p\to q$, let $W$ be the vertices reachable from $q$. If $p$ were outside $W$, there would be positive inflow into $W$ and no outflow, contradicting conservation. Thus a path returns from $q$ to $p$. Sufficiency follows by choosing one directed cycle through each retained edge and summing their unit circulations. No edge is left with zero current.

Equivalently, there is no cut with every nonzero crossing affinity directed inward and at least one crossing affinity nonzero. For if an edge belongs to no directed cycle, the reachable-set argument constructs such a cut. Conversely summing $Bj=0$ over an inward cut is impossible. Zero-affinity crossing edges carry zero current and cannot repair the imbalance.

These are classical circulation alternatives, applied here with **exact** flux signs. Replacing exact sign agreement by $j_ea_e\ge0$ alone would incorrectly permit zero current at nonzero affinity and destroy the strict-positive-rate model.

### 3. The maximum information available from scalar windows

This section translates classical weighted-regression geometry into the fixed-ratio model. Its linear algebra is background; it is not counted as a new regression theorem.

Assume $|V|\ge2$. Delete the reference row of $B$ to obtain $S\in\mathbb R^{d\times m}$, where $d=|V|-1$ and $m=|E|$. Connectedness gives full row rank, $Bj=0$ iff $Sj=0$, and $a=b-S^Tu$. By Proposition 2.2,

$$
u\in\mathcal R_G(b)\quad\Longleftrightarrow\quad
SD(b-S^Tu)=0\text{ for some positive diagonal }D. \tag{3.1}
$$

At zero affinity the corresponding diagonal entry may be any positive number. Since $SDS^T$ is positive definite,

$$
\mathcal R_G(b)=\{(SDS^T)^{-1}SDb:D>0\text{ diagonal}\}. \tag{3.2}
$$

For each spanning tree $T$, let $u_T$ be the unique reference-normalized potential satisfying $S_T^Tu_T=b_T$. It is obtained by summing the prescribed edge biases along tree paths. Put

$$
H_G(b)=\operatorname{conv}\{u_T:T\text{ a spanning tree of }G\}. \tag{3.3}
$$

**Lemma 3.1 (classical determinant averaging).** Writing $D=\operatorname{diag}(d_e)$,

$$
u(D)=\sum_T w_T(D)u_T,\qquad
w_T(D)=\frac{\prod_{e\in T}d_e}{\sum_{T'}\prod_{e\in T'}d_e}>0. \tag{3.4}
$$

**Proof.** A $d$-column submatrix of reduced incidence is nonsingular exactly when its edges form a spanning tree. A cycle gives a column dependence; an acyclic set with $|V|-1$ edges is a spanning tree. Leaf elimination gives $|\det S_T|=1$. Write $X=S^T$. Cauchy–Binet gives

$$
\det(X^TDX)=\sum_T\det(X_T)^2\prod_{e\in T}d_e.
$$

For coordinate $\ell$, replace column $\ell$ of $X$ by $b$, obtaining $X^{(\ell)}$. Then $X^TDX^{(\ell)}$ replaces column $\ell$ of the normal matrix by $X^TDb$. Cauchy–Binet and Cramer's rule for each tree give numerator
$\sum_T\det(X_T)^2(\prod_{e\in T}d_e)(u_T)_\ell$. Singular subsets contribute zero. Dividing proves (3.4). $\square$

**Theorem 3.2 (ideal scalar envelope).** The attainable domain is nonempty and path connected, and

$$
\mathcal R_G(b)\subseteq\operatorname{relint}H_G(b),\qquad
\overline{\operatorname{conv}\mathcal R_G(b)}=H_G(b),\qquad
\operatorname{conv}\mathcal R_G(b)=\operatorname{relint}H_G(b). \tag{3.5}
$$

Consequently the intersection of all valid **closed** affine scalar windows is $H_G(b)$. If all valid strict windows are included as well, the intersection is exactly $\operatorname{relint}H_G(b)$.

**Proof.** Equation (3.2) gives nonemptiness. Joining two positive diagonals by a line segment gives a continuous path of realizable potentials. Positive weights on every generating vertex in (3.4) place $u(D)$ in the relative interior of $H_G(b)$: a supporting affine functional attaining its maximum at such a positive average must be constant on all generators.

For a fixed tree $T$, set $d_e=M$ on $T$ and $d_e=1$ elsewhere. Its term in the denominator of (3.4) has degree $d$, while every other tree term has degree at most $d-1$. Thus $u(D)\to u_T$ as $M\to\infty$. Every vertex generator lies in the closure, proving the closed-hull identity.

For completeness, if a convex set $C$ is dense in a convex polytope $H$ and contained in its relative interior, then $C=\operatorname{relint}H$. Indeed, around any relative-interior point $z$, choose a small full-dimensional simplex in $\operatorname{aff}H$ containing $z$ in its interior. Approximate its vertices by points of $C$ sufficiently closely that $z$ remains inside their simplex; convexity puts $z$ in $C$. Apply this to $C=\operatorname{conv}\mathcal R_G(b)$.

Every closed valid affine window contains the closed convex hull; finite-dimensional separation excludes every point outside it. A relative-boundary point of $H$ has a supporting functional that is nonconstant on $H$. Formula (3.4) makes the corresponding bound strict at every attainable point, so including strict windows excludes that boundary point. Conversely all valid strict or weak affine inequalities hold throughout the convex hull of the attainable set. This proves the final statement, including the singleton case by relative-interior convention. $\square$

An elementary reaction probe is an affine function of $u$. For pairwise probes, the tree values are sums of $b_e$ along simple paths; every simple path extends to a spanning tree, so the extremal path bounds have the same exact endpoints. For more general probes, Theorem 3.2 defines the **strongest possible** scalar information independently of any particular implementation. A finite list of selected probes can be weaker. The theorem does not claim that a specific software package enumerates this ideal envelope.

Finite positive rates usually do not attain nonconstant supporting bounds: all tree weights in (3.4) remain positive. Closed-window boundary saturation can therefore require a singular kinetic limit. The explicit nonconvex obstruction below lies beyond this boundary issue: it is a convex combination of two genuinely attainable points and passes even all strict valid windows.

### 4. Which graphs make scalar information complete?

#### 4.1 Cactus networks

A connected simple graph is a *cactus* when every edge lies on at most one simple cycle. Trees and the one-vertex graph are included. Choose a cyclic orientation on each cycle $C$; reverse $b_e$ and $a_e$ when an edge's reference orientation disagrees. Set $\beta_C=\sum_{e\in C}b_e$ in that cyclic orientation.

**Proposition 4.1 (exact cactus domain).** On a cactus, $u\in\mathcal R_G(b)$ if and only if:

1. every bridge has $a_e(u)=0$;
2. on a cycle with $\beta_C=0$, all affinities vanish;
3. on a cycle with $\beta_C\ne0$, every affinity has the strict sign of $\beta_C$.

The domain is nonempty and affinely equivalent to

$$
\prod_{C:\beta_C\ne0}\{\theta\in\mathbb R^{|C|}:\theta_e>0,\ \sum_e\theta_e=1\}, \tag{4.1}
$$

through $a_e=\beta_C\theta_e$. Its dimension is $\sum_{C:\beta_C\ne0}(|C|-1)$.

**Proof.** Every circulation is a sum of cycle circulations. Orient each nonzero current positively, find a directed cycle as in Section 2, and subtract the smallest current on that cycle. The remainder is a nonnegative circulation with strictly fewer nonzero edges; repeating terminates after finitely many steps. The simple cycles of a cactus have edge-disjoint supports; hence every circulation is zero on bridges and constant around each cycle. Exact sign matching forces the stated conditions, because the affinity sum around a cycle is $\beta_C$.

Conversely choose a nonzero cycle current with the sign of $\beta_C$ on every driven cycle and zero currents elsewhere. The edge-disjoint sum is a sign-compatible circulation, so Proposition 2.2 supplies positive rates. To see all the parameters in (4.1) are realizable, assign the displayed affinities, zero on the other edges. The difference $b-a$ sums to zero around every simple cycle. Sum $b-a$ along a spanning tree to define $u$; each omitted edge closes a cycle and therefore satisfies the same potential-difference equation. The potential is unique modulo a constant, fixed by $u_o=0$. This is an affine bijection. The product is nonempty and has the stated dimension. $\square$

In particular, the domain is convex and equals $\operatorname{relint}H_G(b)$ by Theorem 3.2. Strict and equality scalar information is therefore complete on a cactus. Closed windows additionally contain limiting boundary states.

#### 4.2 A graph obstruction

**Lemma 4.2 (theta subgraph).** A finite simple noncactus graph contains three internally vertex-disjoint paths with common distinct endpoints. At least two of those paths have length at least two.

**Proof.** Some edge belongs to two distinct simple cycles. One cycle has a path excursion outside the other: choose consecutive intersections with the other cycle enclosing an edge not on it. The excursion and the two arcs of the other cycle form the three paths, with disjoint interiors. In a simple graph there is at most one edge directly joining the two endpoints, so at most one path can have length one. $\square$

#### 4.3 Universal convexity classification

**Theorem 4.3 (cactus criterion).** For a finite connected simple graph $G$, the following are equivalent:

1. $\mathcal R_G(b)$ is convex for every real edge-bias vector $b$.
2. For every $b$, all valid strict and weak affine scalar windows together determine the exact attainable log-ratio domain.
3. $G$ is a cactus.

If $G$ is not a cactus, there is a fixed $b$ and two strictly positive rate systems on **all** edges of $G$ whose unique globally attracting stationary log-ratio vectors have an unattainable midpoint. The midpoint has a strict inward cut, so its nonattainability persists in a neighborhood.

**Proof.** Proposition 4.1 proves (3)$\Rightarrow$(1). Theorem 3.2 gives the equivalence of (1) and (2), separately for each $b$. It remains to construct the counterexample whenever $G$ is not a cactus.

Take the theta paths from Lemma 4.2, with terminals $s,t$, all oriented from $s$ to $t$. Call them $P_0,P_-,P_+$, choosing $P_0$ of length $L\ge2$. Give them total biases $0,-1,+1$, respectively. Set every $P_0$ bias to zero; on the other paths place their total bias on one edge. Define $\delta=1/2$ and endpoint potentials

$$
u_s^A=u_s^B=0,\qquad u_t^A=-\delta,\qquad u_t^B=\delta.
$$

List $P_0$ as $x_0=s,x_1,\ldots,x_L=t$. For $1\le j\le L$ set

$$
u^A_{x_j}=-\delta\left(\frac34+\frac{j-1}{4(L-1)}\right),\qquad
u^B_{x_j}=\delta\left(\frac14+\frac{3(j-1)}{4(L-1)}\right). \tag{4.2}
$$

The $P_0$ forces are strictly positive at $A$ and strictly negative at $B$. For either other path $P$ of length $K$, let $\beta\in\{-1,1\}$ be its total bias and $B_j$ its cumulative bias through edge $j$. Put

$$
u_j^\sigma=B_j-\frac jK(\beta-u_t^\sigma),\qquad \sigma\in\{A,B\}. \tag{4.3}
$$

Every force on $P$ is $(\beta-u_t^\sigma)/K$. Thus $P_-$ carries negative force at both endpoints, and $P_+$ positive force at both. Choose constant currents on $(P_0,P_-,P_+)$ as $(1,-2,1)$ at $A$ and $(-1,-1,2)$ at $B$. They have the required signs and sum to zero at the terminals, so both potentials are exactly realizable on the theta by Proposition 2.2.

At their midpoint $w$, the $P_0$ potentials are

$$
w_s=w_t=0,\qquad w_{x_j}=-\frac\delta4+\frac{\delta(j-1)}{4(L-1)}. \tag{4.4}
$$

The vertex $v=x_1$ is a strict sink on $P_0$: the force into it from $s$ is $\delta/4>0$, and the force from $v$ to $x_2$ is $-\delta/[4(L-1)]<0$.

Extend the theta to a connected spanning subgraph $H$ by attaching a forest rooted at its vertices. This can be done by repeatedly connecting an unreached vertex to the reached component. Give forest edges bias zero and give every attached vertex the potential of its root at each endpoint. All forest currents then vanish; arbitrary positive symmetric rates realize them. The two endpoint generators on $H$ remain irreducible.

Let $W$ consist of $v$ and its entire attached forest component. Exactly the two adjacent $P_0$ edges cross the $H$-cut of $W$, both inward at $w$. For each omitted edge of $G\setminus H$ crossing that cut, fix its bias so its affinity at $w$ is $+1$ if its reference orientation points into $W$, and $-1$ otherwise. For other omitted edges choose any finite bias. These choices are fixed and common to the two rate systems.

Now restore every omitted edge with reverse rate $\varepsilon>0$ and forward rate $\varepsilon e^{b_e}$, leaving the constructed $H$ rates unchanged. By Lemma 2.1, the two normalized stationary states and their log ratios converge to the $H$ states as $\varepsilon\downarrow0$. Their midpoint therefore converges to $w$. All finitely many cut affinities are strictly inward at $w$, so they remain inward for sufficiently small **positive** $\varepsilon$. At that midpoint, for every allowed positive rate choice, summing $\dot\pi_v$ over $W$ gives a strictly positive value: internal currents cancel and each crossing current enters $W$. The midpoint cannot be stationary. Both endpoints, in contrast, are actual stationary states with every rate positive and global attraction. This proves failure of convexity and completes the equivalence. $\square$

The quantifiers matter. The theorem does not say that every bias on a noncactus graph gives a nonconvex domain. At detailed balance, all cycle sums vanish and the domain is a singleton on any connected graph. It also does not cover multiple reversible channels on one vertex pair: three parallel channels on two states still produce a one-dimensional interval and invalidate a naive multigraph extension of the cactus condition.

#### 4.4 A complete fixed-driving criterion for parallel paths

The topology alone cannot answer whether a particular experiment has a nonconvex attainable domain. We now resolve that question for an infinite family of networks containing every theta subdivision. Suppose $G$ consists exactly of $k\ge2$ distinct $s$--$t$ paths $P_1,\ldots,P_k$ with pairwise disjoint internal vertex sets, oriented from $s$ to $t$. The graph remains simple, so at most one path has length one. Let $L_p$ be the length of $P_p$, let $\beta_p$ be its total bias, and write

$$
\beta_- =\min_p\beta_p,\qquad \beta_+=\max_p\beta_p,\qquad \delta=u_t-u_s.
$$

For edge $j$ on path $p$, write its affinity as $a_{p,j}$; necessarily $\sum_j a_{p,j}=\beta_p-\delta$.

**Theorem 4.4 (driving-dependent parallel-path criterion).** If $\beta_-=\beta_+$, the attainable domain is the singleton with every affinity zero. If $\beta_-<\beta_+$, its exact description is

$$
\beta_-<\delta<\beta_+,\qquad
\begin{cases}
a_{p,j}>0\text{ for all }j,&\beta_p>\delta,\\
a_{p,j}=0\text{ for all }j,&\beta_p=\delta,\\
a_{p,j}<0\text{ for all }j,&\beta_p<\delta.
\end{cases} \tag{4.5}
$$

In this nontrivial case, $\mathcal R_G(b)$ is convex if and only if

$$
L_p\ge2\quad\Longrightarrow\quad \beta_p\in\{\beta_-,\beta_+\}
\quad\text{for every }p. \tag{4.6}
$$

For a fixed $\delta$ in the displayed interval, the affinities on each path with $\beta_p\ne\delta$ form the scaled open simplex $a_{p,j}=(\beta_p-\delta)\theta_{p,j}$, $\theta_{p,j}>0$, $\sum_j\theta_{p,j}=1$; a path with $\beta_p=\delta$ has all affinities zero. Thus (4.5) also describes every zero-current section of the domain.

**Proof.** At an internal path vertex, conservation makes the current constant along the path; write it $j_p$. Exact sign agreement therefore forces all affinities on that path to have the sign of $j_p$, with all zero when $j_p=0$. Their sum fixes that sign as the sign of $\beta_p-\delta$. Conservation at $s$ is $\sum_p j_p=0$. If the path totals are not all equal and $\delta\le\beta_-$, every $j_p$ is nonnegative and at least one is positive, which is impossible. The case $\delta\ge\beta_+$ is analogous. If all totals equal $\beta$, then $\delta\ne\beta$ makes every path current have the same strict sign, while $\delta=\beta$ forces all affinities and currents to vanish. Zero cycle sums then determine a unique potential modulo the reference gauge.

Conversely, when (4.5) holds, there is at least one positive-current path and at least one negative-current path. If their counts are $N_+$ and $N_-$, assign $j_p=1/N_+$ on the former, $j_p=-1/N_-$ on the latter, and zero on the others. Their sum is zero, giving a sign-compatible circulation. Proposition 2.2 realizes it with strictly positive rates, including on zero-current paths. All affinity assignments described after (4.6) are compatible: if $B_{p,j}$ is the cumulative bias along path $p$, reconstruct the internal potential as

$$
u_{p,j}=u_s+B_{p,j}-\sum_{i=1}^j a_{p,i}. \tag{4.7}
$$

The path sums make every terminal potential equal $u_s+\delta$. Internally disjoint paths introduce no further consistency condition. This proves the exact domain, nonemptiness, and the simplex description.

Suppose (4.6) holds. For every path with an internal vertex, the sign in (4.5) is fixed throughout $\beta_-<\delta<\beta_+$: it is negative at a minimum-bias path and positive at a maximum-bias path. On a length-one path the sole affinity already equals $\beta_p-\delta$, so its sign condition, including zero, adds no restriction. Hence the domain is exactly an intersection of affine strict inequalities and is convex. This also covers a direct path with a strictly intermediate total bias.

For necessity, suppose a path $P_0$ of length $L\ge2$ has $\beta_-<\beta_0<\beta_+$. Choose $\epsilon>0$ so small that $\beta_0\pm\epsilon$ lie strictly between the extremes and differ from every path total. Set $\delta_A=\beta_0-\epsilon$ and $\delta_B=\beta_0+\epsilon$. On $P_0$, prescribe

$$
a^A_{0,1}=3\epsilon/4,\quad a^A_{0,j}=\epsilon/[4(L-1)]\ (j\ge2),
$$
$$
a^B_{0,1}=-\epsilon/4,\quad a^B_{0,j}=-3\epsilon/[4(L-1)]\ (j\ge2). \tag{4.8}
$$

These have the correct path sums $+\epsilon$ and $-\epsilon$. On every other path, distribute $\beta_p-\delta_A$ or $\beta_p-\delta_B$ equally among its edges. Formula (4.7) gives two potentials satisfying (4.5), so both are realized with finite positive rates. At their midpoint the first $P_0$ affinity is $\epsilon/4>0$ and the second is $-\epsilon/[4(L-1)]<0$. The first internal vertex has only these two incident edges, both directing current into it. It is a strict sink, so the midpoint is unattainable. This proves nonconvexity. $\square$

Repeated path totals cause no omission in this argument: if they equal an interior $\delta$, all their edges must have zero affinity, and the extremal paths still carry opposing currents. Equal totals for all paths give the separate singleton case. The criterion determines convex and nonconvex regions of driving space on the same noncactus support; an intermediate bias on a direct edge behaves differently from an intermediate bias on a path with internal species.

#### 4.5 Exact comparison with the nonlinear Hodge example

The distinction from [13] can be checked at its own example without numerical optimization. Use vertices $1,2,3,4$, edges $(1\to2,2\to3,1\to3,3\to4,4\to1)$, and biases $(5,0,0,0,0)$, as in [13, Eq. (58)--(59)]. The three paths from $1$ to $3$ have lengths $(2,1,2)$ and total biases $(5,0,0)$. By Theorem 4.4 the full attainable domain, in gauge $u_1=0$, is

$$
0< u_4< u_3< u_2<5. \tag{4.9}
$$

It is a convex open simplex. In affinity coordinates, this is equivalently four positive values on edges $12,23,34,41$ summing to $5$, with $a_{13}=-a_{34}-a_{41}$.

Nevertheless the ordinary Hodge residual in this affine class is

$$
a_H=(15/8,15/8,-5/4,5/8,5/8). \tag{4.10}
$$

Indeed it equals $b-B^Tu$ for $(u_2,u_3,u_4)=(25/8,5/4,5/8)$ and satisfies $Ba_H=0$, which uniquely determines the ordinary Hodge residual. At vertex $1$, however,

$$
(B\sinh a_H)_1=\sinh(5/8)+\sinh(5/4)-\sinh(15/8)<0. \tag{4.11}
$$

The strict inequality follows from the addition formula for $\sinh$ and $\cosh t>1$ for $t>0$. Thus $a_H$ fails the nonlinear coclosed equation of [13], although the complete attainable domain at this bias is convex. A pointwise selector disagreement cannot by itself certify pointwise nonconvexity of the kinetic control family. This does not claim that all conceptual connections to Hodge theory are absent: (3.1) already describes the attainable set by a family of positive weighted linear projections. The new distinction is the geometry of that entire family at a specified driving, beyond one selected representative.

### 5. A fully rational stable obstruction

#### 5.1 Four states and five reversible channels

Take vertices $a,b,c,d$, reference $a$, and oriented edges

$$
e_1:a\to b,\ e_2:b\to c,\ e_3:c\to a,\ e_4:a\to d,\ e_5:d\to c.
$$

Fix $r=(1,1,16,16,1)$. The following two choices are exact:

| Quantity | System A | System B |
|:--|:--|:--|
| Unnormalized $x$ | $(1,1/2,1/4,1)$ | $(1,9/8,4,9)$ |
| Reverse rates $c$ | $(2,4,2/3,1/15,4/3)$ | $(8,8/23,1/63,2/7,2/5)$ |
| Forward rates $rc$ | $(2,4,32/3,16/15,4/3)$ | $(8,8/23,16/63,32/7,2/5)$ |
| Unnormalized current $J$ | $(1,1,2,1,1)$ | $(-1,-1,1,2,2)$ |
| Stationary probability $\pi$ | $(4,2,1,4)/11$ | $(8,9,32,72)/121$ |

For either current,

$$
BJ=(-J_1+J_3-J_4,\ J_1-J_2,\ J_2-J_3+J_5,\ J_4-J_5)=0.
$$

Every entry satisfies $J_e=c_e(r_ex_t-x_h)$. Thus these are genuine stationary states with the same five rate ratios. Normalizing the concentrations scales all currents by the same positive factor and preserves zero divergence. Lemma 2.1 gives global exponential attraction.

Their midpoint in log-ratio coordinates corresponds to

$$
x_M=(1,3/4,1,3),\qquad \pi_M=(4,3,4,12)/23. \tag{5.1}
$$

Indeed $x_{M,v}^2=x_{A,v}x_{B,v}$ entry by entry. For every positive admissible kinetics,

$$
\left.\dot\pi_b\right|_{\pi_M}
=c_1(\pi_a-\pi_b)+c_2(\pi_c-\pi_b)
=\frac{c_1+c_2}{23}>0. \tag{5.2}
$$

The midpoint is therefore impossible as a stationary state. Any affine potential window valid on all true stationary states accepts both endpoints and hence their midpoint, including strict windows. This conclusion applies to any number of windows and even to their ideal complete family.

![Figure 1. The rational diamond and its strictly impossible inward-cut region. Edge arrows specify reference orientations, not the actual current directions. The right panel projects full log-ratio space onto two coordinates; A and B have different third coordinates. Shading excludes every third-coordinate value. Unshaded points are not asserted universally attainable.](figures/diamond_obstruction.png)

The example uses the smallest noncactus simple support, the same elementary graph minimum already recorded in [13, Proposition VI.1]. Every graph on at most three vertices is a cactus. A connected four-vertex graph with at most four edges is a tree or unicyclic and is also a cactus. The displayed graph has four vertices and five edges. Theorem 4.3 makes it a smallest possible support for our attainability obstruction as well; the new content of this example is its exact kinetic and geometric certificate, not the graph's minimality.

#### 5.2 Exact distance and scaling

Let $h=\log(4/3)>0$. In the fixed Euclidean gauge $(u_b,u_c,u_d)$, $u_M=(-h,0,\log3)$. The open set

$$
\mathcal D=\{u:u_b<0,\ u_b-u_c<0\} \tag{5.3}
$$

contains no attainable point: both incident currents enter $b$. Its complement is the union of two closed halfspaces. The distances from $u_M$ to those halfspaces are $h$ and $h/\sqrt2$, respectively. Hence

$$
\operatorname{dist}(u_M,\mathcal R_G(b))\ge h/\sqrt2.
$$

Let $q=(-h/2,-h/2,\log3)$ and $q_\epsilon=(-h/2,-h/2-\epsilon,\log3)$. For all sufficiently small $\epsilon>0$, the affinities of all five oriented edges at $q_\epsilon$ are strictly positive. The circulation $(1,1,2,1,1)$ and Proposition 2.2 realize $q_\epsilon$. Since $q_\epsilon\to q$ and $\|q-u_M\|=h/\sqrt2$,

$$
\boxed{\operatorname{dist}(u_M,\mathcal R_G(b))=\frac{\log(4/3)}{\sqrt2}.} \tag{5.4}
$$

The nearest point of the complement of $\mathcal D$ is uniquely $q$: its distance is strictly smaller than the distance to the other halfspace. This point is not attained with finite positive rates, because its $e_2$ affinity is zero while $e_1$ still drives current into $b$. Equation (5.4) is a distance infimum, and no positive-rate nearest state exists.

For every real $t>0$, exact sign agreement gives

$$
\mathcal R_G(tb)=t\mathcal R_G(b). \tag{5.5}
$$

For positive integer $n$, replace the five ratios and both unnormalized endpoint vectors by their entrywise $n$th powers. Preserve the two chosen currents and use $c_e=J_e/(r_ex_t-x_h)$ to obtain positive rational rates. All signs are preserved because positive powers preserve strict ordering. The midpoint is $(1,(3/4)^n,1,3^n)$ before normalization, and its distance is

$$
\frac{n\log(4/3)}{\sqrt2}. \tag{5.6}
$$

Thus the scalar-window blind distance has no uniform bound across driving strengths. The driving increases with $n$; no unbounded distance is asserted at a fixed finite energy budget. Conversely (5.5) shows that the log-domain nonconvexity persists at arbitrarily weak nonzero driving, with a proportionately shrinking distance.

### 6. Exact inverse kinetic contrast

Feasibility alone permits arbitrarily disparate rates. We now quantify the minimum disparity relative to a specified reference kinetics. Let $v_1,\ldots,v_m\in\mathbb R^d$, $m\ge1$, be the reference reaction-flux vectors at a fixed target concentration. In the graph model, $v_e=B_e(\bar c_e r_ex_t-\bar c_e x_h)$ for chosen reference reverse rates $\bar c_e>0$. Multipliers $\kappa_e>0$ scale both reference rates.

Define

$$
K_*=\inf\left\{\frac{\max_e\kappa_e}{\min_e\kappa_e}:
\kappa_e>0,\ \sum_e\kappa_ev_e=0\right\}, \tag{6.1}
$$

with the infimum of an empty set equal to $+\infty$. This cost depends on the reference rates; it is not determined by thermodynamic affinities alone.

Write $V=[v_1\ \cdots\ v_m]$, $z=V\mathbf1$. If $V\ne0$, set

$$
\rho=\max\left\{|\textstyle\sum_e p_e|:
p\in\operatorname{im}V^T,\ \textstyle\sum_e|p_e|=1\right\}. \tag{6.2}
$$

The set is compact and nonempty, and $0\le\rho\le1$. If $V=0$, set $\rho=0$.

**Theorem 6.1 (minimum contrast).** If $\rho<1$, the infimum is attained and

$$
\boxed{K_*=(1+\rho)/(1-\rho).} \tag{6.3}
$$

If $\rho=1$, there is no finite positive stationary multiplier vector and $K_*=+\infty$. Moreover $K_*=1$ if and only if $z=0$.

**Proof.** Common scaling does not alter stationarity. A contrast at most $K\ge1$ exists precisely when $V\kappa=0$ for some $\kappa\in[1,K]^m$. Put $Z=V[-1,1]^m$. This is a compact centrally symmetric convex set whose support function is $h_Z(y)=\sum_e|y^Tv_e|$. The box condition is

$$
0\in\frac{K+1}{2}z+\frac{K-1}{2}Z.
$$

Finite-dimensional separation and symmetry make it equivalent to

$$
(K+1)|y^Tz|\le(K-1)\sum_e|y^Tv_e|\quad\text{for every }y. \tag{6.4}
$$

If the denominator on the right is zero then $y^Tz=0$, so that direction imposes no additional condition. Dividing in the other directions and using (6.2) gives $(K+1)\rho\le K-1$. For $\rho<1$ this is exactly (6.3) with $K\ge K_*$. At equality, membership in the closed box image supplies multipliers with entries at least one; if their actual contrast were smaller, necessity of (6.4) would contradict minimality. For $\rho=1$ no finite $K$ works. If $V=0$, all-one multipliers work. Finally $\rho=0$ is equivalent to all $y$ annihilating $z$, hence to $z=0$. $\square$

This is a direct application of classical convex separation and zonotope support functions [12]. Its role is an exact kinetic design certificate, not a new general separation principle. A primal witness is a multiplier vector in the box; a dual witness is one direction violating (6.4). When $\rho=1$, the maximizing direction has all nonzero $y^Tv_e$ of one sign and certifies absolute nonattainability.

#### 6.1 Graph cuts give all dual tests

In a graph, write $v_e=B_eg_e$ for the signed reference current $g_e$. For each nonempty proper vertex subset $W$, define $I_W$ and $O_W$ as the sums of the positive magnitudes of reference currents crossing inward and outward, respectively. Zero reference currents contribute neither. If both are zero, the cut imposes no constraint.

**Proposition 6.2 (cut form).** A contrast at most $K\ge1$ is feasible if and only if

$$
I_W\le K O_W\quad\text{and}\quad O_W\le K I_W
\quad\text{for every }W. \tag{6.5}
$$

If one side is positive and the other zero, no finite contrast is feasible. Otherwise

$$
K_*=\max\left(1,\max_{W:I_WO_W>0}\frac{I_W}{O_W},\
\max_{W:I_WO_W>0}\frac{O_W}{I_W}\right), \tag{6.6}
$$

with the all-zero-current case assigned $K_*=1$.

**Proof.** Taking $y=\mathbf1_W$ in (6.4) gives precisely (6.5). To see sufficiency, subtract a constant from an arbitrary vertex potential $y$ so its minimum is zero, then order its distinct levels. Write $y$ as a positive linear combination $\sum_j\alpha_j\mathbf1_{W_j}$ of nested upper level sets. For each edge, its potential difference has a constant sign across these level sets and telescopes. Therefore

$$
\sum_e|g_e||y_h-y_t|
=\sum_j\alpha_j\sum_e|g_e||\mathbf1_{W_j}(h)-\mathbf1_{W_j}(t)|.
$$

The signed numerator is the same linear combination before taking absolute value; the triangle inequality and the cut versions of (6.4) yield (6.4) for $y$. Theorem 6.1 completes the proof. $\square$

For the rational example at the reference $\bar c_e=1$, the target $x_A$ has exact minimum contrast $20$. A realizing vector is $(2,4,16/3,1,20)$, and the cut $\{d\}$ has inward/outward reference magnitudes $15$ and $3/4$, proving the matching lower bound. At $x_B$ the exact minimum is $23$. The vector $(23,1,1,527/56,527/40)$ realizes zero divergence and has minimum entry one and maximum entry $23$. The cut $\{b\}$ has inward and outward reference magnitudes $23/8$ and $1/8$, respectively, proving the matching lower bound. Normalization of either target multiplies every reference current by one common positive factor, leaving these contrasts unchanged.

### 7. Interpretation and limitations

The graph theorem concerns the ability to choose kinetics while keeping the driving ratios fixed. It does not say one fixed generator has multiple steady states: every generator in the study has only one. The nonconvexity belongs to the family of attainable states across different kinetic choices. Nor does it contradict energy conservation or detailed balance. At zero cycle driving the family collapses to a single equilibrium.

The logical loss in scalar windows is precise. Every affine scalar test is convex in $u$; the family can recover at most the convex envelope described in Section 3. Joint force directions can nevertheless produce an unavoidable inward cut. The cactus criterion identifies exactly when this loss is absent uniformly over fixed driving vectors for simple support graphs. An implementation that already checks joint thermodynamic sign feasibility is using information beyond scalar windows and is not subject to this particular incompleteness claim.

The results do not cover tied reaction multipliers, shared enzyme constraints, saturation kinetics, irreversible channels, time-dependent forcing, microscopic atomistic realizability, or arbitrary nonlinear reaction networks. The minimum-contrast theorem applies more generally as a static linear balance statement, but does not assert nonlinear dynamical stability. The distance uses a stated Euclidean gauge; its numerical value changes under a different metric. The no-go and convexity statements themselves do not depend on a norm choice.

All proofs in this manuscript are written mathematical arguments. Finite rational verification and numerical checks support specific examples, not the universal theorem. No external peer review or Lean kernel verification is asserted.

### References

1. S. Liang, P. De Los Rios, and D. M. Busiello, *Thermodynamic Space of Chemical Reaction Networks*, Physical Review X **16**, 041026 (2026). DOI: [10.1103/g875-ldn5](https://doi.org/10.1103/g875-ldn5). Published version and [arXiv:2407.11498v4](https://arxiv.org/html/2407.11498v4).
2. D. A. Beard, E. Babson, E. Curtis, and H. Qian, *Thermodynamic constraints for biochemical networks*, Journal of Theoretical Biology **228**, 327–333 (2004). DOI: [10.1016/j.jtbi.2004.01.008](https://doi.org/10.1016/j.jtbi.2004.01.008). [Author-hosted manuscript](https://sites.math.washington.edu/~curtis/0301.pdf).
3. F. Yang, H. Qian, and D. A. Beard, *Ab initio prediction of thermodynamically feasible reaction directions from biochemical network stoichiometry*, Metabolic Engineering **7**, 251–259 (2005). DOI: [10.1016/j.ymben.2005.03.002](https://doi.org/10.1016/j.ymben.2005.03.002).
4. M. G. Gollub, H.-M. Kaltenbach, and J. Stelling, *Probabilistic thermodynamic analysis of metabolic networks*, Bioinformatics **37**, 2938–2945 (2021). DOI: [10.1093/bioinformatics/btab194](https://doi.org/10.1093/bioinformatics/btab194). [Full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC8479673/).
5. W. Liebermeister, *Optimal metabolic states in cells*, author-hosted research text. [Available version](https://www.metabolic-economics.de/metabolic-economics/metabolic/pdf/cba_optimality_problems.pdf). Used only for the explicit prior description of flux/metabolite polytopes and kinetic realization; publication status was not established.
6. C. Z. Gilstein and E. E. Leamer, *The Set of Weighted Regression Estimates*, Journal of the American Statistical Association **78**(384), 942–948 (1983). DOI: [10.1080/01621459.1983.10477044](https://doi.org/10.1080/01621459.1983.10477044). Publisher abstract and metadata inspected; full text not obtained.
7. A. Ben-Tal and M. Teboulle, *A geometric property of the least squares solution of linear equations*, Linear Algebra and its Applications **139**, 165–170 (1990). DOI: [10.1016/0024-3795(90)90395-S](https://doi.org/10.1016/0024-3795(90)90395-S). Abstract and metadata inspected.
8. M. Hanke and M. Neumann, *The geometry of the set of scaled projections*, Linear Algebra and its Applications **190**, 137–148 (1993). DOI: [10.1016/0024-3795(93)90223-B](https://doi.org/10.1016/0024-3795(93)90223-B). Abstract and metadata inspected.
9. A. Forsgren, *On Linear Least-Squares Problems with Diagonally Dominant Weight Matrices*, SIAM Journal on Matrix Analysis and Applications **17**(4), 763–788 (1996). DOI: [10.1137/S0895479895284014](https://doi.org/10.1137/S0895479895284014). Abstract and metadata inspected.
10. C. Maes and K. Netočný, *Heat bounds and the blowtorch theorem*, Annales Henri Poincaré **14**, 1193–1202 (2013). DOI: [10.1007/s00023-012-0214-8](https://doi.org/10.1007/s00023-012-0214-8). [Author-hosted text](https://fys.kuleuven.be/english/staff/christ/files/pdf/pub/heatbouds.pdf). Published online in 2012; the volume year is 2013.
11. V. Lecomte, with S. Dal Cengio and D. Ropers, *Mapping thermodynamically feasible metabolic states*, LIPhy seminar, 13 November 2025. [Official abstract](https://liphy.univ-grenoble-alpes.fr/en/actualites/mapping-thermodynamically-feasible-metabolic-states). Abstract only; no full corresponding paper obtained in this audit.
12. S. Boyd and L. Vandenberghe, *Convex Optimization*, Cambridge University Press (2004), Sections 2.5 and 5. [Author-hosted book](https://web.stanford.edu/~boyd/cvxbook/). Used for standard finite-dimensional separation and linear-programming background.
13. S. Pardo-Guerra, A. Thapa, and J. Washburn, *The Cactus Criterion: When Nonlinear Hodge Theory Reduces to Linear on Graphs*, [arXiv:2604.17775v1](https://arxiv.org/html/2604.17775v1), 20 April 2026. Preprint; Sections V and VI are the closest graph-structural comparison. No journal publication is asserted.
