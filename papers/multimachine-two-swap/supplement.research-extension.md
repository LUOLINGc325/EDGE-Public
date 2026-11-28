# Superpolynomial improving paths for two-swap makespan scheduling

## Abstract

Consider identical-machine makespan scheduling with positive processing times. An improving two-swap changes at most two job assignments between two machines and strictly decreases the lexicographic pair consisting of the makespan and the number of machines attaining it. We construct explicit positive-integer instances with
\[
n_r=(3r+2)2^r,\qquad m_r=2^{r+1},\qquad T_r\ge 2^{r(r+2)},
\]
and an improving path of length \(T_r\). Every state has a unique critical machine, every step strictly decreases the makespan, and every move is either a single-job move or a one-for-one exchange. Each processing time has at most \(r^2+4r+2\) binary digits. Thus there is no polynomial bound in the numbers of jobs and machines, or in the binary input length, on all improving two-swap paths. The construction combines a two-copy relay that makes every step change the critical machine with a shared sorting-pool amplification. Both transformations preserve the original scheduling model and have polynomial-size descriptions; the long path is specified recursively rather than supplied as part of the input.

We also give a polynomial-magnitude integer construction attaining a quartic path on two machines, matching the published \(O(n^4)\) upper bound. A persistent critical job yields a different boundary: the sharp worst-case order is cubic for each fixed machine count \(m\ge2\) and quartic when the machine count may grow. Finally, for paths that keep at most two jobs on a machine we give a uniform quadratic bound; when every machine holds exactly two jobs, the exact extremum is \(m(m-1)\). The prior fixed-machine and persistent-job upper bounds are retained with complete proofs. These are statements about worst-case improving paths, not lower bounds for every pivot rule or the complexity of computing one local optimum.

## 1. Problem and contributions

There are \(n\ge1\) labeled jobs with processing times \(p_j>0\), and \(m\ge1\) identical machines. A schedule \(\sigma\) assigns each job to one machine. Write
\[
L_i(\sigma)=\sum_{\sigma(j)=i}p_j,\quad
C(\sigma)=\max_i L_i(\sigma),\quad
c(\sigma)=|\{i:L_i(\sigma)=C(\sigma)\}|.
\]
A two-swap changes the assignments of at most two jobs between two distinct machines. Its allowed forms are a single-job move, two jobs moving together in the same direction, and a one-for-one exchange. It is improving exactly when \((C,c)\) decreases strictly in lexicographic order. No receiving-machine rule, pivot rule, distinct-duration assumption, or lower bound on numerical gaps is imposed.

Rohwedder, Safari and Vredeveld [RSV25a, Theorem 1.4] prove an \(O(n^4)\) bound for all improving two-swap paths on two machines. Their Section 5 leaves the existence of a polynomial bound for more machines open. Their exponential lower bound uses at least three moved jobs and therefore does not resolve the two-swap question. The main result below answers the general-machine question negatively. It does so within the smaller neighborhood consisting only of single-job moves and one-for-one exchanges.

**Theorem 1 (superpolynomial paths).** For each integer \(r\ge0\), there is an explicit instance with \(n_r=(3r+2)2^r\) positive-integer jobs and \(m_r=2^{r+1}\) machines, an initial schedule, and a finite legal improving two-swap path of length \(T_r\ge2^{r(r+2)}\). Every state has exactly one critical machine and every step strictly decreases the makespan. Every processing time has at most \(r^2+4r+2\) bits. The instance and initial schedule can be generated without expanding the path, in time polynomial in their binary output length.

In particular \(m_r=\Theta(n_r/\log n_r)\), and
\[
T_r=n_r^{\Omega(\log n_r)}.
\]
This contradicts any proposed single polynomial bound on all improving paths in \((n,m)\). The same conclusion holds if the polynomial is allowed to depend on the binary input length. It does not assert an exponential \(2^{\Omega(n)}\) lower bound, PLS-hardness, or slow convergence of every choice rule.

**Theorem 2 (sharp two-machine order).** For positive odd integers \(N,L\) and any \(h\ge1\), an explicit positive-integer instance with \(N+L+2h+1\) jobs on two machines has a one-for-one-swap path of exactly \((NL+1)h^2+NL\) steps, each decreasing the makespan by one. For \(N=L=h\) odd this gives \(n=4h+1\) and \(h^4+2h^2\) steps. Together with [RSV25a], the worst-case two-machine order is \(\Theta(n^4)\).

The later sections establish sharp cubic and quartic orders for persistent-critical-job paths and an exact quadratic extremum at occupancy two. The general-machine counterexample does not satisfy a persistent-critical-job assumption; its alternating copies deliberately change the critical identity. Hence it is compatible with the quartic upper bound for that restricted class and with polynomial upper bounds for every fixed machine count.

For asymptotic extremal functions, we take the supremum over instances with **at most** \(n\) jobs; fixed-machine statements allow empty extra machines. The exact constructions state their actual job counts. For readers using exactly \(n\) jobs, a padding lemma below gives the same stated cubic and quartic orders.

### 1.1. Relation to the strongest relevant prior mechanisms

The elementary rank argument that bounds a fixed sorting block is prior combinatorial reasoning. It already appears in the fixed-critical-machine analysis of [RSV25a] and, for same-sign linear subset objectives, in [GHKM26, Remark 4.2]. Our superpolynomial conclusion does not follow by repeatedly declaring the rank potential to restart. The two transformations below explicitly realize every restart by legal moves in one finite scheduling instance, with a single sorting pool, controlled job growth, and controlled integer bit length.

Ackermann, Röglin and Vöcking [ARV08] give polynomial bounds on all best-response paths in matroid congestion games and exponential paths outside the relevant structural class. Their use of integer ranks to remove dependence on delay magnitudes is prior work. Their model has unweighted players, resource-dependent delays and individual best responses. A global makespan-improving exchange of two positive-weight jobs is not one of those moves. The comparison is at the level of structural convergence boundaries, not a claim that their theorem solves the present scheduling model. Here the negative general-machine result is combined with exact low-dimensional and restricted-structure bounds in the same original scheduling neighborhood.

The smoothed bound of [RSV25b] is consistent with our deterministic counterexample. Its deterministic intermediate estimate depends on the smallest positive transfer size after normalization, and its expected bound assumes independently perturbed processing times. We do not impose that distributional model. Our integer bit bound does not imply that processing-time magnitudes are polynomial in \(n\) for the recursive family.

### 1.2. Long personal best-response paths do not directly give the present result

Long paths on identical machines already occur in selfish load balancing. Even-Dar, Kesselman and Mansour [EDKM07, Theorem 5.5 and Appendix B] give a layered lower-bound construction for a minimum-weight-job best-response policy. Feldmann et al. [FGLMR03, Theorem 2] likewise obtain superpolynomially many personal greedy best responses from polynomial-bit inputs. These moves decrease an individual job's cost, without requiring a strict decrease of the global makespan. Brunsch, Etscheid and Röglin [BER16, Section 2] explicitly distinguish these dynamics from critical-donor jump local search. Their Makespan and SJF coordination mechanisms also have different cost functions.

The distinction is substantive here. In the initialization of [EDKM07, Appendix B], class \(i\) is on machine \(M_{i+1}\), and a higher-class job outweighs all lower-class jobs together. With at least three machines and at least two jobs per class, the first minimum-weight move sends a first-class job from \(M_2\) to empty \(M_1\), leaving the unique global maximum on \(M_m\) unchanged. This is our deduction from their explicit construction: that step does not improve the objective used here. Their specified path therefore cannot be used unchanged as our counterexample. The present proof must establish superpolynomial length while maintaining strict global makespan decrease, a unique critical machine, and a short binary input description at every recursive level.

## 2. Local semantics and a reusable sorting block

**Lemma 3 (orientation of an improving step).** Suppose an improving step changes loads only on machines \(a,b\), with positive net transfer \(\delta\) from \(a\) to \(b\). Then
\[
L_a=C,\qquad 0<\delta< L_a-L_b.
\tag{2.1}
\]

**Proof.** Since the new maximum is no larger than \(C\), the receiving load satisfies \(L_b+\delta\le C\), so \(L_b< C\). If also \(L_a< C\), every old critical machine remains unchanged and the critical count cannot fall. Thus \(L_a=C\). Equality \(\delta=L_a-L_b\) would only exchange which of the two machines has load \(C\), preserving both objective coordinates, and is impossible. This proves (2.1). Conversely, (2.1) makes both changed loads strictly smaller than \(C\); hence it is sufficient for global improvement as well. An equal-duration exchange changes no load and cannot improve. Every other allowed move has an orientation with positive net transfer. ∎

