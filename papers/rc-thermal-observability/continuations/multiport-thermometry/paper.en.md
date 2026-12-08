# Multiport thermometry of calibrated RC networks: passive obstructions and a sharp sensor–tuner frontier

Research manuscript, 4 December 2026.  

Field: network identification; electrical stochastic thermodynamics.

## Abstract

In a calibrated passive RC network, complete stationary voltage spectra need not identify the temperatures of independent resistor baths, even when the deterministic dynamics are observable. We first characterize this obstruction for two hidden nodes, exhibit its smallest positive-parameter-dependent realization with at least two measured nodes, classify a family of clique-block networks, and obtain an exact two-frequency instability law near a balanced bridge. We then ask which known, noiseless capacitance interventions remove the same source ambiguity while preserving every bath temperature and conductance. For a connected simple graph with one grounding resistor at a measured root, let $p$ nodes be measured and let $k$ additional hidden nodes have independently tunable shunt capacitances. The sharp universal resource condition is $p+k\ge n-1$: it guarantees recovery of every bath temperature for every positive calibrated hardware assignment. Three positive settings per tuner, in any prescribed nonempty open tuning intervals, and at most $(n-p)(n-p+1)/2$ configurations suffice when a hidden node remains. At a complete graph below this threshold, one fixed nonzero temperature difference is invisible at all frequencies and under every allowed configuration, including adaptively selected stationary experiments. Retuning capacitances only at already measured voltage nodes changes the full spectra by known invertible congruence and supplies no new exact identifiability. The reconstruction follows from low-order spectral coefficients of a conserved covariance and admits a finite positive-frequency implementation with deterministic error bounds. For arbitrary conserved correlated source covariance, the same frontier is necessary and sufficient on each fixed connected hardware. The independent-bath obstruction also leaves the stationary entropy production of any specified configuration unbounded by the entire permitted family of observations within the ideal classical model. The intervention theorems require neither passive state observability nor a generic-parameter qualification; they do require known hardware, internal capacitive access, and the stated stationary observation contract.

## Reading guide

The temperatures enter a linear covariance model once the circuit is calibrated. Identifiability asks whether two different positive temperature assignments can produce exactly the same observations. A nonzero signed difference in the observation map's kernel gives two physical assignments by taking small perturbations of a positive baseline. Deterministic state observability concerns a different map and must not be substituted for this source-identification question.

Read Section 2 for the model, Sections 3–5 for the passive obstruction, and Sections 12–15 for the intervention and resource result. Section 16 replaces limiting coefficients by finite-frequency data; Section 17 concerns independent-bath dissipation; Section 18 enlarges the unknown to a conserved correlated covariance. Sections 6–10 retain the explicit thermodynamic, graph-class, and stability results that motivate the intervention question.

| Symbol | Meaning |
| --- | --- |
| $n$, $r$, $\bot$ | Number of dynamical nodes, measured grounding root, and separate electrical reference |
| $G$, $C$ | Known grounded conductance matrix and positive diagonal capacitance matrix |
| $P$, $U$ | Measured voltage nodes and disjoint hidden nodes with tunable capacitances |
| $p$, $k$, $h$ | $\lvert P\rvert$, $\lvert U\rvert$, and the number $n-p$ of hidden nodes |
| $Q(T)$ in Sections 2–10 | Source covariance including the grounding resistor |
| $Q$ in Sections 12–18 | Internal conserving source covariance, with the ground contribution separated |
| $W$ | $G^{-1}QG^{-1}$, the matrix reconstructed by the intervention protocol |

## 1. Relation to established theory

Output spectral equivalence and Lyapunov covariance ambiguities belong to classical stochastic realization theory [1–3]. Observable systems with nonidentifiable noise covariance were already exhibited in general state-space models [4], and known nonidentity noise-shaping matrices also occur in covariance-estimation theory [13]. We do not claim these distinctions as new. Noise-based identification of an unknown dynamical network [3,5] differs from the present primary inverse problem: our deterministic circuit is calibrated, and the unknowns are independent physical bath temperatures.

The forward thermal-noise and local-heat model is inherited from established electrical stochastic thermodynamics [6]. Its covariance equation weights each independent resistor noise channel by its temperature. Related discrete thermal-noise models explicitly propagate independent edge-current covariance through a network [8]. Imaging with controlled temperature perturbations [7,8] seeks unknown conductance or conductivity using known heating interventions. Sections 2–10 below instead keep the hardware fixed and infer unknown temperatures passively. Sections 12–18 retain the same unknown source and fixed conductances but enlarge the permitted experiments to known capacitance changes between stationary observations. The companion manuscript [9] establishes a one-port tree/cycle classification for the calibrated local-bath model; its basic covariance reduction and entropy-ray mechanism are prior results, retained here with attribution.

Switching known modules to improve identification is established in dynamic-network theory [14]. Reactive source-pull settings have long been used to determine effective port noise parameters [15,16,19], and the NIST Johnson-noise thermometry apparatus uses capacitance tuning and multiple settings to match frequency responses [17]. These precedents rule out an originality claim based merely on variable capacitance, multiple configurations, or inversion of a full-rank scalar-noise design. Our unknowns are the separate temperatures of all internal resistor baths, rather than a small effective boundary noise matrix. Our loading-invariance theorem concerns only nodes whose voltage cross-spectra are already fully measured. A physical input terminal tuned in source-pull while only its output is observed is not necessarily such a measured node.

All-parameter topological identification [5] and partial excitation/measurement allocation [18] provide relevant comparisons for resource guarantees. Their unknown dynamic modules and externally applied excitation differ from known RC dynamics and internally tunable storage elements. The resource theorem below is not a solution of those more general unknown-network problems. Its content is a constructive, all-positive-parameter source-recovery result for arbitrary connected graphs, paired with a single physical blind direction that survives the entire allowed family of experiments below a matching worst-case threshold. The related covariance statement in Section 18 is separated from independent-bath temperature and entropy interpretations.

The public sources supply the physical model and existing identification questions; none is represented as having stated the exact sensor–tuner frontier proved here. General resolvent identities, quadratic polarization, polynomial interpolation, singular-value perturbation, and linear minimax arguments are standard tools. The mathematical claims concern the explicit model and quantifiers given below, with no global priority or external peer-review claim.

## 2. Model and exact data

Let $V=\{0,\ldots,n-1\}$, $n\ge2$, and let $E$ be the edges of a connected undirected simple graph. Add exactly one resistor from $r\in V$ to the electrical reference $\bot$. Its conductance is $g_*>0$. For each internal edge $e=ij$, choose an orientation and set
$$
 b_e=e_i-e_j,\qquad L_e=b_eb_e^{\mathsf T}.
$$
The ground incidence vector is $b_*=e_r$. Fix strictly positive conductances $g_e$ and a diagonal capacitance matrix
$$
 C=\operatorname{diag}(C_i),\quad C_i>0,\qquad
 G=\sum_{e\in E}g_eL_e+g_*e_re_r^{\mathsf T}.
 \tag{2.1}
$$
Connectedness makes $G$ positive definite. All component values are known and independent of temperature.

Each resistor has a separately maintained temperature $T_e>0$, including $T_*>0$. The noise sources are independent, local, and classical. The zero-bias voltage process satisfies
$$
 C\,dV=-GV\,dt+\sum_{e\in E\cup\{*\}}b_e
          \sqrt{2k_{\rm B}g_eT_e}\,dW_e.
 \tag{2.2}
$$
Let $P\subseteq V$ be a nonempty measured set with $r\in P$, and let $E_P$ collect its coordinate columns. We observe the full stationary Gaussian process $E_P^{\mathsf T}V$, equivalently its full cross-spectral matrix
$$
 \Phi_T(\omega)=2k_{\rm B}E_P^{\mathsf T}(G+i\omega C)^{-1}
 Q(T)(G-i\omega C)^{-1}E_P,\qquad
 Q(T)=\sum_e g_eT_eb_eb_e^{\mathsf T}.
 \tag{2.3}
$$
The cross-spectral imaginary parts are included. Matching only autospectra is a different, weaker problem.

Put
$$
 H=C^{-1/2}GC^{-1/2},\quad B=C^{-1/2}E_P,\quad
 v_e=C^{-1/2}b_e.
$$
Deterministic joint observability means
$$
 \operatorname{span}\{H^kBz:0\le k\lt n,\ z\in\mathbb R^{|P|}\}
   =\mathbb R^n.
 \tag{2.4}
$$
For symmetric $H$, this is equivalent to absence of an eigenvector orthogonal to every column of $B$. We invoke this condition only where explicitly stated. It is not itself a temperature-identifiability condition.

The energy-coordinate covariance divided by $k_{\rm B}$ is the unique symmetric solution
$$
 HS(T)+S(T)H=2C^{-1/2}Q(T)C^{-1/2}.
 \tag{2.5}
$$
For $t\ge0$, the output covariance divided by $k_{\rm B}$ is $B^{\mathsf T}e^{-Ht}S(T)B$. At uniform temperature $T_0$, $S=T_0I$.

## 3. A structured form of the classical covariance kernel

All maps extend linearly to signed temperature differences $\theta$. Define
$$
 \mathcal K(G,C,P)=
 \left\{M=M^{\mathsf T}:
 Me_p=0\ (p\in P),\
 M\mathbf1=0,\
 (GC^{-1}M+MC^{-1}G)_{ij}=0
 \text{ for every internal nonedge }i\ne j
 \right\}.
 \tag{3.1}
$$

**Proposition 3.1.** Under joint observability, invisible signed temperature differences are in linear bijection with $\mathcal K(G,C,P)$. Every such difference has $\theta_*=0$. The bijection is
$$
 M=C^{1/2}S(\theta)C^{1/2},\qquad
 2Q(\theta)=GC^{-1}M+MC^{-1}G,
 \tag{3.2}
$$
and, conversely,
$$
 \theta_{ij}=-\frac{(GC^{-1}M+MC^{-1}G)_{ij}}{2g_{ij}}.
 \tag{3.3}
$$
Without observability, every nonzero member of $\mathcal K$ still produces a nonzero invisible temperature difference.

