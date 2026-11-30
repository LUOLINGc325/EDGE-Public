# 第一应变代数于曲率即使整相位降到一维

固定实剖面，在 $S=1$ 变曲率实普通弧上，若 $L=w-p$ 代数于 $z=1/(4\kappa^2)$，则 $w,p,\tau$ 与所有弧长射流都代数于 $z$。包括多值的 $L$ 及非恒定的 $L/z$。当 $L$ 给定时，代数相面维数上界可直接这样得到：假设 $z,w,M$ 代数独立；则 $X M$ 仍在 $\mathbb C(z,w,M)$ 的某有限代数扩域中（SPATIAL_PHASE 的全维数上界），固定 $z,w$ 在 $M=\infty$ 取值。其每一支的 $L$ 有界，但 SPATIAL_VERTICAL_STRAIN.md 要求 $L/M\to\pm i$，矛盾。余下若 $w$ 已代数于 $z$，代数剪切定理给全结论。故可反设完整相位在 $k(w)$ 上有限，$k=\overline{\mathbb C(z)}$、$w$ 超越。

## 一般有限曲率上的第二应变极点

在相对 $w$ 曲线的有限点 $w=w_*(z)$，若 $M$ 有极点，$Xz=2z(w-L)$ 有限，且 $X(w-w_*)=2zM+O(1)$。在局部根参数中积分 $dz/d(w-w_*),ds/d(w-w_*)$ 得有限复弧长 Puiseux 芽，$w,z$ 有限且 $z\ne0$，与 SPATIAL_AXIS 的有限弧长定理矛盾。设 $w=\infty$ 处 $M$ 极阶相对于 $w$ 为 $\mu$。若 $\mu>2$，以 $x=1/w$ 为坐标，$Xx\asymp w^{\mu-2}, Xz\asymp w$，$dz/dx\asymp x^{\mu-3}$ 可积；一般曲率值上得到有限弧长的发散剪切，此时有限弧长定理要求 $M=O(w)$，矛盾。

若 $1<\mu\le2$，$\delta=X/w$ 保赋值，因为 $\delta z$ 与 $\delta w/w$ 有界。以 $M$ 作尺度，写 $W=w/M$, $l=L/M$, $\xi=z/M$，导子 $\partial=X/M=W\delta$。完整射影原行在此有限 $j=1/z$ 的图正则。$r/W$ 有限，因为 $XM/M^2=O(W)$；角变量由 $l=o(W)$ 及其 $\partial$ 导数给 $o=O(W^2)$，再由角运动学得 $Y=O(W)$。所以趋向 $M=1$ 的中心原点。SPATIAL_FINITE_CURVATURE 中完整原行的零图给出 $\partial(W,l,r)=F_2+O((W,l,r)^3)$ 和 $H_3=0$ 模四阶，
$$
F_{2,W}=-18Wr/5,\quad F_{2,r}=-3W^2/4+Wl/2-29Wr/20+2lr-3r^2,
$$
$$
20H_3=W(395W^2-330Wl+1517Wr-1040lr+1456r^2).
$$
令 $k=\operatorname{res}(r/W)$。$l/W\to0$，故 $395+1517k+1456k^2=0$；$k$ 为常数。取 $\delta(r/W)$ 的留数，得 $-15-29k+12k^2=0$。两式结式 $23660000$。若 $\mu=1$，改用 $w$ 定尺度。$l=L/w=0$、$n=\operatorname{res}(M/w)\ne0$，其角量 $o=0$，平移角加速度 $Y=n(7r-3)/2$。$Y$ 本身的运动学减去后一式导数正 $-n(13r+5)/2$，故 $r=-5/13$，而 $\delta r=-r(4r+1)/2$ 不为零。因而 $M$ 的极点只能在 $w=\infty$，极阶满足 $0<\mu<1$。若无极点，$M\in k$，由双应变降维已得结论。

## 亚线性极点的隐函数

设存在上述极点，置 $E=z\partial_z$，$L_j=E^jL$，$u=XM/(wM)$。把 $XL_j=2(w-L)L_{j+1}$ 代回原行，$D$ 对 $X^2M$ 的主元恰为 $-16M$。据此解 $P=X^2M$，取一次导数以消去 $X^3 M$。置
$$
d=P/(w^2M),\qquad f=F_*^{\rm red}/(w^3M),\qquad t=T^{\rm red}/(w^4M^2),\quad F_*=F+5w^2 D/(3z).
$$
在 $0<\mu<1$，$d,t$ 的首组依次是 $u(1-2u)/2$、$-4zu(32u^3-32u^2+20u-45)$。由 $\delta u=d-u(1+u+O(1/w))$ 得 $\bar u=0$。$f$ 在此区间可能占优的仅为
$$
8N(u),\qquad 8(13u+5)M^2/w,
$$
$$
N(u)=6L_0u^3-8L_0u^2+9L_0u-4L_1u^2-2L_1u-28L_1-8L_2u-44L_2-16L_3.
$$
因此 $\mu\le1/2$。以 $v=1/M,q=M^2/w$ 为有限坐标。对上列三式，原每个单项除以 $w^N M^K$ 后的 $q,v$ 指数是 $N-j,2(N-j)+K-k$，其中原单项为 $w^jM^k$（已代 $XM=wMu$）；两数均非负。$v=0$ 时 $d,t$ 仍为上列系统，$f=8N+8q(13u+5)$。因而 $q_0=\operatorname{res}q=(4/5)E(E+1)(4E+7)L$。运动学 $\delta q=q(2u-1-o(1))$ 给 $2E q_0=-q_0$。令 $b=z^{-1/4}$，可写
$$
L=c_0+c_1 b^4+c_7 b^7+D_0 b^2,\qquad q_0=-D_0 b^2 .
$$
在 $v=0,u=0,q=q_0$，$t_u=180z,t_q=0,f_q=40$。故 $f=t=0$ 在此唯一决定 $u=U(v,z),q=Q(v,z)$ 的整幂级数。取 $\Delta=(A-z^2)Q^2v^4+2z Q^2v^3$，两项运动学余量为
$$
G=\delta U-d+U(1+U+\Delta),\quad H=\delta Q-Q(2U-1-\Delta),
$$
其中 $\delta b=-b(1-LQv^2)/2,\ \delta v=-Uv$。原行给出的前两阶数据为
$$
U_1=0,\quad Q_1=-2D_0(5b^4m+27)/(5b^2),\quad [H]_{v}=-108D_0/(5b^2).
$$
所以 $D_0=0$。随后
$$
[G]_{v^2}=-7b^8(637b^6c_7^2+200b^3c_1c_7+4c_1^2)/45,
$$
迫使 $c_7=c_1=0$。当 $L=c_0$，写 $\chi=-2Ak_1+4Am+2h_{12}-4$，原四阶系数为
$$
U_2=-b^4\chi/24,\quad U_3=0,\quad U_4=b^8\chi^2/12960,\qquad [G]_{v^4}=-7b^8\chi^2/25920 .
$$
得 $\chi=0$。此时 $u=q=0$ 代入 $f,t$ 对一切 $v$ 恒等为零；$q=0$ 的带分别至多为 $v^2,v^4$，已逐项检验。由双主元隐函数唯一性，实际的 $q\equiv0$，与 $q=M^2/w\ne0$ 矛盾。这排除全部极点并得定理。[完整旋度行与输运系数复算](../reproduction/proofs/spatial_algebraic_strain_projection.py)在旋转标架中取 $a=0,b=1$，给出这里的坐标情形。中心图的二次向量场和三次余量由[有限曲率方程](../reproduction/proofs/spatial_finite_curvature.py)给出。
