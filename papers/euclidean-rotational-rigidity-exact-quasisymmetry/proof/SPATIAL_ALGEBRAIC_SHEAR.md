# 剪切对曲率代数时整相位是一条代数曲线

在 $S=1$ 的变曲率实普通弧上固定实剖面，设 $w$ 代数于 $z=1/(4\kappa^2)$。则 $w,p,\tau$ 及全部导数都代数于 $z$。这包括 $w(z)$ 的全部实代数多值分支。

设 $w$ 非常数，令 $K_0=\mathbb C(z,w)$。写 $X=d/ds$、$L=w-p$、$M=z+m-\tau$。由 $Xw=2zw_zp=A+w^2-z^2+2zM$ 得 $L=\ell M+B$，其中 $\ell=-1/w_z\in K_0$ 是非零实函数，$B\in K_0$。反设 $M$ 超越于 $K_0$，已知全相位在 $K_0(M)$ 上有限。取 $M=\infty$ 上任一赋值。若 $XM\sim uM^e$、$e>2$，$M^{1-e}X$ 在 $K_0$ 的剩余代数扩张上诱导零导子。原 $D$ 行的最高阶是 $-16[(LX^2L+MX^2M)+(XL)^2+(XM)^2]$，系数 $-16(1+\ell^2)(e+1)u^2\ne0$。这里应变第 $j$ 阶射流赋权 $1+j(e-1)$，其余几何坐标权零；在 $e=2$ 全部项至多四权，最高微分总阶为二。于是 $XM=O(M^2)$，$\delta=X/M$ 保持赋值。以下小写 $\ell,r,o,Y$ 均为射影留数；$\delta z=-2z\ell,\ \delta w=2z$。

取 $M$ 作瞬时单位时 $Z=W=0,M=1,J=1+\ell^2\ne0$。$X^j(L,M)/M^{j+1}$ 全部有限，故 $r,o,Y$ 有限。由 `SPATIAL_FINITE_CURVATURE.md` 的完整有限曲率边界等式，$\ell,r,o,Y$ 满足 `spatial_homogeneous_certificate.build_system` 的射影场及 $C,\ldots,\delta^6 C=0$。在特征零中将七式和 $h(1+\ell^2)r-1$ 用 Singular `modStd(I,1)` 求约化 Gröbner 基，得到
$$
\ell+2184h/21025,\quad r+1456h/21025,\quad o,\quad Y-12376h/21025,\quad h^2+3048625/40768 .
$$
它要求 $145\ell^2+117=0$。$\ell$ 在原实弧是实函数，故 $r=0$。[从原齐次场生成七式并以 Singular 在特征零作确定性终检](../reproduction/proofs/spatial_vertical_shapes.py)

令 $c=\sqrt{1+\ell^2}$，$a=\ell/c,b=1/c,\Omega=o/c,\partial=\delta/c$，取实正的平方根芽。定义 $g=\Omega+2b$、$h_1=(Y+8\ell+5\ell o/2)/c^2$。$r=0$ 时，`spatial_finite_curvature.constant_amplitude` 的齐次恒等式及 $C$ 化为
$$
\partial a=-\Omega b,\quad\partial b=\Omega a,\quad
\partial g=h_1,\quad \partial h_1=0,\quad
h_1^2-a(6b+5g)h_1+(g^2-2)(4+gb-6b^2)=0.
$$
同时 $a^2+b^2=1$、$\partial z=-2za,\ \partial w=2zb$。剩余函数域在 $K_0$ 上有限，$\partial z\ne0$，故 $h_1\in\mathbb C$。若 $h_1\ne0$，取紧曲线上的 $g$ 极点。若 $b$ 有界，则 $h_1 b_g=a(g-2b)$ 迫使 $a\to0,b\to\pm1$，约束中的 $g^3 b$ 独占最高阶。若 $b$ 发散，则 $a/b\to\pm i$；约束中阶数比较强制 $b\sim g/6$，但 $h_1 b_g$ 有限而 $a(g-2b)$ 二阶发散。故 $h_1=0$ 且 $g$ 为常数。若 $g^2\ne2$，约束给常数 $b$，继而 $a$ 常、$\Omega=0$、$4-4b^2=0$，与 $a\ne0$ 矛盾。所以 $g^2=2$。若 $\Omega=0$，则 $b^2=a^2=1/2$，由 $w_z=-b/a$ 得 $w=\pm z+d_1$。否则 $\partial\log\Omega=-2a=\partial\log z$ 给 $\Omega=\lambda z$，$\lambda$ 是非零实常数；直接积分 $\partial w=2zb$ 得 $w=w_c-2a/\lambda$。所以
$$
(w-w_c)^2+(z-g/\lambda)^2=4/\lambda^2 .
$$

