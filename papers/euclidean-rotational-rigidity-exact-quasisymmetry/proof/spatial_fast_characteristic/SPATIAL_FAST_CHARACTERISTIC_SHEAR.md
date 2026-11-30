# 剪切慢于应变时的四个首面

设完整二维相位有限于代数独立的 $z,w$。在一般 $z$ 的一个 $w$ 极点，假定 $w=o(M)$，$L/M\to\sigma$，$\sigma^2=-1$，$J=L^2+M^2$ 有正极阶。已有正则特征原行给
$$
 M\sim c z w^\mu,\qquad J\sim d w^\beta,\qquad
 \mu>1,\quad 0<\beta<2\mu,\quad c d\ne0 .
$$
以下分析允许任意固定实剖面和有限代数分歧。

## 原行的正则坐标

置 $W=w-\sigma z,\ \epsilon=1/W,\ \lambda=1/M,\ z=\epsilon^\gamma\eta$，并记
$$
 q=(L-\sigma M)/M,\quad g=1/[zM(L-\sigma M)],\quad
 a=\lambda W,\quad
 b=\Lambda a^3qg^2/\lambda,\qquad
 \Lambda=(2Am-Ak_1-3h_{12})h_{03}+h_{13}.
$$
有 $\lambda^2=zqg$。取 $\delta=X/(\sigma M)$、$k=\delta\log M,\ u=\delta\log(L-\sigma M),\ v=\delta k$。将原 $D,F,T$ 与 $\delta D$ 的可逆主元消去，得到 $\delta u,\delta v,C=0$ 的有理式。所用配套入口为 spatial_finite_characteristic/finite_corner_system.py。对其中的每个几何单项 $W^b e^f N^n H^h j^p$（此公式中 $b$ 是非负整指数），用 $e=z/M,N=z^2 q,H=zg,j=1/z$，得到
$$
 z^{f+2n+h-p}\lambda^{\,f-b} q^n g^h a^b.
$$
将每个负 $z$ 幂用 $\lambda^2=zqg$ 消去。剩下的负 $\lambda$ 幂仅有 $a^3q^j g^2/\lambda,\ 1\le j\le8$。八个系数逐个被 $\Lambda$ 整除，均在 $C$ 行。故六个分子分母在 $(z,\lambda,q,g,a,b)$ 上正则。初始分母在原点为单位。所有分子的实际系数从物理行重建于 fast_universal_physical.py。

在 $z=\lambda=\epsilon=0$ 上令 $A_0=2-2\sigma q+2\sigma a$，则
$$
 \delta\log z=-A_0,\quad \delta\log W=-\sigma a,\quad
 \delta\log(q,g,a,b)=(u-k,\ A_0-k-u,\ -\sigma a-k,\ 2A_0-5k-u-3\sigma a).
$$
最后一个等式仅用于 $\Lambda\ne0$。在所有 $q,g,a,b$ 为正赋值的中间射线，$\delta\log W$ 留数为零；初始由特征中心理想强迫 $(k,u,v)=(-2,2,0)$。同一中心在每条中间射线的留数场上成立，$\delta\log\eta=-2$。于是 $M/(z\epsilon^{-\mu}), J\epsilon^\beta$ 都有常数留数。严格衔接用配套慢剪切定理的有限代数覆盖扇引理：先取这组有限多代数函数和其归一化的共同折线扇，在第一条偏离预测的射线上保赋值（$\delta\log \epsilon$ 和 $\delta\eta$ 有界），由中心理想与对数导数再得同样的常数，矛盾。

因而各自首次成为单位的候选 $\gamma$ 是
$$
 \gamma_a=\mu-1,\qquad\gamma_q=\mu-\beta/2,\qquad
 \gamma_g=\beta,\qquad\gamma_b=(4\mu+\beta-3)/6 .
