# Observable force errors for magnetically tangent and reconstructed fields on near-circular toroidal shells

Use dimensionless near-circular geometry. The entire smooth foliation $X(s,\theta,\phi)$ on $I=[t_-^2,t_+^2]$, $0<t_-<t_+<1$, is $C^3$-close to $X_0$ by $\varepsilon\le\varepsilon_0$. Write $z=(\theta,\phi)$, $J=|\det(X_s,X_\theta,X_\phi)|$, $n=\nabla s/|\nabla s|$, $N=\nabla s/|\nabla s|^2$, and $dx=J\,ds\,dz$. All fixed geometric constants below depend on $t_-,t_+$, and indicated subintervals. Consider any smooth solenoidal field $B$ and any smooth pressure $P(s)$. Set
$$
 T(B)=B\otimes B-\tfrac12 |B|^2\mathrm{Id},\quad
 F=(\operatorname{curl}B)\times B-\nabla P,\quad
 E_L=\int_{X(L\times\mathbb T^2)}|B|^2dx,\quad
 R_L=\int_{X(L\times\mathbb T^2)} |F\cdot N|\,dx .
$$
Here $L$ is any subinterval and $E=E_I$. The test $N$ measures the normal force in units of $|\nabla s|$. Currents can be arbitrarily large.

## Whole-shell estimate with arbitrary pressure profiles

Let $H(s)$ be the $L^2(Jdz)$ orthogonal projection of the full measured field $B(s)$ onto the two weighted harmonic fields $\xi_1,\xi_2$ of the given geometry. The representatives use the period normalization of the near-circular harmonic decomposition. [Harmonic representatives](near-circular-pressure-and-force.md) Compute
$$
 e(s)=\int J|B|^2dz,\quad d(s)=\|B-H\|_{L^2(Jdz)},\quad D_*=\sup_I d(s).
$$
For direct computation put $A_{ij}=\int J\,\xi_i\cdot\xi_j\,dz$, $a_i=\int J\,B\cdot\xi_i\,dz$. Then the two coefficients of $H$ are $A^{-1}a$, and $d^2=e-a^{\mathsf T}A^{-1}a$. The matrix is uniformly positive definite. Smooth data give smooth coefficients. The condition is computed from field samples and the prescribed foliation, including when $B$ has a measured normal component.

**Theorem 1.** For every such solenoidal $B$,
$$
           \operatorname{osc}_I P\le C\{\varepsilon E+R_I+\sqrt E\,D_*+D_*^2\}. \tag{1}
$$
Both shell boundaries and every pair of interior leaves are included. All quantities in (1) are measured or computed from the given foliation and field.

For a magnetically tangent field, set $F_\parallel=F-(F\cdot n)n$. If $|B|\ge b>0$, then
$$
 d(s)\le C b^{-1}\|F_\parallel(s)\|_{L^2(Jdz)}.                                \tag{2}
$$
More precisely, the exact scalar $(\operatorname{curl}B)\cdot n$ in the right hand side of the leafwise Hodge estimate below can be recovered as $F_\parallel\cdot(n\times B)/|B|^2$ wherever $B\ne0$. The direct projection formula for $d$ also applies at zeros. In particular, if $b\le|B|\le M$ and $B$ is tangent, then
$$
 \operatorname{osc}_I P\le
 C\left\{\varepsilon E+R_I+\frac{M}{b}
                  \sup_{s\in I}\|F_\parallel(s)\|_{L^2(Jdz)}\right\}
 \le C\left\{\varepsilon E+(1+M/b)\|F\|_{L^\infty}\right\}.                   \tag{3}
$$
To see this from (1), use $D_*\le\sup_s\sqrt e\le CM$, $\sqrt E\le CM$, and (2) on the remaining factor $D_*$. Thus the familiar linear geometric pressure scale persists for full uniform force errors and a measured field-strength ratio, for arbitrary pressure profiles. In physical units, (3) reads
$$
 R_0^3\,\operatorname{osc}p\le C\left\{\varepsilon E_{\rm mag}
 +R_0^4(1+B_{\max}/B_{\min})\,
       \|j_{\rm phys}\times B_{\rm phys}-\nabla p\|_\infty\right\}.
