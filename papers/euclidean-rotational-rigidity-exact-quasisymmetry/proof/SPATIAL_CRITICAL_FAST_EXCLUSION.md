# 一阶快极点的六阶输运矛盾

固定任意实横向剖面，取三个独立构形所给的一般无穷远赋值。若 $\eta=m^2-3\sigma h_{03}\ne0$，则归一化挠率导数不能有一阶极点。结合原有的小阶结论，这个剖面的每一个快极点都必须满足 $\beta>1,\ 3<h\le 3+\beta$。以下证明排除重平移根的全部十五个复代数候选，包括三个实剖面值。

沿用[五阶消元](SPATIAL_FAST_TRANSLATION.md)的 $W,L,r,B,d,P,s$，并置 $U=W+1$。冻住某点的原快时间尺度 $e_f$，作沿流微分之后，再由瞬时 $r$ 归一化。写
$$
 \epsilon=e_f/r,\qquad B/r=-1+\epsilon u,\qquad P/r=4/U+\epsilon v,\qquad \Sigma=Ls/U .
$$
二阶角变量除以 $r^2$。五阶定理已证明 $u,v$ 有界，且
$$
 S=\operatorname{res}\Sigma,\qquad
 Y=\operatorname{res}[(u-2L-2)/U],\qquad \theta=h_{12}-Ak_1+2Am
$$
同属确定的十五次数域 $K=\mathbb Q[S]$。此处的等式是对某一复嵌入取值。$S$ 的最小多项式不可约，$Y,\theta$ 是该域的指定元素，与两个独立的瞬时构形 $U,L$ 无关。五阶证明使用的三个多项式和一次子结式确定这些元素，所以在 $K$ 内的非零元对每个候选均非零。

## 原行和单位主元

在径向首行 $R_0$ 对 $d/r^2$ 的主元为 $-4$，先逐阶消去它。原始三行都保留到六阶，使用
$$
 N=-\frac{\eta^3\epsilon^3s^2}{2L(P/r)^3}
     +\frac{\eta^6\epsilon^6s^4}{8L^3(P/r)^6}
     +O(\epsilon^9).
$$
对每一种曲率降权 $k$ 和快导数阶差 $j$，纯特征项的阶为 $k+j-3$，正规部分的第 $n$ 个横向系数的阶为 $k+j+3n$。证书遍历原来的所有权带，保留达到六阶的项，并对 $\sigma^2=-1$ 作约化。由原行分别以主元 $-16,16$ 解出径向二阶、角向三阶射流，求取三个沿流行 $H_0,H_1,H_2$。求导时用实际 $P,s$ 的快速度。[六阶原行](../reproduction/proofs/spatial_fast_sixth_jets.py)

令 $G=(H_0,H_1,H_2+4H_1)/\epsilon^2$，写 $G=Q+\epsilon T+\epsilon^2 M+\epsilon^3 N_1+O(\epsilon^4)$，三个分量下标为 $0,1,2$。五阶原行给出多项式恒等式
$$
 Q_2=0,\quad Q_0=a v+b,\quad Q_1=c v+d_0,\quad
 aT_2=(\alpha-gc)Q_0+agQ_1 ,
$$
其中 $\alpha=\partial_vT_2$，且 $(ad_0-cb)g=a(T_2-\alpha v)-\alpha b$。所以第三个正则方程的前两项恰为 $F+\epsilon F_1$，其中
$$
 F=aM_2-(\alpha-gc)T_0-agT_1,\qquad
 F_1=a(N_1)_2-(\alpha-gc)M_0-agM_1 .
$$
与前两行合并，待解三元组为 $(u,v,s)$。其零阶值为
$$
 u=UY+2L+2,\qquad s=US/L,\qquad v=-b/a .
$$
取 $L=1,2$ 与 $U=3,4$ 的四种组合。在每个截面，代入后 $Q_0,Q_1,F$ 均为零，$a$、前两式对 $(u,v)$ 的行列式以及消去这两元后 $F$ 对 $s$ 的导数均为 $K$ 的单位。证书在数域中作带余除法逐个检验。这些同样是一般构形的单位。因而对任何实际解，隐式方程唯一确定 $\Sigma=S+\epsilon\Phi(L,U)+O(\epsilon^2)$。$\Phi$ 是构形的有理函数，四个样点均为正则点。此处允许最初赋值有分歧，单位雅可比逐阶决定系数，仍给出同一展开。[截面方程](../reproduction/proofs/spatial_fast_critical_sections.py)

## 沿流的必要等式

以 $D$ 表示原冻尺度快导子除以瞬时 $r$。原运动学给出
$$
 D\epsilon=2\epsilon+O(\epsilon^2),\quad
 DL=2L+O(\epsilon),\quad DU=\epsilon U(2+2L-U)+O(\epsilon^2).
$$
第一式使用 $r'=-2r^2+O(\epsilon r^2)$。由 $L'=L(r-B-dx)+BN$、$s'=(-2r-dx)s$、$dx=2e_f(W-L)$，可得
$$
 D\log\Sigma=-\epsilon(u+3U-2-2L)+O(\epsilon^2)
            =-\epsilon U(Y+3)+O(\epsilon^2).
$$
这些导数按同一个 $e_f$ 计算。归一化后 $\epsilon$ 是原射影径向速度的倒数，也可直接用原相位场对隐式解求导。导子保赋值。代入上段的唯一展开，得到
$$
 2L\partial_L\Phi+2\Phi=-SU(Y+3).
$$
在固定 $U$ 时，$I(L,U)=L[\Phi(L,U)+SU(Y+3)/2]$ 因此与 $L$ 无关。令 $D_U=I(2,U)-I(1,U)$，必要条件是 $D_3=D_4=0$。

最后以 $-[T_0,T_1,F_1]^t$ 为右端，用上段的三个单位主元解出 $s$ 的一阶系数，乘 $L/U$ 即为 $\Phi$。在 $K$ 上保留所有自由剖面单项式，含复相位的乘积先按 $\sigma^2=-1$ 约化。两个 $D_U$ 共有十五个非常数单项式。取列 $k=H_{03}h_{04}$，其中 $h_{03}=\sigma H_{03}$。对每一非常数列 $j$，逐一验证
$$
 (D_3)_k(D_4)_j-(D_4)_k(D_3)_j=0\quad\text{于 }K .
$$
但 $(D_3)_k(D_4)_1-(D_4)_k(D_3)_1\ne0$，下标 $1$ 表示常数列。两项非零的算术复核如下。在素数 $1009$ 的简单取值 $S=576$ 处，$Y=207,\theta=478$，主元 $(D_3)_k$ 为 $936$，常数列行列式为 $220$。所有零小行列式均直接在特征零中检验。两条必要等式线性组合后等于非零常数，任何真实剖面均不能满足。这里两个不同的 $U$ 截面对应同一组固定物理剖面系数。

在复现材料的 `proofs` 目录运行 `python spatial_fast_critical_transport.py` 可从原始物理行重建上述四个截面的全部算术。[数域计算与秩检验](../reproduction/proofs/spatial_fast_critical_transport.py)
