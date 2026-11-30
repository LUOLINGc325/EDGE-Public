# A quadratic energy lower bound for fixed pressure on three-dimensional near-circular toroidal shells

Use dimensionless variables, two period-normalized harmonic fields and the matrices $G,D$. [Near-circular pressure and force estimates](near-circular-pressure-and-force.md)
 The reference embedding is the concentric circular shell $X_0(s,\theta,\phi)$, $s=r^2$, with $0<t_-\le r\le t_+<1$. Write $I=[t_-^2,t_+^2]$ and $\varepsilon=\|X-X_0\|_{C^3}$. The toroidal rotations $O_\alpha$ act on embeddings by
$$
 (T_\alpha X)(s,\theta,\phi)=O_{-\alpha}X(s,\theta,\phi+\alpha),\qquad
 \bar X=\Pi X=(2\pi)^{-1}\int_0^{2\pi}T_\alpha X\,d\alpha,\qquad
 \delta=\|X-\bar X\|_{C^3}.
$$
Use the rotation-invariant Euclidean norm on vector derivatives. Then $\delta\le2\varepsilon$. The original comparison topology admits all three-dimensional deformations, including changes of parametrization. The estimates apply in each such gauge, and one may use a rotation-adapted parametrization when available.

**Theorem.** Let $J\subset I$ be a closed interval and let $K\Subset\operatorname{int}J$ be a closed subinterval of positive length. Assume $P'$ has one weak sign on $J$, writing $\tau=1$ or $-1$ so that $\tau P'=|P'|$. Every smooth exact scalar-pressure ideal-MHD equilibrium tangent to the prescribed leaves, with unrestricted current, satisfies for $0<\varepsilon\le\varepsilon_0$
$$
 \int_K (|P'|+c\,c_1^2)\,ds
 \ \le\ C\delta^2\int_J c_2^2\,ds+
        C\varepsilon e^{-d/\varepsilon}\int_J(c_1^2+c_2^2)\,ds.                 \tag{1}
$$
Here $c_1,c_2$ are the coefficients of the two period-normalized harmonic fields, $c>0$, and $d,C,\varepsilon_0>0$ depend only on the fixed reference geometry and the indicated intervals. In particular, with $\mathcal E_J=\int_{X(J\times\mathbb T^2)}|B|^2\,dx$,
$$
 \mathcal E_J\ \ge\
 \frac{c\,|P(\max K)-P(\min K)|}{\delta^2+\varepsilon e^{-d/\varepsilon}}
 \ \ge\ c'\frac{|P(\max K)-P(\min K)|}{\varepsilon^2}.                        \tag{2}
$$
A fixed smooth nonconstant pressure admits a subinterval with strictly one-signed derivative. If $|P'|\ge p_0>0$ throughout the shell, (2) holds with a positive fixed numerator inside every fixed-thickness sub-shell. In physical units the numerator is $R_0^3|p(\max K)-p(\min K)|$ and the lower bound is for magnetic energy in that sub-shell. Attainability of this energy scale for genuinely three-dimensional exact equilibria remains open. For pressure changes concentrating into shrinking boundary layers, its fixed-interior numerator can tend to zero.

## 1. Second-order cancellation under toroidal averaging

Angle brackets below denote the ordinary toroidal mean of a pulled-back scalar or matrix at fixed $(s,\theta)$. Uniformly up to both boundaries,
$$
 \|\langle G(X)\rangle-G(\bar X)\|_{C^1}
 +\|\langle D(X)\rangle-D(\bar X)\|_{C^0}\le C\delta^2.                        \tag{3}
$$
Both matrices at $\bar X$ are independent of the toroidal angle. We include the derivative argument because integration by parts in $s$ requires the order-two estimate for $\partial_sG$.

For $X_t=\bar X+tY$, $Y=X-\bar X$, $0\le t\le1$, all embeddings and their angular elliptic tensors $A_t^{ab}=J_t h_t^{ab}$ lie in a uniformly regular small neighborhood of $X_0$. The coefficients $\partial_t^j A_t$, for $0\le j\le2$, have norm $C_j\delta^j$ in the sum of uniform-in-$s$ angular $W^{2,\infty}$ and uniform-in-$s$ angular $W^{1,\infty}$ for their first $s$-derivative. This follows by differentiating the smooth formulas in the first coordinate derivatives of $X_t$, whose determinants stay bounded away from zero. The same bounds hold for the metric factors.

Use either marked closed form $\lambda_1=2s(1-s)^{-1/2}d\theta$, $\lambda_2=d\phi$, and solve
$$
 \operatorname{div}_\Sigma A_t(\lambda+\nabla_\Sigma u_t)=0,\qquad \int_{\mathbb T^2}u_t=0
$$
in the ordinary fixed angular chart. Here $\nabla_\Sigma u_t$ denotes the coordinate derivatives in this divergence equation. The equation for $\dot u_t$ has divergence source $-\dot A_t(\lambda+\nabla u_t)$. That for $\ddot u_t$ has divergence source $-\ddot A_t(\lambda+\nabla u_t)-2\dot A_t\nabla\dot u_t$. For fixed $p>2$, angular periodic elliptic estimates, followed by one $s$-differentiation of each equation, give
$$
 \sup_s\left( \|\partial_t^j u_t\|_{W^{3,p}}+
                    \|\partial_s\partial_t^j u_t\|_{W^{2,p}}\right)\le C_j\delta^j,
 \qquad 0\le j\le 2.                                                            \tag{4}
$$
The undifferentiated inverse on mean-zero functions is uniform by ellipticity and Poincaré. For the $s$-derivative, differentiating the principal part adds the source $-(\partial_sA_t)\nabla\partial_t^ju_t$. Each existing source after differentiation has angular $W^{1,p}$ bounds of the indicated order, by induction in $j$. Difference quotients justify the differentiations, one sided at either end of $I$. These estimates apply to each component before taking averages or traces.

If $\xi_i=\xi_i^aX_a$, $\omega_{i,a}=\lambda_{i,a}+\partial_a u_i$, then $\xi_i^a=h^{ab}\omega_{i,b}$, $(\beta_i)_s=g_{sa}\xi_i^a$, and $(\beta_i)_a=\omega_{i,a}$, with $\beta_i=\xi_i^\flat$. Thus $D_{ij}$ is the symmetrization of $\xi_j^a[\partial_a(\beta_i)_s-\partial_s\omega_{i,a}]$. Formula (4), the metric bounds and angular Sobolev embedding bound the second $t$-derivatives of $(G,D)$ by $C\delta^2$ with output norms $(C^1,C^0)$. The linearized equation makes the first variation linear and bounded in $Y$. The fixed-period and zero-mean conventions commute with $T_\alpha$, as do the Euclidean metric and exterior derivative. Hence the first variation about the invariant $\bar X$, when averaged over $\alpha$, is its value in the direction $\Pi Y=0$. Taylor's formula with the preceding second-derivative estimate gives (3).

For the invariant embedding $\bar X$, its toroidal generator is $X_\phi=R e_\Phi$, where $\Phi$ is physical cylindrical azimuth and $R$ is physical cylindrical radius. The pullback of $d\Phi$ has marked periods $(0,2\pi)$. Indeed $\Phi=\phi+\chi(s,\theta)$ with a smooth periodic lift $\chi$, by closeness to $X_0$ and the uniform separation from the physical $R=0$ axis. The vacuum $\nabla\Phi$ is tangent, divergence free, and has closed leafwise covector, hence uniqueness identifies $\xi_2(\bar X)=\nabla\Phi$. The invariant closed covector for $\xi_1$ has $\partial_\theta\omega_{1,\phi}=0$ and zero toroidal period. Therefore $\omega_{1,\phi}=0$ and $\xi_1$ is purely meridional. Its ambient covector is invariant and annihilates the toroidal generator. Cartan's formula gives $\iota_{\partial_\Phi}d\beta_1=0$, and $d\beta_2=d(d\Phi)=0$. Consequently
$$
 G_{12}(\bar X)=D_{12}(\bar X)=D_{22}(\bar X)=0,\qquad G_{22}(\bar X)=R^{-2}. \tag{5}
$$
The argument permits an $s,\theta$-dependent toroidal twist of the reference section.

## 2. Three toroidal means and an interior estimate

Use the three fixed polar angles $\pi,\pi/2,0$. On a circular leaf the corresponding radii are $1-r,1,1+r$. Its coefficients are $G_{0,22}=R^{-2}$, $G_{0,11}=4sG_{0,22}$, and $D_{0,11}=-2R^{-2}-2R^{-3}$. The three-by-three matrix with rows given by the sampled $1,G_{0,22},D_{0,11}$ is uniformly invertible on $I$. The function $x^{3/2}$ is strictly convex at the three distinct positive $x=R^{-2}$, and $I$ is compact with $r\ge t_->0$. The reference perturbation bounds on $G$, including its first derivatives, allow the three $C^1$ weights $w_i(s)$ to be chosen by
$$
 \sum w_i=1,\qquad
 \sum w_i\langle G_{22}(X)\rangle_i=0,\qquad
 \sum w_iD_{0,11,i}=-\tau.                                                      \tag{6}
$$
Their $C^1$ norms are uniformly bounded. The middle equation uses the actual averaged Gram entry exactly. Using the smooth reference $D_{0,11}$ in the last row provides the required derivative of the weights under the stated regularity. Denote each weighted toroidal mean by $S$. Combining (3)–(6) with first-order closeness to $X_0$ gives
$$
 \|SG_{11}\|_{C^1}\le C\varepsilon,\quad
 \|SG_{12}\|_{C^1}\le C\delta^2,\quad SG_{22}=0,\qquad
 SD_{11}=-\tau+O(\varepsilon),\quad |SD_{12}|+|SD_{22}|\le C\delta^2.           \tag{7}
$$
For the first bound use $S(G_{11}-4sG_{22})$, whose reference tensor vanishes. Thus differentiation of the weights also respects the first-order cancellation.

Put $u=c_1^2$, $h=c_1c_2$, $v=c_2^2$. Uniform positivity of $G$ and of the volume density gives $\mathcal E_J\asymp\int_J(u+v)\,ds$. The exact normal-force identity $P'=D:(cc^{\mathsf T})-G:(cc^{\mathsf T})'/2$ holds in all three spatial dimensions. Current tangency follows from equilibrium by the argument of the reference theorem. Multiply its weighted mean by $\tau$, move $u$ to the left, and integrate against any nonnegative Lipschitz cutoff $\eta$ compactly supported in $\operatorname{int}J$. Integration by parts on $u'$ and $h'$ using (7) gives
$$
 \int_J\eta(|P'|+u)\,ds
 \le C\varepsilon\int_J(\eta+|\eta'|)u\,ds
   +C\delta^2\int_J\{\eta v+(\eta+|\eta'|)|h|\}\,ds.                           \tag{8}
$$
The $v'$ term is identically zero, including when the transverse derivatives of the field coefficients are unbounded in the family. The rank-one identity $|h|=\sqrt{uv}$ holds even where a coefficient vanishes.

For a short proof of the universal quadratic bound alone, take two fixed nested cutoffs equal to one on $K$, with the outer cutoff equal to one on the support of the inner cutoff. Applied to the outer cutoff, (8) bounds the integral of $u$ on the support of the inner one by $C\varepsilon\mathcal E_J$, since $\delta\le2\varepsilon$. Applied to the inner cutoff it bounds $\int_K|P'|$ by $C(\varepsilon^2+\delta^2)\mathcal E_J\le C'\varepsilon^2\mathcal E_J$.

For (1), take a fixed $0\le\chi\le1$, compactly supported in $\operatorname{int}J$, equal to one near $K$, with $d_0=\operatorname{dist}(K,\operatorname{supp}\chi')>0$. Put
$$
 \eta=\chi\exp[-\operatorname{dist}(s,K)/(M\varepsilon)],\qquad
 |\eta'|\le\eta/(M\varepsilon)+\|\chi'\|_\infty e^{-d_0/(M\varepsilon)}.
$$
The inequality holds almost everywhere and $\eta=1$ on $K$. First fix $M$ so large that $C/M<1/8$, then fix $\varepsilon_0$ small enough to absorb the $C\varepsilon\int\eta u$ term. The only singular factor from the second term in (8) is a multiple of $\delta^2\int\eta |h|/\varepsilon$. By Young's inequality, for any fixed small $\gamma>0$,
$$
 C\delta^2(1+(M\varepsilon)^{-1})\sqrt{uv}
 \ \le\ \gamma u+C_\gamma\delta^4(1+\varepsilon^{-2})v
 \ \le\ \gamma u+C'_\gamma\delta^2 v .
$$
The last step uses $\delta\le2\varepsilon$ and $\varepsilon\le1$. Absorb the $u$ term. The terms involving $\chi'$ are bounded by $C(\varepsilon+\delta^2)e^{-d_0/(M\varepsilon)}\int_J(u+v)$, where $2|h|\le u+v$. Since $\delta^2\le4\varepsilon^2$, this proves (1) with $d=d_0/M$. Inequality (2) follows from energy comparability.

One further implication concerns the energy at the candidate quadratic scale. If $\mathcal E_J=O(\varepsilon^{-2})$, (1) forces $\int_Kc_1^2=O(1)$. At fixed nonzero pressure change it also forces $\delta^2\int_Jc_2^2\ge c>0$ for small $\varepsilon$. Thus a family at that scale requires a nonaxisymmetric deviation of order $\varepsilon$ in the chosen gauge and a toroidal coefficient of order at least $1/\delta$ in $L^2(J)$. These are necessary conditions for exact equilibria, independent of a bound on their currents.