$$
$\Lambda=0$ 时删去 $\gamma_b$。在到达最小值前，$z,\lambda,\epsilon$ 均趋零。最小值可以相同。首面在匹配端取正规参数 $s$，使 $\delta s=2s$。三个形状的线性特征值为 $2,4,4$，其余四变量为 $4,2,2,12$。所有正共振均为整阶。首次非整数阶的右端只来自以前整阶，故必须为零。$q,g,a,b$ 的非零自由首项各在 $s^2,s,s,s^6$。保留 $u_1,u_2$，联立 $\delta k,\delta u,\delta v,C$ 解每阶其余形状；$n\ge3$ 的形状主元 $2nI-J_0$ 可逆。fast_wall_frobenius.py 按这四行递推。

## 剪切首面及其与普通应变的共边

当仅 $a$ 成为单位，令 $t=a/\sigma$。fast_relative_t_primary.py 表明两条原速度等于配套同阶特征系统，末行恰差 $-2^{39}\sigma$。因此 $k=-2,\ u=8/(t+4),\ v=0,\delta t=t(t+2)$ 为唯一非常积分，匹配端 $t=0$。由于 $\delta\log\epsilon=-t$，直接积分得
$$
 \eta=c_1(t+2)^{\mu+2}/t,\qquad
 J\epsilon^\beta=d_1(t+4)/(t+2)^{1+\beta}.
$$
取公共分母次根后这两式是代数关系。在同一条紧留数曲线上，$t=\infty$ 有另一个 $\eta=\infty$ 端点。在此端沿着较小 $\gamma$ 回到一般 $z$；预测的两个极阶（相对于 $\epsilon^{-1}$）为
$$
 m(\gamma)=\frac{2+\gamma}{1+\mu},\qquad
 j(\gamma)=\beta m(\gamma).
$$
在 $0\le\gamma<\mu-1$，两应变小于剪切。慢场坐标 $S^2=J,\ x=1/S,\ h=S/w,\ v_s=x^2/z$ 及其异常 $B_s=3\Lambda h x^3/(16z^2)$ 分别有 $x,h,v_s$ 正阶，且 $B_s$ 为正阶或恒零。其赋值关于 $\gamma$ 线性；在首面 $v_s,B_s$ 的正阶分别是 $\beta-\gamma_a,1+\beta-2\gamma_a$，在一般端也为正。$L/w,M/w$ 于回程严格消失。在 $\epsilon_s=\sqrt z/w$ 的慢场中，如某个归一首项首次偏离，留数径向和角向方程与已发表的慢应变证明相同；此时按相反端 $\eta=0$ 衔接，排去 $\eta^{-1/2},\eta^{-2},\eta^{-7/2}$ 的各个发散模态。得形状与归一首项仍为旧常数。故回到一般 $z$ 的真实点有慢应变极阶 $0<\beta/(1+\mu)<2/(1+\mu)<1$（$S,M$ 的阶）。与 SPATIAL_SLOW_CHARACTERISTIC_SHEAR.md 矛盾。

当仅 $q,a$ 同到，fast_qa_physical.py 逐项验证六个原分子和分母在 $g=b=\lambda=0$ 上独立于 $z$。该面即一般 $z$ 的普通齐次同阶场，$J/w^2=q(q+2\sigma)/a^2\ne0$。$q,a$ 在匹配端消失，在留数轨道的一般点均非零，因此轨道非恒。配套SPATIAL_RELATIVE_ORDINARY_POLES.md 末段已排除这一齐次场的每条非常普通代数轨道。

## 普通方向的单面

