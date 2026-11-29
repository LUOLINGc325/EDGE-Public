# A sharp cell-type coverage boundary for identifying inhibition stabilization

*Research draft · 29 November 2026*

*Produced by a continuing multi-model collaborative research system.*

## Abstract

We study whether inhibition stabilization is identifiable from ideal coordinate perturbations and recordings in a finite population-rate model. The entire network is stable, every recurrent connection has a strict sign consistent with its known excitatory or inhibitory source type, and independent background-noise variances are fixed and known. Each recorded coordinate can also be driven separately. We prove an exact classification of observation masks for uniform identifiability over this model class: observing and driving every excitatory coordinate, or every inhibitory coordinate, suffices; if at least one coordinate of each type is hidden, uniform identification fails. In the latter case, in every admissible dimension and for every prescribed positive diagonal noise covariance, a nonempty open set of stable, controllable and observable models has observationally equivalent partners with the opposite inhibition-stabilization status. Equivalence includes the entire transfer matrix and the controlled Gaussian output-path law, not only a static response or power spectrum. Rational three-coordinate examples make the ambiguity directly checkable, including when the only observed coordinate is excitatory. The classification extends to arbitrary prescribed leak rates, while a separate four-coordinate construction shows exact ambiguity even with identical known leaks and no self-connections. Well-posed observation-adapted feedback cannot separate the constructed pairs. The theorem concerns a fully specified linearized population model and a worst-case observation-design guarantee. It neither asserts that every partially observed circuit is ambiguous nor overturns model-specific biological inferences.

## 1. Question, scope and relation to previous work

Inhibition-stabilized networks (ISNs) have a stable complete circuit but an unstable excitatory subcircuit when inhibitory activity is held fixed. Ozeki et al. [1] linked this mechanism to surround suppression using theoretical models and physiological measurements. Sanzeni et al. [2] investigated its prevalence experimentally. The interpretation of perturbation responses depends on which coordinates are stimulated and measured. Sadeh et al. [3] and Sadeh and Clopath [4] examined population coverage and patterned perturbations in specified network classes. Miller and Palmigiano [5] related static response determinants to instability of complementary subnetworks. Wu and Miller [6] showed that inter-regional coupling can decouple a local paradoxical response from local ISN status.

There is also a much broader identifiability literature. Hidden neurons can change effective interactions at all frequencies, and distinct hidden circuits can have the same effective dynamics [7]. Similarity ambiguity and spectral-factor ambiguity in stochastic network reconstruction are established concepts [8]. Structured cell-type and spatial models supply additional constraints [9,10]. Recent flow-based connectivity inference also explicitly discusses latent linear gauge freedom [11]. The present paper does not claim to discover latent-state ambiguity, the Schur complement, whitening, or Gaussian invariance under orthogonal transformations.

The question addressed here is more specific. With fixed dimension, known cell-type labels, strict Dale signs, completely known independent noise, and a minimal realization, which coordinate observation masks guarantee that the ISN label is determined by ideal, unlimited intervention data? The candidate contribution is a necessary-and-sufficient coverage classification for this exact class, together with nondegenerate counterexamples satisfying all these restrictions simultaneously. No cited source is represented as explicitly posing this complete theorem as an open conjecture. Absence of a matching statement in the examined sources is a bounded literature comparison, not a certificate of worldwide novelty.

## 2. Model and definitions

Let the finite coordinate set V be partitioned into nonempty sets E and I. Coordinates represent rate populations; within-population recurrence is allowed. Fix a nonempty observation set O and let $H=V\setminus O$. Let P_O select the coordinates in O, so $P_O P_O^T$ is the identity on the observed space. Every coordinate in O can be driven independently and is recorded separately. Inputs are calibrated coordinate currents, not an unknown mixing of channels.

The drift has the form

$$A=-I_V+W.$$

We impose strict Dale signs on every entry of W: $W_{ij}>0$ when j belongs to E, and $W_{ij}<0$ when j belongs to I. In particular $A_{jj}>-1$ for j in E and $A_{jj}<-1$ for j in I. All off-diagonal entries are nonzero; the directed connectivity graph is complete and hence strongly connected. These diagonal assumptions concern population recurrence and should not be interpreted as a microscopic no-autapse model.

The full matrix A is Hurwitz: all its complex eigenvalues have negative real part. Write $\alpha(M)$ for the largest real part of an eigenvalue of M. A strict non-ISN has $\alpha(A_{EE})<0$, and a strict ISN has $\alpha(A_{EE})>0$. We exclude $\alpha(A_{EE})=0$ from the binary label class. The sufficiency arguments below also detect closed-right-half-plane boundary roots when needed.