In particular no improving step empties its net sender: its new load is \(C-\delta>L_b\ge0\). Thus a nonempty machine never becomes empty, and at most \(n\) machines are ever nonempty on a path.

**Lemma 4 (sorting block).** Let \(2h\) distinct labeled jobs have durations \(1,\ldots,2h\). Suppose a designated machine contains exactly the upper half \(h+1,\ldots,2h\), and a second machine contains the lower half. Repeatedly exchange a job \(q\) on the designated machine with \(q-1\) on the other whenever possible. This transforms the designated subset into \(\{1,\ldots,h\}\) in exactly \(h^2\) exchanges, each decreasing its load by one. If a separate argument guarantees that the designated machine remains uniquely critical, all these exchanges are globally improving.

**Proof.** The designated subset always has cardinality \(h\). If it is not the lower half, it has an element \(q\ge2\) whose predecessor is outside: otherwise the subset would be downward closed and equal the lower half. The sum of its indices decreases by one per exchange, and the difference between the upper-half and lower-half sums is \(h^2\). The process therefore performs exactly \(h^2\) exchanges and terminates at the lower half. No job is duplicated, and no other job on these two machines moves. ∎

## 3. A two-copy relay

For this and the next section, a *strict integer path* means a finite improving path with positive-integer processing times, unique critical machine at every state, and a strict makespan decrease at every step. Let its length be \(T\ge1\), its state makespans be \(C_0,\ldots,C_T\), and its critical machines be \(v_0,\ldots,v_T\). Integrality gives \(C_t-C_{t+1}\ge1\).

**Lemma 5 (relay).** A strict integer path with \(n\) jobs, \(m\) machines and \(T\) steps yields a strict integer path with \(2n+m\) jobs, \(2m\) machines and \(2T\) steps such that the critical machine changes at every step. If the original path uses only single moves and one-for-one exchanges, so does the new path. Its maximum processing time is at most twice the original maximum.

**Proof.** Make disjoint copies \(A\) and \(B\) of the entire instance and initial assignment; multiply every original duration by two. Add one job of duration one to **each** machine of copy \(A\), including initially empty machines. These bias jobs are left unmoved along the specified path; they are ordinary movable jobs in the original neighborhood, and no model restriction forbids moving them on other paths. The same unit offset is added to every load inside \(A\), so it does not change that copy's internal critical identity.

At a synchronized state corresponding to original state \(t\), the maxima of the two copies are \(2C_t+1\) and \(2C_t\). Thus the global critical machine is the unique machine \(A(v_t)\). Execute original step \(t\) in \(A\) only. Its new maximum satisfies
\[
2C_{t+1}+1\le2C_t-1<2C_t,
\]
so the unique global critical machine becomes \(B(v_t)\) and the global makespan strictly decreases. Now execute the same original step in \(B\). The maxima are \(2C_{t+1}+1\) and \(2C_{t+1}\), so the global critical machine becomes \(A(v_{t+1})\), again with strict makespan decrease because \(2C_{t+1}+1<2C_t\).

Each copied move affects exactly the same one or two jobs between the corresponding two machines; no bias job moves. Critical machines change between disjoint copies even when \(v_t=v_{t+1}\). Repeating the two-step update for each original step proves the claims. ∎

The copied subproblems are not simultaneously updated. The intermediate, unsynchronized state is an essential legal state in the new path; the displayed inequalities prove its global improvement directly.

## 4. Shared-pool amplification

**Lemma 6 (amplification).** Let a strict integer path have \(T\ge1\) steps and change its critical machine at every step. For any integer \(h\ge1\), there is a strict integer path on the same machines with \(2h\) additional jobs and length
\[
(T+1)h^2+T+hR,\qquad
R=|\{0\le t\le T-2:v_t\ne v_{t+2}\}|.
\tag{4.1}
\]
It changes its critical machine exactly \(T\) times, and its last step does not change it. The new jobs have durations \(1,\ldots,2h\); every old duration is multiplied by
\[
Q=h(2h+1)+1.
\tag{4.2}
\]
The move types used by the original path are retained, with only single moves and one-for-one exchanges added.

**Proof: separation of the old loads.** Call the original jobs the core jobs, and the \(2h\) added jobs the sorting pool. The total pool weight is
\[
S=1+\cdots+2h=h(2h+1)=Q-1.
\]
At any fixed original state the gap between its unique critical load and every other load is at least one. After multiplication by \(Q\), an arbitrary placement of the entire pool cannot change the critical machine: the gap remains at least \(Q-S=1\). Thus, while the core state is fixed, every move that removes a positive net amount from that critical machine strictly lowers the actual makespan. Also an original core step decreases the old makespan by at least one; after scaling, the decrease is at least \(Q\). Its actual makespan decrease, even accounting for a change of the pool weight on the new critical machine, is at least \(Q-S=1\). These two facts hold for every pool placement, not just the intended one.

**Proof: one pool and legal routing.** Initially put the upper half of the pool on \(v_0\) and the lower half on \(v_1\). These machines differ. Before core step \(t\), maintain the invariant that the upper half is on \(v_t\), the lower half is on \(v_{t+1}\), and no pool job is elsewhere. Apply Lemma 4 between these two machines; it gives \(h^2\) legal exchanges. The lower half is now on the current critical machine \(v_t\), and the upper half on \(v_{t+1}\).

If \(t\le T-2\) and \(v_{t+2}\ne v_t\), move the lower-half jobs one at a time from \(v_t\) to \(v_{t+2}\). The target is different from \(v_{t+1}\), since the next core step also changes the critical machine; hence the target currently contains no pool job. All \(h\) moves remove a positive job from the unique critical machine. The preceding separation argument guarantees strict makespan decrease after each move. If \(v_{t+2}=v_t\), leave the lower half where it is. For the final core step, likewise leave the lower half on its current machine \(v_{T-1}\).

Execute original core step \(t\), with no pool job included in that move. It is globally improving by the separation argument. Its new unique critical machine is \(v_{t+1}\), where the upper half already resides. The pool placement is therefore exactly the invariant for the next core step. Each individual routing move, sorting exchange, and original core move affects at most two jobs on two machines; no simultaneous three-machine or three-job operation has been used.

After the last core step, apply one final sorting block between \(v_T\) and \(v_{T-1}\). It is legal by the same separation argument. There are \(T+1\) sorting blocks, \(T\) core moves and \(hR\) routing moves, proving (4.1). The critical identity changes only at the core moves, hence exactly \(T\) times. Since \(h^2\ge1\), the final block supplies a final nonchanging step. ∎

The routing target uses one-step lookahead in the prescribed finite path. Such lookahead is allowed in an existence construction for a bad improving path; it is not a claim about an online algorithm. The construction supplies a recursive streaming generator for the resulting sequence.

## 5. Recursive family and size bounds

Start with two jobs of durations \(2,1\) on machine 0 and an empty machine 1. Move the duration-one job to machine 1. This is a strict integer path \(P_0\) of length \(T_0=1\), with no critical change; its makespan falls from three to two.

Given \(P_r\), first apply the relay of Lemma 5. Then apply Lemma 6 with
\[
h_r=m_r.
\]
Denote the resulting path by \(P_{r+1}\). Every step remains a single move or a one-for-one exchange, because that is true of the seed and of both transformations. Unique critical status and strict integer makespan decrease follow inductively from the lemmas.

### 5.1. Jobs, machines and path length

The exact recurrences for the instance sizes are
\[
n_{r+1}=2n_r+3m_r,\qquad m_{r+1}=2m_r,
\quad n_0=m_0=2.
\]
Hence
\[
m_r=2^{r+1},\qquad n_r=(3r+2)2^r.
\tag{5.1}
\]
The relay supplies \(2T_r\) core steps, and the amplification contributes at least \(h_r^2\) sorting steps per core step. Consequently
\[
T_{r+1}\ge2m_r^2T_r=2^{2r+3}T_r,
\quad T_r\ge2^{r(r+2)}.
\tag{5.2}
\]

