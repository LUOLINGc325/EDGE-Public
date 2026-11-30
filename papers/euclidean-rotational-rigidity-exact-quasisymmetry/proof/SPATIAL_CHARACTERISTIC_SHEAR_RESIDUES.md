# 一般曲率纤维上同阶复特征剪切极点

设原相位域在 $\mathbb C(z,w)$ 上有限，$z,w$ 独立。在 $\overline{\mathbb C(z)}$ 上相对光滑紧曲线的一个极点，设 $w,L=w-p,M=z+m-\tau$ 极阶相等，且 $L/M\to\sigma,\ \sigma^2=-1$。物理导子为 $X=d/ds$。

**横截型完全排除。** 若 $p=o(w)$，上述极点不存在，允许任意固定实剖面，允许 $J=L^2+M^2$ 有界或趋零。

**正极阶型的首项完整分类。** 设 $J\sim f w^s,\ 0<s<2$，其中 $f\ne0$ 属于一般曲率留数代数扩张。记以下字母为相应的留数，
$$
 t=\frac w{\sigma M},\qquad \delta=\frac X{\sigma M},\qquad k=\delta\log M,\quad u=\delta\log(L-\sigma M).
$$
则 $k=-2,\ u=8/(t+4),\ \delta t=t(t+2)$。若 $t$ 非常数，存在非零复常数 $c,d$ 使
$$
 z=c\,(t+2)^3/t,\qquad f=d(t+4)/(t+2)^{1+s} .
$$
若 $t$ 为常数，必有 $t=-2,\ f=d z^{-(1+s)/3}$。两种首项的提升分别见[非恒留数](SPATIAL_NONCONSTANT_CHARACTERISTIC_SHEAR.md)与[驻定留数](SPATIAL_STATIONARY_CHARACTERISTIC_SHEAR.md)。

## 横截型

