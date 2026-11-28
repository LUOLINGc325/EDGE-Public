# Boundary information for matroids

## Spectral pressure, sharp full-configuration Poisson laws, and information geometry

## Abstract

Let a finite matroid carry a positive product-weight distribution on its bases. Around a reference basis, let W be the nonnegative matrix of square-root weight ratios on legal single exchanges. Put K=WW^T, delta=||K||_op, S=tr K and kappa=tr(K^2). We prove that, when delta<1, the normalization deficit D=S-log Z is at most [-log det(I-K)-S]/(1-delta^2), and hence at most kappa/[2(1-delta)(1-delta^2)]. A positive product-probability argument bounds the cost of endpoint collisions and alternating-cycle ambiguity. It applies to every matroid, including nonrepresentable ones, without a maximum-degree or complex zero-free hypothesis.

Choosing one reference matching per basis gives an exact conditioning representation inside a product Poisson process. Thus kappa tending to zero guarantees total-variation and relative-entropy approximation of the entire ground-set defect configuration, with no bound on rank, dimension or total activity. Direct sums of two-element rank-one matroids attain the leading pressure constant 1/2 and the limiting worst-case total-variation envelope 1-exp(-c/2) when delta tends to zero and kappa tends to c. Two other matroid families have identical reference exchange graphs and weights but separated basis laws, showing the limitation of that local information outside the controlled scale. A one-candidate approximate sampler and radial concentration illustrate consequences of the same mechanism.

Complementary information-geometric results include: dimension-uniform covariance under a degree-controlled hypothesis, sharp covariance comparison for volume bases and regular matroids, spectral powers and coefficient algorithms for every information layer, all-field covariance approximation, and fixed-support joint Gaussian-Poisson experiments with nuisance adaptation. The new configuration-law theorem does not prove the remaining all-matroid relative covariance conjecture. Total variation and relative entropy do not control arbitrarily small covariance modes multiplicatively.

## A reader's guide

### The certificate at a glance

The reference basis supplies a local list of legal exchanges. Assigning independent Poisson counts to this list gives a simple candidate law. Some proposals collide or have ambiguous matchings. The theorem bounds the total probability cost of these defects using a matrix computed from the same list.

| Symbol | Meaning in the new chapters |
|---|---|
| \(C\) | Reference basis |
| \(H\) | Legal single exchanges from \(C\) |
| \(a_{ij}=\rho_j/\rho_i\) | Positive exchange activity |
| \(W_{ij}=\sqrt{a_{ij}}\) | Weighted exchange matrix, zero off \(H\) |
| \(K=WW^\top\) | Positive semidefinite Gram matrix |
| \(\delta=\lVert K\rVert_{\mathrm{op}}\) | Largest spectral activity |
| \(S=\operatorname{tr}K\) | Total activity |
| \(\kappa=\operatorname{tr}(K^2)\) | Fourth spectral moment of \(W\) |
| \(D=S-\log Z\) | Normalization cost relative to independent proposals |

For \(\delta<1\), the quantitative certificate is

\[
0\le D\le
\frac{-\log\det(I-K)-\operatorname{tr}K}{1-\delta^2}
\le \frac{\kappa}{2(1-\delta)(1-\delta^2)}.
\]

If \(\mu\) is the true full defect law and \(\nu\) the compound Poisson law defined in Chapter A, then

\[
D_{\mathrm{KL}}(\mu\Vert\nu)\le D,
\qquad d_{\mathrm{TV}}(\mu,\nu)\le 1-e^{-D}.
\]

This controls probabilities of every joint configuration event. It does not provide multiplicative accuracy for a covariance direction whose variance may be arbitrarily small. The distinction matters when using the theorem for information geometry.

### Three steps in the argument

1. A basis defect admits a reference matching; a uniquely matched defect is feasible. These classical matroid facts connect local exchanges with global bases.
2. Independent Bernoulli proposals that avoid endpoint collisions and alternating half-cycles are uniquely matched. Harris association bounds their joint avoidance probability. Exact fourth-moment bookkeeping keeps the leading constant sharp.
3. A fixed matching choice embeds the actual basis law as a product Poisson law conditioned on one event. The pressure deficit is exactly the relative entropy cost of that conditioning. Observation of the ground-set configuration can only reduce this discrepancy.

For a concrete sharp example, take \(m\) independent two-element rank-one matroids with outside weight \(a\). Then \(\delta=a\), \(S=ma\), \(\kappa=ma^2\), and \(D=m[a-\log(1+a)]\). As \(a\) tends to zero, \(D/\kappa\) tends to \(1/2\). Large total activity can therefore coexist with a small full-law error when \(\kappa\) is small.

The reference exchange graph records which single replacements of a chosen basis are legal. It does not generally determine which simultaneous replacements remain legal. We ask when that local information nevertheless determines the entire defect law to a certified error.

The proof compares a basis with independent random exchange proposals. Collisions prevent a matching; alternating cycles can make it ambiguous. Product element weights give the two alternating halves equal weights. Positive association turns avoidance of these obstructions into a partition-function lower bound. The fourth spectral moment accounts for leading collisions and four-cycles exactly; a trace series bounds longer cycles. This is a finite-size configuration guarantee, beyond a count limit for a fixed finite model.

Chapter A proves the pressure bound, Poisson consequence and sharpness. Chapter B gives sampling and information-boundary consequences. Chapter C compares verified primary literature. The remaining chapters develop complementary covariance and statistical theory. Each chapter declares its own notation: its local uses of K or kappa may differ. In Chapters A-C, total variation means supremum over events, equivalently half the L1 distance, and KL(P||Q) denotes relative entropy.

# Chapter A. Positive-field dilute laws from the reference exchange matrix

The results in this chapter do not prove the conjectured full covariance Loewner comparison.

## 1. Exact statement and notation

Let M be any finite matroid on E, let C be a basis, put J=E\\C, and assign
strictly positive element weights rho_v. A random basis B has probability
proportional to rho_B=prod_(v in B) rho_v. Define

    H = {(i,j): i in C, j in J, C-i+j is a basis},
    a_ij = rho_j/rho_i,
    W_ij = sqrt(a_ij) on H, and zero otherwise,
    K = W W^T,
    delta = ||K||_op,
    S = tr K = sum_(e in H) a_e,
    kappa = tr(K^2),
    Z = sum_(B basis) rho_B/rho_C.

Thus delta is the prior unsigned spectral activity ||W||_op^2. Zero rows,
zero columns, loops, coloops and disconnected matroids are allowed. If H is
empty, Z=1 and all statements below hold with zero errors.

For 0<=delta<1 put

    R(K) = -log det(I-K) - tr K
         = sum_(ell>=2) tr(K^ell)/ell,
    D = S-log Z.

**Theorem 1 (positive-field pressure and conditional Poisson law).**
For every such matroid with delta<1,

    0 <= D <= R(K)/(1-delta^2)
               <= kappa/[2(1-delta)(1-delta^2)].              (1)

For any deterministic choice of one reference-exchange matching F_B for each
basis B, let P be the law of its edge-incidence vector in {0,1}^H, and let Q
be the law of independent Poisson(a_e) counts on H. Then, for the finite set
A={1_(F_B): B basis},

    P = Q( . | A),
    Q(A) = exp(-D),
    KL(P || Q) = D,
    TV(P,Q) = 1-exp(-D).                                    (2)

The incidence map U sends an edge ij to e_j-e_i. Consequently the actual
ground-set defect vector X=1_B-1_C and the compound-Poisson vector
Y=sum_e N_e(e_j-e_i) satisfy

    KL(Law(X) || Law(Y)) <= D,
    TV(Law(X),Law(Y)) <= 1-exp(-D) <= D.                     (3)

The same bound holds after any deterministic observation of the defect
configuration, including its count |B\\C|, component counts, linear
statistics and joint tuples of such statistics. These are law comparisons;
they do not assert relative accuracy of arbitrarily small covariance modes.

In any sequence of finite matroids and positive fields, kappa->0 alone is
sufficient for the full defect-configuration approximation (3) to converge
in total variation and relative entropy. No bound on rank, ground-set size,
total activity S, field ratios, or a positive graph spectral gap is required.
Indeed delta^2<=kappa, so the hypothesis delta<1 eventually follows.

The leading constant in (1) is optimal: there are matroid sequences with
delta->0 for which D/kappa->1/2. Moreover kappa->0 is a sharp uniform
sufficient scale: for each fixed c>0 there are sequences with delta->0 and
kappa->c whose full-configuration total variation tends to 1-exp(-c/2);
there are also sequences with delta->0 and kappa->infinity whose distance
tends to one. This is a worst-case sharpness statement, not a necessity
claim for every individual family.

## 2. Two matroid facts, with proofs

For B a basis put I=C\\B and T=B\\C, so |I|=|T|. The graph H[I,T] has a
perfect matching. To check Hall's condition, contract the independent set
C\\I and restrict to I union T. The resulting matroid N has both I and T as
bases. Every t in T belongs to the closure of its exchange-neighbor set in I:
this is its fundamental circuit with t removed. Thus for Q subset T,

    |Q| = rank_N(Q) <= |N_H(Q)|.

Hall's theorem gives a perfect matching F_B. Its endpoint sets determine B,
so choosing one matching for every B is injective. Moreover

    rho_B/rho_C = prod_(e in F_B) a_e,
    1_B-1_C = sum_(e in F_B) (e_j-e_i).                     (4)

We also need the converse for unique matchings. Suppose I subset C and
T subset J have the same size and H[I,T] has a unique perfect matching F.
Contract C\\I and restrict to I union T as above, obtaining a matroid N with
basis I and exactly this fundamental graph. Index the matched pairs by
(i_p,j_p). Form the directed graph on these pairs with an arc p->q when
p!=q and i_p j_q is an edge. A directed cycle would give an alternating
cycle and a second perfect matching, so this digraph is acyclic. It has a
vertex q with indegree zero. Therefore j_q has precisely the one neighbor
i_q among I; its fundamental circuit is {i_q,j_q}, and these two elements
are parallel in N. Contract i_q and delete j_q. The remaining fundamental
graph has the remaining unique perfect matching. Induction proves that
T\\{j_q} is a basis after contracting i_q. Since i_q and j_q are parallel,
T is a basis of N. The empty case starts the induction. Undoing the
contraction proves that C-I+T is a basis of M.

Both matching principles are classical. Their direct finite proofs are
included to identify precisely which matroid structure the new argument
uses. In particular, no assertion that an arbitrary matching is feasible is
being made.

## 3. A product probability lower bound

Let (A_e)_(e in H) be independent Bernoulli variables with

    p_e = a_e/(1+a_e).

For a subset F of edges,

    Pr({e:A_e=1}=F) = prod_(e in F) a_e / prod_e(1+a_e).     (5)

We forbid the following finite family of increasing events:

* For each unordered pair of distinct edges sharing an endpoint, the event
  that both edges are selected.
* For each simple cycle Q of H of length 2ell>=4, the event that all edges
  in its first alternating half are selected, and separately the event
  that all edges in its second alternating half are selected.

If none of these events occurs, F is a matching. If its endpoint-induced
graph had a second perfect matching, the symmetric difference with F would
contain a simple alternating cycle, contradicting the second restriction.
Thus F is uniquely matched and is a feasible basis defect by Section 2.
Distinct good matchings give distinct bases. Some feasible bases may have
nonunique matchings; excluding them only gives a lower bound.

For independent Bernoulli variables, finitely many decreasing events have
intersection probability at least the product of their probabilities.
Here is the standard elementary proof, recalled to keep the argument
finite and explicit. For increasing functions f,g of one Bernoulli variable,
Cov(f,g)=p(1-p)[f(1)-f(0)][g(1)-g(0)]>=0. Induction on the number of
variables applies this fact conditionally in the last coordinate and then
to the two increasing conditional means. It proves E(fg)>=Ef Eg for
arbitrary nonnegative increasing functions. The same holds for decreasing
functions by complementing every coordinate. Applying the result repeatedly
to indicators proves the asserted intersection bound, since a product of
nonnegative decreasing functions is decreasing. This is the classical
Harris inequality, not a new correlation theorem.

For a bad event b write q_b=Pr(b). Equation (5) and the preceding argument
give

    Z >= prod_e(1+a_e) prod_b(1-q_b).                       (6)

It remains to control the sum of the bad-event probabilities without a
dimension, maximum-degree or total-activity smallness assumption.

## 4. Exact collision and four-cycle bookkeeping

Write

    A2 = sum_e a_e^2,
    Aadj = sum_({e,f}: e!=f share an endpoint) a_e a_f.

For a simple cycle Q with ell edges in each alternating half, product
element weights give exactly

    z_Q = prod_(e in either alternating half) a_e
        = prod_(e in Q) W_e.                               (7)

Indeed each row endpoint contributes one inverse reference weight and each
column endpoint contributes one outside weight in either half. This
identity is essential; it is not asserted for arbitrary independent edge
activities.

A collision bad event has probability p_e p_f<=a_e a_f. Either alternating
half event has probability at most z_Q. Every a_e<=delta, because each
matrix entry squared is at most its operator norm squared. Therefore every
bad-event probability is at most delta^2: collision events involve two
edges, and a cycle half involves ell>=2 edges.

Expanding tr((WW^T)^2), classifying whether the two row indices and the two
column indices coincide, and using (7), gives the exact identity

    kappa = A2 + 2 Aadj + 4 sum_(Q simple, |Q|=4) z_Q.      (8)

For example, a four-cycle has two possible starting row vertices and two
orientations, hence multiplicity four. A pair of adjacent edges contributes
twice; a repeated edge contributes once. Consequently collisions and the
two half-events from all four-cycles satisfy

    sum_(those bad b) q_b <= (kappa-A2)/2.                  (9)

For ell>=3, the expansion of tr(K^ell) sums nonnegative weights of all
closed alternating walks of length 2ell. A simple cycle contributes exactly
2ell copies of z_Q (ell starting row vertices and two orientations).
All other closed walks have nonnegative weight, so

    2 sum_(Q simple, |Q|=2ell) z_Q <= tr(K^ell)/ell.        (10)

For ell=2, (8) is the sharper exact bookkeeping needed to avoid losing the
optimal leading constant. Summing (9) and (10) yields

    sum_b q_b <= R(K)-A2/2.                                (11)

The infinite series defining R merely upper-bounds a finite list of simple
cycles; it converges since delta<1. No log-partition cluster expansion is
used, and no zero-free region for the matroid partition polynomial is
assumed.

## 5. Proof of the pressure bound

For 0<=q<=delta^2<1, log(1-q)>=-q/(1-delta^2). Also
log(1+a)>=a-a^2/2 for a>=0. Taking logarithms in (6), then using (11), gives

    log Z >= S-A2/2-[R(K)-A2/2]/(1-delta^2)
           = S-R(K)/(1-delta^2)
               + delta^2 A2/[2(1-delta^2)]
           >= S-R(K)/(1-delta^2).                          (12)

For the upper bound, choose one matching F_B for each basis. Equation (4)
and injectivity give

    Z <= sum_(F subset H) prod_(e in F) a_e
       = prod_e(1+a_e) <= exp S.                           (13)

Thus 0<=D<=R/(1-delta^2). If lambda_i are the nonnegative eigenvalues of K,
then for ell>=2, tr(K^ell)<=delta^(ell-2) kappa, and 1/ell<=1/2. Therefore

    R(K) <= kappa/[2(1-delta)],                            (14)

proving (1).

The estimate can be recorded in a form convenient for extensive limits:

    D <= S beta(delta),
    beta(delta) = [-log(1-delta)-delta]/[delta(1-delta^2)],  (15)

with beta(0)=0. This uses tr(K^ell)<=delta^(ell-1)S.
As delta->0, beta(delta)=delta/2+delta^2/3+O(delta^3).
For 0<=delta<=1/4,

    beta(delta) <= delta/[2(1-delta)(1-delta^2)]
                <= (32/45)delta < delta,

so in particular

    (1-delta)S <= log Z <= S.                              (16)

The kappa bound (1) is strictly stronger than a bound in delta S alone.

## 6. Canonical matching and the full Poisson comparison

Fix the matching choices from Section 2 once and for all. Under the product
Poisson law Q, the probability of the zero-one vector of F_B is

    Q(1_(F_B)) = exp(-S) prod_(e in F_B) a_e
               = exp(-S) rho_B/rho_C.                     (17)

Summing (17) over B gives Q(A)=exp(-S)Z=exp(-D). Normalizing (17) on A
gives exactly the basis matching law P. Hence dP/dQ=exp(D) on A and zero
off A. The relative entropy is D, and direct summation of absolute
probability differences gives TV(P,Q)=1-Q(A)=1-exp(-D).

By (4), applying U to P yields the actual defect vector. Applying U to Q
yields the displayed compound-Poisson vector. Total variation cannot
increase under a map. For completeness the KL statement follows by grouping
the defining sum over fibers and applying the finite/countable log-sum
inequality; P is supported on finitely many points and has finite divergence
D. This proves (2)-(3). The same reasoning applies to any further
deterministic observation. In particular, sum_(j in J) X_j=|B\\C|, whereas
sum_(j in J) Y_j=sum_e N_e has the Poisson(S) law.

The exact matching-space identity (2) holds for any positive field, even
when delta>=1. The small-spectral-activity hypothesis is used only to bound
its conditioning cost D by (1).

## 7. Sharpness and strict improvement over delta S

Take a direct sum of m copies of U_(1,2), with reference element of weight
one and outside element of weight a in each copy. The reference graph
consists of m disjoint edges, and

    delta=a, S=ma, kappa=ma^2,
    Z=(1+a)^m,
    D=m[a-log(1+a)].                                      (18)

The matching and ground-set incidence maps are both injective on the full
nonnegative edge-count space, so equality holds in the TV bound (3).
For any sequence a->0,

    D/kappa = [a-log(1+a)]/a^2 -> 1/2.                     (19)

If ma^2->c in (0,infinity), the distance tends to 1-exp(-c/2).
If ma^2->infinity, (19) gives D->infinity and the distance tends to one.
This proves the sharpness assertions, including the leading constant.

To see that kappa->0 is strictly weaker than delta S->0, use a disjoint-edge
matroid with one edge of activity n^(-1/4) and n^2 edges of activity
n^(-3/2). Then

    delta=n^(-1/4),
    S=n^(-1/4)+n^(1/2),
    kappa=n^(-1/2)+n^(-1) ->0,
    delta S=n^(-1/2)+n^(1/4) ->infinity.

Nevertheless the full compound-Poisson approximation converges by (1)-(3).
Rational examples can be obtained by taking n to be a fourth power.

## 8. Radial mean and concentration when the Poisson TV regime fails

The pressure estimate also gives an extensive law under delta->0 even when
kappa does not tend to zero and a full-configuration Poisson approximation
need not hold.

This subsection additionally uses the established log-concavity of the
basis generating polynomial of an arbitrary matroid on the positive
orthant (the ALOV/Lorentzian theorem).
It is not claimed as a new ingredient. Multiply every outside weight by
t>0 and write Z(t), F(t)=log Z(t), K_t=|B\\C|, and m(t)=E K_t.
Then W(t)=sqrt(t)W, delta(t)=t delta, S(t)=t S, and

    m(t)=t F'(t),
    Var(K_t)=m(t)+t^2 F''(t)<=m(t).                         (20)

Here F is concave, because it is the logarithm of the matroid basis
polynomial restricted to the affine positive ray with reference coordinates
fixed. Since F(0)=0 and F'(0)=S, concavity also gives m(t)<=tS.

For any r>1 with rt delta<1, concavity and Theorem 1 give

    F'(t) >= [F(rt)-F(t)]/[(r-1)t]
           >= S[1-r beta(rt delta)/(r-1)].                 (21)

For t delta<=1/8 choose r=2. Since beta(2t delta)<=64t delta/45,

    (1-128t delta/45)tS <= m(t) <= tS,
    hence (1-3t delta)tS <= m(t) <= tS.                    (22)

Thus delta->0 and S->infinity imply K_1/S->1 in probability, uniformly
over these arbitrary matroids. For epsilon>0, (20)-(22) give the explicit
bound

    Pr(|K_1/S-1|>=3delta+epsilon) <= 1/(epsilon^2 S)         (23)

when delta<=1/8. A sharper exponential form follows from the same concavity:

    log E exp(lambda K_t)
      = F(t exp(lambda))-F(t)
      <= m(t)(exp(lambda)-1),  lambda in R.                (24)

This is the classical sub-Poisson concentration consequence of radial
log-concavity. Applying exponential Markov gives, for z>=0,

    Pr(K_t>=m(t)+z)
      <= exp[-m(t){(1+z/m(t))log(1+z/m(t))-z/m(t)}],

and the analogous lower-tail formula with 0<=z<=m(t), replacing the
braced function by (1-z/m(t))log(1-z/m(t))+z/m(t).
The zero-mean deterministic case is treated directly. The new information
in this application is the uniform identification of m(t) with tS from
(21)-(22), not a new Chernoff inequality.

## 9. Boundaries and genuine relation to the original obstacle

This theorem proves a positive-real-field statement for **all** matroids
using the same unsigned exchange matrix as the unresolved covariance
comparison. It allows unbounded total activity, and proves an optimal
worst-case whole-configuration Poisson scale in kappa. The proof handles
all alternating-cycle and endpoint-collision effects through a positive
product probability bound. It does not sum signed endpoint polymers and is
compatible with the previously proved complex-zero obstruction.

It does not imply (1-O(delta))L_C<=Cov(1_B)<=(1+O(delta))L_C for every
linear direction. Total variation/entropy control does not yield relative
control of arbitrarily small eigenvalues or of unbounded Poisson moments
without extra arguments. Nor does the theorem give a full-configuration
Poisson approximation from delta->0 alone: the examples in Section 7
explicitly exclude that strengthening.

The pressure approximation is deterministic from the reference graph and
field: after finding the exchange edges by oracle queries, the displayed
spectral quantities bound log Z without enumerating bases. An ordinary
relative approximation of Z follows when the explicit error bound is small;
when it is extensive, only the stated relative pressure accuracy follows.
This deterministic pressure guarantee differs from the all-positive-field covariance
FPRAS, whose guarantee concerns relative matrix approximation.


# Chapter B. Reference-graph universality, sampling, and information limits

This chapter applies the positive-field pressure theorem of Chapter A.
Its consequences use that same mechanism; no all-direction relative
covariance theorem is asserted.

## 1. The common setting

Let a finite matroid have reference basis C and positive element weights
rho. Put J=E\C, and let H contain the legal exchanges C-i+j. Set
a_ij=rho_j/rho_i, W_ij=sqrt(a_ij) on H and zero otherwise,
K=WW^T, delta=||K||op, S=tr K, and kappa=tr(K^2).
Write mu for the law of X=1_B-1_C under the product-weight basis measure.
Let nu be the law of Y=sum_(ij in H) N_ij(e_j-e_i), where the N_ij are
independent Poisson variables with means a_ij. For delta<1 define

    E(W) = [-log det(I-K)-S]/(1-delta^2),
    e(W) = 1-exp(-E(W)).

The pressure theorem proves

    KL(mu || nu) <= E(W),      TV(mu,nu) <= e(W),
    E(W) <= kappa/[2(1-delta)(1-delta^2)].                 (G1)

Thus the approximating law depends only on the one reference exchange
graph and the element weights. The full family of bases is not an input to
nu. The classical facts about Poisson conditioning and data processing are
being applied to the new pressure estimate, not claimed as new facts.

## 2. A single-candidate basis sampler

The following randomized procedure uses exact Poisson primitives. The
description does not claim exact finite-bit implementation of irrational
probabilities or an oracle FPRAS valid outside its stated error range.

1. Given C and an independence oracle, determine H using at most
   |C||J| queries of the form "is C-i+j a basis?".
2. Generate independent Poisson(a_ij) counts and compute Y.
3. If 1_C+Y is the indicator of a basis, output that basis. Otherwise output C.

The final check requires at most one additional independence query: first
check integrality, zero-one coordinates and cardinality using arithmetic;
query independence only if those tests pass. The output is always a basis.

**Proposition G2.** The output law has total variation distance at most e(W)
from the exact product-weight basis law.

**Proof.** Define a deterministic map T from integer vectors to basis
indicators that keeps 1_C+y when it is a basis indicator and returns 1_C
otherwise. On the support of mu, this is the true basis-indicator map.
Apply total-variation data processing in (G1) to T. QED.

The output is not asserted to be an exact sample. In particular, two
matchings with the same endpoints have the same Poisson probability and
create a multiplicity bias. The pressure theorem bounds that bias together
with collisions and infeasible endpoints. Repeating until a valid sample
is produced would be a different algorithm, and is not used in this proof.

The ideal Poisson input can equivalently be generated by first drawing
N~Poisson(S) and then N independent edge labels with probabilities a_e/S.
The multinomial theorem proves that the resulting edge counts are the same
independent Poisson vector: for counts (n_e) of total n, their probability is
exp(-S) S^n/n! times n! product_e (a_e/S)^n_e/n_e!
= product_e exp(-a_e)a_e^n_e/n_e!.
After constructing an edge-label sampler, this uses S edge draws in
expectation. The S=0 case returns C. The preprocessing, the cost of the
chosen exact/approximate random primitives, and writing a full basis are
separate costs; no unsupported bit-complexity claim is made.

If the implemented Poisson/edge-label experiment has total variation error
at most eta relative to the ideal law, the triangle inequality and data
processing give output error at most e(W)+eta.

## 3. The same reference graph does not determine the exact law

Fix integers r,k>=2. Work on a reference set C={c_1,...,c_r} and outside
set J={j_1,...,j_k}. Define two rank-r matroids on this same labeled set.

* M0 is represented over the rationals by the r coordinate vectors for C
  and k identical copies of v=(1,...,1)^T for J.
* M1 is the uniform matroid U_(r,r+k).

In M0 any pair of outside elements is dependent. The reference set C is a
basis, and replacing any c_i by any j_l gives a basis because the i-th
coordinate of v is nonzero. Hence its bases are exactly C and all rk
single-exchange bases. In M1 these are also bases, together with all other
r-element subsets. Both have exactly the same complete bipartite reference
exchange graph H=K_(r,k).

Give all reference elements weight one and all outside elements weight a>0.
Their relative normalizers are

    Z0(a)=1+rk a,
    Z1(a)=sum_(h=0)^min(r,k) binom(r,h)binom(k,h)a^h.      (G3)

The M0 basis law is precisely the M1 law conditioned on the event that
there is at most one outside element. For m disjoint labeled copies,
conditioning on this event in every copy gives the full M0 direct-sum law.
Consequently the exact total variation distance of the two laws is

    TV(mu0,m, mu1,m) = 1-[Z0(a)/Z1(a)]^m.                (G4)

There is no use of an approximate moment or an asymptotic surrogate in (G4).

For the common graph and field,

    delta=rk a,       S=m rk a,
    kappa=m(rk a)^2.                                    (G5)

**Theorem G3 (information lost by retaining only one exchange graph).**
Suppose r,k are fixed, a_m tends to zero and kappa_m tends to c in [0,infinity).
Then the common-graph models above satisfy

    TV(mu0,m,mu1,m) -> 1-exp(-gamma_(r,k)c),
    gamma_(r,k)=(r-1)(k-1)/(4rk).                         (G6)

If kappa_m tends to infinity, their distance tends to one.

**Proof.** The constant and linear coefficients in (G3) agree;
the additional second-degree coefficient is
b=binom(r,2)binom(k,2). With r,k fixed, ordinary finite polynomial division
and log(1+x)=x+O(x^2) give

    log[Z1(a)/Z0(a)] = b a^2+O(a^3).

Since b/(rk)^2=gamma_(r,k), the exponent m log[Z1/Z0] equals
gamma_(r,k) kappa_m (1+O(a_m)). Substitute this into (G4).
This proves both the finite-c and divergent-c cases. QED.

In particular r=k=2 gives gamma=1/16. The two models have the same rank,
ground set, reference basis, element weights and entire reference exchange
graph. Any rule that uses only these inputs must return the same
approximating distribution for them. By the triangle inequality, at least
one of its two total-variation errors is at least half of (G4). Thus a
uniform vanishing-error theorem based on this information alone cannot
discard the kappa scale. Taking fixed r,k as large as desired makes gamma
arbitrarily close to 1/4. This is a limitation on graph-only information,
not on algorithms allowed further matroid oracle queries.

## 4. Exact worst-case envelope of the Poisson approximation

The sufficient estimate (G1) also determines the sharp worst-case limiting
error when delta tends to zero. If delta_n tends to zero and kappa_n tends
to finite c>=0, it gives

    limsup TV(mu_n,nu_n) <= 1-exp(-c/2),
    limsup KL(mu_n||nu_n) <= c/2.                         (G7)

The direct sums of U_(1,2) in the core theorem attain both limits: with m
copies and outside weight a tending to zero, the reference graph consists
of m disjoint edges, kappa=ma^2, and

    KL(mu,nu)=m[a-log(1+a)],
    TV(mu,nu)=1-exp(-m[a-log(1+a)]).

The incidence map is injective on all nonnegative edge-count vectors in
this example, so the equalities apply to actual full ground-set defect
configurations, not only to auxiliary chosen matchings. Taking ma^2 to c
proves attainment of (G7); taking ma^2 to infinity makes the distance tend
to one. Each c is achieved by a legitimate sequence of finite matroids and
positive fields. This is an exact worst-case crossover statement, while
an individual family can have a smaller error.

## 5. What is and is not resolved

The new mechanism is the uniform spectral pressure estimate for all
matroids. G2 is its algorithmic application; G3 identifies a concrete
obstruction to extrapolating local exchange data beyond the regime it
controls; G7 states the sharp uniform Poisson consequence. The matching,
conditioning, data-processing and Poisson-process constructions themselves
are standard and must be credited accordingly.

These results close a whole-configuration approximation problem in a
growing-dimension dilute regime, including unbounded S. They do not prove
all-field reference covariance domination, the small-delta relative
Loewner comparison, or necessity of kappa tending to zero for each
individual matroid family. No such conclusion is part of this note.

# Chapter C. Related work and scope of the spectral theorem

## C.1 Established ingredients

Perfect-matching necessity and unique-perfect-matching sufficiency for basis exchanges are classical. Theorem 2.4 of Akrami, Liu, Raj and Végh, *Matroids are Equitable*, Combinatorica 46, article 22 (2026), DOI 10.1007/s00493-026-00217-y, records them and credits Schrijver's Corollary 39.12a and Theorem 39.13. Chapter A supplies direct proofs without claiming either fact as new. Harris's product-measure association is also classical: T. E. Harris, *A lower bound for the critical probability in a certain percolation process*, Mathematical Proceedings of the Cambridge Philosophical Society 56(1), 13-20 (1960), DOI 10.1017/S0305004100034241. The needed finite proof is included.

Closed-walk traces, logarithmic determinant expansions, Poisson conditioning and contraction under observation are established tools. Chapter S uses alternating-cycle traces in a different signed expansion. The new contribution is the positive avoidance estimate that combines collisions and cycle halves into a uniform all-matroid normalization bound with a sharp fourth-moment leading term. Neither its ingredients nor the number of consequences is an independent novelty claim.

## C.2 Process and scalar Poisson comparisons

Arratia, Goldstein and Gordon, *Two Moments Suffice for Poisson Approximations: The Chen-Stein Method*, Annals of Probability 17(1), 9-25 (1989), DOI 10.1214/aop/1176991491, already prove whole-process approximation from dependence quantities. Their norm is twice our event-supremum total variation. Growing dimension or diverging Poisson intensity alone is therefore not new. Chapter A supplies a different, matroid-specific acceptance cost from one reference exchange matrix for arbitrary positive product fields in the stated regime.

Schuhmacher and Stucki, *Gibbs point process approximation: Total variation bounds using Stein's method*, Annals of Probability 42(5), 1911-1951 (2014), DOI 10.1214/13-AOP895, compare Gibbs processes using conditional intensities and Stein factors; Proposition 13 includes conditioning loss. Our conditioning identity is not a new general comparison theorem. A canonical matching choice need not yield a hereditary family, so a Gibbs theorem requiring heredity cannot be invoked without checking that hypothesis.

Jaramillo and Melbourne, *Quantitative limit theorems via relative log-concavity*, arXiv:2210.11632v1 (2022), Section 2.1 and Corollary 2.8, treat the scalar size of a uniformly chosen nonempty independent set. The present theorem concerns a positive-weight basis law and its entire defect configuration. No first matroid Poisson-approximation claim is made. The joint statistical experiment of Chapter IV has fixed finite support and multirate nuisance structure; the new finite-size law bound permits growing support but does not automatically extend that experiment theorem to growing nuisance dimension.

## C.3 Matroid structure and algorithms

Anari, Liu, Oveis Gharan and Vinzant, *Log-concave polynomials II: High-dimensional walks and an FPRAS for counting bases of a matroid*, Annals of Mathematics 199(1), 259-299 (2024), DOI 10.4007/annals.2024.199.1.4, and Brändén and Huh, *Lorentzian polynomials*, Annals of Mathematics 192(3), 821-891 (2020), DOI 10.4007/annals.2020.192.3.4, provide broader structural and algorithmic theories. Their established log-concavity supplies the radial consequence in Chapter A and their counting theory supports the algorithms below. The new estimate does not supersede those theories or improve general all-field sampling. It supplies a local-information pressure certificate and one-candidate approximate output in a sharp uniform dilute regime. Chapter B gives the exact oracle and ideal-randomness qualifications.

The all-matroid inequalities Cov(1_B)<=L_C for every positive field, and dimension-free relative covariance from only small unsigned spectral activity, remain unresolved here. Pairwise bounds or a law approximation do not automatically imply them. The degree-controlled, regular/volume, spectral-layer and covariance-algorithm results below have their respective hypotheses and attribution.

## C.4 Evidence limits

The literature comparison uses inspected primary material: Arratia-Goldstein-Gordon's final author-hosted setup and Theorems 1-3; selected Gibbs definitions, Theorems 4/8, Lemma 12 and Proposition 13 in Schuhmacher-Stucki's electronic reprint; Jaramillo-Melbourne's selected relative-log-concavity and scalar-matroid statements; and Akrami-Liu-Raj-Vegh's official metadata and matching theorem. Their full proofs were not exhaustively audited. No later formal publication of the inspected Jaramillo-Melbourne preprint was independently verified. Harris's metadata and extract were available, and the needed elementary argument is supplied here. The Annals papers' official metadata and selected main statements in available author/preprint versions were checked; their final published proofs were not exhaustively audited.

No inspected source supplies Chapter A's all-matroid kappa-controlled pressure estimate. This states the comparison's scope, not exhaustive priority. The net advance is one structural mechanism with its sharpness and information boundary.

# Covariance, information layers, and statistical experiments

## Overview

For a positive product-weight distribution on the bases of an arbitrary finite matroid, we compare its entire covariance with the Laplacian of the fundamental exchange graph at one reference basis. If the maximum exchange ratio is \(\alpha\), the graph degree is at most \(\Delta\), and \(\kappa=\alpha\Delta(\Delta+1)\le 1/1024\), then
\[
(1-256\kappa)L_a\preceq\operatorname{Cov}(\mathbf1_B)
\preceq(1+256\kappa)L_a.
\]
The constants do not depend on rank, dimension, total activity or a positive graph eigenvalue. No representability or negative-dependence hypothesis is needed. The proof identifies bases exactly with compatible connected defect sets and bounds the logarithmic Hessian relative to exchange-edge energy. The cluster expansion is classical; the matroid factorization and relative charge estimate supply the reduction. Uniform matroids show that the degree-square scale and linear error order cannot be improved uniformly. A connected family containing Fano restrictions has diverging total activity and expected defect count while the relative error tends to zero. For complex volume sampling, a separate exact projection identity gives the sharper all-strength comparison \((1+\|T\|_{\mathrm{op}}^2)^{-2}L\preceq\Sigma\preceq L\); it applies to ordinary product-weight bases of every regular matroid.

We also recover and approximate all positive information layers of a rational external field using independence-oracle access. A separating component potential makes each directed layer coefficient the first coefficient ratio of one matroid face. Existing Lorentzian log concavity and weighted-basis sampling then give a simultaneous relative approximation algorithm whose complexity is polynomial in input length, inverse accuracy and logarithmic confidence. It does not sample rare events at the original boundary parameter. The output includes every leading coefficient of the decaying unnormalized covariance eigenvalues. Finally, for fixed finite support we prove two-way, compact-uniform Le Cam convergence of the whole multirate local experiment to independent Gaussian shifts and a critical Poisson experiment. A vanishing pilot sample estimates globally unknown faster fields without asymptotic critical minimax loss, for each fixed bounded loss. Temperature remains exactly confounded with an unrestricted field.

The accompanying foundation establishes every normalized and unnormalized spectral exponent for integer-polymatroid base distributions with arbitrary positive atom coefficients, as well as sharper results for specified graphic and forest families. Algorithmic coefficient claims require product weights and an ordinary matroid; the statistical experiment claims fix dimension and known temperature. These domains are kept distinct.

## 1. The question and its practical mathematical content

A matroid describes a family of admissible subsets of a fixed size, called bases. Spanning trees are one example. Assign a positive weight to each element and sample a basis with probability proportional to the product of its element weights. The covariance of its indicator vector measures how much information the sample carries about small changes in the logarithms of those weights. Near a highly favored basis or a favored face, different information directions can vanish at very different rates. Even a small absolute error can be larger than an entire weak direction.

The fundamental exchange graph is a much smaller object. Its vertices are the elements; an edge joins an element of a chosen basis to an outside element when exchanging the two remains feasible. Each edge records one directly observable local move. Our first question is when this graph approximates every covariance direction with a relative error that remains meaningful on arbitrarily small positive modes. The second is whether all later boundary layers and their coefficients can be computed without waiting to observe rare moves. The third is what a full statistical experiment reveals when the easy directions are unknown along with the critical ones.

The results answer these questions at different levels of generality. They do not identify arbitrary positive weights on bases with element product weights, and they do not transfer determinantal identities to every representable matroid. A model and scope table helps keep those distinctions explicit.

| Result | Distribution and access | Conclusion | Quantitative restriction |
|---|---|---|---|
| Theorem P | Every matroid, positive element product weights; one reference basis | Two-sided relative full covariance, all normalized positive eigenvalues, inverse information | \(\alpha\Delta(\Delta+1)\le1/1024\); no total-activity or positive-gap bound |
| Theorem D | Every complex volume-basis law; ordinary product-weight laws for regular matroids | Exact covariance energy identity; sharp all-strength factors | Lower factor \((1+\|T\|_{\mathrm{op}}^2)^{-2}\) |
| Theorem A1 | Ordinary matroid independence oracle; rational field and positive rational element weights | Exact supports, relative coefficients for all positive layers and all decaying unnormalized covariance eigenvalues | Polynomial bit and oracle complexity; fixed-model boundary coefficients |
| Theorems J1--J3 | Fixed finite support with arbitrary fixed positive atom coefficients | Full local Gaussian--Poisson experiment; adaptive critical minimax inference | Compact parameter sets, known temperature, fixed dimension |
| Foundation, Parts I--II | Integer-polymatroid bases with arbitrary positive atom coefficients | Every normalized and unnormalized spectral exponent from one optimum | Fixed-model comparison constants; supplied optimum in the membership-oracle model |
| Foundation, Parts III, VII--VIII | Specified graphic component models, exchange forests, and graphic hubs | Stronger specialized local-degree estimates and finite-sample graph risks | Their explicitly stated structural and local-degree assumptions |

## 2. From one basis to every covariance direction

Fix a basis \(C\), set \(J=E\setminus C\), and write \(a_{ij}=\rho_j/\rho_i\) on every feasible exchange. The graph Laplacian
\[
L_a=\sum_{ij}a_{ij}(e_j-e_i)(e_j-e_i)^\mathsf T
\]
is easy to construct. Its quadratic form charges a field only for differences across feasible exchange edges. A direction with very small graph energy is precisely the direction for which an absolute covariance estimate would be inadequate.

The proof of Theorem P first considers the connected components of the changed elements \(B\triangle C\) in the fundamental graph. Contraction and deletion show that feasibility factors exactly across these components. Thus an arbitrary matroid basis distribution becomes a hard-core model of connected defects, even when no determinant or negative-correlation representation exists. Distinct matchings with the same endpoints do not create distinct defects. This distinction is essential outside exchange forests.

Classical cluster convergence bounds count interactions among these defects. A further argument charges the Hessian of each cluster to the actual single-exchange quadratic forms. It produces a relative error, rather than an entrywise or absolute operator-norm estimate. The parameter \(\kappa\) controls the local proliferation of connected defects. In a uniform matroid the number of possible two-sided exchanges is large enough that \(\alpha\Delta^2\) is the correct worst-case scale; the sharpness examples concern this scale, not the conservative numerical constant 256.

**Corollary P-alg (a certified local covariance surrogate).** Given an independence oracle, a reference basis \(C\), and positive rational element weights, at most \(r(N-r)\) exchange queries determine \(L_a\), \(\Delta\), \(\alpha\) and \(\kappa\). If \(\kappa\le1/1024\), the resulting matrix is a deterministic relative surrogate for the entire covariance with error at most \(256\kappa\). On its common range with the covariance it also certifies the inverse comparison of Theorem P. Constructing the rational matrix and its exact kernel has polynomial bit complexity. No partition-function oracle is used.

**Proof.** Query each pair \(i\in C,j\notin C\), calculate the indicated rational ratio for feasible pairs, and sum their rank-one matrices. The graph components determine the kernel. Theorem P supplies both inequalities and hence the same kernel; inversion on the common orthogonal complement reverses the inequalities. Every operation uses polynomially many rational additions, multiplications and comparisons on the supplied inputs. This is an algorithmic consequence of the theorem, not a separate general counting method. \(\square\)

## 3. Resolving every positive layer

For a maximum-field basis, exchange gaps determine the hierarchy of information subspaces. Collapse every exchange of gap strictly below a chosen positive level \(\delta\). The remaining information at that level is carried by directed transfers between the collapsed components. Its coefficients add the weights of many bases and need not be observable at a feasible sampling rate in the original distribution.

Theorem A1 isolates one such direction by lowering its source component's field by \(\delta/2\) and raising its destination's field by \(\delta/2\). Exactly the desired gap-\(\delta\) exchanges, together with original zero-gap moves, become zero-gap moves of a new optimal face. This is a single matroid face with an implementable oracle. Its first two coefficient sums are exactly the original face normalizer and the desired layer coefficient times that normalizer. A dyadic tilt balances those two coefficients, making both probabilities bounded below by numerical constants. Published weighted-basis samplers and log concavity then yield relative estimates with polynomial complexity.

The conclusion concerns the coefficients as mathematical limits. It does not give a uniform value of the original temperature at which every growing instance is already close to that limit. Nor does it compute arbitrary atom-weighted polymatroid coefficients. These boundaries avoid conflating a polynomial oracle algorithm with an explicit enumeration of exponentially many input weights.

## 4. What the experiment reveals when nuisance fields are unknown

At sample size \(n\) with \(n\varepsilon^\delta\) of constant order, each faster layer \(\beta<\delta\) contains many effective observations. Its local field has scale \((n\varepsilon^\beta)^{-1/2}\). The critical layer contains finitely many events and retains its Poisson character; slower bounded changes are invisible. Theorem J1 constructs parameter-independent Markov kernels in both directions, so the statement compares whole experiments rather than only limiting moments or likelihoods.

For globally unknown fast fields in a compact set, a pilot uses a vanishing fraction of samples while its effective count at every fast layer still diverges. It therefore estimates the fast nuisance without consuming an appreciable number of critical events. Theorem J3 turns this separation into a uniform oracle-minimax statement for every fixed measurable bounded loss. This is not an assertion that a continuously varying nuisance parameter can be observed exactly in Le Cam distance. The exact temperature-field confounding in J4 also explains why known temperature is a substantive assumption.

## 5. Source boundaries and organization

The exchange-matching principle, matroid components and faces, determinantal covariance identities, cluster expansions, Lorentzian closure, rapid weighted-basis sampling, Gaussian approximation and Poisson limits are established inputs. The individual chapters identify their primary sources and the material actually inspected. In particular, the general matroid sampler is due to Anari, Liu, Oveis Gharan and Vinzant; the Lorentzian framework is due to Brändén and Huh; the cluster criterion is the classical Kotecký--Preiss criterion. The claimed additions are the precise reductions, quantitative relative estimates, complete layer algorithm and joint boundary-experiment conclusions proved here. Originality statements are limited to the inspected primary literature.

Chapters I–IV give complete proofs of P, D, A and J. The Foundation develops the spectral and graphic theory, including its proofs and counterexamples. Its numbering and comparisons are local to those results; a limitation stated there for a particular method does not replace the hypotheses or conclusions of Chapters I–IV. Cross-references within the Foundation use its own Part I--VIII numbering. Chapters I–IV use P, D, A and J labels to prevent ambiguity. Finite checks document particular instances and numerical identities; the universally quantified assertions rest on the written proofs.


---

# Chapter I. Dimension-uniform covariance for all matroids

## 1. Statement

Let \(M\) be an arbitrary finite matroid on \(E\), let \(C\) be a reference basis, and let \(\rho_e>0\). Let \(B\) have the positive product-weight basis distribution and write \(X=\mathbf1_B\), \(\Sigma=\operatorname{Cov}(X)\). The fundamental exchange graph \(H\) has sides \(C\) and \(J=E\setminus C\); an edge \(ij\), with \(i\in C,j\in J\), means that \(C-i+j\) is a basis. Put

\[
 a_{ij}=\rho_j/\rho_i,\quad b_{ij}=e_j-e_i,\quad
 L_a=\sum_{ij\in E(H)}a_{ij}b_{ij}b_{ij}^{\mathsf T},
 \quad \Delta=\max_v\deg_H(v),\quad \alpha=\max_ea_e,
 \quad \kappa=\alpha\Delta(\Delta+1).
\]

If \(H\) has no edges, the unique basis is \(C\), and both \(\Sigma\) and \(L_a\) vanish; set \(\kappa=0\) in that case.

**Theorem P (all matroids, dilute local geometry).** If
\(\kappa\le1/1024\), then

\[
 \boxed{(1-256\kappa)L_a\preceq\Sigma
        \preceq(1+256\kappa)L_a.}
 \tag{P1}
\]

The constants are independent of dimension, rank, the total exchange activity \(S=\sum_ea_e\), the number of defects, and every positive eigenvalue of \(L_a\). Representability, negative dependence, real stability, and a forest exchange graph are not assumed. In particular the theorem applies to nonrepresentable matroids. The constants are conservative. The dependence on the scale \(\alpha\Delta^2\) has the correct uniform worst-case order: both its linear error order and its degree exponent are sharp in the precise senses proved in Section 8.

The new ingredient is an exact connected-defect representation followed by a relative quadratic-form estimate. The hard-core cluster expansion and its rooted-tree bound are classical tools. They are stated with the needed proof below; no claim is made to have invented the Kotecký--Preiss method.

## 2. Exact factorization of defect components

For \(I\subset C,T\subset J\), define the minor

\[
 M_{I,T}=M/(C\setminus I)\setminus(J\setminus T).
\]

Its ground set is \(I\cup T\), its reference basis is \(I\), and its fundamental exchange graph is exactly \(H[I\cup T]\). Indeed
\((I-i+j)\) is a basis of the minor if and only if \(C-i+j\) is a basis of \(M\).

We use the standard component fact, including isolated loops and coloops: the connected components of a fundamental exchange graph are the direct-sum components of its matroid. One proof is as follows. For each graph component \(A\), every nonreference element of \(A\) is spanned by the reference elements in \(A\), by its fundamental circuit. Hence \(r(A)=|C\cap A|\), and these ranks add to \(r(M)\). Rank additivity over this partition is precisely the direct-sum criterion. Conversely each exchange joins elements of a circuit, so it cannot join distinct matroid components. This also proves the fact for the minor just defined.

Consequently, if \(U=I\cup T\) has graph components \(\gamma\), then \(C-I+T\) is a basis if and only if, on each \(\gamma\), the selected nonreference elements \(T\cap\gamma\) form a basis of that component of \(M_{I,T}\). In particular every such component has
\(|I\cap\gamma|=|T\cap\gamma|\). Contracting the reference bases of the other direct-sum components shows that this local condition is equivalent to

\[
 C-(I\cap\gamma)+(T\cap\gamma)\text{ being a basis of }M.
 \tag{P2}
\]

A **polymer** is a nonempty vertex set \(\gamma=I_\gamma\cup T_\gamma\) such that \(H[\gamma]\) is connected and \(C-I_\gamma+T_\gamma\) is a basis, with \(I_\gamma\subset C,T_\gamma\subset J\). Write

\[
 k_\gamma=|I_\gamma|=|T_\gamma|\ge1,
 \quad z_\gamma=\frac{\prod_{j\in T_\gamma}\rho_j}
                       {\prod_{i\in I_\gamma}\rho_i},
 \quad v_\gamma=\mathbf1_{T_\gamma}-\mathbf1_{I_\gamma}.
\]

Two polymers are incompatible if they intersect or an edge of \(H\) joins them. A polymer is incompatible with itself. The preceding minor decomposition proves a bijection

\[
 \{\text{bases }B\}
 \longleftrightarrow
 \{\text{pairwise compatible polymer collections}\},
 \tag{P3}
\]

by taking the connected components of \(H[B\triangle C]\). Conversely a compatible collection has exactly those connected components; (P2) and the direct-sum decomposition reconstruct its basis. This is a bijection of endpoint sets, not a count of exchange matchings. It therefore remains valid when several matchings have the same endpoints.

Weights and displacements factor exactly. Thus the relative basis partition function is the hard-core polymer partition function

\[
 Z=\frac{\sum_B\rho_B}{\rho_C}
   =\sum_{\mathcal A\ {\rm compatible}}\prod_{\gamma\in\mathcal A}z_\gamma,
 \qquad X-\mathbf1_C=\sum_{\gamma\in\mathcal A}v_\gamma.
 \tag{P4}
\]

## 3. Matchings and connected-set estimates

For each polymer, fix one perfect matching \(M_\gamma\) from \(T_\gamma\) to \(I_\gamma\) using edges of \(H[\gamma]\). Such a matching exists by the ordinary matroid exchange matching lemma. For completeness, the fundamental circuits of any subset \(Q\subset T_\gamma\) show that \(Q\) lies in the closure of \((C\setminus I_\gamma)\cup N(Q)\), where \(N(Q)\subset I_\gamma\) consists of its exchange neighbors. The independence of \((C\setminus I_\gamma)\cup Q\) gives \(|Q|\le|N(Q)|\); Hall's theorem applies. The chosen matching gives

\[
 z_\gamma=\prod_{e\in M_\gamma}a_e\le\alpha^{k_\gamma},
 \qquad v_\gamma=\sum_{e\in M_\gamma}b_e.
 \tag{P5}
\]

If the chosen matching contains a specified edge \(e\), the stronger bound is
\(z_\gamma\le a_e\alpha^{k_\gamma-1}\).

In a graph of maximum degree \(\Delta\ge1\), the number of connected vertex sets of size \(n\) containing a specified vertex is at most \((4\Delta)^{n-1}\). The number containing both endpoints of a specified edge is at most

\[
 4(4\Delta)^{n-2},\qquad n\ge2.
 \tag{P6}
\]

To verify both estimates, choose a spanning tree of the connected set and order its children after rooting it at the specified vertex. There are at most \(4^{n-1}\) rooted plane-tree shapes and at most \(\Delta^{n-1}\) choices of neighboring labels. If an edge is specified, choose a spanning tree containing that edge and order its other endpoint as the first child of the root. Its label is fixed, leaving at most \(\Delta^{n-2}\) choices. These encodings may count invalid embeddings or the same set many times, which only strengthens the upper bounds. For a two-vertex polymer containing a specified edge there is exactly one possibility, namely that edge; this sharper fact will be used separately.

## 4. The classical rooted cluster estimate in the form used here

Consider any finite hard-core polymer family with self-incompatibility. For an ordered tuple \(\boldsymbol\gamma=(\gamma_1,\ldots,\gamma_n)\), let \(G(\boldsymbol\gamma)\) be its incompatibility graph on the labeled positions \([n]\), and set

\[
 \phi(\boldsymbol\gamma)=
 \sum_{F\subset G(\boldsymbol\gamma)\atop F\ {\rm connected\ spanning}}
 (-1)^{|E(F)|},\qquad \phi(\gamma)=1.
\]

For nonnegative majorant activities \(y_\gamma\), define the pinned series

\[
 T_y(\gamma_0)=\sum_{n\ge1}\frac1{(n-1)!}
 \sum_{\gamma_2,\ldots,\gamma_n}
 |\phi(\gamma_0,\gamma_2,\ldots,\gamma_n)|
 \prod_{i=2}^ny_{\gamma_i}.
 \tag{P7}
\]

**Rooted cluster bound.** If nonnegative \(b(\gamma)\) satisfy

\[
 \sum_{\gamma\text{ incompatible with }\gamma_0}
 y_\gamma e^{b(\gamma)}\le b(\gamma_0)
 \quad\text{for every }\gamma_0,
 \tag{P8}
\]

then \(T_y(\gamma_0)\le e^{b(\gamma_0)}\). The part of (P7) with \(n\ge2\) is at most \(e^{b(\gamma_0)}-1\).

Here is the tree argument behind this standard bound. For every finite incompatibility graph the absolute connected alternating sum \(|\phi|\) is at most the number of its spanning trees. This follows by deletion--contraction: the coefficient has sign \((-1)^{n-1}\), and its nonnegative magnitude adds under deletion--contraction, with a bridge reducing to contraction. The spanning-tree count has the same recurrence; suppressing any parallel edges created by contraction can only reduce that count. Induction from a one-vertex graph proves the inequality and sign statement. Thus (P7) is bounded by its rooted labeled-tree series. The latter is generated by attaching an unordered collection of rooted branches; its depth-truncated sums satisfy

\[
 F_0(\gamma)=1,\qquad
 F_{h+1}(\gamma_0)=
 \exp\left(\sum_{\gamma\text{ incompatible with }\gamma_0}
                     y_\gamma F_h(\gamma)\right).
\]

Condition (P8) inductively gives \(F_h(\gamma)\le e^{b(\gamma)}\). Taking the increasing limit proves the pinned bound. The logarithm of the partition function is the Mayer series

\[
 \log Z=\sum_{n\ge1}\frac1{n!}
 \sum_{\gamma_1,\ldots,\gamma_n}
 \phi(\boldsymbol\gamma)\prod_{i=1}^nz_{\gamma_i}.
 \tag{P9}
\]

The formal identity follows by partitioning graphs into connected components. Absolute convergence from the pinned bound justifies it at \(|z_\gamma|\le y_\gamma\), first as a power series and then by continuity from zero. In the application below the majorants contain an exponential reserve in polymer size, so differentiation in a fixed external-field direction is justified as well.

This is the Kotecký--Preiss criterion, not a new cluster-expansion theorem. The original source is R. Kotecký and D. Preiss, *Cluster expansion for abstract polymer models*, Communications in Mathematical Physics **103** (1986), 491–498, DOI [10.1007/BF01211762](https://doi.org/10.1007/BF01211762). The primary publisher metadata and abstract were verified. The pinned expansion, self-incompatibility convention and this convergence bound were also checked in Section 2, equations (2.3), (2.7), (2.12) and (2.14), of R. Fernández and A. Procacci, *Cluster Expansion for Abstract Polymer Models. New Bounds from an Old Approach*, DOI [10.1007/s00220-007-0279-2](https://doi.org/10.1007/s00220-007-0279-2), [author-hosted full text](https://webspace.science.uu.nl/~ferna107/papers/ferpro07.pdf).

## 5. Checking convergence with an exponential reserve

Assume \(0<\kappa\le1/1024\). Define

\[
 s=16\kappa,\quad b(\gamma)=s|\gamma|=2sk_\gamma,
 \quad y_\gamma=z_\gamma e^{k_\gamma},
 \quad E_0=e^{1+2s},\quad r_0=16\Delta^2\alpha E_0.
\]

Then \(2s\le1/32\), \(e^{2s}\le32/31\), \(E_0<3\), and
\(r_0\le48\kappa\le3/64\). By (P5)--(P6), at each vertex \(v\),

\[
 \sum_{\gamma\ni v}y_\gamma e^{b(\gamma)}
 \le\sum_{k\ge1}(4\Delta)^{2k-1}\alpha^kE_0^k
 =\frac{4\Delta\alpha E_0}{1-r_0}.
 \tag{P10}
\]

Every polymer incompatible with \(\gamma_0\) meets its closed graph neighborhood, which contains at most \((\Delta+1)|\gamma_0|\) vertices. Hence

\[
 \sum_{\gamma\text{ incompatible with }\gamma_0}
 y_\gamma e^{b(\gamma)}
 \le |\gamma_0|\frac{4\kappa E_0}{1-r_0}
 \le |\gamma_0|\frac{12\kappa}{1-48\kappa}
 \le16\kappa|\gamma_0|=b(\gamma_0).
 \tag{P11}
\]

The last inequality uses \(48\kappa\le3/64\). Thus the rooted bound holds for the inflated activities \(y\), including self-incompatibility. No number of polymers or dimension occurs in it.

## 6. A relative Hessian estimate by charging to exchange edges

Fix \(u\in\mathbb R^E\) and perturb the element weights to \(\rho_e e^{\theta u_e}\). The polymer weight is multiplied by \(e^{\theta u\cdot v_\gamma}\). Therefore

\[
 \frac{d^2}{d\theta^2}\log Z(\theta)\bigg|_{\theta=0}
 =u^{\mathsf T}\Sigma u.
\]

The \(n=1,k_\gamma=1\) terms in (P9) are precisely
\(\sum_ea_e e^{\theta u\cdot b_e}\), whose second derivative is \(u^{\mathsf T}L_au\). We bound every other term absolutely.

For a cluster tuple put \(K=\sum_i k_{\gamma_i}\) and \(d_e=u\cdot b_e\). The fixed matching representation (P5) gives

\[
 \left(u\cdot\sum_i v_{\gamma_i}\right)^2
 \le K\sum_i\sum_{e\in M_{\gamma_i}}d_e^2.
 \tag{P12}
\]

The elementary inequality \(K\le e^{K-1}\), valid for every integer \(K\ge1\), is crucial. It gives the **global factor \(e^{-1}\)**:

\[
 K\prod_i z_{\gamma_i}\le e^{-1}\prod_i y_{\gamma_i}.
 \tag{P13}
\]

Rooting a tuple at an occurrence of an exchange edge in a chosen matching cancels the factor \(n\) in \(n!\). For each edge \(e\), its coefficient in the absolute Hessian remainder is at most

\[
 e^{-1}y_e\bigl(T_y(e)-1\bigr)
 +e^{-1}\sum_{\gamma:\ k_\gamma\ge2,\ e\in M_\gamma}
       y_\gamma T_y(\gamma).
 \tag{P14}
\]

In this expression the one-edge polymer is denoted by \(e\); its activity is \(z_e=a_e\), so \(y_e=e a_e\). The first term excludes its single-vertex cluster, already present in \(L_a\). Repetitions of a polymer in a cluster are handled by the ordered tuple and the marked occurrence, so no additional multiplicity assumption is used.

The rooted bound and (P6) imply

\[
 e^{-1}y_e(T_y(e)-1)
 \le a_e(e^{2s}-1),
\]

and

\[
\begin{aligned}
 e^{-1}\sum_{\gamma:k_\gamma\ge2,e\in M_\gamma}y_\gamma T_y(\gamma)
 &\le e^{-1}\sum_{k\ge2}4(4\Delta)^{2k-2}
       a_e\alpha^{k-1}E_0^k\\
 &=4a_e e^{2s}\frac{r_0}{1-r_0}.
\end{aligned}
 \tag{P15}
\]

The factor \(e^{-1}\) in (P13) is retained in both terms; in particular it changes \(E_0\) to \(e^{2s}\) outside the geometric series in (P15). Combining the estimates gives

\[
 \left|u^{\mathsf T}(\Sigma-L_a)u\right|
 \le\left[e^{2s}-1+4e^{2s}\frac{r_0}{1-r_0}\right]
        \sum_e a_ed_e^2.
 \tag{P16}
\]

For the stated range,

\[
 e^{2s}-1\le\frac{1024}{31}\kappa,
 \qquad
 4e^{2s}\frac{r_0}{1-r_0}
 \le\frac{393216}{1891}\kappa.
\]

The sum of these rational constants is less than \(241\), hence less than \(256\). This proves (P1).

To justify the differentiations explicitly, \(|u\cdot v_\gamma|\le2k_\gamma\|u\|_\infty\). A sufficiently small complex neighborhood of \(\theta=0\) therefore uses only part of the reserve \(e^{k_\gamma}\). The differentiated sums are dominated by the pinned bound with the remaining exponential reserve, or directly by (P12)--(P15). They converge absolutely. There is no interchange of an unbounded dimension limit with a finite-model expansion in this proof.

## 7. All normalized modes, inverse information, and a connected nonregular family

Set \(\epsilon=256\kappa\le1/4\). After removing deterministic coordinates, let \(D_a=\operatorname{diag}(L_a)\), \(D_\Sigma=\operatorname{diag}(\Sigma)\), and define the corresponding variance-normalized matrices. (P1) gives both quadratic-form and diagonal bounds. Generalized Rayleigh min--max yields, for every ordered positive eigenvalue,

\[
 \frac{1-\epsilon}{1+\epsilon}\lambda_k(D_a^{-1/2}L_aD_a^{-1/2})
 \le\lambda_k(D_\Sigma^{-1/2}\Sigma D_\Sigma^{-1/2})
 \le\frac{1+\epsilon}{1-\epsilon}\lambda_k(D_a^{-1/2}L_aD_a^{-1/2}).
 \tag{P17}
\]

The common unnormalized kernel is preserved, and on its orthogonal complement

\[
 (1+\epsilon)^{-1}L_a^+\preceq\Sigma^+
 \preceq(1-\epsilon)^{-1}L_a^+.
 \tag{P18}
\]

The normalized kernels may move with the marginal variances, so (P17) is an eigenvalue statement rather than an untransported normalized Loewner comparison. No lower bound on an individual variance or positive graph eigenvalue is imposed.

There are connected nonregular examples with \(S\to\infty\) in this regime. Over \(\mathbb F_2\), take \(r=3m\) identity reference columns. On each consecutive block of three rows add the four nonidentity nonzero binary columns

\[
 (1,1,0)^\mathsf T,\quad(1,0,1)^\mathsf T,\quad
 (0,1,1)^\mathsf T,\quad(1,1,1)^\mathsf T.
\]

For each consecutive pair of blocks also add one column with a one on the last row of the first block and the first row of the next block. The fundamental exchange graph is connected, has \(11m-2\) edges, and has maximum degree at most five. The represented matroid is connected, and its restriction to any one block is the Fano matroid, so the family is nonregular. To recall the obstruction without relying on terminology, a real representation of one Fano block, normalized on its three reference columns, would have nonreference columns \((a,b,0),(c,0,d),(0,e,f),(g,h,k)\) with all displayed coordinates nonzero. The three lines through the last column give \(h/k=e/f\), \(g/k=c/d\), and \(g/h=a/b\), hence \(aed=bcf\). The line formed by the first three nonreference columns gives \(aed=-bcf\), impossible over the reals. Thus the block is not real-representable and in particular not regular. Set all reference weights to one and all other weights to \(a_m>0\). Every exchange activity is \(a_m\), with

\[
 \kappa_m\le30a_m,\qquad S_m=(11m-2)a_m.
\]

For instance, \(a_m=m^{-1/2}/10^5\) satisfies the theorem for every positive integer \(m\), has \(\kappa_m\to0\), and has \(S_m\to\infty\). If \(K=|B\setminus C|\), then

\[
 \mathbb EK\ge\sum_{j\notin C}\operatorname{Var}(X_j)
 \ge(1-256\kappa_m)S_m\longrightarrow\infty.
\]

Thus the theorem genuinely permits an unbounded defect population in connected nonregular models. It is not a rare-event estimate based on \(\Pr(B=C)\) remaining positive.

## 8. Sharpness of the degree scale and the error order

Take the uniform matroid \(U_{r,2r}\), put weight one on the reference elements and weight \(a\) on all others. Then \(H=K_{r,r}\), \(\Delta=r\), \(\alpha=a\), and

\[
 \Pr(K=k)=\frac{\binom rk^2a^k}{Z_r(a)},\qquad
 Z_r(a)=\sum_{k=0}^r\binom rk^2a^k.
 \tag{P19}
\]

Each coordinate has defect probability \(p=\mathbb EK/r\), so

\[
 \frac{\operatorname{Var}(X_v)}{(L_a)_{vv}}
 =\frac{\mathbb EK(1-\mathbb EK/r)}{r^2a}.
 \tag{P20}
\]

Fix \(c>0\) and set \(a=c/r^2\). For each fixed \(k\),
\(\binom rk^2(c/r^2)^k\to c^k/(k!)^2\), and the left side is bounded by the right side. Dominated convergence also holds after multiplication by \(k\). Write

\[
 F(c)=\sum_{k\ge0}\frac{c^k}{(k!)^2}.
\]

Then \(\mathbb EK\to cF'(c)/F(c)\), while \(\kappa\to c\). Equation (P20) tends to

\[
 \frac{F'(c)}{F(c)}<1.
 \tag{P21}
\]

The strict inequality follows term by term from
\(F'(c)=\sum_{k\ge0}c^k/[k!(k+1)!]\), since the coefficients are strictly smaller from \(k=1\) onward. Expansion at zero gives

\[
 \frac{F'(c)}{F(c)}=1-\frac c2+O(c^2).
 \tag{P22}
\]

Consequently the worst-case relative error for arbitrarily small \(\kappa\) cannot be \(o(\kappa)\). This does not assert optimality of the numerical constant 256.

The degree exponent two is also necessary uniformly. Given any \(\sigma>0\), choose
\(\max\{1,2-\sigma\}< p_0<2\) and set \(a=r^{-p_0}\). The exact adjacent-probability recurrence from (P19) gives

\[
 \mathbb EK^2=a\,\mathbb E(r-K)^2\le ar^2,
 \qquad\mathbb EK\le r\sqrt a.
\]

Therefore

\[
 \alpha\Delta^{2-\sigma}\to0,\qquad
 \max_v\sum_{e\ni v}a_e=r a\to0,
 \qquad
 \frac{\operatorname{Var}(X_v)}{(L_a)_{vv}}
 \le\frac1{r\sqrt a}=r^{p_0/2-1}\to0.
 \tag{P23}
\]

Thus replacing the sufficient scale by \(\alpha\Delta^{2-\sigma}\to0\), for any fixed \(\sigma>0\), cannot give a universal relative lower factor tending to one, or even a positive dimension-independent lower factor along these examples. The new theorem does not revive the previously disproved small-local-activity conjecture.

## 9. Precise scope of the advance

Part VII of the Foundation proves a full-class total-activity bound and a small-local-activity theorem only when the fundamental graph is a forest. The present theorem gives a dimension-uniform relative covariance estimate for the full matroid class under an explicit maximum-activity/graph-degree condition, with the correct worst-case degree and error scales. It covers arbitrary cycles and matching multiplicities, preserves all covariance directions and normalized modes, and permits growing connected nonregular models with an unbounded expected defect count.

The sufficient condition based solely on \(\|W\|_{\rm op}^2\), with \(W_{ij}=\sqrt{a_{ij}}\), remains open for arbitrary inhomogeneous matroids in this note. The present theorem does not prove the unconditional full-class upper inequality \(\Sigma\preceq L_a\). The cluster method, Hall matching, fundamental-minor decomposition and tree counting are existing tools; the contribution here is the exact basis-law polymer reduction and its proved relative information consequence.


---

# Chapter II. Exact volume-sampling and regular-matroid geometry

The identities and inequalities below have elementary proofs. The exploratory question in the final section is not asserted as a theorem.

## 1. Statement, including the regular-matroid specialization

Let \(V\) be a full-row-rank complex \(r\times N\) matrix. Let \(C\) be an \(r\)-element set such that \(V_C\) is nonsingular, and write \(J=[N]\setminus C\). Give each ground element a positive weight \(\rho_e\). On the nonsingular column bases define

\[
 \Pr(B)=\frac{|\det V_B|^2\prod_{e\in B}\rho_e}
 {\sum_{|D|=r}|\det V_D|^2\prod_{e\in D}\rho_e}.
\]

Put \(X=\mathbf1_B\), \(\Sigma=\operatorname{Cov}(X)\),

\[
 A=V_C^{-1}V_J,\qquad
 T=\operatorname{diag}(\rho_C)^{-1/2}A\operatorname{diag}(\rho_J)^{1/2},
 \qquad \delta=\|T\|_{\rm op}^{2}.
\]

The exact single-exchange weight relative to \(C\) is

\[
 a_{ij}=|T_{ij}|^2=|A_{ij}|^2\rho_j/\rho_i
 \quad(i\in C,\ j\in J).
\]

Zeros are allowed; write

\[
 L=\sum_{i\in C,j\in J}a_{ij}(e_j-e_i)(e_j-e_i)^\mathsf T.
\]

**Theorem D1 (all directions, all strengths).** For every such model,

\[
 \boxed{(1+\delta)^{-2}L\preceq\Sigma\preceq L.}
 \tag{D1}
\]

Neither constant depends on dimension, rank, the number of defects, the total activity \(\sum a_{ij}\), or a positive eigenvalue of \(L\). The lower factor is sharp for every prescribed \(\delta>0\). The upper factor \(1\) is sharp uniformly. The reference basis need not maximize the weights.

For a regular matroid choose a real totally unimodular representation \(V\). All nonzero maximal minors have modulus one; the displayed distribution is exactly its positive product-weight basis law. The normalized representation \([I,A]\) also has all square minors in \(\{0,\pm1\}\), because any such minor is, up to sign, the maximal minor for the corresponding exchange of the reference columns. In particular \(A_{ij}\in\{0,\pm1\}\), with a nonzero entry exactly on a legal fundamental exchange. Thus \(L\) is precisely the original single-exchange activity Laplacian \(L_a\), and D1 applies to **all finite regular matroids**, including all graphic and cographic matroids, with arbitrary positive weights. No hub construction or acyclic exchange graph is required.

More generally D1 applies to every fixed-rank determinantal/volume basis model, with its actual determinant-weighted single-exchange activities. It does not identify a general represented matroid's ordinary product-weight law with volume sampling: unequal nonzero maximal minors change that law.

## 2. Exact energy identity

Reorder the columns so that \(C\) comes first. Multiplication on the left by a nonsingular matrix does not change normalized determinant probabilities. After absorbing the positive column weights and normalizing the reference columns, the matrix defining the law is \([I,T]\). Set

\[
 G=I_r+TT^*,\quad H=I_{N-r}+T^*T,
 \quad Q=\begin{bmatrix}I_r\\T^*\end{bmatrix}G^{-1/2},
 \quad R=\begin{bmatrix}-T\\I_{N-r}\end{bmatrix}H^{-1/2}.
\]

Then \(Q^*Q=I_r\), \(R^*R=I_{N-r}\), \(Q^*R=0\), and \([Q,R]\) is unitary. The projection kernel of the basis law is \(K=QQ^*\).

For real \(u\in\mathbb R^N\), put \(U_C=\operatorname{diag}(u_C)\), \(U_J=\operatorname{diag}(u_J)\). The exact identity is

\[
 \boxed{
 u^\mathsf T\Sigma u
 =\left\|H^{-1/2}(U_JT^*-T^*U_C)G^{-1/2}\right\|_F^2.}
 \tag{D2}
\]

This is a coordinate form of the classical projection-DPP variance identity, rather than a claim to have invented that identity.

### Proof from the determinant normalizer

Cauchy--Binet gives the normalizer \(\det(I+TT^*)\). If \(W=\operatorname{diag}(z_1,\ldots,z_N)\), the probability generating function is

\[
 \mathbb E\prod_e z_e^{X_e}
 =\frac{\det([I,T]W[I,T]^*)}{\det([I,T][I,T]^*)}.
\]

Differentiate this finite polynomial at \(z=\mathbf1\). The first derivative gives \(\mathbb E X_e=K_{ee}\). For distinct \(e,f\), the second derivative gives
\(\mathbb E X_eX_f=K_{ee}K_{ff}-|K_{ef}|^2\). Since \(X_e^2=X_e\),

\[
 \operatorname{Var}(\textstyle\sum_e u_eX_e)
 =\operatorname{tr}(KU^2)-\operatorname{tr}(KUKU),
 \quad U=\operatorname{diag}(u).
\]

Because \(K\) is an orthogonal projection this equals
\(\|(I-K)UK\|_F^2=\|R^*UQ\|_F^2\). Direct block multiplication yields

\[
 R^*UQ=H^{-1/2}(U_JT^*-T^*U_C)G^{-1/2},
\]

which proves D2. The argument is valid for complex \(V,T\), although \(u,X,\Sigma,L\) are real.

### Proof of D1

The eigenvalues of both \(G\) and \(H\) lie in \([1,1+\delta]\). For every rectangular complex matrix \(E\),

\[
 (1+\delta)^{-2}\|E\|_F^2
 \le \|H^{-1/2}EG^{-1/2}\|_F^2
 \le \|E\|_F^2.
\]

Apply this with \(E=U_JT^*-T^*U_C\). Its squared Frobenius norm is

\[
 \sum_{i,j}|T_{ij}|^2(u_j-u_i)^2=u^\mathsf TL u.
\]

D2 therefore proves D1 for every real \(u\), including directions in the common kernel. There is no additive perturbation step and no division by a graph spectral gap.

## 3. Sharpness and a computable condition without signed representation data

For the rank-one, two-element regular matroid, let \(T=[\sqrt a]\). Then \(\delta=a\) and

\[
 \Sigma=\frac{a}{(1+a)^2}
 \begin{bmatrix}1&-1\\-1&1\end{bmatrix}
 =(1+\delta)^{-2}L.
\]

Thus the lower factor in D1 is optimal as a function of \(\delta\) over the whole stated class. Letting \(a\downarrow0\) shows that no uniform upper factor smaller than one can hold. It also shows that the small-\(\delta\) lower relative error \(2\delta+O(\delta^2)\) cannot be improved in order or in its leading universal constant.

Let \(W=(|T_{ij}|)\) and \(\bar\delta=\|W\|_{\rm op}^{2}\). Since
\(|Tx|\le W|x|\) coordinatewise, \(\delta\le\bar\delta\), and consequently

\[
 (1+\bar\delta)^{-2}L\preceq\Sigma\preceq L.
 \tag{D3}
\]

For regular matroids \(W_{ij}=\sqrt{\rho_j/\rho_i}\) on the legal exchange graph and zero otherwise. It is obtainable from that graph and the element weights, even when a signed representation is not supplied. The sufficient condition \(\bar\delta\to0\) is strictly distinct from small total activity: disjoint copies of fixed sparse exchange patterns, or connected bounded-degree graphic examples, may have \(\sum a_{ij}\to\infty\) while \(\bar\delta\to0\). The norm condition is not claimed necessary for every individual model.

## 4. Every normalized mode

Remove deterministic coordinates. Then \(D_L=\operatorname{diag}(L)\) and \(D_\Sigma=\operatorname{diag}(\Sigma)\) are positive diagonal. Let

\[
 R_L=D_L^{-1/2}LD_L^{-1/2},\qquad
 R_\Sigma=D_\Sigma^{-1/2}\Sigma D_\Sigma^{-1/2},
 \qquad \ell=(1+\delta)^{-2}.
\]

**Corollary D4.** The matrices have the same nullity. For every ordered positive eigenvalue,

\[
 \ell\lambda_k(R_L)
 \le\lambda_k(R_\Sigma)
 \le\ell^{-1}\lambda_k(R_L).
 \tag{D4}
\]

**Proof.** D1 gives \(\ell L\preceq\Sigma\preceq L\) and, by coordinate evaluation, \(\ell D_L\preceq D_\Sigma\preceq D_L\). For every nonzero real \(v\), the generalized Rayleigh quotients satisfy

\[
 \ell\frac{v^\mathsf TLv}{v^\mathsf TD_Lv}
 \le\frac{v^\mathsf T\Sigma v}{v^\mathsf TD_\Sigma v}
 \le\ell^{-1}\frac{v^\mathsf TLv}{v^\mathsf TD_Lv}.
\]

Generalized min--max proves the ordered inequalities, including the zero eigenvalues. The two Euclidean normalized kernels need not coincide; no same-coordinate normalized Loewner statement is made. The claim imposes no lower bound on the smallest marginal variance or positive eigenvalue. For unnormalized matrices, D1 also gives the matching pseudoinverse comparison on their common orthogonal complement, \(L^+\preceq\Sigma^+\preceq\ell^{-1}L^+\).

## 5. Prior methods and contribution boundary

Projection determinantal measures, Cauchy--Binet, transfer-current representations of spanning trees, and the covariance identity are classical. A primary reference is R. Lyons, *Determinantal probability measures*, Publications Mathématiques de l'IHÉS **98** (2003), 167–212, DOI 10.1007/s10240-003-0016-0. Finite searching cannot certify global priority. The contribution asserted here is the complete finite-strength comparison D1 in the full volume-basis class, its sharp scalar condition, and the simultaneous generalized-spectrum corollary.

## 6. General-matroid problem still under investigation

For an arbitrary positive product-weight matroid, define \(W_{ij}=\sqrt{\rho_j/\rho_i}\) on its fundamental exchange graph. The claim that \(\|W\|_{\rm op}\to0\) universally forces a two-sided dimension-uniform covariance approximation is not proved here. The uniform-matroid obstruction in Part VII of the Foundation has \(\|W\|_{\rm op}^{2}=S\), so it does not refute such a condition. The determinant argument cannot be transferred to arbitrary matroids by simply assigning a matrix to their exchange graph: nonzero maximal minors and the actual basis weights would no longer agree. Likewise the DPP upper inequality \(\Sigma\preceq L\) is not asserted for arbitrary matroids.


---

# Chapter III. Coefficients of every positive information layer

## Scope

This note gives complete proofs for an additional general-matroid algorithmic result. It concerns positive product weights and an independence oracle, not arbitrary supplied weights on exponentially many individual bases. Its output is every positive-energy information graph and its conductances, with simultaneous relative guarantees. It does not claim a new general matroid sampler. The sampling and coefficient-log-concavity inputs are explicitly the existing Anari--Liu--Oveis Gharan--Vinzant and Brändén--Huh theorems.

The Foundation computes every spectral exponent from one optimal basis. It also approximates conductances for a single cyclic-flat boundary. The new point is a separating objective that isolates any directed transfer at any positive layer of an arbitrary, possibly tied and multilevel, external field as a **one-matroid face**. This removes both rare sampling at the original boundary parameter and the need to impose a general two-matroid intersection constraint for these coefficients.

## 1. Definitions and result

Let M be a finite matroid of rank r on a labelled ground set E, |E|=N. Let w in Q^E, and let q_i be positive rational element weights. Fix a maximum-w basis C. Write

    h(B)=w(C)-w(B),       q_B=product_(i in B) q_i,
    Z_0=sum_(h(B)=0) q_B.

On the fundamental exchange graph H_C, an edge ij has i in C, j outside C, C-i+j a basis, gap d_ij=w_i-w_j>=0, and direction i to j. Fix delta>0 that occurs as an edge gap. Let A_1,...,A_m be the connected components of the undirected subgraph of edges with gap strictly less than delta. For a basis B put

    z_g(B)=|B intersect A_g|-|C intersect A_g|.

For distinct components a,b define

    g_ab(delta) = (1/Z_0) sum_(h(B)=delta, z(B)=e_b-e_a) q_B.       (A1)

The directed graph includes only positive coefficients. Opposite orientations, when both exist, are kept separately for statistical purposes and added when forming the symmetric Laplacian

    L_delta=sum_(a!=b) g_ab(delta)(e_b-e_a)(e_b-e_a)^T.             (A2)

Let S_delta=diag(|A_1|,...,|A_m|) and G_delta=S_delta^(-1/2)L_delta S_delta^(-1/2).

**Theorem A1 (every positive layer, without rare-event sampling).** Given an independence oracle for M and the rational data w,q, there is a randomized algorithm that, for 0< eta,zeta<1/2:

1. reports the support of every graph (A1) exactly;
2. produces estimates of every positive g_ab(delta) simultaneously within a factor 1 plus or minus eta with probability at least 1-zeta;
3. consequently returns matrices satisfying

       (1-eta)L_delta <= Lhat_delta <= (1+eta)L_delta

   simultaneously for all positive layers, and the same comparison after the S_delta normalization;
4. approximates, with the same relative guarantee, every leading coefficient of every **decaying unnormalized covariance eigenvalue** of the law proportional to q_B epsilon^{h(B)}.

Its running time and independence-oracle complexity are polynomial in N, the binary input length, eta^(-1), and log(zeta^(-1)). They do not depend on an original epsilon, the probability of a delta-energy event under that epsilon, the smallest positive graph eigenvalue, or the reciprocal of a positive conductance. The exact support/exponent preprocessing uses O(N^2) independence queries; the additional approximation phase uses polynomially many further queries. The coefficient algorithm does not promise that the O(N^2) support bound is also the total sampling cost.

The theorem leaves the nondecaying optimal-face covariance and arbitrary-coefficient integer-polymatroid counting outside its coefficient-approximation claim. The full prior exponent results for those models remain unchanged.

## 2. The exchange filtration, stated with its proof

For any basis B there is a matching between B\C and C\B, each matched pair (i,j) satisfying C-i+j in B(M). To prove this, take T subset B\C. Each j in T belongs to the closure of its fundamental-circuit neighbours in C. If A(T) denotes neighbours lying in C\B, then T is contained in the closure of (B intersect C) union A(T). The set (B intersect C) union T is independent. Taking ranks proves |T|<=|A(T)|, so Hall's theorem supplies a perfect matching. Fix an arbitrary such matching for each B. Then

    1_B-1_C=sum_(matched ij)(e_j-e_i),
    h(B)=sum_(matched ij)d_ij.                                  (A3)

All these gaps are nonnegative. It follows that the span of displacements of energy at most t equals the span of exchange differences with gap at most t. For t< delta these differences have zero component sums on every A_g. If h(B)=delta, its projected displacement is either zero or one transfer e_b-e_a: any matching containing a gap delta has exactly one such gap and all other gaps zero; otherwise every matching gap is less than delta and every projected term vanishes.

In particular g_ab(delta)>0 if and only if a gap-delta exchange at C goes from A_a to A_b. This is true for the chosen arbitrary optimum C, not just a specially selected one. Greedy optimization finds C; checking at most r(N-r) exchanges identifies H_C, all gaps, all sublevel partitions, and every support. There are at most r(N-r) distinct directed layer/component triples: every triple is witnessed by an exchange edge at its own gap. Ties can only reduce the count.

## 3. A separating objective for a single directed layer edge

Fix a supported triple (delta,a,b). Define a component potential

    phi_a=-delta/2,   phi_b=delta/2,   phi_g=0 otherwise,
    w'_i=w_i+phi_g for i in A_g.                                (A4)

For a fundamental exchange ij from component g to component k, its new gap is

    d'_ij=d_ij+phi_g-phi_k.                                    (A5)

If g=k, this is d_ij. If g!=k, then d_ij>=delta by the definition of the sublevel components, whereas phi_g-phi_k>=-delta. Hence every new gap is nonnegative. By (A3), C is a maximum-w' basis. Furthermore a new gap is zero precisely in the following two cases:

* d_ij=0 (necessarily inside one sublevel component);
* d_ij=delta, g=a and k=b.

There are no other zero new gaps: the only potential difference equal to -delta is phi_a-phi_b; every other intercomponent potential difference is at least -delta/2.

Let N_(delta,a,b) be the matroid whose bases maximize w' in M. That this is a matroid, with an efficient independence oracle, is checked explicitly below. For every basis B of this face, a matching in (A3) consists entirely of new-gap-zero exchanges. If k of them are of the second type, then

    h(B)=k delta,       z(B)=k(e_b-e_a),       k>=0.              (A6)

The integer k is intrinsic, namely |B intersect A_b|-|C intersect A_b|, and does not depend on the matching. In particular the k=0 bases are exactly the original maximum-w bases. A basis with h(B)=delta and z(B)=e_b-e_a has

    w'(C)-w'(B)=h(B)-phi^T z(B)=delta-delta=0,

so it belongs to the new face and has k=1. This proves the exact equalities

    A_0=Z_0,
    A_1=Z_0 g_ab(delta),
    A_k=sum_(B basis of N_(delta,a,b), k(B)=k)q_B.                (A7)

Thus a single directed coefficient, even at a late layer with many faster layers, is the first coefficient ratio of a positive weighted **single matroid**.

### The face oracle and its bit complexity

Let t_1>...>t_s be the distinct values of w', let E_l={i:w'_i=t_l}, and P_l=E_1 union ... union E_l. Greedy optimization shows that a basis is w'-optimal exactly when |B intersect P_l|=rank_M(P_l) for every l. Equivalently the face matroid is the direct sum over l of the minors

    (M|P_l)/P_(l-1), restricted to E_l.                         (A8)

One can prove the equivalence by extending the independent selections successively in these contractions; their ranks telescope to r. An independence query in each minor can be implemented using a greedily computed basis of P_(l-1): a subset I of E_l is independent in that contraction exactly when adjoining I to this fixed basis is independent in M. The direct sum therefore has an oracle requiring polynomially many original queries, with fixed preprocessing reusable across all samples for this triple.

The rational values in (A4) are formed by additions, subtractions and division by two from input exponents. Their binary lengths are polynomial in the original input size. Large or very small positive gaps do not require an exponentially represented original sampling weight epsilon^{w_i}.

## 4. Relative estimation of the coefficient ratio

This section makes precise the established sampling inputs and the failure probability. The face matroid N=N_(delta,a,b) has positive rational external weights q. Multiply every weight in A_b by u>0. The common factor u^{|C intersect A_b|} cancels, so the defect variable has distribution

    P_u(k=j)=A_j u^j / sum_(l>=0)A_l u^l.                      (A9)

The basis generating polynomial of N is Lorentzian. Positive variable rescaling and identifying all variables in A_b, respectively its complement, preserve that property. The resulting homogeneous bivariate polynomial has an ultra-log-concave coefficient sequence, hence its raw coefficient sequence is log-concave and has no internal zeros. Translating the index by |C intersect A_b| preserves ordinary log concavity. These are applications of the published Lorentzian theory, not results originating in this note.

Write g=A_1/A_0>0. Consecutive coefficient ratios are nonincreasing, so

    A_j/A_0<=g^j.                                           (A10)

Consequently, when ug is in [1/8,1/4],

    P_u(k=0)>=1-ug>=3/4,
    P_u(k=1)=ug P_u(k=0)>=3/32.                              (A11)

Let b>=1 be an integer for which 2^{-b}<=q_i<=2^b for all i. Each basis weight is between 2^{-rb} and 2^{rb}, and there are at most 2^N bases. Since A_0,A_1 are nonempty positive sums,

    2^{-N-2rb}<=g<=2^{N+2rb}.                              (A12)

Scan the O(N+rb) dyadic tilts u=2^j with |j|<=N+2rb+5. At least one satisfies (A11). At each tilt estimate P_u(k=0) and P_u(k=1) to additive accuracy 1/64, with a simultaneous failure budget allocated to all tilts and all supported triples. Retain any tilt for which both empirical probabilities are at least 1/16. On the simultaneous good event at least one tilt is retained and its two true probabilities are at least 3/64. With fresh samples estimate each of these probabilities to additive error 3 eta/256. Their ratio, divided by the known u, has relative error at most eta: each individual relative error is at most eta/4 and eta<1/2. This is the returned ghat.

The needed weighted-basis samples are produced by the established log-concave down-up walk. Positive rescaling preserves strong log concavity; the Poincare/spectral-gap theorem yields a gap at least 1/r for this walk. One step drops a uniformly selected element of a basis and enumerates all feasible additions, resampling proportionally to the positive external weights. All oracle operations and rational probabilities have polynomial complexity. Starting from a greedy face basis, the logarithm of its reciprocal stationary probability is polynomial in N and the bit lengths of q and the scanned tilt. The usual mixing estimate therefore gives any specified inverse-polynomial total-variation tolerance in polynomial time. Independent restarts give independent approximately stationary samples; equivalently their bias is bounded by the per-sample total-variation error. Taking this tolerance smaller than the required additive estimation accuracy and applying bounded-variable concentration supplies the stated estimates. The sample and mixing counts are polynomial in eta^{-1}, with logarithmic dependence on the total failure budget.

Here is an explicit bit-model implementation of the last paragraph. Put J=N+2rb+5. Every scanned element weight is between 2^{-(b+J)} and 2^{b+J}, so a chosen starting face basis has stationary probability at least 2^{-N-2r(b+J)}. Consequently O(r[N+2r(b+J)+log(1/rho)]) walk steps suffice for a sample with total-variation error rho. Each finite categorical choice is implemented by a dyadic uniform random number and cumulative rational probabilities, using enough random bits that the total error over those steps is at most rho/2. The walk mixing error uses the other half. This uses a deterministically bounded polynomial number of arithmetic operations and random bits; it does not rely on an unbounded rejection loop. Allocate these sampling errors a fixed fraction of the additive estimation tolerance, and use the remaining fraction in the concentration bound.

There are polynomially many supported triples. A union bound, using failure probability zeta divided by that number and the number of scanned tilts, proves simultaneous accuracy with probability at least 1-zeta. Weighted sampling is performed on the auxiliary faces and balanced tilts; it never waits for a rare original delta-energy basis at a given epsilon.

## 5. Spectral and inverse-information consequences

Each coefficient multiplies a positive-semidefinite edge matrix. Thus simultaneous coefficientwise relative accuracy gives the Loewner inequalities in Theorem A1, without a condition on the smallest positive conductance or graph eigenvalue. Congruence by S_delta^{-1/2} gives the same inequalities for G_delta. All supports are exact, so these matrices have exactly the same kernels. Their ordered positive eigenvalues have matching relative bounds by min--max. On their common range the Moore--Penrose inverses satisfy

    (1+eta)^(-1)G_delta^+ <= Ghat_delta^+
                              <= (1-eta)^(-1)G_delta^+.            (A13)

For clarity, here is why these graph eigenvalues are the leading coefficients of the original slow covariance, rather than merely coefficients of a projection. Let V_< delta be the span of all displacements of energy less than delta. Its orthogonal complement consists of vectors constant on the A_g. Under the orthonormal identification using 1_(A_g)/sqrt(|A_g|), expansion of the finite support sum gives

    epsilon^(-delta) P_(V_< delta)^perp Sigma_epsilon
                          P_(V_< delta)^perp -> G_delta.            (A14)

Lower-energy displacements project to zero. At energy delta their nonzero projections are exactly the transfers counted in (A1); their projected mean has size O(epsilon^delta), so its square is negligible. Higher-energy terms vanish after scaling. The positive rank of G_delta is precisely the increase in displacement-span dimension at delta, since all present conductances are positive.

Decompose the full covariance into V_< delta and its orthogonal complement, writing its blocks as A_epsilon, B_epsilon and D_epsilon. If the first subspace is nonzero, choose beta< delta so that displacements of energy at most beta span it. The fixed basis C has probability bounded below. For v=1_B-1_C, the elementary pairwise variance formula gives Cov(v)>=P(B=C) E[v v^T]. A finite spanning subset therefore gives A_epsilon>=c epsilon^beta I for some fixed c>0. The off-diagonal block is O(epsilon^delta), because all lower-energy displacements have zero projection onto the second subspace. Hence A_epsilon^{-1}B_epsilon=O(epsilon^{delta-beta})=o(1), and

    B_epsilon^T A_epsilon^{-1}B_epsilon
                       =O(epsilon^{2delta-beta})=o(epsilon^delta).

The block triangular matrix T_epsilon with diagonal blocks I and upper-right block -A_epsilon^{-1}B_epsilon satisfies T_epsilon=I+o(1). Its congruence diagonalizes the covariance into A_epsilon and D_epsilon-B_epsilon^T A_epsilon^{-1}B_epsilon. Min--max compares their ordered eigenvalues multiplicatively by the squared extreme singular values of T_epsilon, which tend to one. All eigenvalues of A_epsilon are faster than epsilon^delta, whereas the second block divided by epsilon^delta converges to G_delta. This proves that the positive eigenvalues of G_delta are exactly the leading coefficients with exponent delta, with its kernel reserved for subsequent layers. If V_< delta is zero, no Schur elimination is needed. This argument allows permanent zero modes, repeated eigenvalues and disconnected layer graphs. All matrices and supports are fixed in the asymptotic assertion.

To return numerical eigenvalue coefficients as rational approximations, use coefficient accuracy eta/3 and reserve the remaining relative-error budget for linear algebra. By (A12), every positive layer edge has weight at least g_min=2^{-N-2rb}. On a connected component, the weighted zero-mean condition with vertex masses |A_g| and a path Cauchy--Schwarz estimate give the smallest positive eigenvalue of G_delta at least g_min/N^2: the maximum-to-minimum difference controls the mass-weighted square norm by N times its square, while a path of length at most N contributes at least g_min/N times that square to the energy. Thus O(N+rb+log N+log(1/eta)) binary accuracy suffices. A symmetric generalized eigenvalue calculation L_delta x=lambda S_delta x, with rational arithmetic and certified eigenvalue intervals, has polynomial bit complexity. Its zeros are known from the exact support. This concerns numerical precision, and incurs no polynomial dependence on a reciprocal spectral gap.

This proves item 4 and completes Theorem A1. It also gives polynomially computable relative approximations to every layer's limiting inverse information and to every critical directed Poisson intensity at specified positive rational element weights. A full normalized-eigenvalue coefficient algorithm, a growing-dimensional experiment-equivalence theorem, and an arbitrary-coefficient polymatroid counting oracle are not consequences asserted here.

## 6. What is gained and what is inherited

The local exchange graph and exact all-layer exponent filtration are established in Part I of the Foundation. The earlier cyclic-flat coefficient algorithm was a one-boundary statement. Formula (A4) is the added isolation mechanism: it uses the separation between distinct sublevel components to select a single directed transfer without admitting lower-gap intercomponent moves. The proof works for every finite matroid, with tied real objectives in the exact-real model and polynomial binary complexity for rational input.

The polynomial weighted sampler, strong/log concavity and Lorentzian coefficient closure are inherited. In particular the theorem is not a new FPRAS for counting matroid bases or intersections. It converts those existing primitives into a simultaneous relative algorithm for all positive boundary-information coefficients, with exact support and no rare-event or small-eigenvalue penalty.

Primary references:

* N. Anari, K. Liu, S. Oveis Gharan and C. Vinzant, *Log-concave polynomials II: High-dimensional walks and an FPRAS for counting bases of a matroid*, Annals of Mathematics 199(1) (2024), 259--299, DOI 10.4007/annals.2024.199.1.4. Official metadata and abstract: https://annals.math.princeton.edu/2024/199-1/p04 .
* P. Brändén and J. Huh, *Lorentzian polynomials*, Annals of Mathematics 192(3) (2020), 821--891, DOI 10.4007/annals.2020.192.3.4. Official full paper: https://annals.math.princeton.edu/wp-content/uploads/annals-v192-n3-p04-s.pdf .

These source comparisons do not establish exhaustive priority.


---

# Chapter IV. Joint statistical experiments and nuisance adaptation

## Scope and established methods

This chapter proves two statements for boundary-information experiments.
First, all faster directions may vary simultaneously at their own local
information rates while a critical direction varies over a fixed compact set:
the **whole experiment**, in both directions of Le Cam comparison, tends to a
product of Gaussian shifts and the critical Poisson experiment. Slower bounded
directions disappear. Second, for decisions about a critical direction, all
faster fields may be **globally unknown in a fixed compact set**, with no loss of
asymptotic minimax performance relative to an oracle knowing those fields.

These statements fix the finite support, its positive coefficients and its
energy levels. They do not establish increasing-dimension normal approximation,
an efficient general partition-function algorithm, or estimation of an unknown
temperature in the presence of an unrestricted external field. The last task
is in fact exactly unidentifiable, as Proposition J4 shows.

Gaussian/Poisson limits, local normal approximation, Markov-kernel comparison of
experiments, and pilot localization are classical tools. The Gaussian-times-
Poisson form is not claimed to be a new general principle. The precise additions
here are the simultaneous multirate statement for the existing exchange
filtration, the full compact-parameter equivalence proof without bounded cell
probability ratios, and the resulting critical oracle-adaptation assertion.
Primary-source comparisons appear at the end.

## 1. A finite-support formulation

Let \(\mathcal X\subset\mathbb R^N\) be finite, choose
\(x_*\in\mathcal X\), and write \(v_x=x-x_*\). Fix strictly positive
coefficients \(a_x\) and nonnegative energies \(h_x\), with
\(h_{x_*}=0\). For \(0<\varepsilon\le1\), define

\[
 P_{\varepsilon,\psi}(x)
 =\frac{a_x\varepsilon^{h_x}e^{\psi^Tv_x}}
 {Z_\varepsilon(\psi)},\qquad
 Z_\varepsilon(\psi)=\sum_xa_x\varepsilon^{h_x}e^{\psi^Tv_x}.
 \tag{J1}
\]

Let \(V_a=\operatorname{span}\{v_x:h_x\le a\}\),
\(V_{< a}=\operatorname{span}\{v_x:h_x< a\}\), and
\(V=\operatorname{span}\{v_x:x\in\mathcal X\}\). Orthogonal complements
below are taken in the original Euclidean coordinates; we remove \(V^\perp\),
which is an exact, not merely asymptotic, nonidentifiability space.

List the energies at which the dimension of \(V_a\) increases. For such a
level \(\beta\), set

\[
 W_\beta=V_\beta\cap V_{<\beta}^{\perp}.
 \tag{J2}
\]

At zero take \(V_{<0}=\{0\}\); omit zero-dimensional spaces. Choose an
orthonormal-column matrix \(U_\beta\) for each \(W_\beta\), and put
\(z_\beta(x)=U_\beta^Tv_x\). These spaces are mutually orthogonal and
their direct sum is \(V\).

For matroid bases or integer-polymatroid allocations, Parts I--II of the
Foundation prove

\[
 V_a=\operatorname{span}\{e_j-e_i:d_{ij}\le a\},
 \tag{J3}
\]

using the legal transfers at one optimal basis or allocation. Consequently the
spaces, levels and their dimensions in (J2) can be found from that one transfer
graph. The present statistical proof does not require any additional exchange
property; (J3) is what makes its statistical decomposition combinatorially
accessible in the original models.

Fix a base field \(\psi_0\). Absorb it into
\(b_x=a_xe^{\psi_0^Tv_x}\), and set
\(Z_0=\sum_{h_x=0}b_x\). The Gaussian information at each level is

\[
 C_0=\operatorname{Cov}_{p_0}(z_0(X)),\quad
 p_0(x)=b_x/Z_0\quad(h_x=0),
 \tag{J4}
\]

if \(W_0\ne\{0\}\), and, for \(\beta>0\),

\[
 C_\beta=Z_0^{-1}\sum_{h_x=\beta}b_xz_\beta(x)z_\beta(x)^T.
 \tag{J5}
\]

Every displayed \(C_\beta\) is positive definite. For positive \(\beta\),
the projected vectors at precisely that level span \(W_\beta\), by its
definition. For zero, a linear function constant on the zero-energy support
has constant zero because \(v_{x_*}=0\); hence a nonzero vector in
\(V_0\) has strictly positive variance.

## 2. Joint Gaussian--Poisson equivalence

Fix \(\delta>0\) and sequences \(\varepsilon\downarrow0\),
\(n\to\infty\) such that

\[
 n\varepsilon^\delta\longrightarrow\tau\in(0,\infty).
 \tag{J6}
\]

The critical level need not be a merger level. If it is not, the critical
parameter space below is zero-dimensional. Let

\[
 W_F=V_{<\delta}=\bigoplus_{\beta<\delta}W_\beta,\qquad
 W_C=V_\delta\cap V_{<\delta}^{\perp},\qquad
 W_S=V\cap V_\delta^{\perp}.
 \tag{J7}
\]

For local coordinates \(r=(r_\beta)_{\beta<\delta}\), define

\[
 A_n r=\sum_{\beta<\delta}
       \frac{U_\beta r_\beta}{\sqrt{n\varepsilon^\beta}}.
 \tag{J8}
\]

The parameters \(r\), \(u\in W_C\), and \(s\in W_S\) range
independently over arbitrary fixed nonempty compact sets. The sequence
\((n,\varepsilon)\) and its limiting \(\tau\) are known parts of the
experiment. The experiment observes
\(n\) independent samples from

\[
 P_{\varepsilon,\psi_0+A_n r+u+s}.
 \tag{J9}
\]

**Theorem J1 (all faster fields unknown in one local experiment).**
Uniformly over the stated compact parameter product, the experiments (J9)
converge in Le Cam distance to the independent product

\[
 T_\beta\sim N(r_\beta,C_\beta^{-1}),\quad\beta<\delta,
 \qquad
 Y_x\sim\operatorname{Poisson}
 \left(\tau\frac{b_x}{Z_0}e^{u^Tv_x}\right),\quad h_x=\delta.
 \tag{J10}
\]

The limit contains no information about \(s\). Counts with
\(\operatorname{proj}_{W_C}v_x=0\) are ancillary and may be discarded;
counts with identical projected displacement may be aggregated, with their
\(b_x/Z_0\) coefficients added. In a matroid or integer polymatroid this
aggregation is exactly the directed quotient graph at level \(\delta\):

\[
 Y_{ab}\sim\operatorname{Poisson}
 \left(\tau g_{ab}(\psi_0)e^{\theta_b-\theta_a}\right),
 \quad
 g_{ab}(\psi_0)=\frac{1}{Z_0}
 \sum_{h_x=\delta,\ Qv_x=e_b-e_a}b_x.
 \tag{J11}
\]

All fast local coordinates are unknown simultaneously in this assertion.
Their Gaussian components and the nonlocal critical experiment are
asymptotically independent. No additional restrictions of the form
\(n\varepsilon^{2\beta}\to0\) or
\(n\varepsilon^{3\beta}\to0\) are imposed. The kernels may use the fixed
center \(\psi_0\), coefficients, support and energies; no computational
efficiency claim for evaluating these kernels is made.

### 2.1 Separation of fast and critical samples

Partition the support into
\(L=\{h_x<\delta\}\), \(D=\{h_x=\delta\}\), and
\(H=\{h_x>\delta\}\). For every \(x\in L\), both
\(u^Tv_x\) and \(s^Tv_x\) are zero. For \(x\in D\),
\(s^Tv_x=0\). All components of \(A_n r\) tend to zero uniformly,
because \(n\varepsilon^\beta\to\infty\) for each fast level.

If \(H\) is nonempty, its smallest energy exceeds \(\delta\) by a fixed
positive number. Hence

\[
 \sup_{r,u,s} nP_{\varepsilon,\psi_0+A_nr+u+s}(H)=o(1).
 \tag{J12}
\]

Discarding the event that any high-energy atom appears costs \(o(1)\) in
total variation. On its complement, the critical counts have a finite
rare-cell multinomial distribution. Its cell probabilities obey

\[
 np_x(r,u)=\tau\frac{b_x}{Z_0}e^{u^Tv_x}+o(1),\qquad x\in D,
 \tag{J13}
\]

uniformly, since \(A_nr\to0\) and the denominator tends to \(Z_0\).
Their total probability is \(O(\varepsilon^\delta)\); the elementary
multinomial-to-Poisson coupling has error
\(O(n\varepsilon^{2\delta})=o(1)\). Finite Poisson laws with mean
vectors differing by \(o(1)\) in \(\ell^1\) differ by \(o(1)\) in total
variation, by adding independent Poisson increments. This proves the
Poisson approximation uniformly.

Given the critical counts, of total \(M\), the other \(n-M\)
observations have the independent conditional law

\[
 q_{n,r}(x)=
 \frac{b_x\varepsilon^{h_x}e^{(A_nr)^Tv_x}}
 {\sum_{y\in L}b_y\varepsilon^{h_y}e^{(A_nr)^Tv_y}},\qquad x\in L.
 \tag{J14}
\]

It is exactly independent of \(u,s\). Moreover
\(\sup_r\|q_{n,r}-q_{n,0}\|_{\rm TV}=o(1)\). The critical count total
is uniformly tight. Append \(M\) independent draws from the known baseline
\(q_{n,0}\). The resulting fast sample differs from \(n\) independent
draws from \(q_{n,r}\), independent of the critical counts, by at most
\(M\|q_{n,r}-q_{n,0}\|_{\rm TV}\), in conditional total variation.
Truncating \(M\) at a fixed bound and then letting that bound increase proves
that the unconditional error tends to zero uniformly.

For the reverse kernel, take \(n\) fast draws, remove the last \(M\),
append the indicated critical atoms and uniformly permute all positions.
If \(M>n\), use any fixed output. The Poisson approximation bounds the
probability of this event by \(o(1)\). Conditional permutation is exactly
the parameter-free ordering law for an iid sample with specified category
counts. Thus (J9) is asymptotically equivalent to the **independent product**
of the experiment \(q_{n,r}^{\otimes n}\) and the critical Poisson counts.
This argument supplies both kernels and does not infer independence merely
from vanishing covariances.

### 2.2 A fixed-cell triangular multinomial lemma

The following elementary version is included to avoid importing a theorem
whose bounded probability-ratio assumption fails at a boundary.

**Lemma J2 (jittering with diverging cell means).** Fix \(m\ge2\).
For any sequence of multinomial probability vectors
\(p_n=(p_{n,0},\ldots,p_{n,m-1})\) satisfying
\(a_n:=\min_i np_{n,i}\to\infty\), add independent uniforms on
\((-1/2,1/2)\) to the first \(m-1\) counts. The resulting law is within
\(O_m(a_n^{-1/5})\) in total variation of the normal law with the
corresponding multinomial mean and covariance. The bound is uniform over
all such probability vectors. Conversely, rounding the normal vector to
the nearest lattice point, with a fixed fallback outside the valid count
simplex, has the same asymptotic error.

**Proof.** Designate cell zero as the omitted count and put
\(K_0=n-\sum_{i=1}^{m-1}K_i\). Let \(d_i=K_i-np_i\). The covariance
of the retained counts is \(nS\), where

\[
 S=\operatorname{diag}(p_1,\ldots,p_{m-1})-pp^T,
 \quad \det S=\prod_{i=0}^{m-1}p_i,
 \quad S^{-1}=\operatorname{diag}(p_i^{-1})+p_0^{-1}\mathbf1\mathbf1^T.
 \tag{J15}
\]

Use the central set \(|d_i|\le b\sqrt{np_i}\) for all cells, with
\(b=a_n^{1/10}\). Every central count is positive for all sufficiently
large \(a_n\). Stirling's formula, with its elementary \(O(1/k)\)
remainder, and Taylor's formula for \(t\log t\) give, uniformly there,

\[
 \log\frac{\mathbb P(K=k)}{\varphi_{np,nS}(k)}
 =O_m\left(\frac{b^3+b+1}{\sqrt{a_n}}\right)
 =O_m(a_n^{-1/5}).
 \tag{J16}
\]

Indeed the cubic entropy remainder is bounded by
\(C\sum_i |d_i|^3/(n^2p_i^2)\le C_m b^3/\sqrt{a_n}\);
the logarithmic prefactor has error \(O_m(b/\sqrt{a_n})\), and the
Stirling remainder is \(O_m(a_n^{-1})\). The Gaussian quadratic form is
exactly \(\sum_i d_i^2/(np_i)\), by (J15).

On a unit cube around a central lattice point, assign the omitted coordinate
the negative sum of the other cube offsets. These offsets have absolute
values bounded by \(m/2\). The change of the Gaussian log density is
\(O_m(b/\sqrt{a_n}+a_n^{-1})\), again using its full-cell quadratic
form. Thus the piecewise constant jittered density and the Gaussian density
have relative difference \(O_m(a_n^{-1/5})\) on the central cubes.

Each centered count has variance at most \(np_i\). The corresponding
Gaussian coordinate has the same variance. Chebyshev and a union bound
give tail mass \(O_m(b^{-2})=O_m(a_n^{-1/5})\) for both distributions;
enlarging the central set by one cube changes the bound only by a constant.
Integration proves the total-variation assertion. Rounding inverts the
jittering map on every valid cube. Applying this deterministic map to the
total-variation comparison proves the reverse assertion and bounds the
fallback probability. This proves the lemma. \(\square\)

This fixed-number-of-cells bound makes no assertion that its constant or
power is useful when \(m\) grows. In particular it is not a replacement for
the sharper high-dimensional results of Carter or Ouimet.

### 2.3 Normal reduction of the fast experiment

In (J14), every atom has energy strictly below \(\delta\). Therefore
\(\min_{x\in L}nq_{n,r}(x)\to\infty\) uniformly over compact \(r\).
If \(L\) has one atom the fast experiment is trivial. Otherwise Lemma J2
turns the multinomial counts into their normal approximation in both
directions.

Let \(p=q_{n,0}\), and write
\(t_x=(A_nr)^Tv_x\), \(\bar t=\sum_xp_xt_x\),
\(t_x^c=t_x-\bar t\). Uniformly over compact \(r\),
\(\max_x|t_x^c|\to0\). Expanding the exponential and its normalizer
shows that

\[
 \sum_{x\in L}\frac{\{q_{n,r}(x)-p_x-p_xt_x^c\}^2}{p_x}
 \le C\|t^c\|_\infty^2\sum_xp_x(t_x^c)^2.
 \tag{J17}
\]

For completeness, the density ratio equals
\(e^{t_x^c}/E_pe^{t^c}\). Taylor's remainder is bounded by a constant
times \((t_x^c)^2+E_p(t^c)^2\). Its weighted \(L^2(p)\) norm is at
most \(C\|t^c\|_\infty\sqrt{E_p(t^c)^2}\), which proves (J17).

For any zero-sum full-cell vector \(d\), the squared inverse-covariance
norm of its retained coordinates is \(\sum_xd_x^2/p_x\), by (J15).
Consequently (J17), multiplied by \(n\), says that the whitened normal
mean differs by \(o(1)\) from the linearized mean, once

\[
 I_n=nA_n^T\operatorname{Cov}_{q_{n,0}}(v_X)A_n
       \longrightarrow C_F:=\operatorname{diag}(C_\beta:\beta<\delta)
 \tag{J18}
\]

is established. It also follows directly that
\(q_{n,r}(x)/p_x=1+o(1)\) uniformly. For any cell function \(f\), use
\(\operatorname{Var}_p(f)=\min_cE_p(f-c)^2\). The uniform density-ratio
bound then bounds the normal covariance at \(r\) between
\((1-o(1))\) and \((1+o(1))\) times its baseline covariance.
After baseline whitening, the eigenvalues tend uniformly to one. The normal
relative-entropy formula, or direct Gaussian density integration, shows that
freezing this covariance costs \(o(1)\) in total variation.

To prove (J18), note that \(z_\beta(x)=0\) below energy \(\beta\).
At positive \(\beta\), the scaled second moment tends to (J5), and its
mean outer product is negligible. At zero the limit is (J4). If
\(\beta<\gamma\), the cross covariance is \(O(\varepsilon^\gamma)\):
the second factor is zero on all lower energies, and its mean is of that
order. After scaling by \(\varepsilon^{-(\beta+\gamma)/2}\), this is
\(O(\varepsilon^{(\gamma-\beta)/2})=o(1)\). The same statements hold for
the conditional law on \(L\), since removing levels at least \(\delta\)
affects every fast scaled block by \(o(1)\). This proves (J18), uniformly
also when the fixed base field varies in a compact set.

The whitened count experiment is now \(G_n\sim N(B_nr,I)\), where
\(B_n^TB_n=I_n\). For large \(n\), \(B_n\) has full column rank.
Projection gives
\(I_n^{-1}B_n^TG_n\sim N(r,I_n^{-1})\); the orthogonal residual is
an independent standard normal with parameter-free law. Conversely it can
be generated independently and added back, so this projection is an exact
equivalence of Gaussian experiments. Finally (J18) replaces
\(I_n^{-1}\) by \(C_F^{-1}\) in total variation, uniformly for compact
\(r\). Its block diagonal form gives precisely the independent Gaussian
components of (J10). Combining this with Section 2.1 completes both
directions of Theorem J1. \(\square\)

### 2.4 Likelihood process and the limit's meaning

Under the base parameter \(r=u=s=0\), the limiting log likelihood is

\[
 \sum_{\beta<\delta}
  \left(r_\beta^TZ_\beta-\tfrac12r_\beta^TC_\beta r_\beta\right)
 +\sum_{h_x=\delta}
  \left(Y_xu^Tv_x-\tau\frac{b_x}{Z_0}(e^{u^Tv_x}-1)\right),
 \tag{J19}
\]

where the \(Z_\beta\sim N(0,C_\beta)\) and the Poisson counts are
independent. Slower fields have zero likelihood contribution. Fast
information is the same as if the critical field were known, and critical
information is the same as if the fast local coordinates were known. This
is an assertion about the specified full local experiment, not a
Cramér--Rao calculation used outside its hypotheses.

The exact finite-\(\varepsilon\) fast mean is used in the Gaussian
reduction. Replacing it by a leading-energy approximation can introduce
an additional bias at some sample scales; Theorem J1 does not authorize
such a replacement.

## 3. Globally unknown fast fields: critical oracle adaptation

The local statement alone does not license an arbitrary unknown base field.
The following separate theorem supplies the needed global compact-parameter
claim for critical decisions.

Keep \(\delta,n,\varepsilon\) as in (J6)--(J7), but parameterize the
field as

\[
 \psi=\gamma+u+s,\qquad
 \gamma\in K\subset W_F,\quad u\in U\subset W_C,\quad s\in S\subset W_S,
 \tag{J20}
\]

where \(K,U,S\) are fixed nonempty compact sets. A known base field may be absorbed
in the positive coefficients. Define

\[
 g_x(\gamma)=
 \frac{a_xe^{\gamma^Tv_x}}
 {\sum_{h_y=0}a_ye^{\gamma^Tv_y}},\qquad h_x=\delta,
 \quad
 Q_{\gamma,u}=\bigotimes_{h_x=\delta}
       \operatorname{Poisson}(\tau g_x(\gamma)e^{u^Tv_x}).
 \tag{J21}
\]

Let \(\ell(a,u)\in[0,1]\) be any measurable loss on a nonempty standard Borel
action space. The loss and parameter sets are fixed before choosing the
decision rules below. For the oracle that knows \(\gamma\), set

\[
 R^*(\gamma)=\inf_D\sup_{u\in U}
                   E_{Q_{\gamma,u}}\ell(D(Y),u),
 \tag{J22}
\]

where randomized decision rules are allowed.

**Theorem J3 (no asymptotic critical minimax cost for unknown fast fields).**
There are decision rules \(D_n\), using the complete observations and the
known support, coefficients and energies but not \(\gamma,u,s\), such that

\[
 \sup_{\gamma\in K}
 \left|
  \sup_{u\in U,s\in S}E_{\gamma,u,s}\ell(D_n,u)-R^*(\gamma)
 \right|\longrightarrow0.
 \tag{J23}
\]

This is a fixed-model uniform decision statement. It does not say that the
whole globally parameterized fast experiment is equivalent to observing
\(\gamma\) exactly; such an assertion is false in the usual deficiency
metric for a continuous parameter. It says that uncertainty about all faster
fields has no asymptotic cost for the specified critical minimax problems.

### Proof: a pilot uses a vanishing fraction of the samples

If \(W_F=\{0\}\), \(K\) contains only zero and the existing critical
Poisson comparison proves the result. Otherwise let \(\beta_*<\delta\)
be the largest fast information level, including zero when it is the only
one. Put \(a_n=n\varepsilon^{\beta_*}\to\infty\) and choose

\[
 m_n=\left\lfloor\frac{n}{\sqrt{a_n}}\right\rfloor.
 \tag{J24}
\]

Then \(m_n/n\to0\), \(m_n\varepsilon^{\beta_*}\to\infty\), and
\(m_n\varepsilon^\delta\to0\). The first \(m_n\) observations contain
any atom with energy at least \(\delta\) with probability \(o(1)\),
uniformly over (J20). Conditional on no such atom, their law is the low-energy
exponential family

\[
 q_{\varepsilon,\gamma}(x)=
 \frac{a_x\varepsilon^{h_x}e^{\gamma^Tv_x}}
 {\sum_{y\in L}a_y\varepsilon^{h_y}e^{\gamma^Tv_y}},\qquad x\in L,
 \tag{J25}
\]

which does not depend on \(u,s\).

Choose a fixed compact convex set \(K'\subset W_F\) containing \(K\).
The conditional maximum-likelihood estimator \(\widehat\gamma\) over
\(K'\) exists; the log partition has positive definite Hessian on \(W_F\),
so the minimizer is unique. If a non-low-energy pilot observation occurs,
use an arbitrary fixed point of \(K'\).

In the fixed orthonormal coordinates \(\bigoplus_{\beta<\delta}W_\beta\),
write \(D_\varepsilon=\operatorname{diag}(\varepsilon^\beta I_{\dim W_\beta})\).
The covariance expansion proved in (J18), uniformly on the compact \(K'\),
gives constants \(0< c< C<\infty\) such that

\[
 cD_\varepsilon\preceq
  \operatorname{Cov}_{q_{\varepsilon,\gamma}}(v_X)
 \preceq CD_\varepsilon\qquad(\gamma\in K')
 \tag{J26}
\]

for all sufficiently small \(\varepsilon\). Let \(G\) be the score of
the negative pilot log likelihood at the true parameter. Convex optimality
and the lower Hessian bound imply

\[
 \|\widehat\gamma-\gamma\|_{D_\varepsilon}
 \le \frac{2}{cm_n}\|G\|_{D_\varepsilon^{-1}}.
 \tag{J27}
\]

Conditional on the low-energy pilot event, \(EG=0\), and (J26) bounds
\(E\|G\|_{D_\varepsilon^{-1}}^2\le Cm_n\dim W_F\). Since the smallest
eigenvalue of \(D_\varepsilon\) is \(\varepsilon^{\beta_*}\), (J27)
and the boundedness of \(K'\) give

\[
 \sup_{\gamma,u,s}E\|\widehat\gamma-\gamma\|^2
 \le \frac{C'}{m_n\varepsilon^{\beta_*}}+o(1)=o(1).
 \tag{J28}
\]

The remaining \(n-m_n\) observations are independent of the pilot.
Their critical counts converge, uniformly over (J20), to (J21), because
\((n-m_n)\varepsilon^\delta\to\tau\). All functions \(g_x\) are
continuous, indeed smooth, on \(K'\). Compactness and Poisson coupling
therefore imply

\[
 \omega(t):=\sup_{\substack{\gamma,\gamma'\in K'\\
                            \|\gamma-\gamma'\|\le t}}
                 \sup_{u\in U}
       \|Q_{\gamma,u}-Q_{\gamma',u}\|_{\rm TV}
 \longrightarrow0\quad(t\downarrow0).
 \tag{J29}
\]

Extend \(R^*\) to \(K'\) by the same formula (J22), with the same
critical parameter set and loss. For any two such nuisance values, comparing every decision rule in (J22)
shows \(|R^*(\gamma)-R^*(\gamma')|\le\omega(\|\gamma-\gamma'\|)\).
Take a finite mesh of \(K'\) whose width tends slowly to zero, and at each
mesh point choose a rule within the mesh width of its oracle minimax infimum.
Order each finite mesh once and break distance ties by that order.
Use the rule indexed by the nearest mesh point to \(\widehat\gamma\)
on the second-sample critical counts. The mesh can be chosen slowly enough
that (J28) makes wrong localization by more than its width have probability
\(o(1)\), uniformly. Independence of the two samples, (J29), the Lipschitz
comparison of oracle risks, and the uniform Poisson approximation give

\[
 \sup_{u,s}E_{\gamma,u,s}\ell(D_n,u)
 \le R^*(\gamma)+o(1)
 \tag{J30}
\]

uniformly in \(\gamma\). The rules exist by the definition of an infimum;
no existence of a least-favorable prior or a minimax saddle point is assumed.

For the reverse bound, fix \(\gamma\) and give it to the statistician.
The complete experiment indexed by \(u\), with any fixed \(s\), is
asymptotically equivalent to (J21), by the critical category reduction.
Its two kernel errors are uniform over \(\gamma\in K'\) by compactness.
A loss bounded by one changes risk by at most those errors under the kernels.
Thus no procedure, even one knowing \(\gamma\), has worst-case critical
risk less than \(R^*(\gamma)-o(1)\), uniformly in \(\gamma\). This lower
bound applies in particular to \(D_n\), and together with (J30) proves
(J23). \(\square\)

### Matroid interpretation

In (J20), fast directions are all redistributions within components of the
strictly-below-\(\delta\) exchange graph. Critical directions compare those
components. The pilot estimates the former while consuming a vanishing
fraction of the critical events. The final decision therefore has the same
limiting Poisson minimax value as if all within-component fields had been
provided in advance. This remains true for arbitrary strictly positive
allocation coefficients in the integer-polymatroid model.

The theorem identifies a statistical capability, not its polynomial runtime.
Computing \(g_x(\gamma)\), the constrained likelihood, or minimax rules can
require expensive finite sums. The transfer graph supplies the decomposition
and sample exponents; it does not automatically supply those numerical sums.

## 4. Unknown temperature is exactly confounded with a free field

In the original models \(h_x=w^Tx_*-w^Tx=-w^Tv_x\).

**Proposition J4 (temperature--field obstruction).** For every real \(a\)
such that the rescaled temperature remains in its allowed range,

\[
 P_{e^a\varepsilon,\,\psi+aw}
       =P_{\varepsilon,\psi}.
 \tag{J31}
\]

**Proof.** Each unnormalized weight is unchanged:
\((e^a\varepsilon)^{h_x}e^{(\psi+aw)^Tv_x}
 =\varepsilon^{h_x}e^{\psi^Tv_x}
  e^{a(h_x+w^Tv_x)}
 =\varepsilon^{h_x}e^{\psi^Tv_x}\). The normalizers are therefore equal.
\(\square\)

If the parameter class contains both pairs in (J31) with \(a\ne0\), no
sample size can distinguish them. In particular, for an estimator \(T\)
of \(\log\varepsilon\), the maximum of its squared-error risks at these
two points is at least \(a^2/4\): under their common law,
\((T-b)^2+(T-b-a)^2\ge a^2/2\), and the larger expectation is at least
half the sum. Unknown-temperature claims consequently need an explicit
identifying restriction, such as an appropriate fixed component of the
external field. The previous known-temperature results are unchanged.

## 5. Primary-source comparison and scope of the joint statistical results

1. **Carter (2002), Annals of Statistics 30(3), 708--730,
   DOI 10.1214/aos/1028674839.** The author-hosted complete text is
   <https://carter.faculty.pstat.ucsb.edu/multi.pdf>. Theorem 1 compares
   multinomial and equal-mean/equal-covariance normal experiments under a
   bounded maximum-to-minimum cell-probability ratio, and constructs kernels
   in both directions. This establishes the provenance of the normal-experiment
   method. The boundary arrays here have unbounded cell ratios. Lemma J2 is
   a self-contained fixed-cell argument for diverging cell means, not a claim
   to improve Carter's dimension-dependent result.
2. **Ouimet (2021), Journal of Statistical Planning and Inference 215,
   218--233, DOI 10.1016/j.jspi.2021.03.006.** The author manuscript and
   publication metadata are at <https://arxiv.org/abs/2001.08512v4> and
   <https://authors.library.caltech.edu/records/w57x2-z8c52>. It develops a
   precise multinomial local limit theorem using Stirling/Taylor methods and
   improves the earlier normal-experiment bounds. Those general methods are
   not new here, and no optimal local-limit error constant is claimed.
3. **Marohn (2001), Probability and Mathematical Statistics 21(1),
   71--88, “Limits of truncation experiments.”** The journal's complete
   article is
   <https://www.math.uni.wroc.pl/~pms/files/21.1/Article/21.1.3.pdf>.
   Its introduction explicitly recalls the classical Gaussian-times-Poisson
   form for triangular-array product-experiment limits, and its results
   analyze Gaussian versus Poisson truncation experiments. This directly
   rules out claiming the product form in (J10) as a newly invented
   statistical principle. The exchange-graph identification of every
   relevant subspace, the fully specified compact-parameter kernels for
   these boundary models, and Theorem J3 are the assertions proved here.

For these three primary sources, the inspection was limited as follows. Carter's
Theorem 1 and Marohn's introduction were read in full relevant passages;
Ouimet's abstract, version history and journal metadata were inspected.
This bounded comparison is not an exhaustive priority search.

## 6. What remains outside this proof

The number of atoms and the number of coordinates are fixed. The coefficient
array is known and independent of \(\varepsilon\). Critical and slower
fields remain in fixed compact sets. Fast local coordinates in Theorem J1
are bounded; its kernels may depend on the fixed localization center.
Theorem J3 separately treats globally unknown compact fast fields for
bounded-loss critical decisions, but does not give a globally exact
observation of that continuous nuisance. Unknown temperature requires
identification beyond the unrestricted-field model. No efficient numerical
intensity computation or growing-dimension Gaussian approximation is asserted.

## 7. Reproducible finite diagnostic

The companion program `check_statistical_hierarchy.py` uses the uniform
matroid \(U_{2,6}\), exponent weights \((4,4,4,3,1,0)\), and positive
element coefficients \((1,2,3,4,5,6)\). Exact rational rank computations on
its 15 bases give information-layer dimensions \(2,1,1,1\) at levels
\(0,1,3,4\). Thus at \(n\varepsilon^3=1\) the model has a nontrivial
face Gaussian, a faster rare Gaussian, a critical Poisson count, and a
slower unidentifiable parameter simultaneously.

The program evaluates the exact finite-support likelihood-moment identity

\[
 \log E_0 e^{s\log(dP_\theta^{\otimes n}/dP_0^{\otimes n})}
 =n\{\log Z(s\theta)-(1-s)\log Z(0)-s\log Z(\theta)\}
 \tag{J32}
\]

at 100-digit precision. It compares 192 values, across four joint parameter
choices, six moment powers, and eight temperatures, to (J19). It also
checks the complete fast information matrix, the critical mean, the vanishing
fast-score/critical-count covariance, the expected number of slower
observations, and 32 numerical instances of the exact identity (J31).
The largest likelihood-log-moment error over the selected parameter and
moment grid decreases from about 0.8603 at \(\varepsilon=0.1\) to
\(2.031\times10^{-5}\) at \(\varepsilon=10^{-8}\); the latter largest
fast-information entry error is \(1.890\times10^{-5}\). The pilot schedule
then has fraction \(10^{-8}\), slowest-fast effective size \(10^8\), and
critical scale \(10^{-8}\), illustrating the three distinct requirements
in (J24).

The program evaluates (J32) directly at the stated precision and writes
the finite diagnostic quantities to a JSON record.

These checks are finite high-precision diagnostics. In particular, the large
integer \(n\) is used in the exact analytic moment formula, not an assertion
that this many samples were generated. They do not prove the universal
claims J1--J4 or establish novelty or priority.


---

# Foundation. Spectral hierarchies and graphic information geometry

## Overview

Let a finite integer polymatroid carry an arbitrary fixed strictly positive weight on every base allocation, and tilt these weights along a linear external field. We show that all powers of its covariance eigenvalues, before and after variance normalization, are determined by the feasible unit transfers at one maximizing allocation. A nonnegative exchange decomposition gives a finite-strength comparison with a weighted graph Laplacian. A minimum spanning forest recovers the unnormalized powers; a minimum-cost rooted-forest problem recovers every normalized power, including when all individual variances vanish. The latter problem reduces to classical weighted matroid intersection. Given a maximizing allocation, discovering the transfer graph takes at most \(N(N-1)\) membership queries, independent of the total allocation and without constructing a clone matroid or enumerating allocations. For ordinary matroids the entire procedure requires \(O(N^2)\) independence queries. A sink-component criterion decides whether normalization prevents collapse along the specified field ray, and a bottleneck formula gives the worst normalized power. Connected graphic matroids already realize arbitrary finite lists of positive normalized powers.

The same filtration identifies exact testing scales. At each positive layer, after restricting the unknown field to the corresponding quotient, the critical fixed-dimensional experiment converges in Le Cam distance to independent Poisson counts on a graph. Separately, for a graphic hub family with exactly prescribed positive bipartite conductances, we prove a finite-strength relative Fisher-information bound governed by local weighted degree. Its constants do not depend on graph size, the smallest graph eigenvalue, or total defect intensity. It remains useful when the limiting face has vanishing probability. It yields uniform comparisons of inverse information, Kullback–Leibler divergence and Hellinger affinity, and matching finite-sample graph-energy minimax rates in an explicit interior regime. A star example shows that the local-degree scale is necessary in order. The general spectral reduction has fixed-model constants; the dimension-uniform comparison concerns the stated graphic component-field family. These are different assertions.

Further finite-strength results distinguish the structural conditions needed for quantitative accuracy. For all product-weight matroids we obtain a dimension-independent comparison in total exchange activity, with a sharp linear error order. Uniform matroids disprove the corresponding unrestricted local-activity lower bound. When the fundamental exchange graph is a forest, an exact matching representation yields a local-activity relative comparison for the entire covariance and every normalized eigenvalue. For the prescribed-conductance graphic family, a transfer-current decomposition and a relative Schur estimate control all normalized slow modes with an error governed by both sides of the weighted degree, while fast modes remain uniformly positive. The proof allows tiny marginal probabilities and explicitly handles the moving normalization kernel. A canonical star proves that one-sided degree control cannot suffice for this stronger conclusion.

## Introduction and main results

An external field can force a random combinatorial structure toward a face of its support. Some information about the field is then lost. A covariance matrix detects this loss, but a complete enumeration of the support can be prohibitively large. Even knowing that the limiting information is a graph Laplacian leaves two questions: how to recover every rate at which information vanishes, and when a leading graph approximation remains reliable as the graph itself grows or becomes poorly connected.

This paper gives a local combinatorial answer to the first question for integer-polymatroid base distributions, and a relative finite-parameter answer to the second for a specified spanning-tree family. The arguments separate three objects: the covariance of the entire allocation vector, its variance-normalized covariance, and the Fisher information for fields constant on chosen components. All are stated explicitly below; a conclusion about one is not silently transferred to another.

### A. The local transfer reduction

Let \(f:2^{[N]}\to\mathbb Z_{\ge0}\) be nondecreasing and submodular with \(f(\varnothing)=0\). Its nonempty base set is

\[
\mathcal P(f)=\{x\in\mathbb Z_{\ge0}^N:x(S)\le f(S)\text{ for all }S,\quad x([N])=f([N])\}.
\]

Fix \(a_x>0\) for every \(x\in\mathcal P(f)\), real \(w\), and a maximizer \(x_*\) of \(w\cdot x\). For \(0<\varepsilon\le1\), let

\[
p_\varepsilon(x)=\frac{a_x\varepsilon^{h(x)}}{\sum_y a_y\varepsilon^{h(y)}},\qquad h(x)=w\cdot(x_*-x)\ge0.
\]

The local graph has a directed edge \(i\to j\) whenever \(x_*-e_i+e_j\in\mathcal P(f)\), with gap \(d_{ij}=w_i-w_j\ge0\). Its Laplacian uses the undirected incidence outer products. Parallel zero-gap edges may be retained. A clone-matroid argument, used solely in the proof, decomposes every displacement into feasible transfers at \(x_*\), with nonnegative gaps summing exactly to \(h(x)\). Consequently there are fixed positive constants \(c,C\) for which

\[
c\sum_{i\to j}\varepsilon^{d_{ij}}(e_j-e_i)(e_j-e_i)^\top
\preceq\operatorname{Cov}_\varepsilon(X)
\preceq C\sum_{i\to j}\varepsilon^{d_{ij}}(e_j-e_i)(e_j-e_i)^\top.
\]

Every sublevel displacement span also equals the span of transfers below that level. This exact filtration, together with the comparison, has the following consequences.

| Quantity | Exact finite graph calculation |
|---|---|
| All unnormalized covariance powers | Gaps in a minimum spanning forest |
| All variance-normalized covariance powers | Successive minimum rooted-forest costs |
| Number of positive normalized powers | Number of sink strongly connected components in the locally minimal directed graph, minus the number of graph components |
| Largest normalized power | A minimum-bottleneck path formula from a minimum vertex-exponent root |
| First observable power of a fixed field difference | Least gap of a transfer on which that difference is nonconstant |
| Rank and support of a critical positive layer | Mergers between consecutive threshold components |

For normalization, deterministic coordinates are removed and \(\alpha_i\) is the least gap incident to vertex \(i\). If \(\nu_k\) is the minimum of

\[
\sum_{e\in T}d_e-\sum_{i\notin R}\alpha_i
\]

over \(k\)-edge forests with one root per tree, then the ordered normalized powers are \(\nu_k-\nu_{k-1}\). Replacing an edge by two arcs of costs \(d_{ij}-\alpha_i\) reduces this computation to the intersection of a graphic matroid and an outgoing-degree partition matroid. The polynomial optimization algorithm is classical; the result here is the reduction from the full allocation distribution to this local graph.

The query count is conditional on the supplied optimal allocation in the membership-oracle model. With a submodular-function value oracle, obtaining that allocation and implementing membership have their own standard oracle costs. Rational exponents permit polynomial bit complexity for the explicit graph calculations. The procedure does not compute all leading coefficients or the partition function in polynomial time, and the comparison constants may grow very rapidly with the fixed model. Arbitrary positive coefficients are allowed; neither product coefficients nor the Lorentzian property are required for this reduction.

### B. Statistical meaning of the layers

Put \(t=\varepsilon^{-1}\) and add a field \(\theta\cdot(X-x_*)\). For a fixed difference of two fields, the least graph gap on which it changes is the exact Hellinger testing exponent. When it is \(\delta>0\), product experiments become indistinguishable if \(n/t^\delta\to0\), and perfectly distinguishable if \(n/t^\delta\to\infty\).

At a positive merger level \(\delta\), collapse all edges of gap less than \(\delta\), and restrict the unknown field to be constant on these collapsed components. Every allocation below that energy has zero quotient displacement. Every allocation at that energy with a nonzero quotient displacement makes exactly one directed unit transfer. At \(n/t^\delta\to\tau\in(0,\infty)\), the full independent sample experiment converges to independent Poisson counts of intensities \(\tau g_{uv}e^{\theta_v-\theta_u}\). A parameter-independent reconstruction kernel is given in the proof. The result fixes the finite support and a compact parameter set; it does not establish a simultaneous product experiment with all faster-layer nuisance fields unknown.

### C. Information bounds that allow the graph to grow

For a connected bipartite graph, a graphic hub construction realizes arbitrary positive edge conductances \(g_{ab}\). Let

\[
L(\theta)=\sum_{ab}g_{ab}e^{\theta_b-\theta_a}(e_b-e_a)(e_b-e_a)^\top,
\quad
\eta=\frac{1}{t}\max_a\sum_b g_{ab}e^{\theta_b-\theta_a},
\quad
\kappa=e^{(\max_A\theta_a-\min_A\theta_a)/2}.
\]

The exact component-field Fisher matrix \(J_t\) satisfies

\[
\boxed{\quad [1-2(1+\kappa)\eta]\frac{L(\theta)}t
\preceq J_t(\theta)\preceq\frac{L(\theta)}t.\quad}
\]

The lower bound is useful when the bracket is positive. The proof differentiates the exact determinant normalizer, uses the nonnegative inverse of a positive-definite matrix with nonpositive off-diagonal entries, and bounds both remainder terms in the leading graph quadratic form. A small absolute error divided by the smallest graph eigenvalue is never needed. Along paths with bounded weighted degree, one may have \(|E|/t\to\infty\), vanishing face probability, and vanishing graph spectral gap, while the relative error still tends to zero.

For a bounded field box and \(t\) at least an explicit multiple of the maximum local weighted degree, exact constrained maximum likelihood has graph-energy risk at most a constant times \((|V|-1)t/n\). A hypercube testing argument gives the same order when the stated resistance-based interior condition holds. This is a finite-sample result for the dependent edge indicators in complete spanning trees. It neither requires global Poisson approximation nor proves growing-dimensional asymptotic normality.

### D. Relation to earlier mathematics

Basis exchange, the natural matroid of an integer polymatroid, the matrix-tree theorem, positive Cauchy–Binet expansions, weighted matroid intersection, and finite-support exponential-family identities are established tools. Brualdi's exchange work [N1] and the natural-matroid construction of Helgason, with the modern treatment by Bonin–Chun–Fife [N2–N3], supply the combinatorial lifting. Lawler's weighted intersection methods [N4] supply the optimization step. Neither is asserted here as a new general algorithm.

Spanning-forest descriptions of asymptotic spectra already occur for reversible Arrhenius generators [N5]. Tropical eigenvalue and positive-principal-minor methods are also established [N6–N8]. The distinction here is that a covariance originally defined by an entire matroid or integer-polymatroid distribution is reduced to the feasible transfers at a single optimum, including ties and variance normalization. The reduction does not depend on the genericity conditions used in some of those settings.

Lorentzian theory links matroids, M-convex supports and negative dependence [N9], and high-dimensional walks give polynomial counting and sampling for matroid bases [N10]. The local spectral algorithm computes a different object. In particular, it permits arbitrary fixed positive allocation coefficients; these need not define a Lorentzian polynomial. The coefficient-one polynomial \(x^2+xy+y^2\) already illustrates that support structure alone does not force the required Hessian signature. The conductance-approximation theorem in Part VI does use Lorentzian sampling, and is expressly limited to product-weight matroid bases.

Face limits and limiting Fisher-rank loss in exponential families predate the present work [5.3, 5.4, 5.8 in the Part V bibliography]. Effective resistance and graph-dependent minimax estimation are established in comparison models [N12]; determinantal kernel estimation has its own likelihood degeneracies [N11]. The dimension-uniform claim here is the displayed finite-\(t\) relative inequality for the specified component-field subfamily. It does not solve general determinantal kernel estimation. Published primary material was compared at the stated theorem or abstract scope; absence of an identical theorem in that material is not a claim of exhaustive worldwide priority.

### Reading guide and notation

Part I proves the exchange reduction and all spectral formulas for ordinary matroids in detail. Part II lifts the reduction to integer polymatroids with arbitrary positive atom weights and states its exact oracle model. Part III proves the uniform graphic information bound. Part IV proves the testing hierarchy, the critical statistical experiments, and the finite-sample risk theorem. Part V proves the classification, cyclic-flat leading coefficients, graph realization, fixed-model statistical limits, and positive-minor spectral formula. Part VI proves the support-recovery lower bound and the conductance approximation algorithm. These parts have their respective mathematical hypotheses and conclusions.

Theorem labels S, P, U and H belong to Parts I–IV; decimal theorem labels in Part V and labels O in Part VI are local to those parts. Equation numbering in each part is local. Part V's \(w_i>0\) denotes positive element weights; Parts I–II use \(w_i\in\mathbb R\) for field exponents and separate positive baseline coefficients. All asymptotic results fix the underlying finite model unless an explicit uniform statement says otherwise. The stronger finite-strength theorem of Part III applies to component-field information in its graphic family, not to every normalized edge-covariance mode.


### E. Finite-strength guarantees, their obstruction, and all normalized graphic modes

The remaining quantitative question is when a graph that correctly predicts every asymptotic power also approximates the covariance at finite strength. Parts VII and VIII address this question with three different hypotheses, and an obstruction separating them.

For a product-weight matroid and a fixed basis \(C\), let \(a_{ij}\) be the weight ratio of the single-exchange basis \(C-i+j\) to \(C\). Put

\[
L_a=\sum_{C-i+j\text{ a basis}}a_{ij}(e_j-e_i)(e_j-e_i)^\top,
\quad S=\sum_{ij}a_{ij},
\quad \eta=\max_i\sum_{e\ni i}a_e.
\]

For every matroid, a canonical matching of each basis to \(C\) gives the explicit comparison

\[
e^{-2S}L_a\preceq\operatorname{Cov}(X)\preceq (1+S)e^S L_a.
\]

Thus total activity tending to zero is a dimension-independent sufficient condition. The linear error order cannot be improved uniformly. Replacing total activity by local activity for arbitrary matroids is false: in \(U_{r,2r}\), give the reference basis weight one on each element and the other elements weight \(a=r^{-3/2}\). Then \(\eta=r^{-1/2}\to0\), but every diagonal covariance-to-graph ratio is at most \(r^{-1/4}\to0\). The proof uses the exact identity \(\mathbb E K^2=a\mathbb E(r-K)^2\), where \(K\) is the number of selected nonreference elements. This establishes a failure of a tempting uniform generalization, even in the uniform-matroid class.

When the fundamental exchange graph is a forest, the local condition does suffice. There is an exact bijection between bases and matchings of that forest. A weighted hard-core coupling estimate then yields, for \(\eta\le1/8\),

\[
(1-7\eta)L_a\preceq\operatorname{Cov}(X)\preceq(1+3\eta)L_a.
\]

The comparison allows total activity to diverge. It holds in every direction, so it also gives multiplicative control of the full variance-normalized spectrum after the diagonal comparison. The matching and small-activity correlation methods are classical; the matroid reduction and its stated covariance consequence are the specific use made here. No general new Dobrushin or monomer-dimer principle is claimed.

For the graphic hub family, Part VIII strengthens the component-field bound of Part III to the entire edge covariance. It uses the exact transfer-current projection to split the covariance into a strong within-group Laplacian and a weak cross-group Laplacian. The diagonal normalization is controlled relatively even if individual face probabilities approach zero. Because the normalization kernel itself moves, the full matrix comparison explicitly transports the reference matrix. A same-coordinate comparison with an incorrectly fixed kernel is not asserted.

For the prescribed-conductance construction, choose \(Q_b=8\sum_a g_{ab}\). Let \(D\) be the maximum weighted degree over both sides of the bipartite graph, assume \(|\theta_v|\le K\), and put \(\Delta=e^{2K}D/t\). If

\[
\Delta\le\min\{1/128,\,1/[4(1+e^K)]\},
\]

write \(0=\nu_1<\nu_2\le\cdots\le\nu_c\) for the eigenvalues of the normalized component Laplacian \(S_{\rm mass}^{-1/2}L(\theta)S_{\rm mass}^{-1/2}/t\), where \(S_{\rm mass}\) contains the face component variance masses. Then every slow eigenvalue of the actual normalized edge covariance satisfies

\[
\{1-[2(1+e^K)+32]\Delta\}\nu_j
\le\lambda_j(R_t)\le(1+9\Delta)\nu_j,
\qquad 1\le j\le c.
\]

The remaining positive eigenvalues are at least \(1-24\Delta\), while \(\lambda_c(R_t)\le18\Delta\). These inequalities allow growing graphs, arbitrarily small graph spectral gaps, and tiny individual edge probabilities. They close the distinction between component compression and the full normalized spectrum for this specified construction. A separate four-element counterexample shows why the one-sided local scale from Part III alone does not suffice when marginal probabilities vanish.

The general transfer filtration, the total-activity theorem, the forest-class local theorem, and the graphic full-spectrum theorem have different assumptions. The uniform-matroid obstruction is part of the explanation for those differences. Together they separate exact spectral orders, accurate finite-strength approximations, and the structural conditions that make the latter possible.

## Part I. Matroid exchange graphs and complete spectral powers

### 1. Model and the main reduction

Let M be a finite matroid on E, |E|=N, of rank r. Fix positive real numbers
q_i and arbitrary real external exponents w_i. For 0< epsilon<=1, put

    P_epsilon(B) = q_B epsilon^{h(B)} / Z(epsilon),
    h(B) = w(C)-w(B),   q_B=product_{i in B} q_i,

where C is any maximum-w basis. Thus h(B)>=0. Let Sigma_epsilon be the
covariance matrix of the basis indicator. A loop or coloop is deterministic
and can be removed before variance normalization; formulas concerning the
unnormalized covariance allow these vertices as isolated vertices.

Construct the fundamental exchange graph H_C on the ground elements. Its
edges are pairs ij with i in C, j outside C and C-i+j a basis. Give such an
edge the nonnegative gap

    d_ij=w_i-w_j.

Let b_ij=e_j-e_i and define the elementary graph Laplacian

    L_epsilon=sum_{ij in H_C} epsilon^{d_ij} b_ij b_ij^T.

**Theorem S1 (finite-strength comparison).** With

    R=max_i q_i/min_i q_i,  K=2^N R^r,

one has, for every 0< epsilon<=1,

    K^{-2} L_epsilon <= Sigma_epsilon <= r K L_epsilon                 (1)

in positive-semidefinite order. If E is empty set R=K=1. If r=0 both matrices vanish. The same
conclusion holds for a singleton basis, with empty exchange graph.

The comparison constants are deliberately conservative. The consequence of
(1) is exact equality of all spectral powers, not an approximation of their
leading coefficients and not a dimension-uniform condition number.

#### Proof

We first give the exchange matching used in the reduction. For any two bases
C,B, there is a matching of B minus C to C minus B such that every matched
pair j,i has C-i+j a basis. To check Hall's condition, let T be a subset of
B minus C and let A(T) be its exchange neighbors in C minus B. Every
fundamental circuit of j in C+j uses, apart from j, only its exchangeable
elements in C. Consequently every j in T belongs to the closure of
(B intersection C) union A(T). Independence of (B intersection C) union T
gives |T|<=|A(T)|. A perfect matching follows. Fix one such matching for
each B. It gives

    v_B=1_B-1_C=sum_{ij in matching(B)} b_ij,
    h(B)=sum_{ij in matching(B)} d_ij.                                (2)

Each d_ij is nonnegative because C is maximum weight. The matching has at
most r pairs.

Write p_C=P_epsilon(C), mu=E v_B, and M_2=E[v_B v_B^T]. Since v_C=0,
Cauchy--Schwarz on the event B!=C gives

    (u^T mu)^2 <= (1-p_C) E[(u^T v_B)^2].

Therefore p_C M_2 <= Sigma_epsilon <= M_2. Any two basis weights differ
by a factor at most R^r, and there are at most 2^N bases. In particular
p_C>=K^{-1}; moreover a single-exchange basis D=C-i+j has

    P_epsilon(D)>=K^{-1} epsilon^{d_ij}.

The terms from these distinct single-exchange bases in M_2 prove the lower
bound in (1). For the upper bound, (2) and Cauchy--Schwarz give

    v_B v_B^T <= r sum_{ij in matching(B)} b_ij b_ij^T.

Also P_epsilon(B)<=R^r epsilon^{h(B)}. For an edge in that matching,
epsilon^{h(B)}<=epsilon^{d_ij}. Summing over at most 2^N bases gives
M_2<=rK L_epsilon. This proves (1).

### 2. Exact sublevel spaces and all unnormalized Fisher powers

For a>=0, set

    V_a=span{1_B-1_C : h(B)<=a}.

**Theorem S2 (exchange filtration).** For every a>=0,

    V_a=span{b_ij : ij in H_C and d_ij<=a}.                           (3)

This space consists precisely of vectors whose coordinate sums vanish on
each connected component of the gap-at-most-a graph. The resulting
partitions of E are independent of the choice of maximum-w basis C.

**Proof.** A single-exchange basis proves one inclusion. In (2), every
matching edge satisfies d_ij<=h(B), proving the other inclusion. The
standard elementary incidence-rank argument identifies the edge span:
along a spanning tree every zero-sum vector on a connected component is a
linear combination of edge differences, and all edge differences have
zero component sums. If C' is another optimum, h(C')=0 and 1_C'-1_C is in
V_0. Translating each displacement by this vector leaves the spans for
a>=0 unchanged. The component partitions are determined by their
zero-sum subspaces, so they too are independent of C.

Let c be the number of matroid components, counting singleton loops and
coloops, and s=N-c. The exchange graph has exactly these components. For
completeness, its components partition the fundamental circuits at C;
each nonbasis element is spanned by the basis elements in its graph
component. The ranks of these components sum to r, so they form a direct
sum of M. Conversely every exchange edge belongs to a circuit and lies
within a matroid component. Thus there are exactly s positive covariance
eigenvalues.

Run Kruskal's algorithm on H_C with edge weights d_ij, producing a minimum
spanning forest. List its s edge weights in nondecreasing order as
gamma_1<=...<=gamma_s, including repetitions and zero weights.

**Corollary S3 (all Fisher exponents).** If the positive eigenvalues of
Sigma_epsilon are ordered decreasingly, then

    lambda_k(Sigma_epsilon)=Theta(epsilon^{gamma_k}),  1<=k<=s.        (4)

Equivalently, the number of exponents at most a is N minus the number of
components of the gap-at-most-a graph. All exponents and multiplicities
can be computed using O(N^2) calls to an independence oracle and
polynomial additional arithmetic. Positive q_i affect constants but not
these exponents. Rational w_i give exact rational answers in polynomial
bit complexity.

#### Proof of the spectral assertion

For a graph Laplacian L=U W U^T, Cauchy--Binet expresses each principal
minor as a sum over edge sets of the squared incidence determinant times
their weight product. A nonzero k by k incidence determinant selects a
k-edge forest, with exactly one unselected root in each tree, and its
square is one. Summing principal minors therefore gives the elementary
symmetric polynomial e_k(L) as a positive sum over k-edge forests, with
positive integer multiplicities. Its smallest epsilon power is the
minimum sum of k forest edge gaps. The graphic-matroid greedy argument
gives precisely gamma_1+...+gamma_k: the first k edges selected by Kruskal
minimize the weight among all k-edge forests. This includes tied gaps.

For decreasing positive eigenvalues, their first k product is at most
e_k and at least e_k divided by binomial(s,k). It follows successively
that lambda_k(L_epsilon)=Theta(epsilon^{gamma_k}). The eigenvalue
min--max principle and (1) transfer these powers to Sigma_epsilon.
Greedy basis construction needs O(N) oracle calls after sorting w;
testing all r(N-r) exchanges discovers H_C. The later calculations use
only this explicit graph.

### 3. The exact graph at every positive spectral layer

Fix a positive gap delta and let A_1,...,A_m be the components of the
graph of edges with gap strictly less than delta. Let Q map an element
vector to its component sums, and let P be orthogonal projection onto
vectors constant on each A_j. Every basis of energy below delta has
Qv_B=0 by (3).

**Lemma S4 (one transfer at a layer).** If h(B)=delta, then either
Qv_B=0 or Qv_B=e_b-e_a for a pair of distinct components joined by an
exchange edge of gap delta. Conversely every such exchange edge is
realized by a basis at energy delta.

**Proof.** In the nonnegative sum (2), either all gaps are strictly less
than delta, or exactly one is delta and every other gap is zero. In the
first case all projected differences vanish. In the second only the
gap-delta edge can survive, and its projection is one component transfer.
The converse uses the corresponding single-exchange basis. Different
matchings cannot change the component vector of the same basis.

Define Z_0=sum_{h(B)=0}q_B. For ordered distinct components a,b put

    g_ab^{delta}=Z_0^{-1} sum_{h(B)=delta, Qv_B=e_b-e_a} q_B.

The two orientations, if both present, contribute additively to the
undirected Laplacian. With S=diag(|A_1|,...,|A_m|), the compression of the
covariance to the orthonormal component-constant coordinates satisfies

    epsilon^{-delta} P Sigma_epsilon P -> S^{-1/2} L_delta S^{-1/2}, (5)

where the displayed identification uses vectors 1_{A_j}/sqrt(|A_j|).
Its positive rank is exactly the number of Kruskal merges at delta.

Indeed lower energies vanish under P, energies greater than delta vanish
after scaling, and the projected mean is O(epsilon^delta), so its outer
product is negligible. Equation (5) gives the exact leading quadratic
form at this layer. These are cardinality masses for the unnormalized
element covariance; they are not the variance masses of the single-cyclic-flat normalized theorem in Part V.

The same positive eigenvalues are the leading coefficients of the
covariance eigenvalues with power delta. One can see this by decomposing
into the span of energies below delta and its orthogonal complement. The
first block has smallest positive eigenvalue at least a constant times
epsilon^{delta_prev}, for some delta_prev< delta. The off-diagonal block
is O(epsilon^delta), because every lower-energy displacement lies wholly
in the first block. Its Schur correction is therefore
O(epsilon^{2delta-delta_prev})=o(epsilon^delta). Ordinary finite-dimensional
min--max or the Schur complement proves the assertion. At delta=0 the
leading form is the covariance of the entire optimal face distribution,
which must be treated directly; it is not described by the one-transfer
lemma.

### 4. All variance-normalized powers, including vanishing marginals

Delete the isolated vertices of H_C, equivalently all deterministic
coordinates. In the remainder use N for the active number of elements,
c for its number of components, and s=N-c. Define

    alpha_i=min{d_ij : ij incident to i},
    D_epsilon=diag(Sigma_epsilon),
    R_epsilon=D_epsilon^{-1/2} Sigma_epsilon D_epsilon^{-1/2}.

From (1) each diagonal entry of D_epsilon is
Theta(epsilon^{alpha_i}), with a strictly positive coefficient bounded
above and below for fixed M,q. Let S_epsilon=diag(epsilon^{alpha_i}).
The generalized Rayleigh min--max principle shows that each positive
eigenvalue of R_epsilon is comparable, by fixed positive constants, to
the corresponding eigenvalue of

    H_epsilon=S_epsilon^{-1/2} L_epsilon S_epsilon^{-1/2}.             (6)

**Theorem S5 (rooted-forest formula).** For k=0,...,s define nu_0=0 and

    nu_k=min_{(T,R): |T|=k}
          [sum_{e in T} d_e - sum_{i not in R} alpha_i],              (7)

where T ranges over spanning forests, including isolated vertices, and
R chooses exactly one root in each tree component. Then, in decreasing
eigenvalue order,

    lambda_k(R_epsilon)=Theta(epsilon^{kappa_k}),
    kappa_k=nu_k-nu_{k-1}.                                          (8)

The kappa_k are nonnegative and nondecreasing. They and all multiplicities
are exactly computable in polynomial time after H_C has been recovered,
with no further independence-oracle calls to M. In particular, all
unnormalized and normalized powers together require O(N_original^2)
oracle queries, not enumeration of the bases or their partition function.

#### Proof and the explicit optimization reduction

For a principal set I of size k,

    det(H_epsilon[I])
       =det(L_epsilon[I]) / product_{i in I}epsilon^{alpha_i}.

Apply the positive incidence Cauchy--Binet expansion from Corollary 3.
Its nonzero terms are precisely forests with one root in each component,
where the roots are E minus I. The minimum power in e_k(H_epsilon) is
(7), with no possible cancellation. The same product-of-largest-
eigenvalues bounds used above prove (8). Each matrix (6) has bounded
operator norm as epsilon tends to zero: every entry is bounded because
d_ij>=max(alpha_i,alpha_j). Thus its nonzero eigenvalue exponents are
nonnegative; their order gives monotonicity of the differences in (8).

For the algorithm replace every undirected edge ij by both arcs i->j and
j->i. Give arc i->j the nonnegative rational cost d_ij-alpha_i. Intersect
two explicitly given matroids on these arcs: the graphic matroid of the
underlying multigraph, with opposite arcs treated as parallel edges, and
the partition matroid allowing at most one outgoing arc per vertex. A
common independent set is exactly a forest oriented toward one root in
each tree. Its arc cost is the expression in (7). A minimum-weight common
independent set of cardinality k therefore computes nu_k. Cardinality k
can be imposed by truncating both matroids to rank k and asking for a
minimum-weight maximum-cardinality intersection; such an intersection
exists for every 0<=k<=s. Weighted matroid intersection is the classical
polynomial algorithm of Edmonds/Lawler/Frank, not a new algorithm claimed
here. The novelty candidate is the reduction of the full matroid boundary
spectrum to this explicit polynomial-size graph problem.

For fixed real input weights, the same reduction works in the exact
real-comparison/arithmetic model. For polynomial bit complexity assume
the w_i are rational in binary. No sampling theorem, Lorentzian property,
or basis-counting oracle is needed to compute these exponents.

### 5. Fast tests for normalized collapse and the worst exponent

Form a directed graph H_min by keeping arc i->j whenever
d_ij=alpha_i. Let z be its number of sink strongly connected components.
There is at least one sink in each component of H_C.

**Corollary S6 (ray-by-ray stability classification).** Exactly z-c
positive eigenvalues of R_epsilon tend to zero. All remaining N-z
positive eigenvalues stay bounded above and below by positive constants.
In particular, the normalized positive spectrum has a uniform lower
bound along the entire ray 0< epsilon<=1 if and only if H_min has a unique
sink strongly connected component within each matroid component.

**Proof.** Every term in the rooted-forest cost is nonnegative. A
zero-cost forest is exactly an oriented forest using H_min. Such a forest
must have at least one root in each sink SCC. Conversely choose one root
in each sink SCC. Every vertex can reach one of these roots; shortest
directed paths to the set of roots, with a fixed tie choice, produce an
acyclic zero-cost forest with exactly z roots and N-z arcs. Therefore
nu_k=0 precisely for 0<=k<=N-z. All larger nu_k are strictly positive.
By (8), nonnegative ordered powers give exactly N-z zero powers and
z-c positive powers. Continuity and strict positivity on any compact
epsilon interval bounded away from zero extend the asymptotic lower
bound to the whole ray.

For a connected component, select r_* minimizing alpha_i, and let

    b(i,r_*)=min_{paths i to r_*} max_{e on path} d_e.

Set b(r_*,r_*)=alpha_{r_*}, so the expression below is zero at the root.

**Corollary S7 (exact normalized gap power).** Within that component the
smallest positive normalized eigenvalue has power

    kappa_*=max_i [b(i,r_*)-alpha_i].                                (9)

The largest such kappa_* over components gives the full matrix's
smallest-positive-eigenvalue power. Every b(i,r_*) is read from the
maximum edge on the path in any minimum spanning tree. Thus the worst
normalized power needs only an MST and a linear traversal.

#### Proof

It suffices by (6) to use vertex masses m_i=epsilon^{alpha_i} and edge
conductances epsilon^{d_e}. Each path from i to the root attaining b has
at most N-1 edges. For any f, weighted variance is bounded by choosing
the value at the root as the center. Path Cauchy--Schwarz and
d_e<=b(i,r_*)<=alpha_i+kappa_* give

    min_a sum_i m_i(f_i-a)^2
       <= N^2 epsilon^{-kappa_*}
                         sum_{ij}epsilon^{d_ij}(f_i-f_j)^2.

This proves the spectral lower bound of order epsilon^{kappa_*}.
If kappa_*=0, boundedness of (6) gives the matching upper bound. Otherwise
choose a maximizing i and put b=b(i,r_*). Let U be the component of i in
the graph of edges with gap strictly below b. It excludes r_*. Every
j in U has b(j,r_*)=b, so maximality gives alpha_j>=alpha_i. Therefore
the minimum vertex exponent in U is alpha_i; the complement contains a
global minimum-alpha root. Every crossing edge has gap at least b, and
one has gap b. The Rayleigh quotient of an indicator of U, centered by
the weighted mean, has order

    epsilon^{b-max(min_U alpha,min_{U^c}alpha)}
       =epsilon^{b-alpha_i}=epsilon^{kappa_*}.

This is the matching upper bound. The MST bottleneck property follows
from its cycle/cut exchange argument: a lighter bottleneck path than an
MST path would allow replacement of a maximum path edge and reduce the
tree weight.

### 6. Arbitrary hierarchies already occur for graphic matroids

**Theorem S8 (prescribed normalized powers).** Let a>0 and let
beta_1,...,beta_{m-1}>0 be arbitrary, m>=2. There is a connected graphic
matroid on 2m elements of rank m, with unit baseline weights and a unique
maximum-w basis, such that every coordinate variance is
Theta(epsilon^a), whereas the positive variance-normalized covariance
powers are

    0 repeated m times, and beta_1,...,beta_{m-1},                    (10)

with the latter sorted for decreasing eigenvalue order. All positive
unnormalized powers are a repeated m times and a+beta_j.

#### Construction and proof

Take vertices o,1,...,m. Include spokes c_i from o to i, path edges j_i
from i to i+1 for i< m, and a second spoke j_m parallel to c_m. The basis
C={c_1,...,c_m} is a spanning tree. A path edge j_i has fundamental
circuit {j_i,c_i,c_{i+1}}, while j_m is parallel to c_m. Thus its
fundamental exchange graph is the path

    c_1, j_1, c_2, j_2, ..., c_m, j_m.

Define w(c_1)=0, w(c_i)=sum_{h< i}beta_h and
w(j_i)=w(c_i)-a for every i. The consecutive exchange gaps are

    a, a+beta_1, a, a+beta_2, ..., a+beta_{m-1}, a.

All are strictly positive. The matching identity (2) implies h(B)>0
for every B!=C, so C is the unique optimum. Every vertex is incident to
an edge with gap a, and no smaller edge, giving alpha_i=a everywhere.
The exchange graph is itself a tree, so Corollary S3 gives its complete
unnormalized powers. Since all diagonal variances are Theta(epsilon^a),
normalization subtracts a from every power, proving (10).

For m=2, a=1 and beta_1=2, the five bases have energies 0,1,1,2,3 and
Z(epsilon)=1+2epsilon+epsilon^2+epsilon^3. The raw positive powers are
1,1,3, while the normalized positive powers are 0,0,2. Thus normalized
joint information can collapse even when every coordinate freezes at
the same rate. Interior limiting marginal variances are unnecessary for
multiscale degeneration.

### 7. Dependencies, relation to existing work, and limits

The matching argument, graphic greedy algorithm, Cauchy--Binet identity,
Rayleigh min--max principle and weighted matroid intersection are
classical. A finite-support principal-minor method can recover powers
by enumerating bases and affine configurations. The local exchange
method in this part recovers **all**
weighted-matroid powers, including all normalized powers with vanishing
marginals, from the O(N^2) fundamental exchanges at one
maximum-weight basis. This does not require counting exponentially many
bases or a generic noncancellation assumption. It also gives intrinsic
sublevel partitions, the exact normalized-collapse count, the sharp
bottleneck exponent, and graphic realizations of arbitrary positive
hierarchies.

The general subject of eigenvalue powers and tropical characteristic
polynomials predates this work. Akian--Bapat--Gaubert's *Non-archimedean
valuations of eigenvalues of matrix polynomials*, Linear Algebra and its
Applications 498 (2016), 592--627, studies tropical eigenvalue bounds and
generic equality. No novelty is claimed for reading spectral powers from
positive characteristic coefficients. Its publisher record was inspected
at abstract/metadata level; full access was blocked:
https://www.sciencedirect.com/science/article/pii/S0024379516001646 .

The rooted-forest optimization step is a standard matroid intersection:
E. L. Lawler, *Matroid Intersection Algorithms*, ERL-M333 (1971), original
Berkeley report, especially Section 4 and the weighted algorithms:
https://www2.eecs.berkeley.edu/Pubs/TechRpts/1971/Archive/ERL-m-333.pdf .
The original text explicitly treats directed forests through graphic and
partition matroid intersection and gives polynomial algorithms. Andras
Frank's 1981 paper *A weighted matroid intersection algorithm*, Journal
of Algorithms 2(4), 328--336, DOI 10.1016/0196-6774(81)90032-8, is an
additional classical source; only publisher metadata/search text was
accessible here.

No spectral oracle lower bound is asserted: exact recovery of the entire
defect graph having quadratic query complexity does not itself imply
quadratic complexity for these spectral summaries. No exact polynomial
algorithm for leading coefficients is asserted. No uniform-in-N error
or growing-dimension likelihood result is asserted by this note. The
statistical implications must use the unnormalized score covariance;
the normalized powers describe a different parameter scaling.


## Part II. Integer-polymatroid allocations with arbitrary positive coefficients

### 1. Model, transfer graph, and statement

Let E={1,...,N}, and let f:2^E -> Z_{>=0} be normalized, nondecreasing,
and submodular. Write R=f(E), u_i=f({i}), and

    B_f = {x in Z_{>=0}^N : x(E)=R and x(S)<=f(S) for every S subset E}.

Here x(S)=sum_{i in S}x_i. This is the finite set of integer bases of the
polymatroid, not its full independence set. It is nonempty; an elementary
greedy proof is given in Section 2. Coordinates with u_i=0 are allowed.

Fix w in R^N and any maximizer x_* of w.x over B_f. A maximizer need not
be unique or be a vertex of the real base polytope. For every x in B_f,
put h(x)=w.(x_*-x)>=0. Fix arbitrary coefficients a_x>0, independent of
epsilon. Consider the allocation-valued exponential family

    P_epsilon(x) = a_x epsilon^{h(x)} / Z(epsilon),
    Z(epsilon) = sum_{y in B_f} a_y epsilon^{h(y)},    0< epsilon<=1.

The coefficients need not factor into coordinate weights and need not
satisfy a log-concavity condition. Let Sigma_epsilon=Cov_epsilon(X).
It is also the Fisher information for an additional unrestricted linear
tilt exp(theta.X), evaluated at theta=0.

An actual feasible transfer i->j, i!=j, means

    x_*-e_i+e_j in B_f.

Its gap is d_ij=w_i-w_j>=0, by optimality. Form an undirected graph H on
the N original coordinates by forgetting transfer orientations. If both
orientations are feasible, optimality forces w_i=w_j, so both gaps are
zero. We retain just one copy of such an undirected edge. Thus every edge
has a well-defined nonnegative gap d_e. The graph need not be bipartite.
Choose either sign for b_e=e_j-e_i and define

    L_epsilon = sum_{e in H} epsilon^{d_e} b_e b_e^T.

**Theorem P1 (allocation reduction).** If R>0, and

    K=|B_f| (max_x a_x)/(min_x a_x),

then, for every 0< epsilon<=1,

    K^{-2} L_epsilon <= Sigma_epsilon <= R^2 K L_epsilon.       (1)

The order is the positive-semidefinite order. If R=0 or B_f is a
singleton, both matrices are zero. For every a>=0,

    span{x-x_* : h(x)<=a}
       = span{b_e : d_e<=a}.                                  (2)

Consequently all unnormalized and variance-normalized covariance powers
are computed from this N-vertex graph by the formulas below. Given an
optimal allocation x_*, discovering H uses at most N(N-1) membership
queries to B_f, independently of R. The procedure never constructs the
natural matroid or its clones.

Constants in (1) can depend badly on R, the number of allocations, and
the coefficient ratio. The query bound and the exact powers, rather than
these constants, are the algorithmic conclusion.

### 2. The classical natural matroid, with a proof of the required facts

The natural matroid of an integer polymatroid is classical. We use the
explicit independent-set characterization in Bonin, Chun, and Fife,
*The Natural Matroid of an Integer Polymatroid*, SIAM Journal on Discrete
Mathematics 37(3) (2023), 1751-1770, DOI 10.1137/22M1521122; see Corollary
2.2 and Section 3 of the openly accessible original preprint:
https://arxiv.org/pdf/2209.03786 . The publisher metadata was checked at
https://epubs.siam.org/doi/10.1137/22M1521122 . Their introduction and
Section 2 attribute the underlying construction to earlier work of
Helgason and McDiarmid. No novelty is claimed for this construction or
for identifying polymatroid bases with clone-type vectors. The short
proof below makes the exact reduction used here self-contained.

For each i take a disjoint set U_i of u_i clones, and set U_S=union_{i in S}U_i.
A clone set A is declared independent when

    |A intersection U_S|<=f(S) for every S subset E.             (3)

Empty clone classes cause no difficulty. Heredity is immediate. To prove
augmentation, suppose A and B obey (3), |A|<|B|, but no element of B-A
can be added to A. Let a_i=|A intersection U_i|. For each b in B-A of
type i, failure to add b gives a set S_i containing i with
a(S_i)=f(S_i). This uses integrality: adding one to a feasible integer
left side can violate an integer upper bound only when that bound was
tight.

The sets tight at a are closed under union and intersection. Indeed,
submodularity and feasibility give

    f(S)+f(T) >= f(S union T)+f(S intersection T)
              >= a(S union T)+a(S intersection T)=a(S)+a(T),

and equality at S,T forces equality throughout. Let T be the union of
the chosen tight sets. Every element of B-A has type in T. Thus
|B intersection U_{E-T}|<=|A intersection U_{E-T}|, while feasibility of
B gives |B intersection U_T|<=f(T)=|A intersection U_T|. This contradicts
|B|>|A|. The system (3) is a matroid.

For completeness, any ordering pi of E gives a feasible allocation

    g_{pi(k)}=f(S_k)-f(S_{k-1}),
    S_k={pi(1),...,pi(k)}.                                    (4)

It is nonnegative and integral, and its total is R. For any T subset E,
submodularity in its diminishing-returns form gives, when pi(k) is in T,

    f(S_k)-f(S_{k-1})
       <= f(T intersection S_k)-f(T intersection S_{k-1}).

Summing these inequalities yields g(T)<=f(T). In particular g_i<=u_i.
Choosing g_i clones of each type gives an independent clone set of size
R. All independent clone sets have size at most f(E)=R by (3), so the
natural matroid has rank R. Its bases are precisely the clone sets whose
type-count vector belongs to B_f.

### 3. A matching at one allocation, allowing repeated transfers

We first recall and prove the one-way basis matching needed here. For
two bases C,B of any finite matroid there is a bijection matching every
j in B-C to a distinct i in C-B so that C-i+j is a basis. For a subset
T of B-C, let A(T) be its neighbors in C-B under these allowable
exchanges. For every j in T, the fundamental circuit of j in C+j has
all its other elements in (B intersection C) union A(T). Therefore
T is in the matroid closure of that set. Since (B intersection C) union T
is independent and (B intersection C) union A(T) is a subset of a basis,
the rank inequality gives |T|<=|A(T)|. Hall's theorem gives the matching.
This is a matching of allowable individual exchanges at C; simultaneous
exchange of every matched pair is not asserted or needed.

**Lemma P2 (nonnegative transfer decomposition).** For every y in B_f,
there is a multiset of feasible transfers at x_*, with at most R members,
such that

    y-x_* = sum_{(i->j) in M_y}(e_j-e_i),
    h(y)  = sum_{(i->j) in M_y}(w_i-w_j).                     (5)

Every gap in the second sum is nonnegative. Transfers may repeat.

**Proof.** In the natural matroid choose a base C of type vector x_*.
Choose a base B of type vector y with maximum coordinatewise overlap:
within U_i choose B intersection U_i to be a subset of C intersection U_i
if y_i<=x_{*,i}, and a superset if y_i>=x_{*,i}. Such clone choices are
possible, and any clone set of type y is a base by (3). An element removed
from C has a surplus type i with x_{*,i}>y_i; an added element has a
deficit type j with y_j>x_{*,j}. These types are different. The one-way
matching just proved gives clone exchanges C-c+b that are bases. Their
projected type vectors are x_*-e_i+e_j, so they are feasible transfers
at x_*. The number of pairs is

    |B-C|=|C-B|=one half of ||y-x_*||_1<=R.

Projecting the matching gives the first identity in (5); pairing with -w
gives the second. Every transfer has nonnegative gap since x_* is optimal.
Several clone exchanges can project to the same coordinate transfer,
which is why M_y is a multiset. This proves the lemma.

**Proof of Theorem 1.** Put v_y=y-x_*, p_*=P_epsilon(x_*),
mu=E v_X, and M_2=E[v_X v_X^T]. Since v_{x_*}=0, Cauchy-Schwarz on the
event X!=x_* yields

    (u^T mu)^2 <= (1-p_*) E[(u^T v_X)^2],

for every u. Hence p_* M_2<=Sigma_epsilon<=M_2. Also
p_*>=K^{-1}. For each undirected edge choose one feasible orientation
and its allocation y_e=x_*-e_i+e_j. Different undirected edges give
different chosen allocations, and
P_epsilon(y_e)>=K^{-1} epsilon^{d_e}. Their terms in M_2 give the lower
bound in (1).

For the upper bound use (5). Its length is at most R; Cauchy-Schwarz
gives v_y v_y^T<=R sum_{copies e in M_y} b_e b_e^T. Since each edge
occurs at most R times, and h(y)>=d_e for every such edge,

    epsilon^{h(y)} v_y v_y^T
       <= R^2 sum_{e used in M_y} epsilon^{d_e} b_e b_e^T
       <= R^2 L_epsilon.

We have P_epsilon(y)<=A epsilon^{h(y)}, where
A=(max a_x)/(min a_x). Sum over at most |B_f| allocations to get
M_2<=R^2 K L_epsilon. This explicitly accounts for repeated coordinate
transfers; the factor R from the 0/1 basis proof alone is insufficient
for this argument.

For (2), each edge vector is, up to sign, a displacement of one feasible
single-transfer allocation of energy d_e. Conversely, if h(y)<=a, every
term in (5) has gap at most a and represents a graph edge. This proves
both inclusions.

The right side of (2) is the space of vectors with zero coordinate sum
on each connected component of the graph with edges d_e<=a. Therefore
the filtration and its component partitions do not depend on which
optimal x_* was chosen: two choices differ by an energy-zero displacement,
which already lies in every sublevel span. A coordinate is constant on
B_f exactly when it is isolated in H. One direction follows from (5);
the other follows from a feasible transfer on an incident edge.

### 4. Every unnormalized spectral power

Let c be the number of connected components of H, counting isolated
vertices, and let s=N-c. Run Kruskal's algorithm and let

    gamma_1<=...<=gamma_s

be the edge gaps of any minimum spanning forest, counted with
multiplicity. For the positive eigenvalues in decreasing order,

    lambda_k(Sigma_epsilon)=Theta(epsilon^{gamma_k}),
    k=1,...,s.                                                (6)

All constants here and below are for the fixed finite model. The rank is
exactly s for every epsilon>0. The remaining c eigenvalues vanish
identically, corresponding to the fixed component totals.

Here is a direct derivation. An incidence factorization of L_epsilon and
Cauchy-Binet show that every principal minor is a sum with nonnegative
coefficients. A term selecting k edges is nonzero precisely when these
edges form a forest and the removed rows select exactly one root of
each tree, including isolated vertices. Its exponent is the sum of the
selected edge gaps. Thus the kth elementary symmetric polynomial of the
positive eigenvalues has valuation equal to the minimum total weight
of a k-edge forest. The ordinary graphic-matroid greedy argument gives
this weight as gamma_1+...+gamma_k: after processing any gap threshold,
Kruskal has the maximum independent number of edges available there,
which proves the minimum-sum claim for every prefix size.

For descending positive eigenvalues l_1,...,l_s, their first k-fold
product is at most the kth elementary symmetric polynomial and at least
that polynomial divided by binomial(s,k). Thus successive ratios give
l_k=Theta(epsilon^{gamma_k}). Comparison (1) transfers each eigenvalue
order to Sigma_epsilon by min-max. This proof uses no cancellation
assumption and no enumeration of B_f.

### 5. Every variance-normalized spectral power

Remove the isolated coordinates and write n for the remaining number,
c for the remaining number of components, and s=n-c. If n=0, the
normalized matrix is empty and there are no positive powers. Otherwise
define

    alpha_i=min_{e incident to i} d_e,
    D_epsilon=diag(Sigma_epsilon),
    R_epsilon=D_epsilon^{-1/2} Sigma_epsilon D_epsilon^{-1/2}.

Equation (1) gives Var(X_i)=Theta(epsilon^{alpha_i}). Put
S_epsilon=diag(epsilon^{alpha_i}). Ordered generalized Rayleigh
min-max, using both (1) and D_epsilon comparable to S_epsilon, shows
that the positive eigenvalues of R_epsilon are comparable to those of

    H_epsilon=S_epsilon^{-1/2} L_epsilon S_epsilon^{-1/2}.       (7)

For k=0,...,s, set nu_0=0 and

    nu_k=min_{(F,T): |F|=k}
              [sum_{e in F}d_e - sum_{i not in T}alpha_i],      (8)

where F is a spanning forest on the n active vertices and T contains
exactly one root per tree, including isolated vertices. Then

    lambda_k(R_epsilon)=Theta(epsilon^{kappa_k}),
    kappa_k=nu_k-nu_{k-1},    k=1,...,s.                       (9)

The kappa_k are nonnegative and nondecreasing. To prove this, divide each
principal minor of L_epsilon by the product of epsilon^{alpha_i} over
its retained coordinates. The same positive forest expansion shows that
the kth elementary symmetric polynomial of (7) has minimum exponent
(8). The product comparison from Section 4 proves (9). Every entry of
(7) stays bounded: d_ij>=max(alpha_i,alpha_j). Hence its operator norm
stays bounded, which implies nonnegativity; ordering of eigenvalues
implies monotonicity.

The optimization in (8) is polynomial on the explicit graph. Replace
each undirected edge by both bookkeeping arcs and give i->j the cost
d_ij-alpha_i>=0. Intersect the graphic matroid of this multigraph,
treating opposite arcs as parallel, with the partition matroid that
allows at most one outgoing arc at each vertex. A common independent
set is exactly a forest oriented towards one root in each tree, and its
cost is the expression in (8). The minimum-weight common independent
set of cardinality k computes nu_k. Truncating both matroids to rank k
enforces this cardinality in standard weighted matroid intersection.
The two bookkeeping arcs are not assertions that both allocation
transfers are feasible.

This use of weighted matroid intersection is classical. An accessible
primary source is E. L. Lawler, *Matroid Intersection Algorithms*,
Berkeley ERL-M333 (1971), especially its directed-forest formulation and
weighted algorithm:
https://www2.eecs.berkeley.edu/Pubs/TechRpts/1971/Archive/ERL-m-333.pdf .
The new candidate conclusion here is the reduction from all boundary
spectral powers of the allocation model to this polynomial-size graph.

### 6. Collapse count and the exact worst normalized exponent

On the active coordinates form the directed graph D_min by retaining
the bookkeeping arc i->j exactly when d_ij=alpha_i. Let z be its number
of sink strongly connected components. Then exactly

    z-c positive normalized eigenvalues tend to zero,           (10)

and the other n-z positive eigenvalues have power zero. Indeed (8) has
nonnegative arc costs, so a zero-cost rooted forest uses exactly arcs
of D_min. Each sink strongly connected component requires a root.
Conversely, choose one root in every sink component. Every vertex can
reach one of these roots. Choosing a first edge along a shortest path
to the set of roots gives an acyclic zero-cost forest with n-z edges.
Thus nu_k=0 exactly up to k=n-z. The nonnegative ordered differences in
(9) give (10). In particular, the positive normalized spectrum has a
positive lower bound on the whole fixed ray 0< epsilon<=1 exactly when
each component of H has one sink component in D_min. The extension from
small epsilon to the whole ray uses continuity and fixed positive rank.

For each connected component choose r_* minimizing alpha. Define the
bottleneck distance

    b(i,r_*)=min_{paths i to r_*} max_{e on path}d_e,
    b(r_*,r_*)=alpha_{r_*}.

The smallest positive normalized eigenvalue within that component has
the exact power

    kappa_*=max_i [b(i,r_*)-alpha_i].                           (11)

The maximum of (11) over components is the power of the smallest
positive eigenvalue of the full normalized covariance. The distances
are the maximum edge gaps on paths in any minimum spanning tree.

To check (11), use the equivalent graph problem (7), with masses
m_i=epsilon^{alpha_i} and edge conductances epsilon^{d_e}. Centering a
function at its value at r_*, and applying Cauchy-Schwarz on bottleneck
paths of at most n-1 edges, gives

    min_a sum_i m_i(g_i-a)^2
       <= n^2 epsilon^{-kappa_*}
                        sum_{ij}epsilon^{d_ij}(g_i-g_j)^2.

This proves a lower bound of order epsilon^{kappa_*} for the gap.
If kappa_*=0, boundedness of (7) gives the matching upper bound. If it
is positive, choose a maximizing i, put b=b(i,r_*), and take U to be
the component of i in the graph with gaps strictly below b. Then
r_* is outside U. Every j in U has b(j,r_*)=b, so maximality implies
alpha_j>=alpha_i. The minimum mass exponent on U is alpha_i, while
the complement contains the global minimum-alpha root. All crossing
gaps are at least b, with one equal to b. The weighted-mean-centered
indicator of U therefore has Rayleigh quotient of order
epsilon^{b-alpha_i}=epsilon^{kappa_*}. This proves the other bound.
The minimum-spanning-tree bottleneck property follows by replacing a
maximum tree-path edge if a path with a smaller bottleneck existed.

### 7. Positive information layers and the critical Poisson experiment

The normalized matrix describes a rescaling by marginal standard
deviations. The statistical assertions here use the unnormalized score
covariance and the energy gaps delta, not the powers kappa_k in (9).

Fix delta>0. Let A_1,...,A_m be the components of the graph with gaps
strictly below delta, and let Q:R^N -> R^m sum coordinates in each A_a.
Write z(x)=Q(x-x_*). The multiset identity (5) gives the following exact
layer statement:

    h(x)< delta  implies z(x)=0;
    h(x)=delta  implies z(x)=0 or z(x)=e_b-e_a, a!=b.           (12)

For the second assertion, every matched transfer crossing distinct
components has gap at least delta. With total energy delta there can
be at most one such transfer. If one is present, its gap equals delta
and every other transfer has gap zero. Projection gives one directed
unit vector difference. If none is present, the projection is zero.
Conversely a feasible gap-delta transfer crossing two components gives
an allocation with that displacement and energy. This remains true
when some projected transfers repeat.

Put Z_0=sum_{h(x)=0}a_x and

    g_ab=(1/Z_0) sum_{h(x)=delta, z(x)=e_b-e_a} a_x.             (13)

An empty sum is zero. The set of positive g_ab is exactly the directed
quotient-edge support exposed by feasible gap-delta transfers at x_*.
This support can therefore be recovered from H, although the numerical
coefficients in (13) can require summing many allocations.

In the orthonormal component-constant coordinates 1_{A_a}/sqrt(|A_a|),
the scaled compression of the original covariance converges to

    epsilon^{-delta} P Sigma_epsilon P
          -> S^{-1/2} L_delta S^{-1/2},
    S=diag(|A_1|,...,|A_m|),                                   (14)

where L_delta=sum_{a,b}g_ab(e_b-e_a)(e_b-e_a)^T. Here P denotes
orthogonal projection onto the component-constant subspace, with that
subspace identified by the displayed orthonormal basis. Equation (12)
annihilates all lower energies, the higher energies vanish after scaling,
and the projected mean is O(epsilon^delta), so its outer product is
negligible. The masses in S count original coordinates, not clones or
allocated units. The rank is c(G_{< delta})-c(G_{<=delta}). These positive
eigenvalues are also the leading constants for the full covariance
eigenvalues with exponent delta: the lower-energy block has smallest
positive eigenvalue of order epsilon^{delta_prev}, delta_prev< delta,
the off-diagonal block is O(epsilon^delta), and the Schur correction is
O(epsilon^{2delta-delta_prev})=o(epsilon^delta). If the lower block is
empty there is no correction. The zero-energy layer instead uses the
full optimal-face covariance and is not described by (12).

**Corollary P3 (finite critical allocation experiment).** Keep f, w,
and all positive a_x fixed. For component fields theta in a fixed compact
subset Theta of R^m, define

    P_{epsilon,theta}(x)
       = a_x epsilon^{h(x)} exp(theta.z(x)) / Z_epsilon(theta).

For n independent allocations, suppose epsilon tends to zero and
n epsilon^delta -> tau with 0< tau< infinity. The experiment converges,
uniformly over Theta in Le Cam distance, to independent counts

    Y_ab ~ Poisson(tau g_ab exp(theta_b-theta_a)),               (15)

over the ordered pairs with g_ab>0. This is a fixed finite experiment.
It does not assert a simultaneous product decomposition when parameters
at faster layers are also unknown. The coefficients a_x are fixed and
strictly positive on the full support; changing the support or allowing
epsilon-dependent coefficients requires a separate analysis.

Here is the reduction, spelling out the normalization and both
directions of the experiment comparison. Split B_f into

    A_0={x:z(x)=0},
    A_ab={x:h(x)=delta and z(x)=e_b-e_a},
    A_bad={x:z(x)!=0 and h(x)>delta}.

These sets exhaust the support by (12). If A_bad is nonempty, finiteness
gives eta>0 such that h(x)>=delta+eta there. Uniformly on compact Theta,
P_{epsilon,theta}(A_bad)=O(epsilon^{delta+eta}), so a sample of size n
contains a bad observation with probability o(1). If A_bad is empty,
this error is zero. Conditional on no bad observations, the category
counts have a multinomial distribution with rare-cell probabilities

    p_ab(epsilon,theta)
       = epsilon^delta [sum_{x in A_ab}a_x] exp(theta_b-theta_a)
         / [A_0(epsilon)+epsilon^delta
                         sum_{c,d}(sum_{x in A_cd}a_x)
                                      exp(theta_d-theta_c)],
    A_0(epsilon)=sum_{x in A_0}a_x epsilon^{h(x)} -> Z_0.

Consequently n p_ab -> tau g_ab exp(theta_b-theta_a) uniformly. The
finite rare-cell multinomial converges in total variation to independent
Poisson counts. For example the usual rare-cell coupling bound is at
most 2n (sum_ab p_ab)^2, which tends to zero, and the finite Poisson
mean differences tend to zero uniformly as well.

Conversely, given category counts with total at most n, choose their
positions uniformly in the ordered sample. In cell A_ab draw the
allocation mark with probabilities a_x/sum_{y in A_ab}a_y. In the
remaining positions draw from A_0 with probabilities
a_x epsilon^{h(x)}/A_0(epsilon). These conditional mark laws do not
depend on theta, and reconstruct the original experiment conditional
on no bad observations. For limiting Poisson counts with total larger
than n, use any fixed output; this event has probability tending to
zero uniformly because all limiting means are bounded. Thus the same
total-variation approximations provide parameter-free kernels in both
directions and prove (15).

This is precisely the extension of the one-transfer and Poisson
arguments in Part IV, Sections 2–3, from bases to
integer allocations. Its structural input is (5), not an assumption of
independent allocated units.

#### Fixed full-coordinate alternatives and all testing thresholds

**Proposition P4 (exact testing energy).** For a full-coordinate field
theta in R^N, put v_x=x-x_* and

    P_{epsilon,theta}(x)
       =a_x epsilon^{h(x)} exp(theta.v_x)/Z_epsilon(theta).

Fix theta,phi, and let u=theta-phi. Their distributions are identical
for every epsilon>0 if and only if u is constant on each connected
component of H. Otherwise define

    delta=min{d_ij : ij in H and u_i!=u_j}.                    (16)

This is also min{h(x):u.v_x!=0}. If delta>0, use the squared Hellinger
convention H^2(P,Q)=1-sum_x sqrt(P(x)Q(x)). Then

    H^2(P_{epsilon,theta},P_{epsilon,phi})
       =C(theta,phi) epsilon^delta+o(epsilon^delta),

    C(theta,phi)
       =[2 Z_0(phi)]^{-1}
         sum_{h(x)=delta} a_x exp(phi.v_x)
                                  (exp(u.v_x/2)-1)^2 >0,
    Z_0(phi)=sum_{h(x)=0}a_x exp(phi.v_x).                    (17)

For n independent allocations, n epsilon^delta ->0 gives total
variation distance tending to zero; n epsilon^delta ->infinity gives
total variation distance tending to one. In the critical regime
n epsilon^delta ->tau in (0,infinity), the Hellinger affinity tends to
exp(-tau C(theta,phi)), and total variation stays strictly between zero
and one. More precisely its limit is the total variation between the
two corresponding finite Poisson laws in Corollary P3, after absorbing
the fixed phi into a'_x=a_x exp(phi.v_x). If delta=0, the two optimal-face
limits already differ, and any n tending to infinity consistently
distinguishes them.

**Proof.** Equality of the two full-support laws is equivalent to
u.v_x being constant over B_f. Its value at x_* is zero, and the
single-transfer allocations show this is equivalent to u_i=u_j on
every edge of H, hence to constancy on components. For an identifiable
difference, (5) shows that u.v_x!=0 requires at least one matched
transfer with u_i!=u_j, and therefore h(x)>=delta. A single-transfer
allocation at a minimizing edge attains equality, proving (16).

In particular u.v_x=0 for all h(x)< delta. Define A_epsilon=Z_epsilon(phi).
The partition differences, rather than the partitions separately, have
the expansions

    Z_epsilon(theta)-A_epsilon
       =epsilon^delta D+o(epsilon^delta),
    Z_epsilon((theta+phi)/2)-A_epsilon
       =epsilon^delta F+o(epsilon^delta),

where

    D=sum_{h=delta}a_x exp(phi.v_x)(exp(u.v_x)-1),
    F=sum_{h=delta}a_x exp(phi.v_x)(exp(u.v_x/2)-1).

All lower-energy terms cancel exactly in these differences, even when
they are larger than epsilon^delta. Since A_epsilon -> Z_0(phi)>0,
the exact affinity identity

    sum_x sqrt(P_{epsilon,theta}(x)P_{epsilon,phi}(x))
       = Z_epsilon((theta+phi)/2)
          / sqrt[Z_epsilon(theta)Z_epsilon(phi)]

gives H^2=epsilon^delta(D/2-F)/Z_0(phi)+o(epsilon^delta).
The identity (e^t-1)-2(e^{t/2}-1)=(e^{t/2}-1)^2 proves (17).
A minimizing single-transfer allocation makes at least one summand
strictly positive.

Product affinities are nth powers. If A_n denotes that affinity, the
inequalities 1-A_n<=TV<=sqrt(1-A_n^2) prove the two extreme testing
phases and the strict critical bounds. For the exact critical limit,
u is constant on every component of G_{< delta} by definition (16).
After absorbing phi in the positive atom coefficients, the two fields
are component fields at this layer, so the two-point instance of
Corollary P3 applies and gives convergence of total variation to its
Poisson value. When delta=0, a gap-zero transfer changes u.v_x on the
optimal face, making the two limiting full-support face laws distinct.
Their limiting affinity is strictly below one, so its nth power tends
to zero whenever n tends to infinity. This proves the last assertion.

### 8. What the oracle guarantee does and does not provide

With a promised optimal x_*, test the ordered allocations x_*-e_i+e_j
for all i!=j. There are at most N(N-1) tests; negative coordinates can
be rejected without an oracle call. Merge reciprocal zero-gap edges.
All later operations use only the explicit graph: Kruskal, directed
strong components, bottleneck paths, and weighted matroid intersection.
For rational w in binary these operations are polynomial in N and the
weight bit lengths. Coordinates in the membership queries use O(log(R+1))
bits. No step is linear in the expanded number sum_i f({i}) of clones.
For arbitrary exact real w the same statement uses an exact
comparison/arithmetic model. The a_x need not be queried at all to
recover the exponents.

Obtaining x_* is a different input question. If a value oracle for f is
available, sort w_{pi(1)}>=...>=w_{pi(N)} and use (4). It takes N value
queries, since f(empty)=0 is known. Feasibility was proved above, and
for any x in B_f the identity

    w.x = w_{pi(N)} R
          + sum_{k=1}^{N-1}(w_{pi(k)}-w_{pi(k+1)}) x(S_k)

shows it is maximized by the greedy allocation, which has x(S_k)=f(S_k).
This proof also covers negative weights and ties. It does not assert
that a membership oracle for B_f alone optimizes in polynomial time.
Nor is a B_f-membership call a single f-value call: those are distinct
oracles. Any implementation simulating membership from a value oracle
must separately account for the inequality-separation computation.

The theorem computes exact powers and their multiplicities. It gives
neither an efficient general sampler, nor a polynomial algorithm for
the coefficients (13), nor a dimension-uniform comparison constant.
The graph itself can be dense. No lower bound of order N^2 is claimed
for computing spectral summaries.

### 9. Verification and relation to the original matroid model

The program `check_polymatroid_spectral_powers.py` performs exact finite
diagnostics, with quantities recorded in `polymatroid_spectral_powers.json`.
The checks enumerate small integer base supports independently from
the transfer graph, verify a transfer matching for every allocation,
compare all spectral powers against exact positive principal-minor
valuations, compare every rooted-forest cost, check the strict layer
statement, and exercise tied optima, deterministic coordinates, and
zero total rank. An additional oracle-only example has R=10^100 and
uses six possible coordinate-transfer queries; it does not enumerate
that enormous support or test its sampling distribution. The diagnostics
are examples, not a substitute for the universal proofs above.

The recorded run passed all nine enumerated models and all 17 choices
of optimal allocation: 163 allocation matchings (42 with repeated
transfers), 62 covariance principal-minor valuations, 137 rooted-forest
shapes, 54 filtration thresholds, and 439 layer-allocation checks. At
epsilon=1/2 and epsilon=1, with arbitrary positive atom coefficients,
412 exact principal minors verified the two finite-strength
positive-semidefinite comparisons. The huge-allocation diagnostic used
six membership queries and constructed no clones.

For f the rank function of a matroid, every coordinate of an integer
base is 0 or 1, and B_f is its basis-indicator set. Taking
a_x=product_i q_i^{x_i} recovers the original weighted-matroid family.
Thus all preceding matroid results remain valid special cases. In that
special case transfers in (5) do not repeat, and the sharper upper
constant from Part I can be retained. The new scope
allows multiple integer units in one coordinate and arbitrary fixed
positive coefficients on allocations. It does not infer equivalent
theorems for arbitrary finite lattice supports that lack the transfer
decomposition (5).


## Part III. Uniform finite-strength graphic information geometry

### 1. Model and exact normalizer

Let G=(A,B,E) be a finite connected bipartite graph, both parts nonempty. Form the hub multigraph of Theorem 4.2 in Part V: two parallel spokes from the hub to each a in A, one anchor from the hub to each b in B, and the edges ab of G. The two a-spokes have weight t exp(theta_a). In group b the anchor and graph edges have weights exp(theta_b) q_b0 and exp(theta_b) q_ba, respectively, with every specified weight positive. Put Q_b=q_b0+sum_a q_ba and w_b=(q_ba) indexed by A. Zero entries correspond to nonedges.

Every spanning tree has a component count vector z: the number of chosen edges from each face group minus one. Its law is the finite exponential family

    P_(t,theta)(T) = q_T t^(-k(T)) exp(theta^T z(T)) / [Z_0 R_t(theta)].

Part V proves by the matrix-tree identity and a Schur complement that

    R_t(theta) = det(I+M(theta)),
    M(theta) = sum_b C_b(theta),
    C_b(theta) = (exp(theta_b)/(2t)) D_A^(-1/2)
                 [diag(w_b)-w_b w_b^T/Q_b] D_A^(-1/2),
    D_A = diag(exp(theta_a)).                                      (1)

This identity is inherited, not claimed as a new result. Each C_b is positive semidefinite, has nonpositive off-diagonal entries, and has diagonal

    (C_b)_aa = lambda_ab(theta)/t,
    lambda_ab(theta)=g_ab exp(theta_b-theta_a),
    g_ab=q_ba(Q_b-q_ba)/(2Q_b).                                    (2)

Let f_t=log R_t and J_t=Hessian f_t=Cov_(t,theta)(z), the exact component-field Fisher matrix. Let

    L(theta)=sum_ab lambda_ab(theta)(e_b-e_a)(e_b-e_a)^T,
    eta(theta)=max_(a in A) [sum_b lambda_ab(theta)/t],
    kappa(theta)=exp{[max_(a in A)theta_a-min_(a in A)theta_a]/2}.
                                                                    (3)

All matrices J_t and L have the common-shift vector in their kernel. No bounded degree, bounded total graph size, or lower bound on the graph spectral gap will be imposed.

### 2. Uniform multiplicative information theorem

**Theorem U1.** For every finite graph and every t>0 and theta,

    [1-2(1+kappa)eta] L(theta)/t <= J_t(theta) <= L(theta)/t             (4)

in the Loewner order. The lower bound is informative when its bracket is positive. In particular, if all A-side fields are equal, then

    (1-4 eta)L(theta)/t <= J_t(theta) <= L(theta)/t.                    (5)

The constants are independent of the number of vertices, the smallest positive eigenvalue of L, and the total leading defect intensity sum_ab lambda_ab/t.

**Proof.** Fix an arbitrary direction h indexed by A union B. Write

    delta_ba=h_b-h_a,
    d_bij=(delta_bi+delta_bj)/2.

Along theta+s h, the ij entry of C_b is multiplied by exp(s d_bij). Consequently

    M'_ij=sum_b d_bij (C_b)_ij,
    M''_ij=sum_b d_bij^2 (C_b)_ij,
    E:=tr M''=sum_ba (C_b)_aa delta_ba^2=h^T L(theta)h/t.             (6)

Let S=(I+M)^(-1). The matrix S is positive semidefinite with 0< S<=I, and it is entrywise nonnegative. For the latter claim, I+M is a positive-definite symmetric matrix with nonpositive off-diagonal entries. Choose beta at least its largest eigenvalue. Then N=beta I-(I+M) is entrywise nonnegative with spectral radius strictly below beta, and S=beta^(-1) sum_(k>=0)(N/beta)^k is entrywise nonnegative.

The second directional derivative is exactly

    h^T J_t h=tr(S M'')-tr(S M' S M').                              (7)

The last trace is nonnegative. Every off-diagonal entry of M'' is nonpositive, whereas S is entrywise nonnegative and S_ii<=1. Thus

    tr(S M'')<=sum_i M''_ii=E,

which proves the upper bound in (4) for every t.

For the lower bound, positive semidefiniteness and functional calculus give

    0<=I-S=M(I+M)^(-1)<=M.

Since M_ii<=eta, we have 1-S_ii<=eta. Applying the positive-semidefinite Cauchy-Schwarz inequality to I-S gives 0<=S_ij<=eta for i!=j. Also, by the explicit entries in (1),

    sum_(j!=i) |(C_b)_ij|
       = (C_b)_ii sum_(j!=i) [q_bj/(Q_b-q_bi)] exp((theta_i-theta_j)/2)
       <=kappa (C_b)_ii.                                         (8)

Here the sum of q_bj over j!=i in A is at most Q_b-q_bi; the omitted anchor is positive. Formula (8) is also valid when q_bi=0, because the entire ith row of C_b vanishes.

Using ((x+y)/2)^2<=(x^2+y^2)/2, symmetry, and nonnegativity of S_ij gives

    tr(S M'')
       >=sum_bi delta_bi^2 [S_ii(C_b)_ii-sum_(j!=i) S_ij |(C_b)_ij|]
       >=[1-(1+kappa)eta] E.                                    (9)

It remains to bound the second term of (7). Because all C_b have the same sign in each fixed matrix position, sum_b |(C_b)_ij|=|M_ij|. Positive semidefiniteness of M yields |M_ij|<=sqrt(M_ii M_jj)<=eta. Weighted Cauchy-Schwarz therefore gives

    ||M'||_F^2
       <=sum_ij [sum_b |(C_b)_ij|][sum_b |(C_b)_ij|d_bij^2]
       <=eta sum_bij |(C_b)_ij|d_bij^2
       <=eta sum_bi delta_bi^2 sum_j |(C_b)_ij|
       <=(1+kappa)eta E.                                        (10)

Since ||S||<=1,

    tr(S M' S M')=||S^(1/2) M' S^(1/2)||_F^2<=||M'||_F^2.

Combining (7), (9), and (10) proves (4). This proof treats all directions, including arbitrarily small graph-energy directions, in the same relative norm. QED.

### 3. A growing-graph form and inverse information

Suppose g_ab>0 and the parameters lie in the coordinate box |theta_v|<=K. Let D=max_a sum_b g_ab. Then eta<=exp(2K)D/t and kappa<=exp(K), so

    (1-epsilon_t)L(theta)/t <= J_t(theta) <= L(theta)/t,
    epsilon_t=2(1+exp K)exp(2K)D/t.                              (11)

This holds uniformly over the box and over every graph size. It continues to hold for a sequence of graphs with D/t tending to zero, even if the graph's algebraic connectivity tends to zero arbitrarily rapidly.

If epsilon_t<1, connectedness and (11) imply that J_t is positive definite on H=1-perp. Inversion on H gives

    t L(theta)^+ <= J_t(theta)^+ <= t/(1-epsilon_t)L(theta)^+.     (12)

Thus for any contrast c with sum_v c_v=0, its exact inverse-information energy is within the same factors of t c^T L^+c. In particular, for c=e_u-e_v this is t times the effective resistance of the defect graph, with a relative error independent of that resistance. For n independent samples, all information matrices multiply by n and inverse-information energies divide by n. This is an information comparison; an estimator upper-risk theorem requires a separate statistical argument.

If a numerical or oracle procedure returns a spectral graph approximation (1-alpha)L<=Lhat<=(1+alpha)L with 0<=alpha<1, then

    (1-epsilon_t)/(1+alpha) I <= Lhat_H^(-1/2)(tJ_t)_H Lhat_H^(-1/2)
                               <=1/(1-alpha) I.                  (13)

Therefore the graph supplies a uniformly conditioned preconditioner for the exact Hessian on H even when L itself is arbitrarily ill-conditioned. This is a statement about the preconditioned Hessian; it does not by itself claim a full running-time bound for fitting the likelihood.

### 4. Uniform nonlinear information comparison

Define Q_(t,theta) to be the experiment observing mutually independent counts

    N_ab ~ Poisson(lambda_ab(theta)/t).

Its log partition function in the component fields is A(theta)/t, where A=sum_ab lambda_ab, and its Fisher matrix is L(theta)/t. Suppose a convex parameter region Theta obeys sup_Theta 2(1+kappa)eta<=epsilon<1. For all theta,phi in Theta,

    (1-epsilon) KL(Q_(t,theta) || Q_(t,phi))
       <= KL(P_(t,theta) || P_(t,phi))
       <= KL(Q_(t,theta) || Q_(t,phi)).                           (14)

Indeed the KL divergence of either exponential family is its log-partition Bregman divergence. For any twice continuously differentiable function F and d=phi-theta,

    F(phi)-F(theta)-grad F(theta)^T d
       =integral_0^1 (1-s) d^T Hessian F(theta+s d)d ds.

Apply (4) pointwise along the segment. The independent-Poisson divergence is explicitly

    (1/t)sum_ab [lambda_ab(theta) log(lambda_ab(theta)/lambda_ab(phi))
                 -lambda_ab(theta)+lambda_ab(phi)].             (15)

For n iid samples both sides of (14) multiply by n, with no new error factor. This comparison is valid for dimensions growing with n and t. It does not assert total-variation or Le Cam equivalence of the two experiments: KL comparisons between parameter pairs do not alone produce parameter-independent reconstruction kernels.

The same integrated-Hessian argument applies to the midpoint Jensen gap. If Aff denotes Hellinger affinity, then

    [-log Aff(P_theta,P_phi)]
       lies between (1-epsilon) and 1 times [-log Aff(Q_theta,Q_phi)]. (16)

For an exponential family, Aff(P_theta,P_phi)=exp{F((theta+phi)/2)-[F(theta)+F(phi)]/2}; a twice-integrated second-derivative representation of this Jensen gap proves (16). Again, the result tensorizes exactly for iid samples.

### 5. Sharpness of the local degree scale

**Theorem U2.** The condition max_a sum_b lambda_ab/t tending to zero cannot be removed from a uniform relative comparison, even within connected hub constructions. Its order is sharp.

Take G to be a star with A containing one vertex a. Then M is the 1-by-1 matrix eta=sum_b lambda_ab/t, and

    f_t(theta)=log(1+eta).

Choose a direction h for which h_b-h_a=1 on every edge. Along this direction eta is multiplied by exp(s), so

    h^T J_t h=eta/(1+eta)^2,
    h^T Lh/t=eta,
    (h^T J_t h)/(h^T Lh/t)=(1+eta)^(-2).                         (17)

Every positive star conductance is realizable by the graphic construction in Part V. In particular, unit conductances give eta=|B|/t. If eta does not tend to zero, the ratio in (17) does not tend to one. At small eta its relative loss is 2eta+O(eta^2), while (5) supplies a universal loss at most 4eta. Thus neither a lower-order error in the local scale nor a size-free statement omitting this scale can hold uniformly. This is sharpness in order; the universal constant 4 has not been optimized.

### 6. Information comparison when the face has vanishing probability

The leading total defect intensity A/t may diverge even when the local scale eta tends to zero. In that regime the fixed-support proof based on a dominant defect-zero event is unavailable, but (4) remains valid.

For theta_A constant, M has absolute row sum at most 2eta, so ||M||<=2eta. The exact zero-defect probability equals 1/R_t. Since log(1+x)>=x/(1+rho) for 0<=x<=rho,

    P_(t,theta)(k=0)
      =det(I+M)^(-1)
      <=exp{-tr M/(1+2eta)}
      =exp{-A(theta)/[t(1+2eta)]}.                              (18)

For a sequence of connected bipartite paths with unit g_ab, theta=0, and t tending to infinity while |E|/t tends to infinity, eta<=2/t tends to zero, but the right side of (18) tends to zero. Nevertheless

    (1-8/t)L/t <= J_t <= L/t.                                   (19)

This example simultaneously allows a graph spectral gap of order |V|^(-2), a vanishing face probability, and a relative information error of order 1/t. The theorem therefore removes both dependence on total graph size and the spurious need for a perturbation small relative to the least graph eigenvalue.

### 7. Attribution and limits

The determinant normalizer, matrix-tree theorem, exponential-family Hessian identity, and inverse-information interpretation are existing tools. The new candidate here is the direct graph-energy relative Hessian estimate (4), together with its dimension-uniform nonlinear consequences and sharp local-degree obstruction. The proof uses the common sign of all off-diagonal entries, the positivity of the inverse M-matrix, and a weighted Frobenius estimate to keep the remainder in the leading graph energy.

Part V proves only fixed-finite-model expansions J_t=L/t+O(t^(-2)); its remainder may depend on the entire graph and does not control low graph eigenmodes relatively. Part VI proves support recovery and relative conductance approximation, but does not bound the finite-t Fisher remainder. Equations (4), (11), and (14) are therefore not restatements of those earlier conclusions.

Primary literature inspected during this exploration includes Brunel, Moitra, Rigollet, and Urschel, *Maximum likelihood estimation for discrete determinantal point processes*, arXiv:1701.06501, with a short COLT 2017 presentation at https://proceedings.mlr.press/v65/brunel17a.html. Their general kernel-estimation problem studies likelihood geometry and may have exponentially large asymptotic variances. The present model is a specified component-field exponential subfamily, and the estimate does not resolve general DPP kernel estimation. Random-forest determinant and electrical-network formulas also precede this note. This bounded search does not establish exhaustive priority.

No claim is made here about arbitrary matroids, simultaneous free prescription of all variance masses, the complete normalized edge-covariance slow eigenvalues, growing-dimensional asymptotic normality, Le Cam equivalence, or a complete minimax rate theorem. Each requires additional proof.


## Part IV. Testing layers, critical experiments and finite-sample estimation

### 1. Setup and the exchange filtration

Let M be a finite matroid on E, |E|=N, with bases B, positive baseline
weights q_i, and real external exponents w_i. Fix any maximum-w basis C.
For a basis B put v(B)=1_B-1_C and h(B)=w(C)-w(B)>=0. For t>=1 and an
element field psi in R^E, let

P_{t,psi}(B) = q_B t^{-h(B)} exp(psi.v(B))/Z_t(psi).

The model is unchanged if a vector constant on each matroid component is
added to psi. Let G_C have vertices E and an edge i--j for every i in C,
j outside C for which C-i+j is a basis. Orient it i->j and give it length
d_ij=w_i-w_j>=0. For a>=0, write G_{< a},G_{<=a} for the threshold graphs.

For every basis B, Hall's basis-exchange matching pairs C\B with B\C
using legal exchanges from C. All individual d_ij are nonnegative and
their sum is h(B), while their displacement vectors sum to v(B).
Consequently

span{v(B): h(B)<=a}
 = span{e_j-e_i: ij in G_C, d_ij<=a}.                 (H1)

The same equality holds with strict inequalities when a>0. One inclusion
uses the matching and nonnegative lengths; the reverse inclusion uses
the single-swap basis. Thus the sublevel partitions, as subspaces, are
intrinsic and do not depend on which maximum basis C was selected.
This is the structural exchange lemma; its complete algorithmic and
normalized-spectral consequences are developed in Part I.

### 2. Exactly observable directions and sharp testing scales

Fix phi,psi, and write u=psi-phi. If u is constant on every matroid
component, then the two distributions agree for every t. Otherwise put

delta(u) = min{d_ij: ij in G_C, u_j != u_i}.          (H2)

This minimum, including its value zero, is independent of C. If
delta(u)=0, the limiting distributions on maximum-weight bases differ
and their Hellinger affinity has a limit strictly below one. If
delta(u)>0, the affinity satisfies

Aff(P_{t,phi},P_{t,psi})
 = 1-kappa(phi,u)t^{-delta(u)}+o(t^{-delta(u)}),       (H3)

where, with Z_0(phi)=sum_{h(B)=0}q_B exp(phi.v(B)),

kappa(phi,u) = [2 Z_0(phi)]^{-1}
 sum_{h(B)=delta(u)}
 q_B exp(phi.v(B)) (exp(u.v(B)/2)-1)^2 > 0.           (H4)

**Proof.** All exchanges of length below delta have zero u increment.
The matching therefore shows u.v(B)=0 whenever h(B)< delta.
A single exchange attaining the minimum makes the coefficient in (H4)
positive. For s in {0,1/2,1},

Z_t(phi+s u)-Z_t(phi)
 = t^{-delta} sum_{h(B)=delta}
 q_B exp(phi.v(B))(exp(s u.v(B))-1) + o(t^{-delta}).

The denominator Z_t(phi) tends to Z_0(phi)>0; even when there are
positive energies smaller than delta, their identical contributions
cancel in these differences. Substituting into
Z_t(phi+u/2)/(Z_t(phi)Z_t(phi+u))^{1/2} and expanding to first order gives
(H3)-(H4), using
exp(x/2)-1-(exp(x)-1)/2=-(exp(x/2)-1)^2/2.
The zero-energy case is strict Cauchy-Schwarz on the maximum-base face:
a legal zero-gap exchange with different u endpoints gives two positive
face masses with different likelihood ratios. QED.

For n=n(t) independent bases, affinity tensorizes. If delta>0, then

* n/t^delta -> 0 implies total variation -> 0;
* n/t^delta -> infinity implies total variation -> 1;
* n/t^delta -> tau in (0,infinity) implies affinity -> exp(-tau kappa).

The first two claims use
1-Aff <= TV <= sqrt(1-Aff^2), applied to the n-fold law. At a finite
positive tau, these inequalities give nontrivial bounds; they do not
equate total variation with either bound. Section 3 identifies the
whole limiting experiment in the corresponding quotient.

Thus, given an independence oracle and rational w, every direction's
exact information exponent and every linear layer can be read from
one O(N^2)-query exchange graph, without enumerating all bases.
This algorithm computes exponents and support, not the numerical
intensities (H4) in polynomial time.

### 3. Critical quotient experiments at every positive layer

Fix delta>0 equal to an exchange-graph merger level. Let V be the
connected components of G_{< delta}; loops or isolated vertices are
allowed. Put r_v=|C intersect v| and z_v(B)=|B intersect v|-r_v.
Let theta in R^V be a field constant on these components. We study

P^{delta}_{t,theta}(B)
 = q_B t^{-h(B)} exp(theta.z(B))/R_t(theta).         (H5)

A global additive field and fields constant on a connected component
of the original matroid are redundant. Additional directions can be
unidentified at this particular layer.

**Layer lemma.** If h(B)< delta, z(B)=0. If h(B)=delta and z(B)!=0,
then z(B)=e_v-e_u for an oriented exchange of length delta whose
endpoints lie in different components of G_{< delta}. Conversely every
such exchange is attained by a basis of energy delta.

**Proof.** Match C\B to B\C at C. An exchange crossing two of the
specified components has length at least delta. Total matched length
is h(B). Below delta no exchange can cross. At delta a crossing
exchange is unique, has length delta, and every other matched edge
has length zero. Its displacement is the only contribution after
collapsing components. Conversely take the single-swap basis. QED.

For each supported directed pair e=(u,v), define

Q_e = sum_{h(B)=delta, z(B)=e_v-e_u} q_B,
g_e=Q_e/Z_0,       Z_0=sum_{h(B)=0}q_B.              (H6)

Opposite directions, if present, are distinct categories. All g_e
are positive. A basis of energy delta with z=0 is part of the
parameter-free category and is not counted twice.

**Critical-experiment theorem.** For a fixed finite M,q,w, uniformly
over every compact set of theta, if n/t^delta -> tau in (0,infinity),
the experiments consisting of n complete bases converge in Le Cam
distance to the independent Poisson counts

Y_e ~ Poisson(tau g_e exp(theta_v-theta_u)).          (H7)

The identifiable rank of this limiting experiment is exactly

c(G_{< delta})-c(G_{<=delta}).                        (H8)

The statement is not a claim of dimension-uniform equivalence or a
joint product decomposition with all faster-layer parameters unknown.

**Proof.** Partition all bases into the categories:
A_0={z=0}; A_e={h=delta,z=e_v-e_u}; and A_bad, the remaining bases.
The layer lemma makes every basis in A_bad have energy strictly above
delta. Because the support is finite, its probability is
O(t^{-delta-gamma}) uniformly on each compact parameter set, for some
gamma>0, unless A_bad is empty. Further,

P(A_e) = t^{-delta} g_e exp(theta_v-theta_u)(1+o(1))

uniformly, since R_t(theta)->Z_0. All nonzero z categories together have
probability O(t^{-delta}). Conditional distributions inside A_0 and
inside each A_e are independent of theta: in A_0 the field is one; in
A_e both energy and z are fixed. Their conditional probabilities are
known functions of t,q,w.

Mapping the complete sample to its counts on the A_e categories loses
at most nP(A_bad)=o(1) in the following precise reconstruction: assign
the reported labels uniformly to sample positions; fill each labelled
position by the known conditional law on its A_e, and all remaining
positions by the known conditional law on A_0. On the event that no
bad category occurred, this is exactly the original conditional law
given the counts. This kernel is parameter-free.

The multinomial rare-category counts differ in total variation by
at most a constant times n(sum_e P(A_e))^2 from independent Poisson
counts of means nP(A_e). This bound follows by coupling, for every
trial, its vector of exclusive rare-category indicators with
independent Poisson indicators: both put masses p_e+O(p^2) on the
single-event vectors, and all other differences sum to O(p^2), where
p=sum p_e; sum the trial bounds and add counts. Since n=O(t^delta),
the total error is O(t^{-delta}). Their means converge uniformly to
(H7), and Poisson laws can be coupled with error bounded by the sum
of the absolute mean differences. If a Poisson realization requests
more than n positions, the reconstruction uses an arbitrary fallback;
the same comparison bounds this event. These forward and reverse
kernels establish the claimed Le Cam distance.

The Fisher information in (H7) is
tau sum_e g_e exp(theta_v-theta_u)(e_v-e_u)(e_v-e_u)^T.
Its kernel consists exactly of fields constant on the components
obtained after adding the length-delta edges. The incidence rank is
(H8). QED.

This gives a full hierarchy of critical rare-event experiments,
including nonsimple ties and arbitrary positive real exponent gaps.
The graph quotient, its support, and the ranks are oracle-computable.
The theorem explicitly distinguishes this new matroid-specific
reduction from classical finite-support Poisson approximation.

### 4. Finite-t minimax estimation on the graphic hub family

The following consequence uses Theorem U1 in Part III,
not a t-limit at fixed graph. Let a connected bipartite graph have
positive conductances g_e. Its hub spanning-tree construction gives
the component field family with log partition A_t(theta) and leading
graph Laplacian

L(theta)=sum_{e=(a,b)}g_e exp(theta_b-theta_a)d_e d_e^T,
L_0=L(0), d_e=e_b-e_a.

Let c be the number of component vertices, d=c-1,
D=max_a sum_b g_ab, and fix B>0. Define the parameter set

Theta_B={theta: sum theta_v=0, |theta_v|<=B for all v}.

Assume

t >= 4(1+exp(B)) exp(2B) D.                         (H9)

Theorem U1 in Part III proves for every theta in Theta_B

m L_0/t <= J_t(theta) <= M L_0/t,
m=exp(-2B)/2, M=exp(2B).                             (H10)

Here <= is Loewner order on the gauge hyperplane, and neither constant
depends on c, edge count, graph gap, or total defect probability.

For independent complete spanning trees B_1,...,B_n, let theta_hat
minimize A_t(theta)-theta.(n^{-1}sum z(B_l)) on Theta_B. This constrained
exact-likelihood estimator exists; the Fisher bound gives uniqueness
on the gauge hyperplane.

**Finite-sample upper bound.** Uniformly over theta in Theta_B,

E_theta ||theta_hat-theta||_{L_0}^2
 <= 4 exp(6B) d t/n.                               (H11)

**Proof.** Put h=theta_hat-theta and
xi=n^{-1}sum z(B_l)-E_theta z. The optimum's variational inequality
and the integral of (H10) along the segment in the convex set give

(m/t)||h||_{L_0}^2
 <= h.(grad A_t(theta_hat)-grad A_t(theta))
 <= h.xi
 <= ||h||_{L_0} ||xi||_{L_0^+}.

The score is centered, lies in the gauge hyperplane, and has
covariance J_t(theta)/n. Taking expectations gives
E||xi||_{L_0^+}^2=tr(L_0^+J_t(theta))/n<=Md/(nt).
The result follows with M/m^2=4exp(6B). QED.

For a matching lower bound put rho=max_v (L_0^+)_{vv}, and suppose

n >= exp(-2B) t d rho/(16 B^2).                     (H12)

Then, over all estimators and the same exact spanning-tree experiment,

inf_hat sup_{theta in Theta_B}
 E_theta||hat-theta||_{L_0}^2
 >= [3 exp(-2B)/128] d t/n.                         (H13)

**Proof.** Choose W, with d columns, such that W^T L_0 W=I_d,
WW^T=L_0^+, and range W=1^perp. Let
a=exp(-B)/4 and theta_omega=a sqrt(t/n) W omega for
omega in {-1,1}^d. Cauchy-Schwarz and (H12) give
|theta_omega,v|<=a sqrt(td rho/n)<=B.

Two adjacent hypercube parameters differ by
2a sqrt(t/n) W e_j. Integrating the upper Hessian bound gives their
n-sample directed KL divergence at most
n M/(2t) times their squared L_0 distance, hence 2Ma^2=1/8.
Pinsker bounds their total variation by 1/4. The coordinate estimate
W^T L_0 hat has squared Euclidean loss no larger than the corresponding
L_0 loss (in fact equal after projection onto the gauge hyperplane).
For each coordinate, a wrong sign incurs at least a^2 t/n.
Pairing the adjacent hypercube laws gives average sign error at least
(1-1/4)/2=3/8. Summing the d coordinates yields
3a^2dt/(8n), proving (H13). QED.

The lower bound concerns the stated regime (H12); it does not give
a full saturated low-sample-risk classification. Both bounds hold at
finite t for the dependent edge indicators of complete spanning trees.
They require no global Poisson approximation and no bound on c/t.

### 5. Scope and prior-work boundary

The known tools used above are basis exchange matching, finite-support
exponential-family identities, elementary Poisson approximation,
Hellinger tensorization, constrained convex likelihood estimation,
and the hypercube testing bound. Their general forms are not claimed
as new. The new structural input is the exact exchange filtration
for arbitrary matroids and external exponents; the new uniform input
is the relative finite-t Fisher comparison for dependent graphic
base samples. Existing minimum-spanning-tree spectral asymptotics,
tropical eigenvalue methods, general high-dimensional exponential-family
theory and graph-comparison estimation must be compared explicitly.
Numerical exponents are not a substitute for the complete proofs.


## Part V. Cyclic-flat boundary theory and its complete proofs

The following full arguments retain the classification and boundary results for product-weight matroid bases. Their asymptotic statements fix the finite matroid, its positive baseline weights, a known tilt scale and a finite-dimensional parameter. The uniform-matroid implication explicitly uses the external inequality (1.1); the new proofs in Parts I–IV do not depend on that inequality. All decimal theorem and equation numbers in this part are local.

### 1. Motivation, attribution, and notation

For a finite matroid $M$ on $E$, with bases $\mathcal B$ and weights $w_i>0$, let
$$
 \mathbb P_w(B)=w_B/Z(w),\qquad
 w_B=\prod_{i\in B}w_i,\qquad Z(w)=\sum_{B\in\mathcal B}w_B.
$$
Set $X=\mathbf1_B$, $C_w=\operatorname{Cov}_w(X)$, $D_w=\operatorname{diag}(C_w)$, and $R_w=D_w^{-1/2}C_wD_w^{-1/2}$. Remove loops and coloops before normalization; remaining coordinates are called active and have strictly positive variance.

For nontrivial uniform matroids, Cesari–Colomboni [5.1, Theorem 1.1, v2] prove
$$
 C_w\succeq D_w-\frac{d_wd_w^\top}{\mathbf1^\top d_w},
 \qquad d_w=\operatorname{diag}(C_w). \tag{1.1}
$$
Thus all positive eigenvalues of $R_w$ are at least one. This is an external theorem, not a result originally proved here. The current version was revised on 8 September 2026; the older coefficient $1/2$ is obsolete for this purpose. Our question concerns the precise boundary of this stability beyond uniform matroids. It is source-inspired, not a claim that [5.1] explicitly stated a still-open general-matroid conjecture.

#### 1.1 Previous work and the present results

Restriction/contraction faces of matroid base polytopes are classical [5.2, Proposition 1]. Exponential-family closure [5.3] and boundary Fisher-rank degeneration along natural-parameter rays [5.8] are established results. Matúš [5.4, Theorem 2.2] gives covariance asymptotics along mean-parameter segments. The results here give the exact defect graph, every slow spectral coefficient, its balanced realization, the identification of that graph with information, and the prescribed-conductance graphic realization.

Huh–Schröter–Wang [5.5] study correlation upper bounds for weighted random bases, a different issue from the lower normalized spectrum. Graph representations of matroids via fundamental graphs are known [5.7]; Section 4 claims the stated balanced spectral realization, not a new graph–matroid correspondence. Spanning-tree marginals and electrical-network determinant identities are also classical [5.11]. Rare-event information rates and likelihood asymptotics have substantial prior literature [5.9,10]. Cauchy–Binet, matrix perturbation, triangular-array central limits, and the Barbour–Hall approximation [5.6] are credited tools.

#### 1.2 Conventions

Eigenvalues include multiplicities. Write $\lambda_{\min}^+$ for the smallest positive eigenvalue, never for an empty positive spectrum. The dagger denotes the Moore–Penrose inverse. Constants can depend on the fixed matroid and baseline weights. Uniformity over parameters means a fixed compact set where explicitly stated. Lemmas and theorems with the same leading number are distinct labeled statements.

### 2. The structural boundary of uniform stability

#### Lemma 2.1 (covariance kernel)

For every strictly positive basis law, $\ker C_w$ is the set of vectors constant on each connected component of $M$. On active coordinates,
$$
 \ker R_w=D_w^{1/2}\ker C_w. \tag{2.1}
$$

**Proof.** The equality $a^\top C_wa=0$ means that $a^\top\mathbf1_B$ is constant on all bases, since every basis has positive probability. If $e,f$ belong to a circuit $K$, extend $K\setminus\{f\}$ to a basis $B$. The unique circuit in $B\cup\{f\}$ is $K$, so $B-e+f$ is a basis and $a_e=a_f$. Circuit connectivity gives constancy on components. Conversely, every basis contains the fixed component rank many elements in each component. Congruence gives (2.1). $\square$

#### Theorem 2.1 (classification)

If $M$ has active coordinates, put
$$
 \gamma(M)=\inf_{w>0}\lambda_{\min}^+(R_w).
$$
Then
$$
 \gamma(M)>0
 \quad\Longleftrightarrow\quad
 \text{every connected component of }M\text{ is uniform}. \tag{2.2}
$$
In the positive case $\gamma(M)\ge1$. This need not be the exact infimum for a fixed matroid. Deterministic matroids are treated separately and have no active spectrum.

**Proof.** For a uniform component, (1.1) gives
$$
 R_w\succeq I-ss^\top/(s^\top s),\qquad s=D_w^{1/2}\mathbf1.
$$
Lemma 2.1 identifies its kernel, so every positive eigenvalue is at least one. Direct sums have product basis laws and block-diagonal covariances.

Conversely, take connected nonuniform $M$ of rank $r$. It has no loops or coloops. A dependent $r$-set contains a circuit $K$ of size at most $r$. The set $F=\operatorname{cl}(K)$ is nonempty, proper, and cyclic: $r(F)=|K|-1< r$; each element of $K$ is in a circuit, and each additional element of its closure belongs to a circuit contained in $K$ together with that element. Thus $M|F$ has no coloops and no loops.

Flatness implies that $M/F$ has no loops. Contraction cannot create a new coloop, since for $e\notin F$,
$$
 r_{M/F}((E\setminus F)\setminus\{e\})
 =r_M(E\setminus\{e\})-r_M(F)=r(M)-r(F).
$$
Fix $q_i>0$, tilt by $w_i(t)=tq_i$ on $F$ and $w_i(t)=q_i$ outside, and set
$$
 k(B)=r(F)-|B\cap F|. \tag{2.3}
$$
After a common cancellation the weights are $q_Bt^{-k(B)}$. Defect-zero bases are exactly unions of bases of $M|F$ and $M/F$: a basis of $F$ spans $F$, and the contraction rank formula proves the union and converse statements. The limiting law is the product basis law of
$$
 N=(M|F)\oplus(M/F). \tag{2.4}
$$
Every limiting variance is positive, because the minors have neither loops nor coloops. Hence $R_t\to R_0$. The limit has at least two component constants in its kernel, while every finite-$t$ covariance has exactly one. Ordered eigenvalue continuity implies a positive eigenvalue tends to zero. For general $M$, apply this argument inside any nonuniform component while keeping the other fields fixed. Singleton loops and coloops are uniform components and do not affect the active spectrum. $\square$

For $U_{1,2}$ the only positive normalized eigenvalue is two for all weights. Thus (2.2) does not assert $\gamma(M)=1$ in every positive case.

### 3. The canonical defect graph and all slow modes

In this section $M$ is connected, $F$ is a nonempty proper cyclic flat, and the tilt is (2.3). Write $G=E\setminus F$, and let $E_1,\ldots,E_c$ be the components of $N$ in (2.4). Each lies wholly in $F$ or $G$. Put
$$
 r_a=r_N(E_a),\quad z_a(B)=|B\cap E_a|-r_a,\quad
 Z_0=\sum_{k(B)=0}q_B. \tag{3.1}
$$
The vector $z(B)$ sums to zero and is zero on the face.

#### Lemma 3.1 (defect-one graph)

Every defect-one basis has $z(B)=e_b-e_a$ for a unique component $E_a\subset F$ and $E_b\subset G$. Define
$$
 g_{ab}=\frac1{Z_0}\sum_{\substack{k(B)=1\\z(B)=e_b-e_a}}q_B,\qquad
 L=\sum_{a,b}g_{ab}(e_b-e_a)(e_b-e_a)^\top. \tag{3.2}
$$
The graph of positive $g_{ab}$ is bipartite and connected.

**Proof.** Independence gives $|B\cap E_a|\le r_a$ on each restriction component, with total deficit one. The set $B\cap G$ spans $M/F$, since $B\cup F$ spans $M$. It therefore spans each contraction component, with total surplus one. Integrality gives a unique deficient and surplus component.

Choose a defect-zero basis $B_*$. Its fundamental exchange graph joins $f\in B_*$ to $e\notin B_*$ when $B_*-f+e$ is a basis. This graph is connected for connected $M$. Indeed, otherwise every fundamental circuit is contained in one graph block. Each block has rank equal to its number of basis elements. These ranks sum to $r(M)$, which gives a direct-sum decomposition of the matroid, contradicting connectedness.

A within-$F$ or within-$G$ exchange stays on the face and therefore within one component of $N$, whose basis cardinality is fixed. Inserting into $F$ while deleting from $G$ is impossible at saturated rank. Each remaining cross exchange gives a defect-one basis. Contracting the blocks $E_a$ in the connected fundamental graph gives a connected subgraph of (3.2). $\square$

Let $d_i^0=\operatorname{Var}_0(X_i)>0$ and
$$
 s_a=\sum_{i\in E_a}d_i^0,\qquad S=\operatorname{diag}(s_1,\ldots,s_c). \tag{3.3}
$$
These are variance masses, not component cardinalities.

#### Theorem 3.2 (complete slow spectrum)

Let $0=\ell_1<\ell_2\le\cdots\le\ell_c$ be the spectrum of $S^{-1/2}LS^{-1/2}$. Exactly $c-1$ positive eigenvalues of $R_t$ vanish, and in increasing order among these modes,
$$
 \lambda_j^{\mathrm{slow}}(R_t)=\ell_{j+1}/t+O(t^{-2}),
 \qquad 1\le j< c. \tag{3.4}
$$
Every other positive eigenvalue converges to a positive eigenvalue of $R_0$. In particular $\lambda_{\min}^+(R_t)=\ell_2/t+O(t^{-2})$.

**Proof.** Write $\varepsilon=t^{-1}$, $m_0=\mathbb E_0X$, and $Z_1=\sum_{k(B)=1}q_B$. Finite support and positive face variances make the normalized covariance analytic near zero. Expansion gives
$$
 C_\varepsilon=C_0+\varepsilon C_1+O(\varepsilon^2),
$$
$$
 C_1=\frac1{Z_0}\sum_{k(B)=1}q_B
 (\mathbf1_B-m_0)(\mathbf1_B-m_0)^\top-\frac{Z_1}{Z_0}C_0. \tag{3.5}
$$
Let $T$ have columns $\mathbf1_{E_a}$. Since $C_0T=0$ and $T^\top(\mathbf1_B-m_0)=z(B)$, we obtain $T^\top C_1T=L$. The columns of $U=D_0^{1/2}TS^{-1/2}$ are an orthonormal basis of $\ker R_0$. The derivatives of the two normalization factors vanish upon kernel compression, because they contain $C_0T$ or its transpose. Therefore
$$
 U^\top R'_0U=S^{-1/2}LS^{-1/2}. \tag{3.6}
$$
Decompose orthogonally into kernel and range of $R_0$. The kernel block is $\varepsilon U^\top R'_0U+O(\varepsilon^2)$, the cross blocks are $O(\varepsilon)$, and the range block stays positive definite. Eigenvalue continuity first identifies exactly $c$ small eigenvalues, all $O(\varepsilon)$ by the min–max principle. Eliminating the range in their eigenvalue equations contributes only $O(\varepsilon^2)$ to the kernel block. The variational characterization then gives the eigenvalues of $\varepsilon U^\top R'_0U$ up to $O(\varepsilon^2)$, including repeated roots. Lemma 2.1 gives one permanently zero eigenvalue; Lemma 3.1 makes all other compressed coefficients positive. The remaining eigenvalues have positive limits. $\square$

#### Corollary 3.3 (inverse covariance)

For fixed $x$ with $\mathbf1^\top x=0$, write $y=T^\top x$. Then
$$
 x^\top C_t^\dagger x=t\,y^\top L^\dagger y+O(1). \tag{3.7}
$$
For $x=e_i-e_j$, with $i\in E_a,j\in E_b$, the coefficient is the graph effective resistance between $a,b$, zero when $a=b$.

**Proof.** On $\mathbf1^\perp$, decompose a potential into a component-constant vector $Tv$ and a vector orthogonal to every column of $T$. Fix the constant gauge by $\sum_a|E_a|v_a=0$. The first quadratic block is $t^{-1}L+O(t^{-2})$, cross blocks are $O(t^{-1})$, and the range block has a positive definite limit. Its elimination leaves the first block unchanged to order $t^{-1}$ and the right-hand side $y+O(t^{-1})$. The leading inverse energy is $t$ times the solution energy for $Lv=y$. Since $\mathbf1^\top y=0$, that energy is $y^\top L^\dagger y$ independently of the gauge. Other terms are bounded. $\square$

#### 3.1 Exact four-element witness

Take the bases $13,14,23,24,34$ of the rank-two graphic matroid of a triangle with one doubled edge. Let $F=\{1,2\}$ and weights $(t,t,1,1)$. Then
$$
 Z=4t+1,\quad p_1=p_2=2t/Z,\quad p_3=p_4=(2t+1)/Z.
$$
Every variance is $v=2t(2t+1)/Z^2$. The two within-pair covariances are $-4t^2/Z^2$, and the four cross covariances are $-t/Z^2$. Diagonalizing these four explicit rows gives
$$
 \operatorname{spec}(R_t)=
 \left\{0,\frac2{2t+1},
 \frac{4t+1}{2t+1},\frac{4t+1}{2t+1}\right\}. \tag{3.8}
$$
The face has two $U_{1,2}$ components, masses $1/2,1/2$, and conductance $1/4$. Its slow coefficient is one. All four marginals tend to $1/2$: interior marginals do not prevent joint information collapse.

### 4. Realizing every connected bipartite graph

#### Theorem 4.1 (balanced-face spectral realization)

For every finite connected simple bipartite graph $\mathcal G=(A,B,\mathcal E)$ with both sides nonempty, let $c=|A|+|B|$. There is a real-representable rank-$c$ matroid on $2c$ elements with a proper cyclic flat whose face consists of $c$ copies of $U_{1,2}$. For unit baseline weights, every limiting marginal is $1/2$. Its $c-1$ slow normalized eigenvalues are
$$
 \lambda_j(L_{\mathcal G})/(2t)+O(t^{-2}),\qquad j=2,\ldots,c, \tag{4.1}
$$
and the other $c$ positive eigenvalues tend to two.

**Proof.** In a real vector space with basis $\{e_a:a\in A\}\cup\{f_b:b\in B\}$, place two identical columns $e_a,e_a$ for each $a$, and the pair
$$
 f_b,\qquad f_b+\sum_{a:\,ab\in\mathcal E}e_a \tag{4.2}
$$
for each $b$. The first column from each pair is a basis. The second $a$ column has its parallel pair as fundamental circuit. The second $b$ column has as fundamental circuit both $b$ columns and the first $a$ column for every neighbor: the displayed dependence uses all coefficients, and the reference columns are independent. Thus its fundamental graph is connected exactly when $\mathcal G$ is.

Let $F$ be all $e$ columns. It is a flat because outside columns have nonzero $f$ coordinates, and it is cyclic by the parallel pairs. Restriction and contraction give exactly the claimed face components. Face bases choose one column per pair, so $Z_0=2^c$.

A defect-one basis omits both columns from one $a$ pair, selects both from one $b$ pair, and selects one from each other pair. Subtracting the two selected $b$ columns leaves the sum of neighboring $e$ columns. Modulo the selected $e$ directions it spans the missing direction precisely when $ab\in\mathcal E$. Hence each graph edge gives exactly $2^{c-2}$ defect-one bases, and nonedges give none. Therefore
$$
 g_{ab}=1/4,\qquad s_a=1/2,\qquad
 S^{-1/2}LS^{-1/2}=\tfrac12L_{\mathcal G}. \tag{4.3}
$$
Apply Theorem 3.2; every face block has normalized spectrum $\{0,2\}$. $\square$

For the path on $c$ vertices, this gives
$$
 \lim_{t\to\infty}t\lambda_{\min}^+(R_t)
 =1-\cos(\pi/c)\sim\pi^2/(2c^2). \tag{4.4}
$$
The limit is first for fixed $c$; the displayed expansion is not a uniform joint asymptotic. This realizes a spectrum with balanced marginals, rather than inventing graph representation itself [5.7]. The constructed family is not asserted to be graphic, regular, or strongly Rayleigh. Product-weight bases are not automatically distributed with squared representation determinants.



#### Theorem 4.2 (prescribed conductances in a graphic matroid)

Let $G=(A,B,E_G)$ be a finite connected bipartite graph with both parts nonempty, and prescribe an arbitrary positive conductance $g_{ab}$ for every edge $ab\in E_G$. There is a finite **graphic matroid**, with positive product base weights and a proper cyclic flat $F$, whose limiting-component graph is exactly $G$ with these conductances. Thus its leading component-parameter Fisher matrix is
$$
L_g(\theta)=\sum_{ab\in E_G}
g_{ab}e^{\theta_b-\theta_a}
(e_b-e_a)(e_b-e_a)^\top.
\tag{4.5}
$$
This assertion concerns the Fisher matrix in component-parameter coordinates. The normalized covariance slow spectrum additionally contains the component variance masses described below; it does not realize an arbitrarily prescribed mass matrix.

**Construction and proof.** Work in a real vector space with basis $\{e_a:a\in A\}\cup\{f_b:b\in B\}$. Use the following columns:

- two copies of $e_a$ for each $a\in A$, each of baseline weight one;
- one anchor column $f_b$ for each $b\in B$;
- one column $f_b+e_a$ for every edge $ab\in E_G$.

The anchor and edge columns associated with $b$ will have weights $q_{b0}>0$ and $q_{ba}>0$, respectively. Write
$$
Q_b=q_{b0}+\sum_{a:a\sim b}q_{ba}.
\tag{4.6}
$$
The resulting matroid has rank $|A|+|B|$ and
$$
2|A|+|B|+|E_G|
\tag{4.7}
$$
elements. Let $F$ consist of all doubled $e_a$ columns.

For each $b$, choose any
$$
Q_b>8\sum_{a:a\sim b}g_{ab}.
\tag{4.8}
$$
Set
$$
p_{ba}
=\frac{1-\sqrt{1-8g_{ab}/Q_b}}2,\qquad
p_{b0}=1-\sum_{a:a\sim b}p_{ba},
\qquad
q_{ba}=Q_bp_{ba},\quad q_{b0}=Q_bp_{b0}.
\tag{4.9}
$$
All square roots are real. Rational conductances can produce algebraic weights; rationality of all weights is not asserted.

##### Graphic representation and connectedness

Multiplying every $f_b$ coordinate row by $-1$ changes the displayed columns into
$$
e_a,\ e_a,\qquad -f_b,\qquad e_a-f_b.
$$
These are the columns of a reduced oriented incidence matrix of the following multigraph: add a hub vertex $o$ to $G$, connect $o$ to each $a\in A$ by two parallel edges, connect $o$ to each $b\in B$ by one edge, and retain every edge of $G$. The row for $o$ is deleted. Row multiplication does not change the represented matroid. Thus the matroid is graphic, and its product-weight base law is exactly a weighted spanning-tree law on this explicit multigraph.

Choose the reference basis containing one $e_a$ column for every $a$ and every anchor $f_b$. The fundamental circuit of the other copy of $e_a$ is its parallel pair. The fundamental circuit of $f_b+e_a$ is exactly the three-element set
$$
\{e_a,f_b,f_b+e_a\}.
\tag{4.10}
$$
Consequently the fundamental-exchange graph is connected if and only if $G$ is connected. In particular, the matroid in the theorem is connected. This also gives a direct proof without needing a separate graphical connectedness criterion.

The set $F$ is a flat: its span is the $e$-coordinate subspace, and every column outside it has a nonzero $f_b$ coordinate. It is cyclic because each of its elements belongs to a parallel pair. It is nonempty and proper. Moreover,
$$
M|F=\bigoplus_{a\in A}U_{1,2},\qquad
M/F=\bigoplus_{b\in B}U_{1,\deg(b)+1}.
\tag{4.11}
$$
The face components therefore correspond exactly to the vertices of $G$.

##### Exact conductances and interior marginals

A defect-zero basis chooses one column from each parallel pair in $A$, and one column from each group associated with $b\in B$. Therefore
$$
Z_0=2^{|A|}\prod_{b\in B}Q_b.
\tag{4.12}
$$

A defect-one basis omits the pair belonging to exactly one $a$, chooses two columns in exactly one group $b$, and chooses one column in every other group. Fix the omitted $a$ and doubled $b$.

Modulo all selected $e_{a'}$ with $a'\ne a$, the difference of the two selected $b$ columns spans the missing $e_a$ direction if and only if exactly one of those columns is $f_b+e_a$. Thus such a basis exists exactly when $a\sim b$. For that edge, the total weight of the possible selected pair is
$$
q_{ba}\sum_{\gamma\ne a}q_{b\gamma}
=q_{ba}(Q_b-q_{ba}),
\tag{4.13}
$$
where $\gamma=0$ denotes the anchor. The other groups contribute
$2^{|A|-1}\prod_{b'\ne b}Q_{b'}$.
Dividing by (4.12) gives the exact defect-one conductance
$$
g'_{ab}=\frac{q_{ba}(Q_b-q_{ba})}{2Q_b}.
\tag{4.14}
$$
There is no double counting: the selected column with label $a$ is unique.

The choice (4.9) satisfies
$$
p_{ba}(1-p_{ba})=\frac{2g_{ab}}{Q_b},
$$
and consequently (4.14) equals the prescribed $g_{ab}$. Positivity of the anchor weights follows from
$$
0< p_{ba}
=\frac{4g_{ab}/Q_b}{1+\sqrt{1-8g_{ab}/Q_b}}
<\frac{4g_{ab}}{Q_b},
$$
so (4.8) implies
$$
\sum_{a:a\sim b}p_{ba}<\frac12,\qquad p_{b0}>\frac12.
\tag{4.15}
$$
Every graph vertex has positive degree. Hence every entry of each limiting categorical probability vector is strictly between zero and one, and every coordinate variance is positive.

The component variance masses are
$$
s_a=\frac12,\qquad
s_b=1-p_{b0}^2-\sum_{a:a\sim b}p_{ba}^2>0.
\tag{4.16}
$$
Multiplying the two $a$-spoke weights by $t$ produces the cyclic-flat degeneration. If $\theta$ tilts each face component, the preceding calculation acquires exactly the factor $e^{\theta_b-\theta_a}$. Therefore (4.5) holds, and the leading normalized covariance coefficients are the positive eigenvalues of
$$
S^{-1/2}L_g(\theta)S^{-1/2},
\qquad
S=\operatorname{diag}((s_a)_{a\in A},(s_b)_{b\in B}).
\tag{4.17}
$$
This proves the weighted realization, including its graphical strengthening. $\square$

#### Corollary 4.3 (exact finite-strength normalizer)

The graphical construction supplies an explicit finite-strength normalizer without enumeration of all spanning trees. This uses the classical weighted matrix-tree identity and a Schur complement; those tools are not claimed as new.

Let $W$ be the $|A|\times|B|$ matrix with entries $W_{ab}=q_{ba}$ on edges and zero elsewhere, and let $w_b$ be its $b$th column. Put
$$
D_A(\theta)=\operatorname{diag}(e^{\theta_a}:a\in A),\qquad
K(\theta_B)=\sum_{b\in B}e^{\theta_b}
\left(\operatorname{diag}(w_b)-\frac{w_bw_b^\top}{Q_b}\right).
\tag{4.18}
$$
For the component-parameter family of Section 5, its exact scalar normalizer is
$$
\boxed{\quad
\mathcal R_t(\theta)=
\det\left[
I+\frac1{2t}D_A(\theta)^{-1/2}
K(\theta_B)D_A(\theta)^{-1/2}
\right].
\quad}
\tag{4.19}
$$

To verify the identity, let $D_B(\theta)=\operatorname{diag}(e^{\theta_b})$ and $Q=\operatorname{diag}(Q_b)$. The reduced weighted graph Laplacian is
$$
\begin{pmatrix}
2tD_A+\operatorname{diag}(WD_B\mathbf{1})&-WD_B\\
-D_BW^\top&D_BQ
\end{pmatrix}.
\tag{4.20}
$$
Its determinant is the physical weighted tree partition function. Here is the needed matrix-tree identity directly: if $H$ is the reduced incidence matrix and $W_0$ is the diagonal matrix of positive edge weights, Cauchy–Binet expands $\det(HW_0H^\top)$ into squared maximal incidence minors times the corresponding edge-weight products. A set containing a cycle has a zero minor. A cycle-free set of exactly one less than the number of vertices is a spanning tree; deleting a non-hub leaf successively shows that its minor is $+1$ or $-1$. Thus precisely the tree weights remain in the sum. This is the classical matrix-tree argument, included to make the dependency explicit. A Schur complement of the lower block gives
$$
\det(D_BQ)\det(2tD_A+K(\theta_B)).
$$
Factoring the second determinant yields
$$
Z_0t^{|A|}e^{\sum_{a\in A}\theta_a+\sum_{b\in B}\theta_b}
\det\left[
I+\frac1{2t}D_A^{-1/2}KD_A^{-1/2}\right].
$$
The prefactor is exactly the common top-face factor removed in the definition of $\mathcal R_t$, proving (4.19). The identity holds even without imposing the gauge; the scalar expression is invariant under a common shift of all component parameters.

The matrix $K(\theta_B)$ is positive definite. For each column $w_b$ and vector $x$,
$$
(w_b^\top x)^2
\le\left(\sum_aw_{ab}\right)\sum_aw_{ab}x_a^2,
$$
and $Q_b>\sum_aw_{ab}$ because the anchor has positive weight. Hence
$$
x^\top\left(\operatorname{diag}(w_b)-w_bw_b^\top/Q_b\right)x
\ge(q_{b0}/Q_b)\sum_aw_{ab}x_a^2.
$$
Summation is strictly positive for every nonzero $x$, since every $a$ is incident to an edge. Thus all coefficients of the determinant expansion in (4.19), up to degree $|A|$, are positive.

Finally, the trace term in (4.19) gives
$$
\frac12\operatorname{tr}(D_A^{-1}K)
=\sum_{ab\in E_G}
\frac{q_{ba}(Q_b-q_{ba})}{2Q_b}
e^{\theta_b-\theta_a}
=\sum_{ab\in E_G}g_{ab}e^{\theta_b-\theta_a},
\tag{4.21}
$$
in agreement with the leading normalizer and Fisher formulas. $\square$

#### 4.3. Rational graphic examples

##### A two-edge weighted star

Let $A=\{a\}$, $B=\{b_1,b_2\}$, with both edges present. Give the two $a$ columns weight one. For $b_1$ use anchor and edge weights $(3,1)$, and for $b_2$ use $(7,1)$. Then
$$
Q_{b_1}=4,\quad Q_{b_2}=8,\quad
g_{ab_1}=3/8,\quad g_{ab_2}=7/16.
$$
These weights satisfy the strict sufficient inequalities (4.8). The face partition weight is $Z_0=64$ and
$$
K(0)=13/8,\qquad
\mathcal R_t(0)=1+\frac{13}{16t}.
$$
The full physical weighted basis partition polynomial is
$$
Z(t)=64t+52.
\tag{4.22}
$$
The component masses are $1/2$, $3/8$, and $7/32$. The two positive slow-spectrum coefficients are
$$
\frac{37-\sqrt{249}}{16},\qquad
\frac{37+\sqrt{249}}{16}.
\tag{4.23}
$$
They are the two nonzero eigenvalues of the corresponding mass-normalized weighted-star Laplacian.

##### A weighted four-vertex path

Let $A=\{a_1,a_2\}$ and $B=\{b_1,b_2\}$, with edges
$a_1b_1,a_2b_1,a_2b_2$.
All doubled $a$ columns have weight one. For $b_1$, use anchor weight six and edge weights one and one. For $b_2$, use anchor weight three and edge weight one. Thus
$$
Q_{b_1}=8,\quad Q_{b_2}=4,\quad
(g_{a_1b_1},g_{a_2b_1},g_{a_2b_2})
=(7/16,7/16,3/8).
\tag{4.24}
$$
Again (4.8) holds. This construction has nine elements and rank four. Here
$$
Z_0=128,\qquad
K(0)=
\begin{pmatrix}
7/8&-1/8\\
-1/8&13/8
\end{pmatrix}.
$$
Therefore
$$
\mathcal R_t(0)=1+\frac{5}{4t}+\frac{45}{128t^2},
\qquad
Z(t)=128t^2+160t+45.
\tag{4.25}
$$
The component masses, in the order $a_1,a_2,b_1,b_2$, are
$$
S=\operatorname{diag}(1/2,1/2,13/32,3/8).
\tag{4.26}
$$
In a direct weighted basis enumeration, the three defect-one edge classes must have total weights $56$, $56$, and $48$, respectively; the defect-two class must have weight $45$.

These are examples of the new anchor-plus-neighbor construction. They are different matroids from the earlier two-columns-per-vertex realization, whose four-vertex path has eight elements and a different partition polynomial.


Theorem 4.2 prescribes conductances, not the variance masses independently. Its face marginals are interior but need not all equal one half. It does not realize non-bipartite target graphs, and no growing-dimension remainder is claimed.


### 5. Statistical experiments near a cyclic-flat boundary

The slow spectrum has a statistical interpretation when the external-field strength is known and the unknown parameters shift the relative weights of the limiting components. Throughout this section the matroid, the cyclic flat, the baseline weights, and the number of components are fixed. Only the strength $t$ and the sample size $n$ tend to infinity. No statement here concerns a growing matroid.

Let $M$ be connected, let $F$ be a nonempty proper cyclic flat, and write
$$
N=(M|F)\oplus(M/F).
$$
Let $E_1,\ldots,E_c$ be the components of $N$, and put $r_a=r_N(E_a)$. Each component lies wholly in $F$ or wholly in $G=E\setminus F$. For a basis $B$, define
$$
z_a(B)=|B\cap E_a|-r_a,\qquad
k(B)=r_M(F)-|B\cap F|.
\tag{5.1}
$$
Then $\sum_a z_a(B)=0$. Let
$$
H=\left\{\theta\in\mathbb R^c:\sum_a\theta_a=0\right\},
\qquad
u=\operatorname{proj}_H\mathbf{1}_{\{a:E_a\subseteq G\}}.
\tag{5.2}
$$
The identities
$$
u^\top z(B)=k(B),\qquad
z(B)=0\ \text{if }k(B)=0
\tag{5.3}
$$
will be used repeatedly.

Fix $q_i>0$ and write $q_B=\prod_{i\in B}q_i$. Define
$$
Z_0=\sum_{k(B)=0}q_B,\qquad
A_j(\theta)=\frac1{Z_0}\sum_{k(B)=j}q_Be^{\theta^\top z(B)},
\qquad
\mathcal R_t(\theta)=1+\sum_{j\ge1}t^{-j}A_j(\theta).
\tag{5.4}
$$
The sum over $j$ is finite. The family studied below is
$$
P_{t,\theta}(B)
=\frac{q_Bt^{-k(B)}e^{\theta^\top z(B)}}{Z_0\mathcal R_t(\theta)},
\qquad \theta\in H,\quad t>0.
\tag{5.5}
$$
It is the usual product external-field family after multiplication of the coordinates in $F$ by $t$ and multiplication of coordinates in component $E_a$ by $e^{\theta_a}$. The factors common to every basis cancel in (5.5).

For each supported edge $e=(a,b)$ of the component graph, oriented from an $F$ component to a $G$ component, put
$$
z_e=e_b-e_a,\qquad
g_e=\frac1{Z_0}\sum_{\substack{k(B)=1\\z(B)=z_e}}q_B,
\qquad
\lambda_e(\theta)=g_ee^{\theta^\top z_e}.
\tag{5.6}
$$
Let
$$
A(\theta)=\sum_e\lambda_e(\theta),\qquad
b(\theta)=\sum_e\lambda_e(\theta)z_e,\qquad
L(\theta)=\sum_e\lambda_e(\theta)z_ez_e^\top .
\tag{5.7}
$$
Thus $A=A_1$, $b=\nabla A$, and $L=\nabla^2A$. Connectedness of the component graph implies that $L(\theta)$ is positive definite on $H$ for every finite $\theta$. Also $u^\top z_e=1$.

All $O(\cdot)$ estimates involving $\theta$ in this section are uniform on each fixed compact subset of $H$, and on a slightly larger fixed neighborhood when derivatives are involved. Finiteness of the support gives
$$
\begin{aligned}
\log \mathcal R_t(\theta)&=\frac{A(\theta)}t+O(t^{-2}),\\
m_t(\theta):=\mathbb E_{t,\theta}z
&=\nabla\log \mathcal R_t(\theta)=\frac{b(\theta)}t+O(t^{-2}),\\
J_t(\theta):=\operatorname{Cov}_{t,\theta}(z)
&=\nabla^2\log \mathcal R_t(\theta)=\frac{L(\theta)}t+O(t^{-2}).
\end{aligned}
\tag{5.8}
$$
Every fixed-order derivative of $\log \mathcal R_t$ is $O(t^{-1})$ on these sets.

The assumption that $t$ is known is necessary for identifying the full parameter in $H$. Indeed, for every real $\alpha$,
$$
P_{te^{-\alpha},\,\theta-\alpha u}=P_{t,\theta},
\tag{5.9}
$$
because the two changes in the numerator cancel by (5.3). If $t$ is unknown, one must remove or otherwise constrain this additional direction. We do not do so here.

#### 5.1. Vanishing and finite information

We use total variation in the convention $d_{\mathrm{TV}}(P,Q)=\frac12\sum_x|P(x)-Q(x)|$. The experiment consists of $n$ independent bases with law (5.5), where $n=n(t)$ is a positive integer. Write $\mu_0(B)=q_B/Z_0$ on the defect-zero face and zero elsewhere.

**Theorem 5.1 (the two rare-sample experiments).** As $t\to\infty$, the following statements hold.

1. If $n/t\to0$, then
   $$
   d_{\mathrm{TV}}(P_{t,\theta}^{\,n},\mu_0^{\,n})
   =1-\mathcal R_t(\theta)^{-n}\longrightarrow0.
   \tag{5.10}
   $$
   The convergence is uniform on compact parameter sets. In particular, on each such set the experiment is asymptotically equivalent in Le Cam distance to an experiment containing no information about $\theta$.

2. If $n/t\to\tau\in(0,\infty)$, the experiment is asymptotically equivalent, uniformly on compact parameter sets, to observation of independent counts
   $$
   K_e\sim\operatorname{Poisson}\bigl(\tau\lambda_e(\theta)\bigr).
   \tag{5.11}
   $$
   The equivalence admits parameter-independent reconstruction kernels.

*Proof.* The probability that all $n$ observations have defect zero is $\mathcal R_t(\theta)^{-n}$. Conditional on this event, their joint law is exactly $\mu_0^n$. This law is supported on that event, whereas all remaining mass lies outside it. This proves the equality in (5.10). The expansion in (5.8) proves uniform convergence when $n/t\to0$. A kernel that discards the data and a reverse kernel that draws from $\mu_0^n$ establish the stated experiment comparison.

For the second statement, the probability that at least one observation has defect at least two is $O(n/t^2)=o(1)$. Conditional on no such observation, the data are independent with the truncated probabilities proportional to the terms of defects zero and one. In particular, the probability of edge category $e$ in one observation is
$$
\frac{\lambda_e(\theta)}{t(1+A(\theta)/t)}.
\tag{5.12}
$$
Conditional on the vector of edge counts, the rest of these truncated data is independent of $\theta$. Positions are allocated uniformly among the edge categories and the face category. Within category $e$, the conditional basis probabilities are
$$
\frac{q_B}{Z_0g_e},
\qquad k(B)=1,\quad z(B)=z_e;
\tag{5.13}
$$
within the face category they are $\mu_0$.

The forward kernel records the defect-one edge counts; its value on a sample containing a higher-defect observation can be specified arbitrarily. For the reverse kernel, given counts with total at most $n$, allocate the corresponding categories uniformly to the $n$ ordered positions, sample the detailed bases using (5.13), and fill the remaining positions independently from $\mu_0$. If the total exceeds $n$, output a draw from $\mu_0^n$. This kernel depends on the known baseline weights and $n$, but not on $\theta$.

The rare multinomial count law in (5.12) is close in total variation to the independent Poisson law with the same mean vector. One may apply the Bernoulli–Poisson estimate [5.6] to the total number of edge observations and then use the same multinomial allocation conditional on that total. The means converge to those in (5.11), uniformly on compact parameter sets. The resulting error is bounded by
$$
O\!\left(\frac n{t^2}+\frac1t+\left|\frac nt-\tau\right|\right),
\tag{5.14}
$$
once $n/t$ remains bounded. Applying the reconstruction kernel does not increase total variation. This proves both deficiencies tend to zero. The event that a limiting Poisson count exceeds the available sample size is already covered by this total-variation comparison. $\square$

The finite-Poisson experiment is informative but need not admit a finite maximum-likelihood estimator on every realization. In particular, all counts vanish with probability $e^{-\tau A(\theta)}>0$. On this event, the Poisson likelihood increases as the parameter tends to minus infinity in direction $u$. The next regime resolves this finite-data existence issue with probability tending to one, rather than eliminating it for every possible sample.

#### 5.2. The high-information regime

Every inverse of $L(\theta)$ below means its inverse as an operator on $H$. A Gaussian law written $N_H$ is supported on this subspace. The local alternatives remain in the fixed gauge.

**Theorem 5.2 (exact LAN and high-probability MLE existence).** Suppose $t\to\infty$ and $n/t\to\infty$. Let
$$
\delta_{n,t}=\sqrt{t/n},\qquad
\Delta_{n,t}
=\sqrt{t/n}\sum_{\ell=1}^n
\bigl(z(B_\ell)-m_t(\theta)\bigr).
\tag{5.15}
$$
For every fixed $\theta\in H$ and bounded local direction $h\in H$,
$$
\Delta_{n,t}\ \Longrightarrow\ N_H(0,L(\theta)),
\tag{5.16}
$$
and
$$
\log\frac{dP_{t,\theta+\delta_{n,t}h}^{\,n}}
{dP_{t,\theta}^{\,n}}
=h^\top\Delta_{n,t}
-\frac12h^\top L(\theta)h+o_{P_{t,\theta}}(1).
\tag{5.17}
$$
The exact likelihood has a unique finite maximizer in $H$ with probability tending to one. Define $\widehat\theta_{n,t}$ to be that maximizer when it exists, and to be a fixed vector of $H$ otherwise. Then
$$
\sqrt{n/t}\,(\widehat\theta_{n,t}-\theta)
\ \Longrightarrow\
N_H(0,L(\theta)^{-1}).
\tag{5.18}
$$
No additional upper bound on $n$ relative to a power of $t$ is required.

*Proof.* The exact log likelihood, up to a parameter-independent term, is
$$
\ell_{n,t}(\phi)=
\phi^\top\sum_{\ell=1}^nz(B_\ell)-n\log \mathcal R_t(\phi).
\tag{5.19}
$$
The covariance of $\Delta_{n,t}$ is $tJ_t(\theta)\to L(\theta)$. Since the sufficient statistics take values in a fixed finite set, the largest norm of an individual centered summand in (5.15) is $O(\sqrt{t/n})=o(1)$. The triangular-array Lindeberg condition therefore holds, proving (5.16).

Taylor expansion of (5.19), with exact centering by $m_t(\theta)$, gives the linear term in (5.17). The quadratic term converges to the displayed limit by (5.8). The third-order remainder is bounded, uniformly for bounded $h$, by
$$
O\!\left(\frac nt\,\delta_{n,t}^3\right)
=O(\sqrt{t/n})=o(1).
\tag{5.20}
$$
This proves LAN. It also explains why replacing the exact score centering by a truncated expansion would introduce an unnecessary rate restriction.

For MLE existence, the support of $z$ affinely spans $H$: it contains zero and the edge vectors of a connected graph. Hence $\log \mathcal R_t$ is strictly convex on $H$ for each finite $t$ and parameter. Fix a small closed ball around the true parameter. By (5.8) and positivity of $L$ on $H$, the Hessian of the negative log likelihood is bounded below on that ball by $cn/t$ times the identity on $H$, for some $c>0$ and all sufficiently large $t$.

The score at the true parameter has norm $O_P(\sqrt{n/t})$. On the boundary of a ball of any fixed sufficiently small radius $\rho$, the outward derivative of the negative log likelihood is at least
$$
cn\rho^2/t-\rho\,O_P(\sqrt{n/t}),
\tag{5.21}
$$
which is positive with probability tending to one. A minimizer over this compact ball therefore lies in its interior on that event. Its gradient is zero, so convexity makes it a global minimizer; strict convexity makes it unique. Taking arbitrarily small fixed $\rho$ proves consistency. This argument does not require that every higher-defect basis category be observed.

The score equation and the same local Hessian bound first give
$\widehat\theta_{n,t}-\theta=O_P(\sqrt{t/n})$.
A mean-value expansion of that equation then yields
$$
\sqrt{n/t}\,(\widehat\theta_{n,t}-\theta)
=L(\theta)^{-1}\Delta_{n,t}+o_P(1).
\tag{5.22}
$$
Equations (5.16) and (5.22) prove (5.18). The fallback value affects only an event whose probability tends to zero. $\square$

The limit covariance in (5.18) is the inverse information of the local Gaussian experiment (5.17). The same expansion under bounded local alternatives gives the usual regular, information-attaining interpretation of the exact MLE in this fixed-dimensional model. This is an asymptotic statement, not a finite-sample or growing-dimension minimax assertion. Nor does LAN alone assert global equivalence of the entire high-information experiment to a single fixed Gaussian experiment.

Even when $n/t^2$ diverges, higher-defect observations cause no difficulty in this proof: their contribution is retained in the exact likelihood and is of smaller relative order in (5.8). The finite-Poisson reduction of Theorem 5.1 and the high-information LAN result use different arguments and should not be interchanged.

### 6. When the naive Poisson shortcut is valid

The finite-Poisson limit suggests fitting independent Poisson edge counts with means $(n/t)\lambda_e(\theta)$. At large sample sizes this shortcut omits a normalization term whose statistical effect can exceed the estimation error. The resulting threshold can be determined exactly.

Let $K_e$ be the number of actual observations with defect one and component displacement $z_e$. Higher-defect observations are not counted in any $K_e$. The naive Poisson log likelihood is
$$
\ell^P_{n,t}(\phi)
=\sum_eK_e\,\phi^\top z_e-\frac nt A(\phi),
\qquad \phi\in H,
\tag{6.1}
$$
up to terms independent of $\phi$. The word “naive” refers only to replacing the exact means by their leading approximation, not to an approximation of the component graph or its weights.

#### 6.1. Exact pseudo-true parameter and estimator bias

Here “bias” denotes the deterministic displacement of the pseudo-true center from the true parameter, not a claim about a finite-sample expectation of an estimator that can diverge on boundary samples.

**Theorem 6.1 (exact pseudo-center and estimation threshold).** The expected criterion in (6.1) has the unique maximizer
$$
\theta_t^*
=\theta-u\log \mathcal R_t(\theta).
\tag{6.2}
$$
If $t\to\infty$ and $n/t\to\infty$, the sample criterion has a unique finite maximizer with probability tending to one. Let $\widetilde\theta_{n,t}$ denote this maximizer, with a fixed fallback value on the failure event. Then
$$
\sqrt{n/t}\,(\widetilde\theta_{n,t}-\theta_t^*)
\ \Longrightarrow\
N_H(0,L(\theta)^{-1})
\tag{6.3}
$$
without any further restriction on $n$.

Within this high-information regime:

- if $n/t^3\to0$, (6.3) remains true with $\theta$ in place of $\theta_t^*$;
- if $n/t^3\to\kappa\in(0,\infty)$, then
  $$
  \sqrt{n/t}\,(\widetilde\theta_{n,t}-\theta)
  \ \Longrightarrow\
  N_H\!\left(-uA(\theta)\sqrt\kappa,L(\theta)^{-1}\right);
  \tag{6.4}
  $$
- if $n/t^3\to\infty$, the standardized bias diverges in direction $-u$, although $\widetilde\theta_{n,t}$ remains consistent without this normalization.

For every fixed $v\in H$ with $v^\top u=0$, the contrast $v^\top\widetilde\theta_{n,t}$ has a centered information-attaining limit under only $n/t\to\infty$, regardless of $n/t^3$.

*Proof.* The exact means of the edge counts are
$$
\mathbb E_{t,\theta}K_e
=\frac nt\frac{\lambda_e(\theta)}{\mathcal R_t(\theta)}.
\tag{6.5}
$$
Since $u^\top z_e=1$,
$$
\lambda_e(\theta_t^*)
=\lambda_e(\theta)e^{-\log \mathcal R_t(\theta)}
=\frac{\lambda_e(\theta)}{\mathcal R_t(\theta)}.
\tag{6.6}
$$
Consequently the expected score of (6.1) vanishes at (6.2). Its negative Hessian is $(n/t)L(\phi)$, which is positive definite on $H$. This proves existence and uniqueness of the population maximizer.

For one observation, put
$$
Y=z(B)\,\mathbf{1}_{\{k(B)=1\}}.
$$
Then
$$
\mathbb EY=\frac{b(\theta)}{t\mathcal R_t(\theta)},\qquad
\operatorname{Cov}(Y)
=\frac{L(\theta)}{t\mathcal R_t(\theta)}
-\frac{b(\theta)b(\theta)^\top}{t^2\mathcal R_t(\theta)^2}.
\tag{6.7}
$$
The centered score at $\theta_t^*$ is the sum of $Y-\mathbb EY$. Its normalization by $\sqrt{t/n}$ converges to $N_H(0,L(\theta))$, by the same bounded triangular-array argument used above. The local Hessian is positive definite and of order $n/t$. The local convexity argument from Theorem 5.2 therefore proves high-probability finite existence, uniqueness, and the expansion (6.3).

The deterministic difference between the two centers is exactly (6.2). By (5.8),
$$
\sqrt{n/t}\,(\theta_t^*-\theta)
=-uA(\theta)\sqrt{n/t^3}
+O(\sqrt{n/t^5}).
\tag{6.8}
$$
When $n/t^3$ has a finite limit, the remainder in (6.8) tends to zero. This proves the first two cases. When $n/t^3\to\infty$, use the exact center instead: $\log \mathcal R_t(\theta)\sim A(\theta)/t$, so the standardized deterministic displacement diverges, while the random error around that exact center remains tight by (6.3). Consistency follows because both $\log \mathcal R_t(\theta)$ and $\sqrt{t/n}$ tend to zero.

Finally, $v^\top\theta_t^*=v^\top\theta$ whenever $v^\top u=0$. Applying the linear functional $v^\top$ to (6.3) proves the contrast statement. $\square$

The exact center in (6.2) is essential when $n$ is allowed to grow arbitrarily quickly. Centering instead at $\theta-uA(\theta)/t$ would require controlling the remainder in (6.8), which is not generally negligible in that unrestricted range. The theorem does not impose such an additional restriction.

#### 6.2. A sharp total-variation threshold for the edge-count law

The next result concerns the distribution of the edge-count statistic at the same parameter value. It does not assert a deficiency lower bound between two entire parameterized experiments after arbitrary reconstruction kernels or reparameterizations.

**Theorem 6.2 (sharp naive-Poisson approximation threshold).** Let $P^K_{n,t,\theta}$ be the actual joint law of $(K_e)_e$, and define
$$
\begin{aligned}
Q^{\mathrm{match}}_{n,t,\theta}
&=\bigotimes_e
\operatorname{Poisson}\!\left(
\frac nt\frac{\lambda_e(\theta)}{\mathcal R_t(\theta)}
\right),\\
Q^{\mathrm{naive}}_{n,t,\theta}
&=\bigotimes_e
\operatorname{Poisson}\!\left(
\frac nt\lambda_e(\theta)
\right).
\end{aligned}
\tag{6.9}
$$
Put
$$
p_t(\theta)=\frac{A(\theta)}{t\mathcal R_t(\theta)},\qquad
\Lambda_{n,t}(\theta)=\frac nt A(\theta).
\tag{6.10}
$$
For every $n\ge1$ and $t>0$,
$$
d_{\mathrm{TV}}(P^K_{n,t,\theta},Q^{\mathrm{match}}_{n,t,\theta})
\le(1-e^{-np_t(\theta)})p_t(\theta)
\le p_t(\theta).
\tag{6.11}
$$
Thus the matched approximation has error $O(t^{-1})$, uniformly over all sample sizes and compact parameter sets.

For fixed $\theta$, as $t\to\infty$,
$$
d_{\mathrm{TV}}(P^K_{n,t,\theta},Q^{\mathrm{naive}}_{n,t,\theta})
\longrightarrow
\begin{cases}
0,&n/t^3\to0,\\[2mm]
2\Phi\!\left(\dfrac{A(\theta)^{3/2}\sqrt\kappa}{2}\right)-1,
&n/t^3\to\kappa\in(0,\infty),\\[3mm]
1,&n/t^3\to\infty,
\end{cases}
\tag{6.12}
$$
where $\Phi$ is the standard normal distribution function.

*Proof.* The total $K_\bullet=\sum_eK_e$ has law $\operatorname{Bin}(n,p_t)$. Conditional on $K_\bullet=k$, its allocation among the edges is multinomial with probabilities $\lambda_e(\theta)/A(\theta)$. Under $Q^{\mathrm{match}}$, the total has law $\operatorname{Poisson}(np_t)$ and the conditional allocation is exactly the same. Summation is a deterministic map, and allocation conditional on the sum is a common Markov kernel. Applying total-variation contraction in both directions gives
$$
d_{\mathrm{TV}}(P^K,Q^{\mathrm{match}})
=d_{\mathrm{TV}}(\operatorname{Bin}(n,p_t),
           \operatorname{Poisson}(np_t)).
\tag{6.13}
$$
The Bernoulli specialization of Barbour–Hall's bound [5.6] gives (6.11). This avoids the unnecessarily weak $np_t^2$ bound when $n$ is large.

The two Poisson vectors in (6.9) also have identical conditional edge allocations. Hence, abbreviating $R=\mathcal R_t(\theta)$ and $\Lambda=\Lambda_{n,t}(\theta)$,
$$
d_{\mathrm{TV}}(Q^{\mathrm{match}},Q^{\mathrm{naive}})
=d_{\mathrm{TV}}(\operatorname{Poisson}(\Lambda/R),
           \operatorname{Poisson}(\Lambda)).
\tag{6.14}
$$
The difference between the left side of (6.14) and the distance in (6.12) is at most $p_t$, by (6.11) and the triangle inequality.

The Hellinger affinity of the two scalar Poisson laws in (6.14) is
$$
\exp\!\left[-\frac{\Lambda}{2}
           (1-R^{-1/2})^2\right].
\tag{6.15}
$$
This follows by summing the square roots of their probability mass functions. Since $R=1+A(\theta)/t+O(t^{-2})$, the exponent in (6.15) is asymptotic to $nA(\theta)^3/(8t^3)$. The usual total-variation bound in terms of the affinity proves the zero case.

For the critical case, write $\mu=\Lambda/R$ and $\nu=\Lambda$. Then $\nu\to\infty$ and
$$
\frac{\nu-\mu}{\sqrt\nu}
\longrightarrow d:=A(\theta)^{3/2}\sqrt\kappa.
\tag{6.16}
$$
The likelihood ratio of $\operatorname{Poisson}(\mu)$ to $\operatorname{Poisson}(\nu)$ is decreasing in the integer count. Its crossing occurs at the real value
$$
x_*=\frac{\nu-\mu}{\log(\nu/\mu)}
=\frac{\Lambda-\Lambda/R}{\log R}.
\tag{6.17}
$$
An expansion shows that $x_*-(\mu+\nu)/2=o(\sqrt\nu)$ in the critical regime. Rounding $x_*$ to an integer changes the standardized threshold by $o(1)$. The two Poisson central limit theorems consequently give
$$
d_{\mathrm{TV}}(\operatorname{Poisson}(\mu),
           \operatorname{Poisson}(\nu))
\longrightarrow \Phi(d/2)-\Phi(-d/2),
\tag{6.18}
$$
which is the middle expression in (6.12).

If $n/t^3\to\infty$, then $(\nu-\mu)^2/\nu\to\infty$. A test at the midpoint of the two means has both error probabilities tending to zero by Chebyshev's inequality, since both variances are at most $\nu$. Thus the scalar total variation tends to one. Combining the three cases with (6.11) proves (6.12). $\square$

This approximation failure is caused by a systematic mean shift, rather than by a breakdown of rare multinomial-to-Poisson approximation: the matched error in (6.11) still tends to zero for every growth rate of $n$. Higher-defect observations are allowed in the original data throughout Theorem 6.2; they are included in the “other” category of the binomial total. Discarding them from the *full statistical experiment* at high information would require an additional argument, which is not claimed here.

#### 6.3. The four-element instance in closed form

Consider the rank-two matroid with bases
$$
13,\quad14,\quad23,\quad24,\quad34,
$$
with $F=\{1,2\}$ and equal baseline weights. There are two face components. Write the scalar component contrast as $\eta=\theta_G-\theta_F$, and let $K$ count occurrences of basis $34$. Then
$$
K\sim\operatorname{Bin}\!\left(
n,\frac{e^\eta}{4t+e^\eta}\right),\qquad
A(\eta)=\frac{e^\eta}{4},\qquad
\mathcal R_t(\eta)=1+\frac{e^\eta}{4t}.
\tag{6.19}
$$
The exact MLE, on $0< K< n$, and the naive Poisson MLE, on $K>0$, are
$$
\widehat\eta=\log\frac{4tK}{n-K},
\qquad
\widetilde\eta=\log\frac{4tK}{n}.
\tag{6.20}
$$
On their common finite-existence event,
$$
\widehat\eta-\widetilde\eta=-\log(1-K/n).
\tag{6.21}
$$
The exact pseudo-center is
$$
\eta_t^*=\eta-\log\left(1+\frac{e^\eta}{4t}\right).
\tag{6.22}
$$
When $n/t\to\infty$, the events excluded in (6.20) have probability tending to zero, so fixed fallback definitions are harmless for the limiting distributions. At $n/t^3\to\kappa\in(0,\infty)$,
$$
\sqrt{n/t}\,(\widetilde\eta-\eta)
\Longrightarrow
N\!\left(-\frac{e^\eta}{4}\sqrt\kappa,\,
         4e^{-\eta}\right).
\tag{6.23}
$$
Thus even this small graphic example distinguishes consistency of the Poisson shortcut from correct centering at the information scale.

### Appendix A. Exact spectral powers for a finite-support family

The cyclic-flat calculation has positive limiting coordinate variances and an ordinary first-order expansion. A general finite-support family may have vanishing coordinate variances, and its normalized covariance can have several distinct scales. This appendix gives a direct finite formula for all powers and leading constants. The result is an algebraic statement for a fixed support; it does not provide a polynomial-time algorithm when that support is exponentially large.

Let $\Omega\subset\mathbb R^d$ be finite, let $q_x>0$, and assign real numbers $h_x\ge0$ with $\min_xh_x=0$. For $\varepsilon>0$, define
$$
p_\varepsilon(x)=\frac{q_x\varepsilon^{h_x}}{Z(\varepsilon)},
\qquad
Z(\varepsilon)=\sum_{x\in\Omega}q_x\varepsilon^{h_x},
\qquad
Z_0=\sum_{h_x=0}q_x.
\tag{A.1}
$$
Delete coordinates constant on all of $\Omega$. On the remaining coordinates, let $C(\varepsilon)$ be the covariance, let $D(\varepsilon)=\operatorname{diag}C(\varepsilon)$, and set
$$
\mathcal A(\varepsilon)
=D(\varepsilon)^{-1/2}C(\varepsilon)D(\varepsilon)^{-1/2}.
\tag{A.2}
$$
Write $r=\dim\operatorname{aff}(\Omega)>0$. The covariance, and hence $\mathcal A$, has rank $r$ for every $\varepsilon>0$. If $r=0$, there is no positive spectrum and the result is vacuous.

For a coordinate set $I$ of size $k$ and a support subset $J$ of size $k+1$, let $V_{I,J}$ be the square matrix whose columns are $(1,x_I)^\top$, $x\in J$. Put
$$
N_I(\varepsilon)=
\sum_{\substack{J\subseteq\Omega\\|J|=k+1}}
\left(\prod_{x\in J}q_x\right)
\det(V_{I,J})^2
\varepsilon^{\sum_{x\in J}h_x}.
\tag{A.3}
$$
When $N_I$ is not identically zero, define
$$
\begin{aligned}
\nu_I&=
\min_{\substack{|J|=k+1\\\det V_{I,J}\ne0}}
\sum_{x\in J}h_x,\\
\eta_I&=
\sum_{\substack{|J|=k+1\\\sum_{x\in J}h_x=\nu_I}}
\left(\prod_{x\in J}q_x\right)\det(V_{I,J})^2.
\end{aligned}
\tag{A.4}
$$
Every singleton $N_{\{i\}}$ is nonzero by the active-coordinate convention. Abbreviate its exponent and coefficient by $\nu_i,\eta_i$. For a nonzero $N_I$, set
$$
b_I=\nu_I-\sum_{i\in I}\nu_i,
\qquad
c_I=Z_0^{\,|I|-1}\frac{\eta_I}{\prod_{i\in I}\eta_i}.
\tag{A.5}
$$
For $1\le k\le r$, define
$$
\beta_k=
\min_{\substack{|I|=k\\N_I\ne0}}b_I,
\qquad
a_k=
\sum_{\substack{|I|=k\\N_I\ne0\\b_I=\beta_k}}c_I,
\qquad
\beta_0=0,\quad a_0=1.
\tag{A.6}
$$
All coefficients in these definitions are finite and positive when included. Terms with a zero determinant make no contribution.

**Theorem A.1 (all spectral powers and leading constants).** Let
$$
\lambda_1(\varepsilon)\ge\cdots\ge\lambda_r(\varepsilon)>0
$$
be the positive eigenvalues of $\mathcal A(\varepsilon)$. Then
$$
\lambda_k(\varepsilon)
\sim\gamma_k\varepsilon^{\alpha_k},
\qquad
\alpha_k=\beta_k-\beta_{k-1},
\qquad
0\le\alpha_1\le\cdots\le\alpha_r,
\tag{A.7}
$$
with $\gamma_k>0$. These constants are determined as follows. For each maximal consecutive cluster
$$
\alpha_{l+1}=\cdots=\alpha_{l+m}=\alpha,
$$
the constants $\gamma_{l+1},\ldots,\gamma_{l+m}$, in decreasing order and with multiplicity, are the roots of
$$
z^m-\frac{a_{l+1}}{a_l}z^{m-1}
+\frac{a_{l+2}}{a_l}z^{m-2}
-\cdots+(-1)^m\frac{a_{l+m}}{a_l}.
\tag{A.8}
$$
All roots in (A.8) are positive real numbers. No assumption of rational energies, analytic dependence on $\varepsilon$, or a Puiseux expansion is needed.

*Proof.* We first establish the determinant formula. For a coordinate set $I$, the augmented moment matrix is
$$
\begin{pmatrix}
1&\mathbb E X_I^\top\\
\mathbb E X_I&\mathbb E X_IX_I^\top
\end{pmatrix}.
\tag{A.9}
$$
Its determinant equals $\det C_I$ by a Schur complement. On the other hand, it is the Gram matrix of the augmented columns $(1,x_I)^\top$, weighted by $p_\varepsilon(x)$. Cauchy–Binet therefore gives
$$
\det C_I(\varepsilon)
=\frac{N_I(\varepsilon)}{Z(\varepsilon)^{k+1}},
\qquad |I|=k.
\tag{A.10}
$$
For a singleton, this is the familiar pairwise-difference formula for variance. Dividing by the diagonal covariance entries yields
$$
\det\mathcal A_I(\varepsilon)
=
Z(\varepsilon)^{k-1}
\frac{N_I(\varepsilon)}
{\prod_{i\in I}N_{\{i\}}(\varepsilon)}.
\tag{A.11}
$$
All summands in (A.3) are nonnegative. Thus no cancellation is possible when taking the smallest energy. Equations (A.4), (A.5), and $Z(\varepsilon)\to Z_0$ give
$$
\det\mathcal A_I(\varepsilon)
\sim c_I\varepsilon^{b_I}
\tag{A.12}
$$
whenever the minor is nonzero.

Let $e_k(\mathcal A)$ denote the $k$th elementary symmetric polynomial of its positive eigenvalues. It is the sum of its $k$th principal minors; the other eigenvalues are zero. Another use of positivity and (A.12) gives
$$
e_k(\mathcal A(\varepsilon))
\sim a_k\varepsilon^{\beta_k},
\qquad 1\le k\le r.
\tag{A.13}
$$
This determines the leading scale of every elementary symmetric polynomial.

To recover the individual exponents without assuming a series expansion, write
$$
P_k(\varepsilon)=\prod_{j=1}^k\lambda_j(\varepsilon),
\qquad P_0=1.
$$
Ordering the eigenvalues gives
$$
P_k\le e_k\le {r\choose k}P_k.
\tag{A.14}
$$
Hence $P_k=\Theta(\varepsilon^{\beta_k})$, and division of consecutive products gives
$$
\lambda_k
=\Theta(\varepsilon^{\beta_k-\beta_{k-1}}).
\tag{A.15}
$$
The ordering of the eigenvalues forces these differences to be nondecreasing. Since $\operatorname{tr}\mathcal A$ equals the number of active coordinates (at most the original $d$), all normalized eigenvalues are bounded; consequently the exponents are nonnegative.

It remains to prove convergence of the leading constants. Consider one maximal equal-exponent cluster $l+1,\ldots,l+m$, and put
$$
y_j(\varepsilon)
=\varepsilon^{-\alpha}\lambda_{l+j}(\varepsilon),
\qquad 1\le j\le m.
$$
By (A.15), all $y_j$ stay in a fixed compact subset of $(0,\infty)$. A strict exponent gap separates this cluster from any preceding or following cluster. Accordingly,
$$
e_l/P_l\to1
\tag{A.16}
$$
when $l>0$, with both quantities interpreted as one for $l=0$. For $1\le j\le m$, the leading products in $e_{l+j}$ contain all first $l$ eigenvalues and exactly $j$ eigenvalues from the current cluster. Any product omitting a preceding eigenvalue or using a following one incurs a strictly larger power of $\varepsilon$. There are finitely many products, so
$$
\frac{e_{l+j}(\mathcal A)}
     {e_l(\mathcal A)\varepsilon^{j\alpha}}
-e_j(y_1,\ldots,y_m)\longrightarrow0.
\tag{A.17}
$$
Since $\beta_{l+j}-\beta_l=j\alpha$, equation (A.13) identifies the limit of (A.17) as $a_{l+j}/a_l$.

Every convergent subsequence of $(y_1,\ldots,y_m)$ therefore has the same elementary symmetric polynomials, and hence the same multiset of roots of (A.8). Compactness supplies such subsequences, and their entries are strictly positive. Sorting fixes their order, so the whole ordered vector converges to a uniquely determined positive vector. This proves (A.7), (A.8), and the assertion about the roots. $\square$

For an ordinary one-parameter external field on a finite support, take
$$
h_x=\max_{y\in\Omega}\xi^\top y-\xi^\top x.
\tag{A.18}
$$
The theorem then determines the normalized covariance spectrum along that exposed-face path, including cases in which some coordinate variances vanish. The zero-exponent cluster describes the nonzero limiting spectrum; positive exponents describe every vanishing positive eigenvalue. The formulas are exact finite sums and minima over the given support. They do not by themselves establish novelty of the underlying determinant or perturbation tools, and they do not remove the need to inspect the support when applying them.



### References

[5.1] T. Cesari and R. Colomboni (2026). Sharp Normalized Covariance Bounds and Constant-Stretch Correlated Sampling on the Hypersimplex. arXiv:2607.13990v2, revised 8 September 2026. [Primary text](https://arxiv.org/html/2607.13990v2). Theorem 1.1 and Sections 6.2–6.3 were inspected in the official v2 text. Earlier unsuccessful retrieval attempts and the current access scope are distinguished below.

[5.2] M. Joswig and B. Schröter (2017). Matroids from hypersimplex splits. Journal of Combinatorial Theory, Series A 151, 254–284. [DOI](https://doi.org/10.1016/j.jcta.2017.05.001). Proposition 1 was checked.

[5.3] I. Csiszár and F. Matúš (2005). Closures of exponential families. Annals of Probability 33, 582–600. [DOI](https://doi.org/10.1214/009117904000000766). Primary abstract and publication metadata were checked; no full-paper exclusion claim is made.

[5.4] F. Matúš (2015). On limiting towards the boundaries of exponential families. Kybernetika 51, 725–738. [DOI](https://doi.org/10.14736/kyb-2015-5-0725). Theorems 2.1–2.2 and the variance-expansion proof were checked.

[5.5] J. Huh, B. Schröter, and B. Wang (2022). Correlation bounds for fields and matroids. Journal of the European Mathematical Society 24, 1335–1351. [DOI](https://doi.org/10.4171/JEMS/1119). The model and Theorems 5–7 were checked in the author-hosted published PDF.

[5.6] A. D. Barbour and P. Hall (1984). On the rate of Poisson convergence. Mathematical Proceedings of the Cambridge Philosophical Society 95, 473–480. [DOI](https://doi.org/10.1017/S0305004100061806). Theorem 1 was visually checked in the author-hosted PDF.

[5.7] B. Courcelle and S. Oum (2007). Vertex-minors, monadic second-order logic, and a conjecture by Seese. Journal of Combinatorial Theory, Series B 97, 91–126. [DOI](https://doi.org/10.1016/j.jctb.2006.04.003). Section 3.2 of the author preprint was checked for the classical fundamental-graph correspondence.

[5.8] A. Rinaldo, S. E. Fienberg, and Y. Zhou (2009). On the geometry of discrete exponential families with application to exponential random graph models. Electronic Journal of Statistics 3, 446–484. [DOI](https://doi.org/10.1214/08-EJS350). Lemma 2.2 and Corollary 2.11 were checked.

[5.9] H. Wang (2020). Logistic Regression for Massive Data with Rare Events. Proceedings of ICML, PMLR 119, 9829–9836. [Primary record](https://proceedings.mlr.press/v119/wang20a.html). The abstract-level information-rate claim was checked.

[5.10] B. S. Graham (2024). Sparse Network Asymptotics for Logistic Regression Under Possible Misspecification. Econometrica 92, 1837–1868. [DOI](https://doi.org/10.3982/ECTA19051). The abstract, introduction, and model assumptions were checked, not the complete proof.

[5.11] R. Burton and R. Pemantle (1993). Local characteristics, entropy and limit theorems for spanning trees and domino tilings via transfer-impedances. Annals of Probability 21, 1329–1371. [DOI](https://doi.org/10.1214/aop/1176989121). The abstract and finite-graph transfer-impedance statement were checked in the author preprint.


## Part VI. Exact support recovery and relative conductance approximation

### 1. Model and results

Let \(M\) be a connected matroid on \(N\) labelled elements, accessed through an independence oracle. A nonempty proper cyclic flat \(F\) is given, and \(G\) is its complement. Let
\[
 M_0=(M|F)\oplus (M/F).
\]
The components \(E_a\) of \(M_0\) each lie in \(F\) or \(G\). Write \(r_a\) for their ranks, and for a basis \(B\) of \(M\) set
\[
 z_a(B)=|B\cap E_a|-r_a,\qquad k(B)=r_M(F)-|B\cap F|.
\]
The bases of \(M\) of defect \(k(B)=0\) are precisely the bases of \(M_0\). Every \(F\)-component has \(z_a(B)\le0\), since its elements inside a basis are independent in the restriction. Every \(G\)-component has \(z_b(B)\ge0\), since \(B\cap G\) spans the contraction and hence each contraction component. The total of the negative deficits and the total of the positive surpluses are both \(k(B)\).

An \((a,b)\) edge, with \(E_a\subset F\) and \(E_b\subset G\), is supported if a basis of defect one has \(z(B)=e_b-e_a\). Give each element a positive rational external weight \(q_i\), and set \(q_B=\prod_{i\in B}q_i\). Its conductance is
\[
 g_{ab}=
 \frac{\sum_{B:\ k(B)=1,\ z(B)=e_b-e_a}q_B}
      {\sum_{B:\ k(B)=0}q_B}.
\tag{1}
\]
A supported edge is exactly an edge of positive conductance. Define the leading graph matrix \(L=\sum_{a,b}g_{ab}(e_b-e_a)(e_b-e_a)^{\mathsf T}\). In the common weighted model with mass proportional to \(q_B t^{-k(B)}e^{\theta\cdot z(B)}\), the component-score Fisher information is the covariance of \(z\), so \(t\,\operatorname{Cov}(z)\to L\) at \(\theta=0\) by expansion of a finite sum.

**Theorem 1.** Fix any face basis \(C\) with \(k(C)=0\). A component edge \((a,b)\) is supported if and only if \(C-i+j\) is a basis of \(M\) for some \(i\in C\cap E_a,\ j\in E_b\setminus C\). Consequently all components and the whole support graph are recoverable with \(O(N^2)\) independence queries, even when the components are initially unknown. A matching \(\Omega(N^2)\) worst-case lower bound holds for randomized algorithms with success at least \(2/3\), including on unit-weight real-representable matroids with the cyclic flat supplied.

**Theorem 2.** For \(0<\varepsilon,\eta<1/2\), the support can be reported exactly and all positive \(g_{ab}\) can be simultaneously approximated to relative error \(\varepsilon\) with probability at least \(1-\eta\). The time and oracle calls are polynomial in \(N\), the input weight bit length, \(\varepsilon^{-1}\) and \(\log(\eta^{-1})\). The corresponding estimator satisfies \((1-\varepsilon)L\preceq\widehat L\preceq(1+\varepsilon)L\) on the success event.

### 2. The support at one face basis

We use the following basis exchange matching, with its elementary proof for this application. For bases \(C,B\), there is a bijection pairing each \(j\in B\setminus C\) to an \(i\in C\setminus B\) such that \(C-i+j\) is a basis. In the bipartite graph of legal exchanges, let \(T\) be any set of vertices from \(B\setminus C\) and \(A(T)\) its neighbors in \(C\setminus B\). For each \(j\in T\), the fundamental circuit of \(j\) in \(C+j\) uses only \(j\) and its exchangeable basis elements. Hence \(j\) lies in the closure of \((B\cap C)\cup A(T)\). The independent set \((B\cap C)\cup T\) has size at most the rank of that closure, which is at most \(|B\cap C|+|A(T)|\). Hall's condition holds, and the two sides have equal cardinality.

Now take any \(B\) of defect one with \(z(B)=e_b-e_a\). A legal exchange from \(C\) cannot insert an element of \(F\) while deleting from \(G\), since \(C\cap F\) already has full rank. An exchange within \(F\) or within \(G\) gives another defect-zero basis, so its component vector is zero. Every other legal exchange removes from \(F\) and adds to \(G\), is of defect one, and contributes a vector with a unique deficiency and surplus. In the exchange matching the sum of the component-vector differences equals \(z(B)\), since every element of the symmetric difference is used exactly once. Likewise the sum of the individual defects equals \(k(B)=1\). Therefore exactly one pair crosses, and it crosses from component \(a\) to component \(b\). This proves the forward implication of Theorem O1 for an arbitrary \(C\). The converse follows from the definition.

For the algorithm, greedily build a basis \(C_F\) of \(F\) and extend it to a face basis \(C\) using \(G\). An oracle for \(M/F\) on \(G\) tests whether a proposed independent set together with \(C_F\) is independent in \(M\), and restriction uses the given oracle directly. With the chosen bases of their two minors, enumerate their fundamental bipartite exchange graphs. Their connected components are exactly the matroid components. To see this, every nonbasis element lies in the closure of its circuit neighbors in the chosen basis. Each exchange-graph component therefore has rank equal to its number of chosen basis elements. These ranks sum to the full rank, which gives a direct sum over the graph components. Conversely each exchange edge is within a matroid component by the fundamental circuit, so there is no remaining ambiguity. Enumerate the crossing exchanges from \(C\), using one further basis query for each candidate. In total this uses \(O(N^2)\) queries.

### 3. Quadratic lower bound

Let \(A,B\) be two labelled groups of vertices of sizes \(p,q\). Start with any fixed spanning tree of the complete bipartite graph and choose each remaining edge independently as a binary input. Realize a connected bipartite graph so obtained by the following real columns. For each \(a\in A\), include two copies of the coordinate vector \(e_a\). For each \(b\in B\), include the pair \(f_b\) and \(f_b+\sum_{a\sim b}e_a\). The \(e_a\)'s and \(f_b\)'s form an independent coordinate system. The chosen flat \(F\) consists of all \(a\) columns. It is a flat since every \(b\) column has nonzero \(f_b\) coordinate. Its restriction consists of parallel pairs, making it cyclic. The contraction consists of the \(b\) parallel pairs. Thus the face components are the known pairs, with their given labels.

These represented matroids are connected because the fundamental circuits at the coordinate basis connect the two \(a\) copies and connect \(b\)'s pair to all \(a\) neighbors. Since the underlying bipartite graph is connected, the fundamental graph is connected. A defect-one candidate omits both copies of one \(a\), takes both columns of one \(b\), and takes one column from every other pair. After subtracting the two \(b\) columns and passing to the quotient by the other selected \(e\) coordinates, the missing \(e_a\) direction is generated exactly when \(a\sim b\). Hence the unknown graph is exactly the required support.

There are \(2^{(p-1)(q-1)}\) distinct outputs even with the ground labels, rank, weights and flat fixed. For a deterministic decision tree using at most \(Q\) binary oracle queries, at most \(2^Q\) of these inputs can be correctly decoded, since an output at a leaf decodes at most one unknown graph. Average the same inequality over any randomized seed under a uniform input graph. Success at least \(2/3\) forces \(Q\ge (p-1)(q-1)-1\). Taking \(p,q\) of comparable size and \(N=2(p+q)\) proves the bound. An expected worst-case query bound also has order at least \(N^2\), by a constant-factor Markov truncation followed by the same decoding argument.

### 4. Approximating a positive conductance

Fix a known supported pair \((a,b)\). Use the linear objective on bases
\[
 \sum_{a'\subset F,\ a'\ne a} z_{a'}(B)
   -\sum_{b'\subset G,\ b'\ne b} z_{b'}(B).
\tag{2}
\]
Its maximum is zero, attained by every face basis, and its maximizers fix all components other than \(a,b\) at their face cardinalities. This is a matroid face. More explicitly, use three weight classes with weights \(+1,0,-1\) respectively for the other \(F\)-components, the union \(E_a\cup E_b\), and the other \(G\)-components. The greedy rank conditions describe the maximizing bases as the direct sum of three minors, one for each weight class after contracting the preceding classes. This statement follows from saturation of the cumulative rank at each strictly decreasing weight. Each minor has an independence oracle using greedy rank computations in \(M\). Empty classes cause no change.

In the maximizing face, every basis has \(z_a=-k,\ z_b=k\). Let \(A_j\) be the sum of the weights of its bases at \(k=j\). Then \(A_0\) is the denominator of (1), and \(A_1/A_0=g_{ab}\). Apply a new positive tilt by multiplying the weight of each element of \(G\) by \(u\). The distribution of defect in a weighted basis of the maximizing face is
\[
 \Pr_u(k=j)=\frac{A_j u^j}{\sum_h A_h u^h}.
\tag{3}
\]
The common factor \(u^{r(M/F)}\) has been canceled.

The sequence \(A_j\) is log-concave with contiguous positive support. Indeed the matroid basis generating polynomial is Lorentzian. Scaling individual variables by positive weights and identifying the variables in \(F\) and those in \(G\) preserve the Lorentzian property. The resulting homogeneous bivariate polynomial has an ultra-log-concave coefficient sequence. Its raw coefficient sequence is log-concave as well, since the normalization uses the log-concave binomial coefficients. Translating the index by \(r(M/F)\) does not alter ordinary log concavity. These are the only Lorentzian facts used here.

Write \(g=A_1/A_0>0\). By log-concavity \(A_{j}/A_0\le g^j\) over the positive support. When \(ug\in[1/8,1/4]\), (3) gives
\[
 \Pr_u(k=0)\ge 1-ug\ge 3/4,\qquad
 \Pr_u(k=1)=ug\,\Pr_u(k=0)\ge3/32 .
\tag{4}
\]
The ratio of these two probabilities, divided by \(u\), is exactly \(g\).

It remains to find a tilt without knowing \(g\). Choose \(b\ge1\) with \(2^{-b}\le q_i\le2^b\) for every rational input weight. If the matroid has rank \(r\), every basis weight lies in \([2^{-rb},2^{rb}]\), and there are at most \(2^N\) bases. Thus \(2^{-N-2rb}\le g\le2^{N+2rb}\). Scan dyadic tilts \(u=2^j\), \(|j|\le N+2rb+5\). At least one has \(ug\in[1/8,1/4]\). At each tilt estimate the two probabilities in (4) to additive accuracy \(1/64\), and keep any tilt at which both estimates are at least \(1/16\). This accepts a tilt on the simultaneous good event, and its true probabilities are each at least \(3/64\). Use fresh samples there to achieve additive accuracy \(3\varepsilon/256\) for each probability. Dividing their estimates and then dividing by \(u\) gives relative error at most \(\varepsilon\).

For completeness the weighted-basis sampling theorem applies with rational weights and oracle access to each face. Variable scaling preserves strong log concavity. The down-up walk on its bases has spectral gap at least the inverse rank by the log-concave walk theorem. One step deletes a uniformly selected basis element, then enumerates the additions giving a basis and resamples proportionally to their external weights. This implements the walk with polynomial oracle calls and rational arithmetic. The logarithm of the reciprocal probability of a specified starting basis is polynomial in \(N\) and the bit lengths of the weights, including the dyadic tilt. The usual total variation mixing bound therefore gives any requested inverse-polynomial sampling tolerance in polynomial time. Independent restarts and concentration yield the two additive frequency estimates, accounting for the sampling bias by choosing smaller total variation tolerances. Union bounds over the polynomially many tilts and supported edges use only a logarithmic dependence on \(\eta^{-1}\). The semidefinite comparison follows by summing the relative coefficient inequalities for the positive semidefinite edge matrices. This proves Theorem 2.

### 5. Relation to previous results

The log-concave basis sampler and the bivariate coefficient property are established methods. A recent two-matroid counting result also gives existence of a relative approximation scheme for (1) by intersecting \(M\) with a partition matroid of prescribed component cardinalities, separately for the numerator and denominator. The one-matroid face algorithm gives a direct simpler reduction for this quantity. The main new conclusion here is the support-observability statement at an arbitrary face basis and its matching oracle recovery complexity. It applies before any counting or approximation and identifies zeros exactly. The result uses the known graph representation by pairs of columns and the existing characterization of the first-order information graph. It does not assert optimal time complexity for approximating its edge weights. [Anari–Liu–Oveis Gharan–Vinzant, DOI 10.4007/annals.2024.199.1.4](https://annals.math.princeton.edu/2024/199-1/p04) · [Brändén–Huh, DOI 10.4007/annals.2020.192.3.4](https://annals.math.princeton.edu/2020/192-3/p04) · [Chen–Liu, arXiv:2610.06724v2](https://arxiv.org/abs/2610.06724v2)


## Additional references and source-access scope

[N1] R. A. Brualdi (1969). Comments on bases in dependence structures. *Bulletin of the Australian Mathematical Society* 1, 161–167. [DOI](https://doi.org/10.1017/S000497270004140X). The one-direction matching used here is classical; no simultaneous symmetric matching is assumed for arbitrary matroids.

[N2] T. Helgason (1974). Aspects of the theory of hypermatroids. *Hypergraph Seminar*, Lecture Notes in Mathematics 411, 191–213. [DOI](https://doi.org/10.1007/BFb0066195). Publication metadata and attribution in [N3] were inspected. The later electronic publication date is not the original year.

[N3] J. E. Bonin, C. Chun, and T. Fife (2023). The Natural Matroid of an Integer Polymatroid. *SIAM Journal on Discrete Mathematics* 37(3), 1751–1770. [DOI](https://doi.org/10.1137/22M1521122). [Author preprint](https://arxiv.org/pdf/2209.03786), especially the construction in Section 2, Corollary 2.2 and the clone-lifting argument in Section 3, was inspected in full at those locations.

[N4] E. L. Lawler (1971). Matroid Intersection Algorithms. Electronics Research Laboratory, University of California, Berkeley, ERL-M333. [Primary report](https://www2.eecs.berkeley.edu/Pubs/TechRpts/1971/Archive/ERL-m-333.pdf). Weighted matroid intersection and the graphic/partition formulation of directed forests are existing polynomial optimization methods.

[N5] M. Cameron (2014). Computing the asymptotic spectrum for networks representing energy landscapes using the minimum spanning tree. *Networks and Heterogeneous Media* 9(3), 383–416. [DOI](https://doi.org/10.3934/nhm.2014.9.383). The published text was inspected at its Wentzell formula, Assumption 1, and Theorems 3.4–3.5. Its reversible-generator setting and distinct-energy assumptions are not the covariance model of this paper.

[N6] M. Akian, R. Bapat, and S. Gaubert (2016). Non-Archimedean valuations of eigenvalues of matrix polynomials. *Linear Algebra and its Applications* 498, 592–627. [DOI](https://doi.org/10.1016/j.laa.2016.02.036). Only the primary abstract and metadata were available in this comparison; no exclusion claim is based on its unseen proofs.

[N7] A. Al Ahmadieh, F. Rincón, C. Vinzant, and J. Yu. Tropicalizing principal minors of positive definite matrices. [arXiv:2410.11220](https://arxiv.org/abs/2410.11220). Theorem 4.1 and its positive-Gram expansion, Theorem 4.5 and related discussion were inspected in version 2. Positive principal-minor valuations are an existing technique.

[N8] M. Akian, S. Gaubert, D. Kiani, and H. Tavakolipour. Spectral Properties of Positive Definite Matrices over Symmetrized Tropical Algebras and Valued Ordered Fields. [arXiv:2412.10602](https://arxiv.org/abs/2412.10602). The independent comparison inspected the statements numbered 4.3, 6.3 and 6.5 in version 2; the latest abstract was checked separately. The strict tropical hypotheses in the inspected results must not be omitted when comparing them with nongeneric covariance families.

[N9] P. Brändén and J. Huh (2020). Lorentzian polynomials. *Annals of Mathematics* 192(3), 821–891. [DOI](https://doi.org/10.4007/annals.2020.192.3.4). The formal publication and Theorems 3.10, 3.14 and 3.20 were inspected, together with the relevant M-convex and tropical definitions. This paper supplies the Lorentzian background, not a premise that arbitrary positive allocation coefficients are Lorentzian.

[N10] N. Anari, K. Liu, S. Oveis Gharan, and C. Vinzant (2024). Log-concave polynomials II: High-dimensional walks and an FPRAS for counting bases of a matroid. *Annals of Mathematics* 199(1), 259–299. [DOI](https://doi.org/10.4007/annals.2024.199.1.4). The formal publication and basis-sampling theorem are the existing input used by Part VI. The new exponent computation in Parts I–II uses no sampling or partition-function oracle.

[N11] V.-E. Brunel, A. Moitra, P. Rigollet, and J. Urschel (2017). Maximum likelihood estimation for discrete determinantal point processes. [Author manuscript](https://arxiv.org/abs/1701.06501). The separately titled [Rates of estimation for determinantal point processes](https://proceedings.mlr.press/v65/brunel17a.html) is the COLT extended abstract, PMLR 65, 343–345. The manuscript's Fisher-null and estimation results were inspected. Its general kernel parameterization differs from the fixed component-field family used here.

[N12] J. M. Hendrickx, A. Olshevsky, and V. Saligrama (2020). Minimax rate for learning from pairwise comparisons in the BTL model. *Proceedings of ICML*, PMLR 119, 4193–4202. [Primary paper](https://proceedings.mlr.press/v119/hendrickx20a.html). Resistance-based inference and minimax graph comparisons are prior ideas; the exact dependent spanning-tree likelihood and the relative bound used in Part IV are model-specific.

[N13] A. Katsevich (2025). Improved dimension dependence in the Bernstein–von Mises theorem via a new Laplace approximation bound. *Information and Inference* 14(3), iaaf020. [DOI](https://doi.org/10.1093/imaiai/iaaf020). The accessible publisher abstract, introduction and beginning of the principal theorem were inspected. This comparison does not claim that allowing dimension to grow is itself new, and no growing-dimensional Gaussian approximation is proved here.

Earlier attempts to retrieve the Cesari–Colomboni and Chen–Liu 2026 preprints were unsuccessful. On 28 November 2026 their official v2 HTML texts were accessed: Cesari–Colomboni Theorem 1.1 and Sections 6.2–6.3, and Chen–Liu Theorem 1.2, Corollary C.2 and Remark A.4 were inspected for the cited statements. This does not claim an exhaustive audit of either source proof. Part V's uniform-matroid implication remains explicitly stated relative to its quoted external inequality. The exchange-spectrum reduction, integer-polymatroid extension, uniform graphic information theorem and statistical-layer proofs do not use either reference. The existence remark in Part VI is not used to prove its one-matroid algorithm; Chapter N separately uses the stated two-matroid counting input.

## Reproducible calculations and mathematical scope

The accompanying scripts check exact finite covariance-minor valuations against rooted-forest costs, exchange-sublevel spans and quotient displacements, and high-precision instances of the finite-strength information inequality. Tests include tied exponents, vanishing coordinate variances, sparse-paving and represented matroids, graphic hierarchies, and integral polymatroids. The recorded finite assertions certify their enumerated instances. Numerical checks provide diagnostics and do not prove a universally quantified inequality or establish research priority.

No dimension-uniform constants are claimed for the general integer-polymatroid comparison. Parts I–VI do not provide polynomial-time computation of all spectral leading coefficients. No arbitrary simultaneous prescription of graph conductances and normalization masses is claimed. No full low-sample saturation formula, growing-dimensional local normality, or global experiment equivalence is claimed from the relative information bound. The exact hypotheses and distinct conclusions are part of each theorem.


## Part VII. Universal activity bounds, obstructions and exchange forests

### 1. Precise question and notation

Let M be a finite matroid, C a reference basis, and rho_i>0 element
weights. Give a basis B probability proportional to rho_B=product_{i in B}rho_i.
In the boundary model one takes rho_i=q_i epsilon^{-w_i}; C may be the
unique maximum-w basis, as in the question. The arguments below require
only that C is a basis. Let X=1_B and Sigma=Cov(X).

The fundamental exchange graph H has bipartition C and E-C, and an edge
ij precisely when C-i+j is a basis. Give it activity

    a_ij=rho_j/rho_i=(q_j/q_i) epsilon^{w_i-w_j},
    b_ij=e_j-e_i,
    L_a=sum_{ij in H} a_ij b_ij b_ij^T.

The two activity scales are

    eta=max_{v in E} sum_{e incident to v} a_e,
    S=sum_{e in H}a_e.

The proposed general statement was a relative positive-semidefinite
comparison Sigma=(1+O(eta))L_a with constants independent of ground-set
size, rank, and the positive spectral gap of H. Its lower bound fails
even for uniform matroids with q_i=1. The counterexample does not by
itself decide whether a one-sided general upper estimate in eta is
available.

### 2. Uniform matroids give a decisive counterexample

Take M=U_{r,2r}, with C the first r elements. Set q_i=1 for all i,
w_i=0 on C, w_j=-1 outside C, and epsilon=a in (0,1). Then C is the
unique maximum-w basis. All r^2 possible fundamental exchanges exist,
each has activity a, and

    eta=ra,   S=r^2a,   (L_a)_{vv}=ra for every v.

Let K=|B-C| be the number of selected outside elements, equivalently the
number of missing reference elements. Its exact distribution is

    P(K=k)=binomial(r,k)^2 a^k / Z_r(a),
    Z_r(a)=sum_{k=0}^r binomial(r,k)^2 a^k.                    (1)

The adjacent-probability identity is

    k^2 P(K=k)=a(r-k+1)^2 P(K=k-1),   1<=k<=r.

Summing it gives the exact moment identity

    E K^2=a E(r-K)^2<=ar^2.                                  (2)

By Cauchy-Schwarz, E K<=r sqrt(a). Symmetry gives marginal defect
probability p=E K/r at every coordinate. Therefore

    Var(X_v)=p(1-p)<=sqrt(a),
    Var(X_v)/(L_a)_{vv}<=1/(r sqrt(a))=1/sqrt(S).             (3)

For an entirely rational sequence take r=m^4 and a=m^{-6}. Then

    eta=m^{-2}->0,    S=m^2->infinity,
    Var(X_v)/(L_a)_{vv}<=m^{-1}->0.                           (4)

Thus no estimate (1-c eta)L_a<=Sigma with a universal c can hold.
More generally, no universal relative lower factor tending to one as
eta tends to zero can hold. The failure is already detected on a single
coordinate quadratic form, so it is unrelated to estimating a tiny
graph spectral gap.

There is a still stronger obstruction to a positive lower factor based
only on eta: fix any eta_0>0, choose a=eta_0/r, and let r grow. Then
eta=eta_0 stays fixed while the right side of (3) tends to zero. Hence no
positive function of eta alone can lower-bound Sigma relative to L_a
uniformly over all these matroids.

#### The number of defects really diverges

In the rational sequence (4), K tends to infinity in probability. For
any fixed integer M, write t_k=binomial(r,k)^2a^k. For sufficiently large
m the sequence t_0,...,t_M is increasing, whereas

    t_{M+1}/t_M=a[(r-M)/(M+1)]^2 -> infinity.

Consequently P(K<=M)<= (M+1)t_M/t_{M+1}->0. Also E K is of order m,
not just bounded above by m. To see a simple explicit lower bound, put
b=r sqrt(a)=m and L=floor(b/8). For b>=8, r sufficiently large, and
0<=k<=L,

    t_{k+1}/t_k=a[(r-k)/(k+1)]^2>=4,

because r-k>=r/2 and k+1<=b/4. Thus
sum_{k=0}^L t_k<=(4/3)t_L and t_{L+1}>=4t_L, giving
P(K<=L)<=1/3. It follows that E K>=b/12; (2) gives E K<=b.
Thus the example has vanishing local activity and a diverging defect
population, exactly in the regime under investigation.

### 3. A universal sufficient bound in total activity

**Theorem 1.** For every finite matroid, positive product weights, and
reference basis C,

    exp(-2S)L_a <= Sigma <= (1+S)exp(S)L_a.                    (5)

These constants are independent of rank, dimension, and graph gap. In
particular S->0 implies a relative error O(S) uniformly over all such
models. The total-activity assumption is sufficient; it is not necessary
for particular matroid families, as Section 7 shows.

**Proof.** For every basis B, choose one matching M_B of B-C to C-B
using fundamental exchange edges. Such a matching always exists: for
T subset B-C, its fundamental circuits lie in
(B intersection C) union N(T) union T, where N(T) is the set of exchange
neighbors in C-B. Since T is spanned by (B intersection C) union N(T),
independence of (B intersection C) union T gives |T|<=|N(T)|. Hall's
theorem applies. A selected matching determines its removed and added
endpoints and hence determines B, so the map B->M_B is injective. Put
k_B=|M_B|. Then

    v_B=1_B-1_C=sum_{e in M_B}b_e,
    rho_B/rho_C=product_{e in M_B}a_e.

The relative partition function satisfies

    1<=Z=sum_B rho_B/rho_C
       <=sum_{F subset edges(H)} product_{e in F}a_e
       =product_e(1+a_e)<=exp(S).                            (6)

Let M_2=E[v_B v_B^T]. Since v_C=0 and P(C)=1/Z, the elementary centered
moment comparison is Z^{-1}M_2<=Sigma<=M_2. The distinct single-exchange
bases contribute Z^{-1}L_a to M_2. This gives
Sigma>=Z^{-2}L_a>=exp(-2S)L_a.

For the upper bound, Cauchy-Schwarz gives
v_Bv_B^T<=k_B sum_{e in M_B}b_eb_e^T. Drop the denominator Z>=1 and
use injectivity of the selected matchings to dominate the sum by all
edge subsets. For each fixed edge e, its resulting coefficient is at
most

    a_e sum_{F subset edges(H)-e}(1+|F|)product_{f in F}a_f
     =a_e product_{f!=e}(1+a_f)
                  [1+sum_{f!=e}a_f/(1+a_f)]
     <=a_e exp(S)(1+S).

Summing these coefficients proves the upper bound in (5). No
independence assumption between individual exchanges has been used.

### 4. The O(S) error order cannot be improved universally

Return to U_{r,2r}, but now set a=s/r^2 for fixed s>0. Then eta=s/r->0
while S=s. For each fixed k,

    binomial(r,k)^2(s/r^2)^k -> s^k/(k!)^2,

and the left side is bounded by the right side. Dominated convergence,
also with a factor k, gives

    Z_r(s/r^2)->F(s)=sum_{k>=0}s^k/(k!)^2,
    E K -> m(s)=s F'(s)/F(s).

The limiting coordinate comparison is

    Var(X_v)/(L_a)_{vv} -> m(s)/s=F'(s)/F(s)<1.              (7)

Indeed p=E K/r->0, so the left side is E K(1-E K/r)/s.
The strict inequality follows directly from

    F'(s)=sum_{k>=0}s^k/[k!(k+1)!] < sum_{k>=0}s^k/(k!)^2.

As s tends to zero, F(s)=1+s+s^2/4+O(s^3), and therefore

    F'(s)/F(s)=1-s/2+O(s^2).                                (8)

Thus, for arbitrarily small total activity, the worst-case relative
error is at least a constant times S. The order O(S) in the universal
comparison (5) is sharp, although its numerical constants are not
claimed optimal. At fixed nonzero S, even eta->0 does not force relative
accuracy. This is a uniform worst-case statement, not a claim that every
model needs small total activity.

For another way to see what eta omits, let A be the bipartite matrix
A_ij=sqrt(a_ij) on exchange edges and zero elsewhere. In this example
||A||_op^2=r^2a=S, whereas eta=ra. The first quantity detects the dense
exchange multiplicity. No general sufficient condition in ||A||_op^2
is proved in this note.

### 5. Exchange forests have an exact matching representation

Assume now that the fundamental exchange graph H is a forest. It may
have unbounded degree and an arbitrary number of components, and its
activities need not be comparable.

**Lemma 2.** There is a bijection between matchings F of H and bases B
of M, given by

    B=C-(C endpoints of F)+(E-C endpoints of F).              (9)

Under this bijection rho_B/rho_C=product_{e in F}a_e and
1_B-1_C=sum_{e in F}b_e. Thus the weighted basis law is exactly the
monomer-dimer measure on H.

**Proof.** A basis gives a matching by the Hall argument in Section 3.
Two matchings with the same endpoints would have a nonempty symmetric
difference consisting of alternating cycles; a forest has no cycles.
So the matching associated to a basis is unique.

Conversely, take a matching F with removed endpoints S subset C and
added endpoints T subset E-C, |S|=|T|=k. Contract C-S and delete all
nonreference elements outside T. The resulting matroid N has ground
set S union T, reference basis S, and fundamental exchange graph H[S,T].
To prove that T is a basis of N, use induction on k. The case k=0 is
trivial. The graph H[S,T] is a forest containing a perfect matching, so
every vertex of T has positive degree, and its number of edges is less
than 2k. Hence some j in T has degree one, with neighbor i in S. Their
pair must be in F. The fundamental circuit of j relative to S is
{i,j}, so i and j are parallel in N.

Contract i and delete j. Its reference basis is S-i and its fundamental
exchange graph is H[S-i,T-j]: an exchange (S-i)-s+t is a basis after
contracting i exactly when S-s+t is a basis before contraction. The
remaining matching satisfies the induction hypothesis, so T-j is a
basis of this minor. Since i and j are parallel, contracting either
one has the same rank function on the remaining elements. Therefore
T is a basis of N. Undoing the contraction proves (9). The weight and
displacement identities follow by multiplying element ratios and
summing the individual exchanges.

The matching and unique-matching exchange principles are classical.
For an inspected primary article recording the general form, see
Akrami, Liu, Raj, and Vegh, *Matroids are Equitable*, Combinatorica 46,
article 22 (2026), Theorem 2.4, DOI 10.1007/s00493-026-00217-y:
https://link.springer.com/article/10.1007/s00493-026-00217-y .
That theorem attributes the principles to Schrijver's Corollary 39.12a
and Theorem 39.13. The forest proof above is included independently so
the present conclusion does not require importing that result.

### 6. A self-contained covariance comparison for a dilute hard-core law

The following finite lemma is used on the line graph of H. Its coupling
argument is the classical Dobrushin method, not a new general comparison
principle. An inspected primary treatment is Rebeschini and van Handel,
*Comparison Theorems for Gibbs Measures*, especially Corollary 2.6:
https://web.math.princeton.edu/~rvan/dobrushin130819.pdf . We provide all
details needed for the two-sided covariance estimate.

Let G be any finite simple graph on sites 1,...,m, with positive hard-core
activities a_i. Give an independent set I weight product_{i in I}a_i,
and let Y_i=1_{i in I}. Define

    p_i=a_i/(1+a_i),    P=diag(p_i),
    chi=max_i sum_{j adjacent to i}p_j,
    p_max=max_i p_i.

**Lemma 3.** If chi<1, then

    [(1-chi)(1-p_max)-chi/(1-chi)] P
       <= Cov(Y) <= [1+chi/(1-chi)] P.                       (10)

The lower bound is useful when its bracket is positive. Empty graphs
and a single site are allowed, with chi=0.

**Proof of the diagonal bounds.** The conditional occupation probability
at site i is p_i if all its neighbors are empty and zero otherwise. If
mu_i=E Y_i, then

    p_i(1-chi)<=mu_i<=p_i,

by the union bound and mu_j<=p_j. Consequently

    (1-chi)(1-p_max)
       <= Var(Y_i)/p_i <=1.                                 (11)

**Proof of the off-diagonal bounds.** Let A_G be the adjacency matrix,
C=P A_G, and T=P^{1/2} A_G P^{1/2}. Then C=P^{1/2}TP^{-1/2}.
For every real vector x,

    |x^T T x|
       <=sum_{ij edge(G)}[p_j x_i^2+p_i x_j^2]
       <=chi ||x||^2.

Thus ||T||_op<=chi<1. The matrices

    D=(I-C)^{-1}=sum_{k>=0}C^k,
    Q=(I-T)^{-1}=sum_{k>=0}T^k

exist and have nonnegative entries, with
D=P^{1/2}QP^{-1/2}.

Fix a site j. Couple the two Gibbs laws conditioned on Y_j=1 and Y_j=0
using a finite coupled heat-bath chain: at every step select the same
site i!=j in both chains and use the same uniform random number for
its Bernoulli update. Each marginal chain has the required conditioned
Gibbs law as its unique stationary law. A stationary coupling exists
because the state space is finite. Let delta_i be its disagreement
probability and put delta_j=1. At stationarity, for i!=j,

    delta_i<=p_i sum_{k adjacent to i}delta_k,                (12)

because the two conditional update probabilities can differ only if
at least one neighboring occupation differs, and their difference is
at most p_i. Including the inequality delta_j<=1+(C delta)_j gives
delta<=C delta+e_j. Iteration, using C^k->0, yields delta<=D e_j.

Therefore, for i!=j,

    |Cov(Y_i,Y_j)|
       =mu_j(1-mu_j)|E(Y_i|Y_j=1)-E(Y_i|Y_j=0)|
       <=p_j D_ij.

After division by sqrt(p_i p_j), this is at most Q_ij. The off-diagonal
entries of Q equal those of Q-I, and Q-I has nonnegative entries. If O
is the off-diagonal part of P^{-1/2}Cov(Y)P^{-1/2}, then for every x,

    |x^T O x|<=|x|^T(Q-I)|x|
       <=[chi/(1-chi)]||x||^2.                              (13)

The last inequality follows from the convergent series for Q-I and
||T||_op<=chi. Combining (11) and (13) proves (10). This proof controls
the full covariance quadratic form, rather than only its diagonal or
individual correlations.

### 7. The dimension-uniform local theorem for exchange forests

**Theorem 4.** If H is a forest and eta<=1/8, then

    (1-7 eta)L_a <= Sigma <= (1+3 eta)L_a.                    (14)

The constants do not depend on dimension, rank, degree, total activity
S, or the positive spectral gap of H. In particular the comparison
allows S to diverge and every eigenvalue of L_a to tend to zero at a
different rate.

**Proof.** By Lemma Q2 the basis distribution is the matching law on H.
That is the hard-core law on the line graph G of H: sites are the edges
e of H, and two sites conflict when their edges share an endpoint. Use
p_e=a_e/(1+a_e). For e=uv,

    sum_{f adjacent to e in G}p_f
       <=sum_{f incident to u}a_f+sum_{f incident to v}a_f
       <=2 eta.

Also p_max<=eta and max_e a_e<=eta. Lemma Q3 therefore gives

    Cov(Y) >= [1-3 eta-2 eta/(1-2 eta)] diag(p_e),
    Cov(Y) <= [1/(1-2 eta)] diag(p_e).

For eta<=1/8 the lower bracket is positive. Since
diag(p_e)>=diag(a_e)/(1+eta), the lower bound is at least

    [1-(17/3)eta]/(1+eta) diag(a_e)
       >=(1-7 eta)diag(a_e).

For the upper bound, diag(p_e)<=diag(a_e) and
(1-2 eta)^{-1}<=1+(8/3)eta<=1+3 eta. Let U be the incidence matrix
whose columns are b_e. The exact identity X=1_C+U Y gives
Sigma=U Cov(Y)U^T, while L_a=U diag(a_e)U^T. Congruence proves (14).
If H has no edges, both covariance matrices are zero and the statement
is immediate.

**Corollary Q5 (all normalized forest modes).** Remove deterministic
coordinates and put D_a=diag(L_a), R_a=D_a^{-1/2}L_aD_a^{-1/2}.
If eta<=1/8, every ordered positive eigenvalue of
R=diag(Sigma)^{-1/2}Sigma diag(Sigma)^{-1/2} satisfies

    [(1-7eta)/(1+3eta)] lambda_k(R_a)
        <=lambda_k(R)<= [(1+3eta)/(1-7eta)] lambda_k(R_a).   (15)

Indeed (14) also compares the diagonal matrices with the same positive
factors. Applying generalized Rayleigh min-max to the pairs
(Sigma,diag(Sigma)) and (L_a,D_a) gives (15). This is an eigenvalue
comparison; the two normalized matrices need not have the same
Euclidean null vector, so a direct untransported Loewner comparison
between them is not asserted. No lower bound on an individual variance
or on a positive graph eigenvalue is required.

#### A connected family with diverging total activity

Use the graphic construction with hub o, spokes c_i=o i, path edges
j_i=i(i+1) for i< r, and a second terminal spoke j_r parallel to c_r.
For C={c_1,...,c_r}, the fundamental exchange graph is the path

    c_1,j_1,c_2,j_2,...,c_r,j_r.

Set all q_i=1, w(c_i)=0, and w(j_i)=-1. Every fundamental activity is
a=epsilon, C is the unique optimum, and eta<=2a. Take a=r^{-1/2}.
Then eta->0 while S=(2r-1)a->infinity, and Theorem Q4 applies for all
sufficiently large r. The conditional-probability estimate in Lemma Q3
also gives

    E|B-C|=sum_e E Y_e
       >=[(1-4a)/(1+a)] S -> infinity.

Thus (14) gives a genuine dimension-uniform relative approximation in a
connected family with an unbounded number of defects. It does not rely
on concentration of all mass at the single reference basis. The same
proof handles arbitrary inhomogeneous activities on any exchange
forest, including the earlier constructions with multiple spectral
scales.

### 8. Bounded comparison with primary monomer-dimer work

Zongchen Chen, Kuikui Liu, and Eric Vigoda, *Optimal Mixing of Glauber
Dynamics: Entropy Factorization via High-Dimensional Expansion*, SIAM
Journal on Computing, DOI 10.1137/21M1443340, Section 6, already prove
conditional monomer-dimer spectral-independence bounds. In particular
their Theorem 6.1 gives the bound min{2 lambda Delta,
O(sqrt(lambda Delta))} for uniform fugacity lambda and maximum degree
Delta; Theorems 6.3-6.4 control total absolute influence. Their proof
also explicitly uses the equivalence with the hard-core model on a line
graph. The full publisher text, including these statements, was read:
https://epubs.siam.org/doi/10.1137/21M1443340 .

Xiaoyu Chen, Xiongxin Yang, Yitong Yin, and Xinyuan Zhang,
*Spectral Independence Beyond Total Influence on Trees and Related
Graphs*, arXiv:2404.04668, develops an approximate-inverse method. Its
Theorem 2 gives a degree-independent spectral-independence bound on
trees for fixed uniform fugacity, and Theorem 3 extends the analysis
to sufficiently large girth. Its influence convention includes the
diagonal, unlike the zero-diagonal influence convention in the preceding
paper. The original preprint was read:
https://arxiv.org/pdf/2404.04668 .

Thus a local monomer-dimer influence bound, the Dobrushin mechanism,
the line-graph equivalence, and the general exchange matching principles
are established ingredients. The result assembled here is the exact
basis-to-matching identification for exchange forests and its explicit
weighted, two-sided consequence for the original matroid covariance,
together with the full-class obstruction and total-activity comparison.
No global novelty claim is made for these consequences without a
separate complete priority analysis. The stronger monomer-dimer results
outside the small-activity regime are not improved by Theorem 4.

### 9. Scope of the completed result

The arbitrary-matroid local conjecture has been disproved exactly, so
it must not be inserted as an assumption-free theorem. Arbitrary atom
coefficients play no role in that counterexample: all element weights
have the required product form and all q_i equal one.

For the full matroid class, (5) is a proved sufficient finite-strength
comparison, and (7)-(8) show its error order is sharp in the uniform
worst case. For the exchange-forest class, (14) proves the stronger
local result with no total-activity restriction. Its mechanism is the
absence of matching multiplicity, followed by a standard dilute
hard-core coupling estimate. A graph with cycles can have several
matchings producing the same pair of removed and added element sets;
the uniform-matroid example shows that treating those matchings as
distinct probabilistic states can change the information scale.

All proofs here are analytic and finite. No random search, asymptotic
numerical fit, or unverified test result is used. The full-class local
upper-bound question and any general sufficient condition using a
spectral activity matrix remain outside the results proved here.


## Part VIII. Every normalized mode of growing graphic hub models

### 1. Scope, notation, and the additional local scale

Use the connected bipartite hub construction of Theorem U1 in Part III. The bipartite graph is G=(A,B,E_G). Its matroid ground set E_* consists of two parallel a-spokes for each a in A and the b-group consisting of one anchor and all graph edges ab for each b in B. The weights are t exp(theta_a) on each a-spoke and q_bγ exp(theta_b) on a b-group element, with γ=0 the anchor. All listed q are strictly positive. Put Q_b=sum_γ q_bγ and p_bγ=q_bγ/Q_b. The limiting face law chooses one element independently from each group; its probabilities are p_ai=1/2 on each a-pair and p_bγ on each b-group.

Write c=|A|+|B| for the number of groups and m=|E_*| for the number of matroid elements. Let X_i be the indicator that element i occurs in the weighted random spanning tree. The objects studied here are the **entire** edge covariance and its normalization,

    C_t=Cov(X),       D_t=diag(Var(X_i)),
    R_t=D_t^(-1/2) C_t D_t^(-1/2).                           (F1)

Let C_0 be the block-diagonal face covariance, each group block being diag(p)-pp^T. Let D_0=diag(p_i(1-p_i)) and R_0=D_0^(-1/2)C_0D_0^(-1/2). Every p_i is strictly between zero and one, so D_0 is positive. No positive lower bound on individual p_i is assumed.

In addition to U1's quantities

    lambda_ab=g_ab exp(theta_b-theta_a),
    g_ab=q_ba(Q_b-q_ba)/(2Q_b),
    eta=max_a sum_b lambda_ab/t,
    kappa=exp((max_A theta_a-min_A theta_a)/2),

define the second local scale

    tau=max_(ab in E_G) Q_b exp(theta_b-theta_a)/(2t).        (F2)

The scale eta controls aggregate A-side defect activity. The scale tau controls changes inside each B-side categorical group, including elements whose limiting probabilities can be arbitrarily small. For the prescribed-conductance realization in Section 7, both are controlled by the maximum weighted degrees of the two sides of G divided by t.

The exact component Fisher matrix is J_t=Cov(z), where z_g=sum_(i in g)X_i-1. Define the face variance masses and a normalized lifting matrix

    s_g=sum_(i in g)p_i(1-p_i),       S_mass=diag(s_g),
    V_ig=1_(i in g) sqrt(p_i(1-p_i))/sqrt(s_g).              (F3)

Then V^TV=I_c and range(V)=ker(R_0). The fixed face gauge in element coordinates is H_0=ker(V^T). The remaining component gauge is orthogonality to S_mass^(1/2)1. Thus the lifted slow matrix has its one redundant direction equal to D_0^(1/2)1, not to the unweighted element vector 1.

Set

    Q_t=S_mass^(-1/2) J_t S_mass^(-1/2),
    Q_*=S_mass^(-1/2) L(theta) S_mass^(-1/2)/t,
    R_*=R_0+V Q_* V^T,                                    (F4)

where L(theta)=sum_ab lambda_ab(e_b-e_a)(e_b-e_a)^T. The reference R_* has explicit face-fast blocks and the explicit slow network, and exactly one zero mode.

### 2. Exact transfer-current projection and its block decomposition

The proof uses the weighted spanning-tree determinantal identity, whose short derivation is included. If H is a reduced incidence representation and W is the diagonal matrix of edge weights, the tree partition is det(HWH^T). Differentiating its log with respect to log edge weights gives

    K=W^(1/2)H^T(HWH^T)^(-1)HW^(1/2),
    E X_i=K_ii,
    Cov(X_i,X_j)=-K_ij^2                    (i!=j).          (F5)

The matrix K is an orthogonal projection. Therefore sum_j K_ij^2=K_ii, and

    C_t=sum_(i< j) K_ij^2(e_i-e_j)(e_i-e_j)^T.              (F6)

This also recovers each diagonal K_ii(1-K_ii). These identities are classical tools, not claimed as new results.

Let u_a be the unit vector that equals 1/sqrt(2) on the two a-spokes and zero elsewhere. Let v_b be the vector that equals sqrt(p_bγ) on b's group and zero elsewhere. Let U be the matrix with rows u_a^T, and let P_B=sum_b v_bv_b^T. The u_a and v_b are mutually orthonormal.

For each b-group define the |A|-by-|group b| matrix Z_b by

    (Z_b)_(a,γ)
       =sqrt(r_ba) sqrt(p_bγ)[1_(γ=a)-p_ba],
    r_ba=Q_b exp(theta_b-theta_a)/(2t),                     (F7)

on incident a, and zero otherwise. On a-spoke columns set Z=0, and concatenate the Z_b on B-group columns. Then Z_bv_b=0, UZ^T=0, and

    ZZ^T=M,
    M=sum_b [exp(theta_b)/(2t)]D_A^(-1/2)
          [diag(w_b)-w_bw_b^T/Q_b]D_A^(-1/2),              (F8)

the matrix in the exact normalizer Rcal_t=det(I+M). Indeed the inner products of the bracketed categorical contrasts in (F7) are diag(p_ba)-p_bA p_bA^T.

To see the row-space statement directly, use the original real representation with two columns e_a, anchor f_b, and columns f_b+e_a, and multiply columns by the square roots of their tree weights. Orthogonalize its B rows to obtain the v_b. Subtract those B-row projections from each A row and divide that row by sqrt(2t exp(theta_a)). The residual row is exactly u_a^T plus the row Z_a. These operations preserve the row space. Consequently, with T=(I+M)^(-1),

    K=P_B+(U+Z)^T T(U+Z).                                 (F9)

In particular the a-group block is T_aa u_au_a^T. The b-group block is

    K_bb=v_bv_b^T+E_b,       E_b=Z_b^T T Z_b>=0,
    E_bv_b=0.                                             (F10)

All inequalities in this note are uniform in the number and size of the groups.

### 3. Uniform control of inside-group and cross-group covariance

Split the Laplacian in (F6) as C_t=W_t+H_t. The matrix W_t contains exactly the pairs i,j in the same face group; H_t contains the pairs in different groups. Both are positive semidefinite Laplacians. Thus W_t annihilates every vector constant on each group.

Define

    gamma=max(eta,2tau),
    a=(1-gamma)^2,       b=(1+2tau)^2,
    h=4max(eta,tau),     delta_D=max(eta^2,2tau).           (F11)

For the following bounds assume gamma<1.

**Lemma F1 (uniform decomposition).**

    a C_0 <= W_t <= b C_0,
    0 <= Hbar:=D_0^(-1/2)H_tD_0^(-1/2) <= h I_m,
    (1-delta_D)D_0 <= D_t <= (1+delta_D)D_0.               (F12)

The diagonal lower bound is useful when delta_D<1.

**Proof.** Since M_aa<=eta and 0<=I-T<=M, we have 1-eta<=T_aa<=1. Within an a-group, the squared transfer-current weights are T_aa^2 times the face weights p_i p_j. Hence its internal Laplacian is between (1-eta)^2 and 1 times its face covariance.

For any element i of a b-group, (F7) gives

    ||Z_b e_i||^2=p_i sum_(a in N(b)) r_ba(1_(i=a)-p_ba)^2
                  <=2tau p_i(1-p_i).                      (F13)

For the anchor this follows from sum_a p_ba^2<=(1-p_b0)^2<=1-p_b0. For an edge element i, the sum of squares is at most (1-p_i)^2+(sum_(a!=i)p_ba)^2<=2(1-p_i)^2<=2(1-p_i). Thus the bound does not divide by p_i or by 1-p_i.

Because 0< T<=I, (E_b)_ii<=2tau p_i(1-p_i). Positive-semidefinite Cauchy-Schwarz gives

    |(E_b)_ij|<=2tau sqrt(p_i p_j) sqrt((1-p_i)(1-p_j))
               <=2tau sqrt(p_i p_j).                      (F14)

Combining (F10) and (F14), every distinct within-b-group squared kernel entry is between (1-2tau)^2 p_i p_j and (1+2tau)^2 p_i p_j. Summing the corresponding nonnegative edge-Laplacian terms proves the first bound in (F12).

For any element i, let d_i^cross=sum_(j outside its group)K_ij^2. The projection identity in (F5) makes this exactly K_ii-(K_gg^2)_ii. On an a-group, this is p_i T_aa(1-T_aa), with p_i=1/2, so

    d_i^cross/[p_i(1-p_i)]<=2eta.                          (F15)

On a b-group, (v_bv_b^T)E_b=E_b(v_bv_b^T)=0, so

    d_i^cross=(E_b-E_b^2)_ii<=(E_b)_ii
               <=2tau p_i(1-p_i).                        (F16)

The degree is nonnegative by its defining sum; no sign assertion about arbitrary entries of E_b-E_b^2 is needed. For a weighted Laplacian H with diagonal degrees d_i and any positive diagonal D, the inequality (x_i-x_j)^2<=2x_i^2+2x_j^2 gives D^(-1/2)HD^(-1/2)<=2 max_i(d_i/D_ii) I. Equations (F15)--(F16) therefore prove the Hbar bound.

Finally, on an a-spoke the exact marginal is p_i'=T_aa/2, so

    p_i'(1-p_i')/[p_i(1-p_i)]=1-(1-T_aa)^2
                              in [1-eta^2,1].             (F17)

On a b-group p_i'=p_i+u_i with 0<=u_i=(E_b)_ii<=2tau p_i(1-p_i). Since K is a projection, p_i'<=1. Consequently |1-2p_i-u_i|<=1, and

    |p_i'(1-p_i')-p_i(1-p_i)|
       =u_i |1-2p_i-u_i|<=u_i<=2tau p_i(1-p_i).            (F18)

This proves the last bound. QED.

For later use, every nonzero eigenvalue of R_0 is between 1 and 2. A categorical block equals diag(1/(1-p_i))-vv^T with v_i=sqrt(p_i/(1-p_i)); the rank-one interlacing inequality bounds all eigenvalues except its single zero below by 1. Its upper bound 2 follows from the normalized-Laplacian inequality just used. Thus R_0 has precisely c zero eigenvalues and all m-c fast eigenvalues in [1,2].

### 4. Full covariance comparison with the moving normalization handled correctly

Let

    Rbar_t=D_0^(-1/2)C_tD_0^(-1/2),
    epsilon=2(1+kappa)eta.

Assume gamma<1, epsilon<1, and h< a. Set

    ell=a-sqrt(a h)>0,
    u=b+h+sqrt(h(b+h)).                                   (F19)

**Theorem F2 (all modes, quadratic-form comparison).**

    ell(1-epsilon) R_* <= Rbar_t <= u R_*.                 (F20)

Equivalently, if A_t=D_t^(-1/2)D_0^(1/2), then the actual normalized edge covariance obeys

    ell(1-epsilon) A_t R_* A_t <= R_t <= u A_t R_* A_t.     (F21)

This is a multiplicative comparison of the full covariance, including all fast and slow modes. Its relative error tends to zero at order at most sqrt(max(eta,tau)) plus epsilon. It makes no graph-gap or minimum-coordinate-probability assumption.

**Proof.** Decompose an arbitrary vector as x+Vy with x in H_0=ker(V^T). Let F=x^TR_0x and E=y^TQ_ty. We have F>=||x||^2. As W_t kills group constants,

    V^TRbar_tV=V^THbar V=Q_t.                             (F22)

This identity also follows directly because the group sums of X are z+1. By Hbar>=0 and ||Hbar||<=h,

    |x^T Hbar V y|<=sqrt(x^THbar x) sqrt(y^TQ_ty)
                    <=sqrt(hFE).                         (F23)

The within-group bounds give

    aF+E-2sqrt(hFE)
       <=(x+Vy)^TRbar_t(x+Vy)
       <=(b+h)F+E+2sqrt(hFE).                             (F24)

The lower side is at least (1-sqrt(h/a))(aF+E)>=ell(F+E). The upper side is at most (1+sqrt(h/(b+h)))((b+h)F+E)<=u(F+E). Theorem U1 in Part III gives (1-epsilon)Q_*<=Q_t<=Q_*. Insert this into F+E to obtain (F20). Congruence by A_t gives (F21). QED.

**Normalization warning.** R_t has zero vector D_t^(1/2)1, while R_* has zero vector D_0^(1/2)1. These vectors usually differ. A positive multiplicative Loewner comparison R_t approximately R_* in the same untransported coordinates is therefore false in general. Formula (F21) explicitly transports the reference and has the correct common kernel, since A_t^(-1)D_0^(1/2)1=D_t^(1/2)1. The common positive subspace in (F20) is (D_0^(1/2)1)-perp; (F21) is a full-space congruence statement and need not falsely identify this with the Euclidean orthogonal complement after transport.

### 5. Sharper relative control of every slow eigenvalue

Although the entire block-diagonal reference has an O(sqrt(h)) cross-term error, each slow eigenvalue has an O(h) relative error. Define the eigenvalues of Q_* in increasing order as

    0=nu_1< nu_2<=...<=nu_c.

Assume gamma<1, epsilon<1, delta_D<1, and a>2h. Put

    s=1-h/(a-h)=(a-2h)/(a-h)>0.                           (F25)

**Lemma F0 (relative Schur reduction).** Let a real symmetric block matrix P=[[A,B],[B^T,Q]] have a k-by-k block Q. Suppose A>=aI, 0<=Q<=hI, B^TB<=hQ, and a>2h. Then, with eigenvalues in increasing order,

    [(a-2h)/(a-h)] lambda_j(Q)<=lambda_j(P)<=lambda_j(Q)
                                      for 1<=j<=k,
    lambda_(k+1)(P)>=a.                                   (S)

In particular P is positive semidefinite. The conclusion treats zero modes, tied eigenvalues, and arbitrarily small positive eigenvalues without dividing by a small eigenvalue of Q.

**Proof of Lemma F0.** Its Schur complement at zero obeys Q-B^TA^(-1)B>=(1-h/a)Q>=0, so P>=0. The upper bound for its first k eigenvalues follows by restricting the min-max principle to vectors (0,y). Let s=(a-2h)/(a-h), fix j, and put mu=s lambda_j(Q)<=h< a. Then

    Q-mu I-B^T(A-mu I)^(-1)B
      >=[1-h/(a-mu)]Q-mu I>=sQ-mu I.

The last matrix has at most j-1 strictly negative eigenvalues. Block elimination is an invertible congruence, and its other block A-mu I is positive. Sylvester's inertia law implies that P-mu I has at most j-1 negative eigenvalues. Thus lambda_j(P)>=mu. Finally principal-submatrix interlacing gives lambda_(k+1)(P)>=lambda_1(A)>=a. QED.

This is a reusable elementary matrix estimate, not a claim that Schur reduction or block perturbation is new. The hub-specific step is establishing B^TB<=hQ with a size-independent h in the graph-energy metric; a small absolute bound on B alone would not suffice.

**Theorem F3 (all slow normalized modes).** In increasing eigenvalue order,

    s(1-epsilon)/(1+delta_D) * nu_j
       <=lambda_j(R_t)<=nu_j/(1-delta_D),   1<=j<=c,        (F26)

and

    lambda_(c+1)(R_t)>=a/(1+delta_D),
    lambda_c(R_t)<=h/(1-delta_D).                          (F27)

When the last two displayed bounds are separated, there are exactly c-1 positive slow eigenvalues. The formulas do not depend on their smallest size or their separation from one another; multiplicities are allowed.

**Proof.** In the orthogonal splitting H_0 plus range(V), Rbar_t has block matrix

    [ A   B ]
    [ B^T Q_t ],

where A>=aI, Q_t<=hI, and B=P_(H_0)Hbar V. Since Hbar^2<=hHbar,

    B^TB<=V^THbar^2V<=hQ_t.                              (F28)

The min-max principle applied to range(V) yields lambda_j(Rbar_t)<=lambda_j(Q_t) for j<=c. For the lower bound let mu=s lambda_j(Q_t). Then mu<=h< a. By Schur complementation and (F28),

    Q_t-mu I-B^T(A-mu I)^(-1)B
       >=[1-h/(a-mu)]Q_t-mu I
       >=sQ_t-mu I.                                     (F29)

The right side has at most j-1 strictly negative eigenvalues. The fast block A-mu I is positive, so inertia under block elimination shows that Rbar_t-mu I has at most j-1 negative eigenvalues. Thus lambda_j(Rbar_t)>=mu. This proves

    s lambda_j(Q_t)<=lambda_j(Rbar_t)<=lambda_j(Q_t).

The U1 comparison gives (1-epsilon)nu_j<=lambda_j(Q_t)<=nu_j. Since Rbar_t>=D_0^(-1/2)W_tD_0^(-1/2)>=aR_0, its (c+1)st eigenvalue is at least a. The upper bound for the cth eigenvalue follows from Q_t<=hI.

Finally, (F12) compares the generalized eigenvalues of (C_t,D_t) and (C_t,D_0):

    lambda_j(Rbar_t)/(1+delta_D)
       <=lambda_j(R_t)<=lambda_j(Rbar_t)/(1-delta_D).      (F30)

This follows directly from the Rayleigh quotient min-max principle and does not require the two normalized matrices to have the same Euclidean kernel. Combining gives (F26)--(F27). QED.

### 6. Why the second local scale is needed without a marginal lower bound

The condition eta tending to zero alone does not suffice for a uniform theorem on the full normalized edge covariance. Consider one a, one b, and a single ab edge. At theta=0 fix tau=r>0, choose t=1, Q_b=2r, and let p_b,edge=p tend to zero, with p_b0=1-p. Then

    eta=r p(1-p)->0.

The component Fisher bound U1 becomes arbitrarily accurate. But from (F9), with T=1/(1+eta), the two B-group marginals satisfy

    p'_edge=p+eta(1-p)/(1+eta)=(1+r)p+O(p^2),
    p'_anchor=1-p+eta p/(1+eta)=1-p+O(p^2).

Their off-diagonal kernel square is p+O(p^2). Their normalized correlation therefore tends to -1/sqrt(1+r). All normalized cross-correlations with the A pair tend to zero, and the A-pair block tends to [[1,-1],[-1,1]]. Consequently the full normalized covariance has limiting eigenvalues

    0,   1-1/sqrt(1+r),   1+1/sqrt(1+r),   2.              (F31)

Meanwhile s_A=1/2, s_B=2p(1-p), and Q_* has its one positive eigenvalue

    eta(2+1/[2p(1-p)]) -> r/2.                            (F32)

For r=1, the smallest positive actual eigenvalue tends to 1-1/sqrt(2), while the predicted leading normalized network eigenvalue tends to 1/2. Their ratio tends to 2-sqrt(2), strictly below one, even though eta tends to zero. Thus the extra control of within-group changes is substantive. This is an obstruction to eta-only normalized-spectrum extrapolation, not a contradiction of U1, whose unnormalized component Fisher conclusion remains correct.

### 7. Both local scales controlled by natural weighted degrees

The original inverse-realization construction may be chosen uniformly in graph size. Given arbitrary positive g_ab, put

    G_b=sum_(a~b)g_ab,       Q_b=8G_b,
    p_ba=[1-sqrt(1-g_ab/G_b)]/2,
    p_b0=1-sum_(a~b)p_ba,
    q_bγ=Q_b p_bγ.                                        (F33)

These are strictly positive weights. To verify the endpoint Q_b=8G_b (the original proof used a strict larger value), put x=g_ab/G_b in (0,1]. Then x/4<=p_ba<=x/2, since

    p_ba=x/[2(1+sqrt(1-x))].

Thus 1/4<=sum_a p_ba<=1/2 and 1/2<=p_b0<=3/4. In particular the anchor is strictly positive even when b is a leaf. Also p_ba(1-p_ba)=g_ab/(4G_b)=2g_ab/Q_b, so the realized conductance is exactly q_ba(Q_b-q_ba)/(2Q_b)=g_ab. The masses obey s_A=1/2 and s_b>=2p_b0(1-p_b0)>=3/8, although individual edge probabilities can approach zero arbitrarily fast. Algebraic rather than rational q are permitted, as in the original realization theorem.

Let

    D=max{max_a sum_b g_ab, max_b sum_a g_ab}.

If |theta_v|<=K and Delta=exp(2K)D/t, then

    eta<=Delta,        tau<=4Delta,        kappa<=exp K,
    gamma<=8Delta,     h<=16Delta,
    delta_D<=8Delta (when Delta<=1),
    epsilon<=2(1+exp K)Delta.                              (F34)

For example assume

    Delta<=min{1/128, 1/[4(1+exp K)]}.                     (F35)

Then all conditions of Theorems F2--F3 hold, and the fast and slow bands are separated. Substituting (F34) into (F26) yields the explicit convenient bounds

    {1-[2(1+exp K)+32]Delta}nu_j
       <=lambda_j(R_t)<=(1+9Delta)nu_j,       1<=j<=c,
    lambda_(c+1)(R_t)>=1-24Delta,
    lambda_c(R_t)<=18Delta.                               (F36)

Here is a check of the rounded constants. We have a>=(1-8Delta)^2>=1-16Delta, hence a-h>=1-32Delta>=3/4 and s>=1-(64/3)Delta. Further (1+delta_D)^(-1)>=1-8Delta; multiplying the three positive lower factors in (F26) gives loss at most [2(1+exp K)+88/3]Delta, bounded by the stated coefficient. Since delta_D<=1/16, (1-delta_D)^(-1)<=1+(128/15)Delta<=1+9Delta. The fast lower factor is at least (1-16Delta)(1-8Delta)>=1-24Delta. Finally h/(1-delta_D)<= (256/15)Delta<=18Delta.

Thus for arbitrary growing connected bipartite graphs with bounded two-sided maximum weighted degree, and bounded component fields, **all c-1 positive slow eigenvalues have a relative O(1/t) approximation**, while all remaining positive eigenvalues remain uniformly separated from zero. There is no restriction relating t to graph size, total number of defects, or reciprocal graph spectral gap. Tiny individual edge probabilities are allowed. The constants are explicit and apply at finite t, rather than being fixed-graph asymptotic constants.

**Proposition F4 (one-sided degree control is insufficient in the canonical realization).** Take one B vertex joined to n A leaves, set every prescribed conductance to one, use exactly (F33), set theta=0, and take t=sqrt(n). Then D_A=1, D_B=n, and eta=1/sqrt(n) tends to zero. Nevertheless the largest positive leading normalized-network eigenvalue satisfies

    nu_c>= (Q_*)_BB=n/(s_B t)>=sqrt(n),
    lambda_c(R_t)/nu_c<=2/sqrt(n)->0.                      (F37)

Indeed s_B<=1 for a categorical face group, so the first inequality is the diagonal Rayleigh bound. Formula (F6) makes C_t a nonnegative weighted Laplacian with its degree matrix equal to D_t; its normalized Laplacian R_t has every eigenvalue at most 2. This proves the second inequality. The component masses remain bounded below by 3/8 from (F33), so this obstruction does not require degeneration of a component variance mass. Individual probabilities are allowed to become small as the star grows, as they are throughout the uniform theorem. Thus controlling only the A-side defect activity cannot yield a relative approximation of all normalized modes, even for canonical unit-conductance realizations; the B-side local degree condition prevents an actual failure rather than merely simplifying the proof.

### 8. Relation to the previous proofs and limits

Part V identifies fixed-model slow coefficients and gives the exact determinant normalizer; it does not bound the whole normalized covariance uniformly in graph size. U1 controls only the component compression J_t. That compression alone is insufficient, as Section 6 demonstrates. The new argument uses the exact row-space decomposition (F9), separates the squared-kernel covariance into strong within-group and weak cross-group Laplacians, controls the moving variance normalization relatively even at vanishing coordinate probabilities, and then treats every small eigenvalue through a relative Schur bound.

The classical ingredients are the matrix-tree and transfer-current identities, positive-semidefinite Cauchy-Schwarz, min-max principles, and Schur inertia. The asserted contribution is their quantitative combination for the full graphic-hub boundary problem, with two-sided local degree control and no global face-dominance or spectral-gap condition.

This is not a theorem for arbitrary matroids. It does not assert a same-coordinate Loewner comparison between matrices with different normalization kernels. It does not complete growing-dimensional asymptotic normality or universal statistical experiment equivalence. The full covariance reference is (F21); the all-mode eigenvalue statement is (F26), with the explicit prescribed-conductance version (F36).


## Further source comparisons for the quantitative extensions

[N14] Z. Chen, K. Liu, and E. Vigoda. Optimal Mixing of Glauber Dynamics: Entropy Factorization via High-Dimensional Expansion. *SIAM Journal on Computing*, DOI [10.1137/21M1443340](https://doi.org/10.1137/21M1443340), published online 20 October 2023; the current publisher issue record is volume 55(4), STOC21-104–STOC21-153 (2026). The publisher's full text, Section 6, Theorems 6.1 and 6.4, and Proposition 6.6 were inspected. They provide monomer-dimer influence bounds and a graph-to-tree reduction, including a bound controlled by activity times maximum degree. These are direct prior for the correlation mechanism used in Part VII. The weighted elementary coupling argument there is included for its precise constants and two-sided covariance form, not as a claim to have originated spectral independence.

[N15] X. Chen, X. Yang, Y. Yin, and X. Zhang (2025). Spectral Independence Beyond Total Influence on Trees and Related Graphs. Proceedings of SODA 2025, 5388–5417. [DOI](https://doi.org/10.1137/1.9781611978322.183). The [2024 author preprint](https://arxiv.org/abs/2404.04668) and its original theorem numbering remain the text used for the comparisons in Part VII. The formal publisher record and abstract were verified separately. Its approximate-inverse approach yields bounds for monomer-dimer and hard-core models beyond bounded total influence. The present small-activity forest consequence does not claim to improve that regime.

[N16] A. Gambin, P. Krzyżanowski, and P. Pokarowski (2008). Aggregation Algorithms for Perturbed Markov Chains with Applications to Networks Modeling. *SIAM Journal on Scientific Computing* 31(1), 45–73. [DOI](https://doi.org/10.1137/050624716). The primary abstract and metadata were inspected; the full article was not accessible in this comparison. It describes directed-forest expansions and efficient combinatorial aggregation for power-perturbed Markov chains. Multiscale aggregation and fast/slow decomposition are therefore existing themes. Part VIII's claim concerns the explicit transfer-current covariance, its moving variance normalization and the stated finite-strength relative bounds, not the invention of aggregation or Schur complementation.

The transfer-current identity already cited in Part V remains the probabilistic input for Part VIII. The short row-space calculation and relative Schur lemma are proved in full. The latter is an elementary reusable matrix estimate; the paper does not claim a new general Schur-complement method. The comparisons above delimit the mathematical claim but do not constitute exhaustive novelty certification.


---

# Exact structure, resummation, and limitations

The following chapters do not assert the unresolved all-matroid spectral-activity covariance conjecture or an unrestricted covariance upper bound. The central-pair graph theorem is a positive-real resummation result. The negative-zero theorem limits analytic expansions about a reference basis; it is not a positive covariance counterexample.


---

# Chapter S. Alternating components, endpoint expansions, and spectral-cycle obstructions

## 1. Scope and conclusions

No representation assumption is used in Sections 2–5 of this chapter.

The following statements are proved here.

1. For an arbitrary finite matroid, the feasibility of a balanced defect with a
   perfect matching factors exactly over the strongly connected components
   obtained by contracting that matching.
2. The number of perfect matchings factors over the same components. Their
   endpoint partition is independent of the selected matching. This is the
   classical matched, balanced case of the Dulmage–Mendelsohn decomposition.
3. In particular, a uniquely matched defect is always a legal basis exchange.
   This implication is the classical unique-matching lemma.
4. There are two exact block expansions: a positive expansion with an acyclic
   quotient condition, and a signed hard-core expansion whose incompatibility is
   only endpoint intersection. The nontrivial signed coefficients vanish outside
   DM-irreducible endpoint sets.
5. With product element weights and \(\delta=\|W\|_{\rm op}^2\), all simple
   cycles of length \(2\ell\) satisfy the dimension-independent quadratic-form
   majorant

   \[
   \sum_{Q:\,|Q|=2\ell}z_Qv_Qv_Q^{\mathsf T}
   \preceq \frac\ell2\delta^{\ell-1}L_a,\qquad \ell\ge2.
   \tag{1.1}
   \]

6. A binary star family shows two limitations. A nonzero signed irreducible
   coefficient need not be supported by a simple cycle using all its endpoints.
   More decisively, the sum of the absolute signed block activities incident to
   one vertex can grow without bound while \(\delta\) stays arbitrarily small.
   Thus the exact signed expansion cannot simply be combined with a bare
   \(\delta\)-only absolute polymer majorant.

The last point is an obstruction to that proof route, **not** a counterexample
to the proposed relative covariance estimate. A resummation or another way of
retaining cancellation is still needed.

## 2. Definitions and the classical matching decomposition

Let \(M\) be a finite matroid on \(E\), let \(C\) be a basis, and put
\(J=E\setminus C\). Its fundamental exchange graph \(H\) has sides \(C,J\)
and edge \(ij\) exactly when \(C-i+j\) is a basis.

For \(I\subseteq C\), \(T\subseteq J\), \(|I|=|T|=k\), write

\[
 f(I,T)=\mathbf1_{\{C-I+T\text{ is a basis}\}},\qquad
 m(I,T)=\#\operatorname{PM}(H[I,T]).
 \tag{2.1}
\]

The empty defect has \(f=m=1\). A nonempty endpoint set
\(U=I\sqcup T\) is called balanced when \(|I|=|T|\); we also write
\(f(U),m(U)\).

Suppose \(F=\{i_pj_p:p\in[k]\}\) is a perfect matching. The directed graph
\(D_F\) has vertex set \([k]\) and arc \(p\to q\), for \(p\ne q\),
exactly when \(i_pj_q\in H\). Thus its loops from the matching are omitted.
For an SCC \(S\), put

\[
 I_S=\{i_p:p\in S\},\quad T_S=\{j_p:p\in S\},\quad U_S=I_S\sqcup T_S.
\]

### Proposition 2.1. Matching factorization and canonical endpoint blocks

For every perfect matching \(F\),

\[
 \operatorname{PM}(H[I,T])
 \longleftrightarrow
 \prod_{S\in\operatorname{SCC}(D_F)}\operatorname{PM}(H[I_S,T_S]),
 \qquad
 m(I,T)=\prod_Sm(I_S,T_S).
 \tag{2.2}
\]

Moreover an edge belongs to at least one perfect matching if and only if both
its endpoints lie in one of the same sets \(U_S\). The sets \(U_S\) are
therefore independent of \(F\).

**Proof.** An arbitrary perfect matching has the form
\(G=\{i_pj_{\sigma(p)}:p\in[k]\}\) for a permutation \(\sigma\).
Every nonconstant permutation cycle is a directed cycle of \(D_F\). Hence
\(p\) and \(\sigma(p)\) lie in the same SCC, and \(G\) has no edges
between different SCC endpoint sets. Its restrictions are perfect matchings
inside the blocks. Conversely, any choice of an internal perfect matching in
each block has a union which is a perfect matching. This proves the bijection
and the count.

If \(i_pj_q\) is an internal edge with \(p\ne q\), there is a directed
path from \(q\) to \(p\) inside its SCC. Taking a shortest such path
produces a simple directed cycle containing \(p\to q\). In the bipartite
graph it is an \(F\)-alternating cycle. Switching the matching along this
cycle gives a perfect matching containing \(i_pj_q\). Matching edges
themselves are already allowed. Interblock edges cannot occur in any perfect
matching by the preceding permutation argument.

Each SCC induces a connected bipartite graph: its matched pairs are joined
along the directed paths. Consequently the \(U_S\) are exactly the connected
components of the graph consisting of all allowed edges. That graph is defined
without selecting \(F\), proving canonicity. \(\square\)

These are the fine DM blocks in the balanced graph with a perfect matching,
including an isolated allowed matching edge as a block. No new decomposition
of bipartite graphs is claimed. Primary-source attribution is recorded in
Section 10.

## 3. Feasibility factors over SCCs for every matroid

### Theorem 3.1. SCC basis criterion

Under the definitions above,

\[
 \boxed{
 C-I+T\text{ is a basis of }M
 \quad\Longleftrightarrow\quad
 C-I_S+T_S\text{ is a basis of }M\text{ for every }S.
 }
 \tag{3.1}
\]

Equivalently,

\[
 f(I,T)=\prod_{S\in\operatorname{SCC}(D_F)}f(I_S,T_S).
 \tag{3.2}
\]

**Proof.** Contract the independent set \(C\setminus I\) and restrict to
\(I\cup T\). Denote the resulting rank-\(k\) matroid by \(N\). The set
\(I\) is its basis, and its fundamental exchange graph relative to \(I\)
is exactly \(H[I,T]\): the defining basis condition is unchanged by this
contraction and restriction.

Order the SCCs \(S_1,\ldots,S_h\) so that every intercomponent arc goes from
an earlier component to a later component. Write \(I_q=I_{S_q}\),
\(T_q=T_{S_q}\), and

\[
 P_q=I_1\cup\cdots\cup I_q,\quad
 R_q=T_1\cup\cdots\cup T_q,\quad
 F_q=\operatorname{cl}_N(P_q),
 \quad P_0=R_0=\varnothing.
 \tag{3.3}
\]

For \(j\in T_q\), its fundamental circuit relative to \(I\) consists of
\(j\) and its exchange neighbors in \(I\). No such neighbor can lie in a
later SCC, since that would give an arc from a later component to \(S_q\).
Therefore

\[
 T_q\subseteq F_q,\qquad R_q\subseteq F_q,\qquad
 r_N(F_q)=|P_q|=|R_q|.
 \tag{3.4}
\]

This is the required flag of flats. It does not assert a direct-sum
decomposition of \(N\).

Suppose first that \(T=R_h\) is a basis of \(N\). Each \(R_q\) is
independent and has size \(r_N(F_q)\), so it is a basis of \(F_q\).
In particular \(\operatorname{cl}_N(R_{q-1})=F_{q-1}
=\operatorname{cl}_N(P_{q-1})\). Hence

\[
 r_N(P_{q-1}\cup T_q)
 =r_N(R_{q-1}\cup T_q)=|P_q|.
\]

The set \(P_{q-1}\cup T_q\) is therefore another basis of \(F_q\).
Adjoining \(I\setminus P_q\) gives a spanning set of size \(k\), hence a
basis of \(N\). This set is exactly \((I\setminus I_q)\cup T_q\), proving
each local basis condition.

Conversely, suppose each \((I\setminus I_q)\cup T_q\) is a basis. Its
subset \(P_{q-1}\cup T_q\) is independent, lies in \(F_q\), and has size
\(|P_q|\). It is thus a basis of \(F_q\). Inductively, if \(R_{q-1}\)
is a basis of \(F_{q-1}\), replacing \(P_{q-1}\) by \(R_{q-1}\) preserves
the closure of \(P_{q-1}\cup T_q\). Consequently \(R_q\) spans \(F_q\)
and has its rank, so is a basis of \(F_q\). The induction starts with the
empty basis of \(F_0\), including any loops in that flat. At \(q=h\) it
shows that \(T\) is a basis of \(N\).

Finally, bases of \(N\) lift to bases of \(M\) by adjoining
\(C\setminus I\). This translates both global and local conditions to
(3.1). \(\square\)

The proof actually applies to any balanced partition of the matched pairs
whose quotient digraph is acyclic. SCCs give its canonical finest version.
It proves full-rank feasibility, not additivity of the rank deficiency of
singular blocks. Cross-block edges may still affect ranks below full rank.

### Corollary 3.2. The unique-matching lemma

If \(H[I,T]\) has exactly one perfect matching, then \(C-I+T\) is a basis.

**Proof.** A directed cycle in \(D_F\) would allow an alternating-cycle
switch and a second perfect matching. Thus all SCCs are singletons. Each
local basis condition is the defining exchange condition on its matching
edge, and Theorem 3.1 applies. Conversely, if a second matching exists, its
permutation contains a nonconstant cycle, so \(D_F\) is not acyclic.
\(\square\)

For completeness, feasibility always implies the existence of a perfect
matching. In the contracted matroid \(N\), every subset \(Q\subseteq T\)
is contained in the closure of its neighbor set \(N_H(Q)\subseteq I\), by
the fundamental circuits. If \(T\) is a basis, \(Q\) is independent, so
\(|Q|\le |N_H(Q)|\). Hall's condition gives the matching. This also shows
that expressions with \(f(U)>0\) never involve an unmatchable endpoint set.

## 4. Exact positive expansions and why acyclicity is not pairwise

Let element weights \(\rho_e>0\) be given, and put

\[
 a_{ij}=\frac{\rho_j}{\rho_i},\quad
 z(U)=\frac{\prod_{j\in T}\rho_j}{\prod_{i\in I}\rho_i},\quad
 Z_M=\sum_{I,T:\,|I|=|T|} f(I,T)z(I\sqcup T).
 \tag{4.1}
\]

Every perfect matching of \(U\) has the same activity:

\[
 \prod_{ij\in F}a_{ij}=z(U).
 \tag{4.2}
\]

Summing over all (possibly empty) matchings of \(H\) gives the exact identity

\[
 Z_M=\sum_{F\text{ matching in }H}
 \left(\prod_{e\in F}a_e\right)\frac{f(U(F))}{m(U(F))}.
 \tag{4.3}
\]

Indeed each endpoint set has precisely \(m(U)\) preimages. By (2.2) and
(3.2), its last factor splits exactly across the SCCs of \(D_F\). In a
singleton block the factor equals one; a nontrivial SCC has at least two
perfect matchings, and its factor lies in \(\{0\}\cup(0,1/2]\).

There is also a representation using canonical endpoint blocks directly.
Let \(\mathcal D\) be the set of nonempty balanced \(U\) with \(f(U)=1\)
whose induced bipartite graph has one DM block. For a family
\(\Gamma\subseteq\mathcal D\) of pairwise disjoint endpoint sets, form a
directed quotient graph with an arc \(U\to V\), \(U\ne V\), whenever
some \(i\in I_U,j\in T_V\) form an edge of \(H\). Then

\[
 \boxed{
 Z_M=\sum_{\substack{\Gamma\subseteq\mathcal D\text{ pairwise disjoint}\\
                    \text{the quotient digraph is acyclic}}}
                \prod_{U\in\Gamma}z(U).
 }
 \tag{4.4}
\]

To prove this, take the canonical DM decomposition of a feasible defect.
Its blocks are locally feasible by Theorem 3.1, and its condensation is
acyclic. Conversely, match each proposed block internally. If the quotient
is acyclic, the SCCs of the union are precisely the proposed blocks, and
Theorem 3.1 makes the union feasible. Canonicity gives a bijection.

The quotient-acyclic condition is a condition on whole families. For
example, three singleton blocks can have arcs in the pattern
\(1\to2\to3\to1\), while every two-block subfamily is acyclic. Therefore
(4.4) is not a hard-core polymer gas with a pairwise incompatibility relation.

The ordinary matching partition function is an upper bound on \(Z_M\),
coefficient by coefficient, by (4.3). If \(H\) is a forest, every matched
endpoint set is uniquely matched and is feasible. Then (4.3) reduces exactly
to the ordinary monomer-dimer model.

## 5. An exact signed hard-core expansion supported on DM-irreducible sets

There is a way to replace the acyclic-family constraint by signed activities.
For nonempty balanced \(U\), define the endpoint coefficient

\[
 c(U)=\sum_{\pi\in\mathcal P_{\rm bal}(U)}
       (-1)^{|\pi|-1}(|\pi|-1)!\prod_{V\in\pi}f(V),
 \tag{5.1}
\]

where \(\mathcal P_{\rm bal}(U)\) consists of set partitions into nonempty
balanced endpoint blocks. This definition permits blocks that are not
themselves feasible; their \(f\)-factor simply vanishes.

### Theorem 5.1. Signed endpoint polymer identity and support

For every finite matroid,

\[
 \boxed{
 Z_M=\sum_{\Gamma\text{ a family of pairwise disjoint nonempty balanced sets}}
             \prod_{U\in\Gamma}c(U)z(U).
 }
 \tag{5.2}
\]

For a two-element endpoint set, \(c(\{i,j\})=1\) on an exchange edge and
is zero otherwise. For larger sets,

\[
 c(U)\ne0\quad\Longrightarrow\quad
 H[U]\text{ has a perfect matching and exactly one DM block}.
 \tag{5.3}
\]

Thus (5.2) is a finite, exact signed hard-core polymer model with endpoint
intersection as its only incompatibility. Additional nonzero polymers are
supported on alternating-irreducible sets, but their coefficients need not
be positive, bounded by one, or supported on one simple cycle.

**Proof of the identity.** Work in the commutative ring with variables
\(x_v\), \(v\in E\), satisfying \(x_v^2=0\), over \(\mathbb Q\).
For a set \(U\), write \(x_U=\prod_{v\in U}x_v\), and form

\[
 \mathcal B=1+\sum_{U\ne\varnothing\text{ balanced}}f(U)x_U.
\]

Its formal logarithm is finite. Expanding
\(\log(1+h)=\sum_{r\ge1}(-1)^{r-1}h^r/r\), the coefficient of \(x_U\)
is exactly (5.1), because the ordered block partitions contribute \(r!\).
Hence

\[
 \mathcal B=\exp\left(\sum_{U\ne\varnothing}c(U)x_U\right).
\]

In the exponential, only disjoint endpoint blocks survive, and the factorial
cancels their orderings. Coefficient comparison followed by multiplication
by the corresponding product element weight gives (5.2).

This is a coefficient argument. Substitution of positive numbers for the
nilpotent variables is not a ring homomorphism. In particular, it does
**not** assert the generally false identity
\(\log Z_M=\sum_Uc(U)z(U)\).

**Proof of the support assertion.** Fix a perfect matching
\(F=\{e_1,\ldots,e_k\}\) on \(U\). For a subset \(A\subseteq[k]\), let
\(U_A\) be the endpoints of its matching edges and define

\[
 q_F(A)=\frac{f(U_A)}{m(U_A)},\qquad q_F(\varnothing)=1.
\]

The denominator is positive because the restricted matching is available.
Its matching-level set coefficient is

\[
 k_F=\sum_{\pi\in\mathcal P([k])}
       (-1)^{|\pi|-1}(|\pi|-1)!\prod_{A\in\pi}q_F(A).
 \tag{5.4}
\]

If the SCCs of \(D_F\) are \(S_1,\ldots,S_h\), both the feasibility and
matching-count factorizations apply to every induced subset of matched
pairs. Consequently

\[
 q_F(A)=\prod_{q=1}^h q_F(A\cap S_q),\qquad A\subseteq[k].
 \tag{5.5}
\]

The generating polynomial \(\sum_Aq_F(A)t_A\), with \(t_p^2=0\),
therefore factors into polynomials in disjoint groups of variables. Its
logarithm is the sum of their logarithms. The coefficient using every
variable, namely \(k_F\), vanishes if \(h\ge2\).

Finally,

\[
 c(U)=\sum_{F\in\operatorname{PM}(H[U])} k_F.
 \tag{5.6}
\]

To verify (5.6), expand the right side using (5.4) and group terms by the
endpoint partition induced by a partition of matching edges. For an endpoint
partition \(\{V_1,\ldots,V_r\}\), the number of internal matching choices
is \(\prod_qm(V_q)\). These factors cancel exactly the denominators in
\(\prod_qq_F(V_q)\), leaving (5.1). A block with \(f(V)>0\) always has a
perfect matching, so no omitted unmatchable partition contributes.

If \(H[U]\) is unmatchable, no partition into feasible balanced blocks can
exist: unioning their matchings would be a perfect matching of \(U\).
Thus \(c(U)=0\) in that case. If it is matchable but DM-reducible, every
\(k_F\) vanishes, by canonicity and (5.5). This proves (5.3).
\(\square\)

The preceding proof is preferable to an incorrect shortcut asserting that
the matroid is a direct sum over DM blocks. It generally is not. Even
subdefects inside a fixed full endpoint set can use edges across the full
set's DM blocks, although no perfect matching of the full set can do so.

## 6. Product weights and dimension-independent simple-cycle bounds

Set \(W_{ij}=\sqrt{a_{ij}}\) on the exchange edges and zero off them. Let

\[
 \delta=\|W\|_{\rm op}^2,\qquad
 L_a=\sum_{ij\in H}a_{ij}(e_j-e_i)(e_j-e_i)^{\mathsf T},\qquad
 d_a(v)=\sum_{e\ni v}a_e.
 \tag{6.1}
\]

A simple cycle \(Q\) of length \(2\ell\) has endpoint sets
\(I_Q,T_Q\), with \(\ell\) vertices on each side. Its two alternating
matchings \(F_1,F_2\) satisfy

\[
 z_Q:=z(I_Q\sqcup T_Q)
     =\prod_{e\in F_1}a_e
     =\prod_{e\in F_2}a_e
     =\prod_{e\in Q}W_e,
 \qquad v_Q=\mathbf1_{T_Q}-\mathbf1_{I_Q}.
 \tag{6.2}
\]

The last equality uses the element-ratio form of the edge activities. A
cycle's feasibility as a whole defect is not assumed in this section.

### Proposition 6.1. Quadratic-form cycle bound

For every \(\ell\ge2\), equation (1.1) holds. No smallness assumption on
\(\delta\) is needed for a fixed \(\ell\).

**Proof.** Fix \(u\in\mathbb R^E\), put
\(d_{ij}=u_j-u_i\), and let \(B_{ij}=W_{ij}d_{ij}\). Then

\[
 \|B\|_F^2=u^{\mathsf T}L_au.
\]

Define \(W(s)_{ij}=W_{ij}e^{s d_{ij}}\) and

\[
 F_\ell(s,t)=\operatorname{tr}\bigl((W(s)W(t)^{\mathsf T})^\ell\bigr).
 \tag{6.3}
\]

Expanding the trace enumerates closed bipartite walks
\((i_1,j_1,i_2,j_2,\ldots,i_\ell,j_\ell,i_1)\), allowing repetitions.
For each walk,

\[
 \sum_{p=1}^\ell d_{i_pj_p}
 =\sum_{p=1}^\ell d_{i_{p+1}j_p}
 =\sum_{p=1}^\ell(u_{j_p}-u_{i_p}),\qquad i_{\ell+1}=i_1.
 \tag{6.4}
\]

Thus its contribution to \(\partial_s\partial_tF_\ell(0,0)\) is its
nonnegative product of edge weights times the square of the last sum. In
particular all nonsimple-walk contributions are nonnegative. Every
unoriented simple cycle has exactly \(2\ell\) trace encodings, one for
each starting row vertex and each direction. Therefore

\[
 2\ell\sum_{Q:\,|Q|=2\ell}z_Q(u\cdot v_Q)^2
 \le \partial_s\partial_tF_\ell(0,0).
 \tag{6.5}
\]

The mixed derivative has exactly \(\ell^2\) terms. Each replaces one
\(W(s)\) factor by \(B\), and one \(W(t)^{\mathsf T}\) factor by
\(B^{\mathsf T}\); all other \(2\ell-2\) factors are \(W\) or
\(W^{\mathsf T}\). Hilbert–Schmidt Cauchy–Schwarz, with all intervening
factors bounded in operator norm, gives for each term

\[
 |\operatorname{tr}(\cdots B\cdots B^{\mathsf T}\cdots)|
 \le\|B\|_F^2\|W\|_{\rm op}^{2\ell-2}.
 \tag{6.6}
\]

This is also the two-Hilbert–Schmidt-factor case of the Schatten Hölder
inequality. It is valid for the alternating compatible rectangular
dimensions. Combining (6.5) and the sum of \(\ell^2\) bounds proves
(1.1). \(\square\)

The use of a mixed derivative is essential to this short argument. A
second derivative of one deformed matrix would introduce terms involving
\(W''\), for which the tempting edgewise domination is false; Section 8
gives an explicit example.

### Proposition 6.2. Vertex-rooted and unrooted activity bounds

For every vertex \(v\) and \(\ell\ge2\),

\[
 \sum_{Q:\,|Q|=2\ell,\ v\in Q}z_Q
 \le\frac12\delta^{\ell-1}d_a(v),
 \tag{6.7}
\]

and, with \(S=\sum_ea_e\),

\[
 \sum_{Q:\,|Q|=2\ell}z_Q
 \le\frac1{2\ell}\operatorname{tr}((WW^{\mathsf T})^\ell)
 \le\frac{S}{2\ell}\delta^{\ell-1}.
 \tag{6.8}
\]

**Proof.** At a fixed row vertex \(i\), each simple cycle has two closed
walk encodings starting there. Thus the left side of (6.7) is at most
\(\tfrac12[(WW^{\mathsf T})^\ell]_{ii}\). The positive semidefinite
inequality
\((WW^{\mathsf T})^\ell\preceq\delta^{\ell-1}WW^{\mathsf T}\) proves
the assertion. Use \(W^{\mathsf T}W\) for a column vertex. Taking the trace
and dividing by \(2\ell\) gives (6.8). \(\square\)

For example, if \(\delta<1\), summing (1.1) gives the genuinely uniform
simple-cycle bound

\[
 \sum_{Q\text{ simple cycle}}z_Qv_Qv_Q^{\mathsf T}
 \preceq \frac12\bigl((1-\delta)^{-2}-1\bigr)L_a.
 \tag{6.9}
\]

Similarly the total simple-cycle activity through \(v\) is at most
\(d_a(v)\delta/[2(1-\delta)]\). These estimates do not yet control all
the signed irreducible polymers in (5.2).

## 7. A binary star: nonzero coefficients without a spanning simple cycle

Let \(D\ge1\). Take the rank-\(D+1\) binary matroid represented by
\([I\mid A_D]\), where rows and the two column classes are indexed by
\(0,1,\ldots,D\), and

\[
 A_D=
 \begin{pmatrix}
 1&\mathbf1^{\mathsf T}\\
 \mathbf1&I_D
 \end{pmatrix}
 \quad\text{over }\mathbb F_2.
 \tag{7.1}
\]

Use the identity columns as \(C\). The fundamental graph has all diagonal
edges \(i_pj_p\), and the edges \(i_0j_l,i_lj_0\) for the leaves
\(1\le l\le D\). Contracting the diagonal matching gives a bidirected
star, so any endpoint set

\[
 U_S=\{i_0,j_0\}\cup\bigcup_{l\in S}\{i_l,j_l\},\qquad S\ne\varnothing,
 \tag{7.2}
\]

is DM-irreducible. It has \(|S|+1\) perfect matchings: the diagonal
matching, or a transposition of the center with exactly one leaf.

Write \(m=|S|\). The real determinant of its principal submatrix is
\(1-m\); over \(\mathbb F_2\), its defect is feasible exactly when
\(m\) is even. Nevertheless its endpoint coefficient from (5.1) is

\[
 \boxed{
 c(U_\varnothing)=1,\qquad c(U_S)=-2\ (m=1),\qquad
 c(U_S)=(-1)^m2^{m-1}\ (m\ge2).
 }
 \tag{7.3}
\]

In particular, with three leaves there are four perfect matchings, the full
defect is infeasible, and \(c(U_S)=-4\). Its induced bipartite graph has
no simple eight-cycle. More generally it has no simple cycle covering
\(U_S\) when \(m\ge3\): after deleting \(i_0,j_0\), it consists of
\(m\) disjoint leaf edges, whereas deleting two vertices from one simple
cycle leaves at most two nonempty path components.

This is an endpoint-level obstruction. It is stronger than observing that a
particular contracted matching has no Hamilton directed cycle. For two
leaves the contracted diagonal matching has no directed three-cycle, but
the bipartite graph does have the simple six-cycle
\(i_0,j_1,i_1,j_0,i_2,j_2,i_0\).

### Proof of the full coefficient formula

Use separate nilpotent removal variables \(x_0,\ldots,x_D\) and addition
variables \(y_0,\ldots,y_D\). Interpret the same zero-one matrix \(A_D\)
over \(\mathbb R\), and define

\[
 \mathcal B_{\det}
 =\det(I+X A_DY A_D^{\mathsf T})
 =\sum_{I,T:\,|I|=|T|}\det(A_D[I,T])^2x_Iy_T,
 \tag{7.4}
\]

where \(X=\operatorname{diag}(x_i)\),
\(Y=\operatorname{diag}(y_j)\). The second equality is Cauchy–Binet.
Let \(\mathcal B_M\) be the actual binary-matroid defect polynomial.

Every square minor except the principal ones containing the center has
determinant \(0,1\), or \(-1\). This follows directly from the leaf
identity block. If neither selected row nor selected column set contains
the center, the nonzero minors are identity minors. If just one contains
the center, nonzero minors require the leaf index sets to differ by exactly
one index. If both contain the center but their leaf index sets differ,
two or more unmatched leaf rows give proportional rows supported only at
column zero; one unmatched row and column give a minor of magnitude one.
For equal leaf index sets of size \(s\), the determinant is \(1-s\).

It follows that

\[
 Q:=\mathcal B_M-\mathcal B_{\det}
 =x_0y_0\sum_{S\subseteq[D]}g(|S|)\prod_{l\in S}x_ly_l,
 \quad
 g(s)=\mathbf1_{\{s\text{ even}\}}-(1-s)^2.
 \tag{7.5}
\]

Here \(g(0)=g(1)=g(2)=0\), and \(Q^2=0\). Consequently

\[
 \log\mathcal B_M-\log\mathcal B_{\det}=Q/\mathcal B_{\det}.
 \tag{7.6}
\]

When multiplied by \(Q\), only terms free of \(x_0,y_0\) in the inverse
matter. Setting those two variables to zero in (7.4) gives
\(\prod_l(1+x_ly_l)\), whose inverse is \(\prod_l(1-x_ly_l)\).
The coefficient correction at \(U_S\), with \(|S|=m\), is therefore

\[
 \sum_{s=0}^m\binom ms(-1)^{m-s}g(s).
 \tag{7.7}
\]

For \(m\ge3\), the quadratic polynomial \((1-s)^2\) has zero \(m\)-th
finite difference. The even-parity term is \((1+(-1)^s)/2\), whose finite
difference is \((-2)^m/2\).

It remains to calculate the coefficient from \(\log\mathcal B_{\det}\).
The finite identity

\[
 \log\mathcal B_{\det}
 =\sum_{k\ge1}\frac{(-1)^{k-1}}k
       \operatorname{tr}((X A_DY A_D^{\mathsf T})^k)
 \tag{7.8}
\]

shows that a squarefree coefficient with \(k\ge2\) row and column indices
is \(2(-1)^{k-1}\) times the number of simple cycles using exactly those
indices. All matrix entries on support are one; the factor two is the
\(2k\) cycle encodings divided by \(k\). For \(U_S\) with \(m\ge3\),
that cycle count is zero by the cut argument. Thus (7.7) gives
\((-1)^m2^{m-1}\). For \(m=1,2\), the correction (7.7) is zero and the
unique four- or six-cycle gives respectively \(-2\) and \(2\). The single
center edge has coefficient one. This proves (7.3).

The real determinant polynomial in this calculation is only an algebraic
comparison device for this explicit example. The general results in
Sections 2–5 remain representation-free.

## 8. Two failed majorants at arbitrarily small spectral activity

On the same binary-star fundamental graph, fix \(\varepsilon>0\) and set

\[
 \rho_{i_0}=D^2,\quad \rho_{i_l}=1,\quad
 \rho_{j_0}=\varepsilon/D^2,\quad \rho_{j_l}=\varepsilon.
 \tag{8.1}
\]

The edge activities are

\[
 a_{00}=\varepsilon/D^4,\qquad
 a_{ll}=\varepsilon,\qquad
 a_{0l}=a_{l0}=\varepsilon/D^2,
\]

and

\[
 W=\sqrt\varepsilon
 \begin{pmatrix}
 D^{-2}&D^{-1}\mathbf1^{\mathsf T}\\
 D^{-1}\mathbf1&I_D
 \end{pmatrix}.
 \tag{8.2}
\]

The diagonal part in parentheses has norm one, and its off-diagonal star
part has norm \(D^{-1/2}\). Therefore

\[
 \varepsilon\le\delta\le
 \varepsilon(1+D^{-1/2})^2\le4\varepsilon,
 \qquad\delta\longrightarrow\varepsilon.
 \tag{8.3}
\]

### 8.1. An exchange-edge-pinned cycle estimate is false

There are exactly \(D\) four-cycles containing the center edge \(i_0j_0\).
Each has weight \(a_{00}\varepsilon\), so

\[
 \frac1{a_{00}}\sum_{Q:\,|Q|=4,\ i_0j_0\in Q}z_Q=D\varepsilon.
 \tag{8.4}
\]

By (8.3), this is not bounded by any universal constant times \(\delta\).
Thus the natural-looking claim
\(\sum_{Q\ni e,|Q|=2\ell}z_Q\le C_\ell a_e\delta^{\ell-1}\)
fails already at \(\ell=2\). This does not conflict with the valid
vertex-rooted bound (6.7) or the full quadratic-form bound (1.1).

### 8.2. The bare absolute signed-polymer sum is unbounded

For \(U_S\) as in (7.2),

\[
 z(U_S)=\frac{\varepsilon}{D^4}\varepsilon^{|S|}.
\]

Using only the principal blocks with at least two leaves, formula (7.3)
gives

\[
 \begin{aligned}
 \sum_{U:\,i_0\in U}|c(U)|z(U)
 &\ge \frac{\varepsilon}{D^4}
       \sum_{m=2}^D\binom Dm2^{m-1}\varepsilon^m\\
 &=\frac{\varepsilon}{2D^4}
       \bigl((1+2\varepsilon)^D-1-2D\varepsilon\bigr)
 \longrightarrow\infty.
 \end{aligned}
 \tag{8.5}
\]

The parameter \(\varepsilon\) can be fixed arbitrarily small, while
\(\delta\le4\varepsilon\) throughout. All blocks in the lower bound are
DM-irreducible and contain the same central matching edge. Hence a
dimension-independent \(\delta\)-only bound on this pinned absolute
activity sum is impossible. Inserting additional positive exponential
size reserves cannot repair the bound.

This precisely rules out the direct use of the bare coefficients (5.1)
in a size-linear Kotecký–Preiss criterion with a uniformly small bound per
endpoint derived only from \(\delta\). It does not rule out a different
polymer organization, a resummation against a dimer background, or a proof
of the covariance conjecture using cancellations. In particular it is
not a claim that every possible cluster expansion fails.

## 9. Finite checks and the remaining mathematical obligation

The independent standard-library program
`alternating_components_checks.py` checks the following directly from basis
oracles and enumerated perfect matchings:

- the SCC feasibility criterion for every matching tested;
- multiplicative matching counts and independence of the endpoint partition
  from the chosen matching;
- the characterization of allowed edges;
- unique-matching feasibility;
- vanishing of endpoint coefficients on reducible sets;
- the exact rational identity aggregating matching-level coefficients into
  endpoint coefficients;
- the binary-star coefficient formula and the first non-Hamiltonian examples.

The models include all reference bases of \(U_{4,8}\), the standard
65-basis rank-four Vámos basis oracle, Fano and the same zero-one columns
over \(\mathbb F_3\), a binary star, and every binary \(3\times3\)
nonreference array with a fixed identity reference basis. The Vámos basis
oracle is specified by taking all four-subsets of eight elements except
\(A\cup B,A\cup C,A\cup D,B\cup C,B\cup D\), for the four disjoint pairs
\(A,B,C,D\). Its basis-exchange axiom is checked independently. The exact
coverage and results are recorded in `alternating_components_checks.json`.

The recorded run passed every exact assertion, with the following totals.

| Quantity | Count |
|---|---:|
| Reference bases examined | 753 |
| Nonempty balanced endpoint sets | 24,544 |
| Matchable endpoint sets | 18,471 |
| Matchable but infeasible endpoint sets | 1,322 |
| Perfect matchings checked individually | 37,151 |
| Exact rational coefficient-aggregation identities | 18,471 |
| Uniquely matched endpoint sets, all feasible | 10,394 |
| DM-reducible endpoint coefficients, all zero | 5,152 |

For principal binary stars with one through six leaves, independent endpoint
coefficient computation gives respectively \(-2,2,-4,8,-16,32\). Simple
cycles covering the full endpoint set were enumerated for one through four
leaves, giving counts \(1,1,0,0\). The absence of such cycles for larger
stars is the written cut argument, not an additional enumeration claim.

The program `alternating_components_checks.py` reproduces these finite
checks by exact enumeration from the specified basis oracles.

These finite checks support the written arguments; they do not replace the
general proofs.

The structural question posed at the start is closed positively: arbitrary
matroid feasibility does factor over the matching SCCs. The exact signed
expansion also closes the algebraic reduction to alternating-irreducible
blocks. What remains for a \(\delta\)-only relative covariance theorem is
an analytic mechanism that controls all those blocks while retaining the
cancellations exposed by the binary-star family. Simple-cycle counting
alone, and absolute summation of the bare block coefficients, do not do so.

## 10. Primary sources and attribution boundaries

1. A. L. Dulmage and N. S. Mendelsohn, *Coverings of Bipartite Graphs*,
   Canadian Journal of Mathematics **10** (1958), 517–534,
   DOI [10.4153/CJM-1958-052-0](https://doi.org/10.4153/CJM-1958-052-0).
   The publisher record identifies the canonical irreducible decomposition
   of the matched core. The publication year is 1958; the publisher's later
   online-posting date is not the original publication date.
2. Zan-Bo Zhang and Dingjun Lou, *Bipartite graphs with a perfect matching
   and digraphs*, Advances and Applications in Discrete Mathematics **3**
   (2009), 155–164; expanded author version
   [arXiv:1011.4359](https://arxiv.org/abs/1011.4359).
   The [full text](https://arxiv.org/html/1011.4359v1), Section 1, defines
   precisely the matching-contracted digraph used here. Theorem 1.2 states
   its acyclicity for a unique perfect matching; Theorem 4.2 identifies the
   strong components with elementary components or single fixed matching
   edges. These classical graph facts are reproved in Section 2 for the
   present notation.
3. Tesshu Hanaka, Yuni Iwamasa, Yasuaki Kobayashi, Yuto Okada, and Rin Saito,
   *Basis Sequence Reconfiguration in the Union of Matroids*, ISAAC 2024,
   LIPIcs **322**, 38:1–38:16,
   DOI [10.4230/LIPIcs.ISAAC.2024.38](https://doi.org/10.4230/LIPIcs.ISAAC.2024.38).
   Section 3.1, Lemma 4 of the
   [publisher PDF](https://drops.dagstuhl.de/storage/00lipics/lipics-vol322-isaac2024/LIPIcs.ISAAC.2024.38/LIPIcs.ISAAC.2024.38.pdf)
   explicitly calls the implication in Corollary 3.2 the well-known
   unique-matching lemma, citing Murota's Lemma 2.3.18. This note makes no
   originality claim for that implication.

The matroid flat-flag proof, endpoint coefficient identities, spectral
cycle calculation, and explicit obstruction proofs are supplied in full
above. This focused source check avoids misattributing DM
decomposition and the unique-matching lemma. It does not establish exhaustive
priority for every additional identity here.


---

# Supplement S+. Exact quantifiers and attribution for the alternating-component results

This addendum makes one quantifier explicit and records a closer primary
source for the binary family. It does not claim the unresolved general
positive-field spectral-activity covariance conjecture.

## Exact fixed spectral activity

In Section 8 of Chapter S, let

\[
 M_D=\begin{pmatrix}D^{-2}&D^{-1}\mathbf1^{\mathsf T}\\
 D^{-1}\mathbf1&I_D\end{pmatrix}.
\]

Fix any number \(\delta_0>0\), however small, and replace the fixed
\(\varepsilon\) there by

\[
 \varepsilon_D=\frac{\delta_0}{\|M_D\|_{\rm op}^2}.
\]

The bounds \(1\le\|M_D\|_{\rm op}^2\le4\) imply
\(\delta_0/4\le\varepsilon_D\le\delta_0\). Thus the unsigned exchange
matrix has \(\delta=\|\sqrt{\varepsilon_D}M_D\|_{\rm op}^2
=\delta_0\) for every \(D\), exactly. The same principal-block lower bound
as in (8.5) gives

\[
 \sum_{U\ni i_0}|c(U)|z(U)
 \ge \frac{\delta_0}{8D^4}
       \left((1+\delta_0/2)^D-1-2D\delta_0\right)
 \longrightarrow\infty.
\]

For all sufficiently large \(D\) the expression in parentheses is
positive. Its exponential term dominates the polynomial denominator and
the displayed linear subtraction. Consequently **no finite pointwise
function of \(\delta\) alone** bounds the central pinned bare absolute
activity sum over this family. This is stronger than merely excluding a
locally bounded function as \(\delta\) varies in a small interval. It
remains a statement about this particular signed expansion, not about all
possible expansions or positive-field covariance.

## The binary family is classical

Huh, Schröter and Wang, *Correlation bounds for fields and matroids*,
J. Eur. Math. Soc. **24** (2022), 1335–1351,
[DOI 10.4171/JEMS/1119](https://doi.org/10.4171/JEMS/1119),
Section 5, Definition 19 and the ensuing basis count, describe the binary
family \(M_2^d\) obtained by deleting a non-tip element from a binary spike.
Their vector configuration consists of a tip \(e_0\), the vector
\(\sum_{l=1}^D e_l\), and the pairs \(e_l,e_0+e_l\), with \(d=D+1\).

To see the relation explicitly, choose the reference basis
\(e_0,e_0+e_1,e_2,\ldots,e_D\). In these coordinates the special vector
has coordinates \((1,1,\ldots,1)\), and the nonreference member of each
leaf pair has coordinates \(e_0+e_l\). The nonreference array is exactly
the binary star array in (7.1). For \(D=3\), this is the familiar
\(S_8\) matroid. No new matroid construction is asserted here. The
calculations in the source note concern the specified product weights,
the endpoint cumulants and the unsigned exchange spectral parameter.

Choe, Oxley, Sokal and Wagner, *Homogeneous multivariate polynomials with
the half-plane property*, Adv. Appl. Math. **32** (2004), 88–187,
[DOI 10.1016/S0196-8858(03)00078-2](https://doi.org/10.1016/S0196-8858(03)00078-2),
already establish that general matroid basis polynomials need not have
the half-plane property. Their explicit counterexamples are in Section
11 of the [author version](https://arxiv.org/abs/math/0202034).
Failure of that classical property must not be described as a new
result here. A statement about zeros at vanishing
\(\|W\|_{\rm op}^2\), measured relative to a chosen reference basis,
requires its own quantitative construction and proof; it does not
follow merely from citing failure of the half-plane property.

These focused primary-source checks establish the attribution boundary.
They do not certify exhaustive priority for every identity or for a
quantitative zero-free obstruction.


---

# Chapter R. Spectral resummation and the quantitative zero obstruction

## 1. Exact scope


Let \(M\) be a finite matroid, \(C\) a reference basis, \(J=E\setminus C\), and

\[
 H=\{ij:i\in C,\ j\in J,\ C-i+j\text{ is a basis}\},\qquad
 a_{ij}=\rho_j/\rho_i,
 \tag{1.1}
\]

where the element weights are positive. Put

\[
 W_{ij}=\mathbf1_{ij\in H}\sqrt{a_{ij}},\quad
 \delta=\|W\|_{\rm op}^{2},\quad
 \eta=\max_v\sum_{e\ni v}a_e,\quad
 L_a=\sum_{ij\in H}a_{ij}(e_j-e_i)(e_j-e_i)^{\mathsf T}.
 \tag{1.2}
\]

Every row and column squared Euclidean norm of \(W\) is at most
\(\delta\), so \(\eta\le\delta\). The probability of a basis is
proportional to \(\prod_{e\in B}\rho_e\); its indicator covariance is
\(\Sigma\).

The unresolved general target is a dimension-independent implication

\[
 \delta\le\delta_*\quad\Longrightarrow\quad
 (1-C\delta)L_a\preceq\Sigma\preceq(1+C\delta)L_a
 \tag{1.3}
\]

for all finite matroids and universal positive constants. This note does **not**
prove (1.3), and does not produce a counterexample to it. The unrestricted
upper bound \(\Sigma\preceq L_a\) is also not asserted here.

The following results are proved.

* The second homogeneous term of the covariance expansion is negative
  semidefinite, with a universal spectral-activity bound (Section 2).
* A whole class of fundamental exchange graphs consisting of a diagonal
  matching with all cross edges incident to one central matched pair admits a
  positive resummation. For every matroid in this class,
  \((1-32\eta)L_a\preceq\Sigma\preceq(1+32\eta)L_a\) when
  \(\eta\le1/64\), regardless of the number of leaves (Sections 3–4).
  The proof permits every bounded principal-block feasibility function with
  its required value at the empty set; it does not use binary representation.
* Within that class, explicit binary matroids have zeros of the univariate
  reference-basis partition polynomial at negative activities whose
  **absolute unsigned spectral activity tends to zero** (Section 5).
  Thus no universal \(\delta\)-only complex disk supports a convergent
  Taylor or Mayer monomial expansion of the **log partition function** in
  the reference defect activity. This adds quantitative reference-basis
  information to a classical example family; no historical novelty claim is
  made without the corresponding literature comparison.

Chapter S supplies the full SCC basis
criterion, the canonical matched DM decomposition, the exact positive and
signed block expansions, the simple-cycle matrix inequality, and the
absolute-coefficient obstruction used below. Those structural statements do
not prove (1.3).

## 2. The complete second-order term for every matroid

Fix a positive activity system \(a\). Multiply every element weight in \(J\)
by a scalar \(\tau\), keeping \(C\)'s weights fixed. The relative partition
polynomial is

\[
 Z(\tau)=\sum_{B\text{ basis}}
      \tau^{|B\setminus C|}\,
      \frac{\prod_{j\in B\setminus C}\rho_j}
           {\prod_{i\in C\setminus B}\rho_i},\qquad Z(0)=1.
 \tag{2.1}
\]

For a direction \(u\in\mathbb R^E\), write
\(d_{ij}=u_j-u_i\). A defect with endpoints \(U=I\sqcup T\) has weight
\(z_U=\prod_T\rho_j/\prod_I\rho_i\) and displacement
\(v_U=\mathbf1_T-\mathbf1_I\). In particular every perfect matching of
these endpoints has the same weight \(z_U\).

Let two distinct edges be adjacent when they share an endpoint. For each
four-cycle \(Q=H[I,T]\cong K_{2,2}\), let
\(f_Q=\mathbf1_{\{C-I+T\text{ is a basis}\}}\). Then

\[
 \begin{split}
 [\tau^2]\log Z(\tau)
 ={}&-\frac12\sum_e a_e^2
       -\sum_{\{e,f\}:e\sim f}a_ea_f
       -\sum_{Q:|Q|=4}(2-f_Q)z_Q .
 \end{split}
 \tag{2.2}
\]

This is an identity of weight functions, so it may be differentiated under
\(\rho_e\mapsto\rho_e e^{s u_e}\). Consequently there is a positive
semidefinite matrix \(K_a\) such that, for each fixed finite model,

\[
 \Sigma(\tau)=\tau L_a-\tau^2K_a+O(\tau^3),
 \tag{2.3}
\]

and

\[
 \begin{split}
 u^{\mathsf T}K_a u
 ={}&2\sum_ea_e^2d_e^2
  +\sum_{\{e,f\}:e\sim f}a_ea_f(d_e+d_f)^2\\
  &+\sum_{Q:|Q|=4}(2-f_Q)z_Q(u\cdot v_Q)^2,\\
 0&\preceq K_a\preceq(4\eta+2\delta)L_a
                       \preceq6\delta L_a.
 \end{split}
 \tag{2.4}
\]

**Proof.** The coefficient of \(\tau\) is \(S=\sum_ea_e\).
In \(S^2/2\), repeated edges contribute \(a_e^2/2\), adjacent distinct
edges contribute \(a_ea_f\), and disjoint pairs contribute their endpoint
weight. Repeated or adjacent edges cannot be a two-element defect. If the
four endpoints of a disjoint pair admit only one perfect matching, the
unique-matching lemma makes that defect a basis, and the two terms cancel.
If there are two perfect matchings, the induced graph is \(K_{2,2}\):
\(S^2/2\) contributes \(2z_Q\), and \(Z\) contributes \(f_Qz_Q\).
These are all cases, proving (2.2) and the exact quadratic form in (2.4).

Use \((d_e+d_f)^2\le2d_e^2+2d_f^2\). If \(e=ij\), its resulting
coefficient from the first two sums is

\[
 2a_e\left(\sum_{f\ni i}a_f+
                 \sum_{f\ni j}a_f-a_e\right)
 \le4\eta a_e.
 \tag{2.5}
\]

The simple-cycle inequality from the companion note, at cycle length four,
is

\[
 \sum_{Q:|Q|=4}z_Q(u\cdot v_Q)^2
       \le\delta\,u^{\mathsf T}L_a u.
 \tag{2.6}
\]

Since \(1\le2-f_Q\le2\), this gives the remaining \(2\delta L_a\).
The remainder in (2.3) is only a fixed-model Taylor remainder. It has not
been bounded uniformly in dimension or in \(\delta\). Section 5 explains
why a general analytic convergence radius proportional to \(1/\delta\)
cannot be inferred. \(\square\)

## 3. Exact positive resummation for a central-pair graph

Suppose \(C=\{i_0,i_1,\ldots,i_m\}\),
\(J=\{j_0,j_1,\ldots,j_m\}\), and the fundamental graph consists exactly
of

\[
 i_0j_0,\qquad i_kj_k,\ i_0j_k,\ i_kj_0
                 \quad(1\le k\le m).
 \tag{3.1}
\]

Loops, coloops, and direct-sum components may be added without affecting the
statement on this component. Set

\[
 t=a_{00},\quad t_k=a_{kk},\quad x_k=a_{0k},\quad y_k=a_{k0}.
 \tag{3.2}
\]

Product element weights imply the exact relations

\[
 x_ky_k=t t_k.
 \tag{3.3}
\]

For \(S\subseteq[m]\), define the principal feasibility function

\[
 f(S)=\mathbf1_{\{C-\{i_0\}\! -\!\{i_k:k\in S\}
                      +\{j_0\}\! +\!\{j_k:k\in S\}
                     \text{ is a basis}\}}.
 \tag{3.4}
\]

In particular \(f(\varnothing)=1\), because \(i_0j_0\in H\).
Let \(P=\prod_{k=1}^m(1+t_k)\), and independently sample Bernoulli
variables \(X_k\) with

\[
 p_k=\mathbb P(X_k=1)=\frac{t_k}{1+t_k},\qquad
 q_k=\frac1{1+t_k}.
 \tag{3.5}
\]

Write \(f(X)=f(\{k:X_k=1\})\). Define

\[
 A=\sum_kx_kq_k,\quad B=\sum_ky_kq_k,\quad
 D=\sum_{k\ne\ell}y_kq_k\,x_\ell q_\ell,\quad
 C_*=t\,\mathbb E f(X).
 \tag{3.6}
\]

### Proposition 3.1. Exact partition identity

The partition function relative to the reference basis is

\[
 \boxed{ Z=P F,\qquad F=1+A+B+D+C_*. }
 \tag{3.7}
\]

**Proof.** If neither central endpoint is in the defect, the selected leaf
endpoints must be diagonal pairs. Their matching is unique, they are feasible,
and their total contribution is \(P\).

If \(i_0\) alone is in the defect, exactly one unmatched leaf column \(j_k\)
is selected, and all other selected endpoints are leaf diagonal pairs avoiding
\(k\). The matching is unique. The contribution is
\(x_kP/(1+t_k)\). The case with \(j_0\) alone gives
\(y_kP/(1+t_k)\).

If both central endpoints occur, let \(S,T\subseteq[m]\) be the selected
leaf row and column indices. They have the same size. If \(S=T\), the
contribution is \(t f(S)\prod_{k\in S}t_k\); summing gives
\(tP\mathbb E f(X)\). If \(S\ne T\), a perfect matching is possible
only when \(S\setminus T=\{k\}\) and
\(T\setminus S=\{\ell\}\). Its edges \(i_kj_0,i_0j_\ell\) are forced,
and all common indices use their diagonal edges. This is a unique matching,
so it is feasible and contributes
\(y_kx_\ell P/[(1+t_k)(1+t_\ell)]\). If either difference has size at
least two, there is no perfect matching and hence no basis. The cases are
disjoint and exhaustive. \(\square\)

The proof uses no classification of matroids having graph (3.1). In fact all
subsequent analytic estimates hold for an arbitrary function
\(f:2^{[m]}\to[0,1]\) with \(f(\varnothing)=1\), using (3.7) as the
definition of the positive endpoint model. Most such functions need not give
a matroid; this observation only identifies the exact hypotheses used by the
analytic argument.

## 4. A uniform relative covariance theorem after resummation

### Theorem 4.1. Central-pair resummation bound

For every matroid whose fundamental graph has form (3.1), at positive product
element weights,

\[
 \boxed{
 \eta\le\frac1{64}
 \quad\Longrightarrow\quad
 (1-32\eta)L_a\preceq\Sigma\preceq(1+32\eta)L_a.
 }
 \tag{4.1}
\]

The constants are independent of \(m\), the rank, the total activity, and
the principal feasibility function. Thus (4.1) also gives the corresponding
\(32\delta\) bound when \(\delta\le1/64\). It is a theorem for the
specified graph class; it does not establish (1.3) for arbitrary graphs.

**Proof.** Fix \(u\in\mathbb R^E\), and differentiate at \(s=0\) under
\(\rho_e(s)=\rho_e e^{s u_e}\). Write

\[
 d_0=u_{j_0}-u_{i_0},\quad d_k=u_{j_k}-u_{i_k},\quad
 r_k=u_{j_k}-u_{i_0},\quad s_k=u_{j_0}-u_{i_k}.
 \tag{4.2}
\]

The symbol \(s_k\) is a fixed directional difference, not the differentiation
variable. The relation needed below is \(r_k+s_k=d_0+d_k\). Define energies

\[
 E_0=t d_0^2,\quad E_d=\sum_kt_kd_k^2,\quad
 E_x=\sum_kx_kr_k^2,\quad E_y=\sum_ky_ks_k^2,\quad
 E=E_0+E_d+E_x+E_y=u^{\mathsf T}L_a u.
 \tag{4.3}
\]

All of \(t,t_k,x_k,y_k,\sum_kx_k,\sum_ky_k\) are at most \(\eta\).
For \(\mu_0=\sum_kt_k\), (3.3) gives another useful bound:

\[
 t\mu_0=\sum_kx_ky_k
             \le\left(\sum_kx_k\right)\left(\sum_ky_k\right)
             \le\eta^2.
 \tag{4.4}
\]

All estimates below hold already for \(\eta\le1/16\).

**The independent leaf contribution.** With \(v_k=p_kq_k\),

\[
 V=(\log P)''=\sum_kv_kd_k^2,\qquad
 0\le E_d-V\le2\eta E_d.
 \tag{4.5}
\]

**The single-central-endpoint terms.** Let \(T_k=x_kq_k\),
\(U_k=y_kq_k\), \(l_k=r_k-p_kd_k\), and
\(n_k=s_k-p_kd_k\). Direct differentiation gives

\[
 T'_k=T_kl_k,\quad T''_k=T_k(l_k^2-v_kd_k^2),\quad
 U'_k=U_kn_k,\quad U''_k=U_k(n_k^2-v_kd_k^2).
 \tag{4.6}
\]

Since \(T_k\le x_k\), \(p_k\le t_k\),
\(x_kp_k^2\le\eta^2t_k\), and
\(|p_k^2-v_k|\le p_k\), Cauchy–Schwarz yields

\[
 |A''-E_x|\le2\eta E_x+2\eta E_d,\qquad
 |B''-E_y|\le2\eta E_y+2\eta E_d.
 \tag{4.7}
\]

For example, the change in the coefficient of \(r_k^2\) costs at most
\(\eta E_x\); the cross terms cost at most
\(2\eta\sqrt{E_xE_d}\le\eta(E_x+E_d)\); and the \(d_k^2\) terms cost
at most \(\eta E_d\). We also have

\[
 \sum_kT_kl_k^2\le2E_x+2\eta^2E_d,\qquad
 \sum_kU_kn_k^2\le2E_y+2\eta^2E_d,
 \tag{4.8}
\]

and \(\sum_kT_kv_kd_k^2,\sum_kU_kv_kd_k^2\le\eta E_d\).

**The two cross-edge term.** Differentiating \(D=\sum_{k\ne\ell}U_kT_\ell\)
and applying \((n_k+l_\ell)^2\le2n_k^2+2l_\ell^2\) gives

\[
 |D''|\le4\eta(E_x+E_y)+(8\eta^3+2\eta^2)E_d
              \le4\eta E.
 \tag{4.9}
\]

Here the last inequality follows from \(8\eta^2+2\eta\le1\), which
holds in the stated range.

**The arbitrarily complicated principal-block term.** This is the part
which an absolute expansion does not adequately estimate. Set

\[
 h=\mathbb E f(X),\qquad
 Q=\sum_kd_k(X_k-p_k).
 \tag{4.10}
\]

Then \(\mathbb E Q=0\), \(\mathbb E Q^2=V\), and exact
Bernoulli differentiation gives

\[
 h'=\mathbb E[fQ],\qquad h''=\mathbb E[f(Q^2-V)].
 \tag{4.11}
\]

Because \(0\le f\le1\) and \(f(\varnothing)=1\),

\[
 0\le1-h\le\mu_0,\qquad
 |h'|=|\mathbb E[(f-1)Q]|\le\sqrt{\mu_0V},\qquad
 |h''|\le V.
 \tag{4.12}
\]

For the last inequality, both \(\mathbb E[fQ^2]\) and \(hV\) lie in
\([0,V]\). These estimates retain the entire feasibility function without
expanding its signed coefficients.

Since \(C_*=t h\),
\(C_*''=t(d_0^2h+2d_0h'+h'')\). Its first error is controlled by

\[
 \begin{split}
 t\mu_0d_0^2
 &=\sum_kx_ky_k(r_k+s_k-d_k)^2\\
 &\le3\eta(E_x+E_y+E_d).
 \end{split}
 \tag{4.13}
\]

By (4.4), its cross error is at most
\(2\sqrt{E_0}\sqrt{t\mu_0}\sqrt V
 \le\eta(E_0+V)\), and its last error is at most
\(tV\le\eta E_d\). Hence

\[
 |C_*''-E_0|\le5\eta E.
 \tag{4.14}
\]

Combining (4.7), (4.9), and (4.14) gives the convenient bound

\[
 |F''-(E_x+E_y+E_0)|\le13\eta E.
 \tag{4.15}
\]

**Normalizing the positive mixture.** All terms in (3.7) are nonnegative,
and

\[
 1\le F\le1+3\eta+\eta^2.
 \tag{4.16}
\]

It follows from (4.15) that

\[
 \left|\frac{F''}{F}-F''\right|
 \le(3\eta+\eta^2)(1+13\eta)E\le6\eta E.
 \tag{4.17}
\]

For completeness the square of the first derivative is also controlled
uniformly. By (4.8),

\[
 \begin{split}
 |A'|^2&\le2\eta E_x+2\eta^3E_d=:a,\\
 |B'|^2&\le2\eta E_y+2\eta^3E_d=:b,\\
 |D'|^2&\le2\eta^2(a+b),\\
 |C_*'|^2&\le2\eta E_0+2\eta^3E_d.
 \end{split}
 \tag{4.18}
\]

For the third line, the same Cauchy–Schwarz bounds give
\(\sum_k|T'_k|\le\sqrt a\) and \(\sum_k|U'_k|\le\sqrt b\).
Differentiating the product sum therefore yields
\(|D'|\le A\sum_k|U'_k|+B\sum_k|T'_k|
\le\eta(\sqrt a+\sqrt b)\); this does not infer a bound on the sum of
absolute derivatives from a bound on their signed sum. The fourth line
follows from (4.4) and (4.12). Thus

\[
 \begin{split}
 |F'|^2
 &\le(8\eta+16\eta^3)(E_x+E_y)+8\eta E_0
                      +(24\eta^3+32\eta^5)E_d\\
 &\le9\eta E.
 \end{split}
 \tag{4.19}
\]

Finally

\[
 u^{\mathsf T}\Sigma u=(\log Z)''
           =V+\frac{F''}{F}-\frac{(F')^2}{F^2}.
 \tag{4.20}
\]

Equations (4.5), (4.15), (4.17), and (4.19) give

\[
 |u^{\mathsf T}(\Sigma-L_a)u|
          \le(2+13+6+9)\eta E
          =30\eta E\le32\eta E.
 \tag{4.21}
\]

This proves (4.1). Its stated threshold \(1/64\) makes the lower bound
positive with a simple factor \(1/2\). \(\square\)

The theorem remains useful when the total leaf activity diverges. For
example, take \(t_k=\varepsilon_m\), \(t=\varepsilon_m/m^4\),
and \(x_k=y_k=\varepsilon_m/m^2\), with
\(\varepsilon_m=(\log m)^2/m\). Then
\(\eta\sim\varepsilon_m\to0\) while
\(\sum_kt_k=(\log m)^2\to\infty\). This same regime makes the bare
absolute signed-block sum diverge, as recorded in Section 6.

## 5. Quantitative zeros at vanishing unsigned spectral activity

Let \(M_m\) be the binary matroid represented over \(\mathbb F_2\) by
\([I_{m+1}\mid A_m]\), where

\[
 A_m=I_{m+1}+\operatorname{Adj}(K_{1,m}).
 \tag{5.1}
\]

This is a known deleted-binary-spike family, not a new matroid
construction. In Huh–Schröter–Wang [HSW, Section 5, Definition 19],
\(M_2^{m+1}\) has vectors \(e_0,\sum_{k=1}^m e_k\), and the pairs
\(e_k,e_0+e_k\). Choosing
\(e_0,e_0+e_1,e_2,\ldots,e_m\) as the reference basis gives (5.1):
the remaining distinguished vector has coordinates
\(e_0+\sum_{k=1}^m e_k\), and the other remaining vectors are
\(e_0+e_k\). HSW identify this as a binary spike with one non-tip
element deleted; \(m=3\) gives \(S_8\).

Use the identity columns as \(C\), with center index \(0\). Its fundamental
graph is exactly (3.1). A principal center-plus-\(S\) submatrix has integer
determinant \(1-|S|\): this follows by subtracting the sum of the leaf rows
from the center row. It is invertible over \(\mathbb F_2\) precisely when
\(|S|\) is even. Therefore

\[
 f(S)=\mathbf1_{\{|S|\text{ even}\}},\qquad
 \mathbb E f(X)=\frac12\left(1+\prod_k\frac{1-t_k}{1+t_k}\right).
 \tag{5.2}
\]

The factorization is initially an identity for positive weights and extends
as a rational identity wherever the displayed denominators are nonzero;
multiplication by \(P\) gives the partition polynomial everywhere.

### Theorem 5.1. No universal reference-spectral zero-free disk

For every integer \(m\ge64\), assign positive reference weights

\[
 \rho_{i_0}=1,\qquad \rho_{i_k}=m^{-2},\qquad
 \rho^{(0)}_{j_0}=m^{-4},\qquad
 \rho^{(0)}_{j_k}=m^{-2}\quad(1\le k\le m).
 \tag{5.3}
\]

Let all outside weights be multiplied by a complex scalar \(\tau\), and
let \(Z_m(\tau)\) be the relative basis partition polynomial. There is a real
zero \(\tau_m<0\) such that

\[
 0<|\tau_m|<\frac{3\log m}{m},\qquad
 \|W(|\tau_m|)\|_{\rm op}^2
 \le\frac{3\log m}{m}(1+m^{-1/2})^2\longrightarrow0.
 \tag{5.4}
\]

Here \(W(|\tau|)\) is built using the absolute values of the complex
exchange activities. Consequently no universal constant \(c>0\) can ensure
nonvanishing of every matroid reference partition function whenever that
absolute unsigned spectral activity is less than \(c\).

**Proof.** At \(\tau=1\), the activities are

\[
 t=m^{-4},\qquad t_k=1,\qquad x_k=y_k=m^{-2}.
 \tag{5.5}
\]

Under a common scalar \(\tau\), each activity is multiplied by
\(\tau\). Equations (3.7) and (5.2) give the exact identity

\[
 \begin{split}
 \frac{Z_m(\tau)}{(1+\tau)^m}
 =F_m(\tau)
 ={}&1+\frac{2\tau}{m(1+\tau)}
       +\frac{\tau^2m(m-1)}{m^4(1+\tau)^2}\\
    &+\frac{\tau}{2m^4}
       \left[1+\left(\frac{1-\tau}{1+\tau}\right)^m\right].
 \end{split}
 \tag{5.6}
\]

Put \(s=3\log m/m\). For \(m\ge64\), \(0< s<1/2\), and
\(\log((1+s)/(1-s))\ge2s\). At \(\tau=-s\), the second term in
(5.6) is negative, the third is at most \(m^{-2}\), and the last term is
at most

\[
 -\frac{s}{2m^4}\exp(2ms)
       =-\frac32 m\log m.
 \tag{5.7}
\]

Thus \(F_m(-s)\le1+m^{-2}-\tfrac32m\log m<0\), whereas
\(F_m(0)=1\). The denominator in (5.6) is positive throughout \([-s,0]\),
so continuity gives a zero \(\tau_m\in(-s,0)\).

At \(\tau=1\), the nonnegative square-root activity matrix is

\[
 W_0=\begin{pmatrix}
 m^{-2}&m^{-1}\mathbf1^{\mathsf T}\\
 m^{-1}\mathbf1&I_m
 \end{pmatrix}.
 \tag{5.8}
\]

Its diagonal part has operator norm \(1\), and its off-diagonal part has
operator norm \(m^{-1/2}\). Hence
\(\|W_0\|_{\rm op}\le1+m^{-1/2}\). For the absolute activities at
\(\tau\), \(W(|\tau|)=\sqrt{|\tau|}W_0\). This proves (5.4).
\(\square\)

### Consequences and limits of the zero theorem

1. A cluster or Taylor expansion of the log partition function about the
   reference basis cannot have a dimension-independent complex convergence disk described solely by
   \(|\tau|\|W_0\|_{\rm op}^2< c\). The logarithm has a singularity at
   the zero in (5.4). This is an obstruction to a proposed analytic proof
   route, with an explicit quantitative parameter. The partition polynomial
   itself is of course entire; the obstruction concerns its logarithm and
   an asserted universal analytic domain for that logarithm.
2. The theorem is not just the statement that some matroids lack the
   half-plane property. The location is measured relative to a designated
   basis, its exact fundamental exchange graph, and the operator norm of the
   square-root absolute exchange activities. A literature check must address
   that quantitative statement before identifying it with an earlier result.
3. Positive covariance is a separate issue. In fact these very graphs obey
   Theorem 4.1. At the positive activities \(+|\tau_m|\), their
   \(\eta\to0\), and their covariance is asymptotic to \(L_a\), despite
   the equally small negative zero. The theorem therefore gives no
   counterexample to (1.3).
4. For a fixed volume-sampling model, the common-scalar partition is
   \(\det(I+\tau TT^*)\). It is nonzero whenever
   \(|\tau|\|T\|_{\rm op}^2<1\), and hence whenever
   \(|\tau|\||T|\|_{\rm op}^2<1\). The zero theorem shows why this
   analytic property cannot be transferred to all matroids simply from the
   fundamental graph and the magnitude of its activities.

## 6. Which spectral approaches failed, and what remains

The structural companion note proves, for a simple bipartite cycle \(Q\) of
length \(2\ell\), the global matrix estimate

\[
 \sum_{Q:|Q|=2\ell}z_Qv_Qv_Q^{\mathsf T}
          \preceq\frac\ell2\delta^{\ell-1}L_a.
 \tag{6.1}
\]

This is a quadratic-form statement; the corresponding pointwise bound
charging every cycle to each of its individual edges is false.

For an arbitrary matroid there is an exact hard-core expansion with signed
balanced-endpoint coefficients

\[
 c(U)=\sum_{\pi\text{ balanced partition of }U}
              (-1)^{|\pi|-1}(|\pi|-1)!
              \prod_{V\in\pi}f(V).
 \tag{6.2}
\]

The coefficients vanish outside DM-irreducible endpoint sets. But
irreducibility does not imply that a simple cycle covers all endpoints. For
the binary star above, if \(U_S\) contains the central pair and \(k\) leaf
pairs, the companion note proves

\[
 c(U_\varnothing)=1,\quad c(U_{\{k\}})=-2,\quad
 c(U_S)=(-1)^{|S|}2^{|S|-1}\quad(|S|\ge2).
 \tag{6.3}
\]

For three or more leaf pairs there is no simple cycle through all endpoints:
a simple cycle can use at most two of the internally disjoint length-three
paths between the central vertices. Thus (6.1) cannot majorize (6.2) by
assigning one spanning simple cycle to each nonzero coefficient.

More strongly, choose

\[
 \varepsilon_m=(\log m)^2/m,\quad t_k=\varepsilon_m,\quad
 t=\varepsilon_m/m^4,\quad x_k=y_k=\varepsilon_m/m^2.
 \tag{6.4}
\]

Then \(\delta\le\varepsilon_m(1+m^{-1/2})^2\to0\). The sum of
absolute signed activities of the principal blocks incident to the central
pair is at least

\[
 \frac{t}{2}\big[(1+2\varepsilon_m)^m-1-2m\varepsilon_m\big]
                      \longrightarrow\infty.
 \tag{6.5}
\]

Indeed the positive exponential has logarithm
\(2(\log m)^2+o(1)\), whereas \(\log t=-5\log m+2\log\log m\).
This disproves a bare per-vertex absolute signed-polymer majorant controlled
only by \(\delta\). It does not imply divergence of the positive partition
function or of its covariance. Theorem 4.1 explicitly performs the necessary
resummation for this graph class.

For general \(H\), the exact positive SCC expansion has an acyclicity
condition on the quotient of its selected blocks. This is not merely pairwise
endpoint incompatibility. No inequality has been proved here which bounds
the complete, resummed Hessian of that positive assembly by

\[
 \left|\left.\frac{d^2}{ds^2}\right|_{s=0}
      \left[\log Z_M(\rho e^{s u})
                   -\sum_{ij\in H}a_{ij}e^{s(u_j-u_i)}\right]\right|
 \le C\delta\sum_{ij\in H}a_{ij}(u_j-u_i)^2
 \tag{6.6}
\]

under a universal smallness threshold. Establishing (6.6), or producing a
counterexample to it, is the precise remaining positive-activity problem.
The simple-cycle inequality, the SCC factorization, numerical observations,
and the star resummation theorem do not close that implication.

## 7. Finite verification and attribution

The accompanying `spectral_activity_checks.py` independently enumerates bases
of the binary representation for small \(m\), compares their exact rational
partition function and full covariance with the resummed formula, checks the
claimed finite positive-activity inequalities, and evaluates negative roots
of (5.6) with increased precision. Its JSON output records the finite scope;
the large-\(m\) zero theorem and the covariance theorem rest on the proofs
above, not on those finite tests.

The completed run covers \(m=1,\ldots,6\) at four rational weight profiles
each: **24 exact partition, mean, and full-covariance comparisons**, all
equal. At the three small-activity profiles per model, **18 exact rational
LDL certificates** verify both sides of (4.1) on a complement of the
constant kernel. Six entire zero-polynomial coefficient lists also agree
with direct basis enumeration. Eight sign-bracketed roots at 90 decimal
digits cover \(m=64,\ldots,1048576\); the last has absolute spectral
activity approximately \(0.0000317115215508389620\). No check failed.

The classical unique-matching lemma and DM decomposition are attributed in
Chapter S, together with the structural proofs used here.
The negative-coefficient and zero results above must not be described as a
new failure of the half-plane property itself: that failure is classical.
The independently assessable additions are the specific reference-spectral
quantitative zero obstruction and the positive relative-covariance
resummation theorem with their stated scopes and explicit proofs.

### Primary sources and the exact comparison

**[HSW]** June Huh, Benjamin Schröter, Botong Wang, *Correlation bounds for
fields and matroids*, Journal of the European Mathematical Society **24**
(2022), no. 4, 1335–1351,
[DOI 10.4171/JEMS/1119](https://doi.org/10.4171/JEMS/1119).
The [author-hosted full text](https://web.math.princeton.edu/~huh/CorrelationBound.pdf),
Section 5, Definition 19 and the following discussion on PDF pages 13–14,
contains the old spike family and its basis counts. This note uses that
family with a specified reference basis and nonuniform product weights.
Its proposed additions are (4.1) and (5.4), rather than the construction of
the family or the existence of positive correlations in matroids.

**[COSW]** Young-Bin Choe, James G. Oxley, Alan D. Sokal, David G. Wagner,
*Homogeneous multivariate polynomials with the half-plane property*,
Advances in Applied Mathematics **32** (2004), issues 1–2, 88–187,
[DOI 10.1016/S0196-8858(03)00078-2](https://doi.org/10.1016/S0196-8858(03)00078-2);
[full preprint, version 2](https://arxiv.org/pdf/math/0202034).
Section 11 gives classical counterexamples to the half-plane property,
including the Fano matroid. Theorem 5.1 concerns a different quantitative
statement: zeros at vanishing unsigned square-root exchange-matrix norm
around a designated basis. The checked passages establish the older
phenomena and do not establish (5.4); this is a bounded comparison with
those passages, not a claim that an exhaustive literature search has been
completed.


---

# Chapter Q. Unconditional covariance bounds and obstructions

## Scope

The target is the following statement for every finite matroid, every reference basis \(C\), and every strictly positive product field \(\rho\):

\[
\Sigma=\operatorname{Cov}(\mathbf1_B)\preceq
L_C:=\sum_{ij:\,C-i+j\text{ a basis}}
a_{ij}(e_j-e_i)(e_j-e_i)^\top,
\qquad a_{ij}=\rho_j/\rho_i.
\tag{Q1}
\]

**This investigation does not prove (Q1), and it does not produce a matroid counterexample to (Q1).** It produces a strengthened unconditional diagonal estimate, an exact obstruction to a proposed standard-Poincare comparison, and an exact demonstration that one-dimensional ultra-log-concavity does not close a stronger radial-monotonicity route. The exact obstruction to the reference-edge chain's spectral gap is reproduced in the same checker.

The distinction matters: none of the failed intermediate inequalities is equivalent to (Q1). The graphic example below already belongs to the class for which the separate determinantal argument proves (Q1). It invalidates a proof route, not the target theorem.


## 1. An unconditional odds bound for each defect coordinate

Let \(q_v\) be the probability that coordinate \(v\) differs from the reference basis:

\[
q_i=\Pr(i\notin B)\quad(i\in C),\qquad
q_j=\Pr(j\in B)\quad(j\notin C).
\]

Let \(s_v=(L_C)_{vv}=\sum_{e\ni v}a_e\).

**Proposition Q2.** Every positive product-weight matroid satisfies

\[
\frac{q_v}{1-q_v}\le s_v,
\qquad
q_v\le\frac{s_v}{1+s_v}.
\tag{Q2}
\]

In particular,

\[
\operatorname{Var}(X_v)\le
\begin{cases}
s_v/(1+s_v)^2,&0\le s_v\le1,\\
1/4,&s_v\ge1.
\end{cases}
\tag{Q3}
\]

**Proof.** Fix \(j\notin C\). For every basis \(B\) containing \(j\), the symmetric basis-exchange axiom supplies an \(i\in C\setminus B\) such that both \(C-i+j\) and \(B-j+i\) are bases. Choose one deterministically. For each fixed label \(i\), the map

\[
B\longmapsto B'=B-j+i
\]

is injective into the bases that do not contain \(j\); its inverse, when present, is \(B=B'-i+j\). Product weights give \(\rho_B=a_{ij}\rho_{B'}\). If \(Z_j\) and \(Z_{\bar j}\) are the weighted sums of bases containing and avoiding \(j\), respectively, summing the marked injection gives

\[
Z_j\le\sum_{i:\,C-i+j\text{ basis}}a_{ij}Z_{\bar j}
=s_jZ_{\bar j}.
\]

This is the first inequality in (Q2). For \(i\in C\), apply symmetric exchange to every basis omitting \(i\), choose a corresponding \(j\in B\setminus C\), and map \(B\) to \(B-j+i\). The same marked-injection argument gives \(Z_{\bar i}\le s_iZ_i\). Loops and coloops have \(q_v=s_v=0\). Finally \(\operatorname{Var}(X_v)=q_v(1-q_v)\); this is increasing up to \(q_v=1/2\), which proves the first line of (Q3), and the universal Bernoulli bound proves the second. \(\square\)

The piecewise qualification is necessary. In \(U_{1,3}\), choose reference element of weight one and the other weights four and three. The weight-four element has \(s_v=4\) and variance \(1/4>4/25\). Thus extending the first line of (Q3) to all \(s_v\) would be incorrect.

This establishes every diagonal of the desired comparison, with explicit slack in the dilute case. It does not bound off-diagonal combinations: diagonal inequalities alone do not imply a Loewner inequality.

## 2. A promising stronger route, with its exact missing step

Fix the matroid, \(C\), and the unscaled positive field. Multiply every nonreference weight by \(t>0\), and write \(\mu_t\), \(\Sigma(t)\), and \(K=|B\setminus C|\). The comparison Laplacian is \(tL_C\).

For \(U=u\cdot X\), differentiation of the finite exponential family gives the exact identity

\[
t\frac{d}{dt}\operatorname{Var}_t(U)
=\mathbb E_t\left[(U-\mathbb E_tU)^2(K-\mathbb E_tK)\right].
\tag{Q4}
\]

Define the symmetric third-moment matrix

\[
T(t)=\mathbb E_t\left[(X-\mathbb E_tX)(X-\mathbb E_tX)^\top
(K-\mathbb E_tK)\right].
\]

Then

\[
\frac{d}{dt}\left(\frac{\Sigma(t)}t\right)
=\frac{T(t)-\Sigma(t)}{t^2}.
\tag{Q5}
\]

Consequently, the assertion

\[
T(t)\preceq\Sigma(t)\quad\text{for every }t>0
\tag{Q6}
\]

would prove (Q1): the already-established small-\(t\) expansion gives \(\Sigma(t)/t\to L_C\), and (Q5) would make that matrix function decreasing. This is only a **sufficient stronger assertion**; failure of (Q6) would not by itself refute (Q1).

No proof of (Q6) for all matroids was found in this investigation. Finite numerical diagnostics, including the positive-correlation binary matroid \(S_8\), did not locate its failure. Those diagnostics use floating-point matrix calculations and are not certificates of this universal assertion. They were stopped; no further search count is being used as evidence of truth.

### Why scalar ultra-log-concavity does not supply the missing inequality

Consider the positive integer coefficient sequence

\[
(A_0,\ldots,A_6)
=(1,6000,15000000,2000000,150000,6000,100).
\tag{Q7}
\]

Its binomial-normalized sequence is

\[
\left(\frac{A_k}{\binom6k}\right)_{k=0}^6
=(1,1000,1000000,100000,10000,1000,100),
\]

whose consecutive ratios are \(1000,1000,1/10,1/10,1/10,1/10\). Hence the sequence is ultra-log-concave, with no internal zeros. In the usual bivariate characterization, the homogeneous polynomial \(\sum_k A_kx^{6-k}y^k\) is Lorentzian. The characterization is part of the established Lorentzian theory; see Brändén–Huh, *Lorentzian polynomials*, [Annals of Mathematics 192 (2020), 821–891](https://doi.org/10.4007/annals.2020.192.3.4).

Let \(\Pr(K=k)=A_k/\sum_jA_j\). Exact rational calculation gives

\[
\kappa_3(K)-\operatorname{Var}(K)
=\frac{4526620726758000}{3797810623538047871}>0.
\tag{Q8}
\]

Thus a proof of (Q6) using only the ultra-log-concavity of the defect-count sequence would be invalid. **No realization of (Q7) as the defect law of a product-weight matroid is claimed.** This example is neither a matroid counterexample nor a disproof of a stronger multivariate mechanism using additional matroid structure.

The actual missing step is an all-direction third-moment inequality exploiting that additional structure. The familiar log-concavity statement in the original positive variables gives a second-order upper bound by marginal diagonal matrices; it supplies no established implication to (Q6) here.

## 3. Exact failure of a standard down-up comparison

Let \(Z=\sum_B\rho_B\). For an independent \((r-1)\)-set \(S\), let

\[
J(S)=\{j:\,S+j\text{ is a basis}\},\quad
W_S=\sum_{j\in J(S)}\rho_j,\quad
\bar u_S=\frac1{W_S}\sum_{j\in J(S)}\rho_ju_j.
\]

The down-up generator which removes each element at rate one and then refills proportionally to the field has, on linear statistics, Dirichlet matrix \(H\) defined by

\[
u^\top Hu
=\frac1Z\sum_{|S|=r-1}\rho_S
\sum_{j\in J(S)}\rho_j(u_j-\bar u_S)^2.
\tag{Q9}
\]

The known all-matroid down-up gap gives \(\Sigma\preceq H\), with this rate normalization. This follows from the established strong-log-concavity/high-dimensional-walk theory of Anari–Liu–Oveis Gharan–Vinzant, [Annals of Mathematics 199 (2024), 259–299](https://doi.org/10.4007/annals.2024.199.1.4). It is tempting to finish by asserting \(H\preceq L_C\). The following **graphic** example shows that assertion is false.

Take the wheel with a hub and four rim vertices. Label its four spokes \(0,1,2,3\), and its consecutive rim edges \(4,5,6,7\). Reduced binary incidence columns are

\[
(1,2,4,8,3,6,12,9),
\]

where each integer denotes its four-bit column. Choose

\[
C=\{0,1,2,6\},\qquad
\rho=(8,8,8,1,1,1,1,1),\qquad
u=(-1,1,0,0,0,0,0,0).
\]

There are 45 spanning-tree bases and \(Z=2740\). Direct summation in (Q9) and the definition of \(L_C\) yields

\[
u^\top Hu=\frac{3373118}{6442425},\qquad
u^\top L_Cu=\frac12,
\]

so that

\[
u^\top(H-L_C)u=\frac{303811}{12884850}>0.
\tag{Q10}
\]

The actual variance is

\[
u^\top\Sigma u=\frac{140914}{469225}<\frac12.
\tag{Q11}
\]

Thus the standard Poincare intermediate is too large in this direction even though the desired target comparison holds. A different transport/Dirichlet comparison would have to recover information lost in the step \(\Sigma\preceq H\); it cannot simply reuse (Q9) and claim direct domination.

## 4. The other exchange-chain shortcut also remains invalid

A reference-edge-chain calculation gives an exact Fano example for the chain restricted to reference fundamental edges, with forward rates \(a_{ij}\) and reverse rates one. With reference column labels \(\{3,5,7\}\), reference weights one, and other weights \(t\), its explicit non-linear statistic satisfies

\[
\frac{\mathcal E(f,f)}{\operatorname{Var}(f)}=\frac{10}{t+5}.
\tag{Q12}
\]

**Proof of (Q12).**

The nonzero vectors of \(\mathbb F_2^3\) are labeled by the integers
\(1,\ldots,7\) through their binary coordinates. A triple of distinct
labels is a Fano basis exactly when their bitwise sum \(i\oplus j\oplus k\)
is nonzero. Write \(124\) for \(\{1,2,4\}\), and similarly for the other
triples. Define

\[
\begin{aligned}
\mathcal B_+&=\{124,127,147,234,245,247\},\\
\mathcal B_-&=\{125,126,156,236,256,267\},\\
f(B)&=\begin{cases}1,&B\in\mathcal B_+,\\
-1,&B\in\mathcal B_-,\\0,&\text{otherwise}.\end{cases}
\end{aligned}
\]

All twelve displayed triples satisfy the basis criterion. With
\(C=357\), put \(k(B)=|B\setminus C|\). The weight of \(B\) is \(t^{k(B)}\).
The statistic is not affine-linear in the basis indicator: the indicator
sums for \(124+135\) and \(125+134\) agree, whereas the corresponding
sums of \(f\) are \(1\) and \(-1\).
The fundamental edges are the pairs \((i,j)\) with \(i\in C\),
\(j\notin C\) for which \(C-i+j\) passes the same triple test.
The following finite table follows by listing the \(\binom73=35\)
triples and applying that test. Its last column sums
\((f(B-i+j)-f(B))^2\) over valid forward transitions from bases at level
\(k\), restricted to these fundamental edges.

| \(k\) | Number of bases | Number in \(\mathcal B_+\) | Number in \(\mathcal B_-\) | Forward squared-jump sum |
|---:|---:|---:|---:|---:|
| 0 | 1 | 0 | 0 | 0 |
| 1 | 9 | 0 | 0 | 20 |
| 2 | 15 | 5 | 5 | 0 |
| 3 | 3 | 1 | 1 | 0 |

The twenty nonzero jumps in the last column all have squared size one.
Each forward transition from level \(k\) has unnormalized conductance
\(t^{k+1}\). Detailed balance pairs it with its reverse transition;
the factor \(1/2\) in the Dirichlet form therefore leaves one copy of
each forward conductance. The table gives the exact polynomial identities

\[
\begin{aligned}
Z(t)&=1+9t+15t^2+3t^3,\\
Z(t)\mathbb E_t f&=0,\\
Z(t)\operatorname{Var}_t(f)&=Z(t)\mathbb E_t f^2=10t^2+2t^3,\\
Z(t)\mathcal E_{\mathrm{ref},t}(f,f)&=20t^2.
\end{aligned}
\]

The variance is positive for every \(t>0\); division proves (Q12) on
that entire range. The program `check_fano_all_t.py` independently
reproduces the coefficient table and lists all twenty nonzero forward
jumps using integer arithmetic. The finite polynomial identities, together
with the specified statistic and rates, are the proof of the all-\(t\)
claim; no extrapolation from a single parameter value is used.

The chain therefore cannot have a field-uniform spectral gap at least one. At \(t=10\), the exact variance is \(3000/4591\) and the exact Dirichlet energy is \(2000/4591\), giving gap upper bound \(2/3\). This particular obstruction concerns non-linear functions; it does not exclude a separate inequality restricted to linear statistics, and it does not exclude a small-activity gap theorem with explicit assumptions.

## 5. Finite verification and remaining question

The program `unconditional_upper_checks.py` uses only the Python standard library.

It enumerates the Fano and wheel bases by exact binary rank and evaluates all displayed certificate quantities using `fractions.Fraction`. It also checks every log-concavity inequality for (Q7) and the exact positive difference (Q8). It does not use eigenvalue approximations, randomized tests, numerical tolerances.

The results of this chapter are the elementary marked-injection odds estimate (Q2)--(Q3), together with rigorous exclusion of these specific routes. The full all-matroid comparison (Q1) remains unresolved. The second-order local theorem in Chapter R remains valid, but does not supply a dimension-uniform or all-field conclusion. Neither these obstruction certificates nor the finite checks prove the stronger all-matroid small-spectral-activity covariance comparison.

A proof of the unresolved comparison must control cross-directions beyond diagonal odds, and must avoid both the false reference-chain gap and the false standard-down-up matrix comparison. The radial approach reduces that task to the concrete unproved inequality (Q6), with the exact limitation of scalar ultra-log-concavity already exposed.


---

# Chapter N. Full relative covariance approximation at every positive field

## Scope and external dependencies

The object of this chapter is the **entire finite-parameter covariance
matrix**, rather than only its small-temperature exponents or selected leading
coefficients.

The main theorem uses the following external algorithmic and sampling inputs:

1. The down-up chain for a positively weighted matroid basis distribution is
   reversible, positive semidefinite, and has spectral gap at least the inverse
   rank. The gap theorem is due to Anari--Liu--Oveis Gharan--Vinzant [ALOV].
2. Weighted common bases of two oracle matroids admit an FPRAS, as stated in
   Chen--Liu, arXiv:2610.06724v2, Corollary C.2 [CL]. Its rational bit model is
   supplied by their Remark A.4. This 2026 preprint theorem is explicitly an
   external dependency; this note neither proves it nor claims it as an original
   counting result. A sampler is derived below by ordinary self-reduction with
   an explicit error budget.
3. Anchoring a walk at a sampled edge, extending it in both directions, and
   weighting its endpoints by the sum of the edge scores is the established
   random-walk sparsification construction of Jindal--Kolev--Peng--Sawlani
   [JKPS, Lemma 7 and Algorithm 2], following Cheng et al. [CCLPT]. Neither
   that construction nor its change-of-measure identity is new here.

The proposed addition is an oracle-efficient covariance approximation for the
matroid law: adjacent-basis intersection counts supply a polynomial-factor
envelope on the low-dimensional observable space, and this makes the known
walk-sampling construction implementable without enumerating its exponential
state graph. The proof controls its PSD matrix error in that observable space
and gives the full rational-input reduction. Every algebraic identity below
concerns the original product-weight basis law.

No assertion is made here that the earlier reference-basis inequality
`Sigma <= L_C` has been proved. The new envelope sums over exchanges at all
bases and is a different matrix. Nor does the finite-parameter algorithm by itself
give a bit-polynomial algorithm for all asymptotic leading constants along an
arbitrary binary-encoded rational energy ray: a temperature substitution may
require superpolynomially many bits. The present theorem does not remove that limitation.

## 1. Main finite-parameter theorem

Let M be a matroid of rank r on E={1,...,n}, given by an independence oracle.
Let q_i be strictly positive rational numbers given in binary. Write

\[
 q_B=\prod_{i\in B}q_i,\qquad
 Z=\sum_{B\in\mathcal B(M)}q_B,\qquad
 \pi(B)=q_B/Z,\qquad X(B)=\mathbf 1_B,
 \qquad \Sigma=\operatorname{Cov}_\pi X.
\tag{N1}
\]

Let V be the span of all basis differences and d=dim V. Its orthogonal
complement is the exact kernel of Sigma. It is computable from one basis and
its fundamental exchange graph; equivalently one may take the span of all
feasible basis-exchange directions. A basis is found greedily, and its
fundamental graph is constructed using at most r(n-r) independence tests.
The span of this graph's edge vectors is V. Deterministic coordinates cause
no difficulty. If d=0, return the zero matrix and the empty positive spectrum;
in particular the rank-zero, full-rank, and unique-basis cases terminate here.

**Theorem N1 (relative covariance approximation, all positive fields).**
Using [ALOV] and [CL] as the external inputs specified above, there is a
randomized algorithm which, for rational 0< epsilon<1/2 and 0< zeta<1/2,
returns a rational positive-semidefinite matrix S such that, with probability
at least 1-zeta,

\[
 (1-\epsilon)\Sigma\preceq S\preceq(1+\epsilon)\Sigma.
\tag{N2}
\]

Its running time, number of independence-oracle queries, random-bit use,
and output encoding length are polynomial in n, the input bit length,
epsilon^{-1}, and log(zeta^{-1}). The bound has no polynomial dependence on
the reciprocal of a smallest positive covariance eigenvalue, a smallest
nonzero marginal variance, or a rare-basis probability. Every output is
rational PSD and has range contained in V; a recognized failed run returns
zero. On the successful event, ker S=ker Sigma exactly. No rank decision is
made by thresholding an approximate numerical eigenvalue.

The statement is an oracle-model complexity theorem. It does not assert that
the high-degree external FPRAS has been implemented or is practically fast.

**Corollary N2 (all linear information and spectra).** The same output gives
simultaneous relative control of the variance of every real linear statistic,
and of every covariance matrix A Sigma A^T for a supplied rational linear map A.
On the common range V,

\[
 (1+\epsilon)^{-1}\Sigma^+
 \preceq S^+\preceq(1-\epsilon)^{-1}\Sigma^+.
\tag{N3}
\]

Every ordered positive eigenvalue of S approximates its counterpart in Sigma
within the factors 1-epsilon and 1+epsilon. Delete deterministic coordinates and put
D=diag(Sigma), D_S=diag(S). The positive generalized eigenvalues of (S,D_S)
approximate every positive eigenvalue of the variance-normalized covariance
R=D^{-1/2}Sigma D^{-1/2}, simultaneously, within the factors

\[
 \frac{1-\epsilon}{1+\epsilon}
 \quad\hbox{and}\quad
 \frac{1+\epsilon}{1-\epsilon}.
\tag{N4}
\]

Thus requesting a suitably smaller matrix tolerance yields any desired
relative accuracy for the full normalized spectrum, including arbitrarily
small positive modes at the supplied finite field.

*Proof of the corollary.* Congruence preserves the order in (N2). Inversion
reverses it on V, and both matrices vanish on V^perp. The ordinary and
generalized Rayleigh min--max principles give the spectral claims, since each
diagonal entry also satisfies the same relative bounds. The normalized kernels
need not be represented by identical Euclidean vectors; using the generalized
eigenvalue pairs avoids that erroneous identification. Polynomial-bit numerical
linear algebra is justified in Section 8. \(\square\)

## 2. A countable envelope for the down-up energy

For an independent (r-1)-set S, let

\[
 J(S)=\{i\notin S:S+i\in\mathcal B(M)\},\qquad
 W_S=\sum_{i\in J(S)}q_i.
\tag{N5}
\]

The down-up chain P drops a uniformly chosen element of a basis and resamples
an extension of the remaining set S proportionally to q_i. For different
bases B=S+i and B'=S+j,

\[
 \pi(B)P(B,B')=\frac{q_Sq_iq_j}{rZW_S}.
\tag{N6}
\]

This formula proves reversibility. Positive semidefiniteness of P follows
without an additional theorem: under the joint stationary experiment which
draws a basis and then uniformly removes an element, the transition is the
composition of a conditional-expectation operator with its adjoint. The
nontrivial spectral-gap input is [ALOV], namely gap(P)>=1/r.

Define the rate-r Dirichlet matrix

\[
 H=\frac r2\sum_{B,B'}\pi(B)P(B,B')
       (X(B')-X(B))(X(B')-X(B))^\top.
\tag{N7}
\]

Applying the spectral gap to centered linear functions and using 0<=P<=I
gives

\[
 \Sigma\preceq H\preceq r\Sigma.
\tag{N8}
\]

For i< j put b_ij=e_j-e_i and define

\[
 \mathcal S_{ij}=
 \{S\subseteq E\setminus\{i,j\}:|S|=r-1,\ S+i,S+j\in\mathcal B(M)\},
 \qquad Z_{ij}=\sum_{S\in\mathcal S_{ij}}q_S.
\tag{N9}
\]

Empty sums are zero. Each nonempty family in (N9) is exactly the set of
common bases of the rank-(r-1) restrictions
\((M/i)\setminus j\) and \((M/j)\setminus i\).
If i or j is a loop, the family is empty; after excluding that case, when
one restriction has smaller rank the family is empty. Their independence
oracles are obtained from the original oracle using contraction and deletion;
for nonloop i, testing a set S in M/i amounts to testing S+i in M. Rank and
common-base feasibility can be checked exactly in polynomial time. This also
handles loops, coloops, r=1, and the rank-zero common basis consisting of the
empty set.

Define the explicit graph Laplacian

\[
 G=\sum_{i< j} c_{ij}b_{ij}b_{ij}^{\top},
 \qquad c_{ij}=\frac{\min(q_i,q_j)Z_{ij}}Z.
\tag{N10}
\]

**Proposition N3 (polynomial covariance envelope).** For all positive fields,

\[
 \Sigma\preceq H\preceq G
 \preceq (n-r+1)H\preceq r(n-r+1)\Sigma.
\tag{N11}
\]

In particular G has exactly the same kernel as Sigma. Its positive edge
coefficients admit simultaneous relative approximation by polynomially many
calls to the known weighted common-base FPRAS. The count Z is the same
primitive applied to the identical pair (M,M). It is not the Laplacian
attached to one reference basis.

*Proof.* Fix S, abbreviate m=|J(S)| and use coordinates on J(S). The
contribution before multiplication by q_S/Z to H is the categorical energy

\[
 H_S=\operatorname{diag}(q)-qq^\top/W_S
     =\frac1{W_S}\sum_{i< j\in J(S)}q_iq_j b_{ij}b_{ij}^\top.
\tag{N12}
\]

The corresponding contribution to G is
\(G_S=\sum_{i< j\in J(S)}\min(q_i,q_j)b_{ij}b_{ij}^\top\).
Since q_iq_j/W_S<=min(q_i,q_j), H_S<=G_S.

For the upper comparison, put A_t={i in J(S):q_i>=t}. The elementary
layer-cake identity gives

\[
 u^\top G_Su
 =\int_0^\infty\sum_{i< j\in A_t}(u_i-u_j)^2\,dt.
\tag{N13}
\]

Let a=(sum_i q_i u_i)/W_S. For every finite A,

\[
 \sum_{i< j\in A}(u_i-u_j)^2
 =|A|\sum_{i\in A}(u_i-a)^2
       -\left(\sum_{i\in A}(u_i-a)\right)^2
 \le m\sum_{i\in A}(u_i-a)^2.
\tag{N14}
\]

Integration gives u^T G_S u<=m sum_i q_i(u_i-a)^2=m u^T H_S u.
Every J(S) has at most n-r+1 elements. Sum over S with weights q_S/Z and
use (N8). The counting representation is (N9). \(\square\)

The constants in (N11) serve only to bound the algorithm's polynomial cost.
They do not assert a sharp universal covariance inequality. The comparison
does not require negative correlation, a determinantal representation, a
small activity parameter, or a fixed-size ground set.

## 3. The general reversible-path identity

The following lemma restates the established anchored-walk sampling identity
in a form suited to a low-dimensional vector observable, and proves the
relative matrix bound needed by the matroid application. In [JKPS, Lemma 7],
take state-graph conductance c(s,t)=pi(s)P(s,t) and edge score
w(s,t)ell(s,t)/c(s,t). Its distribution is exactly (N16)--(N19), with the
ordered-edge factor two included in our normalization. The endpoint inverse
score in (N17) is the same importance-weight construction used in their
Algorithm 2. These sampling identities are credited to that work. Here the
analysis and implementation use the observable frame G, not a resistance
oracle or an explicit sparsifier on all matroid-basis states.

**Lemma N4 (edge-anchored paths).** Let P be a reversible Markov chain on a
finite state space with strictly positive stationary distribution pi, with
0<=P<=I and gap(P)>=gamma>0. Let x(s) be a real vector observable, let Sigma
be its stationary covariance of rank d>0, and let V be the span of its
differences. Suppose symmetric nonnegative weights w(s,t) vanish unless
P(s,t)>0 and x(s) differs from x(t), and satisfy, on every such transition,

\[
 w(s,t)\ge a\pi(s)P(s,t),\qquad
 G=\frac12\sum_{s,t}w(s,t)(x(t)-x(s))(x(t)-x(s))^\top
 \preceq K\Sigma
\tag{N15}
\]

for some a>0 and K< infinity. Suppose G has range V. Set
ell(s,t)=(x(t)-x(s))^T G^+(x(t)-x(s)). Choose an ordered transition with
probability

\[
 \eta(s,t)=\frac{w(s,t)\ell(s,t)}{2d}.
\tag{N16}
\]

Choose an index j uniformly from {0,...,T-1}, place this edge at positions
j,j+1, and simulate P backward for j steps and forward for T-j-1 steps.
Backward simulation uses P itself by reversibility. For the resulting path
omega=(s_0,...,s_T), define

\[
 R(\omega)=\frac1{2dT}
  \sum_{k=0}^{T-1}
  \frac{w(s_k,s_{k+1})}{\pi(s_k)P(s_k,s_{k+1})}
  \ell(s_k,s_{k+1}),
 \qquad
 Y(\omega)=\frac{(x(s_T)-x(s_0))(x(s_T)-x(s_0))^\top}{2R(\omega)}.
\tag{N17}
\]

Zero-difference steps contribute zero to the sum; the sampled anchor ensures
R>0. Then

\[
 \mathbb E Y=M_T,
 \quad (1-(1-\gamma)^T)\Sigma\preceq M_T\preceq\Sigma,
 \quad 0\preceq Y\preceq\frac{dT^2}{a}G
                   \preceq\frac{KdT^2}{a}\Sigma.
\tag{N18}
\]

*Proof.* The edge probabilities in (N16) sum to one because
\(\tfrac12\sum w\ell=\operatorname{tr}(G^+G)=d\).
Let p(omega)=pi(s_0)prod_k P(s_k,s_{k+1}) be the stationary path law.
Conditioning this law on its j-th ordered transition makes its prefix a
reversed P-chain and its suffix a forward P-chain. Hence the proposal law Q
satisfies, for every path of positive stationary probability,

\[
 \frac{Q(\omega)}{p(\omega)}
 =\frac1T\sum_{j=0}^{T-1}
   \frac{\eta(s_j,s_{j+1})}{\pi(s_j)P(s_j,s_{j+1})}=R(\omega).
\tag{N19}
\]

Paths with no observable-changing edge have zero endpoint difference and
contribute zero to the target moment, so omitting them is harmless. Therefore

\[
 \mathbb E_QY
 =\tfrac12\mathbb E_p[(x(s_T)-x(s_0))(x(s_T)-x(s_0))^\top]=M_T.
\tag{N20}
\]

For a centered scalar observable f=u^T(x-E_pi x),
\(u^T M_Tu=\langle f,(I-P^T)f\rangle_\pi\).
The stated spectral assumptions imply
0<=< f,P^T f><=(1-gamma)^T < f,f>, proving the middle claim of (N18).

Write v_k=x(s_{k+1})-x(s_k). Cauchy--Schwarz in the G^+ seminorm gives

\[
 \left\|G^{+1/2}\sum_k v_k\right\|^2
 \le T\sum_k\ell(s_k,s_{k+1}).
\tag{N21}
\]

By (N15), R>=a sum_k ell/(2dT). The sole nonzero eigenvalue of
G^{+1/2}YG^{+1/2} is therefore at most dT^2/a. Both sides vanish on
V^perp, giving the full Loewner inequality. \(\square\)

The estimate depends on path length and rank, not on the rarity of the chosen
edge or endpoints. It also avoids a spectral-resolvent estimator with signed
summands. The PSD property of every Y will make approximate normalizers easy
to handle. A reversible chain with possible negative eigenvalues can be
lazified first; the lemma is stated for the directly applicable PSD case.

## 4. Specialization and an exactly computable path weight

Use G from (N10), and for an ordered exchange B=S+i, B'=S+j define

\[
 w(B,B')=q_S\min(q_i,q_j)/Z.
\tag{N22}
\]

Then the matrix in (N15) is exactly G, and

\[
 \frac{w(B,B')}{\pi(B)P(B,B')}
 =\frac{rW_S}{\max(q_i,q_j)}\ge r.
\tag{N23}
\]

Here a=r, K=r(n-r+1), and gamma=1/r. The edge law (N16) can be sampled by:

1. choose i< j with probability c_ij ell_ij/d;
2. choose one of the two orientations uniformly;
3. sample S in S_ij with probability q_S/Z_ij;
4. use the ordered bases S+i,S+j.

For a path define S_k=B_k intersect B_{k+1} at each nonself transition, and
let i_k,j_k be its two exchanged elements. Then

\[
 R(\omega)=\frac r{2dT}
   \sum_{k:\,B_k\ne B_{k+1}}
     \frac{W_{S_k}\ell_{i_kj_k}}{\max(q_{i_k},q_{j_k})}.
\tag{N24}
\]

All terms can be evaluated by rational arithmetic and independence-oracle
queries. No probability of a rare full basis needs to be estimated. Lemma N4
gives the sharper pathwise statement

\[
 0\preceq Y\preceq\frac{dT^2}{r}G
          \preceq d(n-r+1)T^2\Sigma.
\tag{N25}
\]

Equations (N22)--(N25) initially assume exact counts. The next section removes
that assumption without treating an approximate density as if it were exact.

## 5. Relative count errors cause relative matrix bias

Fix a small parameter 0< theta<1/100. Obtain estimates satisfying

\[
 (1-\theta)Z\le\widehat Z\le(1+\theta)Z,
 \qquad
 (1-\theta)Z_{ij}\le\widehat Z_{ij}\le(1+\theta)Z_{ij}
\tag{N26}
\]

simultaneously for every nonempty S_ij. Empty supports are determined exactly.
Let

\[
 \widehat c_{ij}=\min(q_i,q_j)\widehat Z_{ij}/\widehat Z,
 \qquad \widehat G=\sum_{i< j}\widehat c_{ij}b_{ij}b_{ij}^\top,
 \qquad \widehat\ell_{ij}=b_{ij}^\top\widehat G^+b_{ij}.
\tag{N27}
\]

All these quantities can be taken to be exact rational numbers once the
FPRAS outputs have been produced. Put alpha=(1+theta)/(1-theta). Positivity
and exact support yield

\[
 \alpha^{-1}G\preceq\widehat G\preceq\alpha G,
 \qquad\ker\widehat G=\ker G,
 \qquad\sum_{i< j}\widehat c_{ij}\widehat\ell_{ij}=d.
\tag{N28}
\]

Choose pairs with probabilities
\(\widehat c_{ij}\widehat\ell_{ij}/d\), orientations uniformly, and, for the
moment, sample S with its exact conditional law q_S/Z_ij. Generate anchored
paths as before. Use the **computable** weight

\[
 \widehat R(\omega)=\frac r{2dT}
 \sum_{k:\,B_k\ne B_{k+1}}
    \frac{W_{S_k}\widehat\ell_{i_kj_k}}
         {\max(q_{i_k},q_{j_k})},
 \qquad
 \widehat Y(\omega)=\frac{\Delta X\Delta X^\top}{2\widehat R(\omega)}.
\tag{N29}
\]

**Lemma N5 (normalizer robustness).** Conditional on all count estimates
obeying (N26), the exact-conditional-sampler proposal satisfies

\[
 \alpha^{-1}M_T\preceq\mathbb E\widehat Y\preceq\alpha M_T,
 \qquad
 0\preceq\widehat Y\preceq\frac{dT^2}{r}\widehat G
       \preceq\alpha d(n-r+1)T^2\Sigma.
\tag{N30}
\]

*Proof.* Write
\(\widehat A=\sum_{i< j}\min(q_i,q_j)\widehat Z_{ij}\widehat\ell_{ij}
=d\widehat Z\).
The actual proposal-to-stationary density ratio is

\[
 \frac{Q_{\rm act}(\omega)}{p(\omega)}
 =\frac{rZ}{2\widehat A T}
 \sum_{k:\,B_k\ne B_{k+1}}
   \frac{\widehat Z_{i_kj_k}}{Z_{i_kj_k}}
   \frac{W_{S_k}\widehat\ell_{i_kj_k}}
        {\max(q_{i_k},q_{j_k})}.
\tag{N31}
\]

Dividing by (N29) gives Z/hat Z times a positive weighted average of
hat Z_ij/Z_ij. This ratio lies in [alpha^{-1},alpha] pointwise. Multiplying
each PSD endpoint outer product by that scalar and summing against p proves
the expectation inequality. The pathwise proof (N21) applies verbatim with
hat G, and W_S>=max(q_i,q_j) gives the remaining bounds. \(\square\)

This argument is not an additive-total-variation estimate for an unbounded
importance weight. It is a pointwise multiplicative calculation, made possible
by retaining the positive matrix estimator.

## 6. A fully specified conditional sampling reduction

Weighted common bases are closed under the contractions and deletions needed
by a sequential self-reduction. At a partial decision, suppose A has already
been included and D excluded. The remaining family is that of common bases
of the two contractions by A followed by deletion of D. The common product
factor q_A cancels. Both matroids have the same residual rank whenever the
conditional family is nonempty.

For the next element e, test feasibility of the include and exclude branches
exactly by the polynomial independence-oracle matroid-intersection algorithm.
If only one branch is feasible, take it. If both are feasible, let
Z_1,Z_0 be their positive remaining weighted counts, with q_e included in
Z_1. Approximate each to relative accuracy xi and use
hat p=hat Z_1/(hat Z_0+hat Z_1). On the good estimation event,
|hat p-p|<=3xi for xi<=1/4. The count FPRAS is amplified by the ordinary
scalar median trick when a smaller per-call failure probability is required.
If a routine produces a nonpositive or invalid estimate for a branch already
known to be nonempty, return an arbitrary exact feasible completion found by
matroid intersection. This exceptional fallback is charged to that routine's
failure event. Every possible output is consequently a valid common basis,
including outcomes of an inaccurate but positive count estimate.

For a target total-variation tolerance tau, take xi=tau/(24n), give each
count call failure budget tau/(16n), and simulate each Bernoulli probability
with error at most tau/(8n). There are at most 2n calls and n decisions.
The probability of any count failure is at most tau/8, and coupling the
successive choices on the complementary event costs at most
3n xi+tau/8<=tau/4. Thus the final law is within tau of the exact weighted
common-base law, with slack. All runs have polynomial length in the input,
n, and tau^{-1}. No lower bound on a branch probability is required: absolute
error in a small branch is enough for this TV guarantee.

Contraction/deletion oracles are polynomial-time wrappers around the two
original oracles. At most n positive rational input weights are multiplied
in an evaluation oracle, so their bit length is polynomial. The logarithmic
weight range is bounded by O(nB) if each input numerator and denominator has
at most B bits. These are precisely the rational-input hypotheses needed to
invoke [CL, Remark A.4] rather than silently identifying arithmetic complexity
with bit complexity.

For finite categorical choices in the down-up chain, pair selection, and the
anchor position, use a sufficiently fine dyadic uniform draw and exact rational
cumulative thresholds. With m categories the TV discrepancy is at most
m times the grid spacing. This gives deterministically bounded polynomial-bit
simulation without an unbounded rejection loop.

## 7. Concentration and logarithmic failure amplification

First construct one run with a fixed success probability at least 3/4. Let
0< a<1/8 be its desired matrix error. Set

\[
 \theta=a/100,\qquad
 T=\left\lceil r\log(100/a)\right\rceil,
 \qquad k=n-r+1.
\tag{N32}
\]

For r=1 the nonconstant eigenvalues of P are zero; the same choice of T is
valid. In all cases (1-1/r)^T<=a/100, interpreting the r=1 case directly.
Therefore (N30) puts E hat Y between (1-a/10)Sigma and (1+a/10)Sigma.
The constants leave ample slack; for a<1/8, alpha-1<3theta.

Conditional on the good initial count estimates, take independent anchored
path samples. In the Sigma-whitened range V, each summand is PSD and bounded
by alpha d k T^2 I, while its expectation is uniformly close to I.
The standard PSD matrix Chernoff inequality [Tropp] therefore implies

\[
 m=C\,d k T^2 a^{-2}\log(40(d+1))
\tag{N33}
\]

samples suffice, for a universal numerical C, to put their mean within
(1+-a)Sigma with conditional failure probability at most 1/20. For example,
one may use the next larger integer with C=10000. This is deliberately not a
runtime optimization. To apply Chernoff with a nonidentity mean, whiten by
E hat Y; the resulting summands have norm at most 2 d k T^2 and mean I.
The two Chernoff tails at relative deviation a/4 have total probability at
most 2d exp(-m a^2/(96 d k T^2)); this follows, for instance, from
[Tropp, Theorem 1.1] and the usual scalar bounds on its exponential factors.
The choice C=10000 is more than sufficient for probability 1/20. Combining
this a/4 deviation with the a/10 bias is stronger than the stated a guarantee.

Allocate failure probability 1/20 to all initial normalizer estimates.
Use the self-reduction of Section 6 with per-path conditional-law tolerance
at most 1/(200m). Approximate all remaining categorical choices so that their
total per-path simulation error is at most 1/(200m). By sequential coupling,
the joint m-path sample can be coupled to the ideal proposal sample with
failure probability at most 1/100. Thus the actual bounded-time run succeeds
with probability above 3/4. The tolerances have inverse-polynomial size in
n and a. Conditional sampler accuracy is not secretly required to be
exponentially small in a field parameter.

There is a subtle failure-parameter issue: directly making the conditional
TV error zeta/m through this elementary self-reduction can cost polynomial
time in zeta^{-1}. The following amplification avoids that loss.

Run the constant-success procedure independently
L=ceil(32 log(2/zeta)) times at accuracy a=epsilon/8. Let S_1,...,S_L be its
rational PSD outputs, treating every recognized failed run as zero, and put
rho=(1+a)/(1-a). Call two outputs compatible if

\[
 \rho^{-1}S_i\preceq S_j\preceq\rho S_i.
\tag{N34}
\]

Use exact rational PSD tests, and return any S_i compatible with strictly
more than half the outputs, counting itself. If none exists, return zero
with a failure flag.
With probability at least 1-zeta, more than half the runs are good: Hoeffding's
bound makes the probability of at most L/2 good runs at most exp(-L/8)< zeta.
Every two good matrices satisfy (N34), so a
valid choice exists. Any chosen matrix has a good compatible neighbor, because
two subsets of size greater than L/2 intersect. Consequently its bounds
relative to Sigma are

\[
 \frac{(1-a)^2}{1+a}\Sigma
 \preceq S_i\preceq
 \frac{(1+a)^2}{1-a}\Sigma.
\tag{N35}
\]

For a=epsilon/8 and epsilon<1/2 these lie inside (1+-epsilon)Sigma.
This proves the log(zeta^{-1}) dependence and Theorem N1.

Exact support recovery can be done once before the repetitions. A failed
normalizer routine returning a nonpositive or invalid value on a known
positive support is recognized as a failed run and replaced by a zero
candidate. With positive normalizer estimates, hat G always has the correct
kernel, regardless of their accuracy; every generated basis difference lies
in V, so every candidate is PSD and has range contained in V. A singular or
otherwise incorrect candidate need not be
recognized in isolation: on the majority-good event it cannot pass the
compatibility rule unless it has the required relative matrix bounds.

## 8. Bit complexity and eigenvalue output

All matrices used by the algorithm have rational entries. A positive rational
weighted graph Laplacian can be grounded once per connected component; its
grounded inverse gives every effective resistance by rational linear algebra.
No floating-point rank threshold or square-root matrix is used to choose the
proposal. The covariance square roots in the analysis are not algorithmic
operations. Standard determinant bounds show that solving an n-by-n rational
system with polynomial-bit input produces polynomial-bit rationals.

Each path has T polynomially many steps. Its weight (N29), endpoint vector,
and rational rank-one output have polynomial bit length. Summing polynomially
many such outputs increases encoding length by at most the sum of their
denominator lengths, still polynomial. Exact PSD compatibility tests may be
implemented by rational symmetric elimination with zero-pivot handling, or
standard exact symmetric-matrix sign determination. Their cost is polynomial.

For clarity, very small positive eigenvalues do not force exponentially many
*bits*. If 2^{-B}<=q_i<=2^B then every basis has
pi(B)>=2^{-n-2rB}. Fix one reference basis C and its fundamental exchange graph.
The pairwise covariance identity yields

\[
 \Sigma\succeq
 \sum_{ij:\,C-i+j\in\mathcal B(M)}
   \pi(C)\pi(C-i+j)b_{ij}b_{ij}^\top.
\tag{N36}
\]

A path bound on each connected component of the unweighted fundamental graph
puts its smallest positive Laplacian eigenvalue at least 1/n^2. Hence the
smallest positive covariance eigenvalue is at least
2^{-2n-4rB}/n^2. This conservative bound is used only for numerical precision,
not for sample complexity. It supplies polynomial bit precision for relative
eigenvalue intervals and inverse computations. Similar diagonal and
generalized-eigenvalue bounds justify the normalized spectral output.

## 9. Contribution and limits

The Foundation and Chapters III–IV compute covariance powers from local
exchange geometry, approximate positive-layer conductances and decaying
unnormalized leading coefficients, and prove fixed-support limiting
experiments. Those are separate results with their stated hypotheses.

The additional assertion here is an all-field, all-direction **relative
matrix approximation algorithm** for every oracle matroid with positive
rational product weights. It simultaneously controls directions whose
variance can be exponentially small in the field encoding length. Its two
steps are different from merely differentiating a partition-function FPRAS:

* the common-extension counts construct G, a polynomial-factor PSD envelope;
* the established anchored-walk sampling rule [JKPS], applied with that
  observable-space envelope, yields a bounded positive estimator of the
  stationary covariance itself without constructing the full state graph.

An additive approximation to entries or to derivatives of log Z would not
give (N2) when a mode is extremely small. A relative approximation to G alone
would only give the polynomial distortion (N11), not (N2). Both distinctions
are used by the proof.

The result inherits the existing matroid chain gap, common-base counting,
self-reduction, anchored-walk sparsification sampling, effective-resistance
algebra, and matrix concentration. It
does not solve counting common bases anew; does not prove the single-reference
unconditional upper bound; does not assert a uniform small-temperature
remainder for binary-encoded energy rays; and does not provide a new theorem
for arbitrary atom-weighted polymatroids.

## References and reading record

**[ALOV]** N. Anari, K. Liu, S. Oveis Gharan, C. Vinzant, *Log-concave
polynomials II: High-dimensional walks and an FPRAS for counting bases of a
matroid*, Annals of Mathematics 199(1) (2024), 259--299,
DOI 10.4007/annals.2024.199.1.4. Official metadata:
https://annals.math.princeton.edu/2024/199-1/p04 . The down-up definition and
inverse-rank gap were additionally checked in the authors' arXiv version,
Theorem 1.1, https://arxiv.org/pdf/1811.01816 . The gap and counting theorem
are external inputs, not new claims of this note.

**[CL]** X. Chen and K. Liu, *An FPRAS for Counting Common Bases of Two
Matroids*, arXiv:2610.06724v2, 3 November 2026,
https://arxiv.org/html/2610.06724v2 . The exact checked items are Theorem 1.6,
Remark 1.3, Remark A.4, Lemma C.1, and Corollary C.2. They establish the
weighted oracle primitive and applicable rational bit model. This note has
not independently re-proved or audited all proofs of the 65-page preprint.
The bibliographic record is a preprint, not a journal acceptance.

**[Tropp]** J. A. Tropp, *User-Friendly Tail Bounds for Sums of Random
Matrices*, Foundations of Computational Mathematics 12 (2012), 389--434,
DOI 10.1007/s10208-011-9099-z. Author manuscript:
https://tropp.caltech.edu/papers/Tro11-User-Friendly-preprint.pdf . Its
standard PSD matrix Chernoff bound is used only for concentration of the
bounded positive estimators; no new concentration inequality is claimed.

**[JKPS]** G. Jindal, P. Kolev, R. Peng, S. Sawlani, *Density Independent
Algorithms for Sparsifying k-Step Random Walks*, APPROX/RANDOM 2017,
LIPIcs 81, 14:1--14:17, DOI 10.4230/LIPIcs.APPROX-RANDOM.2017.14.
Publisher full text:
https://drops.dagstuhl.de/storage/00lipics/lipics-vol081-approx-random2017/LIPIcs.APPROX-RANDOM.2017.14/LIPIcs.APPROX-RANDOM.2017.14.pdf .
Section 3, especially Lemmas 7--8 and Algorithm 2, supplies the exact
anchored-edge path law and inverse path-score weighting used here. Those
mechanisms are not an originality claim of this manuscript.

**[CCLPT]** D. Cheng, Y. Cheng, Y. Liu, R. Peng, S.-H. Teng, *Spectral
Sparsification of Random-Walk Matrix Polynomials*, arXiv:1502.03496,
https://arxiv.org/abs/1502.03496 . The primary abstract and the explicit
discussion in [JKPS] establish the preceding walk-sparsification framework;
the exact sampling formula relied upon above was inspected in [JKPS].



---

# Chapter M. Binary-encoded positive matrix pencils

## Scope and attribution

This chapter proves a deterministic algebraic subroutine. The matroid
covariance application and its stochastic layer-estimation interface are
developed in Chapter K.

The construction uses classical Cauchy--Binet expansion, ordinary weighted
matroid greedy optimization, representations of minimum-weight matroid faces,
and univariate real-root isolation. None of those ingredients is claimed as
new in isolation. In particular, exact determinantal Newton-face extraction
is already established in [KS], exponent/degree computation with binary
weights is established in [HIOS], and determinantal Puiseux algorithms go
back to [Murota]. Section 8 specifies these boundaries. The result studied here
is the complete PSD spectral-constant interface proved below and its use in
the matroid application; no first face algorithm, first binary valuation
algorithm, or first determinantal Puiseux algorithm is claimed.

## 1. Input and output

Let

\[
 S(t)=\sum_{h=1}^{s}t^{\delta_h}A_h,\qquad
 D(t)=\operatorname{diag}(b_i t^{\mu_i})_{i=1}^{n},\qquad
 R(t)=D(t)^{-1/2}S(t)D(t)^{-1/2},\qquad t>0.
\tag{B1}
\]

Every A_h is a rational symmetric positive-semidefinite n-by-n matrix;
the b_i are positive rationals; and the delta_h and mu_i are rationals
encoded in binary. They may be negative, repeated, or zero. Let
d=rank(sum_h A_h). The rank of S(t), and hence R(t), is d for every t>0.
Write the positive eigenvalues in decreasing order as
lambda_1(t)>=...>=lambda_d(t)>0. If d=0, the output is empty.

**Theorem B1 (binary-encoded PSD pencil algorithm).** There is a deterministic
algorithm, polynomial in the full rational input length, n, and s, which
computes rational exponents gamma_1<=...<=gamma_d and a finite exact
algebraic description of positive constants ell_1,...,ell_d such that

\[
 \lambda_k(t)=\ell_k t^{\gamma_k}(1+o(1)),\qquad t\downarrow0.
\tag{B2}
\]

Within an equal-exponent group, the constants are listed in decreasing
order, with multiplicity. Each group is represented by a rational univariate
polynomial of degree at most n whose roots, with multiplicity, are exactly
that group's positive constants. Their rational relative approximations to
accuracy epsilon can be computed in time polynomial also in log(1/epsilon).
The algorithm never expands a polynomial to a degree controlled by a
numerically large input exponent, and never substitutes a tiny t.

The statement concerns leading terms only. It does not claim to compute
arbitrarily many later Puiseux coefficients with polynomial output size.

## 2. Positive coefficients and a two-color basis lift

Exact rational symmetric elimination decomposes each nonzero A_h as
a sum of rational rank-one matrices with positive rational multipliers.
Indeed, a positive diagonal pivot gives a PSD Schur complement; if all
diagonal entries vanish, PSD implies that the whole remaining block vanishes.
Consequently, without algebraic square roots, we obtain

\[
 S(t)=V\operatorname{diag}(a_jt^{\Delta_j})_{j=1}^{p}V^\top,
 \qquad a_j>0,\quad V\in\mathbb Q^{n\times p},\quad p\le ns.
\tag{B3}
\]

Zero columns may be discarded. Each Delta_j is one of the original delta_h.
All resulting rational bit lengths are polynomial in the input length.

Let e_k(t) be the k-th elementary symmetric function of the eigenvalues of
R(t), with e_0(t)=1. Sum principal minors and then apply Cauchy--Binet:

\[
 e_k(t)=
 \sum_{\substack{I\subseteq[n],\ J\subseteq[p]\\|I|=|J|=k}}
  \det(V_{I,J})^2
  \frac{\prod_{j\in J}a_j}{\prod_{i\in I}b_i}
  t^{\sum_{j\in J}\Delta_j-\sum_{i\in I}\mu_i}.
\tag{B4}
\]

Every nonzero summand has a positive coefficient. For 0<=k<=d there is
therefore an unambiguous leading pair

\[
 e_k(t)=c_k t^{\nu_k}(1+o(1)),\qquad c_k>0,
 \qquad (\nu_0,c_0)=(0,1).
\tag{B5}
\]

Construct the rank-n rational matrix

\[
 U=[V\mid I_n].
\tag{B6}
\]

Call the V columns red and the identity columns blue. Give red column j
the cost Delta_j and positive weight a_j. Give blue column i the cost mu_i
and positive weight b_i. A basis B having k red columns is uniquely
specified by a red set J and a blue set [n] minus I, where |I|=|J|=k.
Its squared determinant is det(V_{I,J})^2. Thus (B4) is precisely the
positive volume-weighted basis sum with k red columns, divided by
prod_i b_i and shifted in exponent by minus sum_i mu_i.

This lift is a computational device on an explicitly supplied rational
matrix. It does not require a common-bases counting oracle or arbitrary
oracle-matroid volume counting.

## 3. Exact volume weights on a minimum-cost face

We record the elementary face representation explicitly, including the
determinant scaling that is essential for leading constants. This is an
explicit rational implementation of the established exact determinantal
face mechanism [KS, Lemmas 4.7--4.8], not a new face-representation theorem.

**Lemma B2 (face representation with preserved volume).** Let U be any
full-row-rank rational n-by-N matrix and let w be rational column costs.
Find a minimum-cost basis B0 by ordinary weighted matroid greedy, and write
W=U_B0^{-1}U. Rows of W are indexed by the columns b in B0. Define

\[
 F_{b,j}=\begin{cases}
          W_{b,j},&w_j=w_b,\\
          0,&w_j\ne w_b.
         \end{cases}
\tag{B7}
\]

Then F has rank n, and for every n-element column set B,

\[
 \det(F_B)=
 \begin{cases}
  \det(U_B)/\det(U_{B0}),& B\text{ is a minimum-cost basis},\\
  0,&\text{otherwise}.
 \end{cases}
\tag{B8}
\]

*Proof.* If W_bj is nonzero, replacing b by j in B0 gives a basis.
Optimality therefore gives w_j>=w_b. In every nonzero term of det(W_B),
the column matched to row b has cost at least w_b. If B has the same
total cost as B0, equality of the sums forces equality at every matched
position, so every nonzero determinant term survives the operation (B7).
If det(F_B) has any nonzero term, its matched row and column costs are
all equal, forcing the total cost of B to equal that of B0. Finally,
F_B0=I_n, and det(W_B)=det(U_B)/det(U_B0). These facts prove (B8),
including dependent column sets and possible determinant cancellations.
The construction uses exact equality of rational costs. \(\square\)

For any positive rational column weights rho_j and red indicators chi_j,
Cauchy--Binet now gives the polynomial

\[
 \Phi_w(z)=\det(U_{B0})^2
 \det\!\left(F\operatorname{diag}(\rho_j z^{\chi_j})F^\top\right)
 =\sum_{B\text{ minimum for }w}
      \det(U_B)^2\prod_{j\in B}\rho_j\,z^{|B\cap\mathrm{red}|}.
\tag{B9}
\]

Its degree is at most n, regardless of the sizes of the costs. Its
coefficients are nonnegative, and an occurring color count has a strictly
positive coefficient.

## 4. Polynomially many faces cover every color count

For U in (B6), perturb the costs by a scalar lambda on red columns:

\[
 w_j(\lambda)=\Delta_j+\lambda\quad(j\text{ red}),
 \qquad w_i(\lambda)=\mu_i\quad(i\text{ blue}).
\tag{B10}
\]

The relative order of two red columns or of two blue columns is fixed.
Cross-color orders can change only at the at most np rational values

\[
 \Lambda=\{\mu_i-\Delta_j:i\in[n],j\in[p]\}.
\tag{B11}
\]

Also use one rational value strictly below min Lambda and one strictly
above max Lambda; adding or subtracting 1 suffices. At the larger endpoint,
every red column costs more than every blue column, and the unique minimum
color count is zero. At the smaller endpoint, every red column costs less
than every blue column, and every minimum basis has exactly d red columns.

**Lemma B3 (color coverage).** Every integer k between 0 and d occurs
among the minimum bases for at least one of these at most np+2 values.

*Proof.* Away from Lambda, no cost level contains both colors. The
minimum-basis face, represented by F in Lemma B2, then separates into
equal-cost blocks each containing just one color. Every basis of F has
the same number of columns in each such row block, hence the same color
count. The greedy order is constant on an interval without a crossing,
so this count is constant on that interval.

At a crossing, minimum bases on either adjacent interval are also minimum
at the crossing, by continuity of their costs. The minimum bases at the
crossing form the bases of the linear matroid represented by F. A
basis-exchange path connects any two such bases and changes the red count
by at most one per step, so every integer between their counts also occurs.
As lambda moves between the two endpoints, all counts from zero to d are
therefore covered. Equivalently, minimum red count is nonincreasing in
lambda: adding the two optimality inequalities for two parameters proves
this monotonicity. \(\square\)

For each selected lambda, compute B0, F, and Phi_lambda as in (B7)--(B9),
using rho_j=a_j on red columns and rho_i=b_i on blue columns. Set

\[
 q_\lambda=\sum_{j\in B0}w_j(\lambda),\qquad
 K_0=\sum_i\mu_i,\qquad B_0^{\rm wt}=\prod_i b_i.
\tag{B12}
\]

For every k with [z^k]Phi_lambda>0, output

\[
 \nu_k=q_\lambda-\lambda k-K_0,
 \qquad
 c_k=\frac{[z^k]\Phi_\lambda(z)}{B_0^{\rm wt}}.
\tag{B13}
\]

Indeed, a minimum basis of color count k minimizes the unperturbed cost
among all bases of count k. Conversely, every unperturbed minimizer of
that color count is a perturbed minimizer if one of them is. Thus (B13)
collects all and only the terms attaining the smallest exponent in (B4),
with their exact coefficients. Overlapping faces give the same pair
(nu_k,c_k), not merely proportional answers. Lemma B3 supplies every k.

One can equivalently formulate this step using convex cardinality-
constrained minimum-basis costs and their supporting slopes. Enumerating
(B11) makes the polynomial bound explicit and avoids relying on a separate
weighted matroid-intersection routine.

## 5. Recovering all eigenvalue constants, including ties

Put

\[
 \gamma_k=\nu_k-\nu_{k-1},\qquad 1\le k\le d.
\tag{B14}
\]

These exponents are automatically nondecreasing. Here is a proof that
also establishes the existence of all leading constants without expanding
any formal Puiseux series.

Let P_k(t)=prod_{j=1}^k lambda_j(t). Since the eigenvalues are positive
and ordered,

\[
 P_k(t)\le e_k(t)\le {d\choose k}P_k(t).
\tag{B15}
\]

Taking logarithms and dividing by log t shows
log P_k(t)/log t -> nu_k. Subtracting consecutive limits gives
log lambda_k(t)/log t -> gamma_k. The ordering of the lambda_k forces
the gamma_k to be nondecreasing.

Fix a maximal equal-exponent block a+1,...,b with common exponent gamma,
and let m=b-a. All earlier eigenvalues have strictly smaller exponents,
and all later ones have strictly larger exponents. In e_{a+j}, the terms
containing all a earlier eigenvalues and j members of this block dominate
every other term by a positive power of t. The finite number of terms
makes this domination uniform, because (B15) has already established each
individual logarithmic exponent. For 0<=j<=m this gives

\[
 e_{a+j}(t)=P_a(t)\,
 e_j\bigl(\lambda_{a+1}(t),...,\lambda_b(t)\bigr)(1+o(1)),
 \qquad e_a(t)=P_a(t)(1+o(1)).
\tag{B16}
\]

Divide the first identity by the second and by t^{j gamma}. The elementary
symmetric functions of the m positive numbers
lambda_{a+1}(t)/t^gamma,...,lambda_b(t)/t^gamma converge to
c_{a+j}/c_a. Their monic polynomial consequently converges coefficientwise
to

\[
 Q_\gamma(x)=
 x^m-\frac{c_{a+1}}{c_a}x^{m-1}
 +\frac{c_{a+2}}{c_a}x^{m-2}-\cdots
 +(-1)^m\frac{c_b}{c_a}.
\tag{B17}
\]

Continuity of the roots of a monic polynomial shows that the ordered
scaled eigenvalues converge, with multiplicity, to the roots of Q_gamma.
Those roots are real and nonnegative as limits of positive roots; its
strictly positive product c_b/c_a excludes zero. Thus every root is
positive, and they are exactly the constants in (B2). No distinct-root
assumption is used. This proves the mathematical part of Theorem B1.

In particular, tied exponents require the full degree-m polynomial (B17).
Replacing its roots by consecutive ratios c_{k}/c_{k-1} is generally
incorrect inside a tied block. Ratios alone work only for singleton blocks.

## 6. Binary bit complexity

The number of rank-one columns is at most ns. Exact rational elimination,
inversion, determinants, and rank tests have polynomial bit complexity;
determinant bounds give polynomial output lengths for every matrix in
(B3), (B6), and (B7). No numerical rank threshold is used.

There are at most np+2 parameter values. Their rational encodings, and
all sums and comparisons of costs, have polynomial bit length. This
remains true if a numerical exponent is exponentially large in the
length of its encoding. Ordinary greedy uses polynomially many exact
rank tests at each parameter.

The matrix inside the second determinant in (B9) has entries affine in z.
Its determinant has degree at most n. For example, evaluate it exactly
at n+1 distinct small integers and use rational interpolation. Every
evaluation, every intermediate denominator, and every coefficient has
polynomial bit length by determinant and interpolation bounds. Thus
computing (B9) does not enumerate exponentially many bases or minors.
The shift in (B13) only adds rational costs; it does not create an array
whose length is proportional to an exponent.

The rational polynomials (B17) also have polynomial coefficient bit
length. Clear denominators and perform square-free factorization to
retain exact multiplicities. Standard real-root isolation and rational
refinement then produce the ordered positive roots. For completeness,
if Q is monic with nonzero constant term, applying Cauchy's root bound
to its reciprocal gives

\[
 \ell\ge
 \left(1+\max_{1\le j\le m}|q_j/q_0|\right)^{-1}
\tag{B18}
\]

for every positive root ell, where Q(x)=sum_{j=0}^m q_j x^j.
The right side has logarithm bounded polynomially in coefficient bit
length. An upper Cauchy bound is similar. Root-separation bounds for
the square-free part, followed by Sturm/subresultant isolation and
bisection, therefore need polynomially many bits, also polynomial in
log(1/epsilon), to give relative epsilon intervals. Repeated roots are
handled through the exact square-free factorization, not by a numerical
minimum-gap assumption. These standard univariate algorithms are
described in [BPR, Chapters 8--10]; [Sagraloff] gives a primary polynomial
bit-complexity result for real-root isolation.

This completes the algorithmic proof. The only high-degree objects
processed have degree at most n. Clearing denominators of the exponents
and expanding a polynomial in t is unnecessary and would lose precisely
the claimed binary-input guarantee.

## 7. Relative PSD perturbations: an abstract transfer statement

The preceding algorithm is exact on its rational input. The following
observation explains why it can accept consistent relative matrix
approximations from a stochastic upstream algorithm without requiring
unstructured high-accuracy characteristic coefficients.

Suppose, for 0< eta<1,

\[
 (1-\eta)A_h\preceq\widehat A_h\preceq(1+\eta)A_h
 \quad\text{for every }h.
\tag{B19}
\]

Then the same inequalities hold between S(t) and hat S(t), simultaneously
for every t>0. If the diagonal leading data are derived from the pencils,
delete identically zero rows and define

\[
 \mu_i=\min\{\delta_h:(A_h)_{ii}>0\},\qquad
 b_i=\sum_{h:\delta_h=\mu_i}(A_h)_{ii}.
\tag{B20}
\]

Every zero diagonal entry is preserved exactly by (B19), so the exponents
mu_i are unchanged; the corresponding hat b_i lie between
(1-eta)b_i and (1+eta)b_i. The generalized Rayleigh min--max principle
therefore gives, for every positive ordered eigenvalue and every t>0,

\[
 \frac{1-\eta}{1+\eta}\lambda_k(t)
 \le\widehat\lambda_k(t)
 \le\frac{1+\eta}{1-\eta}\lambda_k(t).
\tag{B21}
\]

Both pencils have constant rank with the same unnormalized kernel.
Uniform two-sided comparison in (B21), followed by t down to zero,
forces their ordered exponents to agree exactly and places their ordered
leading constants within the same factors. This includes repeated
exponents, repeated constants, vanishing diagonal variances, and zero
exponents. The normalized Euclidean kernels need not coincide; the
argument uses generalized Rayleigh quotients and ordered spectra.

If the intended normalization uses the full diagonal diag S(t), it has
the same spectral leading data as (B20): each diagonal entry divided by
b_i t^{mu_i} tends to one, and a second min--max comparison proves
relative spectral equivalence. This observation does not supply a
uniform finite-temperature remainder and does not require one.

The reason this transfer is stable is the relative PSD input condition.
The coefficients of the group polynomial need not be independently
estimated to an accuracy depending on the separation of its roots.
They are computed exactly from one consistent rational approximate
pencil, and (B21) controls the resulting roots simultaneously.

## 8. Direct predecessors and the contribution boundary

**Exact face coefficients.** Kummer--Sert [KS, Lemmas 4.7--4.8] prove that
Newton-face polynomials of homogeneous determinantal polynomials retain
determinantal representations. Their multiaffine proof preserves the face
coefficients by an adapted block decomposition; the next lemma removes the
multiaffine restriction. Lemma B2 and the face coefficient extraction here
are therefore an explicit rational specialization of an established mechanism.
Their originality is not part of the claim being evaluated.

**Binary exponent optimization.** Hirai--Iwamasa--Oki--Soma [HIOS] compute
maximum degrees of minors of every order for linear symbolic monomial
matrices. Their Theorem 3.13 supplies a strongly polynomial iteration bound;
Theorem 2.7 and Section 2.2.4 state binary-weight and rational bit-complexity
results, and Section 2.3.2 treats the rank-one/linear-matroid-intersection
specialization. Thus exponent computation independent of the numerical size
of the weights is an existing algorithmic objective and achievement. This
note does not claim novelty for that feature in isolation.

**Determinantal root asymptotics.** Murota [Murota] already gives an algorithm
for Puiseux solutions of polynomial determinantal equations, using Newton
diagrams and combinatorial optimization. The determinant-to-leading-root
strategy is not new. The publisher abstract and bibliographic record were
checked here; no claim is made that its full complexity analysis has been
audited or excludes the present special case.

Theorem B1 assembles these established ideas with an explicit positive
coefficient lift, the full tied-root reconstruction, and polynomial rational
bit accounting in the exact input model needed by the covariance application.
Section 7 proves the relative-PSD stability interface used there. Whether
this complete formulation is already an immediate specialization of a prior
algorithm requires comparison with the full prior statements and assumptions,
rather than an absence of matching titles. The theorem and its proof do not
by themselves establish originality.

## References and reading scope

**[KS]** M. Kummer and B. Sert, *Matroids on Eight Elements with the
Half-Plane Property and Related Concepts*, SIAM Journal on Discrete
Mathematics 37(3) (2023), 2208--2227, DOI 10.1137/22M1490648.
Primary full text: https://arxiv.org/html/2111.09610v4 . Lemmas 4.7--4.8
and their proofs were read directly; publisher metadata were also checked.

**[HIOS]** H. Hirai, Y. Iwamasa, T. Oki and T. Soma, *Algebraic
combinatorial optimization on the degree of determinants of noncommutative
symbolic matrices*, Mathematical Programming 213 (2025), 941--984,
DOI 10.1007/s10107-024-02158-0. Primary full text:
https://link.springer.com/article/10.1007/s10107-024-02158-0 .
The introduction, Sections 2.2.4 and 2.3.2, and Theorem 3.13 were checked.

**[Murota]** K. Murota, *Computing Puiseux-Series Solutions to Determinantal
Equations via Combinatorial Relaxation*, SIAM Journal on Computing 19(6)
(1990), 1132--1161, DOI 10.1137/0219077. Publisher abstract and record:
https://epubs.siam.org/doi/abs/10.1137/0219077 .

**[BPR]** S. Basu, R. Pollack, M.-F. Roy, *Algorithms in Real Algebraic
Geometry*, second edition, Springer, 2006, DOI 10.1007/3-540-33099-2.
Publisher: https://link.springer.com/book/10.1007/3-540-33099-2 .
Author-hosted text:
https://perso.univ-rennes1.fr/marie-francoise.roy/bpr-ed2-posted3.pdf .
Only standard rational univariate factorization, root isolation, and
refinement are invoked; the proof above does not rely on generic
quantifier elimination.

**[Sagraloff]** M. Sagraloff, *On the Complexity of Real Root Isolation*,
arXiv:1011.0344, https://arxiv.org/abs/1011.0344 . Its integer-coefficient
specialization supplies an explicit polynomial bit bound for isolating
the square-free part. This note uses polynomiality rather than its
optimized exponent.

Classical Cauchy--Binet and weighted matroid greedy are used in their
usual exact rational forms. Lemma B2 supplies the complete determinant
normalization proof, and Lemma B3 supplies the complete two-color coverage
argument, so the claimed dependence on encoded exponents does not rest
on an unstated parametric optimization oracle.


---

# Chapter K. All normalized spectral leading coefficients

## 1. Statement and exact scope

Let M be a matroid on E={1,...,n}, given by an independence oracle. Let
rho_i be positive rational numbers and h_i rational energies, all encoded in
binary. For 0< t<1 consider the basis law

\[
 \pi_t(B)=\frac{\rho_B t^{h(B)}}{\sum_C\rho_Ct^{h(C)}},
 \quad \rho_B=\prod_{i\in B}\rho_i,\quad
 h(B)=\sum_{i\in B}h_i,
 \quad \Sigma(t)=\operatorname{Cov}_{\pi_t}(\mathbf1_B).
 \tag{K1}
\]

Delete coordinates that are constant on every basis, and put
\(D(t)=\operatorname{diag}\Sigma(t)\) on the remaining coordinates. Let
\(R(t)=D(t)^{-1/2}\Sigma(t)D(t)^{-1/2}\). Its positive rank d is independent
of t. All limiting assertions below hold for the fixed supplied instance.

**Theorem K1 (all normalized leading coefficients, binary energy model).**
There is a randomized algorithm returning every exact exponent gamma_j and
a positive rational approximation chat_j to every leading coefficient in

\[
 \lambda_j(R(t))=c_j t^{\gamma_j}(1+o(1)),\qquad
 c_j>0,\qquad j=1,...,d,
 \tag{K2}
\]

where the positive eigenvalues are ordered decreasingly. The exponents are
computed deterministically; the probability guarantee concerns the coefficient
estimates. For supplied
\(0<\epsilon,\zeta<1/2\), with probability at least \(1-\zeta\), all
coefficient estimates satisfy

\[
 (1-\epsilon)c_j\le\widehat c_j\le(1+\epsilon)c_j.
 \tag{K3}
\]

Its running time, oracle queries, random bits and output length are polynomial
in n, the total binary input length, epsilon^{-1}, and log(zeta^{-1}). The
algorithm never evaluates t^{h_i} at a small numerical t. In particular its
bound does not contain the numerical magnitude of a binary-encoded energy,
the inverse of a positive energy gap, or the inverse of a small leading
coefficient as a polynomial factor.

The theorem uses the previously proved single-face layer algorithm A1, the
relative covariance algorithm N1 for the zero-energy face, and the exact
positive-Gram pencil algorithm B1. N1 explicitly inherits weighted common-base
counting and established random-walk sparsification sampling. These inputs
are not counted as new theorems of this chapter. If the minimum-energy basis
is unique, the zero-energy covariance vanishes and N1 is unnecessary: then
the counting and sampling inputs are only the ordinary single-matroid
primitives used in A1. This includes every strictly ordered element energy
vector. The separate full finite-parameter theorem N1 remains valid.

The theorem concerns ordinary matroids and element product weights. It does
not provide an oracle for arbitrary atom-weighted integer polymatroids,
nor a uniform temperature at which all growing instances are already in
their asymptotic regime. All preceding exponent and statistical results keep
their own stated hypotheses.

## 2. A relative positive-Gram skeleton

We first prove the precise matrix reduction. It is a finite-support
asymptotic argument; no new claim about general Puiseux or Schur theory is
made. Its use here is to preserve relative error after the singular diagonal
normalization.

**Lemma K2 (fixed-vector positive-Gram skeleton).** Suppose a PSD matrix has
the form

\[
 S(t)=a(t)\sum_{v\in\mathcal V}b_v t^{e_v}vv^\top,
 \qquad b_v>0,\ e_v\ge0,\ a(t)\longrightarrow a_0>0,
 \tag{K4}
\]

where the collection is finite and all vectors are fixed. Let delta_1<...< delta_s
be the energies at which the span of the vectors with e_v at most the energy
increases. Set V_j=span{v:e_v<=delta_j}, V_0={0}, and
E_j=V_j intersect V_{j-1}^{perp}. Write P_j for the orthogonal projection
onto E_j and define

\[
 A_j=a_0P_j\left(\sum_{e_v=\delta_j}b_vvv^\top\right)P_j,
 \qquad Q(t)=\sum_{j=1}^s t^{\delta_j}A_j.
 \tag{K5}
\]

Every A_j is positive definite on E_j and zero on its orthogonal complement.
There is a scalar eta(t)->0 such that

\[
 (1-\eta(t))Q(t)\preceq S(t)\preceq(1+\eta(t))Q(t).
 \tag{K6}
\]

Both matrices have the same fixed kernel.

*Proof.* The new vectors at delta_j span V_j modulo V_{j-1}, so their
projected positive Gram sum is positive definite on E_j. A vector with
e_v< delta_j lies in V_{j-1} and has zero projection onto E_j. Consequently,
the (i,j) block of S(t) is O(t^{max(delta_i,delta_j)}), and its (j,j) block
is t^{delta_j}(A_j+o(1)). Terms with a zero vector can be discarded.

On V_s, apply the congruence which multiplies E_j by t^{-delta_j/2}.
The diagonal blocks converge to A_j and the off-diagonal (i,j) blocks are
O(t^{|delta_i-delta_j|/2}), hence tend to zero for i!=j. The congruent
Q(t) is the fixed positive-definite block diagonal matrix with blocks A_j.
After one more fixed whitening, the congruent S(t) converges to the identity
in operator norm. This is exactly (K6). All original vectors belong to V_s,
which proves the kernel statement and extends the order to the full space.
\(\square\)

The requirement that the vectors in (K4) are fixed matters. An arbitrary PSD
matrix with moving rank-one directions need not satisfy this particular
block skeleton. The pairwise covariance representation below supplies the
required fixed vectors.

## 3. The covariance layers are exactly the available layers

Choose a minimum-energy basis C_0 by the greedy algorithm, and subtract its
energy from all basis energies. Write

\[
 g(B)=h(B)-h(C_0)\ge0,\quad
 Z(t)=\sum_B\rho_Bt^{g(B)},\quad Z_0=\sum_{g(B)=0}\rho_B.
 \tag{K7}
\]

The pairwise covariance identity is

\[
 \Sigma(t)=\frac1{2Z(t)^2}\sum_{B,C}
   \rho_B\rho_Ct^{g(B)+g(C)}
   (\mathbf1_B-\mathbf1_C)(\mathbf1_B-\mathbf1_C)^\top.
 \tag{K8}
\]

It is of the form (K4). At every threshold a, the span of pair differences
with g(B)+g(C)<=a equals the span of displacements
1_B-1_C0 with g(B)<=a. One inclusion uses the pair (B,C_0); the other uses
(1_B-1_C0)-(1_C-1_C0) and nonnegativity of both energies.

The basis exchange matching gives

\[
 \mathbf1_B-\mathbf1_{C_0}=\sum_{ij\in\mathcal M_B}(e_j-e_i),
 \qquad g(B)=\sum_{ij\in\mathcal M_B}(h_j-h_i),
 \tag{K9}
\]

with feasible exchanges i in C_0, j outside it and nonnegative gaps.
Conversely each single exchange is a basis displacement at its own gap.
Thus the entire span filtration is recovered from the O(n^2) fundamental
exchange queries, as in A1. At most d distinct thresholds increase rank.

At energy zero, A_0 is exactly the covariance Sigma_0 of the positive
product-weight law on the optimal-face matroid. Its range is the span V_0
of zero-energy displacements. If that space is zero the A_0 term is omitted.
The optimal-face oracle is the direct sum of the restriction/contraction
minors along the ordered element-energy levels, already proved in A1.

Fix a positive critical delta. Let A_1,...,A_m be the components of the
reference exchange graph using gaps strictly less than delta. Let C be the
n-by-m component indicator matrix, S=diag(|A_1|,...,|A_m|), and

\[
 L_\delta=\sum_{a\ne b}g_{ab}(\delta)
                 (e_b-e_a)(e_b-e_a)^\top,
 \qquad A_\delta=C S^{-1}L_\delta S^{-1}C^\top.
 \tag{K10}
\]

Here g_ab(delta) is exactly the coefficient in (A1) of the earlier layer
chapter, with w=-h. Formula (K10) uses rational entries and involves no
square root of a component size.

We verify that it is the A_j of Lemma K2. Projecting a displacement to the
orthogonal complement of V_{< delta} replaces its coordinates on A_a by
their common average. Its image is C S^{-1}z(B), where z_a(B) is the
change in the number of selected elements in A_a. If g(B)=delta, (K9)
shows that z(B) is either zero or one directed transfer e_b-e_a; two
intercomponent exchanges would already cost at least 2delta. The nonzero
transfers and their weights are exactly those counted by g_ab(delta).

In (K8), a term of total energy delta with both g(B),g(C)>0 projects to
zero, since both energies are strictly below delta. The remaining ordered
pairs have one optimal-face basis. Their two orders cancel the factor 1/2,
and summing over optimal-face bases supplies one factor Z_0. Therefore the
projected energy-delta coefficient is precisely (K10). Its range is the
new span E_delta: the supported transfers merge the components connected
at threshold delta, and its kernel consists of constants on the merged
components, with the component-size weighting in (K10). It has zero
components on both earlier and later orthogonal layers. This also shows that
the additional projection P_j in (K5) leaves (K10) unchanged.

We have proved

\[
 Q(t)=\Sigma_0+\sum_{\delta>0\ \mathrm{critical}}t^\delta A_\delta,
 \qquad \Sigma(t)=(1+o(1))Q(t)
 \quad\hbox{in the relative Loewner sense of (K6)}.
 \tag{K11}
\]

The notation (1+o(1)) in this display denotes the two inequalities in (K6),
not entrywise equality or an unqualified equality of matrices.

## 4. Singular diagonal normalization preserves the spectral comparison

For every nondeterministic coordinate i, let m_i be the smallest delta
for which (A_delta)_{ii}>0, counting delta=0 when Sigma_0 contributes.
Let d_i be that positive diagonal entry. Positivity of the layers gives

\[
 Q_{ii}(t)=d_i t^{m_i}(1+o(1)),\qquad
 \Sigma_{ii}(t)=d_i t^{m_i}(1+o(1)).
 \tag{K12}
\]

Define D_*(t)=diag(d_i t^{m_i}). Then the positive generalized eigenvalues
of (Q(t),D_*(t)) are asymptotically equivalent, individually in their fixed
decreasing order, to the positive eigenvalues of R(t).

Indeed, (K6) compares the two numerator quadratic forms by 1+o(1), and
(K12) compares the diagonal denominator forms by 1+o(1). The generalized
Rayleigh min--max principle gives the assertion on every index, including
arbitrarily small positive eigenvalues. The two separately normalized
matrices can have different Euclidean kernel vectors; no identification of
those kernel vectors is required. Their number of exact zeros is the common
rank deficiency.

This step explains why separate leading terms of individual normalized
entries would be insufficient. The whole relative positive skeleton controls
the cancellations associated with vanishing normalized eigenvalues.

## 5. Relative approximation of the skeleton

First determine the exponents without a random estimate. Replace every
positive layer A_j by its rational orthogonal projector P_j and apply B1
to Q_ref(t)=sum_j t^{delta_j}P_j with its own leading diagonal normalization.
The spaces E_j are known exactly from the exchange filtration. Since there
are finitely many positive-definite restrictions A_j on E_j, some fixed
constants 0< c<=C satisfy c Q_ref(t)<=Q(t)<=C Q_ref(t) for every t>0.
The same fixed-factor comparisons hold for their leading diagonals.
Generalized min--max then gives bounded positive ratios of their ordered
eigenvalues, forcing identical powers. Thus B1 on the projector pencil
returns the exact gamma_j regardless of any subsequent randomized failure.
This is also consistent with the prior deterministic exponent classification.

Use A1 to approximate every positive g_ab(delta) with relative error at most
eta. Congruence and summation of positive edge matrices imply

\[
 (1-\eta)A_\delta\preceq\widehat A_\delta
                  \preceq(1+\eta)A_\delta,
 \qquad \ker\widehat A_\delta=\ker A_\delta.
 \tag{K13}
\]

Use N1 on the optimal-face matroid to obtain the same comparison for Sigma_0
when it is nonzero. Allocate the overall failure budget between these two
procedures. On their simultaneous success event, every layer has its exact
range and

\[
 (1-\eta)Q(t)\preceq\widehat Q(t)
                    \preceq(1+\eta)Q(t)\qquad\hbox{for every }t>0.
 \tag{K14}
\]

This comparison is uniform over numerical t because it is a sum of the
same positive monomial terms, not because the covariance approximation in
(K11) has a uniform growing-instance remainder.

The least nonzero diagonal exponent m_i is unchanged: a PSD layer has
positive i-th diagonal exactly when e_i has a nonzero projection on its
range. Moreover the estimated leading diagonals obey
(1-eta)d_i<=dhat_i<=(1+eta)d_i. Consequently the positive generalized
eigenvalues of (Qhat,Dhat_*) and (Q,D_*) satisfy, for every t>0,

\[
 \frac{1-\eta}{1+\eta}\lambda_j(Q,D_*)
 \le\lambda_j(\widehat Q,\widehat D_*)
 \le\frac{1+\eta}{1-\eta}\lambda_j(Q,D_*).
 \tag{K15}
\]

By B1 both pencils have positive leading power laws. The bounded ratios in
(K15) force their exponents to agree exactly, and bound their corresponding
leading coefficients by the same factors. Thus errors in estimated layer
matrices do not change the spectral exponents. Exact cancellations in
individual minors need not be guessed or numerically thresholded.

If a component routine signals failure, returns an invalid rational matrix,
or fails an exact PSD/range check, the overall algorithm returns the already
computed exact exponents, a coefficient-failure flag, and positive rational
placeholder coefficients. No indefinite candidate
is passed to B1. All successful estimates satisfy these checks. On other
unrecognized failures only the required success probability is asserted;
running time remains bounded. Repeating until success is not needed.

## 6. Finite-dimensional extraction with binary exponents

Factor the rational PSD layers by exact symmetric elimination. Each has a
factorization as a sum of rational fixed-vector outer products with positive
rational coefficients. Across the orthogonal ranges, at most d vectors are
needed. Thus

\[
 \widehat Q(t)=V\operatorname{diag}(a_jt^{\delta_j})V^\top,
 \qquad a_j>0,
 \quad \widehat D_*(t)=\operatorname{diag}(\widehat d_i t^{m_i}).
 \tag{K16}
\]

All entries in this description have polynomial bit length. B1 computes
the leading terms of all elementary symmetric eigenvalue polynomials of
the pencil (K16) using at most np+2 ordinary optimal faces of the rational
linear matroid represented by [V|I], where p is the number of columns of V.
Its critical parameters are only m_i-delta_j. It computes determinants of
matrices affine in an auxiliary color variable; their degrees are at most n.
It never expands a polynomial whose degree is a numerical energy exponent.

The resulting exact rational leading coefficients determine, for each equal
exponent group, a degree-at-most-d polynomial whose positive roots are the
leading spectral coefficients. B1 supplies exact rational root isolation and
relative root approximation with polynomial bit complexity, including repeated
roots. These are the operations used here; sampling at t=2^{-M} for an
exponentially large M is not part of the algorithm.

Choose eta=epsilon/10 for (K13)--(K15), and approximate the resulting positive
roots to relative error eta. For 0< epsilon<1/2, the combined factors
(1-eta)^2/(1+eta) and (1+eta)^2/(1-eta) lie inside 1+-epsilon. This proves
(K3), while the exact exponent equality follows from (K15). Rational
exponents are compared and added in binary; clearing denominators, if used
in the proof of power-law existence, is not performed by expanding powers.

There are polynomially many layers and supported edges. The input lengths
of the auxiliary face oracles in A1 and N1 are polynomial. Their established
logarithmic confidence dependence, a union bound, rational elimination and
B1 prove every complexity claim in K1. If d=0, the algorithm returns the
empty positive spectrum exactly. A unique optimal basis makes Sigma_0 zero;
all remaining estimates then come from A1 alone. This completes the proof.
\(\square\)

## 7. Contribution boundary and finite validation

The original exchange filtration, A1's layer isolation, N1's relative
covariance reduction, matroid initial faces, Cauchy--Binet, Newton grouping,
and polynomial root algorithms are separate existing or previously proved
ingredients. This chapter does not rename them as new inventions. The added
result is the complete relative reduction from the matroid's entire boundary
covariance to the binary-exponent pencil algorithm, which returns every
normalized leading coefficient and avoids a small-temperature encoding.

The exact diagnostic `leading_spectrum_exact.py` compares the face algorithm
with an independent enumeration of all relevant minors on small rational
inputs. One test has an energy 2^80+17 and recovers its leading terms using
only four faces. Its energy appears only in integer arithmetic and output
exponents. A separate check, `normalized_layers_exact.py`, compares the layer
skeleton's complete normalized leading terms with direct exact covariance
minors in six finite matroids, including an optimal face, a connected
vanishing normalized mode, a direct sum, loops and coloops. These finite
checks test the implementation identities and do not replace the universally
quantified proofs of B1 and K1.

The primary-source comparison, including determinantal Puiseux algorithms
and earlier eigenvalue Schur methods, is needed for any originality claim.
No universal reference-basis covariance inequality and no dimension-uniform
small-spectral-activity covariance theorem is asserted here.
