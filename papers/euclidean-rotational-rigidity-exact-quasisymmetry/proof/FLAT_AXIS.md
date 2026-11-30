# 全阶平坦磁通与通常磁面标签

设螺旋磁通 $h=|\Phi-\Phi_0|$ 在磁轴上全阶消失。[闭轴定理](DEGENERATE_AXIS.md)给出半径 $R_0$ 的几何圆。取普通旋转 $K=\partial_\varphi$，按轴值定向准对称生成元 $H$。则 $X=H-K$ 的全部轴上导数为零，$B$ 的轴上各阶系数与环向真空场 $I_0e_\varphi/R$ 相同。[磁轴证明](MAGNETIC_AXIS.md) · [平坦磁通的轴对称实例](CIRCULAR_UNIQUENESS.md)

**全阶平坦磁通下，整个实心环体具有普通旋转对称性。** 对穿轴光滑且横向 Hessian 定号非退化的磁面标签，本文先确定其二次项，再从一条光滑磁镜曲线恢复旋转对称。对于形状任意的嵌套磁面，文末在固定直线上导出输运方程，由周期轨道再控制迹的角均值。[一般情形的唯一延拓证明](FLAT_RIGIDITY.md)

## 在整张磁面上控制比较误差

采用[圆轨均值坐标及其度量方程 (5)、(6)](CIRCULAR_UNIQUENESS.md)。记其三分量零均值嵌入位移为 $V$。以下真空线性估计只用到从中心到观察点、长度一致有界且留在所用区域内的路径。由 (6)，在绝对值至少为二的角频率上，用 $2D^2(1+D^2)$ 求出 $b$，继而通过 $R^2b_Z=N-DC$ 和 $A=S-RDb$ 求出 $C,A$。绝对值为一的两个频率由 (6) 的前四式给出 $b,C$ 的两个一阶空间导数。从中心的零初值沿路径积分，再微分这组等式，即控制所有固定阶导数。高频直接在角变量上作 Sobolev 估计。因此对一次度量与体积残差 $\mathcal R$ 有
$$
 \|V\|_{C^m}\le C_m\|\mathcal R\|_{C^{m+k}}
$$
其中 $k$ 可取固定的有限整数，常数与观察区域的宽度无关。

先设有题述光滑标签 $s=\psi\ge0$。沿非退化方向取一维 Morse 参数，使 $\psi=q^2$；同面两点给出 $h=\Lambda(\psi)$，$\Lambda$ 单侧光滑、全阶平坦，$\lambda=\Lambda'>0$ 于正则磁面。$\{\psi\le s\}$ 是尺度 $\sqrt{s}$ 的一致光滑盘，Morse 换标给出有界路径和统一内锥。在这个盘上 $h\le\Lambda(s)$，对每个固定阶的导数，向锥内取步长 $\Lambda(s)^{1/N}=o(\sqrt s)$ 作 Taylor 插值，得 $\|h\|_{C^j}\le C_j\sqrt{\Lambda(s)}$。在真实度量残差中，每项或含一个 $\nabla h$ 和一个 $V,\partial V$ 的因子，或含至少两个 $V,\partial V$ 的因子。这由 (5) 在 $V=0$ 时的去均值等式得到。对后二次乘积施加至 $m+k$ 个导数，$m\ge k+2$ 时至少一个因子的阶数至多为 $m$，而另一因子的任意固定阶导数在近轴管中一致趋零。光滑复合系数同样适用乘积法则。以 $X_m=\|V\|_{C^m}$ 记，缩管吸收二次项后有 $X_m\le C_m\sqrt{\Lambda(s)}X_{m+k+1}$。迭代任意有限次，便得每个 $j,N$ 均有 $X_j\le C_{j,N}\Lambda(s)^N$。

在均值的 $(R,Z)$ 商盘上，记 $L=\partial_{RR}+\partial_{ZZ}-R^{-1}\partial_R$。由实际环向电流方程、$dI=a\,d\Phi$ 和有界的 $a,\gamma$，零位移轴对称算子与实际左端之差受 $C\|V\|_{C^2}$ 控制；该比较只对空间场求导。[环向分量的推导](CIRCULAR_UNIQUENESS.md) 因此在 $\psi=s$ 上
$$
 \lambda'(s)|\nabla\psi|^2+\lambda(s)L\psi
       = C_0(s)+C_1(s)R^2+O_N(\Lambda(s)^N),                 \tag{1}
$$
两个面函数可随 $s$ 改变。取 $b_j\downarrow0$，令 $s_j$ 为 $\lambda(s)/s^j$ 从零首次达到 $\lambda(b_j)/(2b_j^j)$ 的点。则 $s_j\lambda'(s_j)\ge j\lambda(s_j)$，且 $\Lambda(s_j)\le s_j\lambda(s_j)/(j+1)$。这样选点同时控制先前各磁面的累积磁通。

