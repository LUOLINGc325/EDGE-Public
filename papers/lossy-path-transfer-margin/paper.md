# Safe transfer geometry in lossy trees: a terminal topology classification and sharp weak-link margins

**Wen Weixiang. Research manuscript, 29 November 2026.** Fixed-voltage phase model; complete written arguments; no external peer review or Lean verification is claimed. Equation numbers are local to Part I, the explicit three-node example in Part II, the general-tree proof in Part II, and Part III; references within each block use that block's numbers. Computational diagnostics supplement the proofs and do not certify infinite families.

## Abstract

We study balanced changes of two terminal injections in reciprocal lossy phase networks, with a freely adjusting synchronized frequency and a prescribed product of strictly monotone edge-angle intervals. For every finite tree, every pair of marked terminals, and every prescribed positive droop vector, we characterize exactly when the safe transfer set is an interval for every admissible line specification, baseline, and operating box: the terminal-to-terminal path must contain every edge of the tree. On a terminal-spanning path, an exact scalar parameterization makes every edge response monotone and proves that all safe solutions belong to one transfer interval. If any edge is off the terminal path, a strictly feasible–infeasible–feasible triple can be realized with strictly positive reciprocal losses and finite line strengths. The converse uses an explicit three-node example, an arbitrary-droop seed, a nonsingular finite-stiffness lifting argument, and uniqueness on a wider monotone box. For any specified tree, passive branches reduce exactly to one frequency admissibility interval, locating the source of gaps along the monotone terminal-path curve.

Two quantitative results complement this topology theorem. In a uniformly contractive class of heterogeneous paths, the complete finite transfer margin is bounded above and below by constants independent of both arm lengths times the sum of their directional attenuation products. The less attenuating arm controls the exponential rate. In mirror heterogeneous paths, adding a reciprocal terminal chord of strength κ gives the sharp all-safe-solution and complete-interval law C S_N + H κ + o(S_N+κ) for every vanishing sequence κ, without imposing Nκ→0. A lossless chord additionally gives an exact finite-size affine law for every nonnegative strength. These statements concern the specified phase-angle operating envelope, not unrestricted AC transfer capacity, voltage collapse, or a dynamic attraction basin. Tree elimination, monotone uniqueness, linear product response, and generic nonconvex power-flow geometry are established background; the contributions are the stated topology classification and finite nonlinear margin laws.

## Reading guide

The first question is whether two safe transfer values guarantee that every value between them is safe. On a tree, a passive branch can constrain the common frequency and remove intermediate values even when each fixed transfer has at most one state in the comparison box. Theorem D identifies exactly which marked terminal configurations rule this out for every admissible parameter choice. The second question is how large the guaranteed interval is; Theorems B and C quantify its attenuation and a specified chord intervention.

Here R is the radius of the largest centered interval contained in the safe transfer set, whereas rho is the largest absolute safe transfer. A disconnected set can have a large rho and a small R. On mirror terminal-spanning paths, the exact interval theorem makes them equal. The three-node example and Figure 1 illustrate why these quantities must otherwise remain distinct.

## 1. Question, scope, and relation to the inherited result

A pair of operating points can each satisfy every local phase-angle restriction while the intermediate balanced transfer fails. Conversely, local directional attenuation can make a safe transfer interval exponentially small even when each individual edge retains a fixed positive slope and phase slack. These are different questions: **connectedness of the complete feasible transfer set**, and **its quantitative size**. We address both with the synchronized frequency included as an unknown of the equations.

Throughout, a safe box is prescribed before the transfer is varied, contains the chosen baseline strictly in its interior, and lies inside the simultaneous monotonicity domain of both outgoing edge laws. Baseline injections are computed by substituting that operating state. The transfer changes only the two specified injection coordinates, by equal and opposite amounts. When a chord joins equal-phase terminals, the same baseline injections remain unchanged after its addition. When different physical networks or baselines are compared elsewhere, their own baseline injections are used.

The inherited manuscript [10] proved a sharp nonlinear margin Cηs^N in one uniform mirror path, with a symmetric angle box and a free frequency. It carefully distinguished the radius of a completely feasible centered interval from the largest absolute feasible transfer. Its original statement, proof, and auxiliary spectral results remain unchanged in the antecedent manuscript. The present paper is a self-contained mathematical extension; it does not silently change that symmetric angle box to the symmetric forward-injection box used in the chord theorem. Part I proves that the two finite radii in fact coincide for every mirror path with mirrored boxes, while Part III uses its own explicitly defined envelope.

The main structural theorem appears in Part II as **Theorem D**. It quantifies over each fixed finite tree and each already prescribed positive droop vector. A tree with a passive branch is not asserted to have a disconnected transfer set for every parameter choice. Rather, it fails the universal interval property: some admissible finite physical parameters and interior operating boxes produce a robust gap. The exact three-node example makes this distinction concrete.

The mathematical dependency order is as follows. Part I supplies the complete path parameterization and finite bounds (Theorems A and B). Part II gives the explicit obstruction, the finite-tree classification (Theorem D), and the exact frequency-window reduction for a specified tree. Part III proves the weak-chord laws (Theorem C). The proofs use only finite-dimensional analysis, elementary monotonicity and compactness, convergent products, and the ordinary implicit-function theorem. No unproved network-contraction principle is assumed.

## 2. Established work and the precise differences

Delabays, Jafarpour, and Bullo [1] develop a winding framework and synchronization algorithms for lossy networks, including monotone tree elimination. Plietzsch and collaborators [2] explain asymmetric linear response and tree edge-ratio weights caused by transmission losses. Lavaei, Tse, and Zhang [3] establish exact geometry and convexification properties of fixed-voltage tree injection regions, including uniqueness under their angle condition. These are substantive predecessors. Neither elimination, positive-slope uniqueness, nor multiplying directional slopes is claimed here as a new principle.

The topology theorem asks a distinct quantified question: for fixed marked terminals and a fixed positive droop vector, which trees guarantee intervalness of the **safe one-dimensional balanced-transfer image with a self-consistent frequency**, for every physical parameter and box choice? Part II supplies both directions and an exact passive-frequency reduction. Its counterexamples do not contradict [3], whose Pareto-front and convex-relaxation statements concern different geometric objects and constraints. Likewise, known convex solvability regions for trees with variable PQ-bus voltages and a slack bus [7] are not the constrained fixed-voltage, free-frequency slices considered here.

Coletta and Jacquod [4] analyze how a weak added line changes power flows and stability, including effects of its location. Generic improvement by adding an edge is therefore not the new observation in Part III. The claimed difference is a complete finite nonlinear operating-envelope law, including all safe solutions, a matching included interval, and every joint regime of network length and vanishing chord strength. General nonlinear feasibility restrictions [6] and earlier network performance bounds [8,9] also preclude treating “a sufficient safe set” or “an exponential network effect” as novel on its own.

Disconnected OPF feasible spaces, including three-bus acyclic examples, were already studied in [5]. The present result does not claim their first occurrence. Its additional restrictions and conclusion matter: voltage magnitudes are fixed, both outgoing slopes remain positive in one comparison box, every transfer has at most one synchronized state there, and the universal graph classification is exact. All prior-art comparisons are limited to the versions and sections recorded in the accompanying source audit; no worldwide priority certification is asserted.

Manik and collaborators [11] derive network sensitivities and finite edge-weight updates while retaining a linear approximation in the phase response. Herman and collaborators [12] establish exponential response under their nonuniform-chain assumptions. Lee and collaborators [13] give robust AC feasibility restrictions with distributed balancing. These results exclude broad novelty claims for finite edge changes, heterogeneous chains, or a free balancing variable; our conclusions instead require the specific full nonlinear safety-set and joint-limit quantifiers. Earlier small-network OPF geometry [14] and semicontraction on cohesive phase domains [15] also remain distinct from connectedness of a transfer-parameter set.


## Part I. Complete heterogeneous path intervals and finite margins

### 1. Network, coordinates, and exact reduction

Take a path consisting of a center vertex 0, a right arm with m edges, and a left arm with n edges, where m,n ≥ 1. Orient each arm away from the center. Let `a in {+,-}` label an arm and let `j=1,...,N_a` label its edges, where `N_+=m`, `N_-=n`. The angle on edge `(a,j)` is `x_j^a = theta_parent - theta_child`. Its reciprocal physical line law is `h_j^a`, and its baseline angle is `delta_j^a`. The directed slopes `(h_j^a)'(x)` and `(h_j^a)'(-x)` are strictly positive throughout the selected angle interval. More generally, the two outgoing laws can differ: the arguments below only use the increasing scalar maps defined next.

Baseline injections are computed from these baseline angles using the original network equations. We perturb only the endpoint injections by `+epsilon` at the right endpoint and `-epsilon` at the left endpoint. All other baseline injections remain unchanged. The synchronized frequency Omega is an unknown, and every node has a positive droop coefficient. Write d0 for the center droop and `d_j^a` for the droop at vertex j of arm a.

Define the **forward injection increment**

\[
 z_j^a=h_j^a(x_j^a)-h_j^a(\delta_j^a).
 \tag{1}
\]

The physical angle box becomes a product of closed flow intervals

\[
 J_j^a=[\ell_j^a,r_j^a],\qquad \ell_j^a<0< r_j^a.
 \tag{2}
\]

Let `x_j^a(z)` denote the inverse of (1) on that increasing branch, and define

\[
 g_j^a(z)=h_j^a(-\delta_j^a)-h_j^a(-x_j^a(z)).
 \tag{3}
\]

Then `g_j^a(0)=0` and `(g_j^a)'(z)>0`. The incoming contribution of this edge at its child changes by `-g_j^a(z_j^a)`. Consequently the complete synchronized nodal equations, after subtracting the baseline, are exactly

\[
 z_1^++z_1^-+d_0\Omega=0,
 \tag{4}
\]

\[
 z_{j+1}^a=g_j^a(z_j^a)-d_j^a\Omega
 \quad(1\le j< N_a),
 \tag{5}
\]

\[
 -g_m^+(z_m^+)+d_m^+\Omega=\varepsilon,
 \qquad
 -g_n^-(z_n^-)+d_n^-\Omega=-\varepsilon.
 \tag{6}
\]

No cycle constraint is lost because the graph is a path; summing the edge angles reconstructs the node phases up to a common additive constant. The same formulas apply to completely different arm lengths, edge strengths, losses, baseline angles, and positive droops.

For later notation, append an artificial terminal state

\[
 z_{N_a+1}^a=g_{N_a}^a(z_{N_a}^a)-d_{N_a}^a\Omega.
 \tag{7}
\]

Thus `z_{m+1}^+=-epsilon`, `z_{n+1}^-=epsilon`; this artificial state is not an additional physical edge and is not subject to an angle constraint.

### 2. Exact finite-network interval theorem

