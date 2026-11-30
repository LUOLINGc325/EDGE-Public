# 四阶横向旋度排除有限非零曲率处挠率有界的剪切极点

设 $S=1$，固定任意实剖面，非恒曲率磁轴的完整相位域在 $z=1/(4\kappa^2)$ 上代数。其光滑紧化上不存在这样的点：$z\to Z\in\mathbb C^\times$，剪切 $w$ 有极而挠率 $\tau$ 有界。这里使用了四阶横向嵌入的原始欧氏旋度条件，此条件对每个光滑平衡均为必要条件。[一维相位](SPATIAL_DIMENSION_ONE.md) · [前三阶的有限剪切分类](SPATIAL_CURVE_FINITE_SHEAR.md)

令 $L=w-p,\ M=z+m-\tau,\ J=L^2+M^2,\ p=(Xz)/(2z),\ X=d/ds$。由该结论，$J$ 的极点只能在 $z=0$，且有除子不等式
$$
                (J)_\infty\le (z)_0,\qquad (zJ)_\infty\le(z)_\infty .
$$
在有限非零 $z$，余下的无界剪切必与挠率同为极点，且某一符号 $\sigma^2=-1$ 给出 $L-\sigma M=O(1/w)$，故 $J$ 有界。有限剪切处的正则性、$z=0$ 的 $zJ$ 有界及 $z=\infty$ 的 $J$ 有界已有独立证明。[有限共同极点](SPATIAL_CURVE_POLAR_PROJECTIONS.md) · [零纤维](SPATIAL_CURVE_ZERO_NORM.md) · [无穷纤维](SPATIAL_CURVE_STRAIN_NORM.md)

## 原始横向方程及其新增的一阶

取磁场强度横坐标 $\xi=|B|^2-1$ 及局部横坐标 $v$。在沿轴的 Frenet 标架中记嵌入相对轴的位移为 $F$，其一次项为 $(0,a\xi,(w\xi+v)/a)$，其中 $a=\sqrt z$。令 $E_s$ 为轴加位移的 $s$ 导数。物理场为 $B=cE_s+\Phi_v F_\xi-\Phi_\xi F_v$。$c,k,\lambda,\partial_\Phi p_{\rm plasma}$ 等均由商盘数据按原方程给定。待消失的各阶旋度是
$$
 \big[B_\xi\cdot F_v-B_v\cdot F_\xi - k_\Phi c-\partial_\Phi p_{\rm plasma}\big]_{j-1}.
$$
将其中 $\xi^l v^b$ 的系数写为 $R_{j,lb}$（$l+b=j-1$）。下文取三个系数时，中间两位下标以逗号分开。

对每个 $j$，设低阶位移已知。先加 $j$ 次切向项以满足磁场一形式在 $\xi\partial_\xi+v\partial_v$ 上的条件；其系数主元为 $j$。再加法向项以满足 $B\cdot E_s=k$，其主元为 $-2\kappa=-1/a$。体积条件确定副法向项对 $v$ 的导数，剩余 $\xi^j/a$ 的任意系数由旋度的 $\xi^{j-2}v$ 槽唯一确定，主元为 $j(j-1)/z$。这些主元在所考察的 $Z\ne0$ 处均可逆。实际嵌入必给出同一递推，剩余旋度槽也必须为零。

在 $j=4$ 需要五次磁通和原剖面的 $k_2,\partial^2_\Phi p_{\rm plasma}$。三次的 $k$ 或更高的压强导数在这一槽没有贡献，因为 $\Phi$ 从横向二次开始。六个五次磁通系数均在计算中保留。递推直接沿用前三阶的嵌入、力平衡和体积公式。[物理旋度递推](../reproduction/proofs/orthogonal_axis_certificate.py) · [非圆轴横向递推的推导](AXIS_PROFILE_DETERMINACY.md)

## 有限剪切极点的恒等式

在拟排除的点，既有分类给 $y=Z/w$ 为真正的局部参数、$p=O(y)$、$\tau$ 正则。取 $a_0^2=Z$，写
$$
  a=a_0(1+a_2y^2+\cdots+a_5 y^5+O(y^6)),\quad
  \tau=T_0+T_1 y+\cdots+T_5y^5+O(y^6).
$$
由 $Xw=w^2+A+z^2+2z(m-\tau)$ 有 $Xy=-Z-(A+z^2+2z(m-\tau))y^2/Z$。故 $Xa=ap$ 给出上式没有一次项。记
$$
 D_*=[y^{-2}]R_{2,1,0},\qquad V_*=[y^{-4}]R_{3,0,2},\qquad
 U_*=[y^{-10}]R_{4,3,0}.
$$
在有理系数 Laurent 环中，以 $a_0a_0^{-1}=1$ 为唯一的系数关系，原旋度给出
$$
 \begin{aligned}
 V_*-a_0^2D_* &=16a_0^8(14T_0-51a_0^2-27m),\\
 U_* &=92160a_0^{20}+2016a_0^{18}(14T_0-51a_0^2-27m).
 \end{aligned}
$$
每个剖面和每个未指定局部系数都是独立变量。相减即得
$$
 U_*-126a_0^{10}(V_*-a_0^2D_*)=92160a_0^{20}\ne0 .
$$
真实平衡要求三个系数全零，矛盾。截断运算逐项传播绝对精度；乘法用两项“第一因子余项阶加第二因子赋值”中的较小者，微分使余项阶降一。因此高于已写阶的任意 Puiseux 系数不能改变这三个系数。[全参数恒等式和圆平衡核验](../reproduction/proofs/spatial_curve_fourth_finite_shear.py)

另用精确轴对称平衡 $\Phi=(R^2-1)^2+Z_{\rm cyl}^2,\ I^2=1-4\Phi,\ \partial_\Phi p_{\rm plasma}=-8$ 校验新增横向阶。取 $u=R^2-1$，得到 $|B|^2=16u^2+(1-4u^2)/(1+u)$。在 $\xi=|B|^2-1$ 中反演 $u$，按 $\Phi=u^2+4(\partial_u |B|^2)^2v^2$ 直接读取五次磁通。核验入口将这些独立系数代回递推，全部四阶旋度槽消失。

## 曲率投影的一个全局推论

若 $z$ 实现完整复相曲线的最低非恒亚纯函数次数 $d$，则 $J=C+D/z$。事实上 $1,z,zJ$ 都在 $L((z)_\infty)$ 中。若它们线性无关，选一个普通点，三维截面空间中在该点为零者至少二维。取其中两个独立截面之比，去除这个公共零点后得到次数至多 $d-1$ 的非恒函数，矛盾。对任意曲线，若已经知道 $J\in\mathbb C(z)$，也由同一极点界得到相同形式。
