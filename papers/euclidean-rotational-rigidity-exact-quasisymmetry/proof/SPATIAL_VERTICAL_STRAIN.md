# 三个独立构形强迫应变平方和降维，并排除全部快挠率极点

固定实横向剖面，在 $S=1$ 的变曲率实普通弧上，以 $X=d/ds$ 表示弧长导数。记 $L=w-p,\ M=z+m-\tau,\ J=L^2+M^2$，其中 $p=Xz/(2z)$。若 $z,w,M$ 代数独立，则 $J$ 代数于 $\mathbb C(z,w)$。因此在 $z\to\infty$、$w/z,M/z$ 具有独立留数的一般赋值处，$\tau'/z^2$ 没有极点。两项结论都允许实剖面取例外参数。

**已用的接触阶下界。** 整相位函数域 $F$ 在 $\mathbb C(z,w,M)$ 上有限。给基域赋 $t=1/z$ 的离散赋值，令 $W=w/z,\ Q=M/z$ 的留数代数独立。对它到 $F$ 的每个延拓均有
$$
                       \nu_t(t^2J)\ge3.                                      \tag{1}
$$
正则挠率导数在非退化剖面已排除，退化剖面的正则端点只余三阶。快极点在非退化剖面上的阶数必有 $\beta>1$，在此情形及所有退化快极点上，接触阶 $h=\nu_t(t^2J)$ 严格大于三。以上使用构形比的代数独立性，对每个共轭支均成立。[正则端点](SPATIAL_REGULAR_CONTACT.md) · [退化三阶端点](SPATIAL_CUBIC.md) · [快接触阶](SPATIAL_POLES.md) · [一阶极点的排除](SPATIAL_CRITICAL_FAST_EXCLUSION.md)

## 固定一般 $z,w$ 后的极点

在 $K=\overline{\mathbb C(z,w)}$ 上紧化 $F$ 的 $M$ 曲线，可任取复合域的一个分支。先证 $L$ 在有限 $M$ 处正则，而且 $M=\infty$ 时 $L=O(M), XM=O(M^2)$。记 $\xi$ 为局部参数，$P=-\operatorname{ord}_\xi L,\ B=-\operatorname{ord}_\xi(X\xi/\xi)$。有限 $M$ 处可令 $\xi^a=M-M_0(z,w)$，无穷远处可令 $\xi^a=1/M$。在系数域上的两个独立导数由
$$
 Xz=2z(w-L),\qquad Xw=A+w^2-z^2+2zM
$$
给出，各自取到代数扩张的唯一延拓。