当仅 $q$ 成为单位，配套有限特征分类给普通圆锥 $(o+2)^2=2(1+\ell^2),\,\ell=q+\sigma,\ k=-\sigma\ell o,\ u=-o$。在一般圆锥点取 $P=\lambda^2/z$，用 $b_c=\Lambda a^3P^2/\lambda=qb$ 作额外正则变量。除了已提出的八项，所有原项关于 $(z,P,\lambda,a)$ 正则。原 $C$ 至五阶的 $q$ 导数在 $(\ell,o)=(7,8)$ 对三个形状满秩三，加入 $a,b_c$ 后秩五。fast_conic_normal.py 直接计算此系数矩阵。对应实际圆锥函数域这些子式是单位，不需要实际全解通过该数值点。隐函数代去三形状后，各余式在纯 $z$ 轴恒零（原边界圆），在纯 $P$ 轴恒零（配套混合积分面）。因此其余误差除去 $a,b_c$ 的一次项后属于 $(zP,\lambda)+o(\max(|a|,|b_c|))$。由于 $zP=\lambda^2,\lambda=o(a)$，秩二禁止 $a\ne0$。

## 异常首面与两变量共边

对首面分别保留 $\{b\},\{g,b\},\{a,b\}$，并将所有出现的几何首系数饱和。Frobenius 至十二阶，三个特征零标准基均为单位。若保留 $\{q,b\}$，归一 $q_2=1$，标准基唯一解 $u_1=0,\ u_2=-2\sigma,\ b_6=832/3$。置 $r=\sigma q$，其精确图为
$$
 \delta q=4q(1-r)^2,\quad k=-2+6r-4r^2,\quad u=2-2r,\quad
 v=\delta k,\quad b=(832/3)q^3(1-r)^2 .
$$
fast_qb_graph.py 将等式代入全部原行与运动学得到零。三阶以上非共振给唯一性。在 $r=3$ 处原 $C$ 至六阶的 $q$ 导数给四个形状 $k,u,v,b$ 秩四，加入 $a,g$ 后秩六（fast_mixed_axis_normal.py QB）。实际 $\lambda=\Lambda a^3qg^2/b,\ z=\lambda^2/(qg)$ 都是 $o(\max(|a|,|g|))$，故与满列秩矛盾。

## 两个应变方向同时改变

当仅 $q,g$ 同到，由配套FINITE_CRITICAL_MIXED.md 的初值与唯一性，面上轨道为其混合积分面的参数 $(r,p)$ 轨。其中 $r=-\sigma q,\ x=\sigma g/16,\ T=r(r+2),\ \Delta=p^2+2T-2p$；常积分 $\nu=T\Delta/p^3\ne0,1$，包括椭圆退化的取值。写 $K,Y,V$ 为积分面三个形状，$D_0$ 为其导子。三个末行导数对形状的雅可比在每条允许轨道的一般点可逆，因而能以瞬时 $(r,x)$ 为基坐标消去形状。精确基面允许任意 $(r,x)$，所以更早的几何漂移不改变归一法向。

令 $J_0$ 为扣除移动基坐标后的线性形状矩阵，$C_Z$ 为末行形状梯度。给一个几何变量 $v_0$ 的中心对数速度 $h$、形状源 $s$ 和约束源 $c$，取
$$
 (A_0,b_0)=(C_Z,c),\qquad
 (A_{i+1},b_{i+1})=(D_0A_i+A_iJ_0,\ D_0b_i+h b_i+A_i s).
$$
以 $A_i v+b_i=0,\ i=0,1,2$ 解三个形状，输运余量为 $R=D_0v+h v-J_0v-s$。$a$ 的速率为 $-K$ 且所用源是原物理首阶 $\lambda W$ 的已有源；其余量 $R_a$ 在每条物理纤维均非零。$b$ 的速率是 $4+4r-5K-Y$，其形状源为零，约束源（除不影响比例的常相位）是 $25769803776(r+2)(r+1)^6$。程序 fast_qg_normal.py 从原行求 $R_b$。