#### Theorem A — complete feasible set and coordinate monotonicity

Suppose each `g_j^a` is continuously differentiable on a neighborhood of its compact interval `J_j^a`, vanishes at zero, and has strictly positive derivative there. For arbitrary positive node droops:

1. Every safe synchronized solution is represented by one scalar `u=z_1^+`.
2. There is a compact interval `[u_L,u_R]`, with `u_L<0< u_R`, of all safe values of u.
3. Along this interval, every right-arm physical increment `z_j^+` is strictly increasing in u, every left-arm increment `z_j^-` is strictly decreasing in u, and epsilon is strictly decreasing in u.
4. The complete feasible transfer set is exactly

\[
 \mathcal A=[\varepsilon(u_R),\varepsilon(u_L)],
 \qquad \varepsilon(u_R)<0<\varepsilon(u_L).
 \tag{8}
\]

Hence it has no disconnected safe branches. Its centered radius and largest absolute feasible transfer are

\[
 R=\min\{-\varepsilon(u_R),\varepsilon(u_L)\},\qquad
 \rho=\max\{-\varepsilon(u_R),\varepsilon(u_L)\}.
 \tag{9}
\]

If the two arms, their flow boxes, and their droops are mirror images, reflection sends epsilon to `-epsilon`, so `R=rho` for every finite arm length. This last equality is stronger than merely having the same asymptotic constant in the original uniform-arm manuscript.

#### Proof

**Step 1: harmless global extensions.** Extend each g outside its own interval by the tangent affine function at the appropriate endpoint. The resulting global function is C1, is still zero at zero, and satisfies

\[
 0< c_j^a\le (g_j^a)'(z)\le C_j^a<\infty\quad(z\in\mathbb R)
 \tag{10}
\]

for some constants depending on this finite network. The derivative can fail to have a derivative at an endpoint, but no second derivative is needed. This extension is a proof device only; the final safe set uses exclusively original physical values on `J_j^a`. Any other extension satisfying these properties gives the same safe solutions.

For arbitrary real u and Omega, set `z_1^+=u`, `z_1^-=-u-d0 Omega`, and run (5), (7) with these extended functions. Define

\[
 H(\Omega,u)=z_{m+1}^+(\Omega,u)+z_{n+1}^-(\Omega,-u-d_0\Omega).
 \tag{11}
\]

The notation in the second term emphasizes the left-arm initial value.

**Step 2: one and only one self-consistent frequency.** At any parameter pair, define positive prefix products and droop sums along the corresponding arm orbit:

\[
 P_j^a=\prod_{k=1}^j (g_k^a)'(z_k^a),\qquad P_0^a=1,
 \tag{12}
\]

\[
 B_j^a=\sum_{k=1}^j d_k^a
      \prod_{\ell=k+1}^j(g_\ell^a)'(z_\ell^a),\qquad B_0^a=0.
 \tag{13}
\]

Holding the arm's initial value fixed gives

\[
 \partial_{z_1^a}z_{j+1}^a=P_j^a,\qquad
 \partial_\Omega z_{j+1}^a=-B_j^a.
 \tag{14}
\]

Write `P_+=P_m^+`, `P_-=P_n^-`, `B_+=B_m^+`, `B_-=B_n^-`, and

\[
 D=B_++B_-+d_0P_->0.
 \tag{15}
\]

Then

\[
 H_\Omega=-D\le-(d_m^++d_n^-)<0.
 \tag{16}
\]

Thus, for each fixed u, H is strictly decreasing, tends to opposite infinities as Omega tends to opposite infinities, and has exactly one zero. Denote it Omega(u). The implicit-function theorem gives a global C1 function, with

\[
 \Omega'(u)=\frac{P_+-P_-}{D},\qquad
 (z_1^-)'(u)=-\frac{B_++B_-+d_0P_+}{D}<0.
 \tag{17}
\]

At u=0, the baseline gives Omega=0 and every physical and artificial increment zero, so uniqueness gives precisely the baseline.

**Step 3: every edge moves monotonically.** For a right-arm physical edge with prefix index `j-1`,

\[
 (z_j^+)'=P_{j-1}^+-B_{j-1}^+\Omega'.
 \tag{18}
\]

The decomposition of B at this prefix yields

\[
 B_+\ge B_{j-1}^+\frac{P_+}{P_{j-1}^+}.
 \tag{19}
\]

Consequently the numerator of (18), after multiplication by D, is

\[
 P_{j-1}^+B_-+d_0P_{j-1}^+P_-+B_{j-1}^+P_-
   +(P_{j-1}^+B_+-B_{j-1}^+P_+)>0.
 \tag{20}
\]

The first term is already strictly positive. Likewise,

\[
 D(z_j^-)'=-\Big[
 P_{j-1}^-B_++d_0P_{j-1}^-P_++B_{j-1}^-P_+
  +(P_{j-1}^-B_--B_{j-1}^-P_-)\Big]<0.
 \tag{21}
\]

This uses the left-arm version of (19). At the right artificial terminal, epsilon is minus the terminal increment and therefore

\[
 \boxed{\varepsilon'(u)=
 -\frac{P_+B_-+B_+P_-+d_0P_+P_-}{B_++B_-+d_0P_-}<0.}
 \tag{22}
\]

The frequency itself need not be monotone, since the sign of `P_+-P_-` can change. No monotonicity of Omega is being assumed.

**Step 4: every safe solution and no others.** Each condition `z_j^a(u) in J_j^a` has a closed interval as its inverse image by (20), (21). The intersection of these finitely many intervals is an interval. It contains a neighborhood of u=0 because all intervals contain zero in their interiors and all states are continuous. It is compact because the first right-edge condition restricts u to the compact interval `J_1^+`. Call the intersection `[u_L,u_R]`.

For any u in this intersection all evaluated edge functions agree with the physical functions, so (4)--(7) give a physical safe synchronized solution with transfer epsilon(u). Conversely, any physical safe solution obeys these recursions and has its frequency equal to the unique zero of H for its first increment u. It is therefore already on this curve. Equation (22) proves (8), (9). Reflection gives the mirror-symmetric assertion. QED.

#### Exact scalar boundary certificate

The theorem gives a complete finite-network boundary computation rather than a local branch guess. For u≥0, right-arm increments are nonnegative and left-arm increments nonpositive; define

\[
 V_+(u)=\max\left\{\max_j\frac{z_j^+(u)}{r_j^+},
                        \max_j\frac{z_j^-(u)}{\ell_j^-}\right\}.
 \tag{23}
\]

This is strictly increasing from zero; the positive safe endpoint is the unique first value with `V_+(u_R)=1`. It lies in `(0,r_1^+]`. Similarly, for u≤0, use

\[
 V_-(u)=\max\left\{\max_j\frac{z_j^+(u)}{\ell_j^+},
                        \max_j\frac{z_j^-(u)}{r_j^-}\right\},
 \tag{24}
\]

which is strictly decreasing as a function of u; its first unit crossing when moving left from zero gives u_L in `[ell_1^+,0)`. A scalar root for Omega followed by these monotone boundary roots therefore covers all safe states. This is not a claim that any unverified floating-point bisection is a formal certificate; validated interval evaluation can certify the roots.

### 3. Uniform finite-length attenuation theorem

Theorem A needs only positive directed derivatives. The next theorem adds uniform conditions under which the entire nonlinear margin is comparable, at every finite pair of lengths, with a computable product law.

Assume constants

\[
 0< a\le M<\infty,\quad 0< q<1,\quad L\ge0,\quad
 0< b\le d<\infty,\quad 0< d_0\le d_c<\infty
 \tag{25}
\]

such that every physical edge satisfies

\[
 [-a,a]\subseteq J_j^a\subseteq[-M,M],\qquad
 0<(g_j^a)'(z)\le q\quad(z\in J_j^a),
 \tag{26}
\]

and `log (g_j^a)'` is L-Lipschitz on that edge's interval. Assume all noncentral node droops lie in `[b,d]`. These constants are independent of both lengths and of the arbitrary ordering of all edge/node parameters. The same tangent-affine extension used above preserves the q derivative bound and makes the log derivative globally L-Lipschitz: its logarithm is constant beyond each endpoint and agrees at the endpoint.

Set

\[
 s_j^a=(g_j^a)'(0),\qquad
 S_+=\prod_{j=1}^m s_j^+,
 \qquad S_-=\prod_{j=1}^n s_j^-.
 \tag{27}
\]

Define explicit constants

\[
 A_x=\exp\left(\frac{Lx}{1-q}\right),\quad
 B=\frac d{1-q},\quad
 r=\frac{ab}{2\{b+A_a(d_c+B)\}},
 \tag{28}
\]

\[
 c_* =\frac{r b}{A_a(2B+d_c A_a)},\qquad C_*=M A_M.
 \tag{29}
\]

#### Theorem B — finite-N two-sided margin bound

For all integers m,n≥1 and every network satisfying (25)--(26),

\[
 \boxed{c_*(S_++S_-)\le R\le\rho
             \le C_*\max\{S_+,S_-\}.}
 \tag{30}
\]

Every safe solution also satisfies

\[
 |\Omega|\le \frac{A_M M}{2b}(S_++S_-).
 \tag{31}
\]

The lower bound means that the **entire** interval

\[
 [-c_*(S_++S_-),c_*(S_++S_-)]
 \tag{32}
\]

is feasible. The upper bound covers **every** safe solution, not only the local branch. The constants may be conservative but are finite, explicit, and independent of m,n. No periodicity, convergence of the edge sequence, equal arm lengths, mirrored heterogeneity, or small departure from a uniform line is required.

#### Proof

**Lemma B1: normalized zero-frequency products.** For an arm, let

\[
 G_N=g_N\circ\cdots\circ g_1.
 \tag{33}
\]

For the zero-frequency orbit starting at t, global q-Lipschitzness gives `|z_j|≤q^(j-1)|t|`. By the chain rule and the logarithmic derivative hypothesis,