For an exact length recurrence, let \(F_r\) be the number of critical changes on \(P_r\). Its last step is nonchanging, both for the seed and by Lemma 6 afterwards. The relay critical sequence is
\[
A(v_0),B(v_0),A(v_1),B(v_1),\ldots,A(v_{T_r}).
\]
Each critical change in the original path contributes two nonreturning triples in this sequence, except that a change at the final original step would contribute only one; that last case is excluded here. Thus \(R=2F_r\) in Lemma 6. We obtain
\[
T_{r+1}=(2T_r+1)m_r^2+2T_r+2m_rF_r,
\qquad F_{r+1}=2T_r,
\quad(T_0,F_0)=(1,0).
\tag{5.3}
\]
In particular the first four pairs are \((1,0),(14,2),(508,28),(66552,1016)\). The lower bound (5.2), rather than a finite recurrence evaluation, establishes superpolynomial growth.

### 5.2. Positive integers with a short description

Let \(W_r\) be the largest duration. The relay doubles old durations and adds unit biases; amplification multiplies the relay durations by \(Q_r=m_r(2m_r+1)+1\) and adds durations at most \(2m_r\). Since \(W_r\ge1\) and \(Q_r\ge2m_r\),
\[
W_{r+1}\le2Q_rW_r,
\qquad 2Q_r<2^{2r+5}.
\]
With \(W_0=2\), this gives \(W_r\le2^{r^2+4r+1}\). The bit length is therefore at most \(r^2+4r+2\), including the seed boundary. The total binary description of the durations and assignment is \(O(n_r(r+1)^2)\).

The instance constructor duplicates the previous duration and assignment lists, adds the \(m_r\) fixed unit biases to the first relay copy, scales by \(Q_r\), and adds the sorting pool. Its initial upper half is on machine 0 and its lower half on the copy of machine 0 in relay block \(B\). This does not require expanding any path: the initial critical machine is 0 inductively, and the first relay step always changes it to that \(B\) machine. The total number of list entries built across all recursion levels is \(O(n_r)\), and all arithmetic has \(O((r+1)^2)\)-bit operands. The instance and initial assignment are therefore constructed in polynomial time in their binary output length. The path itself is specified by the two lemmas; a streaming implementation maintains only the current state and a one-step lookahead at each recursion level.

### 5.3. Excluding a polynomial bound

Equation (5.1) gives \(\log_2 n_r=r+O(\log(r+1))\), while (5.2) gives \(\log_2T_r\ge r^2+2r\). For every fixed polynomial in \(n_r,m_r\), its logarithm is \(O(r)\); for every fixed polynomial in the binary input length, its logarithm is also \(O(r)\). Both are eventually smaller than \(r^2+2r\). This proves Theorem 1.

A path need not finish at a local optimum to refute a bound on all improving trajectories. If a convergence formulation requires a maximal path, extend the constructed path by arbitrary improving moves until none remains. There are only \(m_r^{n_r}\) schedules, and the objective strictly decreases along every move, so this extension is finite and cannot shorten the constructed prefix. The theorem therefore also gives superpolynomial worst-case convergence to a local optimum under adversarial improving choices.

## 6. Scope of the answer and additional sharp boundaries

The original alternative asks for a polynomial bound uniform in both jobs and machines, or for a superpolynomial family under the same global objective. Theorem 1 supplies the latter. It is not necessary to disprove the already established fixed-machine upper bounds, and indeed our machine count grows with \(r\). Our construction permits a long bad path; it does not preclude an efficient pivot rule, a short improving path from the same start, or good average and smoothed behavior.

The remaining sections give complete proofs of the sharper positive and negative results for two machines, persistent critical jobs, occupancy two, and fixed machine count. They serve both to locate the counterexample structurally and to preserve the previously correct scope-specific conclusions.

### Padding for the polynomial-degree families

**Lemma 7 (padding a strict path).** Let a finite positive-integer instance have a path with unique critical machine and an integer makespan drop at least one at every step. To add \(q\ge0\) extra jobs, multiply every old duration by \(q+1\), put \(q\) new unit jobs on one fixed machine, and never move them. The scaled gap from the old critical machine to every other machine is at least \(q+1\); the added load is at most \(q\), so every old critical identity persists. Every old makespan decrease is at least \(q+1\), while the added contribution to the maximum can change by at most \(q\); hence all old steps remain strictly improving. ∎

The strict cubic and quartic constructions below occur at job counts separated by a bounded constant (four, or eight when an odd parameter is imposed). Applying Lemma 7 to the last such count at most \(n\) proves the claimed orders also for exactly \(n\) sufficiently large jobs. For the occupancy-two exact extremum we use its stated even count \(n=2m\) and do not invoke padding that would violate the occupancy restriction. The recursive superpolynomial result already refutes a uniform polynomial on its explicitly stated infinite sequence and needs no padding.

## 7. Sharp quartic lower bound on two machines

### 7.1. Exact theorem

Let N,L be positive odd integers and let h be a positive integer. Put

\[
A=h^2,\quad d=A+1,\quad b=2d,\quad E=NL,\quad D=bNL.
\]

Use two machines and the following N+L+2h+1 labeled jobs:

* high jobs H_i of duration D+b(N-i), for 0<=i< N;
* low jobs V_j of duration b(1+Nj), for 0<=j< L;
* one fixed bias job Z of duration dNL;
* sorting jobs Q_q of duration q, for 1<=q<=2h.

Initially machine 0 contains H_i for even i, V_j for odd j, Z, and Q_q for
h+1<=q<=2h. Machine 1 contains all other jobs. The bias job is never moved.
There is a legal improving path of exactly

\[
T=(NL+1)h^2+NL
\]

two-swaps from this assignment. No move transfers more than two jobs, every
move is a one-for-one exchange, and all processing times are positive integers.
In particular, taking N=L=h with h odd gives n=4h+1 and T=h^4+2h^2.
Together with the prior upper bound [RSV25a], this proves the sharp order asserted in Theorem 2.

### 7.2. Sorting block

At the start of each sorting block the current critical machine holds exactly
the h sorting jobs with labels h+1,...,2h. If it contains Q_q while the other
machine contains Q_{q-1}, exchange these two jobs. The critical machine loses
one unit of load and its counterpart gains one. Repeat until the critical
machine holds Q_1,...,Q_h. If there were no such adjacent inversion before this
terminal set, the h-element index set would be downward closed, a contradiction.
The sum of active indices starts at h(3h+1)/2 and ends at h(h+1)/2, so this block
has exactly A=h^2 exchanges. Its legality follows from the load-gap computation
below, which keeps the same machine strictly critical throughout the block.

### 7.3. Macro exchanges and availability

For j=0,...,L-1 and, within each j, i=0,...,N-1, perform a sorting block and then
exchange H_i from the critical machine with V_j from the other machine. These
are E=NL macro exchanges. Finish with one additional sorting block.

Each macro exchange reverses the identity of the critical machine, as proved
below. Because H_i is moved along with that reversal, the selected H_i remains
on the critical machine. Every unselected high job reverses its critical-side
membership. For a complete stage of N exchanges, with N odd, the high-job
critical-side pattern is restored: the even-indexed high jobs are on the
critical side before each new stage. More explicitly, before its selection at
index i a not-yet-selected high job has changed side i times. Its initial
critical-side indicator is true exactly when i is even; hence H_i is available.
After being selected, H_i stays critical at that exchange and changes side
N-1-i further times. Since N is odd, its terminal indicator is again true
exactly when i is even.

The selected V_j moves onto the old critical machine, so it remains on the
noncritical side after the reversal. Therefore it is available for every macro
exchange within its stage. Before stage j, an unselected V_j has undergone jN
reversals. Because N is odd and V_j starts on the noncritical side exactly for
even j, V_j is noncritical when its stage starts. Sorting jobs are unaffected
by the macro swap: before it they occupy the low half on the critical machine;
after the reversal the new critical machine holds their high half. The next
sorting block is consequently available with the same labels, without copies.

### 7.4. Exact load gaps and strict improvement

Index the macro exchanges by e=jN+i, beginning with e=0. Its net load transfer is

\[
\delta_e=p(H_i)-p(V_j)=D+b(N-1-e).
\]

Thus delta_{e+1}=delta_e-b and delta_{E-1}=bN>=2(A+1).
The alternating sum of high-job durations on machine 0 minus machine 1 is
D+b(N+1)/2. The corresponding low-job difference is
-b[1+N(L-1)/2]. The sorting-job difference is A, and Z contributes dNL=bNL/2.
Adding gives the initial signed load gap

\[
\Delta_{\mathrm{start}}
=D+b(N-1)+1+2A=\delta_0+1+2A>0.
\]

Inductively, immediately before the sorting block associated with e the positive
gap between the critical and noncritical machines is delta_e+1+2A. During the
block every exchange reduces this gap by exactly two. It ends with
Delta_e=delta_e+1>1, so no sorting exchange changes the critical machine, and
each strictly lowers the makespan by one.