分别在 Hessian 的两个单位特征方向上取正负射线与 $\psi=s_j$ 的交点。对每一对作凸加权，使两点的 $R^2$ 平均恰为 $R_0^2$；竖直射线上两值本已相等。若对应特征值为 $\kappa_i$，有 $|\nabla\psi|^2=2\kappa_i s_j+O(s_j^{3/2})$、$L\psi=\operatorname{tr}\operatorname{Hess}\psi+O(\sqrt{s_j})$。在 (1) 中将两组平均相减并除以 $s_j\lambda'(s_j)$，上述界给出 $\kappa_1=\kappa_2>0$。均值坐标与物理子午坐标在轴上各阶相同，故 $\psi=c[(R-R_0)^2+Z^2]+O(r^3)$。若 $\psi$ 是归一化环向磁通，在小盘上积分轴值磁场得 $2c=|B|_\Gamma$。

## 环向磁通的正则性与其他有限阶标签

对通常的环向磁通 $s$，只须它在真实子午截面上具有 $C^6$ 延拓。给每张磁面所围的盘按正的穿面磁通密度积分，所得值就是 $s$ 的固定倍数。因此 $|\{s(x)\le a\}|\le C a$。若 $s$ 在中心二阶可微，则 $s(0)=0,ds(0)=0$，Hessian 半正定。在 $x=\sqrt a\,v$ 的尺度上，$s(\sqrt a\,v)/a$ 在任意固定盘上趋于其二次型。若该型秩至多为一，其严格子水平集与半径 $L$ 圆盘的交面积随 $L$ 无界。先固定 $L$，再令 $a$ 趋零，就与上述面积上界矛盾。故横向 Hessian 自动正定。

上一节对盘的内锥与路径只用了 $C^2$ 标签，所有阶的插值均施于原先已光滑的 $h,V$。沿一条过轴直线有 $s\asymp r^2$ 和 $|ds/dr|\asymp r$，故 $\lambda(s)=|dh/dr|/|ds/dr|$ 消失得比任意幂都快，这已足以选取 $s_j$。Hessian 正定情形的双射线比较仍适用。所得磁镜曲线为 $C^5$。在下节的证明中，$e,t$ 坐标至多求到三阶，权函数在吹起坐标中至多求到三阶；$C^5$ 曲线且 $m(0)=m'(0)=0$ 保证 $\rho/r-1$ 及此处所需吹起导数为 $O(r)$。去掉内截断所用的平坦性只涉及原旋转误差的零、一、二阶空间导数。这就得到上述有限正则性结论。

还可处理并非环向磁通的光滑标签 $u$，设 $u\ge0$ 且在中心严格取极小值。若它的首项 $H_d$ 在整个单位圆上正定，结论同样是全域旋转。令 $s=u$，$d$ 为首项的偶次数。在按 $s^{1/d}$ 缩放的环带上，等值线光滑趋近 $H_d=1$，全盘具有相应尺度的内锥与有界路径。沿任一射线 $u\sim c r^d$，上节的首次触及法仍成立。在 $H_d$ 的单位方向 $v$ 及 $-v$ 取 $u=s_j$ 两点，再作保持 $R_0^2$ 的凸平均。把 (1) 除以 $\lambda' s_j^{2-2/d}$；含 $Lu$ 的项为 $O(1/j)$。比较各对的极限，得 $|\nabla H_d(v)|^2/H_d(v)^{2-2/d}$ 与方向无关。写 $g(\theta)=H_d(\cos\theta,\sin\theta)^{1/d}>0$，即 $g^2+(g')^2$ 恒定；在最大点和最小点比较得到 $g$ 恒定。故 $H_d=c[(R-R_0)^2+Z^2]^{d/2}$。取下节的坐标 $e$，在初始截面代入 $Z=e z$。$e^{1-d}\partial_Z u(e,ez)|_e$ 由 Taylor 积分余项在 $e=0$ 光滑，极限为 $cd\,z(1+z^2)^{d/2-1}$。其在 $z=0$ 为简单根，故有光滑镜 $Z=e z(e)=O(e^2)$。

