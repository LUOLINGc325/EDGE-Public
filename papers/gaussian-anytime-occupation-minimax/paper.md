# The price of anytime validity under Gaussian and Gamma inflation

## Abstract

Consider a Gaussian location null and a Gaussian alternative with larger covariance. The null mean is unrestricted. Under the alternative, a latent mean is sampled once and held fixed. We prove that the optimal fixed-horizon log-evidence benchmark incurs an asymptotic anytime-validity loss of \(\tfrac12\log\det\Sigma\), where the null covariance is the identity and the alternative covariance is \(\Sigma\succeq I\). The result applies to a Gaussian mean prior whose support contains the variance-inflated subspace, or to a prior with positive log-Lipschitz density on such a subspace. It also gives the exact limiting loss in the worst case over an unknown mean. When the mean is fixed and known, a full-filtration e-process achieves a strictly smaller loss uniformly over all horizons. If \(r=\operatorname{rank}(\Sigma-I)\), the difference from the limiting constant is \(O((\log\log T/\log T)^{1/(2+r/2)})\). The lower bound uses a randomized hit index with geometrically decreasing probabilities beyond an occupation budget. Its mean log loss is controlled by averaging the occupancy overflow across observation times. In a non-Gaussian Gamma scale experiment the same device gives the exact regret in a large-start limit, with the fixed-horizon benchmark supplied by an exact Beta scale mixture.

## 1. Gaussian experiment and result

Fix \(d\geq1\) and a positive definite \(\Sigma\succeq I_d\). Let \(P_\theta=N_d(\theta,I_d)^{\otimes\infty}\), \(\theta\in\mathbb R^d\), and \(Q_\mu=N_d(\mu,\Sigma)^{\otimes\infty}\). Write \(Q_\pi=\int Q_\mu\,\pi(d\mu)\). The draws under each \(Q_\mu\) are independent; the mean \(\mu\) is common to all draws under \(Q_\pi\). The filtration is \(\mathcal F_t=\sigma(X_1,\ldots,X_t)\). An e-process is a nonnegative adapted process \(E\), with \(E_0=1\), such that \(\mathbb E_{P_\theta}E_\tau\leq1\) for every \(\theta\) and every bounded stopping time \(\tau\). All logarithms are natural.

Let
\[
A=I-\Sigma^{-1},\qquad c_\Sigma=\sqrt{\det\Sigma},\qquad
V_t=c_\Sigma^{-(t-1)}
 \exp\left(\frac12\sum_{i=1}^t
   (X_i-\bar X_t)^{\mathsf T}A(X_i-\bar X_t)\right)
 \quad(t\geq1),\qquad V_0=1.
\]
Define
\[
\Gamma_T(\pi)=\inf_E\max_{0\leq t\leq T}\mathbb E_{Q_\pi}\log(V_t/E_t),
\quad
\Gamma_T^{\mathrm{worst}}=\inf_E\sup_{\mu\in\mathbb R^d}
                    \max_{0\leq t\leq T}\mathbb E_{Q_\mu}\log(V_t/E_t).
\]
A zero e-value on a set of positive alternative mass gives infinite log regret.

**Theorem.** Let \(D=\operatorname{range}(\Sigma-I)\), \(r=\dim D\), and let \(L\) be a linear subspace containing \(D\). Suppose \(\pi\) is either a centered Gaussian positive definite on \(L\), or a probability law with density \(f>0\) on \(L\) for which \(\log f\) is globally Lipschitz. If \(r>0\), there exist \(K,T_0<\infty\), depending on the fixed experiment and prior, such that, for integer \(T\geq T_0\),
\[
0\leq \log c_\Sigma-\Gamma_T(\pi)
  \leq K\left(\frac{\log\log T}{\log T}\right)^{1/(2+r/2)}.
\tag{1}
\]
The same bound holds for \(\Gamma_T^{\mathrm{worst}}\), with \(K,T_0\) for any one admissible prior. If \(r=0\), both regrets are identically zero.

In particular, for the scalar model of Corenflos with \(s>1\) and \(\rho>0\), take \(\Sigma=s^2\) and \(\pi=N(0,\rho^2)\). The limit is \(\log s\). The limit in the worst case over the mean is also \(\log s\). The fixed-known-mean alternative has a different limit, as shown by the uniform strict upper bound in Section 4.

### Gaussian fixed-horizon comparator and upper bound

For \(t\geq1\) let \(P_t^*\) be the time-\(t\) null mixture with mean prior \(\pi*N(0,(\Sigma-I)/t)\), allowing a singular convolution factor. Under \(Q_\pi\) the sample mean has distribution \(\pi*N(0,\Sigma/t)\). It has the same distribution under \(P_t^*\). An orthogonal transform in the sample index separates the scaled sample mean and \(t-1\) independent residuals. The latter have covariance \(\Sigma\) under the alternative and covariance \(I_d\) under the null, and they are independent of the mean. Hence \(dQ_{\pi,t}/dP_t^*=V_t\). Since the residual laws are the same under all \(P_\theta\), \(\mathbb E_{P_\theta}V_t=1\). For any time-\(t\) e-variable \(B\), \(\mathbb E_{Q_\pi}(B/V_t)\leq1\), so Jensen's inequality proves the log optimality of \(V_t\). The same reasoning gives the comparator for a fixed alternative mean by putting \(\pi=\delta_\mu\).

