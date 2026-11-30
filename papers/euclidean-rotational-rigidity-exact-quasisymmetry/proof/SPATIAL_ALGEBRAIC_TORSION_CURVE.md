# 任意代数挠率都使整个空间相位代数于曲率

固定实剖面，在 $S=1$、变曲率的实普通弧上，若 $\tau$ 代数于 $z=1/(4\kappa^2)$，则整个轴相位都代数于 $z$。挠率可以是多值代数函数，在 $z=\infty$ 的所有分支都可有极点。此定理把相位降至一维；闭轴的一维刚性由另外的论证决定。

设 $M=z+m-\tau$，反设 $w$ 超越于 $k=\overline{\mathbb C(z)}$。完整相位至多二维，故在 $k(w)$ 上有限，取其光滑射影曲线。$X=d/ds$ 满足
$$
Xz=2z(w-L),\qquad Xw=w^2+V(z),\qquad V=A-z^2+2zM.
$$
本文用原始物理组合 $D,F_*=F+5w^2D/(3z),T$；$F$ 是 spatial_contact_certificate.physical_strain_rows 返回的第二行。

## 第一应变极点的范围

在 $w=w_*(z)$ 有限的点反设 $L$ 有极点。令 $\xi^e=w-w_*$，记 $P=-\operatorname{ord}L>0$、$B=-\operatorname{ord}(X\xi/\xi)$。若 $B>P$，在无分歧基面覆盖上取一般点，以 $\xi$ 作自变量的 $dz/d\xi=Xz/X\xi$, $ds/d\xi=1/X\xi$ 正则，积分得有限复弧长 Puiseux 解且 $z,w$ 有限、$z\ne0$，与 SPATIAL_AXIS 的有限弧长定理矛盾。若 $B\le P$，$X/L$ 保赋值；有限曲率齐次边界给 $W=M_{\rm sh}=0,L_{\rm sh}=1$，因 $M/L$ 及其射影导数均为零，角量 $o=Y=0$。其径向导数为 $r(2-3r)$，约束为 $4r^4-r^3+22r-8=0$，四次式及其沿流导数互素。故 $L$ 在有限 $w$ 的各点正则。