The measured linear stochastic model is

$$dX_t=(AX_t+P_O^T u(t))dt+Q^{1/2}dB_t,\qquad Y_t=P_O X_t,$$

where Q is a prescribed, known, positive diagonal matrix and B is standard Brownian motion. We consider zero initial state or the centered stationary initial Gaussian law appropriate to A, independent of subsequent noise. A deterministic input is locally integrable; on finite horizons this gives the usual unique linear solution. The transfer matrix is

$$G_O(z)=P_O(zI_V-A)^{-1}P_O^T.$$

A realization is minimal here when $(A,P_O^T)$ is controllable and $(P_O,A)$ is observable. This excludes explanations based on appending a dynamically inaccessible unstable mode.

Two models are observation-equivalent if they have the same output-path law on every finite time interval for every deterministic input under the specified initialization convention. Equivalent models have the same G_O. Our constructions give a pathwise coupling, which proves more than equality of any finite list of moments or frequencies.

Uniform identifiability of the binary ISN label means that every two models in the class which are observation-equivalent have the same label. A failure of this uniform property is an existence statement about ambiguous pairs, not a claim about every individual model.

## 3. Main coverage theorem

**Theorem 1 (uniform coverage classification).** Fix $V=E\sqcup I$ with E and I nonempty, nonempty O, and any positive diagonal Q. In the class just defined, the ISN label is uniformly identifiable if and only if

$$E\subseteq O\quad\text{or}\quad I\subseteq O.$$

If H contains at least one E coordinate and one I coordinate, there exist a fixed invertible matrix S, acting only on H, and a nonempty open subset U of the real drift-matrix space such that, for every A in U:

