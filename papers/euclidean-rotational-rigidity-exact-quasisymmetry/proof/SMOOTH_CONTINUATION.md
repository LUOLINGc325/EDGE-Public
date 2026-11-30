# 光滑准对称平衡中局部欧氏旋转的全域延拓

在[本文的平衡假设](../paper.md)的全部假设下，令 $H=N\partial_\theta+M\partial_\zeta$ 是正则区上的本原准对称生成元。若它在任一非空开片等于某个欧氏刚体场 $K$，则 $K$ 是一个旋转，整个实心环体、磁场及压强均保持这一旋转。特别地，若[八阶空间判据](SPATIAL_RIGIDITY.md)的秩在任一正则点达到 472，就已有这样的开片。由此，真正三维候选的全部 472 阶子式必须在**整个体积**上恒为零。这一必要条件也适用于只假设光滑的平衡。此处的延拓准则以最大秩或已有开片为充分条件。

## 磁场与压强的联合方程

写 $P=\mu_0p,\ E=|B|^2,\ j=\operatorname{curl}B$。由[空间判据的物理接口](SPATIAL_RIGIDITY.md)，$H$ 保持体积、$B$ 和 $B^\flat$，因而也保持 $j$，而 $[B,j]=0$ 来自力平衡。在 $H,B$ 独立的闭薄壳附近，将 $j$ 在 $B,H$ 中展开，其系数沿 $B$ 不变。无理磁面的稠密性和系数的光滑性说明这两个系数都是压强的函数。于是可写
$$
j=a(P)B+\gamma(P)H
 =aB+W/E,\qquad W=c(P)B+B\times\nabla P=\gamma E H,\qquad c=\gamma B^\flat(H).
$$
这里 $B^\flat(H)=NI+MG$ 是面函数，$\gamma$ 由 $j\times B=\nabla P\ne0$ 保证非零。特别是 $WE=0$。

对同一个空间刚体场 $K$ 置 $r=KP,\ u=[K,B],\ U=u+rB/E,\ g=B\cdot U$。Killing 场的李导数与欧氏旋度、叉积和升降指标可交换，故
$$
 KE=2g-2r,\qquad Br=-U\cdot\nabla P,\qquad
 |\operatorname{div}U|+|\operatorname{curl}U|\le C(|U|+|r|).
 \tag{1}