*Proof.* If two complete output covariances agree, differentiation at $t=0+$ gives
$$
 B^{\mathsf T}H^kS(\theta)B=0,\quad 0\le k\lt n.
$$
For each column of $S(\theta)B$, (2.4) forces that column to vanish. The converse is immediate from the covariance formula. Thus equality of complete observations is equivalent to $S(\theta)B=0$, which is equivalent to $Me_p=0$ for every measured node. Multiplying (2.5) by $C^{1/2}$ on both sides gives (3.2).

Since $G\mathbf1=g_*e_r$, multiplying (3.2) by $\mathbf1$ gives
$$
 GC^{-1}M\mathbf1=2g_*\theta_*e_r.
$$
The other term vanishes because $Me_r=0$. Left multiplication by $\mathbf1^{\mathsf T}$ makes the left-hand side $(g_*/C_r)e_r^{\mathsf T}M\mathbf1=0$. Hence $\theta_*=0$, and invertibility of $G$ and $C$ gives $M\mathbf1=0$. Nonedge entries of $Q(\theta)$ vanish.

Conversely, for $M\in\mathcal K$, the matrix on the right of (3.2) is symmetric, supported on graph edges off the diagonal, and has zero row sums. It is therefore the signed graph Laplacian with coefficients specified in (3.3); its grounding coefficient is zero. Equation (2.5) and uniqueness of the Lyapunov solution give the corresponding covariance. The port columns vanish, so all output covariances vanish. A nonzero $M$ cannot map to zero $Q$: in energy coordinates the equation $HX+XH=0$, with $H\succ0$, has only $X=0$. This also proves injectivity of the correspondence. $\square$

The observation reduction is a fixed-hardware instance of classical spectral-equivalence theory [1–3]. The additional row-sum and edge-support restrictions express the physical source model.

A signed invisible direction is physically realizable locally: for any strictly positive baseline temperature vector, sufficiently small positive and negative multiples of that direction preserve strict positivity. Thus the signed linear injectivity question is exactly the local and global uniqueness question on the positive temperature cone.

## 4. Two hidden nodes: an exact topological criterion

Call two distinct vertices $u,v$ adjacent true twins if $uv\in E$ and they have identical neighbors outside $\{u,v\}$. This refers to the unweighted graph; their conductances need not match.

**Theorem 4.1.** Assume joint observability. If at most one node is unmeasured, every resistor temperature is identifiable. If exactly two nodes $u,v$ are unmeasured, temperature identifiability fails if and only if $u,v$ are adjacent true twins. In the latter case the invisible-temperature space is one-dimensional, for every positive choice of the component values satisfying joint observability.

*Proof.* A symmetric matrix supported on a set with at most one vertex and having zero row sums is zero. For two hidden vertices, every candidate is
$$
 M=t(e_u-e_v)(e_u-e_v)^{\mathsf T}.
$$
If $uv\notin E$, the $uv$ nonedge equation is
$$
 -(G_{uu}/C_u+G_{vv}/C_v)t=0,
$$
so $t=0$. If a measured vertex $p$ is adjacent to $u$ but not $v$, the $pv$ equation is $g_{pu}t/C_u=0$, again forcing zero. The reversed case is identical. If $u,v$ are adjacent true twins, every potentially nonzero off-diagonal entry of $GC^{-1}M+MC^{-1}G$ lies on a real edge: its support is inside the two vertices and their common neighbors. All nonedge equations hold, and the entire one-dimensional family belongs to $\mathcal K$. Proposition 3.1 completes the proof. $\square$

This theorem applies to arbitrary connected simple graphs in the model, not just to the five-node construction.

## 5. A five-node parameter transition

Take $P=\{0,1\}$, $r=0$, and the six internal edges
$$
 02:a,\quad 03:b,\quad 12:c,\quad 13:d,\quad
 23:e,\quad 24:f,
 \tag{5.1}
$$
with all six conductances strictly positive. The grounding conductance and all five capacitances are arbitrary positive numbers.

**Theorem 5.1.** The complete two-port spectrum identifies all seven resistor temperatures if and only if
$$
 ad-bc\ne0.
 \tag{5.2}
$$
If $ad-bc\ne0$, joint deterministic observability holds automatically. If $ad-bc=0$, an invisible nonzero temperature direction exists for every positive capacitance choice. At balanced parameter values that also satisfy joint observability, the full invisible-temperature space has dimension exactly one.

*Proof.* Put $\eta_i=C_i^{-1}$. A symmetric matrix with zero port rows and zero row sums has the unique expression
$$
 M=xL_{23}+yL_{24}+zL_{34}.
$$
The $01$ nonedge condition is automatic. The remaining nonedges $04,14,34$ give
$$
 \begin{pmatrix}
 0&a\eta_2&b\eta_3\\
 0&c\eta_2&d\eta_3\\
 f\eta_2&e\eta_2&-((b+d+e)\eta_3+f\eta_4)
 \end{pmatrix}
 \begin{pmatrix}x\\y\\z\end{pmatrix}=0.
 \tag{5.3}
$$
The determinant is $f\eta_2^2\eta_3(ad-bc)$. If it vanishes, the first two rows have rank one and the third row adds an independent $x$ coefficient, so the rank is exactly two. A nonzero covariance witness is
$$
 h=b+d+e+\frac{eb}{a},\qquad
 (x,y,z)=\left(h\eta_3+f\eta_4,\,
             -\frac ba f\eta_3,\,
             f\eta_2\right).
 \tag{5.4}
$$
It gives a nonzero invisible physical temperature direction by Proposition 3.1, even if joint observability happens to fail.

For $ad-bc\ne0$, suppose a generalized eigenvector $v$ satisfies $Gv=\lambda Cv$ and $v_0=v_1=0$. The port equations give $av_2+bv_3=cv_2+dv_3=0$, so $v_2=v_3=0$. The node-2 equation and $f>0$ then give $v_4=0$. Thus the pair is observable. Proposition 3.1 and the nonsingular matrix (5.3) imply temperature injectivity. On the balanced observable subset, the same proposition identifies the full kernel with the one-dimensional nullspace of (5.3). $\square$

### 5.1 The exact exceptional set for deterministic observability

On $ad=bc$, put $r_0=a/b=c/d$ and retain $h$ from (5.4). Any unobserved mode must have
$$
 \lambda=h/C_3,\qquad
 v_3=-r_0v_2,\qquad
 v_4=\frac{f}{f-\lambda C_4}v_2.
$$
It exists exactly when
$$
 (r_0h+f-\lambda C_2)(f-\lambda C_4)-f^2=0.
 \tag{5.5}
$$
If the denominator $f-\lambda C_4$ vanishes, the displayed polynomial equals $-f^2$, so no case was lost. These statements follow by substituting the port constraints into the equations at nodes $3,4,2$, in that order.

All-unit components give $r_0=1,h=\lambda=4$, and (5.5) equals $-4$, so the balanced system is observable. This is not true for all positive capacitances: with unit conductances, $C_2=4/3$, and all other capacitances $1$, the vector $(0,0,1,-1,-1/3)^{\mathsf T}$ satisfies $Gv=4Cv$ and is unobserved.

## 6. An exact observable circuit with invisible heat

Set every component value to one. Then $C=I$, and
$$
 G=\begin{pmatrix}
 3&0&-1&-1&0\\
 0&2&-1&-1&0\\
 -1&-1&4&-1&-1\\
 -1&-1&-1&3&0\\
 0&0&-1&0&1
 \end{pmatrix}.
 \tag{6.1}
$$
The matrix with columns $e_0,e_1,Ge_0,G^2e_0,G^3e_0$ has determinant $4$, an integer certificate of observability.

Take
$$
 M=\begin{pmatrix}
 0&0&0&0&0\\
 0&0&0&0&0\\
 0&0&4&-5&1\\
 0&0&-5&6&-1\\
 0&0&1&-1&0
 \end{pmatrix}.
$$
Direct multiplication gives
$$
 \frac{GM+MG}{2}=
 \begin{pmatrix}
 0&0&1/2&-1/2&0\\
 0&0&1/2&-1/2&0\\
 1/2&1/2&20&-22&1\\
 -1/2&-1/2&-22&23&0\\
 0&0&1&0&-1
 \end{pmatrix}.
 \tag{6.2}
$$
Consequently, in the edge order (5.1),
$$
 \theta=(-1/2,\,1/2,\,-1/2,\,1/2,\,22,\,-1),
 \quad \theta_*=0
 \tag{6.3}
$$
is an exact invisible temperature direction. For $0\le t\lt 1$, set $T_*=1$ and $T_e=1+t\theta_e$. All temperatures are strictly positive, and the full two-port Gaussian process equals that at uniform temperature one. The deterministic response is unchanged because the hardware is fixed.

For direct spectral verification, write $R_\pm=(G\pm i\omega C)^{-1}$. If $2Q=GC^{-1}M+MC^{-1}G$, then
$$
 2R_+QR_-=C^{-1}MR_-+R_+MC^{-1}.
 \tag{6.4}
$$
The mixed $i\omega$ terms cancel. Multiplication by the port selector annihilates both terms. Thus the invisibility includes both autospectra and both real components of the cross spectrum for every real frequency.

### 6.1 Physical entropy production

For this model the stationary heat entering the circuit from bath $e$, divided by $k_{\rm B}$, is
$$
 P_e/k_{\rm B}
 =g_e\bigl(T_e|v_e|^2-v_e^{\mathsf T}S(T)v_e\bigr).
$$
The capacitor-to-reference star supplies a normal storage tree, so the local heat channels are finite in the classical model used here [6]; the formula is not an arbitrary splitting of global heat.

Define
$$
 K_{ef}=2g_eg_f\int_0^\infty
       (v_e^{\mathsf T}e^{-Ht}v_f)^2\,dt.
$$
These numbers are finite, symmetric and nonnegative. Since
$\sum_fg_fv_fv_f^{\mathsf T}=H$, direct integration gives
$$
 \sum_fK_{ef}=g_e|v_e|^2,\qquad
 P_e=k_{\rm B}\sum_fK_{ef}(T_e-T_f).
