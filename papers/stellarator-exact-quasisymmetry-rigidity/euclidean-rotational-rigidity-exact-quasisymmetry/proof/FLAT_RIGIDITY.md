# 全阶平坦圆磁轴的旋转刚性

**定理。** 在本文所述的光滑平衡中，若螺旋磁通在磁轴上的全部横向 Taylor 项为零，整个实心环体具有普通欧氏旋转对称性。允许磁面标签穿轴退化、磁镜切线不规则及剖面导数无界。证明同时使用周期轨道的绕数和空间中的力平衡。[闭磁轴为圆的证明](DEGENERATE_AXIS.md) · [精确切片方程与剖面界](FLAT_AXIS.md)

取圆轴的旋转生成元 $K$ 与准对称生成元 $H$ 同向同周期，记 $X=H-K$，$P=\mu_0p,\ E=|B|^2$，$U=[K,B]+(KP)B/E$。$X,U$ 在轴上全阶消失。在以 $H$ 的轨道为角的坐标 $(e,y,\tau)$ 中，$e=(E+2P-E_0-2P_0)/\kappa_0$，初始子午截面上 $y=Z$，$D=\partial_\tau=H$，$T=\partial_y$。写 $B=b\partial_e+dT+cD$，$B^\flat=I(d\tau+k\,de)$，$I=B\cdot H$，体积密度为 $J$。这些标量与 $\tau$ 无关，$I,c$ 离零。用 $W=JX^y/I$，$\alpha=X^e=-2B\cdot U/\kappa_0$，星号表示直线 $y=0$ 上的迹。以下同一角纤维上的范数取 $L^2_\tau$。

先列前文切片方程给出的三个等式。$\mathcal D=d+d^*$ 为物理欧氏空间的 Hodge–Dirac 算子，$U$ 视为一形式，散度的符号并入系数。$S=C_P P_y+C_Q Q_y$，$Q=B\cdot\operatorname{curl}B$。有
$$
\mathcal D U=C_0U+SW,\qquad
TW=L_t(U,TU,DU)+\sigma W,\qquad
(bW)_e+cDW=mbW+\mathcal F.
\tag{1}
$$
第二式利用第一式消去 $U_e$。$L_t$ 为所列变量的线性组合，系数与 $\sigma,S,C_0$ 均光滑。第三式的 $m$ 有界，$|\mathcal F|\le C[|U|+|d|(|TU|+|DU|)]$。它来自 $dP_y=-bP_e$ 和 $dQ_y=b(\kappa_0 a-Q_e)$。有界性也可直接在 $y=0$ 上检验，每条近轴磁面包住原点，在两侧有交点 $e_-<0<e_+$。同面的 $Q=\kappa_0 e\,a(h)+g(h)$ 在两点之差除以 $e_+-e_-$ 给出 $\kappa_0 a(h)$，绝对值至多为 $\sup|Q_e|$。未除以 $b$ 的第三式在 $b=0$ 处也成立。[三式的推导](FLAT_AXIS.md)

## 直线迹的原函数