在 $w=\infty$，由 $X(1/w)=-(1+V/w^2)$，$X\xi/\xi$ 与 $w$ 同阶。若 $L\gg w$，故 $X/L$ 亦保赋值，落入刚才同一不可能图。若 $l=\operatorname{res}(L/w)\ne0$，改以 $w$ 定尺度，则 $\delta=X/w$ 保赋值，$W=1,M_{\rm sh}=0$，由 $\delta M_{\rm sh}=0$、$\delta o=0$ 依次得 $o=Y=0$。从原物理齐次场得
$$
\delta l=l(r-1),\qquad \delta r=(l-r)(4r+1)/2 .
$$
在 $\mathbb Q[l,r]$ 用 $C_0,\delta C_0,\delta^2 C_0,\delta^3 C_0$ 求字典序基，得
$$
-32l^4/3+12l^3-10l^2/3+l+r,\qquad l^5-l^4.
$$
所以 $l=r=1$，即 $p=w-L=o(w)$。取 $x=1/w$，$Xx$ 为单位，$dz/dx=O(x^{-a})$、$a<1$，在局部 $x=\xi^e$ 中积分得有限复弧长并可自由指定一般 $z(0)=Z$。在 $\tau$ 有界的本支，[有限弧长定理](SPATIAL_AXIS.md#正则曲率值上挠率发散的阶数与留数)进一步给 $p=O(1/w)$，$\tau(Z)=(27m+51Z)/14$。这是对一般 $Z$ 的恒等式，故 $\tau=(27m+51z)/14$ 在相位域中恒成立。

直接复查这种剪切极点不可能位于一般 $Z$。写 $p=x(P_0+P_1x+P_2x^2+\cdots)$，$z=Z+O(x^2)$。原 $x^2D$ 对 $x^n$ 阶第一扰动的主元为 $8(2n^2+3n-7)$，且挠率由 $z$ 仿射决定，故首个 $0<n\le2$ 非整有理项不能出现。各阶系数在一般 $Z$ 上是有理函数。取它们在 $Z=\infty$ 上的最高带，等价于置 $u=Zx,\ p=Z\hat p,\ z=Z\hat z,\ \tau=Z\hat\tau$，只保留原 $D,F_*$ 的曲率权 $4,5$；此时 $\hat\tau=51\hat z/14$、$\hat z(0)=1$，导子是
$$
X/Z=-[1+u^2(1-102/14)\hat z^2]\partial_u .
$$
首两项 $\hat p=c_1u+c_2u^2+\cdots$ 由 $u^2D$ 的前两阶给 $c_1=3637/1372,c_2=0$。$u^4F_*$ 的二阶系数恰为 $-5236750/2401$ 且不含 $c_3$。这些缩放权上界也从原每个单项及 $\hat z,\hat p$ 的递推逐项得到，首两阶主元常数非零。[有限弧长剪切极点的系数检验](../reproduction/proofs/spatial_algebraic_torsion_pole.py) 直接用两条原行重建该系数。故不存在 $l\ne0$ 的 $w$ 极点。

若无 $L$ 的极点，紧曲线给 $L\in k$。因 $M\in k$，[两应变降维定理](SPATIAL_ALGEBRAIC_STRAINS.md) 已得矛盾。因此至少存在 $w$ 极点满足
$$
L\sim a(z)w^\lambda,\qquad 0<\lambda<1.
$$
以下仅用该点，不要求它为实分支。

## 亚线性极点上的三个正则方程

令 $E=z\partial_z$、$M_j=E^jM$、$u=XL/(wL)$、$y=L/w$、$v=1/L$。此处 $\delta=X/w$ 保赋值，$u$ 有限。由 $D$ 的 $X^2L$ 系数 $-16L$ 解出 $P=X^2L$，对 $P$ 用 $XM_j=2(w-L)M_{j+1}$ 延拓一次，代回 $F_*,T$。置
$$
d=P/(w^2L),\qquad f=F_*^{\rm red}/(w^3L),\qquad t=T^{\rm red}/(w^4L^2).
$$
这些式子均在 $(y,v)=(0,0)$ 为多项式，系数为 $u,z^{\pm1},M_j$ 和实剖面的多项式。脚本逐项验证：在 $w^j L^k$（已将 $XL$ 置为 $wLu$）的形式下，除以 $w^N L^K$ 后指数是 $(N-j,K-k+N-j)$，对 $d,f,t$ 的 $(N,K)=(2,1),(3,1),(4,2)$ 均非负；$y^0$ 带只出现 $v^0,v^2,v^4$。在 $y=v=0$ 处所余为
$$
d_0=u(1-2u)/2,\quad f_0=-8N,\quad t_0-2f_0=-4zu(32u^3-32u^2+20u-45),
$$
$$
N=6M_0u^3-8M_0u^2+9M_0u-4M_1u^2-2M_1u-28M_1-8M_2u-44M_2-16M_3 .
$$
因 $\delta u=d-u(u+1+Vy^2v^2)$，上述常系数四次式迫使 $\bar u$ 常数，且 $\bar u(4\bar u+1)=0$，只有 $\bar u=0$ 满足四次式。于是 $E(E+1)(4E+7)M=0$。置 $b=z^{-1/4}$，得
$$
M=c_0+c_1b^4+c_7b^7 .
$$
$H=t-2f$ 在原点的 $u$ 主元 $180z\ne0$，从而 $u=U(y,v,z)$ 是在 $k[[y,v]]$ 中唯一的零常数项解。令
$$
G=\delta U-d+U(U+1+Vy^2v^2),
$$
其中 $\delta b=-b(1-y)/2,\ \delta y=y(U-1-Vy^2v^2),\ \delta v=-Uv$。两约束 $f(y,v,U)=G=0$ 的纯 $y$ 与 $v^2$ 项满足
$$
[f]_y=2[327b^{11}c_7-24b^8c_1+40b^4(c_0-m)-216]/b^4\ne0,
$$
$$
[G]_y=0,\qquad [G]_{v^2}=-7b^8(637b^6c_7^2+200b^3c_1c_7+4c_1^2)/45 .
$$
$y=0$ 时只出现 $v$ 的偶次幂。因 $\operatorname{ord}_{1/w}y=1-\lambda$, $\operatorname{ord}_{1/w}v=\lambda$，若 $\lambda>1/3$，$[f]_y y$ 唯一最低，矛盾。若 $\lambda\le1/3$，$G=0$ 迫使 $[G]_{v^2}=0$，所以 $c_7=c_1=0$。

## 常第二应变也不允许这种极点

现在 $M=c_0$。写 $\chi=-2Ak_1+4Am+2h_{12}-4$。$y=0$ 系数的直接隐式递推给
$$
U=-\chi b^4v^2/24+\chi^2 b^8v^4/12960+O(v^6),\quad
[f]_{v^2}=0,\quad [G]_{v^4}=-7\chi^2 b^8/25920 .
$$
若 $\lambda>1/5$，$f$ 仍由 $[f]_yy$ 唯一占优；若 $\lambda\le1/5$，$[G]_y=[G]_{v^2}=0$，于是 $\chi=0$。在 $\chi=0$ 时，把 $y=u=0$ 代入 $H,f$，全部 $v^0,v^2,v^4$ 系数**精确为零**；由 $H_u(0)=180z$，$U(0,v,z)\equiv0$，故 $f=y([f]_y+O(y,v))$。这与在该极点 $y\ne0$、$[f]_y\ne0$ 矛盾。所有 $L$ 极点的可能性均已排尽，$w$ 必代数于 $z$。若 $w$ 非恒，$p=(w^2+V)/(2z\,dw/dz)$ 即得，所有射流用 $X=2zp\partial_z$ 延拓。$w$ 恒定的弧已由恒剪切定理处理。

[完整物理行与角方向复算](../reproduction/proofs/spatial_algebraic_torsion_curve.py) 只从配套仓原始物理行及齐次场重建上述权带、字典序基和前四阶系数；脚本不读预生成缓存。
