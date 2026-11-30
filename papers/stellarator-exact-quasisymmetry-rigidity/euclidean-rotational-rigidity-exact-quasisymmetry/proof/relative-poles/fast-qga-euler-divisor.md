# 严格快特征 qga 壁的 Euler 积分及其除子端点

以 $\Lambda=0$ 且 $q,g,a$ 均非零的壁为对象，$\gamma=2$。设 $\sigma^2=-1$，
$$
 Q=q/\sigma,\quad G=g/\sigma,\quad t=a/\sigma,\quad x=-G/16,\quad
 \delta=X/(\sigma M),\quad k=\delta\log M,\quad u=\delta\log(L-\sigma M),\quad v=\delta k .
$$
输入是从欧氏原旋度重生的 qga 六个分子分母，含项 $25,2,195,4,1271,1$。复算程序还逐项比较任意完整剖面与两参数代表。写 $d=k_1-2m$，则
$$
 \Pi=h_{12}-Ad,\qquad H=h_{22}-3h_{12}Ad+Ad/2+9Ah_{03}^2-6Ah_{04}-3d h_{30}.
$$
六个原多项式全部等于仅留 $h_{12}=\Pi,h_{22}=H$ 的代表行。[快特征首面的定义](../spatial_fast_characteristic/SPATIAL_FAST_CHARACTERISTIC_SHEAR.md) · [多项式数据](../../reproduction/relative-poles/README.md)

## 第一积分及紧曲线

实际 $J=L^2+M^2=-M^2Q(2+Q)$。把 $\delta\log Q=u-k,\ \delta\log G=2(1+Q-t)-k-u,\ \delta\log t=t-k$ 及原 $\delta u$ 代入，得到
$$
 y=\frac{k+(1+Q)u+(2+Q)t/4}{xt}+2-\Pi-\frac{1+Q}{t},\qquad
 \delta y=2ty .
$$
两端差乘原速度分母 $16(1+Q)$ 后在有理 Laurent 多项式环逐项为零。直接代入 $Q=0$ 图的表达式会留下十三项。以下假定 $y\ne0$，其为非恒定亚纯函数。设 $\dot f=y\,df/dy$，则 $\delta=2t\dot{}$。由于 $\eta=t^2/(QG)$，在紧归一化曲线上定义
$$
 Z=\eta/y,\quad J_*=\frac{(2+Q)yQ}{t^2},\quad n=\dot Z/Z,\quad b=\Pi-1 .
$$
直接演算给
$$
 \dot J_*+J_*/4=\frac{n-b-y}{16Z},\qquad
 n=1-\frac{1+Q}{t},\qquad \frac1{t^2}=(1-n)^2-\frac{J_*}{y}.
$$
$Z$ 非恒定，因为在实际匹配端正规参数 $s$ 满足 $\delta s=2s$，且 $t,G,Q$ 的首阶分别是 $1,1,2$。此时 $y$ 的对数在该端正则，取有限非零值，$Z$ 有极。

## $y$ 的每个极点

写 $Z\sim A y^\alpha,\ A\ne0$，其中 $\alpha$ 为有理数，有限非零 $Z$ 计为零。若 $\alpha<1$，标量方程给
$$
 J_*\sim-\frac{y^{1-\alpha}}{16A(5/4-\alpha)} .
$$
当 $0<\alpha<1$，$J_*/y\to0$。若 $Q\to-2$，把物理特征根 $\sigma$ 改号，由此统一为 $Q\to0,\ t\to1/(1-\alpha)>0$。此时 $G\to0,\ k\to t,\ u\to2-t,\ v,\delta v\to0$。实际速度及末行分子的首一 gcd 为 $t+2$，矛盾。

当 $\alpha<0$，$t\to0,\ G\to0,\ Q\to-1$。令 $L=(1+Q)/t,\ B=k/t,\ D=(u-k)/t^2,\ F=v/t^2$，其极限为 $1-\alpha,1-\alpha,-\alpha(1-\alpha),\alpha(1-\alpha)$。将这些变换代入整个末行 $C$，对 $G^0,G^1,G^2$ 三组的最低 $t$ 次数均为 8。于是
$$
 \lim C/t^8=103079215104(\alpha-1)^6(9+14\alpha-16\alpha^2).
$$
二次判别式为 $4\cdot193$，排除全部负有理数。该运算始终使用原分子，允许 $1+Q$ 消失。