$$
Indeed $B=B_{\rm phys}/B_*$, $P=\mu_0p/B_*^2$, $F=\mu_0R_0(j_{\rm phys}\times B_{\rm phys}-\nabla p)/B_*^2$, and $E=2\mu_0E_{\rm mag}/(B_*^2R_0^3)$.

## Interior estimates with volume data

For every $L\subset I$ and $\eta\in W^{1,\infty}_0(L)$ one has
$$
 \left|\int_L\eta P'\,ds\right|\le C\|\eta\|_{W^{1,\infty}}
       \{\varepsilon E_L+R_L+\sqrt{E_L}\,\|d\|_{L^2(L)}\}.                    \tag{4}
$$
If $K\Subset\operatorname{int}L$ is a fixed closed interval and $P'$ has one weak sign on $L$, there is the stronger bound
$$
 |P(\max K)-P(\min K)|\le C_{K,L}
       \{\varepsilon^2 E_L+R_L+\sqrt{E_L}\,\|d\|_{L^2(L)}\}.                   \tag{5}
$$
For strictly magnetically tangent data with $|B|\ge b>0$, (2) replaces $\|d\|_{L^2(L)}$ in both formulas by $C\|F_\parallel\|_{L^2(X(L\times\mathbb T^2))}/b$. A fixed smooth nonconstant pressure has an interior subinterval of definite derivative to which (5) applies. Equations (4) and (5) need only volume data. Formula (5) transfers the three-dimensional quadratic interior obstruction to reconstructions with measurable force or harmonic-projection error. [Interior estimates for exact equilibrium](interior-fixed-pressure.md)

## Leafwise Hodge estimate and magnetic data

For a tangent solenoidal field write $B=B^aX_a$; the leaf equation is $\partial_a(JB^a)=0$. Let $\omega=B^\flat|_{\Sigma_s}$, $g=\partial_\theta\omega_\phi-\partial_\phi\omega_\theta$ in the fixed angular coordinates. The mean of $g$ vanishes. The norm $\|g\|_{\dot H^{-1}}$ is the dual of $\|\nabla_z\chi\|_{L^2(dz)}$ on mean-zero periodic $\chi$. Uniformly in $s$,
$$
                          c\|g\|_{\dot H^{-1}}\le d(s)\le C\|g\|_{\dot H^{-1}}. \tag{6}
$$
Indeed put $S=\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)$, $h_{ab}=X_a\cdot X_b$. Solve $-\operatorname{div}_z(J^{-1}S^{\mathsf T}hS\nabla_z\psi)=g$ with zero mean, and define $Jw^a=(S\nabla_z\psi)^a$. Integration by parts identifies the curl density of $w$ with $g$. The field $B-w$ has a closed leaf covector and zero weighted divergence, hence belongs to the two-dimensional harmonic space. Also $\int J w\cdot H_0\,dz=0$ for each leafwise harmonic field $H_0$, by closedness of its covector. Thus $w=B-H$. Uniform ellipticity and testing the equation against $\psi$ give both bounds in (6). A common normalization of $dz$ merely changes constants.

The curl density is $g=(\operatorname{curl}B)\cdot(X_\theta\times X_\phi)$. Magnetic tangency implies $F_\parallel=((\operatorname{curl}B)\cdot n)n\times B$. Uniform comparability of the area and angular densities and $\|g\|_{\dot H^{-1}}\le C\|g\|_{L^2}$ give (2). For a reconstruction with normal magnetic leakage, the least-squares formula in (1) measures its full error directly. The tangential force also contains the product of the normal magnetic field and tangential current when $B$ crosses the leaves. For example the vacuum $B=\nabla\Phi+\lambda e_z$ on the reference shell at constant pressure has zero force error and arbitrarily small positive normal leakage, while $d(s)>0$ for $\lambda\ne0$.

## Smooth force witnesses and both boundary terms

On the circular reference $G_0=\operatorname{diag}(4s,1)R^{-2}$, and $D_{0,11}=-2R^{-2}-2R^{-3}$ is the only nonzero entry, with $R=1+\sqrt s\cos\theta$. Use a smooth angular density $\mu$ of mass one annihilating $R^{-2},R^{-3}$ at every $s$. One explicit choice is
$$
 v=(1,R^{-2},R^{-3})^{\mathsf T},\quad
 M_s=\int vv^{\mathsf T}dz,\quad \mu=v^{\mathsf T}M_s^{-1}(1,0,0)^{\mathsf T}.
