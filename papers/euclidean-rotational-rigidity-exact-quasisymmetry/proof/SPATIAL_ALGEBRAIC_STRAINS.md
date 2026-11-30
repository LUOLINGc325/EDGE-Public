# 两个应变都代数于曲率时完整相位只有一维

在固定实剖面的 $S=1$ 变曲率普通实弧上，设 $L=w-p$ 和 $M=z+m-\tau$ 都代数于 $z=1/(4\kappa^2)$，没有单值要求。若 $M=0$，已由零第二应变定理降到一维。下设 $M\ne0$。若 $w$ 在 $k=\overline{\mathbb C(z)}$ 上超越，以 $w$ 为自变量在 $k(w)$ 的无穷远取赋值。原运动学 $Xz=2z(w-L), Xw=A+w^2-z^2+2zM$ 表明 $Y=X/w$ 保赋值且在 $k$ 上诱导 $E=2z\partial_z$。所以
$$
\operatorname{res}\frac{X^j V}{w^j}=(E+j-1)\cdots E V,\qquad V=L,M .
$$
令 $J=L^2+M^2$, $g=L E M-M E L$, $\chi=-2Ak_1+4Am+2h_{12}-4$。对原物理行 $D$ 取 $w^2$ 带，对 $F_* = F+5w^2D/(3z)$ 取 $w^3$ 带，得到
$$
(E^2+E/2)J=\chi/(8z),\qquad (E+2)(2E+7)g=0 .
$$
令 $x=z^{-1/4}>0$，在实正分支积分得 $J=a+bx+\chi x^4/24$, $g=cx^4+dx^7$，四个常数皆实。在代数函数域中 $t=(L+iM)/(L-iM)$ 满足
$$
\frac{dt/dx}{t}=-\frac{4i(cx^3+dx^6)}{J}.
$$
在每一个 $x=\infty$ 分支，代数函数的对数导数为 $q/x+o(1/x),q\in\mathbb Q$，故 $d=0$。若 $\deg J<4$，同理 $c=0$；若 $\deg J=4$，$1/x$ 项为非零纯虚数除非 $c=0$。于是 $g=0$、$L=KM$，$K$ 为实常数。$z=\infty$ 的任一分支有 $M\sim C z^{-\beta}$，其中 $C\ne0$，$\beta=0,1/8,1/2$ 中的一种，此处 $C$ 可不为实数。

因 $w$ 超越，在 $z=\infty$ 可保持 $W=w/z$ 为独立留数。$Y=X/z$ 保赋值，$Yz/z\to2W, YW\to-(1+W^2)$。第 $j$ 阶应变导数除以 $z^{j-\beta}$ 后留数分别为 $KC B_j(W), C B_j(W)$；从 $B_0=1$ 出发，
$$
B_{j+1}=2(j-\beta)W B_j-(1+W^2)B'_j .
$$
利用全部 $D$ 行的单项，三种 $\beta$ 的最高带依次为
$$
-16C^2(1+K^2),\quad -20C^2(1+K^2),\quad
\chi(1+W^2)-C^2(1+K^2)(24W^2+32).
$$
最后一式的常数项和二次项相减为 $-8C^2(1+K^2)\ne0$，全部矛盾。故 $w$ 在 $k$ 上代数。$p=w-L$，其余射流由 $X=2zp\partial_z$ 给出，整相位只有一维。实性只用于原轴上的 $a,b,c,d,K$，不对复极点作实性假设。脚本 [双应变权带复算](../reproduction/proofs/spatial_algebraic_strains.py) 只导入科研仓，直接验证两个剪切边界等式与三个曲率无穷远首项。