当 $\alpha=0$，$J_*/y\to-1/(20A)\ne0$。若 $t$ 趋于有限值，该值非零，且 $Q\to t-1,\ k,u\to t,\ G,v,\delta v\to0$。两个原分子分别为 $589824t^5(t+1)$ 与 $927712935936t^8(t+1)^2$。$t=-1$ 与 $J_*/y\ne0$ 冲突。若 $t\sim c y^\rho,\rho>0$，则 $A=-1/20$。令 $S=1/t,\ L=(1+Q)/t,\ B=k/t,\ U=u/t,\ F=v/t^2,\ E=G/t,\ V=\delta v/t^3$。在此 $L,U\to1,\ E\to0,\ B\to1-2\rho,\ F\to 2\rho(1-2\rho),\ V\to4\rho F$。原速度的最高 $t^6$ 系数为 $-65536(4\rho-9)(2\rho^2-7\rho+1)$。只留下 $\rho=9/4$。

置 $h=1/y,\ Z_i=1/Z$，$U_0=1+2\dot L/L,\ E_0=hZ_i/L$。有 $U=(LU_0-BS)/(L-S)$，$E=LE_0/(L-S)$。原末行 $C/t^{12}$ 在 $S=0$ 的系数 $C_0(L,U_0,E_0)$ 与 $B,F$ 无关，一次系数严格等于 $2C_0/L$。故 $C_0=O(S^2)=O(h^{9/2})$。径向方程为
$$
 \dot Z_i=(L-1)Z_i,\qquad
 32L\dot L+20L^2+Z_i[1+(L+\Pi-2)h]=O(h^{9/2}) .
$$
中心 $(L,Z_i)=(1,-20)$。若 $p<9/2$ 为首次无强迫的正 Puiseux 阶，齐次矩阵的行列式与 $8p^2-10p-5$ 成正比，无有理根，故可逐整数阶求解。$C_0$ 的 $h^1,h^2$ 两项依次给
$\Pi=143/94,\ H=50105/35344$。除以原分母后的有理数运算在 $h^3$ 得 $-21257011844874240000/3841451\ne0$。综上，每个 $y$ 极点都使 $Z$ 有极，且 ${\rm ord}(Z)/{\rm ord}(y)\ge1$。

## 有限非零 $y_0$ 的二重 $Z$ 零点

令 $h=y/y_0-1$，写 $Z\sim c h^p,\ p>0$。标量方程给 $J_*\sim-1/(16Z)$。以 $e=1+Q,\ L=1-n$ 记，$L\sim-p/h,\ t=e/L$。当 $p<2$，$J_*/y=o(L^2)$，令特征根改号可取 $e\to1$；这时 $G\to-32,\ k\to K=2/p,\ u\to2-K,\ v,\delta v\to0$。原速度分子等于 $262144K(K+1)(K+2)$，与 $K>0$ 冲突。

当 $p>2$，$e\to0$。以 $T=t/e,\ K=k/e,\ N=(u-k)/e^2,\ F=v/e^2,\ X=2x/(1+e)$ 作正则变量。它们依次趋于 $0,1,1-2/p,-N,2$。原末行系数至 $e^7$ 全为零，$C/e^8$ 在该中心等于 $412316860416(10-N)$，排除了 $0<N<1$。

当 $p=2$，$1/e^2=1-J_*/(yL^2)$ 有限，且其极限与 1 不同。若 $e\to e_0$ 有限，必有 $e_0\ne0,\pm1$，且 $k,u\to e_0,\ v,\delta v,t\to0,\ G\to-16(1+e_0)$。速度分子为 $786432e_0^5(1+e_0)$，矛盾。余下 $e\to\infty$，写 $t\sim c h^a,\ a<1$。以 $\Delta=\delta/e$ 及 $T=t/e,\ K=k/e,\ U=u/e,\ F=v/e^2,\ V=\delta v/e^3,\ E=G/e,\ r=1/e$ 归一，中心满足
$$
 (T,K,U,F,V,E)=\bigl(0,a,1,a(1-a),2a(1-a)^2,-16\bigr).
$$
实际速度分子减分母乘 $\delta v$ 的最高 $e^6$ 项为 $65536a(a+2)(a+3)$。只有 $a=0,-2,-3$。