$$
The physical reservoir entropy-production rate is therefore
$$
 \sigma(T)=\frac{k_{\rm B}}2\sum_{e,f}K_{ef}
       \frac{(T_e-T_f)^2}{T_eT_f}.
 \tag{6.5}
$$
Edges sharing a physical vertex have $K_{ef}>0$, because the integrand is already nonzero at $t=0$. The physical graph is connected, hence the reservoir exchange graph is connected.

Along (6.3), each nonzero pair contribution is a positive constant times
$$
 \frac{t^2}{(1+t\theta_e)(1+t\theta_f)}.
$$
Its derivative is
$$
 \frac{t[2+t(\theta_e+\theta_f)]}
 {(1+t\theta_e)^2(1+t\theta_f)^2}>0
$$
for $t>0$. At $t\uparrow1$, bath $24$ tends to zero, whereas every other bath remains positive. Bath $24$ exchanges heat with, for example, bath $23$. Thus $\sigma(t)$ diverges. It is continuous, strictly increasing, and starts at zero; its range is exactly $[0,\infty)$. Every finite value occurs before a bath reaches zero.

This is an ideal-model statement. Its limit retains classical white noise while one bath temperature approaches zero. It is not a claim of experimentally attainable unlimited entropy production or validity of classical Johnson noise down to zero temperature. The heat-ray argument follows the companion manuscript [9]; the new setting is a fully observable multiport circuit on the explicit balanced family.

## 7. Minimality within the physical class

**Theorem 7.1.** Among the networks of Section 2 with at least two measured vertices, and when comparisons are restricted to jointly observable parameter values, five dynamical nodes and three unmeasured nodes are necessary and sufficient for temperature identifiability to depend on positive component values while graph and port set remain fixed.

*Proof.* With at most four nodes and at least two ports, there are at most two hidden nodes. Theorem 4.1 determines injectivity solely from the unweighted hidden-pair adjacency and twin relation, independently of all positive parameters. The same reasoning proves that at least three hidden nodes are necessary in any network size. The five-node family attains both lower bounds: unit components are balanced and observable but nonidentifiable, whereas choosing $d\ne1$ and keeping the other components one gives the same graph and ports with observability and injectivity. $\square$

The theorem does not say that nonidentifiability itself requires five nodes. Two hidden adjacent twins already cause it on smaller graphs. Nor does it contradict the three-state general-system example in [4], which has a different noise and dynamical class.

## 8. A complete sensor classification on clique block graphs

We now give a positive design result for networks of arbitrary size. Assume that every block of the connected internal graph is a complete graph $K_m$, with $m\ge3$. Distinct blocks meet only at articulation vertices, and the block–articulation incidence graph is a tree. Bridge blocks $K_2$ are excluded. A graph consisting of a single complete block is included.

For a block $J$, let
$$
 N_J=\{v\in J:\ v\text{ is not an articulation vertex of the full graph}\},
 \qquad s_J=|N_J|.
$$
The sets $N_J$ are disjoint. The grounding node $r$ is measured as before.

**Theorem 8.1 (thermal sensor criterion).** For every positive choice of conductances and capacitances in this graph class,
$$
 \mathcal K(G,C,P)=\{0\}
 \quad\Longleftrightarrow\quad
 |N_J\setminus P|\le1\quad\text{for every block }J.
 \tag{8.1}
$$
This algebraic equivalence needs no observability assumption. If $P$ is jointly observable, it is also equivalent to unique recovery of every resistor temperature from the complete multiport noise process.

The count arising below has a close graph-theoretic predecessor: local metric dimension on this block-graph class has the corresponding non-articulation-vertex count [11, Corollary 14]. We do not claim that count or a standard block decomposition as a new graph algorithm. The result developed here is its connection to the physically constrained covariance kernel, established by the positive-resolvent elimination below. Ordinary and positive-semidefinite zero forcing are related but are not the same sufficient mechanism [12].

### 8.1 The obstruction

If two unmeasured non-articulation vertices $u,v$ lie in the same block, they are adjacent true twins in the whole graph. The matrix $M=L_{uv}$ has zero measured rows and zero row sums. Its Lyapunov image can have off-diagonal support only between $u,v$ and vertices of their common complete block. All such positions are true edges. Thus $M\in\mathcal K$ is nonzero for every positive parameter choice. This proves necessity, without observability.

### 8.2 Elimination of a leaf complete block

Let a leaf block be $J=I\cup\{a\}$, where $a$ is its only articulation with the rest of the graph, and put $R=V\setminus J$. Assume that the rows of $M$ at all but at most one vertex of $I$ are already zero. All corresponding columns are zero as well.

If every row of $I$ is zero, choose $p\in I$. For $j\in R$, the $pj$ nonedge condition gives
$$
 0=-g_{pa}M_{aj}/C_a.
$$
Consequently $M_{aR}=0$, and $M_{aI}=0$ was already known. The zero row sum gives $M_{aa}=0$. Thus the articulation row is also zero.

Otherwise let $u\in I$ be the only potentially nonzero row, and choose $p\in I\setminus\{u\}$ with zero row. Such a $p$ exists because $|J|\ge3$. Define
$$
 \alpha=\frac{g_{pa}C_u}{g_{pu}C_a}>0.
$$
The $pj$ nonedge conditions for $j\in R$ imply
$$
 M_{uR}=-\alpha M_{aR}.
 \tag{8.2}
$$
Write
$$
 y=M_{Ra},\quad t=M_{ua},\quad
 A_R=G_{RR}C_R^{-1},\quad
 h_j=g_{aj}/C_a,
$$
taking $g_{aj}=0$ for absent edges, and set
$$
 \kappa=\frac{G_{uu}}{C_u}
       +\frac{g_{ua}}{\alpha C_a}>0.
$$
Substitution of (8.2) into the $u$-$R$ nonedge equations gives exactly
$$
 (A_R+\kappa I)y=-\frac{t}{\alpha}h.
 \tag{8.3}
$$
For clarity, the coefficient of $h_j$ contains $C_a$, while $A_R$ multiplies by $C_R^{-1}$ on the right. These placements follow directly from $GC^{-1}M+MC^{-1}G$.

Every connected component of $R$ has a connection to $a$. Moreover
$$
 (A_R+\kappa I)^{-1}
 =C_R(G_{RR}+\kappa C_R)^{-1}.
$$
The matrix $G_{RR}+\kappa C_R$ has positive diagonal, nonpositive off-diagonal entries, and strict row diagonal dominance. Express it as $D-W$, with $D$ positive diagonal and $W\ge0$. The row sums of $D^{-1}W$ are strictly less than one; hence
$$
 (D-W)^{-1}=\sum_{k\ge0}(D^{-1}W)^kD^{-1}.
$$
All terms are nonnegative. Within each connected component, a path connects every vertex to a vertex where $h>0$. Therefore
$$
 [(A_R+\kappa I)^{-1}h]_j>0,\qquad j\in R.
 \tag{8.4}
$$

If an already-zero row $q$ lies in $R$, then $y_q=0$. Equations (8.3)–(8.4) force $t=0$, then $y=0$. Equation (8.2) gives $M_{uR}=0$; all other off-diagonal entries in rows $u,a$ vanish, and the row sums force their diagonal entries to vanish. Thus both rows become zero. If $a$ itself already has zero row, (8.2) and the row sum directly yield the same conclusion for $u$, with no exterior row needed.

This is the elimination lemma used below. Its proof applies even though $M$ can be indefinite; positive definiteness is used for the resolvent, not assumed for a signed covariance difference.

### 8.3 Induction over the block tree

Assume the right side of (8.1). For a single complete block, at most one row is unmeasured, and the row-sum constraint makes that last row zero.

If more than one block remains, choose a leaf block $J=I\cup\{a\}$ such that $r\notin I$, by rooting the block tree at $r$ and taking a farthest leaf. Every vertex in $I$ is a non-articulation vertex of the current graph, and at most one of its rows is nonzero. If $a=r$, the articulation row is already zero; otherwise the measured root is in $R$. The preceding lemma makes all rows in $I\cup\{a\}$ zero.

Delete $I$ and add $a$ to the set of known-zero rows. The remaining graph is in the same class. Its conductance matrix differs from the old principal submatrix only by removal of a positive diagonal contribution at $a$. Since row and column $a$ of $M$ are zero, this diagonal modification does not alter $GC^{-1}M+MC^{-1}G$. The remaining matrix therefore satisfies the same kernel conditions.

The only remaining vertex that can become newly non-articulating is $a$, and its row has just been made zero. Hence the condition of at most one unmeasured non-articulation vertex per remaining block persists. Finite induction proves $M=0$. This completes Theorem 8.1.

### 8.4 Minimum number of ports and the extra observability hypothesis

For a fixed hardware instance, assume additionally that the root port $r$ alone is deterministically observable. Every larger $P$ containing $r$ is then observable, so the graph criterion can be optimized without introducing a second sensor-selection constraint. Define $\delta_{rJ}=1$ if $r\in N_J$, and $0$ otherwise.

**Corollary 8.2.** Under this additional root-observability hypothesis, the exact minimum number of ports, with $r$ compulsory, is
$$
 p_{\min}=1+\sum_J\max\{s_J-1-\delta_{rJ},0\}.
 \tag{8.5}
$$
For every hardware instance, the right side is still a lower bound on the size of any jointly observable, temperature-identifying $P$ containing $r$.

*Proof.* Each disjoint set $N_J$ must contribute at least $s_J-1$ measured vertices. The root contributes one if it belongs to that set. This proves the lower bound. To attain it, add to $r$ exactly the indicated number of arbitrary vertices from each $N_J\setminus\{r\}$. The criterion holds, and root observability ensures joint observability. $\square$

Once the blocks and articulation vertices are listed, the construction requires a linear scan of their vertex lists. A standard linear-time block decomposition supplies these lists. This computational observation and the numerical count are not claimed as new graph-theoretic results; the thermal-identification guarantee is the point of Corollary 8.2.

### 8.5 A nonempty hardware instance and a boundary example