\[
 \left|\log\frac{G_N'(t)}{S_N}\right|
 \le L\sum_{j=1}^N|z_j|
 \le\frac{L|t|}{1-q}.
 \tag{34}
\]

Consequently, for `|t|≤x`,

\[
 A_x^{-1}S_N\le G_N'(t)\le A_xS_N,
 \qquad
 A_x^{-1}S_N|t|\le |G_N(t)|\le A_xS_N|t|.
 \tag{35}
\]

The sign of G_N(t) equals the sign of t. These are finite-N inequalities and do not require existence of an infinite-sequence limit.

**Lemma B2: exact endpoint decomposition.** Hold one arm's initial increment t fixed and denote its endpoint residual by

\[
 E_N(\Omega,t)=-z_{N+1}(\Omega,t).
 \tag{36}
\]

At every parameter pair its Omega derivative is B_N from (13), hence

\[
 b\le\partial_\Omega E_N\le\frac d{1-q}=B.
 \tag{37}
\]

The fundamental theorem of calculus therefore gives the **exact** identity

\[
 E_N(\Omega,t)=-G_N(t)+\widehat B_N(\Omega,t)\Omega,
 \qquad b\le\widehat B_N\le B.
 \tag{38}
\]

When Omega=0 one may choose the derivative as the value of the coefficient. This formula uses an average along a parameter segment and is not a linearization approximation.

**All-safe upper bounds.** Take any safe solution, put `u=z_1^+`, `v=z_1^-`, and abbreviate its two coefficients in (38) by `Bhat_+`, `Bhat_-`. Summing endpoint residuals gives

\[
 \Omega=\frac{G_m^+(u)+G_n^-(v)}{\widehat B_++\widehat B_-}.
 \tag{39}
\]

Since `|u|,|v|≤M`, (35) and `Bhat_++Bhat_-≥2b` prove (31). Eliminating Omega from the right residual gives

\[
 \varepsilon=
 \frac{\widehat B_+G_n^-(v)-\widehat B_-G_m^+(u)}
 {\widehat B_++\widehat B_-}.
 \tag{40}
\]

Each |G| is at most `A_M M` times its corresponding S. The right side is a weighted average bound, so its absolute value is at most `A_M M max(S_+,S_-)`. This proves the upper part of (30) for every safe solution. There is no assumption that Omega was small before deriving it.

**A uniform interval of safe initial values.** For every `u in [-r,r]`, consider frequencies in the bracket

\[
 |\Omega|\le\Omega_*:=\frac{A_a r}{2b}(S_++S_-)
                    \le\frac{A_a r}{b}.
 \tag{41}
\]

The choice of r implies

\[
 r\le a/2,\qquad d_c\Omega_*\le a/2,\qquad
 d\Omega_*\le(1-q)a/2.
 \tag{42}
\]

The left initial value `v=-u-d0 Omega` is therefore in `[-a,a]`. Any subsequent recurrence with its current state in `[-a,a]` has next state magnitude at most

\[
 qa+d|\Omega|\le(1+q)a/2< a.
 \tag{43}
\]

All physical states are thus safe throughout this frequency bracket. The artificial terminal need not satisfy a box constraint.

Define the sum of endpoint residuals with the center condition enforced,

\[
 Q(\Omega,u)=E_m^+(\Omega,u)+E_n^-(\Omega,-u-d_0\Omega).
 \tag{44}
\]

Its Omega derivative is at least `2b`, because each direct endpoint derivative is at least b and the extra initial-value derivative has positive sign. At zero frequency, (35) gives

\[
 |Q(0,u)|=|G_m^+(u)+G_n^-(-u)|
            \le A_a r(S_++S_-)=2b\Omega_*.
 \tag{45}
\]

Hence Q has opposite weak signs at the bracket endpoints, and a unique root within the bracket. It is the self-consistent frequency from Theorem A. Thus every `u in [-r,r]` produces a safe solution.

**Uniform transfer at the two test points.** At a root with u>0, its left initial value v must be negative. Indeed, if v≥0 then (39) gives Omega≥0, contradicting `u+v+d0 Omega=0`. The other sign follows similarly. Put `U=u>0`, `V=-v>0`, and define the positive secants

\[
 a_+=G_m^+(u)/u,\qquad a_-=G_n^-(v)/v.
 \tag{46}
\]

Both initial values have magnitude at most a, so

\[
 A_a^{-1}S_\pm\le a_\pm\le A_aS_\pm.
 \tag{47}
\]

Equations (4), (39) imply

\[
 \frac VU=
 \frac{\widehat B_++\widehat B_-+d_0a_+}
      {\widehat B_++\widehat B_-+d_0a_-}.
 \tag{48}
\]

Substitution into (40) yields an exact positive expression,

\[
 \frac{|\varepsilon|}{U}=
 \frac{a_+\widehat B_-+\widehat B_+a_-+d_0a_+a_-}
      {\widehat B_++\widehat B_-+d_0a_-}.
 \tag{49}
\]

Its numerator is at least `b A_a^(-1)(S_++S_-)`; its denominator is at most `2B+d_c A_a`, using `S_-≤1`. Therefore

\[
 |\varepsilon(u)|\ge
 \frac{b|u|}{A_a(2B+d_cA_a)}(S_++S_-).
 \tag{50}
\]

The same argument applies to u<0, by exchanging the signs while keeping the positive secants. At u=r the transfer is negative, at u=-r it is positive, and both absolute values are at least `c_*(S_++S_-)`. Continuity, or the full interval theorem, gives (32). QED.

### 4. Physical verification of the uniform hypotheses

For reciprocal lossy sinusoidal lines

\[
 h_j(x)=a_j[\sin(x-\phi_j)+\sin\phi_j],\qquad a_j>0,
 \tag{51}
\]

direct calculation gives

\[
 g_j'(z)=\frac{\cos(x_j(z)+\phi_j)}{\cos(x_j(z)-\phi_j)},
 \qquad
 s_j=\frac{\cos(\delta_j+\phi_j)}{\cos(\delta_j-\phi_j)}.
 \tag{52}
\]

Furthermore,

\[
 \frac{d}{dz}\log g_j'(z)=
 -\frac{\sin(2\phi_j)}
 {a_j\cos(x_j(z)+\phi_j)\cos^2(x_j(z)-\phi_j)}.
 \tag{53}
\]

In particular, physical reciprocity does not make g' equal to one. If all allowed outward angles satisfy `x in [x0,x1]`, all losses satisfy `phi in [phi0,phi1]`, all line strengths satisfy `a_j in [a0,a1]`, and

\[
 x_0>0,\quad \phi_0>0,\quad a_0>0,\quad
 x_1+\phi_1\le\pi/2-\gamma\quad(\gamma>0),
 \tag{54}
\]

then one valid common choice is

\[
 q=\frac{\cos(x_0+\phi_0)}{\cos(x_0-\phi_0)}<1,
 \qquad L=\frac1{a_0\sin^3\gamma}.
 \tag{55}
\]

The ratio in (52) decreases with each of x and phi on this positive monotone region, proving the q bound. Formula (53) proves the L bound. If each angle box contains `[delta_j-eta0,delta_j+eta0]` and lies within `[delta_j-eta1,delta_j+eta1]`, then one can use flow-box constants

\[
 a=a_0\sin\gamma\,\eta_0,
 \qquad M=a_1\eta_1.
 \tag{56}
\]

These choices depend only on physically stated compact parameter ranges and slack; no hidden smallness requirement on heterogeneity or on N occurs. The numerical bounds can be improved by evaluating the extrema of (52)--(53) on the actual edge boxes.

### 5. Consequences and the role of the freely selected frequency

#### 5.1 Exact logarithmic classification

For a sequence of networks obeying one common set of constants (25)--(26), define cumulative directional attenuations

\[
 A_+=-\sum_{j=1}^m\log s_j^+,
 \qquad A_-=-\sum_{j=1}^n\log s_j^-.
 \tag{57}
\]

Theorem B implies, with constants uniform across the sequence,

\[
 \log R=-\min\{A_+,A_-\}+O(1),\qquad
 \log\rho=-\min\{A_+,A_-\}+O(1).
 \tag{58}
\]

Indeed, `max(S_+,S_-)=exp(-min(A_+,A_-))` and `S_++S_-` is between that maximum and twice it. Thus if a scaling parameter T tends to infinity and `A_+/T -> lambda_+`, `A_-/T -> lambda_-`, then

\[
 -\frac1T\log R\longrightarrow\min\{\lambda_+,\lambda_-\}.
 \tag{59}
\]

This is a necessary-and-sufficient exponential rate classification within the stated model class. A common boundedness criterion for positive uniform margins is `sup min(A_+,A_-)< infinity`, equivalently `inf max(S_+,S_-)>0`.

#### 5.2 The less attenuating arm controls the scale

The decisive product is the larger of S_+,S_-, not their minimum or their product. A physically fixed short arm therefore prevents the margin from vanishing when the other arm is lengthened arbitrarily, provided the common bounds of Theorem B remain uniform. More generally, it suffices that one arm's attenuation product stay bounded away from zero. Fixing its edge count alone is insufficient if its physical gains are allowed to tend to zero. More generally, changing the location and heterogeneity of the operating profile can change the exponent without weakening any line or reducing any local phase slack.

The common frequency is essential. If one artificially imposed Omega=0, then `v=-u` and terminal balance would additionally require `G_m^+(u)+G_n^-(-u)=0`. For unequal linear gains this forces u=0 and eliminates every nonzero transfer, although Theorem B supplies a nonzero interval with the physically self-consistent Omega. Thus a fixed-frequency calculation can give qualitatively wrong feasibility for an asymmetric operating family.

#### 5.3 Exact baseline slope

At the baseline, define droop sums

\[
 B_a^0=\sum_{k=1}^{N_a}d_k^a\prod_{\ell=k+1}^{N_a}s_\ell^a.
 \tag{60}
\]

Formula (22) becomes

\[
 -\varepsilon'(0)=
 \frac{S_+B_-^0+B_+^0S_-+d_0S_+S_-}
 {B_+^0+B_-^0+d_0S_-}.
 \tag{61}
\]

This displays the frequency-induced weighting of the two attenuations. The nonlinear theorem is stronger than (61): it establishes complete finite safe intervals and excludes every remote safe solution at transfers above the upper bound.

### 6. Assumptions that cannot silently be discarded

1. **The log-derivative control matters.** Fix `0< c< q<1` and put `delta_j=exp(-j^2)`,

\[
 g_j(z)=c z+(q-c)\delta_j\tanh(z/\delta_j).
 \tag{62}
\]

Each map is smooth, odd, has `c≤g_j'≤q`, and has baseline derivative `g_j'(0)=q`. On identical mirrored arms with common boxes `[-1,1]`, oddness gives Omega=0 and the complete margin is `G_N(1)`. The recurrences and `|tanh|≤1` yield

\[
 c^N\le G_N(1)\le c^N\left[1+(q-c)\sum_{j=1}^{\infty}c^{-j}e^{-j^2}\right].
 \tag{63}
\]

Thus the actual margin is of order c^N while the baseline product is q^N. Uniform positive lower and upper slope bounds alone do not justify normalization by the baseline product. The uniform log-derivative bound fails here. This example concerns a general monotone coupling class; it is not alleged to be a uniformly bounded sinusoidal line family.

2. **The contraction direction matters.** For mirrored linear maps `g_j(z)=s z` with s>1 and flow boxes `[-M,M]`, Omega=0, and safety requires `|u|≤M/s^(N-1)`. Therefore the margin is `sM`, independent of N, despite baseline product `s^N`. Formula (30) is not claimed without the contractive operating-direction hypothesis. Theorem A still applies.

3. **Uniformly positive droops matter for unweighted product comparisons.** Consider linear maps with a long right arm of N identical gains q and one left edge of gain q. Let every right-arm droop be `q^N`, while the left and center droops are one. Then `S_+=q^N`, `S_-=q`, but `B_+^0=O(q^N)`, `B_-^0=1`. Formula (61), together with the exact linear scaling and the fixed first-edge flow box, gives an upper margin `O(q^N)`, despite `S_++S_-` being bounded below. The uniform droop lower bound is violated. This demonstrates why a claim for arbitrary positive, N-dependent droops cannot simply omit droop weights.

4. **Safe box versus total capacity.** All results concern the stated product of local angle intervals. They do not identify the complete synchronization region outside it, a voltage-collapse threshold, thermal security, or a dynamic attraction basin. Baseline injections are determined by each selected operating profile. No assertion is made that changing edge losses or the profile leaves baseline injections fixed.

## Part II. The exact terminal topology boundary on trees

### Explicit three-node obstruction

### Model and unambiguous terminal placement

Vertices are 0,1,2, edges are {0,1},{0,2}. Both edges have the same reciprocal law

\[
h(t)=\sin(t-\pi/6)+1/2
=\frac{\sqrt3}{2}\sin t+\frac12(1-\cos t).
\]

All three droops equal one. Outgoing angles at vertex 0 are x and y. The baseline is x=δ=π/6, y=0, frequency zero; its injections are computed by substitution. Add +ε at vertex 1, −ε at vertex 0, and zero at vertex 2. Thus the transfer terminals are the **adjacent** pair (1,0); the passive edge {0,2} lies off the terminal-to-terminal path. The underlying graph itself is a path, which is why the classification must refer to a *terminal-spanning path*, not merely to an unlabelled path graph.

The safe angle box is

\[
|x|\le\pi/5,\qquad |y|\le r:=\arcsin(1/100).
\tag{1}
\]

The baseline is in the interior. Both directional line derivatives are strictly positive throughout the wider box |x|≤π/5, |y|≤π/12, since π/5+π/6<π/2 and π/12+π/6<π/2.

Subtracting the baseline equations gives exactly

\[
h(x)-h(δ)+h(y)+\Omega=-\varepsilon,
\]
\[
h(-x)-h(-δ)+\Omega=\varepsilon,
\qquad h(-y)+\Omega=0.
\tag{2}
\]

Define

\[
U(y)=-h(-y)=\frac{\sqrt3}{2}\sin y+\frac12(\cos y-1),
\]
\[
W(y)=h(y)+2U(y)=\frac{3\sqrt3}{2}\sin y+\frac12(\cos y-1).
\tag{3}
\]

Equations (2) are equivalent to

\[
\Omega=U(y),\quad W(y)=\cos x-\sqrt3/2,
\quad\varepsilon(x)=h(-x)-h(-δ)+U(y(x)).
\tag{4}
\]

W is strictly increasing on [−π/12,π/12]. Its image contains [cos(π/5)−√3/2,1−√3/2], so every x in [−π/5,π/5] has exactly one y(x) in that wider interval. This function is even in x. The assertion about the image can be checked directly at the two endpoints, using the elementary exact sine and cosine of π/12 and π/5.

### Exact safe set and its transfer image

Put

\[
\alpha=\frac{97\sqrt3+\sqrt{9999}-100}{200},
\quad
\beta=\frac{103\sqrt3+\sqrt{9999}-100}{200}.
\tag{5}
\]

Since W(±r)=±3√3/200+(√9999−100)/200, the branch constraint in (1) is exactly

\[
\alpha\le\cos x\le\beta.
\]

The strict inequalities

\[
\cos(\pi/5)<\alpha<\sqrt3/2<\beta<1
\tag{6}
\]

follow, for example, by squaring the positive quantities in the radical formulas; alternatively the rational enclosures √3∈(1732/1000,1733/1000), √5∈(2236/1000,2237/1000), and √9999∈(99994/1000,99995/1000) suffice. Therefore all safe x values, with no omitted branches, are exactly

\[
[-\arccos\alpha,-\arccos\beta]
\;\cup\;
[\arccos\beta,\arccos\alpha].
\tag{7}
\]

To establish the corresponding gap in ε rather than just in angle, write P=h′(x), Q=h′(−x), B=h′(y), V=U′(y)=h′(−y). Every one is positive on the wider box. Differentiation of (4), using W′=B+2V, gives

\[
\varepsilon'(x)
=-\frac{QB+V(P+Q)}{B+2V}<0.
\tag{8}
\]

Thus (7) maps to two disjoint closed transfer intervals and no other safe transfers occur. Their exact endpoints are

\[
[\varepsilon(\arccos\alpha),\varepsilon(\arccos\beta)]
\;\cup\;
[\varepsilon(-\arccos\beta),\varepsilon(-\arccos\alpha)].
\tag{9}
\]

For a purely radical evaluation, set

\[
u_\pm=\frac{\pm\sqrt3+\sqrt{9999}-100}{200},
\quad e(c,\sigma,u)=\frac{\sqrt3}{2}-\frac c2
-\sigma\frac{\sqrt3}{2}\sqrt{1-c^2}+u.
\]

Then (9) is exactly

\[
[e(\alpha,1,u_-),e(\beta,1,u_+)]
\cup[e(\beta,-1,u_+),e(\alpha,-1,u_-)].
\tag{10}
\]

The decimal values below are explanatory evaluations of the exact radical endpoints:

\[
[-0.0325369420139063,\;0.0371637520080731]
\quad\cup\quad
[0.820176397113490,\;0.907197599211158].
\tag{11}
\]

Two exact feasible witnesses are ε=0 at x=δ,y=0 and ε=√3/2 at x=−δ,y=0. Both have strict safety slack. The midpoint of the central excluded interval,

\[
\varepsilon_{\rm bad}=\frac{\sqrt3}{2}-\frac\beta2+u_+
\approx0.428670074560782,
\tag{12}
\]

is strictly infeasible in the safe box. It has a unique solution in the wider monotone box, whose branch angle exceeds r. Hence the infeasibility is robust to sufficiently small parameter perturbations. In particular this gap is not a failure of a local Newton solver, not an unexamined second solution, and not a transition into a different winding sector.

![The exact three-node example. The marked terminals are adjacent, so one edge is passive. The unique wide-box state curve crosses the passive-edge safety limits. The colored transfer segments are exactly the two closed intervals in the radical formula; the middle marked transfer is excluded. The curve and decimal labels are illustrative evaluations of those formulas.](figures/three_node_gap.png){width=98%}

### General tree theorem and proof

### 1. Exact scope of the graph statement

Let `T=(V,E)` be a finite connected tree with two distinct marked terminals s,t, and fix **any prescribed positive droop vector** `(d_i)_(i in V)`. Choose an orientation of each edge. Its incidence-matrix column has +1 at the tail and −1 at the head, so the edge-angle vector is \(B^\top\theta\). The nodal injection map is \(F_i(\theta)=\sum_{j\sim i}h_{\{i,j\}}(\theta_i-\theta_j)\), using the same reciprocal edge law at both ends. On edge e, allow a reciprocal physical law

\[
 h_e(x)=a_e[\sin(x-\phi_e)+\sin\phi_e],\qquad a_e>0,\quad 0\le\phi_e<\pi/2.
 \tag{1}
\]

Choose a baseline phase vector and compute its baseline injections by substitution. A safe box is a product of closed edge-angle intervals, each containing its baseline angle strictly in its interior and lying in a region where both directed derivatives are positive. The common synchronized frequency is free. The balanced-transfer set is

\[
 \mathcal A=\{\varepsilon:\ F(\theta)+d\Omega
       =F(\theta^*)+\varepsilon(e_s-e_t),
       \quad B^\top\theta\text{ lies in the safe box}\}.
 \tag{2}
\]

Call `(T,s,t;d)` **universally interval** if A is an interval for every such reciprocal line specification, baseline, and monotone box.

#### Theorem D — sharp terminal topology

For each fixed finite T, each pair s≠t, and each prescribed positive droop vector d, the following are equivalent:

1. `(T,s,t;d)` is universally interval.
2. Every edge of T lies on its unique s-to-t path.

If an edge lies off that path, one can choose **strictly positive losses on every edge**, positive finite line strengths, an interior baseline, and strictly two-way-monotone safe intervals such that A contains two transfers and excludes a strictly intermediate transfer. The counterexample persists under sufficiently small parameter perturbations.

The condition refers to a **terminal-spanning path**. A three-vertex path with adjacent terminals already fails it. No assertion is made that every parameter choice on a branching or non-terminal-spanning tree has a disconnected set.

The direction (2) => (1) is the exact interval theorem in Part I, Theorem A, after choosing any interior vertex as the center. The single-edge case is given separately below. The following proof establishes the converse, including the fixed-droop claim.

### 2. A strict three-node seed for arbitrary positive aggregate droops

This weighted version is used only to lift the obstruction while preserving an arbitrary prescribed droop vector. The exact radical two-interval example with all droops one is independently recorded in the explicit three-node subsection above and is a stronger explicit finite illustration.

Use vertices 0,1,2 and edges 0--1 and 0--2. The terminals are 1 and 0. Their droops are arbitrary positive numbers `D_0,D_1,D_2`. Let

\[
 h(x)=\sin(x-\pi/6)+1/2,
 \qquad \delta=\pi/6,\qquad \gamma=\pi/12.
 \tag{3}
\]

The active edge 0--1 has law h and outgoing angle x at 0. The passive edge 0--2 has law k h and outgoing angle y at 0, where k>0 will be chosen. The baseline is `(x,y,Omega)=(delta,0,0)`. Define

\[
 U(y)=-h(-y)=\frac{\sqrt3}{2}\sin y+\frac12(\cos y-1),
 \qquad \Lambda=h(\delta)+h(-\delta)=1-\frac{\sqrt3}{2}>0.
 \tag{4}
\]

Both h'(y) and U'(y)=h'(-y) are strictly positive for `|y|≤gamma`. Write `r_D=(D_0+D_1)/D_2` and choose

\[
 k=\frac{2\Lambda}{h(\gamma)+r_D U(\gamma)}>0.
 \tag{5}
\]

Then the strictly increasing function

\[
 W_D(y)=k\{h(y)+r_D U(y)\}
 \tag{6}
\]

satisfies `W_D(0)=0` and `W_D(gamma)=2 Lambda`. There is therefore a unique `y_b in (0,gamma)` with

\[
 W_D(y_b)=\Lambda.
 \tag{7}
\]

Choose the safe and wider boxes as

\[
 |x|\le\pi/5,\quad |y|\le r:=y_b/2
 \qquad\text{(safe)},
 \tag{8}
\]

\[
 |x|\le\pi/5,\quad |y|\le\gamma
 \qquad\text{(wider comparison box)}.
 \tag{9}
\]

Every directed derivative is strictly positive on the wider box, and the baseline is an interior point of the safe box.

After adding +epsilon at node 1 and -epsilon at node 0, subtracting the baseline gives

\[
 h(x)-h(\delta)+k h(y)+D_0\Omega=-\varepsilon,
 \tag{10}
\]

\[
 h(-x)-h(-\delta)+D_1\Omega=\varepsilon,
 \qquad k h(-y)+D_2\Omega=0.
 \tag{11}
\]

For every x in `[-delta,delta]`, these equations have a solution specified by

\[
 W_D(y(x))=\cos x-\cos\delta,
 \qquad 0\le y(x)\le y_b,
 \tag{12}
\]

\[
 \Omega(x)=\frac{k}{D_2}U(y(x)),
 \qquad
 \varepsilon_D(x)=h(-x)-h(-\delta)+D_1\Omega(x).
 \tag{13}
\]

At x=delta, the transfer is 0 and y=Omega=0. At x=-delta, y=Omega=0 and the transfer is exactly

\[
 \varepsilon_g=h(\delta)-h(-\delta)=\frac{\sqrt3}{2}.
 \tag{14}
\]

These two solutions have strict safety slack. At x=0, the solution has `y=y_b>r` and lies strictly inside the wider box, but outside the safe box. Define its transfer by

\[
 \varepsilon_b=h(0)-h(-\delta)
             +\frac{D_1 k}{D_2}U(y_b).
 \tag{15}
\]

The strict ordering `0< epsilon_b< epsilon_g` follows without a numerical estimate. Set

\[
 P=h'(x),\quad Q=h'(-x),\quad
 R=k h'(y),\quad V=\frac{k}{D_2}U'(y),
 \tag{16}
\]

all positive. Differentiating (12)--(13) gives

\[
 \boxed{\varepsilon_D'(x)=
 -\frac{QR+D_0QV+D_1PV}{R+(D_0+D_1)V}<0.}
 \tag{17}
\]

Since `-delta<0< delta`, its value at x=0 lies strictly between its two endpoint values. This establishes a strict good--bad--good transfer ordering for **every** positive triple D.

#### Why the bad transfer is fully infeasible in the safe box

The solution at x=0,y=y_b is the only solution in the wider monotone box for its transfer. To see the required uniqueness directly, suppose two synchronized phase vectors theta,theta_tilde, with frequencies Omega,Omega_tilde, have the same injections and edge angles in the same monotone intervals. At a vertex maximizing `theta_i-theta_tilde_i`, every outgoing angle is at least its counterpart, so

\[
 d_i(\Omega-\widetilde\Omega)
  =-[F_i(\theta)-F_i(\widetilde\theta)]\le0.
 \tag{18}
\]

A minimizing vertex gives the reverse inequality, hence the frequencies are equal. Strict monotonicity at a maximizing vertex then forces all neighboring phase differences to equal that maximum; connectivity propagates this equality. Thus all phase differences differ by one additive constant and the edge angles coincide. Applying this comparison on the wider box rules out any additional safe solution at epsilon_b. The argument covers every possible safe solution, not just a numerically continued branch.

### 3. Reduction of an arbitrary non-terminal-spanning tree to the seed

Assume T has an edge b off the unique s-to-t path. Select any edge e on that path. Remove e and b; the remaining forest has three connected components. Call C2 the component separated by b that contains neither terminal. Call C0 the component adjacent to both retained edges, and C1 the remaining component. The retained edge e joins C0 to C1 and b joins C0 to C2. Exactly one marked terminal belongs to C0 and the other to C1. If necessary reverse the sign convention for epsilon so that the C1 terminal is the positive terminal. Reversing all transfer signs does not affect intervalness.

Keep the original prescribed node droops and define

\[
 D_i=\sum_{v\in C_i}d_v>0\quad(i=0,1,2).
 \tag{19}
\]

Use the weighted seed of Section 2 for these three D values. Orient e from C0 to C1 and b from C0 to C2. Give e law h and b law k h, with h,k chosen by (3)--(5). Give **every other edge** the law

\[
 h_A(z)=A[\sin(z-\pi/6)+1/2],\qquad A>0.
 \tag{20}
\]

The baseline angle is delta on e and zero on b and on all other edges. Because T is a tree, these edge angles reconstruct a baseline phase vector. In particular all nodes within any C_i have one common baseline phase. Compute the baseline injection vector from this phase vector and these laws. Since `h_A(0)=0`, this baseline injection vector is independent of A.

Use the seed's active and passive safe intervals on e,b. On every strong edge use the fixed interval `[-pi/5,pi/5]`. For the wider comparison box, replace only the passive interval by `[-gamma,gamma]`. Every directed derivative is positive on both boxes for every finite A>0; all losses equal pi/6, so no lossless edge is needed.

It remains to prove that a sufficiently large **finite** A preserves the three strict seed witnesses. The following regular perturbation argument does that and is part of the theorem, not an appeal to heuristic node contraction.

### 4. Finite-stiffness lifting by an invertible full Jacobian

Put `tau=1/A`. On each strong edge f, write its physical angle as `tau Y_f`. Define

\[
 H_\tau(Y)=
  \cos(\pi/6)\frac{\sin(\tau Y)}\tau
  +\sin(\pi/6)\frac{1-\cos(\tau Y)}\tau.
 \tag{21}
\]

At tau=0 use the removable extension

\[
 H_0(Y)=\cos(\pi/6)Y.
 \tag{22}
\]

The resulting function is real analytic near every point `(0,Y_0)` with finite Y_0. Formula (21) is exactly `h_A(tau Y)` for positive tau; its reverse contribution is `H_tau(-Y)`. The entire nodal system, written with variables

\[
 ((Y_f)_{f\ne e,b},x,y,\Omega),
 \tag{23}
\]

is therefore a smooth system of `|V|` equations in `|V|` unknowns, with tau as a parameter and epsilon held fixed. No phase-compatibility equation is missing because T has no cycles.

#### 4.1 A complete solution at tau=0

Fix any of the three seed transfers `0,epsilon_b,epsilon_g`, and take its seed weak angles and frequency `(x_*,y_*,Omega_*)`. At tau=0, each strong edge contributes an antisymmetric linear flow `cos(pi/6) Y_f`. Summing the nodal equations over each C_i cancels all those strong flows and gives exactly the corresponding weighted three-node seed equation, with droop sum D_i and the transfer injected at the actual terminal inside its component.

Consequently the remaining nodal residual inside each C_i sums to zero. The incidence matrix of the tree induced by C_i maps its edge flows bijectively onto zero-sum vectors on C_i: its columns are independent, and its rank is `|C_i|-1`. Thus there is a unique collection of finite strong flows, and hence a unique Y vector, that cancels the within-component residual. One may compute these flows explicitly by summing the residual over the components of each strong-edge cut. This constructs a full solution of the tau=0 equations, not only their aggregate projection.

#### 4.2 Invertibility of the complete Jacobian

Let `P=h'(x_*)`, `Q=h'(-x_*)`, `R=k h'(y_*)`, and `S=k h'(-y_*)`; all four are strictly positive. Sum the rows of the full Jacobian over the three components. Its strong-edge columns vanish under these sums. Its remaining columns, in the order `(x,y,Omega)`, form

\[
 J_{\rm agg}=\begin{pmatrix}
 P&R&D_0\\
 -Q&0&D_1\\
 0&-S&D_2
 \end{pmatrix}.
 \tag{24}
\]

Its determinant is

\[
 \det J_{\rm agg}=P D_1 S+R Q D_2+D_0 Q S>0.
 \tag{25}
\]

To show that the full square Jacobian has trivial kernel, apply the three component-sum rows to a vector in its kernel. By (25), its `(delta x,delta y,delta Omega)` coordinates vanish. The remaining equations are the within-component forest incidence equations for `cos(pi/6) delta Y`, and injectivity of that incidence map forces every delta Y to vanish. The full Jacobian is therefore invertible.

#### 4.3 The witnesses persist at finite A

The ordinary implicit-function theorem now supplies, for each fixed seed transfer, a smooth solution for all sufficiently small |tau|. For positive tau these are solutions of the physical network with finite strength A=1/tau. Their weak angles and frequency converge to the seed values, while every strong-edge angle is `tau Y_f(tau)` and tends to zero.

For the transfers 0 and epsilon_g, all limiting angles are strict interior points of the safe box. Their nearby finite-A solutions are therefore safe for every sufficiently large finite A. The zero-transfer baseline is in fact already exact for every A.

At epsilon_b, the limiting passive angle is `y_b>r`, with strict positive gap, while all limiting angles are strictly inside the wider comparison box. Its finite-A continuation is therefore inside that wider monotone box but outside the safe box for every sufficiently large A. If another safe solution at epsilon_b existed, it would lie in the same wider box and violate the monotone uniqueness argument (18). Thus epsilon_b is genuinely infeasible.

Choose one finite A larger than the three resulting thresholds. The resulting **fixed finite network** satisfies

\[
 0,\varepsilon_g\in\mathcal A,
 \qquad 0<\varepsilon_b<\varepsilon_g,
 \qquad\varepsilon_b\notin\mathcal A.
 \tag{26}
\]

This proves that A is not an interval. It proves the converse of Theorem D for the original, arbitrarily prescribed positive droop vector.

#### 4.4 Robustness is also finite, not only a limiting assertion

At any solution whose edge derivatives are strictly positive, the Jacobian in edge angles and frequency is invertible. Indeed, on a tree edge increments correspond bijectively to phase increments modulo constants. A vector in the Jacobian kernel solves a directed positive Laplacian equation plus d times a frequency increment. Applying the linear version of the maximum/minimum argument (18) forces that frequency increment to vanish and all phase increments to be equal, so all edge increments vanish. This gives injectivity of the square Jacobian.

At the selected finite A, both good solutions retain positive distance from every safe boundary; the bad solution retains positive distance outside the passive safe boundary and inside every wider boundary. The implicit-function theorem and these strict distances preserve the three witnesses under sufficiently small perturbations of line strengths, loss angles, prescribed droops, and the baseline (with its injections recomputed). Wider-box monotone uniqueness still excludes a second safe solution at the bad transfer. Thus the obstruction occurs on an open set of admissible parameters; it is not an artifact of the formal A tending to infinity limit.

### 5. The single-edge forward case

When T consists only of its terminal edge, use its oriented angle x and baseline delta. For general increasing directed laws h_forward(x), h_reverse(-x), summing the two nodal equations gives

\[
 \Omega(x)=\frac{
 h_{\rm fwd}(\delta)+h_{\rm rev}(-\delta)
 -h_{\rm fwd}(x)-h_{\rm rev}(-x)}{d_s+d_t}.
 \tag{27}
\]

The source transfer is `epsilon(x)=h_fwd(x)-h_fwd(delta)+d_s Omega(x)`, with

\[
 \varepsilon'(x)=
 \frac{d_t h_{\rm fwd}'(x)+d_s h_{\rm rev}'(-x)}{d_s+d_t}>0.
 \tag{28}
\]

The image of the compact safe angle interval is therefore exactly a compact transfer interval. Combined with Theorem A for paths of at least two edges, this completes both directions of Theorem D without a missing small-graph case.

### 6. Exact passive-branch reduction: all extra safety constraints are a frequency interval

The topology result has an accompanying exact normal form for any fixed finite tree. This is useful for interpreting the obstruction and does not presume that a general tree has a disconnected feasible set.

Let the s-to-t path be the **terminal path**. Orient every edge outside that path away from the path. Use the same forward-increment coordinate z and strictly increasing g as in (1)--(3) of Part I. Extend each g by tangent affine tails as a proof device. Every off-path node has no injection perturbation. If edge e points from its parent toward node v, its exact nodal equation is

\[
 g_e(z_e)=d_v\Omega+\sum_{f\text{ child of }v}z_f.
 \tag{29}
\]

Starting at the leaves, define recursively

\[
 z_e(\Omega)=g_e^{-1}\left(d_v\Omega+
                     \sum_{f\text{ child of }v}z_f(\Omega)\right).
 \tag{30}
\]

Each such function is global C1, vanishes at zero, and is strictly increasing. The inverse exists globally because the affine-tailed g has a positive derivative bounded below. Differentiating (30) gives

\[
 z_e'(\Omega)=
 \frac{d_v+\sum_f z_f'(\Omega)}{g_e'(z_e(\Omega))}>0.
 \tag{31}
\]

Because all bounds concern a fixed finite tree, these derivatives are also bounded below by a positive constant; hence each z_e maps the real line onto the real line. Each passive-edge safe condition `ell_e≤z_e(Omega)≤r_e` is exactly one compact interval of frequencies containing zero in its interior. Their finite intersection is one compact interval

\[
 I_{\rm passive}=[\Omega_-,\Omega_+],\qquad
 \Omega_-<0<\Omega_+.
 \tag{32}
\]

If there are no passive edges, use \(I_{\mathrm{passive}}=\mathbb R\). The full branch box is satisfied **if and only if** \(\Omega\) belongs to this one interval. The affine extensions do not alter the resulting physical safe states.

At terminal-path node i, let

\[
 \mathcal D_i(\Omega)=d_i\Omega+
      \sum_{e\text{ off-path child of }i}z_e(\Omega).
 \tag{33}
\]

Then \(\mathcal D_i(0)=0\) and \(\mathcal D_i'(\Omega)\ge d_i>0\). Eliminating every passive node leaves the exact terminal-path equations, with the old linear term \(d_i\Omega\) replaced by the increasing nonlinear term \(\mathcal D_i(\Omega)\).

For a path of at least two edges, choose any interior path node as a center and use the two-arm u parameterization. The proof of Theorem A remains valid with the substitutions

\[
 d_i\rightsquigarrow \mathcal D_i'(\Omega)
 \quad\text{in derivative formulas},
 \qquad d_0\Omega\rightsquigarrow \mathcal D_0(\Omega)
 \quad\text{in the center equation}.
 \tag{34}
\]

The derivative lower bound \(\mathcal D_i'\ge d_i\) still makes the frequency equation onto and strictly monotone in \(\Omega\) at fixed u. All terminal-path edge coordinates are monotone in u, and the transfer epsilon(u) is strictly monotone, so **the path-edge boxes alone** produce a compact u interval `I_path`. The exact full-tree transfer set is

\[
 \boxed{\mathcal A=
 \{\varepsilon(u):u\in I_{\rm path},\quad
                     \Omega(u)\in I_{\rm passive}\}.}
 \tag{35}
\]

For a one-edge terminal path, the same conclusion follows from its two endpoint equations with the increasing functions \(\mathcal D_s,\mathcal D_t\) in place of the linear droops. Their sum uniquely specifies Omega for each edge increment, and the transfer derivative remains strictly positive:

\[
 \frac{d\varepsilon}{du}=
 \frac{\mathcal D_t'(\Omega)+\mathcal D_s'(\Omega)g'(u)}
      {\mathcal D_s'(\Omega)+\mathcal D_t'(\Omega)}>0.
 \tag{36}
\]

Thus passive branch safety contributes a **frequency admissibility interval**, while every terminal-path edge remains monotone along the transfer curve. Since Omega(u) need not be monotone, the inverse image of (32) can have gaps. The three-node seed realizes precisely that failure. This is an exact characterization of where such gaps can enter; it does not assert an unproved bound on the number of gap components for arbitrary nonlinear line specifications.

## Part III. Sharp weak-chord restoration in mirror heterogeneous paths

### 1. Exact physical model and flux coordinates

There are two mirror arms, each with vertices 1,...,N, joined at root 0. The two copies of edge j have the same reciprocal law

\[
h_j(x)=a_j[\sin(x-\phi_j)+\sin\phi_j],\qquad a_j>0,\quad 0<\phi_j<\pi/2.
\]

Their baseline outward angles are \(\delta_j>0\), with \(\delta_j+\phi_j<\pi/2\). Baseline injections are obtained by substituting these angles in the nodal equations. In particular the two terminal phases are equal, although edge parameters and baseline angles may vary arbitrarily with j. The two copies of node j have droop \(d_j>0\), and the center has \(d_0>0\). The only injection perturbation is \(\varepsilon\) at the plus terminal and \(-\varepsilon\) at the minus terminal. The baseline synchronized frequency is zero, and the synchronized frequency \(\Omega\) is an unknown relative to that baseline.

Put

\[
f_j(z)=h_j^{-1}(h_j(\delta_j)+z)-\delta_j,
\qquad
g_j(z)=h_j(-\delta_j)-h_j(-\delta_j-f_j(z)).
\]

Inverses use the increasing branch containing \(\delta_j\). Thus \(f_j(0)=g_j(0)=0\), \(f'_j>0\), and

\[
s_j=g'_j(0)=\frac{\cos(\delta_j+\phi_j)}{\cos(\delta_j-\phi_j)}\in(0,1).
\]

For a fixed infinite sequence of edge laws, assume there are constants \(0< b< B\), \(0< c\le q<1\), \(L,F_1,F_2<\infty\), and \(0< d_*\le d^*<\infty\), such that all j satisfy, on \([-B,B]\),

\[
c\le g'_j\le q,\qquad |(\log g'_j)'|\le L,
\quad 0< f'_j\le F_1,\quad |f''_j|\le F_2,
\quad d_*\le d_j,d_0\le d^*.
\tag{H}
\]

A compact family of positive \(a_j,\delta_j,\phi_j\), bounded away from zero and from the simultaneous monotonicity boundary, supplies these hypotheses after choosing B sufficiently small. No near-periodicity, convergence of coefficients, or small heterogeneity is assumed. The inequalities in (H), rather than an informal compactness phrase, are the theorem's actual hypotheses. The safe box is the fixed *forward-injection* box \(|z_j^\pm|\le b\); equivalently each physical edge angle lies in \([\delta_j+f_j(-b),\delta_j+f_j(b)]\). This is a precise different envelope from the inherited manuscript’s symmetric angle interval, not a silent replacement of it.

Add one reciprocal terminal edge with law

\[
\kappa h_c(D),\qquad h_c(D)=A[\sin(D-\psi)+\sin\psi],
\quad A>0,\quad 0\le\psi<\pi/2,\quad\kappa\ge0.
\]

Here \(D=\alpha_+-\alpha_-\). Since the baseline terminal phases are equal, \(h_c(0)=0\), and **all original baseline injections remain exactly unchanged** when the chord is added. Choose B so small that

\[
2BF_1/(1-q)<\chi<\pi/2-\psi.
\tag{C}
\]

The chord's safety condition is \(|D|\le\chi\); it will follow automatically for every safe path solution. This is a selected winding sector obtained by reconstructing phases along the path, not a statement about all winding sectors.

For plus initial flux u and minus initial flux v, define

\[
z_1(\Omega,u)=u,\quad z_{j+1}(\Omega,u)=g_j(z_j(\Omega,u))-d_j\Omega\quad(1\le j< N),
\]
\[
E_N(\Omega,u)=-g_N(z_N(\Omega,u))+d_N\Omega,
\quad D_N(\Omega,u,v)=\sum_{j=1}^N[f_j(z_j(\Omega,v))-f_j(z_j(\Omega,u))].
\]

The exact nodal equations are

\[
u+v+d_0\Omega=0,
\quad E_N(\Omega,u)+\kappa h_c(D_N)=\varepsilon,
\quad E_N(\Omega,v)+\kappa h_c(-D_N)=-\varepsilon.
\tag{1}
\]

Conversely, any safe solution of (1) reconstructs all nodal phases, satisfies the chord phase constraint, and solves every original nodal equation. The baseline is \((u,v,\Omega,\varepsilon)=(0,0,0,0)\). No frequency has been pinned to zero.

Let \(\mathcal A_N(\kappa)\) be the set of all transfers admitting a safe solution of (1), and define R as its largest centered included interval radius and \(\rho\) as its maximum absolute transfer. The angle box is compact; the center equation bounds \(\Omega\), and (1) determines \(\varepsilon\), so the feasible set is compact. Reflection of arms interchanges \(\varepsilon\) and \(-\varepsilon\).

### 2. Nonautonomous attracting coordinate

Write \(G_0(u)=u\), \(G_j=g_j\circ\cdots\circ g_1\), and \(S_N=\prod_{j=1}^Ns_j\). For every \(|u|\le B\), \(|G_j(u)|\le q^j|u|\). The chain rule gives

\[
\frac{G_N'(u)}{S_N}=\prod_{j=1}^N\frac{g_j'(G_{j-1}(u))}{g_j'(0)}.
\]

The absolute logarithm of factor j is at most \(L Bq^{j-1}\). Consequently these products converge uniformly to a positive continuous function, and

\[
e^{-LB/(1-q)}\le G_N'(u)/S_N\le e^{LB/(1-q)}.
\tag{2}
\]

Since \(G_N(0)=0\), the fundamental theorem of calculus proves uniform C1 convergence

\[
K_N(u):=G_N(u)/S_N\longrightarrow K(u),\quad K(0)=0,\quad K'(u)>0.
\tag{3}
\]

Also define

\[
\mathscr D(u,v)=\sum_{j\ge1}[f_j(G_{j-1}(v))-f_j(G_{j-1}(u))].
\tag{4}
\]

Each summand has absolute value at most \(F_1q^{j-1}|v-u|\), so (4) converges uniformly. It is continuous, strictly increasing in v, and strictly decreasing in u. Put

\[
C_b=\frac{K(b)-K(-b)}2>0,
\quad D_b=\mathscr D(-b,b)\in(0,\chi),
\quad H_b=A\cos\psi\sin D_b>0.
\tag{5}
\]

These constants use the entire heterogeneous sequence; no common slope or periodic coefficient is substituted.

### 3. Frequency control for every safe solution

At a safe solution, when \(\Omega>0\), monotonicity gives \(z_j(\Omega,u)\le G_{j-1}(u)\) by induction, and the inequalities reverse for negative frequency. The same applies to v. At zero frequency, \(E_N(0,u)=-G_N(u)\), which is bounded in absolute value by \(b e^{LB/(1-q)}S_N\).

Let \(\ell(D)=h_c(D)+h_c(-D)=2A\sin\psi(1-\cos D)\ge0\). Summing (1), for \(\Omega>0\),

\[
0\ge -G_N(u)-G_N(v)+2d_N\Omega.
\]

For \(\Omega<0\), the reverse comparison yields

\[
0\le -G_N(u)-G_N(v)+2d_N\Omega+\kappa\ell(D_N).
\]

Since \(0\le\ell\le4A\), every safe solution obeys

\[
|\Omega|\le C_0(S_N+\kappa),
\tag{6}
\]

with a constant independent of N and \(\kappa\). For a lossless chord, \(\psi=0\), the sharper \(|\Omega|\le C_0S_N\) holds for **every \(\kappa\ge0\)**. This step uses only actual safe orbits and zero-frequency safe orbits; it does not assume a small frequency before proving it.

For any two safe orbits driven by the same frequency,

\[
|z_j(\Omega,v)-z_j(\Omega,u)|\le q^{j-1}|v-u|,
\]

so \(|D_N|\le2bF_1/(1-q)<\chi\). Thus the additional chord remains in its simultaneous monotonicity sector even before (6) is used.

### 4. A uniform terminal comparison in the two small parameters

Choose \(\Omega_0>0\) so small that \(|\Omega|\le\Omega_0\) makes every map \(z\mapsto g_j(z)-d_j\Omega\) preserve \([-B,B]\); it suffices that \(d^*\Omega_0\le(1-q)B\). If necessary the initial values are restricted to a smaller compact interval inside \([-B,B]\). For such orbits

\[
|z_j(\Omega,t)-G_{j-1}(t)|\le D_*|\Omega|,\qquad D_*=d^*/(1-q).
\tag{7}
\]

The derivative of the terminal composition with respect to t is

\[
J_N(\Omega,t)=\prod_{j=1}^Ng_j'(z_j(\Omega,t)).
\]

Equations (H),(7) imply

\[
e^{-LD_*N|\Omega|}\le J_N(\Omega,t)/G_N'(t)\le e^{LD_*N|\Omega|}.
\tag{8}
\]

Suppose \(\kappa_N\to0\) and \(|\Omega_N|\le C_0(S_N+\kappa_N)\). Uniformly in initial u,v in the compact interval,

\[
g_N(z_N(\Omega_N,v))-g_N(z_N(\Omega_N,u))
=S_N[K(v)-K(u)]+o(S_N+\kappa_N).
\tag{9}
\]

Proof of the joint estimate: if \(\kappa_N\le N^{-2}\), then \(N|\Omega_N|\to0\), and (8), integration in t, and (3) give an error \(o(S_N)\). If \(\kappa_N>N^{-2}\), both the perturbed terminal difference and the unperturbed difference are at most a fixed constant times \(q^N\), and \(q^N/(S_N+\kappa_N)\le N^2q^N\to0\). This proves (9) without assuming \(N\kappa_N\to0\). The latter assumption would omit a decisive part of the claimed crossover.

The phase-difference series is uniformly dominated by \(2BF_1q^{j-1}\). For \(\Omega_N\to0\), uniform convergence of its finite initial segment and the geometric tail imply

\[
D_N(\Omega_N,u,v)=\mathscr D(u,v)+o(1)
\tag{10}
\]

uniformly. By subtracting the two terminal equations in (1),

\[
\varepsilon=
\frac{g_N(z_N(\Omega,v))-g_N(z_N(\Omega,u))}{2}
+\kappa A\cos\psi\sin D_N.
\tag{11}
\]

This cancellation is exact and retains both the losses and the freely chosen common frequency.

### 5. Existence of a whole interval, including the lossy chord

Fix \(0< b'< b\). For \(u\in[-b',0]\), enforce the center equation by \(v=-u-d_0\Omega\), and set

\[
Q_N(\Omega,u)=E_N(\Omega,u)+E_N(\Omega,-u-d_0\Omega)
+\kappa\ell(D_N(\Omega,u,-u-d_0\Omega)).
\tag{12}
\]

At \(\kappa=0\), \(\partial_\Omega Q_N\ge2d_*\). Indeed, each terminal E increases with frequency by at least \(d_N\), while E decreases with its initial value and that value decreases by \(d_0\) on the second arm.

The extra derivative in (12) is uniformly bounded by \(\kappa C_1\), independently of N. Here is a complete reason for that uniformity. Write \(w_j=z_j(\Omega,v)-z_j(\Omega,u)\), \(p_j=\partial_\Omega z_j(\Omega,u)\), and \(r_j=\partial_\Omega w_j\), with \(v=-u-d_0\Omega\). Then \(|w_j|\le2Bq^{j-1}\), \(|p_j|\le D_*\), \(r_1=-d_0\), and \(|g_j''|\le qL\). Subtracting the differentiated recurrences gives

\[
|r_j|\le q^{j-1}[d^*+2BLD_*(j-1)].
\]

The derivative of the j-th phase summand is at most

\[
F_1q^{j-1}[d^*+2BLD_*(j-1)]+2BF_2D_*q^{j-1},
\]

which is summable. Multiplication by the bounded \(\ell'\) gives C1. Consequently \(\partial_\Omega Q_N\ge d_*\) for sufficiently small \(\kappa\).

At zero frequency, \(|Q_N(0,u)|\le C_2(S_N+\kappa)\). For large N and \(\kappa_N\to0\), the intermediate value theorem and the last derivative bound give a unique root with \(|\Omega_N(u)|\le C_3(S_N+\kappa_N)\), continuously depending on u. The minus-arm initial value differs from its zero-frequency value by \(d_0\Omega\); its complete deviation from that zero-frequency orbit is still at most \(D_*|\Omega|\), because \(d_0\le d^*\) and the geometric sum defining \(D_*\) includes the initial term. These are safe orbits: the initial values stay within \([-b,b]\), and subsequent values are bounded by \(q^{j-1}b'+D_*|\Omega_N(u)|< b\) for all sufficiently large N. At u=0 the root is exactly zero. Equations (1) then supply a continuous transfer curve beginning at zero; reflection supplies its negative. Thus the construction supplies an entire transfer interval, not merely isolated feasible endpoints.

### 6. Sharp joint-limit theorem

**Theorem C (mirror heterogeneous paths with a vanishing lossy chord).** Under (H),(C), for every sequence \(\kappa_N\ge0\) with \(\kappa_N\to0\),

\[
\boxed{R_N(\kappa_N)=C_bS_N+H_b\kappa_N+o(S_N+\kappa_N),}
\]
\[
\boxed{\rho_N(\kappa_N)=C_bS_N+H_b\kappa_N+o(S_N+\kappa_N).}
\tag{13}
\]

All quantities refer to the complete safe feasible set and a free synchronized frequency. In particular the added edge leaves the complete baseline injection vector unchanged. This is not an assertion about full AC voltage equations, thermal constraints, other winding sectors, or dynamics outside the envelope.

Proof: for any safe solution, (6) implies \(\Omega\to0\), and center balance gives \(v=-u+o(1)\). Along any subsequence, compactness yields an accumulation point \(u\in[-b,b]\). Equations (9)–(11) give uniformly

\[
\varepsilon=S_N C(u)+\kappa_N H(u)+o(S_N+\kappa_N),
\]

where \(C(u)=[K(-u)-K(u)]/2\) and \(H(u)=A\cos\psi\sin\mathscr D(u,-u)\). Both functions are odd and strictly decreasing; their positive maxima occur at u=-b and equal Cb,Hb. The monotonicity of H uses (C). Therefore every safe transfer is bounded in absolute value by the right side of (13), with a uniform little-o term.

For the reverse inclusion, fix b'< b and use the interval constructed in Section 5. Its endpoint at u=-b' has

\[
\varepsilon_N(-b')=S_N C(-b')+\kappa_N H(-b')+o(S_N+\kappa_N).
\]

It is positive for all sufficiently large N since both coefficients are positive. Reflection and continuity imply \([-\varepsilon_N(-b'),\varepsilon_N(-b')]\subseteq\mathcal A_N\). Take \(b'\uparrow b\); continuity of C,H and \(S_N/(S_N+\kappa_N),\kappa_N/(S_N+\kappa_N)\le1\) prove a lower error that is arbitrarily small relative to \(S_N+\kappa_N\). Together with \(R_N\le\rho_N\) this proves both equalities. This argument is valid for any ratio \(\kappa_N/S_N\), including oscillating ratios. ∎

**Corollary C1 (exact intervention threshold).** Relative to the no-chord asymptotic \(R_N(0)\sim C_bS_N\): if \(\kappa_N=o(S_N)\), the leading margin is unchanged; if \(\kappa_N/S_N\to\lambda\in(0,\infty)\), it is multiplied by \(1+\lambda H_b/C_b\); if \(S_N=o(\kappa_N)\) and \(\kappa_N\to0\), then \(R_N\sim\rho_N\sim H_b\kappa_N\). Thus any subexponentially vanishing positive chord eliminates exponential margin decay when the original \(S_N\) decays exponentially. It does not produce a nonzero limiting margin when \(\kappa_N\to0\).

**Corollary C2 (fixed small lossy chord).** There are \(\kappa_0,c_0,C_0>0\) such that for every fixed \(0<\kappa\le\kappa_0\),

\[
c_0\kappa\le\liminf_{N\to\infty}R_N(\kappa)
\le\limsup_{N\to\infty}\rho_N(\kappa)\le C_0\kappa.
\tag{14}
\]

Proof: Section 5 with u=-b/2 works for all small fixed \(\kappa\) and all large N, with \(|\Omega|\le C(S_N+\kappa)\). Choose \(\kappa_0\) so the initial and subsequent states remain strictly safe. Then v-u remains uniformly positive, and already the j=1 summand of D is bounded below by a positive constant on this compact interval because \(f_1'>0\). All later summands are nonnegative. The first term in (11) is positive, so the constructed endpoint is at least \(c_0\kappa\). Continuity from u=0 and reflection prove the lower bound. For every safe solution, the terminal difference is at most \(2bq^N\) and the chord term at most \(\kappa A\); (11) gives the upper bound. Constants are independent of N and fixed small \(\kappa\). No sharp fixed-\(\kappa\) coefficient is claimed for a lossy chord. ∎

### 7. A lossless chord gives an exact finite-size law

Suppose \(\psi=0\). Then \(\ell\equiv0\), so the equation determining \(\Omega,u,v\), and hence every safe phase state, is completely independent of \(\kappa\). The unchorded tree with these same heterogeneous parameters, droops, baseline, and forward-injection boxes has the same phase-state family; only the endpoint transfer labeling changes:

\[
\varepsilon_\kappa(u)=\varepsilon_0(u)+\kappa A\sin D_N(u).
\tag{15}
\]

Use the exact tree-interval theorem from Part I: every plus-arm edge strictly increases with u, every minus-arm edge strictly decreases, and \(\varepsilon_0(u)\) strictly decreases. Thus D strictly decreases, and (C) makes the added term decreasing. The safe u-interval is compact and does not depend on \(\kappa\); reflection makes its endpoint transfers negatives. If u_N is its lower endpoint and \(D_N^*=D_N(u_N)>0\), then for every finite N and every \(\kappa\ge0\),

\[
\boxed{\mathcal A_N(\kappa)=[-R_N(\kappa),R_N(\kappa)],\qquad
R_N(\kappa)=\rho_N(\kappa)=R_N(0)+\kappa A\sin D_N^*.}
\tag{16}
\]

For the symmetric flux box, the arguments above imply \(u_N\to-b\), \(D_N^*\to D_b\), and \(R_N(0)/S_N\to C_b\). Consequently (13), with \(\psi=0\), holds uniformly over **arbitrary** sequences \(\kappa_N\ge0\), without requiring them to vanish:

\[
\sup_{\kappa\ge0}\frac{|R_N(\kappa)-C_bS_N-A\kappa\sin D_b|}{S_N+\kappa}\longrightarrow0.
\tag{17}
\]

The exact identity (16) is specific to a lossless added chord and mirror arms. It must not be stated for a general lossy chord. The nonzero-loss extension is instead (13)–(14).

## Part IV. Interpretation, preservation, and verification

### 1. The lossless tree comparison

For completeness, if every reciprocal edge law is odd and strictly increasing on its safe interval, every finite tree has an interval balanced-transfer set for any terminal pair and positive droops. Summing all nodal equations cancels every edge contribution. The baseline and perturbation sums are zero, so the synchronized frequency is zero. Summing over either component of an edge cut then shows that its forward-flow increment is ±ε on the terminal path and zero elsewhere. Each edge-angle interval therefore imposes one interval condition on ε; off-path edges remain at their baseline. Their intersection is an interval containing zero in its interior. This is the standard lossless cut argument, not a separate novelty claim. Theorem D identifies what can fail when reciprocal dissipation and frequency-dependent passive-branch constraints are both retained.

### 2. What the results permit one to conclude

For a terminal-spanning path, the complete safe set can be determined by a monotone scalar boundary calculation. In the uniformly contractive heterogeneous class, a common pair of finite constants controls every length and parameter ordering. For a general tree, the passive-frequency interval must also be tested; a single continuation endpoint need not certify the transfer values between two safe states. The branch reduction gives an exact expression for this additional restriction. A terminal chord is a separate intervention: under the mirror and contraction hypotheses, its strength has a sharp crossover relative to the full path attenuation product.

The theorem does not provide a universal numerical threshold for the large finite strengths used in the arbitrary-tree counterexample. It proves the existence of such finite strengths by a nonsingular perturbation argument and proves robustness at the selected finite network. The explicit three-node case needs no limiting argument. The paper gives no general bound on the number of disconnected components for an arbitrary constrained tree, and does not claim that all branches or all added lines have harmful effects.

### 3. Reproducible diagnostics and their logical role

The accompanying programs use direct physical equations as well as the reduced recurrences. `check_heterogeneous.py` evaluates 21 physical sinusoidal networks with mirrored and nonmirrored arms, unequal lengths, heterogeneous line parameters, and heterogeneous droops. It checks 2,544 edge and transfer derivative signs and recomputes the original uniform asymptotic constant. `check_chord.py` evaluates 80 high-precision boundary configurations and the exact lossless-chord affine identity, reconstructing every original nodal balance. Independently written checks compare reduced and full nodal systems and inspect joint regimes where Nκ does not tend to zero. Additional exact radical and finite-tree checks are documented in the reproduction record.

These programs detect sign, indexing, reconstruction, and finite-parameter errors. Floating-point precision and small residuals do not replace the universal proofs, certify an optimization over all states, or constitute interval arithmetic. Formal machine verification has not been run. Exact inputs, program provenance, and source versions are recorded in the accompanying reproduction and source files.

### 4. Preservation of the original result

The antecedent analysis covers the uniform path theorem, original symmetric angle box, no-loss comparison with recomputed baseline, differential response, spectral claims, and 15-node iteration-norm example. The present paper extends the path-margin result; it does not replace the antecedent's separate spectral and iteration analyses. No machine verification is asserted for either manuscript.

### 5. Scope

The physical model fixes voltage magnitudes and represents synchronization by phase-angle equations with positive droop. It does not model reactive power or voltage dynamics. “Safe” means membership in the stated angle or forward-injection box. Leaving that box does not prove that no other synchronized operating point exists, that a voltage collapse occurs, or that a thermal line limit is reached. Local positive slopes and uniqueness do not assert global dynamic attraction. The literature comparisons identify differences within the stated source scope; they do not certify worldwide priority.

## References

[1] Robin Delabays, Saber Jafarpour, Francesco Bullo. Multistability and anomalies in oscillator models of lossy power grids. *Nature Communications* 13, 5238 (2022). DOI: [10.1038/s41467-022-32931-8](https://doi.org/10.1038/s41467-022-32931-8). [Publisher-authorized full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC9448753/).

[2] Anton Plietzsch, Sabine Auer, Jürgen Kurths, Frank Hellmann. Linear response theory for renewable fluctuations in power grids with transmission losses. *Chaos* 32, 113114 (2022). DOI: [10.1063/5.0122898](https://doi.org/10.1063/5.0122898). [Author manuscript](https://arxiv.org/abs/1903.09585).

[3] Javad Lavaei, David Tse, Baosen Zhang. Geometry of Power Flows and Optimization in Distribution Networks. *IEEE Transactions on Power Systems* 29(2), 572–583 (2014). DOI: [10.1109/TPWRS.2013.2282086](https://doi.org/10.1109/TPWRS.2013.2282086). [Author-hosted published text](https://web.stanford.edu/~dntse/papers/ltz.pdf).

[4] Tommaso Coletta, Philippe Jacquod. Linear stability and the Braess paradox in coupled-oscillator networks and electric power grids. *Physical Review E* 93, 032222 (2016). DOI: [10.1103/PhysRevE.93.032222](https://doi.org/10.1103/PhysRevE.93.032222). [Author manuscript](https://arxiv.org/abs/1505.07998).

[5] Mohammad Rasoul Narimani, Daniel K. Molzahn, Dan Wu, Mariesa L. Crow. Empirical Investigation of Non-Convexities in Optimal Power Flow Problems. *2018 American Control Conference*, 3847–3854. DOI: [10.23919/ACC.2018.8431760](https://doi.org/10.23919/ACC.2018.8431760). [Author manuscript](https://molzahn.github.io/pubs/narimani_molzahn_wu_crow-acc2018.pdf).

[6] Dongchan Lee, Hung D. Nguyen, Krishnamurthy Dvijotham, Konstantin Turitsyn. Convex Restriction of Power Flow Feasibility Sets. *IEEE Transactions on Control of Network Systems* 6(3), 1235–1245 (2019). DOI: [10.1109/TCNS.2019.2930896](https://doi.org/10.1109/TCNS.2019.2930896).

[7] Anatoly Dymarsky, Konstantin Turitsyn. Convexity of Solvability Set of Power Distribution Networks. *IEEE Control Systems Letters* 3(1), 222–227 (2019). DOI: [10.1109/LCSYS.2018.2877442](https://doi.org/10.1109/LCSYS.2018.2877442). [Author manuscript](https://arxiv.org/abs/1803.11197).

[8] F. M. Tangerman, J. J. P. Veerman, B. D. Stošić. Asymmetric Decentralized Flocks. *IEEE Transactions on Automatic Control* 57(11), 2844–2853 (2012). DOI: [10.1109/TAC.2012.2199150](https://doi.org/10.1109/TAC.2012.2199150).

[9] Bassam Bamieh, Mihailo R. Jovanović, Partha Mitra, Stacy Patterson. Coherence in Large-Scale Networks: Dimension-Dependent Limitations of Local Feedback. *IEEE Transactions on Automatic Control* 57(9), 2235–2249 (2012). DOI: [10.1109/TAC.2012.2202052](https://doi.org/10.1109/TAC.2012.2202052).

[10] Wen Weixiang. Sharp nonlinear transfer margins in reciprocal lossy oscillator networks. Unpublished manuscript, Version 2, 29 November 2026. Exact source hash given in Part IV; no external publication or peer review is claimed.


[11] Debsankha Manik, Martin Rohden, Henrik Ronellenfitsch, Xiaozhu Zhang, Sarah Hallerberg, Dirk Witthaut, Marc Timme. Network susceptibilities: Theory and applications. *Physical Review E* 95, 012319 (2017). DOI: [10.1103/PhysRevE.95.012319](https://doi.org/10.1103/PhysRevE.95.012319).

[12] Ivo Herman, Dan Martinec, Zdeněk Hurák, Michael Šebek. Nonzero Bound on Fiedler Eigenvalue Causes Exponential Growth of H-Infinity Norm of Vehicular Platoon. *IEEE Transactions on Automatic Control* 60(8), 2248–2253 (2015). DOI: [10.1109/TAC.2014.2366980](https://doi.org/10.1109/TAC.2014.2366980).

[13] Dongchan Lee, Konstantin Turitsyn, Daniel K. Molzahn, Line A. Roald. Robust AC Optimal Power Flow With Robust Convex Restriction. *IEEE Transactions on Power Systems* 36(6), 4953–4966 (2021). DOI: [10.1109/TPWRS.2021.3075925](https://doi.org/10.1109/TPWRS.2021.3075925).

[14] Waqquas Bukhsh, Andreas Grothey, Kenneth McKinnon, Paul Trodden. Local solutions of the optimal power flow problem. *IEEE Transactions on Power Systems* 28(4), 4780–4788 (2013). DOI: [10.1109/TPWRS.2013.2274577](https://doi.org/10.1109/TPWRS.2013.2274577).

[15] Robin Delabays, Francesco Bullo. Semicontraction and Synchronization of Kuramoto-Sakaguchi Oscillator Networks. *IEEE Control Systems Letters* 7, 1566–1571 (2023). DOI: [10.1109/LCSYS.2023.3275169](https://doi.org/10.1109/LCSYS.2023.3275169).