令 $\Pi$ 减去角均值，$z(e,\tau)=\int_0^e\Pi W_*(t,\tau)\,dt$。置 $V=bW$，$f=\|U_*\|+|d_*|(\|(TU)_*\|+\|(DU)_*\|)$。在 $b_*\ne0$ 的每个连通区间从靠轴的零点或轴点积分，因 $c_*/b_*$ 与 $\tau$ 无关，角向输运的实能量贡献为零。Gronwall 估计给 $\|V_*(e)\|\le C\int_0^{|e|} f(\operatorname{sgn}(e)t)\,dt$。接着直接积分 (1) 的第三式，得到
$$
Dz=-V_*/c_*+\int_0^e\big[(1/c_*)'V_*+(m_*V_*+\mathcal F_*)/c_*\big]dt .
$$
$z$ 的角均值为零，圆周 Poincaré 不等式因此给出
$$
p_z(e):=\|z(e,\cdot)\|_{H^1_\tau}
 \le C\int_0^{|e|} f(\operatorname{sgn}(e)t)\,dt . \tag{2}
$$
当 $b_*$ 的零集有聚点或包含区间时，$V_*$ 在该集合上恒为零，未除法的积分式同样有效。

还要恢复 $W_*$ 的零角模。令 $Y=X^\tau+k\alpha$。由 $i_XdB^\flat+d(B\cdot X)=-[K,B]^\flat$ 收缩 $H$，得 $DY=C_U U+C_W W$，系数光滑。从 $(e,0,0)$ 同时出发，记 $K$ 流和 $D$ 流在提升坐标中的位移差为 $v(t)$。两条流周期为 $2\pi$ 且绕数相等，故 $v(0)=v(2\pi)=0$。沿两点的连线对光滑场 $X$ 作积分微分，有 $v'=-X(e,0,t)+A(t)v$，其中 $A$ 光滑，$\|A\|\le\sup|\partial X|$。线性方程的基本解于是给出
$$
\int_0^{2\pi}M_1(e,t)X(e,0,t)\,dt=0,\qquad M_1(0,t)={\rm Id}.
$$
代入 $X=(\alpha,IW/J,Y-k\alpha)$，并写 $Y=\langle Y\rangle+D^{-1}\Pi(C_UU+C_WW)$，$D^{-1}$ 为零均值周期原函数。用后两行求 $\langle W_*\rangle,\langle Y_*\rangle$。轴上的矩阵除去公共因子 $2\pi$ 为 $\operatorname{diag}(I/J,1)$，故在近轴管中一致可逆。得到
$$
W_*=L(e)\Pi W_*+M(e)U_* . \tag{3}
$$
$L$ 在输入上加一个标量均值，$M$ 输出标量均值。两个算子在角 $L^2$ 中有界，$L$ 也在 $H^1$ 中有界。对 $e$ 微分时，基本解的导数是两个基本解夹着 $A_e$ 的有限区间积分，两条流对初点的导数由光滑变分方程控制。再微分有限维矩阵的逆即可得到所需的一致算子界。两条流之间的点仅用于形成系数，算子的未知输入始终取在直线迹上。

## 从散旋方程消去未知的迹

取 $Tk_1=\sigma k_1,\ k_1(e,0,\tau)=1$，写 $W=k_1W_*+W_p$。则 $W_p$ 在 $y=0$ 为零，且 $TW_p=L_t(U,TU,DU)+\sigma W_p$。在全部外形式上，$\mathcal D$ 的 $\partial_e$ 系数 $C^e$ 满足 $(C^e)^2=-|de|^2{\rm Id}$，有光滑的逆。定义
$$
N(e,y)=(C^e)^{-1}S k_1 L(e),\qquad G=U-Nz .
$$
按固定的笛卡尔外形式基表示分量。$\mathcal D(Nz)$ 中的 $C^eN z_e$ 恰等于 $Sk_1L\Pi W_*$，由 (3) 消掉散旋源中带 $z_e$ 的全部项。其余各项及它们的一次 $y$ 导数对 $z$ 只使用 $z,Dz$。$G$ 可含三形式分量。由 (1) 和 $[\mathcal D,T]$ 为一阶，记 $H_0=\|G\|+\|G_*\|+p_z+\|W_p\|$，得到
$$
\|\mathcal DG\|\le C H_0,\qquad
\|\mathcal D(TG)\|\le C(H_0+\|\nabla G\|),\qquad
\|TW_p-\sigma W_p\|\le C(\|G\|+\|\nabla G\|+p_z). \tag{4}
$$
在一次 $y$ 微分中，$U_*$ 与 $z(e)$ 固定。故不会再次引入 $z_e$。在 (2) 的右端将 $U,TU,DU$ 分别写成 $G,TG,DG$ 加上由 $Cp_z$ 控制的项，再沿 $e$ 用 Gronwall 不等式，可把 (2) 中的 $f$ 换成 $f_G=\|G_*\|+|d_*|(\|(TG)_*\|+\|(DG)_*\|)$。

## 加权吸收

令 $\rho=\sqrt{e^2+y^2}$，$w_\lambda(\rho)=\exp[\lambda(-\log\rho+\rho^\delta)]$，$0<\delta<1$。记加权空间 $L^2$ 范数为 $\|\cdot\|_w$。$\rho$ 在吹起的截面上与物理横向距离之比为 $1+O(\rho)$，其轴向误差全阶消失。[圆轴上的散旋估计 (3)](CIRCULAR_UNIQUENESS.md)给出
$$
\mathcal A(F)=\sqrt\lambda\|\rho^{\delta/2-1}F\|_w+
 \lambda^{-1/2}\|\rho^{\delta/2}\nabla F\|_w
\le C\|\mathcal DF\|_w .
$$
该证明用到的 Clifford 反对易式及切向算子平方恒等式在全部外代数上成立，故允许 $G$ 的各分量相互抵消后再对 $\mathcal DG$ 取范数。取 $\chi$ 支于 $\rho<\epsilon$、在 $\rho\le3\epsilon/4$ 为一。置 $F=\chi G$，$\mathcal B(F)=\mathcal A(F)+\mathcal A(\lambda^{-1/2}\rho^2 TF)$，$a_*=\epsilon/2$。所有场在轴上全阶消失，因此固定 $\lambda$ 时可去掉内截断。

写 $r=|e|,\ l=r/\sqrt\lambda$。对 $r<a_*$ 记 $[g]=\|w_\lambda(r)l^{1/2}g\|_{L^2(de)}$。由 $w_\lambda(\rho)/w_\lambda(r)\le(1+y^2/r^2)^{-\lambda/4}$，沿 $y$ 常值延拓的 $g$ 在 $\rho<a_*$ 中的范数至多为 $C[g]$。对两条半轴分别取 $\log r$，测度与 $l^{1/2}$ 合计贡献 $r\lambda^{-1/4}$。向原点积分的核受 $\exp[-(\lambda(1-\delta a_*^\delta)-1)(\log r-\log t)]$ 控制，故
$$
\left[\int_0^r |g(t)|\,dt\right]\le (C/\lambda)[r g].
$$
在 $|y|\le l$ 上使用一维迹不等式，权与 $w_\lambda(r)$ 一致可比，并有 $F=G$。因此 $[\|G_*\|]\le C(\|F\|_w+\lambda^{-1/2}\|\rho\nabla F\|_w)$。对 $TG,DG$ 用同一迹不等式，利用 $|d_*|\le Cr$ 与 $[T,D]=0$ 后，(2) 所需的导数项至多为
$$
C\big(\lambda^{-1}\|\rho^2\nabla F\|_w+
\lambda^{-3/2}\|\rho^3\nabla TF\|_w\big).
$$
$\mathcal B(F)$ 控制 $\lambda^{-1/2}\|\rho^{\delta/2}\nabla F\|_w$ 和 $\lambda^{-1}\|\rho^{2+\delta/2}\nabla TF\|_w$。因而 $[\|G_*\|]+[p_z]\le C\epsilon^{1-\delta/2}\mathcal B(F)$。

对 $W_p$ 从其零初值向 $y$ 两侧积分 (4)。在 $|y|=r\sinh v$ 中，$d|y|=\rho\,dv$，$w_\lambda\sqrt{\rho}$ 在 $v'\le v$ 两点的比至多为 $\cosh(v-v')^{-\lambda/3}$。该核的半线 $L^1$ 范数是 $O(\lambda^{-1/2})$，积分因子一致有界。于是 $\|W_p\|_{w,\rho<a_*}\le C\lambda^{-1/2}\|\rho(\|G\|+\|\nabla G\|+p_z)\|_{w,\rho<a_*}\le C\epsilon^{1-\delta/2}\mathcal B(F)$。