For two triangles sharing vertex $2$, take edges $01,12,20,23,34,42$ with conductances $1,2,3,4,5,6$, all capacitances one, and grounding conductance one at $r=0$. Then
$$
 G=\begin{pmatrix}
 5&-1&-3&0&0\\
 -1&3&-2&0&0\\
 -3&-2&15&-4&-6\\
 0&0&-4&9&-5\\
 0&0&-6&-5&11
 \end{pmatrix}.
$$
The determinant of $[e_0,Ge_0,G^2e_0,G^3e_0,G^4e_0]$ is $-1217744$. Thus the root-observability hypothesis is nonempty and has an exact certificate. Here $N_{J_1}=\{0,1\}$, $N_{J_2}=\{3,4\}$, and $P=\{0,3\}$ attains $p_{\min}=2$.

With these two vertices initially colored, neither ordinary zero forcing nor its positive-semidefinite component rule can make an initial move: the three uncolored vertices form one connected path, and each colored vertex has two neighbors in it. The leaf-block resolvent argument nevertheless proves thermal identifiability. This demonstrates a distinction of mechanisms; it does not claim that zero forcing is an incorrect method for its own problem.

The graph criterion does not imply deterministic observability. On the same unweighted graph, set all conductances to one, $C=\operatorname{diag}(1,1,2,1,1)$, and $P=\{0,3\}$. Then $v=(0,-1,1,0,-1)^{\mathsf T}$ obeys $Gv=3Cv$, with zero port coordinates. The condition (8.1) holds but the pair is unobservable. We make no temperature-injectivity assertion about this instance without a separate analysis.

## 9. Two exact frequencies and a sharp precision transition

Return to the five-node bridge graph (5.1), and use units in which
$$
 a=b=c=e=f=g_*=1,\quad C=I,\quad d=1+\varepsilon,\quad
 |\varepsilon|\le 1/100.
$$
All seven bath temperatures, including the ground bath, are unknown. Normalize the measured spectrum by $2k_{\rm B}$. Define $F(d)\in\mathbb R^{7\times7}$ to be the linear map from
$$
 (T_*,T_{02},T_{03},T_{12},T_{13},T_{23},T_{24})
$$
to the following seven real measurements, in order:
$$
 \begin{array}{ll}
 \omega=1:&
 \Phi_{00},\ \Phi_{11},\ \operatorname{Re}\Phi_{01},\
       \operatorname{Im}\Phi_{01},\\
 \omega=2:&
 \Phi_{00},\ \Phi_{11},\ \operatorname{Re}\Phi_{01}.
 \end{array}
 \tag{9.1}
$$
Every entry in (9.1) means $\Phi/(2k_{\rm B})$. The frequencies are dimensionless after the stated component-unit choice. The input and data norms in this section are the ordinary Euclidean norms in these specified coordinates.

**Theorem 9.1.** For $0\lt |\varepsilon|\le1/100$, the seven data (9.1) uniquely determine all seven temperatures. One positive frequency can never suffice for seven unknown positive temperatures. Moreover there are constants $0\lt c\lt C\lt \infty$, independent of $\varepsilon$ on this punctured interval, such that
$$
 c|\varepsilon|\le
 \sigma_{\min}(F(1+\varepsilon))
 \le C|\varepsilon|.
 \tag{9.2}
$$
At $\varepsilon=0$, $F$ has rank six and the full-frequency physical problem is nonidentifiable. Throughout the closed interval, the deterministic state-observation Gramian remains uniformly positive definite.

### 9.1 Exact algebraic certificate

The two squared determinant denominators are
$$
 D_1(d)=|\det(G(d)+iI)|^2=1864+3404d+2645d^2,
$$
$$
 D_2(d)=|\det(G(d)+2iI)|^2=54925+47030d+35249d^2.
$$
Both are strictly positive for real $d$. Exact expansion gives
$$
 \det F(1+\varepsilon)=
 \frac{p(\varepsilon)}
 {D_1(1+\varepsilon)^4D_2(1+\varepsilon)^3},
 \tag{9.3}
$$
where $p(\varepsilon)=\sum_{k=0}^{12}p_k\varepsilon^k$ has integer coefficients:

| $k$ | $p_k$ |
|---:|---:|
| 0 | 0 |
| 1 | -29690864164486656 |
| 2 | 302728354128169344 |
| 3 | 1625033615615445744 |
| 4 | 2827029107668477968 |
| 5 | 1647594865450193868 |
| 6 | -1439800720882910892 |
| 7 | -3402828673457759496 |
| 8 | -2944490086491307920 |
| 9 | -1469210713129437444 |
| 10 | -445881404459889324 |
| 11 | -77225531127571440 |
| 12 | -5912550776154600 |

This is a finite polynomial identity, not a floating-point fit. The accompanying program `exact_certificates.js` constructs exact integer adjugates and the determinant. A separate program, `independent_two_frequency_audit.mjs`, instead solves complex systems over rational numbers, differentiates their solutions, and verifies the numerator by finite interpolation with the degree bound proved below. Both programs and their executed outputs accompany this manuscript.

The degree bound is thirteen: the hardware update in $d$ is rank one, each cleared response numerator is affine in $d$, and the parameter-edge response has constant cleared numerator. Thus six source columns have degree at most two, and the parameter-source column has degree at most one. Fourteen exact parameter values determine the numerator. The independently reconstructed coefficient of degree thirteen is zero, and a fifteenth value is an additional check.

The first coefficient dominates the tail. Put $A_1=29690864164486656$. Exact integer arithmetic gives
$$
 \sum_{k=2}^{12}|p_k|100^{-(k-1)}\lt A_1/8.
$$
One integer certificate is
$$
\begin{split}
&A_1\cdot10^{22}
-8\cdot31926305553120540246460057451870538600\\
&\hspace{1cm}=41498197219902238028319540385035691200>0.
\end{split}
$$
Consequently
$$
 \frac78A_1|\varepsilon|
 \le |p(\varepsilon)|
 \le\frac98A_1|\varepsilon|
 \qquad(0\lt |\varepsilon|\le1/100).
 \tag{9.4}
$$
In particular
$$
 \det F(1)=0,\qquad
 \left.\frac{d}{dd}\det F(d)\right|_{d=1}
 =-\frac{216}{73670886263458969}\ne0.
 \tag{9.5}
$$

The rank at $d=1$ is exactly six. It is at most six because the explicit vector $(0,-1,1,-1,1,44,-2)^{\mathsf T}$ is in its kernel. It cannot be at most five: every first derivative of a determinant at a matrix of rank at most five vanishes, by column multilinearity. Equation (9.5) rules this out.

### 9.2 Completion of the proof

The nonzero determinant in (9.4) proves reconstruction from the selected two frequencies. At one positive frequency a two-port Hermitian spectrum has only four real entries. Its linear temperature map goes from $\mathbb R^7$ to $\mathbb R^4$, so it has a nonzero kernel. Small kernel perturbations around any strictly positive vector remain positive. Hence one frequency cannot identify all seven temperatures.

At $d=1$, six singular values of $F$ are positive. Their product stays bounded above and away from zero on the compact interval: near $1$ by continuity, and away from $1$ by (9.4). Since the product of all singular values is $|\det F|$, (9.3)–(9.4) give (9.2). These are existence bounds with positive finite constants, not claims of optimal prefactors.

Independently, for the same hardware,
$$
 \det[e_0,e_1,G(d)e_0,G(d)^2e_0,G(d)^3e_0]
 =2(3-d^2)\ge19799/5000>0.
 \tag{9.6}
$$
Thus the finite observability matrix has full rank uniformly on the interval. Its Gramian, and any fixed-positive-horizon continuous-time observability Gramian, are continuous positive-definite matrices on a compact parameter interval, so their smallest eigenvalues have positive uniform lower bounds. This state-observation assertion does not rely on conditioning of the temperature inverse.

The full-frequency injectivity of Theorem 5.1 holds for every positive unbalanced $d$. The more specific seven-coordinate certificate (9.1) is asserted only on the small interval above. Its determinant has additional zeros outside that interval; the present theorem does not extend this particular seven-coordinate inversion to all $d>0,d\ne1$.

## 10. An exact deterministic-noise minimax consequence

Fix $0\lt \rho\lt 1$, and restrict temperatures to the Euclidean ball
$$
 T=\mathbf1+\theta,\qquad \|\theta\|_2\le\rho.
$$
Every such temperature is strictly positive. Suppose the seven measured coordinates are $F(d)T+\eta$, with a fixed error bound $\delta\ge0$ and unknown deterministic error $\|\eta\|_2\le\delta$. The hardware $d$ is known exactly. Let $\mathcal R(d,\rho,\delta)$ be the infimum, over all estimators, of the worst-case Euclidean temperature error over this ball and error set.

**Corollary 10.1.** For $0\lt |\varepsilon|\le1/100$,
$$
 \mathcal R(1+\varepsilon,\rho,\delta)
 =\min\left\{\rho,\frac{\delta}
 {\sigma_{\min}(F(1+\varepsilon))}\right\}.
 \tag{10.1}
$$
At $\varepsilon=0$, $\mathcal R(1,\rho,\delta)=\rho$ even for $\delta=0$. In particular the near-balance rate is
$$
 \mathcal R=\Theta\bigl(\min\{\rho,\delta/|\varepsilon|\}\bigr).
 \tag{10.2}
$$

*Proof.* For invertible $F$, inversion has worst-case error at most $\delta/\sigma_{\min}(F)$; the constant estimator $\mathbf1$ has worst-case error at most $\rho$. Use the better of these two estimators. For the matching lower bound, let $v$ be a unit right singular vector for $\sigma_{\min}$ and put $h=\min\{\rho,\delta/\sigma_{\min}\}$. The two parameters $\mathbf1\pm hv$, with errors $\mp hFv$, generate the same data. Every estimator has error at least $h$ on one of them. At $d=1$, use a unit kernel vector and $h=\rho$; no error perturbation is needed. The constant estimator attains the lower bound. $\square$

The generic singular-value and two-point decision arguments are standard. The circuit-specific content is the exact realizable map, the two-frequency certificate, its first-order degeneration, and its simultaneous uniformly observable dynamics. This noise model does not assert a finite-time experimental sampling rate, and it does not cover calibration uncertainty.

## 11. Passive contribution boundaries and the intervention question