对于 ${\rm ord}_{y-y_0}(Z)=2,\ e=1+Q\to\infty,\ t\sim c(y-y_0)^a,\ a=-2,-3$。写 $h=y/y_0-1,\ D=h\partial_h,\ R=h(1-n),\ W=h^2/(y_0Z),\ r=1/e$。则 $R\to-2,\ W\to-64,\ r=O(h^{1-a})$。以 $e$ 归一后，原末行 $C/e^{12}$ 的径向项为 $C_0$，一次角项为 $2rC_0$，故 $C_0=O(r^2)=O(h^6)$。把二阶或更高角量并入余项，两条径向方程成为
$$
 (1+h)DW=(2+h+R)W,\quad
 16(1+h)^2(D-2)R^2+20h(1+h)R^2
 -W[-y_0h(1+h)+h(2-\Pi)-R]=O(h^6).
$$
在 $h^j$ 处的线性主元与 $(j-2)(j+1)$ 成正比。低阶全为整次，唯一正共振在 $j=2$。此处 $R_2$ 任意，径向相容性是 $16(y_0+\Pi)^2-32\Pi+15=0$。写 $B=y_0+\Pi$，得到 $\Pi=(15+16B^2)/32$。末行的 $h^2$ 系数消去 $H$，$h^3$ 系数是 $a_0(B) R_2+d_0(B)$，其中
$$
 a_0=1536B-896,\qquad d_0=-512B^4+2240B^3-3216B^2+644B+1095 .
$$
两者 gcd 为 1。向 $h^4,h^5$ 的方程代入 $R_2=-d_0/a_0$，清分母后得到次数为 8、9 的两个一元整式。在 $\mathbb Q[B]$ 其首一 gcd 为 1，程序印出全部系数。因此这两种二重零点都不出现。


余下 $a=0$，置 $m_0=\lim 1/t\ne0,\ m=(1/t)/m_0\to1,\ r=h m_0m/R$。径向方程上式严格成立时，只须将两处 $R^2$ 更换为 $R^2-h^2m_0^2m^2$，同时删除余项。归一速度的系数可用
$$
 \Delta=2(1+h)D/R,\quad
 A_\Delta=\frac{2(1+h)}R(D\log R-1-D\log m),\quad
 K=\frac{h+2(1+h)D\log m}{R},\quad F=\Delta K+A_\Delta K,\quad V=\Delta F+2A_\Delta F
$$
代入原速度分子。这里 $T=h/R,\ U=(U_0-Kr)/(1-r),\ E=E_0/(1-r)$，其中 $U_0=T+2(1+h)(DR-R)/R^2,\ E_0=W/((1+h)R^2)$。三行在阶 $h^j$ 对 $(R_j,W_j,m_j)$ 的系数矩阵为
$$
 \begin{pmatrix}
 64&j&0\\
 64(1-j)&-2&0\\
 -196608(j-1)&-6144&-65536j(j-2)(j-3)
 \end{pmatrix}.
$$
系数由至多三次 Euler 导数组成，程序以四个不同的整 $j$ 严格复核上述三次恒等式。因其正根仅为 2、3，首个非整 Puiseux 阶无强迫且系数唯一为零。二阶径向相容性仍给 $16B^2-32\Pi+15=0,\ B=y_0+\Pi$。按矩阵先取 $R_2,m_2,m_3$ 自由，保持全部 $\delta v$ 行后，二、三阶角向相容性依次是
$$
 f=64B^2-252B+231=0,\qquad 4m_0 f+384B^3-1872B^2+3168B-1817=0 .
$$
将三次式对 $f$ 带余除，余式为 $(2916B-4141)/8$，两式在 $\mathbb Q[B]$ 的首一 gcd 为 1。这排除了最后一个有限非零 $y_0$ 的 $Z$ 零点。

## 除子次数

由上，$Z$ 的所有零点均在 $y=0$ 上方，而 $y$ 的每个极点都是 $Z$ 的至少同阶极点。匹配端的 $Z$ 已有一个额外极点，该处 $y$ 有限非零。所以 $\deg (Z)_\infty>\deg(y)_\infty$。紧曲线上的零除子与极除子等次数，故必有一个 $y=0$ 点满足 $\beta={\rm ord}(Z)/{\rm ord}(y)>1$。[大斜率零点的原方程](qga-nonzero-euler-large-slope.md)排除该端。$y\equiv0$ 的情形由[整数恒等式](../../reproduction/relative-poles/qga_unit_identity.py)处理。
