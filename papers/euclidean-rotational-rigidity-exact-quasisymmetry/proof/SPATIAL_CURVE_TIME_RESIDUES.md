# 实时间微分在有限曲率纤维的留数

取[一维相位的十一维有效实剖面空间](SPATIAL_CURVE_STRONG_ZERO.md) $\mathcal P$，$\omega=dz/(2zp)$。设 $A>0,h_{03}\ne0$。有限非零 $z=Z$ 的时间极点依[有限普通端的分类](SPATIAL_AXIS.md) 必有 $w,\tau,p$ 有限。因 $\omega$ 有极点，局部弧长导子的系数在归一化参数的原点为零，对每个正则函数的导数在那里皆零。故 $p=0,L=w,M=(Z^2-w^2-A)/(2Z)$，全部正阶射流为零。令 $\mathcal E_{\rm eq}$ 为 $Z\ne0,w\in\mathbb C$ 和这些值代入原三行 $D,F,T$ 的零集之剖面投影的复 Zariski 闭包，最后取实点。三式对 $(h_{30},h_{22},h_{40})$ 依次三角一次，主元 $(-6/Z,-2/Z,-12/Z)$。因此维数至多 $11-3+2=10$，任何 $Z\ne0$ 时间极点都需要这一闭集。[从原行重建三个驻点主元](../reproduction/proofs/spatial_curve_finite_time_equilibria.py)

在 $z=0$ 若 $p$ 有极，$d\log z/(2p)$ 正则。若 $p$ 有限，零纤维分类给 $w\to b$ 且 $b^2=-A$。用实共轭只需考虑 $b=iB,B=\sqrt A$。写
$$
 u=p_0/b,\qquad d=4b h_{03}-2h_{12}+2+2h_{30}/b^2,\qquad e=\operatorname{ord}_P z .
$$
弱 $M$ 极点被 $h_{03}\ne0$ 排除。$M$ 正则时 $u=-d$，给 $\mathrm{Re}(p_0)=4A h_{03}$，故 $\omega$ 的极点简单，留数 $e/(2p_0)$ 的实部严格同 $h_{03}$ 号。

强 $M\sim a/\sqrt z$ 的第一支 $u=1$，留数为纯虚。第二支 $a^2=(4-9u)/8$ 给
$$
 d=18u^2-(27/2)u+2,\quad
 4Bh_{03}=(36\operatorname{Re}u-27/2)\operatorname{Im}u,\quad
 \operatorname{Re}(1/(bu))=-\operatorname{Im}u/(B|u|^2).
$$
因此 $p_0\ne0$ 且 $\operatorname{Re}u\ne3/8$。当 $\operatorname{Re}u<3/8$ 留数实部严格同 $h_{03}$ 号，只有 $\operatorname{Re}u>3/8$ 会反号。$\mathcal E_{\rm bad}$ 可取零纤维强 $M$ 第二张实半代数图中附加 $\operatorname{Re}u>3/8$ 的投影，若取实 Zariski 闭包仍至多九维。该图的两条最高剖面参数实主元可从[有限极点的两张实图](SPATIAL_CURVE_POLAR_PROJECTIONS.md)读取。

故在 $A>0,h_{03}\ne0$ 且排去 $\mathcal E_{\rm eq},\mathcal E_{\rm bad}$ 时，全曲线的有限曲率纤维留数实部同号或为零。若再排去[无穷纤维有界导数的至多六维剖面集](SPATIAL_CURVE_INFINITY_TIME_PROFILES.md)，无穷端不贡献留数，留数定理强迫零纤维所有有限 $p$ 点都属于纯虚留数的第一支。若排去整个 $\mathcal E_M$，则所有 $z=0$ 点均有 $p$ 的极点，$\omega$ 在全部有限曲率纤维正则。该论证不涉及 $K,h_*$；当全部纤维都正则时，留数定理本身允许全纯 $\omega$。

## 实际非恒芽的特征指数进一步约束

对有限非零时间极点的必要平衡解，取归一化参数 $x$，设全部相位量首个正阶扰动的阶为 $n$。若 $X=x(\alpha+O(x))\partial_x$，取 $\lambda=n\alpha$；若 $X$ 的系数消失更高阶，取 $\lambda=0$。在该阶上每次沿流求导均乘 $\lambda$。由前两条运动学，线化状态可用 $(\xi_z,\xi_w)$ 表示，
$$
  \xi_p=\lambda\xi_z/(2Z),\quad \xi_L=\xi_w-\xi_p,
  \quad\xi_M=\frac{Z-M}{Z}\xi_z+\frac{\lambda-2w}{2Z}\xi_w .
$$
若 $\xi_z=\xi_w=0$，则 $\xi_p=\xi_M=0$，与选取首个非零相位扰动矛盾。将三行的 $L,M$ 正阶射流扰动以 $\lambda^j\xi_L,\lambda^j\xi_M$ 代入，得三乘二多项式矩阵。三个二阶子式关于 $\lambda$ 的次数上界按行对顺序为 $7,7,8$。它们必须有公共根，高阶时间极点也已含在 $\lambda=0$。

上一节的平衡图在 $Z\ne0$ 由三个常主元给有理不可约十维参数化。取 $(Z,w,A,m,k_1,Q,h_{03},h_{04},h_{12},h_{13})=(1,1,1,2,3,4,2,1,5,6)$，图上 $(h_{30},h_{22},h_{40})=(-46/3,91,-1683/2)$。重算三子式次数保持 $(7,7,8)$，两两在 $\mathbb Q[\lambda]$ 互素。任一对通用 Sylvester 结式因而在此图上非恒零。实际非恒平衡芽的基底位于真闭子集，故 $\mathcal E_{\rm eq}$ 可进一步取其投影闭包，维数至多九。取这个更小集合，前文留数同号和零纤维结论仍成立。原物理行与全部二元变分见[驻点的原行变分](../reproduction/proofs/spatial_curve_finite_time_modes.py)。