For each \(\theta\) let \(L_t^\theta\) denote the likelihood ratio of \(N_d(\theta,\Sigma)^{\otimes t}\) to \(P_{\theta,t}\). The decomposition of the quadratic sum about \(\theta\) yields
\[
\frac{V_t}{c_\Sigma}
  =L_t^\theta
     \exp\bigl(-\tfrac t2(\bar X_t-\theta)^{\mathsf T}
                       A(\bar X_t-\theta)\bigr)
  \leq L_t^\theta .
\]
Thus the process equal to \(V_t/c_\Sigma\) at \(t\geq1\) and to one at zero is valid on the full filtration by optional sampling. It incurs regret \(\log c_\Sigma\) at every positive time for every \(\mu\). If \(r=0\), \(V_t=1\) and this process already attains zero. Fixed-horizon log optimality makes regret nonnegative. We henceforth take \(r>0\).

## 2. A stopped-null measure with weighted hit ranks

Here is a device for proving lower bounds in any filtered experiment with dominated laws and a fixed-horizon ratio \(V_t=dQ_t/dP_t^*\) as above. Assume \(V_t>0\) and \(\mathbb E_Q|\log V_t|<\infty\) at the times used. Choose deterministic \(1\leq t_1<\cdots < t_J\), a null parameter prior \(\pi\), and jointly measurable events \(B_j(\theta)\in\mathcal F_{t_j}\). Put
\[
N_j(\theta)=\sum_{i=1}^j\mathbf1_{B_i(\theta)},\qquad N_0(\theta)=0 .
\]
Independently sample a positive integer \(K_0\) with probabilities \(w_k\). For each fixed null parameter, stop at the \(K_0\)-th hit, or at the deterministic sentinel \(t_J+1\) if there are fewer hits. This defines a probability law \(M\) on stopped prefixes, with time-\(t_j\) density
\[
m_j(x)=\int p_{\theta,t_j}(x)\,\mathbf1_{B_j(\theta)}\,
                           w_{1+N_{j-1}(\theta)}\,\pi(d\theta).
\tag{2}
\]
For any full-filtration e-process, its stopped expectation under \(M\) is at most one by conditioning on each fixed \((\theta,K_0)\). The sentinel retains the missing mass.

Let \(B\) choose a time \(t_j\) uniformly and then use \(P_{t_j}^*\), and write \(Q^\xi\) for the same time mixture of \(Q_{t_j}\). Mix the null laws as \(P^\gamma=\gamma B+(1-\gamma)M\), with \(0<\gamma < 1\). On the grid define \(a_j=m_j/p_{t_j}^*\), using a density of \(P_{t_j}^*\) under a common dominating measure. Change of measure and Jensen's inequality give
\[
\max_{t\leq t_J}\mathbb E_Q\log(V_t/E_t)
 \geq \frac1J\sum_{j=1}^J
                \mathbb E_Q\log\bigl(\gamma+(1-\gamma)J a_j\bigr).
\tag{3}
\]
To justify the logarithms, \(P^\gamma\geq\gamma B\) and \(\mathbb E_{Q^\xi}|\log(dQ^\xi/dB)|<\infty\). Thus \(D(Q^\xi\Vert P^\gamma)\) is finite. The logarithm of \(dP^\gamma/dB\) is bounded below by \(\log\gamma\), and its positive part is bounded by \(\log^+ V_{t_j}+\log^+(dP^\gamma/dQ^\xi)\) on the \(Q^\xi\) support. The latter term integrates to at most one. On the grid, \(\log^+E_{t_j}\leq\log^+V_{t_j}+\log^+(E_{t_j}/V_{t_j})\), whose expectation is finite because \(\mathbb E_Q(E_{t_j}/V_{t_j})\leq1\). The entropy inequality logs are consequently valid even if an e-process has infinite regret. Applying \(\mathbb E_{Q^\xi}\log E_\tau\leq D(Q^\xi\Vert P^\gamma)\) and expanding that divergence gives (3).

### An overflow bound that averages over observation times

Let \(m\geq2\), \(0 < q < 1\), \(J=\lfloor m/q\rfloor\), and let \(C_j\) be the number of successes among the first \(j\) independent Bernoulli(\(q\)) trials. Then
\[
\frac1J\sum_{j=0}^{J-1}\mathbb E(1+C_j-m)_+\leq 2 .
\tag{4}
\]
Indeed, if \(\tau_m\) is the trial of the \(m\)-th success, then
\(\mathbb E(C_j-m)_+=q\mathbb E(j-\tau_m)_+\), by independence of the trials after \(\tau_m\). Summing over \(j\) and using \(\sum_{j=0}^{J-1}(j-\tau_m)_+\leq (J-\tau_m)_+^2/2\) gives an upper bound \(q\mathbb E(J-\tau_m)_+^2/(2J)\). Since \(J\leq \mathbb E\tau_m=m/q\) and \(\operatorname{Var}\tau_m=m(1-q)/q^2\), this is at most \(m(1-q)/(2Jq)\leq1\). Adding one gives (4). If the law of the first \(J-1\) indicators is within \(1/J\) in total variation of the product law, the bound is at most three. In fact the average of the positive parts in (4) lies in \([0,J]\).

Use the hit-rank weights
\[
w_k=Z_m^{-1}e^{-(k-m)_+/\sqrt m},
\qquad
Z_m=m+(e^{1/\sqrt m}-1)^{-1}\leq m+\sqrt m.
\tag{5}
\]
A constant weight up to \(m\) keeps the mass per early hit close to \(1/m\). Beyond \(m\), the logarithm of the weight changes by the overflow divided by \(\sqrt m\). Hence (4) yields an averaged log penalty of order \(m^{-1/2}\) once the historical hit counts are dominated by the Bernoulli prefixes.