$$
These three functions are independent on every reference meridian. Compactness gives a uniform Gram inverse, and the density and its first derivatives are bounded. Write $\mathcal S C=\int\mu C\,dz$. For harmonic fields $H=c_i\xi_i$, the reference geometry estimates give
$$
 \|\mathcal S G\|_{C^1(I)}+\|\mathcal S D\|_{C^0(I)}\le C\varepsilon,\qquad
 f_H=((\operatorname{curl}H)\times H)\cdot N=D:(cc^{\mathsf T})-G:(cc^{\mathsf T})'/2.
$$
Integration by parts on any $[a,b]\subset I$ bounds $\left|\int_a^b\mathcal S f_H ds\right|$ by $C\varepsilon\{E+e(a)+e(b)\}$. In this step $|c(s)|^2\le C\int J|H|^2dz\le C e(s)$.

Set $V=\mu N/J$ on the embedded shell. This smooth vector field and its first derivative are uniformly bounded. The matrix identity $\operatorname{div}T(B)=(\operatorname{curl}B)\times B$ uses solenoidality. For $U=T(B)-T(H)$, integration by parts gives
$$
 \int_{X([a,b]\times\mathbb T^2)}(\operatorname{div}U)\cdot V\,dx
 =\left[\int_{\mathbb T^2}J\,(U\nabla s)\cdot V\,dz\right]_a^b
        -\int_{X([a,b]\times\mathbb T^2)} U:\nabla V\,dx.                       \tag{7}