三分量给 $R_a\wedge R_b=0$。置 $h_*=R_{a,0}/R_{b,0}$。按所有二元有理函数的分子与其 $D_0$ 导子取最大公因式来覆盖所有不变不可约因子，得 $R_{b,0}$ 分子的可能不变因子只有 $\Delta$，分母只有 $r,r+2$；$D_0h_*-(4+4r-4K-Y)h_*$ 分子只有 $p,r,r+2$。在上述任何 $\nu$ 的物理曲线上这些因子均非恒零。另一方面 $\lambda=o(a),z=O(\lambda^2)$。故 $a,b$ 赋值不同则较大者乘非零法向列不可能消去；两者同阶时，首系数的比值由 $R_a,R_b$ 定出，但物理对数速度恰要求刚算出的非零差恒零。由此排除全部 $q,g$ 共边，含 $\Lambda=0$。

## 单独 $g$ 成为单位

第一主面 $x=\sigma g/16$ 的全部积分为
$$
 k=-2+\theta x,\qquad u=2+(1-\theta)x,\qquad
 v=\theta x(2-x),\qquad \delta x=x(2-x),
 \qquad \theta\in\{0,1/2,1\}.
$$
这是已有有限特征首面同一组原行及同一匹配端的 Frobenius 分类。由 $\delta\log\epsilon=0,\delta\log\eta=-2$，有 $\eta=c(2-x)/x$。在 $x=2,\eta=0$ 端延续至 $\gamma>\beta$。记
$$
 m(\gamma)=\mu-\theta\beta-(1-\theta)\gamma .
$$
在下一次改变前 $M,J$ 的预测极阶是 $m(\gamma),\gamma$。这是因为 $zJ=(2\sigma+q)/g$ 取非零常数，而 $\delta\log[M\epsilon^{\mu-\beta}]=-2+\theta x$ 有积分 $c\eta(2-x)^{-\theta}$。于是 $a,q,b$ 的赋值分别为
$$
                 m-1,\qquad 2m-\gamma,\qquad 4m-3-\gamma.
$$
此处 $\gamma$ 仅在上述三个式子尚未变负的第一条新射线使用。可能出现的项均已列入正则图，$\lambda,z,\epsilon$ 仍消失。

匹配端的形状 $(k,u,v,x)=(-2+2\theta,4-2\theta,0,2)$。$\theta=1$ 无正形状特征值。$\theta=1/2$ 的形状特征值为 $1,-2,\sqrt2,-\sqrt2$，唯一正有理形状模态被原末行的一阶系数消去。$\theta=0$ 的三正形状共振可能更早出现，配套有限端点的 finite_Hzero_frobenius.py 对该处完全同一原场证明：写两个自由一阶模态为 $h,n$，自由三阶 $q$ 模态为 $d$，至十阶的特征零约化含 $12h+5n,n^3$，故两个更早模态都为零。这同时证明在仅 $q$ 成为单位时不可在此前跳离冻结点。于是可以应用前述有限扇的首次改变论证；也可以直接对下列可改变坐标连同形状做 Frobenius，保留每个正共振。

当 $\theta=1$，$m=\mu-\beta>1$，因此 $a$ 仍消失。另两支的 $a,q,b$ 可逐个或成对成为单位。三者不能全部成为单位，因为若 $\Lambda\ne0,\ q,g,a$ 都是单位，则 $b=\Lambda a^3 qg^2/\lambda$ 有极点，这违反作为第一条新射线的非负赋值；若 $\Lambda=0$，则 $b=0$。故仅须检查下表。$n$ 表示至该阶的特征零检查；形状谱中的无理共振不在 Puiseux 群内。

| $\theta$ | 单位坐标 | 末行结论 |
|---|---|---|
| $0$ | $b$ 或 $q,b$ | 十阶单位理想 |
| $0$ | $a$、$a,b$ 或 $q,a$ | 十二阶单位理想 |
| $1/2$ | $b,q,a$ 中的任意单项，或 $q,b$、$a,b$ | 九阶单位理想 |
| $1/2$ | $q,a$ | 十二阶单位理想 |
| $1$ | $b$ 或 $q,b$ | 九阶单位理想 |
| $0,1$ | $q$ | 下述两条精确内轨 |