## 3. Applying the measure to the Gaussian model

Write \(\Pi\) for the orthogonal projection onto \(D\). Let \(0<\varepsilon < 1/4\) be a precision parameter. Set \(\delta=\sqrt{\varepsilon}\), \(\eta=\varepsilon\), \(\gamma=\varepsilon\), and \(m=\lceil\varepsilon^{-2}\rceil\). Denote the restriction of \(\Sigma\) to \(D\) by \(\Sigma_D\), and define
\[
q=\Pr\{\|N_r(0,\Sigma_D)\|\leq(1+\eta)\delta\},
\qquad q_0=\Pr\{\|N_r(0,I_r)\|\leq\delta\},
\qquad J=\lfloor m/q\rfloor .
\]
In particular \(q\asymp \varepsilon^{r/2}\) as \(\varepsilon\downarrow0\), with constants for the fixed covariance. Use deterministic integer times \(t_j=n_0 b^{j-1}\) and windows
\[
B_j(\theta)=\{\|\Pi\sqrt{t_j}(\bar X_{t_j}-\theta)\|\leq\delta\}.
\]

Under \(Q_\pi\), condition on the true mean \(\mu\). Let \(Z_j=\sqrt{t_j}(\bar X_{t_j}-\mu)\). The projected path \((\Pi Z_j)\) is a stationary Gaussian AR(1) with lag-one coefficient \(b^{-1/2}\) and covariance \(\Sigma_D\) at each time. The relative entropy of its \(J\)-dimensional time law with respect to the product of its one-time laws is
\[
-\tfrac{r(J-1)}2\log(1-b^{-1}).
\tag{6}
\]
To see this, whiten the \(r\) Gaussian coordinates and use the triangular innovation representation. The trace against the reference covariance equals \(rJ\), and the determinant relative to the reference is \((1-b^{-1})^{r(J-1)}\). The law is the same for every \(\mu\).

Choose \(M\) so that \(\Pr(\max_j\|Z_j\|>M)\leq \varepsilon^2\). A union bound using the fixed one-time Gaussian law gives \(M=O(\sqrt{\log(J/\varepsilon)})\), uniformly in \(n_0,b\). For instance, \(M^2=2d\|\Sigma\|_{\mathrm{op}}\log(2dJ/\varepsilon^2)\) suffices. Take
\[
b=\left\lceil\max\{2,\,rJ^3,\, (M+\delta)^2/(\eta\delta)^2\}\right\rceil .
\tag{7}
\]
By (6) and Pinsker, the projected path is within \(1/J\) in total variation of the product law. Let \(C_j=\sum_{i\leq j}\mathbf1_{\{\|\Pi Z_i\|\leq(1+\eta)\delta\}}\) in the actual trial. Its prefixes obey the bound of three following (4).

On \(\max_i\|Z_i\|\leq M\), for every \(\theta\) for which \(B_j(\theta)\) occurs and every \(i < j\) the shift of its center relative to the true mean satisfies
\[
\|\Pi\sqrt{t_i}(\theta-\mu)\|
 \leq (M+\delta)\sqrt{t_i/t_j}
 \leq\eta\delta .
\tag{8}
\]
Thus \(N_{j-1}(\theta)\leq C_{j-1}\) simultaneously throughout the current posterior window. The good event used for this estimate may depend on later observations; each actual stopping rule from (2) uses only present and past windows.

### Local mass relative to the comparator

It remains to bound
\[
a^{\mathrm{loc}}_j(x)=
 \frac{\int p_{\theta,t_j}(x)\mathbf1_{B_j(\theta)}\pi(d\theta)}
      {p^*_{t_j}(x)}.
\]
All mean-mixture calculations can take place on \(L\). Indeed, since \(D\subseteq L\), the coordinates of \(L^\perp\) have covariance identity and zero mean, independent of the coordinates of \(L\) under every law used in the certificate. This identical factor cancels in the ratio. The argument still applies to arbitrary full-data e-processes.

Write \(x_*=\operatorname{proj}_L\bar x\). If the prior on \(L\) is \(N(0,\Omega)\) with \(\Omega\) positive definite there, let \(p_{\pi,t}\) denote the unstopped null mixture with this prior. The ratio \(p_{\pi,t}/p_t^*\) is the ratio at \(x_*\) of the Gaussian densities with covariances \(\Omega+I_L/t\) and \(\Omega+\Sigma_L/t\). Its log is bounded below by \(-C(1+\|x_*\|^2)/t\): the log determinants and inverse matrices are Lipschitz on the compact matrix segment obtained by varying \(1/t\) in \([0,1]\). Under the \(p_{\pi,t}\) mixture, the posterior of \(\sqrt t(\theta-x_*)\) has covariance \((I_L+\Omega^{-1}/t)^{-1}\) and mean \(-t^{-1/2}(I_L+\Omega^{-1}/t)^{-1}\Omega^{-1}x_*\). The projection onto \(D\) thus has covariance \(I_r+O(t^{-1})\) in operator norm and mean of norm \(O(\|x_*\|/\sqrt t)\). On the radius-\(\delta\) ball its log density relative to the standard \(r\)-variate Gaussian is bounded below by
\[
-C\left((1+\delta^2+\|x_*\|^2)/t+\delta\|x_*\|/\sqrt t\right),
\]
as follows by expanding the Gaussian quadratic form and determinant. Choose \(M_\mu=O(\sqrt{\log(1/\varepsilon)})\) so that \(\pi(\|\mu\|>M_\mu)\leq \varepsilon^2\), and take \(n_0=\lceil(1+M+M_\mu)^2\varepsilon^{-2}\rceil\). On the event
\(\mathcal H=\{\max_j\|Z_j\|\leq M,\,\|\mu\|\leq M_\mu\}\), \(\|x_*\|\leq M+M_\mu\) at each selected time. Those two density bounds yield \(a_j^{\mathrm{loc}}\geq \exp(-C\varepsilon)q_0\) uniformly in \(j\) on \(\mathcal H\).