The macro exchange transfers delta_e from the critical machine to the other.
Since 0< delta_e< Delta_e and delta_e>1, both new loads are below the old makespan
and the recipient becomes uniquely critical. Its new load is exactly the old
makespan minus one; the new positive gap is delta_e-1. If e< E-1, then

\[
\delta_e-1=\delta_{e+1}+1+2A,
\]

which establishes the induction. After the last macro exchange, the gap is
bN-1. The final sorting block lowers it by 2A, leaving
2(A+1)(N-1)+1>=1. It is therefore legal as well.

This proves all move availability, unique-critical status, and strict decrease
claims. Counting E macro exchanges and E+1 sorting blocks proves the theorem.


## 8. Persistent critical job: a polynomial upper bound

### 8.1. Problem and theorem

Assign $n\ge1$ labeled jobs with positive real processing times to $m\ge1$ identical machines. A two-swap changes the assignments of at most two jobs between two machines. It includes a one-job move, two jobs moving in the same direction, and a one-for-one exchange. The objective is the lexicographic pair consisting of the maximum machine load and the number of machines that achieve it. A path is improving when this pair decreases strictly at every step. We study all such paths under the condition that one particular job $a$ belongs to the unique maximum-load machine in every state of the path, including its endpoints. The job is persistent, even though its machine can change.

**Theorem 8 (persistent critical job).** Let $u$ be the number of distinct processing times among the jobs other than $a$. Every improving path of length $\ell$ with the stated persistence property satisfies
$$
\ell+1\le
\big[1+(2u+1)\min\{m-1,n-1+u\}\big]\big[1+u(n-1)\big].
\tag{8.1}
$$
In particular, $\ell=O(n^4)$, uniformly in the number of machines and for arbitrary real durations with ties. For each fixed $m$, this gives $\ell=O_m(n^3)$ on the same path class. The sufficient instance condition
$$
p_a>\sum_{j\ne a}p_j
\tag{8.2}
$$
guarantees persistence from every initial state on every improving path.

The universal guarantee in (8.2) leaves all durations of the other jobs unrestricted. The path condition can hold in the absence of (8.2). For example, with job durations $4,6,3$, the 4-job shares a machine initially with the 6-job. Swapping the 6-job with the 3-job on a second machine lowers the makespan from 10 to 7 and preserves the 4-job on the unique critical machine.

### 8.2. A migration comparison on each revisited machine

Let $C_t$ be the total processing time of jobs other than $a$ on its machine in state $t$. Since the maximum load is $p_a+C_t$ and exactly one machine achieves it, $C_t$ decreases strictly. In each step the current critical machine must participate and lose load. Otherwise its old load is still present or increases, which contradicts strict makespan improvement. Thus the only net sender at a step is the machine holding $a$ just before that step. In particular, the load on any other machine can only stay the same or increase in that step.

An event is an improving step in which $a$ changes machines. For event $e$, denote the former and new machines by $A_e,B_e$ and the companion loads before and after by $C_e^-,C_e^+$. Its signed processing time $s_e$ is defined as follows.

| Event action | $s_e$ |
| --- | --- |
| $a$ moves alone | $0$ |
| $a$ exchanges with a job $y$ at $B_e$ | $+p_y$ |
| $a$ and a job $y$ on $A_e$ move together to $B_e$ | $-p_y$ |

Just after event $e$, the load on $A_e$ is $C_e^-+s_e$. Just after any event $f$, the companion load on $B_f$ is its load before $f$ minus $s_f$. These are equalities of actual loads, with no assumption on the sign of $s_e$.

Suppose the machine $A_e$ becomes critical next at event $f$, so $A_e=B_f$ and $a$ does not visit this machine in between. Its load is nondecreasing between the two events, by the net-sender observation. This gives
$$
C_f^+\ge C_e^-+s_e-s_f.
$$
The companion loads strictly decrease along the entire path, so $C_f^+< C_e^-$. Hence
$$
s_f>s_e.
\tag{8.3}
$$
This conclusion holds even if the inactive machine received jobs during the interval.

### 8.3. Counting migration events independently of empty machines

Make a directed graph on the events. Link $e$ to $f$ if $f$ is the next arrival of $a$ on $A_e$ after its departure in $e$. Each event has at most one successor and at most one predecessor. For a given arrival, the predecessor can only be the last departure of $a$ from that arrival machine. Edges go forward in time, so the event graph is a disjoint union of directed paths, including singleton paths. Along each path (8.3) forces strictly increasing values in the set $\{0\}\cup\{\pm p_j:j\ne a\}$. Consequently each directed path has at most $2u+1$ events.

The events with no predecessor are exactly the first arrivals at machines distinct from the initial machine of $a$. There is at most one such event per machine. To bound this count even with arbitrarily many empty machines, consider the last departure from each machine that ever held $a$, except the machine holding $a$ in the final state. Partition by its load just after the last departure.

- A machine with positive load retains positive load to the end, because it is inactive thereafter. There are at most $n-1$ such machines. Each contains at least one of the other jobs in the final state.
- If the load immediately after departure is zero, $C_e^->0$ still holds because $0\le C_e^+< C_e^-$. The event must carry a single companion $y$ along with $a$, and $y$ must be the only companion at departure. Thus $C_e^-=p_y$. These values $C_e^-$ are distinct across such departures, since the companion load decreases strictly across the path. There are at most $u$ such machines.

The number of ever-visited machines other than the final one is therefore at most $n-1+u$. It also equals the number of ever-visited machines other than the initial one. Thus there are at most $\min\{m-1,n-1+u\}$ directed paths in the event graph, and at most $(2u+1)\min\{m-1,n-1+u\}$ events.

### 8.4. Counting steps while the critical machine stays fixed

Between consecutive events, including the initial and final stretches, the critical machine stays fixed. Rank the distinct durations of the other jobs from $1$ to $u$ in increasing order. Equal durations share a rank. A non-event step strictly decreases the sum of ranks on the critical machine excluding $a$. It either sends one or two positive-rank jobs away or exchanges a strictly longer job for a shorter one. The strict duration order in the latter case is forced by the strict load decrease. A move involving only other machines cannot be improving. The rank sum is a nonnegative integer of size at most $u(n-1)$, so each stretch has at most $u(n-1)$ non-event steps.

With $E$ events there are $E+1$ stretches. Therefore $\ell\le E+(E+1)u(n-1)$, and the event bound gives (8.1). When $u=0$ the only job is $a$, and no improving step is possible, also as in (8.1). Condition (8.2) implies that the load of the machine holding $a$ in every assignment exceeds that of every other machine, proving its stated consequence.

### 8.5. Quadratic paths with consecutive companion durations

For $n=2h+1$, use two machines, ordinary jobs $1,\ldots,2h$ of durations $p_i=i$, and a job $a$ satisfying (8.2). Initially the companions of $a$ are $h+1,\ldots,2h$. If a companion $i$ has its predecessor $i-1$ outside, exchange the two jobs. This lowers the makespan by one because $a$ stays on the critical machine. Unless the companion set is $\{1,\ldots,h\}$, such a pair exists. If none existed, the companion set would be downward closed in $1,\ldots,2h$ and have cardinality $h$. The sum of the companion indices falls exactly one at every step. Its starting and ending values differ by $h^2$, so the path has exactly $h^2$ steps. This gives a quadratic lower bound already for consecutive integer companion durations. Sections 9 and 10 below strengthen this lower bound to match both the fixed-machine cubic order and the growing-machine quartic order. The simple quadratic path here remains a useful elementary special case.


## 9. Matching cubic paths for every fixed machine count \(m\ge2\)

### 9.1. Exact theorem

For every integer h>=1 and every positive odd integer k, there is an integer-duration instance on n=2h+k+2 jobs and two identical machines, and an improving two-swap path of length

    (k+1)h^2+k,

such that one fixed job belongs to the unique critical machine at every state and the makespan decreases by exactly one at every step. All processing times are positive integers; the largest is O(n^4). The construction embeds unchanged in any m>=2 by leaving all further machines empty.

Taking k=2h-1 gives n=4h+1 and path length 2h^3+2h-1. Combined with the previously established O_m(n^3) upper bound under a persistent critical job, this proves a tight Theta(n^3) worst-case order for every fixed m>=2 in that class. The persistent-job restriction is essential: unrestricted two-machine paths have the larger sharp quartic order of Theorem 2, and Theorem 1 gives superpolynomial paths when the machine count grows.

### 9.2. Durations and initial assignment