Sections 3–10 establish the physically constrained covariance representation; the two-hidden-node adjacent-twin criterion; the five-node positive-parameter transition with its conditional kernel dimension and observable witness; the restricted minimality theorem; the hidden-heat realization; the clique-block sensor criterion with its separately stated root-observability condition; and the two-frequency local inverse with exact bounded-error risk. These fixed-capacitance results are preserved as stated. Their minimality claims are restricted to the specified circuit class and do not assert a minimum state dimension for arbitrary stochastic systems.

General spectral equivalence [1–3], observability/noise-identifiability separation [4], inverse-positive matrix arguments, the local metric-dimension count [11], elementary singular-value perturbation, and the linear minimax formula have direct predecessors. The physical source restrictions and exact bridge transition must be assessed separately from those established ingredients.

The passive results do not classify cactus graphs with long cycle blocks, clique block graphs containing bridges, or optimal port sets on arbitrary fixed hardware under joint observability alone. We now study a different, explicit extension of the experiment: which invisible temperature directions remain invisible when selected, known capacitors may be changed without changing conductances or temperatures? This asks for the common kernel of the same source-to-spectrum maps over an admissible configuration family. It does not assume that tuning a hidden node is equivalent to measuring its state. Sections 12–18 prove what additional information those interventions actually supply and characterize their sharp worst-case resource limit.

## 12. Stationary intervention and the information content of port loading

We retain the calibrated classical circuit model of Section 2, including its unique grounding resistor at the measured root $r$, independent local baths, and positive temperature-independent conductances. Sections 3–10 concern a fixed capacitance configuration. We now allow selected ideal shunt capacitances to change between stationary experiments while all conductances and all bath temperatures remain fixed.

Let $P\ni r$ be the measured set, $p=|P|$, and let $U\subseteq V\setminus P$ be the set of hidden nodes at which capacitances can be tuned. A tuner is a node whose capacitor value may vary; one controller operating several capacitors does not count as one tuned node. Exact observations consist of the stationary spectrum or stationary process law for each configuration, including the imaginary parts of cross-spectra. Cross-configuration temporal correlations and switching transients are outside this observation contract. When statistical repeats are discussed, they are fresh independent stationary realizations. The ideal capacitors add no new dissipative bath.

Write
$$
 Q=\sum_{e\in E}g_eT_eb_eb_e^{\mathsf T},\qquad
 R_C(\omega)=(G+i\omega C)^{-1},\qquad
 Y_C(\omega)=\frac{\Phi_T(\omega)}{2k_{\rm B}}.
$$
Here $Q$ denotes only the internal-edge noise matrix, so $Q\mathbf1=0$, and
$$
 Y_C(\omega)=E_P^{\mathsf T}R_C(\omega)
 (Q+g_*T_*e_re_r^{\mathsf T})R_C(\omega)^*E_P.
 \tag{12.1}
$$
The adjoint is the conjugate transpose. Since $G\mathbf1=g_*e_r$,
$$
 G^{-1}e_r=g_*^{-1}\mathbf1,\qquad
 Y_{rr,C}(0)=T_*/g_*.
 \tag{12.2}
$$
Thus a common root DC value identifies the grounding bath independently of the capacitance configuration. Its known spectral contribution can then be subtracted:
$$
 Z_C(\omega)=Y_C(\omega)-
 g_*T_*E_P^{\mathsf T}R_C(\omega)e_re_r^{\mathsf T}
 R_C(\omega)^*E_P
 =E_P^{\mathsf T}R_C(\omega)QR_C(\omega)^*E_P.
 \tag{12.3}
$$
Put $W=G^{-1}QG^{-1}$. Then $W=W^{\mathsf T}$, $We_r=0$, and $Q=GWG$. Recovery of $W$ recovers every internal bath through
$$
 T_{ij}=-Q_{ij}/g_{ij},\qquad ij\in E.
 \tag{12.4}
$$

