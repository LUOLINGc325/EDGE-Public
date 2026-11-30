# 准对称作用在磁轴上的正则性

在[本文的平衡假设](../paper.md)的光滑实心环体内，准对称生成元 $H$ 光滑且处处非零地延至磁轴 $\Gamma$，整条轴上的最小作用周期仍是 $2\pi$。这给出 $M=1$、轴曲率处处非零，并使磁轴附近的物理场可写在一个光滑的二维圆盘商空间上。这里不预设压强的横向 Hessian 非退化。$M=1$ 与曲率条件在经典近轴理论中已经出现。[Landreman 与 Sengupta 的近轴推导](https://www.cambridge.org/core/journals/journal-of-plasma-physics/article/direct-construction-of-optimized-stellarator-shapes-part-1-theory-in-cylindrical-coordinates/10E5AB1FE44C37A886119DEF0FB41058)

## 一个横截磁轴、由物理场定义的向量

记 $E=|B|^2,\ P=\mu_0p,\ \beta=B^\flat$。每张足够小的正则磁面在任一轴点的局部横盘上切出子午圈。相位 $M\theta-N\zeta$ 在这条圈上有非零度数，故圈上 $E$ 的值域等于整面值域。令磁面缩轴，得到 $E|_\Gamma=E_0$ 为同一个正常数。压强在轴上取横向极值，故 $dP=0$。定向取轴的单位磁切向 $T$，力平衡在轴上给出
$$
\nabla E=2E_0\,dT/d\ell .
$$
由[强准对称接口](SPATIAL_RIGIDITY.md)，$H$ 在去轴区保持 $E,\beta,dV,B$。取 $Y=\nabla E\times B$，由 $\iota_Y dV=dE\wedge\beta$ 有 $[H,Y]=0$。闭曲线至少有一点 $q$ 曲率非零，故 $Y(q)$ 横截磁轴。取小的 $\tau>0$，使 $Y$ 的时间 $-\tau$ 流将 $q$ 的一个邻域送入去轴区。用相反时间把那里已定义的 $H$ 推回原邻域，得到光滑非零向量场。在回溯流段不碰轴的点上，它等于原来的 $H$。会碰轴的点包含在该曲线沿 $Y$ 的流扫出的二维光滑像内，补集稠密，因此两个场在整个去轴邻域一致。再用 $[H,B]=0$ 沿非零的轴向磁力线输运，得到整条磁轴上的唯一光滑延拓。

延拓后的 $H$ 保持 $\Gamma$，且其 $2\pi$ 时间流为恒等。若某一时间使 $q$ 不动，由 $[H,Y]=0$ 也使 $Y$ 流上相邻的正则点不动。正则面上的本原作用最小周期为 $2\pi$，故轴上周期同样本原。因为 $H$ 在轴上传递且保持 $Y$，$Y$ 在整轴上都不为零，因而曲率处处正。邻近正则轨道可同伦到只绕轴一圈的轴轨道，其纵向绕数绝对值既为 $M$ 又为 1，故 $M=1$。若轴长为 $L$，则 $H|_\Gamma=\pm L B/(2\pi\sqrt{E_0})$。

## 任意退化轴上的磁通与电流

光滑闭一形式 $(H\times B)^\flat$ 在整管上恰当：闭性来自 $B,H$ 均保体积且对易，绕轴的周期因二者在轴上平行而为零。写 $d\Phi=(H\times B)^\flat$，并令 $k=B\cdot H$。$k$ 是面函数，轴上 $k_0\ne0$。任意充分近的正则面上 $E$ 都非常数。事实上，取通过 $q$ 的横盘内一条直线使 $dE$ 沿线非零，足够小的包轴磁面在直线两侧的交点必有不同的 $E$。这样的磁面上 $H,B$ 也处处独立。如果二者共线，Boozer 形式要求 $M\iota=N$，而 $E$ 在每条闭磁力线上为常数。将径向力平衡
$$
(\iota\partial_\theta+\partial_\zeta)\beta_\psi
=\iota I'+G'+P'(\psi)(G+\iota I)/E
$$
沿每条闭线积分，则因 $P'\ne0$，同一面上各线必须有相同的 $E$，产生矛盾。因此 $\Phi$ 在去轴小管上是正则的磁面标号。

写 $j=\operatorname{curl}B=aB+\gamma H$。$a,\gamma$ 是面函数。由力平衡与 $\mathcal L_H\beta=0$ 得
$$
dP=\gamma\,d\Phi,\qquad dk=a\,d\Phi,\qquad U=B\cdot j=aE+\gamma k .
$$
即使压强轴与磁通轴都可能退化，$a,\gamma$ 仍在轴上有连续极限。沿上段所取横盘直线用 $x=E-E_0$ 为坐标，每条小磁面的两侧交点 $x_-<0<x_+$ 均趋零；两点属于同一磁面，故
$$
a=\frac{U(x_+)-U(x_-)}{x_+-x_-}\longrightarrow a_0=\left.\frac{dU}{dx}\right|_q,\qquad
\gamma\longrightarrow\gamma_0=(U(q)-a_0E_0)/k_0 .
$$
极限沿磁面取得，因此对整轴相同；$U|_\Gamma$ 恒定也直接来自 $H$ 保持 $B,\beta,j$。故 $P,k$ 作为 $\Phi$ 的单侧函数均为 $C^1$，导数分别为 $\gamma_0,a_0$。还能在任何轴点得到 $dU=a_0\,dE$。对任一横向直线过轴，在同一磁面上取两侧趋零的交点：$\Delta(U-a_0E)=(a-a_0)\Delta E$，除以这两个实际位置的距离取极限即得。轴切向的导数也都为零。这项检验只涉及物理场及其笛卡尔导数。

若实际磁力线的横向返回矩阵有非实特征值，还可恢复光滑磁通。把自由圆作用的小管写成 $H=\partial_t$ 的圆盘束；在商盘上 $B=B^t(y)\partial_t+X(y)$，$d\Phi=\iota_X\omega$，其中 $\omega=\iota_HdV$ 是商盘的正面积形式。$\Gamma$ 上 $X=0$，横向返回矩阵为 $\exp((L/\sqrt{E_0})DX(0))$。有非实特征值时 $\det DX(0)>0$，因此 $D^2\Phi$ 定号非退化。在横向 Morse 坐标下对小圆盘积分光滑且严格正的磁通密度，按 $r^2$ 得光滑函数，首项非零。故通常的归一化环向磁通 $\psi$ 是 $\Phi$ 的光滑函数，轴上导数非零。$P,k$ 既光滑又在每个这样的圆上恒定，故作为 $\Phi$ 的函数也光滑，允许 $P_\Phi$ 在轴上为零。

这一约化允许用真实的圆周作用、轴上电流数据及一般的横截面继续求解。它尚未将处处正曲率的闭轴限制为圆，也没有排除横向返回矩阵退化的情况。

## 从环向磁通区分秩一轴和非退化轴

令 $\Psi\ge0$ 为从轴量起的环向磁通，取通常的固定正归一化，$\delta=|\Phi-\Phi_0|$。在 Boozer 坐标中直接收缩体积，$H=N\partial_\theta+M\partial_\zeta$ 给出 $\partial_\Psi\Phi=N-M\iota$，换一种固定归一化只引入非零常数。上文已得 $M=1$。在商盘取一个横截面，穿过它的磁通密度光滑且在轴附近为正。因此 $\Psi(\delta)$ 正比于在 $\delta$ 的子水平盘上对此密度积分。

若横向 Hessian 秩一，沿其非退化方向用带参数的一维 Morse 换元，写成 $\delta=t^2+g(y)$。这里 $g(0)=0,\ g=o(y^2)$，$g$ 在零点为严格极小，去轴正则性给出两侧 $g'\ne0$。论证适用两种秩一方向。记 $I_d=\{y:g(y)<d\}$，$\rho(t,y)>0$ 为变换后的磁通密度。直接先积 $t$，在去轴处对两支边界求导，有
$$
 \Psi(d)\le C |I_d|\sqrt d=o(\sqrt d),\qquad
 \Psi'(d)\ge c\, |I_{d/2}|/\sqrt d\longrightarrow\infty .
$$
后一极限成立，是因为对任意固定 $K$，区间 $[-K\sqrt d,K\sqrt d]$ 在充分小的 $d$ 时包含于 $I_{d/2}$。于是每条秩一轴都满足
$$
 \iota(\Psi)\longrightarrow N,\qquad
 \limsup_{\Psi\downarrow0}\frac{|\iota(\Psi)-N|}{\Psi}=\infty,\qquad
 \partial_\Psi P\longrightarrow0 .
$$
若中间的商有界，则 $d\delta/d\Psi=O(\Psi)$，积分给 $\delta=O(\Psi^2)$，与第一项面积估计矛盾。压强极限使用 $P_\Phi$ 在轴值单侧光滑。对于 $g(y)$ 首个非零项为 $D y^{2m}$ 的情形，$D>0,\ m\ge2$，再换一个光滑 $y$ 坐标使 $g=Dy^{2m}$。对子水平积分及导数分别作 $y=d^{1/(2m)}z,\ t=\sqrt d\,w$ 的缩放，得 $|\iota-N|\sim C_m\Psi^{(m-1)/(m+1)}$。若横向 Hessian 秩二，同一积分在 Morse 极坐标中是 $\delta$ 的光滑函数，且 $\Psi'(0)>0$。此时 $\iota$ 随 $\Psi$ 光滑延至轴上，轴值与 $N$ 有非零间隔。

因此，规定旋转变换在环向磁通轴值处有界一阶差商，或规定该处有非零压强斜率，均可排除全部秩一候选。本文允许这两个轴上条件失效。作为物理校验，任取 $m\ge2$ 及 $R_0>0$，在 $q=R^2$ 中显式构造轴对称 Grad–Shafranov 平衡。取 $D_2\ne0,\ D_0+D_2R_0^2>0$，置
$$
 U_0=(q-R_0^2)^{2m},\qquad 2U_1=D_0+D_2q-4qU_0'',\qquad
 U_{j+1}=-4qU_j''/[(2j+2)(2j+1)]\quad(j\ge1).
$$
因 $4q\,d^2/dq^2$ 在每次非零作用后至少降一次数，$\psi=\sum_{j=0}^{2m-1} U_j Z^{2j}$ 是有限多项式。它精确满足 $\psi_{RR}-\psi_R/R+\psi_{ZZ}=4q\psi_{qq}+\psi_{ZZ}=D_0+D_2R^2$，且 $\psi_{ZZ}>0$ 于轴旁，小子水平集绕对称轴旋转成为嵌套实心环体。取 $P_\psi=-D_2,\ I I_\psi=-D_0,\ I(0)>0$ 及 $B=(\nabla\psi\times e_\phi+Ie_\phi)/R$，得到真实平衡和 $\Phi=\psi$。有限阶奇异斜率由此能在光滑场中实现。该校验族具普通旋转对称性。[多项式平衡的直接代数复算](../reproduction/proofs/elliptic_axis_certificate.py)

任何非圆闭磁轴都必须使商盘旋度方程的三个 Hessian 系数函数沿轴线性独立。常横向剪切和半圆两类轨迹均已被排除。故可在三个弧长位置取同一个方程，解出商盘磁通的全部二阶导数。尚须判定具有这项满秩性质的轴能否承载整个平衡。[竖直分支](ORTHOGONAL_AXIS.md) · [半圆分支及完整秩亏分类](SEMICIRCLE_AXIS.md)

## 圆形磁轴的所有横向阶

若磁轴是几何圆，取圆柱坐标使其为 $R=R_0,\ Z=0$，并按需要反向归一化 $H$，使它在轴上等于普通旋转 $K=\partial_\phi$。则在**仅光滑**的本文所述的平衡类中，$X=H-K$ 在整条轴上的所有 Taylor 系数都为零；$[K,B]$ 和 $KP$ 也有此性质。若物理磁场在圆轴的一个邻域实解析，则整个体积都有欧氏旋转对称性。这一推论允许外层只有光滑性。

证明直接用 $\operatorname{div}X=0,\ (\nabla X+\nabla X^{\mathsf T})B=0$。以实正交圆柱分量写 $X=(u,V,w)$，在子午平面记 $T=(u,w),\ x=R-R_0,\ y=Z,\ e_R=(1,0),\ h=(B_R,B_Z)/B_\phi$。轴上 $B_\phi\ne0,\ h=0$。令 $S=\nabla T+\nabla T^{\mathsf T}$，其中微分只针对 $x,y$。三个应变方程和散度给出
$$
\nabla V=-S h-\frac{\partial_\phi T-Ve_R}{R},\qquad
\operatorname{div}T=-\tfrac12 h^{\mathsf T}S h,\qquad
\partial_\phi V+u=-R\,\operatorname{div}T .
$$
这些是整个小管上的等式，无须假设 $B$ 已经轴对称。尤其 $h$ 的横向一阶系数可以依赖 $\phi$。

若有非零的横向 Taylor 系数，记整个轴上出现的最低次数为 $k\ge1$，下标 $k$ 表示关于 $(x,y)$ 的 $k$ 次齐次项。第一式给出 $\nabla V=O(|(x,y)|^k)$，所以 $V_k=0$。第二式给出 $\operatorname{div}T=O(|(x,y)|^{k+1})$，第三式随即给出 $u_k=0$。于是 $\partial_y w_k=0$，只能有 $w_k=c(\phi)x^k$，其中 $c$ 为实值。写 $h=A(\phi)(x,y)^{\mathsf T}+O(|(x,y)|^2)$。对第一式取子午平面的旋度 $\partial_x(\cdot)_y-\partial_y(\cdot)_x$，其 $x^{k-1}$ 系数除以 $k$ 后为
$$
\frac{c'(\phi)}{R_0}+\big(k A_{11}(\phi)-A_{22}(\phi)\big)c(\phi)=0 .
$$
这里 $S h$ 的贡献由 $(k c x^{k-1}h_2,\ k c x^{k-1}h_1)$ 的最低项给出。任何非零解沿整周不变号。

另一方面，$H=K+X$ 的时间 $2\pi$ 映射是恒等。在一个周期中，$R$ 和相对于匀速转角的偏移均为 $O(|(x,y)|^{k+1})$，而 $Z$ 的改变量的最低项是 $x^k\int_0^{2\pi}c(\phi)\,d\phi$。即使 $k=1$ 这也成立，因为最低项与 $y$ 无关。故 $c$ 的平均值为零，与不变号矛盾。由此排除每一个有限次数的首次偏离。

由 $[K,B]=-[X,B]$ 与 $KP=-XP$ 得物理场的平坦性。若 $B$ 在圆轴附近实解析，则 $[K,B]$ 在那里解析，Taylor 系数全零使它在一小管上恒零。力平衡又使 $dP$ 及 $KP$ 在那里解析，故 $KP$ 同样恒零。小管内 $K$ 在 Boozer 角中有固定整数分量；存在场强随面内位置改变的近轴面，在该面上保持 $E$ 的 $K$ 与 $H$ 方向相同，本原周期使之相等或反等。[局部旋转的全域延拓](SMOOTH_CONTINUATION.md)遂给出整个实心环体的旋转对称。纯光滑场在轴上所有阶的消失尚不能单靠 Taylor 展开推出开片上的消失。