Put d=h^2+1. There are 2h medium jobs x_i of duration i (1<=i<=2h), k signature jobs y_j of duration

    H_j=(k+2j-1)d   (1<=j<=k),

one ballast job b of duration H_0=kd, and one anchor a of duration

    A=1+h(2h+1)+k(2k+1)d.

The sum of medium durations is h(2h+1), the sum of signature durations is 2k^2 d, and the ballast duration is kd. Thus A is exactly one plus the total duration of all other jobs. In every assignment, the machine containing a has load strictly greater than the load of any other machine, irrespective of how the ordinary jobs are split.

Initially machine 0 holds a, b, every y_j of even index, and the medium jobs x_{h+1},...,x_{2h}. Machine 1 holds every y_j of odd index and x_1,...,x_h. No signature or ballast job moves except through the explicitly specified anchor exchanges; b never moves.

Write L=sum_{i=1}^h i and U=sum_{i=h+1}^{2h} i. Then U-L=h^2.

### 9.3. Sorting phase

At the start of each sorting phase, the anchor machine contains the medium set {h+1,...,2h}; the other machine contains {1,...,h}. Whenever x_i is on the anchor machine and x_{i-1} is on the other machine, with i>=2, exchange them. Each exchange decreases the anchor machine's load by exactly 1. Anchor domination guarantees that both before and after the exchange the anchor machine is uniquely critical. Hence this is an improving step in the exact original objective.

The anchor machine always contains exactly h medium jobs during this phase. If their index set S is not {1,...,h}, there is an i in S with i-1 not in S: otherwise a nonempty S would be downward closed and, having size h, equal the first h integers. Thus the process can continue until precisely the lower half is on the anchor machine. Its index sum falls by one at each step and the initial-to-final difference is U-L=h^2, so it takes exactly h^2 swaps, irrespective of which available adjacent pair is selected. Heavy jobs remain untouched in this phase.

### 9.4. Migration phase and inductive invariant

After sorting phase j-1, for j=1,...,k, exchange a with y_j on the other machine. This y_j has not yet moved. Since the anchor alternates physical machines after each migration, the destination at migration j is machine 1 for odd j and machine 0 for even j. That is exactly where y_j was placed initially. Therefore every claimed exchange is feasible.

Let D_{j-1} denote the heavy-plus-ballast load of the non-anchor machine minus that of the anchor machine immediately before migration j; medium jobs and a are excluded. We claim

    D_{j-1}=H_j-d.

To initialize, write k=2q+1. The alternating sum of the signature values is

    sum_{odd j} H_j - sum_{even j} H_j
      = H_1+2qd = (k+1)d+(k-1)d=2kd.

The ballast kd belongs to the anchor machine, so D_0=kd=H_1-d.

When a exchanges with y_j, the old anchor machine gains H_j and becomes inactive; the destination loses H_j and becomes active. Consequently

    D_j=2H_j-D_{j-1}=H_j+d=H_{j+1}-d

whenever another migration is pending, because H_{j+1}-H_j=2d. Sorting phases do not change D. This proves the invariant through all k migrations.

Immediately before a migration the anchor machine has medium total L and the other machine medium total U. The anchor's companion load after the exchange minus its companion load before the exchange equals

    D_{j-1}-H_j+(U-L) = -d+h^2 = -1.

The anchor duration is unchanged, and the new anchor machine is again uniquely critical. Thus every migration is an improving two-swap that decreases the makespan exactly one. The new anchor machine contains the upper medium half, so the next sorting phase starts in the required state.

Carry out k migrations and k+1 sorting phases, ending after the last sorting phase. This yields exactly (k+1)h^2+k steps, all legal and all strictly decreasing the first objective coordinate. No tie-breaking assumption is used. A path need not end at a local optimum for a lower bound on arbitrary improving path length; if desired, finite continuation to a local optimum can only increase its length.

### 9.5. Bit size and interpretation

H_j <= (3k-1)(h^2+1), and A=1+h(2h+1)+k(2k+1)(h^2+1)=O(n^4). Hence the instance has polynomially bounded integer durations and O(n log n) input bits for fixed machine count. The cubic length does not rely on exponentially fine real numbers.


## 10. Matching quartic paths with a persistent critical job

### 10.1. Theorem

For all integers k,h>=1, set E=k(k+3)/2. There is an instance with

    n=2k+2h+2 jobs,  m=k+1 machines,

and an improving two-swap path of exactly

    L=(E+1)h^2+E+h(E-2)

steps, in which one fixed job is on the unique critical machine in every state. The durations are positive integers with O(k+log(h+k)) bits each. Taking h=k gives n=4k+2, m=k+1, and

    L=(k^4+4k^3+6k^2-k)/2=Omega(n^4).

Together with the pre-existing O(n^4) bound for arbitrary-m persistent-critical-job paths, this settles the worst-case order in that class at Theta(n^4). The earlier cubic construction settles every fixed m>=2 at Theta(n^3). The construction uses allowed two-job same-direction moves. It does not establish the same lower bound for a neighborhood that prohibits those moves.

### 10.2. A quadratic sequence of anchor migrations

Use machines R=0 and 1,...,k. Machine i has a fixed ballast of duration

    X_0=k+1,   X_i=k-i+1 (1<=i<=k).

Initially R also holds k carrier jobs of durations

    Y_j=3*2^(k-j)-1   (1<=j<=k),

and a dominant anchor. The anchor's duration is not yet fixed; only companion loads are discussed in this macro construction.

Round j uses r=k-j+1 remaining base machines. Move the anchor together with carrier Y_j from R to machine 1, and then together along 1,2,...,r. Finally move the anchor alone from r back to R. Carrier Y_j remains permanently at machine r, which is omitted from all later rounds. The ballasts never move. Subsequent rounds thus find exactly their claimed carrier at R and exactly one ballast on every still-used base machine.

Let S_j=sum_{q=j+1}^k Y_q be the future carrier mass. Then, putting t=k-j,

    S_j=3(2^t-1)-t,
    Y_j-S_j=t+2=k-j+2.

Each macro transition strictly lowers the anchor's companion load:

* R to 1: decrease (X_0+Y_j+S_j)-(Y_j+X_1)=1+S_j.
* i to i+1: decrease X_i-X_{i+1}=1.
* r to R: decrease (Y_j+X_r)-(X_0+S_j)=1, since X_r=j.

Every transition moves at most two jobs between exactly two machines. Round j has r+1 such transitions. Summing r=1,...,k gives

    E=sum_{r=1}^k(r+1)=k(k+3)/2.

This already proves a quadratic lower bound on the number of anchor migrations using only 2k+2 jobs and k+1 machines. It is independent of the medium-job amplification below.

### 10.3. Amplification by a single rolling sorting pool

Introduce medium jobs of durations 1,...,2h. Let

    L_0=h(h+1)/2,
    U_0=h(3h+1)/2,
    Delta=U_0-L_0=h^2,
    Q=U_0+1.

Multiply every ballast and carrier duration by Q. Set the anchor duration A to one plus the sum of all ballast, carrier, and medium durations. This guarantees that, under every assignment used below, the anchor machine is uniquely critical: it has load at least A, and every other machine has load at most A-1. There are k+1 ballasts, k carriers, 2h medium jobs, and one anchor, for n=2k+2h+2 jobs.

Write the macro machine path as v_0,v_1,...,v_E, so v_0=v_E=R. Initialize the upper h medium jobs on v_0 and the lower h jobs on v_1. Before macro transition t (0<=t< E), maintain the invariant:

    upper half {h+1,...,2h} is on v_t,
    lower half {1,...,h} is on v_(t+1),
    all other machines have no medium jobs.

Perform the following operations.

#### Sorting

Between v_t (the anchor machine) and v_(t+1), repeatedly exchange i on the anchor machine with i-1 on the other machine whenever possible. Each exchange lowers the critical load by one. The cardinality remains h, and a size-h index subset with no such move must be the lower half. Thus exactly h^2 improving swaps interchange the two halves.

#### Routing the lower half

If t+1< E, define w=v_(t+2); for the final transition set w=v_(E-1), its source. If w=v_t, leave the lower half in place. Otherwise, move each of the lower h medium jobs individually from v_t to w. Each move is from the uniquely critical anchor machine and strictly lowers its load by that positive integer. The receiver has no anchor and therefore cannot reach the critical load before or after the move, by A>sum(all ordinary durations). These moves are legal improving one-job moves. At the end, the lower half is at w and the upper half at v_(t+1).

#### Macro transition

