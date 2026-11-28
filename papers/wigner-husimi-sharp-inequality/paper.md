# A global Wigner–Husimi comparison and sharp energy thresholds for negativity certification

## Abstract

For an arbitrary single-mode quantum state, let \(A\) denote the absolute integral of its Wigner function and let \(B\) denote the exponential of its order-one-half Husimi entropy, normalized to equal one on coherent states. We prove the universal comparison \(A\le(1199849669/800000000)B<3B/2\), improving the previously established factor two on the full state space. The proof retains the real interference phase, controls its symplectic Fourier harmonics, and combines a Bargmann-specific Landau-level estimate with an exact rational polynomial majorant. We also determine the sharp energy-moment threshold for stable and statistically honest upper certification of the same resource. For every real \(s>1\), the moment condition \(\operatorname{Tr}\rho(N+1)^s\le E\) gives a trace-norm Hölder modulus of exponent \(1-1/s\). Explicit finite coherent superpositions show that this exponent is optimal for the scalar resource itself. At the first-moment endpoint, the resource is unbounded in every trace-distance neighborhood of the vacuum under every positive fixed mean-energy budget. Consequently, every uniformly valid finite-copy upper confidence bound, even from arbitrary collective measurements, must report infinity at the vacuum with at least its coverage probability. For every higher moment, finite uniformly accurate upper certification is possible; we give both an explicit finite-observable protocol and a heterodyne existence argument. Exact coherent-constellation formulas and Gaussian-extent comparisons are developed in the second part. The conjectured coefficient one and its full-state equality classification remain open.

## Introduction and principal statements

Wigner negativity is a phase-space signature of nonclassical quantum states. The scalar quantity studied here is the entire Wigner absolute integral, not a finite collection of negative samples. Throughout the first part, \(N=a^*a\), \(H=N+1\), \(\Pi=(-1)^N\), and \(\alpha=(x+ip)/\sqrt2\). We use
\[
 W_\rho(x,p)=\pi^{-1}\operatorname{Tr}[\rho D(\alpha)\Pi D(\alpha)^*],\qquad
 Q_\rho(x,p)=(2\pi)^{-1}\langle\alpha|\rho|\alpha\rangle,
\]
and
\[
 A(\rho)=\int|W_\rho|\,dx\,dp,\qquad
 B(\rho)=\frac1{8\pi}\left(\int\sqrt{Q_\rho}\,dx\,dp\right)^2.
\]
Both integrals are allowed to be infinite. The physical lower bound is \(B\ge1\). For a Hilbert vector \(f\), its coherent-amplitude norm is denoted \(N_g(f)=\int|\langle z|f\rangle|d^2z/\pi\); in the detailed proofs it is also denoted \(N(f)\) when the argument is explicitly a vector. For pure normalized states, \(B=N_g^2/4\). The half trace distance is \(D(\rho,\sigma)=\|\rho-\sigma\|_1/2\); continuity statements explicitly use the full norm, whereas pure-state constructions use \(D\).

### Global comparison

**Theorem I.** Every single-mode density operator satisfies
\[
 A(\rho)\le\min\left\{
 \frac4\pi B(\rho)+\frac{4\log2-2-7/120}{\pi},\quad
 \frac{32047253}{25000000}B(\rho)+\frac{174337573}{800000000}
 \right\}.
\]
In particular,
\[
 A(\rho)\le\frac{1199849669}{800000000}B(\rho)
 =1.49981208625\,B(\rho)<\frac32B(\rho).
\]
The statements use extended nonnegative values when \(B=\infty\). They make no energy, purity, finite-support, phase, or separation assumption. Sections A–C prove the result and its domain extensions. Gagatsos [G] establishes the original factor-two bound and conjectures \(A\le B\), with finite equality precisely for coherent states. The latter conjecture and equality problem are not proved here. Indeed, Section A identifies a strictly positive vacuum loss in the particular triangle inequality used by the present method.

### Sharp stability and the critical endpoint

Let \(\mathcal K_s(E)=\{\rho\ge0:\operatorname{Tr}\rho=1,\operatorname{Tr}(\rho H^s)\le E\}\).

**Theorem II.** For every real \(s>1\) and all \(\rho,\sigma\in\mathcal K_s(E)\), their Wigner functions are integrable and
\[
 |A(\rho)-A(\sigma)|\le\|W_\rho-W_\sigma\|_1
 \le C_s E^{1/(2s)}\|\rho-\sigma\|_1^{1-1/s},
\quad C_s=2^{1/2+1/s}s\sqrt{\lceil s\rceil}(s-1)^{-1+1/(2s)}.
\]
For each fixed \(s>1\) and \(E>1\), there is \(c_s>0\) such that, for all sufficiently small \(\delta>0\), a normalized finite coherent superposition \(\phi_\delta\in\mathcal K_s(E)\) satisfies
\[
 D(\phi_\delta,0)=\delta,\qquad
 A(\phi_\delta)-1\ge c_s(E-1)^{1/(2s)}\delta^{1-1/s}.
\]
Thus the Hölder exponent is optimal, including for the scalar \(A\) and even locally at the vacuum. The numerical constants are not asserted optimal, and the fixed-budget lower bound does not assert uniform optimality in every joint limit of \(E\) and \(\delta\).

**Theorem III.** For every positive mean-energy budget \(E_0\), every \(\varepsilon>0\), and every finite \(L\), there is a normalized finite coherent superposition \(\psi\) with
\[
 \langle\psi|N|\psi\rangle\le E_0,\qquad
 D(\psi,0)\le\varepsilon,\qquad L< A(\psi)<\infty.
\]
This also gives vacuum-local unboundedness on every \(\mathcal K_s(E)\) with \(0< s\le1\) and \(E>1\). Sections D–E prove both the upper modulus and the two explicit constructions. The oscillator-to-Feichtinger embedding threshold is classical [GH, DP]; the scalar-resource lower modulus and the finite-state vacuum-local construction are the specific quantitative conclusions established here.

### Uniform statistical upper certification

**Theorem IV.** Fix any finite number of copies and any collective measurement. If a reported \(U\in[0,\infty]\) obeys \(\Pr_\rho\{U\ge A(\rho)\}\ge1-\alpha\) uniformly over the finite coherent pure states of mean energy at most \(E_0>0\), then
\[
 \Pr_0\{U=\infty\}\ge1-\alpha.
\]
For every \(s>1\), known \(E<\infty\), accuracy \(\epsilon>0\), and failure probability \(0<\alpha<1\), there instead exists a finite-copy protocol with finite output on all outcomes and
\[
 \inf_{\rho\in\mathcal K_s(E)}\Pr_\rho\{A(\rho)\le U\le A(\rho)+\epsilon\}\ge1-\alpha.
\]
Section F supplies explicit finite Fock-observable measurements and a quantitative sample bound; Section E.6 proves existence using heterodyne samples only. The latter does not give an efficient computable net or an efficient heterodyne rate. Section E.5.4 additionally proves the necessary sample growth \(n=\Omega_{s,E,\alpha}(\epsilon^{-2s/(s-1)})\) for two-sided additive estimation when \(\alpha<1/2\). No matching optimal sample upper bound is claimed.

The impossibility concerns uniform upper coverage of the whole resource. It does not exclude finite lower witnesses of negativity, pointwise asymptotic consistency, or inequalities supplied with the exact population Husimi distribution. The budget \(E=1\) forces the vacuum and is a trivial exception. Existing finite-energy tomography and heterodyne witness results address different estimation targets [NP, HET]. The recent phase-space-majorization work [U] already warns that finite energy does not generically control discarded phase-space mass; its Rényi-divergence theorems do not give the present scalar-resource classification.

### Structure and relation to coherent constellations

Part I contains Sections A–F and their complete proofs. Section C includes a finite rational positivity certificate. Part II develops the full coherent-constellation results: exact collision limits, a sharp asymptotic envelope, phase-optimized pair-sum estimates, finite-separation certificates without a bound on the component count, and countable or continuous Gaussian-extent estimates for coherent combs and random phases. Its local equation numbering is independent of Part I. Its special-family results remain distinct from the all-state claims above. In both parts, the exact original global coefficient-one question is retained explicitly.




# Part I. Global comparison and energy-constrained certification


# A. A global improvement of the Wigner–Husimi comparison by harmonic phase retention

## A.1. Main statement and exact normalization

For a density operator on the one-mode bosonic Hilbert space, use the physical conventions
\[
 W_\rho(x,p)=\pi^{-1}\operatorname{Tr}\bigl(\rho D(\alpha)\Pi D(\alpha)^*\bigr),
 \quad Q_\rho(x,p)=(2\pi)^{-1}\langle\alpha|\rho|\alpha\rangle,
 \quad \alpha=(x+ip)/\sqrt2,
\]
where \(\Pi=(-1)^{\hat n}\). Set
\[
 A(\rho)=\int_{\mathbb R^2}|W_\rho|\,dx\,dp,
 \qquad B(\rho)=\frac1{8\pi}\left(\int_{\mathbb R^2}\sqrt{Q_\rho}\,dx\,dp\right)^2.
\]

**Theorem G.** For every one-mode density operator,
\[
 \boxed{\quad A(\rho)\le \frac4\pi B(\rho)+\frac{4\log2-2}{\pi}.\quad}                 \tag{G1}
\]
The statement is read in the extended-real sense when \(B(\rho)=+\infty\). In particular, the known half-order Wehrl inequality \(B(\rho)\ge1\) gives
\[
 \boxed{\quad A(\rho)\le C_* B(\rho),\qquad
 C_*:=\frac{2+4\log2}{\pi}=1.519162\ldots<2.\quad}                              \tag{G2}
\]
Here the exact expression, rather than the displayed rounded decimal, defines \(C_*\). The constant is not claimed optimal. Equation (G1) is stronger than (G2); its ratio to \(B\) tends to \(4/\pi\) as \(B\to\infty\). Consequently the additive logarithmic loss in the conjectured entropy statement can be reduced from \(\log2\) to \(\log C_*\), uniformly over all states. The theorem preserves the full all-state domain; it is not a statement confined to finite Fock vectors or separated constellations.

For an unnormalized positive trace-class operator of trace \(\tau\), the same proof gives \(A\le4B/\pi+(4\log2-2)\tau/\pi\), with both definitions extended homogeneously.

## A.2. Pure states and the real parity integral

Let \(\psi\) be any vector with mass \(m=\|\psi\|_2^2\), and write
\[
 d\mu(u)=\pi^{-1}d^2u,\qquad c(u)=\langle u|\psi\rangle,
 \qquad N=\int_{\mathbb C}|c|\,d\mu.
\]
The coherent resolution of the identity gives \(\int|c|^2d\mu=m\). For pure states, direct conversion from physical to complex coordinates gives \(B=N^2/4\). Suppose \(N<\infty\); the infinite case is immediate.

With \(\mathcal W(\alpha)=2W(\sqrt2\Re\alpha,\sqrt2\Im\alpha)\), the coherent resolution inserted once into parity gives
\[
 \mathcal W(\alpha)=\frac2\pi\int_{\mathbb C}
 e^{-2i\operatorname{Im}(\alpha\overline\beta)}
 c(\alpha+\beta)\overline{c(\alpha-\beta)}\,d\mu(\beta).                        \tag{G3}
\]
The sign can be checked from
\(D(\alpha)|\beta\rangle=e^{i\operatorname{Im}(\alpha\overline\beta)}|\alpha+\beta\rangle\)
and \(\Pi|\beta\rangle=|-\beta\rangle\). For each \(\alpha\), (G3) is absolutely convergent by Cauchy–Schwarz and translation invariance. Replacing \(\beta\) by \(-\beta\) conjugates its integrand, so the integral equals the integral of its real part. This reality is retained before using the triangle inequality.

Choose a measurable phase \(\vartheta(u)\) of \(c(u)\), with arbitrary values where \(c=0\), and put
\[
 \Phi(u,v)=\operatorname{Im}(u\overline v)+\vartheta(u)-\vartheta(v).
\]
Under \(u=\alpha+\beta\), \(v=\alpha-\beta\), the real four-dimensional Jacobian is \(d^2\alpha\,d^2\beta=\tfrac14d^2u\,d^2v\). Moreover \(-2\operatorname{Im}(\alpha\overline\beta)=\operatorname{Im}(u\overline v)\). Thus (G3) yields
\[
 A(\psi)\le\frac12\iint_{\mathbb C^2}|c(u)c(v)|\,|\cos\Phi(u,v)|\,d\mu(u)d\mu(v). \tag{G4}
\]
The right-hand side is finite, bounded initially by \(N^2/2\). No polynomial truncation, differentiation under an infinite series, or Wigner-continuity assumption is involved in (G4).

## A.3. A scaled Fourier bound for all phase harmonics

The elementary absolutely convergent Fourier series is
\[
 |\cos t|=\frac2\pi+\frac4\pi\sum_{k=1}^\infty
       \frac{(-1)^{k-1}\cos(2kt)}{4k^2-1}.                                    \tag{G5}
\]
For every integer \(k\ge1\), define
\[
 a_k(u)=|c(u)|e^{2ik\vartheta(u)},\qquad
 I_k=\iint a_k(u)\overline{a_k(v)}e^{2ik\operatorname{Im}(u\overline v)}
       \,d\mu(u)d\mu(v).
\]
The double integral is absolutely convergent because \(a_k\in L^1(\mu)\), and is real by interchanging its two variables. Its real part is exactly the integral of the \(k\)-th cosine harmonic in (G4).

Define the scaled symplectic Fourier operator initially on Schwartz functions by
\[
 (\mathcal F_k f)(u)=\int e^{-2ik\operatorname{Im}(u\overline v)} f(v)\,d\mu(v).
\]
The operator \(\mathcal F_1\) is the usual unitary Fourier transform composed with a fixed quarter-turn, under the measure \(\mu\). Hence \(\mathcal F_k f(u)=\mathcal F_1f(ku)\) and
\[
 \|\mathcal F_kf\|_{L^2(\mu)}=k^{-1}\|f\|_{L^2(\mu)}.                         \tag{G6}
\]
These identities extend to every \(L^2\) function by Plancherel. For \(f\in L^1\cap L^2\), its ordinary integral transform is the same almost everywhere as the \(L^2\) extension. Swapping variables in the inner product shows
\[
 I_k=\langle a_k,\mathcal F_k a_k\rangle_{L^2(\mu)}.
\]
Therefore
\[
 \boxed{|I_k|\le\|a_k\|_2\|\mathcal F_k a_k\|_2
                  =\frac{m}{k}.}                                            \tag{G7}
\]
This is the decisive new estimate used here. It controls every retained interference harmonic using the same mass \(m\), rather than discarding all phases. It is valid for any \(c\in L^1(\mu)\cap L^2(\mu)\); the Bargmann restriction is only needed to identify (G3) with the physical Wigner function.

Because (G5) is absolutely uniformly convergent and \(\iint|c(u)c(v)|=N^2\), integration term by term is justified by domination. Combining (G4), (G5) and (G7),
\[
 A(\psi)\le\frac{N^2}{\pi}
  +\frac{2m}{\pi}\sum_{k=1}^\infty\frac1{k(4k^2-1)}.
\]
The exact sum is
\[
 \sum_{k=1}^\infty\frac1{k(4k^2-1)}
 =\sum_{k=1}^\infty\left(\frac1{2k-1}+\frac1{2k+1}-\frac1k\right)
 =2\log2-1.                                                                  \tag{G8}
\]
For example, the \(n\)-th partial sum is \(H_{2n}+H_{2n+1}-2H_n-1\), which proves (G8). Since \(B=N^2/4\), this proves (G1) for normalized pure states and its homogeneous version for arbitrary pure vectors.

## A.4. Countable mixtures and the full domain

Let \(\rho=\sum_jp_j|\psi_j\rangle\langle\psi_j|\) be a spectral decomposition into unit vectors, with \(p_j>0\), \(\sum_jp_j=1\). Suppose \(B(\rho)<\infty\). Pointwise \(Q_\rho\ge p_jQ_j\), so each pure-state \(B_j\) is finite. The standard squared half-order integral concavity gives
\[
 \sum_jp_jB_j\le B(\rho).                                                      \tag{G9}
\]
For completeness, write \(M=\int\sqrt{Q_\rho}\), \(M_j=\int\sqrt{Q_j}\). Cauchy–Schwarz applied on \(\{Q_\rho>0\}\) gives
\[
 M_j^2\le M\int Q_j/\sqrt{Q_\rho}.
\]
Multiply by \(p_j\), sum, and apply Tonelli to obtain \(\sum_jp_jM_j^2\le M^2\), which is (G9). The argument accommodates a countable decomposition directly.

Wigner linearity and Fatou imply
\[
 A(\rho)\le\sum_jp_jA(\psi_j).
\]
One precise justification is to use the finite positive spectral truncations: their Wigner functions converge pointwise (indeed uniformly) because the displaced parity operator is bounded and the truncations converge in trace norm. Their integrable upper norms are controlled by the summable bounds just proved. Consequently
\[
 A(\rho)\le\frac4\pi\sum_jp_jB_j
      +\frac{4\log2-2}{\pi}\sum_jp_j
 \le\frac4\pi B(\rho)+\frac{4\log2-2}{\pi},
\]
completing the all-state proof.

## A.5. Exact checks and the remaining sharp gap

For the vacuum, \(c_0(u)=e^{-|u|^2/2}\), \(N=2\), \(m=1\). Direct Gaussian integration gives
\[
 I_k(c_0)=\frac4{1+4k^2}.                                                       \tag{G10}
\]
Indeed, integration over \(v\) first gives \(2e^{-2k^2|u|^2}\), after which the remaining radial Gaussian integral gives (G10). In particular \(I_1=4/5\), consistent with (G7).

There is also an exact check on the first triangle inequality. For independent standard two-dimensional real Gaussians \(U,V\), \(\operatorname{Im}(U\overline V)\) has characteristic function \((1+t^2)^{-1}\), hence the centered Laplace distribution with scale one. Thus the right-hand side of (G4), evaluated on the vacuum, equals
\[
 2\int_0^\infty e^{-t}|\cos t|\,dt
      =1+\frac1{\sinh(\pi/2)}=1.434537\ldots,                                  \tag{G11}
\]
whereas the true \(A=B=1\). Equation (G11) proves that the particular step (G4) already loses information even at a coherent state. No optimization of Fourier coefficients **after (G4)** can by itself recover equality at the coherent state. The original conjecture and its equality rigidity remain open after this argument.

The proof of (G1) uses the \(L^2\) mass to improve the existing universal factor two on the full state domain. It does not determine the optimal universal constant.

## A.6. Attribution

