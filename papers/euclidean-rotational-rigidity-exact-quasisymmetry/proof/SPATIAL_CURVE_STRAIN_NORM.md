# 一维空间相位的平方应变在零曲率处有界

设真实空间磁轴满足 $S=1$ 的物理相位方程，完整相位函数域在 $\mathbb C(z)$ 上有限，$z=1/(4\kappa^2)$ 非恒定。记 $X=d/ds,\ p=Xz/(2z),\ L=w-p,\ M=z+m-\tau$。在相位曲线的光滑紧化上，亚纯函数
$$
                            J=L^2+M^2
$$
在每个 $z=\infty$ 点均正则。该结论在复支上成立，其中允许两个应变分量各自发散。[无穷曲率端与有限极点的全局估计](SPATIAL_CURVE_ZERO_NORM.md)进一步给出全部极点的可能位置和阶数。

## 非零曲率对数斜率

[零曲率增长界](SPATIAL_CURVE_INFINITY.md)给出 $w,p,M=O(z)$。记 $C=\lim w/z,\ P=\lim p/z$。对 $P\ne0$，反设 $J\sim jz^s,\ j\ne0,\ s>0$。两个应变 $L\pm iM$ 均非恒零。算子 $X/z=2(p/z)z\partial_z$ 保持 Puiseux 赋值，杀掉有界芽的留数。两应变的对数导数除以 $z$ 有界，任意有限阶导数除以相应 $z$ 幂与各自原应变亦有界。因此在移动标架中归一化的所有射流都有留数。

将三个[物理等价行](../reproduction/proofs/spatial_null_first_correction.py)分别除以 $Jz^{h-2}$，权高 $h=4,5,7$。前两层的移动标架多项式都含因子 $J$。第一层给[齐次方程](../reproduction/proofs/spatial_homogeneous_certificate.py)，第二层为 $O(1/z)$。其余层在新的有界坐标下为 $O(1/J)$，趋零。上述误差的任意有限阶 $X/z$ 导数仍趋零。因而齐次标架方程及第三行的约束在留数点严格成立，去掉同比缩放后该点静止。

若归一化应变非零，由增长界末节知其平方和为零。共轭两图等价，取 $x=iz$ 缩放，齐次曲率坐标 $Z=-i$，第二应变为第一应变 $l$ 的 $i$ 倍。写 $W=w/x,\ q=2(W-l)$ 为留数，$q\ne0$。由 $XJ/(2J)$ 和第一应变的对数演化，归一化膨胀率与旋转率为 $\rho=qs/2,\ o=-i(\rho-q)$。运动学给 $W=-1$ 或 $W=2l+1$。在齐次场 $f$ 中先用 $f_o=qo$ 消去 $Y$，再用 $f_j=qj$（一次权坐标）、$f_Y=2qY$ 与 $C_0=0$。在 $W=-1$ 图，所得理想含 $s(l+1)(s+1)$；在 $W=2l+1$ 图含 $(l+1)^3$。两图中 $l=-1$ 都给 $q=0$。若两个归一化应变均为零，则 $C=P=\pm i$；取 $Z=1,\ W=P=i$，有 $\rho=is$。同组方程在此处理未知的 $o,Y$，消元理想含 $s(s+1)$。由此在所有 $P\ne0$ 图上均不能有 $s>0$。

## 曲率对数斜率趋零

当 $P=0$，运动学与零平方和给 $w/z\to\sigma,\ M/z\to1,\ \sigma^2=-1$。置 $H=w-\sigma z,\ n=L-\sigma M,\ K=zn$，严格成立
$$
                  XH=A+H^2+2\sigma K,\qquad
                  J=2\sigma (M/z)K+K^2/z^2 .
$$
这里 $n=o(z)$，故只须证 $K$ 有界。记 $p\sim c z^g,\ c\ne0,\ g<1$。若 $H\sim b z^\kappa$ 发散，$0<\kappa<1$。在第一物理行 $D$ 中代入上述运动学与 $M=z-\sigma(H-p-n)$，逐个单项比较可得以下三种情形。