有限端点正则场在 $q$ 单独成为单位时，从两个冻结点强迫 $x=r+2,\ r=-\sigma q$。$\theta=0$ 的 $(k,u,v)=(-2(1+r),r+4,-6r(r+2))$；$\theta=1$ 的 $(k,u,v)=(0,r+2,0)$。两条内轨属于前节同一混合积分面，分别是其参数 $p=0$ 和 $1/p=0$ 的边界。取一般 $r$，以 $P_0=g-g_{\mathrm{inner}}(r)$、$a$、$b$、$\lambda$ 为小量。因 $qg$ 是单位，$z=O(\lambda^2)$。前三形状和 $b$ 在 $C$ 至六次 $q$ 导数中有四个单位主元。将其用四条行消去后的三余式，不含纯 $P_0$ 项，因为全混合积分面是精确的。单独 $\lambda$ 的一次余量在任何 $P_0$ 上恒零，这来自该面上两项剖面的一阶物理修正恒等式 finite_mixed_variation.py；三形状的主元在两个端点的一般 $r$ 上保持可逆。

在 $r=1$ 上，剩余三行在 $aP_0,a^2$ 的系数列满秩二。记 $\Pi=-Ak_1+2Am+h_{12}$，两个二阶子式（各除以非零复常数）分别为
$$
\begin{array}{ll}
\theta=0:&
 \Pi-\dfrac{10438434608}{3655116625},\quad
 \Pi-\dfrac{737517687424}{254769476375},\\[2mm]
\theta=1:&
 \Pi-\dfrac{682721}{415728},\quad
 \Pi-\dfrac{10416577}{6367536}.
\end{array}
$$
两行各自的两个根不同，故任意剖面都有此秩。$\lambda=o(a)$，消去后余项为 $o(\max(|aP_0|,|a|^2))$。这与真实 $a\ne0$ 矛盾。fast_H_inner_frobenius.py、fast_mixed_axis_normal.py 分别从原行复算指标与两个内轨的二阶矩阵。

## 三个或更多方向的交会

剩余首面要保留 $\{q,a,b\},\{q,g,b\},\{g,a\},\{g,a,b\}$ 以及 $\Lambda=0$ 的 $\{q,g,a\}$。这些正是上面四个线性首阶函数的其余交集。若 $\Lambda\ne0$，四坐标不可能同时单位，由 $b=\Lambda a^3qg^2/\lambda$ 直接可见。若 $\Lambda=0$，三变量的交点要求 $\mu=3,\ \beta=2,\ \gamma=2$。

所有原速度与末行在 $z=\lambda=\epsilon=0$ 的 $905$ 个系数只依赖两个有效剖面。第一项是 $\Pi$。第二项可由原 $h_{22}$ 担任：将原剖面中除 $h_{12},h_{22}$ 外都置零，然后令 $h_{12}=\Pi,\ h_{22}=\Pi^2-19\Pi/24-4T_0$，其中
$$
 T_0=A^2k_1^2/4-A^2k_1m+A^2m^2-9Ah_{03}^2/4+
 3Ah_{04}/2+Ah_{12}k_1/4-Ah_{12}m/2+
 7Ak_1/96-7Am/48+h_{12}^2/4-19h_{12}/96-h_{22}/4+
 3h_{30}k_1/4-3h_{30}m/2 .
$$
fast_full_profile_reduction.py 逐系数检验此代换不变。原异常 $b$ 在代换前已作为独立几何变量提出。故在其余计算中可让两个有效剖面取任何复值。原理想始终按特征零、有理相位及其共轭计算。