$$
The leafwise $L^1(Jdz)$ norm of $U$ is at most $C\sqrt{e(s)}d(s)$ by Cauchy–Schwarz and the projection bound. Therefore (7) compares the measured force and harmonic force, including their endpoint fluxes, using only undifferentiated magnetic data. For $\eta V$ with $\eta\in W^{1,\infty}_0(L)$ the boundary term vanishes, and the error is bounded by $C\int_L(|\eta|+|\eta'|)\sqrt e\,d\,ds$. Combining with the integrated harmonic-witness bound proves (4).

To close the global estimate write $m(s)=\int Jdz$, $e_n(s)=\int J(B\cdot n)^2dz$. Apply the divergence theorem to $T(B)N$. Its transverse flux is $\int J(T(B)\nabla s)\cdot N\,dz=e_n-e/2$, so
$$
 (e-2e_n)'=-2mP'-2\int J\,[F\cdot N+T(B):\nabla N]\,dz.                     \tag{8}
$$
Pick $s_0$ of average-size $e$. On any interval the signed integral of $mP'$ is bounded by $C\operatorname{osc}P$, by integrating by parts after subtracting a pressure constant. Also $e_n\le d(s)^2$ because $H$ is tangent. Equation (8) implies
$$
                \sup_I e\le C(E+R_I+\operatorname{osc}P)+2D_*^2 .
$$
Now (7), the harmonic bound, and the normal force error give
$$
 \operatorname{osc}P\le C\{R_I+\varepsilon(E+\sup e)
                 +D_*(\sqrt E+\sqrt{\sup e})\}.
$$
Take $\varepsilon_0$ small to absorb the multiple of $\varepsilon\operatorname{osc}P$. Young's inequality absorbs $C D_*\sqrt{\operatorname{osc}P}$ and bounds $D_*\sqrt{R_I}$ by a multiple of $D_*^2+R_I$. This proves (1).

## Proof of the quadratic interior extension

Use the rotational averages $\langle G\rangle,\langle D\rangle$ at fixed $s,\theta$, and $\bar X=\Pi X$, $\delta=\|X-\bar X\|_{C^3}\le2\varepsilon$. The averaging lemma for interior pressure gives $O(\delta^2)$ differences from the tensors of $\bar X$ in $C^1,C^0$. Its axisymmetric toroidal marked field equals the physical vacuum and its poloidal marked field is meridional, so $\langle G_{12}\rangle=O_{C^1}(\delta^2)$, $\langle D_{12}\rangle,\langle D_{22}\rangle=O(\delta^2)$. Choose $\tau P'=|P'|$ on $L$. In the Gram formula for $\mu$ now use $v=(1,\langle G_{22}\rangle,D_{0,11})$ and right hand side $(1,0,-\tau)$, viewing $v,\mu$ as independent of $\phi$ on the whole angular torus. The Gram inverse is uniformly bounded since the reference rows span $1,R^{-2},R^{-3}$. The new density still has uniformly bounded first derivatives. It gives $\mathcal S G_{22}=0$ exactly, $\mathcal S G_{11}=O_{C^1}(\varepsilon)$ by $G_{0,11}=4sG_{0,22}$, $\mathcal S G_{12}=O_{C^1}(\delta^2)$, $\mathcal S D_{11}=-\tau+O(\varepsilon)$, and $\mathcal S D_{12},\mathcal S D_{22}=O(\delta^2)$.

Put $u=c_1^2,h=c_1c_2,v_2=c_2^2$. Test the force of $B$ and $H$ with $\tau\eta V$ in (7), for a nonnegative compact cutoff in $L$, and integrate the harmonic coefficient derivatives by parts. With $r(s)=\int J|F\cdot N|dz$ one obtains
$$
 \int_L\eta(|P'|+u)
 \le C\varepsilon\int_L(\eta+|\eta'|)u
 +C\delta^2\int_L\{\eta v_2+(\eta+|\eta'|)|h|\}
 +C\int_L\{\eta r+(\eta+|\eta'|)\sqrt e\,d\}.
$$
The integration variable throughout is $s$. Take two nested fixed cutoffs in $L$, both equal to one on $K$, the outer one equal to one on the support of the inner. Applying this estimate to the outer cutoff first bounds the integral of $u$ over the support of the inner by $C_{K,L}(\varepsilon E_L+R_L+\sqrt{E_L}\|d\|_2)$. Apply it to the inner cutoff and use $\delta^2\le4\varepsilon^2$. This proves (5).

## Exact trial-field examples testing the losses

The following are smooth magnetically tangent, exactly solenoidal trials on the same fixed circular shell. With meridional polar radius $r$, set
$$
 B=F_0(r,\theta)e_\phi/R,\qquad
 F_0^2=C-2\int_{t_-}^r R(\rho,\theta)^2 P_\rho(\rho)\,d\rho .
$$
Take $C>0$ to keep $F_0>0$. The force is $-\nabla F_0^2/(2R^2)$; its normal component is exactly $P_r$, so $R_I=0$. The entire residual is its meridional tangential component $-\partial_\theta F_0^2/(2rR^2)\,e_\theta$.

1. Fix $C>0$. Let $P_h$ decrease smoothly from zero to $-1$ in the outermost layer of width $h$, and be constant off that transition. The total variation in $r$ is one. The positive field is uniformly bounded above and below. The tangential residual is bounded uniformly and supported in that outer layer. Hence $\|F\|_{L^p}\to0$ for every finite $p$, while $E=O(1)$, $\varepsilon=0$, and $\operatorname{osc}P_h=1$. Thus whole-shell pressure control for arbitrary profiles genuinely needs information on boundary traces or comparable uniform data. Fixed interior tests avoid this loss.
2. In the same construction take the pressure change to have magnitude $L\to\infty$ in a layer of width $L^{-1}$. Then $E=O(1)$, $\sup e=O(L)$, $D_*\le C\sqrt L$, $R_I=0$, and $\operatorname{osc}P=L$. The term $D_*^2$ in (1) is indispensable at this level of trace data.
3. Fix a smooth nonconstant decreasing pressure on the full reference shell and take $C\to\infty$. Uniformly $F_0=\sqrt C+O(C^{-1/2})$, and $\sqrt C\,\nabla\Phi$ lies in the harmonic space. Consequently $D_*=O(C^{-1/2})$ and $E\asymp C$, while $R_I=0$ and the pressure oscillation is fixed. Replacing $\sqrt E D_*$ by $o(\sqrt E)D_*$ in (1) fails. The interaction with a large guide field has a measurable first-order effect.

These examples distinguish the arbitrary-profile, whole-shell estimate from the localized fixed-pressure estimate. The earlier strong-norm minimax constants for double-tangent trial fields retain their original hypotheses.
