# Record-limited distillation in rare phase sources: finite-experiment frontiers and fidelity staircases

Research manuscript — 4 December 2026

## Abstract

We study a phase-only entanglement source when a classical helper may retain only a bounded description of the preparation histories. One experiment contains $N$ independent preparations at a source parameter $m$, and always outputs one two-qubit state. The objective is its unconditional overlap with a Bell pair. The helper sees histories but not phase errors, its budget is the logarithm of a fixed message alphabet, and subsequent local operations and classical communication are free. We prove a single-index optimality theorem: under explicit rare-endpoint assumptions, the alphabet needed to identify one preparation is asymptotically sufficient and optimal, even against arbitrary joint history encoders and collective PPT-preserving operations. For geometric-chain roughness, $N=\lfloor a p^{-m}m^{-r}\rfloor$, noninteger $r>0$, and a specified noise regime, the exact limiting fidelity is $(1+e^{-2\alpha\lceil r\rceil})/2$, whereas retaining complete histories permits fidelity tending to one. The proof combines a subunit-endpoint contraction coefficient with fixed-roughness expansions whose parity-dependent coefficients are derived explicitly. A binomial source gives a different, unit-spaced staircase. Away from the critical preparation scale, a uniform finite-experiment converse and an explicit sparse-record construction determine the exponent of the required total record budget. An exact heterogeneous phase-product distillation formula supplies the finite conversion step and yields Gaussian critical fidelity curves under a stated vanishing-third-moment condition. A perfect-flag example shows why that condition matters. The information-contraction, hypothesis-testing, list-decoding, and Clifford methods are established tools; the claims concern their precise optimization for the stated rare-source experiments. The geometric model assumes protected endpoint registers or a stipulated source with the displayed visibility.

## Plain-language summary

Each preparation produces a noisy entangled pair and a history that partly predicts its phase error. Keeping all histories can make many weak pairs useful together. For the rare-source families studied here, compressing those histories into an alphabet large enough to identify only one preparation can impose a strict fidelity ceiling, even when the endpoints use collective quantum processing. The paper identifies conditions under which selecting one suitable pair reaches that ceiling, and proves that every joint history encoder obeys it. Two source families exhibit different staircases as the number of preparations changes by a polynomial factor. The result concerns the retained history description: later distillation communication is free, and the source and endpoint assumptions remain essential.

## Reading route and notation

The main text uses m for the source parameter, N for the number of independent preparations, and C for the natural logarithm of the permitted helper alphabet. Fidelity always means the unconditional overlap with one Bell pair. The phase bias describes the preparation noise; it is distinct from the compressed message that the endpoints actually receive. Entropies measured in bits are explicitly identified in Appendix P.

For the central operational conclusion, read the experiment in Section 1, the finite conversion result in Section 4, and the single-index theorem in Section 6. Section 5 supplies its contraction bound; Sections 7 and 8 verify its assumptions and derive the two staircases. Section 3 gives the uniform joint-encoder converse, Section 9 studies the strict exponential resource regions, and Section 10 explains the two full-record and no-record critical curves. Section 11 lists the unresolved boundaries. Appendix A contains auxiliary finite hashing bounds. Appendix P provides all probability, scalar-compression, and information-rate foundations used by the main proofs.

## 1. Operational experiment, principal conclusions, and prior work

### 1.1 One experiment and one fixed output

For every integer $m\ge1$, let $H_m$ be a classical preparation history and let $V_m=v_m(H_m)\in[0,1]$. Conditional on that history, the endpoints Alice and Charlie receive
$$
 \rho_{V_m}=\frac{1+V_m}{2}\Phi^+
             +\frac{1-V_m}{2}\Phi^-,
 \qquad
 \Phi^\pm=|\Phi^\pm\rangle\langle\Phi^\pm|,
 \quad |\Phi^\pm\rangle=\frac{|00\rangle\pm|11\rangle}{\sqrt2}.
 \tag{F1}
$$
Equivalently, a phase variable $Z\in\{0,1\}$ has conditional probability $\Pr(Z=0\mid H_m)=(1+V_m)/2$. An experiment contains $N$ independent copies of the history and phase source. Independence concerns the preparations before compression. More explicitly, the required channel assumption is
$$
 \Pr(Z^N=z\mid H_m^N=h)=
 \prod_{i=1}^N\frac{1+(-1)^{z_i}v_m(h_i)}2.
$$
Thus $Z_i$ is conditionally independent of the entire recorded history given its visibility, and the helper has no additional variable correlated with the phase beyond this channel. Merely requiring that the history determine $V_m$ and specifying the marginal law of $Z\mid V_m$ would not suffice.

A helper observes $H_m^N$, but observes neither the phase variables $Z^N$ nor any quantum measurement outcome. It applies an arbitrary stochastic encoder $H_m^N\to B$, whose private randomness is independent of phase noise conditional on the complete histories. Both endpoints receive the same retained message. The budget is
$$
 \log|\operatorname{range}B|\le C.
 \tag{F2}
$$
All logarithms in the new main text are natural. Thus $C/\log2$ is the corresponding logarithmic alphabet budget in bits. This is a bound on a fixed alphabet, not an expected code length, message entropy, or mutual information. Selection indices, counts, ages, and failure symbols are included in the alphabet. Public randomness independent of all preparation histories and phase noise is allowed, with (F2) holding for each realization of its seed; the proofs condition on that seed.

After receiving $B$, the endpoints may perform any operation in the stated class. All subsequent LOCC, including phase-syndrome communication, is free. The helper sends no further history information. Other clocks, heralds, and timestamps are not available as uncharged side information. The output always consists of two qubits, and its fidelity means the overlap
$$
 F(\omega)=\operatorname{Tr}(\Phi^+\omega).
 \tag{F3}
$$
It is not the square root of this overlap. A failure branch is assigned a fixed separable state with overlap $1/2$. Consequently a rare successful branch cannot be counted as fidelity one.

Let $F_m^{\mathcal O}(N,C)$ be the supremum of (F3) over all allowed encoders and all deterministic completely positive trace-preserving endpoint maps in the class $\mathcal O$. We use one-way Alice-to-Charlie LOCC, unrestricted LOCC, and PPT-preserving maps. Here PPT-preserving means that every input state with positive partial transpose is mapped to an output state with positive partial transpose. This definition avoids differing conventions about complete PPT preservation. The converse holds for this broad class, and the matching constructions use one-way LOCC. Thus it also holds for any intermediate operation class. The notation $F_m^{\rm full}(N)$ gives both endpoints the complete histories without a record budget. For the independent phase source, Section 4 proves that its optimum agrees from one-way LOCC through PPT-preserving operations, so that operation superscript is suppressed. The state for a finite retained message is
$$
 \omega_B=\sum_b p_b |bb\rangle\langle bb|
       \otimes\sum_{z\in\mathbb F_2^N}P(z\mid b)\Phi_z,
 \qquad
 |\Phi_z\rangle=2^{-N/2}\sum_{x\in\mathbb F_2^N}(-1)^{z\cdot x}|xx\rangle.
 \tag{F4}
$$
The distribution $P(z\mid b)$ need not be a product. Every converse below allows those correlations.

If the histories determine a scalar $Y_m$ and the phase channel depends on histories only through $Y_m$, conditioning the encoder kernel on $Y_m^N$ preserves the joint law of $(Y_m^N,Z^N,B)$. It therefore suffices to work with a scalar stochastic encoder when proving information bounds. This reduction does not give the decoder the uncompressed scalar data.

### 1.2 Geometric-chain source and the main staircase

The principal family is
$$
 X_1,\ldots,X_{m+1}\stackrel{\rm iid}{\sim} p q^j,\quad
 q=1-p,\quad 0< p<1,\qquad
 Y_m=\sum_{i=1}^m|X_i-X_{i+1}|,\quad V_m=e^{-\alpha Y_m},
 \quad \alpha>0.
 \tag{F5}
$$
Both $p$ and $\alpha$ are fixed as $m$ grows. The source is stipulated by (F1), or the endpoint registers are protected so that no additional storage dephasing is introduced. The roughness statistic from the immediate-swapping model does not automatically describe an unprotected stored endpoint pair; the physical distinction is explicit in the repeater literature [N-GCT25]. No claim here concerns all network traffic, imperfect local gates, arbitrary graph networks, finite-key security, or an optimized physical repeater protocol.

Write
$$
 Z_m(t)=\mathbb E e^{-tY_m},\quad
 P(t)=\lim_{m\to\infty}m^{-1}\log Z_m(t),\quad
 c=-\log p,\quad h_2=-P(2\alpha),\quad h_0=-2P(\alpha).
 \tag{F6}
$$
The required spectral properties are recalled in Section 2 and proved in Appendix P. The main critical-scale conclusion is the following exact limit, proved in Section 8. If $h_0>c$, $a>0$, $r>0$ is not an integer, and
$$
 N_m=\lfloor a p^{-m}m^{-r}\rfloor,\qquad C_m=\log(N_m+1),
$$
then
$$
 \lim_{m\to\infty}F_m^{\rm 1\text{-}LOCC}(N_m,C_m)
 =\lim_{m\to\infty}F_m^{\rm PPT}(N_m,C_m)
 =\frac{1+e^{-2\alpha\lceil r\rceil}}2,
 \qquad
 \lim_{m\to\infty}F_m^{\rm full}(N_m)=1.
 \tag{F7}
$$
Only a polynomial prefactor in the number of preparations changes between successive plateaux. The helper budget includes enough messages to identify one of those preparations or report failure. The equality states that arbitrary joint encoders and collective quantum processing cannot asymptotically improve on selecting a suitable single pair at this budget.

The more general single-index theorem in Section 6 isolates the probabilistic assumptions behind (F7). Section 7 proves the fixed-roughness coefficients needed to verify them. The minimum roughness also has a three-point limiting distribution on integer lines $r=K$; that probability statement does not establish an all-encoder fidelity optimum on those lines. Section 9 gives the strict-regime exponential record frontier and its terminal linear coefficient. Section 10 treats full-record and no-record critical Gaussian limits.

### 1.3 Relation to established methods and mathematical foundations

The present results use established theory rather than introducing new general forms of hypothesis testing, information bottleneck coding, or information-spectrum distillation.

| Established input | What is used and what is not claimed anew |
|---|---|
| Rains [N-RAINS01], Theorems 3.1, 3.3, and 6.2 | One-shot PPT fidelity has a semidefinite-program formulation, and maximally correlated states have strong exact asymptotic structure. A separable comparison test and spectral ordering are established ingredients. |
| Regula–Fang–Wang–Gu [N-RFWG19], Theorem 19 | Exact one-shot SDP formulas apply to maximally correlated states under operation relaxations. General LOCC equality is not asserted there; Section 4 establishes a matching one-way construction for the independent phase-product family only. |
| Tomamichel–Berta–Renes [N-TBR16], Section V.B, equations (61)–(63) and the subsequent CSS construction | Finite-block dephasing converses reduce to classical BSC testing, and a classical linear code gives the same entanglement fidelity through parity syndromes. The repetition/testing mechanism used in Section 4 is a specialization of this established connection, with known heterogeneous biases. |
| Fang–Wang–Tomamichel–Duan [N-FWTD19], Propositions 9–10 | Bell mixtures and general maximally correlated states have fixed-source second-order distillation formulas. Their one-shot framework is a close input; a varying source cannot be handled by silently treating a source-dependent remainder as uniform. |
| Buscemi–Datta [N-BD10] | One-shot hashing and information-spectrum methods already address arbitrary resource sequences. Merely allowing $m$ and $N$ to vary together is not a new general coding theory. |
| Wu–Joudeh [N-WJ26], Theorem 3 and Section IX | Finite-code information-bottleneck/helper connections include fixed-size highest-probability lists. The finite-list perspective is therefore a direct comparator, not solely an asymptotic-rate predecessor. |
| Bilocal Clifford distillation [N-JG22] | Syndrome extraction and maximum-likelihood use of Bell probabilities are established techniques, including heterogeneous inputs. The specific analytic optimum in Section 4 is used as a structural specialization. |


The dephasing/BSC correspondence in [N-TBR16] is a particularly direct predecessor: it already gives a finite-block comparison and a constructive classical-to-quantum coding connection, not merely a fixed-source expansion. The independent-bias single-Bell lemma is therefore treated as explicit structural machinery, rather than the principal novelty claim. Recent Petz-recovery bounds [N-CW26] provide one-way achievable performance for a given state and a bounded number of endpoint messages; they do not evaluate the present optimization over hidden-history helper encoders. Recursive dephasing purification [N-ERK26] treats a common dephasing parameter, asymptotic purification, and protocol-specific finite-error round and yield bounds, while finite-block relaying [N-LAL26] and general distillation exponent analyses [N-LLF26] supply further neighboring nonasymptotic frameworks.

The combination of strong data processing and binary-divergence inversion is also established in one-way communication-assisted agreement distillation: Moore and Esposito [N-ME26, Section V-A and Theorem V.2] use Rényi contraction for such converses. Guo [N-GUO26, Theorem 2.1] proves a sharp relation between the mutual information of a binary pair and its fixed-input KL contraction coefficient. These results further delimit the methodological attribution. Their communication and binary-output models differ from the present history-only helper with a fixed alphabet followed by free quantum distillation; the claim here remains the stated matching optimum for that source and resource model.

The contribution evaluated here is the simultaneous optimization of a rare source, a fixed message alphabet, and one unconditional output pair: in particular, the all-encoder single-index converse and its verified fidelity staircases, the explicit critical rare-defect coefficients, and the matching strict-region budget exponents. A general finite-block bound alone does not evaluate these optimizations.

The communication model is also distinct from charging all forward Alice-to-Bob bits, as in limited-forward-communication distillation [N-POL26], and from giving a helper a quantum purification with a freely chosen measurement [N-BD13]. The current helper has classical histories and a fixed retained alphabet; subsequent distillation communication is uncharged. These distinctions are part of the theorem.

Appendix P supplies the mathematical foundations in four parts, using their established equation and theorem labels. Its transfer-operator analysis, scalar quantization results, remote-log-loss frontier, endpoint theorem E1, finite block reduction B7–B8, clipped-variance bound B12–B13, and near-lossless precision laws are background results used here. They are not counted as new conclusions here. In particular, its identity $E_D=N-H_2(Z^N\mid B)$ is an asymptotic yield on repeated copies of an assembled block state; it is not a finite-block Bell-pair count. Sections 3–10 work directly with the single-experiment overlap (F3).

The claims are limited to the stated source families, operation classes, and verified comparisons. No global priority claim or replacement of the cited general theories is asserted.

## 2. Probability and information quantities

For any visibility $V_m\in[0,1]$, write
$$
 \mu_m=\mathbb EV_m,\qquad a_{2,m}=\mathbb EV_m^2,\qquad
 f(v)=\frac{(1+v)\log(1+v)+(1-v)\log(1-v)}2.
 \tag{F8}
$$
Use $0\log0=0$. Then $f(0)=0$, $f(1)=\log2$, $f$ is strictly increasing on $[0,1]$, and
$$
 f'(v)=\operatorname{arctanh}v,\qquad
 f''(v)=\frac1{1-v^2},\qquad
 f(v)=\frac{v^2}2+O(v^4)\quad(v\to0).
 \tag{F9}
$$
For $V_m=e^{-\alpha Y_m}$, define the truncated second moment
$$
 T_m(t)=\mathbb E[V_m^2\,1_{\{Y_m\le t\}}],\qquad t\ge0.
 \tag{F10}
$$

For the geometric chain, put $\pi_i=pq^i$, $u_i=\sqrt{\pi_i}$, and
$$
 K_t(i,j)=\sqrt{\pi_i\pi_j}\,e^{-t|i-j|}.
 \tag{F11}
$$
Appendix P, Part I, Lemmas 4–5 and Part II, Section 4 prove that $K_t$ is compact, has a simple positive leading eigenvalue $\rho(t)$, and
$$
 Z_m(t)=a(t)e^{mP(t)}(1+O(\gamma_t^m)),\qquad
 P(t)=\log\rho(t),\quad a(t)>0,\quad 0<\gamma_t<1.
 \tag{F12}
$$
The estimates are for fixed finite $t$, locally uniform on compact parameter intervals. The pressure is analytic and strictly convex, $P(0)=0$, $P'(t)<0$, and $P''(t)>0$. For $t>0$, $p<\rho(t)<1$; as $t\to\infty$, $\rho(t)\to p$. Thus
$$
 0< h_2<\min\{c,h_0\},\qquad
 2P(\alpha)< P(2\alpha),\qquad P(3\alpha)< P(2\alpha).
 \tag{F13}
$$

Set $s=2\alpha$, $x_s=-P'(s)$, and
$$
 L(x)=\sup_{t\ge0}\{-tx-P(t)\},\qquad 0\le x\le -P'(0).
 \tag{F14}
$$
For $0< x<-P'(0)$, the optimizer $t(x)$ is characterized by $-P'(t(x))=x$, and $L'(x)=-t(x)$. In particular, $L(0)=c$, and
$$
 x\longmapsto L(x)+sx
