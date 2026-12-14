# An effective orbit bound and a uniform gap for positive canonical heights in every dimension

目标读者：算术动力系统、丢番图几何及模型论研究者。

## 摘要

We present a conditional argument for an effective bound on finite orbits and an absolute gap above zero for canonical heights of all wandering points of bounded joint degree. In particular the orbit need not be Zariski dense. We adapt a proposed geometric proof of uniform boundedness [MS] and the proof-search method of [V]. The two external inputs are the effective truncated height inequality (V) and the special fundamental group theorem (J). We have not independently verified the proofs of these inputs. This AI-assisted research manuscript makes no priority claim and has not received external peer review.

## 精确命题

**Theorem 1.** Assume (V) and (J) below. There is an algorithm which, given integers $N,D\ge1$ and $d\ge2$, returns $m\ge1$ with the following property. Let $f:\mathbb{P}^N\to\mathbb{P}^N$ be a morphism of degree $d$, defined together with $P$ over any number field of degree at most $D$. Then

$$
 \boxed{\quad P,fP,\ldots,f^mP\ \text{pairwise distinct}
   \quad\Longrightarrow\quad \widehat h_f(P)>1/m.\quad}
$$

Here $\widehat h_f(P)=\lim_{j\to\infty}d^{-j}h(f^jP)$ for the absolute logarithmic height. No density hypothesis is imposed on the orbit.

In particular every finite orbit has at most $m$ terms before the first repetition. Even the union, for a fixed $f$, of all preperiodic points satisfying the joint degree condition has size at most

$$
 B(N,d,D)=\sum_{0\le a < b\le m}(d^a+d^b)^N .
$$

Indeed $f^aP=f^bP$ is cut out by minors of degree $d^a+d^b$. Its locus contains no curve, by comparing the degrees of the two pullbacks of $\mathcal{O}(1)$ on a curve. Take $N$ general linear combinations and use Bézout. This yields effective Morton–Silverman uniform boundedness. The gap is absolute for each triple of inputs. We obtain neither a $1/D$ rate nor a factor given by the height of the ambient moduli point.

## 正文

### Background and attribution

The original Morton–Silverman problem concerns a bound on the number of rational preperiodic points uniform in both the field and map. Here we ask for a single computable bound on how long an orbit can remain distinct if the starting canonical height is small. The new issue is that a point of positive height can have an infinite orbit contained in a proper periodic subvariety.

#### Inputs

(V) is the effective truncated Vojta inequality of [V, Thm. A], restricted to smooth projective geometrically integral $Y$ over a number field $k$, a reduced simple normal crossings divisor $E$ (possibly empty), an embedding height $h_A$, a positive rational $\epsilon$ and a degree bound $r$. Outside a computable proper closed subset containing $E$ one has for $L=k(y)$, $[L:k]\le r$,

$$
 h_{K_Y+E}(y)\le \rho(L)+N^{(1)}_L(E,y)+\epsilon h_A(y)+C,
 \qquad \rho(L)=\frac{\log|\operatorname{Disc} L|}{[L:\mathbb{Q}]},\tag{1}
$$

with a computable constant. The count is the sum of $\log N\mathfrak p/[L:\mathbb{Q}]$ over finite primes of contact, once per prime, outside a fixed finite set. (J) is [J, Thm. 1.1], virtual nilpotence of the fundamental group of a smooth connected special complex quasi-projective variety. Both inputs are recent and used as hypotheses.

#### Dependence on prior work

The geometric proof in Sections 3–7 adapts the strategy and many of the arguments of [MS], including its two ramification cases, Hodge estimate, logarithmic Gauss map and infinitesimal descent. That manuscript already proposes the existential preperiodic bound. A separate Lean statement [R] treats that bound with a vanishing hypothesis. See [G] for a moduli-scaled result for dense orbits. The contributions proposed here are the joint small-height formulation, transport through the geometric argument for wandering points, and the effective conclusion via the proof-search method of [V, §2]. We give the adapted geometric argument explicitly, without using the conclusion of [MS] as a black box. The existential bound in [MS], the dense-orbit estimate and effective plane bound in [G, Theorems 1.2–1.4], and the search principle [V, Lemma 2.1] are prior work. The question here is whether the joint conclusion survives passage to a minimal invariant system, including for wandering points. The proof therefore separates internal height limits from bounds along standard iterates.

### 1. The search and its field of bounded degrees

Here are details of the effectiveness argument, since compactness in the ordinary field of algebraic numbers alone would not yield the stated algorithm.

Use a recursively enumerable first-order theory $\mathcal{T}$ consisting of Zermelo set theory with choice (full Separation, no Replacement needed), augmented by the individual standard projective instances of (1) with their actual cuts and constants. All elementary internal arguments below use sets of fixed finite type over the integers, coded finite lists, real limits and induction. Lists of any internal finite length with entries in $A$ can be coded by subsets of $\mathbb{N}\times A$.

The following coding convention fixes the meaning of the limit and the theory. Algebraic numbers may be coded by a primitive integer polynomial with an isolating rational rectangle for a complex root. A finite extension is presented by a basis and operations with rational entries. Ideals and primes are recorded by finite integer arrays. Integers, rational numbers and all these arrays admit natural-number codes. A real is coded by a rational cut. The values of a real sequence, including the normalized orbit heights, can thus be represented by one subset of $\mathbb N\times\mathbb Q$. Graphs of the finite iterations are defined by finite computation histories and Separation. Bounded Cauchy limits are obtained by forming the corresponding cuts. The elementary algebra, ideal operations, product formula and inequalities for these presentations need only induction, finite arrays and subsets of spaces of fixed finite type. No construction of an internal scheme for each external variety is required. In particular the success formula checks common degree, absence of a base point, pairwise inequality of the first iterates and a real inequality for that limit. It does not require a decision procedure for equality of computable reals.

