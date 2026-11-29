# Sharp Block Decoupling and Idle-Time Costs in Gaussian Dephasing Channels

## Research manuscript - 29 November 2026

## Abstract

We characterize block decoupling for stationary sequential Gaussian dephasing channels with nonnegative absolutely summable causal response. Under a strict noise margin, uniform decoupling in the active block length holds exactly when the cumulative response tail is square summable. A common Gaussian weak-measurement instrument gives a dimension-independent complete-channel bound for arbitrary joint inputs and retained references. If the criterion fails, product writer inputs and correlated local readouts distinguish the true channel from independent bath resets with distance tending to the maximum 2, at every fixed idle gap. The classification survives explicitly controlled colored symmetrized noise. Every kernel in this class has an exact regular positive-frequency, finite-band bosonic-vacuum realization with separated finite-duration interactions; the writer energy is accounted for. A finite-block two-sided estimate further determines when the idle gap can grow with the block size. Under a further small-response condition, pure response powers between 1 and 3/2 require a vanishing active-time fraction for the reset-approximation error to vanish. Above 3/2, an active-time fraction tending to one is compatible with vanishing error. A logarithmic endpoint example distinguishes this scheduling statement from the uniform-in-block-length criterion. Gaussian representations and cumulative response phases are established mechanisms; the contribution assessed here is their matching operational classification and quantified approximation cost in the stated physical class.

## 1. Question, scope, and comparison

The double-block approximation of D'Arrigo, Benenti and Falci [1, Eq. (11)] asks whether inserting unused slots allows a train of correlated channel uses to be approximated by independently initialized blocks. Their real Gaussian multiplier and a chronological quantum-bath multiplier are different models. General Gaussian maps, noise/response decompositions, and Gaussian unravelings were developed in [2,3]. Response histories and cumulative reset phases are studied in [4]. Integrated bath-correlation perturbation bounds are provided by [5–7]. None of those established mechanisms is claimed as a new discovery in this paper.

Our target is a complete, explicitly quantified boundary within a stationary channel class. In particular, the absolute cross-pair estimate
\[
\|\Phi_G-\Phi_{G_0}\|_\diamond
\le 4\sum_{\text{cross pairs }i< j}(|\operatorname{Re}G_{ij}|+|\operatorname{Im}G_{ij}|)
\tag{1.1}
\]
only controls the absolute double sum. For a power response \(b_h\asymp h^{-\alpha}\), its uniform-in-block-length bound requires \(\alpha>2\). Testing a single pair only detects \(b_h\to0\). Neither statement settles the intermediate range. We prove a necessary and sufficient cumulative-tail criterion and a maximal distinguishability converse.

The norm convention is the full trace norm, with no factor \(1/2\); the diamond distance of channels is at most 2. The diamond norm here compares the complete joint input-output channels. It allows an arbitrary entangled input and retained reference. It does not allow arbitrary intermediate feedback, bath access, or arbitrary initialization of the bath. In particular, it is not the arbitrary-initial-memory forgetfulness definition of Kretschmann and Werner [8].

There are \(M\) blocks, each containing \(N\) consecutive active sites, separated by \(L\) unused sites:
\[
I_{N,M,L}=\bigcup_{r=0}^{M-1}\{r(N+L)+1,\ldots,r(N+L)+N\}.
\tag{1.2}
\]
There is no carrier-bath interaction at an unused site. Let \(\Phi_{N,M,L}\) be the joint channel, and let \(\Phi_{\rm cut}\) independently reinitialize the same initial bath for every block. Write
\[
\delta_{N,M,L}=\|\Phi_{N,M,L}-\Phi_{\rm cut}\|_\diamond.
\tag{1.3}
\]
We call the family **uniformly block decoupling** when, for every fixed finite \(M\ge2\),
\[
\lim_{L\to\infty}\sup_{N\ge1}\delta_{N,M,L}=0.
\tag{1.4}
\]
The dependence on \(M\) remains explicit. This definition does not assert convergence uniform over unbounded \(M\) at one fixed gap.

### Reader's guide

The response \(b_h\) measures how an earlier carrier changes a later carrier's phase. The tail \(q_m\) sums all such earlier influences at distances at least \(m\); \(W(L)\) measures the squared total response seen by an arbitrarily long receiver block after an idle gap \(L\). Small fixed-pair influence is therefore a weaker condition than small cumulative block influence.

| Symbol | Meaning |
|---|---|
| \(N,M,L\) | Active block length, number of blocks, unused sites between blocks |
| \(v,S\) | Single-site Gaussian variance and total absolute response |
| \(q_m,W(L)\) | Cumulative response tail and its squared tail sum |
| \(\delta_{N,M,L}\) | Complete channel distance from independent bath resets |
| \(W_N(L)\) | Finite two-block cumulative-response energy |

The proof has two complementary parts. Section 3 compares exact Gaussian measurement representations and controls every input, including a retained reference. Section 4 constructs a specific writer/probe input and controls the correlations between its local readouts. The same tail quantity appears on both sides. Sections 6–8 test the stability, physical realizability and scheduling consequences of that classification.

## 2. Exact finite channel and the principal theorem

Let \(b_h\ge0\) for \(h\ge1\), \(S=\sum_{h\ge1}b_h< \infty\), and \(v>2S\). Define the stationary Hermitian kernel by
\[
g_0=v,\qquad g_h=i b_h,\qquad g_{-h}=-i b_h\quad(h\ge1).
\tag{2.1}
\]
For ordered active times \(t_1< \cdots< t_n\), set \(G_{ij}=g_{t_j-t_i}\). Every such matrix satisfies \(G\succeq(v-2S)I\): its imaginary off-diagonal part has operator norm at most the maximum absolute row sum \(2S\). Thus these matrices are consistent positive Gram matrices, not formal covariances with unverified positivity.

