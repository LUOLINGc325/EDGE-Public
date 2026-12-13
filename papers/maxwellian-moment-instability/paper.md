# Maxwellian moment data and the sharp scale of hidden Vlasov–Poisson instability

Research manuscript — 29 November 2026

Prepared by a collaborative multi-model research system. External peer review has not been performed.

## Abstract

How much linear electrostatic instability can be hidden by exact Maxwellian velocity moments? Let M_n be the probability measures on the real line with the standard Gaussian moments through degree 2n. We optimize the temporal growth of every unstable Vlasov–Poisson dispersion root over this moment-compatible class and over every positive wave number. The resulting supremum Gamma_n has order n^(-1/4). The upper bound includes nonsymmetric measures and roots with nonzero real phase speed. The matching lower order is attained within the class of strictly positive, symmetric, real-analytic Gaussian-mixture densities. Explicit, nonoptimal constants are sqrt(3)/10 and 40. The proof combines a finite-moment distribution-function estimate, quantitative separation of the Gaussian response from the positive real axis, a tail estimate using the imaginary part of the dispersion equation, and positive Hermite quadrature followed by moment-preserving Gaussian smoothing. On every fixed wave-number band, a further upper bound is of order log(n)/sqrt(n), which is strictly smaller than the unrestricted worst-case order. The result concerns a homogeneous, one-dimensional, collisionless electrostatic model. It imposes no common regularity bound on the admissible equilibria and optimizes over all wave numbers.

## 1. Model and exact statement

Let G denote the standard Gaussian probability measure, with density
g(v) = (2 pi)^(-1/2) exp(-v^2/2). For n >= 1 define
\[
 {\cal M}_n=\left\{\mu\geq0:\ \mu(\mathbb R)=1,\quad
 \int v^j\,d\mu(v)=\int v^j\,dG(v)\quad(0\leq j\leq2n)\right\}.
 \tag{1.1}
\]
The even moments on the right are (2j-1)!!, and the odd moments are zero. Moment integrals in this paper are ordinary finite Lebesgue integrals.

For z=a+ib with b>0, write
\[
 H_\mu(z)=\int_{\mathbb R}(v-z)^{-2}\,d\mu(v).
 \tag{1.2}
\]
An unstable dispersion root is a pair (k,z) with k>0, b>0, and H_mu(z)=k^2. Its temporal growth is gamma=kb. Define
\[
 \Gamma_n=\sup\left(\{k\,\Im z:\mu\in{\cal M}_n,\ k>0,\
        \Im z>0,\ H_\mu(z)=k^2\}\cup\{0\}\right).
 \tag{1.3}
\]
Let Gamma_n^an denote the same supremum restricted to strictly positive, symmetric, real-analytic Schwartz densities. The lower witnesses below are finite Gaussian mixtures.

### Theorem 1. Complete-spectrum moment bound

For every integer n >= 1,
\[
 \frac{\sqrt3}{10}\,n^{-1/4}
 \ \leq\ \Gamma_n^{\rm an}
 \ \leq\ \Gamma_n
 \ \leq\ \min\left\{\frac1{2\sqrt2},\,40n^{-1/4}\right\}.
 \tag{1.4}
\]
The upper estimate is uniform over all measures in M_n, including nonsymmetric measures, all positive wave numbers, and all roots in the open upper half-plane. No optimal constant or finite-n maximizer is asserted.