For precision, enumerate projective input data over presented number fields with certificates for the promises of (V), then run the assumed solver, dovetailing. Each output gives an axiom quantifying over algebraic points and computing both heights and local contacts from the stated presentations. Only standard projective data need be enumerated. For example, use saturated homogeneous ideals, a geometrically prime ideal checked over $\overline{\mathbb{Q}}$ by absolute decomposition, smoothness and transverse component intersections checked on charts by minors, and local Cartier equations with units on overlaps. It suffices to enumerate strict normal crossings presentations over the ground field. A component in such a presentation is allowed to be a disjoint union after extension, provided it is smooth. Log resolutions in characteristic zero give these presentations over the original field. Thus no field extension depending on a tuple length or iterate is needed. For a height use two generating lists presenting a difference of line bundles, with the identification with $K_Y+E$ checked by transition functions using differential frames. Finite chart covers, generators, inverses and these identities are verifiable by polynomial ideal operations. Such presentations exist by ample twisting. Projective equations suffice for contacts as in [V, §1.1]. This enumeration requires no decision procedure for the truth of a proposed height inequality. Each asserted cut and constant comes from (V). A proof using such an axiom can carry a finite certificate of the enumeration stage that printed it. This allows the finite checks in the search even when membership in the full axiom list is only semidecidable.

The standard rank segment $V_{\omega+\omega}$ is a model of this theory under (V). It is closed under the required power sets and contains all subsets and choice functions of its members. The arithmetic and real statements here have their usual meanings in that segment. Thus proofs of the proposed bounds in $\mathcal{T}$ are sound for our purposes. This separates the use of (J), which is entirely external, from the recursive axioms.

For each $m\ge1$ search in parallel for a proof in $\mathcal{T}$ of the implication in Theorem 1, universally quantified at the given inputs. Real comparisons are inside the formula. If there is no such proof, completeness and compactness give a model with one witness to the failure for every standard $m$. Indeed failure for the largest of a finite list implies every other failure for the same witness. Take a countably saturated elementary extension of size continuum. This is possible by starting with a countable model, realizing countable types in stages of size at most continuum for $\omega_1$ stages, and using $(2^{\aleph_0})^{\aleph_0}=2^{\aleph_0}$.

Write $F$ for the external field of elements of the internal algebraic closure of the internal rationals whose internal degrees are bounded by standard integers. Each finite list lies in a common internal number field of standard-bounded degree. Taking roots of a polynomial of standard degree preserves this property, so $F$ is algebraically closed of characteristic zero. It has cardinality continuum by saturation applied to binary residues of internal integers modulo all standard powers of two. Thus $F\simeq\mathbb{C}$ abstractly. We use this identification for geometry only.

The witness gives a point $P\in\mathbb{P}^N(F)$ with distinct standard iterates and infinitesimal internal canonical height. Here and below an infinitesimal has absolute value less than every positive standard rational. We derive a contradiction.

### 2. Transporting smallness

All varieties, dimensions, embeddings and maps used externally have standard finite descriptions. Their coefficients may belong to $F$. For fixed finite maps, identities, opens and domain conditions the corresponding pointwise assertions hold over the full internal algebraic closure. Indeed $F$ is an algebraically closed subfield of it, so use quantifier elimination for algebraically closed fields on the fixed formulas. In particular an invariant open in this sense is invariant for *every internal iterate* by internal induction. A variety with parameters from $F$ can also be read as the geometric generic fibre of a standard family. Descend the finite data to a finitely generated field over $\overline{\mathbb{Q}}$ and spread over an open of a parameter model. Its parameter point avoids every fixed proper closed subset over $\overline{\mathbb{Q}}$.

Consider an integral projective $X/F$ with an ample bundle $L$ and $f^*L\simeq L^q$, $q>1$ integral. The map is finite surjective. We need a complete embedding whose section ring is generated in degree one. This requires no normality assumption on $X$. Choose a very ample power $A$ of the original $L$ and embed $X$ by $A$ in $\mathbb{P}^b$. By Serre vanishing for the ideal sheaf of $X$, restriction of ambient forms of degree $j$ to $H^0(X,A^j)$ is surjective for every $j\ge j_0$. Choose a standard integer $e\ge\max(1,j_0)$. For each $r\ge 1$ a degree-$er$ monomial in the ambient coordinates is a product of $r$ monomials of degree $e$. Restricting the resulting spanning set gives a surjection

$$
 \operatorname{Sym}^r H^0(X,A^e)\longrightarrow H^0(X,A^{er}).
$$

Replace $L$ by $A^e$ and take its complete embedding. The equation $f^*L\simeq L^q$ persists. Applying the surjection at $r=q$ to the pullbacks of coordinate sections represents $f$ by forms of degree $q$ without a base point on $X$. The internal height in this embedding satisfies

$$
 |h(fz)-qh(z)|\le C_f,\qquad
 |\widehat h_{f,L}(z)-h(z)|\le C_f/(q-1).\tag{2}
$$

Here $\widehat h_{f,L}$ denotes the internal limit, with $L$ now the embedding bundle. For the lower estimate use homogeneous identities expressing fixed powers of all coordinates in the ideal of the forms modulo the equations of $X$. Evaluate at each place, cancel the excess powers of the largest coordinate norm, then sum. The upper estimate follows by direct evaluation. Telescoping gives the limit and the second estimate. The constant can be taken to be a standard multiple of one plus the sum of heights of the finite coefficient lists, including the identities. It can be unlimited. No uniform bound on it is needed for the next argument.

**Lemma 2.** On a forward invariant open where $\pi:X\dashrightarrow Y$ semiconjugates $f$ to a polarized $g$ of the same multiplier $q$, infinitesimal canonical height passes to the image. It passes in both directions along a finite equivariant cover with the pulled-back polarization. It is preserved on restriction to an invariant closed subvariety with the restricted polarization, under fixed iteration and under fixed positive powers of the polarization.

**Proof.** A finite chart description gives $h_Y(\pi z)\le a h_X(z)+B$ with $a$ standard and $B$ internal, independent of $z$. Apply this to $f^jz$ for every internal $j$, divide by $q^j$, and take the *internal* limit. Even an unlimited $B$ disappears. Thus

