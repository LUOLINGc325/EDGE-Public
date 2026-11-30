# 一维相位的剪切偏差在全部零曲率端正则

设 $S=1$ 的实普通弧给出的相位域在非恒定 $z=1/(4\kappa^2)$ 上有限。在光滑紧化每个 $z=\infty$ 点，取由该点唯一决定的 $\sigma=\lim w/z\in\{i,-i\}$。则
$$
          w=\sigma z+O(1),\qquad
          T_0=\frac{w^2+z^2+A}{2z}\quad\hbox{正则}.
$$
特别地，$T_0$ 的全部极点都在有限的 $z$ 纤维。实轴上 $T_0\ge\sqrt A$，运动学严格给 $XT_0=2wM+2(T_0-z)L$。下文只需处理前一篇[有界偏差定理](SPATIAL_CURVE_INFINITY_OFFSET.md)留下的 $p/z\to0$。

记 $H=w-\sigma z,\ n=L-\sigma M,\ K=zn$。因 $M/z\to1$，已有[平方应变有界性](SPATIAL_CURVE_STRAIN_NORM.md)给 $K=O(1)$。确切地说 $J=n(2\sigma M+n)$，而 $n=o(z)$。运动学给
$$
 XH=A+H^2+2\sigma K,\qquad M=z-\sigma H+\sigma p+\sigma n .
$$
反设 $H\sim b z^\gamma$ 发散，其中 $0<\gamma<1$。则 $XH/H^2\to1$，而 $X=2zp\,\partial_z$，故 $p/H\to g=1/(2\gamma)\ne0$。取 $q=H/z,\ t=1/H,\ \delta=X/H,\ U=1+t^2(A+2\sigma K)$。二小量均趋零，$q$ 相对于 $t$ 的阶为 $1/\gamma-1>0$。有
$$
 \delta q=(U-2g_0)q,\qquad \delta t=-Ut,\qquad
 g_j=X^jp/H^{j+1},\quad k_j=X^jK/H^j .
$$
各阶量有界，$g_j\to j!g$，且 $\delta g_j=g_{j+1}-(j+1)U g_j,\ \delta k_j=k_{j+1}-jU k_j$。在 Puiseux 芽上 $\delta=-Ut\partial_t$ 保持赋值。因而有限留数的 $\delta$-导数总趋零。

## 从原行消去一个导数

在原三条等价行中置 $z=(qt)^{-1},\ w=(\sigma+q)/(qt)$。设 $m_j=q t^{j+1}X^jM,\ n_j=X^jn/(q t^{1-j})$。代入
$$
 \begin{aligned}
 m_0&=1+\sigma q(g_0-1)+\sigma q^2 t^2 K,& n_0&=K,\\
 m_{j+1}&=\delta m_j+(2g_0+jU)m_j,&
 n_{j+1}&=\delta n_j+(-2g_0+jU)n_j .
 \end{aligned}
$$
分别将原行乘 $(qt)^h,\ h=4,5,7$，逐项合并后可依次除以 $q^3t^2,q^4t^2,q^5t^2$。所得多项式记为 $D,F,R$。在整个 $q=0$ 面，
$$
 D=16K-48k_1-8\sigma m^2+24h_{03}
     +t(-32\sigma Km-16Am+8Ak_1^{\rm prof}-8h_{12}+15).
$$
此处 $k_1=\delta K$ 是射流，$k_1^{\rm prof}$ 是固定的电流剖面系数。后文剖面系数简写为 $k_1^{\rm prof}$。

形式上设 $\delta K=S$，按此导子生成更高的 $k_j$。模 $q^{r+1}$ 的唯一多项式截断 $S_r$ 可逐阶生成。先取 $S_{-1}=0$；每步将当前第一行的 $q^r$ 项除以 $48$ 加入 $S_{r-1}$。这是因为第一行在 $q=0$ 对 $\delta K$ 的系数为常数 $-48$，高阶 $K$ 射流的系数都含 $q$。在每一步只需有限阶有界的 $g_j$。

在实际 Puiseux 解上 $\delta K-S_r=O(q^{r+1})$。初步直接用第一行。归纳时，定阶误差的各阶 $\delta$ 导数保持同一估计，实际沿流求导和用 $S_{r-1}$ 代入求导的差也满足它。第一行中除零面上的 $-48k_1$ 外，因更换射流而产生的每项误差均多一个 $q$。这证明了归纳式。用 $S_r$ 计算的后两行在真实支上也为 $O(q^{r+1})$。

在 $r=1$，后两行的 $q^0$ 系数对任意 $t$ 恒零。由 $S_0$ 和 $\delta K\to0$ 得 $K\to(\sigma m^2-3h_{03})/2$。第二行除以 $q$ 后在 $t=0$ 的整项为
$$
                  (1472K-64\sigma m^2+192h_{03})/3 .
$$
代入 $K$ 的留数，必须有 $224\sigma m^2-672h_{03}=0$。实剖面迫使 $m=h_{03}=0$，从而 $K\to0$。

## 退化剖面也无解

在此剖面，原来全部 $D,F,R$ 的每个单项都含 $t$ 或至少一个 $K$ 射流。原行的全项扫描直接验证这一点。因此 $S_r$ 的所有 $q$ 系数以及代回后第二、三行的所有 $q$ 系数都属于理想 $(t,K)$。归纳中用到 $\delta t=-Ut,\ \delta K=S_r$，它们保证替代导子保持该理想。

选有限的 $r$ 使 $q^r=o(t)$。代入 $S_r$ 后的第二行除以 $q$，其 $q^0,t^0$ 项就是 $1472K/3$，高 $q$ 次各项均为 $O(q(|K|+|t|))$，截断误差是 $o(t)$。故 $K=O(t)$。这一步对 $q,t$ 的任意正有理相对阶都成立。

令 $V=K/t,\ v_j=k_j/t$。三行均可整体除以 $t$；相应的新导子有
$$
 U=1+t^2(A+2\sigma t V),\qquad
 v_0=V,\quad v_1=\delta V-UV,\quad
 v_{j+1}=\delta v_j+(j-1)U v_j .
$$
第一行在 $q=0$ 对 $\delta V$ 的主元仍为 $-48$。按前节消至 $q^1$。在 $q=t=0$ 用 $\delta V\to0$ 得
$$
 \lim V=(-8Ak_1^{\rm prof}+8h_{12}-15)/64.
$$
将此值及 $g_j\to j!g$ 代回后两行除 $q$ 的留数，它们分别为
$$
               40(h_{12}-Ak_1^{\rm prof})-68,\qquad
          \sigma\{152(h_{12}-Ak_1^{\rm prof})-263\}.
$$
两式无共同零点。故 $H$ 在 $p/z\to0$ 时同样有界，结论成立。

[重建三条物理行、各次整除及两个不相容的有理数](../reproduction/proofs/spatial_curve_infinity_slow_offset.py)