将散旋估计分别用于 $F$ 和 $\lambda^{-1/2}\rho^2TF$。在 $\rho<a_*$ 用 (4) 和刚得的界，微分 $\rho^2$ 的代价至多为 $C\lambda^{-1/2}\|\rho\nabla F\|_w$。在外环直接用 $w_\lambda(\rho)\le w_\lambda(a_*)$，得到
$$
\mathcal B(F)\le C\epsilon^{1-\delta/2}\mathcal B(F)
   +C_\epsilon w_\lambda(a_*)\|G\|_{H^2(a_*\le\rho\le\epsilon)} .
$$
缩小固定的 $\epsilon$ 吸收首项，再令 $\lambda\to\infty$，因对每个 $a'<a_*$ 有 $w_\lambda(a')/w_\lambda(a_*)\to\infty$，故 $G=0$ 于内管。由 (2) 对 $f_G$ 的估计得 $z=0$，继而 $U=0$。式 (3) 和 $W_p$ 的零初值方程给 $W=0$。余下的 $X^\tau$ 沿角轨道恒定，$K,H$ 同周期且绕数相同，故 $X^\tau=0$。此开管上 $H=K$，其普通旋转沿[正则磁面的全域延拓](SMOOTH_CONTINUATION.md)覆盖整个实心环体。