**Theorem 12.1 (loading invariance at already measured nodes).** Fix a positive diagonal $C$. Let $D$ be any real diagonal matrix on $P$ for which
$C'=C+E_PDE_P^{\mathsf T}$ remains positive. For every real frequency,
$$
 Y_{C'}(\omega)=M(\omega)Y_C(\omega)M(\omega)^*,\qquad
 M(\omega)=
 \bigl[I+i\omega E_P^{\mathsf T}R_C(\omega)E_PD\bigr]^{-1}.
 \tag{12.5}
$$
The matrix $M$ is known, invertible, and independent of the bath temperatures. Consequently arbitrary scans of capacitances only at measured nodes leave the exact temperature-equivalence classes unchanged.

*Proof.* The resolvent identity gives
$$
 R_{C'}=R_C-R_CE_Pi\omega DE_P^{\mathsf T}R_{C'}.
$$
After multiplication on the left by $E_P^{\mathsf T}$,
$$
 (I+i\omega R_{PP}D)E_P^{\mathsf T}R_{C'}
 =E_P^{\mathsf T}R_C.
$$
The determinant of the left factor is
$\det(G+i\omega C')/\det(G+i\omega C)$. Both determinants are nonzero: the real part of $v^*(G+i\omega C)v$ is $v^*Gv>0$ for every nonzero $v$, and the same argument applies to $C'$. Substitution in (12.1) proves (12.5), which can be inverted using the known $M^{-1}$. $\square$

For a single root port, the multiplier is
$\lvert1+i\omega D R_{rr}(\omega)\rvert^{-2}$. Repeated observations may improve statistical precision; the theorem asserts that port loading supplies no additional exact inverse information.

## 13. Low-order spectral data recover covariance blocks

Let $O=P\setminus\{r\}$, $H=V\setminus P$, and $c=C\mathbf1$. Define
$$
 \begin{aligned}
 D_{oq}&=Z_{oq,C}(0), &&o,q\in O,\\
 \ell_o(c)&=-g_*\lim_{\omega\to0}
       \frac{\operatorname{Im}Z_{ro,C}(\omega)}{\omega},
       &&o\in O,\\
 q(c)&=g_*^2\lim_{\omega\to0}\frac{Z_{rr,C}(\omega)}{\omega^2}.
 \end{aligned}
 \tag{13.1}
$$

**Theorem 13.1 (spectral coefficient identities).** The limits in (13.1) exist and satisfy
$$
 D=W_{OO},\qquad \ell(c)=(Wc)_O,\qquad q(c)=c^{\mathsf T}Wc.
 \tag{13.2}
$$
The root capacitance does not appear on the right. No deterministic observability assumption is required.

*Proof.* Near zero,
$$
 R_C(\omega)=G^{-1}-i\omega G^{-1}CG^{-1}+O(\omega^2).
$$
The zero-order matrix in (12.3) is $E_P^{\mathsf T}WE_P$. In a root row, every term containing an undifferentiated root factor vanishes because $e_r^{\mathsf T}G^{-1}=g_*^{-1}\mathbf1^{\mathsf T}$ and $\mathbf1^{\mathsf T}Q=0$. The remaining first-order root-to-$o$ term is
$-i\omega c^{\mathsf T}We_o/g_*$. The first nonzero root auto-spectrum term is
$\omega^2c^{\mathsf T}Wc/g_*^2$. Analyticity establishes the limits. $\square$

There is also an exact identity at every nonzero frequency:
$$
 b_e^{\mathsf T}R_C(\omega)e_r
 =-\frac{i\omega}{g_*}b_e^{\mathsf T}R_C(\omega)c,
 \qquad
 \frac{g_*^2Z_{rr,C}(\omega)}{\omega^2}
 =\sum_{e\in E}g_eT_e
       |b_e^{\mathsf T}R_C(\omega)c|^2.
 \tag{13.3}
$$
Indeed, apply $R_C$ to
$(G+i\omega C)\mathbf1=g_*e_r+i\omega c$, and use $b_e^{\mathsf T}\mathbf1=0$.

## 14. Constructive recovery on every connected graph

**Theorem 14.1 (universal sufficiency).** Suppose $h=n-p\ge1$. Choose any one hidden node as an untuned anchor and tune the other $h-1$ hidden capacitors. For every connected simple graph and every positive calibrated conductance assignment, all internal and grounding bath temperatures are uniquely recoverable. At most
$$
 N_{\rm conf}=\frac{h(h+1)}2
 \tag{14.1}
$$
capacitance configurations suffice. Three predetermined positive settings per tuner suffice, and the settings can lie in any prescribed nonempty open positive tuning intervals. All untuned capacitors keep their original values. The required data are exactly the coefficients in (13.1). If $p=n$, full-port DC data suffice.

*Proof.* Let $k=h-1$. Order hidden nodes with the tunable nodes first and the anchor last. Keep its capacitance $a>0$ fixed. Choose a positive hidden baseline
$x^0=(t,a)$, $t\in(0,\infty)^k$, and steps $\tau_i>0$ such that
$t_i,t_i+\tau_i,t_i+2\tau_i$ lie in the allowed interval. Use
$$
 \begin{gathered}
 x^0,\qquad
 x^0+\tau_i e_i,\qquad x^0+2\tau_i e_i
       \quad(1\le i\le k),\\
 x^0+\tau_i e_i+\tau_j e_j
       \quad(1\le i\lt j\le k).
 \end{gathered}
 \tag{14.2}
$$
Their number is $1+2k+\binom{k}{2}=h(h+1)/2$. Empty lists are allowed when $k=0$.

First recover $D=W_{OO}$. The measured capacitances $c_O$ are fixed. By (13.2),
$$
 b(x):=\ell(c)-Dc_O=W_{OH}x.
 \tag{14.3}
$$
Thus
$$
 W_{O,i}=\frac{b(x^0+\tau_i e_i)-b(x^0)}{\tau_i},
 \qquad
 W_{O,a}=\frac{b(x^0)-\sum_i t_iW_{O,i}}a.
 \tag{14.4}
$$
This also recovers $W_{HO}$ by symmetry. Subtract the known blocks from the curvature:
$$
 f(x)=q(c)-c_O^{\mathsf T}Dc_O
             -2c_O^{\mathsf T}W_{OH}x
      =x^{\mathsf T}W_{HH}x.
 \tag{14.5}
$$
Write
$$
 W_{HH}=\begin{pmatrix}A&v\\v^{\mathsf T}&w\end{pmatrix},
 \qquad
 f(t+u,a)=f_0+L^{\mathsf T}u+u^{\mathsf T}Au.
$$
Then
$$
 L=2At+2av,\qquad
 f_0=t^{\mathsf T}At+2av^{\mathsf T}t+a^2w.
 \tag{14.6}
$$
Denote the samples in (14.2) by $f_0,f_i,f_{ii},f_{ij}$. Quadratic finite differences give
$$
 \begin{aligned}
 A_{ii}&=\frac{f_{ii}-2f_i+f_0}{2\tau_i^2},\\
 A_{ij}&=\frac{f_{ij}-f_i-f_j+f_0}{2\tau_i\tau_j}
             &&(i\ne j),\\
 L_i&=\frac{f_i-f_0-\tau_i^2A_{ii}}{\tau_i},\\
 v&=\frac{L/2-At}{a},\qquad
 w=\frac{f_0-t^{\mathsf T}At-2av^{\mathsf T}t}{a^2}.
 \end{aligned}
 \tag{14.7}
$$
For $k=0$, the last identity is simply $w=f_0/a^2$. Hence all of $W$ is known, and (12.4) recovers the temperatures. If $h=0$, $Z(0)=G^{-1}QG^{-1}$ already gives the full matrix. Every step is valid for arbitrary positive hardware, including instances whose passive dynamics are not observable from $P$. $\square$

With unrestricted tuners, a convenient choice is $t_i=\tau_i=a$. Hidden settings are then $\{a,2a,3a\}$; choosing $a$ as the capacitance unit gives $\{1,2,3\}$. This normalization changes no untuned component. Small permissible tuning intervals lead to smaller $\tau_i$ and potentially worse conditioning.

**Corollary 14.2 (single-root configuration count).** With one measured root, $n-2$ hidden tuners and at most $D=n(n-1)/2$ configurations suffice. For a graph with $m$ internal edges, an appropriate subset of $m$ of these configurations suffices for the scalar-curvature protocol.

*Proof.* The full design matrix has entries
$$
 A_{s,e}(0)=g_e[b_e^{\mathsf T}G^{-1}c_s]^2.
 \tag{14.8}
$$
Theorem 14.1 makes its restriction to the $m$-dimensional independent-edge source space injective, so it has rank $m$. Select $m$ independent rows. For rational calibrated data this selection can be certified by exact elimination. Fewer than $m$ scalar curvature measurements cannot identify $m$ unknown positive temperatures: a nonzero signed kernel direction remains, and small perturbations about any positive baseline stay positive. $\square$

The last lower bound concerns one curvature scalar per configuration, with $T_*$ already known. It does not assert that $m$ complete frequency spectra are necessary.

## 15. A matching full-spectrum obstruction and the exact resource frontier

**Theorem 15.1 (fixed hidden-pair obstruction).** Suppose $u,v$ are adjacent true twins, neither is measured nor tuned, and $C_u,C_v$ stay fixed. Define
$$
 M=(e_u-e_v)(e_u-e_v)^{\mathsf T},\qquad
 2Q_\delta=GC^{-1}M+MC^{-1}G.
 \tag{15.1}
$$
Then $Q_\delta$ is a nonzero signed internal-edge noise matrix, independent of every other capacitance. The same corresponding signed temperature direction is invisible to the entire $P$-port stationary spectrum at every frequency and in every allowed configuration.

*Proof.* Both $C^{-1}M$ and $MC^{-1}$ depend only on $C_u,C_v$. Moreover $M\mathbf1=0$, $Me_r=0$, and
$$
 2Q_\delta\mathbf1
 =GC^{-1}M\mathbf1+MC^{-1}g_*e_r=0.
$$
The only potentially nonzero off-diagonal positions in (15.1) are inside $\{u,v\}$ or between these vertices and their common neighbors. They are actual edges by the twin hypothesis. Thus
$$
 Q_\delta=\sum_{e\in E}g_e\delta T_eb_eb_e^{\mathsf T},
 \qquad
 \delta T_{ij}=-(Q_\delta)_{ij}/g_{ij},\qquad
 \delta T_*=0.
 \tag{15.2}
$$
To prove nonzeroness, set $H_C=C^{-1/2}GC^{-1/2}\succ0$ and
$X=C^{-1/2}MC^{-1/2}\ne0$. If $Q_\delta=0$, then
$H_CX+XH_C=0$. In an orthonormal eigenbasis each entry obeys
$(\lambda_i+\lambda_j)X_{ij}=0$, contradicting $X\ne0$.

Finally, with $R_\pm=(G\pm i\omega C)^{-1}$, direct multiplication yields
$$
 2R_+Q_\delta R_-
 =C^{-1}MR_-+R_+MC^{-1}.
 \tag{15.3}
$$
The mixed frequency terms cancel. Because the pair is unmeasured,
$E_P^{\mathsf T}C^{-1}M=0$ and $MC^{-1}E_P=0$, so the measured matrix vanishes. Its temperature direction is the same in every configuration because $Q_\delta$ is unchanged. $\square$

**Theorem 15.2 (sharp universal sensor–tuner frontier).** Let $P\ni r$, $U\cap P=\varnothing$, $p=|P|$, and $k=|U|$. The condition
$$
 \boxed{p+k\ge n-1}
 \tag{15.4}
$$
guarantees temperature recovery for every connected simple $n$-node internal graph and every positive calibrated hardware assignment. No such guarantee over all graphs is possible when $p+k\le n-2$. For a complete internal graph and arbitrary positive hardware, the condition is both necessary and sufficient.

*Proof.* If (15.4) holds, at most one hidden vertex is untuned; Theorem 14.1 applies after ignoring excess tuners. If it fails, use the complete graph. There are two vertices neither measured nor tuned, and they are adjacent true twins. Theorem 15.1 gives one nonzero temperature direction invisible in every allowable experiment. Small positive and negative perturbations of a strictly positive baseline produce different physical temperature assignments with identical complete stationary Gaussian output laws.

Every exact stationary-spectrum query has the same answer for these assignments, so adaptive choice of configurations cannot distinguish them. The conclusion also holds for fresh independent stationary process repeats: conditional on any common history, the next selected experiment has the same law under both assignments. Switching transients and cross-configuration temporal correlations are excluded by the contract. $\square$

Equation (15.4) is a worst-case resource frontier across graph topologies. It is not a necessity theorem for every sparse graph; Sections 3–10 give useful graph-specific guarantees below it. The fixed-pair obstruction also applies to noncomplete graphs whenever the indicated unmeasured, untuned true twins exist.

## 16. Finite positive frequencies and certified error bounds

**Theorem 16.1 (finite-frequency implementation).** Fix the hardware, port set, and finitely many configurations from Theorem 14.1. There is $\omega_0>0$ such that, at any one common frequency $0\lt \omega\lt \omega_0$, the full port spectra of those configurations together with one root DC value identify all bath temperatures. The DC value can instead be obtained by exact interpolation from finitely many strictly positive frequencies.

*Proof.* Subtract the ground contribution using (12.2). Replace the limiting data in (13.1) by
$$
 \operatorname{Re}Z_{OO,C}(\omega),\qquad
 -\frac{g_*}{\omega}\operatorname{Im}Z_{rO,C}(\omega),
 \qquad
 \frac{g_*^2}{\omega^2}Z_{rr,C}(\omega).
 \tag{16.1}
$$
Their linear coefficients in the unknown internal temperatures extend analytically in $\omega^2$ to zero. Real spectral parts are even, imaginary parts odd, and the required root vanishing orders were established in Theorem 13.1. The limiting finite design matrix is injective by Theorem 14.1. Some $m\times m$ minor is nonzero at zero and remains nonzero on a sufficiently small positive interval. Inverting the exact finite-frequency design yields exact recovery; replacing it by its limiting matrix would be an approximation and is not asserted.

For the DC replacement, fix one configuration and put
$$
 d_C(\omega)=|\det(G+i\omega C)|^2.
$$
By the adjugate formula, $d_C(\omega)Y_{rr,C}(\omega)$ is a real even polynomial of degree at most $2(n-1)$ in $\omega$, hence degree at most $n-1$ in $z=\omega^2$. Its values at $n$ distinct positive $z$ determine its constant coefficient $N_0$. Equation (12.2) gives
$$
 T_*=\frac{g_*N_0}{(\det G)^2}.
 \tag{16.2}
$$
One of those baseline frequencies may be the common frequency in (16.1), and no extra capacitance configuration is required. $\square$

This rational-spectrum interpolation is a standard algebraic device. It introduces no claim of uniform conditioning in noisy data. With rational calibrated hardware, testing $\omega=1,1/2,1/3,\ldots$ using exact rational rank calculations must eventually certify a valid positive frequency; no optimal iteration count is claimed.

### 16.1 An explicit one-port frequency certificate

For a single measured root, let $s=1,\ldots,a$ index either the full set of $D=n(n-1)/2$ configurations or an $m$-row full-rank subset from Corollary 14.2. Define
$$
 A_{s,e}(\omega)=g_e|b_e^{\mathsf T}R_{C_s}(\omega)c_s|^2,
 \qquad \sigma_0=\sigma_{\min}(A(0))>0.
 \tag{16.3}
$$
Let $c_{\max}$ bound all entries of the selected capacitance matrices,
$C_{\rm norm}=\max_s\|c_s\|_2$, and $\lambda=\lambda_{\min}(G)>0$.

**Theorem 16.2 (finite-frequency perturbation and error).** Set
$$
 K=6c_{\max}^2C_{\rm norm}^2\lambda^{-4}
          \sqrt{a\sum_{e\in E}g_e^2}.
 \tag{16.4}
$$
Then
$$
 \|A(\omega)-A(0)\|_2\le K\omega^2.
 \tag{16.5}
$$
Consequently, if $0\lt \omega^2\le\sigma_0/(2K)$, then
$\sigma_{\min}(A(\omega))\ge\sigma_0/2$.
In the Euclidean bound below, $T,\widehat T\in\mathbb R^m$ denote the vectors of internal-edge temperatures, where $m=|E|$; the grounding bath is bounded separately. If normalized root spectral errors are at most $\delta_0$ at DC and
$\delta_\omega$ at the positive frequency in each configuration, exact-matrix least squares satisfies
$$
 |\widehat T_*-T_*|\le g_*\delta_0,\qquad
 \|\widehat T-T\|_2
 \le\frac{2\sqrt a\,g_*^2(\delta_\omega+\delta_0)}
          {\sigma_0\omega^2}.
 \tag{16.6}
$$

*Proof.* Put
$$
 D_s=G^{-1/2}C_sG^{-1/2},\quad
 u_e=G^{-1/2}b_e,\quad v_s=G^{-1/2}c_s.
$$
Then $b_e^{\mathsf T}R_{C_s}c_s=u_e^{\mathsf T}(I+i\omega D_s)^{-1}v_s$.
Writing $U=(I+\omega^2D_s^2)^{-1}$, its real and imaginary parts are
$u_e^{\mathsf T}Uv_s$ and $-\omega u_e^{\mathsf T}D_sUv_s$.
For $B=\|u_e\|_2\|v_s\|_2$,
$$
 \begin{aligned}
 |u_e^{\mathsf T}Uv_s-u_e^{\mathsf T}v_s|
     &\le\omega^2\|D_s\|_2^2B,\\
 |u_e^{\mathsf T}Uv_s|&\le B,\\
 |u_e^{\mathsf T}D_sUv_s|&\le\|D_s\|_2B.
 \end{aligned}
$$
The squared modulus therefore changes by at most
$3\omega^2\|D_s\|_2^2B^2$. Use
$$
 \|D_s\|_2\le c_{\max}/\lambda,\quad
 \|u_e\|_2^2\le2/\lambda,\quad
 \|v_s\|_2^2\le C_{\rm norm}^2/\lambda
$$
and take the Frobenius bound over matrix entries to obtain (16.5). Singular-value perturbation gives the stated lower bound.

Diagonalizing $C^{-1/2}GC^{-1/2}$ shows
$$
 |R_{rr,C}(\omega)|\le R_{rr,C}(0)=1/g_*,
$$
because its diagonal resolvent has positive spectral weights. The error in each adjusted datum
$$
 \frac{g_*^2}{\omega^2}
 \bigl[Y_{rr,C}(\omega)-g_*T_*|R_{rr,C}(\omega)|^2\bigr]
$$
is therefore at most $g_*^2(\delta_\omega+\delta_0)/\omega^2$. The Euclidean data error is at most $\sqrt a$ times that bound. Applying the pseudoinverse of $A(\omega)$ proves (16.6). $\square$

The estimate is for fixed, calibrated hardware and an explicitly certified design. It is not a finite-time spectral-estimation theorem. It retains the $\omega^{-2}$ noise amplification and makes no claim of hardware-uniform stability.

### 16.2 An explicit lower bound without a numerical rank assumption

For the normalized hidden-level design $\{1,2,3\}$ using all $D$ single-root configurations, put $d=n-1$, $V_0=V\setminus\{r\}$,
$K_{\rm Dir}=G_{V_0V_0}$, and $g_{\min}=\min_{e\in E}g_e$.
Define
$$
 L_d^2=4(d-1)^2+8(d-1)d^2+(2d^2-1)^2.
 \tag{16.7}
$$
Then
$$
 \sigma_0\ge
 \frac{g_{\min}}{\sqrt n\,\|K_{\rm Dir}\|_2^2L_d},
 \qquad L_d\le4d^2.
 \tag{16.8}
$$

*Proof.* If the scalar sample vector has sup norm at most $\delta$, (14.7) gives a tunable-block entry bound $2\delta$, an anchor cross-entry bound $2d\delta$, and an anchor diagonal bound $(2d^2-1)\delta$. For the last bound, the normalized reconstruction simplifies to
$$
 w=\frac{d(d+1)}2f_0
      -(d+1)\sum_i f_i+\sum_i f_{ii}+\sum_{i\lt j}f_{ij};
 \tag{16.9}
$$
its absolute coefficient sum is $2d^2-1$. Summing squared entry bounds gives
$$
 \|W_{V_0V_0}\|_F\le L_d\|q\|_\infty
                         \le L_d\|q\|_2.
 \tag{16.10}
$$
Let $J$ inject the coordinates of $V_0$. The grounded inverse identity is
$$
 G^{-1}=g_*^{-1}\mathbf1\mathbf1^{\mathsf T}
                       +J K_{\rm Dir}^{-1}J^{\mathsf T}.
$$
Because $Q\mathbf1=0$,
$$
 Q_{V_0V_0}
    =K_{\rm Dir}W_{V_0V_0}K_{\rm Dir}.
 \tag{16.11}
$$
For hidden-hidden edges, $g_eT_e=-Q_{ij}$; for a root-hidden edge,
$g_{ri}T_{ri}=(Q_{V_0V_0}\mathbf1)_i$. Therefore
$$
 \|T\|_2\le\frac{\sqrt n}{g_{\min}}\|Q_{V_0V_0}\|_F
 \le\frac{\sqrt n\|K_{\rm Dir}\|_2^2L_d}{g_{\min}}\|q\|_2.
$$
This holds for signed differences and proves (16.8). The elementary bound on $L_d$ follows from (16.7). $\square$

These constants are conservative. For other positive baselines and step sizes, the explicit coefficients in (14.7) yield the corresponding finite reconstruction norm; narrow tuning intervals can worsen it.

## 17. A dissipation consequence of the inaccessible-pair obstruction

The hidden-heat mechanism of Section 6 also applies to the fixed direction in Theorem 15.1. This gives an information limit for dissipation inference under the present intervention contract.

**Corollary 17.1 (unbounded compatible stationary entropy production).** Under the hypotheses of Theorem 15.1, there is a single family of positive bath-temperature assignments, independent of the chosen capacitance configuration, whose entire measured stationary spectrum in every permitted configuration is the same as that of uniform temperature one. For any one fixed permitted configuration, the physical reservoir entropy-production rates along this family run continuously and strictly increasingly through $[0,\infty)$ in the ideal classical model.

*Proof.* The nonzero direction $\delta T$ has $\delta T_*=0$. Choose its sign so $\delta_{\min}=\min_e\delta T_e\lt 0$, and set
$$
 T_e(t)=1+t\delta T_e,\qquad
 0\le t\lt t_{\max}=-1/\delta_{\min},\qquad T_*(t)=1.
 \tag{17.1}
$$
The temperatures remain positive, and Theorem 15.1 preserves the full output in every permitted configuration. Fix one configuration. Its physical entropy-production formula (6.5) has nonnegative exchange coefficients and a connected reservoir exchange graph. Each nonconstant pair contribution is a positive multiple of
$$
 \frac{t^2(\delta T_e-\delta T_f)^2}
      {(1+t\delta T_e)(1+t\delta T_f)}.
$$
Its derivative has strictly positive numerator proportional to
$t[2+t(\delta T_e+\delta T_f)]$ on $0\lt t\lt t_{\max}$, since the bracket is $T_e(t)+T_f(t)>0$. At least one pair is nonconstant because the grounding direction is zero and $\delta T\ne0$.

At $t\uparrow t_{\max}$, the baths attaining $\delta_{\min}$ approach zero, while the ground bath remains at one. Connectedness supplies an exchange edge from that set to its complement. Its coefficient is positive, its numerator tends to a positive limit, and its denominator tends to zero. Entropy production diverges. Continuity, strict monotonicity, and its value zero at $t=0$ prove the stated range. $\square$

The temperature family is common to all configurations; the entropy-production function need not be numerically identical across them. The divergence retains classical white noise as a bath approaches zero, exactly as in Section 6. It is not an experimental claim of unlimited dissipation, nor a statement about the work or entropy cost of changing capacitors. For complete graphs below (15.4), it shows why even the entire allowed family of stationary spectra cannot provide a finite upper bound on the stationary dissipation of a specified fixed configuration.

## 18. Conserved correlated noise and the role of edge independence

The sufficiency argument has a broader covariance interpretation. Covariance recovery from quadratic measurements is established, including structured and low-rank recovery with freely chosen random sketches [20]. Here the additional question is which measurements can be realized by the restricted positive-capacitance experiment family; no low-rank sampling or statistical-performance advantage over those methods is asserted. It uses symmetry and $Q\mathbf1=0$, but it does not use edge support or independence until the final conversion from $Q$ to individual temperatures.

**Corollary 18.1 (arbitrary conserved covariance).** Keep any fixed connected calibrated hardware $G$, the grounding bath, and the same stationary capacitance-intervention contract. Allow the internal current covariance to be any real symmetric matrix $Q\succeq0$ with $Q\mathbf1=0$. Then $p+k\ge n-1$ suffices to identify $Q$ and the grounding bath. It is also necessary for identifying every covariance that is strictly positive on $\mathbf1^\perp$, for each fixed $G$, rather than only in a worst case over graph topologies.

*Proof.* Sufficiency is exactly the block reconstruction of Theorems 13.1–14.1; it returns $Q=GWG$ without any edge-coordinate assumption. If two vertices $u,v$ are neither measured nor tuned, use $M=L_{uv}$ and define $Q_\delta$ by (15.1). The proof of Theorem 15.1 shows that this matrix is nonzero, symmetric, conservative, independent of the tunable capacitances, and spectrally invisible. The twin hypothesis was used only to enforce independent-edge support; it is unnecessary in the present covariance class.

Let
$$
 \Pi=I-\frac1n\mathbf1\mathbf1^{\mathsf T},\qquad
 Q_\pm=\Pi\pm\varepsilon Q_\delta,
 \qquad 0\lt \varepsilon\|Q_\delta\|_2\lt 1.
 \tag{18.1}
$$
Both matrices annihilate $\mathbf1$. On $\mathbf1^\perp$, the quadratic form of each is bounded below by
$(1-\varepsilon\|Q_\delta\|_2)\|x\|_2^2>0$.
Thus both are admissible and strictly positive on that subspace, but they give the same complete observations in every permitted configuration. $\square$

The covariance class can be represented using correlated currents on the existing edges of any connected graph. For example, let $B$ be the incidence matrix of a spanning tree, so its column space is $\mathbf1^\perp$, and let $B^+=(B^{\mathsf T}B)^{-1}B^{\mathsf T}$. Then
$$
 K=B^+Q(B^+)^{\mathsf T}\succeq0,\qquad BKB^{\mathsf T}=Q.
 \tag{18.2}
$$
This representation is a covariance identity; it does not assign independent resistor temperatures to correlated sources. Individual edge-source covariances need not be unique on a graph with cycles, and the local independent-bath entropy formula of Section 6 is not asserted for this larger model. The result shows why graph-specific savings below the universal frontier depend on source restrictions such as independent edge baths.

### 18.1 Scope and contribution boundaries

The results above isolate a precise distinction in the original local-bath inverse problem. Retuning capacitances only at already measured voltage nodes is an invertible transformation of existing full spectral data. Hidden capacitive intervention can instead remove every temperature ambiguity on arbitrary connected graphs. The exact worst-case boundary is that at most one vertex is neither measured nor tuned; complete graphs supply a fixed, physically realizable blind direction below that boundary for all positive hardware.

This statement concerns a calibrated graph with one grounding resistor, fixed independent classical baths, ideal noiseless capacitors, and stationary observations. It requires the cross-spectral imaginary parts in the multiport construction. The independent-temperature and entropy conclusions do not cover correlated baths. Corollary 18.1 separately covers their conserved aggregate covariance, without a temperature or entropy interpretation. None of the results covers unknown conductance or capacitance, temperature-dependent hardware, quantum noise, continuously switched transients, or cross-configuration temporal information. Graph-specific recovery with fewer resources remains possible and is not contradicted.

Resolvent identities, quadratic polarization, linear inversion, polynomial interpolation, and singular-value perturbation are established tools. The contribution is the sharp sensor–hidden-tuner resource law for all local edge-bath temperatures, together with its all-parameter physical obstruction and constructive recovery. As detailed in Section 1, this unknown-source contract differs from identification of an unknown dynamical network [3,5,14,18] and from estimation of effective boundary noise parameters [15,16,19]. The mere use of variable capacitance or multiple impedance settings is not an originality claim.

## References and literature access boundaries

[1] B. D. O. Anderson, *The inverse problem of stationary covariance generation*, Journal of Statistical Physics 1, 133–147 (1969). https://doi.org/10.1007/BF01007246. Metadata and abstract consulted; the original full text was not available for the present comparison.

[2] K. Glover and J. C. Willems, *Parametrizations of Linear Dynamical Systems: Canonical Forms and Identifiability*, IEEE Transactions on Automatic Control 19(6), 640–646 (1974). https://doi.org/10.1109/TAC.1974.1100711. Author text: https://homes.esat.kuleuven.be/~sistawww/smc/jwillems/Articles/JournalArticles/1974.1.pdf. Section IV and Lemma 2 inform the comparison; their global-minimality assumptions are not discarded.

[3] D. Hayden, Y. Yuan and J. Gonçalves, *Network Identifiability from Intrinsic Noise*, IEEE Transactions on Automatic Control 62(8), 3717–3728 (2017). https://doi.org/10.1109/TAC.2016.2640219. Author text: https://arxiv.org/pdf/1310.0375v2. The model and spectral-equivalence lemma inform the comparison.

[4] B. J. Odelson, M. R. Rajamani and J. B. Rawlings, *A new autocovariance least-squares method for estimating noise covariances*, Automatica 42(2), 303–308 (2006). https://doi.org/10.1016/j.automatica.2005.09.006. Author extended report, revised 2005: https://sites.engineering.ucsb.edu/~jbraw/jbrweb-archives/tech-reports/twmcc-2003-04.pdf, Sections 3–4. This report is not the final publisher-layout text.

[5] H. J. van Waarde, P. Tesi and M. K. Camlibel, *Necessary and Sufficient Topological Conditions for Identifiability of Dynamical Networks*, IEEE Transactions on Automatic Control 65(11), 4525–4537 (2020). https://doi.org/10.1109/TAC.2019.2957345. Author text: https://arxiv.org/pdf/1807.09141. Its unknown transfer modules and external excitation differ from the present source-inversion contract.

[6] N. Freitas, J.-C. Delvenne and M. Esposito, *Stochastic and Quantum Thermodynamics of Driven RLC Networks*, Physical Review X 10, 031005 (2020). https://doi.org/10.1103/PhysRevX.10.031005. Author text: https://arxiv.org/pdf/1906.11233. The classical covariance and heat-flow framework supplies the physical model; the quantum part is outside the present results.

[7] T. DeGiovanni, F. Guevara Vasquez and C. Mauck, *Imaging with Thermal Noise Induced Currents*, SIAM Journal on Imaging Sciences 17(2), 984–1006 (2024). https://doi.org/10.1137/23M1571630. The controlled-temperature inverse problem concerns unknown conductivity.

[8] M. Corbett, F. Guevara Vasquez, A. Royzman and G. Yang, *Discrete inverse problems with internal functionals*, arXiv:2407.13955v1 (2024). https://arxiv.org/html/2407.13955v1. Section 2 gives an independent edge-current covariance model and controlled-heating inverse results.

[9] [*Topology determines thermal observability in calibrated passive RC networks*](https://github.com/LUOLINGc325/EDGE-Public/blob/main/papers/rc-thermal-observability/paper.md) (2026). The one-port classification and earlier covariance and entropy mechanisms are prior work. All arguments needed for the results in this article are supplied here.

[10] G. J. Coram, B. D. O. Anderson and J. L. Wyatt, *Thermal noise behavior of a nonlinear bridge circuit*, ISCAS 2000. https://doi.org/10.1109/ISCAS.2000.858779. Only institutional metadata and abstracts were available for this comparison; no full-text exclusion of its contents is claimed.

[11] J. A. Rodríguez-Velázquez, C. García Gómez and G. A. Barragán-Ramírez, *Computing the local metric dimension of a graph from the local metric dimension of primary subgraphs*, International Journal of Computer Mathematics 92(4), 686–693 (2015). https://doi.org/10.1080/00207160.2014.918608. Author text: https://arxiv.org/pdf/1402.0177, especially Section 5 and Corollary 14. The block-graph combinatorial count is prior graph theory.

[12] A. Abiad and M. Moghaddas, *On the $Z_q$-forcing number: computational approach and exact values*, author manuscript (2025). https://arxiv.org/html/2509.03967v1. The comparison uses its Sections 3.2 and 4.2 and their actual forcing rules.

[13] H. Kong, *Noise covariance estimation via autocovariance least-squares with deadbeat filters*, Automatica 153, 111049 (2023). https://doi.org/10.1016/j.automatica.2023.111049. Only the publisher-visible abstract and introduction were available; no theorem-level exclusion of the unavailable full text is asserted.

[14] H. J. Dreef, M. C. F. Donkers and P. M. J. Van den Hof, *Identifiability of linear dynamic networks through switching modules*, IFAC-PapersOnLine 54(7), 37–42 (2021). https://doi.org/10.1016/j.ifacol.2021.08.331. Institutional full text: https://pure.tue.nl/ws/portalfiles/portal/190229634/1_s2.0_S2405896321011058_main.pdf. The comparison uses the all-node measurement setting, known switching modules, and Theorem 13.

[15] D. Gu, D. K. Walker and J. P. Randa, *Noise-Parameter Measurements with a Reflection Type Phase Shifter*, Microwave and Optical Technology Letters 52(11), 2600–2603 (2010). https://doi.org/10.1002/mop.25532. NIST full text: https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=904104. Its variable reactive source-pull settings estimate effective terminal noise parameters.

[16] R. Akmal, J. C. F. Zandboer, D. Prinsloo, E. Meyer and U. Johannsen, *4-Term Noise Parameter Extraction Method and Its Uncertainty for Wideband Low-Frequency Receivers*, IEEE Microwave and Wireless Technology Letters 35(12), 2045–2048 (2025). https://doi.org/10.1109/LMWT.2025.3597028. Accepted author text: https://pure.tue.nl/ws/portalfiles/portal/365221273/Noise_Parameter_Characterization_Final_Author_Version.pdf. The four-setting scalar-power inversion is prior work.

[17] N. E. Flowers-Jacobs et al., *The NIST Johnson Noise Thermometry System for the Determination of the Boltzmann Constant*, Journal of Research of NIST 122, Article 46 (2017). https://doi.org/10.6028/jres.122.046. NIST full text: https://nvlpubs.nist.gov/nistpubs/jres/122/jres.122.046.pdf. Sections 4.1 and 5.6 describe capacitance tuning and relevant losses; no criticism of its measured thermometry performance is implied.

[18] X. Cheng, S. Shi, I. Lestas and P. M. J. Van den Hof, *Identifiability in Dynamic Acyclic Networks With Partial Excitation and Measurement*, IEEE Transactions on Automatic Control 70(4), 2305–2320 (2025). https://doi.org/10.1109/TAC.2024.3476989. Author text: https://arxiv.org/pdf/2201.07548. Its unknown acyclic modules and sensor/excitation allocation provide a different resource-design contract.

[19] J. P. Randa, *Multiport Noise Characterization and Differential Amplifiers*, 55th ARFTG Conference, 106–115 (2000). NIST full text: https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=24909. Effective terminal noise matrices and their measurement precede the present internal-source inverse problem.

[20] Y. Chen, Y. Chi and A. J. Goldsmith, *Exact and Stable Covariance Estimation From Quadratic Sampling via Convex Programming*, IEEE Transactions on Information Theory 61(7), 4034–4059 (2015). https://doi.org/10.1109/TIT.2015.2429594. Author-hosted published text: https://yuxinchen2020.github.io/publications/CovEst.pdf. The comparison uses the quadratic observation model and its random-sampling low-rank recovery theorem, not an independently checked reproduction of its full appendix or numerical study.

The comparisons use the specified author or institutional versions where stated. They are not an exhaustive review of all microwave noise literature and do not establish global priority. Results in this manuscript do not depend on the uninspected proofs in [1], [10], or [13].