For a positive log-Lipschitz density, write \(G_L\) for a standard Gaussian on \(L\) and \(h\) for the Lipschitz constant. The exact Gaussian convolution expression gives
\[
a_j^{\mathrm{loc}}=
\frac{\mathbb E[f(x_*+G_L/\sqrt{t_j})\mathbf1_{\{\|\Pi G_L\|\leq\delta\}}]}
     {\mathbb E[f(x_*+\Sigma_L^{1/2}G_L/\sqrt{t_j})]}.
\]
Bound the numerator from below using the factor
\(e^{-h(\delta+\|(I_L-\Pi)G_L\|)/\sqrt{t_j}}f(x_*)\) on the event in the expectation. The Gaussian projections are independent. Bound the denominator from above by \(f(x_*)\mathbb E e^{h\|\Sigma_L^{1/2}G_L\|/\sqrt{t_j}}\). Jensen in the lower expectation and the derivative of the log moment-generating function, bounded on the compact range \(0\leq t_j^{-1/2}\leq1\), give \(a_j^{\mathrm{loc}}\geq e^{-C/\sqrt{t_j}}q_0\) uniformly in \(x_*\) for \(\delta\leq1\). Choose \(n_0=\lceil\varepsilon^{-2}\rceil\) and \(\mathcal H=\{\max_j\|Z_j\|\leq M\}\). In either prior case, \(\Pr_{Q_\pi}(\mathcal H^c)\leq2\varepsilon^2\) and \(a_j^{\mathrm{loc}}\geq \exp(-C\varepsilon)q_0\) on \(\mathcal H\).

### Log regret and the horizon