$$
 \widehat h_{g}(\pi z)\le a\,\widehat h_f(z).
$$

For a pulled-back or restricted polarization, compare generating systems for a common power of the same bundle. Their heights differ by an internally bounded amount by the same homogeneous identities, hence the canonical heights agree after the corresponding power factors. Equivalently, on a finite cover use the generating sections pulled back from below and compare with a complete system by the base-point-free lower estimate. Iteration takes a subsequence in the defining limit and a standard forward shift multiplies the height by a standard power of $q$.
□

#### Minimal dimension

Take the least dimension $n$ of a normal integral projective polarized system over $F$ with a point of infinitesimal canonical height and Zariski dense standard forward orbit, in positive dimension. Such a system exists. Form the decreasing closures of tails of the original orbit until stable. The map is finite and maps this stable closure onto itself, thus permutes its components. The orbit cannot be trapped in component intersections, which map into intersections. After shifting into a unique component and passing to its return iterate the orbit is dense there. Indeed on the open exclusive to that component only its own residue class occurs. The component has positive dimension by distinctness. Normalize, lift the endomorphism by the universal property and lift the point. The lifted orbit is dense by finiteness and irreducibility. Lemma 2 applies at every step. In particular finite equivariant covers by integral normal varieties of a minimal system give further minimal systems.

#### Choice of a generic point

For any countable field of definition $F_0\subset F$ of a minimal system, we can take a small point $x$ generic over $F_0$ whose standard orbit is still dense over $F$. Here small means infinitesimal canonical height. To see this, fix an internal field of bounded degree containing the original point and map data. Require membership in that field, internal canonical height $\widehat h_{f,L}(x) < 1/r$ for each standard $r$, and avoidance of the countably many proper closed subsets over $F_0$. In addition, for each degree $s$ require that the degree-$s$ Veronese vectors of some initial segment of *standard* length span the span of $X$. The length can be fixed in advance for each $s$. Indeed the generic point satisfies a rank condition achieved by a finite segment at the original dense orbit, since a nonzero minor stays nonzero on a dense open. Include these dense opens among the avoidance requirements. Every finite list is realized by a standard iterate of the original point. Saturation gives $x$. The ranks imply density even over $F$.

Every positive-upper-density subsequence of any such dense orbit is dense. Otherwise choose a proper irreducible $W$ of least dimension visited with positive upper density. On intervals $[0,M)$ with at least $\delta M$ visits, at most $M/T$ successive gaps exceed $T$. With $T>2/\delta$ some fixed $t>0$ yields positive upper density in $W\cap f^{-t}W$. Minimality and finiteness imply $f^tW=W$. A tail lies in finitely many proper closed images, contradicting density.

### 3. Rational factors and estimates at a height scale

**Lemma 3.** For the minimal system there is no intermediate field
$F\subset M\subset F(X)$ with $f^*M\subset M$ and $0 < \operatorname{trdeg}_F M < n$.

**Proof.** We recall the Chow construction of [MS, §3.3]. Take the relative algebraic closure of $M$ in $F(X)$, which remains stable and is finitely generated. For the latter assertion extend a transcendence basis of $M$ to one of $F(X)$. The possible finite algebraic extensions of the first rational function field inside $F(X)$ have degree bounded by the degree over the larger rational function field, by linear disjointness from a purely transcendental extension.

Use a projective model of this field and the associated rational fibration. Its general fibre closure is geometrically integral, of dimension $l$ and constant degree. The closure of the family of these cycles in the Chow variety, normalized, gives a projective model $T$ of the same field. The general cycle determines its base point, and we are in characteristic zero. Equivariance and finiteness show that the image of a general fibre closure is the next fibre closure. The degree on it is $q^l$ by intersecting with $L^l$.

Proper pushforward by a finite map is a morphism on the normalized cycle space [K, Ch. I]. Its image here is the family of the same cycles multiplied by $q^l$. The multiplication morphism is proper and injective on geometric points, hence finite birational onto its image in characteristic zero. Normalization therefore yields a surjective endomorphism $g$ of $T$. By [MZ, Thm. 1.3] it is polarized, with multiplier $q$ by the degree formula.

For use also below, the regular domain of the rational factor $\pi:X\dashrightarrow T$ is forward invariant. The graph closure of $\pi f$ is the inverse image of the graph closure of $\pi$ by $f\times\mathrm{id}$, since this finite surjection onto a normal variety is open by going down. The graph closure of $g\pi$ is the image under $\mathrm{id}\times g$ by properness. The two closures agree. If $\pi$ is regular at $z$, the graph fibre at $fz$ is therefore a singleton. A singleton implies regularity by properness, quasi-finiteness locally on the base and normality. This argument applies to any such morphism factor.

Concretely the factor and its regular domain admit finite presentations over $F$. Forward invariance and the intertwining identity are first-order assertions on these charts. This is what allows the internal limiting argument of Lemma 2.

The dense orbit starts on the regular domain after a fixed shift. Its projection is dense and small by Lemma 2, contradicting the choice of $n$.
□

#### Height conventions

Let $H$ be an internal real exceeding all standard integers. For $h=O(H)$ put $h_*=\operatorname{st}(h/H)$, with $O$ always using standard constants. The following observations explain the uniformity of later applications of (V).

