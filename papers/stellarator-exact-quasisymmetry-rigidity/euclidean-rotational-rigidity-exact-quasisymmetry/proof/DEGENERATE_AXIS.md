# 高阶退化磁通迫使闭磁轴为圆

设 $\Gamma$ 为锁定平衡的磁轴，$\Phi$ 是由 $d\Phi=(H\times B)^\flat$ 定义的螺旋磁通。若 $\Phi-\Phi|_\Gamma$ 到横向五阶的 Taylor 系数全为零，则 $\Gamma$ 是几何圆。结论包括沿整轴平坦的磁通，并允许压强和电流剖面在磁通标签中有无界高阶导数。此时全域问题归结为圆轴上的光滑唯一延拓。下证只用到六阶消失，不假设域内存在一层闭合磁力线。[磁轴的商盘表示](MAGNETIC_AXIS.md) · [圆轴的唯一延拓及其适用范围](CIRCULAR_UNIQUENESS.md)

## 沿曲线与横截曲线的两种变化

在光滑圆作用坐标 $F(s,y)$ 中，将 $H,B$ 在轴上同时归一到弧长切向。$s$ 为周期变量，$B=c(y)F_s+F_y V(y)$，$c(0)=1$。记 $O_j$ 为在整轴上所有低于 $j$ 次的横向系数消失的光滑量。沿 $s$ 和沿实际弧长的微分保此阶，横向微分至多降低一阶。由商盘 Hamilton 方程 $V=O_5$。$dI=a\,d\Phi,\ dP=\gamma\,d\Phi$ 且 $a,\gamma$ 有界，故 $I=B\cdot H=1+O_6,\ P=P_0+O_6$。从 $E=|B|^2=cI+B^\flat(F_y V)$ 得 $dc(0)=dE(0)\ne0$。