Execute the prescribed anchor/carrier move from v_t to v_(t+1). In the scaled ballast/carrier subsystem, the anchor's companion load drops by at least Q. Its medium companion load increases by at most U_0 (it was either 0 or L_0, and becomes U_0). Therefore its full companion load drops by at least

    Q-U_0=1.

Both endpoint states have the anchor on the unique critical machine, so the macro transition is strictly improving in the original makespan objective. The medium invariant for the following transition now holds. No three-job move has been introduced: routing uses individual moves, sorting uses ordinary swaps, and each macro transition still moves only the anchor or the anchor plus one carrier.

After the final transition, the upper half is at R with the anchor and the lower half is at v_(E-1)=1. Perform one final h^2-step sorting phase and stop.

### 10.4. Exact length

The macro path is the concatenation

    R,1,2,...,k,R,1,2,...,k-1,R,...,1,R.

Every consecutive triple has distinct entries except R,1,R at the end. For the final transition our chosen following target is also its source. Consequently the lower half is routed by h single-job moves for exactly E-2 transitions, and is retained in place for the final two. This includes k=1, where E=2 and there are no routing moves.

There are E+1 sorting phases, E macro transitions, and h(E-2) routing moves, hence

    L=(E+1)h^2+E+h(E-2).

Substitution h=k yields the displayed quartic polynomial. Empty additional machines may be appended without affecting validity. No assumption of distinct processing times is required.

### 10.5. Integer size and limits

The carrier maximum is less than 3*2^k, every ballast is at most k+1, and Q=O(h^2). Thus every ordinary duration and the anchor have O(k+log(h+k)) bits. The total binary description has polynomial size in n. There is no real-arithmetic limiting argument.

Theorem 8 supplies the matching upper bound in this path class. The dominant anchor prevents the repeated independent-copy relay used in Theorem 1, and the quartic conclusion here is restricted to paths with one persistent critical job.


## 11. Exact quadratic behavior at occupancy two

### 11.1. Model and nonempty-machine reduction

The objective is the lexicographic pair (largest load, number of machines attaining it). All jobs have strictly positive real durations. A legal two-swap affects at most two jobs between two machines. Every improving step has a net sender of load C, net receiver of load L< C, and a positive transfer delta satisfying 0< delta< C-L. In particular the sender's new load is C-delta>L>=0. No nonempty machine ever becomes empty. Therefore at most n machines are ever nonempty, regardless of how many empty machines were supplied. The path is isomorphic, after a fixed relabeling of the machines that ever become nonempty, to a path on q<=min(m,n) machines.

Suppose every state in the path has at most two jobs on each machine. Pad every machine to a pair with distinct zero-duration dummy jobs. With q machines this gives 2q distinct tokens, of which the real ones have positive duration. Keep each dummy's identity through the path. A single-job move is an exchange of that real job with a dummy at the receiving machine. A two-job same-direction move is impossible: its source would become empty, contradicting the preceding strict inequality. Thus every improving step becomes a transposition of one token from each of two pairs.

Order all 2q tokens by nondecreasing duration, breaking ties arbitrarily once and for all. For a perfect matching M on these tokens, let f_M be its partner permutation: f_M(i)=j and f_M(j)=i when i,j are paired. Define I(M) to be the ordinary inversion count of this permutation.

### 11.2. Inversion increment: an improvement creates at least two inversions

Write the two old pairs as {x,a} and {y,b}, with x sent from the critical machine and y exchanged back. Orient by durations so p_x>p_y; this is possible because the net transfer is strictly positive. The load condition is

    0 < p_x-p_y < (p_x+p_a)-(p_y+p_b).

Cancelling gives p_a>p_b. Hence also x>y and a>b in the fixed token order, including ties and dummy tokens. The new pairs are {y,a} and {x,b}.

At positions y< x in the partner permutation, the old values are b< a. Swapping these two values increases the inversion count by at least one: for any permutation, replacing an increasing pair at positions i< j by its reversed pair adds 1 plus twice the number of intermediate-position values strictly between the swapped values. Next, at positions b< a the old values are y< x, unchanged by the first swap because all four tokens are distinct. Swapping these two values again increases the inversion count by at least one. These two disjoint swaps of images give exactly the new partner permutation. Therefore I(M_new)>=I(M_old)+2.

Every matching has I(M)>=q, since each paired i< j contributes the inversion f(i)=j>i=f(j). Also I(M)<=binom(2q,2)=q(2q-1). Consequently every improving path remaining at occupancy at most two satisfies

    length <= q(q-1) <= min(m,n)(min(m,n)-1).

This is a combinatorial rank bound independent of the sizes, their minimum separation, the pivot choice, and the initial number of empty machines. It includes single moves and multiple critical machines. It does not apply if the path is allowed to visit a machine with three jobs.

### 11.3. Exact extremum: exact diameter when all machines hold two jobs

For n=2m real jobs and paths that keep exactly two jobs on each of the m machines, the maximum possible length, over all positive durations, initial schedules and globally improving paths, is exactly

    m(m-1).

The upper bound follows from the inversion bound with q=m. Here is a construction attaining it with durations p_i=i for 1<=i<=2m.

Start from pairs {1,2},{3,4},...,{2m-1,2m}. Recursively balance a suffix of 2r consecutive jobs. The inductive suffix has tokens b+2,...,N with N=b+2r+1, matched as

    {b+2+j,N-j},  j=0,...,r-1,

so its r pair loads are all S=b+2+N. The preceding pair is {b,b+1}. Earlier prefix pairs remain adjacent and have loads at most 2b-3. Perform two sweeps of r swaps each.

First sweep, j=0,...,r-1: the buffer pair is {b,b+1+j}. Exchange its second token b+1+j with b+2+j in the j-th old suffix pair. That suffix pair becomes {b+1+j,N-j}, of load S-1. The buffer becomes {b,b+2+j}; its load is at most 2b+r+1< S-1. The source had load S and was critical. Both changed loads are strictly below S. Hence the global objective strictly improves at every such step, even when other critical machines remain. At the end all r suffix pairs have load S-1 and the buffer is {b,b+r+1}.

Second sweep, j=0,...,r-1: the current buffer is {b+j,b+r+1}; the j-th unprocessed suffix pair is {b+1+j,N-j}, of critical load S-1. Exchange N-j with b+r+1. This creates the final pair {b+j,N-j}, of load b+N=S-2, and the new buffer {b+j+1,b+r+1}, of load at most S-2. Both are strictly below S-1, so again every step globally improves. At the end the r+1 pairs on b,...,N all have load S-2, with reverse matching, including the final buffer {b+r,b+r+1}.

Thus extending a balanced suffix of r pairs to r+1 pairs costs exactly 2r legal swaps. Begin with the last adjacent pair (r=1) and extend through all pairs. The total is

    sum_{r=1}^{m-1} 2r = m(m-1).

The final pairs are {i,2m+1-i}, all with equal load 2m+1, so they are globally optimal and no globally improving move exists. The construction therefore also gives a longest maximal improving path within this class.


## 12. Fixed machine count: a magnitude-independent upper bound

For completeness, we retain the fixed-machine result and its complete argument. It is compatible with Theorem 1 because its degree depends on the machine count. All loads in this section may have ties, and the actual scheduling durations may be arbitrary positive real numbers.

### 12.1. An abstract transfer process

Let \(A\) be a nonempty set of \(m\) machines, \(D\) a finite set of \(K\) real numbers, and \(R\ge0\) an integer. A state consists of real loads \(L_i\), natural-number masses \(\mu_i\), and an attained maximum \(C=\max_i L_i\), with \(\sum_i\mu_i\le R\). An admissible step chooses distinct \(a,b\), a value \(\delta\in D\), and a positive integer \(g\), such that
\[
L_a=C,\quad 0<\delta< L_a-L_b,
\quad L'_a=L_a-\delta,\quad L'_b=L_b+\delta,
\]
\[
\mu_a=\mu'_a+g,\qquad \mu'_b=\mu_b+g.
\tag{12.1}
\]
All other coordinates are unchanged; both endpoint states satisfy the stated conditions. Abstract loads need not be nonnegative. The set \(D\) may include unused or nonpositive candidates, but every actual transfer is positive.

**Theorem 12 (finite-transfer bound).** Every finite path of \(\ell\) steps in this process satisfies
\[
\ell+1\le B(R,K,m):=m!(R+1)^{m-1}\binom{K+m-1}{m-1}.
\tag{12.2}
\]

### 12.2. A monotone top band