取 $x=1/w$，则 $Xx=-1+O(x)$。若 $p=o(w)$，在极因子一般点以 $x=\xi^a$ 作局部坐标，$dz/d\xi,ds/d\xi$ 都关于 $\xi$ 全纯，得到对任意一般初值 $z(0)=Z$ 的有限复弧长 Puiseux 芽。挠率同阶发散。原有有限弧长定理给 $(1008h_{03}-336\sigma' m^2)Z-\sigma' K=0$，其中 $K=64Ak_1-128Am-64h_{12}+59$。$Z$ 一般且剖面实，故 $h_{03}=m=K=0$。原有发散 $p$ 的指标给 $K\in(-32487/907,0)$，因此 $p$ 有界。在 $\tau/w\to-i$ 图取
$$
 H=w+iz,\quad r=\tau-m-i(p-H),\quad y=Z/H,\quad P=p/Z,\quad B=Z^2r,\quad R=z/Z.
$$
另一个符号由共轭给出。原最低行给 $B=(5i/512)y+o(y)$。运动学为
$$
 X/Z=-K_y\partial_y,\quad K_y=1+(A/Z^2-2RB/Z^3)y^2,\qquad K_yR_y=-2RP .
$$
对新的 $P_qy^q,B_{q+2}y^{q+2}$，在 $y^2D,y^3F_*$ 的相对 $q+1$ 阶取两个系数，$F_*=F+5w^2D/(3z)$。在曲率缩放后，精确矩阵为
$$
\begin{pmatrix}
 (q+3)(10q^2-49q-69)/(64(q+1))&8i(q+3)(2q+1)\\
 i(10q^4-79q^3-221q^2-189q-817)/(64(q+1))&8(2q^3-13q^2-58q+33)
\end{pmatrix}.
$$
导出时用 $R=1-2P_qy^{q+1}/(q+1)+\cdots$ 以及首次变分的下降阶乘。矩阵与 $Z$ 和剖面全无关。其行列式是 $(q-1)(q+3)(20q^3-188q^2-281q+1547)/4$。在 $0\le q<1$ 单位。若 $B$ 单独先有 $1<\mathrm{ord}_y B_{\mathrm{corr}}<2$，对应 $-1<q<0$ 的右列不能同时为零。故至共振 $q=1$ 前不存在分数阶。$q=0$ 唯一解出 $P_0,B_2$，其系数在 $1/Z=0$ 正则。这来自原单项在 $Z$ 权上的统一上界及上表常数主元。

取 $Z\to\infty$，各原行仅余无剖面的最高 $Z$ 权。此时 $K_y=1$，以 $R^a$ 的方程 $(R^a)'=-2aP R^a$ 直接递推。$q=0$ 解得 $P_0=3767i/1547,\ B_2=-39815/594048$。$q=1$ 的矩阵第二列为 $(96i,-288)$，以此列对两行常数项取子式，得 $-3215670/1547\ne0$。在每个有限一般 $Z$，同一矩阵精确秩一；此子式须恒零，与其在 $1/Z=0$ 处的取值矛盾。此处没有预设 $P_1,B_3$ 关于 $Z$ 的极阶。

## 正极阶的归一化

记 $x=1/M, N=(L-\sigma M)/M,H=1/[M(L-\sigma M)]$。三者趋零且 $NH=x^2$。以 $v=\delta k$ 记第三角坐标。由 $Xw/w^2\to1$ 及 $Xz/(zw)$ 正则，$X/w$ 保赋值，故 $k,u,v$ 正则。先按原物理射流 $L^{(a)}=\sigma M^{(a)}+(L-\sigma M)^{(a)}$ 展开，用 $w/M$ 替换剪切变量；其余射流使用 `spatial_vertical_transport` 的完整特征替换。在 $(D,F_*,xT)$ 的正则图中用 $D,\delta D,F_*$ 依次解 $\delta u,\delta^2u,\delta v$，中心两个独立主元是 $16\sigma,-32\sigma$。第三行余量在商环 $NH=x^2$ 中可整除 $x^2$。证书在 $x^2=0,H=0$ 及 $x^2=0,N=0$ 两图分别保留整个另一变量，原始多项式消元的两个分子都恒零。这两个商的乘积映射在 $NH=x^2=0$ 上单射。取商的中心值（再除非零 $64\sigma z$）记为 $C(t,k,u,v)$，共有 39 个单项，代码从原行生成。记 $U=\delta u,V=\delta v$。留数场为
$$
 \delta t=t(t-k),\quad \delta k=v,\quad \delta z=2z(t-1),
$$
$$
 U=(tk+tu)/2+t-2k^2-3ku+2k-u^2+2u-v,
$$
$$
 V=-t^2k/4+9t^2u/4-t^2/2-11tk^2/2-3tku-tk+3tu-5tv/2+2t-4k^3-2k^2u-6k^2-2ku-6kv+4k-2uv+4u-2v.
$$
$C,\delta C,\dots$ 都为零。脚本直接检查 $k=-2,v=0,u=8/(t+4)$ 是精确有理积分图。

若 $t$ 恒定，$k=t,v=0$。$V$ 关于 $u$ 的一次和常数系数在 $\mathbb Q[t]$ 互素，因此 $u$ 为常数。$(U,V,C)$ 在 $k=t,v=0$ 的特征零标准基等价于 $(u-4,t+2)$。

若 $t$ 非恒，在留数曲线的规范化上取 $t=2$ 的一点。以下证明 $k,v$ 在任意有限非零 $t_0$ 有界。写 $y=t-t_0$。若 $k\sim b y^{-a}$ 有极点，则 $\delta y\sim g y^{-a},\ v\sim- a b g y^{-2a-1},\ g=-t_0b\ne0$。若 $u$ 极阶小于 $a+1$，$V$ 全部项比 $\delta v$ 的 $3a+2$ 阶低；若大于，则 $U$ 中 $-u^2$ 独占。恰等时，以 $u\sim d y^{-a-1}$ 记，$U,V$ 分别要求 $d=(a+1)g$ 与 $2d=(2a+1)g$，矛盾。于是 $k$ 有限。若 $\delta y\sim g y^q,\ q\ge0$，则 $v=\delta k$ 的任何正极阶 $\beta$ 严格小于 $1-q$。$V$ 的主项平衡需要 $u$ 极阶正好 $1-q$。$U$ 给 $u\sim (1-q)g y^{q-1}$；代回 $V$ 要求 $\beta=2(1-q)$，仍矛盾。

在 $t=2$ 如 $u$ 有限，$C$ 至 $\delta^6 C$ 对 $(k,u,v)$ 的特征零纤维长度一，唯一点 $(-2,4/3,0)$。还需检验 $u=\infty$。写 $C=A_0u^2+B_0u+C_0$。精确恒等式为 $\partial_v A_0=1,\partial_u V=-2A_0$。置 $b=1/u$；在约束 $C^*=A_0+bB_0+b^2C_0=0$ 上，原场成为正则多项式场
$$
 \delta b=-b^2U(t,k,1/b,v),\qquad \delta v=V(t,k,0,v)+2B_0+2bC_0 .
$$
在 $t=2,b=0$ 先由 $A_0=0$ 解 $v$，再代入 $\delta C^*,\delta^2C^*,\delta^3C^*$。三个关于 $k$ 的多项式次数分别为 2、3、4，最大公因式为一。故只有前述有限点。该点 $\delta t=8$，以 $t$ 为自变量的正则 ODE 初值唯一。积分图因此唯一。

最后 $\delta\log f=k+u-st$，与 $\delta\log z=2(t-1)$ 一起沿积分图直接积分即得开头两个公式。


## 剪切仍发散而比应变慢时

在 $w\to\infty,\ w=o(M)$、$L/M\to\sigma$、$J$ 有正极阶时，同一原始三行整除证明仍适用，取 $t=0$。此处则使用 `spatial_vertical_transport.stationary_values` 的零维中心理想，强迫 $k=-2,u=2,v=0$。运动学给 $\delta z/z\to-2,\ \delta w/w\to0$。写 $M\sim g(z)w^\mu,\ J\sim f(z)w^\alpha$，其中 $\mu>1,0<\alpha<2\mu$。比较对数导数得到 $g(z)=c z,\ f(z)=d$，$c,d\in\mathbb C^\times$。这是一个必要条件；它不排除相应提升。

[横截支及复特征主项的精确复算](../reproduction/proofs/spatial_characteristic_shear_residues.py)以物理旋度行为输入。