Use (5) in (2). On \(\mathcal H\), domination (8) and the monotonicity of the weights give
\[
a_j\geq\frac{\exp(-C\varepsilon)q_0}{Z_m}
                     \exp\bigl(-(1+C_{j-1}-m)_+/\sqrt m\bigr).
\]
Consequently the logarithm in (3) is at least
\[
\log B_0 - (1+C_{j-1}-m)_+/\sqrt m,\qquad
B_0=(1-\gamma)J\,\exp(-C\varepsilon)q_0/Z_m .
\]
Off \(\mathcal H\) it is at least \(\log\gamma\). Averaging the first bound and using (4)–(7) yields
\[
\Gamma_{t_J}(\pi)\geq
 \log B_0-2\varepsilon^2(|\log B_0|+|\log\gamma|)-3/\sqrt m .
\tag{9}
\]
The lower bound \(Jq\geq m-q\), (5), and Gaussian densities on the balls give
\[
\frac{Jq}{Z_m}\geq\frac{m-q}{m+\sqrt m},
\qquad
\frac{q_0}{q}\geq
       c_\Sigma (1+\eta)^{-r}\exp(-\delta^2/2).
\]
The ratio \(q_0/q\) is also bounded above for sufficiently small \(\varepsilon\) by continuity and positivity of the Gaussian densities. Here \(\det\Sigma_D=\det\Sigma\). We obtain \(\log B_0\geq\log c_\Sigma-O(\varepsilon)\) and \(|\log B_0|=O(1)\). Thus (9) gives \(\Gamma_{t_J}(\pi)\geq\log c_\Sigma-C'\varepsilon\).

Finally, \(J=O(\varepsilon^{-(2+r/2)})\), and (7) and the choices of \(n_0\) give \(\log n_0+\log b=O(\log(1/\varepsilon))\). Hence \(t_J\leq\exp(C''\varepsilon^{-(2+r/2)}\log(1/\varepsilon))\). Monotonicity of \(\Gamma_T(\pi)\) in \(T\), and the choice \(\varepsilon=(C_1\log\log T/\log T)^{1/(2+r/2)}\) for sufficiently large \(C_1\), prove (1). For the worst-case regret, \(\sup_\mu\max_t \mathbb E_{Q_\mu}\log(V_t/E_t)\) is at least the maximum of its prior-averaged risks. The already established upper bound holds for every mean. This proves (1) for the worst-case regret as well.

## 4. A strict improvement when the alternative mean is known

Now let the alternative be \(Q_\mu=N_d(\mu,\Sigma)^{\otimes\infty}\) for a fixed known \(\mu\). Define \(\Gamma_T(\delta_\mu)\) by the same fixed-time comparator and full-filtration validity requirement. For every fixed \(\Sigma\succeq I\) with \(r=\operatorname{rank}(\Sigma-I)>0\), there is a constant \(\varepsilon_\Sigma>0\) and one e-process, independent of the time horizon, such that
\[
 0\leq \Gamma_T(\delta_\mu)
 \leq \log c_\Sigma-\varepsilon_\Sigma\quad (T\geq1).
\tag{10}
\]
Thus the positive-prior limit in (1) is discontinuous at the fixed-known-mean alternative. The limit as \(T\to\infty\) exists by monotonicity. The exact value of this smaller limit is not determined here.

By translation take \(\mu=0\). All vectors in the remainder of this proof are projected onto \(D=\operatorname{range}(\Sigma-I)\), with \(\Sigma_D\) the restricted covariance, \(A_D=I_D-\Sigma_D^{-1}\), and \(a_*=\lambda_{\min}(A_D)>0\). Write \(Z_t=\Pi\sqrt t\,\bar X_t\) and \(h_t(\theta)=\Pi\sqrt t\,\theta\). The ratio \(L_t^\theta\) defined above has
\[
\frac{L_t^\theta}{V_t/c_\Sigma}
 =\exp\!\left(\tfrac12(Z_t-h_t(\theta))^{\mathsf T}
                       A_D(Z_t-h_t(\theta))\right).
\tag{11}
\]
For each fixed null \(\theta\), we perturb the auxiliary alternative with mean \(\theta\) and covariance \(\Sigma\) by a bounded, normalized weight at one deterministic time depending on \(\theta\). The time is chosen so it occurs after the observation time when the standardized null parameter is in a suitable central region.

Fix \(a>0\) and put
\[
m_0=\det(I_D+2a\Sigma_D)^{-1/2},\qquad
c_0=a\,\operatorname{tr}\!\big[\Sigma_D(I_D+2a\Sigma_D)^{-1}\big]>0,
\qquad u=\sqrt{c_0/(2a)}.
\]
Choose \(R>4u\), to be set below. For \(\Pi\theta\ne0\) let
\[
S_\theta=\left\lceil\frac{R^2}{\|\Pi\theta\|^2}\right\rceil,\qquad
W_\theta=1+\eta\left[\exp\{-a\|\Pi\sqrt{S_\theta}
                     (\bar X_{S_\theta}-\theta)\|^2\}-m_0\right],
\]
with \(0<\eta < 1/2\). For \(\Pi\theta=0\), let \(W_\theta=1\). Under \(N_d(\theta,\Sigma)^{\otimes\infty}\), \(W_\theta\) has expectation one and is at least \(1-\eta\). The tilted alternative measure therefore has time-\(t\) likelihood ratio with respect to \(P_\theta\) given by
\[
\widetilde L_t^\theta=L_t^\theta
  \mathbb E_{N_d(\theta,\Sigma)^{\otimes\infty}}
             [W_\theta\mid\mathcal F_t].
\tag{12}
\]
This is a nonnegative \(P_\theta\) martingale starting at one. For \(t\geq S_\theta\), the conditional expectation is the realized weight, which is still at least \(1-\eta\).

Define \(E_t=\inf_\theta\widetilde L_t^\theta\). This pointwise infimum is measurable. Indeed partition the projected parameter space into the sets on which \(S_\theta\) takes a fixed integer value, together with the projected zero parameter. Choose a countable dense set in each of these parameter subsets with their relative Euclidean topology. For each fixed time and observation path, the ratio (12) is continuous in the projected parameter on each piece, since the conditional expectation is a Gaussian integral for \(t < S_\theta\) and an explicitly continuous weight for \(t\ge S_\theta\). The likelihood factor in (11) depends only on the projected parameter. Thus those countably many parameters give the same infimum. We have \(E_0=1\), and \(E\) is a full-filtration e-process by domination by the martingale (12) for each fixed null. For all sample paths at \(t\geq1\), (11) gives the lower bound
\[
 \frac{E_t}{V_t/c_\Sigma}\geq 1-\eta .
\tag{13}
\]

Suppose \(0\ne h=h_t(\theta)\) and \(t\le S_\theta\). Set \(k=t/S_\theta\) and \(y=Z_t-h\). Under the auxiliary alternative, the conditional law of \(\Pi\sqrt{S_\theta}(\bar X_{S_\theta}-\theta)\) has mean \(\sqrt{k}\,y\) and covariance \((1-k)\Sigma_D\), including \(k=1\). Its exponential-square expectation equals
\[
m(k,y)=\det(I_D+2a(1-k)\Sigma_D)^{-1/2}
        \exp\{-ak\,y^{\mathsf T}(I_D+2a(1-k)\Sigma_D)^{-1}y\}.
\]
The derivative of the log determinant factor with respect to \(k\) is at least \(c_0\) throughout \([0,1]\), as is seen from the eigenvalues of \(\Sigma_D\). The inverse matrix in the exponential is at most \(I_D\). Hence for \(\|y\|\leq u\),
\[
\log(m(k,y)/m_0)\geq k(c_0-a\|y\|^2)\geq k c_0/2 ,
\qquad m(k,y)-m_0\geq m_0 k c_0/2.
\tag{14}
\]
This lower bound measures the effect of the tilt before its defining time.

Choose \(\eta>0\) small enough that \((1-\eta)\exp(a_*u^2/2)>1+\eta\). For any \(Z_t\) and any \(\theta\) with \(\|Z_t-h_t(\theta)\|\geq u\), (11) and the lower weight bound give \(\widetilde L_t^\theta/(V_t/c_\Sigma)>1+\eta\). On \(\|Z_t\|\leq R-u\), every remaining parameter has \(\|h_t(\theta)\| < R\). If \(h_t(\theta)=0\), the normalized factor is at least one by (11) and the definition \(W_\theta=1\). If \(h_t(\theta)\ne0\), then \(t < S_\theta\) by the strict bound on its norm and (14) applies, so the normalized factor is again at least one. Taking infima gives this lower bound on the entire central event.

On the smaller event \(2u\leq\|Z_t\|\leq3u\), the remaining parameters additionally have \(\|h_t(\theta)\|\geq u\). As \(t\geq1\), rounding the defining time upward gives
\[
 k=\frac{t}{\lceil R^2t/\|h_t(\theta)\|^2\rceil}
    \geq \frac{\|h_t(\theta)\|^2}{R^2+\|h_t(\theta)\|^2}
    \geq \frac{u^2}{2R^2}.
\]
Put \(c_1=\min\{m_0c_0u^2/4,\,1\}>0\). If \(R\geq1\), (14) and the lower bound for the other parameters yield \(E_t/(V_t/c_\Sigma)\geq1+\eta c_1/R^2\) on this smaller event, uniformly in \(t\).

Under \(Q_0\), \(Z_t\) has the \(N_r(0,\Sigma_D)\) distribution for every \(t\). Let \(p_*=\Pr(2u\leq\|Z_t\|\leq3u)>0\). By (13) and the two deterministic regions,
\[
\mathbb E_{Q_0}\log\frac{E_t}{V_t/c_\Sigma}
 \geq p_*\log(1+\eta c_1/R^2)
       +\Pr(\|Z_t\|>R-u)\log(1-\eta).
\tag{15}
\]
The first term is of order \(R^{-2}\) with a positive constant. The Gaussian tail in the second term decreases exponentially in \(R^2\). We can fix \(R\) making this lower bound strictly positive. Take \(\varepsilon_\Sigma\) no larger than that bound and \(\tfrac12\log c_\Sigma\). The regret at time zero is zero. Equations (11)–(15) prove (10) with the same process for all horizons.

The distinction concerns the information about the alternative available when choosing the process. For each \(\mu\) there is a process tilted towards that \(\mu\); imposing one process for all \(\mu\), or averaging over a fixed positive prior, retains the full \(\log c_\Sigma\) loss. In the scalar inflation case this answers the convergence question of Corenflos for both \(\rho>0\) and \(\rho=0\), with different answers. It leaves open the exact smaller constant in the point-prior case.

## 5. A non-Gaussian transfer to scale experiments

The weighted stopping device in Section 2 also applies when the sufficient statistic has a nonsymmetric sampling law. Consider independent Gamma observations. Write \(\mathrm{Gamma}(k,\vartheta)\) for a Gamma distribution of shape \(k\) and scale \(\vartheta\). Under \(P_\theta\) an observation has law \(\mathrm{Gamma}(a,\theta/a)\), with unknown mean \(\theta>0\). Under \(Q_\mu\) it has law \(\mathrm{Gamma}(b,\mu/b)\), for fixed shapes \(a>b>0\). In the mixture \(Q_\pi\), the mean is drawn once, with \(\log\mu\) having a positive globally log-Lipschitz density \(f\) on \(\mathbb R\). Let \(V_t\) be the ratio of the two Dirichlet densities of the proportions \((X_i/\sum_{j=1}^t X_j)_{i=1}^t\), with \(V_1=1\). For integers \(1\le t_0\le T\), put
\[
\Gamma_{t_0,T}^{G}=\inf_E\max_{t_0\le t\le T}
                           \mathbb E_{Q_\pi}\log(V_t/E_t),
\]
over full-filtration e-processes for all \(P_\theta\).

**Theorem.** Put \(c_G=\sqrt{a/b}\). There is a finite \(C\) depending only on \(a,b\) and the Lipschitz bound of \(\log f\) such that, for each fixed \(t_0\) and all sufficiently large \(T\),
\[
 \log c_G-C\left(\frac{\log\log T}{\log T}\right)^{2/5}
       \leq \Gamma_{t_0,T}^{G}
       \leq \log c_G+C/t_0 .
\tag{16}
\]
In particular
\(\lim_{t_0\to\infty}\lim_{T\to\infty}\Gamma_{t_0,T}^{G}=\log c_G\).
The lower bound also applies when comparison times start at one. The stated iterated limit allows the minimum comparison time to increase. The full early-horizon limiting regret and the fixed-known-scale branch are separate questions.

**The fixed-time ratio.** Under every model the proportions and sample mean are independent. The proportions have Dirichlet parameters \((a,\ldots,a)\) and \((b,\ldots,b)\), respectively. If \(G_k\) has unit-scale Gamma shape \(k\), the alternative sample mean with mean parameter \(\mu\) has law \(\mu G_{bt}/(bt)\). Take a fresh \(B_t\sim\mathrm{Beta}(bt,(a-b)t)\). The beta–gamma identity \(B_t G_{at}\overset d=G_{bt}\) for independent factors shows that the null mixture with mean parameter \(\mu (a/b)B_t\) has this same sample-mean law. Integrating over \(\pi\) gives a time-\(t\) mixture \(P_t^*\) and \(dQ_{\pi,t}/dP_t^*=V_t\). Also \(\mathbb E_{P_\theta}V_t=1\) for every null. Therefore \(V_t\) is fixed-time log-optimal by Jensen, as in Section 1. Logarithms of the relevant Dirichlet coordinates are integrable because all their shape parameters are positive.

Let \(L_t^\theta\) be the ordinary likelihood martingale for the fixed-mean shape-\(b\) alternative with mean \(\theta\) against \(P_\theta\). If \(g_k\) is the density of \(G_k/k\), then
\[
 \frac{L_t^\theta}{V_t}
 =\frac{g_{bt}(\bar X_t/\theta)}{g_{at}(\bar X_t/\theta)}
 \ge d_t:=g_{bt}(1)/g_{at}(1)>0 .
\tag{17}
\]
The log ratio minus its value at one is \((a-b)t(x-1-\log x)\) at \(x=\bar X_t/\theta\). Put \(d_*=\inf_{t\ge t_0}d_t\). The process \(d_* V_t\) from \(t_0\) onward, zero at times \(1,\ldots,t_0-1\), and one at zero, is dominated by \(L^\theta\) for each null. Stirling's formula at fixed \(a,b\) gives \(-\log d_t=\log c_G+O(1/t)\) uniformly over positive integer \(t\), with a possibly larger constant at finitely many small times. This proves the upper bound.

**Local mixture mass.** Use the log-scale windows
\[
 B_j(\theta)=\{\,|\sqrt{t_j}(\log\bar X_{t_j}-\log\theta)|\le\delta\,\},
 \qquad t_j=n_0 B^{j-1}.
\]
Write \(Y=\log\bar X_t\) and let \(h_k\) be the density of \(\log(G_k/k)\). The local numerator in (2), with the hit-rank factor omitted, has a log-mean density factor \(\int_{|v|\le\delta/\sqrt t}f(Y-v)h_{at}(v)\,dv\). The comparator null mixture has log-mean factor \((f*h_{bt})(Y)\). Their proportional residual factors are identical. If \(f\) has log-Lipschitz constant \(H\geq0\), the density ratio is at least
\[
\frac{e^{-H\delta/\sqrt t}\Pr\{|\sqrt t\log(G_{at}/(at))|\le\delta\}}
     {\mathbb E \exp(H|\log(G_{bt}/(bt))|)} .
\tag{18}
\]
For fixed \(H\) the denominator is \(1+O_H(t^{-1/2})\). Indeed, \(U=G_{bt}/(bt)\) has variance \(1/(bt)\), \(|\log U|\le |U-1|(1+1/U)\), and \(\exp(H|\log U|)\le U^H+U^{-H}\). Use \(e^x-1\le xe^x\) for \(x\ge0\) and Cauchy–Schwarz. The needed positive and negative moments of \(U\) are bounded for sufficiently large \(t\) by their exact Gamma ratios and Stirling's formula.

On \(|v|\le1\), the density of \(\sqrt t\log(G_{at}/(at))\) at \(v\) is its limiting \(N(0,1/a)\) density times \(1+O_a(t^{-1/2})\), uniformly there. To verify this, apply the change of variables \(x=e^{v/\sqrt t}\) in \(g_{at}\). The ratio to the Gaussian uses \(at(e^{v/\sqrt t}-1-v/\sqrt t)=av^2/2+O_a(t^{-1/2})\) and the normalization \(g_{at}(1)/\sqrt t=\sqrt{a/(2\pi)}(1+O_a(1/t))\). Thus for \(\delta\le1\) the ratio in (18) is at least \(q_0e^{-C/\sqrt{t}}\), where \(q_0=\Pr\{|N(0,1/a)|\le\delta\}\).

**Independent blocks and overflow.** Set \(\delta=\sqrt\epsilon\), \(\eta=\gamma=\epsilon\), \(m=\lceil\epsilon^{-2}\rceil\), and \(q=\Pr\{|N(0,1/b)|\le(1+3\eta)\delta\}\) for \(0<\epsilon < 1/4\). Put \(J=\lfloor m/q\rfloor\). Conditional on the true \(\mu\), define
\[
Z_j=\sqrt{t_j}(\bar X_{t_j}/\mu-1),\qquad
D_j=\sqrt{t_j-t_{j-1}}\bigl(\bar X_{(t_{j-1},t_j]}/\mu-1\bigr),
\]
with preceding time zero for \(j=1\). The \(D_j\) are independent conditional on \(\mu\) and their laws do not depend on \(\mu\). For \(j>1\) the identity \(Z_j=B^{-1/2}Z_{j-1}+\sqrt{1-B^{-1}}D_j\) is exact. The independent indicators of \(|D_j|\le(1+3\eta)\delta\) have probabilities differing from \(q\) by at most \(C_b/\sqrt{n_0}\) by Berry–Esseen for Gamma sums. Thus their joint law is within \(1/J\) in total variation of \(J\) independent Bernoulli(\(q\)) trials if \(n_0\ge C_b^2 J^4\).

For \(M=C_b'\sqrt{\log(2J/\epsilon^2)}\), choose \(n_0\) sufficiently large that \(\Pr(\max_j|Z_j|>M)\le\epsilon^2\). This bound follows from the Gamma moment-generating function and a union bound. In detail the centered, variance-scaled Gamma sum has log moment-generating function bounded above by a fixed multiple of the squared argument for arguments of absolute value bounded by a fixed positive multiple of \(\sqrt{t_j}\). With \(n_0\ge C_b'' M^2\), a Chernoff bound at a multiple of \(M\) gives the claimed exponential tail. Increase \(n_0\) so that \(2M^2/\sqrt{n_0}\le\eta\delta/2\) and \(M/\sqrt{n_0}\le1/2\). On this event
\[
|\sqrt{t_i}\log(\bar X_{t_i}/\mu)-Z_i|\le\eta\delta/2
\quad\text{for every }i,
\]
by the log Taylor estimate. If the parameter \(\theta\) lies in the current window at \(j\), then the standardized shift of its log-location at any \(i < j\) is at most \((M+2\delta)/\sqrt B\). Choose the integer \(B\ge2\) so that this is at most \(\eta\delta/2\) and, as follows directly from the block identity, \((1+3\eta)\delta\sqrt{1-B^{-1}}\ge (1+3\eta/2)\delta +M/\sqrt B\). These inequalities can all be met by \(B\) bounded by a fixed polynomial in \(M,\epsilon^{-1}\). Then every earlier hit for that \(\theta\) implies \(|D_i|\le(1+3\eta)\delta\): in log coordinates the true centered deviation is at most \((1+\eta/2)\delta\), in linear coordinates at most \((1+3\eta/2)\delta\), and the block estimate completes the implication. The first block uses \(D_1=Z_1\).

Choose \(n_0\ge t_0\) also of at least order \(\epsilon^{-2}\), retaining a polynomial bound on \(n_0\) for fixed \(t_0\). The bounds just proved give the same inputs to (3)–(5) as in the Gaussian proof. The local ratio on the good event is at least \(q_0e^{-C\epsilon}\), the previous hit ranks are bounded by the independent-block prefix counts whose averaged overflow is at most three, and the bad event has probability at most \(\epsilon^2\). Finally \(q_0/q\ge c_G e^{-C_{a,b}\epsilon}\) by the normal densities on the two short intervals. The calculation leading to (9) gives
\[
 \Gamma_{t_0,t_J}^{G}\ge\log c_G-C\epsilon .
\]
Because \(q\) is of order \(\epsilon^{1/2}\), we have \(J=O(\epsilon^{-5/2})\). The polynomial bounds on \(n_0,B\) imply \(\log t_J=O(\epsilon^{-5/2}\log(1/\epsilon))\) as \(\epsilon\) tends to zero for fixed \(t_0\). Inverting this size bound and using monotonicity in \(T\) proves (16).

The Dirichlet invariant, the beta–gamma identity, and the full-filtration stopped-null comparison are established ingredients. The extra contribution in this experiment is the matched long-start cost, with a constructive lower rate for each fixed start time. Its stochastic proof uses independent Gamma blocks in place of Gaussian autoregression, and the fixed-time comparator uses an exact Beta scale mixture in place of a Gaussian convolution.

## 6. Prior results and scope

Corenflos gives the scalar inflated-variance upper bound and asks whether \(\Gamma_T\) converges to it. His stopped-null mixtures and the sequential log-optimal duality of Koolen and Grünwald precede (3). Theorem 1 of Grünwald, de Heide and Koolen establishes growth-rate-optimal e-variables via mixture likelihood ratios. Here the fixed-horizon e-variable serves as the benchmark for a minimax comparison over all horizons in one full filtration. The new lower certificate uses decreasing hit-rank weights, averaging the overflow via (4), and controls the local density ratio and horizon explicitly. Hao and Grünwald analyze Gaussian fixed-horizon e-variables and e-power under broader composite exponential-family settings. Their fixed-horizon comparator is consistent with the one used here. Corenflos also cites a SAVI poster by Bongers and Grünwald on bounded regret; the public program does not establish a matching lower constant.

The positive-prior support hypothesis enters the certificate in Sections 2–3, and the point-prior theorem uses a different construction. A pointwise lower envelope of null-specific likelihood martingales is an established way to retain full-filtration validity, as in Dixit and Martin, Section 2.2. The new known-mean construction tilts each auxiliary alternative at a time determined by the corresponding null mean. Choe and Ramdas treat general adjustment for filtration changes. The present comparison quantifies minimax expected log loss when the original-data filtration is retained. The improvement uses one fixed known alternative mean. The upper bound on the positive-prior deficit gives a rate without establishing a matching converse rate. The Gamma comparison makes the lower method reusable in a nonsymmetric scale experiment; its upper bound is sharp in the ordered large-start limit. Neither the fixed-known-mean constant nor its convergence rate is determined.

### References

- A. Corenflos, *An iterated-logarithm price of anytime validity for log-optimal e-processes*, arXiv:2611.11874v2, §§3–5. <https://arxiv.org/html/2611.11874v2>
- P. Grünwald, R. de Heide and W. Koolen, *Safe testing*, Journal of the Royal Statistical Society Series B 86(5), 1091–1128 (2024), Theorem 1. <https://doi.org/10.1093/jrsssb/qkae011>
- W. M. Koolen and P. D. Grünwald, *Log-optimal anytime-valid E-values*, International Journal of Approximate Reasoning 141 (2022), 69–82, Theorem 5. <https://doi.org/10.1016/j.ijar.2021.09.010>
- Y. Hao and P. Grünwald, *E-values for exponential families: the general case*, author version. <https://arxiv.org/abs/2409.11134>
- S. Bongers and P. Grünwald, *When generalized likelihood ratios are – and are not – e-processes*, SAVI 2026 program. <https://savi-conference.github.io/2026/program/>

- V. Dixit and R. Martin, *Anytime-valid and asymptotically efficient inference driven by predictive recursion*, Biometrika 112(2), asae066 (2025), Section 2.2. <https://doi.org/10.1093/biomet/asae066>
- Y. J. Choe and A. Ramdas, *Combining evidence across filtrations*, Journal of the Royal Statistical Society Series B 88(4), 1492–1514 (2026), Theorems 2–3. <https://doi.org/10.1093/jrsssb/qkag058>
- M. F. Pérez-Ortiz, T. Lardy, R. de Heide and P. Grünwald, *E-statistics, group invariance and anytime-valid testing*, Annals of Statistics 52(4), 1410–1432 (2024), Theorem 2, Corollary 5 and Proposition 6. <https://doi.org/10.1214/24-AOS2394>