若一个光滑标签的 Hessian 秩恰为一，这种全平坦螺旋磁通不可能成立。由带参 Morse 引理取光滑商盘坐标 $(x,y)$，有 $u=x^2+g(y)$，$g>0$ 于 $y\ne0$，$g(0)=g'(0)=g''(0)=0$。去轴磁面正则性给 $g'(y)>0$ 于 $y>0$，这里标签取正则磁面上的非临界定义函数。沿 $y=0$ 与 $x=\pm\sqrt s$ 可取上节的剖面和相同的 $s_j$。在均值 $(R,Z)$ 坐标中，另取一条正反方向都横截 $dx$ 且 $R$ 分量非零的直线。两端的 $R^2$ 相差至少 $c\sqrt s$，而 $|\nabla u|^2$ 的差为 $O(s^{3/2})$，$Lu$ 的差为 $O(\sqrt s)$。在这两点用 (1) 相减，可得
$$
 |C_1(s_j)|\le C(s_j\lambda'(s_j)+\lambda(s_j)).
$$
这里 (1) 只在所需点附近比较。两端都在 $|y|\le L\sqrt s,\ |x|\le\sqrt{s-g(y)}$ 内，其中 $L$ 固定。将两方向以 $\sqrt s$ 缩放，由 $g(y)=o(y^2),g'(y)=o(|y|)$ 可知此盘具有一致内锥和有界路径。这给比较所需的任意幂残差估计。

固定 $0<b<1$，取 $g(y_b)=b s$，并取同面点 $x=\sqrt{(1-b)s},y=y_b$。有 $y_b/\sqrt s\to\infty$，且 $g'(y_b)=o(\sqrt s)$。为看后一式，在 $[0,y_b]$ 用 $g\le bs$ 及 $\sup|g''|\to0$，取单侧 Taylor 步长 $L\sqrt s$，先固定 $L$ 再令 $L\to\infty$。矩形 $|x|\le\sqrt{(1-b)s},\ 0\le y\le y_b$ 全在 $u\le s$，到其上角有有界路径，任一点有宽度 $c\sqrt s$ 的内锥；光滑坐标变换保留这两项。因此这里 (1) 的残差同样受任意次 $\Lambda(s)$ 控制。与 $y=0,x=\sqrt s$ 处比较，$|\nabla u|^2/s$ 在两点分别趋于 $4(1-b)|\nabla x(0)|^2$ 与 $4|\nabla x(0)|^2$。然而 (1) 除以 $s_j\lambda'(s_j)$ 后，$Lu$ 项是 $O(1/j)$，$C_1$ 项因两点的 $R$ 差趋零而消失。这给出矛盾。于是任何具有非零二次项的光滑正则磁面标签都足以排除此类反例。

## 从磁镜上的误差估计恢复等距性

也可以直接假定以下几何条件。在初始物理子午截面上取 $e=(E+2P-E_0-2P_0)/\kappa_0$，其中 $\kappa_0=\left.\partial_RE\right|_\Gamma\ne0$。在固定 $e$ 时，$\partial_Z\Phi$ 的零集中有一条穿轴的光滑曲线 $Z=m(e)$，满足 $m(0)=m'(0)=0$。这个条件足以推出全域旋转，即使找不到非退化的光滑磁面标签。以下提到的范数皆可对整圆周取 $L^2$。置 $E=|B|^2$, $P=\mu_0p$, $I=B\cdot H$, $u=[K,B]=[B,X]$, $f=K\Phi$, $U=u+\gamma f B/E$。以下采用本身光滑的 $U=u+(KP)B/E$，在去轴区域它与前式相等。

在物理初始子午截面上 $e=R-R_0+O(r^2)$。有上述 Morse 标签时，二次项各向同性，故 $\partial_Z\psi|_e=0$ 由隐函数定理给出所需的曲线。一般情形取已假定的曲线，将 $e,t=Z-m(e)$ 沿 $H$ 延为轨道不变量，并令 $D=\partial_\tau=H$。由 $d\Phi=(H\times B)^\flat$ 得 $JB^e=\pm\Phi_t$。在 $t=0$ 上 $b=B^e=0$，且 $I_t=P_t=0$。置 $Q=j\cdot B=aE+\gamma I$。在去轴处 $a,\gamma$ 为光滑磁面函数；镜上 $\Phi_t=0$ 和 $E_t=-2P_t=0$ 给出 $Q_t=0$，连续性补齐轴点。因此光滑的 $P_t,Q_t$ 都可提取因子 $t$。调节轨道相位使 $B^\flat/I=d\tau+k\,de$，只须沿 $t$ 对原横向分量求原函数。记 $B=b\partial_e+d\partial_t+c_0D$、体积密度 $J$，这些系数和 $k$ 都是轨道不变量。$c_0$ 离零，$b(e,0)=0$，$d=O(r)$。准确地有 $X^e=-2B\cdot U/\kappa_0$。

写 $W=JX^t/I, A=JX^e/I$。由 $d(B\cdot X)=-(u+j\times X)^\flat$、$\operatorname{div}X=\operatorname{div}B=0$ 和 $BI=0$ 得
$$
 W_t=-A_e+kDA+J(H\cdot u)/I^2,\qquad
 (c_0D+b_e)W=J(u^t+X^e d_e)/I-d W_t-bW_e.                \tag{2}
$$
第一式用到 $I D(X^\tau+kX^e)=-H\cdot u-XI$。又 $u=U+(XP)B/E$, $XP=P_e X^e+P_t I W/J$。故 $W_t=L_1U+\sigma W$，其中 $L_1$ 至多一阶，有界光滑的 $\sigma$ 在镜上为零。第二式在 $t=0$ 对非零角模可逆，因 $|in c_0+b_e|\ge |n c_0|$。此处 $I_t=0$，上面的角向等式也控制 $X^\tau$ 的非零模。对角均值，比较同一点发出的 $K=D-X$ 和 $D$ 的流，两者提升到角直线后一周期有相同的绕数。沿 $K$ 轨道对 $X$ 的坐标分量积分为零。Gronwall 估计给两条轨道之距至多 $C\int |X(e,t,\tau)|d\tau$，故各点的角均值至多为 $C\sup |\partial X|\|X(e,t,\cdot)\|_2$。因所有轴上导数消失可将此项吸收，于是
$$
 \|W(e,0,\cdot)\|_2\le C\big(\|U(e,0,\cdot)\|_2+
                          |d(e,0)|\|\nabla U(e,0,\cdot)\|_2\big).       \tag{3}
$$

设 $\mathcal D U=(\operatorname{div}U,\operatorname{curl}U)$，$T=\partial_t$ 逐个作用于笛卡尔分量。力平衡可直接写成 $j=(Q B+B\times\nabla P)/E$。沿 Killing 场 $K$ 对此式求 Lie 导数，并加上 $\operatorname{curl}((KP)B/E)$。这样完整的 $B\times\nabla(KP)/E$ 被抵消，只留下光滑矩阵系数乘 $u,KP,KQ$；这里 $KE=2B\cdot u$。散度只用到 $B(KP)=-u\cdot\nabla P$。由于 $H$ 保持 $P,Q$，有 $KP=-P_eX^e-P_t I W/J$ 和 $KQ=-Q_eX^e-Q_t I W/J$。这避免了在轴上对剖面求导。再用 (2) 及一阶交换子得
$$
 \mathcal D U=C_0U+t C_1 W,\qquad
 |\mathcal D(TU)|\le C(|\nabla U|+|U|+|W|).                  \tag{4}
$$
特别是对 $W$ 只用到已知的 $t$ 导数。

取 $\rho=(e^2+t^2)^{1/2}$, $w_\lambda=\exp[\lambda(-\log\rho+\rho^\delta)]$, $0<\delta<1$。在物理吹起极坐标中 $\rho/r=1+O(r)$ 光滑，轴角方向微分 $\rho$ 的误差全阶消失。[圆轴散旋估计 (3)](CIRCULAR_UNIQUENESS.md)适用，记其加权左端为 $\mathcal A(F)$。在 $\rho<\epsilon$ 将 $U,W$ 乘相同外截断，所得记为 $F,Z$，令
$$
 \mathcal B=\mathcal A(F)+\mathcal A(\lambda^{-1/2}\rho^2 T F).
$$
以下范数皆带 $w_\lambda$。内截断可在固定 $\lambda$ 时由全阶消失去掉。外截断等于一至 $\epsilon/2$，它的误差记 $E_\xi\le C_\epsilon w_\lambda(\epsilon/2)$。在 (4) 的两条式上分别用散旋估计，有
$$
 \mathcal B\le C\big(\epsilon^{1-\delta/2}\mathcal B+
      \|tZ\|+\lambda^{-1/2}\|\rho^2Z\|+E_\xi\big).             \tag{5}
$$
其中 $\lambda^{-1/2}\|\rho^{\delta/2}\nabla F\|$ 和 $\lambda^{-1}\|\rho^{2+\delta/2}\nabla TF\|$ 均受 $C\mathcal B$ 控制。微分额外因子 $\rho^2$ 产生 $\lambda^{-1/2}\|\rho\nabla F\|$，可用同一界吸收。

沿每个 $e$ 的两侧从镜上积分 $Z_t=L_1 F+\sigma Z$。有界积分因子保留一致常数。在 $|t|=|e|\sinh v$ 的坐标中，$w_\lambda\sqrt\rho$ 在两点的比值至多为 $\cosh(v-v')^{-\lambda/3}$；其半线积分为 $O(\lambda^{-1/2})$。由此零初值部分的范数至多为 $C\lambda^{-1/2}\|\rho(|\nabla F|+|F|)\|+CE_\xi$。对起点迹，置 $l=|e|/\sqrt\lambda$，则
$$
 \int t^2w_\lambda^2dt\le C w_\lambda(|e|)^2l^3,\qquad
 \int \rho^4w_\lambda^2dt\le C w_\lambda(|e|)^2 |e|^4l.
$$
直接用 $w_\lambda(\rho)/w_\lambda(|e|)\le (1+t^2/e^2)^{-\lambda/4}$ 积分即可。两项合并只须控制 $w_\lambda(|e|)l^{3/2} Z(e,0,\tau)$。在 $|t|\le l$ 上权和半径分别与中心值和 $|e|$ 一致可比。由一维迹不等式，$l^3|g(0)|^2\le C(l^2\int |g|^2+l^4\int|g_t|^2)$。取 $g=F$ 和 $g=\nabla F$ 应用于 (3)。最高阶导数的系数为 $l^2|d(e,0)|\le C\rho^3/\lambda$，故由 $\mathcal B$ 控制时仍有因子 $C\epsilon^{1-\delta/2}$。$T\nabla F-\nabla TF$ 只含一阶导数，其余项也有同一小因子。于是 (5) 中的两项 $Z$ 范数之和至多为 $C\epsilon^{1-\delta/2}\mathcal B+CE_\xi$。

固定足够小的 $\epsilon$ 吸收，再令 $\lambda\to\infty$，得 $U=0$ 于内管。式 (3) 及 (2) 的一维初值方程给 $W=0$。余下角分量由角向方程和周期均值界确定，故 $X=0$ 于开管。[正则磁面的全域延拓](SMOOTH_CONTINUATION.md)完成证明。

一种可直接检验的情形是仿星器具有通常的离散对称性。在适当的柱坐标中，半周旋转 $S(R,\varphi,Z)=(R,-\varphi,-Z)$ 保持区域和压强，且 $S_*B=-B$。在足够近的磁面上，压强严格单调，故 $S$ 保持每张磁面，因而保持 $\Phi$。$E$ 也由定义保持。在截面 $\varphi=0$ 上，$e$ 和 $\Phi$ 均关于 $Z$ 为偶函数，且 $e_R\ne0$，所以 $Z=0$ 就是所需的镜曲线。这排除了圆轴全平坦分支中带这种离散对称性的真正三维候选。

## 没有穿轴标签时的电流与压强剖面

以下界对任意形状的嵌套磁面成立。用 $h=|\Phi-\Phi_0|$，对每个 $\nu>0$ 有
$$
 |a(h)|+|\gamma(h)|\le C_\nu h^{1-\nu},\qquad
 \int_{s/2}^s(|a'(h)|+|\gamma'(h)|)\,dh\le C_\nu s^{1-\nu}.
 \tag{6}
$$
第二个界允许很窄的磁层具有很大的剖面导数。

在均值商盘中取以轴点为圆心、内切 $h\le s$ 的最大圆盘，半径记为 $r_-(s)$。空间平坦性给 $s\le C_n r_-^n$ 于每个固定 $n$，故 $r_-/s^\eta\to\infty$ 于每个 $\eta>0$。将半径 $r_-/10$ 的小圆盘从中心向水平方向平移，分别取左右第一次与 $h=s$ 接触的位置。两个接触点的 $R$ 值至少相差 $r_-$，两次平移扫过的凸域都留在 $h\le s$，有界路径长度和宽度 $c r_-$ 的内锥。对这些域内的 $h$ 采用步长 $s^{1/N}$ 的高阶单侧 Taylor 插值，取 $N$ 足够大即得任一固定阶空间导数为 $O(s^{1-\eta})$。由上节同一真空逆与二次余项吸收，$V$ 的任一固定阶导数均受 $C_L s^L$ 控制。故在两个接触点均有 $|Ia+R^2\gamma|\le C_\eta s^{1-\eta}$。相减，用 $I$ 离零及 $r_-/s^\eta\to\infty$，并先取更小的 $\eta$，即得第一个界。

在通过中心的水平直线上，沿两条射线分别记 $x_\pm(v)$ 为第一次达到 $h=v$ 的点。其到中心的距离随 $v$ 单调，允许跳跃。在到 $x_\pm(s)$ 的整段上 $h\le s$，因第一个界和 $Q=aE+\gamma I$，有 $|Q|\le C_\eta s^{1-\eta}$。各段长度至少为 $r_-(s)$，利用 $Q$ 的任意固定高阶空间导数有界，单侧 Taylor 插值再给 $|Q_x|\le C_\eta s^{1-2\eta}$。选择充分小的管使 $E_x$ 离零，于 $v\in[s/2,s]$ 即有 $|E(x_+(v))-E(x_-(v))|\ge c r_-(s/2)$。用记号 $\Delta Q=Q(x_+)-Q(x_-)$，对 $a=\Delta Q/\Delta E$ 取总变差，有
$$
 \operatorname{Var}a\le
 \big(\operatorname{Var}\Delta Q+\sup|a|\operatorname{Var}\Delta E\big)/
 \inf|\Delta E|.
$$
单调取点使 $\operatorname{Var}\Delta Q$ 受两段长度乘 $\sup |Q_x|$ 控制，$\operatorname{Var}\Delta E$ 有界。再对 $\gamma=(Q(x_+)-aE(x_+))/I(x_+)$ 作同一估计，$I$ 的空间导数有界且 $I$ 离零。最后取 $3\eta<\nu$ 即得 (6)。这些约束尚不能给出一般退化磁面的镜曲线或其光滑标签。

## 全部真实磁面上的相对估计

即使磁面形状任意，旋转误差仍比螺旋磁通的任意幂都小。具体地，对每个固定 $j,N$ 有
$$
 \|H-K\|_{C^j(\{h\le s\})}\le C_{j,N}s^N .                     \tag{7}
$$
这里的导数是物理空间导数。证明还给出以任意充分大的整数 $p$ 为参数的局部比较
$$
 c_p h(q)\le h(q')\le C_p h(q)
 \quad\text{当 }|q'-q|\le h(q)^{1/p},\quad q\ne0.              \tag{8}
$$
其中 $q$ 为原圆轨均值商盘坐标。这允许小磁面上存在长而窄的区域。

**从任一观察点校正比较旋转。** 设一条实际 $H$ 轨道的位置为 $F(q_0,\tau)$。取参考轴方向为 $\langle F\cos\tau\rangle\times\langle F\sin\tau\rangle$ 的定向单位向量。两个向量在近轴管线性无关，这使得高度位移 $C$ 的两个一次角模为零。在垂直平面内平移参考轴，可使 $b$ 的两个一次角模也为零，因为平移量 $\xi$ 给去旋转的切向坐标加入 $-\operatorname{Im}(\xi e^{-i\tau})$。以水平均值定方位的相位变换保持这两个消失条件。固定所得单位角速度欧氏旋转 $K_0$，在观察盘使用它的圆轨均值坐标。随 $q_0\to0$，$K_0\to K$，换标的任意固定阶导数一致有界，位移的各固定阶导数一致趋零。

令 $X_m=\|V\|_{C^m}$。对含 $q_0$ 的小盘，前述高频逆不变。两个一次角模的初值现均为零，故仍可沿有界长路径恢复它们。在原坐标中的小圆盘改用新坐标表示，其径向线段的像也给出这种路径。代入实际度量方程，吸收至少二次的位移余项，有固定整数 $k$ 使每个充分大的固定 $m$ 满足
$$
 X_m\le C_m\|h\|_{C^{m+k}}X_{m+k}.                              \tag{9}
$$
各常数与小盘半径无关。

**相对半径。** 置 $M(d)=\max_{B(q,d)}h$，取 $M(l)=l^p$ 在 $0<l\le |q|$ 内的最大根。它存在且小于 $|q|/4$，因为 $h(q)>0$，而轴上平坦性在 $|q|/4\le d\le |q|$ 给 $M(d)<d^p$。于是 $M(2l)\le(2l)^p$。将内部 $3l/2$ 圆盘缩放到固定尺度，用 $h$ 的有界 $p$ 阶导数及 Taylor 插值，可得 $\|h\|_{C^i}\le C_p l^{p-i}$ 于 $i<p$。在 $q_0=q$ 使用两次 (9)，取 $p>2m+3k+2$，则 $X_m\le C_p l^{2p-2m-3k}\le C_p l^p$。尤其 $H\cdot\operatorname{curl}H=O(l^p)$，因为固定的纯旋转 $K_0\cdot\operatorname{curl}K_0=0$。

由 $\nabla\Phi=H\times B$ 取散度，再用 $B=(I H+\nabla\Phi\times H)/|H|^2$，可得确切的商盘方程
$$
 L\Phi=I\,\frac{H\cdot\operatorname{curl}H}{|H|^2}-Ia-|H|^2\gamma,
 \qquad L=\Delta-\frac{H\times\operatorname{curl}H}{|H|^2}\cdot\nabla .
$$
在一个固定的原均值相位上，$L$ 作用于轨道不变量为二维一致椭圆算子，系数光滑有界且无零阶项。在上述小盘取 (6) 的 $\nu=1/p$，得 $|Lh|\le C_p l^{p-1}$。带源项的内球 Harnack 不等式给
$$
 l^p=\sup_{B(q,l)}h\le C\inf_{B(q,l)}h+C_p l^{p+1}.
$$
缩管吸收最后一项，又 $h(q)^{1/p}\le l$，即得 (8)。在这种比较球内再次插值，对每个固定 $i,\eta>0$ 得 $|\partial^i h|\le C_{i,\eta}h^{1-\eta}$。在半径稍小的球内迭代 (9)，有 $\|H-K_0\|_{C^j}\le C_{j,N}h(q)^N$。由于 $K_0$ 为仿射场，这给出 $\nabla^2H$ 及其任意固定阶导数的同一界，已无需比较轴的位置和方向。

**回到同一个全域旋转。** 由 (8)，$\{h\le s\}$ 的 $s^{1/p}$ 邻域留在 $\{h\le C_p s\}$，可对邻域中位于集合外的点取最近的边界点。取边长 $s^{1/p}/4$ 的方格，沿与连通子水平集相交的方格取无重复的链。固定小盘最多有 $O(s^{-2/p})$ 个方格，因此在该邻域内可由长 $O(s^{-1/p})$ 的路径到达集合中任一点。沿固定相位的提升路径，依次积分 $\nabla^2H$ 和 $\nabla H-\nabla K$ 的界，使用轴上 $H=K,\nabla H=\nabla K$。局部界中 $N$ 可任意增大，足以支付两次路径长度损失，故得 (7)。

特别地，若 $\omega(s)=s+\sup_{0<v\le s}(|a(v)|+|\gamma(v)|)$，则必须有
$$
 \int_{0}^{s_0}\frac{ds}{\sqrt{\int_0^s\omega(v)\,dv}}<\infty .
$$
事实上由 (7) 及商盘方程有 $Lh\le C\omega(h)$。取一个外圆在轴点内切、内圆与轴点分离的小圆环，$t$ 表从外圆向内的法向距离。令 $v(0)=0,v'(0)=\varepsilon>0$，$v''=A(v'+\omega(v))$。一致椭圆性和有界漂移使充分大的常数 $A$ 给出 $Lv\ge C\omega(v)$。乘以 $2e^{-2At}v'$ 积分得 $v'^2\le e^{2At}(\varepsilon^2+2A\int_0^v\omega)$。若所示积分发散，减小 $\varepsilon$ 便可令 $v$ 在内边界小于 $h$。在 $v>h$ 的分支由单调性知 $L(v-h)\ge0$，最大值原理故给全环 $v\le h$。这与轴处 $h$ 的一阶导数为零冲突。式 (7) 给出旋转误差的大小。另用文末的输运方程可证此误差严格为零。[全阶平坦磁通的刚性](FLAT_RIGIDITY.md)

式 (8) 还能用实际可定义的旋转变换排除一整类候选。设 $\psi$ 为通常归一化环向磁通，仅要求它在正则磁面上取值。在横截面上它是正光滑密度的盘积分，故 $r_-(h)^2\le C\psi(h)$，轴上空间平坦性给 $h\le C_n\psi^n$ 于每个整数 $n$。余面积公式和等周不等式给
$$
 \frac{d\psi}{dh}\ge c\oint_{h=\mathrm{const}}\frac{d\ell}{|\nabla h|}
       \ge c_\eta\frac{\sqrt\psi}{h^{1-\eta}} .
$$
最后一步用了 (8) 后的点态一阶导数界。Boozer 形式中 $d\Phi/d\psi=N-M\iota$，且已有 $M=1$。因此对每个固定整数 $m\ge1$ 都有 $|\iota(\psi)-N|\le C_m\psi^m$。若旋转变换在轴附近偏离整数的量有任一非零有限阶首项，全平坦圆轴就已被排除，无需假设环向磁通的几何标签穿轴光滑。本文的平衡问题也容许这种偏离比所有幂都小。

## 任意磁面的磁镜取点和直线上的输运

继续用 (2) 的坐标和变量，直接取初始截面上的 $y=Z$，再沿 $H$ 的轨道延拓。令 $D=\partial_\tau$，写 $B=b\partial_e+d\partial_y+cD$，$W=JX^y/I$。$b,d,c,J,I$ 都与 $\tau$ 无关，$c$ 离零。置 $\alpha=X^e=-2B\cdot U/\kappa_0$，$A=J\alpha/I$。对 $P,Q$ 的所有导数均为商盘的空间导数。上面消去 $\nabla(KP)$ 的计算给出
$$
\mathcal DU=C_0U+(C_P P_y+C_Q Q_y)W ,
$$
其中矩阵系数光滑有界，$y=0$ 可以经过任意多张磁面的非镜点。

先在固定 $e$ 的直线上控制 $W$。对 $h(q)>0$，若 $h_y(q)\ne0$，沿 $h$ 严格下降的方向走到第一个 $h_y=0$ 的点 $q_*$。小的子水平集紧含于坐标盘，故 $q_*$ 存在。若起点就是镜点，取 $q_*=q$。在镜点有 $b=P_y=I_y=0$，所以 (2) 给 $(cD+b_e)W$，其非零角模的逆有界。代入 $W_y$ 后，右端只含 $U$ 和 $d$ 乘 $U$ 的一阶导数。角向等式同时控制 $X^\tau$ 的非零模；用 (3) 前的周期轨道比较吸收均值。这些步骤没有对所选镜点的位置求导。在轴点直接用 $W=0$。记 $r_s$ 为 $\{h\le s\}$ 在商盘中的直径，$M_{s,\lambda}(G)=\sup_{0<h\le s}h^{-\lambda}\|G(e,y,\cdot)\|_{L^2_\tau}$。从 $q_*$ 向 $q$ 积分 $W_y=L_1U+\sigma W$，全段 $h\le h(q)$，长度至多 $r_s$，而 $|d(q_*)|\le C r_s$。所以对 $\lambda\ge0$ 有
$$
M_{s,\lambda}(W)\le C\big[M_{s,\lambda}(U)+r_s M_{s,\lambda}(\nabla U)\big].
$$
这里 $C$ 与 $\lambda,s$ 和镜点的重数无关。由 (6)、(8) 和 $Q=aE+\gamma I$，在 $q$ 的半径 $h(q)^{1/p}$ 球内有 $|Q|\le C_\eta h(q)^{1-\eta/4}$。沿空间坐标以 $h(q)^{\eta/4}$ 为步长作固定充分高阶的 Taylor 插值，取 $p>4/\eta$，给出 $|Q_y(q)|\le C_\eta h(q)^{1-\eta}$。$P_y$ 由 $dP=\gamma\,d\Phi$ 得同一界。因此在上面的范数中，$\mathcal DU-C_0U$ 还多出因子 $C_\eta s^{1-\eta}$。

还可以沿未经调整的直线 $y=0$ 做带欧氏距离权的估计。将 $u=U+(XP)B/E$ 及 (2) 第一式代入第二式，两个含 $XP$ 的项完整相消，于是
$$
\partial_e(bW)+cDW
=d A_e-dkDA+\frac JI(U^y+\alpha d_e)-\frac{dJ}{I^2}H\cdot U .
$$
在去轴处 $Q=\kappa_0 e\,a(h)+g(h)$，$P=P(h)$，且 $b h_e+d h_y=0$。因此 $dP_y=-bP_e$，$d Q_y=b(\kappa_0 a-Q_e)$，两式在轴上按连续性成立。散旋算子关于 $de$ 的主符号满足 $\sigma(de)^*\sigma(de)=|de|^2{\rm Id}$。从散旋方程解出 $U_e$ 并代入 $d A_e$，仅有的 $W$ 项带因子 $dP_y$ 或 $dQ_y$。故在 $b\ne0$ 的区间上有
$$
V_e+(c/b)DV=mV+\mathcal F,\qquad V=bW,\qquad
|m|\le C(|P_e|+|\kappa_0 a-Q_e|),\qquad
|\mathcal F|\le C[|U|+|d|(|U_y|+|DU|)].
$$
因 $c/b$ 与 $\tau$ 无关，它在角变量的 $L^2$ 能量中没有贡献，$m$ 一致有界。从每个区间靠轴的一端积分；端点或是轴或有 $b=0$，两者都给 $V=0$。在射线 $x=|e|>0,\ y=0$ 上遂有 $\|V(x)\|_2\le C\int_0^x G(t)\,dt$，其中 $G=\||U|+|d|(|U_y|+|DU|)\|_2$ 按所选正负射线取值。对 $w_\lambda(x)=\exp[\lambda(-\log x+x^\delta)]$，$0<\delta<1$，缩小固定管后有
$$
\|w_\lambda V\|_{L^2(dx\,d\tau)}
 \le \frac C\lambda \|w_\lambda xG\|_{L^2(dx)}\qquad(\lambda\ge2).
$$
确实，在 $\log x$ 上测度变换引入的平方根因子为 $(x/t)^{1/2}$。与两权之比相乘后，对于 $t<x$，积分核至多为 $(x/t)^{-(\lambda-1)/2}$，其半线积分为 $2/(\lambda-1)$。这给出对 $b$ 的下界一致的估计。源系数与 $b$ 的比值可能无界。对 $W$ 的直线迹取径向原函数后，可将这一项并入散旋算子。[直线迹的原函数及全域刚性](FLAT_RIGIDITY.md)