The dimensional model motivating (1.2) is normalized by setting the electron plasma frequency, equilibrium density, and reference thermal velocity to one:
\[
 \partial_t f+v\partial_xf-E\partial_vf=0,\qquad
 \partial_xE=1-\int f\,dv.
 \tag{1.5}
\]
The ions form a fixed neutralizing background. We use spatial Fourier normal modes on the real line, so every real k>0 is admissible. A fixed-length torus has a discrete wave-number set and is not the all-wave-number optimization used in (1.3). For a smooth rapidly decreasing homogeneous equilibrium F, substitute a mode exp(ikx-i omega t), put z=omega/k, and linearize. The equations are
ik(v-z) fhat = Ehat F' and ik Ehat = -int fhat.
Eliminating the perturbation gives
\[
 k^2=\int\frac{F'(v)}{v-z}\,dv
     =\int\frac{F(v)}{(v-z)^2}\,dv.
 \tag{1.6}
\]
The second identity is integration by parts. Conversely, a root gives a genuine growing mode by Ehat=ik and fhat=F'/(v-z). For atomic measures we use (1.2) as a dispersion diagnostic; the lower bound in Theorem 1 is also established for smooth equilibria, where this distinction disappears.

The Gaussian itself has no such root. Integration by parts gives
H_G(z)=-int v/(v-z) dG(v). If a is nonzero, pairing v and -v shows that Im H_G has sign opposite to a and is nonzero. If a=0, H_G(ib)=-int v^2/(v^2+b^2) dG(v)<0. Thus neither case permits a positive real response.

## 2. Elementary constraints on a growing root

Set
\[
 h(u)=\frac{u^2-1}{(1+u^2)^2}.
 \tag{2.1}
\]
Taking the real part of the root equation yields
\[
 \gamma^2=b^2k^2=\int h((v-a)/b)\,d\mu(v).
 \tag{2.2}
\]
A derivative calculation gives max h=1/8, attained at u=plus or minus sqrt(3). Hence every root of every probability measure satisfies gamma <= 1/(2 sqrt(2)).

Also
\[
 h(u)+1=\frac{u^2(3+u^2)}{(1+u^2)^2}\leq3u^2.
 \tag{2.3}
\]
For a measure of mean zero and variance one, positivity in (2.2) therefore requires
\[
 b^2<3(1+a^2).
 \tag{2.4}
\]

### Lemma 2. A tail bound using the full complex equation

Let mu be any probability measure and let a>0. Put q=mu{|v|>a/2}. If q<=1/2 and H_mu(a+ib)=k^2 with b,k>0, then
\[
 \gamma<8q^{1/3}.
 \tag{2.5}
\]
The corresponding statement for a<0 follows by reflection.

Proof. Call {|v|<=a/2} the bulk. If b>=2a, then |(v-a)/b|<=3/4 in the bulk. Since h is increasing as a function of |u| on [0,sqrt(3)],
h((v-a)/b)<=h(3/4)=-112/625 there. Everywhere else h<=1/8. Therefore (2.2) is at most
\[
 -(1-q)\frac{112}{625}+\frac q8
 \leq-\frac{271}{10000}<0,
\]
a contradiction. Thus r=b/a<2.

The imaginary part of the root equation is
\[
 \int\frac{v-a}{((v-a)^2+b^2)^2}\,d\mu(v)=0.
 \tag{2.6}
\]
Its bulk contribution is negative, with magnitude at least
(1-q)(a/2)/(9a^2/4+b^2)^2. On the positive half of its argument, the maximum of x/(x^2+b^2)^2 is 9/(16 sqrt(3) b^3). The tail must cancel the bulk, so
\[
 (1-q)r^3\leq\frac9{8\sqrt3}\,q(9/4+r^2)^2.
 \tag{2.7}
\]
Since q<=1/2 and r<2, this implies
r^3 <= 5625 q/(64 sqrt(3)) < 51q. In particular q>0, and r^2<14q^(2/3), since 51^2<14^3.

In the bulk, h((v-a)/b)<=b^2/(v-a)^2<=4r^2. The tail contributes at most q/8. Consequently
gamma^2<56q^(2/3)+q/8<64q^(2/3), which proves (2.5). The proof uses the imaginary equation essentially; a bound on the real kernel alone would not exclude a narrow cluster far in the velocity tail. QED.

## 3. What the exact moments control

For a probability measure write phi_mu(t)=int exp(itv) dmu(v). Taylor's formula with integral remainder for exp(ix), used through order 2n-1, gives for mu in M_n
\[
 |\phi_\mu(t)-e^{-t^2/2}|
 \leq\frac{2|t|^{2n}}{2^n n!}.
 \tag{3.1}
\]
Indeed the two Taylor polynomials cancel, and each remainder is bounded by
|tv|^(2n)/(2n)!. Set
\[
 T=\sqrt{\frac n{2e}}.
 \tag{3.2}
\]
The elementary estimate n! >= (n/e)^n implies that the right side of (3.1) is at most 2 times 4^(-n) when |t|<=T.

### Lemma 3. Uniform response approximation above the real axis

For every real a and b>0,
\[
 b^2|H_\mu(a+ib)-H_G(a+ib)|
 \leq 2\,4^{-n}+2(1+bT)e^{-bT}.
 \tag{3.3}
\]

Proof. Direct integration and Fubini give
\[
 H_\mu(a+ib)
 =-\int_0^\infty t e^{iat-bt}\phi_\mu(-t)\,dt.
 \tag{3.4}
\]
Fubini is justified by int_0^infinity t exp(-bt)dt=b^(-2). Apply (3.1) on [0,T], bound the characteristic-function difference by 2 on the remaining interval, and use
int_T^infinity t exp(-bt)dt=(1+bT)exp(-bT)/b^2. QED.

We also need a bound close to the real axis, where the right side of (3.3) alone is uninformative. Let F_mu and Phi be the distribution functions and let D_mu=sup_x |F_mu(x)-Phi(x)|.

### Lemma 4. A self-contained distribution-function estimate

For every mu in M_n,
\[
 D_\mu<\frac{17}{\sqrt n}.
 \tag{3.5}
\]

Proof. Put Delta=F_mu-Phi and M=(2 pi)^(-1/2). The signed function Delta is integrable: its L1 norm is bounded by the first absolute moments of the two measures. Use the nonnegative kernel
\[
 K(x)=\frac{1-\cos x}{\pi x^2},\qquad K(0)=\frac1{2\pi},\qquad
 K_T(x)=T K(Tx).
\]
Its integral is one and its Fourier transform, with forward convention int exp(itx)K(x)dx, is (1-|t|)_+.
One elementary verification is to integrate the triangular function:
(2 pi)^(-1) int_{-1}^1 (1-|t|)exp(-itx)dt
=(1-cos x)/(pi x^2). Fourier inversion, or first a Gaussian regularization and then dominated convergence, yields the stated pair.

Let R=16/pi. Since K(x)<=2/(pi x^2), the mass p of K on [-R,R] is at least 3/4. Let ell=2R/T. Define S=||Delta*K_T||_infinity. If Delta(x) is arbitrarily close to the positive supremum D_mu, then for y in [x,x+ell],
Delta(y)>=Delta(x)-M ell, by monotonicity of F_mu and the M-Lipschitz property of Phi. Evaluate the convolution at x+ell/2. Its central mass is p; elsewhere Delta>=-D_mu. Letting the approximation to the supremum tend to zero gives
S >= (2p-1)D_mu-p M ell.
If the negative extremum has the larger absolute value, use [x-ell,x] and the reversed inequality. Therefore in either case
\[
 D_\mu\leq2S+\frac32 M\ell.
 \tag{3.6}
\]
Here 1/(2p-1)<=2 and p/(2p-1)<=3/2.

The distributional derivative of Delta is mu-G. For nonzero t, integration by parts gives |hat Delta(t)|=|phi_mu(t)-phi_G(t)|/|t|. The bound (3.1) makes the product with the triangular Fourier factor integrable at zero. Fourier inversion for the convolution thus gives
\[
 S\leq\frac1\pi\int_0^T
       \frac{|\phi_\mu(t)-\phi_G(t)|}{t}\,dt
 \leq\frac{T^{2n}}{\pi n\,2^n n!}
 \leq\frac{4^{-n}}{\pi n}.
\]
Since ell=32/(pi T), (3.6) becomes
\[
 D_\mu\leq\frac{2}{\pi n4^n}
       +\frac{48\sqrt e}{\pi\sqrt\pi\,\sqrt n}
 <\frac{17}{\sqrt n}.
\]
For the last strict inequality it suffices to use e<pi and pi>3: the second coefficient is less than 16 and the first is less than 1. QED.

The total variation of h on the real line is 5/2. Indeed its values along the successive extrema are
0, 1/8, -1, 1/8, 0. Integration by parts against the distribution-function difference, with zero boundary terms, gives
\[
 b^2|\Re(H_\mu(a+ib)-H_G(a+ib))|
 \leq\frac52 D_\mu.
 \tag{3.7}
\]
This estimate is uniform in both a and b, because translation and positive rescaling preserve the total variation of the kernel.

## 4. A quantitative gap for the Gaussian response

Write I_j(b)=int_0^infinity t^j exp(-bt-t^2/2)dt. Formula (3.4) for G implies
\[
 |H_G(a+ib)|\leq I_1(b)\leq1.
 \tag{4.1}
\]
For |a|<=1/2, use cos(at)>=1-a^2t^2/2 to obtain
\[
 \Re H_G(a+ib)\leq-I_1(b)+\frac{a^2}{2}I_3(b).
\]
The ratio I_3/I_1 is at most 2. To verify this, use the probability density t exp(-t^2/2) on (0,infinity). The functions t^2 and exp(-bt) have opposite monotonicities, so their covariance is nonpositive. This follows directly by integrating
(s^2-t^2)(exp(-bs)-exp(-bt))<=0 over two independent copies. The unweighted mean of t^2 is 2.

For 0<=t<=1/(1+b), bt+t^2/2<=3/2. Integrating t over this interval and using exp(3/2)<6 gives I_1>=1/[12(1+b)^2]. Consequently
\[
 -\Re H_G(a+ib)\geq\frac1{16(1+b)^2},
 \qquad |a|\leq1/2.
 \tag{4.2}
\]

For nonzero real a, the integration-by-parts formula in Section 1 gives the exact identity
\[
 |\Im H_G(a+ib)|
 =4|a|b\int_0^\infty
 \frac{v^2g(v)\,dv}
 {((v-a)^2+b^2)((v+a)^2+b^2)}.
 \tag{4.3}
\]
On v in [1,2], one has v^2>=1, g(v)>=g(2)>1/24, and each denominator factor is at most (|a|+2)^2+b^2. It follows that
\[
 |\Im H_G(a+ib)|
 \geq\frac{|a|b}{6((|a|+2)^2+b^2)^2}.
 \tag{4.4}
\]
The bound g(2)>1/24 follows, for example, from e<3 and sqrt(2 pi)<8/3. These Gaussian gaps quantify different obstructions to a positive real response near and away from zero real phase speed.

## 5. The full upper bound

First suppose n>=10^8, and let
\[
 m=\lceil\log(n+1)\rceil,\qquad A=\sqrt{32m},\qquad B=\sqrt{3+96m}.
 \tag{5.1}
\]
All logarithms are natural. We have 1<=m<=n.

If |a|>A, apply the 2m-th moment and Markov's inequality:
\[
 q=\mu\{|v|>|a|/2\}
 \leq\frac{4^m(2m-1)!!}{|a|^{2m}}
 \leq\left(\frac{8m}{a^2}\right)^m
 <4^{-m}\leq(n+1)^{-\log4}.
 \tag{5.2}
\]
In particular q<1/2. Lemma 2 and log(4)/3>1/4 give
\[
 \gamma<8n^{-1/4}.
 \tag{5.3}
\]

It remains to consider |a|<=A. Equation (2.4) implies b<B. We claim that every such root has b<n^(-1/4). Suppose instead that b>=n^(-1/4).

If |a|<=1/2, the magnitude of the scaled negative real Gaussian response is at least
\[
 b^2(-\Re H_G)\geq \frac{n^{-1/2}}{64}.
 \tag{5.4}
\]
Indeed b/(1+b) is increasing and n^(-1/4)<=1. If 1/2<=|a|<=A, note that
\[
 (A+2)^2+B^2=128m+4\sqrt{32m}+7\leq160m.
\]
Equation (4.4) implies
\[
 b^2|\Im H_G|\geq
 \frac{n^{-3/4}}{307200m^2}=:M_n.
 \tag{5.5}
\]
The bound in (5.4) is also at least M_n.

We show that the error in Lemma 3 is smaller than M_n. Set x=n^(1/4), so x>=100. Since sqrt(2e)<5/2, bT>(2/5)x. Since (1+s)exp(-s) decreases for s>=0, and 4^(-n)<=exp(-(2/5)x), the error is at most
\[
 E(x)=2(2+(2/5)x)e^{-(2/5)x}.
 \tag{5.6}
\]
Moreover m<=2log n in this range, so
\[
 M_n\geq L_n:=\frac{n^{-3/4}}{1228800(\log n)^2}.
 \tag{5.7}
\]
At n=10^8, the inequalities e^2>7 and log(10^8)<20 give
\[
 E(100)<\frac{84}{7^{20}}
 <\frac1{491520000000000}<L_{10^8}.
 \tag{5.8}
\]
The middle comparison is exactly the integer inequality
41287680000000000 < 79792266297612001.
As a function of x, the ratio E(x)/L_(x^4) is a fixed positive constant times
(2+(2/5)x)exp(-(2/5)x)x^3(log x)^2. Its logarithmic derivative is
\[
 \frac{2/5}{2+(2/5)x}-\frac25+\frac3x+\frac2{x\log x}
 <-\frac25+\frac6x<0 \quad(x\geq100).
\]
Thus E(x)<L_n<=M_n for the whole range.

In the first case, this perturbation cannot change the negative real response into a positive real number. In the second, it cannot cancel the nonzero imaginary response. Both contradict H_mu=k^2. Therefore b<n^(-1/4).

For these remaining small-b roots, (3.7), (3.5), and (4.1) yield
\[
 \gamma^2=b^2\Re H_\mu
 \leq b^2+\frac52D_\mu
 <\frac{87}{2}n^{-1/2}<49n^{-1/2}.
 \tag{5.9}
\]
Thus gamma<7n^(-1/4) in the central region and gamma<8n^(-1/4) in the tail region. For 1<=n<10^8, the universal bound gamma<=1/(2sqrt(2)) is smaller than 40n^(-1/4), since the latter is greater than 2/5. This completes the upper bound in Theorem 1. The large cutoff and the constant 40 are chosen solely to make every comparison explicit.

## 6. Positive analytic witnesses with the matching order

We give details of the classical quadrature ingredients to separate them from the proposed spectral conclusion. Let He_j denote the monic probabilists' Hermite polynomials:
He_0=1, He_1=x, He_(j+1)=x He_j-j He_(j-1).
Their Gaussian orthogonality, derivative identity He_j'=j He_(j-1), and squared norm j! follow by induction and Gaussian integration by parts.

The degree-s polynomial He_s has s distinct real roots. One proof is to multiply it by the product of its real sign-changing factors: if their number were less than s, the resulting product would have a fixed nonzero sign and a nonzero Gaussian integral, contradicting orthogonality. Thus all s roots are real and simple. Let them be x_j. Polynomial division by He_s, followed by interpolation of the remainder, gives quadrature exactness through degree 2s-1:
\[
 \int p\,dG=\sum_{j=1}^s w_jp(x_j),\qquad\deg p\leq2s-1.
 \tag{6.1}
\]
If L_j is the degree-(s-1) Lagrange polynomial at x_j, then w_j=int L_j dG=int L_j^2 dG>0; the equality follows because L_j^2-L_j vanishes at every root and its quotient by He_s has degree at most s-2. In particular the weights sum to one.

For clarity, their formula can be derived without appealing to a normalization convention. The Christoffel–Darboux identity follows by telescoping the three-term recurrence:
\[
 \sum_{\ell=0}^{s-1}\frac{\mathrm{He}_\ell(x)\mathrm{He}_\ell(y)}{\ell!}
 =\frac{\mathrm{He}_s(x)\mathrm{He}_{s-1}(y)
       -\mathrm{He}_{s-1}(x)\mathrm{He}_s(y)}
       {(s-1)!(x-y)}.
 \tag{6.2}
\]
At x=y=x_j its diagonal value is He_s'(x_j)^2/s!. The kernel represents point evaluation on polynomials of degree at most s-1, so L_j is that kernel divided by its diagonal value. Integration of L_j^2 then gives
\[
 w_j=\frac{s!}{\mathrm{He}_s'(x_j)^2}.
 \tag{6.3}
\]
Uniqueness of interpolation and the parity of He_s imply symmetry of the nodes and weights.

Now put
\[
 r=\left\lceil\frac{2n+1}{4}\right\rceil,\qquad s=2r.
 \tag{6.4}
\]
Then 1<=r<=n and 2s-1>=2n. The quadrature measure nu with s nodes belongs to M_n and is symmetric. Let alpha be its smallest positive node and w its weight.

### Lemma 5. An elementary central-node estimate

For r>=1,
\[
 \frac{\pi}{2\sqrt{2r+1/2}}\leq\alpha
 \leq\frac{\pi}{2\sqrt{2r}},\qquad
 w\geq\frac1{4\sqrt r}.
 \tag{6.5}
\]

Proof. Set u(x)=exp(-x^2/4)He_(2r)(x), changing its overall sign so u(0)>0. Then \(u'(0)=0\) and
\[
 u''+(2r+1/2-x^2/4)u=0.
 \tag{6.6}
\]
The elementary cosine comparison for this equation gives the node bounds. Here are the needed details. If 0<q(x)<=c^2 while u>0, compare u with cos(cx). The derivative of \(u'(x)\cos(cx)+c u(x)\sin(cx)\) equals \((c^2-q(x))u(x)\cos(cx)\).
Before the first zero of the cosine this quantity is nonnegative, and consequently u/cos(cx) is nondecreasing. Thus u cannot reach zero earlier than the cosine. Reversing the inequality q>=c^2 reverses the ratio monotonicity. If u remained positive up to the first cosine zero, the Wronskian there would be c u>0, contradicting its nonpositive value. This proves the reverse comparison, including equality endpoints by continuity.

Use q<=2r+1/2 for the lower node bound. For the upper bound, on
[0,pi/(2sqrt(2r))] we have q>=2r because pi^2/(32r)<1/2. The comparison then gives the upper bound.

The energy E=u'^2+q u^2 has derivative E'=-x u^2/2<=0. At the first zero,
\[
 \mathrm{He}_{2r}'(\alpha)^2
 \leq e^{\alpha^2/2}(2r+1/2)\mathrm{He}_{2r}(0)^2.
\]
Since He_(2r)(0)=(-1)^r(2r)!/(2^r r!), (6.3) implies
\[
 w\geq
 \frac{4^r/\binom{2r}{r}}{e^{\alpha^2/2}(2r+1/2)}.
 \tag{6.7}
\]
The inequality binom(2r,r)<=4^r/sqrt(3r+1) follows by induction: after squaring the step, the required numerator difference is
(2r+2)^2(3r+1)-(2r+1)^2(3r+4)=r>=0.
Also alpha^2/2<=pi^2/(16r) and exp(pi^2/16)<2. For example pi^2<10 and the power-series estimate exp(5/8)<2 prove the latter. One may bound its terms of order at least two by a geometric series with ratio at most 5/24, giving
exp(5/8)<=1+5/8+(25/128)/(1-5/24)<2.
Finally 2sqrt(r)sqrt(3r+1)>=2r+1/2 for r>=1, as is seen by squaring. Substitution in (6.7) gives w>=1/(4sqrt r). QED.

Choose b=alpha/2. Every quadrature node obeys |x_j|/b>=2, so each h(x_j/b) is positive. The nearest pair alone, using h(2)=3/25, gives
\[
 b^2H_\nu(ib)=\int h(v/b)\,d\nu(v)
 \geq\frac{6w}{25}\geq\frac3{50\sqrt r}>0.
 \tag{6.8}
\]
In particular this is a purely growing root after choosing the positive wave number k=sqrt(H_nu(ib)).

To obtain an actual positive analytic density with exactly the same moments, take independent X with law nu and Z with law G and set
\[
 Y_\epsilon=\sqrt{1-\epsilon^2}X+\epsilon Z,\qquad0<\epsilon<1.
 \tag{6.9}
\]
Its density is a finite positive Gaussian mixture, is symmetric, real analytic, and Schwartz. Expanding the j-th power, for j<=2n, uses only moments of X through degree j. Replacing X by an independent standard Gaussian leaves every term unchanged, and the resulting sum is itself standard Gaussian. Hence Y_epsilon has precisely the moments in (1.1).

As epsilon decreases to zero, Y_epsilon converges in distribution to X, or almost surely under this coupling. The fixed-b kernel (v-ib)^(-2) is bounded and continuous. Dominated convergence therefore gives H_(Y_epsilon)(ib) -> H_nu(ib). Symmetry makes these responses real. Choose epsilon>0 sufficiently small that the response is at least half its positive limit, and set k_epsilon to its positive square root. Then
\[
 (k_\epsilon b)^2\geq\frac3{100\sqrt r}
 \geq\frac3{100\sqrt n}.
 \tag{6.10}
\]
This proves the lower bound in Theorem 1.

The width epsilon is allowed to depend on n. The construction does not provide one analytic norm or derivative bound valid for the entire sequence. Equations (6.5), (6.8), and the upper bound already proved show that these witnesses have b of order n^(-1/2), growth of order n^(-1/4), and wave number of order n^(1/4). Thus the lower theorem does not assert the same order on a fixed wave-number band.

## 7. A fixed wave-number band has a smaller worst growth

For K>0, define Gamma_n(K) by (1.3) with the additional restriction 0<k<=K. This definition still includes nonsymmetric equilibria and every complex unstable root.

### Theorem 6. Finite-band refinement

For every integer n >= 10^8 and every real K>0,
\[
 \Gamma_n(K)\leq
 \max\left\{\frac{16K\log(n+1)}{\sqrt n},\,\frac8{(n+1)^2}\right\}.
 \tag{7.1}
\]
In particular, for every fixed K, Gamma_n(K)=o(n^(-1/4)) as n tends to infinity. No matching fixed-band lower rate is claimed.

Proof. Put L=log(n+1), m=ceil L, A=64sqrt(m), and B^2=3+12288m. We have 1<=m<=n and m<=2L. By the same high-moment Markov bound as (5.2), a root with |a|>A has tail mass
q<512^(-m). Lemma 2 then gives
\[
 \gamma<8\,8^{-m}
 \leq8(n+1)^{-\log8}<8(n+1)^{-2},
 \tag{7.2}
\]
since log8>2.

For |a|<=A, (2.4) gives b<B. Set b_0=16L/sqrt(n). This is smaller than one for the entire range n>=10^8: the function log(n+1)/sqrt(n) is decreasing there, its derivative having sign
n/(n+1)-log(n+1)/2<0, and at n=10^8 the value of b_0 is smaller than 16 times 20/10000.

Suppose a central root has b>=b_0. When |a|<=1/2, (4.2) gives
\[
 -b^2\Re H_G\geq b_0^2/64=4L^2/n.
 \tag{7.3}
\]
For 1/2<=|a|<=A, use
\[
 (A+2)^2+B^2
 =16384m+256\sqrt m+7<17000m.
\]
Equation (4.4) then yields
\[
 b^2|\Im H_G|
 \geq\frac{b_0^3}{12(17000m)^2}
 \geq\frac{4096L}{13872000000\,n^{3/2}}
 >\frac{L}{4000000\,n^{3/2}}=:M.
 \tag{7.4}
\]
The last comparison is the integer inequality
4096 times 4000000 > 13872000000. The real gap in (7.3) also exceeds M.

On the other hand, bT>(32/5)L. The monotonicity of (1+s)exp(-s), together with (3.3), gives
\[
 b^2|H_\mu-H_G|
 \leq2\,4^{-n}
       +2(1+(32/5)L)(n+1)^{-32/5}
 \leq\frac{17L}{(n+1)^6}<M.
 \tag{7.5}
\]
Here 4^(-n)<=(n+1)^(-6) for n>=16. To verify this elementary bound, check the base n=16 and note that
((n+2)/(n+1))^6<=(18/17)^6<(5/4)^6<4.
Also L>=1, so 4+(64/5)L<17L. Finally the last strict comparison in (7.5) follows from
68000000 n^(3/2)<(n+1)^6, since n^(9/2)>=10^36>68000000.

As in Section 5, an error smaller than the negative-real or nonzero-imaginary Gaussian gap cannot produce the positive real value k^2. Thus every central root satisfies b<b_0, and gamma<16kL/sqrt(n)<=16KL/sqrt(n). Combining this with (7.2), and then taking the supremum including zero, proves (7.1). The little-o conclusion follows from log(n+1)/n^(1/4) tending to zero. QED.

### Corollary 7. Near-worst growth requires increasing wave number

Fix c>0. For any sequence of roots with mu_n in M_n and gamma_n>=c n^(-1/4), there is N_c such that for n>=N_c,
\[
 k_n>\frac c{16}\frac{n^{1/4}}{\log(n+1)}.
 \tag{7.6}
\]
Indeed the tail alternative (7.2) is eventually smaller than the assumed growth. The central alternative gives the displayed inequality directly.

This refinement isolates the role of high wave numbers in Theorem 1. It does not make the bound in (7.1) sharp at fixed K, and it does not impose any uniform velocity regularity. The logarithmic-over-square-root upper estimate comes from the same explicitly quantified Gaussian response gap; it is not a claim about compactly supported backgrounds or their different moment asymptotics.

## 8. Information content and scope

The stable Gaussian and the unstable analytic witnesses have identical exact moment data through degree 2n. Their spectral conclusions differ even when moment noise is zero. More quantitatively, a statement that every distribution consistent with those data has growth at most eta requires moment half-order n at least a constant times eta^(-4); a half-order at most another constant times eta^(-4) is sufficient, for small eta. This follows directly from Theorem 1. It is a worst-case information requirement for a prescribed exact moment vector. It is not a sampling lower bound, an algorithmic running-time bound, or a bound for a specified closure with extra distributional assumptions.


For precision, the two implications for every eta>0 and n>=1 are
\[
 \Gamma_n\leq\eta\ \Longrightarrow\
 n\geq\left(\frac{\sqrt3}{10\eta}\right)^4,
 \qquad
 n\geq\left(\frac{40}{\eta}\right)^4\
 \Longrightarrow\ \Gamma_n\leq\eta .
 \tag{8.1}
\]

The following distinctions matter.

* The theorem optimizes over unknown homogeneous equilibria. The data are equilibrium velocity moments, not moments or phase relations of a perturbation eigenfunction.
* It includes all complex unstable phase speeds in its upper bound. The lower witnesses happen to be purely growing.
* No fixed common regularity, analytic radius with bounded norm, relative-density envelope, spatial wave-number cutoff, or collision operator is imposed.
* The physical model is one-dimensional and electrostatic with a fixed ion background. Magnetic confinement, electromagnetic instabilities, inhomogeneity, nonlinear saturation, and transport are outside its scope.
* A bound on growing normal modes is not a statement of Landau damping or nonlinear stability.

## 9. Relation to prior work

Penrose's electrostatic criterion and Dawson's many-beam analysis are foundational prior work [1,2]. Multibeam instability is not a new mechanism introduced here. Gaussian quadrature, moment matching, and smoothing are classical tools. Hagstrom and Morrison established structural instability in weak function-space topologies [3]; their topology-dependent result does not by itself count exact Gaussian moments or provide the present uniform rate. Finite-moment distribution-function estimates also have an established literature, including Portnoy's normal moment-matching bounds [4]; Lemma 4 is included as a self-contained estimate, not as a separate novelty claim.

Hammett and Perkins construct fluid closures approximating kinetic response [5]. Boccelli and coauthors compare a maximum-entropy closure with kinetic electrostatic modes [6]. These works do not assert that all equilibria sharing one finite moment vector have identical spectra. Antoine and coauthors explicitly use high-order moment correspondence in a multistream Vlasov method [7]. Their examples and initial moment conditions do not state the all-equilibria, all-wave-number complex-spectrum extremum (1.3). Helander and Plunk's rigorous gyrokinetic growth bounds [8] concern a different and physically broader model; the present theorem does not supersede those bounds.

The precise extremal question (1.3) is formulated in this research. We do not attribute it, or the conjectured exponent, to an author who did not state it. Among the works discussed here, we did not find a theorem with all the quantifiers in Theorem 1. This is a limited literature assessment, not proof of worldwide priority. In particular, Dawson's official abstract was available in this investigation; its full text was not independently checked here.

## 10. Exact finite diagnostics

A small rational-arithmetic program supplements, but does not replace, the proof. For Hermite Jacobi matrices of sizes 2, 4, 16, 36, and 64, it checks the Gaussian moments through degrees 3, 7, 31, 71, and 127 respectively. All 244 tested moment identities are exact integer/rational equalities.

The nonsymmetric Jacobi representation has entries J_(j,j+1)=1 and J_(j+1,j)=j+1 for zero-based indices. It is diagonally similar to the symmetric Hermite Jacobi matrix, and its spectral measure at the first coordinate is the positive Gaussian quadrature measure. For a rational positive b, the continued fraction for its resolvent on the imaginary axis is real after removing the factor -i. With q_last=1/b and d_last=-1/b^2, descend by
q_j=1/(b+(j+1)q_(j+1)) and
d_j=-(1+(j+1)d_(j+1))q_j^2.
Then H_nu(ib)=d_0. The program checks positivity and the inequality n gamma^4>=9/10000 at the listed values, using n=s-1. It also checks the integer comparison in (5.8) and the negative tail bound in Lemma 2.

| Nodes s | n=s-1 | b | gamma, decimal diagnostic | k, decimal diagnostic |
|---:|---:|---:|---:|---:|
| 2 | 1 | 1/2 | 0.3464101615 | 0.6928203230 |
| 4 | 3 | 1/4 | 0.2733780181 | 1.0935120724 |
| 16 | 15 | 1/8 | 0.2188504284 | 1.7508034274 |
| 36 | 35 | 1/12 | 0.1863115693 | 2.2357388317 |
| 64 | 63 | 1/16 | 0.1647659242 | 2.6362547877 |

These are atomic quadrature diagnostics at rational b, not numerical verification of the smoothed density, a proof of the asymptotic order, or compiled formal proofs. The analytic smoothing argument is mathematical and independent of these finite computations.

## References

[1] O. Penrose, Electrostatic Instabilities of a Uniform Non-Maxwellian Plasma, Physics of Fluids 3, 258–265 (1960). DOI: https://doi.org/10.1063/1.1706024.

[2] J. M. Dawson, Plasma Oscillations of a Large Number of Electron Beams, Physical Review 118, 381–389 (1960). DOI: https://doi.org/10.1103/PhysRev.118.381.

[3] G. I. Hagstrom and P. J. Morrison, On Krein-Like Theorems for Noncanonical Hamiltonian Systems with Continuous Spectra: Application to Vlasov–Poisson, Transport Theory and Statistical Physics 39, 466–501 (volume year 2010; online 2011). DOI: https://doi.org/10.1080/00411450.2011.566484. Author-hosted text: https://web2.ph.utexas.edu/~morrison/10TTSP_morrison.pdf.

[4] S. Portnoy, Maximizing Probability Bounds Under Moment-Matching Restrictions, The American Statistician 69, 41–44 (2015). DOI: https://doi.org/10.1080/00031305.2014.992960.

[5] G. W. Hammett and F. W. Perkins, Fluid moment models for Landau damping with application to the ion-temperature-gradient instability, Physical Review Letters 64, 3019–3022 (1990). DOI: https://doi.org/10.1103/PhysRevLett.64.3019.

[6] S. Boccelli, R.-P. Wilhelm, J. G. McDonald, and M. Torrilhon, Electrostatic waves in the maximum-entropy fluid model: Longitudinal electron modes, Physics of Plasmas 32, 112102 (2025). DOI: https://doi.org/10.1063/5.0250501.

[7] M. Antoine, A. Ghizzo, D. Del Sarto, and E. Deriaz, The multi-stream Vlasov scheme, a Hamiltonian model to reduce the dimensionality of problems in phase space, Journal of Plasma Physics 91, E131 (2025). DOI: https://doi.org/10.1017/S002237782510072X.

[8] P. Helander and G. G. Plunk, Upper Bounds on Gyrokinetic Instabilities in Magnetized Plasmas, Physical Review Letters 127, 155001 (2021). DOI: https://doi.org/10.1103/PhysRevLett.127.155001.