1. A fixed rational map over a standard number field has output height $O(1+h)$ on its domain. For fixed line bundle heights given by generating lists, tensor products and pullbacks give the usual height identities up to standard $O(1)$ by the generating-system comparison. An effective Cartier divisor has height bounded below off it, and the weight of its primes of contact is at most its height plus $O(1)$. Indeed write the bundle as a difference of generated bundles and multiply the denominator sections by the defining section to include them in a numerator generating list. The local log ratio of maxima is nonnegative and at each good contact contributes at least the local prime weight. The same construction gives the projective height bound for any subsystem off its common zeros. For a fixed proper closed set the weight of contacts off it is $O(1+h)$ using a defining equation nonzero at the point. All these fixed assertions follow from finite presentations over the standard number field and apply internally.
1. A field of bounded degree generated by a bounded number of elements of height $O(H)$ satisfies $\rho=O(H)$. Clear denominators by leading coefficients of primitive minimal polynomials, whose heights are $O(H)$ by the elementary symmetric functions. In degree at most $r$, monomials of total degree at most $r-1$ in the resulting integers span the field since equality of successive spans implies stabilization. Bound the discriminant of a basis extracted from these monomials by the embedding determinant. The field discriminant divides it. In a common field of degree at most $r$, any sublist generating a subfield can be shortened to at most $\lfloor\log_2 r\rfloor$ strict adjunctions. Thus the same constant works for arbitrary tuples of generators with a common height bound.
1. The normalized log discriminant is monotone up towers. Passing from a set of primes of a field of degree at most $r$ to the rational primes below increases normalized weight by at most $r$. The primes in any field above that rational set have normalized weight at most its rational weight. These follow from the local degree and discriminant formulas.
1. If a point of height $O(H)$ is generic over a standard number field, apply (1) for every standard positive rational $\epsilon$ and then let $\epsilon$ decrease to zero after taking standard parts. Otherwise, for a family of test points with $h_A\le c_l H+O_l(1)$ choose $\epsilon c_l\le1$ *before* choosing a point off the exceptional set. This costs at most one after normalization, even if $c_l$ depends on a fixed tuple length $l$.

In particular the choices on the increasing fibre powers below can be made over the same standard ground field. Even if an auxiliary standard extension $k'$ is made for a fixed construction, adjoining it to an internal field $L$ adds at most $O_{k'}(1)$ to $\rho(L)$. Indeed a fixed primitive integral generator has a minimal polynomial over $L$ whose discriminant divides the original polynomial discriminant in $\mathcal{O}_L$, by factoring and using the resultant identity. The relative field discriminant divides that ideal. Contacts in the compositum still project to the same rational primes apart from a standard finite set.

The comparisons for different fixed integral models discard standard finite sets of primes, by clearing denominators in the finite identities and inclusions of supports. Their standard parts after division by $H$ vanish. Each tuple length and each iterate used in a geometric construction will be standard.

### 4. The Albanese obstruction

We claim that a smooth projective resolution of any minimal system $X$ has zero Albanese variety. Suppose it has Albanese $A$ of dimension $g>0$. The rational Albanese map is dominant and the induced endomorphism is polarized with multiplier $q$ by [MZ, Thm. 1.3 and Cor. 1.4]. By the domain argument of Lemma 3 and Lemma 2, $A$ has a dense small orbit for this endomorphism. Write the latter as a homomorphism $u$ followed by translation. The homomorphism preserves the polarization equation numerically, so $1-u$ is an isogeny. Otherwise restrict that numerical equation to a positive-dimensional subvariety fixed pointwise by $u$. Translate by a fixed point, carrying the polarizing bundle along, to reduce to $u$.

If $L_A$ is the transported bundle, $M=L_A\otimes[-1]^*L_A$ is symmetric and $u^*M\simeq M^q$. The dense orbit is small for $M$ too, by the elementary height comparison for two ample embeddings followed by the internal limit with the same multiplier. Fix the polarization type of $M$ and a sufficiently high neat level. Use a fine Siegel moduli variety with universal abelian scheme, minimal compactification and a smooth toroidal compactification over a standard number field [FC, Mu]. The Hodge determinant $\lambda$ has a power $\lambda^s$ very ample on the minimal compactification, with its canonical extension on the toroidal compactification the pullback. Write $b$ for the corresponding moduli point and set

$$
 H=1+h_{\lambda^s}(b).
$$

The level structure exists over $F$ and involves only fixed finite data.

#### Why small heights suffice here

Use the pullback of the Poincaré bundle by the graph of the universal polarization, raised to a sufficiently high fixed power for a relative embedding. On the given fibre this is a fixed power of $M$, since the graph pullback represents $M\otimes[-1]^*M$. In particular its canonical height for $u$ is infinitesimal at each standard orbit point. This choice avoids a height constant depending on $u$ when comparing with the moduli scale.

More explicitly, work on a dense open of the $\overline{\mathbb{Q}}$-locus of $b$, so the embedding and its equations are given over a fixed number field as rational functions of $b$. After increasing the power and trivializing on the base, doubling is represented by quartics, with the identities of (2) over the function field of that locus. Hence

$$
 |h([2]z)-4h(z)|\le C H
$$

with $C$ standard. The internal canonical heights for $[2]$ and $u$ in this embedding coincide. Both differ from the same embedding height by internally bounded amounts. In fact the former satisfies the $q$-scaling equation for $u$ by commutation and the internally bounded height error for $u$ divided by $4^j$. Uniqueness follows by dividing the difference along iterates of $u$ by $q^j$ internally. Thus for *all standard* orbit indices the ordinary heights are at most $CH/3+1$ with the same constant. The orbit points, base point and fixed data lie in a single internal field of standard-bounded degree. If $H$ were standard-bounded, the primitive minimal polynomials of the coordinate ratios of the orbit points would have standard-bounded coefficients and degrees. This gives only a standard finite set of points, contradicting density. So $H$ is unlimited. The discriminant estimate of Section 3 gives $\rho=O(H)$ for the fields generated by $b$ and any tuple of orbit points, with a constant independent of the length. It does not use a height bound for the coefficients of $u$.

#### The boundary term

Resolve the closure of the $\overline{\mathbb{Q}}$-locus of $b$ in the toroidal compactification. Write $S$ for the resulting smooth projective variety, $S^\circ$ for a dense open carrying the abelian scheme, and $D=S\setminus S^\circ$ for a simple normal crossings boundary after further resolution. The lift of $b$ is generic and has height $O(H)$ by rational evaluation. For each fixed $l\ge1$ take a smooth projective compactification $p:Y_l\to S$ of the $l$-fold fibre power over $S^\circ$, with reduced simple normal crossings boundary $E_l=p^{-1}(D)_{\mathrm{red}}$. These constructions can be performed over one fixed number field, using resolution in characteristic zero. In additive notation