* $\kappa>\max(0,g)$ 时唯一最高项为 $8\sigma z H^3$，排除。
* $0<\kappa<g$ 时唯一最高项为 $24\sigma z X^2H$，系数为 $96\sigma b c^2\kappa(\kappa+g)\ne0$。
* 若 $H$ 有限极限 $H_0$，取 $H-H_0\sim b z^\kappa,\ \kappa<0$。仅当 $g>0,\ -g<\kappa<0$ 才可能有 $XH$ 发散；此域同样由 $24\sigma z X^2H$ 排除。恒定的 $H$ 直接给出有界 $K$。

尚余 $0<\kappa=g<1$。定义
$$
 q=p/z,\quad t=1/p,\quad \delta=X/p,\quad
 h_j=X^jH/p^{j+1},\quad r_j=X^jp/p^{j+1},\quad r=r_1 .
$$
$q,t\to0,\ h_0\to B=b/c\ne0,\ r\to r_*=2g$，且 $h_j\to B j!r_*^j$。写 $\mathcal D=D/(zp^3),\ \mathcal F=F/(zp^4)$。它们是 $q,t$ 及这些射流的多项式。由定义，$\delta q=q(r-2),\ \delta t=-tr,\ \delta h_j=h_{j+1}-(j+1)rh_j$，对 $r_j$ 也有同式。于是 $\mathcal D,\delta\mathcal D,\delta^2\mathcal D$ 全部为必要方程。在 $q=0$ 上，它们对 $h_2,h_3,h_4$ 依次为线性，主元皆为 $24\sigma$。在 $q=t=0$，第一行是 $8\sigma(h_0^3-7h_0h_1+3h_2)$，故 $B=r_*$ 或 $B=6r_*$。

在整个 $q=0$ 面上，用头两个主元消去 $\mathcal F$ 的余式恒零。因此从 $\mathcal F$ 减去相同多项式系数乘**完整**的 $\mathcal D,\delta\mathcal D$，所得多项式可除以 $q$。所得商仍是每条候选支的必要方程。在该商的 $q=0$ 项再用上述三个主元消元，同时从完整商减去相同系数乘完整三行，得必要方程 $V=0$。其在 $q=t=0$ 的值为
$$
                 V_0=-\frac{8\sigma}{3}h_0
                         (h_0^2-h_1)(h_0^2-93h_1).
$$
代入 $h_1\to B r_*$ 排除 $B=6r_*$。

最后若 $K$ 有极点，令 $k_j=X^jK/p^{j+2}$。由 Puiseux 演化有 $k_j=O(k_0)$。运动学给 $h_1=h_0^2+At^2+2\sigma k_0$。因 $B=r_*$，有 $k_0\to0$，而 $t^2=o(k_0)$。继续求导，所有 $h_j$ 成为 $h_0,t,r_i,k_i$ 的多项式；置 $t=k_i=0$ 即得纯 Riccati 射流 $h_j=j!h_0^{j+1}$。对任意 $q,r_i$，完整的 $\mathcal F,\mathcal D,\delta\mathcal D,\delta^2\mathcal D$ 在纯 Riccati 射流上均被 $t^2$ 整除。前述减法与除 $q$ 保持这一性质，所以拉回的 $V$ 中不含 $k_i$ 的部分为 $O(t^2)$。含 $k_i$ 的一次部分在 $q=t=0$ 只能经 $V_0$ 的 $h_1$ 出现，$k_0$ 系数为 $2\sigma\,\partial_{h_1}V_0(B,B^2)\ne0$。所有余项是 $o(k_0)$。与 $V=0$ 矛盾，故 $K$ 有界。

[从原旋度行复算齐次定点、三个支撑面、整除和余式](../reproduction/proofs/spatial_curve_bounded_norm.py)