The maximum is nonincreasing: both updated loads are strictly below the old maximum, while every unchanged load is at most that maximum. Fix \(d\ge0\) such that every transfer in the path is at most \(d\), and put
\[
S=\{i:L_i\ge C-d\}.
\]
This band is nonempty and contains the sender. It can only grow. Indeed the sender's new load satisfies \(L'_a=C-\delta\ge C-d\ge C'-d\); every other old band member has nondecreasing load, while the threshold does not increase. Hence \(S\subseteq S'\). If the receiver lies in the old band, then
\[
\delta< C-L_b\le d.
\tag{12.3}
\]
Once the band contains every machine, it continues to do so and no later step uses transfer value \(d\).

Let \(U=S'\setminus S\), \(k=|U|\), and let \(e=0\) if \(b\in S\), otherwise \(e=g\). The local mass equations give the exact identity
\[
\sum_{i\in S'}\mu'_i+e
=\sum_{i\in S}\mu_i+\sum_{i\in U}\mu'_i.
\tag{12.4}
\]
Define the nonnegative integer potential
\[
\Phi_d=(m-|S|)(R+1)+\sum_{i\in S}\mu_i.
\]
Every individual mass is at most \(R\), so (12.4) implies
\[
\Phi_d-\Phi'_d
=k(R+1)+e-\sum_{i\in U}\mu'_i\ge k+e.
\tag{12.5}
\]
Equality of the old and new potentials therefore forces \(k=e=0\), hence an unchanged band and a receiver in that band. Conversely those two properties preserve the band mass and make the potential constant. Because \(S\ne\varnothing\),
\[
0\le\Phi_d\le(m-1)(R+1)+R=m(R+1)-1.
\tag{12.6}
\]

On a continuous interval with constant potential, the band is a fixed set \(S\) and both affected machines of every step belong to it. Restricting the path to \(S\) retains an attained maximum, all local update equations, and mass bound \(R\). Thus it is an admissible path on \(|S|\) machines. We only restrict continuous intervals; deleting and concatenating arbitrary outside-band steps would not justify this conclusion.

### 12.3. Recurrence and proof of Theorem 12

A nonincreasing natural-number sequence with values below \(A_m=m(R+1)\) has at most \(A_m\) nonempty constant intervals. If every such interval has at most \(H\) states, the full sequence has at most \(A_mH\) states. Consider a prefix with \(L\) steps in which every nonfinal band is proper. Assuming the theorem for smaller machine counts, every constant-potential interval that starts before the last state is an admissible path on between one and \(m-1\) machines. Its state count is at most \(B(R,K,m-1)\). An interval consisting only of the last state satisfies the same bound since \(B\ge1\). Therefore
\[
L+1\le m(R+1)B(R,K,m-1).
\tag{12.7}
\]
This includes a prefix whose last state is the first full-band state.

The proposed closed form obeys \(B(R,K,1)=1\), is at least one, and is nondecreasing in \(K\) and in positive \(m\). For \(K\ge1,m\ge2\), Pascal's identity gives
\[
B(R,K,m)=B(R,K-1,m)+m(R+1)B(R,K,m-1).
\tag{12.8}
\]
Monotonicity in \(K\) follows from the binomial coefficient. For \(K=0\), monotonicity in \(m\) follows from the factorial and power factors; for \(K\ge1\), it follows from (12.8) and \(m(R+1)\ge1\).

We prove (12.2) by strong induction on \(m+K\). If the path has no step, \(B\ge1\) suffices. A nonzero path requires \(m\ge2\), \(K\ge1\), and a positive value in \(D\). Set \(d=\max D>0\). If the band never becomes full, (12.7) bounds the whole path and (12.8) finishes the proof. Otherwise let \(b\) be the first full-band state. The prefix satisfies
\[
b+1\le m(R+1)B(R,K,m-1).
\]
On the suffix starting at \(b\), (12.3) excludes \(d\), so the induction hypothesis with \(D\setminus\{d\}\) gives
\[
\ell-b+1\le B(R,K-1,m).
\]
Add the two inequalities and subtract the shared state \(b\). Equation (12.8) yields \(\ell+1\le B(R,K,m)\). Each induction application reduces either \(m\) or \(K\), with no assumption that a maximum path over all numerical instances already exists. This proves Theorem 12. ∎

### 12.4. The scheduling bridge

For a job \(j\), define its tie-safe rank by
\[
\rho(j)=1+|\{k:p_k< p_j\}|.
\]
Then \(1\le\rho(j)\le n\), \(\sum_j\rho(j)\le n^2\), and \(p_u< p_v\) implies \(\rho(u)<\rho(v)\): the set of jobs shorter than \(u\) is a proper subset of those shorter than \(v\), with \(u\) in the latter difference. Give machine \(i\) mass \(\mu_i=\sum_{\sigma(j)=i}\rho(j)\).

Lemma 3 orients every improving step from a maximum-load machine with the strict transfer gap in (12.1). A single move transfers positive rank \(\rho(u)\); two jobs moving together transfer \(\rho(u)+\rho(v)\); an exchange from longer to shorter transfers \(\rho(v)-\rho(u)>0\). The actual masses therefore satisfy exactly the local equations (12.1), with \(R=n^2\).

All positive transfer values lie in
\[
D_p=\{p_u\}\cup\{p_u+p_v:u< v\}
\cup\{|p_u-p_v|:u< v,\ p_u\ne p_v\}.
\]
There are at most \(n+2\binom n2=n^2\) candidate slots, so \(|D_p|\le n^2\). Repeated numerical values only reduce the set size. Applying Theorem 12 proves
\[
\ell+1\le m!(n^2+1)^{m-1}\binom{|D_p|+m-1}{m-1}
\le m!(n^2+1)^{m-1}\binom{n^2+m-1}{m-1}.
\tag{12.9}
\]
For \(n,m\ge1\), use \(\binom ab\le a^b\), \(n^2+1\le2n^2\), and \(n^2+m-1\le mn^2\) to obtain the further explicit bound
\[
\ell+1\le m!(2m)^{m-1}n^{4(m-1)}.
\tag{12.10}
\]
Equation (12.10) is polynomial in \(n\) for each fixed \(m\), but it does not supply a bound polynomial jointly in \((n,m)\). Theorem 1 rules out such a jointly polynomial bound; it does not rule out a bound of the form \(f(m)n^c\) with unrestricted \(f\) and an absolute constant \(c\). Neither the general finite-transfer argument nor its scheduling bridge uses duration magnitudes or a smallest positive numerical gap.

## 13. Further preserved structured bounds

### 13.1. A fixed number of duration values

Suppose there are \(s\) distinct positive processing times, with multiplicities \(n_1,\ldots,n_s\), and \(n=\sum_j n_j\ge1\). Every nonempty-machine load is a sum \(\sum_j t_jp_j\), where \(0\le t_j\le n_j\) and at least one \(t_j\) is positive. There are at most \(\prod_j(n_j+1)-1\) such values, even when distinct coefficient vectors give equal real sums. The maximum load is one of them, and its multiplicity is between one and \(\min(m,n)\). Since the objective pair strictly decreases, it never repeats. Therefore
\[
\ell+1\le\min(m,n)\left(\prod_{j=1}^{s}(n_j+1)-1\right).
\tag{13.1}
\]
This bound even applies to any neighborhood using the same strictly improving objective. For fixed \(s\), it is polynomial independently of the number of machines and numerical precision; it is not such a bound when \(s\) grows unrestrictedly.

### 13.2. Superincreasing durations

Assume \(0< p_1<\cdots< p_n\) and \(p_j>\sum_{i< j}p_i\). The machine carrying job \(n\) is always uniquely critical. Let \(S\) be its companion set. Comparing two different companion sums is equivalent to comparing their decreasing index lists lexicographically, padded with zeros: the largest index in their symmetric difference dominates the sum of all smaller differences. Thus along any improving path the ordered pair of the two largest companion indices is nonincreasing lexicographically. It has at most
\[
H=1+(n-1)+\binom{n-1}{2}
\]
possible values; for \(n=1\) the binomial coefficient is zero. Its constant intervals are consecutive phases.

Inside a phase the critical job \(n\) cannot change machines. If both leading companions are present and unchanged, a migration of \(n\) would require both to accompany it, but only one further job may move in a two-swap. If fewer than two companions are present, their ordered pair determines the entire critical load, so an improving step cannot preserve that pair. Therefore every internal phase step keeps the critical machine fixed and strictly decreases its companion rank sum \(\sum_{i\in S}i\). The sum is a nonnegative integer at most \(n(n-1)/2\). Counting states within phases gives
\[
\ell+1\le\left[1+(n-1)+\binom{n-1}{2}\right]
\left[1+\frac{n(n-1)}2\right].
\tag{13.2}
\]
The same bound holds without superincrease for any path with one fixed job always on the unique critical machine, provided that the companion-sum decreases actually encountered agree with lexicographic decrease of the descending companion index lists. Label the distinguished job \(n\) and the other jobs \(1,\ldots,n-1\) once and for all. The phase argument still excludes migration while the leading pair is unchanged; within a fixed-machine phase, the assumed lexicographic order forces a one-for-one exchange to replace a larger index by a smaller one, while a one-way move removes positive indices. Thus the identical rank-sum and phase counts prove (13.2) under this more general path condition. This preserves the original path-specific extension; it does not assume that every companion subset in the whole instance has that ordering.

For a lower bound in this same class, take \(2h+1\) jobs with \(p_i=2^i\), put job \(2h+1\) and companions \(h+1,\ldots,2h\) on one of two machines, and put the other jobs on the second. Repeatedly swap a companion \(i\) for an absent predecessor \(i-1\). Each swap reduces the critical load, and decreases the companion index sum by exactly one. Until the lower half is reached, an adjacent inversion exists by the argument of Lemma 4. Exactly \(h^2\) improving steps result. This preserves the quadratic lower bound for the superincreasing subclass; the cubic and quartic persistent-job constructions elsewhere do not claim to be superincreasing.

### 13.3. Reuse of a transfer value and tie-only improvements

The fixed-machine proof does not charge each transfer value only once. For instance, four labeled jobs of durations \((2,8,1,6)\) on three machines have the assignment sequence
\[
(0,0,1,1)\to(1,0,1,1)\to(1,0,2,1)\to(2,0,2,1).
\]
The load vectors are respectively \((10,7,0),(8,9,0),(8,8,1),(8,6,3)\), and the objective pairs are \((10,1),(9,1),(8,2),(8,1)\). The same duration-two job moves at the first and third steps. The last improvement reduces only the critical count, and remains part of the original model. This example motivates retaining the full lexicographic semantics in upper bounds and in the occupancy-two theorem, although our long strict-path constructions use no ties at the maximum.

## 14. Exact-integer reproduction and remaining questions

The universal proof is given by Lemmas 5 and 6 and the size analysis in Section 5. Finite computation is a separate check that the recursive specification produces actual legal schedules. A streaming implementation constructs the input lists without expanding the path, then enumerates the prescribed moves. At each step it recomputes every machine load from the current labeled-job assignment, checks that only one job moves or two jobs exchange between two machines, verifies the positive-transfer inequality of Lemma 3, and checks strict makespan decrease and uniqueness of the maximum.

The completed runs are as follows. All processing times and load calculations use exact integers.

| Recursion depth | Jobs | Machines | Replayed steps | Critical-machine changes | Largest duration | Largest duration in bits |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 2 | 2 | 1 | 0 | 2 | 2 |
| 1 | 10 | 4 | 14 | 2 | 44 | 6 |
| 2 | 32 | 8 | 508 | 28 | 3,256 | 12 |
| 3 | 88 | 16 | 66,552 | 1,016 | 892,144 | 20 |

The 67,075 replayed steps all satisfy the stated conditions, with minimum makespan drop one. The recurrence predicts 34,240,496 steps at depth four; that value is a recurrence evaluation, not a claim that this longer path was replayed. The implementation, input lists, trace digests and exact results are supplied as companion reproduction material. The quartic, cubic and occupancy constructions also have separate exact verification programs. None of these finite checks is used as the proof of an assertion for all parameter values.

Theorem 1 resolves the existence of a uniform polynomial upper bound for all paths negatively when the machine count is part of the input. It leaves the optimal general growth rate undetermined. In particular the paper proves neither a matching general quasipolynomial upper bound nor a lower bound exponential in the number of jobs. The fixed-machine exponent in (12.10) need not be sharp beyond the two-machine case. The superincreasing subclass still has a gap between its quadratic lower and quartic upper bounds. The existence of long paths also leaves open which pivot rules have efficient convergence and does not establish PLS-hardness or a lower bound for every algorithm that finds a local optimum.

## 15. Literature coverage and references

The comparison uses the full relevant sections of the final papers [RSV25a] and [RSV25b], the complete author manuscript corresponding to [ARV08], the published text of [GHKM26], the published university-hosted PDF of [EDKM07], and the author manuscripts of [FGLMR03] and [BER16]. The lower-bound proofs are omitted from the inspected conference manuscript of [FGLMR03]; we do not infer their unseen details. The 2026 thesis [Safari26] was checked at the institutional record and abstract level; its full text was inaccessible. These are material boundaries of the literature check. No claim of exhaustive worldwide priority certification or external peer review is made. The scheduling model and each mathematical conclusion are stated independently of such a certification.

- **[RSV25a]** Lars Rohwedder, Ashkan Safari and Tjark Vredeveld. *A k-swap local search for makespan scheduling*. Computers & Operations Research **183** (2025), 107168. [DOI](https://doi.org/10.1016/j.cor.2025.107168). [Author version, arXiv:2401.05956v2](https://arxiv.org/html/2401.05956v2). Theorem 1.4, Sections 3.1–3.2 and 5.
- **[RSV25b]** Lars Rohwedder, Ashkan Safari and Tjark Vredeveld. *Smoothed analysis of the k-swap neighborhood for makespan scheduling*. Operations Research Letters **59** (2025), 107244. [DOI](https://doi.org/10.1016/j.orl.2025.107244). [Author version, arXiv:2411.17245v1](https://arxiv.org/html/2411.17245v1). Deterministic intermediate bound and smoothed convergence analysis.
- **[ARV08]** Heiner Ackermann, Heiko Röglin and Berthold Vöcking. *On the impact of combinatorial structure on congestion games*. Journal of the ACM **55**(6) (2008), Article 25, 25:1–25:22. [DOI](https://doi.org/10.1145/1455248.1455249). [Complete author manuscript](https://www.roeglin.org/publications/FOCS06.pdf). Theorems 2.5 and 3.1; the manuscript filename refers to the earlier conference version, while the inspected file is the complete longer manuscript.
- **[GHKM26]** Robert Ganian, Hung P. Hoang, Christian Komusiewicz and Nils Morawietz. *A Parameterized-Complexity Framework for Finding Local Optima*. 17th Innovations in Theoretical Computer Science Conference (ITCS 2026), LIPIcs **362**, Article 66. [DOI and published text](https://doi.org/10.4230/LIPIcs.ITCS.2026.66). Remark 4.2.
- **[EDKM07]** Eyal Even-Dar, Alex Kesselman and Yishay Mansour. *Convergence Time to Nash Equilibrium in Load Balancing*. ACM Transactions on Algorithms **3**(3) (2007), Article 32. [DOI](https://doi.org/10.1145/1273340.1273348). [Published PDF hosted by a university](https://www.math.uwaterloo.ca/~cswamy/courses/co759/agt-material/even-darkm-nashconv.pdf). Theorem 5.5 and Appendix B.
- **[FGLMR03]** Rainer Feldmann, Martin Gairing, Thomas Lücking, Burkhard Monien and Manuel Rode. *Nashification and the Coordination Ratio for a Selfish Routing Game*. ICALP 2003, Lecture Notes in Computer Science **2719**, 514–526. [DOI](https://doi.org/10.1007/3-540-45061-0_42). [Author conference manuscript](https://www.csc.liv.ac.uk/~gairing/publications/2003-icalp.pdf). Section 3.2.
- **[BER16]** Tobias Brunsch, Michael Etscheid and Heiko Röglin. *Bounds for the Convergence Time of Local Search in Scheduling Problems*. WINE 2016, Lecture Notes in Computer Science **10123**, 339–353. [DOI](https://doi.org/10.1007/978-3-662-54110-4_24). [Complete author manuscript](https://www.roeglin.org/publications/WINE16.pdf). Section 2 and the distinction between the Makespan and SJF models.
- **[Safari26]** Ashkan Safari. *Theory of local search and ant colony optimization in combinatorial problems*. Doctoral thesis, Maastricht University, institutional publication and award date 21 January 2026. [DOI](https://doi.org/10.26481/dis.20250121as). [Institutional record](https://cris.maastrichtuniversity.nl/en/publications/theory-of-local-search-and-ant-colony-optimization-in-combinatori/). The DOI suffix contains 2025, while the inspected institutional record gives 2026; full text was not available for comparison.