The physical conventions, conjecture, previously established bound \(A\le2B\), pure-to-mixed reduction, and the coherent parity identity are from C. N. Gagatsos, *Wigner negativity costs phase-space area: A conjectured refinement of the Lieb–Solovej inequality at Rényi order one half*, arXiv:2611.30969v1, 23 November 2026, especially Sections II, III and V and Appendix A. The official HTML was inspected directly at [https://arxiv.org/html/2611.30969v1](https://arxiv.org/html/2611.30969v1) on 28 November 2026. The source explicitly locates the factor-two loss at removal of the phase for pure states. No claim is made that the parity identity, symplectic Plancherel theorem, the Fourier series of absolute cosine, or concavity (G9) is new.

Combining the real-parity identity with the harmonic estimates (G4)–(G8) supplies the displayed all-state bound. Section B incorporates the additional Bargmann structure.


# B. Bargmann-specific lower bounds for the interference harmonics

## B.1. Statement

Use \(d\mu(z)=\pi^{-1}d^2z\), \(c(z)=\langle z|\psi\rangle\), \(m=\|\psi\|_2^2\), and
\[
 a_k(z)=|c(z)|e^{2ik\arg c(z)},\qquad
 (\mathcal F_kf)(z)=\int e^{-2ik\operatorname{Im}(z\overline w)}f(w)\,d\mu(w),
 \quad I_k=\langle a_k,\mathcal F_ka_k\rangle.
\]
Here \(a_k=0\) where \(c=0\), and \(I_k\) can always be defined by the bounded \(L^2\) operator, even when \(c\notin L^1\). When \(c\in L^1\), this agrees with the absolutely convergent double integral in the global-bound proof.

**Lemma H.** For every one-mode Hilbert vector and every integer \(k\ge1\),
\[
 \boxed{\quad
 I_k\ge m\left(\frac2k-1-\frac1{4k^2}\right).
 \quad}                                                                      \tag{H1}
\]
Together with the generic bound \(|I_k|\le m/k\), this yields in particular
\[
 \frac34m\le I_1\le m,\qquad -\frac1{16}m\le I_2\le\frac12m.                 \tag{H2}
\]
The lower bound on \(I_2\) is stronger than the generic \(-m/2\). No assertion that every \(I_k\) is nonnegative is made.

## B.2. The scaled symplectic Fourier transform is a Landau parity

Let \(K_k=k\mathcal F_k\). Plancherel and the symplectic kernel show \(K_k^*=K_k\) and \(K_k^2=I\). Define, on the Schwartz core,
\[
 D_k=\partial_z+k\overline z,
 \qquad D_k^*=-\partial_{\overline z}+kz,
 \qquad E_k=\partial_{\overline z}+kz,
 \qquad E_k^*=-\partial_z+k\overline z.
\]
The Wirtinger derivatives use \(\partial_z=(\partial_x-i\partial_y)/2\). Integration by parts yields
\[
 [D_k,D_k^*]=[E_k,E_k^*]=2k,
 \qquad [D_k,E_k]=[D_k,E_k^*]=0.
\]
The normalized radial Gaussian \(g_k\), proportional to \(e^{-k|z|^2}\), is annihilated by both \(D_k\) and \(E_k\). The vectors
\[
 b_{n,\ell}=\frac{(D_k^*)^n(E_k^*)^\ell}{(2k)^{(n+\ell)/2}\sqrt{n!\ell!}}g_k,
 \qquad n,\ell\ge0,
\]
form a complete orthonormal basis: these are the usual two-dimensional oscillator creation operators after a unitary change between Cartesian and circular modes.

The Fourier kernel gives directly
\[
 K_kg_k=g_k,\qquad K_kD_k^*=-D_k^*K_k,
 \qquad K_kE_k^*=E_k^*K_k.
\]
For example,
\(\mathcal F_k(\partial_w f)=-k\overline z\mathcal F_kf\),
\(\mathcal F_k(\overline wf)=-k^{-1}\partial_z\mathcal F_kf\),
\(\mathcal F_k(\partial_{\overline w}f)=kz\mathcal F_kf\), and
\(\mathcal F_k(wf)=k^{-1}\partial_{\overline z}\mathcal F_kf\),
which verify these relations with their signs.
It follows that
\[
 K_kb_{n,\ell}=(-1)^nb_{n,\ell},\qquad
 L_kb_{n,\ell}=nb_{n,\ell},\qquad L_k:=D_k^*D_k/(2k).
\]
Since \((-1)^n\ge1-2n\) for every nonnegative integer \(n\), the spectral form inequality is
\[
 \boxed{K_k\ge I-2L_k.}                                                        \tag{H3}
\]
It holds on the quadratic-form domain of \(D_k\), by expansion in the displayed basis.

## B.3. Exact magnetic derivative energy of a phase-multiplied coherent amplitude

First let the Bargmann function \(F\) be a polynomial, so that
\[
 c(z)=e^{-|z|^2/2}\overline{F(z)}.
\]
This anti-holomorphic orientation is essential. Away from the finite zero set,
\[
 a_k=e^{-|z|^2/2}F^{1/2-k}\overline F^{1/2+k},
\]
where this notation means the single-valued amplitude and integer phase already defined, not an arbitrary branch choice. Direct logarithmic differentiation gives
\[
 D_ka_k=(k-\tfrac12)\left(\overline z-\frac{F'}F\right)a_k.                     \tag{H4}
\]
At a zero of multiplicity \(\ell\), the amplitude behaves like \(r^\ell\) and the angular factor has integer winding \(-2k\ell\). Its weak first derivatives have size \(O(r^{\ell-1})\) and are locally square integrable. Boundary terms on circles about the zero tend to zero. Gaussian decay controls infinity. Thus \(a_k\) belongs to the form domain of \(D_k\), and the formula may be squared and integrated:
\[
 \|D_ka_k\|_2^2=(k-\tfrac12)^2
   \int e^{-|z|^2}|F'(z)-\overline zF(z)|^2\,d\mu(z).
\]
The last integral is exactly \(m\). To verify this without a domain assumption, write \(F(z)=\sum_na_nz^n\) and use Gaussian monomial orthogonality:
\[
 \begin{aligned}
 \int e^{-|z|^2}|F'|^2d\mu&=\sum_n n\,n!|a_n|^2,\\
 \int e^{-|z|^2}|\overline zF|^2d\mu&=\sum_n(n+1)n!|a_n|^2,\\
 \int e^{-|z|^2}F' z\overline F\,d\mu&=\sum_n n\,n!|a_n|^2.
 \end{aligned}
\]
Therefore
\[
 \boxed{\|D_ka_k\|_2^2=(k-\tfrac12)^2m.}                                      \tag{H5}
\]
Combining (H3) and (H5),
\[
 I_k=\frac1k\langle a_k,K_ka_k\rangle
 \ge\frac mk-\frac{\|D_ka_k\|_2^2}{k^2}
 =m\left(\frac2k-1-\frac1{4k^2}\right),
\]
which proves (H1) for finite Fock vectors.

## B.4. Extension to every Hilbert vector

The map \(\Phi_k(w)=|w|e^{2ik\arg w}\), with \(\Phi_k(0)=0\), is globally Lipschitz on \(\mathbb C\). One adequate constant is \(2k+1\): split the difference into a radial difference and a unit-circle phase difference, use \(|e^{2ik\theta}-e^{2ik\varphi}|\le2k|e^{i\theta}-e^{i\varphi}|\), and use
\[
 \min(r,s)|e^{i\theta}-e^{i\varphi}|\le|re^{i\theta}-se^{i\varphi}|.
\]
If finite Hermite vectors \(\psi_j\to\psi\) in Hilbert norm, the coherent transform is an isometry into \(L^2(\mu)\), so \(c_j\to c\) there. The Lipschitz property implies \(a_{k,j}\to a_k\) in \(L^2\). Boundedness of \(\mathcal F_k\) then gives \(I_k(c_j)\to I_k(c)\), while their masses converge to \(m\). Passing the already proved inequality to the limit proves (H1) for the full Hilbert-space domain. No assertion that ordinary Hilbert convergence controls Wigner \(L^1\) is used.

## B.5. Immediate improvement of the global affine bound

The coefficient of \(I_2\) in the absolute-cosine Fourier expansion is negative. Replacing the generic lower bound \(-m/2\) by \(-m/16\) therefore improves the global estimate by
\[
 \frac2\pi\frac1{15}\left(\frac12-\frac1{16}\right)m
       =\frac7{120\pi}m.
\]
Thus the proof in Section A gives the stronger all-state consequence
\[
 \boxed{
 A(\rho)\le\frac4\pi B(\rho)
       +\frac{4\log2-2-7/120}{\pi}.
 }                                                                           \tag{H6}
\]
Using \(B\ge1\) yields a universal multiplicative constant
\[
 C_{**}=\frac{2+4\log2-7/120}{\pi}=1.500594\ldots<2.                           \tag{H7}
\]
Section C gives a stronger trigonometric majorant while using the same analytic proof of (H1). The original sharp constant one is not obtained.

## B.6. Relation to established methods

The circular oscillator basis, Landau-level interpretation, metaplectic Fourier parity, Gaussian integration and Lipschitz phase map are standard ingredients. Gaussian derivative identities and constant Husimi Fisher traces are established background [CAR, LUO]. The application here is to the exact nonlinear interference harmonics (H1), their Landau estimate and consequence (H6). The numerical majorant in Section C further improves the resulting comparison.


# C. An exact rational majorant and a universal constant below three halves

The real-parity estimate in Section A and the harmonic bounds in Section B reduce a global state inequality to a finite polynomial positivity problem. This reduction keeps the full physical state domain.

Put \(q(t)=\sum_{k=0}^{8}a_kT_{2k}(t)\), where \(T_n\) is the Chebyshev polynomial and the rational coefficients are
\[
 (a_0,\ldots,a_8)=10^{-8}(64094506,41605206,-7693624,
 2888625,-1322906,644775,-309666,133714,-40530).
 \tag{M1}
\]

**Lemma M.** For every real \(-1\le t\le1\), \(q(t)>|t|\).

**Proof.** The polynomial is even. It suffices to prove \(p(t)=q(t)-t>0\) on \([0,1]\). Its degree is 16. The Chebyshev recurrence \(T_0=1,T_1=t,T_{n+1}=2tT_n-T_{n-1}\) gives the monomial coefficients \(p(t)=\sum_{i=0}^{16}p_it^i\) using rational arithmetic. On a rational interval \([l,r]\), write \(p(l+(r-l)x)=\sum_{i=0}^{16}c_ix^i\), where
\[
 c_i=(r-l)^i\sum_{j=i}^{16}\binom ji p_j l^{j-i}.
\]
Its degree-16 Bernstein coefficients are
\[
 b_h=\sum_{i=0}^h c_i\frac{\binom hi}{\binom{16}i},\qquad 0\le h\le16.
 \tag{M2}
\]
Consequently \(p(l+(r-l)x)=\sum_{h=0}^{16}b_h\binom{16}h x^h(1-x)^{16-h}\). The basis functions are nonnegative and sum to one. The following table gives the exact minimum of these 17 coefficients on each of 18 adjacent intervals covering \([0,1]\). Every listed value is strictly positive. The table and (M1)–(M2) are a finite rational certificate of positivity on the whole continuum, with no floating-point inference.

| Interval | Minimum Bernstein coefficient |
|---|---|
| [0, 1/4] | 52143791/1310720000000 |
| [1/4, 33/128] | 5546016069063014627623476606507/1584563250285286751870879006720000000 |
| [33/128, 17/64] | 15963938829124862965607768078979/24783559586493313103480466964480000000 |
| [17/64, 9/32] | 39810949586456163502199151/4835703278458516698824704000000 |
| [9/32, 5/16] | 39673761465181002433707/368934881474191032320000000 |
| [5/16, 3/8] | 2666575354643706027/5629499534213120000000 |
| [3/8, 1/2] | 4059/40000000 |
| [1/2, 17/32] | 1581426480032428116011/368934881474191032320000000 |
| [17/32, 9/16] | 9417086284377077159153/52457928459611537408000000000 |
| [9/16, 5/8] | 38854641136055343/1125899906842624000000 |
| [5/8, 3/4] | 94385103/1310720000000 |
| [3/4, 25/32] | 1606108763109120581547/368934881474191032320000000 |
| [25/32, 13/16] | 2034018373040588121217/5245792845961153740800000000 |
| [13/16, 7/8] | 132398491337305643/5629499534213120000000 |
| [7/8, 15/16] | 53847963875192427/5629499534213120000000 |
| [15/16, 61/64] | 17331133415318098733411503/29544305308453217868185600000000 |
| [61/64, 31/32] | 21092433097353502386797359/4835703278458516698824704000000 |
| [31/32, 1] | 1/1000000 |

The same polynomial also has an independent Sturm certificate: its signed rational remainder chain has degrees \(16,15,\ldots,0\), and both endpoint variation counts are eight. Moreover \(p(0)=472773/5000000\) and \(p(1)=1/1000000\). Thus there are no roots in \((0,1)\), consistently with the direct positive-coefficient proof. The Bernstein certificate alone proves the lemma. \(\square\)

**Theorem M (full-state rational affine bound).** Every one-mode density operator satisfies
\[
 A(\rho)\le\frac{32047253}{25000000}B(\rho)
                  +\frac{174337573}{800000000}.
 \tag{M3}
\]

**Proof.** First let \(\psi\) be any Hilbert vector with finite coherent-amplitude norm, and write \(m=\|\psi\|^2\), \(B=N_g(\psi)^2/4\). Since \(T_{2k}(\cos\Phi)=\cos(2k\Phi)\), insert Lemma M into the real-parity integral. The result is
\[
 A(\psi)\le\tfrac12 a_0N_g(\psi)^2+\tfrac12\sum_{k=1}^{8}a_kI_k.
\]
The first harmonic has \(a_1>0\) and \(I_1\le m\). The second has \(a_2<0\) and \(I_2\ge-m/16\). For \(3\le k\le8\), use \(|I_k|\le m/k\). Therefore
\[
 A(\psi)\le2a_0B+\beta m,\qquad
 \beta=\frac12\left(a_1-\frac{a_2}{16}+\sum_{k=3}^{8}\frac{|a_k|}{k}\right)
 =\frac{174337573}{800000000}.
 \tag{M4}
\]
The spectral-mixture argument of Section A.4, based on convexity of \(A\) and concavity of \(B\), gives (M3) for every density operator with finite \(B\). For infinite \(B\) the extended inequality is immediate. Since the displayed intercept is positive and \(B\ge1\),
\[
 A(\rho)\le\left(\frac{32047253}{25000000}+\frac{174337573}{800000000}\right)B(\rho)
 =\frac{1199849669}{800000000}B(\rho).
\]
The gap between the last coefficient and \(3/2\) is exactly \(150331/800000000>0\). Combining (M3) with (H6) proves Theorem I. \(\square\)

This finite certificate does not assert the optimum over all possible majorants. The limitations established in Section A.5 remain: this particular real-integrand triangle inequality loses information already at the vacuum, so it cannot establish the coherent-state equality of the original coefficient-one conjecture.



# D. Wigner absolute-integral continuity under a moment strictly above energy

## D.1. The all-state theorem

Let \(N\) be the one-mode number operator and \(H=N+1\). Let \(\rho,\sigma\) be arbitrary density operators with
\[
 \operatorname{Tr}(\rho H^s)\le E_s,
 \qquad \operatorname{Tr}(\sigma H^s)\le E_s,
 \qquad s>1.
\]
Use the physical Wigner normalization
\[
 W_\Delta(x,p)=\frac1{2\pi}\int_{\mathbb R}e^{-ip\eta}
 K_\Delta(x+\eta/2,x-\eta/2)\,d\eta,
 \qquad \Delta=\rho-\sigma,
\]
initially for finite-rank Hermite kernels and thereafter by the Hilbert–Schmidt extension. The trace-class parity definition agrees with this extension. Put \(\delta=\|\rho-\sigma\|_1\), and write \(k=\lceil s\rceil\).

**Theorem C.** Both Wigner functions belong to \(L^1(\mathbb R^2)\), and
\[
 \boxed{
 \|W_\rho-W_\sigma\|_1
 \le C_s E_s^{1/(2s)}\delta^{1-1/s},\qquad
 C_s=2^{1/2+1/s}s\sqrt{k}\,(s-1)^{-1+1/(2s)}.
 }                                                                           \tag{C1}
\]
In particular,
\[
 |\|W_\rho\|_1-\|W_\sigma\|_1|
       \le C_s E_s^{1/(2s)}\delta^{1-1/s}.                                     \tag{C2}
\]
No finite Fock cutoff, common support, purity, Gaussianity or finite-rank assumption is imposed. All real \(s>1\) are covered. The constants are explicit but deliberately conservative. For example \(C_2=4\sqrt2\).

More precisely, with \(S_s=\operatorname{Tr}(\rho H^s)+\operatorname{Tr}(\sigma H^s)\), the proof gives
\[
 \|W_\rho-W_\sigma\|_1
 \le 2^{1/2+1/(2s)}s\sqrt{k}\,(s-1)^{-1+1/(2s)}
       S_s^{1/(2s)}\delta^{1-1/s}.                                             \tag{C3}
\]

## D.2. Weighted Hilbert–Schmidt coefficients are controlled by state moments

Let \(\Delta_{mn}=\langle m|\Delta|n\rangle\). Since a density operator satisfies \(0\le\rho\le I\), the inequality \(\rho^2\le\rho\) and positive trace pairing give
\[
 \|H^{s/2}\rho\|_{\mathrm{HS}}^2
 =\sum_{m,n}(m+1)^s|\rho_{mn}|^2
 \le\operatorname{Tr}(\rho H^s).
\]
This is justified without assuming bounded \(H^s\): first replace it by its bounded spectral truncation, apply \(\rho^2\le\rho\), and pass to the limit by monotone convergence. The same holds for \(\sigma\). The triangle inequality in the weighted Hilbert–Schmidt space therefore gives
\[
 \sum_{m,n}(m+1)^s|\Delta_{mn}|^2
 \le(\sqrt{E_\rho}+\sqrt{E_\sigma})^2
 \le2(E_\rho+E_\sigma)=2S_s.                                                   \tag{C4}
\]
Hermiticity gives the identical bound with \((n+1)^s\). For \(s>1\), convexity and \(m+n+1\le(m+1)+(n+1)\) imply
\[
 (m+n+1)^s\le2^{s-1}\big((m+1)^s+(n+1)^s\big).
\]
Consequently
\[
 \boxed{
 \sum_{m,n}(m+n+1)^s|\Delta_{mn}|^2\le2^{s+1}S_s\le2^{s+2}E_s.
 }                                                                           \tag{C5}
\]
The use of \(\rho^2\le\rho\) is the point at which an energy-moment assumption on the state controls a squared kernel norm. It does not require a false operator inequality such as \(|\rho-\sigma|\le\rho+\sigma\).

## D.3. An explicit position-weight inequality for the two-dimensional oscillator

Work on \(L^2(\mathbb R^2)\), with coordinates \(q_1,q_2\), radial multiplication \(R=(q_1^2+q_2^2)^{1/2}\), and
\[
 T=N_1+N_2+1=\frac12(-\partial_{q_1}^2-\partial_{q_2}^2+q_1^2+q_2^2).
\]
Its product Hermite basis has eigenvalues \(m+n+1\).

**Lemma C.1.** For every real \(s>0\), putting \(k=\lceil s\rceil\),
\[
 \|R^s f\|_2\le(4k)^{s/2}\|T^{s/2}f\|_2.                                    \tag{C6}
\]

### Integer estimate

The creation and annihilation operators satisfy
\(q_i=(a_i+a_i^*)/\sqrt2\). Consider a fixed word \(L\) of length \(k\) in the four operators \(a_1,a_1^*,a_2,a_2^*\). Acting on a product Hermite vector of total occupation \(j\), it either gives zero or a scalar multiple of one product Hermite vector. Each scalar factor has size at most \(\sqrt{j+k}\), and the output index is the input index plus a fixed shift depending only on the word. Hence distinct nonzero inputs have orthogonal outputs and
\[
 \|Lf\|_2\le k^{k/2}\|T^{k/2}f\|_2,
\]
since \(j+k\le k(j+1)\). This argument first applies to finite Hermite sums.

For \(a+b=k\), expansion of \(q_1^aq_2^b\) has \(2^k\) such words, each with prefactor \(2^{-k/2}\). The triangle inequality gives
\[
 \|q_1^aq_2^bf\|_2\le(2k)^{k/2}\|T^{k/2}f\|_2.
\]
Because coordinate multiplication operators commute,
\[
 \|R^k f\|_2^2
 =\sum_{a+b=k}\binom{k}{a}\|q_1^aq_2^bf\|_2^2
 \le(4k)^k\|T^{k/2}f\|_2^2.                                                    \tag{C7}
\]

### All real exponents

For a finite Hermite sum \(f\), consider the analytic family \(R^zT^{-z/2}f\) on \(0\le\Re z\le k\), and pair it with a smooth compactly supported test vector avoiding \(R=0\). On \(\Re z=0\), both imaginary powers have modulus-one action in their spectral representations, so the operator bound is one. On \(\Re z=k\), factor the operator as
\[
 R^{it}(R^kT^{-k/2})T^{-it/2},
\]
whose norm is at most \((4k)^{k/2}\) by (C7). For finite Hermite sums, the paired scalar functions are analytic and bounded on the strip: the finite spectral factors have uniformly bounded moduli along imaginary lines, and Gaussian decay controls every required position power. The scalar three-lines theorem therefore yields
\[
 \|R^sT^{-s/2}\|_{2\to2}\le(4k)^{s/2},\qquad 0\le s\le k.
\]
Density of the test vectors and completion from finite Hermite sums prove (C6). Equivalently, approximate a vector in the \(T^{s/2}\) form domain by its finite Hermite projections and use closedness of radial multiplication.

This interpolation is necessary: the form inequality \(R^2\le2T\) alone must **not** be raised to a power greater than one by operator monotonicity.

## D.4. Wigner is a scaled oscillator-preserving unitary transform

Let \(K(u,v)\) be a Hilbert–Schmidt kernel and define
\[
 (UK)(q,y)=(2\pi)^{-1/2}\int e^{-iyt}
 K\big((q+t)/\sqrt2,(q-t)/\sqrt2\big)\,dt.
\]
The coordinate rotation and the unitary Fourier transform in \(t\) each preserve the two-dimensional oscillator \(T\). Hence \(U\) is unitary and commutes with every spectral power of \(T\). A direct change of variable \(\eta=\sqrt2t\) gives
\[
 W_\Delta(x,p)=\pi^{-1/2}(UK_\Delta)(\sqrt2x,\sqrt2p).                          \tag{C8}
\]
Therefore Moyal's identity in the current normalization is
\[
 \|W_\Delta\|_2=(2\pi)^{-1/2}\|\Delta\|_{\mathrm{HS}}
       \le(2\pi)^{-1/2}\delta.                                                 \tag{C9}
\]
For the weighted norm, (C6), (C8) and oscillator preservation give
\[
 \begin{aligned}
 \||r|^sW_\Delta\|_2^2
 &=\frac{2^{-s}}{2\pi}\|R^sUK_\Delta\|_2^2\\
 &\le\frac{(2k)^s}{2\pi}\|T^{s/2}K_\Delta\|_2^2\\
 &\le\frac{(4k)^s}{\pi}S_s
 \le\frac{2(4k)^s}{\pi}E_s.
 \end{aligned}                                                               \tag{C10}
\]
All of these statements initially hold on finite Hermite kernels. The bound (C5), spectral truncation of the kernel, unitarity of \(U\), and closedness of the weighted multiplication operator extend (C8)–(C10) to the stated trace-class operators. The parity-defined Wigner functions agree with these limits: finite spectral truncations converge in trace norm, implying pointwise convergence of the bounded parity expectation, while the same truncations converge in Hilbert–Schmidt norm and thus in \(L^2\) under (C8).

For an individual state the same argument, with its own finite energy moment, shows its Wigner function has both finite \(L^2\) and finite weighted \(L^2\) norm. The radial estimate below therefore proves individual \(L^1\) integrability as well.

## D.5. Radial interpolation and the precise exponent

Let \(f\in L^2(\mathbb R^2)\) satisfy \(|r|^sf\in L^2\), and denote their norms by \(F\) and \(G\). For every radius \(R>0\), Cauchy–Schwarz on the disk and on its complement gives
\[
 \|f\|_1\le\sqrt\pi RF+\sqrt{\frac\pi{s-1}}R^{1-s}G,                         \tag{C11}
\]
because
\(\int_{|r|>R}|r|^{-2s}\,d^2r=\pi R^{2-2s}/(s-1)\).
The hypothesis \(s>1\) is exactly what makes this exterior integral finite.

If \(F=0\), the conclusion is trivial. Otherwise minimizing the right side at
\(R^s=\sqrt{s-1}\,G/F\) yields
\[
 \|f\|_1\le
 s\sqrt\pi(s-1)^{-1+1/(2s)}F^{1-1/s}G^{1/s}.                                  \tag{C12}
\]
Applying (C9) and (C10) to \(f=W_\Delta\) proves (C3); using \(S_s\le2E_s\) proves (C1). The case \(\delta=0\) is again immediate.

## D.6. Scope and attribution

The Wigner unitary representation via a balanced coordinate rotation followed by one Fourier transform is standard. It also appears explicitly in Gagatsos, arXiv:2611.30969v1, Appendix B, whose official HTML was inspected during the accompanying global-bound derivation. Moyal's identity, Hermite creation/annihilation formulas, Plancherel, the three-lines theorem, and weighted radial interpolation are established analytical tools. They are derived or specialized here so that no unverified real-power operator comparison is needed.

Theorem C supplies the complete one-mode density-operator upper modulus, including every real moment exponent above one. Section E proves matching scalar sharpness and failure at the first-moment endpoint. Divergence of the constant as \(s\downarrow1\) alone would not establish endpoint failure.


# E. Energy-constrained negativity: endpoint failure and sharp continuity exponent

## E.1. Conventions and an inverse estimate

Write \(d\mu(z)=d^2z/\pi\), \(|z\rangle\) for a normalized coherent vector, and
\[
 N(f)=\int|\langle z|f\rangle|\,d\mu(z),\qquad
 A(f)=\int_{\mathbb R^2}|W_{|f\rangle\langle f|}(r)|\,d^2r.
\]
The physical normalization is \(W_\rho(r)=\pi^{-1}\operatorname{Tr}(\rho\Pi_r)\), where \(\Pi_r=D(\alpha)\Pi D(\alpha)^*\) and \(\alpha=(x+ip)/\sqrt2\). For a unit vector \(f\), \(B(f)=N(f)^2/4\). The physical number operator is \(\hat n=a^*a\); write \(H=\hat n+1\). Trace distance in this note is \(D(\rho,\sigma)=\frac12\|\rho-\sigma\|_1\).

**Lemma E1 (vacuum-anchored inverse estimate).** For every density operator with integrable Wigner function, \(N(\rho|0\rangle)\le4A(\rho)\). Consequently, for a unit vector with integrable Wigner function and nonzero vacuum overlap,
\[
 |⟨0|f⟩|\,N(f)\le4A(f).                                      \tag{E1}
\]
The nonzero overlap ensures \(N(f)<\infty\), so the product has no \(0\cdot\infty\) ambiguity. Every finite coherent superposition to which this estimate is applied below has positive vacuum overlap.

**Proof.** Wigner inversion in this normalization is the weak operator identity
\[
 \rho=2\int W_\rho(r)\Pi_r\,d^2r.                              \tag{E2}
\]
For the present Schwartz kernels this is ordinary Weyl inversion. More generally, when \(W_\rho\in L^1\), the weak integral is a bounded operator and equality follows by pairing with rank-one Schwartz kernels and the Moyal identity \(\operatorname{Tr}(XY)=2\pi\int W_XW_Y\). Acting on the vacuum in (E2), \(\Pi_r|0\rangle=|2\alpha\rangle\). Every coherent vector has \(N=2\). The Hilbert-valued integral is absolutely convergent; applying the coherent transform, triangle inequality and Tonelli gives \(N(\rho|0\rangle)\le4A(\rho)\). For a pure state with nonzero vacuum overlap this is (E1). No operator-norm Bochner measurability of the parity family is required. \(\square\)

## E.2. Two elementary separated-lattice estimates

Let the coherent centers belong to \(4\mathbb Z+4i\mathbb Z\). Their Gram matrix has entries of modulus \(e^{-|\alpha-\beta|^2/2}\). Its absolute off-diagonal row sum is at most
\[
 8\sum_{j\ge1}j e^{-8j^2}<1,
\]
because the square lattice has \(8j\) points of maximum norm \(j\). Thus for every finite coefficient family,
\[
 \Big\|\sum_\alpha b_\alpha|\alpha\rangle\Big\|^2
 \le2\sum_\alpha|b_\alpha|^2.                                \tag{E3}
\]
The same estimate applies with coefficients \(\alpha b_\alpha\), since \(a|\alpha\rangle=\alpha|\alpha\rangle\).

For the coherent-amplitude integral there is the lower bound
\[
 N\Big(\sum_\alpha b_\alpha|\alpha\rangle\Big)
 \ge\tfrac12\sum_\alpha|b_\alpha|.                            \tag{E4}
\]
Here no assumption about the coefficient phases is needed. To prove it, integrate on disjoint unit disks centered at the selected \(\alpha\)'s and apply the reverse triangle inequality, summing the leakage separately for each coefficient. The mass of its own packet on the disk is
\[
 \int_{|z|\le1}e^{-|z|^2/2}d\mu(z)=2(1-e^{-1/2})>2/3.
\]
The mass leaking into all other selected disks is bounded by
\[
 \sum_{v\in\mathbb Z^2\setminus\{0\}}e^{-(4|v|-1)^2/2}
 \le8\sum_{j\ge1}j e^{-9j^2/2}
 \le\frac{8q}{(1-q)^2}<1/6,
 \quad q=e^{-9/2}<1/64.
\]
The last inequalities follow from \(j^2\ge j\) and \(e^{3/2}>4\). Subtracting leakage proves (E4). These are finite sums, so no assumption about convergence of an infinite coherent decomposition is hidden.

## E.3. Explicit finite states with bounded mean energy and unbounded negativity

For \(k=1,\ldots,M\), let
\[
 S_k=\{(m,n)\in\mathbb Z^2:2^k\le m,n<2^{k+1}\},\quad |S_k|=4^k,
\]
and define
\[
 f_M=\sum_{k=1}^M\sum_{(m,n)\in S_k}
       \frac{|4(m+in)\rangle}{k4^k},\qquad H_M=\sum_{k=1}^M\frac1k.
                                                                    \tag{E5}
\]
Every \(f_M\) is a finite coherent sum. The coefficient estimates and (E3)-(E4) give
\[
 \|f_M\|^2\le\frac23,\qquad
 \|af_M\|^2\le512,\qquad N(f_M)\ge H_M/2.              \tag{E6}
\]
Indeed, the sum of squared coefficients is \(\sum(k^24^k)^{-1}<1/3\). On \(S_k\), \(|4(m+in)|^2<128\,4^k\), so the annihilation estimate is at most \(256\sum k^{-2}<512\). The coefficient absolute sum is exactly \(H_M\).

Set \(s_M=\langle0|f_M\rangle\), \(h_M=f_M-s_M|0\rangle\). All coefficients in (E5) are positive and \(\langle0|\alpha\rangle=e^{-|\alpha|^2/2}\), hence \(0\le s_M<1\). Orthogonalization leaves \(ah_M=af_M\), and \(\|h_M\|^2\le2/3\). For \(0< t\le1/2\), define
\[
 |\psi_{M,t}\rangle=
 \frac{|0\rangle+t h_M}{\sqrt{Z_{M,t}}},\qquad
 Z_{M,t}=1+t^2\|h_M\|^2\le1+2t^2/3.                         \tag{E7}
\]
Then
\[
 D(\psi_{M,t},0)\le t,
 \quad\langle\psi_{M,t}|\hat n|\psi_{M,t}\rangle\le512t^2,
 \quad |\langle0|\psi_{M,t}\rangle|=Z_{M,t}^{-1/2}.           \tag{E8}
\]
Since \(0\le1-ts_M\le1\), reverse triangle inequality also yields
\[
 N(\psi_{M,t})\ge\frac{tH_M/2-2}{\sqrt{Z_{M,t}}}.
\]
Combining with (E1),
\[
 \boxed{\quad A(\psi_{M,t})\ge
       \frac{tH_M/2-2}{4Z_{M,t}}.\quad}                       \tag{E9}
\]
For a negative right side this is simply a vacuous lower bound. For fixed positive \(t\), it tends to infinity. Each individual value is finite: finite coherent sums have finite \(N\), and the known bound \(A\le N^2/2\), or the new harmonic bound, applies.

**Theorem E2 (vacuum-local unboundedness at fixed mean energy).** For every \(E>0\), \(\varepsilon>0\), and \(L<\infty\), there is a normalized finite coherent superposition with
\[
 \langle\hat n\rangle\le E,\qquad
 D(\psi,0)\le\varepsilon,\qquad L< A(\psi)<\infty.
\]
Choose \(t\le\min\{1/2,\varepsilon,\sqrt{E/512}\}\), then choose \(M\) using (E9). The preparation complexity and maximum energy of the rare branches are not bounded. Only their true mean energy is charged. The theorem is not an efficient preparation claim and does not rely on accepting a state with infinite Wigner integral.

For every \(0< s\le1\), the same statement holds in any moment ball \(\operatorname{Tr}(\rho H^s)\le E_s\) with \(E_s>1\), since \((n+1)^s\le n+1\). This is the negative side of the threshold in Section E.6.

## E.4. No nontrivial uniform finite-copy upper confidence bound at the endpoint

Fix \(E>0\), a finite number \(n\) of independent copies, and any collective measurement, including arbitrary adaptive processing and classical randomization. Let its reported bound take values \(U\in[0,+\infty]\). Assume the uniform coverage condition
\[
 \Pr_\rho\{U\ge A(\rho)\}\ge1-\alpha
 \quad\text{for all finite coherent pure states with }\langle\hat n\rangle\le E.
                                                                    \tag{E10}
\]
**Theorem E3.** Necessarily
\[
 \boxed{\Pr_{|0\rangle}\{U=+\infty\}\ge1-\alpha.}             \tag{E11}
\]

**Proof.** For any finite threshold \(L\) and arbitrarily small \(\eta>0\), Theorem E2 provides a state \(\psi\) with \(A(\psi)>L\) and \(D(\psi,0)<\eta/n\). Tensor telescoping gives \(D(\psi^{\otimes n},0^{\otimes n})\le nD(\psi,0)<\eta\). Measurement cannot increase trace distance. Thus (E10) implies \(\Pr_0\{U>L\}\ge1-\alpha-\eta\). Let \(\eta\downarrow0\), then \(L\uparrow\infty\), using continuity of probabilities for decreasing measurable events. \(\square\)

The argument covers heterodyne data as a special case. It also applies after replacing \(A\) by \(\log A\) or \(A^2\). It concerns uniform upper coverage, not pointwise asymptotic consistency, lower witnesses of negativity, or the validity of an inequality given the exact population Husimi distribution. In particular it does not refute the original distribution-level Wigner-Husimi conjecture.

## E.5. Matching lower modulus above the critical moment

Section D proves, for every real \(s>1\),
\[
 \|W_\rho-W_\sigma\|_1\le
 C_s E_s^{1/(2s)}\|\rho-\sigma\|_1^{1-1/s},                  \tag{E12}
\]
uniformly on \(\operatorname{Tr}(\rho H^s),\operatorname{Tr}(\sigma H^s)\le E_s\). We now prove that the exponent cannot be improved even for the scalar \(A\), even against the vacuum, and even restricting to finite coherent pure states. The construction and proof below are independent of any unproved sharp Wigner-Husimi inequality.

### E.5.1 One far coherent block and its moment

For an integer \(J\ge1\), put
\[
 T_J=\{(m,n):J\le m,n<2J\},\quad
 g_J=\frac1J\sum_{(m,n)\in T_J}|8(m+in)\rangle,
 \quad f_J=g_J/\|g_J\|.
\]
At spacing eight the absolute off-diagonal Gram row sum is less than \(1/2\); hence \(1/2\le\|g_J\|^2\le2\). Define \(s_J=\langle0|f_J\rangle\) and
\[
 h_J=(f_J-s_J|0\rangle)/\sqrt{1-s_J^2}.
\]
The positive real number \(s_J\le\sqrt2J e^{-64J^2}<1/2\), so this is well defined and \(h_J\) is a unit vector orthogonal to the vacuum.

For every real \(s>1\), there is an explicit constant \(D_s<\infty\) such that
\[
 \langle h_J,H^s h_J\rangle\le D_s J^{2s}.                    \tag{E13}
\]
One possible choice is \(D_s=2\,512^s(4\mathsf B_{q+1})^{s/q}\), where \(q=\lceil s\rceil\) and \(\mathsf B_{q+1}\) is a Bell number. To verify it, use the exact integer identity
\[
 (n+1)^q=\sum_{r=0}^q \left\{\begin{matrix}q+1\\r+1\end{matrix}\right\}
            n(n-1)\cdots(n-r+1),
\]
where the braces are Stirling numbers of the second kind and the empty product is one. Each \(a^r g_J\) is a coherent synthesis with coefficients \(\alpha^r/J\). Since \(|\alpha|^2\le512J^2\), the Gram bound, normalization, and positivity of the coefficients give
\(\langle f_J,H^qf_J\rangle\le4\mathsf B_{q+1}(512J^2)^q\).
For real \(s\le q\), spectral Jensen gives the \(s/q\) power of this bound. Finally, orthogonalizing at a vacuum eigenvector divides the nonvacuum moment by \(1-s_J^2\), at most two. This proves (E13) without raising a noncommuting operator inequality to a fractional power.

### E.5.2 A quantitative negative cross term

Use the complex-coordinate Wigner function \(\mathcal W(z)=2W(\sqrt2\Re z,\sqrt2\Im z)\), so its absolute integral equals \(A\). Let \(G(z)=2\pi^{-1}e^{-2|z|^2}\). A coherent-vacuum cross kernel is
\[
 \mathcal W_{|\alpha\rangle\langle0|}(z)
    =G(z-\alpha/2)e^{2i\operatorname{Im}(\alpha\bar z)}.
                                                                    \tag{E14}
\]
Let \(D_J\) be the union of unit disks at the \(J^2\) centers \(\alpha/2\). These centers have separation eight divided by two, namely four. For \(|\alpha|^2\ge128J^2\),
\[
 \int_{|u|\le1}G(u)[\cos(2\operatorname{Im}(\alpha\bar u))]_-d^2u
       \ge1/12.                                                    \tag{E15}
\]
Indeed, the whole-plane cosine mean is \(e^{-|\alpha|^2/2}\). Its absolute-cosine mean is at least \(2/\pi-(2/\pi)e^{-2|\alpha|^2}\), by the absolutely convergent Fourier series. Thus the whole-plane negative mean is at least
\(1/\pi-(1/\pi)e^{-2|\alpha|^2}-e^{-|\alpha|^2/2}/2\).
Removing the exterior of the unit disk costs at most \(e^{-2}\). The stated bound follows, for example, from \(\pi<4\), \(e^{-2}<1/7\), and the two remaining exponentially small errors being less than \(1/64\) together. These elementary inequalities give a lower number greater than \(1/12\).

A packet's mass in all other disks is at most
\[
 \ell\le\sum_{v\ne0}2e^{-2(4|v|-1)^2}
       \le16\sum_{j\ge1}j e^{-18j^2}<1/100.                    \tag{E16}
\]
For a real sum, \((x+y)_-\ge x_- -|y|\). Apply this on each disk to its own cross packet and all the other packets. If \(C_{f_J}=2\operatorname{Re}\mathcal W_{|f_J\rangle\langle0|}\), (E15)-(E16) imply
\[
 \int_{D_J}(C_{f_J})_-\ge
    \frac{2J}{\|g_J\|}(1/12-1/100)>J/16.                    \tag{E17}
\]
Subtracting \(s_J|0\rangle\) in the cross kernel subtracts the nonnegative function \(2s_JG\), so normalization and (E17) give the same lower bound for \(C_{h_J}\).

The union \(D_J\) is outside \(|z|\ge4J\). Also
\[
 \int_{D_J}G\le e^{-32J^2},\qquad N(h_J)\le5J,
 \qquad A(h_J)\le N(h_J)^2/2\le13J^2.                       \tag{E18}
\]
For the middle estimate, \(N(f_J)\le2J/\|g_J\|\le2\sqrt2J\), \(2s_J<1\), and \(\sqrt{1-s_J^2}>\sqrt3/2\). The last estimate uses only the known factor-two bound.

### E.5.3 The resource modulus is sharp

For \(0<\delta\le1/2\), let
\[
 |\phi_{J,\delta}\rangle=\sqrt{1-\delta^2}|0\rangle+\delta h_J.
\]
Its trace distance to the vacuum is exactly \(\delta\), and
\[
 \langle\phi_{J,\delta},H^s\phi_{J,\delta}\rangle
      \le1+D_s\delta^2J^{2s}.                               \tag{E19}
\]
The cross term in this moment vanishes because the vacuum is an eigenvector and \(h_J\perp0\). Since \(A=1+2\int W_-\), applying the negative-part inequality on \(D_J\), then (E17)-(E18), yields the fully explicit estimate
\[
 \boxed{\quad A(\phi_{J,\delta})-1
 \ge\frac{\delta J}{16}-26\delta^2J^2-2e^{-32J^2}.\quad}    \tag{E20}
\]

Fix \(s>1\) and \(E_s>1\). Choose a positive \(\kappa\) with \(D_s\kappa^2\le E_s-1\). For sufficiently small \(\delta\), let \(J=\lfloor(\kappa/\delta)^{1/s}\rfloor\). Then (E19) is within the prescribed moment ball, \(J\ge\frac12(\kappa/\delta)^{1/s}\), and \(\delta J\to0\). The quadratic term in (E20) is eventually at most \(\delta J/32\), and the exponential term at most \(\delta J/64\). Hence
\[
 A(\phi_{J,\delta})-1\ge
   c_s(E_s-1)^{1/(2s)}\delta^{1-1/s}                         \tag{E21}
\]
for some explicit positive \(c_s\), after choosing \(\kappa=\sqrt{(E_s-1)/D_s}\). For example the preceding estimates allow \(c_s=(128D_s^{1/(2s)})^{-1}\); the sufficiently small threshold depends on \(s,E_s\).

**Theorem E4 (sharp moment-constrained modulus).** On every fixed ball \(\operatorname{Tr}(\rho H^s)\le E_s>1\), \(s>1\), the uniform trace-distance modulus of the scalar \(A(\rho)\) has order \(\varepsilon^{1-1/s}\) as \(\varepsilon\downarrow0\). The upper bound holds for all mixed states; the matching lower bound already holds for a pure finite-coherent-sum state versus the vacuum. The power-law dependence \((E_s-1)^{1/(2s)}\) in the local lower bound matches the upper dependence \(E_s^{1/(2s)}\) away from the degenerate vacuum-only ball. No optimal numerical constant is claimed.

The scalar lower bound complements the classical function-space embedding. The references compare it with existing quantum continuity results, without an absolute priority claim.

### E.5.4 A finite-copy estimation lower bound

Suppose an estimator from \(n\) copies estimates \(A\) with absolute error at most \(\eta\) and failure probability at most \(\alpha<1/2\), uniformly on the moment ball. Choose the state in (E21) with resource gap at least \(3\eta\) and vacuum trace distance \(\delta=O_{s,E_s}(\eta^{s/(s-1)})\). The estimator would distinguish this state from the vacuum with total error at most \(2\alpha\). For these pure states the \(n\)-copy trace distance is
\[
 \sqrt{1-(1-\delta^2)^n}\le\sqrt n\,\delta.
\]
Therefore \(\sqrt n\,\delta\ge1-2\alpha\), giving
\[
 n=\Omega_{s,E_s,\alpha}\bigl(\eta^{-2s/(s-1)}\bigr).        \tag{E22}
\]
This is a lower bound for arbitrary collective measurements. A matching sample-complexity upper rate is not asserted. It also does not by itself establish a heterodyne minimax rate.

## E.6. A genuine statistical possibility threshold, including heterodyne existence

For \(s>1\), the companion continuity theorem makes \(A\) uniformly continuous and bounded on
\(K_s(E_s)=\{\rho\ge0:\operatorname{Tr}\rho=1,\operatorname{Tr}(\rho H^s)\le E_s\}\).
This set is compact in trace norm: the moment tail beyond photon level \(d\) is at most \(E_s(d+1)^{-s}\); finite-dimensional compression approximates uniformly in trace norm, and lower semicontinuity makes the set closed.

Heterodyne measurement defines a trace-norm-to-total-variation continuous map \(\rho\mapsto Q_\rho\), which is injective. One way to check injectivity is the power expansion
\(e^{|z|^2}\langle z|\rho|z\rangle=\sum_{m,n}\rho_{mn}\bar z^m z^n/\sqrt{m!n!}\): equality of the real-analytic functions determines every coefficient. On a compact domain the inverse onto the image is uniformly continuous. Consequently, for each \(\varepsilon>0\),
\[
 \lambda_\varepsilon=
 \inf\{\operatorname{TV}(Q_\rho,Q_\sigma):
        \rho,\sigma\in K_s(E_s),\ \|\rho-\sigma\|_1\ge\varepsilon\}>0.
                                                                    \tag{E23}
\]
If the pair set is empty, the desired trace accuracy is already automatic.

Choose a finite total-variation net in the compact image with radius \(\lambda_\varepsilon/10\), represented by states \(\rho_1,\ldots,\rho_M\). For each pair use the Scheffe test set \(S_{ij}=\{Q_{\rho_i}>Q_{\rho_j}\}\). Estimate the probabilities of all these finitely many sets from iid heterodyne samples. With probability at least \(1-\alpha\), all empirical frequencies differ from their true probabilities by at most \(\lambda_\varepsilon/10\), once
\[
 n\ge\frac{50}{\lambda_\varepsilon^2}
                \log\frac{2M^2}{\alpha}.                      \tag{E24}
\]
Choose the net member minimizing the maximum discrepancy on these test sets. A member within \(\lambda_\varepsilon/10\) of the true distribution has discrepancy at most \(2\lambda_\varepsilon/10\); the minimizer does as well. Comparing these two members on their own Scheffe set shows their total-variation distance is at most \(4\lambda_\varepsilon/10\). The minimizer is therefore within \(\lambda_\varepsilon/2\) of the true distribution, hence within \(\varepsilon\) in trace norm by (E23).

Applying (E12), the finite report
\[
 U=A(\rho_{\widehat i})+C_sE_s^{1/(2s)}\varepsilon^{1-1/s}
\]
has uniform coverage at least \(1-\alpha\) and exceeds the true \(A\) by at most twice the added margin on the same event. The net and separation in this existence argument are not claimed efficiently computable; no polynomial heterodyne sample rate is inferred. Section F gives an explicit finite-dimensional observable scheme.

Together with Theorem E3 and the observation after Theorem E2, this proves the exact one-mode moment threshold: every known moment power \(s>1\) permits finite uniformly accurate upper certification, whereas every \(0< s\le1\), with any nontrivial moment budget, forces an honest finite-copy upper bound to be infinite with high probability even at the vacuum.

## E.7. Attribution and scope

Coherent synthesis, Moyal/Weyl inversion, oscillator moments, trace-distance testing, compactness, Scheffe tests and the weighted modulation-space threshold are established tools [GH, DP, NP, HET]. The conclusions here are the explicit finite-state endpoint family, arbitrary-measurement upper-confidence impossibility, matching resource-functional continuity power and the complete possibility threshold. They do not prove the original coefficient-one inequality.


# F. Constructive finite-copy certification under a higher photon-number moment

This section proves an explicit positive counterpart to the mean-energy
impossibility theorem. Its measurement protocol uses finite Fock-basis
projective measurements; it is **not** a heterodyne-only protocol and no
efficient laboratory implementation or optimal sample complexity is claimed.

## F.1. Definitions and operational theorem

Let `a` be the annihilation operator, `N̂=a†a`, and
\[
 \mathcal C_{s,E}=
 \{\rho\ge0:\operatorname{Tr}\rho=1,
       \operatorname{Tr}[\rho(\widehat N+1)^s]\le E\},
 \qquad s>1,\quad E\ge1.
\]
The Wigner normalization is the physical `ℏ=1` normalization with vacuum
`W_0(x,p)=π^{−1}exp(−x²−p²)`. Write
`A(ρ)=∫|W_ρ|dxdp` and
`N_g(f)=∫|〈α|f〉|d²α/π` for an arbitrary, possibly unnormalized vector.

Define the explicit constants
\[
 m_s=\lceil s\rceil,
 \qquad J_s={2^{s-1}(1+m_s^s)\over s-1},
 \qquad K_s={3e\over1-2^{1-s}},
 \qquad L_s={K_s+\sqrt{J_sK_s}\over2}.                 \tag{F1}
\]

**Theorem F (finite-sample, finite-valued upper certificate).**
Fix `0<α<1` and `ε>0`. Choose
\[
 d=\max\left\{1,
       \left\lceil(6EL_s/\varepsilon)^{2/(s-1)}\right\rceil\right\},
\]
\[
 m=\max\left\{1,
       \left\lceil {9e^2d^2(d+1)^3\over\varepsilon^2}
                       \log{2d^2\over\alpha}\right\rceil\right\},
 \qquad n=d^2m.                                       \tag{F2}
\]
There is a specified protocol of `n` single-copy, bounded, finite-outcome
projective measurements and a finite-valued statistic `U` such that
\[
 \inf_{\rho\in\mathcal C_{s,E}}
 \Pr_\rho\{A(\rho)\le U\le A(\rho)+\varepsilon\}
       \ge1-\alpha.                                   \tag{F3}
\]
It applies to arbitrary countably infinite-rank states in the moment class.
The estimator does not renormalize or postselect the low-energy block.
The numerical integration used by the statistic is certified to a prescribed
absolute tolerance. The bound (F2) is deliberately conservative, not minimax.

## F.2. Two analytic estimates

### F.2.1 Fixed-window bilinear Wigner continuity

For any vectors with finite Gaussian coherent-amplitude norms,
\[
 \|W_{|f\rangle\langle h|}\|_1
       \le\tfrac12N_g(f)N_g(h).                         \tag{F4}
\]
Indeed, insert the coherent resolution of identity into the displaced-parity
trace formula, take absolute values, and change from midpoint/difference
coordinates to the two coherent centers. In one complex dimension the
Jacobian is `1/4`, whereas the parity prefactor is `2`, giving `1/2`.
This argument is valid for rank-one non-Hermitian operators as well as for
states. Finite right side justifies all interchanges by Tonelli. This is the
known nonsharp bilinear bound, used as a continuity estimate, not claimed as
a new sharp Wigner inequality.

### F.2.2 A full moment bound for the coherent-amplitude norm

For every vector `f` in the form domain of `(N̂+1)^s`,
\[
 N_g(f)^2\le J_s\langle f,(\widehat N+1)^sf\rangle.
                                                               \tag{F5}
\]
Let `t=|α|²` and `f=Σ_j c_j|j〉`. Weighted Cauchy–Schwarz gives
\[
 N_g(f)^2\le {1\over s-1}
   \int(1+|\alpha|^2)^s|\langle\alpha|f\rangle|^2
                                         {d^2\alpha\over\pi},
                                                               \tag{F6}
\]
since `∫(1+|α|²)^{−s}d²α/π=1/(s−1)`.
Angular orthogonality evaluates the last integral as
\[
 \sum_{j\ge0}|c_j|^2\,
       \mathbb E(1+T_j)^s,
       \qquad T_j\sim\mathrm{Gamma}(j+1,1).
\]
For `m_s=ceil(s)` Jensen's inequality for the concave function
`x↦x^{s/m_s}` and the elementary Gamma moments give
\[
 \mathbb E T_j^s\le(\mathbb E T_j^{m_s})^{s/m_s}
   \le(j+m_s)^s\le m_s^s(j+1)^s.
\]
Together with `(1+t)^s≤2^{s−1}(1+t^s)` this proves (F5).
For infinite expansions, the angular identity follows from Parseval followed
by Tonelli; equivalently one can first apply the bound to finite partial sums
and then use pointwise coherent-amplitude convergence and Fatou.

## F.3. A quantitative high-Fock tail bound

Let `P_d=Σ_{j=0}^{d−1}|j〉〈j|`, `Q_d=I−P_d`, where `d≥1` is an integer.
For every vector in the same form domain,
\[
 N_g(Q_df)^2\le K_sd^{1-s}
                    \langle Q_df,(\widehat N+1)^sQ_df\rangle.
                                                               \tag{F7}
\]

First, any vector supported on Fock levels `0,…,D` satisfies
\[
 N_g(v)^2\le e(D+2)\|v\|_2^2.                           \tag{F8}
\]
For `0<τ<1`, weighted Cauchy–Schwarz and angular orthogonality yield
\[
 N_g(v)^2\le{1\over\tau}
       \int e^{\tau|\alpha|^2}|\langle\alpha|v\rangle|^2d\mu(\alpha)
   ={1\over\tau}\sum_{j=0}^D|c_j|^2(1-\tau)^{-j-1}
   \le{(1-\tau)^{-D-1}\over\tau}\|v\|_2^2.
\]
Set `τ=1/(D+2)` and use `(1+1/(D+1))^{D+1}≤e` to obtain (F8).

Split `Q_df` into mutually orthogonal blocks `f_k` supported on
`2^kd≤j<2^{k+1}d`, for `k=0,1,…`. With
`E_k=〈f_k,(N̂+1)^s f_k〉`, (F8) gives
\[
 N_g(f_k)\le\sqrt{3e}\,(2^kd)^{(1-s)/2}\sqrt{E_k}.
\]
Cauchy–Schwarz in `k` and the geometric series therefore imply
\[
 \sum_{k\ge0}N_g(f_k)
 \le\sqrt{{3e\over1-2^{1-s}}d^{1-s}\sum_kE_k}.
\]
The right side is finite. Finite sums converge in Hilbert norm to `Q_df`,
and hence their coherent amplitudes converge pointwise. Fatou proves (F7)
and also gives convergence of the tail in `N_g`; no Hilbert-to-Wigner
continuity is presumed.

## F.4. Subnormalized density-operator truncation

For a state `ρ∈C_{s,E}`, put
\[
 \sigma_d=P_d\rho P_d.
\]
This is a positive **subnormalized** operator. We keep its actual trace;
it is not the conditional state after successful energy postselection.
Then
\[
 \|W_\rho-W_{\sigma_d}\|_1\le R_{s,E}(d),
\]
\[
 R_{s,E}(d)=\frac E2
     \left(K_sd^{1-s}+\sqrt{J_sK_s}\,d^{(1-s)/2}\right)
        \le EL_sd^{(1-s)/2}.                            \tag{F9}
\]

To prove this for arbitrary rank, choose a countable spectral decomposition
`ρ=Σ_l p_l|ψ_l〉〈ψ_l|`. Finite moment implies each positive-weight vector
lies in the required form domain. Write `l_l=P_dψ_l`, `h_l=Q_dψ_l`.
Bilinearity and (F4) show
\[
 \|W_{|\psi_l\rangle\langle\psi_l|}
      -W_{|l_l\rangle\langle l_l|}\|_1
       \le\tfrac12N_g(h_l)^2+N_g(l_l)N_g(h_l).
\]
Let
\[
 E_L=\sum_lp_l\langle l_l,(\widehat N+1)^sl_l\rangle,
 \quad E_H=\sum_lp_l\langle h_l,(\widehat N+1)^sh_l\rangle.
\]
They satisfy `E_L+E_H≤E` because the cutoff commutes with the number
operator. Equations (F5), (F7), and scalar Cauchy–Schwarz give
\[
 \sum_lp_lN_g(h_l)^2\le K_sd^{1-s}E_H,
\]
\[
 \sum_lp_lN_g(l_l)N_g(h_l)
   \le\sqrt{J_sK_s}\,d^{(1-s)/2}\sqrt{E_LE_H}
   \le\tfrac E2\sqrt{J_sK_s}\,d^{(1-s)/2}.
\]
The first term is at most `EK_sd^{1-s}/2`. These summable bounds justify
the `L¹` series and prove (F9). In particular `A(ρ)` is finite on the entire
moment class. If desired, identification of the summed Wigner function
with `W_ρ` can be tested against Schwartz symbols using the usual
Hilbert–Schmidt Wigner isometry.

## F.5. Stability inside the cutoff subspace

For any Hermitian operator `Δ=P_dΔP_d`, including an indefinite one,
\[
 \|W_\Delta\|_1\le {e(d+1)\over2}\|\Delta\|_1.        \tag{F10}
\]
Diagonalize `Δ=Σ_j λ_j|v_j〉〈v_j|` inside its finite-dimensional support.
For each unit `v_j`, (F8) with `D=d−1`, followed by (F4), gives
`A(v_j)≤e(d+1)/2`. Triangle inequality proves (F10).
The constant is a convenient elementary bound, not a sharp cutoff norm.

## F.6. The explicit measurements

Use separate groups of `m` independently prepared copies for each of the
following `d²` observables:

\[
 D_j=|j\rangle\langle j|\quad(0\le j< d),
\]
\[
 X_{jk}=|j\rangle\langle k|+|k\rangle\langle j|,
 \quad
 Y_{jk}=i|j\rangle\langle k|-i|k\rangle\langle j|
                    \quad(0\le j< k< d).                 \tag{F11}
\]
The sign of `Y` is intentional: its expectation is
`2 Im〈j|ρ|k〉`. The nonzero eigenvalues of `X,Y` are `±1`, with the
orthogonal complement assigned the outcome `0`; `D` has outcomes `0,1`.
Thus all outcomes lie in `[-1,1]`, and they measure the entries of
`σ_d=P_dρP_d` directly on the original state, without postselection.

Let the empirical means be `dhat_j`, `xhat_jk`, `yhat_jk`. Construct the
Hermitian matrix
\[
 (\widehat\sigma_d)_{jj}=\widehat d_j,
 \quad
 (\widehat\sigma_d)_{jk}
       =(\widehat x_{jk}+i\widehat y_{jk})/2
       \quad(j< k).                                     \tag{F12}
\]
It may be nonpositive and its trace may differ from 1. Neither property
invalidates the linear Wigner reconstruction or (F10), and no projection
onto the state set is needed.

Hoeffding's elementary bounded-variable inequality and a union bound give
simultaneously all `d²` mean errors at most
\[
 r=\sqrt{{2\over m}\log{2d^2\over\alpha}}              \tag{F13}
\]
with probability at least `1−α`, uniformly over all states. On this event
the squared diagonal entry error is at most `r²` and the squared absolute
off-diagonal entry error is at most `r²/2`. Consequently
\[
 \|\widehat\sigma_d-\sigma_d\|_F^2
         \le {d(d+1)\over2}r^2,
\]
\[
 \|\widehat\sigma_d-\sigma_d\|_1
         \le d\sqrt{{d+1\over2}}\,r.                   \tag{F14}
\]
Equations (F10), (F13), (F14) imply
\[
 \left|A(\widehat\sigma_d)-A(\sigma_d)\right|
       \le T_d(m,\alpha),
\]
\[
 T_d(m,\alpha)={e\over2}d(d+1)^{3/2}
                  \sqrt{{1\over m}\log{2d^2\over\alpha}}.
                                                               \tag{F15}
\]

## F.7. The statistic, integration, and sample bound

For any fixed tolerance `ζ>0`, compute a certified upper approximation
`Abar_d` satisfying
\[
 A(\widehat\sigma_d)\le\overline A_d
                 \le A(\widehat\sigma_d)+\zeta.        \tag{F16}
\]
This is a finite computation in principle: a finite Fock matrix has a
Wigner function equal to a real polynomial in `(x,p)` times
`π^{−1}exp(−x²−p²)`. Here all empirical means are rational, while the fixed
Fock normalization factors are algebraic. Gaussian-polynomial absolute
tails admit computable bounds outside a disk. On the disk, interval
arithmetic or a uniform continuity modulus for the absolute polynomial
gives convergent lower and upper quadrature sums. The modulus inequality
`||u|−|v||≤|u−v|` means zeros of the polynomial cause no termination
obstruction. No runtime estimate for this integration is asserted.

Set
\[
 U=\overline A_d+R_{s,E}(d)+T_d(m,\alpha).              \tag{F17}
\]
It is finite for every possible measurement outcome. On the event above,
\[
 A(\rho)\le U
       \le A(\rho)+2R_{s,E}(d)+2T_d(m,\alpha)+\zeta.    \tag{F18}
\]
With (F2) we have `R≤ε/6` and `T≤ε/6`. Choosing `ζ=ε/3` in (F16)
proves (F3).

For a fixed available copy budget `n`, one may instead choose any integer
`d` with `d²≤n`, set `m=floor(n/d²)`, and use (F17), discarding surplus
copies. For fixed `s,E,α` and a vanishing integration tolerance, the choice
\[
 d\asymp(n/\log n)^{1/(s+6)}
\]
gives the conservative uniform error order
\[
 O_{s,E,\alpha}\!
   \left((\log n/n)^{(s-1)/(2(s+6))}\right).             \tag{F19}
\]
This rate merely demonstrates uniform consistency; it is not claimed to be
optimal or practically favorable near the critical moment `s=1`.

## F.8. The exact comparison with the negative result

The mean-energy construction supplies states with arbitrarily large finite
`A`, uniformly bounded first moment and arbitrarily small trace distance
to vacuum. Thus no fixed finite-copy measurement, even a collective POVM,
can output a finite honest upper confidence bound at vacuum with positive
probability exceeding its allowed failure probability over that mean-energy
class. In contrast, Theorem F provides finite honest and accurate upper
certificates for every prescribed `s>1` moment bound.

For `0< s≤1`, any moment budget with positive headroom above the vacuum
value is covered by the negative construction, because
`(N̂+1)^s≤N̂+1`. The singleton budget `E=1`, which forces vacuum, is
excluded from a nontrivial impossibility claim. The substantive statement is
a critical moment threshold for uniform finite-sample certification, not
a claim that the underlying weighted modulation-space embedding is new.

## F.9. Measurement model and analytical inputs

All bounds above are analytic and quantified. No finite numerical experiment
is being used to prove an infinite-dimensional assertion. The quantum
measurement model is exact access to the finite spectral projectors in (F11),
not Gaussian-only hardware, heterodyne-only measurement, or a preparation
cost model. Known Hoeffding concentration, coherent-state reconstruction,
and weighted Hilbert-space estimates are standard inputs.



# References and closest comparisons for Part I

[G] C. N. Gagatsos, *Wigner negativity costs phase-space area: A conjectured refinement of the Lieb–Solovej inequality at Rényi order one half*, arXiv:2611.30969v1 (23 November 2026). https://arxiv.org/html/2611.30969v1 . The original conjecture, factor-two theorem, pure-to-mixed reduction and phase-retention suggestion are prior results or proposals. Sections A–C supply the smaller all-state bound, not a proof of the sharp conjecture.

[GH] K. Gröchenig and C. Heil, *Modulation spaces as symbol classes for pseudodifferential operators*, in *Wavelets and their Applications*, Allied Publishers (2003), pp. 151–169. Author text: https://heil.math.gatech.edu/papers/pdobound.pdf . Proposition 4.2 and the discussion on page 12 identify the harmonic-oscillator/Shubin scale with weighted modulation spaces and give the embedding into the Feichtinger algebra above the dimension threshold. The one-mode threshold underlying integrability is established analysis, not a new embedding theorem here.

[DP] N. Costa Dias and J. N. Prata, *On a Recent Conjecture by Z. Van Herstraeten and N. J. Cerf for the Quantum Wigner Entropy*, Annales Henri Poincaré 24 (2023), 2341–2362. https://doi.org/10.1007/s00023-023-01298-x . Section 5, equation (53), records pure-state Wigner integrability in terms of the Feichtinger algebra. Our anchored estimate and packet constructions are given explicitly for their quantitative uses; this integrability characterization is not claimed new.

[CN] E. Cordero and F. Nicola, *Sharp Integral Bounds for Wigner Distributions*, International Mathematics Research Notices 2018(6), 1779–1807. https://doi.org/10.1093/imrn/rnw250 . Author text: https://arxiv.org/pdf/1605.00481 . Its weighted cross-Wigner mapping estimates are important analytic predecessors. They are not represented as a theorem about the sharp scalar density-operator modulus and finite-copy upper certification proved here.

[CAR] E. A. Carlen, *Some integral identities and inequalities for entire functions and their application to the coherent state transform*, Journal of Functional Analysis 97 (1991), 231–249. https://doi.org/10.1016/0022-1236(91)90022-W . Exact Gaussian gradient identities for entire-function moduli are established background for Section B. The specific calculation needed here is included in full. The new application is to the nonlinear interference harmonics and the resulting Wigner–Husimi bound, not the general phenomenon of a state-independent Gaussian derivative integral.

[LUO] S. Luo, *Fisher Information Matrix of Husimi Distribution*, Journal of Statistical Physics 102 (2001), 1417–1428. https://doi.org/10.1023/A:1004856832310 . Its primary abstract records the constant weighted Fisher-information trace in the Fock–Bargmann setting. Together with [CAR], it limits any priority claim for the derivative identity in Section B. Subscription full texts of these two older papers were not recovered in the source comparison; no indispensable proof step is deferred to them.

[NP] F. A. Mele, A. A. Mele, L. Bittel, J. Eisert, V. Giovannetti, L. Lami, L. Leone and S. F. E. Oliviero, *Learning quantum states of continuous-variable systems*, Nature Physics 21 (2025), 2002–2008. https://doi.org/10.1038/s41567-025-03086-2 . The publisher version is available from the authors' institution at https://ricerca.sns.it/retrieve/99fd0e29-8e69-4b29-a5c7-312b980c8cac/s41567-025-03086-2.pdf . This work establishes continuous-variable state-tomography limits and constructions under energy constraints. Our target is the unknown state's whole Wigner absolute integral. In particular, trace-distance learnability under a mean-energy constraint does not imply uniform upper certifiability of this discontinuous functional. We do not claim a new optimal general tomography algorithm.

[HET] U. Chabaud, G. Roeland, M. Walschaers, F. Grosshans, V. Parigi, D. Markham and N. Treps, *Certification of Non-Gaussian States with Operational Measurements*, PRX Quantum 2, 020333 (2021). https://doi.org/10.1103/PRXQuantum.2.020333 . The publisher also lists an erratum, PRX Quantum 6, 010902 (2025). The comparison here uses only the established operational setting of double-homodyne non-Gaussian certification and finite witnesses, not an unqualified reproduction of a quantitative protocol from that paper. Lower certificates and selected observables differ from the uniform upper certificate for the total resource considered in Theorem IV.

[U] T. Upadhyaya, O. Hahn, U. Chabaud and N. Koukoulekidis, *Fundamental limits on photonic state preparation from phase-space majorization*, arXiv:2610.37755v1 (27 October 2026). https://arxiv.org/pdf/2610.37755 . Theorem 2 gives one-sided continuity for thermal-reference Wigner Rényi divergences under Gaussian tail margins; Lemma 9 concerns divergence of that different functional. Its thermal mixtures can have Wigner absolute integral identically one. Appendix C.1 already warns that finite energy does not generically control discarded phase-space mass. Our specific endpoint result proves fixed-budget vacuum-local unboundedness with finite coherent states, and its statistical consequences, rather than claiming first recognition of general tail insufficiency.

[FOS] O. Fawzi, A. Oufkir and R. Salzmann, *Optimal Fidelity Estimation from Binary Measurements for Discrete and Continuous Variable Systems*, PRX Quantum 7, 010309 (2026). https://doi.org/10.1103/qd1c-1fk9 . Author text: https://arxiv.org/pdf/2409.04189 . Theorem 5 in the published version (Theorem 4.4 in the preprint) concerns fidelity to a known pure target using displaced parity, with its complexity controlled by target Wigner absolute norm. The separated spike states in published Section IV A.2 (preprint Section 4.1.2) have growing norm without a fixed energy constraint. Neither their estimation target nor their state class is the fixed-budget unknown-resource problem studied here.

[FNT] R. L. Frank, F. Nicola and P. Tilli, *The generalized Wehrl entropy bound in quantitative form*, Journal of the European Mathematical Society, published online 8 July 2025. https://doi.org/10.4171/JEMS/1674 . Publisher record: https://ems.press/journals/jems/articles/14298930 . This gives quantitative stability of generalized Wehrl minimizers, including sharp norm and exponent and an explicit constant. The present work concerns a distinct Wigner resource that is unbounded even locally at a coherent state under only mean energy, and determines how higher moments restore optimal-exponent stability. It does not improve or replace the generalized Wehrl minimizer-stability theorem.

[LAF] L. Lafleche, *On Quantum Sobolev Inequalities*, Journal of Functional Analysis 286 (2024), 110400. https://doi.org/10.1016/j.jfa.2024.110400 . Author text: https://arxiv.org/pdf/2210.03013 . Quantum derivative and Schatten–Sobolev estimates provide related analytic background. A photon-number moment constraint and the scalar resource modulus used here are distinct from a general commutator-norm hypothesis.

The comparison is bounded by the primary material actually available. It does not certify absolute priority. Standard coherent synthesis, Moyal inversion, Fourier and oscillator identities, weighted interpolation, compactness, concentration and binary testing are credited as tools. The claimed contribution is the stated global improvement and the sharp quantitative resource-stability and upper-certification classification, with the limitations in the principal statements.




# Part II. Coherent constellations and Gaussian extent

The following part uses its own equation numbering and references.

# Additive geometry, phase dependence, and Gaussian extent of coherent constellations

## Abstract

For pure superpositions of finitely many coherent states whose centers are dilated apart, we identify the exact limiting Wigner absolute integral by grouping equal pair midpoints and integrating a real trigonometric polynomial on its frequency torus. The formula includes resonant frequencies, arbitrary coefficient phases, repeated midpoints, and midpoint coincidences with a coherent center. It yields a sharp universal asymptotic envelope, with equality precisely for constellations with distinct unordered pair sums on their active support. More substantially, the optimum over all coefficient phases is, within absolute constants, the square-root mass sum of the classical weighted pair-sum distribution. This identifies which geometries can support large negativity. An explicit finite-separation bound proves the sharp Wigner–Husimi conjecture on a class with no bound on the number of coherent components. A separate arithmetic-comb analysis establishes uniform Wigner absolute-norm laws and a matching two-parameter Gaussian-extent law for flat or linearly phased combs. Their countable and continuous optimized Gaussian extent has order the smaller of the tooth count and the spacing. In contrast, random coefficient phases give an all-Gaussian extent lower bound of order the tooth count divided by its logarithm squared, with high probability. At fixed spacing this produces an unbounded resource difference with the same coherent centers and the same relative input amplitudes before phase-dependent normalization. The supporting Gaussian-frame, atomic-space and bounded-variation tools are explicitly credited to prior analysis. None of these results proves the original inequality for all single-mode states.

## 1. Normalization, original target, and prior scope

For a unit one-mode state write
\[
 A(\psi)=\int_{\mathbb C}|\mathcal W_\psi(z)|\,d^2z,\qquad
 N(\psi)=\int_{\mathbb C}|\langle z|\psi\rangle|\,\frac{d^2z}{\pi},
 \qquad B(\psi)=N(\psi)^2/4.
\]
Here \(\mathcal W(z)=2W(\sqrt2\Re z,\sqrt2\Im z)\); the vacuum Wigner density is
\(g(z)=2\pi^{-1}e^{-2|z|^2}\). Thus these are exactly the original physical
\(A=\int|W|\,dx\,dp\) and \(B=(\int\sqrt Q\,dx\,dp)^2/(8\pi)\).
Gagatsos conjectures \(A(\rho)\le B(\rho)\) for every density operator,
with finite-value equality precisely at coherent states. A general factor-two
bound and pure-to-mixed reduction are already known. The full conjecture,
its all-state domain and its global equality question remain unchanged.

The results in this part concern global, highly non-Gaussian coherent
superpositions and the additive and Gaussian-atomic invariants defined
below. Every result used in its proofs is stated with its proof or an
explicit literature reference.

Fix distinct \(a_1,\dots,a_K\in\mathbb C\), nonzero \(c_j\in\mathbb C\), and
\(\sum_j|c_j|^2=1\). Zero coefficients are deleted from the active support.
For \(R>0\), set
\[
 |\Psi_R\rangle=\sum_{j=1}^K c_j|Ra_j\rangle,\quad
 Z_R=\|\Psi_R\|^2,\quad |\psi_R\rangle=Z_R^{-1/2}|\Psi_R\rangle,\quad
 L=\sum_j|c_j|,\quad S=L^2-1.
 \tag{1}
\]
Finite distinct coherent states are linearly independent, so \(Z_R>0\).
For completeness, their Bargmann transforms are nonzero constants times
\(e^{Ra_jz}\); evaluating the first \(K\) derivatives gives an invertible
Vandermonde system. With
\(\delta=\min_{i\ne j}|a_i-a_j|>0\),
\[
 |Z_R-1|\le S e^{-R^2\delta^2/2}.                     \tag{2}
\]
For \(K=1\) the state is coherent and \(A=B=1\); separation estimates below
concern \(K\ge2\).

## 2. Exact collision formula

Let
\[
 {\cal M}=\{(a_i+a_j)/2:1\le i\le j\le K\}.
\]
For each \(m\in{\cal M}\) let \(E_m=\{(i,j):i< j,\ a_i+a_j=2m\}\).
Let \(d_m=|c_k|^2\) if \(a_k=m\), and \(d_m=0\) otherwise. There is at most
one such \(k\). Put \(\Delta_{ij}=a_i-a_j\) and let \(T_m\) be the closure
in \(\mathbb T^{E_m}\) of
\[
 t\longmapsto \big(e^{2i\Im(\Delta_{ij}\bar t)}\big)_{(i,j)\in E_m},
 \qquad t\in\mathbb C.
\]
This is a compact connected subgroup, with Haar probability \(\mu_m\).
When \(E_m\) is empty the group is a point. Define
\[
 P_m(\zeta)=d_m+2\Re\sum_{(i,j)\in E_m}c_i\bar c_j\zeta_{ij},
 \qquad
 {\cal A}(a,c)=\sum_{m\in{\cal M}}\int_{T_m}|P_m|\,d\mu_m.
 \tag{3}
\]

**Theorem 1 (complete finite-constellation limit).** For every fixed
constellation and fixed coefficient moduli,
\[
 Z_R\longrightarrow1,\qquad B(\psi_R)\longrightarrow L^2,\qquad
 A(\psi_R)\longrightarrow{\cal A}(a,c).                \tag{4}
\]
The convergence is uniform over all coefficient phases. Consequently the
phases may depend arbitrarily on \(R\): in that case the conclusion is
\(A(\psi_R)-{\cal A}(a,c(R))\to0\), not a claim that either term has a
phase-independent limit.

The use of the frequency subgroup is essential. Frequencies with integer
relations cannot be replaced by independent uniform phases.

### 2.1 Gaussian packets and disjoint centers

The coherent kernel identity is
\[
 \mathcal W_{|\alpha\rangle\langle\beta|}(z)
 =g\big(z-(\alpha+\beta)/2\big)
   \exp\!\left(i\{2\Im[(\alpha-\beta)\bar z]
                   -\Im(\alpha\bar\beta)\}\right).       \tag{5}
\]
It follows either from displaced parity or from the Gaussian wavefunctions.
The integral is \(\langle\beta|\alpha\rangle\), fixing both the phase and
normalization. At \(z=Rm+u\), the phase in (5) becomes
\[
 2R\Im(\Delta_{ij}\bar u)+R^2\Im(\Delta_{ij}\bar m).
\]
The second term is a *common translation on \(T_m\)*:
the argument of \(P_m\) is the image of \(Ru+R^2m/2\).
Thus rapidly growing symplectic phases introduce no additional invariant.

For real packet functions \(f_m(z)=g(z-Rm)p_m(z)\), with
\(|p_m|\le b_m\), the Voronoi cells of the distinct packet centers give
\[
 0\le\sum_m\|f_m\|_1-\Big\|\sum_m f_m\Big\|_1
 \le 2\sum_m b_m e^{-R^2\delta_{\cal M}^2/2},             \tag{6}
\]
where \(\delta_{\cal M}\) is their minimum separation before dilation.
Indeed an exterior point of a cell is at least \(R\delta_{\cal M}/2\)
from that cell's center, and
\(\int_{|u|\ge r}g(u)\,d^2u=e^{-2r^2}\).
For (5), \(b_m=d_m+2\sum_{E_m}|c_ic_j|\) and \(\sum_m b_m=L^2\).
The estimate uses only the triangle inequality on each cell and is valid
even when packet signs and zeros depend on \(R\).

### 2.2 Gaussian averages converge to Haar measure uniformly in translation

For an integer vector \(n=(n_e)\), the character of \(T_m\) associated
with \(n\) is trivial exactly when
\(\Omega_n=\sum_e n_e\Delta_e=0\). Gaussian integration gives
\[
 \int_{\mathbb C}g(u)e^{2i\Im[\Omega_n\overline{(Ru+t)}]}\,d^2u
 =e^{2i\Im(\Omega_n\bar t)}e^{-R^2|\Omega_n|^2/2}.        \tag{7}
\]
The limit is therefore the Haar average for every trigonometric
polynomial, uniformly in \(t\). Uniform approximation by such polynomials
then proves the same statement for the continuous function \(|P_m|\).
This proves the Wigner part of (4), including the uniformity in phases:
the elementary polynomial approximation in the next paragraph is uniform
over all phases with the specified moduli.

Here is an effective version that requires no unspecified convergence
rate for irrational frequencies. For an integer \(q\ge1\), approximate
\(|x|\) on \([-b,b]\) by its degree-\(q\) Bernstein polynomial
\[
 Q_{q,b}(x)=b\sum_{\ell=0}^q|2\ell/q-1|\binom q\ell
       \left(\frac{1+x/b}{2}\right)^\ell
       \left(\frac{1-x/b}{2}\right)^{q-\ell}.
\]
The binomial variance and Cauchy--Schwarz give
\(\sup|Q_{q,b}(x)-|x||\le b/\sqrt q\).
After substituting \(P_m\), its Fourier coefficient absolute sum is at
most \(b_m2^q\): the coefficient absolute sum of each factor
\((1\pm P_m/b_m)/2\) is at most one. Let
\(\eta_q\) be the minimum of all nonzero
\(|\sum_e n_e\Delta_e|\) across all groups with \(\sum_e|n_e|\le q\).
This is positive when the collection is nonempty. Omit that term for
empty groups. Equations (6)--(7) yield
\[
 \left|\|\mathcal W_{\Psi_R}\|_1-{\cal A}(a,c)\right|
 \le 2L^2e^{-R^2\delta_{\cal M}^2/2}
      +\frac{2L^2}{\sqrt q}
      +L^2 2^q e^{-R^2\eta_q^2/2}.                       \tag{8}
\]
No uniform rate over all unconstrained geometries is asserted.

### 2.3 Husimi packets

Write
\(\langle z|\Psi_R\rangle=\sum_j c_j\langle z|Ra_j\rangle\).
Each absolute coherent amplitude integrates to two in \(d^2z/\pi\).
Partition the plane into Voronoi cells of the coherent centers.
On the \(j\)-th cell retain that term and bound all others by their
absolute values. Every term's mass outside its own cell is at most
\(2e^{-R^2\delta^2/8}\). Hence, with
\(\varepsilon=e^{-R^2\delta^2/8}\),
\[
 2L(1-2\varepsilon)\le N(\Psi_R)\le2L.                  \tag{9}
\]
If the left bound is negative it is replaced by zero. Equations (2) and
(9) give the Husimi part of (4). In particular, if
\(\varepsilon\le1/2\),
\[
 \frac{L^2(1-2\varepsilon)^2}{Z_R}
       \le B(\psi_R)\le\frac{L^2}{Z_R}.                 \tag{10}
\]
The estimate is uniform in the number of coherent components and their
phases.

## 3. A sharp extremal envelope and its complete equality classification

**Theorem 2 (sharp envelope).** With \(c=2/\pi\),
\[
 {\cal A}(a,c_1,\ldots,c_K)\le1+c(L^2-1).              \tag{11}
\]
Equality holds if and only if all unordered pair sums \(a_i+a_j\),
\(i\le j\), are distinct on the active support. Thus the equality
geometry is exactly the Sidon condition including repeated summands.
For every nontrivial active support,
\[
 L^2-{\cal A}(a,c)\ge(1-2/\pi)(L^2-1)>0.              \tag{12}
\]
Equality in (11) is an *asymptotic envelope equality*, not equality in
the original Wigner--Husimi inequality.

**Proof.** Each nonzero frequency character has the uniform circle
distribution under Haar measure. Thus
\[
 \int|2\Re(c_i\bar c_j\zeta_{ij})|\,d\mu_m
       =\frac4\pi|c_ic_j|.
\]
The triangle inequality and \(\sum_j|c_j|^2=1\) prove (11).
If all pair sums are distinct each group consists of a single diagonal
or a single off-diagonal pair, so equality holds.

Conversely, a diagonal and a cross pair in the same group force strict
triangle inequality on the positive-measure set where that cross term
is negative. Two distinct cross pairs in one group have frequencies
that cannot be equal up to sign: equal midpoint and equal unordered
difference determine the same unordered endpoints. The image of their
two characters is either the full two-torus or a circle
\((z^p,z^q)\) with relatively prime nonzero integers \(p,q\).
In the first case the cosine signs disagree on a set of positive Haar
measure. In the second case their signs could agree almost everywhere
only if their zero/sign-change sets coincided. The numbers of simple
sign changes are \(2|p|\) and \(2|q|\), so this would force
\(|p|=|q|=1\), and hence equality of the two frequencies up to sign,
which was excluded. There is therefore a positive-measure strict
triangle deficit in every collision group. Other terms cannot remove
the two-term triangle deficit, because
\(|x+y+z|\le|x+y|+|z|\). This proves the classification.
Equation (12) follows directly from (11). \(\square\)

The classification is uniform over all fixed phases, but the amount of
the extra deficit from a collision is not claimed to be uniform over
degenerating geometries or vanishing coefficients.

The two-component \(2/\pi\) negativity saturation is a known cat-state
result, including the Gaussian times absolute-cosine mechanism in
Kenfack--Życzkowski (2004). General pair-midpoint interference packets
are also established, including Toscano and collaborators and the
comb formulas of Shukla--Nimmrichter--Sanders (2021). The novelty
claimed here is not that packet identity or its two-component
constant, but the complete resonant absolute-norm law, its exact
collision equality classification and the consequences proved below.

### 3.1 Finite separation without a bound on \(K\)

The Fourier series
\[
 |\cos t|=\frac2\pi+\frac4\pi\sum_{\ell\ge1}
        \frac{(-1)^{\ell+1}\cos(2\ell t)}{4\ell^2-1}
\]
is absolutely convergent. The Gaussian average of each cross pair
therefore obeys
\[
 \int g(u)|\cos(2\Im[(\alpha_i-\alpha_j)\bar u]+\varphi)|\,d^2u
 \le\frac2\pi+\frac2\pi e^{-2|\alpha_i-\alpha_j|^2},       \tag{13}
\]
since \(\sum_{\ell\ge1}(4\ell^2-1)^{-1}=1/2\).
Combining the packet triangle bound with (10) gives a direct finite
inequality, without any distinct-midpoint assumption.

**Theorem 3 (global separated-state certificate).** Let a finite pure
coherent superposition have arbitrary complex coefficients with
\(\sum|c_j|^2=1\), \(L=\sum|c_j|>1\), and minimum actual center
separation \(d>0\). Put
\[
 \tau=1-L^{-2},\qquad
 \varepsilon=e^{-d^2/8},\qquad c=2/\pi.
\]
If \(\varepsilon\le1/2\), then
\[
 B(\psi)-A(\psi)
 \ge \left[(1-c)\tau-4\varepsilon-c\tau\varepsilon^{16}\right]
                    \frac{L^2}{Z}.                    \tag{14}
\]
In particular, for any \(\tau_0\in(0,1)\), every such state with
\(\tau\ge\tau_0\) and
\[
 d^2\ge8\log\frac{2(4+2/\pi)}{(1-2/\pi)\tau_0}           \tag{15}
\]
satisfies
\[
 B(\psi)-A(\psi)\ge\tfrac12(1-2/\pi)\tau_0 B(\psi)>0.     \tag{16}
\]
There is no upper bound on \(K\), no bound on mean photon number, no
restriction on phases, and no condition on midpoint collisions.

**Proof.** The unnormalized Wigner norm is at most
\(1+cS(1+e^{-2d^2})\). Subtract this from
\(L^2(1-2\varepsilon)^2\), discard the nonnegative
\(4L^2\varepsilon^2\), and divide by \(Z\) to get (14).
Since \(\varepsilon^{16}\le\varepsilon\), the loss is at most
\((4+c)\varepsilon\). Condition (15) makes it at most half the desired
margin, and \(B\le L^2/Z\) gives (16). \(\square\)

For equal moduli and \(K\ge2\), \(\tau\ge1/2\); the simple sufficient
condition \(d\ge6\) satisfies (15). This provides an unbounded-component
global pure-state class, rather than an infinitesimal neighborhood in
an exponential norm. It is not a certificate for all coefficient
vectors with \(\tau\) tending to zero at an arbitrary rate.

**Corollary 3A (arbitrary separated planar constellations).** For every
finite coherent superposition, with arbitrary complex-plane centers,
arbitrary phases and amplitudes normalized by \(\sum|c_j|^2=1\), put
\(M=(\sum|c_j|)^2\). If \(M\ge2\) and the minimum center separation is
at least eight, then
\[
                 B(\psi)-A(\psi)\ge M/10.               \tag{16a}
\]
Neither lattice structure nor an upper bound on the number of
components is assumed.

**Proof.** For a center \(\alpha_i\), place disjoint open disks of radius
\(d/2\) around the other centers. The centers in the shell
\(kd\le|\alpha_j-\alpha_i|<(k+1)d\) have their disks inside the disk of
radius \((k+3/2)d\). Their number is therefore at most
\((2k+3)^2\le25k^2\) for \(k\ge1\).
The absolute off-diagonal row sum of the coherent Gram matrix is at most
\[
 z_d\le25\sum_{k\ge1}k^2e^{-k^2d^2/2}
       \le\frac{25e^{-32}}{1-4e^{-96}}<\frac1{10000}
                  \quad(d\ge8).                       \tag{16b}
\]
We used \(k^2\le4^{k-1}\), \(k^2\ge1+3(k-1)\), and \(e>2\);
the final strict rational bound follows already with \(2^{-32}\)
and \(2^{-96}\). The Schur bound, or summing
\(2|c_i c_j|\le|c_i|^2+|c_j|^2\), gives \(|Z-1|\le z_d\).
In (14), \(\tau\ge1/2\), \(2/\pi<2/3\),
\(\varepsilon=e^{-d^2/8}<1/256\), and
\(\tau\varepsilon^{16}\le\varepsilon\). The bracket there is at least
\[
 \frac16-\frac1{64}-\frac1{384}=\frac{57}{384}.
\]
Thus the gap is at least
\((57/384)M/(1+1/10000)>M/10\). \(\square\)

The weaker but more general planar estimate is independent of the
arithmetic-comb proof, which improves the sufficient spacing to six.
Both statements have a strict gap; they do not classify equality for
states outside their respective separation hypotheses.

## 4. Pair-sum entropy controls phase-optimized negativity

Let \(p_i=|c_i|^2\), and define the probability distribution on pair
midpoints
\[
 r_m=\sum_{i,j:\ a_i+a_j=2m}p_i p_j
      =d_m^2+2\sum_{(i,j)\in E_m}p_i p_j,\qquad
 {\cal F}(a,p)=\sum_m\sqrt{r_m}.
 \tag{17}
\]
It is the image of two independent draws with law \(p\) under their
arithmetic mean, and \(\sum_m r_m=1\).
In information notation,
\({\cal F}=\exp(H_{1/2}(r)/2)\).

**Theorem 4 (phase-optimized geometry law).** For every fixed
constellation and positive weights,
\[
 \frac1{\sqrt3}{\cal F}(a,p)
 \le \sup_{\theta\in\mathbb T^K}
       {\cal A}\big(a,(\sqrt{p_j}e^{i\theta_j})_j\big)
 \le {\cal F}(a,p).                                    \tag{18}
\]
The same limits apply to \(\sup_\theta A(\psi_R)\) as \(R\to\infty\),
by the phase-uniform convergence in Theorem 1. These are universal
constant bounds, not an assertion that either constant is optimal.

**Proof of the upper bound.** Within one midpoint group the nonzero
frequencies are distinct up to sign. Orthogonality of distinct
characters gives
\(\int_{T_m}P_m^2\,d\mu_m=r_m\), hence
\(\int|P_m|\le\sqrt{r_m}\).
Summation proves the upper bound.

**Proof of the lower bound.** Give the coefficient phases independent
uniform distributions. At any fixed point of \(T_m\), the random
variable \(P_m\) has the law
\[
 X=d_m+2\sum_{e\in E_m}b_e\cos U_e,\qquad
 b_{ij}=\sqrt{p_i p_j},
\]
with independent uniform \(U_e\). This independence is special to a
midpoint group: its pairs form a matching, since the partner of
\(a_i\) is uniquely \(2m-a_i\). A possible diagonal vertex participates
in none of those cross pairs. Put \(V=\sum_e b_e^2\). Direct moments give
\[
 {\mathbb E}X^2=d_m^2+2V=r_m,\qquad
 {\mathbb E}X^4=d_m^4+12d_m^2V+12V^2-6\sum_e b_e^4
                  \le3r_m^2.
\]
Hölder interpolation
\(\|X\|_2\le\|X\|_1^{1/3}\|X\|_4^{2/3}\) now yields
\({\mathbb E}|X|\ge\sqrt{r_m/3}\).
Fubini and summation prove that the *mean* over coefficient phases is
at least \({\cal F}/\sqrt3\), and therefore some phase vector attains
that bound. \(\square\)

There is also a quantitative randomized existence statement.
Because \(0\le{\cal A}\le{\cal F}\), independent uniform phases obey
\[
 \Pr\{{\cal A}\ge{\cal F}/(2\sqrt3)\}
       \ge\frac{1/\sqrt3}{\,2-1/\sqrt3\,}.               \tag{19}
\]
No claim about the bit complexity of evaluating irrational torus
integrals or optimizing all phases is needed for this assertion.

The law is not determined by the ordinary collision probability
\(\sum r_m^2\) alone; it uses the full half-order entropy.
It separates a classical geometric invariant from the controllable
quantum phases. The lower bound remains valid despite integer
relations among the spatial frequencies.

## 5. Explicit collision examples and three regimes

For equal-modulus coefficients on a Sidon support of size \(K\),
\[
 B_R\to K,\qquad A_R\to1+\frac2\pi(K-1).                \tag{20}
\]
Distinct points on one circle with no antipodal pair are Sidon:
a nonzero chord midpoint determines its unordered endpoints on that
circle, while midpoint zero would require antipodes.
Odd regular polygons therefore realize (20).

For the four-point compass \(\{1,-1,i,-i\}\) with equal coefficients,
the four singleton cross-pair packets contribute \(4/\pi\);
the central packet is \(\frac12(\cos u+\cos v)\) with independent
uniform angles. Since
\({\mathbb E}|\cos u+\cos v|=8/\pi^2\),
\[
 A_R\longrightarrow 1+\frac4\pi+\frac4{\pi^2}.          \tag{21}
\]
The result is unchanged by arbitrary phases in this four-point example,
because the two central characters generate the full two-torus.
The midpoint interference itself is known from compass-state work;
(21) is an evaluation of the global absolute integral, not a claim to
have discovered the interference geometry.

For an arithmetic support \(a_j=j\), \(0\le j< K\), with \(p_j=1/K\),
the ordered pair multiplicities are
\(n_s=1,2,\ldots,K-1,K,K-1,\ldots,1\). Therefore
\[
 {\cal F}
 =\frac{2\sum_{n=1}^{K-1}\sqrt n+\sqrt K}{K}
 =\frac43\sqrt K+O(K^{-1/2}).                          \tag{22}
\]
The maximum over phases has order \(\sqrt K\), by Theorem 4.
A separate full proof in the comb section establishes that the minimum
over phases has order \(\log K\), and quadratic phases have the exact
leading constant \(8/\pi^2\).
Together with (20), this yields logarithmic, square-root, and linear
Wigner-negativity scales while the leading Husimi area is \(K\) in
all three cases. The comparison fixes the number of components and
their weights; finite-energy or fixed-radius optimization is not being
claimed.

## 6. Genuine Gaussian-extent separation

Use two separately specified pure Gaussian decomposition models.
In the discrete model define
\[
 \xi_G^{\rm disc}(f)=
 \inf\left\{\left(\sum_j|b_j|\right)^2:
       f=\sum_j b_j|g_j\rangle,\quad \sum_j|b_j|<\infty\right\},
                                                               \tag{23}
\]
where the index set is finite or countable and every atom is a
normalized pure Gaussian state. The series converges absolutely in
the Hilbert space. In the continuous model define
\(\xi_G^{\rm cont}(f)=\inf(\int|d\mu(g)|)^2\) over strongly measurable
Gaussian-atom maps and finite-variation complex measures with Bochner
integral \(f=\int|g\rangle\,d\mu(g)\).
These are the discrete and continuous models distinguished in
Hahn et al., equations (81)--(82). No equivalence between them, or
between a further completed atomic space and either model, is assumed.
Both quantities optimize over Gaussian decompositions; neither is
defined as the cost of a specified coherent expansion.

Consider the equal-modulus comb
\[
 f_{R,K}=Z^{-1/2}K^{-1/2}\sum_{j=0}^{K-1}e^{i\theta_j}|Rj\rangle.
\]
Let \(C_0=2^{1/4}\sqrt{2\pi}\).

**Theorem 5 (optimized extent in each model).** For every \(R>0,K\ge1\)
and every phase vector, independently for
\(\xi_G=\xi_G^{\rm disc}\) and for \(\xi_G=\xi_G^{\rm cont}\),
\[
 \frac{KZ}{(1+C_0\sqrt{K/R})^2}
       \le \xi_G(f_{R,K})\le \frac KZ.                 \tag{24}
\]
In particular, uniformly in phases, if \(K\to\infty\) and \(R/K\to\infty\),
\(\xi_G/K\to1\). For quadratic phases, the comb theorem then gives
\[
 B/K\to1,\qquad \xi_G/K\to1,\qquad A/\log K\to8/\pi^2.
 \tag{25}
\]
Thus the asymptotic separation is from the optimized extent itself.

**Proof.** For a normalized displaced squeezed Gaussian \(|g\rangle\),
the coherent-overlap modulus has the form
\[
 |\langle x|g\rangle|
 \le C\exp(-(x-\mu)^2/(2\sigma^2)),\qquad x\in\mathbb R,
 \quad C\le\min(1,2^{1/4}\sigma^{-1/2}).                 \tag{26}
\]
To check the bound, set \(t=\tanh r\).
The full exponent is the negative quadratic form
\(-|z-\beta|^2/2+(t/2)\Re(e^{-i\phi}(z-\beta)^2)\)
and the amplitude prefactor is \((1-t^2)^{1/4}\).
Completing the square along the real line leaves a nonpositive
constant and coefficient \(A=1-t\cos\phi=1/\sigma^2\).
Since \(t\ge|1-A|\),
\[
 (1-t^2)^{1/4}\le(2A-A^2)^{1/4}
                 \le \min(1,2^{1/4}A^{1/4}),
\]
which proves (26), including arbitrary squeezing angle and displacement.

For any unimodal Gaussian sampled at spacing \(R\), retaining its
largest term and comparing the remaining monotone sides with their
integrals gives
\[
 \sum_{j=0}^{K-1}e^{-(Rj-\mu)^2/(2\sigma^2)}
       \le\min\{K,\ 1+\sqrt{2\pi}\sigma/R\}.            \tag{27}
\]
If \(\sigma\le KR\), (26)--(27) are at most
\(1+C_0\sqrt{K/R}\). If \(\sigma>KR\), they are at most
\(2^{1/4}\sqrt{K/R}\). Consequently
\[
 \sup_{g\ {\rm Gaussian}}|\langle g|f_{R,K}\rangle|
       \le\frac{1+C_0\sqrt{K/R}}{\sqrt{KZ}}.             \tag{28}
\]
For any normalized \(f\) and any Gaussian atomic decomposition,
pairing that decomposition with \(f\) gives
\[
 1\le \big(\sup_g|\langle f|g\rangle|\big)
                             \int|d\mu(g)|.
\]
For an absolutely summable series the inequality follows by
continuity of the Hilbert pairing; for the continuous model it
follows by the defining property of the Bochner integral and total
variation domination. Equation (28) therefore proves the lower
bound in (24) for each model separately. The given finite coherent
expansion is admissible in both models and gives both upper bounds.
Finally \(Z\to1\) uniformly in \(K\) when \(R\to\infty\), by
the summable Gaussian-overlap bound in the comb section.
This proves (25). \(\square\)

The condition \(R/K\to\infty\) is substantive. For a long comb at fixed
spacing, a broad squeezed Gaussian can overlap many teeth; the given
coherent expansion cannot simply be assumed optimal. Section 7 determines
the order for linear phases in that different regime and contrasts it
with irregular phases.

Hahn et al. already use Gaussian extent for grid superpositions and
compare it with Wigner negativity in conversion bounds (Section 6.2,
equations (127)--(131)). That application framework and given-expansion
costs are not claimed new. The specific claim of Theorem 5 is the
uniform bound against *every* Gaussian atom and the resulting
optimized asymptotic, with its explicit \(R/K\) condition.

## 7. Length, spacing, and phase in optimized Gaussian extent

Let \(K\ge2\), \(R\ge6\), and let
\[
 f_{K,R,\phi}=(KZ)^{-1/2}\sum_{j=0}^{K-1}e^{i\phi_j}|Rj\rangle,
 \qquad z_R=2\sum_{n\ge1}e^{-R^2n^2/2}<10^{-4}.
\]
Here \(1-z_R\le Z\le1+z_R\), uniformly in every phase vector.
The countable and continuous Gaussian decomposition models remain those
defined in Section 6. A countable Gaussian series is admissible in the
continuous model by taking a countable atomic measure; this inclusion
does not identify the two optimized infima.

**Theorem 6 (the full flat-comb parameter order).** For
\(\phi_j=\beta j+\phi_0\), with arbitrary real \(\beta,\phi_0\), and
\(C_0=2^{1/4}\sqrt{2\pi}\),
\[
 \frac{KZ}{(1+C_0\sqrt{K/R})^2}
 \le \xi_{\mathcal G}^{\rm cont}(f)
 \le \xi_{\mathcal G}^{\rm disc}(f)
 \le \min\left\{\frac KZ,\frac{16\sqrt{10}}Z R\right\}.
 \tag{29}
\]
Consequently each extent is \(\Theta(\min\{K,R\})\), with constants
uniform in the two parameters and in the linear phase.

The proof in Appendix P uses the exact Bloch Fourier series for an infinite
Gaussian comb, multiplied by a finite interval, plus four summable lists
of truncated Gaussian endpoint tails. The interval and the tails have
actual countable Gaussian decompositions. Appendix B gives the quantitative
bound
\[
 \gamma(u)\le2\,5^{1/4}\sqrt{\|u\|_1\operatorname{TV}(u)}
\]
for their countable all-Gaussian atomic norm, with a heat-kernel proof that
converges in the atomic Banach space. Appendix D supplies the Gaussian-frame
estimate used in that proof. These analytic mechanisms have direct prior
antecedents: Feichtinger--Zimmermann's \(B_0\) already has countable
Gaussian and interval atoms, and the fractional \(BV\) interpolation
mechanism is also established [14,15]. They are supporting tools with
explicit constants, not separately claimed original function-space theory.

**Theorem 7 (irregular phases have large optimized extent).** Let the
\(\phi_j\) be independent and uniform on \([0,2\pi)\), and put
\[
 H_K=\sum_{j=1}^Kj^{-1},\qquad
 D_K=2\sqrt{\log(196K^{10})}+1.
\]
With probability at least \(1-K^{-2}\), simultaneously for every \(R\ge6\)
and for both Gaussian decomposition models,
\[
 \xi_{\mathcal G}(f_{K,R,\phi})
 \ge \frac{KZ}{D_K^2 H_K(1+z_R)}
 \ge \frac{K(1-z_R)}{D_K^2 H_K(1+z_R)}.
 \tag{30}
\]
Thus the lower bound has order \(K/(\log K)^2\), uniformly for \(R\ge6\).
Its proof covers every normalized pure Gaussian atom, including all
displacements, squeezing widths, squeezing angles and scalar phases.

The proof in Appendix Q first bounds random quadratic exponential sums
uniformly over all integer intervals and both continuous phase parameters.
A Gaussian overlap along real coherent centers has a unimodal modulus and
a quadratic phase. The interval bound extends to these weights by a
layer-cake identity and a Lorentz-to-\(\ell^2\) estimate. The coherent
Gram matrix gives the remaining uniform \(\ell^2\) bound. This avoids
assuming an optimizer, fixing a squeezing range, or testing only sampled
Gaussian parameters. Concentration, atomic duality and phase-sensitive
Gaussian overlaps themselves are prior tools.

**Corollary 8 (joint phase separation on the same comb).** For every
\(K\ge2\), there is one phase vector satisfying (30) and, simultaneously
for all \(R\ge6\),
\[
 A(f_{K,R,\phi})\ge
 \frac{(1-2\sigma_R)(1-\tau_R)}{1+z_R}
                 \frac{\sqrt K}{2\sqrt3},
 \quad
 \sigma_R=\sum_{n\ge1}e^{-R^2n^2/8},\quad
 \tau_R=2\sum_{n\ge1}e^{-2R^2n^2}.
 \tag{31}
\]
The universal upper bound is \(A=O(\sqrt K)\) on this equal-weight
arithmetic comb. At any fixed \(R\ge6\), the comparison as \(K\to\infty\) is

| Phase choice | Wigner absolute norm \(A\) | Husimi half-order quantity \(B\) | Optimized Gaussian extent in each model |
|---|---:|---:|---:|
| Flat or linear | \(\Theta(\log K)\) | \(\Theta(K)\) | \(\Theta(R)\) |
| A phase vector provided by Corollary 8 | \(\Theta(\sqrt K)\) | \(\Theta(K)\) | between \(cK/(\log K)^2\) and \(CK\) |

Every row uses exactly the same coherent centers and the same coefficient moduli before the overall normalization by its own square root of Z. Thus the relative input weights are identical; the normalized expansion coefficients are not asserted identical. All bounds retain the phase-dependent normalization Z.
The statement about simultaneous large \(A\) is an existence result;
it is not asserted with probability \(1-K^{-2}\). The latter probability
belongs to the extent bound alone. The proof intersects that event with
a positive-probability Wigner event derived from the already proved
matching fourth-moment inequality.

Qualitative phase dependence of Gaussian extent is established even for
the even/odd two-cat family [8]. The assertion here is the uniform growing-
tooth-count separation and the matching flat-comb parameter order, not
the first observation of any phase effect. Nor is a general assertion
that Gaussian extent and Wigner negativity differ counted as new.

### 7.1 A finite approximation consequence and its exact limits

For flat or linear phases let
\(U=\min\{K/Z,16\sqrt{10}R/Z\}\). For every \(0<\epsilon<1\), there exists
a normalized superposition of at most
\[
                  \left\lceil4U/\epsilon^2\right\rceil+1
 \tag{32}
\]
unit Gaussian vectors whose Hilbert distance from \(f\) is at most
\(\epsilon\). At fixed spacing this bound is independent of \(K\).

Here is the complete transfer, which is a standard sparsification tool
rather than a new sampling principle [8,13]. Given an exact countable
expansion \(f=\sum b_jG_j\) with \(L=\sum|b_j|\), sample
\(X=L(b_j/|b_j|)G_j\) with probability \(|b_j|/L\). Then
\(\mathbb E X=f\), \(\|X\|_2=L\), and the mean of \(m\) independent samples
satisfies
\[
 \mathbb E\left\|m^{-1}\sum_{\ell=1}^mX_\ell-f\right\|_2^2
                  =(L^2-1)/m\le L^2/m.
\]
There is a realization with no larger error. Normalizing a vector at
distance \(\delta<1\) from a unit vector changes the distance to at most
\(2\delta\), by the triangle inequality and
\(|\|u\|_2-1|\le\|u-f\|_2\). Choose \(m>4U/\epsilon^2\) as in (32), and
then choose an actual countable expansion with \(L^2< m\epsilon^2/4\);
this is possible by the definition of the infimum and (29).
The resulting normalized realization proves (32).

This is an existence bound for finite approximation and a sampling
construction conditional on its coefficient distribution. It does not
supply a polynomial-time coefficient-generation algorithm, a bit-
complexity bound, a measurement-sampling runtime, or a finite exact
Gaussian decomposition. Arbitrary Gaussian squeezing is free in this
atomic cost. The formally published quantum preparation bounds of
Brenner and collaborators [12] use an explicit elementary-operation
model and controlled accuracy and success probability. They cannot be
replaced by (32), and no improvement of those operation counts is asserted.

## 8. Original-problem boundary and inherited results

The new finite-separation certificates prove the original sharp
constant on an infinite global family containing arbitrary component
counts, arbitrary phases and Wigner negativity. They do not prove
the conjecture for arbitrary overlapping coherent sums, arbitrary
coefficient vectors at fixed separation, all finite Fock polynomials,
or all single-mode density operators. In particular, density of
coherent finite sums is not a proof of the all-state claim: it does
not preserve the separation and coefficient conditions.

The known convex/concave argument extends each proved pure-state
family to its finite or countable probability mixtures when \(B\) is
finite. For an ensemble satisfying a uniform relative gap
\(A(\psi)\le(1-\epsilon)B(\psi)\), linearity of Wigner, Tonelli and the
concavity inequality \(\sum p_jB_j\le B(\rho)\) give the same gap
\(A(\rho)\le(1-\epsilon)B(\rho)\).
This transfer is explicitly inherited from the established
pure-to-mixed mechanism, not an independent new theorem of that
mechanism. Full-domain equality rigidity remains unresolved.

The Fourier lower bound for arbitrary unimodular arithmetic
polynomials, Dirichlet-kernel asymptotics, Gaussian/coherent Wigner
kernels and Gaussian atomic duality are also prior tools. The new
claims are the exact resonant collision law, its equality
classification, the weighted pair-sum entropy characterization of
phase optimization, uniform finite separation control and their
combined global optical consequences, together with the matching flat-comb extent order and the growing-count phase separation. The source-access distinctions below apply to every prior-work comparison.

# Appendix B. A quantitative Gaussian atomic bound for bounded variation

## B.1. The atomic Banach space

Let \(\mathcal G\) be the set of unit pure single-mode Gaussian vectors,
including their arbitrary scalar phases. Let
\[
 T:\ell^1(\mathcal G)\longrightarrow L^2(\mathbb R),\qquad
 T(b)=\sum_{G\in\mathcal G}b_G G .
\]
Every \(\ell^1\) family has at most countable nonzero support, and the sum
converges absolutely in \(L^2\), since \(\|G\|_2=1\).
The map has norm at most one and a closed kernel. Consequently
\[
 \mathcal X_{\mathcal G}=\ell^1(\mathcal G)/\ker T
\]
is a Banach space that embeds injectively and continuously into \(L^2\).
Its norm, identified with the corresponding Hilbert-space vector, is
\[
 \gamma(f)=\inf\left\{\sum_n|b_n|:
                  f=\sum_n b_n G_n,\ (b_n)\in\ell^1\right\}.
 \tag{B1}
\]
In particular, \(\|f\|_2\le\gamma(f)\), and \(\gamma(G)=1\) for every
unit Gaussian. The infimum need not be attained. A finite bound on
\(\gamma(f)\) means that, for every positive \(\eta\), an exact countable
decomposition exists with coefficient sum at most \(\gamma(f)+\eta\).

Every unitary that maps \(\mathcal G\) onto itself is an isometry of this
atomic norm, by applying it termwise and then applying its inverse.
Translations, modulations, and positive unitary dilations have this
property. No closed-convex-hull relaxation is inserted into (B1).

The Gaussian frame theorem proved separately implies
\[
 \gamma(f)\le\sqrt5\,\mathcal N_{g_0}(f),\qquad
 g_0(u)=\pi^{-1/4}e^{-u^2/2},\qquad
 \mathcal N_{g_0}(f)
 =\int|\langle D(x,p)g_0,f\rangle|\,\frac{dx\,dp}{2\pi}.
 \tag{B2}
\]
Thus all Schwartz functions belong to \(\mathcal X_{\mathcal G}\).
Translations and dilations of a fixed Schwartz function are continuous
in the Schwartz topology on every compact set of parameters with
positive dilation. The STFT maps this topology continuously into
Schwartz functions on phase space, hence into \(L^1\). By (B2), these
parameter maps are also continuous in \(\mathcal X_{\mathcal G}\).
This proves the strong measurability needed for the Banach-space
integrals below; Hilbert-space convergence alone would not suffice.

## B.2. A quantitative bounded-variation inequality

For a complex-valued \(f\in L^1(\mathbb R)\), write
\(\operatorname{TV}(f)=|Df|(\mathbb R)\), where the distributional derivative
is a finite complex measure. Functions are understood up to equality
almost everywhere. Such an \(L^1\) bounded-variation function has a bounded
representative, tends to zero at both infinities, and therefore belongs
to \(L^2\). These statements follow directly from finite total variation
and integrability; in particular \(\|f\|_\infty\le\operatorname{TV}(f)\).

**Theorem B (Gaussian atomic bound for bounded variation).**
For every complex \(f\in BV(\mathbb R)\cap L^1(\mathbb R)\),
\[
 \boxed{\quad
 \gamma(f)\le 2\,5^{1/4}
        \sqrt{\|f\|_1\operatorname{TV}(f)},\qquad
 \xi_{\mathcal G}^{\rm disc}(f)
       \le4\sqrt5\,\|f\|_1\operatorname{TV}(f).
 \quad}                                                    \tag{B3}
\]
Here the second expression denotes the homogeneous squared atomic norm,
even if \(f\) is not a unit vector. For a normalized quantum state,
it is exactly the countable Gaussian extent.

### B.2.1 Gaussian and Gaussian-derivative costs

Use the heat kernel
\[
 H_t(u)=(4\pi t)^{-1/2}e^{-u^2/(4t)},\qquad t>0.
\]
Its norm is
\[
 \|H_t\|_2=(8\pi t)^{-1/4},\qquad
 \|H_t'\|_2=\tfrac12(8\pi)^{-1/4}t^{-3/4}.                 \tag{B4}
\]
The normalized kernel is a unit Gaussian, so
\(\gamma(H_t)=(8\pi t)^{-1/4}\).

Let \(h_1(u)=\sqrt2\,u\,g_0(u)\), a unit first Hermite vector.
A direct Gaussian integral gives
\[
 |\langle D(x,p)g_0,h_1\rangle|
 =\frac{\sqrt{x^2+p^2}}{\sqrt2}
       e^{-(x^2+p^2)/4},
 \qquad
 \mathcal N_{g_0}(h_1)=\sqrt{2\pi}.
\]
Equation (B2) therefore yields \(\gamma(h_1)\le\sqrt{10\pi}\).
The normalized vector \(H_t'/\|H_t'\|_2\) is, up to a sign, a unitary
dilation of \(h_1\). Atomic-norm invariance and (B4) give
\[
 \gamma(H_t')
 \le \frac{\sqrt{10\pi}}2(8\pi)^{-1/4}t^{-3/4}.             \tag{B5}
\]
This argument uses an actual countable Gaussian synthesis for a Schwartz
vector. It does not treat a derivative of a Gaussian as a Gaussian atom.

### B.2.2 The exact heat identity in the atomic space

Put \(P_t f=H_t*f\). For fixed \(T>0\), translation continuity and (B4)
make
\[
 P_Tf=\int_{\mathbb R}f(y)H_T(\,\cdot-y)\,dy
\]
a Bochner integral in \(\mathcal X_{\mathcal G}\), with
\[
 \gamma(P_Tf)\le(8\pi)^{-1/4}T^{-1/4}\|f\|_1.              \tag{B6}
\]
The product measure \(dt\,|Df|(dy)\), (B5), and local strong continuity
likewise show that
\[
 J_T=\int_0^T\int_{\mathbb R}
             H_t'(\,\cdot-y)\,Df(dy)\,dt
\]
is a Bochner integral in \(\mathcal X_{\mathcal G}\). In particular,
\[
 \gamma(J_T)
 \le 2\sqrt{10\pi}\,(8\pi)^{-1/4}
                    T^{1/4}\operatorname{TV}(f).          \tag{B7}
\]
A complex measure is integrated using its measurable unit-modulus polar
factor against its total variation. The bound in (B5) is integrable at
\(t=0\), which is the decisive convergence fact.

For \(0<\delta< T\), the distributional identities
\[
 \partial_t P_t f=H_t''*f=H_t'*Df
\]
hold as \(L^2\) identities. They follow either by testing against Schwartz
functions and integrating by parts against \(Df\), or by Fourier
multipliers. Integration in \(t\) gives
\[
 P_Tf-P_\delta f=\int_\delta^T H_t'*Df\,dt .
\]
As \(\delta\downarrow0\), \(P_\delta f\to f\) in \(L^2\), by the ordinary
heat approximate identity. The integral on the right converges in
\(\mathcal X_{\mathcal G}\) by (B7), and hence in \(L^2\).
Therefore the exact identity in the injected atomic space is
\[
                         f=P_Tf-J_T.                     \tag{B8}
\]
This both proves membership in the countable atomic space and gives
\[
 \gamma(f)\le(8\pi)^{-1/4}
 \left(\|f\|_1 T^{-1/4}
       +2\sqrt{10\pi}\operatorname{TV}(f)T^{1/4}\right).    \tag{B9}
\]

If \(f=0\), (B3) is immediate. Otherwise both \(L=\|f\|_1\) and
\(V=\operatorname{TV}(f)\) are positive: \(V=0\) would make \(f\) constant,
and the only integrable constant is zero. Set
\[
 T^{1/4}=\sqrt{\frac{L}{2\sqrt{10\pi}\,V}} .
\]
Minimizing the two terms in (B9), and using
\[
 \left[2(8\pi)^{-1/4}\sqrt{2\sqrt{10\pi}}\right]^2=4\sqrt5,
\]
proves (B3).

## B.3. Specific consequences and limitations

For an interval \(I\) of length \(\ell>0\),
\[
 \gamma({\bf1}_I)\le 2\,5^{1/4}\sqrt{2\ell}.                \tag{B10}
\]
The two jumps contribute \(\operatorname{TV}({\bf1}_I)=2\).
This is an exact countable Gaussian representation of an interval in
the Hilbert-space sense, within arbitrary slack in its atomic cost.
The resulting \(\ell^1\) series is not asserted to converge pointwise
at the interval endpoints.

For a one-sided truncated vacuum Gaussian
\(v_d(u)=g_0(u){\bf1}_{[d,\infty)}(u)\), \(d>0\),
\[
 \operatorname{TV}(v_d)=2g_0(d),\qquad
 \|v_d\|_1\le g_0(d)/d,
\]
so
\[
 \gamma(v_d)\le2\,5^{1/4}\sqrt{2/d}\,g_0(d).                \tag{B11}
\]
Reflection, translation, multiplication by a scalar phase, and modulation
preserve the relevant atomic bound. These endpoint tails are used to
obtain a bound uniform in the length of a finite coherent comb.

Heat-kernel smoothing, bounded variation, Gaussian frames, and
Banach-space atomic synthesis are established analytic tools; none is
claimed newly introduced here. The display gives a self-contained quantitative implementation for the specified countable
all-Gaussian norm. The underlying atomic and interpolation mechanisms have direct
antecedents in Feichtinger--Zimmermann and Brasco--Lindgren--Parini [14,15];
Gaussian/interval atomic equivalence and this embedding mechanism are not claimed new.
No global first-priority claim is inferred from this proof.

The construction establishes an atomic cost and exact convergence.
It is not a bit-complexity theorem, an efficient coefficient-generation
algorithm for arbitrary BV inputs, a finite exact Gaussian representation
of a discontinuous function, or a solution of the original all-state
Wigner--Husimi conjecture.

# Appendix C. Coherent combs: full uniform estimates and phase orders

## C.1. Conventions and family

Use complex phase-space coordinates `z=x+iy` in which the coherent state with amplitude `alpha` has Wigner density

\[
 w_\alpha(z)=\frac2\pi e^{-2|z-\alpha|^2},
 \qquad \int_{\mathbb C}w_\alpha(z)\,d^2z=1.
\]

Changing between these coordinates and the physical coordinates in the parent manuscript does not change the integrated Wigner absolute value. For a normalized pure state set

\[
 A(\psi)=\int|w_\psi(z)|\,d^2z,\quad
 N(\psi)=\int|\langle z|\psi\rangle|\,\frac{d^2z}{\pi},\quad
 B(\psi)=N(\psi)^2/4.
\]

Let `K>=1` be an integer, `R>0`, and `phi_0,...,phi_{K-1}` arbitrary real phases. Define

\[
 v_{K,R,\phi}=\frac1{\sqrt K}\sum_{j=0}^{K-1}e^{i\phi_j}|Rj\rangle,
 \quad Z_{K,R,\phi}=\|v_{K,R,\phi}\|^2,
 \quad \psi_{K,R,\phi}=v_{K,R,\phi}/\sqrt Z .                 \tag{C.1}
\]

The coherent amplitudes lie on a real arithmetic progression. No photon-number cutoff is imposed. Common displacement and phase-space rotation preserve `A` and `B`, so all results below also apply to any rigidly translated or rotated progression. Arbitrary squeezing is not asserted.

Finite distinct coherent states are linearly independent: in the Bargmann representation an alleged dependence is a finite linear relation among the functions `exp(Rj z)`, and differentiating at zero gives an invertible Vandermonde matrix. Thus `Z>0`. A more useful quantitative bound appears below.

## C.2. Collision polynomials

For `s=0,...,2K-2`, let

\[
 I_s=\{j:0\le j\le K-1,\ 0\le s-j\le K-1\},\qquad m_s=|I_s|.
\]

The sequence of group sizes is

\[
 (m_s)_{s=0}^{2K-2}=(1,2,\ldots,K-1,K,K-1,\ldots,2,1).
\]

Define the real trigonometric polynomial and its Haar absolute mean by

\[
 P_s(\theta)=\sum_{j\in I_s}
       e^{i(\phi_j-\phi_{s-j})}e^{i(2j-s)\theta},\quad
 L_s=\frac1{2\pi}\int_0^{2\pi}|P_s(\theta)|\,d\theta,
 \quad a_K(\phi)=\frac1K\sum_s L_s.                         \tag{C.2}
\]

Terms indexed by `j` and `s-j` are conjugates, so `P_s` is real. All its frequencies have the same parity, whence `|P_s|` is pi-periodic. The coefficients all have modulus one. Parseval gives `||P_s||_2^2=m_s`; in particular `L_s>0`.

### Lemma C.1: exact Wigner packet representation

With the convention above,

\[
 w_{\psi_{K,R,\phi}}(x+iy)
  =\frac1{KZ}\sum_{s=0}^{2K-2}
       \frac2\pi e^{-2(x-Rs/2)^2-2y^2}P_s(-2Ry).            \tag{C.3}
\]

**Proof.** The coherent outer product \(|a\rangle\langle b|\) has Wigner function

\[
 \frac2\pi\exp\left[-2|z|^2+2z\bar b+2\bar z a
                    -a\bar b-(|a|^2+|b|^2)/2\right].       \tag{C.4}
\]

For real `a=Ri,b=Rj`, completion of the square turns its real exponent into
`-2(x-R(i+j)/2)^2-2y^2`, and its phase into `2R(j-i)y`.
Expansion of (C.1) and grouping the ordered pairs by `s=i+j` proves (C.3).
Formula (C.4) is a standard coherent-state Wigner identity, not an originality claim. The arbitrary-length comb midpoint representation itself also has published antecedents; see the consolidated references. `□`

## C.3. Uniform finite-separation comparison

Introduce the three convergent Gaussian sums

\[
 \sigma_R=\sum_{d\ge1}e^{-R^2d^2/8},\qquad
 z_R=2\sum_{d\ge1}e^{-R^2d^2/2},\qquad
 \tau_R=2\sum_{k\ge1}e^{-2R^2k^2}.                         \tag{C.5}
\]

All three tend to zero as `R` tends to infinity. Bounds below are uniform in `K` and in all phases, including phases that depend on `K,R`.

### Theorem C.2: uniform multiplicative bounds

Whenever `2 sigma_R<1`, `z_R<1` and `tau_R<1`,

\[
 \frac{(1-2\sigma_R)(1-\tau_R)}{1+z_R}\,a_K(\phi)
 \le A(\psi_{K,R,\phi})
 \le\frac{1+\tau_R}{1-z_R}\,a_K(\phi),                   \tag{C.6}
\]

and

\[
 \frac{(1-2\sigma_R)^2}{1+z_R}
 \le \frac{B(\psi_{K,R,\phi})}{K}
 \le \frac1{1-z_R}.                                      \tag{C.7}
\]

**Proof, normalization.** Since \(\langle Ri|Rj\rangle=\exp[-R^2(i-j)^2/2]\),

\[
 |Z-1|\le\frac2K\sum_{d=1}^{K-1}(K-d)e^{-R^2d^2/2}\le z_R.\tag{C.8}
\]

**Proof, wrapped Gaussian averaging.** Let `Y` have density
`sqrt(2/pi) exp(-2y^2)`; hence `Var(Y)=1/4`. For every nonnegative, integrable, pi-periodic function `f`, put \(\langle f\rangle=(2\pi)^{-1}\int_0^{2\pi}f\).
The variable `-2RY` reduced modulo pi has density, relative to Haar measure,

\[
 1+2\sum_{k\ge1}e^{-2R^2k^2}\cos(2k\theta).
\]

This Fourier series converges absolutely and uniformly. Its deviation from one is at most `tau_R`, so

\[
 (1-\tau_R)\langle f\rangle
 \le\mathbb E f(-2RY)\le(1+\tau_R)\langle f\rangle.        \tag{C.9}
\]

There is no degree-dependent approximation in (C.9); this fact is essential when `K` grows. Applied to `f=|P_s|`, write the expectation as `l_s(R)`. Thus
`(1-tau_R)L_s <= l_s(R) <= (1+tau_R)L_s`.

**Proof, separation of signed Wigner packets.** Denote the unnormalized `s`-th packet in (C.3) by `F_s`. Its absolute integral is `l_s(R)`. For any finite complex numbers `b_s`,

\[
 0\le\sum_s|b_s|-\left|\sum_s b_s\right|
       \le2\sum_{s< t}\min(|b_s|,|b_t|).                   \tag{C.10}
\]

Indeed the left side is at most twice the sum of all magnitudes except a largest one, and pairing every other entry with that largest one proves the upper bound.

Use `min(u,v)<=sqrt(uv)`. The `x`-Gaussian factors satisfy

\[
 \int\sqrt{g_{Rs/2}(x)g_{Rt/2}(x)}\,dx
     =e^{-R^2(s-t)^2/8},\qquad
 g_c(x)=\sqrt{2/\pi}\,e^{-2(x-c)^2}.
\]

Cauchy--Schwarz in `Y` therefore gives

\[
 \int\min(|F_s|,|F_t|)\,d^2z
   \le e^{-R^2(s-t)^2/8}\sqrt{l_s(R)l_t(R)}.              \tag{C.11}
\]

For each integer shift `d>=1`, Cauchy--Schwarz again, extending the finite sequence by zero, gives
`sum_s sqrt(l_s l_{s+d}) <= sum_s l_s`. Integrating (C.10), grouping by `d`, and using (C.11) proves

\[
 (1-2\sigma_R)\sum_s l_s(R)
 \le\int\left|\sum_s F_s\right|\le\sum_s l_s(R).          \tag{C.12}
\]

Divide by `KZ`, use (C.8)--(C.9), and obtain (C.6).

**Proof, Husimi amplitude.** Each coherent amplitude has magnitude
`g_j(z)=exp[-|z-Rj|^2/2]` and integral `int g_j d^2z/pi=2`. Moreover

\[
 \int\sqrt{g_i(z)g_j(z)}\,\frac{d^2z}{\pi}
       =2e^{-R^2(i-j)^2/8}.                               \tag{C.13}
\]

Apply (C.10) to the coherent amplitudes, and then (C.13). The triangle loss is bounded by
`4 sum_{d=1}^{K-1}(K-d)exp[-R^2d^2/8] <= 4K sigma_R`.
Consequently

\[
 \frac{2\sqrt K}{\sqrt Z}(1-2\sigma_R)
      \le N(\psi_{K,R,\phi})\le\frac{2\sqrt K}{\sqrt Z}.
\]

Squaring and applying (C.8) proves (C.7). All manipulations are with finite sums and Gaussian integrable bounds, so no uncontrolled interchange is involved. `□`

### Corollary C.3: a nonasymptotic sharp-inequality certificate

For every `K>=2`, every choice of phases, and every `R>=6`,

\[
 \boxed{B(\psi_{K,R,\phi})-A(\psi_{K,R,\phi})\ge K/10.}  \tag{C.14}
\]

For `K=1` the state is coherent and `A=B=1`.

**Proof.** If `e_s` is one when `s` is even and zero otherwise, the matching decomposition of `P_s` consists of one constant `e_s` and `(m_s-e_s)/2` cosine terms, each with amplitude two. A nonzero integer frequency has uniform angular phase, so the triangle inequality yields

\[
 L_s\le e_s+\frac2\pi(m_s-e_s),\qquad
 a_K(\phi)\le1+\frac2\pi(K-1).                           \tag{C.15}
\]

Here `sum_s e_s=K` and `sum_s m_s=K^2` were used. For `K>=2`,
`a_K/K <= 1/2+1/pi < 5/6` using `pi>3`.

For `R>=6`, elementary exponential bounds give
`sigma_R<1/80` and `z_R,tau_R<1/10000`. One may use

\[
 \sum_{d\ge1}e^{-cR^2d^2}
    \le\frac{e^{-cR^2}}{1-e^{-3cR^2}},                   \tag{C.16}
\]

which follows from `d^2>=1+3(d-1)`. The rational exponential certificates in the accompanying script verify the stated constants without floating point assumptions.
Equations (C.6)--(C.7) now imply

\[
 \frac BK\ge\frac{(39/40)^2}{10001/10000}=\frac{38025}{40004},
 \qquad
 \frac AK<\frac{10001}{9999}\frac56=\frac{50005}{59994}.
\]

Their difference is
`140435915/1199999988 > 1/10`, which proves (C.14). The certificate is independent of the number of components and of their relative phases. `□`

This result covers an unbounded-energy, arbitrarily long, genuinely coherent family at a fixed finite spacing. It does not rely on a local neighborhood of any single coherent state. It is still a restricted family, not the all-state conjecture.

### Theorem C.3A: arbitrary finite lattice amplitudes

The uniform norm comparison has a stronger weighted version. Let `c_j` be any finitely supported complex sequence on the integers, normalized by `sum_j |c_j|^2=1`. Put

\[
 L=\sum_j|c_j|,\qquad M=L^2,\qquad
 v=\sum_j c_j|Rj\rangle,\quad Z=\|v\|^2,\quad\psi=v/\sqrt Z,
\]

and define

\[
 P_s^c(\theta)=\sum_{j\in\mathbb Z}c_j\overline{c_{s-j}}
                          e^{i(2j-s)\theta},\qquad
 a(c)=\sum_s\langle|P_s^c|\rangle.                       \tag{C.14a}
\]

Only finitely many terms occur. Assume explicitly, as in Theorem C.2,
\(2\sigma_R<1\), \(z_R<1\), and \(\tau_R<1\).
Under these separation conditions the factors in (C.6)--(C.7) give

\[
 \frac{(1-2\sigma_R)(1-\tau_R)}{1+z_R}\,a(c)
       \le A(\psi)\le\frac{1+\tau_R}{1-z_R}\,a(c),
 \qquad
 \frac{(1-2\sigma_R)^2}{1+z_R}\,M
       \le B(\psi)\le\frac{M}{1-z_R}.                   \tag{C.14b}
\]

In addition,

\[
 a(c)\le1+\frac2\pi(M-1).                                \tag{C.14c}
\]

Consequently, for **all** such finite coefficient sequences with `M>=2` and **all** `R>=6`,

\[
 \boxed{B(\psi)-A(\psi)\ge M/10.}                         \tag{C.14d}
\]

**Proof.** The Wigner packet proof is unchanged after replacing `P_s/K` with `P_s^c`; reality and pi-periodicity follow from the same conjugate pairing. For normalization, at each integer displacement `d`,
`sum_j |c_j c_{j+d}| <= sum_j|c_j|^2=1`; thus `|Z-1|<=z_R`.
For the Husimi triangle loss put `a_j=|c_j|`. The corresponding weighted bound is

\[
 4\sum_{d\ge1}e^{-R^2d^2/8}\sum_j\sqrt{a_j a_{j+d}}
     \le4\sigma_R\sum_j a_j=4\sigma_R L,
\]

again by Cauchy--Schwarz. Its upper amplitude integral is `2L`, which proves the second pair in (C.14b). Summing the constant diagonal coefficients and the absolute means of the paired cosines gives
`a(c)<=sum|c_j|^2+(4/pi)sum_{i< j}|c_i c_j|`, exactly (C.14c).
If `M>=2`, divide this bound by `M` to obtain
`a(c)/M <= 1/2+1/pi <5/6`. The rational argument in Corollary C.3 now applies word for word with `M` in place of `K`. `□`

Here `M` is the squared `ell1/ell2` ratio of the specified lattice amplitudes. It is not claimed to equal any optimized coherent or Gaussian atomic extent. The phase-extremal orders in Sections C.5--C.6 continue to concern equal amplitudes on a consecutive progression; (C.14b)--(C.14d) allow missing lattice sites and arbitrary magnitudes.

## C.4. Quadratic spectral phases: exact limiting formula

Suppose

\[
 \phi_j=a j^2+bj+c
\]

for arbitrary real `a,b,c`. For `i+j=s`,
`phi_i-phi_j=(i-j)(as+b)`. Hence

\[
 P_s(\theta)=D_{m_s}(\theta+as+b),\quad
 D_m(\theta)=\sum_{\ell=0}^{m-1}e^{i(2\ell-m+1)\theta}
            =\frac{\sin(m\theta)}{\sin\theta},             \tag{C.17}
\]

where the continuous values at integer multiples of pi are understood. Set

\[
 \mathcal L_m=\frac1{2\pi}\int_0^{2\pi}|D_m(\theta)|\,d\theta.
\]

Then exactly

\[
 a_K(\phi)=a_K^{\rm quad}
    =\frac{2\sum_{m=1}^{K-1}\mathcal L_m+\mathcal L_K}{K}. \tag{C.18}
\]

Thus for each fixed `K`, as `R` tends to infinity, `A` tends to (C.18) and `B` tends to `K`. Quadratic phases need not be fixed in this limit: the uniform bounds allow arbitrary `R` dependence of `a,b,c`.

### Lemma C.4: Dirichlet absolute means

\[
 \mathcal L_m=\frac4{\pi^2}\log m+O(1)\quad(m\ge1).       \tag{C.19}
\]

**Proof.** Reflection and pi-periodicity give

\[
 \mathcal L_m=\frac2\pi\int_0^{\pi/2}
                          \frac{|\sin(m\theta)|}{\sin\theta}\,d\theta.
\]

Replacing `1/sin(theta)` by `1/theta` incurs an error at most
`(2/pi)int_0^{pi/2}(1/sin(theta)-1/theta)dtheta=(2/pi)log(4/pi)`.
After `u=m theta`, the remaining integral is `(2/pi)int_0^{m pi/2}|sin u|/u du`.
The periodic function `|sin u|-2/pi` has zero mean and a bounded primitive. Integration by parts on `[1,T]` shows that its integral against `1/u` remains bounded uniformly in `T>=1`. The integral on `[0,1]` is bounded. This proves (C.19). This classical Fourier estimate is reproduced to make the scaling calculation self-contained, not claimed as a new harmonic-analysis theorem. `□`

### Theorem C.5: unrestricted joint large-comb limit

For **any** integer sequence `K_l -> infinity` and **any** real sequence `R_l -> infinity`, with arbitrary quadratic spectral phases at every index,

\[
 \frac{A(\psi_{K_l,R_l,\phi})}{\log K_l}\longrightarrow\frac8{\pi^2},
 \quad \frac{B(\psi_{K_l,R_l,\phi})}{K_l}\longrightarrow1,
 \quad \frac{K_l}{\log K_l}\frac{A}{B}\longrightarrow\frac8{\pi^2}.\tag{C.20}
\]

**Proof.** Equations (C.18)--(C.19) and `log((K-1)!)=K log K-K+O(log K)` give
`a_K^{quad}=(8/pi^2)log K+O(1)`. Every multiplicative factor in (C.6)--(C.7) tends to one solely with `R`, uniformly in `K` and in phases. Apply those bounds to the arbitrary two sequences. No ordering of the two limits and no condition such as `R^2 >> log K` is required. `□`

## C.5. The lowest phase order is logarithmic

We invoke the proved Littlewood exponential-sum theorem: there is an absolute `c_L>0` such that every sum of `m>=2` distinct integer frequencies with coefficient magnitudes at least one has normalized-circle `L1` norm at least `c_L log m`. A source actually checked for this statement is Konyagin's original paper, Theorem on p.207 of the English publication; McGehee--Pigno--Smith proved the assertion independently in *Annals of Mathematics*. The access qualifications for these two sources are stated in references [9]–[10].

Each `P_s` meets that theorem's hypotheses, regardless of the relations between phases in different groups. Therefore `L_s >= c_L log m_s` for `m_s>=2`. On the other hand every coefficient has magnitude one, so `L_s>=1` by Fourier coefficient extraction. Summation over the triangular multiplicities proves, with an absolute `c_0>0`,

\[
 a_K(\phi)\ge c_0\log K\qquad(K\ge2,\ \text{all phases}).\tag{C.21}
\]

For example, at least `K` of the `2K-1` group sizes are at least `K/2`; this gives (C.21) first for `K>=4`, and the bound `a_K>=1` handles the remaining finite cases after reducing `c_0`.

Quadratic phases achieve `a_K=O(log K)` by (C.18)--(C.19). It follows that

\[
 \boxed{\inf_{\phi\in\mathbb R^K}a_K(\phi)=\Theta(\log K).}\tag{C.22}
\]

This is an order statement, not an exact optimizer classification or an exact minimum constant. In particular, the coefficient `8/pi^2` in (C.20) is asserted for quadratic phases, **not** as the optimal coefficient among all phases.

For every fixed `R>=6`, (C.6) transfers (C.22) to the actual finite-spacing Wigner norm, with constants that may be bounded uniformly for `R>=6`. This is a finite-separation physical conclusion rather than merely an iterated limit.

## C.6. The highest phase order is square-root, with a precise phase-average constant

Parseval and Cauchy--Schwarz give `L_s<=sqrt(m_s)`. Concavity of the square-root function implies that the trapezoidal sum underestimates its integral:

\[
 \sum_{m=1}^{K-1}\sqrt m+\frac12\sqrt K
     \le\int_0^K\sqrt x\,dx=\frac23K^{3/2}.
\]

Thus, for all phases and all `K`,

\[
 a_K(\phi)\le\frac43\sqrt K.                             \tag{C.23}
\]

Now choose the `phi_j` independently and uniformly modulo `2pi`. For a fixed midpoint `s`, the unordered pairs `{j,s-j}` form a matching: no index is reused. The corresponding phase differences are therefore independent and uniform. A possible diagonal term contributes one deterministically. For every fixed `theta`, the distribution of `P_s(theta)` is

\[
 e_m+2\sum_{r=1}^{(m-e_m)/2}\cos U_r,\qquad
 e_m=\begin{cases}1&m\text{ odd},\\0&m\text{ even},\end{cases}\tag{C.24}
\]

where `m=m_s` and the `U_r` are independent uniform angles. Let `v_m` be the expected absolute value in (C.24). Fubini yields `E_phi L_s=v_{m_s}` exactly. The central limit theorem applies to the bounded independent cosine terms, whose mean is zero and variance is `1/2`. Division of (C.24) by `sqrt m` converges in distribution to a standard normal. Its second moment is exactly one, so its absolute value is uniformly integrable. Consequently

\[
 v_m/\sqrt m\longrightarrow\sqrt{2/\pi}.
\]

Summing the triangular multiplicities gives

\[
 \boxed{\lim_{K\to\infty}\frac{\mathbb E_\phi a_K(\phi)}{\sqrt K}
             =\frac43\sqrt{\frac2\pi}.}                  \tag{C.25}
\]

In particular some deterministic phase choice attains at least the average, and (C.23) proves

\[
 \boxed{\sup_\phi a_K(\phi)=\Theta(\sqrt K).}              \tag{C.26}
\]

No assertion of concentration or high probability is made. Correlations among different midpoint groups do not affect the expectation calculation; they would matter for such a stronger probabilistic assertion.

The uniform bounds (C.6) imply for any `R_K -> infinity`

\[
 \frac{\mathbb E_\phi A(\psi_{K,R_K,\phi})}{\sqrt K}
       \longrightarrow\frac43\sqrt{\frac2\pi}.            \tag{C.27}
\]

For every fixed `R>=6`, they transfer (C.26) to the actual Wigner norm at finite spacing. Meanwhile (C.7) says `B=Theta(K)` uniformly over all phases. Thus the same coherent locations and equal relative input amplitudes support a logarithmic smallest order and a square-root largest order of Wigner absolute mass, while the Husimi half-order quantity has linear order in both cases.

# Appendix D. Gaussian frame synthesis with a uniform constant

## D.1. Precise statement and conventions

On `L2(R)` use the inner product linear in its first argument,

\[
 \langle f,h\rangle=\int f(t)\overline{h(t)}\,dt,
 \qquad T_xf(t)=f(t-x),\quad M_\omega f(t)=e^{2\pi i\omega t}f(t),
 \quad\pi(x,\omega)=M_\omega T_x.
\]

Let

\[
 g(t)=2^{1/4}e^{-\pi t^2},\qquad\|g\|_2=1,
 \qquad V_gf(x,\omega)=\langle f,\pi(x,\omega)g\rangle,
 \qquad N_g(f)=\int_{\mathbb R^2}|V_gf(z)|\,dz.             \tag{D1}
\]

Let `xi_G^disc(f)` denote the square of the infimum of `sum_n|b_n|` over representations

\[
 f=\sum_{n\ge1}b_n G_n,\qquad
 \|G_n\|_2=1,\quad G_n\text{ a pure Gaussian vector},\quad
 (b_n)\in\ell^1,                                         \tag{D2}
\]

where the equality is in the Hilbert space. Such a series is automatically absolutely and unconditionally convergent in the Hilbert norm. Finite sums are included. The theorem concerns exactly this countable definition; it does not assert that a quantity restricted to *finite exact* decompositions is identical.

### Theorem D

For every `f in L2(R)` with `N_g(f)< infinity`, there is a representation (D2) using only the fixed Gaussian Gabor atoms

\[
 G_{m,n}=M_{n/2}T_{m/2}g,\qquad(m,n)\in\mathbb Z^2,
\]

whose coefficient absolute sum satisfies

\[
 \sum_{m,n}|b_{m,n}|\le\frac{804}{395}\,N_g(f).
\]

Consequently,

\[
 \boxed{\xi_G^{\rm disc}(f)\le5N_g(f)^2.}                 \tag{D3}
\]

For every physical Gaussian width `sigma>0`, with

\[
 g_\sigma(t)=(\pi\sigma^2)^{-1/4}e^{-t^2/(2\sigma^2)},
 \quad\mathcal N_{g_\sigma}(f)
  =\int |\langle f,D(x,p)g_\sigma\rangle|\,\frac{dx\,dp}{2\pi},
 \quad D(x,p)=e^{-ipx/2}M_{p/(2\pi)}T_x,
\]

the **same numerical constant** gives

\[
 \boxed{\xi_G^{\rm disc}(f)\le5\mathcal N_{g_\sigma}(f)^2.}\tag{D4}
\]

The right side may be infinite, in which case the claim is vacuous. The argument below is constructive at the level of an absolutely convergent Neumann series and a countable Gaussian frame expansion.

## D.2. Reconstruction, the Gaussian M1 norm, and sampling

### D.2.1 The identities used

Direct Gaussian integration gives

\[
 V_gg(x,\omega)
     =e^{-\pi(x^2+\omega^2)/2}e^{-\pi i x\omega},
 \qquad |V_gg(z)|=e^{-\pi|z|^2/2},\qquad N_g(g)=2.         \tag{D5}
\]

For unit `g`, the Moyal identity is

\[
 \int_{\mathbb R^2}V_gf(z)\overline{V_gh(z)}\,dz
      =\langle f,h\rangle.                                \tag{D6}
\]

For Schwartz functions, integrate first in frequency by Plancherel and then in `x`; the last integral is `int |g(t-x)|^2 dx=1`. Density extends (D6) to `L2`.
If `N_g(f)< infinity`, the vector-valued integral below is absolutely integrable in `L2`; testing it against any `h in L2` and using (D6) gives

\[
 f=\int_{\mathbb R^2}V_gf(z)\pi(z)g\,dz.                 \tag{D7}
\]

In particular, `||f||_2<=N_g(f)`. Pairing (D7) against `pi(w)g` yields the pointwise reproducing-kernel estimate

\[
 |V_gf(w)|\le\int_{\mathbb R^2}|V_gf(z)|
                                e^{-\pi|w-z|^2/2}\,dz.     \tag{D8}
\]

These are exact identities and a direct absolute-value bound; no frame discretization has been assumed.

### D.2.2 Completeness and a dense core

Define `M_g^1={f in L2:N_g(f)< infinity}` with norm `N_g`. This is a Banach space. Indeed an `N_g`-Cauchy sequence is `L2`-Cauchy by (D7), converging to some `f`. The STFT values converge pointwise by `L2` continuity, so Fatou applied to the differences proves convergence to `f` in `N_g` and finiteness of its norm.

Time-frequency covariance gives

\[
 N_g(\pi(u)f)=N_g(f)\quad(u\in\mathbb R^2).                \tag{D9}
\]

For Gaussian atoms, the map `u -> pi(u)g` is continuous in `M_g^1`: its explicit STFT is a translated Gaussian multiplied by a continuous phase, and dominated convergence on bounded sets of `u` proves the assertion. Each atom has `M_g^1` norm two by (D5).
Thus the integral in (D7) is also a Bochner integral in `M_g^1`, with the crude bound `2N_g(f)`. Approximate its integrable scalar coefficient on compact sets and use the just-proved continuity to approximate the integral by finite linear combinations of Gaussian atoms in the `M_g^1` norm. Therefore finite linear combinations of Gaussian atoms, which are Schwartz functions, form a dense core. This supplies the density step used below without invoking an unproved atomic-decomposition theorem.

### D.2.3 A quantitative sampling inequality

Let `a=1/2` and `Lambda=a Z^2`. Sum (D8) on the lattice and use Tonelli:

\[
 a^2\sum_{\lambda\in\Lambda}|V_gf(\lambda)|
  \le C_a N_g(f),\quad
 C_a=\sup_{z\in\mathbb R^2}
            a^2\sum_{\lambda\in\Lambda}e^{-\pi|z-\lambda|^2/2}.
                                                               \tag{D10}
\]

Ordinary Poisson summation for the Gaussian gives

\[
 \sum_{m\in\mathbb Z}e^{-\pi(am-y)^2/2}
  =\frac{\sqrt2}{a}\sum_{k\in\mathbb Z}
          e^{-2\pi k^2/a^2}e^{2\pi i k y/a}.
\]

All Fourier coefficients are positive. The maximum is consequently at `y=0`, and the two-dimensional product gives

\[
 C_a=2\left(\sum_{k\in\mathbb Z}e^{-8\pi k^2}\right)^2
       <\frac{201}{100}.                                 \tag{D11}
\]

For the numerical bound, `pi>3` and `e>2` imply
`q=exp(-8pi)<2^(-24)<1/10000`. Since `k^2>=k` for positive integers,
`sum_{k>=1}q^(k^2)<=q/(1-q)<1/9999`, and
`2(10001/9999)^2<201/100` by rational arithmetic.

## D.3. The normalized Gaussian frame operator

For Schwartz `f`, initially define

\[
 S f=a^2\sum_{m,n\in\mathbb Z}
       \langle f,M_{an}T_{am}g\rangle M_{an}T_{am}g,
       \qquad a=1/2.                                     \tag{D12}
\]

The STFT of two Schwartz functions is Schwartz. Therefore this series converges absolutely in every Schwartz seminorm for a fixed Schwartz input. We next derive, rather than assume, its complementary-lattice representation.

### D.3.1 Direct Poisson/Walnut calculation

Expand the coefficient in (D12) and sum the modulations using the distributional Poisson identity
`sum_n exp(2pi i a n u)=a^(-1)sum_l delta(u-l/a)`. The result is

\[
 Sf(t)=\sum_{l\in\mathbb Z}G_l(t)f(t-l/a),\qquad
 G_l(t)=a\sum_{m\in\mathbb Z}g(t-am)g(t-l/a-am).            \tag{D13}
\]

The Poisson identity is applied to Schwartz test functions; the other sum has Gaussian decay on every compact set. Thus the passage is valid in tempered distributions. The following absolutely convergent Fourier expansion gives an ordinary-function representative as well.

The function `G_l` is `a`-periodic. Its Fourier coefficient at frequency `n/a` is, by unfolding one period,

\[
 \frac1a\int_0^aG_l(t)e^{-2\pi i nt/a}\,dt
  =\int_{\mathbb R}g(u)g(u-l/a)e^{-2\pi i nu/a}\,du
  =V_gg(l/a,n/a).                                        \tag{D14}
\]

Inserting (D5) into (D14) proves

\[
 Sf=\sum_{l,n\in\mathbb Z}
       e^{-\pi(l^2+n^2)/(2a^2)}e^{-\pi i ln/a^2}
                       M_{n/a}T_{l/a}f.
\]

At `a=1/2`, the phase is `exp(-4pi i ln)=1`. Hence precisely

\[
 \boxed{S=\sum_{l,n\in\mathbb Z}e^{-2\pi(l^2+n^2)}
                         M_{2n}T_{2l}=I+E.}              \tag{D15}
\]

The factor `a^2` in (D12) is essential: it makes the coefficient of the identity in (D15) equal to one. There is no missing lattice-volume factor.

The identity (D15) is the Gaussian rectangular-lattice instance of the classical Janssen representation. It is reproduced here to fix all normalizations and convergence assumptions, not claimed as a new frame-theoretic result.

### D.3.2 Operator-norm convergence and inversion

The sum of the nonidentity coefficients is

\[
 \varepsilon=\sum_{(l,n)\ne(0,0)}e^{-2\pi(l^2+n^2)}
       =\left(1+2\sum_{n\ge1}e^{-2\pi n^2}\right)^2-1
       <\frac1{80}.                                     \tag{D16}
\]

For a fully elementary bound, `pi>3` and the positive Taylor series imply
`e^(2pi)>e^6>400`. With `q<1/400`,
`sum_{n>=1}q^(n^2)<=q/(1-q)<1/399`, so

\[
 \varepsilon<\left(\frac{401}{399}\right)^2-1
              =\frac{1600}{159201}<\frac1{80}.
\]

Each shift is an isometry on `L2` and on `M_g^1` by (D9). Therefore (D15) converges absolutely in the operator norm on both spaces, with `||E||<=epsilon`. The Neumann series gives a common inverse

\[
 S^{-1}=\sum_{r=0}^{\infty}(-E)^r,\qquad
 N_g(S^{-1}f)\le\frac1{1-\varepsilon}N_g(f)
                         \le\frac{80}{79}N_g(f).            \tag{D17}
\]

The two inverses agree on `M_g^1`, because its embedding in `L2` is continuous and each partial Neumann sum agrees there.

To identify the operator in (D15) with the actual Gaussian-atom series for every `h in M_g^1`, use (D10): the coefficients in (D12) are absolutely summable. Since all atoms have `M_g^1` norm two, the synthesis converges absolutely in `M_g^1` and depends continuously on `h` in that norm. The Janssen-series operator is also continuous in `M_g^1`. They agree on the dense Schwartz core from Section D.2.2 and therefore agree on every `h in M_g^1`.

This verifies the frame reconstruction on the exact function space in which it is needed. In particular it is not an inference from a merely weak or formal operator identity.

## D.4. The exact countable decomposition and its cost

Given `f in M_g^1`, put `h=S^{-1}f` and define the actual coefficients

\[
 b_{m,n}=a^2\langle h,M_{an}T_{am}g\rangle,\qquad a=1/2.
                                                               \tag{D18}
\]

Equations (D10)--(D11) and (D17) give

\[
 \sum_{m,n}|b_{m,n}|
    \le\frac{C_a}{1-\varepsilon}N_g(f)
    \le\frac{201}{100}\frac{80}{79}N_g(f)
    =\frac{804}{395}N_g(f).                               \tag{D19}
\]

The previous section proves the exact equality

\[
 f=Sh=\sum_{m,n}b_{m,n}M_{an}T_{am}g.                     \tag{D20}
\]

This series is countable, absolutely and unconditionally convergent in `L2`, and in fact in `M_g^1`. All synthesis atoms are normalized pure Gaussian vectors; no non-Gaussian dual window occurs among them. The inverse appears only in the analysis coefficients `h=S^{-1}f`, which is allowed in a Gaussian atomic decomposition.

Since

\[
 \left(\frac{804}{395}\right)^2=\frac{646416}{156025}<5,
\]

(D3) follows from the definition (D2).

The coefficient construction can be approximated with explicit errors. If
`h_J=sum_{r=0}^J(-E)^r f`, then

\[
 N_g(h-h_J)\le\frac{\varepsilon^{J+1}}{1-\varepsilon}N_g(f).
\]

The corresponding full-lattice coefficient sequences differ in `ell1` by at most `C_a` times this quantity. Their Gaussian syntheses differ by no more than that amount in `L2`. Further finite lattice truncation has Hilbert error bounded by the omitted coefficient absolute sum. These statements establish convergence; they do not assert a runtime bound for computing arbitrary input functions.

## D.5. Uniformity under squeezing and the physical normalization

Let

\[
 (U_s f)(t)=s^{-1/2}f(t/s),\qquad s>0.
\]

This unitary dilation satisfies

\[
 U_s^{-1}\pi(x,\omega)U_s=\pi(x/s,s\omega).
\]

The phase-space change `(x,omega)->(x/s,s omega)` has determinant one, so

\[
 N_{U_sg}(f)=N_g(U_s^{-1}f).                               \tag{D21}
\]

Apply (D20) to `U_s^{-1}f` and then apply `U_s`. The synthesis atoms become
`U_s M_{n/2}T_{m/2}g`, still normalized pure Gaussians, and the coefficient absolute sum is unchanged. Thus the constant in (D3) is independent of `s`.

For the physical window in Theorem D, `g_sigma=U_s g` with
`s=sqrt(2pi) sigma`. The physical frequency is `p=2pi omega`, and
`dx dp/(2pi)=dx d omega`. The Weyl phase `exp(-ipx/2)` has modulus one. Hence

\[
 \mathcal N_{g_\sigma}(f)=N_{g_\sigma}(f)=N_g(U_s^{-1}f).
\]

This proves (D4) with exactly the same constant five for every positive width, including widths tending to infinity with `K,R`.

# Appendix P. Matching length-and-spacing bounds for a finite comb

## P.1. Definitions, input, and exact conclusion

Let `gamma(f)=sqrt(xi_G^disc(f))` be the infimum of the coefficient absolute sum
over exact, finite or countable, absolutely summable decompositions of `f` into
normalized pure Gaussian vectors. Equality is in `L2(R)`. Let `xi_G^cont` use
the separately specified finite-total-variation Bochner decomposition model.
Every countable admissible decomposition is continuous-admissible by using a
countable atomic measure; consequently `xi_G^cont<=xi_G^disc`. This inclusion
does not assert equality of the two infima.

The analytic input used in this module is Theorem B, (B3), from
Appendix B:

> **BV embedding input.** For `u in L1(R) intersect BV(R)`,
> \[
>   \gamma(u)\le C_{\rm BV}\sqrt{\|u\|_1\,\operatorname{TV}(u)},
>   \qquad C_{\rm BV}=2\,5^{1/4}.                         \tag{P1}
> \]
> The norm and exact countable Gaussian interpretation, including jumps and
> complex-valued functions, are part of this input.

Only real, positive, truncated Gaussians and an interval indicator are passed
to (P1) below. Complex oscillation is handled by Gaussian-unitary invariance,
not by multiplying a large modulation frequency into a BV estimate.

Put
\[
 g_0(t)=\pi^{-1/4}e^{-t^2/2},\qquad h=\sqrt2R,\qquad
 F(t)=\sum_{j=0}^{K-1}e^{i\beta j}g_0(t-hj),\qquad
 f=\frac{F}{\sqrt{KZ}},\quad Z=\frac{\|F\|_2^2}{K}>0.       \tag{P2}
\]
Here `K>=2` is an integer, `R>=6`, and `beta` is any real number. This is the
coherent comb with amplitudes `Rj` and flat or linear phases.

### Theorem P

Let `C_0=2^(1/4)sqrt(2pi)`. For both decomposition models separately,
\[
 \boxed{
 \frac{KZ}{(1+C_0\sqrt{K/R})^2}
 \le \xi_G^{\rm cont}(f)\le\xi_G^{\rm disc}(f)
 \le \min\left\{\frac KZ,\frac{16\sqrt{10}}Z R\right\}.}  \tag{P3}
\]
The leftmost inequality is the previously established all-Gaussian overlap
witness, recalled in Section P.6. The new upper estimate is proved below.

In particular, with explicit universal constants
\[
 c=\frac{9999}{10000(1+C_0)^2},\qquad
 C=\frac{160000\sqrt{10}}{9999},
\]
we have, uniformly in `K>=2`, `R>=6`, and all linear phases,
\[
 \boxed{c\min(K,R)\le \xi_G^{\rm cont}(f)
                 \le \xi_G^{\rm disc}(f)\le C\min(K,R).}  \tag{P4}
\]
This determines the order in both parameters, not its optimal coefficient or
the equality of discrete and continuous extent. It does not claim (P4) for
arbitrary phase vectors.

## P.2. The infinite comb has an absolutely summable Fourier expansion

Define the Bloch-periodic Gaussian comb
\[
 P_{h,\beta}(t)=\sum_{j\in\mathbb Z}e^{i\beta j}g_0(t-hj).
\]
The series converges locally uniformly and satisfies
`P(t+h)=exp(i beta)P(t)`. The function `exp(-i beta t/h)P(t)` is periodic.
Unfolding one period gives its Fourier coefficients
\[
 a_n=\frac1h\int_\mathbb R g_0(u)e^{-i\omega_nu}\,du
     =\frac{\sqrt2\,\pi^{1/4}}h e^{-\omega_n^2/2},
 \qquad\omega_n=\frac{2\pi n+\beta}{h},\quad n\in\mathbb Z.
                                                                  \tag{P5}
\]
For example, in the unfolded integral the factor
`exp(i beta j)exp(-i omega_n hj)` is exactly one. Thus no additional
coefficient phase or frequency spacing is missing. Poisson summation gives
the absolutely and uniformly convergent expansion
\[
 P_{h,\beta}(t)=\sum_{n\in\mathbb Z}a_n e^{i\omega_nt},
 \qquad a_n>0.                                             \tag{P6}
\]
At `t=0`, positivity of the Fourier coefficients and the original comb
expansion give
\[
 \begin{split}
 S_{h,\beta}:=\sum_n a_n
 &=P_{h,\beta}(0)
 \le\sum_{j\in\mathbb Z}g_0(hj)\\
 &\le\pi^{-1/4}\left(1+\frac{\sqrt{2\pi}}h\right)
   =:S_h.                                                  \tag{P7}
 \end{split}
\]
The last inequality compares the positive decreasing Gaussian on each side
of zero with its integral. This bound is independent of `beta`.

## P.3. The interval part costs order the square root of its length

Let
\[
 I=[-h/2,h(K-1/2)],\qquad w=\mathbf1_I,\qquad |I|=hK.
\]
Then `||w||_1=hK` and `TV(w)=2`, including the two endpoint jumps. By (P1),
equivalently equation (B10) of the BV module,
\[
 \gamma(w)\le C_{\rm BV}\sqrt{2hK}.                         \tag{P8}
\]
Modulation `u(t)->exp(i omega t)u(t)` maps every normalized pure Gaussian
atom to another normalized pure Gaussian atom, with the same coefficient
sum. Hence it is an isometry of `gamma`. Equations (P6)--(P8) imply
\[
 \gamma(wP_{h,\beta})\le S_{h,\beta}\gamma(w)
                  \le C_{\rm BV}S_h\sqrt{2hK}.             \tag{P9}
\]

For clarity, no attainment of an atomic infimum is needed here. Choose a
countable decomposition `w=sum_m c_m G_m` with cost at most
`gamma(w)+epsilon`. The double series
\[
 \sum_{n,m}a_n c_m e^{i\omega_n t}G_m(t)
\]
has total coefficient sum at most `S_{h,beta}(gamma(w)+epsilon)`. It is
absolutely convergent in `L2`, because every synthesis atom has unit norm.
The Fourier expansion converges uniformly, so this sum equals `wP` in
`L2`. Letting `epsilon` decrease to zero proves (P9). It is an exact
countable Gaussian decomposition argument, not merely approximation by
finite sums or a continuous-to-discrete identification.

## P.4. Boundary corrections have uniformly bounded atomic cost

### P.4.1 One truncated Gaussian

For `0< d< b<=infinity`, define
`q_{d,b}(t)=g_0(t)1_[d,b](t)`. Endpoint values do not affect the `L2` vector.
The decrease of `g_0` on the positive half-line gives
\[
 \operatorname{TV}(q_{d,b})=2g_0(d),\qquad
 \|q_{d,b}\|_1\le\int_d^\infty g_0(t)\,dt
                    \le\frac{g_0(d)}d.                    \tag{P10}
\]
For finite `b`, the two jump contributions are `g_0(d)+g_0(b)` and the
interior variation is `g_0(d)-g_0(b)`. For `b=infinity`, the same formula
uses only the first jump and the decrease to zero. The tail inequality
follows from `g_0'(t)=-t g_0(t)` and `t>=d`.

By (P1), extending the one-sided estimate (B11) of the BV module to a
finite interval using the same exact variation computation,
\[
 \gamma(q_{d,b})\le C_{\rm BV}\sqrt{2/d}\,g_0(d).
\]
If `d>=1/2`, this is at most
\[
 T(d):=2C_{\rm BV}\pi^{-1/4}e^{-d^2/2}.                    \tag{P11}
\]
Translation, reflection, and multiplication by a constant phase preserve
the atomic norm, because all are Gaussian unitaries (up to a constant
phase). Thus (P11) applies to either tail orientation and any displaced
truncated Gaussian used next.

### P.4.2 Exact decomposition and endpoint counting

The exact difference between the finite comb and its interval model is
\[
 E:=F-wP_{h,\beta}
 =\sum_{j=0}^{K-1}e^{i\beta j}(1-w)g_0(\cdot-hj)
  -\sum_{j\notin\{0,\ldots,K-1\}}e^{i\beta j}w g_0(\cdot-hj).
                                                                  \tag{P12}
\]
Each term in the first sum splits into a left and a right half-line tail.
Their endpoint distances from their respective centers are, respectively,
`h(j+1/2)` and `h(K-j-1/2)`. Each of those lists is a permutation of
\[
 d_m=h(m+1/2),\qquad 0\le m\le K-1.
\]
For the left exterior centers `j=-m-1`, and separately for the right
exterior centers `j=K+m`, the portion inside `I` is a translated or
reflected interval truncation with near distance `d_m` and far distance
`d_m+hK`, for `m>=0`. These are two additional infinite lists. Therefore
\[
 \gamma(E)
 \le 2\sum_{m=0}^{K-1}T(d_m)+2\sum_{m\ge0}T(d_m)
 \le4\sum_{m\ge0}T(d_m).                                 \tag{P13}
\]
Since `h>=1`, all distances are at least `1/2`. Also
`(m+1/2)^2>=2m+1/4`, so (P11)--(P13) yield
\[
 \boxed{\gamma(E)
 \le 8C_{\rm BV}\pi^{-1/4}
             \frac{e^{-h^2/8}}{1-e^{-h^2}}.}               \tag{P14}
\]

Each tail has an exact countable Gaussian decomposition by (P1). Assigning
successively summable approximation errors to their coefficient costs,
and flattening the resulting countable double series, proves (P13) for
the exact residual. Its coefficient total is finite by (P14), hence the
series is absolutely convergent in `L2`. The right side of (P12) has the
same `L2` sum: on the finite interval its Gaussian series converges
uniformly, and outside it only the finite interior list occurs. This
justifies the passage from the pointwise identity to the atomic bound.

## P.5. Uniform upper bound and explicit constants

Combining `F=wP+E` with (P9), (P14), and (P2) proves the more informative
estimate
\[
 \gamma(f)\le\frac{C_{\rm BV}}{\sqrt Z}
 \left[S_h\sqrt{2h}
 +\frac{8\pi^{-1/4}e^{-h^2/8}}
             {(1-e^{-h^2})\sqrt K}\right].                \tag{P15}
\]
The estimate itself holds for `h>=1` and `K>=1` when (P1) holds.

For the requested `R>=6`, `K>=2`, we have `h>=8`. The elementary estimates
`3< pi<4`, `sqrt2<3/2`, `pi^(-1/4)<4/5`, and `sqrt(2pi)<3` give
\[
 S_h<\frac45\left(1+\frac38\right)=\frac{11}{10},\qquad
 S_h\sqrt{2h}<\frac{33}{20}\sqrt h.
\]
For the second term in brackets, `e>2`, `h^2/8>=8`, and `h^2>=64` imply
\[
 \frac{8\pi^{-1/4}e^{-h^2/8}}
             {(1-e^{-h^2})\sqrt K}<\frac1{16}
                              \le\frac1{32}\sqrt h.
\]
Since `33/20+1/32=269/160<2`,
\[
 \gamma(f)\le2C_{\rm BV}\sqrt{h/Z},\qquad
 \xi_G^{\rm disc}(f)\le4C_{\rm BV}^2\frac hZ
                              =16\sqrt{10}\frac RZ.       \tag{P16}
\]
The original finite coherent expansion gives the independent upper bound
`xi_G^disc<=K/Z`, proving the upper half of (P3). It also proves the same
upper bound for the continuous model without asserting an equivalence.

## P.6. Lower bound and the matching two-parameter order

The existing all-Gaussian overlap argument in Section 6, proves, for every normalized pure Gaussian `G`,
\[
 |\langle G,f\rangle|
 \le\frac{1+C_0\sqrt{K/R}}{\sqrt{KZ}},
 \qquad C_0=2^{1/4}\sqrt{2\pi}.                            \tag{P17}
\]
It optimizes over arbitrary squeezing, chirp, displacement and phase and
is valid for every coefficient phase vector. For either an absolutely
summable countable decomposition or a finite-variation Bochner
decomposition of `f`, pairing with `f` gives the lower half of (P3).
Thus the lower bound does not use the original coherent decomposition as
an assumed optimizer.

Coherent overlaps give
\[
 |Z-1|\le2\sum_{n\ge1}e^{-R^2n^2/2}<\frac1{10000}
                                           \quad(R\ge6). \tag{P18}
\]
For a rational certificate, `q=e^(-R^2/2)<2^(-18)` and
`sum_{n>=1}q^(n^2)<=q/(1-q)`, so the left side is less than
`2/262143<1/10000`.

If `K<=R`, the denominator in (P3) is at most `(1+C_0)^2`. If `K>=R`, it
is at most `(1+C_0)^2 K/R`. In either case,
\[
 \xi_G\ge\frac{1-1/10000}{(1+C_0)^2}\min(K,R).
\]
The two upper bounds in (P3), together with `Z>=1-1/10000`, give the
upper constant in (P4). This completes the proof using the separately
proved embedding (P1).

## P.7. Meaning, scope, and attribution

For a fixed spacing `R>=6`, increasing the number of flat or linearly
phased teeth leaves the optimized Gaussian extent bounded in `K`, with
its order set by `R`. For `R>=K`, both models instead have order `K`.
The previous sparse result `xi_G/K->1` under `R/K->infinity` is compatible
with this uniform phase diagram and is sharper in its limiting constant.

The independently derived arithmetic-comb Wigner law has logarithmic
growth for flat/linear phases; the Husimi quantity is of order `K` at
these spacings. Combining these proved family statements produces
different length and spacing dependencies for the three quantities. It
does not prove the all-state Wigner--Husimi conjecture, establish a
general ordering between Wigner negativity and all-Gaussian extent, or
claim that such orderings had never been considered before.

Poisson summation, Fourier-series bounds, Gaussian tail integration,
atomic norm subadditivity, and the existing overlap witness are prior
tools or separately attributed inputs. Prior coherent-comb Wigner
formulas are discussed in the references to Part II;
Hahn et al.'s Gaussian-extent framework and grid examples are also prior
work. The matching optimized extent order `Theta(min(K,R))` is proved for the stated finite combs. Finite
Gaussian sparsification and quantum preparation algorithms have their
own existing literature and are not claimed as new here.

No coefficient-generation algorithm or runtime bound is inferred from the
atomic-cost proof, and no statement about finite exact representations is
substituted for the specified countable model.

# Appendix Q. Random phases and all-Gaussian fidelity

## Q.1. Family and statements

Let `K>=2` be an integer and let `epsilon_0,...,epsilon_(K-1)` be independent
uniform random variables on the complex unit circle. Such variables are called
Steinhaus variables. For `R>=6`, set
\[
 v_{K,R,\epsilon}=\frac1{\sqrt K}\sum_{j=0}^{K-1}\epsilon_j|Rj\rangle,
 \quad Z=\|v_{K,R,\epsilon}\|_2^2,
 \quad \psi_{K,R,\epsilon}=v_{K,R,\epsilon}/\sqrt Z.       \tag{R1}
\]
The unnormalized vectors v have exactly the same coefficient moduli and coherent centers as the flat comb. Each physical state is then separately normalized by its own square root of Z; the normalized coefficients need not have the same common modulus. All pure Gaussian atoms, including arbitrary displacements, squeezing
angles, squeezing magnitudes and scalar phases, are allowed in each extent.

Use the exact countable `ell1` definition `xi_G^disc` and the finite-variation
Bochner definition `xi_G^cont` specified in Section 6. Their Gaussian atomic overlap lower bound will be used separately;
no equivalence between those definitions is needed.

Put
\[
 H_K=\sum_{r=1}^K\frac1r,\qquad
 D_K=2\sqrt{\log(196K^{10})}+1,\qquad
 z_R=2\sum_{n\ge1}e^{-R^2n^2/2}.                          \tag{R2}
\]
Logarithms are natural.

### Theorem R1: high-probability optimized extent lower bound

There is an event `E_K` depending only on the coefficient phases, with
\[
 \mathbb P(E_K)\ge1-K^{-2},                               \tag{R3}
\]
such that for every realization in `E_K`, **simultaneously for all `R>=6`**,
\[
 \sup_{G\text{ unit pure Gaussian}}|\langle G,\psi\rangle|^2
 \le \frac{D_K^2H_K(1+z_R)}{KZ},                         \tag{R4}
\]
and consequently, for either extent separately,
\[
 \boxed{\quad
 \frac{KZ}{D_K^2H_K(1+z_R)}\le\xi_G(\psi)\le\frac KZ.
 \quad}                                                  \tag{R5}
\]
In particular, uniformly for `R>=6`,
\[
 \boxed{\xi_G(\psi)
 \ge\frac{9999}{294\cdot10001}\,
                 \frac K{(\log K)^2}\quad\text{on }E_K.} \tag{R6}
\]
No assertion that the logarithmic square is optimal is made.

### Theorem R2: simultaneous large Wigner norm and Gaussian extent

For every `K>=2`, there exist phase realizations satisfying (R5)--(R6) and,
simultaneously for every `R>=6`,
\[
 \frac{C_-(R)}{2\sqrt3}\sqrt K
 \le A(\psi)\le\frac43 C_+(R)\sqrt K,                     \tag{R7}
\]
where
\[
 \begin{split}
 \sigma_R&=\sum_{n\ge1}e^{-R^2n^2/8},\qquad
 \tau_R=2\sum_{n\ge1}e^{-2R^2n^2},\\
 C_-(R)&=\frac{(1-2\sigma_R)(1-\tau_R)}{1+z_R},\qquad
 C_+(R)=\frac{1+\tau_R}{1-z_R}.                            \tag{R8}
 \end{split}
\]
Both factors are positive and bounded above and below by absolute positive
constants in this spacing range. The same states have `B(psi)=Theta(K)`.

The phase realizations in Theorem R2 have probability at least
\[
 p_0-K^{-2}>0,\qquad p_0=\frac3{8\sqrt3-3}>\frac14.      \tag{R9}
\]
The Wigner lower bound is thus an existence and positive-probability claim;
it is **not** claimed to hold with probability tending to one.

## Q.2. Uniform interval bounds for all quadratic phases

Let `I` range over the nonempty integer intervals contained in
`{0,...,K-1}`. For `theta=(theta_1,theta_2) in T^2`, define
\[
 S_I(\theta)=\sum_{j\in I}\epsilon_j
                      e^{i(\theta_1j+\theta_2j^2)}.       \tag{R10}
\]

### Q.2.1 A self-contained complex Hoeffding bound

If a real mean-zero random variable `X` satisfies `-1<=X<=1`, convexity of
the exponential on that interval gives
\[
 \mathbb E e^{\lambda X}\le\cosh\lambda
                         \le e^{\lambda^2/2}.
\]
For the last inequality, use `tanh lambda<=lambda` for nonnegative `lambda`
and integrate the derivatives of `log cosh lambda` and `lambda^2/2`;
symmetry handles negative `lambda`. For independent such variables, Markov's
inequality and optimization at `lambda=u/m` show
\[
 \mathbb P\left(\left|\sum_{j=1}^m X_j\right|\ge u\right)
                        \le2e^{-u^2/(2m)}.
\]
The real and imaginary parts of the summands in (R10) separately have these
properties. If a complex number has modulus at least `t sqrt(m)`, one of its
two components has modulus at least `t sqrt(m/2)`. A union bound therefore
gives, for a fixed interval and fixed phase parameters,
\[
 \mathbb P\{|S_I(\theta)|\ge t\sqrt{|I|}\}
                              \le4e^{-t^2/4}.              \tag{R11}
\]
This is the usual bounded-variable concentration argument, reproduced to make
the constants and the complex-valued version explicit.

### Q.2.2 A finite grid controls the entire phase torus

Set
\[
 G_K=\lceil2\pi K^3\rceil\le7K^3
\]
and use the `G_K` equally spaced angles in each coordinate. The number of
interval/grid-point pairs is at most `49 K^8`, because the number of intervals
is `K(K+1)/2<=K^2`. Put
\[
 t_K=2\sqrt{\log(196K^{10})}.
\]
Equation (R11) and the union bound imply that, with failure probability at
most
\[
 49K^8\cdot4e^{-t_K^2/4}=K^{-2},                          \tag{R12}
\]
all those finite comparisons satisfy `|S_I|<=t_K sqrt(|I|)`.

For any point of the phase torus, choose a nearest grid point, so each circular
coordinate difference is at most `pi/G_K`. The elementary bound
`|exp(iu)-exp(iv)|<=|u-v|`, or differentiation of the finite sum, gives
\[
 \begin{split}
 |S_I(\theta)-S_I(\theta^{\rm grid})|
 &\le |I|(K+K^2)\frac\pi{G_K}\\
 &\le\frac{|I|(K+1)}{2K^2}\le1.
 \end{split}                                              \tag{R13}
\]
One can replace `K,K^2` by `K-1,(K-1)^2`; the displayed looser bound suffices.
Since `sqrt(|I|)>=1`, the event on which the grid bounds hold satisfies
\[
 \boxed{|S_I(\theta)|\le D_K\sqrt{|I|}
   \quad\text{for every interval }I\text{ and every }
         \theta\in\mathbb T^2.}                          \tag{R14}
\]
Call that event `E_K`. It depends on `K` and the phase variables only, so it is
independent of the subsequently chosen spacing and Gaussian parameters. This
proves (R3) and the required continuous-parameter uniformity without a union
bound over an uncountable set.

## Q.3. Positive unimodal weights: layer-cake and a harmonic-number loss

Let `w_0,...,w_(K-1)>=0` be unimodal in the sense that each nonempty strict
superlevel set `{j:w_j>s}` is an integer interval. On `E_K`, (R14) and the
finite layer-cake identity give
\[
 \begin{split}
 \left|\sum_j w_j\epsilon_j e^{i(\theta_1j+\theta_2j^2)}\right|
 &\le D_K\int_0^\infty\sqrt{\#\{j:w_j>s\}}\,ds.          \tag{R15}
 \end{split}
\]
Let `w_(1)>=...>=w_(K)>=0` now denote the decreasing rearrangement and put
`w_(K+1)=0`. Exact summation by parts gives
\[
 \int_0^\infty\sqrt{\#\{j:w_j>s\}}\,ds
 =\sum_{r=1}^K\sqrt r\,(w_{(r)}-w_{(r+1)})
 =\sum_{r=1}^K w_{(r)}(\sqrt r-\sqrt{r-1}).              \tag{R16}
\]
Cauchy--Schwarz, together with
`(sqrt r-sqrt(r-1))^2=1/(sqrt r+sqrt(r-1))^2<=1/r`, yields
\[
 \boxed{
 \left|\sum_j w_j\epsilon_j e^{i(\theta_1j+\theta_2j^2)}\right|
   \le D_K\sqrt{H_K}\left(\sum_j w_j^2\right)^{1/2}.}     \tag{R17}
\]
The bound is simultaneous in every such weight sequence and phase pair. Its
harmonic-number factor is a bound furnished by this argument; it is not
asserted necessary for Gaussian weight profiles.

## Q.4. Every pure Gaussian produces one of these weighted chirps

### Q.4.1 The exact form along real coherent amplitudes

In the Bargmann representation, a normalized pure Gaussian has coherent
amplitude of the form
\[
 \langle z|G\rangle=C
    \exp\left(-\frac{|z|^2}{2}+\frac q2\bar z^2+\ell\bar z\right),
       \qquad |q|<1,                                    \tag{R18}
\]
where `C` is a nonzero complex normalization/displacement factor. This is the
standard displaced squeezed-vacuum formula; no restriction on displacement
or squeezing angle is imposed. Along `z=Rj`, conjugating (R18) shows that
\[
 v_j:=\langle G|Rj\rangle
   =w_j e^{i(\theta_2j^2+\theta_1j+\chi)},\qquad
 w_j=|C|e^{-a j^2+bj},\quad a=\frac{R^2}2(1-\Re q)>0.    \tag{R19}
\]
The nonnegative weights are unimodal because their logarithm is a strictly
concave quadratic. Arbitrarily narrow or broad finite squeezing is allowed;
there is no finite parameter grid for the Gaussian amplitude needed in (R17).

### Q.4.2 A Gram bound supplies uniform weight normalization

Let `V:C^K->H` synthesize the coherent vectors: `Vu=sum_j u_j|Rj>`. Its Gram
matrix is
\[
 (V^*V)_{ij}=e^{-R^2(i-j)^2/2}.
\]
Each absolute row sum is at most `1+z_R`. The inequality
`2|u_i||u_j|<=|u_i|^2+|u_j|^2` gives directly
\[
 \|Vu\|_2^2\le(1+z_R)\|u\|_2^2.
\]
For every unit `G`, therefore,
\[
 \sum_{j=0}^{K-1}|\langle G|Rj\rangle|^2
     =\|V^*G\|_2^2\le1+z_R.                             \tag{R20}
\]
This estimate itself holds for any unit vector, although the weighted-chirp
structure in (R19) is specific to Gaussian vectors.

### Q.4.3 Fidelity and both atomic norms

Apply (R17) to the weights in (R19) and then (R20). On `E_K`,
\[
 |\langle G|\psi\rangle|
 =\frac1{\sqrt{KZ}}\left|\sum_j\epsilon_jv_j\right|
 \le\frac{D_K\sqrt{H_K(1+z_R)}}{\sqrt{KZ}},
\]
uniformly over every unit pure Gaussian and every `R>=6`. This proves (R4).

For any countable absolutely summable Gaussian decomposition of the unit
vector `psi`, pairing it with `psi` gives
\[
 1\le\sup_G|\langle\psi,G\rangle|\sum_n|b_n|.
\]
For a finite-variation Bochner decomposition, the same inequality follows by
the continuous Hilbert pairing and total-variation domination. Taking each
infimum separately proves the lower half of (R5). The finite coherent
expansion in (R1) proves the upper half in both models.

### Q.4.4 An explicit uniform logarithmic bound

For `K>=2`, `196<2^8<=K^8`, `log 2>1/2`, and `H_K<=1+log K` give
\[
 D_K\le2\sqrt{18\log K}+\sqrt{2\log K}
      =7\sqrt{2\log K},\qquad H_K\le3\log K.
\]
Thus
\[
 D_K^2H_K\le294(\log K)^2.                               \tag{R21}
\]
The deterministic overlap normalization obeys `|Z-1|<=z_R`. For `R>=6`,
\[
 z_R<2\frac{2^{-18}}{1-2^{-18}}
     =\frac2{262143}<\frac1{10000}.                       \tag{R22}
\]
Consequently `Z/(1+z_R)>=9999/10001`. Equations (R5), (R21), (R22)
prove (R6).

## Q.5. An event with large Wigner norm has fixed positive probability

This section uses the exact collision polynomials and the uniform
finite-separation comparison proved in Appendix C, Sections 2--3.
The few probabilistic facts needed to combine the events are derived here.

For `s=0,...,2K-2`, write
\[
 I_s=\{j:0\le j,s-j\le K-1\},\quad m_s=|I_s|,
 \quad P_s(\theta)=\sum_{j\in I_s}
    \epsilon_j\overline{\epsilon_{s-j}}e^{i(2j-s)\theta}.
\]
The polynomial is real. With normalized Haar measure on the circle, set
\[
 L_s=\int_{\mathbb T}|P_s(\theta)|\,d\theta,
 \qquad a_K=\frac1K\sum_s L_s.                            \tag{R23}
\]
The group sizes are `1,2,...,K-1,K,K-1,...,2,1`, and `sum_s m_s=K^2`.

### Q.5.1 Second and fourth moments, including the possible diagonal term

For a fixed `s,theta`, different unordered pairs `{j,s-j}` are disjoint.
Their phase differences are therefore independent uniform angles. Writing
`m_s=2q+delta`, with `delta` equal to zero or one, gives in distribution
\[
 P_s(\theta)=\delta+2\sum_{r=1}^q\cos\Theta_r,
\]
where the `Theta_r` are independent uniform angles. The optional diagonal
term is exactly one, independent of all phases. Since
`E(2cos Theta)=0`, `E(2cos Theta)^2=2`, and `E(2cos Theta)^4=6`,
\[
 \mathbb EP_s^2=2q+\delta=m_s,
\]
and
\[
 \mathbb EP_s^4=12q^2-6q+12\delta q+\delta
                         \le3(2q+\delta)^2=3m_s^2.       \tag{R24}
\]
The difference between the right and left expressions is `6q+2delta>=0`.
Hölder interpolation yields
\[
 \mathbb E|P_s|
 \ge\frac{(\mathbb EP_s^2)^{3/2}}
           {(\mathbb EP_s^4)^{1/2}}\ge\sqrt{m_s/3}.
\]
Tonelli over the angle and the finite group sum then gives
\[
 \mathbb E a_K\ge\frac1{\sqrt3K}\sum_s\sqrt{m_s}
 \ge\frac1{\sqrt3K}\sum_s\frac{m_s}{\sqrt K}
 =\frac1{\sqrt3}\sqrt K.                                \tag{R25}
\]
No independence between different midpoint groups is needed or asserted.

### Q.5.2 A uniform upper bound and an elementary probability estimate

For every fixed phase realization, the distinct frequencies in `P_s` and
Parseval imply `L_s<=sqrt(m_s)`. Concavity of `sqrt(x)` makes its trapezoidal
sum on `[0,K]` no larger than its integral, hence
\[
 a_K\le\frac{2\sum_{m=1}^{K-1}\sqrt m+\sqrt K}{K}
                   \le\frac43\sqrt K.                  \tag{R26}
\]
Let `F_K={a_K>=sqrt(K)/(2sqrt3)}`. If a nonnegative random variable is at
most `b` and has mean at least `c`, then
`P(X>=c/2)>=(c/2)/(b-c/2)` by splitting its expectation at that threshold.
Using (R25)--(R26),
\[
 \mathbb P(F_K)\ge
 \frac{1/(2\sqrt3)}{4/3-1/(2\sqrt3)}
       =\frac3{8\sqrt3-3}=p_0>\frac14.                   \tag{R27}
\]
The last comparison is equivalent to `15>8sqrt3`, certified by `225>192`.
This is a constant positive-probability estimate, not concentration near the
mean.

## Q.6. Intersecting the events and transferring to physical quantities

Equations (R3) and (R27), without any independence assumption between the two
events, give
\[
 \mathbb P(E_K\cap F_K)\ge p_0-K^{-2}>0
                                  \qquad(K\ge2).         \tag{R28}
\]
Thus for every `K` one can choose a phase realization in the intersection.
Both events concern only the phases, so that same realization works for all
spacings `R>=6`.

The already proved uniform comb comparison is
\[
 C_-(R)a_K\le A(\psi)\le C_+(R)a_K,
\qquad
 \frac{(1-2\sigma_R)^2}{1+z_R}
 \le\frac{B(\psi)}K\le\frac1{1-z_R}.                    \tag{R29}
\]
For `R>=6`, the established explicit bounds are
`sigma_R<1/80`, `z_R<1/10000`, and `tau_R<1/10000`; in particular
\[
 C_-(R)\ge\frac{39\cdot9999}{40\cdot10001},\qquad
 C_+(R)\le\frac{10001}{9999}.                             \tag{R30}
\]
On `E_K intersect F_K`, insert the threshold defining `F_K` and (R26) into
(R29) to obtain (R7). Equation (R29) also supplies universal positive bounds
on `B/K`. Equations (R5)--(R6) hold on the same phase realization. This proves
Theorem R2 with no uncontrolled limiting procedure in `K` or `R`.

## Q.7. Comparison at the same centers and relative input weights

The flat and linear-phase result proved in Appendix P
gives, for the same `K` and `R>=6`,
\[
 \xi_G^{\rm cont},\ \xi_G^{\rm disc}=\Theta(\min(K,R)).
\]
Its Wigner quantity is `Theta(log K)` for flat or linear phases, by the
Dirichlet formula and the uniform finite-separation estimate in
Appendix C. In contrast, the phase choices from Theorem R2 satisfy
\[
 A=\Theta(\sqrt K),\qquad B=\Theta(K),\qquad
 \frac{cK}{(\log K)^2}\le\xi_G^{\rm cont}
                  \le\xi_G^{\rm disc}\le C K,             \tag{R31}
\]
with absolute constants for all `R>=6` and `K>=2`.

In particular, at any fixed `R>=6`, both the Wigner norm and the optimized
Gaussian extent can differ by unbounded factors when only the coefficient
phases are changed in the equal-weight input sum: the centers and relative input weights remain identical, and each resulting vector is then normalized by its own phase-dependent Z.
The extent comparison is bounded below by a constant multiple of
`K/(R(log K)^2)`; the Wigner comparison has order at least
`sqrt(K)/log K`. No exact maximizing phase, exact extent asymptotic for the
random-phase model, or necessity of either logarithmic loss is established.

## Q.8. Attribution and boundaries

The real bounded-variable moment-generating-function estimate and union bound
are the classical Hoeffding concentration method, not new inequalities:
W. Hoeffding, *Probability Inequalities for Sums of Bounded Random Variables*,
**Journal of the American Statistical Association 58** (301), 13--30 (1963),
DOI [10.1080/01621459.1963.10500830](https://doi.org/10.1080/01621459.1963.10500830).
The publisher bibliographic record was checked; the exact special-case proof
needed here is provided in Section Q.2.1.

Gaussian coherent amplitudes, coherent Gram matrices, Lorentz-type
rearrangement estimates, moment interpolation, and Gaussian atomic dual
witnesses are existing tools. Coherent-comb Wigner formulas and Gaussian
extent applications to grid superpositions have direct precedents in
Shukla–Nimmrichter–Sanders [7], Hahn et al. [8] and Brenner et al. [12]. No first global separation between Wigner
negativity and Gaussian extent is claimed. The assertion proved here is the precisely stated uniform random-phase
coherent-comb consequence and its comparison with the matching flat-comb
law. The stated source-access limits apply to any priority comparison.

This proof does not solve the original all-single-mode Wigner--Husimi
conjecture. It does not assert high-probability Wigner lower bounds, finite
exact atomic decompositions, continuous/discrete equality, an efficient
algorithm for finding the selected phase vector, or a runtime guarantee for
sampling its Gaussian decomposition.

# References and access qualifications

[1] C. N. Gagatsos, *Wigner negativity costs phase-space area: A conjectured
refinement of the Lieb--Solovej inequality at Rényi order one half*,
arXiv:2611.30969v1 (23 November 2026).
https://arxiv.org/html/2611.30969v1 . The original all-state conjecture,
pure/mixed reduction, factor-two bound and opposite Rényi-order
counterexamples are prior work. The cited version is a preprint.

[2] E. H. Lieb and J. P. Solovej, *Proof of an entropy conjecture for
Bloch coherent spin states and its generalizations*, Acta Mathematica
212, 379--398 (2014).
https://doi.org/10.1007/s11511-014-0113-6 .
Theorem 2.2 in the official author version arXiv:1208.3632 supplies the
all-state concave-Husimi extremality background. It does not itself
control Wigner negativity. Publication metadata and author full text
were checked; a word-for-word match with the publisher typesetting
was not claimed.

[3] R. L. Frank, F. Nicola and P. Tilli, *The generalized Wehrl entropy
bound in quantitative form*, Journal of the European Mathematical
Society, published online 8 July 2025.
https://doi.org/10.4171/JEMS/1674 .
Theorem 3 in the official author PDF arXiv:2307.14089 includes all-state
quantitative stability for the Husimi half-order functional. Ordinary
Husimi distance-to-coherent stability is therefore prior work.

[4] A. Kenfack and K. Życzkowski, *Negativity of the Wigner function as
an indicator of nonclassicality*, Journal of Optics B 6, 396--404 (2004).
https://doi.org/10.1088/1464-4266/6/10/003 .
Section III of arXiv:quant-ph/0406015 already describes the large-cat
negativity saturation near \(2/\pi\) and its Gaussian--absolute-cosine
integral mechanism. Neither that constant alone nor elementary Fock
Wigner formulas are new here.

[5] W. H. Zurek, *Sub-Planck structure in phase space and its relevance
for quantum decoherence*, Nature 412, 712--717 (2001).
https://doi.org/10.1038/35089017 .
The official author text, arXiv:quant-ph/0201118, has a slightly
different title. Its compass-state central interference geometry
and displacement sensitivity are prior work. Our comparison concerns
global Wigner absolute norms, not a new discovery of sub-Planck fringes.

[6] F. Toscano, A. Kenfack, A. R. R. Carvalho, J. M. Rost and
A. M. Ozorio de Almeida, *Husimi–Wigner representation of chaotic
eigenstates*, Proceedings of the Royal Society A 464 (2008), 1503–1524.
https://doi.org/10.1098/rspa.2007.0263 .
The published version obtained from the author's institutional site,
Section 3, explicitly places interference packets of arbitrary
coherent superpositions at pair midpoints. The general packet
decomposition is credited to that established literature.

[7] N. Shukla, S. Nimmrichter and B. C. Sanders, *Squeezed comb states*,
Physical Review A 103, 012408 (2021).
https://doi.org/10.1103/PhysRevA.103.012408 .
The formally published full text, Section II, equation (10), already
contains arbitrary finite comb double sums and their \(2N-1\)
interference centers; equations (12)--(13) have sine-quotient
marginals. The new arithmetic results require uniform absolute-norm
transfer and constrained phase extremal orders, not the comb family
or interference formula itself.

[8] O. Hahn, R. Takagi, G. Ferrini and H. Yamasaki, *Classical simulation
and quantum resource theory of non-Gaussian optics*, Quantum 9, 1881
(2025). https://doi.org/10.22331/q-2025-10-13-1881 .
The official latest author text arXiv:2404.07115v5 was read.
Gaussian extent and its atomic/decomposition interpretation are prior
concepts. Theorem 5 proves an actual lower bound for all Gaussian
atoms; it does not identify a specified decomposition with the
optimized infimum without proof. No unverified simulation-runtime
claim is inferred from that norm separation.

[9] O. C. McGehee, L. Pigno and B. Smith, *Hardy's inequality and the
\(L^1\) norm of exponential sums*, Annals of Mathematics 113(3),
613--618 (1981). https://doi.org/10.2307/2007000 .
The Annals official metadata was checked, but this original full
text was unavailable in the present source review. The exact
arbitrary-complex-coefficient lower-bound statement used in Appendix C
was checked directly in the independent original source [10].

[10] S. V. Konyagin, *On a problem of Littlewood*, Mathematics of the
USSR-Izvestiya 18(2), 205--225 (1982; Russian original 1981).
https://doi.org/10.1070/IM1982v018n02ABEH001386 .
The official English PDF, Theorem on page 207, explicitly allows
distinct integer frequencies and complex coefficients of magnitude
at least one, using normalized-circle measure. Its conclusion
implies the Littlewood logarithmic lower bound used here. The theorem
statement and applicability were checked; its historical proof is
cited rather than reproved.

[11] T. F. Bloom and B. Green, *Remarks on the inverse Littlewood
conjecture*, arXiv:2602.16482v2 and
https://doi.org/10.1093/qmath/haag016 (2026).
Sections 1--1.2 explicitly discuss the classical logarithmic and
square-root Fourier-\(L^1\) scales, arithmetic-progression Dirichlet
asymptotics, and additive energy. Abstract Fourier scales and their
relation to additive structure are not claimed new in this paper.

The checked literature supports the above bounded technical
distinctions. It does not establish global priority. Related
four-point and thermal-state articles [17]–[18] were available through
publisher metadata, abstracts and selected section excerpts, without a
verified reading of their complete texts. They are not represented as
fully excluded prior art. The new conclusions do not
rely on an assertion that no earlier author could have proved a
related special case.

[12] L. Brenner, L. Caha, X. Coiteux-Roy and R. Koenig,
*Complexity of Gottesman--Kitaev--Preskill States*, Physical Review X
15, 031073 (2025), https://doi.org/10.1103/4ww5-4yww .
The publisher PDF, Theorems 5.1--5.2 and Appendix C, was read for the
explicit operation model, approximation and success guarantees, and
flat-comb preparation. Its full 61-page converse development was not
independently re-proved. This is an operational comparison, not an
identification of circuit cost with Gaussian extent.

[13] B. Dias and R. Koenig, *On the sampling complexity of coherent
superpositions*, arXiv:2501.17071v1 (2025),
https://arxiv.org/html/2501.17071v1 .
Appendix C, Lemma 6 and Corollary 7, and their assumptions were read.
The displayed finite-exact extent definition differs from the countable
model here. Generic coefficient sparsification is credited to this
literature and to [8]; a runtime after parameters are supplied does not
include a free decomposition oracle.

[14] H. G. Feichtinger and G. Zimmermann, *An Exotic Minimal Banach Space
of Functions*, Mathematische Nachrichten 239--240, 42--61 (2002).
DOI: 10.1002/1522-2616(200206)239:1<42::AID-MANA42>3.0.CO;2-# .
The original-article text displayed via ResearchGate was read; a separate PDF
download was not verified. The inspected parts include Definition 4.1,
Theorems 4.2--4.5 and 4.8, Corollaries 4.6 and 4.9, and Lemma 5.2.
Its \(B_0\) uses countable Gaussian translation, modulation and dilation
atoms; interval atoms give an equivalent space. These atoms are a subset
of the full pure-Gaussian dictionary used here, so the corresponding
upper-bound mechanisms are directly relevant prior work.
Original-article text:
https://www.researchgate.net/publication/2873294_An_Exotic_Minimal_Banach_Space_Of_Functions .

[15] L. Brasco, E. Lindgren and E. Parini, *The fractional Cheeger problem*,
Interfaces and Free Boundaries 16(3), 419--458 (2014),
https://doi.org/10.4171/IFB/325 .
The formally published PDF, Proposition 4.2 and Remark 4.3, supplies the
bounded-variation/fractional-\(W^{s,1}\) interpolation mechanism, including
the one-dimensional interval case. The heat proof and explicit constant
in Appendix B do not establish first priority for that mechanism.

[16] A. J. E. M. Janssen, *Duality and Biorthogonality for
Weyl--Heisenberg Frames*, Journal of Fourier Analysis and Applications
1, 403--436, https://doi.org/10.1007/s00041-001-4017-4 .
Gaussian Gabor reconstruction and the complementary-lattice identity
are classical. The publisher's date and some author bibliographies
differ between 1994 and 1995. The general identity and lattice-volume
factor were also checked in the author-hosted text of M. Faulhuber and
T. Strohmer, *Quantum Paving: When Sphere Packings Meet Gabor Frames*,
Sections 3.2--3.3, equation (14) and Lemma 3.5:
https://www.math.ucdavis.edu/~strohmer/papers/2024/quantumpaving.pdf .
Appendix D derives the needed Gaussian special case directly.

[17] N. Shukla, N. Akhtar and B. C. Sanders, *Quantum tetrachotomous
states: Superposition of four coherent states on a line in phase space*,
Physical Review A 99, 063813 (2019).
https://doi.org/10.1103/PhysRevA.99.063813 .
Publisher metadata and abstract establish the four-component family,
Wigner-pattern and marginal context. The complete article was not
verified in the present comparison; no theorem-level exclusion is claimed.

[18] Y. Gong, J. Du, N. Akhtar, M. Idrees and X. Yang, *Tetrachotomous
cat states under the impact of a heat reservoir*, Physics Letters A
591, 131891 (2026). https://doi.org/10.1016/j.physleta.2026.131891 .
The publisher record, abstract and selected section excerpts describe
four-component configurations, thermal decoherence and numerical Wigner
negative volumes. The complete article was not verified. These retrieved
passages do not justify excluding all possible special-case overlap.