此圆在 $z=0$ 上有两个互异实点；在那里 $w_z=\pm1$。任选一个 $w_*\ne0$ 的点，置 $b_0=w_z(0)=\pm1$，$d=(A+w_*^2)/2>0$。因 $p$ 在 $K_0$ 上超越，延拓这个赋值到全相位时，可规定 $P=zp/d$ 的留数超越于 $\mathbb C$。令 $\nabla=(z/d)X$、$U=\nabla P$，故 $\nabla z/z=2P$。原运动学给 $z\tau/d=1-b_0 P+O(z)(1+P)$。

先证 $U$ 有界。否则 $\widehat\nabla=\nabla/U$ 保赋值，在 $P$ 的剩余代数扩张上为 $\partial_P$。$u=\operatorname{res}(\nabla U/U^2)$ 有限，由 Puiseux 展开可见。$D$ 的最高快阶、$F$ 的最高快阶只来自原物理微分符号
$$
16(Lp''+M\tau''-p'^2-\tau'^2),\qquad16(Mp'''-L\tau'''+p'\tau''-p''\tau').
$$
此处先乘各行的 $z$ 最高负幂，再取快阶。因为按 $p_j,\tau_j$ 权 $1+j$、$z$ 权 $-1$、$w$ 权零，原 $D,F_*=F+5w^2D/(3z)$ 全行权至多 $4,5$，而微分总阶分别至多 $2,3$，以下两首项均不受低权项影响。归一化 $(L,M)=(-P,b_0P-1)$、$(p_P,\tau_P)=(1,-b_0)$。所以 $(b_0-2P)u=2$，且 $(-1)(u_P+2u^2)=0$，因 $u_P=u^2$ 矛盾。

现在 $U$ 有界，$\nabla$ 保赋值。对 $z=0$ 的归一化射流，从 $P,1-b_0P$ 起作递推 $J_{j+1}=(\nabla-2(j+1)P)J_j$。逐项取 $D,F_*$ 的上述 $4,5$ 权组。第一行给
$$
(2P-b_0)\nabla U+16P^4-16b_0P^3-20P^2U+8P^2+12b_0PU+2U^2-2U=0 .
$$
代入其沿流微分后，第二行给
$$
f=48P^6-64b_0P^5-4P^4U+32P^4+8b_0P^3U-12P^2U^2-4P^2+8b_0PU^2+3U^3-3U^2+U=0 .
$$
剖面及 $w_*^2/d$ 全部相消。$f$ 与由第一行还原的 $\nabla f$ 必在 $\mathbb C(P)$ 上有公共根。在 $P=b_0$ 主元非零，两式成为
$$
3U^3-7U^2+5U+12,\qquad -18U^4+102U^3-214U^2+250U-40
$$
（后一式除以 $b_0$）。其次数未降，结式 $-611020800\ne0$，矛盾。[原物理行的权带、两项次数及非零结式](../reproduction/proofs/spatial_vertical_shapes.py)

最后对直线 $w=b_0z+d_1$ 在 $z=\infty$ 取超越留数 $P=p/z$，令 $\nabla=X/z,U=\nabla P$。此时 $\tau/z=1-b_0P+O(1/z)$，$\nabla(1/z)/(1/z)=-2P$。若 $U$ 有极点，上段相同的最高快符号适用；现在归一化 $(L,M)=(b_0-P,b_0P)$，有 $(b_0-2P)u=2$ 和 $(+1)(u_P+2u^2)=0$，同样矛盾。故 $U$ 有限，所有归一射流有限，且 $J=(b_0-P)^2+P^2\ne0$。取完整行最高曲率权即给出 $Z=1$ 的齐次普通相容轨道，与 `SPATIAL_ORDINARY.md` 的全复普通轨道排除相矛盾。此论证不需要 $A$ 或 $d_1$ 非零。

因此 $M$ 必在 $K_0$ 上代数。由 $L=\ell M+B$ 得 $p$ 也代数，且 $X=2zp\,d/dz$ 保持这个代数函数域。若 $w$ 常数，由恒剪切定理即为恒曲率。这是对全部代数剪切律的降维结论；一维代数相位上的真实闭轨仍需另证。