先取 $u=-\log(c)/2$，选择另一商盘坐标 $v$ 使有向体积 $\det(F_s,F_u,F_v)=-e^u$。对 $s$ 加商盘函数使拉回的一形式 $\beta=B^\flat$ 满足 $\beta_v=0$，只需对 $v$ 原函数积分 $\beta_v/I$。此换标保持体积，纵向速度只改变 $O_5$。以下 $a_*=e^u$，于是 $B=a_*^{-2}F_s+O_5$，$|F_s|=a_*+O_5$，$E=a_*^{-2}+O_5$。以撇号表示每条 $s$ 轨道的实际弧长微分，$(T,n,b)$ 是它的 Frenet 标架。曲率 $\kappa$ 在整管正，因它在紧轴上处处正。力平衡 $\nabla_BB=\nabla(P+E/2)$ 给出 $\nabla u=-\kappa n+O_4$。同时 $F_v\cdot T=O_5$，$F_u\cdot T=A(u,v)+O_5$，其中 $A$ 可取 $a_*\beta_u$。利用体积、$du(F_v)=0$ 和 $du(F_u)=1$，得到
$$
F_v=\kappa b+O_4,\qquad F_u=A T-\kappa^{-1}n+g b+O_4,\qquad g=F_u\cdot b.
\tag{1}
$$
误差阶一致覆盖整个周期。第一式的无误差部分是经典涡丝的副法向流。这里还需要第二式，以及同一个闭轨坐标中的混合偏导相等。[Schief 的等磁强平衡研究](https://www.cambridge.org/core/journals/journal-of-plasma-physics/article/abs/nested-toroidal-flux-surfaces-in-magnetohydrostatics-generation-via-soliton-theory/6BDD4BBD9F035D4CDC7D45162D8D8719)

令 $p=\kappa'/\kappa,\ C=A_v,\ w=g/\kappa$。副法向流的 Frenet 公式给出
$$
\kappa_v=-(2\kappa'\tau+\kappa\tau')+O_4,\qquad
\tau_v=(\kappa''/\kappa-\tau^2+\kappa^2/2)'+O_4.
\tag{2}
$$
具体地，$T_v=-\kappa\tau n+\kappa'b+O_4$，$n_v=\kappa\tau T+(\kappa''/\kappa-\tau^2)b+O_4$。这里 $[\partial_v,\partial_\ell]=O_4\partial_\ell$，而 $[\partial_u,\partial_\ell]=(-1+O_4)\partial_\ell$。再令 $N=A\kappa+\kappa'/\kappa^2-g\tau,\ W=g'-\tau/\kappa$。有 $T_u=Nn+Wb+O_4,\ b_u=-WT-(N\tau+W')n/\kappa+O_4,\ \kappa_u=N'-W\tau-\kappa+O_4$。将 $F_{uv}=F_{vu}$ 分别投到 $T,b$，依次得到
$$
w'=(2\tau-C)/\kappa^2+O_3,\qquad
w_v=-1+2[p'-\tau(2\tau-C)]/\kappa^2+O_3.
\tag{3}
$$
将 $(w')_v=(w_v)'+O_4$ 展开，代入 (2) 和 $C'=0$，二阶弧长导数相消，剩下
$$
[4p^2+\kappa^2+(2\tau-C)^2]'=C_v+O_2.
\tag{4}
$$
沿每条闭轨积分，因 $C_v$ 在轨道上恒定，有 $C_v=O_2$。置 $z=\kappa^2/4>0,\ t=\tau-C/2$，令 $D(u,v)$ 为 $p^2+t^2+z$ 的轨道弧长平均。式 (4) 给出 $p^2+t^2+z=D+O_2$。它在轴上及沿 $v$ 的一阶导数均精确。式 (3) 在轴上的周期性另给出 $\oint t/z\,d\ell=0$。

## 从周期恒等式排除所有变曲率轨道

以下各式均在轴上计算。置 $\dot f=(\partial_v+C\partial_\ell)f$。用 (2)、$C_v=0$ 及 $z' =2pz$、$p^2+t^2+z=D$，有
$$
\dot p=-t''-2(pt)',\qquad
\dot t=(p'+p^2-t^2+2z)',\qquad
\dot z=-2(zt)' .
$$
将右端代入 $\dot D=2p\dot p+2t\dot t+\dot z$ 并用 $z'=-2pp'-2tt'$，得到守恒式
$$
D_v=2[tp'-pt'-2Dt+zt]' .
\tag{5}
$$
平均后 $D_v=0$。括号为一个沿轴常数 $J$。连同 $pp'+tt'=-pz$，在 $d=D-z=p^2+t^2>0$ 处解得
$$
p'=-z+\frac{t(2Dt+J)}{D-z},\qquad
t'=-\frac{p(2Dt+J)}{D-z}.
\tag{6}
$$
因此 $(zt+J/2)/(D-z)$ 沿每段 $d>0$ 的弧恒定。重写其常数可得 $t=\alpha/z+\delta,\ 2D\delta+J=-2\alpha$，从而 $p'=-z+2\alpha t/z$。

若 $d=0$，则 $p=t=0,\ z=D>0$ 且由 (5) 的原函数 $J=0$。任一 $d>0$ 弧的端点都有 $p'\to-D$，故该端点的零点孤立，且两侧都有 $d>0$。由 $t=\alpha/z+\delta$ 和 $z''=2p'z+4p^2z$ 得端点 $t''=2\alpha$，两侧必有同一个 $\alpha$。一个非空的 $d>0$ 分支加上如此接续的端点覆盖整个周期，否则会有端点聚集，其上连续性强制 $p'=-D$，与聚集的 $p=0$ 冲突。于是只要 $d$ 在一处非零，就可将 $p'=-z+2\alpha t/z$ 用同一个 $\alpha$ 积分一周。由 (3)，右端积分为 $-\oint z\,d\ell<0$，与 $p$ 周期矛盾。

剩下 $d\equiv0$，故 $\kappa$ 恒正，$\tau=C/2$ 恒定。空间向量 $\tau T+\kappa b$ 恒定，沿闭曲线积分其切向投影得到 $\tau=0$。恒正曲率、零挠率的闭嵌入曲线即几何圆。证明对四次首项及非零横向 Hessian 没有同样的误差余量。[混合偏导、周期守恒式与第一积分的符号复算](../reproduction/proofs/axis_coefficients.py)

## 四次首项的强迫项与一个完整分支

令 $H_4$ 为 $\Phi-\Phi_0$ 的首个非零横向项，次数恰为四。若 $H_4$ 在轴上一点的 Frenet 副法向上为零，则整个闭磁轴仍须为圆。对其余四次首项，在 $p^2+t^2>0$ 的每段弧上，轴的曲率和挠率也满足下述有限维解析常微分方程。证明需要保留四次磁通引起的三次横向速度。

改用 $u=-\tfrac12\log[E+2(P-P_0)]$，使力平衡右端的总压梯度恰为 $-e^{-2u}\nabla u$。照前选择 $\det(F_s,F_u,F_v)=-e^u,\ \beta_v=0$，再用仅随 $u$ 的相位使 $\beta_u(0)=0$。记 $a_*=e^u,\ A=a_*\beta_u,\ C=A_v$。因为 $\Phi= \Phi_0+H_4+O_5,\ P-P_0,I-1=O_4$，有
$$
 B=cF_s+V^u F_u+V^v F_v,\qquad
 V^u=\xi+O_4,\quad V^v=\eta+O_4,\quad
 \xi=-\partial_v H_4,\quad\eta=\partial_u H_4 .
$$
这里的符号由 $d\Phi=(H\times B)^\flat$ 和有向体积确定。$E=cI+\beta_u V^u$ 且 $\beta_u=O_1$，故 $c=a_*^{-2}+O_4$；同样 $I=c|F_s|^2+V^i(F_i\cdot F_s)$ 给 $|F_s|=a_*+O_4$。

为保留必要的偏导，在 (1) 的 $F_u,F_v$ 右端分别加三次向量 $X,Y$，误差写为 $O_4$。仍以实际的 $T,n,b$ 作基，$g=F_u\cdot b,\ w=g/\kappa$。所有乘在 $\xi,\eta$ 上的系数只需取其轴值。记 $N=\kappa'/\kappa^2-g\tau,\ W=g'-\tau/\kappa$，则
$$
\begin{split}
Y_T&=-\kappa^2(\xi w+\eta),&
 X_T&=-(\kappa^{-2}+\kappa^2w^2)\xi-\kappa^2 w\eta,\\
Y_b&=2(\xi N-\eta\kappa\tau),&
 Y_n&=-2(\xi W+\eta\kappa'),\qquad X_b=0 .
\end{split}
$$
切向两式来自 $\beta_v=0,\ \beta_u=A/a_*$。后两项来自力平衡的横向展开 $\nabla u=-\kappa n-2(\xi N-\eta\kappa\tau)n-2(\xi W+\eta\kappa')b+O_4$，以及精确的 $\nabla u=(F_v\times F_s)/(-a_*)$。$X_n$ 由 $du(F_u)=1$ 决定，其横向导数不投到以下两槽。

令 $\Delta=Y_{T,u}-X_{T,v}$，为二次式。混合偏导的 $T,b$ 投影现在给
$$
 w'=(2\tau-C+\Delta)/\kappa^2+O_3,\qquad
 w_v=-1+2p'/\kappa^2-2\tau w'+Y_{b,u}/\kappa+O_3 .
$$
沿 $s$ 求导保持横截次数。故在 $(w')_v-(w_v)'$ 中，至一次为止唯一新增项为 $\Delta_v/\kappa^2$。式 (2) 的误差现在为 $O_3$，它和 $[\partial_v,\partial_\ell]=O_3\partial_\ell$ 都不会进入这一阶。于是
$$
 [4p^2+\kappa^2+(2\tau-C)^2]'=C_v-\Delta_v+O_2.
$$
轴上仍有 $C_v=0,\ p^2+t^2+z=D$、$\oint t/z\,d\ell=0$。对上式沿 $v$ 再求一次导数，记
$$
 J=tp'-pt'-(2D-z)t,\qquad
 S=-\kappa^{-2}(H_4)_{vvvv}
   -\kappa^2[(H_4)_{uuvv}-2w(H_4)_{uvvv}+w^2(H_4)_{vvvv}].
$$
则得
$$
 8J''=C_{vv}-S,\qquad C_{vv}=\langle S\rangle_\ell .             \tag{7}
$$
具体地，$\Delta_{vv}=Y_{T,uvv}-X_{T,vvv}=S$。上文 (5) 的逐点代数在轴上给 $\partial_v(p^2+t^2+z)=2J'$，它只需轴上的几何恒等式及 (2)。因此此处不曾假设邻轨的 $D$ 为常数。式 (6) 现在带变量 $J$ 继续成立；再加 $z'=2pz,\ w'=t/(2z)$ 以及 (7)，就在 $p^2+t^2>0$ 上得到闭合的解析方程。常数 $D,C,C_{vv}$ 和 $H_4$ 的系数在整条轴上固定。

副法向始终是 $F_v(s,0)=\kappa b$ 的方向，故题设在一点即等价于 $H_4(0,1)=0$。$H_4$ 定号半定，因而 $(H_4)_{vvvv}=(H_4)_{uvvv}=0$。此时还必有 $C_{vv}=0$。为见此点，在商盘中选择一条 $H_4\ne0$、$dE$ 非零的直线，在其上作保向换元使 $\Phi-\Phi_0=\pm q^4$。对 $L=j\cdot B=aE+\gamma I$ 比较 $q,-q$，得到 $a,\gamma$ 是 $q$ 的光滑偶函数，从而 $|a-a_0|+|\gamma-\gamma_0|=O(|\Phi-\Phi_0|^{1/2})$ 于整管。在 $u=0$ 上，$\Phi-\Phi_0=o(v^4)$ 且 $c=1+O(v^4)$。由 $\beta_v=0$ 和 $j^s=ac+\gamma$，精确地有 $C=a_*^2 j^s$。故 $C(0,v)=C(0,0)+o(v^2)$，如所需。式 (7) 的平均值现为 $0=-\langle\kappa^2\rangle (H_4)_{uuvv}$，迫使第三个系数也为零。定号四次式只能是常数乘 $u^4$，否则剩余的 $u^3v$ 项使之变号。因此 $S=0$，周期性令 $J$ 恒定。由 (6) 及 $\oint t/z\,d\ell=0$，前节对 $D-z=0$ 的接续与积分矛盾原样成立，终得几何圆。余下的四次分支须有 $H_4(0,1)\ne0$，并受 (7) 约束。

## 四次磁通沿两个横向方向的周期约束

令 $h_j=\partial_u^j\partial_v^{4-j}H_4$，用上一节的符号 $D=p^2+t^2+z>0$。$h_0=0$ 的情形如今已由[圆轴秩一排除](CIRCULAR_UNIQUENESS.md)排除。若 $h_0\ne0$，且 $H_4$ 不是半定二次式平方的常数倍，则
$$
 d_1=h_1^2-h_0h_2>0,\qquad
 4d_1^3-(h_0^2h_3-3h_0h_1h_2+2h_1^3)^2
 \ \ge\ \frac{h_0^2d_1^2}{4D^2}.
 \tag{8}
$$
非圆闭轴须取严格不等号。特别地，$\partial_v H_4$ 有三条不同的实零线。该约束不要求曲率、挠率或截面应变处处非常数。

记 $Y=\kappa^{-2}=1/(4z)$。对上一节混合偏导的局部漂移式，分别在轴上作一次 $u$ 或 $v$ 微分。由于 $D_{\rm loc}=p^2+t^2+z$ 的弧长导数在轴上为零，更换实际弧长所产生的交换子在此为零。得到
$$
 4(\partial_i D_{\rm loc})'=C_{vi}-S_i,\qquad
 S_i=-Y(H_4)_{ivvv}
       -[(H_4)_{iuuv}-2w(H_4)_{iuvv}+w^2(H_4)_{ivvv}]/Y,\quad i=u,v .
 \tag{9}
$$
这里 $\Delta_{vi}=S_i$ 可直接从 $\Delta=Y_{T,u}-X_{T,v}$ 微分验证，$\partial_vD_{\rm loc}=2J'$。两个被积导数都来自真实光滑的周期轨道族，包括 $D-z=0$ 的点。尤其不需要用含 $1/(D-z)$ 的式 (6) 来平均 (9)。

在一条 $H_4$ 与 $dE$ 非零的射线上作换标，使 $|\Phi-\Phi_0|=q^4$。比较 $q$ 与 $-q$ 处的 $j\cdot B=aE+\gamma I$，差商的分子分母皆为光滑奇函数，分母一次项非零。因此 $a,\gamma$ 在射线上是 $q$ 的光滑偶函数，也就是 $\sqrt{|\Phi-\Phi_0|}$ 的单侧光滑函数。它们在磁面上恒定，使这一表示适用于整管。记其轴值为 $a_0,\gamma_0$。从精确的 $C=e^{2u}(ac+\gamma)$ 和 $c=e^{-2u}+O_4$ 可知，$C-a_0-\gamma_0 e^{2u}$ 的二次首项若非零，必为常数乘 $\sqrt{|H_4|}$。这是在每条射线上取二次极限得到的，无需先假设该根光滑。左边的二次项是多项式，所以在非平方分支 $C_{uv}=C_{vv}=0$。

以 $\langle\cdot\rangle$ 表示弧长平均。置
$$
 m=\frac{\langle w/Y\rangle}{\langle1/Y\rangle},\qquad
 k_0=\frac{\langle(w^2+Y^2)/Y\rangle}{\langle1/Y\rangle}.
$$
在 (9) 中取平均给 $h_0 k_0-2h_1m+h_2=0$ 和 $h_1k_0-2h_2m+h_3=0$。由于 $Y\ge1/(4D)$，$k_0-m^2$ 至少为 $1/(16D^2)$。代入得
$$
 d_1=h_0^2(k_0-m^2)+(h_0m-h_1)^2,\qquad
 h_0^2h_3-3h_0h_1h_2+2h_1^3=-2d_1(h_0m-h_1).
$$
由此得到 (8)。其左边乘 $27/h_0^2$ 正是三次式 $h_0 x^3+3h_1 x^2+3h_2 x+h_3$ 的判别式。下界取等要求 $Y=1/(4D)$，于是 $p=t=0$，闭轴为圆。例如正定且非平方的 $H_4=(v^2-4u^2)^2+2u^2(v+3u)^2+u^4$ 有 $(h_0,h_1,h_2,h_3)=(24,0,-24,72)$。两个周期漂移右端之和是 $24[Y^2+(w+1)^2+1]/Y>0$，因此不存在闭轴。只取 $v$ 方向的右端则可以为零。

若 $H_4=\lambda(v^2+\eta u^2)^2,\ \eta>0$，已用面积保持的剪切 $v\mapsto v+\text{常数}\cdot u$ 消去混合项。上述剖面关系给 $C_{uv}=0$，从而 (9) 要求
$$
 \langle w/Y\rangle=0,\qquad
 -C_{vv}/h_0=\langle Y+(w^2+\eta/3)/Y\rangle\ge2\sqrt{\eta/3}.
$$
取等要求 $w=0$ 且 $Y=\sqrt{\eta/3}$ 恒定，也只容许圆轴。这些平均条件依然容许某些正定四次式。例如非平方的 $(v^2-3u^2)^2+u^4$ 给出相容的均值 $m=0,\ k_0=1$。它们是否来自能在欧氏空间闭合并向径向延伸的平衡，须用逐点方程检验。

两个逐点条件也能一起用于求解轴形。在 $D-z>0$ 上令 $\mathcal U=\partial_u-w\partial_v$，置 $L=\mathcal U D_{\rm loc}$，则
$$
 L=\frac{3C^2}{8}-(2C+C_u)t-\frac{7D}{2}
  +\frac{J(2Dt+J)}{2D(z-D)}
  -\frac{C^2D^2-2CDJ-4D^3+2J^2}{4Dz}.
 \tag{10}
$$
因而 $4(L+2wJ')'=C_{uv}-S_u$ 是 (6)、(7) 之外的独立检查，不需要再求一个未知的横向轨道导数。为验证，写 $V_0=-(2p\tau+\tau')$，$L_0=p'+p^2-\tau^2$，
$$
 K_0=\mathcal U\log\kappa=
       (p'-p^2-3\tau^2+2C\tau)/(4z)-1 .
$$
由 $F_u=-n/\kappa+w\kappa b,\ F_v=\kappa b$ 在轴上的精确取值，Frenet 微分给
$\mathcal U p=K_0'+w'V_0-p$ 以及
$\mathcal U t=(-V_0/(4z))'+w'L_0-C-C_u/2$。在 $2p\,\mathcal U p+2t\,\mathcal U t+2zK_0$ 中代入 (6) 后，$J'$ 的系数恒为零，余下即 (10)。其中可能有极点的一项也可精确改写成
$$
  \frac{J(2Dt+J)}{2D(z-D)}
    =p'+z-\frac{(p'+z)^2+(t')^2}{2D}.
$$
因此方程在接触 $z=D$ 时可用光滑的真实轨道数据计算。[变分和判别式的符号复算](../reproduction/proofs/axis_coefficients.py)

## 四阶磁轴在圆附近的非线性隔离

固定一个真实的圆轴四阶平衡。在仍以四次项起始的平衡中，若归一化后的轴曲率、挠率及本节以下所用导数和四次系数充分接近该平衡，则其整个实心环体都有普通旋转对称性。这个邻域容许无穷角谱的光滑磁轴和同时变化的物理剖面。

事实上，圆轴上的四次首项已由[圆轴分类与秩一排除](CIRCULAR_UNIQUENESS.md)确定为正定二次式平方的非零倍数。在本节光滑商盘坐标中也是如此。对非零平方 $\lambda[(v+b u)^2+\eta u^2]^2$，有 $h_1^2-h_0h_2=-h_0^2\eta/3<0$。这个严格符号对邻近四次系数保持。式 (8) 因此迫使邻近真实平衡的首项仍是平方，正定性同时保持。作剪切取 $b=0$；剪切系数由四次系数连续确定。

设 $M=\max_\Gamma(|p|+|t|)$，$\delta=\max_\Gamma(|p'|+|t'|)$。下述常数只需 $D$ 有正的下界和有限的上界、周期长度有上界，以及 $|h_0|,\eta$ 有上界。由 $z=D-p^2-t^2$，在 $M$ 充分小时 $z$ 有一致正下界。对它微分，并用 $z'=2pz$，得到 $|p|\le C\delta M$。在平方坐标中 $\langle w/Y\rangle=0$，且 $w'=t/(2z)$，故 $\|w\|_\infty\le C M$。由 $Y=1/(4D)+O(M^2)$ 和式 (7)、(9)，有
$$
8J''=h_0(f-\langle f\rangle),\qquad f=Y+(w^2+\eta/3)/Y,qquad
\|J''\|_\infty\le C M^2.
$$
周期性给 $\|J-\langle J\rangle\|_\infty\le C M^2$。由 $\langle t/z\rangle=0$ 得 $|\langle t\rangle|\le C M^3$，而 $J+Dt=tp'-pt'-(D-z)t$ 的模至多为 $(\delta+M^2)M$。合并平均项和振荡项即得
$$
 M\le C(\delta+M)M .
$$
圆轴处 $p=t=p'=t'=0$。在所述邻域内右侧系数小于一，因而 $p=t=0$。曲率和挠率均为常数，空间闭合给出几何圆，再由[有限阶圆轴延拓](CIRCULAR_UNIQUENESS.md)得到全域旋转。这个估计对 $h_0$ 的两种符号都成立，且不要求场来自光滑的一参数族。远离圆轴的四阶候选仍须判定。

在任意非圆四阶闭轴上，式 (6) 分母消失的点只有有限多个。在这些点，$p,t$ 的共同消失阶至多为二。为证这两项，在 $s_0$ 取 $p=t=0$，置 $q=w-w(s_0)$。若二者在 $s_0$ 全阶消失，则 $q$ 也全阶消失，式 (7) 给 $C_{vv}=S_v(w(s_0),D)$，此处以 $(w,z)$ 为 $S_v$ 的自变量。利用
$$
 p=-(pp'+tt')/z,\qquad t=2z q',\qquad
 J=-Dt+tp'-pt'-(D-z)t,
$$
可将式 (7) 写成 $16D^2 q'''-(\partial_w S_v)(w(s_0),D)q=N$。其中 $N$ 是 $p,t,q$ 及其有限阶导数的光滑函数，常数项和一次项为零；这是把 $z=D-p^2-t^2$ 直接代入所得，在 $z=D$ 处无除零。取 $s_0$ 一侧小区间的 $m=\sup(|p|+|t|+|q|)$。同[光滑初值插值估计](SPATIAL_AXIS.md)，由全阶消失，对任意固定导数阶都能用 $C m^{3/4}$ 控制。于是 $\sup |N|\le C m^{3/2}$。常系数三阶方程从零初值给 $|q|+|q'|\le C m^{3/2}$，上面两个无奇异恒等式又给 $|p|+|t|\le C m^{3/2}$。这迫使两侧邻弧恒定。在任一邻接端点重复，整轴为圆。

若有限共同消失阶为 $k\ge3$，以 $s-s_0$ 为局部参数，则 $p=O(|s-s_0|^{2k-1})$，故 $t$ 的首项恰为 $k$ 次。又 $q=O(|s-s_0|^{k+1})$，$J=-Dt+O(|s-s_0|^{2k-1})$。式 (7) 的常数项先给 $C_{vv}=S_v(w(s_0),D)$，其右端继而是 $O(|s-s_0|^{k+1})$，左端却有非零 $k-2$ 次项。故 $k\le2$。紧闭轴上若有无穷多个共同零点，其聚点将迫使 $p,t$ 全阶消失，已由前段排除。

## 四次首项决定剖面正则性

置 $h=|\Phi-\Phi_0|$，本节令 $H_4$ 为 $h$ 的非负首项。如前，沿 $H_4>0$ 且 $dE\ne0$ 的直线用正反两点比较 $Q=j\cdot B=aE+\gamma I$，因此 $a,\gamma$ 是 $\sqrt h$ 的单侧光滑函数。

若 $H_4$ 不是半定二次式平方的常数倍，则 $a,\gamma$ 实际都是 $h$ 的单侧光滑函数。对任一光滑函数作延拓并分解奇偶部分，可写 $a=A(h)+\sqrt h\,a_1(h),\ \gamma=G(h)+\sqrt h\,g_1(h)$，右边四个剖面均光滑。若 $a_1,g_1$ 的 Taylor 系数并非全零，取两者的最低非零阶 $m$，对应系数记为 $c,d$。光滑的空间标量 $Q-A(h)E-G(h)I$ 的 $4m+2$ 次齐次极限为 $(cE_0+dI_0)H_4^{m+1/2}$。若常数为零，其 $4m+3$ 次极限为 $c(dE|_\Gamma)H_4^{m+1/2}$，因为 $I-I_0=O(h)$，$E_0,I_0\ne0$ 令 $c\ne0$，且 $dE|_\Gamma\ne0$。这两种非零极限均不能是多项式。当 $H_4$ 有奇重不可约因子时可在多项式环中平方比较重数；若 $H_4$ 是不定二次式的平方，则在此二次式的两个符号开集上，多项式须分别等于相反的同一非零多项式。两者都矛盾。因此 $a_1,g_1$ 在零处全阶消失，乘 $\sqrt h$ 后仍为 $h$ 的单侧光滑函数。特别地，坐标中的 $C=a_0+\gamma_0 e^{2u}+O_4$，其三阶以内的导数不含从半整数次剖面任意指定的系数。

若 $H_4$ 为半定二次式的平方，取前述剪切使 $H_4=\lambda(v^2+\eta u^2)^2$，$\lambda>0,\eta\ge0$；轴的副法向系数已经有 $h_0\ne0$。式 (7) 给出 $C_{vv}=-h_0\langle Y+(w^2+\eta/3)/Y\rangle\ne0$，这里 $h_0$ 在 (7) 中沿用带磁通定向的符号。由 $c=e^{-2u}+O_4$、$C=e^{2u}(ac+\gamma)$ 得
$$
 C_{vv}=2\sqrt\lambda\,(a_{\sqrt h}(0)+\gamma_{\sqrt h}(0)).
$$
在此式中 $a,\gamma$ 仍按原物理磁通定向定义。以 $\sqrt h$ 为未知，对 $C=e^{2u}(ac+\gamma)$ 使用隐函数定理，可知 $\sqrt h$ 本身穿轴光滑。正定平方给出非退化二次标签，秩一平方给出秩一二次标签。前一种情形的环向磁通也是光滑非退化标签。反过来，若通常环向磁通 $\psi$ 在轴处是 $C^2$，其横向 Hessian 必正定，因为子水平盘面积与 $\psi$ 一致可比。[面积论证](FLAT_AXIS.md) 沿一条射线可得 $h/\psi^2$ 趋于非零常数；两者在每张磁面上恒定，故所有射线给同一常数。因此此时只容许正定平方首项。

## 非圆四阶磁轴不能有反转空间定向的欧氏对称

这一限制只使用轴形本身。若某个反转空间定向的等距保持整条轴，其弧长变换为 $g(s)=s_0+\epsilon s$，$\epsilon=\pm1$。曲率不变，挠率变号，由 $\oint t/z=0$ 得 $C=0$。于是 $Y\circ g=Y,t\circ g=-t,p\circ g=\epsilon p,J\circ g=-J$，并且 $w\circ g=b-\epsilon w$，$b$ 为常数。令 $P(x)=h_0x^2-2h_1x+h_2$。将 $8J''=C_{vv}+h_0Y+P(w)/Y$ 在 $s,g(s)$ 相加得
$$
 2h_0Y^2+2C_{vv}Y+P(w)+P(b-\epsilon w)=0 .
$$
由于 $h_0\ne0$，轨迹 $(w,Y)$ 被限制在一个圆或一点上。

排除非恒定圆弧即可。写 $w=c+r\sin\theta,\ Y=A+r\cos\theta$，$r>0$。取 $Y'\ne0$ 的子弧，用 $y=Y$ 为变量，置 $d=D-1/(4y)>0,\ Q=r^2-(y-A)^2>0,\ G=A(2D-1/(4y))-1/4$。由 $p=-Y'/(2Y),\ t=w'/(2Y),\ p^2+t^2=d$ 和 $J$ 的定义，得
$$
 (y')^2=4y^2dQ/r^2,\qquad J=\pm\sqrt d\ G/r .
$$
于是 $J''$ 属于 $\sqrt d\,\mathbb R(y)$，但由 (7) 它也属于 $\mathbb R(y)+\sqrt Q\,\mathbb R(y)$。这两个空间只在零相交。$d,Q$ 均非有理函数平方；若 $dQ$ 为平方，则奇重零极点要求 $\{A-r,A+r\}=\{0,1/(4D)\}$，与该子弧上 $y>1/(4D),Q>0$ 冲突。故 $J''=0$。直接求导又有 $(J')^2=Q[y(d_yG+2dG_y)/r^2]^2$。它为常数只能为零，否则 $Q$ 成了有理函数的平方。再从 $J^2=dG^2/r^2$ 恒定推出 $G$ 恒零，与其表达式矛盾。圆上的非恒定光滑轨迹必有 $Y'\ne0$ 的一段，故 $(w,Y)$ 恒定。这使 $p=t=0$，空间闭轴为几何圆。特别地，任意非圆平面磁轴的四阶分支被排除。

[两个逐点漂移的完整消元](QUARTIC_RIGIDITY.md)进一步排除了全部非圆四阶闭轴。证明包括本节未限制振幅或要求空间对称的其余情形。

## 有限 Fourier 空间轴不容许四阶退化

在四阶磁通分支，任何按弧长有有限 Fourier 单位切向量、曲率非常数的闭空间轴都不可能。结论对挠率没有预设。由前文，$p^2+(\tau-C/2)^2+\kappa^2/4$ 在轴上恒定，这里 $p=\kappa'/\kappa$，$C$ 是实常数。

几何上，设复分支的局部环上弧长微分算子 $D$ 保持每个 Puiseux 估值滤层，Frenet 标架在一个有限分歧覆盖上亚纯，而 $\kappa$ 在该点有极点。则
$$
                         \tau^2/\kappa^2\longrightarrow-1.
$$
令 $F$ 的三列为复切向量、主法向量、副法向量。$F^{-1}DF=A$ 的非零项为 $\pm\kappa,\pm\tau$，故有极点。令 $A_0$ 为 $A$ 的最高极点系数矩阵。$B_n=F^{-1}D^nF$ 的极点阶关于 $n$ 有统一上界，因为 $D$ 保持滤层且 $F^{-1}$ 固定。另一方面 $B_{n+1}=DB_n+AB_n$。若 $A_0$ 不是幂零矩阵，归纳得到 $B_n$ 的最高极点系数为 $A_0^n\ne0$，其极点阶随 $n$ 线性增长。故 $A_0$ 幂零。在 Frenet 矩阵上，这等价于 $\kappa,\tau$ 同阶且两首系数的平方和为零。

取 $\xi=e^{i\nu s}$，$T$ 有限 Fourier 时 $D=i\nu\xi\partial_\xi$，而 $\kappa^2=T'\cdot T'$ 为非恒实 Laurent 多项式，在 $\xi=\infty$ 有极点。$T,T'/\kappa,T\times(T'/\kappa)$ 在取定 $\kappa=\sqrt{T'\cdot T'}$ 的有限覆盖后均亚纯，且 $p$ 有限。四阶守恒量除以 $\kappa^2$ 的极限应为零，然而由几何引理它等于 $-1+1/4=-3/4$。结合共同核和更高阶的闭轴定理，这类非圆空间轴若能存在，只可在 $S\ne0$ 的二阶分支。[共同核的独立排除](RANK_ONE_DRIFTS.md#高曲率复分支上的共同核障碍)
