# 非圆磁轴在有限曲率、挠率无穷处的必要条件

**定理。** 对共同核分支中任一实际非圆闭磁轴，记 $z=\kappa^2/4,\ p=\kappa'/\kappa,\ t=\tau-m$。在支配一般有限曲率 $z$ 的任何边界因子上，若 $p,t$ 至少一个有极点，两者必有**同阶极点**，而且
$$
                          \overline{p/t}=i\quad\text{或}\quad -i .
$$
这里上划线表示取因子上的剩余值。每条实际非圆候选都必须具备支配 $t=\infty$ 的这样的复因子。在 $\mathbb C(z)[p,t]$ 中，其构形曲面的既约方程可归一成最高总次项恰为 $(p^2+t^2)^l,\ l\ge1$。固定剖面后，除有限个可能的曲率值外，曲率处于紧区间时，曲率的对数变化率和挠率在全部实候选上都有统一上界。单条光滑闭轴本身的曲率和挠率当然有界。[相函数域的有限性](COMMON_KERNEL_PHASE.md) · [极点因子的存在与切向性](COMMON_KERNEL_ALGEBRAIC.md#挠率极点处的物理弧长导子)

此外，$d=p^2+t^2$ 与 $z$ 也必须代数独立。因此至少有一个上述因子是 $d$ 的极点。在**每一个**这样的极点上，若 $\theta$ 是 $d$ 的极阶与 $t$ 的极阶之比，则 $0<\theta<2$，且取适当的有限根后
$$
             \overline{\,zt/d^{1/\theta}\,}=C\in\mathbb C^\times,\qquad
             W=o\!\left(t^{\min(1+\theta,(3+\theta)/2)}\right).
$$
这把有限曲率处必须出现的复极点收束到显式的首项及严格的剪切上界。由同一代数独立性，还可选择曲率与横向能量同时增大、比值取一般值的极点，在那里必须有横向剪切严格快于挠率增长。该结论对远离能量比值 1 的紧集一致。[曲面范数与原方程的联合排除](COMMON_KERNEL_JOINT_BOUNDARY.md)

## 挠率极点处的导数

由曲面定理，函数域有限于 $\mathbb C(z,t)$，因此这样的素因子必存在，且其剩余域是 $\mathbb C(z)$ 的有限扩张。已经证明每个这样的因子对饱和弧长方向不变，$p$ 的极阶等于弧长场 $X$ 的极阶。于是 $D=X/p$ 在因子的一般点正则且切向，保持赋值环及其极大理想，$Dz=2z$。特别地，它不会增加任何亚纯函数的极阶。把 $t$ 的极阶归一为 1，记 $p$ 的极阶为 $\alpha>0$。下文的 $O(t^\gamma)$ 均指沿该赋值的增长界，在正规化和所需的有限分歧后使用。

令 $W=hw,\ h=ef,\ E=eh\ne0,\ H=p^2+t^2+z$。所用原方程为
$$
 XH=2zW,\quad XW=E+\frac{ht}{2z},\quad
 J=tXp-pXt-(2H-z)t,\quad L=XJ+6zWt-3hp/2-cH,
$$
$$
 XL=a z W^2+4A_*z+2Ezt+h(H-m^2)/4+3\lambda_* /(4z),
 \qquad a=12\lambda_*/h^2\ne0 .
$$
还要使用原始混合旋度方程 $X\mathcal M+6h\Pi=0$。其中 $\mathcal M$ 关于 $w$ 的纯三次、纯二次项依次为 $-24\lambda_*w^3,-9c_{03}e w^2$，下面以 $\mathcal M_*$ 表示扣去这两项后的原函数。把 $XH$ 代入 $L$ 的定义可精确写成
$$
 L=t(X^2p+2pXp+4pz)-pX^2t-(2p^2+z)Xt-3hp/2-cH . \tag{1}
$$
由于 $X=pD$，每次 $X$ 至多使增长指数加 $\alpha$。记 $M=\max(1,\alpha)$，由 (1) 和第三漂移知
$$
 W=O\!\left(t^{\max((1+4\alpha)/2,\ (2M+\alpha)/2)}\right).
$$
这个次数严格小于 $2M+\alpha$。在 $H$ 有恰好 $2M$ 阶的极点时，取 $r=\sqrt H$ 作展开的大参数，则 $D r/r=zW/(pH)=o(1)$。因此 $D$ 在 $r^\gamma f(z)$ 的最高层上作用为 $r^\gamma D_0 f,\ D_0=2z\,d/dz$。严格地说，在一条有限分歧后展开为 $r^{-1}$ 的 Puiseux 级数，系数在 $\overline{\mathbb C(z)}$，保持 $r$ 固定的 $z$ 偏导逐项作用。剩余域及这些有限扩张中的 $D_0$ 常数都是复常数。

## 两种不等阶情形

若 $0<\alpha<1$，则 $t/r\to\sigma=\pm1,\ p\sim r^\alpha P(z)$，且 $W=O(r^{1+3\alpha/2})$。在原始两槽中用 $tXt=z(W-p)-pXp$ 及其导数消去 $Xt,X^2t$。逐个单项式比较次数得到
$$
 \mathcal M_*=-2pt^4/z^2+o(r^{4+\alpha}),\qquad
 \Pi=o(r^{4+2\alpha}).
$$
纯剪切项的导数也是 $o(r^{4+2\alpha})$，因为 $XW=O(r)$。混合方程遂要求 $D_0(P/z^2)=0$，所以 $P=Cz^2,\ C\ne0$。于是 $Xp\sim4p^2,\ X^2p\sim32p^3$。

从精确能量式还有 $Xt=O(r^{\max(\mu,3\alpha)-1})$，其中 $\mu\le1+3\alpha/2$ 是 $W$ 的增长指数。在 (1) 中除 $-cH$ 以外，最高项为 $40tp^3$。例如 $pX^2t,\ (2p^2+z)Xt$ 的次数至多 $2\alpha+\max(\mu,3\alpha)-1<1+3\alpha$。当 $\alpha$ 很小时也有 $\mu-1<2\alpha$，所以 $Xt=o(r^{1+\alpha})$。又 $XH=2zW=o(r^{1+4\alpha})$。因此
$$
               XL\sim480\,\sigma P^4 r^{1+4\alpha}.
$$
若 $\alpha>1/4$，第三漂移要求 $2\mu=1+4\alpha$。此时 $\mu>1-\alpha$，而 $DW=O(r^{1-\alpha})$，故 $W/r^\mu$ 的首项是复常数。右端的这一层正比于 $z$，左端正比于 $z^8$，矛盾。若 $\alpha=1/4$，右端在 $r^2$ 层只可能是 $z$ 的仿射函数，同样矛盾。若 $\alpha<1/4$，要抵消 $h r^2/4$ 必有 $\mu=1$，此时 $W/r$ 的首项仍为常数，无法在变化的 $z$ 上抵消。以上比较中，若某个更高的 $W^2$ 项独自出现，第三漂移已直接排除它。

若 $\alpha>1$，则 $p/r\to\sigma=\pm1,\ t\sim r^\gamma T(z)$，其中 $0<\gamma=1/\alpha<1,\ W=O(r^{2+\gamma/2})$。这次用能量式消去 $Xp,X^2p$，在保留 $t,Xt,X^2t$ 的图上逐项比较，得到
$$
 \mathcal M_*=2p^5/z^2+o(r^5),\qquad \Pi=o(r^6).
$$
纯剪切项的导数次数至多 $4+2\gamma<6$。因为 $p/r\to\sigma,\ D r/r=o(1),\ Dz=2z$，有 $X(2p^5/z^2)/r^6\to-8/z^2\ne0$，与混合方程矛盾。[两张图中全部单项式的端点次数检验](../reproduction/proofs/common_kernel_torsion_boundary.py)

## 同阶时的剩余曲线

只剩 $\alpha=1$。若 $u^2+1=0$，立即有第一种斜率。否则 $H$ 与 $t^2$ 同阶，仍可取 $r=\sqrt H$。写 $P=\overline{p/r},\ T=\overline{t/r}$ 和 $Y=P D_0$，上划线表示取有限剩余值。则 $P,T\ne0,\ P^2+T^2=1,\ Yz=2zP$。设 $j=\overline{J/r^3},\ n=\overline{L/r^4},\ W_0=\overline{W/r^{5/2}},\ A=a W_0^2$。若 $W_0\ne0$，由 $DW=O(1)$ 知其为常数。于是 $A$ 也是常数，且
$$
 j=TYP-PYT-2T=-(D_0+2)T,\quad
 YP=T(j+2T),\quad YT=-P(j+2T),\quad
 Yj=n,\qquad Yn=A z .
$$
在 $\mathcal M_*$ 取 $r^5$ 层，所得
$$
 B=\frac{(j-T)n-Pj^2+2P}{z^2},\qquad
                  YB=\frac{3A T}{z}. \tag{2}
$$
后一式使用纯三次剪切项的导数 $-72\lambda_*w^2(e+t/(2z))$。纯二次项的导数和 $6h\Pi$ 在 $r^6$ 层均为零。复算在原始槽中保留全部五次项，利用 $YP=T(j+2T)$ 与 $Y^2P=Tn-P(j+2T)(j+4T)$，在圆锥关系 $P^2+T^2=1$ 上逐项核对。[最高原函数与两个无穷远系数](../reproduction/proofs/common_kernel_torsion_boundary.py)

若 $A\ne0$，在剩余曲线上任取 $z=\infty$ 的上方点。若 $T$ 有界，$P,j,Y^2j$ 都有界，与 $Y^2j=Az$ 矛盾。故 $T\sim C z^\gamma,\ \gamma>0,\ P\sim q T,\ q^2=-1$。从 $j\sim-2(1+\gamma)T$ 依次求导得到 $\gamma=1/3,\ Az\sim64T^3/27$。将同一首项代入 (2)，有 $B\sim-qA/(4z)$，因而 $YB\sim-AT/(2z)$。这与所需的 $3AT/z$ 矛盾。故 $A=0$。

此时 $n$ 为常数。若 $n\ne0$，令 $s=j/n$，则 $Ys=1$。在 $s=\infty$ 处 $P=(dz/ds)/(2z)=O(1/s)$，所以 $T\to\pm1$，$TP'-PT'-2T$ 有界，这与 $j=ns$ 矛盾。因此 $n=0,\ j$ 也恒定，(2) 给出 $P(2-j^2)/z^2$ 为常数。如果 $j^2\ne2$，则 $P=c z^2,\ c\ne0$，而 $j=-(D_0+2)T$ 给 $T=-j/2+C/z$。二者不可能满足 $P^2+T^2=1$。故 $j^2=2,\ T=-j/2+C/z$。还须检验这整族剩余曲线能否延回原方程。

## 延回原方程时的剪切阶数

置 $s=1/r,\ P_s=sp,\ T_s=st,\ j_s=s^3J,\ n_s=s^4L,\ Q=zWs^3,\ \mathcal Y=sX$，下标 $s$ 指完整缩放状态。记 $j_0=\lim j_s,\ T=-j_0/2+C/z,\ P=\lim P_s,\ T_\infty=-j_0/2,\ P_\infty=\lim_{z\to\infty}P$。在剩余曲线上 $P_\infty^2=T_\infty^2=1/2$，且 $Y=2zP\partial_z$。在完整函数域内有
$$
 \mathcal Y=2zP_s\partial_z-Qs\partial_s,\quad P_s^2+T_s^2=1-zs^2,\quad
 \mathcal Y W=hT_s/(2z)+Es ,
$$
$$
 \mathcal Y j_s=n_s+cs^2+3hP_s s^3/2-3Q(j_s+2T_s),\qquad
 (\mathcal Y+4Q)n_s=a z W^2s^5+h s^3/4+O(s^4).
 \tag{3}
$$
这些展开的系数都在 $\overline{\mathbb C(z)}$，对每一条固定分支，所需幂次的分母有界。若 $W\sim W_*s^{-\mu}$，则 $\mu<5/2$，且 $\mu>0$ 时 $W_*$ 为非零常数。$W$ 不可能恒为零。令 $b=3-\mu,\ Q\sim zW_*s^b$，且在 $\mu>1$ 时令 $k=5-2\mu=2b-1>0$。

为明确原始混合槽在这一级对所有剖面的依赖，写 $k_s=n_s+cs^2+3hP_s s^3/2$，即 $s^4(XJ+6zWt)$，并令 $\Phi=z^2s^5\mathcal M_*$。在普通剩余点 $P,T\ne0$ 有以下解析展开
$$
\begin{split}
 \Phi={}&P_s(2-j_s^2+2m j_s s-2m^2s^2)+(j_s-T_s)k_s\\
        &-zs^2P_s(j_s^2+2T_s j_s)-Q(j_s^2+8T_s j_s+6+4T_s^2)
          +O(s^3,sQ,s k_s,Q^2,Q k_s,k_s^2).
\end{split}\tag{4}
$$
余项表示括号中各单项式生成的理想。直接复算时先保留 $d=P_s^2+T_s^2,\ Z=zs^2$。在固定缩放下取 $U=s^2Xp=[P_s(Q-P_s Z)+T_s(j_s+(2d+Z)T_s)]/d$，再沿方程求 $s^3X^2p$。把它们代入同一个原始槽，得到在 $Q=k_s=Z=0$ 的三个物理 $s$ 层及对 $Q,k_s,Z$ 的线性系数。最后置 $d=1-Z$ 即为 (4)。纯三次剪切项与 $6h\Pi$ 给出
$$
 (\mathcal Y+5Q)(\Phi/z^2)
   =3a W^2T_s s^5/z-\beta W^2 s^6
       +O(s^3)+O(Ws^5),\qquad \beta=9(1-8e\lambda_*/h^2)>9 .
 \tag{5}
$$
此处 $O(s^3)$ 包括有界的 $j_s,T_s$ 对源项的贡献。各式均从两个原始槽核对，在 $z=\infty$ 的比较只在先取出的系数函数上进行。[逐个径向系数及留数复算](../reproduction/proofs/common_kernel_torsion_boundary.py)

以下反复使用同一条代数事实。若 $Y f=c_0$ 为常数，且 $f$ 代数于剩余曲线，则 $c_0=0$。确因 $dz/(2zP)$ 在 $z=\infty$ 上方有非零留数，有限分歧只会乘以正整数。若 $Yf=0$，则 $f$ 为常数。由 (3) 逐幂比较，$n_s$ 在 $\min(2,b,3,5-2\mu)$ 以下的系数均为零，$j_s$ 在这些幂次的系数为常数。归纳步骤中先由第二式得到 $Y n_\rho=0$，再由第一式得到 $Y j_\rho=n_\rho$；较低的 $j$ 系数为常数，$Qs\partial_s$ 尚未作用到这一阶。

**若 $\mu<1$**，则 $n_s=O(s^2),\ b>2,\ 5-2\mu>3$。由 (3) 在三次以下得到 $n_\rho$ 恒定，在三次处则 $Y n_3=h/4\ne0$，与留数矛盾。

**若 $1\le\mu<2$**，则 $1<b\le2,\ 5-2\mu>b$。至 $b$ 阶，(3) 给出 $n_b$ 为常数，且
$$
 Yj_b=n_b+\mathbf1_{b=2}c-3zW_*(j_0+2T)
     =n_b+\mathbf1_{b=2}c-6CW_* .
$$
故此右端为零，$j_b$ 为常数，$k_s$ 的 $b$ 阶系数为 $6CW_*$。由 (4)、(5)，在 $b$ 阶以前 $2-j_s^2+2m j_s s$ 的系数逐个为零。若首次有非零常数系数，将要求 $P/z^2$ 恒定，与其在无穷远的行为矛盾。在 $b$ 阶，(5) 仍要求 $\Phi_b/z^2$ 恒定。但此时 (4) 给出 $\Phi_b=-2zW_*+O(1)$ 于 $z=\infty$。确实 $j_0^2+8T_\infty j_0+6+4T_\infty^2=2$。若 $b=2$，几何项中的 $z(j_0^2+2Tj_0)=2Cj_0$ 也有界。故 $\Phi_b/z^2$ 有非零的一次衰减项，矛盾。

**若 $2<\mu<5/2$**，则 $0<k<b<1$。在 $k$ 阶以前，(4)、(5) 同理使 $j_s-j_0$ 与 $n_s$ 均无非零系数。在 $k$ 阶有 $Y n_k=A_*'z,\ Y j_k=n_k$，其中 $A_*'=aW_*^2\ne0$。在 $z=\infty$ 处，若这些亚纯系数存在，就须有
$$
 n_k\sim A_*'z/(2P_\infty),\qquad j_k\sim A_*'z/(4P_\infty^2).
$$
由 (4) 有 $\Phi_k=(j_0-T)n_k-2Pj_0 j_k$，故 $Y(\Phi_k/z^2)\sim A_*'T_\infty/z$。而 (5) 要求首项为 $3A_*'T_\infty/z$，矛盾。

## 唯一同阶共振也不能延回

只余 $\mu=2,\ b=k=1$。令 $A'=aW_*^2\ne0$。由 (3) 有 $Y n_1=A'z$，于是 $dn_1=A'dz/(2P)$。由 $T=T_\infty+C/z$ 可知，在 $z=\infty$ 处 $1/P=1/P_\infty+(T_\infty C/P_\infty^3)z^{-1}+O(z^{-2})$。全微分无留数，故 $C=0$。以下 $P=P_\infty,\ T=T_\infty$ 均为非零常数。

在一次以下，$n_s,j_s-j_0$ 的各系数仍为零。一次方程给 $Yj_1=n_1,\ n_1=A'z/(2P),\ j_1=A'z/(4P^2)+\text{常数}$，其中 $n_1$ 的积分常数由留数排除。令 $M_s=\Phi/z^2$。由 (4) 一次项的 $z^{-1}$ 系数为 $-A'T/(2P)-2W_*$，一次方程 $Y M_1=3A'T/z$ 要求
$$
        A'=2P W_*/T,\qquad M_1=m_1/z,\qquad m_1=-3A'T/(2P).
$$
这里 $M_1$ 的常数项为零，因为其显式表达式在无穷远衰减。

再看 $s^2$ 系数在 $z=\infty$ 展开时的常数项。设 $K_s=s^2W$，则 $(\mathcal Y+2Q)K_s=s^2(hT_s/(2z)+Es)$，所以 $K_\rho$ 在一次以下恒定，且 $K_1=-(W_*^2/P)z+O(1)$。由精确的 $j_s=T_s\mathcal YP_s-P_s\mathcal YT_s-(2-zs^2)T_s$ 与 $P_s^2+T_s^2=1-zs^2$，在一次以前及一次处都有 $j_\rho=-(D_0+2)T_\rho$。因此一次以下的 $T_\rho$ 是常数乘 $1/z$，$P_\rho=O(1/z)$，而
$$
 T_1=t_1 z+O(1),\quad t_1=-A'/(16P^2),\qquad
 P_1=p_1 z+O(1),\quad p_1=A'T/(16P^3),\qquad
 K_1=k_1z+O(1),\quad k_1=-W_*^2/P .
$$

在 (5) 的左端，$Y M_2=2Pz\partial_z M_2$ 的常数项为零，在任意有限的 Puiseux 分歧上亦然。其余对常数项的贡献只有 $2zP_1\partial_z M_1$ 与 $4zW_* M_1$。这也涵盖中间的分数幂。具体地，$M_\rho=0$ 对 $0<\rho<1$ 成立；对 $1<\rho<2$，(5) 的该阶右端在无穷远为 $O(1/z)$，因其中来自 $K_s,T_s$ 的系数均处于一次以下。$Q M_s$ 和 $Qs\partial_s M_s$ 从二次开始。由归纳 $Y M_\rho=O(1/z)$，故 $M_\rho$ 有界，乘上一次以下的 $P_\ell$ 作导数没有常数项。在右端，$3aK_s^2 T_s s/z$ 只在 $K_1,T_1$ 的线性增长项上给出常数，而 $-\beta K_s^2s^2$ 直接留下 $-\beta W_*^2$。综合所得
$$
          -2p_1m_1+4W_*m_1
              = 3A'(2k_1T/W_*+t_1)-\beta W_*^2 .
$$
用 $A'=2P W_*/T,\ P^2=T^2=1/2$ 化简，左端减右端恰为 $(\beta+3)W_*^2$。因 $\beta>9,\ W_*\ne0$，矛盾。故在每个支配 $t=\infty$ 的因子上，非零的普通半径情形全被排除，剩余只能有 $\overline{p/t}=\pm i$。[二次共振的精确符号核对](../reproduction/proofs/common_kernel_torsion_boundary.py)

## 反向投影与实轴上的有界性

还须检查某个支配一般有限 $z$ 的因子上会否只有 $p$ 有极点而 $t$ 有限。若饱和方向横截该因子，取一般横截流线，$z$ 在其上变化并趋于有限非零的 $z_0$。若 $p\sim C(z-z_0)^{-\rho},\rho>0$，则 $H\sim p^2,\ W=p\,dH/dz$ 有 $3\rho+1$ 阶的极点，$XW=2zp\,dW/dz$ 发散，与有界的剪切方程矛盾。若方向切向，由 $Dz=2z$ 和 $z$ 在因子上非常数，$D=X/p$ 在一般点正则且切向。此时可在前述 $p$ 占优的图取 $\gamma=0$，$t$ 及其 $D$ 导数均有界。$(1)$ 先给 $W=O(p^2)$，再有 $\mathcal M_*=2p^5/z^2+o(p^5)$，其混合导数仍有非零首项。原槽的次数检验在这个端点也严格成立。因此每一个 $p$ 极点都是 $t$ 极点。

把 $\mathbb C(z)$ 作为底域，取构形曲线的光滑射影模型。上文表明 $p$ 在 $t$ 有限处整，因而在 $\mathbb C(z)[t]$ 上整。可由函数域的各个共轭直接看出这一点，最小首一方程的系数在每个有限 $t$ 处无极点，必为 $t$ 的多项式。在 $t=\infty$ 上所有共轭首项为 $it$ 或 $-it$，实系数使两种符号的总重数相同。因此关于 $p,t$ 的最高总次项就是 $(p^2+t^2)^l$。固定剖面只出现有限多个构形曲面，它们的首一方程系数只有有限个 $z$ 极点。避开这些值的任一紧实区间上，若实 $p,t$ 中至少一个无界，按 $\sqrt{p^2+t^2}$ 除至最高次数并取极限，首项 1 将等于零，矛盾。相消的复方向由[共同核刚性](COMMON_KERNEL_RIGIDITY.md)判定。

## 每条实际候选都需要一个横向能量极点

假设 $H$ 代数于 $z$，在对应有限系数扩张中写 $H=F(z)$。撇号在此段表示对 $z$ 求导。若 $F'=0$，则 $W=0$，剪切方程已给 $t=-2ez$，违反 $z,t$ 代数独立。故 $F'\ne0$。由能量和剪切方程有
$$
 W=pF',\qquad Xp=(E+ht/(2z)-2zp^2 F'')/F',\qquad
 Xt=p[z(F'-1)-Xp]/t .
$$
$t$ 在系数域上超越，且 $p^2+t^2=F-z\ne0$，这些是完整圆锥函数域上的恒等式。于 $t=0,\ p=\pm\sqrt{F-z}$ 处，若 $z(F'-1)-Xp$ 的常数项非零，则 $Xt$ 有一阶极点。此时 $J$ 有一阶极点，$X^2J$ 有五阶极点，因为 $Xz$ 有限而 $Xt\sim c/t,\ c\ne0$。第三漂移中的其余项至多有一阶极点，矛盾。故
$$
 F' z(F'-1)=E-2z(F-z)F'' .
$$
再代回 $Xt$，精确得到 $Dt=-h/(2zF')-2z(F''/F')t$。因而 $D(F't-h/(4z))=0$。沿实际的实弧，这个表达式为常数，使 $t$ 代数于 $z$，同样矛盾。因此 $d=H-z$ 在一般 $z$ 的紧化曲线上非常数，必有极点。这些极点都属于已证的相消方向。

## 相消后仍发散的每个能量分支

取 $d$ 的任一极点，令 $\theta$ 为其相对 $t$ 的极阶，$q=\overline{p/t}=\pm i$。由相消 $0<\theta<2$。写 $U=Dt/t$，它有界。由能量和扭转量定义精确得到
$$
 W=p\!\left(1+\frac{Dd}{2z}\right),\qquad
 J=t\left(\frac{Dd}{2}-(U+2)d-z\right).
$$
记 $\mu$ 为 $W$ 相对 $t$ 的增长指数，则 $\mu\le1+\theta$。又 $J=O(t^{1+\theta}),\ L=O(t^{2+\theta})$，所以第三漂移要求 $2\mu\le3+\theta$。若 $\mu<1+\theta$，取 $r=d^{1/\theta}$ 并令 $B=0$。在等号情形取 $r=W^{1/(1+\theta)}$ 并令 $B=1$。两种选择都有 $t/r\to T\ne0,\ Dr/r=o(1)$，在第二种情形用到 $DW=O(1)$。记 $F=\overline{d/r^\theta}\ne0,\ P=qT,\ Y=P D_0,\ D_0=2z\partial_z$。第一种选择有 $F=1$。下式中 $U$ 取剩余值 $D_0 T/T$。令 $A=a\overline{W^2/r^{3+\theta}}$，此数为常数，若非零则由剪切方程知相应的 $W$ 首系数恒定。低阶漂移给出
$$
 YF=2zB,\quad j=\overline{J/r^{1+\theta}}=zB/q-F(D_0+2)T,\quad
 n=\overline{L/r^{2+\theta}}=Yj+6zBT,\qquad Yn=Az .
$$

在原始混合槽取相应首项，若 $V=D_0U$，则
$$
 M=\frac{qF T^3 f(U,V)+zB T^2(6U-V)}{z^2},\qquad
 YM=3AT/z,\qquad f(U,V)=U^3+4U^2+UV+2U+3V-4 .
$$
具体地，取 $s=1/t,\ y=p/t,\ d_0=1+y^2,\ Q=zW/t^3$。此时 $s^2Xp=Q/y-zs^2-U$，$sX=yD$。在 $d_0=Q=s=0,\ y=q$ 处，原槽 $z^2s^5\mathcal M_*$ 的线性项是 $q d_0 f(U,V)+Q(6U-V)$。余项为 $O(d_0^2,d_0Q,Q^2,s d_0,s Q,s^2)$，其中 $Q=O(d_0),\ s^2=o(d_0)$。纯三次剪切项的导数同样给出 $3AT/z$。[两项系数的独立提取](../reproduction/proofs/common_kernel_torsion_boundary.py)

先排除 $B=1$。在剩余曲线上 $F'=1/(qT)$。在 $z=\infty$ 的一个上方点写 $T\sim C z^\gamma,\ C\ne0$。由于 $dF=dz/(qT)$ 无留数，$\gamma=1$ 不可能。若 $\gamma<1$，或 $\gamma>1$ 且 $F(\infty)=0$，则 $F\sim z/[qT(1-\gamma)]$，故
$$
\begin{split}
 j&=-\frac{1+3\gamma}{q(1-\gamma)}z+o(z),\\
 n&=\frac{4(1-3\gamma)}{1-\gamma}zT+o(zT),\\
 M&=\frac{T^2}{z}
       \left[\frac{8\gamma^3+4\gamma^2+16\gamma-4}{1-\gamma}+o(1)\right].
\end{split}
$$
若 $A=0$，则 $n,M$ 均恒定。第二行强制 $\gamma=1/3$ 或 $\gamma\le-1$。在第一种取值及整个第二区间内，第三行系数非零且 $T^2/z\to0$，矛盾。若 $A\ne0$，则 $Yn=Az$ 排除 $\gamma<0$。对于 $\gamma>0$，只可能是 $\gamma=1/3$，否则 $Yn$ 的次数为 $1+2\gamma$。但在 $1/3$ 处 $YM$ 趋于非零常数，而 $3AT/z\to0$。若 $\gamma=0$，则 $A=8q C^2,\ M\sim-4C^2/z,\ YM\sim AT/z$，也矛盾。最后若 $\gamma>1,\ F(\infty)\ne0$，则 $j\sim-2(1+\gamma)F(\infty)T$，$n$ 有非零 $T^2$ 首项，$Yn$ 有非零 $T^3$ 首项，次数超过一。这排除整个 $B=1$ 分支。

只余 $B=0,\ F=1$。此时 $j=-(D_0+2)T,\ n=Yj$，且混合原函数化为 $M=[(j-T)n-qTj^2]/z^2$。若 $A\ne0$，在 $z=\infty$ 由 $Y^2j=Az$ 仍得 $T\sim C z^{1/3},\ Az\sim64 T^3/27$。混合方程再次要求 $-AT/(2z)$ 与 $3AT/z$ 同首项，矛盾。因此 $A=0,\ n$ 恒定。若 $n\ne0$，以 $v=j/n$ 为时间，则 $qT=(dz/dv)/(2z)=O(1/v)$，且 $D_0T=(dT/dv)/(qT)=O(1/v)$。这与 $j=nv$ 矛盾。故 $n=0,\ j$ 恒定。若 $j\ne0$，$M=-qTj^2/z^2$ 恒定将强制 $T=c z^2$，不合 $j=-(D_0+2)T$。故 $j=0,\ T=C/z,\ C\ne0$。连同 $B=A=0$，这就给出开头的首项与两个严格的剪切阶数界。