若 $B>\max(P,-\operatorname{ord}_\xi M,0)$，取基面上一个一般的复点，局部在有限无分歧系数覆盖上用 $(z,w,\xi)$ 作解析坐标。运动方程 $dz/d\xi=Xz/X\xi,\ dw/d\xi=Xw/X\xi,\ ds/d\xi=1/X\xi$ 的右侧都全纯。因为 $X\xi$ 等于 $\xi^{1-B}$ 乘单位，$s-s_0$ 恰为 $\xi^B$ 乘单位。这给出有限复弧长的 Puiseux 解，$z$ 有限非零、$w$ 有限。[有限弧长定理](SPATIAL_AXIS.md#正则曲率值上挠率发散的阶数与留数)给出 $p,\tau$ 都有限，排除了 $L$ 或 $M$ 在这样的地方发散。这里无需形式系数级数的一致收敛假设。可在函数域的正规模型上沿该因子的一般点作上述坐标更换，代数函数在光滑开集上给收敛的解析芽。

在有限 $M$ 处反设 $P>0$，则余下 $B\le P$。导子 $\delta=X/L$ 保持赋值，因系数导子及 $\delta\xi/\xi$ 均正则。特别有 $X^jM=O(L^j)$。取 $c=\operatorname{res}(XL/L^2)$，原第一、第三行的最高组给出
$$
             \delta c=2c-3c^2,\qquad 4c^4-c^3+22c-8=0.
$$
常数根只能取 $0,2/3$，两者均不满足四次式。此处关于 $X^jM/L^j$ 的项在原方程中恒等相消。[逐项权界与四次式](../reproduction/proofs/spatial_dependent_phase.py)

在 $M=\infty$ 处若 $P>-\operatorname{ord}_\xi M$，同理只需看 $B\le P$，故 $X/L$ 保持赋值。按第一应变定尺度后 $Z=W=M_{\rm sh}=0,L_{\rm sh}=1$。$M/L$ 及其射影导数都消失，径向量 $r$ 正则，角量 $o,Y$ 的留数为零。有限曲率完整边界场给出上式的同一对方程，仍无解。于是 $P\le-\operatorname{ord}_\xi M$。如果 $B>-\operatorname{ord}_\xi M$，有限复弧长论证再次排除。否则 $X/M$ 保持赋值，特别 $XM/M^2$ 有限。[有限曲率边界](SPATIAL_FINITE_CURVATURE.md) · [径向与角边界复算](../reproduction/proofs/spatial_vertical_shapes.py)

## 每个纵向无穷远方向都满足 $L/M\to\pm i$

令 $n=[F:\mathbb C(z,w,M)]$，取乘以 $J$ 的特征多项式。由前节各处的极点界，第 $k$ 个非首系数 $b_k(z,w,M)$ 属于 $\mathbb C(z,w)[M]$，次数至多 $2k$。在 $\mathbb C(W)(t)[Q]$ 对 $t^2J$ 作同一计算。由 (1)，其第 $k$ 个系数作为 $Q$ 的多项式，每个单项系数的 $t$ 阶至少是 $3k$。$Q^{2k}$ 的系数恰是 $b_k$ 的 $M^{2k}$ 系数。令 $M\to\infty$，$J/M^2$ 的首一多项式的这些系数给出 $1+\ell^2$ 的方程，$\ell=\operatorname{res}(L/M)$。故对 $\mathbb C(z,w,\ell)$ 中每个 $z\to\infty,\ w/z$ 留数超越的赋值均有
$$
                              \nu_t(1+\ell^2)\ge3.                            \tag{2}
$$
这里及下文都把 $\nu_t(t)$ 归一为一。结论直接来自首一方程，若根的阶过小，最高次项唯一最低。

反设 $1+\ell^2\ne0$。以 $M=1$ 作瞬时射影尺度，由正则的 $X/M$ 恢复有限的径向、角向射流。达到边界时 $(Z,W,L_{\rm sh},M_{\rm sh})=(0,0,\ell,1)$；相容式及任意阶射影导数是同一齐次场的 $C,DC,\ldots$。当 $r\ne0$，从 $C$ 到 $D^6C$ 加上 $H(1+\ell^2)r=1$ 的特征零标准基给 $145\ell^2+117=0$，违反 (2)。[从齐次场生成理想并作确定性终检](../reproduction/proofs/spatial_vertical_shapes.py)

若 $r=0$，取 $b=1/\sqrt{1+\ell^2},\ a=\ell b,\ \Omega=ob,\ \partial=b\,\operatorname{res}(X/M)$，并置 $g=\Omega+2b,\ h_1=\partial g$。原冻结恒等式和 $C$ 给出
$$
 \partial a=-\Omega b,\quad\partial b=\Omega a,\quad\partial h_1=0,\quad
 h_1^2-a(6b+5g)h_1+(g^2-2)(4+gb-6b^2)=0.
$$
另有 $a^2+b^2=1,\ \partial z=-2za,\ \partial w=2zb$。这组公式允许复值。设 $K_c=\ker\partial$，其超越次数至多一，因 $\partial w\ne0$ 而留数域在 $\mathbb C(z,w)$ 上有限。若 $h_1\ne0$，则 $g$ 在 $K_c$ 上超越，两条代数关系使 $a,b$ 代数于 $K_c(g)$。在代数闭常数域上取 $g$ 的一个极点，$h_1\,db/dg=a(g-2b)$。若 $b$ 有限，其导数趋零，故 $a\to0,b\to\pm1$，约束中 $g^3b$ 独占最高阶。如果 $b$ 发散，按 $b$ 对 $g$ 的极阶比较，代数约束强迫 $b\sim g/6$；此时微分方程左边有限，右边有二阶极点。故 $h_1=0,\ g\in K_c$。若 $g^2\ne2$，则 $b$ 在 $K_c$ 上代数，$a,b$ 均为导子常数。由 $\partial a=0$ 得 $\Omega=0$，原约束遂给 $b^2=1$，违反 (2)。若 $g^2=2,\Omega=0$，则 $b^2=1/2$ 也违反 (2)。[冻结场的恒等式](../reproduction/proofs/spatial_finite_curvature.py)

余下 $g^2=2,\Omega\ne0$。令 $\lambda=\Omega/z,\ w_0=w+2a/\lambda$。直接求导知二者都在 $K_c$，并有
$$
 (w-w_0)^2+(z-g/\lambda)^2=4/\lambda^2,\qquad
                      1+\ell^2=4/(\lambda z-g)^2 .
$$
若 $\lambda\in\mathbb C^\times$，后式在 (2) 的赋值中恰有二阶。否则 $\lambda,w_0$ 属于某条参数曲线的函数域，$z$ 在其上超越，上式的光滑圆锥曲线给出 $z,w$ 的全部关系。取参数曲线上 $\lambda$ 的一个零点，再取独立的 $W=w/z$。以 $b_0=\lambda w_0,\ Z_0=\lambda z$ 记
$$
                       (WZ_0-b_0)^2+(Z_0-g)^2=4.
$$
若 $b_0$ 有限，特化后的二次式至少有一个非零有限根，因两根同零要求 $Wb_0+g=0$ 和 $b_0^2+g^2=4$ 同时成立。取其上方的分支；当原圆锥曲线经过坐标原点时，去掉恒等于零的假根即可。于是 $z\to\infty$，但 $4/(Z_0-g)^2$ 不可能有正消失阶。若 $b_0$ 发散，则 $Z_0\sim b_0/(W\pm i)$；$z=Z_0/\lambda$ 的极阶大于 $Z_0$，后式的归一消失阶小于二。两者均违背 (2)，所以每个纵向极点都有 $\ell^2=-1$。特别地 $\deg_M b_k<2k$。

## 最高纵向系数沿斜线无极点

把所有 $b_k$ 的系数的分母通分为 $G(z,w)$。除 $z=0$ 外，只要 $G$ 有不可去的素因子 $G_0$，原多项式在 $G_0=0$ 的泛点、一般有限 $M$ 处至少有一个系数有极点。故某扩张赋值上 $J$ 以及 $L$ 有极点。取 $x=1/L,\ \xi=xz,\ W_{\rm sh}=xw,\ L_{\rm sh}=1,\ M_{\rm sh}=xM$，并在下文记 $J_{\rm sh}=1+M_{\rm sh}^2$。在这个边界点 $\xi=W_{\rm sh}=M_{\rm sh}=0,\ J_{\rm sh}=1$。以下说明这里的三个角变量有界，推论适用于复支以及有分歧的相位。

反设角变量有极点，按权 $1,1,2$ 选快尺度 $\epsilon$ 使归一化的 $R,O,Y_f$ 有限，且至少一个为单位。在 $J_{\rm sh}\ne0$ 图，完整约束的角权有界，系数在有限原曲率、$\xi=0$ 处正则，边界逐项等于齐次约束。记 $C_j$ 为归一化前的冻结约束。用 $\epsilon^{4+j}C_j$ 得最高式 $Y_f^2+4R^4=0$。消去最高权的组合是 $C_j+(6+2j)r C_{j-1},\ 1\le j\le4$。其消去最高权的恒等式先在稠密的 $\xi\ne0$ 成立，遂在这里的正则环中成立。若 $R=0$，第一组合的下一权为 $O^4$，矛盾。否则归一 $R=1$，取 $Y_f=-2i$，另一符号共轭。四个组合下一权关于 $O$ 的最大公因式恰为 $O-i$。在此直线态，快平移的首次变分对每个非零 $\xi$ 及每个原曲率均可解。具体地，令 $\widehat C_j=\epsilon^{4+j}C_j$，$G_j=(\widehat C_{j+1}+(8+2j)R\widehat C_j)/\epsilon$。在 $\epsilon=0$ 上，$\widehat C_0,G_0,G_1$ 都在直线态恒零，正则延拓保持此式。在 $\xi=\epsilon=0$，前两个方程对 $Y_f,O$ 的三角主元为 $-4i,64i$。解出这两量之后，$G_1$ 的 $\epsilon$ 系数是 $12(L_{\rm sh}-iM_{\rm sh})^2=12$。所得余量为 $\epsilon$ 乘单位，不能为零。这一步也容许 $\xi$ 比 $\epsilon$ 的任意固定整数次幂大。[完整场的边界正则性](SPATIAL_FINITE_CURVATURE.md) · [任意冻结曲率的一次变分](SPATIAL_POLES.md#下一阶排除非零平方和的快平移) · [该点的四式与两个主元](../reproduction/proofs/spatial_vertical_shapes.py)

现在 $X/L$ 在普通射影图上是正则向量场。把 $J$ 的首一方程乘 $Gx^{2n}$，则最高项为 $GJ_{\rm sh}^n$，其余每项含 $x^{2k-j}$，其中 $j=\deg$ 表示相应的单项 $M^j$，且 $j<2k$。因此相位闭包在此图的所有 $x=0,\ J_{\rm sh}\ne0$ 点都映入 $G(z,w)=0$。相位闭包的理想在正则向量场下不变，因原实际相位稠密；$x=0$ 也不变，因为 $(X/L)x$ 是 $x$ 乘正则函数。可以在 $G_0$ 的一般点排除其他因子，故经过此点的边界轨道始终满足 $G_0=0$。原坐标在边界上的速度为 $((X/L)z,(X/L)w)=(-2z,2zM_{\rm sh})=(-2z,0)$。由 $z\ne0$，不可约 $G_0$ 在其泛点必须满足 $\partial_z G_0=0$，因此只能依赖 $w$。这足以证明 $b_k$ 的每个系数在 $w-\sigma z=a,\ a\in\mathbb C,\ \sigma^2=-1$ 的泛点正则。此推论不需判断水平直线本身能否为分母。

## 纵向应变平方和没有正极阶

取所有 $M=\infty$ 分支上 $J$ 对 $M$ 的增长幂的最大值 $s_*$。若 $s_*>0$，选取达到它的一支，记 $s=s_*,\ \sigma=\operatorname{res}(L/M)$。由前文 $s<2,\ \sigma^2=-1$。写
$$
 n_1=L-\sigma M\sim f M^d,\qquad d=s-1\in(-1,1),\qquad J\sim2\sigma f M^s .
$$
令 $\delta=X/(\sigma M),\ k=XM/(\sigma M^2),\ u=\delta n_1/n_1,\ v=\delta k$，三者均有界。曲率、剪切上的留数导子为 $-2z\partial_z$，偏导固定 $H_0=w-\sigma z$。故
$$
                         -2z\,\partial_z\log f=\bar u-d\bar k.                \tag{3}
$$

以下从原物理行决定这两个留数。取 $E=1/M,\ N=n_1/M,\ H=1/(Mn_1)$，它们均趋零且 $NH=E^2$。三者的对数速度依次为 $-k,u-k,-u-k$。在证书中先将原物理射流 $L^{(j)}$ 全部换为 $\sigma M^{(j)}+n_1^{(j)}$。第 $j$ 个 $M$ 射流除以 $\sigma^j M^{j+1}$ 后，依次为
$$
  1,\ k,\ v+2k^2,\ \delta v+7kv+6k^3.
$$
第 $j$ 个 $n_1$ 射流除以 $\sigma^j n_1 M^j$ 后，依次为
$$
 1,\ u,\ \delta u+u(u+k),\
 \delta^2u+3(u+k)\delta u+uv+(u+2k)u(u+k).
$$
三行 $D,F,T$ 分别除以 $n_1M^3,n_1M^4,n_1M^6$，原行每个单项在 $E,N,H$ 上指数非负。用 $D$ 解 $\delta u$，求其导数后用 $F$ 解 $\delta v$。这两个主元在原点均为单位。余下 $T$ 在整个 $E=0$ 上恒为零。为核实这一点，可以分别置 $E=N=0$ 而保留任意 $H$，以及置 $E=H=0$ 而保留任意 $N$。在每支上用 $D,\delta D,F$ 顺序消去 $\delta u,\delta^2u,\delta v$ 后完整的 $T$ 分子恒零。这是两个整多项式恒等式；因 $(E)$ 的商满足 $NH=0$ 而约化，余量可在两主元已求逆的局部环内除以 $E$。[两支的完整计算与一阶导子](../reproduction/proofs/spatial_vertical_transport.py)

现在用 $k,u,v$ 表示留数，置 $b=k+u$。中心导子为
$$
 \delta k=v,\quad \delta b=b(2-k-b),\quad
 \delta v=-2bk^2-2bk-2bv+4b-2k^3-4k^2-4kv-2v .
$$
在中心 $T/E=64\sigma z P$，其中
$$
 P=b^2k^2+b^2k+b^2v-2b^2+4bk^2-6bk+2bv+8b
       +k^4-2k^3+2k^2v-22k^2-kv-20k+v^2-16v+16.
$$
沿流有 $P=\delta P=\delta^2P=0$。三个有理多项式在 $\mathbb Q[v,k,b]$ 上的精确标准基是零维的，故三坐标均为复常数。由中心导子得 $v=0$，并且 $b=0$ 或 $2-k$。代回 $P,\delta v$ 对 $k$ 的首一最大公因式依次是 $k+2,1$，唯一可能为 $k=-2,u=2$。由 (3)，$f=z^{-s}C(H_0)$，其中 $C$ 代数于 $\mathbb C(H_0)$ 且非零。这也可通过微分 $f z^s$ 的首一最小多项式得到。所有域扩张取可分扩张。[特征零有限性和两次最大公因式](../reproduction/proofs/spatial_vertical_transport.py)

将 $b_k=\sum_j b_{kj}M^j$ 展开，最大纵向幂的定义给 $j\le sk$。由 (1)，在每个 $t=1/z,\ w/z=W$ 一般赋值处
$$
                           \nu_t(b_{kj})\ge k+j.
$$
这是把 $t^{2k}b_k(z,w,Q/t)$ 的 $Q^j$ 系数与 $3k$ 比较。对 $J/M^s$ 取 $M=\infty$ 的留数，得到 $2\sigma f$ 的首一方程，第 $k$ 个非首系数为 $b_{k,sk}$，若 $sk$ 非整数则为零。因此 $f$ 在每个 $H_0=a$ 的泛点及所有代数提升上正则，且在所有一般的 $z\to\infty,\ w/z=W$ 处有 $\nu_t(f)\ge1+s$。在 $H_0$ 的紧代数曲线上，$C$ 遂无有限极点。在它的每个无穷远点添入独立的 $W$，令 $z=H_0/(W-\sigma)$，再延拓到全系数域，可知 $\nu_t(C)=\nu_t(fz^s)\ge1$。一个既无极点又在此处为零的函数只能恒为零，矛盾。于是 $s_*\le0$。

综上，$J$ 在 $K$ 上的整条紧 $M$ 曲线处处无极点，因此在 $F$ 内代数于 $\mathbb C(z,w)$。

## 排除快极点

反设一般无穷远赋值处有阶数 $\beta>0$ 的快挠率极点，令 $e=t^\beta$，逐点冻结 $t,e$，用点表示 $teX$。置 $Z=tz,\ W_f=tw,\ L_f=tL,\ M_f=tM,\ J_f=t^2J$。两项构形速度是
$$
 \dot Z=2e Z(W_f-L_f),\qquad
 \dot W_f=e(At^2+W_f^2-Z^2+2ZM_f).
$$
它们和各自的二阶快导数均为 $O(e)$，因为 $L_f,M_f$ 及其一阶快射流正则。已证 $J$ 代数于 $\mathbb C(z,w)$，在一般的 $W_f/Z$ 和 $t/Z$ 处可作带代数系数的 Puiseux 展开。其首项是 $(t/Z)^\alpha$ 乘剪切比的非零函数。因此 $J_f$ 对 $Z,W_f$ 的一、二阶偏导数除以 $J_f$ 均正则。链式法则给出 $\ddot J_f=O(eJ_f)$。

快归一化物理行 $D$ 的最高组是 $-8\ddot J_f$。其余组都带至少一个 $e$。取 $\sigma^2=-1$ 使 $M_f-\sigma L_f$ 的阶为 $h=\nu_t(J_f)>3$；它和它的各阶快射流均为 $O(J_f)$，因为快导子保赋值且另一特征分量为单位。在余下的每个权组中用 $\sigma L_f^{(j)}$ 替代 $M_f^{(j)}$，总误差为 $O(eJ_f)=o(et^3)$。纯特征权组中 $t^3 e$ 的系数为 $-\operatorname{res}(\dot L_f)/Z\ne0$，这是快挠率定义与运动学的直接推论。另一候选组 $t^2e^2$ 在 $\eta\ne0$ 时因 $\beta>1$ 严格更小，在 $\eta=0$ 时整个 $t^2$ 组恒零。其余纯特征组都严格小于 $et^3$。因此 $D$ 有不可抵消的 $et^3$ 首项，与 $D=0$ 矛盾。[原物理行的权界及纯特征系数](SPATIAL_POLES.md#快挠率的确切接触阶与首项系数)

这排除了三个构形独立时的一切快挠率极点。对非退化剖面，合并正则端点的排除立即得到 $z,w,\tau$ 代数相关。退化剖面的三构形候选也就只能有三阶正则接触。此时因 $J$ 代数于 $z,w$，射影三阶强迫 $s$ 代数于单独的剪切比 $W/x$。进一步代回端点原行，全部实参数均被排除，故三个构形在每个固定实剖面上代数相关。[全参数三阶端点定理](SPATIAL_CUBIC_SHEAR.md)