$$
 s(K_{Y_l}+E_l)-p^*\big(s(K_S+D)+l\lambda^s\big)\tag{3}
$$

has an effective representative supported on $E_l$.

We give the extension argument of [MS, §5.1]. Over the interior the identification comes from invariant relative volume forms. Over $\mathbb{C}$ take local frames of $s(K_S+D)$ and $\lambda^s$. The latter has Hodge norm at most polynomial in the logarithms of the absolute values of the boundary parameters, by the good metric estimate [Mu, §3]. One can take the resolution adapted to the toroidal boundary so that its local equations pull back to monomials times units. Integrating the absolute $2/s$ power of the resulting pluricanonical form along the smooth fibres gives the base log volume density times a constant and the $2l/s$ power of the Hodge norm. This is the fibre integral expression for the squared norm of an invariant top form, multiplied over the $l$ factors. Multiplication by $|t_1\cdots t_j|^\delta$ for local boundary parameters on the base makes the integral locally finite for every $\delta>0$. At a general smooth point of any boundary component upstairs let the order of the pullback of $t_1\cdots t_j$ be $e>0$. A pole of order $a>s$ upstairs would give a transverse integral with radial exponent $1-2a/s+e\delta < -1$ for sufficiently small $\delta$. This contradicts finiteness and proves (3).

On a tuple of orbit points over $b$ the resulting lower bound is

$$
 (h_{K_{Y_l}+E_l})_* \ \ge\ l/s-C_0
$$

with a fixed base error. On the other hand, contact with $E_l$ requires contact of $b$ with $D$, up to standard finitely many primes for each $l$. These contacts have weight $O(H)$ independently of $l$. The embedding height is $O_l(H)$ by the ordinary height estimate and rational evaluation. Choose the accuracy in (V) first, as in Section 3. The proper exceptional set cannot contain the whole fibre at the generic base point. Products of the dense orbit are dense in that fibre, so we may choose a tuple avoiding the exception. The upper bound from (1) after normalization is independent of $l$. Taking $l$ large proves the claim.

### 5. Finitely many inverse ramification divisors

Let $R_f$ be the ramification divisor in codimension one on the normal variety $X$. Let $\mathcal{R}$ be the set of prime components of $(f^j)^*R_f$ for $j\ge0$. Suppose first that $\mathcal{R}$ is finite and write $D$ for its reduced union. Distinct components have disjoint sets of prime divisorial preimages, and each has at least one. They are thus permuted. Openness of $f$ implies $f^{-1}D=D$ as sets, also valid for $D=\varnothing$.

Set $U=X_{\mathrm{sm}}\setminus D$. By purity of the branch locus $f^{-1}U\to U$ is finite étale. In particular $f^{-1}U$ is smooth, contained in $U$, and its complement there has codimension at least two. We recall why (J) applies, following [MS, §6]. Resolve $X$ with simple normal crossings boundary, unchanged where the pair is already smooth with normal crossings. If a saturated rank-one subsheaf of the logarithmic $p$-forms for $p>0$ had Iitaka dimension at least $p$, some power would have two sections with nonconstant ratio. These give rationally proportional tensors, regular on $U$ and logarithmic at the generic points of $D$. Pulling them back under every $f^j$ keeps them in the same finite-dimensional space of global sections on $X$ of the reflexive extension of the corresponding logarithmic tensor bundle. This can be checked in codimension one with logarithmic parameters. In a fixed rational frame all entries belong to finite-dimensional spaces of rational functions with a fixed pole bound. Their zero degrees against $L^{n-1}$ are also bounded, so the pole degrees of ratios of proportional nonzero tensors are bounded. But pullback multiplies the pole degree of a nonconstant function by $q$, by the projection formula. This proves specialness.

Over $\mathbb{C}$, removing a closed subset of complex codimension at least two from a smooth variety does not change the fundamental group by transversality. Hence $\Gamma=\pi_1(U)$ admits a self-injection of index $q^n>1$. It is infinite, finitely generated and virtually nilpotent by (J). Take a fully invariant nilpotent subgroup $\Gamma'$ of finite index by intersecting the kernels of all homomorphisms to groups of order at most the index of the normal core of a finite-index nilpotent subgroup. There are finitely many distinct kernels and the intersection is contained in that core. Its first Betti number is positive. A finitely generated nilpotent group with finite abelianization would be finite by its lower central series.

Take the corresponding connected finite étale cover $U'\to U$ by Riemann existence and normalize $X$ in its function field to obtain $p:X'\to X$. The covering criterion lifts $fp$ on $p^{-1}f^{-1}U$ to $U'$, by full invariance and the same codimension-two argument. The lift is algebraic as a degree-one component of the finite étale pullback. It extends to $g:X'\to X'$ by closing its graph in the finite pullback of $p$ along $fp$ and using normality. Then $pg=fp$, with polarization $p^*L$. Transport back to $F$. This is another minimal system.

On a smooth compactification $V$ of $U'$ resolving $X'$ with boundary components $B_i$ having simple normal crossings, Section 4 gives $\operatorname{Pic}^0(V)=0$ and $H^1(V,\mathbb{Q})=0$. The residue sequence [Del]

