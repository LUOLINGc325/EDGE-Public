# 任一固定实方向的应变投影代数于曲率即使完整相位降到一维

在 $S=1$ 的变曲率实普通弧上，取常实数 $a^2+b^2=1$，以 $L=aS_0+bB,\ M=bS_0-aB$ 表示两个应变。设 $B=bL-aM$ 代数于 $z=1/(4\kappa^2)$，允许同一 $z$ 有多值。则 $w,p,\tau$ 和所有弧长射流都代数于 $z$。这意味着，真正的二维相面在每一个固定实方向上都必须保有相对于曲率的自由度。

$ab=0$ 时分别用[第一应变定理](SPATIAL_ALGEBRAIC_FIRST_STRAIN.md)和[挠率定理](SPATIAL_ALGEBRAIC_TORSION_CURVE.md)。以下设 $ab\ne0$。由[三构形降维](SPATIAL_CUBIC_SHEAR.md)及[相关投影的完整相位上界](SPATIAL_DEPENDENT_AXES.md)，完整相位至多二维。若 $w$ 代数于 $z$，已有[剪切定理](SPATIAL_ALGEBRAIC_SHEAR.md)。否则以 $k=\overline{\mathbb C(z)}$ 为系数域，取相对 $w$ 曲线的光滑紧化。

## 排除等阶和更快的极点

在有限 $w$ 处，若 $S_0$ 有极点，取相对局部参数 $x$。若 $Xx/x$ 的极阶大于 $S_0$ 的极阶，则 $dz/dx,ds/dx$ 关于 $x$ 均可积。在该因子的一般点得到有限复弧长、有限非零曲率和有限剪切上的发散应变，与[有限弧长定理](SPATIAL_AXIS.md#正则曲率值上挠率发散的阶数与留数)矛盾。在其余情形 $X/S_0$ 保赋值。在 $w=\infty,\ S_0\gg w$ 时亦然，此时 $Xz/(zS_0),Xw/(wS_0)$ 有界。两处的归一化应变方向均固定为 $(a,b)$，角速度为零。[普通边界方程](SPATIAL_ORDINARY.md)对非零实比值只许 $a^2=b^2=1/2$，且归一化径向速度为零。

若 $S_0\asymp w$，以 $w$ 为尺度，记 $\ell,n,r$ 为归一化的两应变和径向速度。角速度为零，且 $n\ne0$。角方程给 $Y=n(-16\ell+7r-3)/2$。微分并用运动学，得 $n(13r+5)=0$。另一方面 $\dot r=(\ell-r)(4r+1)/2,\ \dot\ell=\ell(r-1)$。前一式迫使 $\ell=r=-5/13$，后一式与此矛盾。

在两个例外实方向上可取 $b=1/\sqrt2,\ a=\pm b$。置 $E=z\partial_z,\ x=1/S_0,\ H=w/S_0,\ r=XS_0/S_0^2,\ \partial=X/S_0$。由第一行解出 $X^2S_0$，用其导数消去 $X^3S_0$。第二行 $F_*=F+5w^2D/(3z)$ 给出
$$
 F_*/S_0^5=104bHr+40bH^2+xK(z)+o(|Hr|+|H|^2+|x|),\qquad
 K=-64[z+a(E^2-E^3)B].
$$
在 $z=0$ 的任一 Puiseux 支上，$K$ 的 $z^1$ 系数等于 $-64$，因为 $E^2(1-E)$ 杀掉一次幂。所以 $K$ 不能是 $1,1/z$ 的常系数线性组合。若 $w$ 有限，$H=O(x)$ 随即给 $K=0$。若 $w=\infty,\ S_0\sim Cw^\mu,\ \mu>1$，则 $\partial\log S_0,\partial\log w\to0,\ \partial z\to-2az$，故首系数 $C$ 为复常数。径向行给 $\partial r=2ar+aH/2+o(|r|+|H|)$。在 $1<\mu<2$ 时，剪切行要求 $r/H\to-5/13$，径向行却要求 $-1/4$。在 $\mu>2$ 时 $rH/x\to-K/(104b)$，其运动学给 $EK=-K$。在 $\mu=2$ 时写 $f=\operatorname{res}(r/H)$，得到 $Ef=-f-1/4,\ 104bf+40b+CK=0$。后两种都违反 $K$ 的一次系数条件。

## 亚线性极点

现设 $S_0\sim C(z)w^\mu,\ 0<\mu<1$，置 $u=XS_0/(wS_0),\ \delta=X/w$。第一行对 $X^2S_0$ 的系数为 $-16S_0$。用它解出 $P=X^2S_0$，把 $P,XP$ 代回 $F_*,T$。令
$$
 d=P/(w^2S_0),\quad f=F_* /(w^3S_0),\quad t=(T-2awS_0 F_*)/(w^4S_0^2).
$$
此处 $d,t$ 的首项组为 $u(1-2u)/2$ 与 $-4zu(32u^3-32u^2+20u-45)$。后一式迫使 $\bar u$ 为常数，配合 $\delta u=d-u(1+u+o(1))$ 得 $\bar u=0$。$f$ 可占优的两组为 $8N(u)$ 与 $8b(13u+5)S_0^2/w$，其中 $B_j=E^jB$，
$$
 N=6B_0u^3-8B_0u^2+9B_0u-4B_1u^2-2B_1u-28B_1-8B_2u-44B_2-16B_3 .
$$
因此 $q=S_0^2/w$ 有界。三式在 $v=1/S_0,q,u$ 中均正则。写 $h=z^{-1/4}$，由 $f=0,\ \delta q=q(2u-Xw/w^2)$ 的留数得
$$
 B=c_0+c_1h^4+c_7h^7+D_0h^2,\qquad q_0=-D_0h^2/b .
$$
在 $(v,u,q)=(0,0,q_0)$ 有 $t_u=180z,\ t_q=0,\ f_q=40b$。由隐函数定理，两行唯一确定 $u=U(v,z),q=Q(v,z)$。$\delta Q-Q(2U-Xw/w^2)$ 的 $v$ 系数为
$$
 -3D_0(32ac_1h^8-763ac_7h^{11}+288)/(40b^2h^2).
$$
它恒零迫使 $D_0=0$。接着 $\delta U-d+U(Xw/w^2+U)$ 的 $v^2$ 系数为 $-7h^8(4c_1^2+200c_1c_7h^3+637c_7^2h^6)/45$，所以 $c_1=c_7=0$。在 $B=c_0$ 上，同一余量的 $v^4$ 系数为 $-7\chi^2 h^8/25920$，其中 $\chi=-2Ak_1+4Am+2h_{12}-4$。故 $\chi=0$。此时对任意 $v$，$u=q=0$ 均精确解出原两式，相关 $v$ 次数至多四。由隐函数唯一性，$q\equiv0$，与 $S_0^2/w\ne0$ 矛盾。

所以 $S_0$ 在紧相对曲线上无极点，属于 $k$。两应变皆代数于曲率，[双应变定理](SPATIAL_ALGEBRAIC_STRAINS.md)把全部射流降为一维。[原物理行、快速方向和四个输运系数的复算](../reproduction/proofs/spatial_algebraic_strain_projection.py)