Choose vectors \(v_i\) with \(\langle v_i,v_j\rangle=G_{ij}\), using the convention conjugate linear in the first variable. Let \(X_i=a(v_i)+a^\dagger(v_i)\) be the corresponding Gaussian fields in vacuum. Their commutators are \(2i\operatorname{Im}G_{ij}\). For \(z\in\{-1,1\}^n\), the chronological bath unitary is
\[
U_z=e^{-iz_nX_n}\cdots e^{-iz_1X_1}.
\tag{2.2}
\]
The isometry \(|z\rangle\mapsto|z\rangle U_z|0\rangle\) defines a completely positive trace-preserving map. Put \(d=z-z'\), \(s=z+z'\), and let \(T\) be strictly upper triangular with \(T_{ij}=b_{t_j-t_i}\) for \(i< j\). Then
\[
\Phi_T(|z\rangle\langle z'|)
=\exp\{-v\|d\|_2^2/2+i s^\top T d\}|z\rangle\langle z'|.
\tag{2.3}
\]

**Proof of (2.3).** Since the field commutators are scalar, the Baker–Campbell–Hausdorff formula terminates. The chronological product has phase \(\sum_{i< j}B_{ij}z_i z_j\). Multiplication in \(U_{z'}^\dagger U_z\) adds \(\sum_{i< j}B_{ij}(z'_i z_j-z'_j z_i)\). Their sum is \(\sum_{i< j}B_{ij}(z_i+z'_i)(z_j-z'_j)\). The remaining vacuum displacement has expectation \(\exp[-d^\top(\operatorname{Re}G)d/2]\), which is the real exponent in (2.3). This also proves positivity at every finite size. The same calculation, with a real symmetric \(A\), gives \(\exp[-d^\top A d/2+i s^\top Td]\). \(\square\)

Define
\[
q_m=\sum_{h\ge m}b_h,\qquad
W(L)=\sum_{j\ge1}q_{L+j}^2\in[0,\infty].
\tag{2.4}
\]

**Theorem 2.1 (exact block-decoupling criterion).** Under (2.1):

1. If \(W(0)< \infty\), then for every \(N,M,L\),
\[
\delta_{N,M,L}\le
\min\{2,K(v,S)\sqrt{(M-1)W(L)}\},
\tag{2.5}
\]
where \(K(v,S)\) is given in (U15). Consequently (1.4) holds.
2. If \(W(0)=\infty\), then for every fixed \(L\ge0\),
\[
\lim_{N\to\infty}\delta_{N,2,L}=2.
\tag{2.6}
\]
Product inputs and local single-qubit measurements already achieve this limit; a reference is unnecessary.

In particular, (1.4) is equivalent to \(W(0)< \infty\).

The upper implication is proved in Section 3. The converse, including the endpoint 2 and all fixed gaps, is proved in Section 4. Section 6 extends the classification to controlled colored noise; Section 7 realizes the kernel by a regular positive-frequency vacuum bath; Section 8 determines finite-block idle-time costs. Nonnegativity is used in the converse; the upper bound remains valid for signed responses after replacing \(b_h\) by \(|b_h|\). The strict noise margin \(v>2S\) is a genuine hypothesis of the comparison proof.

## 3. A complete-channel comparison and its block consequence

### 3.1. Finite-dimensional notation

There are `n` qubits. Their mutually commuting Pauli operators are `Z_1,...,Z_n`. For a real strictly upper-triangular matrix `T`, let `B=T-T^T`, and put

\[
G=vI+iB.
\]

For computational strings \(z,z'\in\{-1,1\}^n\), write \(d=z-z'\) and \(s=z+z'\). The existing chronological Weyl formula is

\[
\Phi_T(|z\rangle\langle z'|)
=\exp\{-v\|d\|_2^2/2+i s^TTd\}|z\rangle\langle z'|.
\tag{U1}
\]

Let \(T_0\) be another real strictly upper-triangular matrix, and write \(C=T-T_0\). Assume

\[
\|T\|_{2\to2},\ \|T_0\|_{2\to2}\leq S,\qquad v>2S.
\tag{U2}
\]

The assumption guarantees \(G\succeq(v-2S)I>0\), because \(\|i(T-T^T)\|\leq2S\). The same is true for \(T_0\). Define

\[
a=v/2,\qquad r=v/2-2S^2/v>0,
\qquad
R_T=vI-aI-a^{-1}T^TT.
\tag{U3}
\]

Then \(R_T\succeq rI\), and the same lower bound holds for \(R_{T_0}\). Set

\[
\kappa(C)=\max_{z\in\{-1,1\}^n}\|C^Tz\|_2
=\|C^T\|_{\ell^\infty\to\ell^2}.
\tag{U4}
\]

The equality follows because a convex function on a real cube attains its maximum at a vertex. No operator-space norm is intended in (U4).

### 3.2. Exact weak-measurement representation

For \(x\in\mathbb R^n\) define the positive diagonal Kraus density

\[
M_x=(2a/\pi)^{n/4}
\exp\{-a\textstyle\sum_j(x_j-Z_j)^2\}.
\tag{U5}
\]

It satisfies \(\int M_x^\dagger M_x\,dx=I\). Conditional on a computational string \(z\), its classical outcome has law

\[
x\mid z\sim N(z,(4a)^{-1}I).
\tag{U6}
\]

After this common instrument, sample an independent Gaussian phase
\(\eta\sim N(0,R_T)\), and apply the diagonal unitary

\[
U_{T,x,\eta}=\exp\{i(2T^Tx+\eta)^TZ\}.
\tag{U7}
\]

The resulting channel is exactly \(\Phi_T\). Indeed, the product of the two diagonal Kraus entries is the density of
\(N(s/2,(4a)^{-1}I)\), multiplied by \(e^{-a\|d\|^2/2}\). Integration of the factor \(e^{i2x^TTd}\) gives

\[
\exp\{-a\|d\|^2/2-\|Td\|^2/(2a)+i s^TTd\}.
\]

The independent phase contributes \(\exp\{-d^TR_Td/2\}\). Formula (U3) makes the full real exponent exactly \(-v\|d\|^2/2\), proving (U1).

This is an exact representation of the channel, not a claim that the original bath physically performs a measurement. In particular, the positivity of the common instrument is available when a reference is retained.

### 3.3. Uniform complete-channel comparison

**Theorem U.** Under (U2), the complete parallel-input channels obey

\[
\begin{split}
\|\Phi_T-\Phi_{T_0}\|_\diamond^2
\leq {}&\frac4r\kappa(C)^2
+\frac1{ar}\|C\|_F^2
+\frac1{2r^2}\|R_T-R_{T_0}\|_F^2\\
\leq {}&\frac4r\kappa(C)^2
+\left(\frac1{ar}+\frac{2S^2}{a^2r^2}\right)\|C\|_F^2.
\end{split}
\tag{U8}
\]

The distance also has its usual cap of 2. No smallness of \(C\) is required.

**Proof.** Fix any joint state \(\rho\) of the qubits and an arbitrary reference. Both channels use the same positive instrument (U5). Put

\[
\sigma_x=(M_x\otimes I)\rho(M_x\otimes I),\qquad
p(x)=\operatorname{Tr}\sigma_x.
\]

For \(p(x)>0\), both conditional channels act on the same state \(\sigma_x/p(x)\). Their conditional phase laws are

\[
P_x=N(2T^Tx,R_T),\qquad
Q_x=N(2T_0^Tx,R_{T_0}).
\]

The trace distance of two mixtures of the same unitary orbit of a state is at most the `L1` distance of their mixing densities. Thus the output trace distance is at most

\[
\int p(x)\|P_x-Q_x\|_1\,dx
\leq\int p(x)\sqrt{2D(P_x\|Q_x)}\,dx
\leq\sqrt{2\mathbb E_pD(P_x\|Q_x)}.
\tag{U9}
\]

The first inequality is the classical Pinsker inequality with natural logarithms and full `L1` distance. The second is Cauchy--Schwarz. These inequalities apply equally with a reference because all conditional states are positive and have trace one.

For positive covariance matrices \(R,R_0\succeq rI\), the Gaussian relative entropy formula gives

\[
D(N(m,R)\|N(m_0,R_0))
=\frac12\{(m-m_0)^TR_0^{-1}(m-m_0)
+\operatorname{tr}(R_0^{-1}R)-n-\log\det R+\log\det R_0\}.
\tag{U10}
\]

To bound the covariance part without a small-perturbation assumption, put \(D=R-R_0\) and \(R_t=R_0+tD\). The second derivative of \(-\log\det R_t\) is

\[
\operatorname{tr}(R_t^{-1}DR_t^{-1}D)
=\|R_t^{-1/2}DR_t^{-1/2}\|_F^2
\leq r^{-2}\|D\|_F^2.
\]

Taylor's theorem in its integral form, using \(R_t\succeq rI\), therefore gives

\[
\operatorname{tr}(R_0^{-1}R)-n-\log\det R+\log\det R_0
\leq\frac{\|R-R_0\|_F^2}{2r^2}.
\tag{U11}
\]

Taking \(m-m_0=2C^Tx\) in (U10) yields

\[
D(P_x\|Q_x)
\leq\frac2r\|C^Tx\|_2^2
+\frac{\|R_T-R_{T_0}\|_F^2}{4r^2}.
\tag{U12}
\]

The law \(p(x)\) is a mixture of the Gaussians in (U6), with mixing weights equal to the computational diagonal probabilities of the reduced input. Consequently,

\[
\mathbb E_p\|C^Tx\|_2^2
\leq\kappa(C)^2+(4a)^{-1}\|C\|_F^2.
\tag{U13}
\]

Substituting (U12)--(U13) in (U9), then taking the supremum over the input state and the reference, proves the first inequality in (U8). Finally,

\[
T^TT-T_0^TT_0=T^TC+C^TT_0,
\]

so

\[
\|R_T-R_{T_0}\|_F
\leq a^{-1}(\|T\|+\|T_0\|)\|C\|_F
\leq(2S/a)\|C\|_F.
\]

This gives the second inequality. All bounds are independent of the number of qubits and the reference dimension. \(\square\)

#### A useful norm observation

For every real \(C\), averaging \(\|C^Tz\|_2^2\) over independent uniform signs gives exactly \(\|C\|_F^2\). Hence

\[
\|C\|_F^2\leq\kappa(C)^2.
\tag{U14}
\]

This does **not** require nonnegative entries. Therefore, with

\[
K(v,S)^2=\frac4r+\frac1{ar}+\frac{2S^2}{a^2r^2},
\tag{U15}
\]

Theorem U always implies

\[
\|\Phi_T-\Phi_{T_0}\|_\diamond
\leq\min\{2,K(v,S)\kappa(C)\}.
\tag{U16}
\]

For \(C\geq0\) entrywise, all signs `+1` simultaneously maximize every output coordinate, and thus

\[
\kappa(C)^2=\sum_j\left(\sum_i C_{ij}\right)^2.
\tag{U17}
\]

### 3.4. Stationary blocks and the exact tail quantity

Let \(b_h\in\mathbb R\) for \(h\geq1\), with

\[
S=\sum_{h\geq1}|b_h|< \infty,\qquad v>2S.
\]

At increasing active times \(t_1< \cdots< t_n\), use
\(T_{ij}=b_{t_j-t_i}\) for \(i< j\). Every row sum and column sum of \(|T|\) is at most \(S\), so \(\|T\|\leq S\). The same holds after deleting cross-block entries to obtain \(T_0\). Thus Theorem U applies with constants depending only on \(v,S\).

Define the absolute tail and its squared tail sum by

\[
q_m=\sum_{h\geq m}|b_h|,\qquad
W(L)=\sum_{j\geq1}q_{L+j}^2.
\tag{U18}
\]

Take the existing schedule of \(M\) blocks of \(N\) consecutive active times separated by \(L\) unused times. For the `j`th receiver in a block other than the first, the total magnitude of all cross-block entries from earlier blocks is at most \(q_{L+j}\). The earlier blocks form a subset of all times preceding this receiver at distance at least \(L+j\). Hence for every sign vector,

\[
\|C^Tz\|_2^2
\leq\sum_{\text{blocks }b\geq2}\sum_{j=1}^N q_{L+j}^2
\leq(M-1)W(L).
\tag{U19}
\]

Consequently,

\[
\boxed{
\delta_{N,M,L}
\leq\min\{2,K(v,S)\sqrt{(M-1)W(L)}\}.
}
\tag{U20}
\]

This is uniform in active block length and includes arbitrary joint inputs and retained references. In particular, if \(W(0)< \infty\), then \(W(L)\to0\), yielding uniform block forgetting. The bound is stronger in its number-of-block dependence than a sequential union bound, but it does not assert an exact optimal coefficient.

For nonnegative \(b_h\), the two-block finite matrix satisfies the exact identity

\[
\kappa(C)^2
=\sum_{j=1}^N\left(\sum_{h=L+j}^{L+j+N-1}b_h\right)^2
=:W_N(L).
\tag{U21}
\]

The terms increase with `N`, and the summation range also increases, so monotone convergence gives

\[
\lim_{N\to\infty}W_N(L)=W(L),
\tag{U22}
\]

allowing the limit `+infinity`. This is the same energy that appears in the deterministic-writer/probe lower bound proved in Section 4. Section 4 supplies the independent necessity proof.

### 3.5. Power and logarithmic examples

For \(b_h=b h^{-\alpha}\), \(b>0\), \(\alpha>1\),

\[
q_m\sim\frac b{\alpha-1}m^{1-\alpha}.
\]

Thus \(W(0)< \infty\) precisely when \(\alpha>3/2\). In that case,

\[
W(L)\sim\frac{b^2}{(\alpha-1)^2(2\alpha-3)}L^{3-2\alpha},
\tag{U23}
\]

and (U20) gives an upper bound of order \(\sqrt{M-1}\,L^{3/2-\alpha}\). At \(\alpha\leq3/2\), Theorem U supplies no finite uniform bound through this tail; maximal-distance failure follows from Theorem 4.4 below.

For \(b_h\sim b h^{-3/2}(\log h)^{-\beta}\), defined with an innocuous positive logarithm such as `log(h+1)` at small `h`,

\[
q_m\sim2b m^{-1/2}(\log m)^{-\beta}.
\]

The squared-tail condition holds precisely when \(\beta>1/2\), and then

\[
W(L)\sim\frac{4b^2}{2\beta-1}(\log L)^{1-2\beta}.
\tag{U24}
\]

This closes the logarithmic endpoint on the upper-bound side. A coarser row-square estimate would require \(\beta>1\), so it is not enough for the proposed sharp criterion.


## 4. Population writing and correlated local readouts

The lower bound requires a test with a growing number of probes. Its proof must control the correlations between probe outcomes; independence is neither assumed nor true in general.

### 4.1. Exact probe moments

First consider \(m\) probe qubits with a white real covariance \(vI\), a strictly upper response matrix \(B_{jk}\), and input \(|+\rangle^{\otimes m}\). Earlier carriers in \(Z=+1\) eigenstates create deterministic phases \(\theta_j\). Any additional deterministic phases common to the true and cut experiments may be removed by the same local output rotations. Put
\[
\nu=e^{-2v},\qquad
D_j=\prod_{\ell< j}\cos(4B_{\ell j}),\qquad
Y_j^{\rm obs}=-Y_j,
\tag{4.1}
\]
where the sign is fixed by the standard Pauli matrix \(Y=\begin{pmatrix}0&-i\\i&0\end{pmatrix}\).
All \(Y_j^{\rm obs}\) commute because they act on distinct outputs, and thus define a joint classical distribution with outcomes in \(\{-1,1\}^m\). Formula (2.3), tracing the unobserved qubits, gives
\[
\mathbb E_\theta Y_j^{\rm obs}=\nu D_j\sin\theta_j.
\tag{4.2}
\]
For \(j< k\), define
\[
P_\pm(j,k)=
\prod_{\ell< j}\cos\!\left(4(B_{\ell j}\pm B_{\ell k})\right)
\prod_{j< \ell< k}\cos(4B_{\ell k}).
\tag{4.3}
\]
Then
\[
\mathbb E_\theta[Y_j^{\rm obs}Y_k^{\rm obs}]
=\frac{\nu^2}{2}\big[
\cos(\theta_j-\theta_k)P_-(j,k)
-\cos(\theta_j+\theta_k)P_+(j,k)
\big].
\tag{4.4}
\]

**Proof.** An entry contributing to a one-probe off-diagonal expectation flips \(z_j\) and leaves every other carrier diagonal. The attenuation is \(e^{-2v}\). Averaging each earlier probe population gives \(\cos(4B_{\ell j})\); an earlier fixed population gives its deterministic phase. This proves (4.2), including the sign of \(-Y\). For the two-probe expectation the two flipped signs are \((\sigma,\tau)\). Their common attenuation is \(e^{-4v}\). There is no direct response term between the two flipped probes because the earlier sum \(z_j+z'_j\) is zero. Earlier unchanged populations contribute \(\cos(4(\sigma B_{\ell j}+\tau B_{\ell k}))\); intermediate populations contribute \(\cos(4B_{\ell k})\). Summing the four choices \((\sigma,\tau)\), with the Pauli coefficients, gives (4.4). \(\square\)

### 4.2. A uniform covariance bound

Suppose the probes are equally spaced by an integer \(D\), and write \(c_h=b_{Dh}\) and \(S_D=\sum_{h\ge1}c_h\). Then \(B_{jk}=c_{k-j}\). For arbitrary deterministic phases and \(j< k\), with \(d=k-j\),
\[
|\operatorname{Cov}_\theta(Y_j^{\rm obs},Y_k^{\rm obs})|
\le \nu^2\left(
16\sum_{r\ge1}c_r c_{r+d}+8c_d^2
\right).
\tag{4.5}
\]
Consequently, for every real vector \(u\),
\[
\operatorname{Var}_\theta\!\left(\sum_j u_jY_j^{\rm obs}\right)
\le C_D\sum_j u_j^2,\qquad C_D=1+16S_D^2.
\tag{4.6}
\]
These bounds are uniform in the number of probes and their external phases.

**Proof.** Compare each product \(P_\pm\) in (4.3) with \(D_jD_k\). Their early factors satisfy
\[
|\cos(x\pm y)-\cos x\cos y|
=|\sin x\sin y|\le |xy|.
\]
The only additional factor in \(D_jD_k\) is \(\cos(4c_d)\), whose difference from 1 is at most \(8c_d^2\). A telescoping product estimate, using absolute values of all factors at most 1, therefore gives
\[
|P_\pm-D_jD_k|
\le16\sum_{\ell< j}c_{j-\ell}c_{k-\ell}+8c_d^2.
\]
Subtract \(\nu^2D_jD_k\sin\theta_j\sin\theta_k\) from (4.4), and use
\(\cos(\theta_j-\theta_k)-\cos(\theta_j+\theta_k)
=2\sin\theta_j\sin\theta_k\).
This proves (4.5). Finally,
\[
\sum_{d\ge1}
\left(16\sum_{r\ge1}c_rc_{r+d}+8c_d^2\right)
=8S_D^2.
\]
There are at most two directions from any row. Diagonal variances are at most 1, so every absolute covariance row sum is at most \(1+16S_D^2\). Applying \(2|u_ju_k|\le u_j^2+u_k^2\) proves (4.6). \(\square\)

### 4.3. A moment-based discrimination lemma

Let two distributions \(P,Q\) of a real statistic \(Z\) have means \(m,0\), with \(m>0\), and variances at most \(CE\). Then their full \(L^1\) distance satisfies
\[
\|P-Q\|_1\ge \frac{2m^2}{4CE+m^2}.
\tag{4.7}
\]
If \(m\ge cE\), this gives
\[
\|P-Q\|_1\ge \frac{2c^2E}{4C+c^2E}.
\tag{4.8}
\]

**Proof.** Use the dominating measure \(P+Q\) and set \(a=m/2\). Weighted Cauchy–Schwarz gives
\[
m^2
\le \left(\int(Z-a)^2\,d(P+Q)\right)
\left(\int\frac{(dP-dQ)^2}{dP+dQ}\right).
\]
The first factor is at most \(2CE+m^2/2\); the second is at most \(\|P-Q\|_1\), since \(|dP-dQ|\le dP+dQ\). Rearrangement proves (4.7). The right side is increasing in \(m^2\), which gives (4.8). All moments are finite in our finite-outcome application. \(\square\)

### 4.4. Maximal memory at every fixed gap

**Theorem 4.4.** If \(b_h\ge0\), \(\sum_h b_h< \infty\), and \(W(0)=\infty\), then (2.6) holds.

**Proof.** Fix \(L\). Use all \(N\) first-block carriers as writers in the state \(Z=+1\). Choose a fixed integer \(D\) so large that
\[
S_D=\sum_{h\ge1}b_{Dh}\le1/8.
\tag{4.9}
\]
This is possible because \(S_D\le\sum_{h\ge D}b_h\to0\). In the second block, use the positions \(D,2D,\ldots,D\lfloor N/D\rfloor\) as \(|+\rangle\) probes and put the other carriers in \(Z=+1\). The latter create known within-block phases identical in the true and cut experiments; remove these by common local rotations before measuring \(-Y\).

The first block creates the additional probe phase
\[
\theta_{N,k}=4\sum_{h=L+Dk}^{L+Dk+N-1}b_h.
\tag{4.10}
\]
Since \(q_m\to0\), choose a fixed \(k_0\) so that \(4q_{L+Dk}\le1/2\) for \(k\ge k_0\). Discard earlier probe measurement outcomes. Their initial states remain \(|+\rangle\); they are correctly included among the preceding probe populations in (4.1)–(4.4). For the retained probes, \(0\le\theta_{N,k}\le1/2\).

For \(|x|\le1/2\), \(\cos x\ge e^{-x^2}\). Indeed, the derivative of \(\log\cos x+x^2\) is \(2x-\tan x\), nonnegative on \([0,1/2]\), because \(\sec^2x\le\sec^2(1/2)< 2\) there. Hence
\[
D_k\ge d_*:=\exp(-16S_D^2)>0.
\tag{4.11}
\]
Also \(\sin x\ge x/2\) on \([0,1/2]\), for example by integrating \(\cos t\ge1-t^2/2\ge1/2\). Put
\[
c_*=\frac12e^{-2v}d_*,
\qquad
E_N=\sum_{k=k_0}^{\lfloor N/D\rfloor}\theta_{N,k}^2,
\qquad
Z_N=\sum_{k=k_0}^{\lfloor N/D\rfloor}\theta_{N,k}Y_k^{\rm obs}.
\tag{4.12}
\]
The cut experiment has mean zero; the true experiment has mean at least \(c_*E_N\). Both variances are at most \(C_DE_N\) by (4.6). For \(E_N>0\), the classical outcome distance, and thus the output trace distance, is at least
\[
\frac{2c_*^2E_N}{4C_D+c_*^2E_N}.
\tag{4.13}
\]
If \(E_N=0\), use the trivial lower bound \(0\) instead.

It remains to prove \(E_N\to\infty\). The sequence \(q_m^2\) is nonincreasing. Divergence of \(\sum_mq_m^2\) therefore implies divergence along every fixed arithmetic progression: grouping the integers in blocks of length \(D\) shows that convergence of \(\sum_kq_{L+Dk}^2\) would imply convergence of the full tail. Removing finitely many terms preserves divergence. For each fixed \(k\), the sum in (4.10) increases to \(4q_{L+Dk}\) as \(N\to\infty\); its summation range in (4.12) also increases. Monotone convergence gives
\[
E_N\uparrow16\sum_{k\ge k_0}q_{L+Dk}^2=\infty.
\]
The lower bound (4.13) tends to 2, while every channel distance is at most 2. This proves the claimed limit. The input is a product state, and the measurements are local; no entangled reference or adaptive intervention was used. \(\square\)

The proof does not need the response amplitude to be uniformly small. Sparse probes and a discarded finite prefix control the phase visibility even when early response coefficients are large. It does require a nonnegative response tail; arbitrary signs cannot be silently replaced by absolute values in this necessity argument.

## 5. Consequences, endpoints, and noncommuting limits

**Corollary 5.1 (power responses).** For \(b_h=b h^{-\alpha}\), with \(b>0\), \(\alpha>1\), and \(v>2b\zeta(\alpha)\), uniform block decoupling holds if and only if \(\alpha>3/2\). If \(1< \alpha\le3/2\), every fixed gap still has limiting two-block distance 2.

**Proof.** The integral comparison for the decreasing function \(x^{-\alpha}\) gives
\[
\sum_{h\ge m}h^{-\alpha}\sim m^{1-\alpha}/(\alpha-1).
\]
The square series converges exactly when \(2-2\alpha< -1\). Apply Theorem 2.1. For the convergent case, a second integral comparison yields (U23). \(\square\)

**Corollary 5.2 (logarithmic endpoint).** Suppose
\[
b_h\sim b\,h^{-3/2}(\log h)^{-\beta},\qquad b>0,
\tag{5.1}
\]
with finitely many initial terms chosen nonnegative and finite. Then, under \(v>2S\), uniform block decoupling holds exactly when \(\beta>1/2\).

**Proof.** For every fixed real \(\beta\), the comparison function is eventually decreasing. Its integral tail is asymptotic to \(2b\,m^{-1/2}(\log m)^{-\beta}\): differentiation of this candidate tail gives the integrand times \(1+2\beta/\log m\), and an elementary squeeze after choosing \(m\) large proves the ratio limit. The difference between sum and integral is of lower order. Squaring gives \(4b^2/(m(\log m)^{2\beta})\). The substitution \(u=\log x\) shows convergence exactly for \(2\beta>1\), and gives (U24) in that case. Apply Theorem 2.1. \(\square\)

For every response covered by these corollaries, \(b_h\to0\), and the fixed two-use channel distance tends to zero. In the nondecoupling regime, taking the block length unbounded before increasing the gap produces the opposite conclusion. This is a quantified failure of interchanging those limits, not a failure of the two-use calculation.

The criterion does not prove a channel capacity, a quantum computational advantage, or an impossibility of classical simulation. The exact weak-measurement representation used for the upper bound is itself a classical-register representation of the specified complete channel. The operational distinction is between the true sequentially coupled channel and independent bath resets.


## 6. Robustness under colored symmetrized noise

The white real covariance is not necessary for the exact classification. Let \(a_{-h}=a_h\in\mathbb R\), \(a_0=v\), and assume
\[
A_1:=\sum_{h\ge1}|a_h|< \infty,\qquad
V(0):=\sum_{h\ge1}h|a_h|^2< \infty.
\tag{6.1}
\]
For every finite set of active times, assume the real covariance matrix \(A_{ij}=a_{t_j-t_i}\) has a common lower bound \(A\succeq\lambda I\), where
\[
\lambda>2S,\qquad S=\sum_{h\ge1}b_h,\qquad b_h\ge0.
\tag{6.2}
\]
Both conditions in (6.1) are explicit: absolute summability alone does not imply the weighted square condition for an arbitrary sparse sequence. The full Gram matrix is \(G=A+i(T-T^\top)\). Its block cut uses the corresponding principal blocks of \(A\) and \(T\), so \(A_0\succeq\lambda I\) as well.

**Theorem 6.1 (colored-noise classification).** Under (6.1)–(6.2), uniform block decoupling is equivalent to \(W(0)< \infty\). If \(W(0)=\infty\), then \(\delta_{N,2,L}\to2\) for every fixed \(L\). If \(W(0)< \infty\), put
\[
a=\lambda/2,\qquad r=\lambda/2-2S^2/\lambda>0,\qquad
V(L)=\sum_{h>L}(h-L)|a_h|^2.
\tag{6.3}
\]
For every \(N,M,L\),
\[
\begin{split}
\delta_{N,M,L}^2\le (M-1)\bigg[
&\left(\frac4r+\frac1{ar}\right)W(L)\\
&+\frac1{2r^2}
\left(\sqrt{2V(L)}+\frac{2S}{a}\sqrt{W(L)}\right)^2
\bigg].
\end{split}
\tag{6.4}
\]
The universal bound \(\delta\le2\) also applies.

**Proof of sufficiency.** Use the same measurement density (U5), now with \(a=\lambda/2\), and the residual covariance
\[
R=A-aI-a^{-1}T^\top T,\qquad
R_0=A_0-aI-a^{-1}T_0^\top T_0.
\tag{6.5}
\]
They both dominate \(rI\). Integrating the conditional phase distribution with mean \(2T^\top x\) and covariance \(R\) gives exactly
\[
\exp[-d^\top A d/2+i s^\top T d].
\]
The calculation in Section 3 uses a common instrument and positive conditional output operators, including when a reference is retained. Its Gaussian relative-entropy comparison therefore applies without any change to the input quantifiers. With \(C=T-T_0\), \(\Delta A=A-A_0\), and \(\kappa(C)=\|C^\top\|_{\infty\to2}\), it gives
\[
\delta^2\le
\frac4r\kappa(C)^2+\frac{\|C\|_F^2}{ar}
+\frac{\|\Delta A-a^{-1}(T^\top T-T_0^\top T_0)\|_F^2}{2r^2}.
\tag{6.6}
\]
In particular, because \(\|C\|_F\le\kappa(C)\) and
\(\|T^\top T-T_0^\top T_0\|_F\le2S\|C\|_F\),
\[
\delta^2\le
\left(\frac4r+\frac1{ar}\right)\kappa(C)^2+
\frac1{2r^2}\left(\|\Delta A\|_F+\frac{2S}{a}\kappa(C)\right)^2.
\tag{6.7}
\]
The column-tail estimate of Section 3 gives
\(\kappa(C)^2\le(M-1)W(L)\).

For completeness, the real-covariance counting bound is as follows. For one boundary, enlarge the adjacent active sets to the whole integer half-lines on either side of its \(L\) idle sites. At separation \(h>L\), there are \(h-L\) ordered pairs across that boundary. Every actual cross-block pair crosses at least one of the \(M-1\) boundaries; assigning it to any such boundary, then enlarging to these half-lines, only increases a nonnegative sum. Consequently
\[
\|\Delta A\|_F^2
=2\sum_{\substack{i< j\\\text{different blocks}}}|a_{t_j-t_i}|^2
\le 2(M-1)V(L).
\tag{6.8}
\]
This proves (6.4). The tails \(W(L)\) and \(V(L)\) tend to zero when their values at zero are finite; for \(V\), use domination by the summable sequence \(h|a_h|^2\). Thus (1.4) follows.

**Proof of necessity.** Use the writer/probe construction of Section 4. The writers are computational-basis eigenstates, so their difference coordinates vanish. Real cross covariances with writers therefore do not contribute to the reduced probe coherences. The one-point formula remains \(\nu D_j\sin\theta_j\), where \(\nu=e^{-2v}\). For probes spaced by \(D\), let \(d=k-j>0\). Directly expanding the same four flipped-basis terms as in (4.3) gives instead
\[
\mathbb E_\theta[Y_j^{\rm obs}Y_k^{\rm obs}]
=\frac{\nu^2}{2}\left[
e^{4a_{Dd}}\cos(\theta_j-\theta_k)P_-
-e^{-4a_{Dd}}\cos(\theta_j+\theta_k)P_+
\right].
\tag{6.9}
\]
The exponents follow from \(-d^\top A d/2\): opposite flips give \(+4a_{Dd}\), equal flips give \(-4a_{Dd}\). The products \(P_\pm\) are exactly those in (4.4), and the one-point means are unchanged. Since their absolute values are at most one, the additional covariance relative to the white calculation is bounded by
\[
\nu^2(e^{4|a_{Dd}|}-1)
\le4\nu^2e^{4A_1}|a_{Dd}|.
\tag{6.10}
\]
Adding the two directions in each covariance row shows that (4.6) remains valid with
\[
C_D^{\rm col}=1+16S_D^2+8e^{4A_1}A_1.
\tag{6.11}
\]
This constant is independent of the probe count and of the writer phases. The lower mean estimate and the divergent energy \(E_N\) in (4.12) are unchanged. Substitute \(C_D^{\rm col}\) into (4.13) to obtain \(\delta_{N,2,L}\to2\). This proves necessity and the theorem. \(\square\)

For example, a finite-range real covariance with a sufficiently large white diagonal satisfies (6.1)–(6.2). More generally, any absolutely summable real tail with the displayed weighted-square condition and spectral floor is covered. No assertion about all colored baths follows from this theorem.

## 7. A regular positive-frequency vacuum realization

The sampled covariance in the preceding theorems can be realized by a free bosonic bath with a nonnegative spectral density, positive frequencies bounded away from zero, and ordinary finite-duration interactions. The construction is explicit and is restricted to the specified sampled kernel.

Define the continuous \(2\pi\)-periodic functions
\[
f_A(\theta)=v+2\sum_{h\ge1}a_h\cos(h\theta),\qquad
f(\theta)=f_A(\theta)+2\sum_{h\ge1}b_h\sin(h\theta).
\tag{7.1}
\]
For the white case, all \(a_h\) with \(h\ge1\) are zero. Absolute summability makes both series uniformly convergent.

**Lemma 7.1 (spectral floor).** Under the finite-matrix assumption in (6.2), \(f_A(\theta)\ge\lambda\) for every \(\theta\). Therefore \(f(\theta)\ge\lambda-2S>0\). In the white case one can take \(\lambda=v\).

**Proof.** Apply \(A_n\succeq\lambda I\) to the normalized vector
\(n^{-1/2}(1,e^{i\theta},\ldots,e^{i(n-1)\theta})\). Its Rayleigh quotient is
\[
v+2\sum_{h=1}^{n-1}(1-h/n)a_h\cos(h\theta)\ge\lambda.
\]
Absolute summability lets \(n\to\infty\), uniformly in \(\theta\). This proves the first assertion. Bound the sine series below by \(-2S\) for the second. \(\square\)

Let the one-particle bath space be \(L^2([2\pi,4\pi],d\omega)\), with free one-particle Hamiltonian multiplication by \(\omega\). Put
\[
p=\frac18,\qquad
F_p(\omega)=\int_0^p e^{i\omega u}\,du,\qquad
J(\omega)=\frac{f(\omega-2\pi)}{2\pi|F_p(\omega)|^2}
\quad(2\pi\le\omega\le4\pi).
\tag{7.2}
\]
Set \(J=0\) outside this interval. The interval \(\omega p\in[\pi/4,\pi/2]\) contains no zero of \(F_p\), so \(|F_p|\) has a positive minimum on the band. It follows that \(J\) is nonnegative, bounded and integrable and that
\[
\int J(\omega)\,d\omega,\quad
\int\frac{J(\omega)}{\omega}\,d\omega,\quad
\int\frac{J(\omega)}{\omega^2}\,d\omega
\quad\text{are all finite}.
\tag{7.3}
\]
There is no zero-frequency singularity.

**Theorem 7.2 (exact bath realization).** Let \(H_B=d\Gamma(\omega)\) on the symmetric Fock space, initially in vacuum, and \(h(\omega)=\sqrt{J(\omega)}\). A carrier at an integer site \(t_i\) couples through \(Z_i\phi(h)\) during the interval \([t_i,t_i+p]\), with free bath evolution otherwise. No interactions occur at unused sites. The exact complete carrier channel is the channel with stationary Gram kernel
\[
g_0=v,\qquad g_d=a_d+i b_d\quad(d\ge1),\qquad
g_{-d}=\overline{g_d}.
\tag{7.4}
\]

**Proof.** The conditions in (7.3) make the field perturbations \(H_B\pm\phi(h)\) well-defined semibounded Hamiltonians. This can be seen directly by conjugating \(H_B\) with the Weyl displacement associated with \(h/\omega\); the scalar energy shift is finite because \(\|h/\sqrt\omega\|^2< \infty\). In the interaction picture, the integrated field for the \(i\)-th pulse has one-particle vector
\[
v_i(\omega)=\sqrt{J(\omega)}\,e^{i\omega t_i}F_p(\omega).
\tag{7.5}
\]
The field commutator at two times is scalar. Thus the time-ordered exponential during one pulse differs from \(\exp[-iz_i\phi(v_i)]\) only by a scalar phase proportional to \(z_i^2=1\). That common phase cancels from the channel. The pulses do not overlap because \(p< 1\), so their chronological product is exactly the one in (2.2) for channel purposes.

For integer \(d=t_j-t_i\),
\[
\begin{split}
\langle v_i,v_j\rangle
&=\int_{2\pi}^{4\pi}J(\omega)|F_p(\omega)|^2e^{i\omega d}\,d\omega\\
&=\frac1{2\pi}\int_0^{2\pi}f(\theta)e^{id\theta}\,d\theta\\
&=
\begin{cases}
v,&d=0,\\
a_d+i b_d,&d\ge1.
\end{cases}
\end{split}
\tag{7.6}
\]
The second equality uses \(e^{2\pi i d}=1\); the last follows by direct Fourier orthogonality. In particular, the sine term has sign \(+i b_d\) with the inner-product convention used in Section 2. This proves (7.4) and the exact channel statement. \(\square\)

This construction represents an engineered stationary free bath in its zero-temperature vacuum. It does not assert that every continuous-time symmetrized correlation is white: whiteness is only at the integer sampled pulse integrals. The separated rectangular interactions supply external control, and deterministic writers can deposit energy in the bath.

**Proposition 7.3 (writer energy in the white case).** After \(N\) consecutive \(Z=+1\) writer pulses, the bath is a coherent state up to a scalar phase. Its mean boson number is \(Nv\), and its free-bath energy obeys
\[
2\pi Nv\le E_B(N)\le4\pi Nv.
\tag{7.7}
\]

**Proof.** The net displacement vector is \(-i\sum_{i=1}^N v_i\), up to an irrelevant common free rotation. Its squared norm is
\[
\sum_i\|v_i\|^2+2\sum_{i< j}\operatorname{Re}\langle v_i,v_j\rangle=Nv
\]
because the white sampled real off-diagonal covariances vanish. This squared norm equals the mean number in a coherent state. Its energy is the same one-particle integral weighted by \(\omega\in[2\pi,4\pi]\), yielding (7.7). \(\square\)

Every finite experiment therefore has finite energy. The unbounded-\(N\) obstruction permits energy growing linearly with the number of writers. A uniform bound on total deposited bath energy is a different resource constraint and is not covered by (1.4).

## 8. Finite-block errors and the cost of idle time

The exact criterion concerns an order of limits: \(N\) is unbounded before the idle gap is increased. We now give a finite-block estimate and a separate simultaneous-scaling result. This section assumes the white case and
\[
0< S\le1/8,\qquad v>2S.
\tag{8.1}
\]
The upper estimates do not need the small-response condition; it permits a particularly simple lower experiment using every second-block carrier as a probe.

Define the finite cumulative-response energy
\[
W_N(L)=\sum_{j=1}^N
\left(\sum_{h=L+j}^{L+j+N-1}b_h\right)^2.
\tag{8.2}
\]
For fixed \(L\), \(W_N(L)\uparrow W(L)\).

**Theorem 8.1 (finite two-block bracket).** Under (8.1),
\[
\frac{2\eta W_N(L)}{C+\eta W_N(L)}
\le\delta_{N,2,L}
\le\min\{2,K(v,S)\sqrt{W_N(L)}\},
\tag{8.3}
\]
where
\[
C=1+16S^2,\qquad \eta=e^{-4v-32S^2}>0.
\tag{8.4}
\]
Consequently, for a fixed response sequence and fixed noise parameter, along any sequence of finite block-length/gap pairs, \(\delta_{N,2,L}\to0\) if and only if \(W_N(L)\to0\); if \(W_N(L)\to\infty\), then \(\delta_{N,2,L}\to2\). This is not a claim that the upper and lower bounds have the same small-error exponent.

**Proof.** For two blocks, the nonnegative cross matrix has squared column-sum norm exactly \(W_N(L)\), so Theorem U gives the upper bound. Put every first-block carrier in \(Z=+1\) and every second-block carrier in \(|+\rangle\). The probe phases are
\[
\theta_j=4\sum_{h=L+j}^{L+j+N-1}b_h\in[0,1/2].
\]
There is no need for sparse probes or a discarded prefix. The visibility bound is \(D_j\ge e^{-16S^2}\), and the covariance row bound is \(C\). Hence the statistic \(\sum_j\theta_jY_j^{\rm obs}\) has mean at least \(c_*E\) in the true experiment and zero in the cut experiment, where
\[
E=\sum_j\theta_j^2=16W_N(L),\qquad c_*=\tfrac12e^{-2v-16S^2}.
\]
Both variances are at most \(CE\). Formula (4.8) gives
\[
\frac{2c_*^2\,16W_N}{4C+c_*^2\,16W_N}
=\frac{2\eta W_N}{C+\eta W_N},
\]
because \(4c_*^2=\eta\). If \(W_N=0\), the same bound follows directly by continuity or by the upper bound. The function on the lower side is strictly increasing from zero and tends to 2 at infinity. The limiting assertions now follow from both sides. \(\square\)

**Theorem 8.2 (sharp idle-gap scaling for pure powers).** Let
\[
b_h=b h^{-\alpha},\qquad b>0,\qquad
1< \alpha\le3/2,\qquad b\zeta(\alpha)\le1/8,\qquad v>2b\zeta(\alpha).
\tag{8.5}
\]
For any sequence of nonnegative integer gaps \(L_N\), as \(N\to\infty\),
\[
\delta_{N,2,L_N}\longrightarrow0
\quad\Longleftrightarrow\quad
\frac{L_N}{N^{3/(2\alpha)}}\longrightarrow\infty.
\tag{8.6}
\]
If \(L_N/N^{3/(2\alpha)}\to0\), then
\[
\delta_{N,2,L_N}\longrightarrow2.
\tag{8.7}
\]

**Proof.** Monotonicity of the power sequence yields, for all \(N\ge1,L\ge0\),
\[
\frac{b^2N^3}{(L+2N)^{2\alpha}}
\le W_N(L)
\le\frac{b^2N^3}{(L+1)^{2\alpha}}.
\tag{8.8}
\]
Indeed, each of the \(N^2\) summands before squaring lies between
\(b(L+2N)^{-\alpha}\) and \(b(L+1)^{-\alpha}\).
Write \(p_\alpha=3/(2\alpha)\ge1\).
If \(W_N(L_N)\to0\), the lower bound implies
\((L_N+2N)/N^{p_\alpha}\to\infty\); since \(2N/N^{p_\alpha}\le2\), it follows that \(L_N/N^{p_\alpha}\to\infty\).
Conversely, this last condition and the upper bound give \(W_N(L_N)\to0\).
Theorem 8.1 proves (8.6).

For \(1< \alpha< 3/2\), \(p_\alpha>1\), so \(L_N/N^{p_\alpha}\to0\) and \(2N/N^{p_\alpha}\to0\). The lower bound in (8.8) then gives \(W_N(L_N)\to\infty\).
At \(\alpha=3/2\), a stronger lower estimate is needed. Suppose \(L_N=o(N)\).
For integers \(\max\{L_N+1,1\}\le j\le N/4\), put \(m=L_N+j\le2j\le N/2\). The sum in (8.2) contains every \(h=m,\ldots,2m-1\); thus
\[
\left(\sum_{h=m}^{m+N-1}b h^{-3/2}\right)^2
\ge\frac{b^2}{8m}\ge\frac{b^2}{16j}.
\tag{8.9}
\]
The harmonic sum over these \(j\)'s diverges because \(N/(L_N+1)\to\infty\). Therefore \(W_N(L_N)\to\infty\) also at the endpoint. Theorem 8.1 proves (8.7). \(\square\)

When \(L_N/N\to\infty\), all separations in (8.2) are \(L_N(1+o(1))\) uniformly, which also gives the useful quantitative equivalent
\[
W_N(L_N)\sim b^2N^3L_N^{-2\alpha}.
\tag{8.10}
\]
For a fixed nonzero allowed error \(\varepsilon< 2\), (8.3) supplies an explicit necessary condition
\[
W_N(L)\le \frac{\varepsilon C}{\eta(2-\varepsilon)}
\quad\text{whenever }\delta_{N,2,L}\le\varepsilon,
\tag{8.11}
\]
and the sufficient condition \(K(v,S)\sqrt{W_N(L)}\le\varepsilon\).
Their constants and small-error exponents differ; their block-length power law agrees.

**Corollary 8.3 (active-time consequence for pure powers).** Define the active fraction of a repeated block schedule as \(f_N=N/(N+L_N)\).

- Under (8.5), vanishing two-block reset-approximation error implies \(f_N\to0\).
- For \(\alpha>3/2\), \(b>0\), and \(v>2b\zeta(\alpha)\), one may choose \(L_N=\lceil N^\epsilon\rceil\), \(0< \epsilon< 1\), so that \(f_N\to1\) and \(\delta_{N,M,L_N}\to0\) for every fixed finite \(M\).

**Proof.** In the first case, (8.6) implies \(L_N/N\to\infty\), because \(p_\alpha\ge1\). In the second, \(W(0)< \infty\), \(L_N\to\infty\), and \(L_N/N\to0\); apply (2.5). For a fixed finite number of blocks, the actual fraction \(MN/(MN+(M-1)L_N)\) has the same limits. \(\square\)

This corollary concerns the cost of an independent-reset approximation for this scheduling architecture. It is not a zero-capacity theorem: correlated coding, error correction, other controls, different bath-energy constraints, and adaptive protocols have not been ruled out.

**Proposition 8.4 (uniform failure need not imply zero active fraction).** Choose a nonnegative response with
\[
b_h\sim b h^{-3/2}(\log h)^{-1/2},
\]
scale it so that \(S\le1/8\), and take \(v>2S\).
Then \(W(0)=\infty\), but the sequence \(L_N=\lceil N/\log N\rceil\) for \(N\ge3\) satisfies \(\delta_{N,2,L_N}\to0\) and \(f_N\to1\).

**Proof.** Corollary 5.2 gives \(W(0)=\infty\). Its tail calculation gives
\(q_m^2\le C_0/(m\log m)\) for all sufficiently large \(m\).
Since a finite window sum is at most the full tail,
\[
W_N(L_N)\le C_0\sum_{m=L_N+1}^{L_N+N}\frac1{m\log m}
\le C_0\log\frac{\log(L_N+N)}{\log L_N}\longrightarrow0.
\tag{8.12}
\]
The integral bound uses a positive decreasing integrand for large \(N\). Both logarithms are \(\log N+O(\log\log N)\), so their ratio tends to one. Apply (8.3), and note \(L_N/N\to0\). \(\square\)

Thus the pure-power active-fraction transition and the full uniform classification are different statements. The logarithmic endpoint provides a concrete check against interchanging their quantifiers.

## 9. Limitations and further questions

The exact necessity theorem requires nonnegative absolutely summable response. The upper comparison requires a strict uniform noise margin. The colored extension retains both conditions in (6.1). The finite-block lower bracket and pure-power scheduling theorem impose the stated small-response condition. The physical construction is an engineered finite-band zero-temperature bath with finite-duration external control, and writer energy grows with block length. None of these hypotheses is removed.

Necessity for arbitrary sign-changing response, removal of the noise margin, arbitrary bath initializations, adaptive strategy norms, finite-temperature classifications, fixed-total-energy limits, and communication-capacity theorems remain open here. The result is bounded to its explicitly proved class.

Finite matrix, coherent-state, Kraus-integral, and measurement-moment diagnostics accompany the mathematical arguments. They check transcription and convention consistency; they are not universal proofs or numerical solutions of the full diamond-norm optimization. The theoretical results are the written proofs in Sections 2–8.

## References

[1] A. D'Arrigo, G. Benenti and G. Falci, *Quantum capacity of dephasing channels with memory*, New Journal of Physics 9, 310 (2007). DOI: [10.1088/1367-2630/9/9/310](https://doi.org/10.1088/1367-2630/9/9/310). Author version: [quant-ph/0703014v3](https://arxiv.org/pdf/quant-ph/0703014v3).

[2] L. Diósi and L. Ferialdi, *General Non-Markovian Structure of Gaussian Master and Stochastic Schrödinger Equations*, Physical Review Letters 113, 200403 (2014). DOI: [10.1103/PhysRevLett.113.200403](https://doi.org/10.1103/PhysRevLett.113.200403). Author version: [1408.1273](https://arxiv.org/abs/1408.1273).

[3] G. A. Paz-Silva, L. M. Norris and L. Viola, *Multiqubit spectroscopy of Gaussian quantum noise*, Physical Review A 95, 022121 (2017). DOI: [10.1103/PhysRevA.95.022121](https://doi.org/10.1103/PhysRevA.95.022121).

[4] M. Burgelman, N. Wonglakhon, D. N. Bernal-García, G. A. Paz-Silva and L. Viola, *Limitations to Dynamical Error Suppression and Gate-Error Virtualization from Temporally Correlated Nonclassical Noise*, PRX Quantum 6, 010323 (2025). DOI: [10.1103/PRXQuantum.6.010323](https://doi.org/10.1103/PRXQuantum.6.010323). Author version: [2407.04766v2](https://arxiv.org/html/2407.04766v2).

[5] F. Mascherpa, A. Smirne, S. F. Huelga and M. B. Plenio, *Open Systems with Error Bounds: Spin-Boson Model with Spectral Density Variations*, Physical Review Letters 118, 100401 (2017). DOI: [10.1103/PhysRevLett.118.100401](https://doi.org/10.1103/PhysRevLett.118.100401).

[6] K. Liu and J. Lu, *Error Bounds for Open Quantum Systems with Harmonic Bosonic Bath*, Quantum 9, 1896 (2025). DOI: [10.22331/q-2025-10-28-1896](https://doi.org/10.22331/q-2025-10-28-1896). Author version: [2408.04009v3](https://arxiv.org/html/2408.04009v3).

[7] Z. Huang, Y. Zhu, G. Park and L. Lin, *Unified error bounds for perturbations of non-Markovian open quantum systems in Gaussian environments*, arXiv:2411.08741v2. [Author version](https://arxiv.org/html/2411.08741v2). The inspected version is a preprint; no unverified journal status is asserted.

[8] D. Kretschmann and R. F. Werner, *Quantum Channels with Memory*, Physical Review A 72, 062323 (2005). DOI: [10.1103/PhysRevA.72.062323](https://doi.org/10.1103/PhysRevA.72.062323). Author version: [quant-ph/0502106](https://arxiv.org/abs/quant-ph/0502106).