$$
 0\longrightarrow H^1(U',\mathbb{Q})\longrightarrow
 \bigoplus_i\mathbb{Q}[B_i]\longrightarrow H^2(V,\mathbb{Q})
$$

gives a nonzero rational boundary divisor with zero rational class. Clear denominators and kill integral torsion. Since $\operatorname{Pic}^0(V)=0$, the resulting divisor is principal. Thus $U'$ has a nonconstant unit $v$. By normality its divisor on $X'$ is supported on $D'=(p^{-1}D)_{\mathrm{red}}$, since the rest of the complement has codimension at least two. If $D'$ is empty we already have a contradiction.

Here one can avoid the monomial matrix argument in [MS]. Since $g^{-1}D'=D'$, a fixed iterate $g^a$ fixes every component under inverse image. Its pullback multiplicity on each such component is exactly $q^a$ by intersecting with $(p^*L)^{n-1}$. Thus $v\circ g^a=c v^{q^a}$ for $c\in F^\times$. Rescale $v$ by a $(q^a-1)$-st root of $c$. On $X'\setminus D'$ this gives an equivariant map to the power map, regular there by normality. A dense orbit never enters $D'$. By Lemma 2, the ordinary logarithmic height of the rescaled unit at every standard orbit point is infinitesimal, since this is the canonical height for the power map. All those values have bounded degree in a common internal field. Their heights are at most one, hence they form a standard finite set by the minimal polynomial bound. This contradicts density and excludes finite $\mathcal{R}$.

### 6. Infinitely many components and the union of primes

Suppose $\mathcal{R}$ is infinite. Section 4 implies that the class group of $X$ is finitely generated, by pushing forward from the Picard group of a smooth projective resolution and using Néron–Severi. Thus rational functions modulo constants with divisor supported on finitely many members of $\mathcal{R}$ form a group of infinite rank. The field generated by these functions is stable under $f^*$ and has transcendence degree $n$ by Lemma 3. Choose multiplicatively independent representatives modulo constants $u_1,\ldots,u_s$, with $s>n$, including a transcendence basis. By the chain rule their divisors are supported on $\operatorname{Supp} R_{f^a}$ for some fixed $a$.

The rational cotangent space is spanned by the $\mathrm d\log u_j$. Their maximal minors in a common rational frame define the Plücker coordinates of

$$
 G:X\dashrightarrow\operatorname{Gr}(n,s).
$$

This map is nonconstant. Otherwise a nonzero constant vector would annihilate the matrix of differentials. Residues at all prime divisors give a dependence among the columns of the integer matrix of their orders. A rational dependence would then exist, contradicting independence modulo constants.

#### Fixing the height scale

In the complete embedding by $L$ choose a projective frame from the dense small orbit. The embedding is nondegenerate and the orbit meets every nonempty open, so this is possible. Put the frame in standard position. Let $b$ be the joint Hilbert data of $X$ and of the graph of $f$ in these coordinates, using fixed projective embeddings of the Hilbert schemes defined over $\overline{\mathbb{Q}}$, and put

$$
 H=1+h(b),\qquad F_0=\{z\in F:z\text{ is algebraic over }\overline{\mathbb{Q}}(b)\}
$$

so that $F_0$ is countable and algebraically closed. The new frame points remain small by Lemma 2. All parameters in $F_0$ have height $O(H)$, with constants depending on the parameter, by rational evaluation and the root height bound. The system and its homogeneous identities for (2) can be taken over $F_0$ by algebraic closedness. Consequently

$$
 h(z)\le\widehat h_{f,L}(z)+C H\tag{4}
$$

with a standard $C$. If $H$ were standard-bounded, the dense small orbit in these coordinates would be finite by the degree and minimal polynomial bounds. Thus $H$ is unlimited.

All ramification components are defined over $F_0$. The functions above can be chosen over $F_0$, since principality descends along extensions of algebraically closed fields (or descend the rational function and its divisor identity and specialize on a nonempty open). Take $x$ generic over this countable $F_0$ as in Section 2. Write $x_i=f^ix$ for standard integers $i\ge0$. By (4) and $\widehat h_{f,L}(x_i)=q^i\widehat h_{f,L}(x)$ we have $h(x_i)\le CH+1$ with the *same* $C$ for all such $i$. No estimate on $q^i\widehat h_{f,L}(x)$ for nonstandard $i$ is being used.

Choose a finite linear projection $\pi:X\to\mathbb{P}^n$ over $F_0$ by general linear projection, which is possible since $F_0$ is infinite. Spread these data over a smooth open $S^\circ$ of a smooth projective parameter model $S$ with function field a finite extension of $\overline{\mathbb{Q}}(b)$ containing the needed coefficients. Write $t$ for the generic parameter. The standard family is defined over a fixed number field $k$ after descent. Shrink once so that the total space $\mathcal{X}$ over $S^\circ$ is normal with geometrically integral normal fibres, $f$ and $\pi$ are finite over this base, and the functions are units outside $\bigcup_{h < a} f^{-h}R$, with $R$ the closure of $\operatorname{Supp} R_f$. This follows on the generic fibre by normality and then by spreading. The field $K$ generated internally by $k,t,x$ has standard-bounded degree and $\rho(K)=O(H)$ by Section 3. Use a field of definition large enough for the fixed data from the outset.

**Lemma 4.** For each standard $m\ge1$, form the union $T_m$ of the finite primes of $K$ at which one or more $u_j(x_i)$, $1\le j\le s$, $0\le i < m$, fail to be units. Then

$$
 \operatorname{st}\left(\frac{1}{H[K:\mathbb{Q}]}\sum_{\mathfrak p\in T_m}\log N\mathfrak p\right)
 \le C_1
$$

with $C_1$ independent of $m$.

**Proof.** Follow [MS, Lem. 7.1]. Put $v=m+a$. Take a smooth projective resolution $Y_v$ of a graph compactification of the total space with a morphism

$$
 \Phi_v=(p,\pi f^v):Y_v\longrightarrow S\times\mathbb{P}^n
$$

and a proper birational map to $\mathcal{X}$ above $S^\circ$. The determinant of its differential defines an effective Cartier divisor

$$
 J_v\sim K_{Y_v}-p^*K_S+(n+1)(\pi f^v)^*\mathcal{O}(1).
$$

The lift $y$ of $(t,x)$ is generic over the standard ground field. Its auxiliary embedding height is $O_v(H)$ by rational evaluation. Its field is contained in $K$ because the lift is birational. Apply (V) with empty boundary and let $\epsilon$ decrease to zero at this fixed $v$. Then $(h_{K_{Y_v}})_*\le\operatorname{st}(\rho(K)/H)$. The fixed base term is $O(H)$ and $h(\pi f^v x)\le C' H$ uniformly for standard $v$ by (4). Thus $(h_{J_v})_*$ is bounded above independently of $v$.

Over $S^\circ$ the support of $J_v$ contains the entire inverse image of $\bigcup_{h < v}f^{-h}R$. Indeed this union is contained in the non-étale locus of the finite morphism from $\mathcal{X}$ to $S^\circ\times\mathbb{P}^n$. At generic points of its prime components use multiplication of ramification indices. The components fill the union by openness of the finite endomorphisms of the normal total space. If $\Phi_v$ were étale at a point above the union, the birational map to $\mathcal{X}$ would be quasi-finite there, hence locally an open immersion by Zariski's main theorem and normality. This contradicts non-étaleness downstairs.

For this fixed $v$ spread the inclusion away from finitely many standard primes. At a prime where $t$ stays in $S^\circ$, a failed unit test forces reduction into the indicated union and so into $J_v$. Its total weight is bounded by $h_{J_v}(y)+O_v(1)$ using the effective-divisor estimate over $K$. The primes where $t$ leaves $S^\circ$ have weight $O(H)$ independently of $v$, since this open was fixed in advance. Divide by $H$. Fixed exceptional primes disappear for each standard $v$. This proves the lemma.
□

### 7. The Gauss map and descent

Put $C_H=\{z\in F:h(z)=o(H)\}$. This is an algebraically closed subfield by the sum, product and polynomial root height bounds. For projective points, normalized height zero is equivalent to being defined over $C_H$, by coordinate ratios.

**Lemma 5.** For every $\eta>0$ the standard indices $i$ with $h_*(G(x_i))\ge\eta$ have upper density zero. For each fixed $r\ge0$ the image closure of
$\Psi_r=(G,Gf,\ldots,Gf^r)$ is defined over $C_H$.

**Proof.** Suppose the indicated set has positive upper density, so its orbit points are dense by Section 2. Fix $l\ge1$. Use the $l$-fold fibre power of $\mathcal{X}$ over $S^\circ$ with functions $u_{ij}$ on the respective factors. Resolve the graph of the maps to $S$ and to the copies of $\mathbb{P}^1$ given by all the functions, in a smooth projective compactification $p:Y\to S$. Let $E$ be the reduced inverse image of the base boundary or any function value $0,\infty$, with simple normal crossings. No other exceptional divisors need be included.

Take a nonzero rational top form $\beta$ on $S$ and a fixed effective divisor $P_0$ clearing its poles. The forms

$$
 p^*\beta\wedge\bigwedge_{i=1}^l\bigwedge_{j\in I_i}\mathrm d\log u_{ij},
 \qquad |I_i|=n,
$$

are sections of $K_Y+E+p^*P_0$, since logarithmic derivatives have only logarithmic poles there. Wedging with the base form removes all base terms. The associated map is the Segre product of the $l$ Gauss maps. Thus on the common open, for a lift $y$ of $(t,z_1,\ldots,z_l)$,

$$
 \sum_{\nu=1}^l h(G(z_\nu))
 \le h_{K_Y+E}(y)+h_{P_0}(t)+O_l(1).
$$

The embedding height of a lift of a tuple of standard orbit points on this open is $O_l(H)$, uniformly in the indices. Choose the accuracy in (V) before choosing the tuple. Products of the dense subsequence are dense in the fibre over the generic parameter, so choose $z_\nu$ from that subsequence avoiding the exceptional set and all open exclusions. Take a standard $m$ larger than every selected index. The contacts of $y$ with $E$ lie over the rational primes below $T_m$ or contacts with the fixed base boundary, up to standard finitely many primes. Lemma 4, the common field $K$, and Section 3 therefore give

$$
 l\eta\ \le\ \sum_{\nu=1}^l h_*(G(z_\nu))
 \ \le\ C_{\mathrm{disc}}+C_{\mathrm{primes}}+1+(h_{P_0})_*(t),
$$

with fixed right side. This is impossible for arbitrarily large $l$.

For the second assertion fix a degree in a Segre embedding of the target of $\Psi_r$. For any $\eta>0$, the indices with all $r+1$ normalized heights below $\eta$ have density one by the first assertion and a finite intersection of shifts. Their orbit points are dense. Choose a basis for the span of the degree monomial evaluation rows on the image from these points. The normalized Plücker height of the span is bounded by a fixed multiple of $\eta$ by maximal minors. The span is independent of the basis, so this height is zero. Its annihilator, the degree piece of the ideal, is defined over $C_H$. This applies to every degree.
□

#### From a constant image to an invariant derivation

Let $M$ be generated over $F$ by affine ratios of all $Gf^j$, for standard $j\ge0$. It is stable under $f^*$ and has positive transcendence degree, hence by Lemma 3 $F(X)/M$ is finite separable. For every derivation $\delta:F\to F$ killing $C_H$, first differentiate coefficients on $M$, killing the indicated ratios. This is well-defined by Lemma 5, since every finite set of relations is covered by a finite initial list whose ideal is defined over $C_H$. The resulting derivation commutes with the shift $f^*$. It extends uniquely to a derivation $\partial$ of $F(X)$ with

$$
 \partial f^*=f^*\partial .
$$

Indeed both sides are derivations relative to the same embedding and agree on $M$, so separability suffices.

At a prime divisor $A$ of $X$ let $e_A$ be the least nonnegative integer with $\partial\mathcal{O}_{X,A}\subset t_A^{-e_A}\mathcal{O}_{X,A}$ for a uniformizer $t_A$. These integers are finite and of finite support by differentiating affine generators and using the quotient rule. If $A$ maps onto $B$ with ramification index $e(A/B)$, choose a function regular at $B$ whose derivative attains pole order $e_B$ when positive. Commutation gives $e_A\ge e(A/B)e_B$. Therefore the effective Weil divisor $P_\partial=\sum_A e_A A$ satisfies $P_\partial\ge f^*P_\partial$. Intersecting with $L^{n-1}$ forces $P_\partial=0$ since pullback multiplies the degree by $q$. Normality gives regularity of the derivation on every open.

#### Descent in the complete embedding

By Section 4 a smooth projective resolution has vanishing $H^1(\mathcal{O})$. Pullback on $H^1(\mathcal{O}_X)$ is injective by normality and Leray, so $H^1(X,\mathcal{O}_X)=0$. Over $F[\varepsilon]/(\varepsilon^2)$ compare the base changes by $c\mapsto c$ and $c\mapsto c+\varepsilon\delta c$. The rule $h\mapsto h+\varepsilon\partial h$ from the second structure sheaf to the first respects the scalar relations and gives an isomorphism lifting the identity. It intertwines $f$ by commutation. Formation of the spaces of global sections here commutes with both flat field-to-dual-number base changes. The two polarizations then agree, since the kernel of reduction on Picard groups is a quotient of $H^1(X,\mathcal{O}_X)$ by the units sequence. Completeness of the embedding makes this isomorphism projective linear over the dual numbers. Thus $\delta b$ is tangent to the simultaneous projective orbit of the Hilbert point and graph.

Let $W$ be the reduced locus of $b$ over $C_H$, and $P$ the projective linear group. At the geometric generic point of $W$ all tangent directions arise by such derivations, since derivations on $C_H(b)$ into $F$ extend to $F$ in characteristic zero. The action map $P\times W\to\overline{PW}$ has generic differential rank $\dim(Pb)$, as seen at $(1,b)$ and by translation. By characteristic zero its image closure has that dimension. Hence the locally closed orbit $Pb$ is open in this irreducible closure over $F$. It contains a $C_H$-point by density of rational points over an algebraically closed ground field, even after scalar extension. Choose $\gamma\in P(F)$ sending the system and graph to data over $C_H$.

Now the forms, equations and height identities in the new coordinates may all be chosen over $C_H$. The error in (2) is $o(H)$. By Lemma 2 the transformed frame points are still small, so their ordinary heights are $o(H)$ as well. All of them are $C_H$-points of the ambient projective space. The unique projectivity carrying the standard frame to its images is defined over $C_H$ by linear algebra. Thus $\gamma\in P(C_H)$ and $b$ itself is defined over $C_H$. This contradicts $H=1+h(b)$ unlimited.

Both ramification cases have been excluded. There is no simultaneous witness in the model of Section 1. The search therefore terminates, and its output is valid by the standard model argument. This proves Theorem 1 subject to (V) and (J). □

### Scope and verification status

Given a program for (V), the algorithm takes the following form. At stage $j$ simulate $j$ steps of each of the first $j$ enumerated valid inputs to (V). Retain every axiom obtained so far. Check proof strings of length at most $j$ using these axioms and the base theory, for conclusions with $1\le m\le j$. Return the first such $m$. Every finite proof in the union is eventually reached. No test for nonstandard heights, resolution of the hypothetical systems over $F$, or effective bound in (J) enters this program. It gives no practical running time or evaluated numerical bound. Without effectiveness in (V), one can instead take an ultrapower of actual counterexamples to every $m$ and use the ordinary fixed instances of (V) by transfer, obtaining the existence version. The argument here has not been machine checked. In particular, the source [R] is cited for comparison only. The proof search and the use of infinitesimal heights on non-dense orbits are not certified by that repository.

## 参考文献

**[MS]** JustARandomGuy (contributor), *A Proposed Proof of the Morton–Silverman Uniform Boundedness Conjecture in All Dimensions*, [Hexagon 2612.01840v1](https://hexagonmath.org/2612.01840v1), 13 December 2026. AI-generated proposal, especially §§3–8.

**[V]** OpenAI, [*Vojta's conjecture and strong Bombieri–Lang*](https://github.com/openai/math/blob/main/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/paper.pdf), 11 December 2026, Theorem A and §2.

**[J]** T. Jiang and J. Li, *Virtual Two-Step Nilpotency of the Fundamental Groups of Special Quasi-Projective Varieties*, [arXiv:2611.14283v2](https://arxiv.org/abs/2611.14283v2), Theorem 1.1.

**[MZ]** S. Meng and D.-Q. Zhang, *Building blocks of polarized endomorphisms of normal projective varieties*, [arXiv:1606.01345](https://arxiv.org/abs/1606.01345), Theorem 1.3 and Corollary 1.4.

**[K]** J. Kollár, *Rational Curves on Algebraic Varieties*, Springer, 1996, Ch. I, families of cycles and Chow varieties.

**[FC]** G. Faltings and C.-L. Chai, *Degeneration of Abelian Varieties*, Springer, 1990, Chs. IV–V.

**[Mu]** D. Mumford, *Hirzebruch's proportionality theorem in the noncompact case*, Invent. Math. 42 (1977), 239–272, §3.

**[Del]** P. Deligne, *Théorie de Hodge II*, Publ. Math. IHÉS 40 (1971), 5–57, §3.

**[R]** Rogueon-AI, [MSPN/Target.lean](https://github.com/Rogueon-AI/Morton-Silverman-Uniform-Boundedness-Conjecture-Proof/blob/main/MSPN/Target.lean) and [KVConditional.lean](https://github.com/Rogueon-AI/Morton-Silverman-Uniform-Boundedness-Conjecture-Proof/blob/main/KVConditional.lean), statement of MSPN.Uniform and the conditional theorem, accessed 14 December 2026.

**[G]** D. Goel, *The Morton–Silverman (1994) Conjecture Holds on the Projective Plane — Zariski-Dense Orbits Obey Dynamical Lang*, [Hexagon 2612.01690v1](https://hexagonmath.org/2612.01690v1), 13 December 2026.