$$
为核验导数阶数，令 $A=a+c/E$，对 $j=AB+B\times\nabla P/E$ 求李导数。$\operatorname{curl}u$ 中唯一的 $\nabla r$ 项是 $B\times\nabla r/E$，恰与 $\operatorname{curl}(rB/E)$ 中的 $\nabla r\times B/E$ 相消。其余各项仅含 $u,r,KE$。散度等于 $Br/E-r\,BE/E^2$。另对 $WE=0$ 求李导数得到
$$
 D=2W+B\times\nabla E,\qquad
 Dr=2Wg+(c'rB+cu+u\times\nabla P)\cdot\nabla E,\qquad DP=c\,BE .
 \tag{2}
$$
式中 $Bf$ 表示沿 $B$ 对 $f$ 求导。

## 薄壳上的一阶加权估计

设 $t$ 为任一光滑定义函数，在紧致正则界面上为零，待延拓侧为 $t>0$。对紧支于 $0<t<\epsilon$ 的向量场 $F$，记 $\|F\|_\tau=\|t^{-\tau}F\|_2$。充分小的 $\epsilon$ 与充分大的 $\tau$ 满足
$$
 {\cal A}_\tau(F):=\sqrt{\tau}\|F/t\|_\tau+
 \tau^{-1/2}\|\nabla F\|_\tau
 \ \le C\big(\|\operatorname{div}F\|_\tau+\|\operatorname{curl}F\|_\tau\big).
 \tag{3}
$$
常数在缩薄环壳时保持有界。给出一个只用分部积分的一阶证明。将欧氏向量写作一形式，置 $\mathscr D=d+d^*$，其一形式上的输出范数正是散度、旋度的平方和。令 $c(v)$ 表示外乘 $v^\flat$ 减去内乘 $v$。沿 $\nabla t/|\nabla t|^2$ 用法向流识别各层，在环境笛卡尔标架中，左乘 $-c(n)/|\nabla t|$ 后的 $\mathscr D$ 写作 $\partial_t+A(t)+C_0(t)$。这里取固定磁面的固定光滑测度作内积，$A$ 是切向一阶算子的形式自伴部分，$C_0$ 是一致有界的零阶算子。确实，对切方向的主系数是 $-c(n)c(v)/|\nabla t|$，它是反对称矩阵，所以这次自伴化只改变零阶项。切向主符号的平方为正的标量二次型，分部积分给出一致估计
$$
\|\nabla_{\rm tan}w\|\le C(\|Aw\|+\|w\|),\qquad
\|A'w\|\le C(\|\nabla_{\rm tan}w\|+\|w\|).
$$
不同层的体积密度在该紧壳上与所选固定测度一致可比。

取 $w=t^{-\tau}F$。对 $\partial_t+A+\tau/t$ 平方并在 $t$ 上分部积分，得到
$$
\|w_t\|^2+\|(A+\tau/t)w\|^2+
\tau\|w/t\|^2-\int\langle w,A'w\rangle\,dt .
$$
误差绝对值至多为 $\tfrac12\|(A+\tau/t)w\|^2+C\|w\|^2+C\tau\int |w|^2/t$，最后一项至多是 $C\epsilon\tau\|w/t\|^2$。先缩薄环壳即可吸收，包括 $C_0w$ 的影响。再用切向椭圆估计及 $t^{-\tau}\partial_tF=w_t+\tau w/t$ 得 (3)。

局部也可取 $\Phi=-s+L s^2$ 和权 $\exp(\tau\Phi)$，其中 $s$ 是光滑坐标。在同一恒等式中 $\tau/t$ 换为 $-\tau\Phi'$，正项换为 $\tau\Phi''\|w\|^2$。先取 $2L$ 大于切向误差系数，再缩小邻域使 $|\Phi'|\le2$，得到 $\sqrt{\tau}\|F\|_{\Phi}+\tau^{-1/2}\|\nabla F\|_{\Phi}\le C\|\mathscr D F\|_{\Phi}$。所有带截断的估计都只用于紧支函数。

## 从开片得到完整磁面

先取与已知开片相交的无理磁面，并取一小段非共振环壳。若 (1) 的零解区的空球在 $y$ 接触 $(U,r)$ 的相对支集，且 $B(y)$ 横截该球面，则可越过接触点延拓零解。取切点为原点、球内侧为小 $x_1$ 的坐标，令 $s=x_1+A|x'|^2$，$A$ 大于球面在此处的二次界。于是支集在小邻域内除原点外有 $s>0$，局部权 $\Phi=-s+Ls^2$ 在这里严格小于零。又 $|B\Phi|$ 有正下界，对 $Br$ 分部积分可得 $\tau\|r\|_\Phi\le C\|Br\|_\Phi$。联合 (1) 与局部一阶估计吸收 $U,r$。邻域截断导数在支集上的权指数至多 $-\delta<0$，取 $\tau\to\infty$ 即得接触点附近恒零。

因此相对支集 $S$ 的每个空球法向都垂直于接触点的 $B$。沿 $x'=\pm B(x)$，以当前最近点 $y\in S$ 比较距离平方的右上导数，得 $D^+\operatorname{dist}(x,S)^2\le 2\operatorname{Lip}(B)\operatorname{dist}(x,S)^2$。在壳内局部使用这个不等式，得到 $S$ 沿磁力线双向不变。在无理磁面上，开片便扩展到整面。再按磁面连续性填入有理面，得到一个完整环壳。在此壳上 $[K,B]=KP=0$。$K-H$ 在原开片为零，与 $B$ 对易，因此相同的稠密轨道论证给出 $K=H$。紧致磁面排除平移和带轴向位移的螺旋运动，故 $K$ 为非零旋转，周期归一化为 $2\pi$。

## 穿过任意一张正则边缘磁面

设 $T$ 为这个旋转环壳向任一侧延伸时遇到的正则边缘。在已知侧以 $K=\partial_\phi$ 取圆柱坐标 $(R,\phi,Z)$。因为磁场和电流均切于等压面，且磁场无散，有
$$
 RB_\phi=L(P),\qquad (B_R,B_Z)=d(P)(-P_Z,P_R)/R .
$$
两个光滑面函数延至 $T$。嵌入的旋转环面避开旋转轴。若 $L(T)=0$，磁力线全是子午闭圈，与题设的非零 Boozer 环向绕行矛盾。若 $d(T)=0$，该面上的力平衡给出 $1=-LL'/R^2$，但 $R$ 在闭环面上变化。这保证 $H=K$ 与 $B$ 在 $T$ 上独立，$c(T)=\gamma B^\flat(K)=\gamma L(T)\ne0$，可将 (1)–(2) 用到待延拓一侧。取 $t=\pm(P-P|_T)>0$。

**当 $E$ 在 $T$ 上恒定时。** 写 $dE=e\,dP$ 于 $T$。若 $e\equiv-2$，则 $(B\cdot\nabla)B=\nabla(P+E/2)=0$ 在整张紧致 $T$ 上成立，非零完整磁力线将是欧氏直线，这是不可能的。取 $\chi=M\theta-N\zeta$ 并用 Bézout 恒等式补成周期角 $(\chi,\eta)$。$E=E(P,\chi)$。在每张充分近的面上，可选一条 $\chi=\chi_*$ 的极值圆使 $|2+E_P(P,\chi_*)|\ge\delta>0$。事实上，$(E-E(T))/(P-P(T))$ 和 $E_P$ 均一致趋于 $e(\chi)$；选择 $e$ 的最大值、最小值中与 $-2$ 相异的一个，再取前一割商的相应极值。整面等场强时同样适用。

在这整条圆上 $dE=E_P\,dP$，故 (1) 给出准确的零阶式
$$
(2+E_P)\,r=2 B\cdot U .
\tag{4}
$$
例如在[精确基态](LINEAR_RIGIDITY.md)取空间刚体场 $K=(1,-z,y)$，于笛卡尔点 $(3/4,1/2,0)$ 代入，分别得 $E_P=-1016/507,\ r=45/8,\ 2g=-15/676$，两边严格相等。这里 $K$ 确实改变压强。
每条磁力线在一致有界的时间内经过此圆，因为 $B\chi=(M\iota-N)/J$ 一致远离零。以 $\chi$ 为参数的 Boozer 磁力线在另一个角上只是平移。用 $Br=-U\cdot\nabla P$ 积分并用一维迹不等式，对每张面都有
$$
\|r\|_{2,T_P}\le C\left(\|U\|_{2,T_P}+
  \sqrt{\|U\|_{2,T_P}\,\|\partial_\chi U\|_{2,T_P}}\right).
\tag{5}
$$
迹估计在固定 $\chi$ 对另一角先取 $L^2$，再用一维微积分控制其关于 $\chi$ 的上确界；常数与极值圆的位置和重数无关。这里没有对 $\chi_*(P)$ 求导。

令 $F=\xi(t)U,\ q=\xi(t)r$。式 (4)–(5) 同样适用，因为 $B\xi=0$。逐层加权并由 Cauchy–Schwarz 得
$$
\|q\|_\tau\le C(\|F\|_\tau+
\sqrt{\|F\|_\tau\|\nabla F\|_\tau})
\le C(\epsilon/\sqrt\tau+\sqrt\epsilon){\cal A}_\tau(F).
$$
将 (1) 代入 (3)，先缩小 $\epsilon$ 即可吸收右端，只余 $C\||\nabla\xi|U\|_\tau$。固定 $\tau$ 后撤去靠近 $t=0$ 的截断，由已知侧恒零和两侧光滑，所有内截断误差均消失。外截断导数支于 $t\ge b>0$，误差至多为 $C b^{-\tau}$。再令 $\tau\to\infty$，得 $0<t<b$ 的整壳恒零。这个次序允许任意光滑平坦余项。

**当 $E$ 在 $T$ 上变化时。** $B$ 的子午分量处处非零，故 $Dt=\pm c\,BE$ 在 $T$ 的一段子午弧上非零。取光滑子午周期函数 $h$，把它的两个临界点都放在该弧内，可用圆周微分同胚拉回余弦实现。沿 $K$ 轨道取常值，再光滑延至薄壳。取 $\Phi=-\log t+h=-\log(t e^{-h})$、$X_1=B,\ X_2=tD$，则 $X_1\Phi=Bh,\ X_2\Phi=-Dt+tDh$ 光滑到 $T$ 且不同时为零。设 $V=(X_1\Phi)X_1+(X_2\Phi)X_2$，于是 $V\Phi\ge\delta>0$ 且散度有界。分部积分得 $\tau\|q\|_\Phi\le C\|Vq\|_\Phi$。式 (1)–(2) 在右端最多引入 $F,q$ 和 $t\nabla F$。以 $t e^{-h}$ 为定义函数使用 (3)，即可吸收这些项：$\tau^{-1}\|t\nabla F\|_\Phi\le C\epsilon\tau^{-1/2}{\cal A}_\tau(F)$。截断产生的项限于内、外边缘，与前段相同，外截断上 $\Phi$ 有有限上界。这同样给出待延拓侧完整薄壳上的 $U=r=0$。

最后，已知 $K$ 保持新壳的 $B,P$，也保持 $E,J=(G+\iota I)/E$。所以 $K$ 的两个 Boozer 角分量沿直线场 $\iota\partial_\theta+\partial_\zeta$ 不变，在各无理面上为常数，再由连续性覆盖有理面。周期 $2\pi$ 使这些常数为整数，故与已知侧相同，即 $K=H$。旋转区在任一方向都无法止于正则面。到达磁轴和外边界时，由光滑性可延拓 $[K,B]=KP=0$，由各嵌入紧磁面在旋转下不变可知整个闭域不变。

这一结论排除了将对称的光滑平衡与另一层真正三维的准对称平衡沿正则磁面拼接的路线，包括所有阶径向导数能匹配的拼接。余下的总障碍是从未经对称假设的平衡中导出第一个局部旋转开片，或构造在整个体积内都避开最大秩的嵌入平衡。只涉及整层等场强的已发表解析旋转定理使用更强的场强条件；这里允许每个足够靠近界面的外磁面都有磁镜。[解析等场强平衡的对称定理](https://arxiv.org/html/2606.13462v1#S1.Thmtheorem1)