在 $\delta s=2s$ 的统一递推中归一 $a_1$ 或 $g_1$ 为 $1$，该自由度来自参数 $s$ 的非零常数倍。令 $s_{\rm old}=\sigma s$ 后消去全部虚系数。$F_4$ 是 $c=u_2$ 的二次式，其最高系数非零常数。$F_5$ 被 $F_4$ 整除。保留 $b$ 的三种主面均可用 $F_6$ 的常数主元解 $b_6$；在 $\{g,a\}$ 面亦允许此量任意，故同时处理 $b=0$。$\{q,g,a\}$ 面的第二有效剖面在 $F_6$ 中的系数是 $-9q_2 g_1^2/8$。以该剖面乘 $q_2g_1^2$ 为未知量，亦得到常数主元。包含第一有效剖面时全部项允许以 $g_1\Pi$ 为自由变量。程序核对两次替换后所有单项仍然是多项式。在 $q_2g_1\ne0$ 的真实主面，这些变量更换可逆。

代回 $F_6$ 决定的自由量，并以 $F_4$ 除其余各 $F_n$，所得余式对 $c$ 均至多一次。对 $\{q,a,b\},\{q,g,b\}$ 保留至九阶，按 $q_2b_6$ 饱和后在有理数域计算单位理想。第三个 $\{g,a,b\}$ 面以原行及紧留数曲线分别处理零与非零 Euler 积分，并保留 $b=0$。[快特征首面的代数计算](../relative-poles/fast-face-ideals.md) · [含异常系数的 $gab$ 面](../relative-poles/fast-gab.md)

## $qga$ 首面及一般曲率纤维

在最后一个三重点，消元变量为 $c,d,Q,G,P$，其中 $Q,G$ 分别是旋转后的 $q_2,g_1$，$P$ 是第一个有效剖面与 $G$ 的乘积。第二剖面由六阶常数主元消去。保留的七条有理多项式的单项数依次为 $30,136,201,288,400,542,719$。在 $QG\ne0$ 的真实首面须区分两类 Euler 第一积分。
若第一积分为零，记 $E=16xty$ 为归一化第一积分的乘积量。欧氏射流递推给 $E_1=0$ 与
$$
4E_2=4P-32c-8d-64Q-9G+Gd .
$$
代入 $P=(32c+8d+64Q+9G-Gd)/4$，清除各行分母得到七条整系数关系。第一行在 $c$ 上为二次，首系数是非零常数。将其余六条关系以及各自乘 $c$ 的关系对第一行取伪余式，并约去整数内容，产生十二条次数至多一次的模板。若这些原行同时为零，则所有模板同时为零。所附证书把 1593 个模板的单项式倍数按整数权重相加，结果为一个 6658 位的正整数常数。展开这 1593 项乘积后共涉及 1660 个不同的单项式坐标，在 1661 个预定坐标中完整核对余式为零。这与所有模板同时为零矛盾。[整数复算](../../reproduction/relative-poles/qga_unit_identity.py) · [整数乘数](../../reproduction/relative-poles/qga-unit/index.json)

若第一积分非零，它在紧正规化上是非恒定亚纯函数 $y$。运动学及原行首先证明 $Z$ 的每个零点在 $y=0$ 上方，并在极点给 $\operatorname{ord}_\infty Z$ 的比较。除子次数随后迫使一处 $\operatorname{ord} Z/\operatorname{ord} y>1$ 的零点，最后的原行排除这一斜率。两类合并排除 $qga$ 首面。[Euler 第一积分的除子](../relative-poles/fast-qga-euler-divisor.md) · [大斜率零点](../relative-poles/qga-nonzero-euler-large-slope.md)

将快慢两种剪切、同阶剪切的定理及有限剪切定理联立，二维完整相面的一般 $z$ 纤维上，$J=L^2+M^2$ 在每一个复点均无极点。令 $K=\overline{\mathbb C(z)}$，取相面在 $K$ 上每一不可约分量的光滑射影模型。其全局正则函数属于 $K$，故 $J$ 代数于 $z$。这个结论容许 $L+iM,L-iM$ 分别有零极抵消，也容许实轴上相同曲率值对应不同的 $L,M$。[整体相位降维](../SPATIAL_DIMENSION_ONE.md)把这个关系代回原场方程。

[复现说明](../../reproduction/relative-poles/README.md)列出四个首面原行的数据与精确计算。