1. A and $A'=SAS^{-1}$ satisfy all strict Dale and full-stability requirements with the same E/I labels;
2. both are controllable and observable from O;
3. $A_{EE}$ is Hurwitz and $\alpha(A'_{EE})>0$;
4. $SP_O^T=P_O^T$, $P_O S=P_O$, and $SQS^T=Q$;
5. the two controlled output-path laws are identical for both allowed initializations.

The open set is a set of first matrices A. The associated pairs (A,SAS^{-1}) form a constrained graph and are not asserted to contain an open set in the product of two unrestricted matrix spaces.

### 3.1 Sufficiency when all E coordinates are observed

For real z sufficiently large, the Neumann expansion gives

$$G_O(z)=z^{-1}I_O+z^{-2}A_{OO}+O(z^{-3}).$$

Thus the exact transfer matrix determines $A_{OO}$. If E is contained in O, it determines $A_{EE}$ and hence its label. This argument does not require any stochastic information or minimality.

### 3.2 Sufficiency when all I coordinates are observed

The observed transfer matrix contains the I-by-I block

$$G_I(z)=P_I(zI_V-A)^{-1}P_I^T.$$

Jacobi's complementary-principal-minor identity gives the rational identity

$$\det G_I(z)=\frac{\det(zI_E-A_{EE})}{\det(zI_V-A)}.\tag{1}$$

One way to verify (1) is to work where both principal blocks and the full matrix are invertible, apply the Schur complement formula, and then extend equality as a rational identity. Since A is Hurwitz, its characteristic polynomial has no zero in the closed right half-plane. Consequently every right-half-plane root of $\det(zI_E-A_{EE})$, with algebraic multiplicity, remains a zero of $\det G_I$ without cancellation. The exact data therefore determine whether $\alpha(A_{EE})>0$, and also whether a boundary eigenvalue occurs when there is no unstable one. Negative-real-part roots may cancel; they are not needed for the binary decision.

The matrix identity is classical. Its static complementary-subnetwork interpretation is closely related to [5]. It is included as the positive half of the classification, not presented as a new determinant theorem.

## 4. Exact three-coordinate ambiguities

**Lemma 2 (an observed inhibitory coordinate).** Use the fixed order $(E_h,I_h,I_o)$, set $B=e_3$, $C=e_3^T$, and let

$$A_0=\begin{pmatrix}-1/2&-1&-1\\4&-2&-1\\1&-1&-2\end{pmatrix},\qquad
T=\begin{pmatrix}12/13&5/13&0\\-5/13&12/13&0\\0&0&1\end{pmatrix}.$$

Then

$$A_1=TA_0T^T=\begin{pmatrix}58/169&-334/169&-17/13\\511/169&-961/338&-7/13\\7/13&-17/13&-2\end{pmatrix}.$$

Both $W_k=A_k+I$ have strict Dale signs for the same type assignment. Their excitatory principal blocks are the scalars -1/2 and 58/169. Their shared characteristic polynomial is

$$\det(zI-A_k)=\frac{(z+1)(2z^2+7z+13)}2,$$

so their eigenvalues are $-1$ and $(-7\pm i\sqrt{55})/4$. Both complete circuits are stable. Direct computation gives

$$\det[B,A_0B,A_0^2B]=7/2,\quad
\det\begin{pmatrix}C\\CA_0\\CA_0^2\end{pmatrix}=-7/2.$$

Orthogonal similarity preserves these ranks. The exact shared transfer function is

$$G(z)=\frac{2z^2+5z+10}{(z+1)(2z^2+7z+13)}.\tag{2}$$

All assertions follow by rational multiplication and the displayed factorization. For transfer equality, T fixes B and C, so the resolvents are conjugate without altering either channel. The static gain is 10/13 in both models. The counterexample is therefore a failure of every dynamic test based on this channel, not merely agreement of one static sign.

**Lemma 3 (an observed excitatory coordinate).** If the observed coordinate instead has type E, take the fixed order $(E_h,I_h,E_o)$ and

$$\widetilde A_0=\begin{pmatrix}-1/2&-1&1/10\\4&-2&1/10\\1/10&-1/10&-1/2\end{pmatrix}.$$

Use the same $T$ and set $\widetilde A_1=T\widetilde A_0T^T$. The hidden $2\times2$ block of $\widetilde A_1$ is the corresponding block of $A_1$; its entries connecting to coordinate 3 are (17/130,7/130) in column 3 and (7/130,-17/130) in row 3, with diagonal -1/2.

The first excitatory principal block has eigenvalues -2/5 and -3/5. The determinant of the second excitatory principal block is -3019/16900, so it has a positive real eigenvalue. Both full matrices have characteristic polynomial

$$z^3+3z^2+\frac{25}4z+\frac{507}{200}.$$

All coefficients are positive and 3(25/4)-507/200=3243/200>0; the cubic Hurwitz criterion proves full stability. The controllability and observability determinants are 7/200 and -7/200. The shared transfer function is

$$\widetilde G(z)=\frac{100(2z^2+5z+10)}{200z^3+600z^2+1250z+507}.$$

The same explicit multiplication verifies strict Dale signs. This seed covers observation sets containing no inhibitory coordinate.

## 5. Complete stochastic equivalence and calibrated noise

**Lemma 4 (noise-preserving hidden similarity).** Suppose $A'=SAS^{-1}$, $SP_O^T=P_O^T$, $P_O S=P_O$ and $SQS^T=Q$. Then the controlled output-path laws agree for zero and centered stationary initialization.

*Proof.* For zero initialization, transform a solution by X'_t=S X_t. Its drift becomes A' X'_t+P_O^T u(t), its observed path is unchanged, and its noise increment has covariance SQS^T dt=Q dt. More explicitly, $Q^{-1/2}S Q^{1/2}$ is orthogonal, so it transforms standard Brownian motion to standard Brownian motion. This constructs the second process with the same specified coordinatewise independent diffusion law. Linear existence and uniqueness identify its law with the second model.

For stationary initialization, the unique covariance is

$$\Sigma_A=\int_0^\infty e^{At}Q e^{A^Tt}\,dt,$$

which converges because A is Hurwitz. Substitution shows $\Sigma_{A'}=S\Sigma_A S^T$. Coupling the initial states by this same S, independently of future noise, gives identical output paths again. This also proves equality of every finite-dimensional Gaussian distribution. Continuous paths make these distributions determine the path law. $\square$

For $Q=I$, the two seeds satisfy the lemma with S=T. To obtain a pair for any prescribed positive diagonal Q, put $D=Q^{1/2}$, define $A_k^Q=D A_k D^{-1}$, and set $S=DTD^{-1}$. Positive diagonal conjugation preserves the signs of every entry, leaves diagonal entries unchanged, and conjugates the excitatory principal block by D_E. It therefore preserves Dale signs, complete stability and ISN status. Since T acts only on hidden coordinates, S fixes every observed coordinate both as an input vector and as an output covector. Finally $SQS^T=Q$. Minimality also persists: D^{-1}P_O^T equals P_O^T times an invertible diagonal input scaling, and similarly on outputs.

The whitening calculation is standard. Its role is to verify that the constructed ambiguity does not rely on unknown noise strength, unknown correlation, or equal variances. No claim is made when extra experiments alter hidden-coordinate noise covariance in a separately calibrated way.

**Corollary 5 (statistical decision limit).** For any of these opposite-label pairs, any measurable binary decision rule based on any fixed number of independent repetitions of any allowed deterministic-input experiments has worst-case error at least 1/2. With equal prior weights its Bayes error is exactly 1/2, and the likelihood ratio is one wherever defined.

*Proof.* The data laws under the two labels are the same probability measure P. If a randomized rule returns label 1 with probability p under P, its two error probabilities are p and 1-p. Their maximum is at least 1/2 and their average equals 1/2. Products and input changes preserve equality. $\square$

This is an exact information obstruction within the model class, not a finite-sample rate calculation. Identical independent measurement noise, filtering or subsampling cannot separate already identical output laws.

## 6. Arbitrary dimension, arbitrary observation mask, and minimality

We now prove the converse in Theorem 1. First assume $Q=I$. Choose one hidden E coordinate h_E and one hidden I coordinate h_I. Choose any observed coordinate o. If o is inhibitory, embed Lemma 2 on (h_E,h_I,o); otherwise embed Lemma 3. Put all remaining coordinates initially on independent stable diagonal dynamics: diagonal -1/2 for extra E coordinates and -2 for extra I coordinates. Extend T by the identity outside (h_E,h_I).

At this block-diagonal starting point, both full matrices are Hurwitz. The original full excitatory principal block is Hurwitz; the conjugate has a strictly positive excitatory eigenvalue. For every off-diagonal entry not already specified by the seed, add epsilon if its source column is E and minus epsilon if its source column is I. All such entries are nonzero for epsilon>0.

The only delicate signs in the conjugate involve the hidden rotated pair. A new column of either type has a common sign in its two entries at this pair. Its unsigned vector $(1,1)^T$ is transformed by R into $(17/13,7/13)^T$, preserving both signs. A new row has entries with source signs (1,-1) across the pair; after multiplication by R^T they become (7/13,-17/13), again preserving the source signs. Other new entries are unchanged. Seed entries and diagonal signs remain as before. Thus both matrices are strictly Dale for every sufficiently small positive epsilon.

Hurwitz stability and the strict signs of the two excitatory spectral abscissae are open conditions on finite matrices. They therefore persist for sufficiently small epsilon. This produces a nonempty open set V_0 of first matrices on which the drift and conjugate have all the required strict sign and stability properties. The claim of openness refers to matrices near the constructed positive-epsilon point, not to the original block-diagonal boundary point.

It remains to ensure minimality without hidden inaccessible modes. Fix the observed coordinate o. Define polynomial functions

$$f(A)=\det[e_o,Ae_o,\ldots,A^{n-1}e_o],\qquad
g(A)=\det\begin{pmatrix}e_o^T\\e_o^TA\\\vdots\\e_o^TA^{n-1}\end{pmatrix}.$$

Neither polynomial is identically zero: a cyclic permutation matrix with o as the cycle origin gives a basis of iterates for both expressions. Their product is therefore a nonzero real polynomial. A nonzero real polynomial cannot vanish on a nonempty open subset of Euclidean space. Consequently V_0 contains a matrix with $f(A)g(A)$ nonzero. The intersection

$$U=V_0\cap\{A:f(A)g(A)\ne0\}$$

is nonempty and open. Every matrix in U is controllable and observable even from the single anchor coordinate o, hence also from O. Conjugation by T, which fixes all observed channels, preserves these properties. Lemma 4 gives exact path-law equivalence. The diagonal rescaling in Section 5 transports this open family to any prescribed Q. This proves the converse and completes Theorem 1.

The polynomial argument selects a genuinely minimal perturbation inside a fully strict feasible region. It does not assume that the symmetric all-epsilon matrix itself is minimal, and it does not invoke a random numerical search as proof of existence.

## 7. A continuous equivalence family and local rate realization

For the inhibitory-observation seed, write $R(\theta)=\left(\begin{smallmatrix}c&s\\-s&c\end{smallmatrix}\right)$, where $\theta\in[0,\arctan(5/12)]$, $c=\cos\theta$, $s=\sin\theta$ and $t=\tan\theta\in[0,5/12]$. Set $T(\theta)=\operatorname{diag}(R(\theta),1)$. For $A(\theta)=T(\theta)A_0T(\theta)^T$,

$$A_{11}(t)=\frac{-1/2+3t-2t^2}{1+t^2}.$$

The relevant zero is $t_*=(3-\sqrt5)/4$, strictly between $0$ and $5/12$. All members have the same stable full spectrum, transfer and controlled Gaussian output law, but the ISN label changes as $t$ crosses $t_*$. The hidden off-diagonal entries are

$$A_{12}(t)=\frac{-1-(3/2)t-4t^2}{1+t^2},\quad
A_{21}(t)=\frac{4-(3/2)t+t^2}{1+t^2}.$$

They retain their strict signs. The hidden diagonal recurrence entries are (1/2+3t-t^2)/(1+t^2)>0 for E and (-1-3t+t^2/2)/(1+t^2)<0 for I. Entries connecting to the observed I have the signs of -(c+s), s-c, c-s and -(c+s), respectively. Since t<1, these are correct. Similarity preserves minimality for the entire family.

**Proposition 6 (positive local rate realization).** The two rational inhibitory-observation seeds arise as exact active-region dynamics of threshold-linear population networks with strictly positive baseline rates and external drives, starting at their respective baseline equilibria.

*Proof.* Let

$$r_0^*=(1,3,3)^T,\quad r_1^*=(27/13,31/13,3)^T,$$

and

$$b_0=(13/2,5,8)^T,\quad b_1=(103/13,55/26,8)^T.$$

Direct multiplication gives $r_1^*=Tr_0^*$, $b_k=-A_kr_k^*$, and $b_1=Tb_0$. All entries are positive. With $W_k=A_k+I$, consider

$$\dot r_k=-r_k+[W_kr_k+b_k+e_3u(t)]_+.$$

At baseline, the rectifier argument equals $r_k^*>0$. The stable linear convolution has finite $L^\infty$ gain. Therefore, for all sufficiently small bounded deterministic inputs, both the state deviations and the changes in rectifier arguments remain below the positive baseline margins, uniformly in time. More explicitly, if $M_k=\int_0^\infty\|e^{A_kt}e_3\|_\infty\,dt$, then the deviation norm is at most $M_k\|u\|_\infty$; the rectifier-argument deviation is at most $(\|W_k\|_\infty M_k+1)\|u\|_\infty$. Here the matrix norm is the induced infinity norm, and both trajectories start at their specified equilibria. Choosing the input radius below each positive margin divided by these finite constants keeps both rectifiers active. Their deviations then solve the two linear systems and have identical observed responses. $\square$

This proposition is deterministic and local in input amplitude. Gaussian noise has unbounded support and can leave the active region. The all-path Gaussian theorem is exact for the stated linear fluctuation model, not a theorem about global noisy threshold-linear or spiking networks.

## 8. Known heterogeneous leakage

**Theorem 7 (prescribed leak rates).** The uniform-identifiability classification of Theorem 1 remains true if the common leakage normalization is replaced by any fixed known positive diagonal matrix $\Lambda$, and the drift is $A=-\Lambda+W$ with the same strict column signs on every entry of W. The arbitrary prescribed positive diagonal Q and nonempty open-family conclusions are unchanged.

*Proof.* The two identification arguments depend only on A and the observed channels, so they are unchanged. For the converse choose one hidden E/I pair, let $\lambda_E$ and $\lambda_I$ be its two prescribed leak rates, and put

$$a=\lambda_E/4,\quad M>\max\{\lambda_I,a\},\quad b>0,\quad t=5/12,$$
$$d=b+2a/t+(a+M)t.$$

Start with the hidden drift

$$H_0=\begin{pmatrix}-a&-b\\d&-M\end{pmatrix}.$$

The planar rotation R with cosine 12/13 and sine 5/13 gives the exact simplification

$$RH_0R^T=H_1=\begin{pmatrix}a&-b-(a+M)t\\b+2a/t&-M-2a\end{pmatrix}.\tag{3}$$

Both matrices have trace -(a+M)<0 and determinant aM+bd>0, and hence are Hurwitz. Their excitatory diagonal entries are -a and a. After adding the same prescribed leak, the E diagonal recurrence is positive on both sides since $a<\lambda_E$. The I diagonal recurrence is negative on both sides since $M>\lambda_I$. All off-diagonal signs are strict.

Initially leave every other coordinate independent with diagonal $-\lambda_j/2$ for E or $-2\lambda_j$ for I. Both full drifts are then Hurwitz, the first E block is Hurwitz and the second has a positive eigenvalue a. Introduce small off-diagonal couplings of magnitude epsilon and the sign of the source type. The sign-preservation calculation in Section 6 applies to the hidden rotation without change. For small positive epsilon the full drifts and E blocks retain their strict spectral properties. In the resulting nonempty open set, the same nonzero-polynomial argument supplies controllability and observability from any chosen observed anchor. Finally, positive diagonal scaling by Q^{1/2} preserves diagonals and commutes with $\Lambda$, so it also preserves the prescribed-leak sign conditions. Lemma 4 supplies path-law equality. $\square$

This extension removes an equal-leak assumption. It continues to allow within-population recurrence. The next result imposes the separate, stronger constraint of exactly zero recurrent diagonal.

## 9. An exact ambiguity without self-connections

Consider a different restricted class: A=-I+W, $W_{jj}=0$, and every off-diagonal W_ij has the strict sign of its source type. The diagonal restriction changes the parameter class, so Theorem 1's full-dimensional open-set assertion is not automatically a theorem for this class.

**Theorem 8 (zero-diagonal four-coordinate witness).** There are two four-coordinate, strictly signed off-diagonal Dale networks, with identical known leakage I, zero recurrent diagonal, fixed types $(E_1,E_2,I_h,I_o)$, and fixed known $Q=I$, such that both are Hurwitz and minimal from I_o alone, have opposite ISN labels, and have identical controlled output-path laws. The equivalence persists if E_2 is also independently driven and observed, and a corresponding pair exists for every prescribed positive diagonal Q.

*Proof.* Define

$$B_0=\begin{pmatrix}
-1&1/2&-3&-1\\
1/2&-1&-1/10&-1\\
3&8&-1&-1\\
1&1&-1/10&-1
\end{pmatrix},\qquad
U=\begin{pmatrix}
12/13&0&5/13&0\\
0&1&0&0\\
-5/13&0&12/13&0\\
0&0&0&1
\end{pmatrix}.$$

Here B_0 denotes a drift, not an input matrix. Direct multiplication gives

$$B_1=UB_0U^T=\begin{pmatrix}
-1&46/13&-3&-17/13\\
11/26&-1&-37/130&-1\\
3&187/26&-1&-7/13\\
23/26&1&-31/65&-1
\end{pmatrix}.\tag{4}$$

Both diagonals are exactly -1, so both recurrent diagonals vanish. All remaining entries have strict Dale signs for the same labels. U is orthogonal and fixes coordinates 2 and 4. The original E block has eigenvalues -1/2 and -3/2. The second E block is

$$\begin{pmatrix}-1&46/13\\11/26&-1\end{pmatrix},$$

with eigenvalues $-1\pm\sqrt{253}/13$. Since 253>169, its larger eigenvalue is positive.

The shared complete characteristic polynomial is

$$p(z)=z^4+4z^3+\frac{349}{20}z^2+\frac{717}{20}z+\frac{193}{40}.$$

Its Hurwitz leading determinants are

$$\Delta_1=4,\quad\Delta_2=\frac{679}{20},\quad
\Delta_3=\frac{455963}{400},\quad
\Delta_4=\frac{193}{40}\frac{455963}{400}.$$

All are positive. The quartic Hurwitz criterion proves that the full systems are stable. Their single-I-port controllability and observability determinants are, respectively,

$$\det[e_4,B_0e_4,B_0^2e_4,B_0^3e_4]=-\frac{13137}{40},$$
$$\det\begin{pmatrix}e_4^T\\e_4^TB_0\\e_4^TB_0^2\\e_4^TB_0^3\end{pmatrix}=\frac{3697}{80}.$$

They are nonzero. The scalar transfer is

$$G_4(z)=\frac{2(20z^3+60z^2+251z+454)}{40z^4+160z^3+698z^2+1434z+193}.$$

The same fixed U conjugates the full resolvent and fixes both potential observed ports. Thus $O=\{4\}$ and $O=\{2,4\}$ each give identical full transfer matrices, and minimality for the latter follows from that for the former. Lemma 4 proves equality of complete output-path laws, not just the displayed scalar transfer. Positive diagonal conjugation for an arbitrary fixed Q leaves all diagonal entries -1, so it also preserves zero recurrence. $\square$

**Proposition 9 (a zero-self-connection equivalence path).** Rotate only the hidden coordinates 1 and 3 by angle $\theta\in[0,\arctan(5/12)]$, with $t=\tan\theta\in[0,5/12]$, and define $B(\theta)=U(\theta)B_0U(\theta)^T$. Every full matrix is Hurwitz and minimal and every recurrent diagonal remains zero. All off-diagonal Dale signs are strict. The ISN boundary is crossed at

$$t_*^{(0)}=\frac{79-\sqrt{4081}}{72}\in(0,5/12),$$

while every observed transfer and Gaussian output-path law stays unchanged for $O=\{4\}$ or $O=\{2,4\}$.

*Proof.* The hidden 2-by-2 drift is -I+3J with $J=\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)$. It commutes with planar rotations, so its diagonal and two internal entries are unchanged. The other two diagonals are unchanged because U fixes their coordinates. The E-block off-diagonal entries become

$$p_\theta=c/2+8s,\qquad q_\theta=c/2-s/10,$$

and are positive on the interval. Their product is

$$p_\theta q_\theta=\frac{1/4+(79/20)t-(4/5)t^2}{1+t^2}.$$

The E eigenvalues are $-1\pm\sqrt{p_\theta q_\theta}$. The equation $p_\theta q_\theta=1$ is $36t^2-79t+15=0$; its smaller root is the displayed $t_*^{(0)}$, while its larger root exceeds 5/12. The remaining strict signs follow from c>s, c/2>s/10, 8c>s/2 and c>s/10. Conjugacy preserves full stability, minimality and output equivalence. $\square$

This one-parameter family is not asserted to be an open set in the full space of fixed-diagonal drifts, and no arbitrary-dimension zero-diagonal coverage classification is proved here. In particular, with only one E coordinate and exactly zero self-connection, its E principal block is the negative leak, so an ISN is impossible. This explains why the unrestricted class's mask classification must not be silently transferred to the no-self-connection class.

**Proposition 10 (positive no-self-connection operating points).** The no-self-connection pair has positive rates and drives, with identical observed baselines, and is realized locally by threshold-linear dynamics with zero recurrent diagonal.

*Proof.* Choose

$$r_0^*=(1,1,1,20)^T,\quad r_1^*=(17/13,1,7/13,20)^T,$$
$$b_0=(47/2,103/5,10,181/10)^T,\quad
b_1=(332/13,103/5,5/26,181/10)^T.$$

Direct multiplication gives $r_1^*=Ur_0^*$, $b_k=-B_kr_k^*$, and $b_1=Ub_0$. Every entry is positive, and U fixes both observed baseline coordinates. Starting at the respective displayed equilibria and applying the explicit active-region bound in Proposition 6, with input matrix P_O^T, proves equality of observed deterministic responses to all sufficiently small bounded inputs. The recurrent matrices B_k+I have zero diagonal. The Gaussian linear-model statement remains distinct from this local nonlinear realization. $\square$

## 10. Observation-adapted interventions

**Proposition 11 (well-posed causal feedback cannot separate a constructed pair).** For either seed, the open families of Theorems 1 and 7, or the zero-diagonal family of Theorem 8, replace deterministic inputs by the same causal policy based only on the observed history, time, and an external random seed independent of both the initial state and all future Brownian increments. Suppose the closed-loop equations admit unique laws for both models under that policy. Then their observed closed-loop path laws coincide. In particular, the equal-prior label error remains 1/2 for any measurable decision based on such an experiment.

*Proof.* Use the noise-preserving hidden similarity from Lemma 4 and the same external random seed. If X solves the first closed-loop equation, X'=SX has exactly the same observed history since $P_OS=P_O$. The policy therefore supplies the same control signal along both coupled histories. The transformed drift and noise are exactly those of the second closed-loop equation. Uniqueness in law identifies the resulting process with that model's specified experiment. The outputs agree pathwise in this coupling; the binary decision proof is the same as Corollary 5. $\square$

The well-posedness condition is explicit; the proposition is not an assertion that every arbitrary feedback functional defines a valid stochastic experiment. Direct stimulation of hidden coordinates, additional intracellular-current observables, changes of the prescribed Q, and arbitrary excursions into a nonlinear regime are outside this equivalence statement.


## 11. Interpretation and limitations

The coverage theorem separates two questions. Better temporal resolution and more trials can identify an exact observed transfer matrix, yet they need not identify the hidden excitatory stability label. A mixture of hidden E and I coordinates admits a noise-preserving change of hidden realization which preserves every accessible experiment while changing that label. In contrast, coverage of an entire cell type supplies either the excitatory drift directly or its unstable spectrum through a complementary determinant.

The result is a worst-case guarantee for an unrestricted strict-sign population class. It does not require sampling every cell of both types, and it does not say that particular incomplete recordings cannot establish ISN under additional connectivity, spatial, gain, emission-map, synaptic-conductance or nonlinear information. It also does not identify which type is cheaper to cover experimentally. The exact coordinate-actuation assumption is strong: I-only stimulation with passive E recording is a different protocol. Known labels alone do not make the activity of unrecorded coordinates observable.

The main coverage class allows within-population recurrence and fixed linearized gains. Theorem 7 allows prescribed heterogeneous leakage. Theorems 8-10 separately show that the ambiguity also occurs in a concrete fixed-leak, zero-self-connection class, without asserting its arbitrary-dimension classification. The results do not impose sparse anatomy, nonlinear transfer functions known over arbitrary operating ranges, or the complete baseline drives to hidden populations. The examples establish neither clinical claims nor a reinterpretation of any particular physiological dataset. A statement about the global ISN label cannot be substituted for the local-region question considered in [6].

The proof uses standard system-realization and matrix tools. Its proposed new content is their simultaneous compatibility with all physical sign, known-noise, minimality and observation-mask conditions. This is a theoretical research draft. It has not undergone external peer review, and neither global priority nor a machine-checked proof is asserted.

## References and access scope

[1] H. Ozeki, I. M. Finn, E. S. Schaffer, K. D. Miller, D. Ferster. Inhibitory stabilization of the cortical network underlies visual surround suppression. Neuron 62(4), 578-592 (2009). DOI: 10.1016/j.neuron.2009.03.028. Complete author-hosted main article obtained; relevant definitions, models and results examined; supplementary material not audited: https://www.columbia.edu/cu/neurotheory/pdfs/Ozeki_et_al_2009.pdf .

[2] A. Sanzeni et al. Inhibition stabilization is a widespread property of cortical networks. eLife 9:e54875 (2020). DOI: 10.7554/eLife.54875. A complete 39-page university-hosted PDF was obtained; relevant experiments, subtype stimulation and limitations were examined. Not every appendix calculation was independently checked.

[3] S. Sadeh et al. Assessing the role of inhibition in stabilizing neocortical networks requires large-scale perturbation of the inhibitory population. Journal of Neuroscience 37(49), 12050-12067 (2017). DOI: 10.1523/JNEUROSCI.0963-17.2017. Primary article: https://www.jneurosci.org/content/37/49/12050 . Primary indexed excerpts and metadata examined; full-proof audit not claimed.

[4] S. Sadeh and C. Clopath. Patterned perturbation of inhibition can reveal the dynamical structure of neural processing. eLife 9:e52757 (2020). DOI: 10.7554/eLife.52757. The complete 61-page Imperial accepted manuscript was obtained; pattern-specific perturbation and analytic sections were examined, without an equation-by-equation audit of all supplements.

[5] K. D. Miller and A. Palmigiano. Generalized paradoxical effects in excitatory/inhibitory networks. bioRxiv (2020). DOI: 10.1101/2020.10.13.336727. Complete 20-page author-hosted preprint obtained; complementary-subnetwork analysis and discussion examined. Retrieved version is a preprint.

[6] Y. K. Wu and K. D. Miller. Inter-regional interactions uncouple within-region inhibition stabilization and paradoxical responses. bioRxiv (2026). DOI: 10.64898/2026.09.09.750483. PubMed metadata, abstract and figure descriptions examined; direct PMC text was challenged. Retrieved version is a preprint.

[7] B. A. W. Brinkman, F. Rieke, E. Shea-Brown, M. A. Buice. Predicting how and when hidden neurons skew measured synaptic interactions. PLoS Computational Biology 14(10):e1006490 (2018). DOI: 10.1371/journal.pcbi.1006490. Publisher full text examined, including effective dynamics and degeneracy discussion.

[8] D. Hayden, Y. Yuan, J. Goncalves. Network identifiability from intrinsic noise. IEEE Transactions on Automatic Control 62 (2017). DOI: 10.1109/TAC.2016.2640219. Complete 11-page Cambridge accepted manuscript obtained; assumptions, equivalence results, Section V and Lemma 6 examined. No complete audit of its own counterexamples is claimed. General stochastic-realization ambiguity is prior work.

[9] H. Y. Chau, K. D. Miller, A. Palmigiano. Exact linear theory of perturbation response in a space- and feature-dependent cortical circuit model. Proceedings of the National Academy of Sciences 122(31):e2426758122 (2025). DOI: 10.1073/pnas.2426758122. Publisher full text obtained; model, abstract and relevant results examined, without a complete audit of all supplements.

[10] A. Jha, D. Gupta, C. D. Brody, J. W. Pillow. Disentangling the roles of distinct cell classes with cell-type dynamical systems. Advances in Neural Information Processing Systems 37, 33668-33690 (2024). DOI: 10.52202/079017-1060. Official 23-page conference paper obtained; model, E/I emissions and discussion examined, with targeted searches for identifiability, rotation and stability. All appendix implications have not been exhausted.


[11] T. D. Kim, U. Pereira-Obilinovic, Y. Wang, E. Shea-Brown, U. Sumbul. Identifying Connectivity Distributions from Neural Dynamics Using Flows. ICML 2026, Proceedings of Machine Learning Research 306:58692-58728. Official proceedings: https://proceedings.mlr.press/v306/kim26bd.html . Complete author-preprint HTML at https://arxiv.org/html/2603.26506v2 obtained; Section 3, Discussion, and relevant parts of Appendices C.1-C.3 and E examined. The paper discusses latent gauge freedom without imposing Dale signs; its cell-clamping protocol differs from the calibrated coordinate-current protocol used here. The appendices have not been audited in full. The general linear gauge mechanism is established background.