$$
decreases continuously and strictly from $c$ to $h_2$ on $[0,x_s]$. The inherited tilt argument proves the exact exponential limits
$$
 \frac1m\log\Pr(Y_m\le mx)\longrightarrow-L(x)
 \quad(0< x<-P'(0)),
 \tag{F15}
$$
$$
 \frac1m\log T_m(mx)\longrightarrow-L(x)-sx
 \quad(0< x< x_s).
 \tag{F16}
$$
The two parity peaks in the geometric lattice local limit theorem do not alter these exponential limits or the Gaussian weak limit. Equations (F12)–(F16) are inherited probability inputs; the new fixed-value expansion in Section 7 resolves a different regime, with $Y_m$ bounded as $m$ grows.

## 3. A finite converse for arbitrary joint history descriptions

### Theorem F1: the separable-reference and clipped-moment bounds

For every $m,N$, every encoder satisfying (F2), and every deterministic PPT-preserving endpoint operation, let $F$ be the resulting Bell overlap. If $\mu_m<1$, then
$$
 D(\omega_B\Vert\sigma_B)
   =Nf(\mu_m)+I(Z^N;B),
 \qquad
 \sigma_B=\sum_b p_b|bb\rangle\langle bb|\otimes\tau_N,
 \quad
 \tau_N=2^{-N}\sum_x|xx\rangle\langle xx|.
 \tag{F17}
$$
The state $\sigma_B$ is separable. For every real $t\ge0$, in the exponential-visibility model,
$$
 I(Z^N;B)\le
 \frac{\left(\sqrt{NT_m(t)}
             +e^{-\alpha t}\sqrt{C/2}\right)^2}{1-\mu_m^2}.
 \tag{F18}
$$
For $F\ge1/2$,
$$
 d(F\Vert1/2)=f(2F-1)
 \le Nf(\mu_m)+I(Z^N;B),
 \tag{F19}
$$
where $d$ is binary relative entropy. Consequently
$$
 F\le \frac12+
 \sqrt{\frac12\left[
 Nf(\mu_m)+
 \frac{\left(\sqrt{NT_m(t)}
             +e^{-\alpha t}\sqrt{C/2}\right)^2}{1-\mu_m^2}
 \right]}.
 \tag{F20}
$$
The bound is valid without any factorization assumption on $P(Z^N\mid B)$.

#### Proof

The phase vectors in (F4) are orthonormal, and
$$
 \tau_N=2^{-N}\sum_z\Phi_z.
$$
Thus the commuting flagged states have relative entropy
$$
 D(\omega_B\Vert\sigma_B)
  =N\log2-H(Z^N\mid B).
$$
The unconditioned phase bits are independent with bias $\mu_m$, so subtracting $H(Z^N)$ proves (F17).

For completeness, we spell out the inherited reduction and clipped-variance argument. Put $U_i=(B,Z^{i-1})$. Independence before compression gives
$$
 I(Z^N;B)=\sum_{i=1}^N I(Z_i;U_i).
$$
Conditional phase noise is independent of the encoder, and $Z^{i-1}$ is a garbling of the previous scalar histories. Hence
$$
 \sum_{i=1}^N I(Y_i;U_i)
 \le \sum_{i=1}^N I(Y_i;B,Y^{i-1})
 =I(Y^N;B)\le H(B)\le C.
 \tag{F21}
$$
For histories larger than $Y^N$, first average the encoder kernel conditional on $Y^N$, as in Section 1.1. If $J$ is an independent uniform coordinate and $U=(U_J,J)$, then
$$
 I(Z;U)=I(Z^N;B)/N,\qquad I(Y;U)\le C/N.
$$
For any scalar auxiliary $U-Y-Z$, let $W=\mathbb E[V\mid U]$, $\mu=\mathbb EV$, and $R=I(Y;U)$. Relative entropy bounded by chi-square divergence gives
$$
 I(Z;U)\le \frac{\operatorname{Var}W}{1-\mu^2}.
$$
For any $T(Y)\in[0,a]$, conditional total variation and Pinsker imply
$$
 \operatorname{Var}(\mathbb E[T\mid U])\le a^2R/2.
$$
Split $V=V1_{\{Y\le t\}}+V1_{\{Y>t\}}$. The centered $L^2$ triangle inequality, contraction of conditional expectation, and the last bound give
$$
 \sqrt{\operatorname{Var}W}
 \le \sqrt{\mathbb E[V^2 1_{\{Y\le t\}}]}
          +e^{-\alpha t}\sqrt{R/2}.
$$
These are the preserved B7–B8 and B10–B12 arguments. Apply them to the uniform-coordinate auxiliary and multiply by $N$ to obtain (F18).

The image of $\sigma_B$ is PPT. Any two-qubit PPT state $\zeta$ satisfies
$$
 \operatorname{Tr}(\Phi^+\zeta)
 =\tfrac12\operatorname{Tr}(\mathrm{SWAP}\,\zeta^{T_C})\le\tfrac12,
$$
because $\mathrm{SWAP}\le I$ and $\zeta^{T_C}\ge0$. Data processing of relative entropy under the endpoint map and the two-outcome Bell test therefore gives $D(\omega_B\Vert\sigma_B)\ge d(F\Vert q)$, with $q\le1/2$. For $F\ge1/2$, $d(F\Vert q)\ge d(F\Vert1/2)$, proving (F19). Binary Pinsker gives $d(F\Vert1/2)\ge2(F-1/2)^2$, yielding (F20). If $F<1/2$, that displayed upper bound is automatic. Independent public randomness is handled by conditioning on its seed; the same bound holds for every seed and therefore for the averaged experiment. $\square$

Theorem F1 combines inherited information inequalities with the fidelity target of one actual experiment. It does not equate one-shot distillation with the asymptotic maximally correlated-state yield.

### Lemma F2: fixed-input contraction for every block encoder

Let $\eta_m$ denote the fixed-input KL contraction coefficient of the single-history channel $H_m\to Z$:
$$
 \eta_m=\sup_{\substack{Q\ll P_m\\0< D(Q\Vert P_m)<\infty}}
       \frac{D(QW_m\Vert P_mW_m)}{D(Q\Vert P_m)}.
 \tag{F22}
$$
Here $W_m$ in this formula denotes the binary channel, not a random visibility. For every finite block and every permitted encoder,
$$
 I(Z^N;B)\le\eta_m I(H_m^N;B)\le\eta_m C.
 \tag{F23}
$$

Indeed conditional divergences give $I(Z_i;U_i)\le\eta_m I(H_i;U_i)$. Sum over $i$ and use the history version of (F21). This is the preserved product argument E6, valid for each $N$. Its use below will be for a conditioned source with a subunit visibility endpoint.

## 4. Exact finite conversion of independent known phase biases

For a deterministic known vector $w=(w_1,\ldots,w_N)\in[0,1]^N$, define
$$
 P_w(z)=\prod_{i=1}^N\frac{1+(-1)^{z_i}w_i}{2},\qquad
 \rho_w=\sum_z P_w(z)\Phi_z.
$$
The overlap target and deterministic operations are as in Section 1. Let SEPP denote CPTP maps preserving separability, and let PPTP denote the PPT-preserving class defined there. The following formula is presented as a specialization of established testing and repetition/CSS methods [N-RAINS01, N-TBR16, N-RFWG19]; its explicit one-way realization and all-operator upper bound are recorded because later arguments need a uniform finite statement for heterogeneous inputs.

### 4.1 Exact optimum for one Bell pair from heterogeneous phase noise

#### Theorem M1

For every `N >= 1` and every `w in [0,1]^N`,

$$
 F^*_{1\text{-LOCC}}(\rho_w)
 =F^*_{\mathrm{LOCC}}(\rho_w)
 =F^*_{\mathrm{SEPP}}(\rho_w)
 =F^*_{\mathrm{PPTP}}(\rho_w)
 =\sum_{\{z,\bar z\}}\max\{P_w(z),P_w(\bar z)\}
 =\frac{1+\|P_w-P_{-w}\|_{\mathrm{TV}}}{2},
 \tag{M1}
$$

where `bar z = z + 1^N`, the sum is over the `2^(N-1)` unordered complement pairs, and `P_{-w}(z)=P_w(bar z)`. The one-way operation uses exactly `N-1` phase-parity measurements followed by maximum-likelihood correction of the surviving logical phase.

##### Upper bound by one separable comparison state

The state

$$
 \tau_N=2^{-N}\sum_x|xx\rangle\langle xx|
       =2^{-N}\sum_z\Phi_z
$$

is separable. For any eligible map, let `Q=Lambda^*(Phi_0^(1))`. Complete positivity and trace preservation give `0 <= Q <= I`. Because an output separable or PPT two-qubit state has overlap at most `1/2` with a Bell pair,

$$
 \operatorname{Tr}(Q\tau_N)\le\frac12.
$$

For PPT output, the overlap bound follows directly from

$$
 \operatorname{Tr}(\sigma\Phi_0^{(1)})
 =\frac12\operatorname{Tr}(\sigma^{T_C}\mathrm{SWAP})
 \le\frac12\operatorname{Tr}\sigma^{T_C}=\frac12,
$$

using `sigma^(T_C) >= 0` and `SWAP <= I`. A separable state is PPT, so the same argument covers SEPP. Setting `q_z=< Phi_z|Q|Phi_z>` yields

$$
 0\le q_z\le1,\qquad \sum_zq_z\le2^{N-1}.
$$

Consequently every admissible fidelity is at most the sum of the largest `2^(N-1)` values of `P_w`. This argument does not assume that an optimal quantum test is phase diagonal, and it does not require an SDP sufficiency claim.

If every `w_i < 1`, then

$$
 P_w(z)P_w(\bar z)=4^{-N}\prod_i(1-w_i^2)=:a_w^2.
$$

Each complement pair therefore has its larger value at least `a_w` and its smaller value at most `a_w`. Selecting the larger member from every pair selects a set of largest-half probabilities, allowing arbitrary tie breaking. If some `w_i=1`, every positive-probability vector has its complement at probability zero. There are at most `2^(N-1)` positive-probability vectors, and the same assertion follows directly. This establishes the upper bound in (M1), including all boundary cases.

##### Achievability by a single phase repetition code

Let the invertible binary matrix `A` map

$$
 z\longmapsto Az=(z_1+z_N,\ldots,z_{N-1}+z_N,z_N).
$$

For an invertible binary matrix `L`, the local computational-basis permutation `U_L|x>=|Lx>` obeys

$$
 (U_L\otimes U_L)|\Phi_z\rangle=|\Phi_{L^{-T}z}\rangle.
$$

Take `L=A^{-T}`; bilateral CNOT gates implement this reversible linear map. Measure each of the first `N-1` output pairs in the `X` basis at both laboratories. Their outcome parities reveal the syndrome `(z_i+z_N)_(i< N)`. Alice sends her measurement outcomes to Charlie; Charlie then knows the syndrome and the two compatible phase vectors `z` and `bar z`. He chooses the higher-probability vector using the known reliabilities and corrects the last phase bit locally. The surviving pair has fidelity one precisely when its logical phase was inferred correctly. Averaging over the syndrome gives the complement-pair sum in (M1). The operation has no success/failure postselection.

For `N=1`, there are no measurements and the formula is `(1+w_1)/2`. Zero reliabilities, ties, and perfect reliabilities cause no difficulty. Known negative reliabilities can first be made nonnegative by a local phase flip, if such a convention is desired.

Finally, elementary algebra gives

$$
 \sum_{\{z,\bar z\}}\max\{P_w(z),P_w(\bar z)\}
 =\frac12\left(1+\frac12\sum_z|P_w(z)-P_w(\bar z)|\right),
$$

which is the total-variation expression in (M1).

### 4.2 Conditional-label extension and its exact limitation

Suppose a shared classical record `B=b` makes the `N` phase bits conditionally independent, with known conditional reliabilities `w_i(b)`. Condition on the record, apply Theorem M1, and average:

$$
 F^*=\mathbb E_B\frac{1+\|P_{w(B)}-P_{-w(B)}\|_{\mathrm{TV}}}{2}.
 \tag{M2}
$$

No independence between the random reliabilities themselves is needed for (M2). The record can be countable or standard Borel; there are finitely many phase vectors and syndrome decisions, so lexicographic tie breaking is measurable.

The condition on conditional phase independence is essential. An arbitrary jointly compressed record `B=f(Y^N)` generally introduces conditional phase correlations, and (M2) is then not asserted. For example, a correlated phase distribution `P=(0.4,0.1,0.2,0.3)` on `00,01,10,11` has complement-pair maximum sum `0.6`, whereas its largest-half sum is `0.7`. The product identity used in the proof fails. The one-separable-state upper bound and the general hashing lemma in Appendix A remain valid for such a record.

### 4.3 Uniform finite-block bounds in the total squared visibility

For any fixed vector `w`, the classical affinity is

$$
 A_w:=\sum_z\sqrt{P_w(z)P_{-w}(z)}=\prod_i\sqrt{1-w_i^2}.
$$

The elementary inequalities

$$
 1-\|P-Q\|_{\mathrm{TV}}\le\sum_x\sqrt{P(x)Q(x)},
 \qquad
 \|P-Q\|_{\mathrm{TV}}\le\sqrt{1-\left(\sum_x\sqrt{P(x)Q(x)}\right)^2}
$$

give

$$
 1-\frac{A_w}{2}\le F^*(w)
 \le\frac{1+\sqrt{1-\prod_i(1-w_i^2)}}{2}.
 \tag{M3}
$$

The first inequality follows by comparing `min(p,q)` to `sqrt(pq)` pointwise. The second follows by writing `|p-q|=|sqrt p-sqrt q|(sqrt p+sqrt q)` and applying Cauchy-Schwarz.

#### Corollary M2

Let the random reliabilities `W_1,...,W_N` be independent and available as a shared record, with phases independent conditional on these reliabilities and bias `W_i` in coordinate `i`. Independent scalar records in the source model provide this condition. Set

$$
 q_i=\mathbb E W_i^2,\qquad S=\sum_iq_i.
$$

Then the exact operational optimum satisfies the finite, distribution-independent bounds

$$
 1-\frac12\prod_i\mathbb E\sqrt{1-W_i^2}
 \le F^*
 \le\frac12\left[1+\sqrt{1-\prod_i(1-q_i)}\right]
 \le\frac12+\frac12\sqrt{\min\{S,1\}}.
 \tag{M4}
$$

In particular,

$$
 F^*\ge1-\frac12e^{-S/2}.
 \tag{M5}
$$

For the lower bound use independence and `sqrt(1-x) <= 1-x/2 <= exp(-x/2)`. For the upper bound average (M3), use concavity of the square root and independence, then `1-prod_i(1-q_i) <= sum_i q_i`. All inequalities hold before taking any asymptotic limit.

For any fixed `0< epsilon<1/2`,

$$
 S\ge2\log\frac1{2\epsilon}
 \quad\Longrightarrow\quad
 F^*\ge1-\epsilon.
 \tag{M6}
$$

Conversely `F* >= 1-epsilon` requires

$$
 1-\prod_i(1-q_i)\ge(1-2\epsilon)^2,
$$

and therefore necessarily `S >= (1-2 epsilon)^2`. The universal constants are not claimed sharp. For a triangular family of sources, `S -> 0` forces `F* -> 1/2`, while `S -> infinity` permits fidelity tending to one by the explicit deterministic one-way operation. This is a real one-block result, not a statement about asymptotically many independent repetitions of an already assembled block state.

### 4.4 Application to the retained scalar timing record

For one source with visibility `V_m`, a scalar record `B` gives `W=E[V_m|B]` and squared-visibility resource `q_B=E W^2`. Independent use of the same scalar record over `N` source rounds gives `S=N q_B` exactly.

Thus the complete timing record has `S_full=N E V_m^2`; discarding all timings gives `S_none=N(E V_m)^2`. The inherited strict pressure inequality `2P(alpha)< P(2alpha)` therefore yields distinct one-block Bell-pair sample exponents. The proof and constants above are uniform in the source distribution and hence can be used for arbitrary simultaneous sequences `m,N(m)`.

This corollary does not establish the optimal compression budget over arbitrary joint records. Sections 6, 8, and 9 supply separate all-encoder converses and explicit record constructions.

### 4.5 Exact perfect-flag boundary and the need for a diffuse-visibility hypothesis

Suppose each independent known reliability is a perfect-or-useless flag, `W_i in {0,1}`, with `Pr(W_i=1)=r_i`. On the event that at least one flag is perfect, Theorem M1 has fidelity one. When all flags are zero, the input is separable and its exact optimal Bell fidelity is one half. Consequently

$$
 F^*=1-\frac12\prod_i(1-r_i).
 \tag{M6a}
$$

For identically distributed flags with `r=r_m ->0` and `N r_m ->lambda`, this tends to `1-(1/2)exp(-lambda)`. Thus the resource `S` determines the vanishing/diverging threshold uniformly, but it cannot determine a universal critical curve for all triangular arrays. A Gaussian critical curve needs a diffuse-visibility condition such as `N E W^3 ->0` in addition to `N E W^2 ->lambda`; the perfect-flag example violates that condition. This is an exact finite counterexample to dropping the weak-individual-reliability hypothesis.


## 5. Endpoint contraction below perfect visibility

### Theorem F3: a scaled rare-endpoint coefficient

Fix $b\in(0,1]$ and $c>0$. Let a classical source $H_m$ determine a random visibility $W_m\in[0,b]$. Assume the entire source-to-phase channel is
$$
 \Pr(Z=0\mid H_m=h)=\frac{1+w_m(h)}2;
 \tag{F24}
$$
equivalently, $Z$ is conditionally independent of $H_m$ given $W_m$. Suppose:

1. $\log\Pr(W_m=b)=-cm+o(m)$;
2. for every fixed $a\in(0,b)$, $\limsup_{m\to\infty}m^{-1}\log\Pr(W_m>a)\le-c$;
3. for some $a_2>0$, $\mathbb EW_m^2\le\exp(-a_2m+o(m))$.

Then the fixed-input coefficient (F22) of the complete source channel satisfies
$$
 \boxed{\displaystyle m\eta_m\longrightarrow\frac{f(b)}c.}
 \tag{F25}
$$
This is an explicit scaling extension of the inherited endpoint theorem E1. Its entropy-duality and sub-Gaussian method are not new general SDPI machinery [N-RAG16, N-BK13].

#### Proof: the centered proxy

Put $X_m=W_m/b$, $\nu_m=\mathbb EX_m$, and
$$
 v_m(X)=\sup_{t\ne0}\frac{2}{t^2}
        \log\mathbb E e^{t(X_m-\nu_m)}.
$$
The three hypotheses hold for $X_m$ with endpoint one and the same exponents. We reproduce the uniform proxy estimate to make its use under conditioning explicit:
$$
 m v_m(X)\longrightarrow\frac1{2c},
 \qquad
 v_m(W)=b^2v_m(X).
 \tag{F26}
$$

Choose $0<\gamma< a_2$. Since $X_m-\nu_m$ is centered and bounded in absolute value by one, the elementary exponential remainder gives
$$
 \log\mathbb E e^{t(X_m-\nu_m)}
 \le \tfrac12t^2e^{|t|}\mathbb EX_m^2.
$$
The contribution to $mv_m(X)$ from $|t|\le\gamma m$ tends to zero. For $t\le-\gamma m$, nonnegativity gives
$$
 \frac{2m}{t^2}\log\mathbb E e^{t(X_m-\nu_m)}
 \le\frac{2m\nu_m}{|t|}\le\frac{2\nu_m}{\gamma}\longrightarrow0.
$$
For $t\ge\gamma m$, fix $a\in(0,1)$ and $0<\varepsilon< c$. The upper-tail assumption gives, for all sufficiently large $m$,
$$
 \mathbb E e^{tX_m}\le e^{at}+\exp\{t-(c-\varepsilon)m\}.
$$
After dropping the nonpositive centering term,
$$
 \frac{2m}{t^2}\log\mathbb E e^{t(X_m-\nu_m)}
 \le
 \max\left\{\frac{2a}{\gamma},
       \frac{2m[t-(c-\varepsilon)m]}{t^2}\right\}
 +\frac{2\log2}{\gamma^2m}.
$$
The second quantity inside the maximum is at most $1/[2(c-\varepsilon)]$, since $(t-d)/t^2$ has its positive maximum at $t=2d$. Take the supremum, then $m\to\infty$, $a\downarrow0$, and $\varepsilon\downarrow0$.

For the reverse bound choose $t=2cm$ and retain only $X_m=1$:
$$
 \log\mathbb E e^{t(X_m-\nu_m)}
 \ge -cm+o(m)+2cm(1-\nu_m)=cm+o(m).
$$
The second-moment hypothesis implies $\nu_m\to0$. These estimates prove the first part of (F26); changing variables $t\mapsto bt$ proves the second part exactly.

#### Proof: the binary comparison and KL coefficient

Let $P_w$ be the binary distribution of bias $w$, and let $\mu_m=\mathbb EW_m$. For all sufficiently large $m$, $0\le\mu_m< b$. The Taylor integral of $f$ gives, for every $w\in[0,b]$,
$$
 D(P_w\Vert P_{\mu_m})
 \le A_{\mu_m,b}(w-\mu_m)^2,\qquad
 A_{\mu,b}:=\frac{D(P_b\Vert P_\mu)}{(b-\mu)^2}
 \longrightarrow \frac{f(b)}{b^2}.
 \tag{F27}
$$
Indeed the ratio of the Taylor remainder to $(w-\mu)^2$ is
$$
 \int_0^1(1-r)f''(\mu+r(w-\mu))\,dr.
$$
For $w\ge\mu$ it increases with $w$, since $f''$ increases on $[0,1)$. For $w\le\mu$ it is at most $f''(\mu)/2$, which is no greater than the upper-side endpoint maximum. When $b=1$, the endpoint integral remains finite because the Taylor weight cancels the endpoint singularity.

For any alternative source law $Q\ll P_m$, entropy duality applied to $t(W_m-\mu_m)$ yields
$$
 D(Q\Vert P_m)\ge
 t(\mathbb E_QW_m-\mu_m)-\tfrac12v_m(W)t^2.
$$
Optimizing over real $t$ gives
$$
 D(Q\Vert P_m)\ge
 \frac{(\mathbb E_QW_m-\mu_m)^2}{2v_m(W)}.
$$
Assumption (F24) is used here: the output channel law under $Q$ is exactly $P_{\mathbb E_QW_m}$, including when the source contains more history than $W_m$. Equation (F27) therefore implies
$$
 \eta_m\le2A_{\mu_m,b}v_m(W).
$$
Together with (F26), this gives $\limsup m\eta_m\le f(b)/c$.

For the lower bound take $Q=P_m(\,\cdot\mid W_m=b)$. Its source divergence is $cm+o(m)$, while its output divergence is $D(P_b\Vert P_{\mu_m})\to f(b)$. This proves (F25). $\square$

## 6. A single index is optimal against every record encoder

### Theorem F4: general rare-source single-index optimality

For each $m$, let
$$
 (H_{m,i},V_{m,i},Z_{m,i}),\qquad 1\le i\le N_m,
$$
be independent identically distributed copies of a history/visibility/phase triple. Require $V_{m,i}=v_m(H_{m,i})$ and the complete conditional channel
$$
 \Pr(Z_m^{N_m}=z\mid H_m^{N_m}=h)
 =\prod_{i=1}^{N_m}\frac{1+(-1)^{z_i}v_m(h_i)}2.
$$
The encoder randomization is independent of phase noise conditional on the complete histories. Thus the helper cannot use additional history bits carrying phase information beyond the visibility channel. Fix $b\in(0,1)$ and $c>0$, and suppose
$$
 \log N_m=cm+o(m),\qquad
 N_m\Pr(V_m>b)\longrightarrow0,\qquad
 N_m\Pr(V_m=b)\longrightarrow\infty,
 \tag{F28}
$$
$$
 N_m(\mathbb EV_m)^2\longrightarrow0.
 \tag{F29}
$$
Let $W_m$ have the conditional law of $V_m$ given $V_m\le b$, with the correspondingly conditioned history source and the same conditional phase channel. Assume this source satisfies all three hypotheses of Theorem F3 with endpoint $b$ and exponent $c$.

For the exact budget $C_m=\log(N_m+1)$,
$$
 \boxed{\displaystyle
 F_m^{\rm 1\text{-}LOCC}(N_m,C_m)\longrightarrow\frac{1+b}{2},
 \qquad
 F_m^{\rm PPT}(N_m,C_m)\longrightarrow\frac{1+b}{2},}
 \tag{F30}
$$
$$
 \boxed{\displaystyle F_m^{\rm full}(N_m)\longrightarrow1.}
 \tag{F31}
$$
The supremum in (F30) includes all joint randomized history encoders and all collective endpoint operations of the stated class. It is not restricted to separately labeled pairs. The conclusion also holds for a larger allowed alphabet if $C_m\ge\log(N_m+1)$ and $C_m=cm+o(m)$.

#### Proof of the all-encoder upper bound

Let $A_m$ be the event that every one of the $N_m$ visibilities is at most $b$. By (F28),
$$
 \Pr(A_m^c)\le N_m\Pr(V_m>b)\longrightarrow0.
$$
This is a product conditioning event. Conditional on $A_m$, the histories remain independent copies of their individually conditioned law, the visibilities are independent copies of $W_m$, and the phase channel retains the explicit product form of Section 1.1. An encoder originally using at most $N_m+1$ messages still uses at most that many messages after this conditioning. No extra alphabet is created by the conditioning.

Put $\widetilde\mu_m=\mathbb EW_m$. Since
$$
 \widetilde\mu_m
 \le\frac{\mathbb EV_m}{\Pr(V_m\le b)},\qquad
 \Pr(V_m\le b)\longrightarrow1,
$$
(F29) implies $N_m\widetilde\mu_m^2\to0$, and hence $N_m f(\widetilde\mu_m)\to0$. Apply (F17) and (F23) to the conditional source:
$$
 D(\omega_{B\mid A_m}\Vert\sigma_{B\mid A_m})
 \le N_m f(\widetilde\mu_m)
       +\widetilde\eta_m\log(N_m+1)
 =f(b)+o(1),
 \tag{F32}
$$
where $m\widetilde\eta_m\to f(b)/c$ by Theorem F3. This bound is uniform over the encoder and the endpoint operation; it does not assume conditional phase independence after $B$.

Let $F_{A_m}$ be the overlap achieved on this conditional experiment. If $F_{A_m}\ge1/2$, (F19) yields
$$
 f(2F_{A_m}-1)\le f(b)+o(1).
$$
Strict increase and continuity of $f$ on $[0,1]$ imply
$$
 \limsup F_{A_m}\le(1+b)/2.
$$
Values below $1/2$ already satisfy the desired bound. The exceptional event contributes at most $\Pr(A_m^c)$ to the original overlap, so the same upper limit holds unconditionally and uniformly over all schemes. For the allowed larger-alphabet variant, replace $\log(N_m+1)$ by $C_m=cm+o(m)$ in (F32).

#### Proof of achievability and of the full-record separation

The helper sends the first index $i$ for which $V_{m,i}=b$, or zero if none exists. There are exactly $N_m+1$ possible messages. Its failure probability is
$$
 [1-\Pr(V_m=b)]^{N_m}\longrightarrow0.
$$
On success the endpoints output that physical pair, whose overlap is $(1+b)/2$; on failure they output the fixed separable pair. The channel assumption ensures that selecting an index using histories does not reveal or select a hidden phase variable at a fixed visibility. This is a local output-selection operation and proves the lower bound in (F30).

With complete records,
$$
 N_m\mathbb EV_m^2\ge N_m b^2\Pr(V_m=b)\longrightarrow\infty.
$$
The finite bound (M5) proves (F31). All fidelities are unconditional. $\square$

The exact alphabet in Theorem F4 matters. The relation $C_m/(cm)\to1$, by itself, does not imply that the helper can describe every one of $N_m$ indices. The stated larger-alphabet extension explicitly retains that requirement. The converse is based on the amount of phase information in a jointly compressed record, not on an assumption that a single selected pair must be optimal.

## 7. Fixed-roughness probabilities for the geometric chain

### Theorem F5: fixed-roughness coefficients and exact normalization

Fix `0< p<1` and write `q=1-p`. Let `X_1,...,X_n` be independent with

$$
 \Pr(X_i=a)=p q^a,\qquad a\in\mathbb Z_{\ge0}.
$$

Write `n=m+1` and

$$
 Y_m=\sum_{i=1}^{n-1}|X_i-X_{i+1}|.
$$

For every fixed integer `K>=0`, as `m -> infinity`,

$$
 \boxed{\Pr(Y_m=2K)
 \sim p^{m+1}\frac{m^K}{K!}\left(\frac qp\right)^K,}
 \tag{R1}
$$

$$
 \boxed{\Pr(Y_m=2K+1)
 \sim 2p^{m+1}\frac{m^K}{K!}\left(\frac qp\right)^{K+1}.}
 \tag{R2}
$$

For `K>=1`, each equivalence has relative error `O_{p,K}(1/m)`. This is a fixed-`K` result; no uniformity for growing roughness is asserted. The two boundary formulas are exact for every `m>=0`:

$$
 \Pr(Y_m=0)=\frac{p^{m+1}}{1-q^{m+1}},
 \qquad
 \Pr(Y_m=1)=\frac{2p^{m+1}(q/p)(1-q^m)}{1-q^{m+1}}.
 \tag{R3}
$$

The second formula gives zero at `m=0`, as required.

To establish these statements, define the normalized weight

$$
 A_{n,\ell}:=
 \sum_{\substack{x\in\mathbb Z_{\ge0}^n\\\min_i x_i=0\\
                  \sum_{i< n}|x_i-x_{i+1}|=\ell}}
       q^{\sum_i x_i}.
$$

Subtracting the common minimum `a` is a bijection, does not change the roughness, and reduces the total area by `na`. Thus

$$
 \Pr(Y_{n-1}=\ell)=\frac{p^n}{1-q^n}A_{n,\ell}.
 \tag{R4}
$$

All sums consist of nonnegative terms, so the rearrangement needs no conditional convergence argument.

### 7.1 Positive-block decomposition

Consider a word contributing to `A_{n,ell}`. A **positive block** is a maximal interval of positive coordinates. Because the word has at least one zero, no positive block can contain both endpoints. Let

- `J` be the number of positive blocks touching neither endpoint;
- `b_L` and `b_R`, each zero or one, indicate a positive block at the left and right endpoint, respectively.

There are exactly `J+b_L+b_R` positive blocks and exactly `J+1` nonempty zero blocks. This count is valid for all four endpoint choices; the all-zero word has `J=b_L=b_R=0` and one zero block.

An interior positive block contributes its internal variation plus both jumps to adjacent zeros. Its contribution is an even integer at least two. It equals two exactly when the block is a constant height-one plateau. One way to see the parity is that the path starts and ends at zero, so its total increase equals its total decrease.

A positive block at one endpoint contributes its internal variation and its single jump to the neighboring zero block. Its contribution is an integer at least one. It equals one exactly when the block is a constant height-one plateau.

Consequently

$$
 \ell\ge 2J+b_L+b_R.
 \tag{R5}
$$

For `ell=2K`, one has `J<=K`. Equality is possible only when `b_L=b_R=0` and all `K` interior blocks have height one. For `ell=2K+1`, one again has `J<=K`. If `J=K`, every interior block must have contribution exactly two, and precisely one endpoint block must have contribution one. In particular:

- at even roughness the unique family with the largest placement degree consists of `K` interior height-one plateaus;
- at odd roughness it consists of the same `K` plateaus and one additional height-one plateau at exactly one of the two endpoints.

Every other word contributing to either roughness has `J<=K-1`.

### 7.2 Exact leading-family sums

For integers `n>=1`, `L>=0`, and `K>=0`, set

$$
 B_{n,K}(L)=
 \begin{cases}
 \binom{n-L-1}{K},& n-L\ge K+1,\\
 0,&n-L< K+1.
 \end{cases}
$$

This is the number of compositions of the total zero length `n-L` into `K+1` nonempty zero blocks. The positions of all positive blocks are fixed once their ordered lengths and the zero-block lengths are fixed.

Let `D_{n,ell}` be the total weight of the leading family just classified. Then

$$
 D_{n,2K}
 =\sum_{l_1,\ldots,l_K\ge1}
    q^{l_1+\cdots+l_K}B_{n,K}(l_1+\cdots+l_K),
 \tag{R6}
$$

where the empty sum for `K=0` means `D_{n,0}=1`, and

$$
 D_{n,2K+1}
 =2\sum_{l_0,\ldots,l_K\ge1}
    q^{l_0+\cdots+l_K}B_{n,K}(l_0+\cdots+l_K).
 \tag{R7}
$$

The factor two in (R7) chooses the endpoint. It does not double-count a word because the leading family has exactly one positive endpoint.

These sums can also be written in a form useful for independent finite computation. For `K>=1`,

$$
 D_{n,2K}=
 \sum_{L=K}^{n-K-1}
    \binom{L-1}{K-1}q^L\binom{n-L-1}{K},
 \tag{R8}
$$

and for every `K>=0`,

$$
 D_{n,2K+1}=
 2\sum_{L=K+1}^{n-K-1}
    \binom{L-1}{K}q^L\binom{n-L-1}{K}.
 \tag{R9}
$$

An empty finite sum is zero.

#### Explicit approximation of a leading-family sum

Let `d>=0` be the number of positive plateaus and let `L=l_1+...+l_d`. The total length weight and its first moment are

$$
 W_d:=\sum_{l_1,\ldots,l_d\ge1}q^L=(q/p)^d,
 \qquad
 \sum_{l_1,\ldots,l_d\ge1}Lq^L=\frac dpW_d.
 \tag{R10}
$$

For `d=0`, the conventions are `L=0`, `W_0=1`, and zero first moment. For `K>=1` and all `n>=1,L>=0`,

$$
 0\le\frac{n^K}{K!}-B_{n,K}(L)
 \le\frac{n^{K-1}}{(K-1)!}(L+K).
 \tag{R11}
$$

If `n-L>=K+1`, apply the telescoping product inequality to the `K` numbers `n-L-j`, `1<=j<=K`, each lying between zero and `n`. If `n-L< K+1`, the binomial term is zero and `L+K>=n`, so the stated upper bound still holds.

After summing (R11),

$$
 0\le\frac{W_d n^K}{K!}
       -\sum_{l_1,\ldots,l_d\ge1}q^LB_{n,K}(L)
 \le \frac{W_d n^{K-1}}{(K-1)!}\left(\frac dp+K\right).
 \tag{R12}
$$

Therefore, for `K>=1`,

$$
 D_{n,2K}=\frac{(q/p)^K n^K}{K!}+O_{p,K}(n^{K-1}),
 \tag{R13}
$$

$$
 D_{n,2K+1}=\frac{2(q/p)^{K+1} n^K}{K!}+O_{p,K}(n^{K-1}),
 \tag{R14}
$$

with explicit upper bounds on the absolute errors given by (R12), using `d=K` and twice (R12) with `d=K+1`, respectively.

### 7.3 A uniform finite upper bound on every remaining pattern

It remains to show that the number and weighted lengths of the nonleading positive-block shapes cannot introduce another factor of `n`. The following finite bound supplies that missing step.

Fix `ell>=1`. Every positive coordinate of a min-zero word of roughness `ell` is at most `ell`: connect it along the chain to a zero coordinate and bound the difference by the variation on that path.

Compress any one positive block into its consecutive constant-height runs. If it has `t` such runs, then `t<=ell+1`, because each transition between runs contributes at least one to the total variation. Its successive heights belong to `{1,...,ell}`. Ignoring restrictions on distinct adjacent heights or total variation only enlarges the count. For any fixed height skeleton `a_1,...,a_t`, the weight summed over all positive run lengths is

$$
 \prod_{j=1}^t\sum_{r_j\ge1}q^{a_jr_j}
 =\prod_{j=1}^t\frac{q^{a_j}}{1-q^{a_j}}
 \le(q/p)^t.
$$

Hence the total weight, over every allowable length and shape of one positive block, is at most the finite explicit constant

$$
 C_{\ell,p}:=\sum_{t=1}^{\ell+1}\left(\ell\frac qp\right)^t.
 \tag{R15}
$$

For fixed `J,b_L,b_R`, sum over the `J+b_L+b_R` ordered positive blocks. Their total weight is at most `C_{ell,p}^{J+b_L+b_R}`. Given their total length `L`, the `J+1` zero lengths can be chosen in at most

$$
 B_{n,J}(L)\le n^J/J!
$$

ways. Dropping the exact total-variation constraint and the length cutoff only makes an upper bound larger. Thus the total weight of all nonleading patterns `R_{n,ell}:=A_{n,ell}-D_{n,ell}` satisfies, for `ell` equal to `2K` or `2K+1` with `K>=1`,

$$
 0\le R_{n,\ell}
 \le (1+C_{\ell,p})^2
       \sum_{J=0}^{K-1}\frac{C_{\ell,p}^{J}n^J}{J!}
 \le H_{\ell,p}n^{K-1},
 \tag{R16}
$$

where

$$
 H_{\ell,p}:=(1+C_{\ell,p})^2
            \sum_{J=0}^{K-1}\frac{C_{\ell,p}^J}{J!}<\infty.
$$

The factor `(1+C)^2` sums the four endpoint choices. This upper bound intentionally counts many impossible patterns; that does not weaken the conclusion. It proves the required error order with a finite constant depending only on the fixed `p,ell`.

Combining (R13), (R14), and (R16) yields

$$
 A_{n,2K}=\frac{(q/p)^K n^K}{K!}+O_{p,K}(n^{K-1}),
 \quad
 A_{n,2K+1}=\frac{2(q/p)^{K+1} n^K}{K!}+O_{p,K}(n^{K-1}).
 \tag{R17}
$$

For `K=0` there are no nonleading patterns. The all-zero word is the only min-zero word of roughness zero. At roughness one, exactly one endpoint contains a positive height-one plateau, of length between one and `n-1`. Therefore

$$
 A_{n,0}=1,
 \qquad A_{n,1}=2\sum_{L=1}^{n-1}q^L=2(q/p)(1-q^{n-1}).
$$

Equation (R4) proves (R3). For `K>=1`, use `(1-q^n)^{-1}=1+O_p(q^n)`, `n=m+1`, and `n^K=m^K(1+O_K(1/m))` in (R17) to finish (R1) and (R2).

### Corollary F6: the minimum of many independent chains

The following is a probability corollary only. It does not assert any all-encoder quantum or communication optimum.

For fixed `a>0` and real `r`, let

$$
 N_m=\left\lfloor a p^{-m}m^{-r}\right\rfloor,
 \qquad M_m=\min_{1\le i\le N_m}Y_m^{(i)},
$$

where the chain histories are independent. The integer part has no asymptotic effect because the unrounded quantity grows exponentially.

If `r<0`, then `M_m ->0` in probability. If `K>=1` and `K-1< r< K`, then

$$
 M_m\longrightarrow 2K\quad\text{in probability}.
 \tag{R18}
$$

To see this, for every fixed integer `j>=0`, (R1) and (R2) give

$$
 N_m\Pr(Y_m=2j)
 \sim \frac{a p(q/p)^j}{j!}\,m^{j-r},
 \qquad
 N_m\Pr(Y_m=2j+1)
 \sim \frac{2a q(q/p)^j}{j!}\,m^{j-r}.
 \tag{R19}
$$

For `K-1< r< K`, the union bound makes `Pr(M_m<=2K-1)` tend to zero, while

$$
 \Pr(M_m>2K)
 \le\exp[-N_m\Pr(Y_m=2K)]\longrightarrow0.
$$

At an integer boundary `r=K>=0`, define

$$
 u_K=\frac{a p(q/p)^K}{K!},
 \qquad v_K=\frac{2a q(q/p)^K}{K!}.
$$

Then `M_m` converges in distribution to a variable supported on exactly the three values `2K,2K+1,2K+2`, with respective probabilities

$$
 \boxed{1-e^{-u_K},\qquad
 e^{-u_K}(1-e^{-v_K}),\qquad e^{-(u_K+v_K)}.}
 \tag{R20}
$$

Indeed the expected number of observations below `2K` tends to zero, while the probabilities of no observation at or below `2K` and `2K+1` tend to `exp(-u_K)` and `exp(-u_K-v_K)`. There is at least one observation at `2K+2` with probability tending to one because its expected count diverges and the observations are independent. These statements follow directly from `(1-F_m(t))^{N_m}` and do not need a separate point-process limit theorem.

At `r=0`, the limiting support is `{0,1,2}` with `u_0=ap` and `v_0=2aq`. Retaining the factor `p` in (R19) is essential: the sampling convention is `p^{-m}`, whereas each chain has `m+1` vertices.


## 8. Optimal fidelity staircases

### Theorem F7: the geometric-chain staircase

Fix $0< p<1$, $\alpha>0$, and assume $h_0>c$, with the quantities in (F6). Let $a>0$, let $r>0$ be noninteger, and put $K=\lceil r\rceil$. For
$$
 N_m=\lfloor a p^{-m}m^{-r}\rfloor,\qquad C_m=\log(N_m+1),
$$
every operation class $\mathcal O$ containing one-way LOCC and contained in PPT-preserving maps satisfies
$$
 \boxed{\displaystyle
 \lim_{m\to\infty}F_m^{\mathcal O}(N_m,C_m)
       =\frac{1+e^{-2\alpha K}}2,\qquad
 \lim_{m\to\infty}F_m^{\rm full}(N_m)=1.}
 \tag{F33}
$$

#### Proof

Let $b=e^{-2\alpha K}$. Since $K-1< r< K$, Theorem F5 gives
$$
 N_m\Pr(Y_m<2K)\longrightarrow0,\qquad
 N_m\Pr(Y_m=2K)\longrightarrow\infty.
$$
These are precisely the second and third conditions of (F28). Moreover,
$$
 \log N_m=cm-r\log m+\log a+o(1),\qquad
 N_m(\mathbb EV_m)^2
 =\exp\{(c-h_0)m-r\log m+O(1)\}\longrightarrow0.
$$
It remains to check every hypothesis of Theorem F3 for the individual conditional source $Y_m\mid Y_m\ge2K$, rather than infer them from the minimum alone.

Its conditioning probability tends to one. The endpoint atom $W_m=b$ has logarithm
$$
 -cm+K\log m+O(1).
$$
For any fixed $u\in(0,b)$, the event $W_m>u$ involves only the finitely many integers $2K\le Y_m<-\log u/\alpha$. Equations (R1)–(R2) show that each such event has upper exponential rate at most $-c$. Finally,
$$
 \mathbb EW_m^2
 \le\frac{\mathbb EV_m^2}{\Pr(Y_m\ge2K)}
 =\exp\{-h_2m+O(1)\},
$$
with $h_2>0$. Conditioning on a history event preserves the specified history-to-phase channel. Thus Theorem F4 applies and proves (F33). The full-record separation can also be read directly from
$$
 N_m\mathbb EV_m^2
 =\exp\{(c-h_2)m-r\log m+O(1)\}\longrightarrow\infty,
$$
because $h_2< c$. $\square$

The probability law (R20) on integer $r=K$ is not an extension of Theorem F7. At that boundary $N_m\Pr(Y_m=2K)$ converges to a finite positive value, violating the single-index theorem's diverging-endpoint-count assumption. Choosing the minimum-roughness pair gives a valid lower bound there; it does not establish the optimum over all joint encoders.

### 8.1 An exact-parameter example

The regime $h_0>c$ can be certified without numerically approximating the leading eigenvalue. For the kernel (F11), summing over $d=|i-j|$ gives
$$
\begin{aligned}
 \|K_\alpha\|_{\rm HS}^2
 &=\sum_{i,j\ge0}p^2q^{i+j}e^{-2\alpha|i-j|}\\
 &=\frac{p^2}{1-q^2}
      \left(1+2\sum_{d\ge1}(qe^{-2\alpha})^d\right)\\
 &=\frac{p}{1+q}\,
       \frac{1+qe^{-2\alpha}}{1-qe^{-2\alpha}}.
\end{aligned}
 \tag{F34}
$$
Since $\rho(\alpha)^2\le\|K_\alpha\|_{\rm HS}^2$, the inequality
$$
 e^{-2\alpha}<\frac1{2+q}
$$
is sufficient for $\rho(\alpha)^2< p$, hence for $h_0>c$. Indeed this condition is exactly $(1+qe^{-2\alpha})/(1-qe^{-2\alpha})<1+q$.

Take $p=q=1/2$ and $\alpha=\log2$. Then
$$
 \|K_\alpha\|_{\rm HS}^2=\frac37<\frac12.
$$
For $N_m=\lfloor2^m m^{-r}\rfloor$ and helper alphabet $N_m+1$, the exact limiting overlaps are

| Polynomial deficit | Optimal limiting overlap, from one-way LOCC through PPT-preserving maps |
|---|---:|
| $0< r<1$ | $5/8$ |
| $1< r<2$ | $17/32$ |
| $2< r<3$ | $65/128$ |

For all three sequences, full-record fidelity tends to one. These are exact consequences of (F33) and (F34), not finite-device performance measurements.

### Theorem F8: a unit-spaced staircase for a binomial source

Let $Y_m\sim\operatorname{Binomial}(m,\theta)$, $0<\theta<1$, and let $V_m=e^{-\alpha Y_m}$ with the same phase and helper model. Put
$$
 c_B=-\log(1-\theta),\qquad
 h_{0,B}=-2\log(1-\theta+\theta e^{-\alpha}).
$$
Assume $h_{0,B}>c_B$. For $a>0$, noninteger $r>0$, $K=\lceil r\rceil$, and
$$
 N_m=\lfloor a(1-\theta)^{-m}m^{-r}\rfloor,\qquad
 C_m=\log(N_m+1),
$$
one has, for every operation class between one-way LOCC and PPT-preserving maps,
$$
 \boxed{\displaystyle
 F_m^{\mathcal O}(N_m,C_m)\longrightarrow
          \frac{1+e^{-\alpha K}}2,\qquad
 F_m^{\rm full}(N_m)\longrightarrow1.}
 \tag{F35}
$$

#### Proof

For each fixed integer $k\ge0$,
$$
 \Pr(Y_m=k)=
 (1-\theta)^m\frac{m^k}{k!}
       \left(\frac{\theta}{1-\theta}\right)^k
       (1+O_k(m^{-1})).
 \tag{F36}
$$
This follows by writing $\binom mk=m^k\prod_{j=0}^{k-1}(1-j/m)/k!$; for $k=0$ it is exact. Consequently
$$
 N_m\Pr(Y_m< K)\to0,\qquad N_m\Pr(Y_m=K)\to\infty.
$$
The unlabelled mean satisfies
$$
 \mathbb EV_m=(1-\theta+\theta e^{-\alpha})^m,
$$
so $N_m(\mathbb EV_m)^2\to0$ under the stated strict noise condition.

Condition now on $Y_m\ge K$, whose probability tends to one, and set $b=e^{-\alpha K}$. Its endpoint atom has logarithm $-c_Bm+K\log m+O(1)$. Each fixed positive-visibility upper tail is a finite union of fixed-$k$ events and therefore has upper rate at most $-c_B$, by (F36). The second moment is bounded above by
$$
 \frac{(1-\theta+\theta e^{-2\alpha})^m}{\Pr(Y_m\ge K)},
$$
which decreases exponentially. Thus all assumptions of Theorems F3–F4 hold with $c_B$ and $b$, proving (F35). Alternatively, full-record divergence follows because
$$
 -\log(1-\theta+\theta e^{-2\alpha})< c_B.
$$
$\square$

The binomial fixed-$k$ formula is elementary and is not claimed as new. The operational conclusion is the all-encoder optimality under the same retained-alphabet budget. An interior isolated positive platform costs two units of geometric-path variation, whereas one Bernoulli defect costs one unit in (F36); this explains the different staircase spacing.

## 9. The preparation–length–record frontier away from equality lines

### Theorem F9: strict exponential regimes

For the geometric family, let $N_m$ be positive integers with
$$
 \log N_m=\tau m+o(m),\qquad \tau\ge0.
$$
Assume first
$$
 h_2<\tau<\min\{c,h_0\}.
$$
Let $x_\tau\in(0,x_s)$ be the unique solution of
$$
 L(x_\tau)+sx_\tau=\tau,
$$
and put
$$
 \kappa_*(\tau)=s x_\tau.
 \tag{F37}
$$
For every nonnegative budget sequence $C_m$:

- if $\limsup m^{-1}\log(1+C_m)<\kappa_*(\tau)$, then
  $F_m^{\rm PPT}(N_m,C_m)\to1/2$;
- if $\liminf m^{-1}\log C_m>\kappa_*(\tau)$, then
  $F_m^{\rm 1\text{-}LOCC}(N_m,C_m)\to1$.

For every fixed $0<\varepsilon<1/2$, define
$$
 C_{m,\mathcal O}^{\varepsilon}
 =\inf\{C\ge0:F_m^\mathcal O(N_m,C)\ge1-\varepsilon\}.
$$
Then, for every operation class $\mathcal O$ between one-way LOCC and PPT-preserving maps,
$$
 \boxed{\displaystyle
 \lim_{m\to\infty}\frac1m\log C_{m,\mathcal O}^{\varepsilon}
 =\kappa_*(\tau).}
 \tag{F38}
$$
The quantities are finite and positive for all sufficiently large $m$. The endpoint $\varepsilon=0$ is excluded.

The other strict preparation regimes satisfy:

- if $\tau< h_2$, even complete records give fidelity tending to $1/2$;
- if $\tau>h_0$, no retained record is needed for fidelity tending to one.

#### Proof of the intermediate converse

Choose $x$ strictly between
$\limsup m^{-1}\log(1+C_m)/s$ and $x_\tau$. By (F16),
$$
 NT_m(mx)=\exp\{m[\tau-L(x)-sx]+o(m)\}\longrightarrow0,
$$
because $L(x)+sx>\tau$. The budget choice also gives
$C_m e^{-smx}\to0$. Since $\tau< h_0$,
$$
 N_m f(\mu_m)=\exp\{(\tau-h_0)m+o(m)\}/2\,(1+o(1))
 \longrightarrow0.
$$
Apply (F20) at $t=mx$. Its upper bound tends to $1/2$, uniformly over all joint encoders and all PPT-preserving endpoint maps. Outputting a separable pair gives the matching lower bound.

#### Proof of the intermediate achievability

Choose $x_\tau< x< x_s$ sufficiently close to $x_\tau$ that
$$
 \tau-L(x)<\liminf m^{-1}\log C_m.
$$
Let
$$
 \epsilon_m=\Pr(Y_m\le mx),\qquad
 \ell_m=\lceil2N_m\epsilon_m\rceil.
$$
For all sufficiently large $m$, $\ell_m< N_m$. The helper records every coordinate with $Y_{m,i}\le mx$, including its index and exact integer age. If their total number exceeds $\ell_m$, it sends an overflow symbol. Otherwise it sends the count and the list. The number of possible messages is at most
$$
 1+\sum_{j=0}^{\ell_m}\binom{N_m}{j}(\lfloor mx\rfloor+1)^j.
$$
Consequently the logarithmic alphabet size is at most
$$
 \log(\ell_m+2)+
 \ell_m\,[\log N_m+\log(\lfloor mx\rfloor+1)].
 \tag{F39}
$$
By (F15), this expression has exponential rate $\tau-L(x)$, strictly below the available budget rate.

The count of retained coordinates is binomial with mean $N_m\epsilon_m$, whose exponent $\tau-L(x)>0$. Applying Markov's inequality to its exponential moment at $\log2$ bounds the overflow probability by
$$
 \exp\{-(2\log2-1)N_m\epsilon_m\},
$$
up to an inessential strengthening caused by the integer threshold. In particular overflow tends to zero.

Define the actual squared-visibility sum
$$
 S_m^{\rm act}=\sum_{i=1}^{N_m}
        V_{m,i}^2\,1_{\{Y_{m,i}\le mx\}}.
$$
Equations (F16) and $x>x_\tau$ give
$$
 \mathbb ES_m^{\rm act}
 =N_mT_m(mx)\longrightarrow\infty
$$
exponentially. The summands are independent and lie in $[0,1]$, so
$\operatorname{Var}S_m^{\rm act}\le\mathbb ES_m^{\rm act}$.
Chebyshev therefore implies $S_m^{\rm act}\to\infty$ in probability.

Given a particular nonoverflow record, every selected coordinate has a specified age, and every unselected coordinate has age above the threshold. This is a coordinatewise conditioning event. The selected phases remain independent with known biases. Discard the unselected pairs and apply Theorem M1. Its affinity bound gives conditional overlap at least
$$
 1-\tfrac12\exp(-S_m^{\rm act}/2).
$$
The mean of this error tends to zero by bounded convergence in probability; the overflow branch has vanishing probability and is assigned the separable fallback. The protocol is deterministic one-way LOCC after a fixed-alphabet helper message and proves achievability for the same finite experiment.

Applying the two strict statements to arbitrarily close upper and lower budget exponents proves (F38), for $0<\varepsilon<1/2$. The upper construction is eventually feasible and beats that fixed target. The converse eventually excludes every smaller exponent.

#### Proof of the two remaining strict regimes

If $\tau< h_2$, then $N_m\mathbb EV_m^2\to0$. Even the full-record source has overlap at most $1/2+\tfrac12\sqrt{N_m\mathbb EV_m^2}$ by (M4). Any restricted record can be simulated by a receiver with full records, so it cannot improve this bound.

If $\tau>h_0$, discarding all histories leaves independent pairs with deterministic bias $\mu_m$. Now $N_m\mu_m^2\to\infty$, and (M5) gives overlap tending to one without any retained helper message. $\square$

### Theorem F10: sharp terminal linear cost

Suppose $c<\tau< h_0$. For any sequence of allowed protocols whose unconditional overlap tends to one,
$$
 \liminf_{m\to\infty}\frac{C_m}{cm}\ge1.
 \tag{F40}
$$
Conversely there is an explicit protocol with $C_m=cm+O(\log m)$ and overlap tending to one. Thus coefficient one is sharp. This assertion is about the vanishing-error regime; it does not claim the same coefficient for each fixed nonzero target error.

#### Proof

The endpoint theorem with $b=1$, verified for the geometric source in Appendix P, gives
$$
 m\eta_m\longrightarrow\frac{\log2}{c}.
$$
Since $\tau< h_0$, the unlabelled term $N_mf(\mu_m)$ tends to zero. Equations (F19) and (F23), with $F\to1$, imply
$$
 \log2-o(1)\le\eta_m C_m,
$$
which proves (F40).

Let $a_{0,m}=\Pr(Y_m=0)=p^{m+1}/(1-q^{m+1})$, and inspect only
$$
 M_m=\lceil m/a_{0,m}\rceil
$$
predetermined preparations. Since $\tau>c$, $M_m\le N_m$ eventually. Send the first zero-roughness index among those preparations, or zero if none exists. The logarithmic alphabet size is
$$
 \log(M_m+1)=cm+O(\log m),
$$
and the probability of no perfect pair is at most $e^{-m}$. Selection gives overlap at least $1-\tfrac12e^{-m}$. $\square$

The equality lines $\tau=h_2,h_0,c$, the exact budget exponent $\kappa=\kappa_*(\tau)$, and their subexponential prefactors are not covered by Theorem F9. Theorem F7 resolves a specified portion of $\tau=c$, with noninteger polynomial deficit and an index-sized alphabet. The terminal coefficient proof above requires the strict condition $\tau>c$.

## 10. Critical fidelities with full or discarded records

### Theorem F11: a diffuse triangular-array Gaussian limit

For every $m$, let $V_{m,1},\ldots,V_{m,N_m}$ be independent copies of a visibility $V_m\in[0,1]$, known to both endpoints. Conditional on the entire vector, the phase bits are independent with the corresponding biases, as in (F1). Assume
$$
 N_m\mathbb EV_m^2\longrightarrow\lambda\in(0,\infty),
 \qquad
 N_m\mathbb EV_m^3\longrightarrow0.
 \tag{F41}
$$
Then the optimal single-Bell overlap, under every operation class between one-way LOCC and PPT-preserving maps, converges to
$$
 \boxed{\displaystyle \Phi(\sqrt{\lambda}),}
 \tag{F42}
$$
where $\Phi$ is the standard normal distribution function.

#### Proof

For a deterministic vector with all $v_i<1$, let $\epsilon_i=(-1)^{Z_i}$, so
$\Pr(\epsilon_i=1)=(1+v_i)/2$. The log-likelihood ratio between the two complementary phase laws is
$$
 R=\sum_{i=1}^{N_m}2\operatorname{arctanh}(v_i)\epsilon_i.
$$
Reflection of all phase signs interchanges the two hypotheses. Therefore Theorem M1 gives the conditional optimal success probability
$$
 \Pr(R>0\mid v)+\tfrac12\Pr(R=0\mid v).
 \tag{F43}
$$
For random visibilities, set $S_j=\sum_iV_{m,i}^j$. The assumptions imply
$$
 S_2\longrightarrow\lambda\quad\hbox{in probability},\qquad
 S_3\longrightarrow0\quad\hbox{in probability}.
$$
Indeed $\operatorname{Var}S_2\le N_m\mathbb EV_m^4\le N_m\mathbb EV_m^3\to0$, and Markov's inequality applies to $S_3$. Also
$$
 \Pr(\max_iV_{m,i}>1/2)\le8N_m\mathbb EV_m^3\longrightarrow0.
$$
On the event $\max_i v_i\le1/2$, Taylor expansion with uniform bounded remainders yields
$$
 M_v:=\mathbb E[R\mid v]=2S_2+O(S_4),\qquad
 T_v^2:=\operatorname{Var}(R\mid v)=4S_2+O(S_4),
 \tag{F44}
$$
and the sum of conditional third absolute centered moments is at most a constant times $S_3$. In particular $M_v/T_v\to\sqrt\lambda$ in probability.

The classical Berry–Esseen inequality for independent summands now bounds the conditional distribution-function error by a universal constant times $S_3/T_v^3$, which tends to zero in probability on the event $S_2\ge\lambda/2$. It also bounds the possible mass at zero by twice that distribution-function error, since the Gaussian reference is continuous. Applying this to (F43) gives conditional success $\Phi(\sqrt\lambda)+o(1)$ in probability. The success probability is bounded between zero and one, so averaging proves (F42).

The excluded event containing a visibility $v_i=1$ has probability tending to zero and is handled by the exact finite formula, not by evaluating $\operatorname{arctanh}(1)$. $\square$

### 10.1 Application to the two different geometric sample scales

For complete histories, if $N_m\mathbb EV_m^2\to\lambda$, then
$$
 N_m\mathbb EV_m^3=
 (N_m\mathbb EV_m^2)\,
 \frac{\mathbb EV_m^3}{\mathbb EV_m^2}\longrightarrow0
$$
by (F12) and $P(3\alpha)< P(2\alpha)$. Hence full-record fidelity tends to $\Phi(\sqrt\lambda)$.

Without histories, every retained bias is the deterministic $\mu_m=\mathbb EV_m$. If $N_m\mu_m^2\to\lambda$, then $\mu_m\to0$ and
$N_m\mu_m^3=(N_m\mu_m^2)\mu_m\to0$, so the same curve holds. These critical scales are exponentially different: their exponents are $h_2$ and $h_0$, respectively. They concern one finite experiment along each sequence, not repeated copies of an already assembled block state.

The inequalities (M4)–(M5) also give the endpoints: squared-visibility sum tending to zero forces overlap $1/2$, and a diverging sum permits overlap tending to one. A bounded nonzero sum alone does not determine a universal critical curve.

### 10.2 A rare perfect-flag counterexample

If $V_m\in\{0,1\}$, with $\Pr(V_m=1)=r_m\to0$ and $N_mr_m\to\lambda$, then (M6a) gives
$$
 F_m^{\rm full}(N_m)
 =1-\tfrac12(1-r_m)^{N_m}
 \longrightarrow1-\tfrac12e^{-\lambda}.
 \tag{F45}
$$
Here $N_m\mathbb EV_m^2\to\lambda$, but also
$N_m\mathbb EV_m^3\to\lambda$, so the second condition in (F41) fails. The limit (F45) generally differs from (F42). It describes a finite number of perfect events rather than diffuse weak phase information, and shows why the third-moment hypothesis cannot simply be removed.

## 11. Contribution boundaries and unresolved cases

The all-encoder content of Theorems F4, F7, and F8 is the central distinction from an achievable selection rule. The upper bound conditions on a product truncation event, applies a fixed-input contraction coefficient to every joint retained description, and converts the resulting relative entropy into an unconditional Bell-overlap ceiling. It does not assume that the conditional phases remain independent after the compressed description. The matching rule happens to select one pair. Complete histories can nevertheless support overlap tending to one on the same preparation sequences.

Theorem F9 evaluates a separate strict-regime budget frontier using the inherited clipped-moment inequality. Its finite sparse-record construction and the finite conversion step avoid an unquantified fixed-source coding limit. Theorems F5 and F6 supply the fixed-value roughness coefficients and probability boundaries; their proof does not rely on numerical evidence. Theorem F11 is a classical likelihood-limit consequence of the exact phase-product formula under explicit moment conditions, rather than a new general central-limit or one-shot coding theory.

The following cases remain outside the proved optimum statements:

- the all-encoder optimal fidelity on integer polynomial-deficit lines $r=K$, including $r=0$;
- the exact optimal compressed-record curve when $\kappa=\kappa_*(\tau)$, or the required subexponential prefactor there;
- general equality-line budgets at $\tau=h_2,h_0,c$ beyond the cases explicitly addressed;
- arbitrary correlated phase noise, additional phase information hidden in the observed history, or an adaptive helper receiving quantum outcomes;
- budgets charging all distillation communication, real-time timestamp acquisition, or network delays;
- unprotected endpoint storage, noisy local gates, general repeater-network capacity, or finite-key security.

The complete-record, no-record, and index-record limits are distinct statements with distinct hypotheses. In particular, neither the integer minimum law nor a full-record Gaussian limit determines an arbitrary compressed-record optimum.


## References for the new main text

The references in this section use the prefix N-. Appendix P has a separate bibliography for its foundational results. Version-specific references identify the texts used for the stated comparisons.

[N-GCT25] K. Goodenough, T. Coopmans, and D. Towsley. *On noise in swap ASAP repeater chains: exact analytics, distributions and tight approximations*. Quantum **9**, 1744 (2025). DOI: [10.22331/q-2025-05-15-1744](https://doi.org/10.22331/q-2025-05-15-1744). [Author version, arXiv:2404.07146v5](https://arxiv.org/html/2404.07146v5).

[N-RAINS01] E. M. Rains. *A semidefinite program for distillable entanglement*. IEEE Transactions on Information Theory **47**, 2921–2933 (2001). DOI: [10.1109/18.959270](https://doi.org/10.1109/18.959270). [Author manuscript](https://arxiv.org/pdf/quant-ph/0008047).

[N-RFWG19] B. Regula, K. Fang, X. Wang, and M. Gu. *One-shot entanglement distillation beyond local operations and classical communication*. New Journal of Physics **21**, 103017 (2019). DOI: [10.1088/1367-2630/ab4732](https://doi.org/10.1088/1367-2630/ab4732). [Published text](https://bartoszregula.me/pdf/NJP.21.103017.pdf).

[N-TBR16] M. Tomamichel, M. Berta, and J. M. Renes. *Quantum coding with finite resources*. Nature Communications **7**, 11419 (2016). DOI: [10.1038/ncomms11419](https://doi.org/10.1038/ncomms11419). [Author text, arXiv:1504.04617](https://arxiv.org/pdf/1504.04617). The specific comparison uses Section V.B, equations (61)–(63), and the subsequent linear-code/CSS argument.

[N-FWTD19] K. Fang, X. Wang, M. Tomamichel, and R. Duan. *Non-asymptotic entanglement distillation*. IEEE Transactions on Information Theory **65**(10), 6454–6465 (2019). DOI: [10.1109/TIT.2019.2914688](https://doi.org/10.1109/TIT.2019.2914688). [Author text, arXiv:1706.06221v3](https://arxiv.org/pdf/1706.06221v3).

[N-BD10] F. Buscemi and N. Datta. *Distilling entanglement from arbitrary resources*. Journal of Mathematical Physics **51**, 102201 (2010). DOI: [10.1063/1.3483717](https://doi.org/10.1063/1.3483717). [Author text, arXiv:1006.1896v2](https://arxiv.org/pdf/1006.1896v2). Its root-fidelity convention must be converted when comparing error parameters with the overlap convention (F3).

[N-BD13] F. Buscemi and N. Datta. *General theory of environment-assisted entanglement distillation*. IEEE Transactions on Information Theory **59**(3), 1940–1954 (2013). DOI: [10.1109/TIT.2012.2227673](https://doi.org/10.1109/TIT.2012.2227673). [Author manuscript](https://arxiv.org/pdf/1009.4464).

[N-WJ26] H. Wu and H. Joudeh. *Exponential error bounds for information bottleneck source coding problems*. IEEE Transactions on Information Theory **72**(6), 3597–3620 (2026). DOI: [10.1109/TIT.2026.3684477](https://doi.org/10.1109/TIT.2026.3684477). [Author text, arXiv:2510.08364v2](https://arxiv.org/pdf/2510.08364v2). The finite-code comparison uses Theorem 3 and Section IX.

[N-JG22] S. Jansen, K. Goodenough, S. de Bone, D. Gijswijt, and D. Elkouss. *Enumerating all bilocal Clifford distillation protocols through symmetry reduction*. Quantum **6**, 715 (2022). DOI: [10.22331/q-2022-05-19-715](https://doi.org/10.22331/q-2022-05-19-715). [Journal text](https://quantum-journal.org/papers/q-2022-05-19-715/).

[N-POL26] A. M. Polloreno. *Superadditivity of entanglement distillation with limited forward classical communication*. arXiv:2611.40660v1 (30 November 2026). [Author text](https://arxiv.org/html/2611.40660v1). The charged forward-communication model differs from (F2).

[N-CW26] M. Can and M. M. Wilde. *One-shot entanglement generation and distillation via Petz recovery and binary hypothesis testing*. arXiv:2610.31501v1 (22 October 2026). [Canonical record](https://arxiv.org/abs/2610.31501v1). The comparison uses the full manuscript's Theorem 3.1, Corollary 4.1, Section 7.1, and Appendix E: achievable given-state performance is not an optimization over the present helper records.

[N-ERK26] O. Erkilic et al. *Capacity-achieving entanglement purification protocol for Pauli dephasing channel*. Quantum Science and Technology **11**, 015050 (2026). DOI: [10.1088/2058-9565/ae3ace](https://doi.org/10.1088/2058-9565/ae3ace). [Author text, arXiv:2411.14573v2](https://arxiv.org/pdf/2411.14573v2). The full v2 text treats a common dephasing parameter and recursive purification; it does not impose the history-helper alphabet (F2).

[N-LAL26] Y. Liu, S. Heidari Advary, and C. T. Li. *Nonasymptotic oblivious relaying and variable-length noisy lossy source coding*. IEEE Transactions on Information Theory **72**(7), 4555–4564 (2026). DOI: [10.1109/TIT.2026.3690044](https://doi.org/10.1109/TIT.2026.3690044). [Author text, arXiv:2501.13582v3](https://arxiv.org/pdf/2501.13582v3).

[N-LLF26] Z. Lin, K. Li, and K. Fang. *Exponential analysis for entanglement distillation*. arXiv:2601.10190v1 (15 January 2026). [Version-specific full text](https://arxiv.org/html/2601.10190v1). This citation is to v1; later versions have a different title. Its general testing and exponent framework is a methodological comparator.

[N-RAG16] M. Raginsky. *Strong data processing inequalities and Phi-Sobolev inequalities for discrete channels*. IEEE Transactions on Information Theory **62**(6), 3355–3389 (2016). DOI: [10.1109/TIT.2016.2549542](https://doi.org/10.1109/TIT.2016.2549542). [Author manuscript](https://arxiv.org/pdf/1411.3575).

[N-BK13] D. Berend and A. Kontorovich. *On the concentration of the missing mass*. Electronic Communications in Probability **18**, no. 3, 1–7 (2013). DOI: [10.1214/ECP.v18-2359](https://doi.org/10.1214/ECP.v18-2359). [Author manuscript](https://arxiv.org/pdf/1210.3248).

[N-ME26] R. H. Moore and A. R. Esposito. *Beyond Hypercontractivity: Stronger Communication Converses via Renyi Contraction*. arXiv:2610.13030v1 (9 October 2026). [Canonical record](https://arxiv.org/abs/2610.13030v1). The comparison uses Section V-A and Theorem V.2 on one-way communication-assisted agreement distillation.

[N-GUO26] Q. Guo. *A Sharp Mutual Information Bound for Binary Pairs*. arXiv:2611.02392v2 (1 December 2026; initial submission 2 November 2026). [Canonical record](https://arxiv.org/abs/2611.02392v2). The comparison uses the sharp binary-pair relation in Theorem 2.1 of v2.

## Appendix A. Additional finite hashing statements

These auxiliary statements are standard random-linear-hashing and information-spectrum specializations [N-TBR16, N-BD10, N-FWTD19]. They are included with proofs so that the finite multi-output consequence is available without a fixed-source limiting argument. They are not the principal novelty claim.

### A.1 General phase-distribution hashing lemma for multiple output pairs

The following is a self-contained specialization of classical random linear hashing/source coding and established one-shot entanglement-distillation methods. It is retained as a useful dependency; it should not be marketed as a new general coding theorem.

#### Lemma M3

Let `B` be any shared classical record, and let

$$
 \rho_B=\sum_bP(b)|bb\rangle\langle bb|\otimes
             \sum_zP(z|b)\Phi_z
$$

have an arbitrary conditional phase distribution, including correlations. Define the natural-log likelihood

$$
 L(B,Z)=\log[2^NP(Z|B)].
$$

For every integer `0<=k<=N` and every `gamma>0`, a deterministic one-way LOCC protocol produces `k` Bell pairs with fidelity at least

$$
 F\ge\Pr\{L\ge k\log2+\gamma\}-e^{-\gamma}.
 \tag{M7}
$$

Any SEPP or PPTP protocol producing the same target obeys

$$
 F\le\Pr\{L\ge k\log2-\gamma\}+e^{-\gamma}.
 \tag{M8}
$$

##### Hashing proof of (M7)

Put `r=N-k`. Choose a uniformly random full-rank `r by N` binary matrix `H`. For any distinct `z,z'`, its collision probability is

$$
 \Pr\{Hz=Hz'\}=\frac{2^k-1}{2^N-1}\le2^{-r}.
$$

For each record value, use the candidate set

$$
 T_b=\{z:P(z|b)\ge e^\gamma2^{-r}\},\qquad |T_b|\le e^{-\gamma}2^r.
$$

If the actual phase lies in `T_b`, the union bound shows that the probability of another candidate having the same syndrome is at most `e^(-gamma)`. Complete `H` to an invertible binary phase transformation, implement the associated bilateral linear Clifford, measure and discard the `r` syndrome pairs in the `X` basis, and infer the phase from the surviving candidates. Correcting the inferred logical phase succeeds whenever the complete phase was recovered. Averaging over the code choice gives (M7); at least one full-rank `H` attains the average, so shared random code choice is unnecessary for the existence statement.

##### Comparison-state proof of (M8)

Use

$$
 \sigma_B=\sum_bP(b)|bb\rangle\langle bb|\otimes\tau_N.
$$

This is separable. The classical likelihood ratio of the commuting block states `rho_B,sigma_B` is `exp L`. For the pullback test `Q` of the target projector, `Tr Q sigma_B <= 2^(-k)`. On the event `L < k log2-gamma`, the contribution to `Tr Q rho_B` is at most `e^(-gamma)`; the rest is at most its probability. This proves (M8). No product structure is needed.

### A.2 A uniform exponential hashing bound for independent scalar records

For independent known random reliabilities `W_i`, generate the phase bits independently conditional on the entire reliability vector, with `Pr(Z_i=0|W_1,...,W_N)=(1+W_i)/2`. Then

$$
 L=\sum_i\log[1+(-1)^{Z_i}W_i].
$$

For `0< t<1`, elementary concavity gives

$$
 \frac{(1+w)^{1-t}+(1-w)^{1-t}}2
 \le1-\frac{t(1-t)}2w^2.
 \tag{M9}
$$

Indeed the left side has derivative zero at zero, value one at zero, and second derivative at most `-t(1-t)` on `(0,1)`: the sum of `(1+w)^(-1-t)` and `(1-w)^(-1-t)` is at least two. Continuity covers `w=1`.

After averaging and multiplying independent coordinates,

$$
 \mathbb E e^{-tL}\le\exp[-t(1-t)S/2].
 \tag{M10}
$$

For `0<=b< S/2`, optimize the elementary Markov bound over `t` to obtain

$$
 \Pr\{L\le b\}
 \le\exp\left[-\frac{(S/2-b)^2}{2S}\right].
 \tag{M11}
$$

Combining with (M7), for `b=k log2+gamma< S/2`,

$$
 F\ge1-\exp\left[-\frac{(S/2-k\log2-\gamma)^2}{2S}\right]-e^{-\gamma}.
 \tag{M12}
$$

For example `k=floor(S/(8 log2))` and `gamma=S/8` give

$$
 F\ge1-e^{-S/32}-e^{-S/8}.
 \tag{M13}
$$

When `k=0`, fidelity one is trivial. This multiple-output bound is weaker than (M5) when only one pair is requested, but it shows a simultaneous growing yield once `S` diverges. For weak-visibility families satisfying `E V_m^4/E V_m^2 ->0`, the inherited full-information entropy scale is asymptotic to `S/(2 log2)`; choosing a vanishing relative slack in (M12) recovers that first-order scale whenever `S -> infinity`.


## Appendix P. Mathematical foundations: timing compression and rare-phase information

This appendix contains the complete proofs of the scalar quantization, transfer-operator, information-rate, endpoint-contraction, and near-lossless precision results used in the main text. Equation and theorem labels are local to its four parts. In those parts, $D_n=Y_{n-1}$ and $n=m+1$. References to the Overview within this appendix refer to Section 1 of the present paper, especially the protected-endpoint source model and the distinction between an asymptotic yield on repeated block states and one finite experiment. Statements that no uniform finite-block theorem is asserted concern the foundational results under discussion; Sections 3–10 supply the finite-experiment results of this paper. The scalar early-measurement convention in Part I and the protected-endpoint qualification in Parts II–III retain their stated scopes; the one-pair operational results use the explicit model of Section 1.

### Part I. Scalar baseline and probability inputs

This part develops the scalar model and the probability estimates used in the later parts. Its scalar operational scope is unchanged. The protected-register extension is specified in Section 1 of the main text and Part II of this appendix. Section references within each part refer to that part unless another part is named.

#### 1. Model, operational meaning, and attribution

Fix $0< p<1$, put $q=1-p$, and let $X_1,\ldots,X_n$ be independent with

$$\Pr(X_i=j)=\pi_j=pq^j,\qquad j\in\mathbb N_0.$$

The physical completion slot is $T_i=X_i+1$. We assume parallel generation, deterministic immediate swapping, independent phase noise, ideal gates, no cutoff, and immediate endpoint measurement with later Pauli-frame correction. The mathematical noise statistic is

$$D_n=\sum_{i=1}^{n-1}|X_i-X_{i+1}|,\qquad V_n=e^{-\alpha D_n},\quad \alpha>0. \tag{1}$$

Any factor counting the number or strength of noisy memories is included in $\alpha$. Conditional on the history, the stipulated corrected two-qubit state has phase visibility $V_n$:

$$\rho_v=\frac{1+v}{2}|\Phi^+\rangle\langle\Phi^+|+
\frac{1-v}{2}|\Phi^-\rangle\langle\Phi^-|. \tag{2}$$

We fix the phase-only, zero-bit-error binwise certificate

$$g(v)=1-h_2((1-v)/2),\qquad 0\le v\le1. \tag{3}$$

The repetition limit for key extraction is taken for each fixed chain length. The subsequent limit $n\to\infty$ compares these stipulated asymptotic payoffs across chain lengths. We do not supply a finite-key security proof. In particular, we do not identify (3) with the optimal rate for every quantum extension compatible with a known physical timing process. A protocol with additional state information or a different entropy certificate is outside the comparison.

A label $B$ may be any randomized function of the complete timing vector. It cannot depend on raw key bits, measurement bases, or an additional quantum measurement. For bins of positive probability define

$$J_n(B)=\sum_b\Pr(B=b)g(\mathbb E[V_n\mid B=b]),\quad
J_{n,\infty}=\mathbb E g(V_n). \tag{4}$$

Zero-probability bins contribute zero. All permitted side information used to choose the phase-error bin must be included in $B$. Keeping a public delivery clock or another timestamp as an uncounted extra binning variable would change the problem. The quantity $K$ is the number of output classes used in this stipulated post-processing operation, not the total memory needed to acquire the timestamps, the cost of Pauli-frame messages, or the network's full communication budget.

Let

$$J_{n,K}=\sup_{|\operatorname{range}(B)|\le K}J_n(B),\qquad
M_n=\mathbb E\max_i T_i,\qquad R_{n,K}=J_{n,K}/M_n. \tag{5}$$

We use a supremum and do not assume that an optimizing encoder exists. Ratios of rates equal ratios of payoffs because the physical schedule is unchanged. The elementary bounds $1\le M_n\le n/p$ suffice for all exponential-rate statements below.

The source model, the advantage of keeping noise classes, and the complete-information binning formula are prior work. Goodenough, Coopmans, and Towsley [1] analyze the same path roughness, derive its moment-generating structure, and compare full and absent quality binning. Their main plotted depolarizing payoff differs from the phase-only payoff (3); their noise framework also includes dephasing. Namiki et al. [3] previously analyzed fine versus coarse syndrome information in a different repeater architecture. We claim neither idea as new.

The closest general information-theory comparison is Bhatt et al. [2]. They establish sharp worst-distribution multiplicative information-retention bounds for finite quantizers and distinguish cardinality from entropy constraints. The present candidate increment is a matched, all-encoder label law for the particular long-chain distribution (1), including its parity structure. General scalar quantization, convexity, spectral perturbation, and local limit methods are established tools. No global priority claim follows from the literature search recorded with this draft.

#### 2. Main fixed-noise statement

**Theorem 1 (label cardinality).** Fix $p\in(0,1)$ and $\alpha>0$. There are positive constants $c,C$ and an integer $N$, depending only on these parameters, such that for all $n\ge N$ and all integers $K\ge2$,

$$c\min\left\{\frac{K-1}{\sqrt{n-1}},1\right\}
\le \frac{R_{n,K}}{R_{n,\infty}}
\le C\min\left\{\frac{K}{\sqrt{n-1}},1\right\}. \tag{6}$$

For every fixed desired fraction $\eta\in(0,1)$, the smallest sufficient alphabet has size $\Theta(\sqrt n)$. Consequently the smallest sufficient fixed-length label has $\tfrac12\log_2 n+O(1)$ bits. This is a worst-case fixed-length representation statement. It is not an average-entropy or amortized communication lower bound.

There is a strict distinction at $K=1$. With $\rho(s)$ defined in Section 4,

$$\lim_{n\to\infty}\frac1{n-1}\log
\frac{R_{n,1}}{R_{n,\infty}}
=2\log\rho(\alpha)-\log\rho(2\alpha)<0. \tag{7}$$

For $K=2$, (6) instead gives a polynomial, order-$n^{-1/2}$ fraction. Thus a single binary label preserves the full-label exponential rate, without preserving a fixed positive fraction of its payoff.

#### 3. Two elementary reductions

**Lemma 2 (history reduction).** Every allowed encoder is represented, for purposes of (4), by a stochastic kernel $w_b(k)=\Pr(B=b\mid D_n=k)$. Conversely every such kernel can be realized by an encoder that sees $D_n$ and independent randomness.

*Proof.* The payoff uses the history only through $V_n=e^{-\alpha D_n}$ and the joint law of $(D_n,B)$. Disintegrate on the countable values of $D_n$. An auxiliary uniform random variable realizes any finite or countable collection of conditional probabilities. This is a mathematical encoding model; it does not assert that the whole timing statistic can be acquired at no network cost. $\square$

**Lemma 3 (quadratic comparison).** Put $c_0=(2\log2)^{-1}$. Then

$$g(v)=c_0\sum_{\ell=1}^{\infty}\frac{v^{2\ell}}{\ell(2\ell-1)},\quad
c_0v^2\le g(v)\le v^2,\quad
0\le g(v)-c_0v^2\le(1-c_0)v^4. \tag{8}$$

*Proof.* Twice differentiating (3) gives $g''(v)=1/((1-v^2)\log2)$ on $(-1,1)$. Integrate its nonnegative power series twice, using $g(0)=g'(0)=0$. At $v=1$, monotone convergence and $g(1)=1$ show that the coefficients sum to one. For $\ell\ge2$, $v^{2\ell}\le v^4\le v^2$. $\square$

For any label, define the quadratic payoff

$$S_n(B)=\sum_b\frac{(\mathbb E[V_n\mathbf1_{B=b}])^2}{\Pr(B=b)}. \tag{9}$$

The zero-denominator convention is again zero. Conditional Jensen and (8) imply

$$c_0S_n(B)\le J_n(B)\le S_n(B),\quad
0\le J_n(B)-c_0S_n(B)\le(1-c_0)\mathbb E V_n^4. \tag{10}$$

The last bound is uniform over all finite or countable labels, since
$\sum_b p_b(\mathbb E[V_n\mid b])^4\le\mathbb E V_n^4$.

#### 4. Transfer operator and tilted ages

Write $m=n-1$, $u_j=\sqrt{\pi_j}$, and let $\mathcal K_s$ on $\ell^2(\mathbb N_0)$ have matrix

$$\mathcal K_s(i,j)=u_i u_j e^{-s|i-j|}. \tag{11}$$

For real $s\ge0$ it is compact, self-adjoint, and positivity improving. Expanding the matrix product gives the exact identity

$$Z_n(s):=\mathbb E e^{-sD_n}
=\langle u,\mathcal K_s^m u\rangle. \tag{12}$$

This transfer representation does not replace or invalidate the earlier generating-function representation [1]. It is chosen to control the distribution under an exponential change of measure.

**Lemma 4 (spectral facts).** Let $s\ge0$. There is a simple largest eigenvalue $\rho(s)>0$ with a unit eigenvector $h_s$ whose every coordinate is positive. All other eigenvalues have absolute value strictly less than $\rho(s)$. Put

$$P(s)=\log\rho(s),\quad a(s)=\langle u,h_s\rangle^2.
$$

The functions $P$ and $a$ are real analytic on a neighborhood of every compact subset of $[0,\infty)$. Uniformly on such a set,

$$Z_n(s)=a(s)\rho(s)^m(1+O(\gamma^m)),\qquad 0<\gamma<1. \tag{13}$$

Moreover $P(0)=0$, $P'(s)<0$, and $P''(s)>0$. For $s>0$, $0<\rho(s)<1$.

*Proof.* The squared entries of (11) are dominated by $p^2q^{i+j}$ for $s\ge0$. In a small complex neighborhood they remain dominated by a summable geometric sequence multiplied by any fixed power of $i+j$. Thus $\mathcal K_z$ is a Hilbert--Schmidt analytic family. The kernel $e^{-s|i-j|}$ is positive semidefinite: for $s>0$ it is the covariance kernel of a stationary scalar autoregression with coefficient $e^{-s}$, equivalently its Fourier symbol is $(1-e^{-2s})/(1-2e^{-s}\cos\theta+e^{-2s})>0$. At $s=0$ the operator is $u\otimes u$.

The compact self-adjoint spectral theorem supplies a maximizing eigenvector. Replacing it by its coordinatewise modulus cannot decrease the quadratic form; strict positivity of the matrix implies that a maximizing eigenvector is positive and that two independent maximizers cannot exist. The same triangle-equality argument, including positive diagonal entries, excludes another eigenvalue on the peripheral circle. The corresponding Riesz projection is analytic under a small complex perturbation; compactness of the real parameter set gives uniform contours and a uniform spectral gap. This proves (13). Comparing $\mathcal K_s$ to $u\otimes u$ in the positive eigenvector gives $\rho(s)<1$ for $s>0$.

For the derivative claims define the Doob transition matrix

$$\mathsf P_s(i,j)=\frac{\mathcal K_s(i,j)h_s(j)}{\rho(s)h_s(i)},\qquad
\nu_s(i)=h_s(i)^2. \tag{14}$$

This is a reversible Markov chain, with every transition strictly positive. Multiplication by $h_s$ conjugates its $L^2(\nu_s)$ operator to $\mathcal K_s/\rho(s)$, so it has a spectral gap. The eigenvector equation and Cauchy--Schwarz give $h_s(i)\le u_i/\rho(s)$; consequently the edge increment $f(i,j)=|i-j|$ has finite exponential moments in a neighborhood of zero. Eigenvalue differentiation gives

$$\mu_s:=-P'(s)=\sum_{i,j}\nu_s(i)\mathsf P_s(i,j)|i-j|>0. \tag{15}$$

For completeness, positivity of the variance is checked rather than assumed. Set $b(i)=\mathbb E[f(i,Y)\mid i]-\mu_s$. The spectral gap solves $(I-\mathsf P_s)v=b$ in mean-zero $L^2$. The edge variable

$$\zeta(i,j)=f(i,j)-\mu_s+v(j)-v(i)$$

has zero conditional mean given $i$. Along the stationary chain its sums are martingales, and their difference from the centered additive functional is the $L^2$-bounded endpoint term. Hence the asymptotic variance is $\mathbb E\zeta^2$. Differentiating the spectral expansion of the stationary moment-generating function identifies that variance with $P''(s)$. If it were zero, every positive edge would satisfy $\zeta(i,j)=0$. Taking $i=j$ would give $\mu_s=0$, contradicting (15). Thus $\sigma_s^2:=P''(s)>0$. All estimates are uniform on compact real parameter intervals. $\square$

Define the tilted roughness law

$$Q_{n,s}(k)=\frac{e^{-sk}\Pr(D_n=k)}{Z_n(s)}. \tag{16}$$

Let $J$ be the diagonal sign operator $J_{ii}=(-1)^i$, and define

$$\beta_s=\frac{\langle u,Jh_s\rangle^2}{\langle u,h_s\rangle^2},\qquad 0\le\beta_s<1. \tag{17}$$

The strict inequality follows because the even and odd contributions to $\langle u,h_s\rangle$ are both positive.

#### 5. Local limit theorem with both parity peaks

**Lemma 5 (uniform local limit law).** Fix a finite interval $0\le s\le S$. Uniformly in $s$ and in all integers $k$,

$$\sqrt m\,Q_{n,s}(k)=
\frac{1+(-1)^k\beta_s}{\sqrt{2\pi\sigma_s^2}}
\exp\left(-\frac{(k-m\mu_s)^2}{2m\sigma_s^2}\right)+o(1). \tag{18}$$

In particular there is a common $C_S$ with

$$\sup_k Q_{n,s}(k)\le C_S/\sqrt m. \tag{19}$$

For every fixed $L<\infty$, there are $c_L>0$ and $N_L$ such that

$$|k-m\mu_s|\le L\sqrt m,\quad n\ge N_L
\quad\Longrightarrow\quad Q_{n,s}(k)\ge c_L/\sqrt m. \tag{20}$$

Also $\mathbb E_{Q_{n,s}}D_n=m\mu_s+O(1)$ and $\operatorname{Var}_{Q_{n,s}}D_n=m\sigma_s^2+O(1)$, uniformly in $s$.

*Proof.* The characteristic function is $Z_n(s-i\theta)/Z_n(s)$, with $\theta\in[-\pi,\pi]$. The following check locates every possible peripheral spectral point. Entrywise domination yields $r(\mathcal K_{s-i\theta})\le\rho(s)$. If equality holds, compactness supplies a peripheral eigenvector $z$. Equality in the triangle inequality and pairing with the positive Perron vector imply $|z|$ is proportional to $h_s$, and that for all $i,j$

$$e^{i\theta|i-j|}e^{i\varphi_j}=e^{i\omega}e^{i\varphi_i}.$$

Self-loops force $\omega=0$ modulo $2\pi$. The transitions $0\to1$ and $1\to0$ force $2\theta=0$ modulo $2\pi$. Thus only $0$ and $\pi$ occur. Conversely,

$$\mathcal K_{s-i\pi}=J\mathcal K_sJ, \tag{21}$$

so both points do occur. This is also visible in the exact path identity $D_n\equiv X_1-X_n\pmod2$.

Near zero analytic perturbation gives

$$P(s-i\theta)-P(s)=i\mu_s\theta-\tfrac12\sigma_s^2\theta^2+O(|\theta|^3).$$

The principal projection coefficient tends to $a(s)$. Near $\pi$, (21) gives the identical expansion with coefficient $\langle u,Jh_s\rangle^2$. All errors, spectral gaps, and the positive lower bound on $\sigma_s^2$ are uniform for $s\in[0,S]$. Away from fixed neighborhoods of the two points, compactness of the parameter set and the strict spectral-radius inequality give a common contour of radius less than $\rho(s)$ for the resolvent formula for powers. These parts of the Fourier integral therefore decay geometrically relative to $Z_n(s)$.

In each remaining neighborhood put $t=\theta\sqrt m$, using $\theta-\pi$ for the second neighborhood. The real part of the expansion is bounded by $-c t^2$ for some uniform $c>0$. Dominated convergence in the Fourier integral gives its Gaussian transform. The $L^1$ Fourier error is $o(m^{-1/2})$, independently of $k$, because the remaining oscillatory factor has modulus one. The two half-neighborhoods at the ends of $[-\pi,\pi]$ constitute one full peak. Their inverse-transform factor is $(-1)^k$. This proves (18). Equations (19) and (20) follow from compactness, $\beta_s<1$, and the positive lower and upper bounds on $\sigma_s$. Differentiating (13) twice proves the final moment statements. $\square$

The spectral and martingale strategy is classical; related general limit-theorem frameworks include [5]. Here the proof verifies the kernel, its compactness and moments, and the extra lattice obstruction needed for this particular statistic.

#### 6. A bound for an arbitrary single bin

**Lemma 6 (scalar bin bound).** Let $t>1$ and let $0\le a_k\le M$ for $k\in\mathbb N_0$. Whenever the sums are finite,

$$\frac{(\sum_k a_kt^k)^2}{\sum_k a_kt^{2k}}
\le M\frac{t+1}{t-1}. \tag{22}$$

If both sums are zero the quotient is zero.

*Proof.* For a finite support, the diagonal terms of the numerator are at most $M\sum_k a_kt^{2k}$. For every $j$,

$$\sum_{i< j}a_it^i\le M\frac{t^j-1}{t-1}\le\frac{Mt^j}{t-1}.$$

The two off-diagonal triangles contribute at most $2M/(t-1)$ times the denominator. Truncation and monotone convergence extend the inequality whenever the denominator is finite. No interval or monotonicity assumption on the support is used. $\square$

Apply the lemma with $s=2\alpha$, $t=e^\alpha$, and
$a_k=Q_{n,2\alpha}(k)w_b(k)$. Direct substitution into (9) yields

$$\frac{S_n(B)}{Z_n(2\alpha)}
=\sum_b\frac{(\sum_k a_kt^k)^2}{\sum_k a_kt^{2k}}. \tag{23}$$

The denominators are finite because they equal $\Pr(B=b)/Z_n(2\alpha)$. Thus every label contributes at most

$$\left(\sup_k Q_{n,2\alpha}(k)\right)\coth(\alpha/2). \tag{24}$$

This is an all-encoder converse for the stated payoff: disconnected bins, arbitrary functions of the full history, and encoder randomization are included.

#### 7. Proof of Theorem 1

For the upper bound, combine (10), (19), and (24), and use
$J_{n,\infty}\ge c_0Z_n(2\alpha)$. Jensen also gives the bound one on the ratio. These imply the right side of (6).

For a lower bound, select $K-1$ consecutive integer values nearest $m\mu_{2\alpha}$, or just $\lfloor\sqrt m\rfloor$ of them if $K-1$ is larger. Give each selected value its own label; use the last label for all remaining outcomes. On a singleton the quadratic contribution in (23) is exactly its $Q_{n,2\alpha}$ mass. By (20), the selected values have total tilted mass at least a constant times $\min\{(K-1)/\sqrt m,1\}$. Since $J_n(B)\ge c_0S_n(B)$ and $J_{n,\infty}\le Z_n(2\alpha)$, this proves the left side of (6).

To obtain any specified fraction $\eta<1$, rather than merely an unspecified positive fraction, take all integer values in $[m\mu_{2\alpha}-L\sqrt m,m\mu_{2\alpha}+L\sqrt m]$. Chebyshev's inequality and the moment part of Lemma 5 let its tilted mass exceed any prescribed $\eta'<1$ by choosing $L$. Strict monotonicity of $\rho$ gives

$$Z_n(4\alpha)/Z_n(2\alpha)\longrightarrow0.$$

Equation (8) then gives $J_{n,\infty}=c_0Z_n(2\alpha)(1+o(1))$. The singleton contributions retain at least their tilted mass times $c_0Z_n(2\alpha)$; choose $\eta'>\eta$. This construction uses $O_\eta(\sqrt n)$ labels and proves the fixed-fraction sufficiency. The converse follows from the upper bound.

Finally, $J_{n,1}=g(Z_n(\alpha))$ and (13), (8) give

$$\frac{J_{n,1}}{J_{n,\infty}}
=\frac{a(\alpha)^2}{a(2\alpha)}
\left(\frac{\rho(\alpha)^2}{\rho(2\alpha)}\right)^m(1+o(1)). \tag{25}$$

Strict convexity of $P$, with $P(0)=0$, makes the parenthesized base strictly smaller than one. This proves (7). $\square$


#### 8. Uniform memory scale and the unlabelled crossover

The fixed-noise result does not remain uniform if noise is allowed to vanish. The relevant scale is the spread of log visibility, not the mean accumulated age.

**Theorem 7 (uniform alphabet law).** Fix $p\in(0,1)$ and $A<\infty$. There are $c,C>0$ and $N$ such that, simultaneously for all $n\ge N$, $0<\alpha\le A$, and integers $K\ge2$,

$$c\min\left\{\frac{K-1}{1+\alpha\sqrt m},1\right\}
\le\frac{J_{n,K}}{J_{n,\infty}}
\le C\min\left\{\frac{K}{1+\alpha\sqrt m},1\right\},\qquad m=n-1. \tag{26}$$

For every fixed $\eta\in(0,1)$ a fraction $\eta$ is attainable with at most $C_\eta(1+\alpha\sqrt m)$ labels. Together with the upper bound, the smallest sufficient alphabet is $\Theta_\eta(1+\alpha\sqrt m)$, with the possibility of a single label when its payoff already exceeds the target. The assertion concerns the least integer alphabet size; it does not require $K\ge2$ for that final interpretation.

*Proof.* Apply Lemma 5 on $[0,2A]$. By (24), the quadratic-payoff ratio is at most $C K\coth(\alpha/2)/\sqrt m$. On $(0,A]$, $\alpha\coth(\alpha/2)$ is bounded. Combine this with the trivial upper bound one and (10). If $\alpha\sqrt m\le1$, the desired upper bound follows directly from $K\ge2$; otherwise $1+\alpha\sqrt m$ and $\alpha\sqrt m$ are comparable.

For the lower bound put $\ell=\max\{1,\lfloor1/\alpha\rfloor\}$. Select a consecutive central interval of integer ages, centered at $m\mu_{2\alpha}$, of length

$$L=\min\{(K-1)\ell,\lfloor\sqrt m\rfloor\}.$$

For all sufficiently large $m$, uniformly in the noise parameter, this interval lies in $\mathbb N_0$, since $\inf_{s\in[0,2A]}\mu_s>0$. Divide it into at most $K-1$ intervals of length at most $\ell$, and use one residual label. In any chosen interval, $t^k$ varies by a factor at most $e^{\alpha\ell}\le e^{\max\{1,A\}}$. If its tilted mass is $Q_b$, its contribution in (23) is at least $e^{-2\max\{1,A\}}Q_b$. By (20), total selected mass is at least $c\min\{(K-1)\ell/\sqrt m,1\}$. The inequalities $\ell\ge1/(2\alpha)$ and (10) finish (26).

We justify the stronger specified-fraction claim without using a nonuniform quadratic approximation. The positive continuous function $h(v)=g(v)/v^2$, extended by $h(0)=c_0$, is uniformly continuous and bounded away from zero on $[0,1]$. Therefore

$$\lim_{\delta\downarrow0}\inf_{0< v\le1}
\frac{g(e^{-\delta}v)}{g(v)}=1. \tag{27}$$

Indeed the quotient is $e^{-2\delta}h(e^{-\delta}v)/h(v)$ and converges uniformly to one. For every $\varepsilon>0$, a bin whose positive visibilities vary by at most $e^\delta$ consequently loses at most an $\varepsilon$ fraction of its individual $g$ payoffs when $\delta$ is sufficiently small: its mean is at least $e^{-\delta}$ times every member, and $g$ is increasing. This also covers visibilities approaching one.

Choose a tilted central window of length $O_\eta(\sqrt m)$ whose complement has $Q_{n,2\alpha}$ mass at most $\varepsilon$. This is uniform by Lemma 5 and Chebyshev. Since $g(v)\le v^2$ and $J_{n,\infty}\ge c_0 Z_n(2\alpha)$, the fraction of the full payoff outside this window is at most $\varepsilon/c_0$. Divide the window into bins whose integer-age diameter is at most $\delta/\alpha$. If $\delta/\alpha<1$, use singletons. This requires $O_\eta(1+\alpha\sqrt m)$ bins, with constants allowed to depend on $A$ and $\eta$, plus a residual bin. The within-bin loss and the window loss can be chosen to sum to less than $1-\eta$. This proves the claim. $\square$

The distribution-free part of this proof is worth isolating: any nonnegative integer variable whose $2\alpha$-tilted law has maximum atom at most $M$ obeys the all-encoder upper bound $J_K/J_\infty\le c_0^{-1} K M\coth(\alpha/2)$. Any union of at most $K-1$ intervals of log-visibility diameter at most $\delta$ gives a lower bound $c_0 e^{-2\delta}$ times its tilted mass, using one further residual label. These statements require neither a Markov model nor an optimal-threshold assumption.

**Theorem 8 (unlabelled crossover).** Let $p\in(0,1)$ be fixed. At zero tilt,

$$\mu_0=\frac{2q}{1-q^2},\qquad
\sigma_0^2=\frac{4q(q^4+3q^2+1)}{(1-q)^2(1+q)^2(1+q+q^2)}. \tag{28}$$

If $\alpha_n\sqrt m\to a\in[0,\infty)$, then

$$\frac{J_{n,1}}{J_{n,\infty}}\longrightarrow
\exp(-\sigma_0^2a^2). \tag{29}$$

If $\alpha_n\to0$ but $m\alpha_n^2\to\infty$, then

$$\frac{\log(J_{n,1}/J_{n,\infty})}{m\alpha_n^2}
\longrightarrow-\sigma_0^2. \tag{30}$$

*Proof.* The sequence $|X_i-X_{i+1}|$ is one-dependent at zero tilt. For $Y\sim\pi$, write

$$b(y)=\mathbb E|X-y|=y-\frac qp+\frac{2q^{y+1}}p.$$

Consequently $\sigma_0^2=\operatorname{Var}|X-Y|+2\operatorname{Var}b(Y)$. Summing the geometric series for $Y$, $Y^2$, $q^Y$, $Yq^Y$, and $q^{2Y}$ gives (28). This also verifies directly the variance appearing in the pressure expansion.

As $\alpha\to0$, analyticity gives

$$2P(\alpha)-P(2\alpha)=-\sigma_0^2\alpha^2+O(\alpha^3),\quad a(\alpha)\to1. \tag{31}$$

If $m\alpha_n\to\infty$, then uniformly in a sufficiently small noise interval,

$$Z_n(4\alpha_n)/Z_n(2\alpha_n)\to0,$$

because $P(4\alpha)-P(2\alpha)=-2\mu_0\alpha+O(\alpha^2)$. Equations (8), (13), and (31) therefore prove (29) for $a>0$, prove (30), and prove (29) for $a=0$ whenever $m\alpha_n\to\infty$.

The remaining zero-crossover subsequences have $m\alpha_n$ bounded. The zero-tilt variance bound gives $\alpha_n(D_n-m\mu_0)\to0$ in $L^2$. Along any further subsequence with $m\alpha_n\to b<\infty$, bounded convergence gives both $g(\mathbb EV_n)$ and $\mathbb E g(V_n)$ converging to the same strictly positive $g(e^{-b\mu_0})$. Their ratio tends to one. Every subsequence admits one of these two treatments, completing $a=0$. $\square$

Equation (29) describes a relative-payoff crossover. It is not a claim of nonvanishing absolute key throughput. For example, at $\alpha_n$ of order $n^{-1/2}$ the mean log visibility is still of order $-\sqrt n$. To keep the noiseless certificate bounded away from zero as the chain grows, a much longer memory scale may be needed; no improvement of the ratio removes that requirement.

#### 9. The exact label-entropy exponent

Cardinality and Shannon entropy answer different resource questions. We now permit any finite or countable output alphabet, while continuing to restrict the encoder to history information. Entropy is measured in bits and outer asymptotic logarithms are natural.

For $0<\eta<1$ define

$$\mathcal H_n(\eta)=
\inf\{H_2(B):J_n(B)\ge\eta J_{n,\infty}\}. \tag{32}$$

**Theorem 9 (entropy exponent).** For fixed $0< p<1$, $\alpha>0$, and $0<\eta<1$,

$$\lim_{n\to\infty}-\frac1m\log\mathcal H_n(\eta)
=I_\alpha:=2\alpha P'(2\alpha)-P(2\alpha)>0. \tag{33}$$

The infimum is positive for all sufficiently large $n$. Equation (33) is an entropy statement about long-block compression of labels. It does not assert that a nonconstant, instantly decodable single-round message has length less than one bit, or that generating the timing data is free.

*Proof: achievability.* Put $s=2\alpha$ and $\mu=\mu_s$. Choose $L$ so that the tilted window

$$W_n=\{k:|k-m\mu|\le L\sqrt m\}$$

has limiting mass greater than some $\eta'\in(\eta,1)$. Give each value in $W_n$ its own label and put every remaining value in one residual label. The proof of Theorem 1 shows that this encoder meets the target for all large $n$. The probability $\varepsilon_n$ of a nonresidual label obeys

$$\varepsilon_n
=Z_n(s)\sum_{k\in W_n}e^{sk}Q_{n,s}(k)
\le\exp\{m[P(s)+s\mu]+O(\sqrt m)\}
=\exp\{-mI_\alpha+O(\sqrt m)\}. \tag{34}$$

There are $O(\sqrt m)$ such labels. Therefore

$$H_2(B)\le h_2(\varepsilon_n)+\varepsilon_n\log_2|W_n|
\le\exp\{-mI_\alpha+o(m)\}. \tag{35}$$

Strict convexity of $P$ gives $sP'(s)-P(s)>0$ for $s>0$, justifying the exponential smallness.

*Proof: converse.* A label with entropy bounded below by a positive constant already satisfies the required exponential lower bound. Otherwise, let $b_*$ be an atom of maximal probability $p_*$. Such a maximal atom exists for any countable probability law, and $H_2(B)\ge-\log_2p_*$ forces $p_*\to1$ along any sequence whose entropy tends to zero. In particular we may assume $p_*>1/2$. Put $A=\{B\ne b_*\}$ and $\varepsilon=\Pr(A)$.

The dominant bin's payoff is at most $Z_n(\alpha)^2/p_*$. By (25) this is $o(Z_n(2\alpha))$, uniformly in the encoder when $p_*>1/2$. The sum of the remaining bins' payoffs is at most

$$\mathbb E[V_n^2\mathbf1_A]=Z_n(2\alpha)Q_{n,2\alpha}(A), \tag{36}$$

where the change of measure is made on the joint history-and-encoder-randomness space. Since $J_{n,\infty}\ge c_0Z_n(2\alpha)$, meeting the target forces $Q_{n,2\alpha}(A)\ge c_\eta>0$ for all large $n$, with a constant independent of the encoder.

By the uniform $O(m)$ tilted variance, choose $L_\eta$ such that
$Q_{n,s}(D_n< m\mu-L_\eta\sqrt m)< c_\eta/2$. Reversing the change of measure on the intersection gives

$$\varepsilon\ge Z_n(s)e^{s(m\mu-L_\eta\sqrt m)}c_\eta/2
\ge\exp\{-mI_\alpha-O(\sqrt m)\}. \tag{37}$$

Since $H_2(B)\ge h_2(\varepsilon)\ge\varepsilon$ for $0<\varepsilon<1/2$, the same lower bound holds for the entropy, uniformly over all encoders meeting the target. Together with (35), this proves (33), including positivity of the eventual infimum. No existence of an entropy-minimizing encoder is used. $\square$

There is also a useful interpretation of the exponent. On the complete path space, the tilted measure has likelihood ratio $e^{-sD_n}/Z_n(s)$. Its relative entropy with respect to the original path law, using natural logarithms, is

$$\mathsf D(Q_{n,s}\|\Pr)=-s\mathbb E_{Q_{n,s}}D_n-\log Z_n(s)
=m[sP'(s)-P(s)]+O(1). \tag{38}$$

The informative labels select atypically low-age histories. They require many different values under the payoff-relevant tilted law, but occur exponentially rarely under the original operational law. This explains the coexistence of a growing alphabet and a vanishing entropy. Prior quantization work already distinguishes these resource notions [2]; the claimed increment here is the exact exponent and matched cardinality law for this chain family.

The normalization matters. Since $m^{-1}\log J_{n,\infty}\to P(2\alpha)$, (33) also implies

$$\lim_{n\to\infty}\frac1m\log
\frac{\mathcal H_n(\eta)}{J_{n,\infty}}
=-I_\alpha-P(2\alpha)=2\alpha\mu_{2\alpha}>0.$$

Thus the optimal label entropy per successful round can vanish while its ratio to the full-label certified payoff grows exponentially. No practical communication-efficiency improvement follows from the entropy exponent alone.

**Proposition 10 (general entropy-exponent transfer).** The proof of Theorem 9 does not require the specific transfer operator. Let $Y_m$ be any nonnegative integer statistic and set $Z_m(s)=\mathbb E e^{-sY_m}$. Fix $\alpha>0$ and suppose:

1. $m^{-1}\log Z_m(s)\to\psi(s)$ at $s=\alpha,2\alpha,4\alpha$, with $\psi(2\alpha)>2\psi(\alpha)$ and $\psi(4\alpha)<\psi(2\alpha)$;
2. under the $2\alpha$-tilted law, $Y_m/m\to\mu$ in probability;
3. $I=-\psi(2\alpha)-2\alpha\mu>0$.

For the same payoff $g$, with arbitrary finite or countable randomized labels of $Y_m$ or of any larger history determining it, the infimum entropy needed to retain a fixed $\eta\in(0,1)$ obeys

$$-m^{-1}\log\mathcal H_m(\eta)\to I. \tag{39}$$

*Proof.* For each fixed $\delta>0$ the tilted window $|Y_m/m-\mu|\le\delta$ has mass tending to one and contains only $O_\delta(m)$ integer values. Singleton labels on this window retain the target, because the fourth-moment assumption makes the full payoff asymptotic to $c_0Z_m(2\alpha)$. Its original probability is at most $\exp\{-m[I-2\alpha\delta+o(1)]\}$. This proves the entropy upper bound after $\delta\downarrow0$. For the converse, the first strict inequality makes the dominant bin negligible as in (36). Intersect the remaining event of positive tilted mass with $Y_m\ge m(\mu-\delta)$ and reverse the tilt, giving probability at least $\exp\{-m[I+2\alpha\delta+o(1)]\}$. The binary-entropy argument applies unchanged. Let $\delta\downarrow0$. $\square$

The endpoint $\eta=1$ is fundamentally different. Strict convexity of $g$ forces $V_n$, hence $D_n$, to be determined by $B$ whenever Jensen's inequality in (4) is an equality. Thus the infimum entropy for exact retention is $H_2(D_n)$, attained by $B=D_n$. Lemma 5 gives $H_2(D_n)\ge\tfrac12\log_2m-O(1)$. The reverse bound follows from $\operatorname{Var}D_n=O(m)$: add an independent uniform variable on $[-1/2,1/2]$, whose differential entropy is zero, so that the resulting differential entropy equals $H_2(D_n)$; the Gaussian maximum-entropy bound yields $H_2(D_n)\le\tfrac12\log_2m+O(1)$. All these entropies are finite because $D_n$ has an exponential moment in a neighborhood of zero. This explains why (33) explicitly excludes exact retention.

#### 10. Transfer to independently flagged phase channels

Here is a second, simpler model to identify the transferable mathematical content. At each of $m$ links or stages, an independent public quality flag $E_i\sim\operatorname{Bernoulli}(\theta)$, $0<\theta<1$, selects visibility one or $e^{-\alpha}$. The corrected end-to-end phase visibility is

$$V_m=e^{-\alpha Y_m},\qquad Y_m=\sum_{i=1}^m E_i.$$

Use exactly the same binwise mean-phase-error payoff; neither scheduling nor a new QKD security theorem is being asserted. Define

$$\psi(s)=\log(1-\theta+\theta e^{-s}),\qquad
\theta_s=\frac{\theta e^{-s}}{1-\theta+\theta e^{-s}}.$$

Exponential tilting makes $Y_m$ exactly $\operatorname{Binomial}(m,\theta_s)$. The binomial local limit law, or Stirling's formula uniformly on compact subsets of $(0,1)$, gives the maximal-atom and central-window bounds required for the distribution-free quantization inequality. Therefore, at fixed $\theta,\alpha$, the best $K\ge2$ label payoff again retains $\Theta(\min\{(K-1)/\sqrt m,1\})$ of full information. For bounded varying $\alpha$ it has the uniform $1+\alpha\sqrt m$ scale. The entropy exponent is explicit:

$$I=2\alpha\psi'(2\alpha)-\psi(2\alpha)
=\theta_{2\alpha}\log\frac{\theta_{2\alpha}}\theta
+(1-\theta_{2\alpha})\log\frac{1-\theta_{2\alpha}}{1-\theta}>0. \tag{40}$$

This is the ordinary binary relative entropy, in nats. Equation (40) follows by substituting $\psi'=-\theta_s$ into Proposition 10. This example is a corollary of the compression argument, not an additional claim that syndrome information or reliability-dependent post-processing was first introduced here.

#### 11. Limits of the scalar comparison

The full-label payoff may itself be extremely small. The favorable entropy exponent is an infinite-repetition calculation; a finite experiment may need exponentially many rounds to learn rare-bin phase-error rates. No finite-key bound, distributed aggregation lower bound, non-iid robustness theorem, or realistic hardware performance estimate is supplied. The usual heralding traffic may already reveal the entire timing record. In that situation, $H(B)$ is a measure of this post-processing statistic, not automatically an additional communication cost. Moreover, another security proof using richer public-state information may avoid the loss associated with the particular coarse bin certificate; our converse does not rule that out.

The geometric parameter is fixed away from its excluded endpoints for all asymptotic claims. Uniformity is only over bounded noise intervals for fixed $p$, not over simultaneous $p\to0$ or $p\to1$. Different endpoint-storage conventions, bit errors, depolarizing thresholds, probabilistic swaps, cutoffs, and arbitrary quantum coding protocols require new analysis.

### Part II. Joint timing descriptions and the communication–yield frontier

#### 1. Scope and units

All entropy and mutual information in this note use **natural logarithms**. Divide by ln 2 to obtain bits. The quantum formulas below express rates in ebits or secret bits. Changing information units by a fixed constant does not affect any displayed exponent or square-root correction.

Set $m=n-1$, $Y_m=D_n=\sum_{i=1}^{m}|X_i-X_{i+1}|$, and $V_m=e^{-\alpha Y_m}$, with the independent geometric failure counts of Part I. Fix $0< p<1$ and $\alpha>0$. Introduce a hidden phase bit
$$
 P(Z=0\mid Y_m=y)=\frac{1+e^{-\alpha y}}2. \tag{B1}
$$
An encoder observes timings, never Z or raw key bits. It may compress timings jointly over independent repetitions of a fixed-length chain. The retained message is the only timing information available to the endpoint parties. The source is the stipulated pure-phase quantum state. For the distillation interpretation, endpoint registers are protected from additional storage dephasing, as specified in the Overview. An observed mean error alone does not specify this resource.

Define
$$
 \Xi_m=I(Y_m;Z),\qquad
 G_m(R)=\sup_{U-Y_m-Z,\ I(Y_m;U)\le R} I(Z;U), \tag{B2}
$$
and, for fixed $0<\eta<1$, $\beta\ge0$,
$$
 \mathcal R_m(\eta,\beta)
 =\inf_{U-Y_m-Z,\ I(Z;U)\ge\eta e^{-\beta m}\Xi_m} I(Y_m;U). \tag{B3}
$$
Finite auxiliaries suffice for all the strict approximate targets proved below. Countable auxiliaries can also be permitted.

The results established below are the complete long-chain exponent frontier for (B3), an exact $\sqrt m$ correction for every fixed retained fraction, and a finite clipped-variance converse valid for arbitrary randomized auxiliaries. **The maximally-correlated-state equality and the information-bottleneck/log-loss coding formula are classical dependencies, not new contributions.** The varying-law limit $m\to\infty$ here is different from fixed-source coding error exponents in the number of repetitions.

#### 2. Exact operational reduction and its limits

For N independent chain repetitions, conditionally independent phase bits obey (B1). A randomized timing encoder produces a finite message B. Conditional on B=b, the quantum state is
$$
 \omega_b=\sum_{z\in\{0,1\}^N}P(z\mid b)|\Phi_z\rangle\langle\Phi_z|,
 \quad
 |\Phi_z\rangle=2^{-N/2}\sum_x(-1)^{x\cdot z}|x\rangle_A|x\rangle_C. \tag{B4}
$$
The vectors are orthonormal and each reduced state is maximally mixed. Give both parties a classical copy of b. This flagged state is maximally correlated in the basis indexed by (b,x), with diagonal entries $P(b)/2^N$. Its marginal entropy is $H(B)+N\ln2$; its joint entropy is $H(B)+H(Z^N\mid B)$.

The established equality $E_D=K_D=E_r=S(A)-S(AC)$ for maximally correlated states therefore gives
$$
 E_D=K_D=N-\frac{H(Z^N\mid B)}{\ln2}. \tag{B5}
$$
This is an asymptotic rate obtained by independently repeating the specified block state, not a deterministic Bell-pair count from one finite block. The entanglement increase over the no-timing source is exactly $I(Z^N;B)/\ln2$. The key equality uses the standard definition of distillable key, with a purifying adversary for **each compared resource state**. It does not describe the key change for every fixed physical timing extension when a local timing register is deleted.

In particular, an actual adversary might hold only an incoherent classical timing flag and a purification of each conditional $\rho_{V}$. Measuring the shared computational basis can then have conditional raw-key entropy $E g(V)$ even when the honest parties use no timing label; it need not reduce to $g(EV)$. A coherent purification of the averaged state is a different adversarial extension. Consequently (B5) is an unambiguous entanglement-resource identity, and is a key identity only under its stated per-resource purifying-Eve convention. It is not a converse for arbitrary early-measurement key protocols with a fixed physical extension.

For a scalar auxiliary U, let
$$
 f(v)=\ln2-h((1-v)/2).
$$
Then
$$
 I(Z;U)=E f(E[V_m\mid U])-f(EV_m),\quad
 \Xi_m=E f(V_m)-f(EV_m). \tag{B6}
$$
Thus the Part I scalar payoff is the no-label term plus relevance, after unit conversion. For block messages, summing individual conditional-mean payoffs can lose real correlation information.

##### Finite-block converse

If $|\operatorname{range}B|\le e^{NR}$, then
$$
 \frac1N I(Z^N;B)\le G_m(R). \tag{B7}
$$
Indeed set $U_i=(B,Z^{i-1})$. Each $U_i-Y_i-Z_i$ is a Markov chain, and the unconditioned phase bits are independent, so
$$
 I(Z^N;B)=\sum_i I(Z_i;U_i).
$$
Independent phase noise makes $Z^{i-1}$ a garbling of $Y^{i-1}$, even after adjoining B. Therefore
$$
 \sum_i I(Y_i;U_i)
 \le\sum_i I(Y_i;B,Y^{i-1})
 =I(Y^N;B)\le H(B)\le NR. \tag{B8}
$$
Equivalently, with independent uniform T, the auxiliary $U=(U_T,T)$ has rate at most R and relevance exactly $I(Z^N;B)/N$. This proves (B7), without any restriction on the block encoder. The same proof works if its input is the full timing history: first condition its kernel on $Y^N$, which preserves the joint law of $(Y^N,Z^N,B)$.

The ordinary remote-log-loss source coding theorem attains every finite-auxiliary point at rate $I(Y;U)+\epsilon$, with relevance approaching $I(Z;U)$. Specifically a reconstruction code with expected log loss at most $N[H(Z\mid U)+\epsilon]$ gives
$$
 H(Z^N\mid B)\le E[-\sum_i\log q_i(Z_i\mid B)]
 \le N[H(Z\mid U)+\epsilon].
$$
The finite-alphabet covering construction provides this code. For our countable Y, truncate to finitely many values and one tail symbol, replace a finite test channel on the tail by its tail average, and then remove the truncation. Finite $H(Y)$ ensures convergence of the input information; binary Z ensures convergence of relevance. A small regularization of reconstruction probabilities away from zero makes log loss bounded before the limiting argument. This reduces the required achievability to the established finite-alphabet theorem.

**Limit order:** take N to infinity for every fixed m for achievability. The converse holds for every finite N, including arbitrary $N=N(m)$. No quantitative finite-N achievability, finite-key security, distributed timestamp-aggregation cost, or general-network capacity claim is made.

##### An exact two-round warning example

Let $Y_1,Y_2$ be independent fair bits and let visibility be 1 at Y=0 and 0 at Y=1. Publish $B=Y_1\mathbin{\mathrm{xor}}Y_2$. Each phase bit $Z_i$ is independent of B, yet
$$
 P(Z^2\mid B=0)=(5,1,1,1)/8,\qquad
 P(Z^2\mid B=1)=(2,1,1,0)/4. \tag{B9}
$$
The unconditional distribution is $(9,3,3,1)/16$. Hence $I(Z^2;B)>0$ although both $I(Z_i;B)=0$. A coordinatewise mean-phase evaluation misses the collective gain. This is an explanatory correlation example, not a separate priority claim.

##### Attribution

The maximally correlated equality is explicitly stated in the Theorem 3 proof of Horodecki et al., PRA 104,052422 (2021), printed p.052422-6. Courtade–Weissman, IEEE TIT 60,740–761 (2014), and Wu–Joudeh, IEEE TIT 72,3597–3620 (2026), formulate the classical remote-log-loss rate region. Wu–Joudeh already derives fixed-source error and strong-converse exponents. Bhatt et al., IEEE TIT 67,2472–2487 (2021), §V, explicitly distinguishes scalar quantization with entropy coding from information-bottleneck block coding. None of these results is claimed anew.

#### 3. A distribution-independent clipped-variance converse

Let V be any [0,1]-valued variable determined by a source Y, let $\bar v=EV<1$, and generate a phase bit as in (B1). For $U-Y-Z$, write $W=E[V\mid U]$, $\Delta=I(Z;U)$, $R=I(Y;U)$. Binary relative entropy satisfies
$$
 \tfrac12\operatorname{Var}W\le \Delta
 \le \frac{\operatorname{Var}W}{1-\bar v^2}. \tag{B10}
$$
The lower bound is Pinsker for two Bernoulli distributions with parameter difference $(W-\bar v)/2$; the upper bound is relative entropy bounded by chi-square divergence.

For any measurable T(Y) in [0,a], total variation and Pinsker imply, conditionally on U=u,
$$
 |E[T\mid u]-ET|^2
 \le a^2\|P_{Y\mid u}-P_Y\|_{\mathrm{TV}}^2
 \le \frac{a^2}2 D(P_{Y\mid u}\Vert P_Y).
$$
Averaging gives
$$
 \operatorname{Var}(E[T\mid U])\le \frac{a^2}2R. \tag{B11}
$$
This also applies to countable or standard Borel auxiliaries. Infinite R makes the assertion vacuous.

For $V=e^{-\alpha Y}$, $Y\ge0$, split at a real threshold $t\ge0$:
$$
 V=V1_{\{Y\le t\}}+V1_{\{Y>t\}}.
$$
Centered L2 triangle inequality, contraction of conditional expectation, and (B11) with $a=e^{-\alpha t}$ give
$$
 \sqrt{\operatorname{Var}(E[V\mid U])}
 \le \sqrt{E[V^2 1_{\{Y\le t\}}]}
       +e^{-\alpha t}\sqrt{R/2}. \tag{B12}
$$
Combining (B10) and (B12) proves the finite all-encoder bound
$$
 R\ge
 2e^{2\alpha t}
 \left(\sqrt{(1-\bar v^2)\Delta}
       -\sqrt{E[V^2 1_{\{Y\le t\}}]}\right)_+^2. \tag{B13}
$$
No dominant label atom or small label entropy is assumed. This is why the bound applies to information rate rather than just scalar label entropy.

A sharper coefficient is needed for a fixed retained fraction. The nonnegative power series of f gives
$$
 0\le f(v)-v^2/2\le C_4v^4,\qquad C_4=\ln2-\tfrac12.
$$
Conditional Jensen yields
$$
 \Delta\le \tfrac12\operatorname{Var}W+C_4EV^4. \tag{B14}
$$
Thus (B13) remains valid after replacing the first square root by
$\sqrt{(2\Delta-2C_4EV^4)_+}$. Merely using (B10) in the second-order proof would lose the correct eta coefficient.

#### 4. Probability inputs and a checked large-deviation endpoint

Use the inherited transfer-operator results:
$$
 Z_m(s)=E e^{-sY_m}
       =a(s)e^{mP(s)}(1+O(\gamma_s^m)),\quad
 \mu_s=-P'(s),\quad \sigma_s^2=P''(s)>0. \tag{B15}
$$
They hold for fixed finite $s\ge0$, uniformly on fixed compact intervals. The tilted law
$$
 Q_{m,s}(y)=e^{-sy}P(Y_m=y)/Z_m(s)
$$
has $Y_m/m\to\mu_s$ and a CLT with variance $\sigma_s^2$. The inherited two-peak parity correction does not change its limiting Gaussian distribution.

Abbreviate
$$
 P_2=P(2\alpha),\quad \mu_2=\mu_{2\alpha},\quad
 \sigma_2=\sqrt{P''(2\alpha)},\quad
 I_\alpha=-P_2-2\alpha\mu_2>0,\quad c=-\log p>0. \tag{B16}
$$
The preserved strict moment inequalities imply
$$
 \Xi_m=\tfrac12 Z_m(2\alpha)(1+o(1)), \tag{B17}
$$
with exponentially relative-small error, since $P(4\alpha)< P_2$ and $2P(\alpha)< P_2$.

Define
$$
 L(x)=\sup_{s\ge0}\{-sx-P(s)\},\qquad 0\le x\le\mu_0. \tag{B18}
$$
For $0< x<\mu_0$ its unique optimizer satisfies $\mu_{s(x)}=x$, so $L'(x)=-s(x)$. It is strictly decreasing there. Furthermore
$$
 L(\mu_2)=I_\alpha,\qquad L(0)=c. \tag{B19}
$$
To verify the endpoint, as $s\to\infty$ the transfer operator converges in Hilbert–Schmidt norm to the diagonal operator with entries $pq^j$. Its spectral radius tends to p, hence $P(s)\to\log p$. Convexity and the finite limit imply $\mu_s\to0$. Directly,
$$
 P(Y_m=0)=\sum_{j\ge0}(pq^j)^{m+1}
         =\frac{p^{m+1}}{1-q^{m+1}}. \tag{B20}
$$
For finite positive s the positive off-diagonal kernel entries imply $\rho(s)>p$: a two-coordinate trial vector gives a Rayleigh quotient above the largest diagonal entry p.

Set
$$
 J_2(x)=L(x)+2\alpha x+P_2,\qquad 0\le x\le\mu_2. \tag{B21}
$$
This function decreases continuously and strictly from
$$
 \beta_*=c+P_2=\log(\rho(2\alpha)/p)>0
$$
at zero to 0 at $\mu_2$. The derivative is $-s(x)+2\alpha<0$ in the interior.

For $0< x<\mu_0$,
$$
 m^{-1}\log P(Y_m\le mx)\to-L(x). \tag{B22}
$$
For $0< x<\mu_2$,
$$
 m^{-1}\log E[V_m^2 1_{\{Y_m\le mx\}}]
 \to P_2-J_2(x)=-L(x)-2\alpha x. \tag{B23}
$$
At x=0 use (B20). For an interior x, Chernoff with $s(x)$ gives the upper bound in (B22). For the lower bound tilt at $s(x-\epsilon/2)$, restrict to $m(x-\epsilon)\le Y_m\le mx$, and use tilted concentration. Reverse the tilt, take the exponential limit and let epsilon decrease to zero. Under $Q_{m,2\alpha}$ the Laplace transform is $Z_m(2\alpha+t)/Z_m(2\alpha)$; the identical argument proves (B23). No unverified uniform large-deviation theorem is needed.

#### 5. The complete retained-relevance exponent frontier

**Theorem B2.** Fix $0\lt  p\lt 1,\alpha>0,0<\eta<1$. For $0\le\beta\le\beta_*$, let $x_\beta\in[0,\mu_2]$ be the unique solution of $J_2(x_\beta)=\beta$. Then
$$
 \lim_{m\to\infty}-\frac1m\log\mathcal R_m(\eta,\beta)
 =
 \begin{cases}
 L(x_\beta),&0\le\beta\le\beta_*,\\
 \beta-P_2,&\beta\ge\beta_*.
 \end{cases} \tag{B24}
$$
The branches agree at beta*. The strict condition eta<1 cannot be removed at beta=0.

##### Converse below the transition

Put $T_m=\eta e^{-\beta m}\Xi_m$. Choose any $0< x< x_\beta$; for beta=0 this means $0< x<\mu_2$. By (B23), $J_2(x)>\beta$, hence
$$
 E[V_m^2 1_{\{Y_m\le mx\}}]=o(T_m).
$$
Also $EV_m\to0$. Therefore (B13) gives, uniformly over every auxiliary meeting the target,
$$
 I(Y_m;U)\ge2e^{2\alpha mx}T_m(1-o(1)).
$$
Take logarithms, use (B17), and let x increase to $x_\beta$. This bounds the possible exponent by
$\beta-P_2-2\alpha x_\beta=L(x_\beta)$.

##### Converse at and above the transition

Data processing gives $I(Y_m;U)\ge I(Z;U)\ge T_m$. Thus the exponent is at most $\beta-P_2$. At beta* this is c.

##### Achievability below the transition

For $0<\beta<\beta_*$, choose $x_\beta< x<\mu_2$. Label each integer $Y_m\le mx$ separately and put every other value in one residual label. Let $B_x$ be this label and $\epsilon_m=P(Y_m\le mx)$. Then
$$
 I(Y_m;B_x)=H(B_x)
 \le h(\epsilon_m)+\epsilon_m\log(\lfloor mx\rfloor+1)
 =e^{-mL(x)+o(m)}. \tag{B25}
$$
By Pinsker applied to each singleton posterior,
$$
 I(Z;B_x)\ge\tfrac12E[(V_m-EV_m)^2 1_{\{Y_m\le mx\}}].
$$
For $x\le\mu_2$, $EV_m/e^{-\alpha mx}\to0$ exponentially. Indeed
$P(\alpha)+\alpha\mu_2<0$, from $P(\alpha)=-\int_0^\alpha\mu_s\,ds$ and strict decrease of $\mu_s$. The displayed lower bound is consequently $ (1-o(1))/2$ times (B23). Since $J_2(x)<\beta$, it exceeds $T_m$ eventually. The rate exponent is at least L(x); let $x\downarrow x_\beta$.

For beta=0 use any $\mu_2< x<\mu_0$. The truncated tilted second-moment mass tends to one. Explicitly, the singleton contributions give
$$
\operatorname{Var}(E[V_m\mid B_x])\ge E[V_m^2 1_{\{Y_m\le mx\}}]-(EV_m)^2.
$$
The global centering term is $o(Z_m(2\alpha))$, irrespective of the relative size of the visibility at the cutoff. Pinsker and (B17) therefore show that the retained relevance fraction tends to one, hence eventually exceeds any fixed eta<1. Let $x\downarrow\mu_2$.

##### Achievability at and beyond the transition

At beta* use x>0 arbitrarily small in the preceding construction, then let x decrease to zero.

For beta>beta*, let $B_0=1_{\{Y_m=0\}}$, with atom probability $a_m$ given by (B20). Its exceptional posterior phase is deterministic, while its residual posterior differs from the unconditional one by $O(a_m)$. Therefore
$$
 I(Z;B_0)=a_m\ln2(1+o(1)),\qquad
 H(B_0)=a_m cm(1+o(1)). \tag{B26}
$$
Here $T_m/I(Z;B_0)\to0$. Independently time-share $B_0$ with the constant channel in the exact proportion
$r_m=T_m/I(Z;B_0)$. Include the time-sharing index in U. It is independent of Y, so
$$
 I(Y_m;U)=r_mH(B_0),\qquad I(Z;U)=T_m.
$$
It follows that
$$
 \mathcal R_m(\eta,\beta)
 \le \frac{cm}{\ln2}T_m(1+o(1)),\qquad \beta>\beta_*. \tag{B27}
$$
This proves the remaining exponent branch. The source-independent time-sharing schedule can be predetermined; its own entropy is not source information.

**Additional corollary using Part III, equation (E1).** The endpoint-efficiency theorem states
$\sup_U I(Z;U)/I(Y_m;U)\sim\ln2/(cm)$.
Consequently every feasible rate is at least $T_m cm/\ln2\,(1+o(1))$. Together with (B27), this gives the precise terminal-regime law
$$
\mathcal R_m(\eta,\beta)\sim \frac{cm}{\ln2}\,\eta e^{-\beta m}\Xi_m,
\qquad \beta>\beta_*.
\tag{B27a}
$$
The endpoint $\beta=\beta_*$ is deliberately excluded from this coefficient statement. The exponent theorem (B24) does not depend on E1; the additional coefficient (B27a) does. 

#### 6. Exact square-root correction for a fixed retained fraction

**Theorem B3.** For fixed $0\lt  p\lt 1,\alpha>0,0<\eta<1$,
$$
 \log\mathcal R_m(\eta,0)
 =-mI_\alpha
  +2\alpha\sigma_2\sqrt m\,\Phi^{-1}(\eta)
  +o(\sqrt m). \tag{B28}
$$
This is a chain-length varying-law result, not the second-order coding expansion for N copies of a fixed state.

For the lower bound fix $0< q<\eta$ and put
$$
 t_m=m\mu_2+\sigma_2\sqrt m\,\Phi^{-1}(q).
$$
The tilted CLT gives
$E[V_m^2 1_{\{Y_m\le t_m\}}]=Z_m(2\alpha)(q+o(1))$.
For every admissible U, (B14), (B17) and the exponentially negligible fourth moment imply
$\operatorname{Var}(E[V_m\mid U])\ge(\eta+o(1))Z_m(2\alpha)$.
Using (B12),
$$
 I(Y_m;U)\ge
 2e^{2\alpha t_m}Z_m(2\alpha)
 [(\sqrt\eta-\sqrt q)^2+o(1)]. \tag{B29}
$$
Since $\log Z_m(2\alpha)=mP_2+O(1)$, take the lower limit of
$(\log\mathcal R_m+mI_\alpha)/\sqrt m$, then let $q\uparrow\eta$.

For the upper bound choose $\eta< q<1$, the same threshold, and label every integer below it separately. The retained relevance fraction is at least q+o(1), so the encoder is admissible eventually. Its exceptional probability satisfies
$$
 \epsilon_m=P(Y_m\le t_m)\le e^{2\alpha t_m}Z_m(2\alpha). \tag{B30}
$$
There are O(m) exceptional labels. Moreover $\epsilon_m\ge a_m$, so
$-\log\epsilon_m=O(m)$. Hence
$$
 H(B)\le h(\epsilon_m)+\epsilon_m\log O(m)
 \le\exp\{mP_2+2\alpha t_m+O(\log m)\}. \tag{B31}
$$
Take the upper limit and let $q\downarrow\eta$. The parity modulation in the inherited local limit law affects only orders below the square-root term proved here.

Combining (B28) with (B17) gives the operational resource interpretation
$$
 \log\frac{\mathcal R_m(\eta,0)}{\eta\Xi_m}
 =2\alpha\mu_2m+2\alpha\sigma_2\sqrt m\,\Phi^{-1}(\eta)+o(\sqrt m). \tag{B32}
$$
Thus the vanishing information rate still has an exponentially growing information cost per recovered unit of relevance. This conclusion now covers every joint timing encoder and the exact optimal distillation formula within the specified phase-source model.

#### 7. The communication–yield version and exact retention

**Corollary B4.** For each $r\ge0$,
$$
 -m^{-1}\log G_m(e^{-rm})\to E(r),
$$
where
$$
 E(r)=
 \begin{cases}
 -P_2,&0\le r\le I_\alpha,\\
 r+2\alpha x_r,&I_\alpha\le r\le c,\quad L(x_r)=r,\quad0\le x_r\le\mu_2,\\
 r,&r\ge c.
 \end{cases} \tag{B33}
$$
The branches are continuous at both endpoints. Strictly neighboring target exponents in (B24) bracket the middle and terminal regimes. For r< I_alpha a fixed-fraction threshold channel costs less than the budget while $G_m(R)\le\Xi_m$. At either transition use monotonicity and continuity of neighboring exponents; this avoids asserting that every fixed fraction is affordable exactly at an uncorrected transition rate.

Exact full retention is different. Equality $I(Z;U)=I(Z;Y_m)$ forces $I(Z;Y_m\mid U)=0$. Since $y\mapsto P(Z=0\mid Y_m=y)$ is injective, each conditional law of $Y_m$ given U is a point mass. Therefore
$$
 \inf\{I(Y_m;U):I(Z;U)=\Xi_m\}
 =H(Y_m)=\tfrac12\log m+O(1). \tag{B34}
$$
The entropy asymptotic is proved in Part I and converted here to nats. The distinction between eta<1 and eta=1 is essential.

#### 8. Dependencies and integration restrictions

The finite inequality (B13) is distribution-free. The sharp chain theorems use Part I's positive transfer operator, strict variance, and tilted CLT. No uniform statement for p approaching 0 or 1, vanishing alpha, non-phase noise, failed swapping, or distributed encoding has been proved. The only classical rate charged is the retained timing description; acquiring timing data and other network messages remain separate resources. The source state is stipulated, so its exact resource theorem must not be advertised as a security theorem for arbitrary devices satisfying one scalar error estimate.

The coding interpretation uses established remote-log-loss theory [2, CW14, WJ26]. Fixed-source blocklength exponents and second-order coding theorems [WJ26, LAL26] are different from the varying-chain-length asymptotics established here.

### Part III. Sharp information efficiency of rare visibility sources

#### 1. General endpoint theorem

Let $V_m$ take values in $[0,1]$. Suppose, for some constants $c,a_2>0$,

1. $\log\Pr(V_m=1)=-cm+o(m)$;
2. for every fixed $a\in(0,1)$, $\limsup_m m^{-1}\log\Pr(V_m>a)\le-c$;
3. $\mathbb E V_m^2\le\exp\{-a_2m+o(m)\}$.

Write $\mu_m=\mathbb E V_m$ and generate a binary variable $Z_m$ from
$\Pr(Z_m=0\mid V_m=v)=(1+v)/2$. A larger source $X_m$ determining $V_m$ is allowed, with the same conditional channel. Let $P_m$ be its source law and $W_m$ this binary channel. Define

$$\eta_m=\sup_{Q\ll P_m,\ 0< D(Q\|P_m)<\infty}
\frac{D(QW_m\|P_mW_m)}{D(Q\|P_m)}.$$

**Theorem E1 (endpoint efficiency).** Under the stated assumptions,

$$\boxed{m\eta_m\longrightarrow\frac{\log2}{c}.} \tag{E1}$$

The conclusion is not a general statement that a small covariance controls relative entropy. Its proof uses the complete upper tail and the extremal event of visibility one. A vanishing-probability population can determine the information efficiency even when ordinary second moments have a different exponential rate.

##### 1.1 A sharp sub-Gaussian proxy lemma

Define the smallest centered moment-generating-function proxy

$$v_m=\sup_{t\ne0}\frac{2}{t^2}\log\mathbb E e^{t(V_m-\mu_m)}.$$

Then

$$mv_m\longrightarrow\frac1{2c}. \tag{E2}$$

*Proof.* Fix $0<\gamma< a_2$. With $W=V_m-\mu_m$, $|W|\le1$ and $\mathbb EW=0$. The elementary exponential remainder gives, for every real $t$,

$$\log\mathbb E e^{tW}\le \tfrac12t^2 e^{|t|}\mathbb EW^2
\le\tfrac12t^2 e^{|t|}\mathbb EV_m^2.$$

Consequently the contribution of $|t|\le\gamma m$ to $mv_m$ tends to zero. For $t\le-\gamma m$, nonnegativity of $V_m$ yields

$$\frac{2m}{t^2}\log\mathbb E e^{t(V_m-\mu_m)}
\le\frac{2m\mu_m}{|t|}\le\frac{2\mu_m}{\gamma}\to0.$$

For $t\ge\gamma m$, fix $a\in(0,1)$ and $\varepsilon\in(0,c)$. For all sufficiently large $m$, assumption 2 implies

$$\mathbb Ee^{tV_m}\le e^{at}+\exp\{t-(c-\varepsilon)m\}.$$

Dropping the nonpositive centering term, taking logarithms, and using the maximum of the two summands gives

$$\frac{2m}{t^2}\log\mathbb Ee^{t(V_m-\mu_m)}
\le\max\left\{\frac{2a}{\gamma},
\frac{2m(t-(c-\varepsilon)m)}{t^2}\right\}
+\frac{2\log2}{\gamma^2m}.$$

The second expression in the maximum is at most $1/[2(c-\varepsilon)]$: differentiate $(t-d)/t^2$, whose global positive maximum occurs at $t=2d$. Taking the supremum, then $m\to\infty$, $a\downarrow0$ and $\varepsilon\downarrow0$, proves $\limsup mv_m\le1/(2c)$.

For the converse choose $t=2cm$ and retain only the event $V_m=1$:

$$\log\mathbb Ee^{t(V_m-\mu_m)}
\ge-cm+o(m)+2cm(1-\mu_m)=cm+o(m).$$

Assumption 3 implies $\mu_m\to0$. This gives $\liminf mv_m\ge1/(2c)$. No optimizing $t$ is assumed to exist. $\square$

##### 1.2 Exact binary comparison constant

Let $P_w$ be the binary law with probability $(1+w)/2$ of zero, and put

$$G(w)=\tfrac12[(1+w)\log(1+w)+(1-w)\log(1-w)],\quad 0\le w\le1.$$

For $0\le\mu<1$,

$$D(P_w\|P_\mu)=G(w)-G(\mu)-G'(\mu)(w-\mu)
\le A_\mu(w-\mu)^2,\qquad
A_\mu=\frac{\log(2/(1+\mu))}{(1-\mu)^2}. \tag{E3}$$

To verify that this is the optimal constant, write the Taylor remainder divided by $(w-\mu)^2$ as
$\int_0^1(1-r)G''(\mu+r(w-\mu))\,dr$. Since $G''(x)=(1-x^2)^{-1}$ is increasing on $[0,1)$, for $w\ge\mu$ the ratio increases with $w$, and its maximum is at $w=1$. At this endpoint the divergence equals $\log(2/(1+\mu))$. For $w\le\mu$ the ratio is at most $G''(\mu)/2$, which is bounded by the endpoint maximum from the other side. The endpoint integral is finite. Thus (E3) holds, with $A_\mu\to\log2$ as $\mu\to0$.

##### 1.3 Relative-entropy proof of E1

The entropy variational inequality applied to $t(V_m-\mu_m)$ gives, for every $Q\ll P_m$,

$$D(Q\|P_m)\ge t(\mathbb E_QV_m-\mu_m)-\tfrac12v_mt^2.$$

Optimization over all real $t$ gives

$$D(Q\|P_m)\ge\frac{(\mathbb E_QV_m-\mu_m)^2}{2v_m}.$$

The channel output under $Q$ is precisely $P_{\mathbb E_QV_m}$. Equation (E3) therefore yields $\eta_m\le2A_{\mu_m}v_m$. By (E2), $\limsup m\eta_m\le\log2/c$.

For the reverse inequality take $Q=P_m(\cdot\mid V_m=1)$. Its source divergence is $-\log\Pr(V_m=1)=cm+o(m)$, and its output divergence is $\log(2/(1+\mu_m))\to\log2$. This proves E1. If a source has additional history beyond $V_m$, conditioning on the event retains the same argument. $\square$

#### 2. Application to the geometric repeater chain

Use exactly Part I's variables $m=n-1$, $X_i\sim p(1-p)^j$, $D_n=\sum|X_i-X_{i+1}|$ and $V_n=e^{-\alpha D_n}$, with fixed $p\in(0,1)$ and fixed $\alpha>0$. There is no uniform claim as either parameter approaches an endpoint.

The event $D_n=0$ means all $n$ waiting times coincide, hence

$$\Pr(V_n=1)=\Pr(D_n=0)=\frac{p^n}{1-(1-p)^n}
=\exp\{m\log p+O(1)\}. \tag{E4}$$

Part I's transfer operator is $K_s(i,j)=\sqrt{\pi_i\pi_j}e^{-s|i-j|}$. As $s\to\infty$, it converges in Hilbert--Schmidt norm to the diagonal operator with entries $\pi_i=pq^i$. Dominated convergence applies to the summable squared entries. Its largest eigenvalue consequently satisfies $\rho(s)\to p$ and $P(s)=\log\rho(s)\to\log p$.

For a fixed $a>0$, $V_n>a$ implies $D_n\le L_a$ for a fixed integer $L_a$. For every $s>0$,

$$\Pr(D_n\le L_a)\le e^{sL_a}Z_n(s).$$

Part I's spectral asymptotic then gives $\limsup m^{-1}\log\Pr(V_n>a)\le P(s)$. Letting $s\to\infty$ proves assumption 2 with $c=-\log p$. Finally $\mathbb EV_n^2=Z_n(2\alpha)=\exp\{mP(2\alpha)+O(1)\}$, and $P(2\alpha)<0$, proving assumption 3. Therefore

$$\boxed{\eta_n=\frac{\log2}{(n-1)(-\log p)}(1+o(1)).} \tag{E5}$$

The exact leading coefficient is independent of each fixed positive $\alpha$, even though the full-information yield exponent and the finite-fraction compression exponent do depend on $\alpha$. This distinction is part of the mathematical statement; it is not a uniform small-noise approximation.

#### 3. Arbitrary joint labels and product rounds

For a fixed chain length, let $(D_i,Z_i)$, $1\le i\le N$, be independent copies of the source/channel pair. Let $B$ be any randomized function of $D^N$ or the full independent histories. Randomness used to encode is independent of the phase noise conditional on the histories. Then

$$I(B;Z^N)\le\eta_n I(B;D^N)\le\eta_n H(B). \tag{E6}$$

If the encoder sees larger histories $X^N$, replace $I(B;D^N)$ by $I(B;X^N)$ in the first bound. The second bound remains unchanged. A scalar kernel from $D^N$ can reproduce the joint law of $(D^N,B)$, so optimizing over histories adds no advantage for the information objectives at issue.

*Proof for $D^N$.* The conditional-divergence representation of mutual information gives $I(U;Z_i)\le\eta_n I(U;D_i)$ whenever $U-D_i-Z_i$. Since the outputs are marginally independent,

$$I(B;Z^N)=\sum_i I(B,Z^{i-1};Z_i)
\le\eta_n\sum_i I(B,Z^{i-1};D_i).$$

The channel generating $Z^{i-1}$ from $D^{i-1}$ is independent of $(B,D_i)$ conditional on $D^{i-1}$, so conditional data processing gives

$$I(B,Z^{i-1};D_i)\le I(B,D^{i-1};D_i).$$

The sum on the right is $I(B;D^N)$ because the $D_i$ are independent. The proof also applies to a countable $B$ with finite entropy; truncation handles limits. Infinite input information makes the inequality trivial. $\square$

The coefficient in E6 is asymptotically sharp even for a single scalar, stochastic label. Reveal a special symbol with probability $\theta$ on $D_n=0$, and otherwise output the residual symbol. For each fixed $n$, let $\theta\downarrow0$. The ratio $I(B;Z)/I(B;D)$ tends to

$$\frac{\log(2/(1+\mu_n))}{-\log\Pr(D_n=0)}.$$

This follows by expanding both mutual informations in the rare special-symbol probability; the residual posterior contributes only a quadratic remainder. Taking $n\to\infty$ matches E5. It does not imply that a nonzero fixed retained fraction can be achieved at this maximal efficiency.

#### 4. Operational interpretation: known input, new consequence

Let $Z^N$ denote phase-flip bits and $|\Phi_z\rangle$ the $N$-pair phase Bell basis. Conditional on a jointly available classical label $B=b$, define

$$\rho_b=\sum_z\Pr(Z^N=z\mid B=b)|\Phi_z\rangle\langle\Phi_z|.$$

The known maximally-correlated-state result gives exact asymptotic distillable entanglement and secret key, when Eve holds a purification of this conditional state:

$$E_D(\rho_B)=K_D(\rho_B)=N-H_2(Z^N\mid B). \tag{E7}$$

For clarity, its two bounds are transparent in this special setting. Hashing/coherent information achieves $N-H_2(Z^N\mid B)$; the separable diagonal state $2^{-N}\sum_x|xx\rangle\langle xx|$ in each flag block has relative-entropy distance equal to the same expression. The regularized relative-entropy entanglement upper bound on distillable key gives the converse. These are established maximally correlated-state bounds [DW05, RAINS01, MCS21]. Their application here is not a new quantum distillation theorem.

The label-induced improvement over discarding all timing information is exactly $I_2(Z^N;B)$. Thus E6 bounds an actual distillation improvement in this specified operational experiment, rather than only a chosen scalar certificate. Labels must be the only classical timing information available to the distillation/measurement rule; clocks, heralds and other side information cannot be retained for free. Nothing here lower-bounds the original network cost of acquiring timestamps. The entanglement interpretation assumes protected endpoint registers or a stipulated premeasurement source with exactly the displayed visibility; ordinary endpoint storage may add dephasing and change the model. The key equality assigns Eve a purification of each resource state being compared. It does not assert a coarse-label key loss for every fixed extension where Eve holds a classical full history and conditional purifications; the counterexample boundary in Part II applies.

If the input information cost is zero, (E6) implies zero additional yield. For positive input information cost, combining E5--E7 shows that any amount of block processing, at every $N$, satisfies the sharp long-chain information-efficiency bound

$$\frac{\text{additional distilled ebits or private bits}}{I_2(D^N;B)}
\le\frac{\log2}{(n-1)(-\log p)}(1+o(1)). \tag{E8}$$

Only the long-chain limit is taken in this displayed coefficient; E6 is exact for every block length. Standard asymptotic source coding gives the separate communication interpretation of the information cost, and belongs to existing information-bottleneck/log-loss theory [2, CW14, WJ26]. The argument does not claim a new general coding theorem, a finite-key security result, or a total-network communication converse.


The mutual-information characterization of a fixed-input KL coefficient and its product behavior are classical [AGKN13, RAG16]. Exponential-moment methods connecting transport and contraction are also established [RAG16]. The rare Bernoulli proxy [BK13] and bounded-variable proxy analysis [AMN20] are relevant comparisons for (E2); the proof above states explicitly the three assumptions under which the same leading constant holds for the varying distribution considered here. A channel-global input optimization [OP22] is not substituted for the fixed-input coefficient in (E1).

### Part IV. Near-lossless support, entropy, and information-rate precision

#### 1. Notation and a finite distortion inequality

Let $Y$ be a nonnegative integer random variable, fix $\alpha>0$, put $s=2\alpha$, and set $V=\exp(-\alpha Y)$. Let $B$ be any finite or countable randomized label. Entropies $H$ are in bits; logarithms appearing in exponential rates are natural. Set

$$
g(v)=1-h_2((1-v)/2),\quad c_0=(2\log 2)^{-1},\quad
J_\infty=\mathbb E g(V),\quad J(B)=\mathbb E g(\mathbb E[V\mid B]),
$$

and $L(B)=J_\infty-J(B)$. The power-series calculation in Part I gives

$$
c_0v^2\le g(v)\le v^2.
$$

In addition, $g(v)-c_0v^2$ is convex on $[0,1]$: on $(0,1)$, its second derivative is

$$
\frac{v^2}{(1-v^2)\log2}\ge0.
$$

Convexity extends to the endpoints by continuity. Thus conditional Jensen gives the exact, nonasymptotic bound

$$
L(B)\ge c_0\mathbb E\big[(V-\widehat V_B)^2\big],
\qquad \widehat V_B=\mathbb E[V\mid B]. \tag{S1}
$$

This lower bound also applies when a bin contains visibility one, despite the divergent second derivative of $g$ at that endpoint.

Define the squared-visibility tilt

$$
Z(s)=\mathbb E e^{-sY},\qquad
Q_s(Y=k,B=b)=\frac{e^{-sk}\Pr(Y=k,B=b)}{Z(s)}.
$$

The encoder kernel conditional on $Y$ is unchanged by the tilt.

#### 2. Smooth support controls every nearly lossless alphabet

For a countable probability law $Q$, let $N_Q(\epsilon)$ be the smallest size of a finite set $S$ with $Q(S)\ge1-\epsilon$. Set $N_Q(\epsilon)=0$ if $\epsilon\ge1$. For $0<\epsilon<1$, this number is finite and a minimizing set exists: it consists of an appropriate number of largest atoms.

Let $K(\delta)$ be the smallest alphabet size for which some encoder satisfies $L(B)\le\delta J_\infty$, with $0<\delta<1$. Then

$$
N_{Q_s}(C_\alpha\delta)\le K(\delta)
\le N_{Q_s}(c_0\delta)+1,
\quad C_\alpha=\frac{4}{c_0(1-e^{-\alpha})^2}. \tag{S2}
$$

If the chosen set exhausts a finite support, the final residual label is unnecessary.

**Proof of the converse.** Decode $Y$ from $B$ by rounding the conditional mean visibility to the nearest point of the geometric grid $\{\exp(-\alpha k):k\ge0\}$, with deterministic tie-breaking. The conditional mean is strictly positive on every positive-probability bin, so this gives a finite integer. If the decoded integer differs from the actual $k$, the distance from $\exp(-\alpha k)$ to the decoding boundary is at least

$$
\tfrac12(1-e^{-\alpha})e^{-\alpha k}.
$$

Combining this with (S1) gives

$$
L(B)\ge \frac{c_0(1-e^{-\alpha})^2}{4}
Z(s)\,Q_s(\widehat Y(B)\ne Y).
$$

Since $J_\infty\le Z(s)$, the assumed loss implies $Q_s(\mathrm{error})\le C_\alpha\delta$. A label with $K$ values yields at most $K$ decoded integers; the $Q_s$-mass of that set is therefore at least $1-C_\alpha\delta$. This proves the lower bound in (S2).

**Proof of achievability.** Give every element of a set $S$ its own label and put its complement in one residual bin. Jensen loss occurs only in the residual bin and obeys

$$
L(B)\le\mathbb E[g(V)\mathbf1_{Y\notin S}]
\le Z(s)Q_s(Y\notin S).
$$

As $J_\infty\ge c_0Z(s)$, a set whose complement has $Q_s$-mass at most $c_0\delta$ meets the loss target. This proves (S2). The proof does not assume the existence of a payoff-maximizing encoder.

This equivalence at the precision scale holds up to fixed multiplicative constants in $\delta$. When $\delta$ tends to zero, it strengthens the fixed-fraction maximum-atom estimate in Part I. It concerns the prescribed payoff and the squared-visibility tilt; it does not bound total classical communication in a network.

#### 3. The probability input needed for the asymptotic statements

Write $Y_m=D_{m+1}$ for the geometric repeater chain. Lemmas 4 and 5 of Part I supply, uniformly on compact nonnegative tilt intervals,

$$
Z_m(t)=a(t)e^{mP(t)}(1+O(\gamma^m)),\quad
\mu_t=-P'(t)>0,\quad \sigma_t^2=P''(t)>0, \tag{S3}
$$

where $P$ is analytic, $a(t)>0$, $P(0)=0$, and $\gamma<1$. They also imply a uniform central local estimate

$$
c/\sqrt m\le Q_{m,t}(k)\le C/\sqrt m
\quad\text{when }|k-m\mu_t|\le1, \tag{S4}
$$

including both parities. At zero tilt they give

$$
\sup_k\Pr(Y_m=k)\le C/\sqrt m,\quad
\operatorname{Var}Y_m=O(m),\quad
\frac{Y_m-m\mu_0}{\sigma_0\sqrt m}\Rightarrow N(0,1). \tag{S5}
$$

The ordinary central limit follows either from the spectral characteristic-function expansion or from the two-peak local limit plus tightness. The alternating parity contribution averages to zero in distribution functions. The exact geometric-chain mean is $m\mu_0$; an $O(1)$ mean error would not affect the results.

The same properties hold for $Y_m\sim\operatorname{Binomial}(m,\theta)$, with

$$
P(t)=\log(1-\theta+\theta e^{-t}),\quad
\mu_t=\theta_t=\frac{\theta e^{-t}}{1-\theta+\theta e^{-t}},\quad
\sigma_t^2=\theta_t(1-\theta_t). \tag{S6}
$$

For the geometric repeater chain, (S3)–(S5) are proved in Part I, Lemmas 4 and 5. The binomial identities in (S6) follow from direct finite-product calculations, and the central bounds follow from Stirling's formula. Application to other integer-valued sequences is conditional on the input properties listed above; no such generalization is needed for the geometric repeater chain.

#### 4. A sharp cardinality law throughout subexponential precision

**Theorem S3.** Fix $\alpha>0$ and let $\delta_m$ decrease to zero with $a_m=\log(1/\delta_m)=o(m)$. Under (S3)–(S4),

$$
K_m(\delta_m)\sim
2\sigma_s\sqrt{2m\log(1/\delta_m)}. \tag{S7}
$$

In particular, for every fixed $\beta>0$,

$$
K_m(m^{-\beta})\sim2\sigma_s\sqrt{2\beta m\log m}. \tag{S8}
$$

This statement is for fixed positive $\alpha$ and does not assert uniformity as $\alpha$ tends to zero.

**Upper bound.** For any fixed $\epsilon>0$, use the integer interval centered at $m\mu_s$ with radius

$$
w_+=(1+\epsilon)\sigma_s\sqrt{2ma_m}.
$$

For the upper tail, use the moment-generating ratio $Z_m(s-h)/Z_m(s)$; for the lower tail, use $Z_m(s+h)/Z_m(s)$. The optimizing small $h$ is $w_+/(m\sigma_s^2)(1+o(1))$. Taylor expansion of $P$ gives both tail bounds

$$
Q_{m,s}(|Y_m-m\mu_s|>w_+)
\le 2\exp\{-(1+\epsilon)^2a_m+o(a_m)\}.
$$

Here the cubic remainder is $O(a_m^{3/2}/\sqrt m)=o(a_m)$, and the positive prefactors $a(t)$ have bounded logarithms. Since $a_m$ tends to infinity, this is at most $c_0\delta_m$ for all large $m$. The interval remains in nonnegative ages because its radius is $o(m)$. Apply (S2).

**Lower bound.** Let $w_-=(1-\epsilon)\sigma_s\sqrt{2ma_m}$. For every integer $k$ with $|k-m\mu_s|\le w_-$, choose the unique nearby $t_k$ with $\mu_{t_k}=k/m$; it exists because $P''(s)>0$ and $t_k=s+O(\sqrt{a_m/m})$. Changing tilt gives

$$
Q_{m,s}(k)=\frac{Z_m(t_k)}{Z_m(s)}
e^{(t_k-s)k}Q_{m,t_k}(k).
$$

The local estimate (S4) and the pressure expansion imply, uniformly on this interval,

$$
Q_{m,s}(k)\ge\frac{c}{\sqrt m}
\exp\{-(1-\epsilon)^2a_m+o(a_m)\}.
$$

A set missing $Q_s$-mass at most $C_\alpha\delta_m$ can omit at most $C_\alpha\delta_m$ divided by the preceding probability lower bound atoms of the interval. This number is

$$
O(\sqrt m)\exp\{-[1-(1-\epsilon)^2]a_m+o(a_m)\}
=o(\sqrt{ma_m}).
$$

Thus $N_Q(C_\alpha\delta_m)\ge(1-o(1))(2w_-+1)$. Apply (S2) and let $\epsilon$ decrease to zero. This proves (S7).

#### 5. Entropy under exponentially decreasing relative loss

Define

$$
\mathcal H_m(\delta)=\inf\{H_2(B):L(B)\le\delta J_{m,\infty}\}.
$$

Here $\delta$ denotes relative loss, so this quantity is $H_{m+1}(1-\delta)$ in the notation of Part I. Put

$$
I(t)=tP'(t)-P(t)=-t\mu_t-P(t),
\quad r(t)=(s-t)\mu_t+P(s)-P(t),\quad 0\le t\le s. \tag{S9}
$$

Strict convexity gives $I(0)=0$, $I(t)>0$ for $t>0$, and

$$
r(s)=0,\quad r(0)=r_c:=s\mu_0+P(s)>0,\quad
r'(t)=-(s-t)P''(t)<0\quad(0< t< s). \tag{S10}
$$

Hence, for each $0< r< r_c$, there is a unique $t_r\in(0,s)$ with $r(t_r)=r$.

**Theorem S4.** If $\log(\delta_m)/m$ tends to $-r$ for a finite $r>0$, then

$$
\lim_{m\to\infty}-\frac1m\log\mathcal H_m(\delta_m)
=\begin{cases}
I(t_r),&0< r< r_c,\\
0,&r\ge r_c.
\end{cases} \tag{S11}
$$

If $\delta_m$ tends to zero subexponentially, the limit is $I(s)$, agreeing with the fixed-retained-fraction result in Part I, Theorem 9. No entropy-minimizing encoder is assumed to exist.

##### 5.1 Achievability below the critical rate

Fix $0< t< t_r$, so $r(t)>r$. Give separate labels to all integers $k\le\lfloor m\mu_t\rfloor$ and use one label for the rest. Under $Q_s$,

$$
Q_{m,s}(Y_m>m\mu_t+O(1))
\le \frac{Z_m(t)}{Z_m(s)}e^{-(s-t)m\mu_t+O(1)}
=\exp\{-mr(t)+O(1)\}.
$$

By the singleton/residual loss bound, this encoder meets the target for large $m$. Its nonresidual probability obeys

$$
\varepsilon_m:=\Pr(Y_m\le m\mu_t+O(1))
\le e^{tm\mu_t+O(1)}Z_m(t)
=\exp\{-mI(t)+O(1)\}.
$$

There are $O(m)$ nonresidual labels. Consequently

$$
H_2(B)\le h_2(\varepsilon_m)+\varepsilon_m\log_2 O(m)
\le\exp\{-mI(t)+o(m)\}.
$$

Let $t$ increase to $t_r$. This gives the lower bound $I(t_r)$ on the exponential decay rate of the infimum.

##### 5.2 A two-atom converse valid for every randomized encoder

For two distinct ages $i,j$, let $p_{\min}=\min(\Pr(Y=i),\Pr(Y=j))$. A countable label distribution has a largest atom $b_*$. Put $\epsilon=1-\Pr(B=b_*)$. If $\epsilon\le p_{\min}/2$, then the joint masses of $(Y=i,B=b_*)$ and $(Y=j,B=b_*)$ are each at least $p_{\min}/2$. For any conditional mean $c$ of this bin,

$$
a(v_i-c)^2+b(v_j-c)^2
\ge\frac{ab}{a+b}(v_i-v_j)^2
\ge\frac{p_{\min}}4(v_i-v_j)^2.
$$

By (S1),

$$
L(B)\ge\frac{c_0p_{\min}}4(v_i-v_j)^2. \tag{S12}
$$

Therefore, if the prescribed loss is smaller than the right side, $\epsilon>p_{\min}/2$ and

$$
H_2(B)\ge-\log_2\Pr(B=b_*)
\ge\frac{p_{\min}}{2\log2}. \tag{S13}
$$

This argument neither assumes a deterministic encoder nor requires its largest bin to be an interval.

Fix $t>t_r$ with $t< s$, and choose $i=\lfloor m\mu_t\rfloor$ and $j=i+1$. The central local estimate at $t$ gives

$$
p_{\min}\ge\exp\{-mI(t)-O(\log m)\},\quad
(v_i-v_j)^2=(1-e^{-\alpha})^2e^{-si}.
$$

The right side of (S12) is thus at least

$$
\exp\{-m[I(t)+s\mu_t]-O(\log m)\}
=\exp\{mP(s)-mr(t)-O(\log m)\}.
$$

The allowed loss is at most $\delta_mZ_m(s)=\exp\{mP(s)-mr+o(m)\}$. As $r(t)< r$, it is eventually smaller than (S12). The uniform lower entropy bound (S13) proves $\limsup_{m\to\infty}[-\log\mathcal H_m(\delta_m)/m]\le I(t)$. Let $t$ decrease to $t_r$.

For $r\ge r_c$, use any $t\in(0,s)$, for which $r(t)< r$, and then let $t$ decrease to zero. Conversely, the full label $B=Y_m$ has $H_2(Y_m)=O(\log m)$ by the variance bound, so the exponential rate cannot be negative in the limit. This proves the zero exponent in (S11).

For subexponential $\delta_m$ tending to zero, the achievability above works for every fixed $t< s$. Let $t$ increase to $s$. The converse follows from Part I, Theorem 9, because $1-\delta_m\ge1/2$ eventually.

#### 6. The exact Gaussian entropy transition

The zero exponential rate at $r\ge r_c$ conceals a sharp change in scale. It can be resolved without a full large-deviation theorem.

**Theorem S5.** Under (S3) at $s$ and (S5), if a fixed real $z$ satisfies

$$
\log\delta_m=-r_cm-s\sigma_0z\sqrt m+o(\sqrt m),
$$

then

$$
\lim_{m\to\infty}\frac{\mathcal H_m(\delta_m)}{\log_2m}
=\frac12\Phi(z), \tag{S14}
$$

where $\Phi$ is the standard normal distribution function. In particular,

$$
\mathcal H_m(e^{-r_cm})\sim\tfrac14\log_2m. \tag{S15}
$$

If instead $\log(\delta_m)/m$ tends to $-r$ with $r>r_c$, then

$$
\mathcal H_m(\delta_m)\sim\tfrac12\log_2m. \tag{S16}
$$

##### 6.1 Entropy of a censored integer statistic

Let $T_t=Y_m$ when $Y_m\le t$ and $T_t=*$ otherwise, where $t=O(m)$. If

$$
\frac{t-m\mu_0}{\sigma_0\sqrt m}\to z,
$$

then

$$
\frac{H_2(T_t)}{\log_2m}\to\tfrac12\Phi(z). \tag{S17}
$$

For the lower bound, use $p_{\max}\le C/\sqrt m$: the singleton part contributes at least

$$
\Pr(Y_m\le t)(\tfrac12\log_2m-\log_2C),
$$

and the residual contribution is nonnegative. The central limit gives the limit inferior in (S17).

For the upper bound, put $p=\Pr(Y_m\le t)$. Then $H(T_t)=h_2(p)+pH(Y_m\mid Y_m\le t)$. The conditional variance is at most $\operatorname{Var}(Y_m)/p=O(m)/p$. An integer variable of variance $v$ has entropy at most $\tfrac12\log_2(2\pi e(v+1/12))$: add an independent uniform variable on $[-1/2,1/2]$, observe that the differential entropy of the resulting disjoint unit cells equals the discrete entropy, and apply the Gaussian entropy bound. Since $p$ tends to $\Phi(z)\in(0,1)$, the upper bound in (S17) follows.

##### 6.2 Achievability in the critical window

Take

$$
t_m=\left\lceil\frac{-\log\delta_m-\log(c_0Z_m(s))}{s}\right\rceil.
$$

Use the censored label $T_{t_m}$. The residual loss obeys

$$
L(T_{t_m})\le\mathbb E[e^{-sY_m}\mathbf1_{Y_m>t_m}]
\le e^{-st_m}\le c_0\delta_mZ_m(s)\le\delta_mJ_{m,\infty}.
$$

By the pressure expansion and $r_c=s\mu_0+P(s)$, this cutoff is

$$
t_m=m\mu_0+\sigma_0z\sqrt m+o(\sqrt m).
$$

Equation (S17) proves the upper bound in (S14).

##### 6.3 Converse by decoding the censored statistic

Fix $\epsilon>0$ and choose

$$
t_m^-=\lfloor m\mu_0+\sigma_0(z-\epsilon)\sqrt m\rfloor.
$$

Decode $T_{t_m^-}$ from the conditional mean visibility. Use the arithmetic midpoint between $\exp(-\alpha t_m^-)$ and $\exp(-\alpha(t_m^-+1))$ to separate the residual symbol; above this midpoint, round to the nearest retained grid value. Every decoding error entails

$$
|V-\widehat V_B|\ge\tfrac12(1-e^{-\alpha})e^{-\alpha t_m^-}.
$$

By (S1), every admissible encoder has error probability at most

$$
e_m\le C_\alpha\delta_mZ_m(s)e^{st_m^-}
\le\exp\{-s\sigma_0\epsilon\sqrt m+o(\sqrt m)\}. \tag{S18}
$$

The censored alphabet has $O(m)$ symbols. Fano's elementary inequality gives

$$
H_2(T_{t_m^-}\mid B)\le h_2(e_m)+e_m\log_2 O(m)=o(1).
$$

For completeness, this inequality follows by adjoining the error indicator: on correct decoding, the symbol is determined; on error, the number of possibilities is at most one less than the alphabet size. This argument requires no theorem about a communication channel or a quantum decoder.

It follows that $H_2(B)\ge I(T_{t_m^-};B)\ge H_2(T_{t_m^-})-o(1)$. Apply (S17) with $z-\epsilon$ and then let $\epsilon$ decrease to zero. The bounds are uniform over all encoders, so they also hold for the infimum. This proves (S14).

For $r>r_c$, repeat the converse with $t_m=m\mu_0+\sigma_0L\sqrt m$ for any fixed $L$. Its error decays exponentially in $m$ because $r-r_c>0$. The lower coefficient is at least $\Phi(L)/2$; let $L$ tend to infinity. The full label has entropy $\tfrac12\log_2m+O(1)$, proving (S16).

The Gaussian window is centered on the ordinary operational law, not on the squared-visibility tilted law. Increasing the demanded precision eventually forces labels to resolve histories that are typical in the original distribution even though they have exponentially negligible relative contribution to the full-label payoff.

#### 7. Explicit Bernoulli phase diagram

For $Y_m\sim\operatorname{Binomial}(m,\theta)$, write $q=\theta_s$ and

$$
D(u\|v)=u\log\frac uv+(1-u)\log\frac{1-u}{1-v}.
$$

Then

$$
r_c=D(\theta\|q),\qquad I(s)=D(q\|\theta).
$$

For $0< r< r_c$, let $u_r$ be the unique point in $(q,\theta)$ satisfying $D(u_r\|q)=r$. The entropy exponent is

$$
-m^{-1}\log\mathcal H_m(e^{-rm})\longrightarrow D(u_r\|\theta). \tag{S19}
$$

This shows explicitly that the fixed-retention exponent and the critical precision exponent are opposite directed relative entropies; they are generally not equal.

The critical window (S14) has $\sigma_0=\sqrt{\theta(1-\theta)}$. The subexponential cardinality law (S7) has $\sigma_s=\sqrt{q(1-q)}$. These two variances come from different measures and must not be interchanged.

There is also a complete exponential-precision cardinality law for this finite-support example. For fixed $r>0$, define

$$
a_r=\inf\{u\in[0,1]:D(u\|q)\le r\},\qquad
b_r=\sup\{u\in[0,1]:D(u\|q)\le r\}.
$$

Thus $a_r=0$ once $r\ge-\log(1-q)$, and $b_r=1$ once $r\ge-\log q$. Then

$$
\frac{K_m(e^{-rm})}{m}\longrightarrow b_r-a_r. \tag{S20}
$$

**Proof.** Chernoff bounds show that the integers in a slightly larger KL sublevel interval, with level $r+\epsilon$, miss at most $\exp\{-m(r+\epsilon)\}$ on each tail. By (S2), they give the upper bound. For any compact interval strictly inside $(a_r,b_r)$, Stirling's formula gives, uniformly on its lattice points, $Q_s(k)\ge\exp\{-m(r-c)+O(\log m)\}$ for some $c>0$. A set allowed to miss only $C_\alpha\exp(-rm)$ mass cannot omit even one such atom for large $m$. Hence it needs at least the interval's lattice length. Let the compact interval expand to $(a_r,b_r)$, and then let $\epsilon$ decrease to zero. Endpoints $0$ and $1$ do not affect a limit divided by $m$. This proves (S20), including the saturated case $b_r-a_r=1$.

Equation (S20) is not claimed for arbitrarily large $r$ in the geometric chain: that extension would require checking the appropriate negative-tilt pressure domain and its tail large deviations. The distribution-free sandwich (S2), the subexponential law (S7), and the entropy results (S11)–(S16) apply to that chain using the nonnegative-tilt results in Part I.

#### 8. The same precision transition for joint-code information rate

The scalar label entropy can be replaced by source information, the objective in the block-coding/log-loss representation in Part II. We now prove the corresponding precision results.

Generate a binary phase variable $Z$ from $Y_m$ by $\Pr(Z=0\mid Y_m)=(1+V_m)/2$. For every standard Borel auxiliary $U$ with $U-Y_m-Z$, let mutual information with subscript $2$ be in bits, and let subscript $\mathrm{nat}$ mean natural units. Define

$$
\Xi_m=I_{\rm nat}(Y_m;Z),\qquad
\mathcal R_m^{\rm near}(\delta)
=\inf\{I_2(Y_m;U):\Xi_m-I_{\rm nat}(Z;U)\le\delta\Xi_m\}. \tag{S21}
$$

The rate in this definition is in bits; both sides of its relevance constraint are in nats. This convention avoids an extra factor of $\log2$ in the rate's logarithmic leading coefficient.

Writing $J_0=g(\mathbb EV_m)$, direct binary-entropy identities give

$$
\Xi_m=(\log2)(J_\infty-J_0),\quad
I_{\rm nat}(Z;U)=(\log2)(J(U)-J_0),
$$

and hence

$$
\Xi_m-I_{\rm nat}(Z;U)=(\log2)L(U). \tag{S22}
$$

The strict pressure inequalities in Part I show that $J_0/J_\infty$ tends to zero exponentially: $J_0\le Z_m(\alpha)^2$, $J_\infty\ge c_0Z_m(s)$, and $2P(\alpha)< P(s)$. Therefore $\Xi_m/((\log2)J_\infty)$ tends to one. The information constraint is exactly $L(U)\le\delta'_mJ_\infty$, with

$$
\delta'_m=\delta_m(1-J_0/J_\infty),\qquad
\log\delta'_m=\log\delta_m+o(1). \tag{S23}
$$

**Theorem S6.** All the entropy limits (S11), (S14), and (S16) remain valid with $\mathcal H_m$ replaced by $\mathcal R_m^{\mathrm{near}}$, using the bit units in (S21). The subexponential precision exponent is also $I(s)$. The alphabet assertions concern a different resource and are not transferred to mutual information.

**Upper bounds.** Each deterministic censored label used above is an admissible auxiliary with $I_2(Y_m;U)=H_2(U)$. Apply the previous achievability constructions with $\delta'_m$. Equation (S23) leaves every hypothesis on the $m$ or $\sqrt m$ scale unchanged.

**Converse for $0< r< r_c$.** Fix $t\in(t_r,s)$, set $k_m=\lfloor m\mu_t\rfloor$, and censor $Y_m$ above $k_m$ to a residual symbol $T_m$. Round $\mathbb E[V_m\mid U]$ to this censored geometric grid, exactly as in Section 6.3. Equations (S1) and (S22) give a decoding error bound

$$
e_m\le C_\alpha\delta_mZ_m(s)e^{sk_m}
\le\exp\{-m[I(t)+r-r(t)]+o(m)\}. \tag{S24}
$$

The rate gap $r-r(t)$ is strictly positive. On the other hand, (S4) gives $\Pr(Y_m=k_m)\ge\exp\{-mI(t)-O(\log m)\}$. The upper bound from the same tilt is at most $\exp\{-mI(t)+O(1)\}$. As $I(t)>0$, the singleton's entropy contribution proves

$$
H_2(T_m)\ge\exp\{-mI(t)-O(\log m)\}. \tag{S25}
$$

The censored alphabet has $O(m)$ elements. Fano's bound is therefore

$$
H_2(T_m\mid U)\le h_2(e_m)+e_m\log_2 O(m)
=o(H_2(T_m)).
$$

Data processing now gives the stronger lower bound needed for a rate objective:

$$
I_2(Y_m;U)\ge I_2(T_m;U)
\ge(1-o(1))H_2(T_m).
$$

This is uniform over all auxiliaries, including those having large or infinite output entropy. It gives a decay exponent at most $I(t)$; let $t$ decrease to $t_r$. For $r\ge r_c$, the same proof holds for every $t>0$ with $t< s$, and letting $t$ decrease to zero gives exponent zero. The upper bound $I_2(Y_m;Y_m)=H_2(Y_m)=O(\log m)$ completes that branch.

**Converse in the critical window.** Use the censored cutoff of Section 6.3. Equations (S18) and (S23) give $H_2(T\mid U)=o(1)$. Consequently, $I_2(Y_m;U)\ge H_2(T)-o(1)$, and (S17) gives the lower coefficient $\Phi(z-\epsilon)/2$. Let $\epsilon$ decrease to zero. The proof for $r>r_c$ uses the same cutoff for an arbitrary fixed $L$ as before and gives coefficient one half.

**Subexponential precision.** To supply this endpoint without relying on a small output entropy, use the finite clipped-variance inequality (B13) in Part II. In natural units $R=I_{\mathrm{nat}}(Y;U)$ and $\Delta=I_{\mathrm{nat}}(Z;U)$, it states

$$
R\ge2e^{sx}
\left(\sqrt{(1-(EV)^2)\Delta}
-\sqrt{E[V^2\mathbf1_{Y\le x}]}\right)_+^2. \tag{S26}
$$

Its ingredients are binary relative entropy bounded above by chi-square, the $L^2$ triangle inequality after splitting $V$ at $Y=x$, and Pinsker's inequality applied to the clipped part, which lies in $[0,\exp(-\alpha x)]$. Thus (S26) does not assume a finite-entropy or dominant-atom auxiliary. Set $x=\mu m$ with fixed $0<\mu<\mu_s$. Tilted concentration gives $\mathbb E[V_m^2\mathbf1_{Y_m\le x}]=o(Z_m(s))$, while $\delta_m$ tending to zero implies that $\Delta$ is asymptotic to $\Xi_m$, of order $Z_m(s)$. Hence every admissible rate is at least a constant times $\exp(s\mu m)Z_m(s)$. Let $\mu$ increase to $\mu_s$. Its decay exponent is at most $-P(s)-s\mu_s=I(s)$, which matches the deterministic achievability. Dividing the rate by $\log2$ changes no exponent.

For exact relevance retention, conditional Jensen equality forces $V_m$, hence $Y_m$, to be determined by $U$. Thus the exact information rate is $H_2(Y_m)$, agreeing with the fully resolved endpoint of the limit. The interpretation of (S21) as a block-code communication rate uses the classical remote-log-loss coding theorem and the order of limits stated in Part II; it does not follow from the entropy bounds alone.

### References

[1] K. Goodenough, T. Coopmans, D. Towsley, *On noise in swap ASAP repeater chains: exact analytics, distributions and tight approximations*, Quantum **9**, 1744 (2025). DOI: [10.22331/q-2025-05-15-1744](https://doi.org/10.22331/q-2025-05-15-1744). Author version: [arXiv:2404.07146v5](https://arxiv.org/html/2404.07146v5).

[2] A. Bhatt, B. Nazer, O. Ordentlich, Y. Polyanskiy, *Information-Distilling Quantizers*, IEEE Transactions on Information Theory **67**(4), 2472--2487 (2021). DOI: [10.1109/TIT.2021.3059338](https://doi.org/10.1109/TIT.2021.3059338). [Author manuscript](https://people.lids.mit.edu/yp/homepage/data/info_distill.pdf).

[3] R. Namiki, L. Jiang, J. Kim, N. Lütkenhaus, *Role of syndrome information on a one-way quantum repeater using teleportation-based error correction*, Physical Review A **94**, 052304 (2016). DOI: [10.1103/PhysRevA.94.052304](https://doi.org/10.1103/PhysRevA.94.052304). [Accepted manuscript](https://link.aps.org/accepted/10.1103/PhysRevA.94.052304).

[4] L. Kamin, E. Shchukin, F. Schmidt, P. van Loock, *Exact rate analysis for quantum repeaters with imperfect memories and entanglement swapping as soon as possible*, Physical Review Research **5**, 023086 (2023). DOI: [10.1103/PhysRevResearch.5.023086](https://doi.org/10.1103/PhysRevResearch.5.023086). [arXiv:2203.10318](https://arxiv.org/abs/2203.10318).

[5] D. Ferré, L. Hervé, J. Ledoux, *Limit theorems for stationary Markov processes with $L^2$-spectral gap*, Annales de l'Institut Henri Poincaré, Probabilités et Statistiques **48**(2), 396--423 (2012). DOI: [10.1214/11-AIHP413](https://doi.org/10.1214/11-AIHP413). This is a methodological comparison, not a substitute for checking the two-peak lattice condition in Lemma 5.

[6] P. W. Shor, J. Preskill, *Simple Proof of Security of the BB84 Quantum Key Distribution Protocol*, Physical Review Letters **85**, 441--444 (2000). DOI: [10.1103/PhysRevLett.85.441](https://doi.org/10.1103/PhysRevLett.85.441). Classical background for the phase-error certificate; this draft does not re-prove the security theorem.

[GCT25] See [1].

[BNOP21] See [2].

[MCS21] Horodecki; Studziński; Kostecki; Sakarya; Yang. *Upper bounds on the leakage of private data and an operational approach to Markovianity*. Physical Review A 104, 052422 (2021). DOI: [10.1103/PhysRevA.104.052422](https://doi.org/10.1103/PhysRevA.104.052422). [Source](https://users.fuw.edu.pl/~kostecki/upper_bounds.pdf).

[HHHO09] K. Horodecki; M. Horodecki; P. Horodecki; J. Oppenheim. *General paradigm for distilling classical key from quantum states*. IEEE TIT 55(4), 1898–1929 (2009). DOI: [10.1109/TIT.2008.2009798](https://doi.org/10.1109/TIT.2008.2009798). [Source](https://arxiv.org/abs/quant-ph/0506189).

[RAINS01] Eric M. Rains. *A semidefinite program for distillable entanglement*. arXiv quant-ph/0008047v2 (2001). [Source](https://arxiv.org/pdf/quant-ph/0008047).

[DW05] Devetak; Winter. *Distillation of secret key and entanglement from quantum states*. Proceedings of the Royal Society A 461, 207–235 (2005). DOI: [10.1098/rspa.2004.1372](https://doi.org/10.1098/rspa.2004.1372). [Source](https://arxiv.org/pdf/quant-ph/0306078).

[FANG19] Fang; Wang; Tomamichel; Duan. *Non-asymptotic entanglement distillation*. IEEE TIT 65(10), 6454–6465 (2019). DOI: [10.1109/TIT.2019.2914688](https://doi.org/10.1109/TIT.2019.2914688). [Source](https://arxiv.org/pdf/1706.06221).

[CW14] Courtade; Weissman. *Multiterminal Source Coding Under Logarithmic Loss*. IEEE TIT 60(1), 740–761 (2014). DOI: [10.1109/TIT.2013.2288257](https://doi.org/10.1109/TIT.2013.2288257). [Source](https://people.eecs.berkeley.edu/~courtade/pdfs/CourtadeWeissman_TransITJan2014.pdf).

[WJ26] Han Wu; Hamdi Joudeh. *Exponential Error Bounds for Information Bottleneck Source Coding Problems*. IEEE TIT 72(6), 3597–3620 (2026). DOI: [10.1109/TIT.2026.3684477](https://doi.org/10.1109/TIT.2026.3684477). [Source](https://arxiv.org/pdf/2510.08364).

[AGKN13] Anantharam; Gohari; Kamath; Nair. *On Maximal Correlation, Hypercontractivity, and the Data Processing Inequality studied by Erkip and Cover*. arXiv:1304.6133 (2013). [Source](https://arxiv.org/pdf/1304.6133).

[RAG16] Maxim Raginsky. *Strong Data Processing Inequalities and Phi-Sobolev Inequalities for Discrete Channels*. IEEE TIT 62(6), 3355–3389 (2016). DOI: [10.1109/TIT.2016.2549542](https://doi.org/10.1109/TIT.2016.2549542). [Source](https://arxiv.org/pdf/1411.3575).

[OP22] Ordentlich; Polyanskiy. *Strong Data Processing Constant Is Achieved by Binary Inputs*. IEEE TIT 68(3), 1480–1481 (2022). DOI: [10.1109/TIT.2021.3130189](https://doi.org/10.1109/TIT.2021.3130189). [Source](https://people.lids.mit.edu/yp/homepage/data/2020_binsdpi.pdf).

[NS21] Ngampruetikorn; Schwab. *Perturbation Theory for the Information Bottleneck*. NeurIPS 34, 21008–21018 (2021). [Source](https://proceedings.neurips.cc/paper_files/paper/2021/file/af8d9c4e238c63fb074b44eb6aed80ae-Paper.pdf).

[LAL26] Yanxiao Liu; Sepehr Heidari Advary; Cheuk Ting Li. *Nonasymptotic Oblivious Relaying and Variable-Length Noisy Lossy Source Coding*. IEEE TIT 72(7), 4555–4564 (2026). DOI: [10.1109/TIT.2026.3690044](https://doi.org/10.1109/TIT.2026.3690044). [Source](https://yanxiaoliu-mike.github.io/preprints/preprint_bottleneck.pdf).

[WH17] Watanabe; Hayashi. *Finite-length analysis on tail probability for Markov chain and application to simple hypothesis testing*. Annals of Applied Probability 27(2), 811–845 (2017). DOI: [10.1214/16-AAP1216](https://doi.org/10.1214/16-AAP1216). [Source](https://arxiv.org/pdf/1401.3801).

[KPV15] Kostina; Polyanskiy; Verdu. *Variable-Length Compression Allowing Errors*. IEEE TIT 61, 4316–4330 (2015). DOI: [10.1109/TIT.2015.2438831](https://doi.org/10.1109/TIT.2015.2438831). [Source](https://people.lids.mit.edu/yp/homepage/data/vlfcompr.pdf).

[LIU23] Jingbo Liu. *A Few Interactions Improve Distributed Nonparametric Estimation, Optimally*. IEEE TIT 69(12), 7867–7886 (2023). DOI: [10.1109/TIT.2023.3309920](https://doi.org/10.1109/TIT.2023.3309920). [Source](https://arxiv.org/pdf/2107.00211).

[SVL22] Shchukin; van Loock. *Optimal entanglement swapping in quantum repeaters*. Physical Review Letters 128, 150502 (2022). DOI: [10.1103/PhysRevLett.128.150502](https://doi.org/10.1103/PhysRevLett.128.150502). [Source](https://arxiv.org/pdf/2109.00793).

[BK13] Berend; Kontorovich. *On the concentration of the missing mass*. Electronic Communications in Probability 18, no.3, 1–7 (2013). DOI: [10.1214/ECP.v18-2359](https://doi.org/10.1214/ECP.v18-2359). [Source](https://arxiv.org/pdf/1210.3248).

[AMN20] Arbel; Marchal; Nguyen. *On strict sub-Gaussianity, optimal proxy variance and symmetry for bounded random variables*. ESAIM: Probability and Statistics 24, 39–55 (2020). DOI: [10.1051/ps/2019018](https://doi.org/10.1051/ps/2019018). [Source](https://www.numdam.org/item/10.1051/ps/2019018.pdf).
